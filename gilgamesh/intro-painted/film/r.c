// clay relief + lapis cylinder seal renderer. all lengths in map pixels.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define MX(a,b) ((a)>(b)?(a):(b))
#define MN(a,b) ((a)<(b)?(a):(b))
typedef struct{float x,y,z;}V;
static inline V v3(float x,float y,float z){V v={x,y,z};return v;}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V mul(V a,float s){return v3(a.x*s,a.y*s,a.z*s);}
static inline V had(V a,V b){return v3(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V nrm(V a){return mul(a,1/sqrtf(dt(a,a)+1e-20f));}
static inline V mixv(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
typedef struct{ // maps
  const float*H; const uint8_t*AO,*INK,*WET; const uint8_t*ALB; int W,h; // ALB full-size rgb
  const float*HP;                                                 // printed strip, for the engraving
  const float*MAT; const uint8_t*MATC; int mw; float table;       // reed mat tile
  const uint8_t*LAP; int lw;                                       // lapis rgb+pyrite tile
  const float*GR; int gw;                                          // fine clay grain tile
  const uint8_t*G1,*G2; int g1w; const uint8_t*GLD;                                   // light patterns: leaves, water
  int hpw,hph; float hpx,hpy,hpk;                                  // where this window lies on the printed strip, and its scale
}Maps;
static inline float bil(const float*B,int W,int H,float x,float y){ x=cl(x,0,W-1.001f);y=cl(y,0,H-1.001f);int i=x,j=y;float u=x-i,v=y-j;const float*p=B+j*(long)W+i;
  return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[W]*(1-u)+p[W+1]*u)*v;}
static inline float tilef(const float*B,int w,float x,float y){ x-=floorf(x/w)*w;y-=floorf(y/w)*w;int i=x,j=y;if(i>=w){i=0;x=0;}if(j>=w){j=0;y=0;}float u=x-i,v=y-j;int i1=i+1==w?0:i+1,j1=j+1==w?0:j+1;
  return (B[j*w+i]*(1-u)+B[j*w+i1]*u)*(1-v)+(B[j1*w+i]*(1-u)+B[j1*w+i1]*u)*v;}
static inline float tileb(const uint8_t*B,int w,int c,int k,float x,float y){ x-=floorf(x/w)*w;y-=floorf(y/w)*w;int i=x,j=y;if(i>=w){i=0;x=0;}if(j>=w){j=0;y=0;}float u=x-i,v=y-j;int i1=i+1==w?0:i+1,j1=j+1==w?0:j+1;
  return ((B[(j*w+i)*c+k]*(1-u)+B[(j*w+i1)*c+k]*u)*(1-v)+(B[(j1*w+i)*c+k]*(1-u)+B[(j1*w+i1)*c+k]*u)*v)*(1/255.f);}
static inline float bilb(const uint8_t*B,int W,int H,int c,int k,float x,float y){ x=cl(x,0,W-1.001f);y=cl(y,0,H-1.001f);int i=x,j=y;float u=x-i,v=y-j;const uint8_t*p=B+(j*(long)W+i)*c+k;
  return ((p[0]*(1-u)+p[c]*u)*(1-v)+(p[(long)W*c]*(1-u)+p[(long)W*c+c]*u)*v)*(1/255.f);}
static inline float hp2(const Maps*m,float x,float y){return bil(m->HP,m->hpw,m->hph,(x/m->hpk+m->hpx)*.5f-.25f,(y/m->hpk+m->hpy)*.5f-.25f)*m->hpk;}
// params
enum{CX,CY,CZ,TX,TY,TZ,FOV,SX,SY,SZ,SUNR,SUNG,SUNB,AMR,AMG,AMB,SOFT,HMAX,SEALX,SEALR,SEALL,PX0,PW,YTOP,SEALON,WETK,GOBO,GT,HZR,HZG,HZB,EXPO,CAPL,LAMPX,LAMPY,LAMPZ,LMR,LMG,LMB,FOGK,INKX,SWX,SWK,KSC,FLO,STON,STX,STY,STZ,SAX,SAY,SAZ,SHW,FCT,NP};
static inline float hgt(const Maps*m,float x,float y){ if(y<0||y>=m->h-1||x<0||x>=m->W-1) return m->table+tilef(m->MAT,m->mw,x/m->hpk,y/m->hpk)*m->hpk; int i=x,j=y;float u=x-i,v=y-j;const float*p=m->H+j*(long)m->W+i;
  return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[m->W]*(1-u)+p[m->W+1]*u)*v;}
static inline float p5_(float c){ float q=1-c; q=q<0?0:q>1?1:q; float q2=q*q; return q2*q2*q; }   // the edge-on gleam; never below nought
static float ggx(V n,V v,V l,float a,float f0,float*F){ V h=nrm(add(v,l)); float nh=MX(dt(n,h),0),nv=MX(dt(n,v),1e-3f),nl=MX(dt(n,l),0),vh=MX(dt(v,h),0); a*=a; float d=nh*nh*(a*a-1)+1,D=a*a/(3.14159f*d*d+1e-9f);
  float k=a*.5f,G=1/((nv*(1-k)+k)*(nl*(1-k)+k)*4+1e-6f); *F=f0+(1-f0)*p5_(vh); return D*G*nl; }
// surroundings seen in polished stone and gold
static V env(const float*P,V d,V sun){ float t=cl(d.z,-1,1); V amb=v3(P[AMR],P[AMG],P[AMB]),hz=v3(P[HZR],P[HZG],P[HZB]); V c;
  if(t>0){ c=mixv(hz,mul(amb,1.15f),powf(t,.45f)); float s=MX(dt(d,sun),0); c=add(c,mul(v3(P[SUNR],P[SUNG],P[SUNB]),.10f*powf(s,10)+.35f*powf(s,90))); 
     float w=ss(.30f,.36f,d.z)*(1-ss(.62f,.68f,d.z))*ss(-.75f,-.68f,d.x)*(1-ss(-.05f,.02f,d.x)); c=add(c,mul(hz,.8f*w)); }          // one soft bright opening
  else c=mixv(hz,v3(.16f*P[SUNR]*.4f,.115f*P[SUNG]*.4f,.075f*P[SUNB]*.4f),ss(0,.25f,-t)); return c; }
// where on the strip the stone's picture comes from: a point takes the next scene's picture once it has printed and is out of sight
static inline float pat(const float*P,float s,float phi){ float u=P[PX0]+(s-P[PX0])-floorf((s-P[PX0])/P[PW])*P[PW]; if(P[SWK]>.5f && (phi<0? (phi<-.80f && s>P[SWX]) : s-P[PW]>P[SWX])) u+=P[PW]; return u; }
typedef struct{V c,f,r,u;float th;}Cam;
static Cam mkcam(const float*P){ Cam C; C.c=v3(P[CX],P[CY],P[CZ]); V tg=v3(P[TX],P[TY],P[TZ]); V f=nrm(add(tg,mul(C.c,-1))),up=v3(0,-1,0); V r=nrm(v3(f.y*up.z-f.z*up.y,f.z*up.x-f.x*up.z,f.x*up.y-f.y*up.x)); if(r.x<0)r=mul(r,-1); V u=v3(r.y*f.z-r.z*f.y,r.z*f.x-r.x*f.z,r.x*f.y-r.y*f.x); if(u.y>0)u=mul(u,-1); C.f=f;C.r=r;C.u=u;C.th=tanf(P[FOV]*.5f); return C; }
static void reedaxes(const float*P,V*a,V*b,V*c,V*o){ *a=nrm(v3(P[SAX],P[SAY],P[SAZ])); V dn=v3(0,0,-1),e=nrm(add(dn,mul(*a,-dt(dn,*a)))),s=v3(a->y*e.z-a->z*e.y,a->z*e.x-a->x*e.z,a->x*e.y-a->y*e.x); *b=nrm(add(e,s)); *c=nrm(add(e,mul(s,-1))); *o=add(v3(P[STX],P[STY],P[STZ]),mul(e,-P[SHW]*1.41421f)); }
static int reed(const float*P,V ro,V rd,float*t,V*n,V*l){ V a,b,c,o; reedaxes(P,&a,&b,&c,&o); V q=add(ro,mul(o,-1)); float w=P[SHW]; float O[3]={dt(q,a),dt(q,b),dt(q,c)},D[3]={dt(rd,a),dt(rd,b),dt(rd,c)},lo[3]={0,-w,-w},hi[3]={w*60,w,w}; float t0=1e-3f,t1=1e9f; int k0=-1; float sg=1;
  for(int k=0;k<3;k++){ if(fabsf(D[k])<1e-9f){ if(O[k]<lo[k]||O[k]>hi[k])return 0; continue; } float u=(lo[k]-O[k])/D[k],v=(hi[k]-O[k])/D[k],s=-1; if(u>v){float z=u;u=v;v=z;s=1;} if(u>t0){t0=u;k0=k;sg=s;} if(v<t1)t1=v; if(t0>t1)return 0; }
  if(k0<0)return 0; *t=t0; V ax[3]={a,b,c}; *n=mul(ax[k0],sg); *l=v3(O[0]+D[0]*t0,O[1]+D[1]*t0,O[2]+D[2]*t0); return 1; }
void render(const Maps*m,const float*P,int ow,int oh,float*out,float*zout,int y0,int y1,const float*P2,float*vout){ Cam C2=mkcam(P2); float sdx2=P2[SEALX]-P[SEALX];
  V cam=v3(P[CX],P[CY],P[CZ]),tg=v3(P[TX],P[TY],P[TZ]); V f=nrm(add(tg,mul(cam,-1))),up=v3(0,-1,0); // map y runs down
  V r=nrm(v3(f.y*up.z-f.z*up.y,f.z*up.x-f.x*up.z,f.x*up.y-f.y*up.x)); if(r.x<0)r=mul(r,-1); V u=v3(r.y*f.z-r.z*f.y,r.z*f.x-r.x*f.z,r.x*f.y-r.y*f.x); if(u.y>0)u=mul(u,-1);
  float th=tanf(P[FOV]*.5f); V sun=nrm(v3(P[SX],P[SY],P[SZ])); V sc=v3(P[SUNR],P[SUNG],P[SUNB]),am=v3(P[AMR],P[AMG],P[AMB]);
  float hmax=P[HMAX],R=P[SEALR],L=P[SEALL],cx=P[SEALX],cy=P[YTOP]; int seal=P[SEALON]>.5f; float capL=P[CAPL],Rc=R*1.035f; float focus=sqrtf(dt(add(tg,mul(cam,-1)),add(tg,mul(cam,-1))));
  float slh=sqrtf(sun.x*sun.x+sun.y*sun.y),sl=sun.z/slh,sdx=sun.x/slh,sdy=sun.y/slh; int lamp=P[LMR]+P[LMG]+P[LMB]>.001f;
  #pragma omp parallel for schedule(dynamic,6)
  for(int j=y0;j<y1;j++)for(int i=0;i<ow;i++){
    float sx=(2*(i+.5f)/ow-1)*th*ow/oh,sy=(1-2*(j+.5f)/oh)*th; V d=nrm(add(f,add(mul(r,sx),mul(u,sy)))); V col=v3(0,0,0); float tz=1e9f; int hit=0;
    // ---- the seal
    if(seal){ float a=d.x*d.x+d.z*d.z,ox=cam.x-cx,oz=cam.z-R; V n0,p; int part=0; float best=1e9f;
      for(int k=0;k<2;k++){ float RR=k?Rc:R; float b=ox*d.x+oz*d.z,c=ox*ox+oz*oz-RR*RR,D=b*b-a*c; if(D<=0)continue; float t=(-b-sqrtf(D))/a; if(t<=0||t>=best)continue; V q=add(cam,mul(d,t)); float yy=q.y-cy;
        if(!k&&fabsf(yy)<=L){best=t;p=q;part=1;} if(k&&fabsf(yy)>L&&fabsf(yy)<=L+capL){best=t;p=q;part=2;} }
      for(int s=-1;s<=1;s+=2){ float t=(cy+s*(L+capL)-cam.y)/d.y; if(t>0&&t<best&&d.y*s<0){V q=add(cam,mul(d,t)); float e=(q.x-cx)*(q.x-cx)+(q.z-R)*(q.z-R); if(e<Rc*Rc){best=t;p=q;part=3+(s>0);} } 
        t=(cy+s*L-cam.y)/d.y; if(t>0&&t<best&&d.y*s>0){V q=add(cam,mul(d,t)); float e=(q.x-cx)*(q.x-cx)+(q.z-R)*(q.z-R); if(e<Rc*Rc&&e>R*R){best=t;p=q;part=5+(s>0);} } }
      if(part&&p.z>-hmax){ hit=1; tz=best; V vv=mul(d,-1),n; V alb; float metal=0,rough=.16f,aoS=1,cav=0;
        float ph=atan2f(p.x-cx,-(p.z-R)); // 0 at the bottom, + ahead
        if(part==1){ float dm=hmax,D=0; V q=p; float phi=ph; int ns=14; float cosi=MX(fabsf(dt(d,v3((p.x-cx)/R,0,(p.z-R)/R))),.12f); float st=dm/cosi/ns,prev=0;
          for(int k=0;k<=ns;k++){ q=add(p,mul(d,st*k)); float rr=sqrtf((q.x-cx)*(q.x-cx)+(q.z-R)*(q.z-R)); phi=atan2f(q.x-cx,-(q.z-R)); float s=cx+R*phi,uu=pat(P,s,phi); D=MX(hp2(m,uu,q.y),0); if(R-rr>=D-.5f)break; prev=R-rr; }
          float s=cx+R*phi,uu=pat(P,s,phi); float e=MX(2.2f,best*2*th/oh*.9f); float gx=(hp2(m,uu+e,q.y)-hp2(m,uu-e,q.y))/(2*e),gy=(hp2(m,uu,q.y+e)-hp2(m,uu,q.y-e))/(2*e);
          V er=nrm(v3(q.x-cx,0,q.z-R)),et=v3(-er.z,0,er.x); /* direction of growing phi */ et=v3(cosf(phi),0,sinf(phi));
          gx=cl(gx,-2.2f,2.2f);gy=cl(gy,-2.2f,2.2f); n=nrm(add(er,add(mul(et,gx),v3(0,gy,0)))); if(dt(n,vv)<.03f)n=nrm(add(n,mul(vv,.05f-dt(n,vv))));
          cav=D/hmax; aoS=1-.55f*ss(.0f,.8f,cav); rough=.16f+.30f*ss(.01f,.12f,cav)+.12f*ss(.05f,.8f,sqrtf(gx*gx+gy*gy)); p=q;
          float tu=uu*.9f/P[KSC],tv=q.y*.9f/P[KSC]; alb=v3(tileb(m->LAP,m->lw,4,0,tu,tv),tileb(m->LAP,m->lw,4,1,tu,tv),tileb(m->LAP,m->lw,4,2,tu,tv)); alb=mul(had(alb,alb),.50f); metal=tileb(m->LAP,m->lw,4,3,tu,tv); 
        } else if(part==2){ V er=nrm(v3(p.x-cx,0,p.z-R)),et=v3(cosf(ph),0,sinf(ph)); float v=(fabsf(p.y-cy)-L)/capL,sg=p.y>cy?1:-1; float g=0,gp=0; 
          float ring=sinf(v*3.14159f*2*3); if(v<.30f||v>.70f) g=cosf((v<.30f?v/.30f:(v-.70f)/.30f)*3.14159f)*.75f; else { float s=(R*ph+cx-0)/ (capL*.40f*.8f); float fx=(s-floorf(s))*2-1,fy=(v-.5f)/.20f; float rr=fx*fx+fy*fy; if(rr<1){float z=sqrtf(1-rr)+.25f; g=-fy/z*.9f*-1*-1; gp=fx/z*.9f; g=fy/z*.9f; aoS=.75f+.25f*z;} else {aoS=.35f;} } (void)ring;
          n=nrm(add(er,add(mul(et,gp),v3(0,g*sg*(v<.30f||v>.70f?-1:1)*-1*-1,0)))); alb=v3(1.0f,.71f,.29f); metal=1; rough=.24f;
        } else { float sg=(part==3||part==5)?-1:1; if(part>=5)sg=-sg; float e=sqrtf((p.x-cx)*(p.x-cx)+(p.z-R)*(p.z-R))/Rc; float hole=e<.16f; V er=nrm(v3(p.x-cx,0,p.z-R)); float g= e>.86f?.6f*(e-.86f)/.14f: (e>.55f&&e<.62f?cosf((e-.55f)/.07f*3.14159f)*.8f:(e<.26f?-.7f*(1-(e-.16f)/.10f):0)); n=nrm(add(v3(0,sg,0),mul(er,g))); float an=atan2f(p.z-R,p.x-cx); 
          if(e>.28f&&e<.53f){ float k=cosf(an*6),b=(e-.28f)/.25f; float pet=ss(-.2f,.2f,k*1.2f-fabsf(b-.5f)*1.6f+.35f); V et=v3(-er.z,0,er.x); n=nrm(add(n,add(mul(et,sinf(an*6)*.45f*pet),mul(er,(b-.5f)*.9f*pet)))); aoS=.65f+.35f*pet; }
          n=nrm(add(n,mul(er,.10f*sinf(e*95)+.05f*sinf(e*211)+(e>.62f&&e<.86f?.16f*sinf((e-.62f)/.24f*18.85f):0)))); aoS*=.24f+.34f*e*e; alb=v3(.90f,.66f,.33f); metal=1; rough=.27f; if(hole){alb=v3(.02f,.02f,.03f);metal=0;aoS=.15f;} }
        // clay hides sun from the underside
        float low=ss(-.02f*R,.45f*R,p.z); V rf=add(d,mul(n,-2*dt(d,n))); float F; float nl=MX(dt(n,sun),0); float shs=1; if(part==1){ for(int k=1;k<9;k++){ float s2=k*4.5f; V q=add(p,mul(sun,s2)); float rr=sqrtf((q.x-cx)*(q.x-cx)+(q.z-R)*(q.z-R)); if(rr>R)break; float phi=atan2f(q.x-cx,-(q.z-R)),s=cx+R*phi,uu=pat(P,s,phi); float o=(rr-(R-MX(hp2(m,uu,q.y),0)))/(s2*.12f+1)+.6f; if(o<shs)shs=MX(o,0);} }
        if(lamp){} 
        float sp=ggx(n,vv,sun,rough,.06f,&F); V e1=env(P,nrm(rf),sun),bounce=mul(v3(.50f,.36f,.24f),(.5f-.5f*n.z)); V dif=add(mul(sc,nl*shs*(.35f+.65f*low)),mul(add(mul(am,.6f+.4f*n.z),had(bounce,sc)),aoS*(.4f+.6f*low)));
        float fr=.055f+.80f*p5_(dt(n,vv)); V dcol=add(had(alb,dif),add(mul(sc,sp*F*shs*1.1f),mul(e1,fr*aoS*1.15f)));
        V mcol=had(part==1?v3(1.0f,.74f,.34f):alb,add(mul(sc,ggx(n,vv,sun,rough,1,&F)*shs*.8f),mul(env(P,nrm(rf),sun),aoS*(.45f+.55f*low)*1.25f)));
        col=mixv(dcol,mcol,metal); 
        float gl=ss(0,.12f*R,p.z); col=mul(col,.35f+.65f*gl); 
        // clay can cover the lowest part
      } }
    // ---- the reed the scribe writes with
    float rcov=0,rt=1e9f; V rcol=v3(0,0,0); if(P[STON]>.5f){ float bt; V bn,bl; V dq=d; int hq=0; for(int q=0;q<5;q++){ float ox_=q==4?0:(q&1?.3f:-.3f),oy_=q==4?0:(q&2?.3f:-.3f); float sx_=(2*(i+.5f+ox_)/ow-1)*th*ow/oh,sy_=(1-2*(j+.5f+oy_)/oh)*th; V d_=nrm(add(f,add(mul(r,sx_),mul(u,sy_)))); float t_; V n_,l_; if(reed(P,cam,d_,&t_,&n_,&l_)){ if(q<4)rcov+=.25f; if(!hq||q==4){hq=1;dq=d_;bt=t_;bn=n_;bl=l_;} } } if(hq&&bt<tz){ rt=bt; V vv=mul(dq,-1); float K=P[KSC],w=P[SHW]; V p=add(cam,mul(d,bt)); float fb=tilef(m->GR,m->gw,bl.x*.10f/K+40,(bl.y+bl.z)*2.6f/K),fc=tilef(m->GR,m->gw,bl.x*.03f/K+400,(bl.y-bl.z)*1.1f/K); float al1=1+.10f*fb+.07f*fc; V al=mul(v3(.40f,.285f,.145f),al1*al1);
        float wetk=1-ss(.6f*w,1.9f*w+.35f*w*fc,bl.x); al=mixv(al,v3(.235f,.150f,.085f),wetk*.85f); V n=nrm(add(bn,mul(nrm(v3(P[SAY],-P[SAX],.01f)),.10f*fb))); if(bl.x<1e-2f*w)n=bn;
        float nl=MX(dt(n,sun),0),F,sp=ggx(n,vv,sun,.42f,.05f,&F); float lo=ss(-.2f*w,3.2f*w,p.z-.04f*m->hpk*1400); V E=add(mul(sc,nl),mul(add(mul(am,.6f+.4f*n.z),mul(v3(P[HZR],P[HZG],P[HZB]),.35f*MX(-dt(n,v3(d.x,d.y,0)),0))),.45f+.55f*lo)); E=add(E,mul(had(sc,v3(.60f,.46f,.33f)),.16f*(.5f-.5f*n.z)));
        V keep=col; (void)keep; col=add(had(al,E),mul(sc,sp*F*(.5f+.8f*wetk))); V rf=add(d,mul(n,-2*dt(d,n))); col=add(col,mul(env(P,nrm(rf),sun),(.03f+.25f*p5_(dt(n,vv)))*lo)); rcol=col; col=keep; } else rcov=0; }
    // ---- the clay
    { float t0=(hmax-cam.z)/d.z; V p=add(cam,mul(d,t0)); float lat=sqrtf(d.x*d.x+d.y*d.y)/-d.z; float span=hmax-P[FLO]+40; int N=MX(10,MN((int)(64*P[KSC]),(int)(span*lat/3.0f)+8)); float dz=span/N; V st=mul(d,dz/-d.z); float pd=p.z-hgt(m,p.x,p.y); float tt=t0,ts=dz/-d.z; int k; float dd=pd; V pp=p;
      for(k=0;k<N;k++){ pp=p; pd=dd; p=add(p,st); tt+=ts; dd=p.z-hgt(m,p.x,p.y); if(dd<=0)break; if(tt>tz&&hit)break; }
      if(!(hit&&tt>tz&&dd>0)){ float a=0,b=1; if(dd<=0){ float w=pd/(pd-dd+1e-6f); for(int q=0;q<4;q++){ V mm=add(pp,mul(st,w)); float e=mm.z-hgt(m,mm.x,mm.y); if(e>0){a=w;pd=e;}else{b=w;dd=e;} w=a+(b-a)*pd/(pd-dd+1e-6f); w=cl(w,a,b);} p=add(pp,mul(st,w)); tt+=ts*(w-1); }
       if(tt<tz){ tz=tt; hit=2; float x=p.x,y=p.y,h=hgt(m,x,y); int in=x>1&&y>1&&x<m->W-2&&y<m->h-2; float fp=MX(1.f,tz*2*th/oh*.75f); float gx=(hgt(m,x+fp,y)-hgt(m,x-fp,y))/(2*fp),gy=(hgt(m,x,y+fp)-hgt(m,x,y-fp))/(2*fp);
        int tab= !in || h<m->table*.55f; float ink=in?bilb(m->INK,m->W,m->h,1,0,x,y):0; float gfade=cl(1.6f-fp,0,1);
        if(!tab&&gfade>0){ float gk=2.3f/P[KSC],q=.165f*gfade; gx+=q*(tilef(m->GR,m->gw,x*gk+2,y*gk)-tilef(m->GR,m->gw,x*gk-2,y*gk)); gy+=q*(tilef(m->GR,m->gw,x*gk,y*gk+2)-tilef(m->GR,m->gw,x*gk,y*gk-2)); if(P[KSC]>1.5f){ float g2=1.7f; q=.075f*gfade; gx+=q*(tilef(m->GR,m->gw,x*g2+302,y*g2)-tilef(m->GR,m->gw,x*g2+298,y*g2)); gy+=q*(tilef(m->GR,m->gw,x*g2+300,y*g2+2)-tilef(m->GR,m->gw,x*g2+300,y*g2-2)); } }
        V n=nrm(v3(-gx,-gy,1)),vv=mul(d,-1); V al; float wet,gold=0,stone=0; if(tab){ float g=tileb(m->MATC,m->mw,1,0,x/P[KSC],y/P[KSC]); al=v3(.23f*g,.165f*g,.098f*g); wet=.15f; } else { float ax=x*.5f,ay=y*.5f; al=v3(bilb(m->ALB,m->W,m->h,3,0,x,y),bilb(m->ALB,m->W,m->h,3,1,x,y),bilb(m->ALB,m->W,m->h,3,2,x,y)); al=had(al,al); wet=P[WETK]*bilb(m->WET,m->W/2,m->h/2,1,0,ax,ay); al=mul(al,1-.38f*wet); if(x>P[INKX]&&in){ gold=bilb(m->GLD,m->W,m->h,1,0,x,y); float tu=x*1.1f/P[KSC],tv=y*1.1f/P[KSC]; V lp=v3(tileb(m->LAP,m->lw,4,0,tu,tv),tileb(m->LAP,m->lw,4,1,tu,tv),tileb(m->LAP,m->lw,4,2,tu,tv)); lp=mul(had(lp,lp),1.5f); al=mixv(al,lp,ink); stone=ink; } else al=mixv(al,v3(.030f,.020f,.014f),ink*.92f); }
        float ao=in?bilb(m->AO,m->W/2,m->h/2,1,0,x*.5f,y*.5f):1; if(tab&&!in)ao=1;
        // sun shadow
        float nl=dt(n,sun),vis=1; if(nl>0){ float s=1.3f,sb0=0,wd=0; for(int k=0;k<72;k++){ float rz=h+1.1f+s*sl; if(rz>hmax)break; float q=(rz-hgt(m,x+sdx*s,y+sdy*s))/(s*P[SOFT]+.85f); float dl=s*.058f+.8f; if(q<vis){vis=q; sb0=s; wd=dl; if(vis<=0){vis=0;break;}} s+=dl; }
            if(vis>0&&sb0>0)for(int k=0;k<4&&vis>0;k++){ wd*=.5f; for(int j=-1;j<2;j+=2){ float s2=MX(sb0+j*wd,1.f),q=(h+1.1f+s2*sl-hgt(m,x+sdx*s2,y+sdy*s2))/(s2*P[SOFT]+.85f); if(q<vis){vis=MX(q,0);sb0=s2;break;} } }   // close in on the highest point between two steps
            vis=ss(0,1,vis); }
        float so=1,sb=0; if(seal){ float px=x-cx,pz=h-R; float l2=sun.x*sun.x+sun.z*sun.z,s=-(px*sun.x+pz*sun.z)/l2; float ds=sqrtf(px*px+pz*pz); if(s>0){ float qx=px+s*sun.x,qz=pz+s*sun.z,dm=sqrtf(qx*qx+qz*qz),yy=fabsf(y+s*sun.y-cy); float pen=s*P[SOFT]*.9f+2; float o=ss(-pen,pen,dm-R)+0; float oy=ss(-pen,pen,yy-(L+capL)); so=MX(o,oy); }
          float ey=1-ss(L*.96f,L*1.25f,fabsf(y-cy)); float gap=MX(ds-R,0)/R; sb=ey*exp(-gap*2.6f); ao*=1-.88f*sb; }
        if(P[STON]>.5f){ V a_,b_,c_,o_; reedaxes(P,&a_,&b_,&c_,&o_); float occ=0; V pp0=v3(x,y,h+1); for(int k=0;k<6;k++){ float an=k*1.0472f+.3f,rr_=.035f*(k%2?1:.5f); V sd=nrm(v3(sun.x+rr_*cosf(an),sun.y+rr_*sinf(an),sun.z+rr_*.6f*sinf(an*2))); float t_; V n_,l_; occ+=reed(P,pp0,sd,&t_,&n_,&l_); } so*=1-occ/6; V q_=add(pp0,mul(o_,-1)); float al_=MX(dt(q_,a_),0); V e_=add(q_,mul(a_,-al_)); float ds_=sqrtf(dt(e_,e_))/P[SHW]; ao*=1-.55f*expf(-MX(ds_-1,0)*.9f); }
        float gb=1; if(P[GOBO]!=0){ float hx=x/P[KSC],hy=y/P[KSC]; float T=P[GT]; if(P[GOBO]>0){ float a1=tileb(m->G1,m->g1w,1,0,hx*.55f+18*sinf(T*.8f),hy*.55f+10*sinf(T*1.1f+1)),a2=tileb(m->G1,m->g1w,1,0,hx*.83f+300+26*sinf(T*.6f+2),hy*.83f+130+12*sinf(T*.9f)); gb=1-P[GOBO]*(1-a1*a2); } else { float a1=tileb(m->G2,m->g1w,1,0,hx*.62f+T*42,hy*.62f+T*20),a2=tileb(m->G2,m->g1w,1,0,hx*.70f-T*36+200,hy*.70f+T*26+90); float c=MN(a1,a2); float dp=.18f+.82f*ss(P[YTOP]+.02f*P[SEALL],P[YTOP]+.26f*P[SEALL],y); gb=1-P[GOBO]*dp*(3.6f*c*c-.42f); } }
        float s=vis*so*gb; float nv=MX(dt(n,vv),.05f),nlc=MX(nl,0); float sig=.40f; float A=1-.5f*sig/(sig+.33f),B=.45f*sig/(sig+.09f); float cs=dt(vv,sun)-nv*nlc; float on=A+B*(cs>0?cs/MX(nv,nlc):cs); // rough clay
        V E=mul(sc,nlc*s*MX(on,.2f)); 
        if(lamp){ V lv=v3(P[LAMPX]-x,P[LAMPY]-y,P[LAMPZ]-h); float ld=sqrtf(dt(lv,lv)); lv=mul(lv,1/ld); float lh=sqrtf(lv.x*lv.x+lv.y*lv.y),lsl=lv.z/lh,lnl=dt(n,lv),lvv=1; if(lnl>0){float q=2; for(int k=0;k<20;k++){ float rz=h+.4f+q*lsl; if(rz>hmax)break; float o=(rz-hgt(m,x+lv.x/lh*q,y+lv.y/lh*q))/(q*.12f+.6f); if(o<lvv){lvv=o;if(lvv<=0){lvv=0;break;}} q=q*1.26f+1;} float fall=P[LAMPZ]*2.2f; fall=fall*fall/(ld*ld+fall*fall*.35f); E=add(E,mul(v3(P[LMR],P[LMG],P[LMB]),lnl*lvv*fall)); } }
        V fd=nrm(v3(-sun.x*1.1f+.25f,-.30f,.50f)); float fl=MX(dt(n,fd)+.15f,0)/1.15f; float up2=.62f+.38f*n.z; V amb=had(am,v3(powf(ao,.92f),ao,powf(ao,1.07f))); amb=mul(amb,up2); V bn=mul(had(sc,v3(.60f,.46f,.33f)),.085f*(1.25f-n.z)*(.35f+.65f*ao)+.022f*ao); E=add(E,add(amb,bn)); E=add(E,mul(v3(P[HZR],P[HZG],P[HZB]),.30f*fl*fl*ao*ao)); if(seal)E=add(E,mul(v3(.004f,.010f,.05f),sb*2*(sc.x)));
        V c=had(al,E); float F; float ro=.62f-.24f*wet; float sp=ggx(n,vv,sun,ro,.04f,&F); c=add(c,mul(sc,sp*F*s*(.25f+1.4f*wet))); V rf=add(d,mul(n,-2*dt(d,n))); float fr=.03f+.35f*p5_(nv); if(rf.z>0)c=add(c,mul(mixv(v3(P[HZR],P[HZG],P[HZB]),am,rf.z),fr*wet*ao*.9f));
        if(stone>.02f||gold>.02f){ V e1=env(P,nrm(rf),sun); float F2,s1=ggx(n,vv,sun,.22f,.06f,&F2); c=add(c,mul(add(mul(sc,s1*F2*s),mul(e1,.06f+.6f*p5_(nv))),stone)); V g=had(v3(1.0f,.71f,.29f),add(mul(sc,ggx(n,vv,sun,.30f,1,&F2)*s*.9f),mul(e1,.75f*ao))); g=add(g,mul(had(v3(.9f,.6f,.22f),sc),.10f*s*nlc)); c=mixv(c,g,gold); }
        col=c; } } }
    if(rcov>0&&rt<tz){ col=mixv(col,rcol,rcov); if(rcov>.45f){tz=rt;hit=3;} }
    float fg=P[FOGK]*ss(focus*1.05f,focus*1.9f,tz); col=mixv(col,mul(v3(P[HZR],P[HZG],P[HZB]),.25f),fg);
    float*o=out+3*(j*(long)ow+i); o[0]=col.x;o[1]=col.y;o[2]=col.z; zout[j*(long)ow+i]=tz;
    { V w=add(cam,mul(d,tz<1e8f?tz:focus)); if(hit==3)w=add(w,v3(P2[STX]-P[STX],P2[STY]-P[STY],P2[STZ]-P[STZ])); if(hit==1){ /* the stone turns as it travels */ float a=sdx2/R,ca=cosf(a),sa=sinf(a),qx=w.x-cx,qz=w.z-R; w.x=cx+sdx2+qx*ca+qz*sa; w.z=R-qx*sa+qz*ca; } V q=add(w,mul(C2.c,-1)); float zz=dt(q,C2.f),X=(dt(q,C2.r)/(zz*C2.th*ow/oh)+1)*.5f*ow,Y=(1-dt(q,C2.u)/(zz*C2.th))*.5f*oh; float*v=vout+2*(j*(long)ow+i); v[0]=X-(i+.5f);v[1]=Y-(j+.5f); } } }
// depth of field on a linear image: disc gather, coc in pixels from depth
void dof(const float*in,const float*z,int w,int h,float focus,float k,float maxc,float*out){
  int N=maxc>14?64:40; float ox[64],oy[64]; for(int i=0;i<N;i++){float r=sqrtf((i+.5f)/N),a=i*2.39996f;ox[i]=r*cosf(a);oy[i]=r*sinf(a);}
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){ long q=y*(long)w+x; float c=MN(fabsf(1-focus/z[q])*k,maxc); // neighbours in front may spread over us
    float r=c; { static const int s[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,1},{1,-1},{-1,-1}}; for(int t=0;t<8;t++){int X=cl(x+s[t][0]*maxc*.6f,0,w-1),Y=cl(y+s[t][1]*maxc*.6f,0,h-1); float zz=z[Y*(long)w+X]; if(zz<z[q]*.985f){float cc=MN(fabsf(1-focus/zz)*k,maxc); if(cc>r)r=cc;}} }
    if(r<.6f){memcpy(out+3*q,in+3*q,12);continue;}
    float R=0,G=0,B=0,W=0; for(int t=0;t<N;t++){ int X=cl(x+ox[t]*r+.5f,0,w-1),Y=cl(y+oy[t]*r+.5f,0,h-1); long s=Y*(long)w+X; float cs=MN(fabsf(1-focus/z[s])*k,maxc),dd=sqrtf(ox[t]*ox[t]+oy[t]*oy[t])*r; if(z[s]>z[q]) cs=MN(cs,c*1.0f+.0f>cs?cs:MX(c,.6f)); float ww=cl(cs-dd+1.2f,0,1)+.002f; R+=in[3*s]*ww;G+=in[3*s+1]*ww;B+=in[3*s+2]*ww;W+=ww; }
    out[3*q]=R/W;out[3*q+1]=G/W;out[3*q+2]=B/W; } }
