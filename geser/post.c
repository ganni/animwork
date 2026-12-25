#include <stdint.h>
#include <math.h>
#include <stdlib.h>
/* col: RGBA8 picture, mk: RGBA8 (R leaf, G light, B silver share), hg: leaf relief blurred, foil: 1024 tile of leaf grain, pap: 1024 tile of paper, bl: glow RGB float (W/4,H/4) */
static float SM(float x){return x<0?0:x>1?1:x*x*(3-2*x);}
void post(const uint8_t*col,const uint8_t*mk,const uint8_t*hg,const int8_t*foil,const int8_t*pap,const float*bl,int W,int H,float lx,float ly,float amp,float vig,const float*tint,float fade,uint8_t*out){
 int bw=W/4,bh=H/4;
 for(int y=0;y<H;y++){ float gy=(y+.5f)/4-.5f; int j=(int)floorf(gy); float fy=gy-j; int j1=j+1; if(j<0)j=0; if(j1>=bh)j1=bh-1; if(j>=bh)j=bh-1;
  for(int x=0;x<W;x++){ long i=(long)y*W+x; const uint8_t*c=col+4*i,*m=mk+4*i; float r=c[0],g=c[1],b=c[2];
   int p=pap[(y&1023)*1024+(x&1023)]; float pf=1+p*.0016f; r*=pf;g*=pf;b*=pf;
   if(m[0]){ float a=m[0]/255.f; int f=foil[(y&1023)*1024+(x&1023)]; int x0=x>1?x-2:0,x1=x<W-2?x+2:W-1,y0=y>1?y-2:0,y1=y<H-2?y+2:H-1; float dx=(hg[(long)y*W+x1]-hg[(long)y*W+x0])/255.f,dy=(hg[(long)y1*W+x]-hg[(long)y0*W+x])/255.f;
     float ex=(x-lx)/(W*.42f),ey=(y-ly)/(W*.34f); float q=expf(-(ex*ex+ey*ey)); float L=.50f+.62f*q+(-dx*.55f-dy*.75f)*1.15f+f*.0042f*(.35f+q*1.5f); if(L<.12f)L=.12f; float s=L>1.12f?(L-1.12f)*1.5f:0; if(s>1)s=1; L*=amp;
     float sv=m[2]/255.f/(a>.01f?a:1); if(sv>1)sv=1; float R=r*L+s*120,G=g*L+s*(100+15*sv),B=b*L+s*(50+70*sv); r+=(R-r)*a;g+=(G-g)*a;b+=(B-b)*a; }
   float gx=(x+.5f)/4-.5f; int k=(int)floorf(gx); float fx=gx-k; int k1=k+1; if(k<0)k=0; if(k1>=bw)k1=bw-1; if(k>=bw)k=bw-1;
   const float*A=bl+3*(j*bw+k),*Bq=bl+3*(j*bw+k1),*C=bl+3*(j1*bw+k),*D=bl+3*(j1*bw+k1); float w0=(1-fx)*(1-fy),w1=fx*(1-fy),w2=(1-fx)*fy,w3=fx*fy;
   float v[3]={r,g,b}; float nx=(x-W*.5f)/(W*.5f),ny=(y-H*.47f)/(H*.5f); float vg=1-vig*SM((nx*nx*.75f+ny*ny*.75f-.28f)/1.25f);
   for(int z=0;z<3;z++){ float o=v[z],e=A[z]*w0+Bq[z]*w1+C[z]*w2+D[z]*w3; o=255-(255-(o>255?255:o))*(255-(e>250?250:e))/255; o*=vg*tint[z]*fade; o+=(((x*131+y*517+z*77)^(x*y))&3)*.25f-.4f; out[3*i+z]=o<0?0:o>255?255:(uint8_t)(o+.5f); }
 }}}
