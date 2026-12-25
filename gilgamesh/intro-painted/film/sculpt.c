// relief sculpting primitives: heights in pixels, float32 row-major
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define PUT(b,f) { float o_=*(b),n_=mode==4?o_:comb(o_,f,mode,k,depth,clip); *(b)=n_; if(id&&lab&&((mode<2&&n_>o_+.30f)||mode==4)){uint16_t*q_=id+((b)-B); if(only<0||(*q_&255)==only)*q_=(uint16_t)(lab|(mode==4?(*q_&0xff00):(tex(U_,V_)<<8)));} }
// the wear of a moving figure belongs to the figure: every stroke carries its own piece of it
static const uint8_t*NT=0; static int OU=0,OV=0; static float TK=1; void texscale(float k){TK=1/k;}
void texset(const uint8_t*t){NT=t;} void seed(int u,int v){OU=u;OV=v;}
static inline int tex(float u,float v){ if(!NT)return 160; if(TK<1){ u*=TK; v*=TK; float fu=u-floorf(u),fv=v-floorf(v); int A=(int)floorf(u)+OU,B=(int)floorf(v)+OV; float q[4]; for(int i=0;i<4;i++){int a=(A+(i&1))&2047,b=(B+(i>>1))&2047; if(a>1023)a=2047-a; if(b>1023)b=2047-b; q[i]=NT[b*1024+a];} return (int)((q[0]*(1-fu)+q[1]*fu)*(1-fv)+(q[2]*(1-fu)+q[3]*fu)*fv); }
  int a=((int)floorf(u)+OU)&2047,b=((int)floorf(v)+OV)&2047; if(a>1023)a=2047-a; if(b>1023)b=2047-b; return NT[b*1024+a]; }
#define MX(a,b) ((a)>(b)?(a):(b))
#define MN(a,b) ((a)<(b)?(a):(b))
static inline float comb(float b,float f,int mode,float k,float q,float clip){
  switch(mode){
    case 0: return MX(b,f);
    case 1:{ float h=k-fabsf(b-f); if(h<0)h=0; return MX(b,f)+h*h*.25f/k; }
    case 2: return b>clip? b-f*q : b;           // carve, f=depth
    case 3: return b>clip? b+f*q : b;           // add
  } return b; }
// pts: n*(x,y,r,z)
void sweep(float*B,int W,int H,const float*p,int n,float kz,int mode,float k,float depth,float clip,uint16_t*id,int lab,int only){
  float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(int i=0;i<n;i++){const float*q=p+4*i; x0=MN(x0,q[0]-q[2]);x1=MX(x1,q[0]+q[2]);y0=MN(y0,q[1]-q[2]);y1=MX(y1,q[1]+q[2]);}
  int X0=MX(0,(int)floorf(x0)),X1=MN(W-1,(int)ceilf(x1)),Y0=MX(0,(int)floorf(y0)),Y1=MN(H-1,(int)ceilf(y1));
  if(X1<X0||Y1<Y0)return; int w=X1-X0+1,h=Y1-Y0+1; float*T=malloc(sizeof(float)*w*h),*TU=malloc(sizeof(float)*w*h),*TV=malloc(sizeof(float)*w*h),S0=0; for(int i=0;i<w*h;i++)T[i]=-1e9f;
  int m=n>1?n-1:1;
  for(int s=0;s<m;s++){const float*a=p+4*s,*b=n>1?p+4*s+4:a; float rm=MX(a[2],b[2]);
    int sx0=MX(X0,(int)floorf(MN(a[0],b[0])-rm)),sx1=MN(X1,(int)ceilf(MX(a[0],b[0])+rm)),sy0=MX(Y0,(int)floorf(MN(a[1],b[1])-rm)),sy1=MN(Y1,(int)ceilf(MX(a[1],b[1])+rm));
    float dx=b[0]-a[0],dy=b[1]-a[1],L=dx*dx+dy*dy; if(L<1e-6f)L=1e-6f; float sL=sqrtf(L);
    for(int y=sy0;y<=sy1;y++)for(int x=sx0;x<=sx1;x++){ float ux=x-a[0],uy=y-a[1],t=(ux*dx+uy*dy)/L; t=t<0?0:t>1?1:t;
      float ex=ux-t*dx,ey=uy-t*dy,d2=ex*ex+ey*ey,r=a[2]+t*(b[2]-a[2]); if(d2>=r*r)continue;
      float z=a[3]+t*(b[3]-a[3]),f; if(mode<2) f=z+kz*sqrtf(r*r-d2); else {float q=1-d2/(r*r); f= kz>0? sqrtf(q):q*q*(3-2*q);} 
      long o=(y-Y0)*(long)w+(x-X0); if(f>T[o]){T[o]=f; TU[o]=S0+(ux*dx+uy*dy)/sL; TV[o]=(dx*uy-dy*ux)/sL;} } S0+=sL; }
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float f=T[y*w+x]; if(f<-1e8f)continue; float*b=B+(y+Y0)*(long)W+x+X0; float U_=TU[y*w+x],V_=TV[y*w+x]; PUT(b,f)}
  free(T);free(TU);free(TV);}