// shutter blur along each point's own path across the frame
void mblur(const float*in,const float*v,int w,int h,float*out){
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){ long q=y*(long)w+x; float vx=v[2*q],vy=v[2*q+1],L=sqrtf(vx*vx+vy*vy); if(L<.7f){memcpy(out+3*q,in+3*q,12);continue;} if(L>60){vx*=60/L;vy*=60/L;L=60;}
    int n=MN(24,(int)(L*.8f)+3); float R=0,G=0,B=0,W=0; uint32_t hs=(uint32_t)(x*374761393u+y*668265263u); hs=(hs^(hs>>13))*1274126177u; float jt=((hs>>16)&255)/255.f; for(int i=0;i<n;i++){ float t=(i+jt)/n-.5f; int X=cl(x+vx*t+.5f,0,w-1),Y=cl(y+vy*t+.5f,0,h-1); long s=Y*(long)w+X; float a=v[2*s]-vx,b=v[2*s+1]-vy,k=1/(1+(a*a+b*b)*2.0f/(L+.5f)); R+=in[3*s]*k;G+=in[3*s+1]*k;B+=in[3*s+2]*k;W+=k; } out[3*q]=R/W;out[3*q+1]=G/W;out[3*q+2]=B/W; } }
// the same, but a fast thing also smears over the still ground beside it (largest movement near by, by tiles)
void mblur2(const float*in,const float*v,const float*z,int w,int h,float*out){
  const int T=24; int tw=(w+T-1)/T,th_=(h+T-1)/T; float*A=(float*)calloc(tw*th_*2,4),*B=(float*)calloc(tw*th_*2,4);
  for(int y=0;y<h;y+=2)for(int x=0;x<w;x+=2){ const float*p=v+2*(y*(long)w+x); float*a=A+2*((y/T)*tw+x/T); if(p[0]*p[0]+p[1]*p[1]>a[0]*a[0]+a[1]*a[1]){a[0]=p[0];a[1]=p[1];} }
  for(int y=0;y<th_;y++)for(int x=0;x<tw;x++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){ int X=x+i,Y=y+j; if(X<0||Y<0||X>=tw||Y>=th_)continue; float*a=A+2*(Y*tw+X),*b=B+2*(y*tw+x); if(a[0]*a[0]+a[1]*a[1]>b[0]*b[0]+b[1]*b[1]){b[0]=a[0];b[1]=a[1];} }
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){ long q=y*(long)w+x; const float*b=B+2*((y/T)*tw+x/T); float vx=b[0],vy=b[1],L=sqrtf(vx*vx+vy*vy); if(L<.7f){memcpy(out+3*q,in+3*q,12);continue;} if(L>46){vx*=46/L;vy*=46/L;L=46;}
    float Lq=MX(sqrtf(v[2*q]*v[2*q]+v[2*q+1]*v[2*q+1]),.5f); int n=MN(28,(int)(L*.8f)+3); uint32_t hs=(uint32_t)(x*374761393u+y*668265263u); hs=(hs^(hs>>13))*1274126177u; float jt=((hs>>16)&255)/255.f;
    float W=1/Lq*L/n*.5f+1e-4f,R=in[3*q]*W,G=in[3*q+1]*W,Bl=in[3*q+2]*W;
    for(int i=0;i<n;i++){ float t=(i+jt)/n-.5f; int X=cl(x+vx*t+.5f,0,w-1),Y=cl(y+vy*t+.5f,0,h-1); long s=Y*(long)w+X; float d=fabsf(t)*L*2,Ls=MX(sqrtf(v[2*s]*v[2*s]+v[2*s+1]*v[2*s+1]),.5f); float f=cl((z[q]-z[s])/(z[q]*.004f)*.5f+.5f,0,1); float m=MN(Ls,Lq);
      float k=f*cl(1-d/Ls,0,1)/Ls*L+(1-f)*cl(1-d/Lq,0,1)/Lq*L+(d<m?2.f:cl(1-(d-m)/(.2f*m+1),0,1)*2); k*=1.f/n; R+=in[3*s]*k;G+=in[3*s+1]*k;Bl+=in[3*s+2]*k;W+=k; }
    out[3*q]=R/W;out[3*q+1]=G/W;out[3*q+2]=Bl/W; }
  free(A);free(B); }
