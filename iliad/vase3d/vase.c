// The 3D vase: clay, glaze, added red and white, light, shadow, floor and reflection. Called by vase.py. (From Iliad intro source: r.c)
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef struct{float x,y,z;}V3;
#define PI 3.14159265f
static inline V3 v(float x,float y,float z){V3 r={x,y,z};return r;}
static inline V3 add(V3 a,V3 b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V3 sub(V3 a,V3 b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V3 mul(V3 a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline float dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V3 cross(V3 a,V3 b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static inline V3 nrm(V3 a){return mul(a,1/sqrtf(dot(a,a)+1e-20f));}
static inline float cl(float x){return x<0?0:x>1?1:x;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);} static inline float mix(float a,float b,float t){return a+(b-a)*t;}
static inline float mn(float a,float b){return a<b?a:b;} static inline float mx(float a,float b){return a>b?a:b;}
typedef struct{int w,h,ch,lv;uint8_t*p[8];int W[8],H[8];}Tex;
static Tex S,D,N,M;         // static decoration, dynamic frieze, surface detail; where the frieze is gold leaf, silver or bronze
static void mk(Tex*t,uint8_t*src,int w,int h,int ch,int lv){ for(int i=1;i<t->lv;i++)free(t->p[i]); t->ch=ch;t->lv=lv;t->p[0]=src;t->W[0]=w;t->H[0]=h;
 for(int l=1;l<lv;l++){int a=t->W[l-1],b=t->H[l-1],c=a/2,d=b/2;uint8_t*o=malloc((size_t)c*d*ch),*s=t->p[l-1];t->W[l]=c;t->H[l]=d;t->p[l]=o;
 #pragma omp parallel for
 for(int y=0;y<d;y++)for(int x=0;x<c;x++)for(int k=0;k<ch;k++){size_t q=((size_t)2*y*a+2*x)*ch+k;o[((size_t)y*c+x)*ch+k]=(s[q]+s[q+ch]+s[q+(size_t)a*ch]+s[q+(size_t)a*ch+ch]+2)>>2;}}}
void set_static(uint8_t*p,int w,int h){mk(&S,p,w,h,3,6);} void set_detail(uint8_t*p,int w,int h){mk(&N,p,w,h,4,6);} void set_dyn(uint8_t*p,int w,int h,int ch){mk(&D,p,w,h,ch,4);}
static int gilt=0;void set_gild(uint8_t*p,int w,int h,int ch){gilt=w>0;if(gilt)mk(&M,p,w,h,ch,4);}      // (channels 2 and 3: which way the beaten metal faces, see emboss in vase.py; a fifth, only when there is any: bronze)
// ---- places round the vase: each has its own clay (pal 0: the camp's); night: the colours change about
typedef struct{float lo,hi;int night,pal;}Zone;static Zone Z[8];static int nZ=0;
typedef struct{float SL[4][4],LK[4][3],clay[3],red[3],white[3],PT[4][3];}Pal;static Pal PL[4];
static float *FR=0,*FW=0;static int nF=0;static float F0,F1;      // the brushed front of the night: its u, and the u to which it is still wet, for every v from F0 on in steps of F1
void set_zones(const float*z,int n){nZ=n;for(int i=0;i<n;i++){Z[i].lo=z[i*4];Z[i].hi=z[i*4+1];Z[i].night=(int)z[i*4+2];Z[i].pal=(int)z[i*4+3];}}
void set_palette(int i,const float*p){memcpy(&PL[i],p,sizeof(Pal));}
void set_front(float*a,float*b,int n,float from,float step){FR=a;FW=b;nF=n;F0=from;F1=step;}
static float BL[2]={0,0};void set_blank(float lo,float hi){BL[0]=lo;BL[1]=hi;}      // from u to u the shoulder has no ornament: a scene has its own picture there
static inline float at_v(const float*a,float v){float x=(v-F0)/F1;if(x<0)x=0;if(x>nF-1.001f)x=nF-1.001f;int i=(int)x;return a[i]+(a[i+1]-a[i])*(x-i);}
static inline void bil(const Tex*t,int l,float u,float w,int wrapy,float*o){int W=t->W[l],H=t->H[l],c=t->ch;float x=u*W-.5f,y=w*H-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=((xi%W)+W)%W,x1=x0+1==W?0:x0+1,y0,y1;
 if(wrapy){y0=((yi%H)+H)%H;y1=y0+1==H?0:y0+1;}else{y0=yi<0?0:yi>H-1?H-1:yi;y1=yi+1<0?0:yi+1>H-1?H-1:yi+1;}
 const uint8_t*a=t->p[l]+((size_t)y0*W+x0)*c,*b=t->p[l]+((size_t)y0*W+x1)*c,*d=t->p[l]+((size_t)y1*W+x0)*c,*e=t->p[l]+((size_t)y1*W+x1)*c;
 for(int k=0;k<c;k++)o[k]=((a[k]*(1-fx)+b[k]*fx)*(1-fy)+(d[k]*(1-fx)+e[k]*fx)*fy)*(1/255.f);}
static inline void tri(const Tex*t,float lod,float u,float w,int wy,float*o){lod=lod<0?0:lod>t->lv-1.001f?t->lv-1.001f:lod;int l=(int)lod;float f=lod-l;bil(t,l,u,w,wy,o);if(f>.02f){float q[5];bil(t,l+1,u,w,wy,q);for(int k=0;k<t->ch;k++)o[k]=mix(o[k],q[k],f);}}
// ---- geometry
static int np_;static float *PY,*PR,*PV,*PNR,*PNY,*PAO; 
static V3 *hv,*hn;static float*hs;static int*hi;static int nhv,nht;   // handles in vase space
#define SEG 720
void set_profile(float*a,int n){np_=n;PY=malloc(n*4);PR=malloc(n*4);PV=malloc(n*4);PNR=malloc(n*4);PNY=malloc(n*4);PAO=malloc(n*4);for(int i=0;i<n;i++){PY[i]=a[i*6];PR[i]=a[i*6+1];PV[i]=a[i*6+2];PNR[i]=a[i*6+3];PNY[i]=a[i*6+4];PAO[i]=a[i*6+5];}}
void set_handles(float*vtx,int n,int*idx,int t){nhv=n;nht=t;hv=malloc(n*sizeof(V3));hn=malloc(n*sizeof(V3));hs=malloc(n*4);hi=malloc(t*12);for(int i=0;i<n;i++){hv[i]=v(vtx[i*7],vtx[i*7+1],vtx[i*7+2]);hn[i]=v(vtx[i*7+3],vtx[i*7+4],vtx[i*7+5]);hs[i]=vtx[i*7+6];}memcpy(hi,idx,t*12);}
typedef struct{V3 c,r,u,f;float F,ox,oy;int w,h;}Cam;
typedef struct{float iz;float s;V3 n;uint8_t id;}G;   // id 1 body, 2 handle
typedef struct{float x,y,iz;float s;V3 n;}P;
static void rast(G*g,int W,int H,int y0,int y1,const P*a,const P*b,const P*c,int id){
 float mnx=mn(a->x,mn(b->x,c->x)),mxx=mx(a->x,mx(b->x,c->x)),mny=mn(a->y,mn(b->y,c->y)),mxy=mx(a->y,mx(b->y,c->y));
 int X0=(int)ceilf(mnx-.5f),X1=(int)floorf(mxx-.5f),Y0=(int)ceilf(mny-.5f),Y1=(int)floorf(mxy-.5f);if(X0<0)X0=0;if(Y0<y0)Y0=y0;if(X1>W-1)X1=W-1;if(Y1>y1-1)Y1=y1-1;if(X0>X1||Y0>Y1)return;
 float ar=(b->x-a->x)*(c->y-a->y)-(c->x-a->x)*(b->y-a->y);if(fabsf(ar)<1e-9f)return;float ia=1/ar;
 for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){float px=x+.5f,py=y+.5f;float wb=((px-a->x)*(c->y-a->y)-(c->x-a->x)*(py-a->y))*ia,wc=((b->x-a->x)*(py-a->y)-(px-a->x)*(b->y-a->y))*ia,wa=1-wb-wc;if(wa<-1e-5f||wb<-1e-5f||wc<-1e-5f)continue;
  float iz=wa*a->iz+wb*b->iz+wc*c->iz;G*q=g+(size_t)y*W+x;if(iz<=q->iz)continue;float z=1/iz,A=wa*a->iz*z,B=wb*b->iz*z,Cc=wc*c->iz*z;q->iz=iz;q->id=id;q->s=A*a->s+B*b->s+Cc*c->s;q->n=add(add(mul(a->n,A),mul(b->n,B)),mul(c->n,Cc));}}
static P proj(const Cam*c,V3 p){V3 d=sub(p,c->c);float z=dot(d,c->f);P o;o.iz=z>1?1/z:0;o.x=c->ox+c->F*dot(d,c->r)*o.iz;o.y=c->oy-c->F*dot(d,c->u)*o.iz;return o;}
#define FLY (-1790.f)
static void geom(const Cam*c,G*g,float ang,int mir){int W=c->w,H=c->h;memset(g,0,(size_t)W*H*sizeof(G));static P*bp=0,*hp=0;static float cs[SEG+1],sn[SEG+1];if(!bp){bp=malloc(np_*(SEG+1)*sizeof(P));hp=malloc(nhv*sizeof(P));for(int j=0;j<=SEG;j++){cs[j]=cosf(2*PI*j/SEG);sn[j]=sinf(2*PI*j/SEG);}}
 #pragma omp parallel for
 for(int i=0;i<np_;i++)for(int j=0;j<=SEG;j++){float Y=-PY[i];if(mir)Y=2*FLY-Y;P p=proj(c,v(PR[i]*sn[j],Y,PR[i]*cs[j]));p.s=i;p.n=v(0,0,0);bp[i*(SEG+1)+j]=p;}
 float ca=cosf(ang),sa=sinf(ang);
 for(int i=0;i<nhv;i++){V3 q=hv[i],m=hn[i];V3 a=v(q.x*ca-q.z*sa,q.y,q.z*ca+q.x*sa),n=v(m.x*ca-m.z*sa,m.y,m.z*ca+m.x*sa);if(mir)a.y=2*FLY-a.y;P p=proj(c,a);p.s=hs[i];p.n=n;hp[i]=p;}
 #pragma omp parallel
 {int k=omp_get_thread_num(),n=omp_get_num_threads();
  #pragma omp for schedule(dynamic,1)
  for(int b=0;b<16;b++){int y0=H*b/16,y1=H*(b+1)/16;
   for(int i=0;i+1<np_;i++){P*a=bp+i*(SEG+1),*d=a+SEG+1;for(int j=0;j<SEG;j++){if(!(a[j].iz>0&&d[j].iz>0))continue;float lo=mn(mn(a[j].y,a[j+1].y),mn(d[j].y,d[j+1].y)),hi_=mx(mx(a[j].y,a[j+1].y),mx(d[j].y,d[j+1].y));if(hi_<y0||lo>y1)continue;rast(g,W,H,y0,y1,a+j,a+j+1,d+j,1);rast(g,W,H,y0,y1,a+j+1,d+j+1,d+j,1);}}
   for(int t=0;t<nht;t++)rast(g,W,H,y0,y1,hp+hi[t*3],hp+hi[t*3+1],hp+hi[t*3+2],2);}}}
// ---- shadow map from the key light
#define SM 1536
static float*sm;static V3 Lk,Lr,Lu;static const float SR=2100;
static V3 KEY={-.62f,.46f,.64f};
static void shadow(float ang){static float last=1e9f;if(fabsf(ang-last)<.0015f)return;last=ang;if(!sm)sm=malloc(SM*SM*4);static G*g=0;if(!g)g=malloc(SM*SM*sizeof(G));Lk=nrm(KEY);Lr=nrm(cross(v(0,1,0),Lk));Lu=cross(Lk,Lr);Cam c;c.f=mul(Lk,-1);c.r=Lr;c.u=Lu;c.c=add(mul(Lk,60000),v(0,-300,0));c.F=60000.f*SM/2/SR;c.ox=c.oy=SM/2;c.w=c.h=SM;geom(&c,g,ang,0);
 for(int i=0;i<SM*SM;i++)sm[i]=g[i].iz>0?60000-1/g[i].iz:-1e9f;}
static const float PO[16][2]={{-.94f,-.4f},{.95f,-.77f},{-.09f,-.93f},{.34f,.29f},{-.91f,.46f},{-.81f,-.88f},{-.38f,.28f},{.97f,.76f},{.44f,-.97f},{.54f,-.47f},{-.26f,-.42f},{.79f,.19f},{-.24f,1.f},{-.81f,.91f},{.2f,.79f},{.14f,-.14f}};
static float shade_sm(V3 p,V3 n,float rad,float rn){p=add(p,mul(n,14));V3 d=sub(p,v(0,-300,0));float x=(dot(d,Lr)/SR*.5f+.5f)*SM,y=(.5f-dot(d,Lu)/SR*.5f)*SM,z=dot(d,Lk);float a=rn*6.2832f,ca=cosf(a),sa=sinf(a),k=rad/SR*.5f*SM,s=0;for(int i=0;i<16;i++){float ox=(PO[i][0]*ca-PO[i][1]*sa)*k,oy=(PO[i][0]*sa+PO[i][1]*ca)*k;int xi=(int)(x+ox),yi=(int)(y+oy);if(xi<0||yi<0||xi>=SM||yi>=SM){s+=1;continue;}s+=1-ss(6,26,sm[yi*SM+xi]-z);}return s/16;}
// ---- studio lights as soft panels seen in reflection
static float panel(V3 d,V3 c,V3 t,V3 b,float w,float h,float s){float k=dot(d,c);if(k<=.02f)return 0;float x=fabsf(dot(d,t)/k),y=fabsf(dot(d,b)/k);return (1-ss(w-s,w+s,x))*(1-ss(h-s,h+s,y));}
static V3 env(V3 d,float ro,float I){static V3 c1,t1,b1,c2,t2,b2,c3,t3,b3;static int in=0;if(!in){V3 up=v(0,1,0);c1=nrm(v(-.95f,.30f,.22f));t1=nrm(cross(up,c1));b1=cross(c1,t1);c2=nrm(v(.93f,.12f,-.10f));t2=nrm(cross(up,c2));b2=cross(c2,t2);c3=nrm(v(.1f,1,.25f));t3=nrm(cross(v(0,0,1),c3));b3=cross(c3,t3);in=1;}
 float a=panel(d,c1,t1,b1,.30f,.95f,.05f+ro)*3.0f*I,b=panel(d,c2,t2,b2,.13f,1.5f,.04f+ro)*2.1f*I,c=panel(d,c3,t3,b3,.6f,.35f,.1f+ro)*1.1f;V3 q0=sub(d,v(-.42f,.34f,.84f));float g=.035f+.05f*cl(d.y*.5f+.5f)+.34f*expf(-5.f*dot(q0,q0));
 return v(a*1.f+b*.80f+c+g*1.1f,a*.93f+b*.88f+c*.95f+g,a*.82f+b*1.f+c*.85f+g*.85f);}
typedef struct{float ang,rot,blur,half,dv0,dv1,expo,key,warm,flick,fx,uc,sheen,shift,proj,lamp,lx,ly,lz,room;}U;      // shift: the fixed ornament and the handles are turned by so much; proj: the picture lies on the screen, not round the vase; lamp: a small flame, how bright and where; room: how much there is of all other light
static inline float lit(const U*u,V3 p,V3 n,V3*l){V3 d=sub(v(u->lx,u->ly,u->lz),p);float q=dot(d,d);*l=mul(d,1/sqrtf(q+1));return u->lamp*2.6f*cl((dot(n,*l)+.05f)/1.05f)/(.12f+q/490000.f);}
static inline float dec(float x){return x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f);}
static inline void slips(const float SL[4][4],const float*c,float*o){float t=0;for(int i=0;i<4;i++){o[i]=mx(0,SL[i][0]*c[0]+SL[i][1]*c[1]+SL[i][2]*c[2]+SL[i][3]);t+=o[i];}for(int i=0;i<4;i++)o[i]/=mx(t,1e-4f);}
static inline float hash(int x,int y,int s){uint32_t h=x*374761393u+y*668265263u+s*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777216.f;}
static V3 surf(V3 pr,V3 Vw,float si,V3 hnm,int id,const U*u,float px,float rn,float sx,float sy){ // pr: real position; sx, sy: where on the screen, 0 to 1 (sx < 0: only a reflection)
 V3 N0;float g=0,rd=0,wh=0,ao=1;float uu=0,vv=0,det[4]={.5f,.5f,0,.5f},fine[4]={.5f,.5f,0,.5f},G0=1,R0=0,W0=0,CC[3]={0,0,0};float A=0,wet=0;const Pal*pal=&PL[0];V3 T,B;float th=atan2f(pr.x,pr.z);float sg=0,sr=0,sw=0;float au=0,ag=0,br=0,me=0,rim=0,w1=0,w2=0,wide=0;      // au: how much of it is gold leaf; ag: silver; br: bronze; me: all three; rim: the raised edge; w1, w2: the wrinkles of the leaf; wide: 1 when it is seen from afar
 if(id==1){int i=(int)si;if(i>np_-2)i=np_-2;float f=si-i;float nr=mix(PNR[i],PNR[i+1],f),ny=mix(PNY[i],PNY[i+1],f);vv=mix(PV[i],PV[i+1],f);ao=mix(PAO[i],PAO[i+1],f);float r=sqrtf(pr.x*pr.x+pr.z*pr.z)+1e-3f;V3 er=v(pr.x/r,0,pr.z/r);N0=nrm(v(er.x*nr,-ny,er.z*nr));T=v(er.z,0,-er.x);B=cross(T,N0);if(B.y>0)B=mul(B,-1);
  uu=880*th+u->rot;float fp=px*880/mx(r,120);float lod=log2f(mx(fp*2,.01f))-.15f;const float C=5529.2031f;const float us=uu+u->shift;
  int nb=u->blur>fp*1.2f?(u->blur>fp*6?10:5):1;if(u->proj>.5f)nb=1;float a[3]={0,0,0},hx=0,hy=0,col[4]={0,0,0,0};
  float iv=0,ln=0;const float fw=mx(fp,.3f);
  for(int z=0;z<nZ;z++){float w=cl((Z[z].hi-uu)/fw+.5f)*cl((uu-Z[z].lo)/fw+.5f);if(Z[z].night)iv=mx(iv,w);if(w>.5f)pal=&PL[Z[z].pal];ln=mx(ln,1-ss(1.6f,1.6f+mx(fp,.4f),mn(fabsf(uu-Z[z].lo),fabsf(uu-Z[z].hi))));}
  if(nF){float e=at_v(FR,vv),q=at_v(FW,vv);iv=mx(iv,cl((e-uu)/fw+.5f));wet=cl((q-uu)/fw+.5f)*(1-iv);}
  const int bare_=vv>-585&&vv<203&&uu>BL[0]&&uu<BL[1];int proj=u->proj>.5f&&sx>=0,dyn=proj||(u->proj<.5f&&vv>u->dv0&&vv<u->dv1&&fabsf(880*th-u->uc)<u->half-2),open=D.ch==4&&!proj;
  for(int k=0;k<nb;k++){float o=nb>1?((k+rn)/nb-.5f)*u->blur:0;float q[4];
   if(!dyn||open){tri(&S,lod,(us+o)/C,(vv+1400)/3460,0,q);if(bare_)q[0]=q[1]=q[2]=0;q[2]=mix(q[2],cl(1-q[0]-q[1]-q[2]),iv);q[2]=mx(q[2],ln);for(int m=0;m<3;m++)a[m]+=q[m];}
   if(dyn){float x=880*th-u->uc+o,tu=proj?sx:(x+u->half)/(2*u->half),tv=proj?sy:(vv-u->dv0)/(u->dv1-u->dv0);float pw=proj?1.f/D.W[0]:0,dl=proj?0:log2f(mx(fp*D.W[0]/(2*u->half),.01f))-.1f;tri(&D,dl,tu,tv,0,q);for(int m=0;m<3;m++)col[m]+=q[2-m];col[3]+=D.ch==4?q[3]:1;
     if(gilt){float m0[5]={0},m1[5]={0},m2[5]={0},ed=mx(fp,1.3f);tri(&M,dl,tu,tv,0,m0);au+=m0[0]/nb;ag+=m0[1]/nb;br+=m0[4]/nb;float mm=m0[0]+m0[1]+m0[4];if(mm>.004f&&nb==1){tri(&M,dl,tu+ed/(2*u->half),tv,0,m1);tri(&M,dl,tu,tv+ed/(u->dv1-u->dv0),0,m2);float a=mm-m1[0]-m1[1]-m1[4],b=mm-m2[0]-m2[1]-m2[4];rim=cl(fabsf(a)+fabsf(b));}
      w1+=(m0[2]-.502f)*3/nb;w2+=(m0[3]-.502f)*3/nb;}
     if(nb==1&&fp<.9f){float q2[4],q3[4];float e1=proj?pw:1.1f/(2*u->half),e2=proj?1.f/D.H[0]:1.1f/(u->dv1-u->dv0);tri(&D,dl,tu+e1,tv,0,q2);tri(&D,dl,tu,tv+e2,0,q3);hx+=(q2[0]+q2[1]+q2[2])-(q[0]+q[1]+q[2]);hy+=(q3[0]+q3[1]+q3[2])-(q[0]+q[1]+q[2]);}}}
  if(!dyn&&!bare_&&nb==1&&fp<.9f){float q[3],q2[3],q3[3];tri(&S,lod,(us+1.1f)/C,(vv+1400)/3460,0,q2);tri(&S,lod,us/C,(vv+1.1f+1400)/3460,0,q3);tri(&S,lod,us/C,(vv+1400)/3460,0,q);hx+=(q2[0]+q2[1]+q2[2])-(q[0]+q[1]+q[2]);hy+=(q3[0]+q3[1]+q3[2])-(q[0]+q[1]+q[2]);}
  sg=a[2]/nb;sr=a[1]/nb;sw=a[0]/nb;
  if(dyn){A=cl(col[3]/nb);float d=1/mx(col[3],1e-3f);for(int m=0;m<3;m++)CC[m]=cl(col[m]*d);float s4[4];slips(pal->SL,CC,s4);G0=s4[0];R0=s4[1];W0=s4[2];}
  g=cl(A*G0+(1-A)*sg);rd=cl(A*R0+(1-A)*sr);wh=cl(A*W0+(1-A)*sw);
  tri(&N,log2f(mx(fp*N.W[0]/1105.84f,.01f)),(uu+u->shift)/1105.84f,vv/1105.84f,1,det);
  tri(&N,log2f(mx(fp*N.W[0]/260.f,.01f)),(uu+u->shift)/260.f,vv/260.f,1,fine);float dt[4];float e=1.4f/1105.84f;float n1=0,n2=0;if(fp<3){float dl=log2f(mx(fp*N.W[0]/1105.84f,.01f));tri(&N,dl,(uu+u->shift)/1105.84f+e,vv/1105.84f,1,dt);n1=dt[3]-det[3];tri(&N,dl,(uu+u->shift)/1105.84f,vv/1105.84f+e,1,dt);n2=dt[3]-det[3];}
  me=au+ag+br;if(me>0){wide=ss(.7f,1.7f,fp);      // (seen from afar the small wrinkles would melt into one pale yellow: larger ones take over)
   for(int k=0;k<2;k++){float p1=k?1500:420,am=(k?.16f+.45f*wide:.13f-.05f*wide)*(1-(.6f*ag+.65f*br)/me),q0[4],q1[4],q2[4],e1=(k?16:5)/p1,dl=log2f(mx(fp*N.W[0]/p1,.01f))+(k?1.2f:2.2f),x=(uu+u->shift)/p1,y=vv/p1;if(am<=0)continue;tri(&N,dl,x,y,1,q0);tri(&N,dl,x+e1,y,1,q1);tri(&N,dl,x,y+e1,1,q2);w1+=am*(1.5f*(q1[3]-q0[3])+.9f*(q1[1]-q0[1]));w2+=am*(1.5f*(q2[3]-q0[3])+.9f*(q2[1]-q0[1]));}}
  if(me>0){float sm_=1-.8f*cl(me);n1*=sm_;n2*=sm_;hx*=sm_;hy*=sm_;}      // (metal is smoother than clay)
  if(open&&dyn&&A<.98f){hx=hy=0;}float rl=dyn?-.13f:.16f,bx=rl*hx+(.34f-.24f*g)*n1,by=rl*hy+(.34f-.24f*g)*n2+.011f*sinf(vv*.16f+2*sinf(uu*.002f));N0=nrm(sub(N0,add(mul(T,bx),mul(B,by))));
 }else{N0=nrm(hnm);g=1;ao=.35f+.65f*ss(0,.16f,mn(si,(1-si)*.8f));tri(&N,1,th*3+u->fx,pr.y/700,1,det);V3 t=nrm(cross(v(0,1,0),N0));N0=nrm(add(N0,mul(t,(det[3]-.5f)*.05f)));}
 float bare=cl(1-g-rd-wh);
 // albedo, linear
 float st=det[0],bl=det[1],cr=det[2];float cv=(1+.20f*(st-.5f))*(1+.34f*(bl-.5f))*(1+.16f*(fine[3]-.5f)+.10f*(fine[1]-.5f));
 float hue=pal==&PL[0]?1:.22f;V3 clay=v(pal->clay[0]*cv,pal->clay[1]*cv*(1+.10f*hue*(st-.5f)),pal->clay[2]*cv*(1+.30f*hue*(bl-.5f)));clay=mul(clay,1-.55f*cr);
 float th1=ss(.62f,.95f,st)*.8f+ss(.7f,1.f,bl)*.5f;V3 gl=v(mix(.0085f,.034f,th1),mix(.0068f,.017f,th1),mix(.0062f,.0095f,th1));gl=mul(gl,1+.8f*cr);
 V3 red=mul(v(pal->red[0],pal->red[1],pal->red[2]),.72f+.55f*st);V3 wht=mul(v(pal->white[0],pal->white[1],pal->white[2]),(.80f+.28f*st)*(1-.35f*cr));
 if(id!=1){sg=1;sr=sw=0;}
 V3 cs=wet>0?v(mix(clay.x,.102f,.6f*wet),mix(clay.y,.025f,.6f*wet),mix(clay.z,.007f,.6f*wet)):clay;V3 al=add(add(mul(cs,cl(1-sg-sr-sw)),mul(gl,sg)),add(mul(red,sr),mul(wht,sw)));
 if(A>0){float w4[4]={G0,R0,W0,1-G0-R0-W0};const float A4[4][3]={{gl.x,gl.y,gl.z},{red.x,red.y,red.z},{wht.x,wht.y,wht.z},{clay.x,clay.y,clay.z}};float o3[3];
   for(int k=0;k<3;k++){float r=0;for(int i=0;i<4;i++){float q=mn(A4[i][k]/pal->LK[i][k],i==3?1.f:2.2f);r+=w4[i]*(i==0?mix(1,q,w4[0]*w4[0]):q);}o3[k]=dec(cl(CC[k]))*r;}V3 pa=add(add(mul(clay,w4[3]),mul(gl,w4[0])),add(mul(red,w4[1]),mul(wht,w4[2])));
   float off=0;for(int k=0;k<3;k++){float m=0;for(int i=0;i<4;i++)m+=w4[i]*pal->PT[i][k];off=mx(off,fabsf(CC[k]-m));}      // how far the colour is from anything the four slips can make: gold on a white ground is not clay
   float pure=mx(ss(.88f,.99f,w4[3])*(1-ss(.09f,.16f,off)),ss(.88f,.99f,w4[0]));pa=v(mix(o3[0],pa.x,pure),mix(o3[1],pa.y,pure),mix(o3[2],pa.z,pure));al=add(mul(pa,A),mul(al,1-A));}
 // lighting
 float nk=dot(N0,Lk),dk=cl((nk+.10f)/1.10f);float sh=nk>-.1f?shade_sm(pr,id==1?N0:N0,38,rn):0;dk*=mix(sh,1,.04f);
 float dr=cl((dot(N0,nrm(v(.93f,.12f,-.12f)))+.15f)/1.15f),up=N0.y*.5f+.5f;
 V3 kc=v(2.55f*u->key,2.30f*u->key,1.95f*u->key);kc.x*=u->warm;kc.z/=u->warm;
 V3 am=v(mix(.13f,.25f,up),mix(.10f,.23f,up),mix(.075f,.215f,up));float fr=cl(dot(N0,nrm(v(.35f,.05f,1))));
 V3 L=v(kc.x*dk+.42f*dr+(am.x+.20f*fr+u->flick)*ao,kc.y*dk+.46f*dr+(am.y+.185f*fr+u->flick*.55f)*ao,kc.z*dk+.52f*dr+(am.z+.165f*fr+u->flick*.2f)*ao);
 V3 fl_={0,0,0};float ll=0;if(u->room<.999f)L=mul(L,u->room);if(u->lamp>0){ll=lit(u,pr,N0,&fl_);L=add(L,mul(v(1,.60f,.27f),ll*mix(.5f,1,ao)));}
 V3 o=v(al.x*L.x,al.y*L.y,al.z*L.z);
 float nv=mx(dot(N0,Vw),.02f);V3 R=sub(mul(N0,2*dot(N0,Vw)),Vw);float f5=powf(1-nv,5);float so=ao*ao*mix(.35f,1,cl(ao));
 float shs=mix(.45f,1,sh);
 V3 e1=env(R,.09f+.06f*det[3],u->sheen);float Fg=(.045f+.75f*f5)*(g*1.f+rd*.35f+wh*.25f);
 V3 e2=env(R,.42f,.5f+.5f*u->sheen);float Fc=(.022f+.30f*f5)*(bare+.3f*(rd+wh))*(.7f+.6f*det[3]);
 o=add(o,mul(add(mul(e1,Fg),mul(e2,Fc)),so*shs*u->key*2.1f*u->room));if(ll>0){float hl=cl(dot(R,fl_));hl*=hl;hl*=hl;hl*=hl;hl*=hl;hl*=hl;o=add(o,mul(v(1,.66f,.34f),ll*(hl*hl*Fg*9+hl*Fc*1.5f)*ao));}
 if(me>.004f){float al_=ag/me,bz=br/me;      // gold leaf, silver or bronze: hardly any colour of its own, it gives back the lights; each wrinkle another one, so it glitters when the vase turns (silver is polished: smoother, and brighter; bronze is a plate, redder and darker than the leaf)
  V3 Ng=nrm(add(N0,add(mul(T,w1),mul(B,w2)))),Rg=sub(mul(Ng,2*dot(Ng,Vw)),Vw),h=nrm(add(Lk,Vw));float hk=cl(dot(Ng,h)),h2=hk*hk;h2*=h2;h2*=h2;float broad=h2*h2,sharp=broad*broad;sharp*=sharp;sharp*=sharp;      // (to the 16th, and to the 128th)
  V3 q=sub(Rg,v(-.30f,.26f,.92f));float X=Rg.x,Y=Rg.y,soft=expf(-2.6f*dot(q,q)),wear=1-.40f*ss(.6f,.95f,det[2])-.08f*(1-st);
  float ws=mix(.145f,.13f,al_)+.03f*wide,x1=(X+.56f)/ws,y1=(Y-.60f)/ws,x2=(X-.86f)/.14f;      // what it mirrors: a tall strip of light on the left, a long one above, a thin one far right; a glow in front; the dark of the room to the right and below
  float strip=expf(-x1*x1)*ss(-.75f,-.1f,Y)*(1-ss(.75f,1.f,Y))+.8f*expf(-y1*y1)*ss(-.95f,-.5f,X)*(1-ss(.1f,.7f,X)),edge=.30f*expf(-x2*x2);
  float dark=ss(.05f,.85f,.75f*X-.65f*Y),face=(.16f+.62f*soft)*(1-.72f*dark)+.10f*ss(.3f,.9f,-Y);
  float deep=cl(1.15f-face*1.5f);V3 tint=v(mix(1.06f,.95f,al_),mix(.585f-.13f*deep,.99f,al_),mix(.125f-.07f*deep,1.07f,al_)),hot=v(mix(1.f,1.f,al_),mix(.74f,1.02f,al_),mix(.29f,1.06f,al_));      // (the brightest places are paler than the metal, the dark ones redder)
  if(bz>0){tint=v(mix(tint.x,.88f,bz),mix(tint.y,.375f-.10f*deep,bz),mix(tint.z,.150f-.07f*deep,bz));hot=v(hot.x,mix(hot.y,.68f,bz),mix(hot.z,.40f,bz));}
  float lgt=mix(.35f,1,sh)*u->key*u->room,s1=(mix(1.9f,2.3f,al_)*strip+edge+(3.2f+2*wide)*sharp+.25f*broad)*lgt,f1_=face*mix(1.75f,1.55f,al_)*lgt;
  float bd=mix(.13f,.09f,al_);V3 k=v((f1_+bd*L.x)*tint.x+s1*hot.x,(f1_+bd*L.y)*tint.y+s1*hot.y,(f1_+bd*L.z)*tint.z+s1*hot.z);
  if(ll>0){float hl=cl(dot(Rg,fl_));hl*=hl;hl*=hl;hl*=hl;k=add(k,mul(v(tint.x,tint.y*.85f,tint.z*.8f),ll*(hl*2+hl*hl*hl*6)));}
  float m=cl(me);k=mul(k,(.55f+.45f*ao)*wear*(1-.30f*rim));o=v(mix(o.x,k.x,m),mix(o.y,k.y,m),mix(o.z,k.z,m));}
 return o;}      // (the flame in the glaze: a small light, and round it a soft one in the clay)
static V3 bgc(float x,float y,const U*u,float cx){ // x,y in frame heights around the vase
 float d=sqrtf((x-cx)*(x-cx)*.75f+(y+.02f)*(y+.02f)*1.1f);float g=expf(-d*d*3.6f);return mul(v(.012f+.135f*g,.0100f+.080f*g,.0098f+.050f*g),(.35f+.65f*u->key)*u->room);}
static float tm(float x){x*=1.02f;return (x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f);} 
static float enc(float x){x=cl(x);return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
void frame(uint8_t*out,int W,int H,float cy,float dist,float pitch,float F,float ox,float bgx,const float*uf,int fno){
 U u;memcpy(&u,uf,sizeof u);static G*g=0,*gm=0;static V3*rf=0;const int SSN=2;static int had=0;if(had!=W*H){free(g);free(gm);free(rf);had=W*H;g=malloc((size_t)W*H*4*sizeof(G));gm=malloc((size_t)W*H/4*sizeof(G)+64);rf=malloc((size_t)W*H/4*sizeof(V3)+64);}
 Cam c;float cp=cosf(pitch),sp=sinf(pitch);c.f=v(0,-sp,-cp);c.r=v(1,0,0);c.u=v(0,cp,-sp);c.c=add(v(0,cy,0),mul(c.f,-dist));c.F=F*SSN;c.ox=(W*.5f+ox)*SSN;c.oy=H*.5f*SSN;c.w=W*SSN;c.h=H*SSN;
 shadow(u.ang);geom(&c,g,u.ang,0);
 Cam m=c;m.F=F*.5f;m.ox=(W*.5f+ox)*.5f;m.oy=H*.25f;m.w=W/2;m.h=H/2;
 // is the floor in view?
 V3 low=add(add(mul(c.r,0),c.f),mul(c.u,-H*.5f/F));float tb=low.y<0?(FLY-c.c.y)/low.y:1e9f;int floorv=tb<dist*1.6f;
 if(floorv){geom(&m,gm,u.ang,1);
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<m.h;y++)for(int x=0;x<m.w;x++){G*q=gm+(size_t)y*m.w+x;V3 o=v(0,0,0);if(q->iz>0){V3 d=add(add(mul(c.r,(x+.5f-m.ox)/m.F),mul(c.u,-(y+.5f-m.oy)/m.F)),c.f);V3 p=add(c.c,mul(d,1/q->iz));V3 vd=nrm(mul(d,-1));p.y=2*FLY-p.y;vd.y=-vd.y;o=surf(p,vd,q->s,q->n,q->id,&u,1/(q->iz*m.F),hash(x,y,fno),-1,0);}rf[(size_t)y*m.w+x]=o;}}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){G*q[4];size_t b=(size_t)(2*y)*c.w+2*x;q[0]=g+b;q[1]=g+b+1;q[2]=g+b+c.w;q[3]=q[2]+1;float rn=hash(x,y,fno%64);V3 o=v(0,0,0);
  int same=q[0]->id&&q[0]->id==q[1]->id&&q[0]->id==q[2]->id&&q[0]->id==q[3]->id;if(same){float a=mn(mn(q[0]->iz,q[1]->iz),mn(q[2]->iz,q[3]->iz)),e=mx(mx(q[0]->iz,q[1]->iz),mx(q[2]->iz,q[3]->iz));if(e/a>1.004f)same=0;}
  int empty=!q[0]->id&&!q[1]->id&&!q[2]->id&&!q[3]->id;int n=(same||empty)?1:4;
  for(int k=0;k<n;k++){float X,Y;if(n==1){X=2*x+1;Y=2*y+1;}else{X=2*x+(k&1)+.5f;Y=2*y+(k>>1)+.5f;}V3 d=add(add(mul(c.r,(X-c.ox)/c.F),mul(c.u,-(Y-c.oy)/c.F)),c.f);G*t=q[n==1?0:k];V3 s;
   if(t->id){float iz=t->iz,si=t->s;V3 nn=t->n;if(n==1){iz=(q[0]->iz+q[1]->iz+q[2]->iz+q[3]->iz)*.25f;si=(q[0]->s+q[1]->s+q[2]->s+q[3]->s)*.25f;}V3 p=add(c.c,mul(d,1/iz));s=surf(p,nrm(mul(d,-1)),si,nn,t->id,&u,1/(iz*F),rn,X/c.w,Y/c.h);}
   else{float fx=(x+.5f-W*.5f)/H,fy=(y+.5f)/H-.5f;s=bgc(fx,fy,&u,bgx);
    if(d.y<-1e-4f&&floorv){float tt=(FLY-c.c.y)/d.y;V3 p=add(c.c,mul(d,tt));float rr=sqrtf(p.x*p.x+p.z*p.z);float fade=1-ss(2300,6200,sqrtf(p.x*p.x*.7f+p.z*p.z));
     if(fade>0){float dn[4];tri(&N,2,p.x/2600,p.z/7000,1,dn);float sh=shade_sm(p,v(0,1,0),90+.05f*rr,rn);float oc=1-.82f*expf(-mx(rr-428,0)/170);float al=.030f*(.92f+.16f*dn[0])*(.85f+.3f*dn[1]);float lt=(2.0f*sh*u.key+.35f*oc+.1f)*mix(oc,1,.25f);lt*=u.room;V3 fl=v(al*1.5f*lt,al*1.02f*lt,al*.72f*lt);if(u.lamp>0){V3 l;float q=lit(&u,p,v(0,1,0),&l)*oc*al*2;fl=add(fl,v(q*1.5f,q*.62f,q*.2f));}
      // blurred mirror image of the vase
      V3 r=v(0,0,0);float hh=mx(0,rr-300);float rad=1.2f+hh*F/dist*.030f;for(int i=0;i<12;i++){float a=rn*6.28f,ca=cosf(a),sa=sinf(a);float ax=(PO[i][0]*ca-PO[i][1]*sa)*rad*.5f,ay=(PO[i][0]*sa+PO[i][1]*ca)*rad;int xi=(int)((x+ax)*.5f),yi=(int)((y+ay)*.5f);xi=xi<0?0:xi>=m.w?m.w-1:xi;yi=yi<0?0:yi>=m.h?m.h-1:yi;r=add(r,rf[(size_t)yi*m.w+xi]);}
      fl=add(fl,mul(r,.26f/12*(.75f+.5f*dn[3])));s=v(mix(s.x,fl.x+s.x*.4f,fade),mix(s.y,fl.y+s.y*.4f,fade),mix(s.z,fl.z+s.z*.4f,fade));}}}
   o=add(o,s);}
  o=mul(o,1.f/n*u.expo);float vx=(x+.5f)/W-.5f,vy=(y+.5f)/H-.5f;float vg=1-.50f*ss(.26f,.84f,sqrtf(vx*vx+vy*vy*.85f));o=mul(o,vg);
  float gr=(hash(x,y,fno*7+1)+hash(x,y,fno*7+2)-1)*.018f;uint8_t*z=out+((size_t)y*W+x)*3;float cc[3]={o.x,o.y,o.z};for(int k=0;k<3;k++){float e=enc(tm(cc[k]));e+=gr*(.35f+e*(1-e)*2.2f);z[k]=(uint8_t)(cl(e)*255+.5f);}}
}