void ell(float*B,int W,int H,float cx,float cy,float rx,float ry,float rot,float z,float hh,int mode,float k,float depth,float clip,float pw,uint16_t*id,int lab,int only){
  float R=MX(rx,ry),c=cosf(rot),s=sinf(rot); int X0=MX(0,(int)(cx-R)),X1=MN(W-1,(int)(cx+R+1)),Y0=MX(0,(int)(cy-R)),Y1=MN(H-1,(int)(cy+R+1));
  for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){float ux=x-cx,uy=y-cy,a=(ux*c+uy*s)/rx,b=(-ux*s+uy*c)/ry,q=1-a*a-b*b; if(q<=0)continue;
    float g=pw==.5f?sqrtf(q):powf(q,pw); float f=mode<2? z+hh*g : g; float*p=B+y*(long)W+x; float U_=a*rx,V_=b*ry; PUT(p,f)} }
// combine a prepared field (NaN-free, -1e9 outside)
void field(float*B,const float*F,int fw,int fh,float ox,float oy,int mode,float k,float depth,float clip,uint16_t*id,int lab,int only){for(int y=0;y<fh;y++)for(int x=0;x<fw;x++){long i=y*(long)fw+x; if(F[i]>-1e8f){float*b=B+i; float U_=x-ox,V_=y-oy; PUT(b,F[i])}}}

static inline float smp(const float*B,int W,int H,float x,float y){ if(x<0)x=0;if(y<0)y=0;if(x>W-1.001f)x=W-1.001f;if(y>H-1.001f)y=H-1.001f; int i=x,j=y;float u=x-i,v=y-j;const float*p=B+j*(long)W+i;
  return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[W]*(1-u)+p[W+1]*u)*v;}
// quick straight-down preview: sun shadow + lambert; out rgb float gray
void preview(const float*B,const float*ao,int W,int H,float lx,float ly,float lz,float*out,int step,int ow,int oh){
  float ln=sqrtf(lx*lx+ly*ly+lz*lz);lx/=ln;ly/=ln;lz/=ln; float lh=sqrtf(lx*lx+ly*ly),dx=lx/lh,dy=ly/lh,sl=lz/lh;
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=0;j<oh;j++)for(int i=0;i<ow;i++){int x=i*step,y=j*step; x=MN(MX(x,1),W-2);y=MN(MX(y,1),H-2); const float*p=B+y*(long)W+x; float h=*p;
    float gx=(p[1]-p[-1])*.5f,gy=(p[W]-p[-W])*.5f,n=1/sqrtf(1+gx*gx+gy*gy); float nl=(-gx*lx-gy*ly+lz)*n; 
    float vis=1; for(int s=1;s<60;s++){float d=1.5f*s*(1+s*.03f); float hh=h+d*sl,q=smp(B,W,H,x+dx*d,y+dy*d); float o=(hh-q)/(d*.08f+.6f); if(o<vis)vis=o; if(vis<=0){vis=0;break;}} 
    vis=vis*vis*(3-2*vis);
    float a=ao?ao[y*(long)W+x]:1; out[j*ow+i]=(nl>0?nl*vis:0)*1.25f+ (.22f+.1f*n)*a; } }

void drape(float*B,int W,int H,float s){ // limit how steeply anything falls away (two chamfer sweeps)
  const float a=s,b=s*1.41421f,c=s*2.23607f;
  for(int y=0;y<H;y++){float*p=B+y*(long)W,*u=y>0?p-W:0,*v=y>1?p-2*(long)W:0; for(int x=0;x<W;x++){float m=p[x],q;
    if(x>0&&(q=p[x-1]-a)>m)m=q; if(u){ if((q=u[x]-a)>m)m=q; if(x>0&&(q=u[x-1]-b)>m)m=q; if(x<W-1&&(q=u[x+1]-b)>m)m=q; if(x>1&&(q=u[x-2]-c)>m)m=q; if(x<W-2&&(q=u[x+2]-c)>m)m=q; } if(v){ if(x>0&&(q=v[x-1]-c)>m)m=q; if(x<W-1&&(q=v[x+1]-c)>m)m=q; } p[x]=m; } }
  for(int y=H-1;y>=0;y--){float*p=B+y*(long)W,*u=y<H-1?p+W:0,*v=y<H-2?p+2*(long)W:0; for(int x=W-1;x>=0;x--){float m=p[x],q;
    if(x<W-1&&(q=p[x+1]-a)>m)m=q; if(u){ if((q=u[x]-a)>m)m=q; if(x>0&&(q=u[x-1]-b)>m)m=q; if(x<W-1&&(q=u[x+1]-b)>m)m=q; if(x>1&&(q=u[x-2]-c)>m)m=q; if(x<W-2&&(q=u[x+2]-c)>m)m=q; } if(v){ if(x>0&&(q=v[x-1]-c)>m)m=q; if(x<W-1&&(q=v[x+1]-c)>m)m=q; } p[x]=m; } } }