static inline float fil(float x){ x=MX(x,0); return (x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f); }
// bloom, vignette, tone, grain -> rgb8
void finish(const float*in,const float*bl,int w,int h,float ex,float bk,float vig,float grain,uint32_t seed,const float*lift,uint8_t*out){
  #pragma omp parallel for schedule(static)
  for(int y=0;y<h;y++){ uint32_t s=seed*747796405u+y*2891336453u+1; for(int x=0;x<w;x++){ long q=3*(y*(long)w+x); float u=(x+.5f)/w*2-1,v=(y+.5f)/h*2-1; float vg=1-vig*ss(.45f,1.9f,u*u*.85f+v*v*.9f); 
     s^=s<<13;s^=s>>17;s^=s<<5; float g=((s&0xffff)/65535.f-.5f); s^=s<<13;s^=s>>17;s^=s<<5; g+=((s&0xffff)/65535.f-.5f);
     float pp[3],lu=0; for(int c=0;c<3;c++){ float a=(in[q+c]*(1-bk)+bl[q+c]*bk)*ex*vg; a=fil(a); pp[c]=powf(cl(a,0,1),1/2.2f);} lu=.3f*pp[0]+.59f*pp[1]+.11f*pp[2]; for(int c=0;c<3;c++){ float a=lu+(pp[c]-lu)*1.14f; a=cl(a,0,1); float sc2=a*a*(3-2*a); a=a*.62f+sc2*.38f; a=a+lift[c]*(1-a)*(1-a); a+=g*grain*(1.1f-a); out[q+c]=(uint8_t)(cl(a,0,1)*255+.5f);} } } }