/* soft round light or shadow straight into an RGBA picture: centre (cx,cy), radii (rx,ry), four alpha steps at 0 .33 .66 1 (mode 0, screen) or three at 0 .5 1 (mode 1, over) */
static void ramp(float*T,int n,const float*pos,const float*al,int k,float a){ for(int i=0;i<=n;i++){ float u=(float)i/n; int j=0; while(j<k-2&&u>pos[j+1])j++; float w=(u-pos[j])/(pos[j+1]-pos[j]); T[i]=a*(al[j]+(al[j+1]-al[j])*w);} T[n+1]=0; }
void glow(uint8_t*A,int W,int H,int x0,int y0,int x1,int y1,float cx,float cy,float rx,float ry,int r,int g,int b,float a,const float*pos,const float*al,int k,int over){
 float T[1026]; ramp(T,1024,pos,al,k,a); T[1024]=0; int by0=(int)floorf(cy-ry),by1=(int)ceilf(cy+ry); if(by0>y0)y0=by0; if(by1<y1)y1=by1; if(x0<0)x0=0; if(y0<0)y0=0; if(x1>W)x1=W; if(y1>H)y1=H;
 static __thread float sv[8192],s4[32768]; float K[4]={r/255.f,g/255.f,b/255.f,1.f}, V[4]={r,g,b,255.f};
 for(int y=y0;y<y1;y++){ float dy=(y+.5f-cy)/ry; dy*=dy; if(dy>=1)continue; float hw=rx*sqrtf(1-dy); int a0=(int)floorf(cx-hw),a1=(int)ceilf(cx+hw); if(a0<x0)a0=x0; if(a1>x1)a1=x1; int n=a1-a0; if(n<=0)continue; uint8_t*q=A+4*((long)y*W+a0); float ir=1.f/rx,ox=(a0+.5f-cx)*ir;
  for(int x=0;x<n;x++){ float dx=ox+x*ir; float d=sqrtf(dx*dx+dy)*1024.f; d=d<1024.f?d:1024.f; int i=(int)d; sv[x]=T[i]+(T[i+1]-T[i])*(d-i); }
  if(over){ for(int x=0;x<n;x++) for(int c=0;c<4;c++) s4[4*x+c]=sv[x]; for(int x=0;x<n;x++) for(int c=0;c<4;c++){ float v=q[4*x+c]; q[4*x+c]=(uint8_t)(int)(v+(V[c]-v)*sv[x]+.5f);} }
  else { for(int x=0;x<n;x++) for(int c=0;c<4;c++) s4[4*x+c]=sv[x]*K[c]; for(int i=0;i<4*n;i++){ float v=q[i]; q[i]=(uint8_t)(int)(v+(255.f-v)*s4[i]+.5f);} } } }
/* straight colour ramp over a whole rectangle: up to 4 stops along a line, over (premultiplied, opaque) */
void sheet(uint8_t*A,int W,int H,int x0,int y0,int x1,int y1,float ax,float ay,float bx,float by,const float*pos,const float*col,int k,float a){
 float T[1026*3]; for(int i=0;i<=1025;i++){ float u=i/1024.f; if(u>1)u=1; int j=0; while(j<k-2&&u>pos[j+1])j++; float w=(u-pos[j])/(pos[j+1]-pos[j]); for(int c=0;c<3;c++)T[3*i+c]=col[3*j+c]+(col[3*j+3+c]-col[3*j+c])*w; }
 float dx=bx-ax,dy=by-ay,l=1024.f/(dx*dx+dy*dy);
 for(int y=y0;y<y1;y++){ uint8_t*q=A+4*((long)y*W+x0); float b0=((y+.5f-ay)*dy-ax*dx)*l,sx=dx*l;
  if(fabsf(sx)<1e-7f&&a>=.999f){ float d=b0<0?0:b0>1024?1024:b0; int i=(int)d; float f=d-i; uint8_t v[4]; for(int c=0;c<3;c++)v[c]=(uint8_t)(T[3*i+c]+(T[3*i+3+c]-T[3*i+c])*f+.5f); v[3]=255; uint32_t w=*(uint32_t*)v,*z=(uint32_t*)q; for(int x=0;x<x1-x0;x++)z[x]=w; continue; }
  for(int x=x0;x<x1;x++,q+=4){ float d=b0+(x+.5f)*sx; d=d<0?0:d>1024?1024:d; int i=(int)d; float f=d-i; for(int c=0;c<3;c++){ float v=T[3*i+c]+(T[3*i+3+c]-T[3*i+c])*f; q[c]=(uint8_t)(q[c]+(v-q[c])*a+.5f);} q[3]=(uint8_t)(q[3]+(255-q[3])*a+.5f); } } }
/* premultiplied picture over picture, whole rows; empty pixels are skipped four at a time */
void over(uint8_t *restrict d,const uint8_t *restrict s,long n){
  long i=0; for(;i<n;i+=8){ long m=n-i<8?n-i:8; int any=0; for(long j=0;j<m;j++) any|=s[4*(i+j)+3]; if(!any) continue;
    for(long j=0;j<m;j++){ const uint8_t*p=s+4*(i+j); uint8_t*q=d+4*(i+j); unsigned k=255-p[3]; for(int c=0;c<4;c++){ unsigned v=q[c]*k+128; v=(v+(v>>8))>>8; v+=p[c]; q[c]=v>255?255:v; } } } }