void drapeid(float*B,uint16_t*I,int W,int H,float s){ // the same, and the flank takes the colour of what it falls from
  const float a=s,b=s*1.41421f,c=s*2.23607f;
  for(int y=0;y<H;y++){uint16_t*e=I+y*(long)W; float*p=B+y*(long)W,*u=y>0?p-W:0,*v=y>1?p-2*(long)W:0; for(int x=0;x<W;x++){float m=p[x],q; long o=0;
    if(x>0&&(q=p[x-1]-a)>m){m=q;o=0-1;} if(u){ if((q=u[x]-a)>m){m=q;o=-(long)W;} if(x>0&&(q=u[x-1]-b)>m){m=q;o=-(long)W-1;} if(x<W-1&&(q=u[x+1]-b)>m){m=q;o=-(long)W+1;} if(x>1&&(q=u[x-2]-c)>m){m=q;o=-(long)W-2;} if(x<W-2&&(q=u[x+2]-c)>m){m=q;o=-(long)W+2;} } if(v){ if(x>0&&(q=v[x-1]-c)>m){m=q;o=-2*(long)W-1;} if(x<W-1&&(q=v[x+1]-c)>m){m=q;o=-2*(long)W+1;} } if(o)e[x]=e[x+o]; p[x]=m; } }
  for(int y=H-1;y>=0;y--){uint16_t*e=I+y*(long)W; float*p=B+y*(long)W,*u=y<H-1?p+W:0,*v=y<H-2?p+2*(long)W:0; for(int x=W-1;x>=0;x--){float m=p[x],q; long o=0;
    if(x<W-1&&(q=p[x+1]-a)>m){m=q;o=0+1;} if(u){ if((q=u[x]-a)>m){m=q;o=(long)W;} if(x>0&&(q=u[x-1]-b)>m){m=q;o=(long)W-1;} if(x<W-1&&(q=u[x+1]-b)>m){m=q;o=(long)W+1;} if(x>1&&(q=u[x-2]-c)>m){m=q;o=(long)W-2;} if(x<W-2&&(q=u[x+2]-c)>m){m=q;o=(long)W+2;} } if(v){ if(x>0&&(q=v[x-1]-c)>m){m=q;o=2*(long)W-1;} if(x<W-1&&(q=v[x+1]-c)>m){m=q;o=2*(long)W+1;} } if(o)e[x]=e[x+o]; p[x]=m; } } }

static inline float c01(float x){return x<0?0:x>1?1:x;}
static inline float sst(float a,float b,float x){x=c01((x-a)/(b-a));return x*x*(3-2*x);}
// the painter: pigment by label, worn at the edges, gone where the flakes have left; writing cuts through to the clay
void paint(const float*b,const float*lo,const uint16_t*id,const uint8_t*T,const uint8_t*nw,const uint8_t*nf,const uint8_t*nv,int w,int h,int x0,int x1,const float*pal,const float*gone,float wear,const float*bw,const uint8_t*clay,long cst,uint8_t*out,long ost,float*thick,const float*lit,const float*wl){
  #pragma omp parallel for schedule(static)
  for(int y=0;y<h;y++){ const uint8_t*c0=clay+(y/2)*cst; for(int x=x0;x<x1;x++){ long i=y*(long)w+x; int L=id[i]&255; const uint8_t*c=c0+(x/2)*3; float cr=c[0]/255.f,cg=c[1]/255.f,cb=c[2]/255.f; cr*=cr;cg*=cg;cb*=cb;
    float l=lo[i],hi=c01(-l/3.4f),pool=c01(l/5.f); float n=(wl[L]<0?id[i]>>8:nw[i])/255.f,f=nf[i]/255.f,v=nv[i]/255.f-.5f; float t=T[i]/255.f;
    float w0=wear*fabsf(wl[L])*(.050f+.30f*hi); float cov=fabsf(wl[L])<.05f?.97f:sst(w0,w0+.040f,n)*.97f; float g=gone[L]; if(g>0)cov*=sst(g*1.06f-.05f,g*1.06f-.01f,f*.94f+.03f); cov*=1-c01(t*1.7f); cov*=bw[y];
    const float*p=pal+3*L; float m=(1+.34f*v)*(1-.45f*pool); float k=1-cov; float tl=1+1.15f*c01(t*1.4f)*bw[y]*(1-gone[0]); float R=cr*tl*k+p[0]*m*cov*lit[L],G=cg*(1+(tl-1)*.70f)*k+p[1]*m*cov*lit[L],Bl=cb*(1+(tl-1)*.10f)*k+p[2]*m*cov*lit[L];
    uint8_t*o=out+y*ost+x*3; o[0]=(uint8_t)(sqrtf(c01(R))*255+.5f); o[1]=(uint8_t)(sqrtf(c01(G))*255+.5f); o[2]=(uint8_t)(sqrtf(c01(Bl))*255+.5f); thick[i]=cov; } } }
