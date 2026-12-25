#include <string.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float x){x=cl(x);return x*x*(3-2*x);}
/* add one relief/pigment layer; R = time each grain arrives, V = time it leaves */
void layer(int n,float*H,float*C,const float*dh,const uint8_t*A,const float*rgb,const float*R,const float*V,const float*N,float t,float soft,float vs,float hk){
#pragma omp parallel for schedule(static)
 for(int i=0;i<n;i++){ float a=1; if(!dh[i]&&!A[i])continue;
  if(R){a=ss((t-R[i])/soft);} if(V)a*=1-ss((t-V[i])/vs); if(a<=0)continue;
  H[i]+=dh[i]*a*hk; float p=A[i]/255.f*a; if(p>0){p=cl((p-N[i]*.9f-.02f)*7);C[3*i]+=(rgb[0]-C[3*i])*p;C[3*i+1]+=(rgb[1]-C[3*i+1])*p;C[3*i+2]+=(rgb[2]-C[3*i+2])*p;}
 }}
/* wind: flattens relief and lays base colour where front has passed */
void wipe(int n,float*H,float*C,const float*H2,const float*C2,const float*R,const float*N,float t,float soft){
#pragma omp parallel for schedule(static)
 for(int i=0;i<n;i++){float x=(t-R[i])/soft;if(x<=0)continue;float a=ss(x);float hump=x<1?sinf(x*3.14159f)*7:0;
  H[i]+=(H2[i]-H[i])*a+hump;float p=cl((a-N[i]*.9f-.02f)*7);for(int k=0;k<3;k++)C[3*i+k]+=(C2[3*i+k]-C[3*i+k])*p;}}
/* giant buried body along a path: S arclength, D signed offset */
void worm(int n,float*H,float*C,const float*S,const float*D,const float*N,float head,float len,float w,float amp,const float*rgb,float wake){
#pragma omp parallel for schedule(static)
 for(int i=0;i<n;i++){float d=D[i],ad=fabsf(d);if(ad>w*2.6f)continue;float u=head-S[i];
  if(u<-w*1.8f)continue;
  float hh=0,p=0;
  { /* trough left behind */ float k=ss((u-len*.8f)/(len*.35f))*wake;if(k>0){float g=ad/(w*1.05f);hh+=k*(-15*expf(-g*g*1.6f)+10*expf(-(g-1.35f)*(g-1.35f)*9));}}
  float ta=u<w?sqrtf(cl(1-(1-u/w)*(1-u/w))):1; if(u<0)ta=0; float tail=1-ss((u-len*.45f)/(len*.6f));
  float ww=w*(.35f+.65f*ta)*(.55f+.45f*tail); if(u>=0&&tail>0&&ta>0){float q=1-(ad/ww)*(ad/ww);if(q>0){float b=powf(q,.5f+1.3f*(1-tail));
    float seg=S[i]/34.f+ .28f*(1-b); float f=seg-floorf(seg); float ring=1-.20f*expf(-f*f*60)-.20f*expf(-(1-f)*(1-f)*60);
    float cv=cl(b*2.5f)*tail*ta; H[i]*=1-cv*.92f; hh=hh*(1-b*tail)+amp*b*ring*ta*tail; p=cl(b*2.2f)*cl(tail*1.6f)*ta;}}
  /* sand pushed up at bow and flanks */
  float r=sqrtf(d*d+(u<0?u*u:0));float e=(r-ww*1.12f)/(w*.28f);hh+=11*expf(-e*e)*tail*(u<0?1:cl(ta+.4f));
  H[i]+=hh; if(p>0){p=cl((p-N[i]*.9f-.02f)*6)*.97f;for(int k=0;k<3;k++)C[3*i+k]+=(rgb[k]-C[3*i+k])*p;}
 }}
/* light the sand. sun comes from the left/top (flip=1: right/top) */
static uint8_t LUT[4097];static int lr=0;
void shade(int w,int h,const float*H,const float*C,const float*G,const float*DU,float t,float wind,float m,float k,const float*sun,const float*amb,float gain,int flip,uint8_t*out,float*S){
 if(!lr){for(int i=0;i<=4096;i++){float v=powf(i/4096.f,.4545f)*255;LUT[i]=(uint8_t)(v+.5f>255?255:v+.5f);}lr=1;}
 for(int y=0;y<h;y++){const float*hr=H+(size_t)y*w;float*s=S+(size_t)y*w;const float*u=y?s-w:s;
  if(!flip){s[0]=hr[0];for(int x=1;x<w;x++){float p=s[x-1]*(1-m)+u[x-1]*m-k;s[x]=p>hr[x]?p:hr[x];}}
  else{s[w-1]=hr[w-1];for(int x=w-2;x>=0;x--){float p=s[x+1]*(1-m)+u[x+1]*m-k;s[x]=p>hr[x]?p:hr[x];}}}
 float lz=k/sqrtf(1+m*m),L=sqrtf(1+m*m+k*k);float lx=(flip?1:-1)/L,ly=-m/L;lz=k/L;
 int off=(int)(t*wind);
#pragma omp parallel for schedule(static)
 for(int y=1;y<h-1;y++){ float D[w],AO[w],SP[w],GR[w],DD[w]; size_t r=(size_t)y*w; const float*h0=H+r,*hu=h0-w,*hd=h0+w,*sr=S+r,*g=G+r;
  if(wind!=0)for(int x=0;x<w;){int xx=((x-off)%w+w)%w; int e=(xx/9+1)*9; if(e>w)e=w; int n=e-xx; if(n>w-x)n=w-x; memcpy(DD+x,DU+(size_t)((y+xx/9)%h)*w+xx,n*4); x+=n;}
  else memset(DD,0,sizeof DD);
  for(int x=1;x<w-1;x++){float gx=(h0[x+1]-h0[x-1])*.5f*gain,gy=(hd[x]-hu[x])*.5f*gain;float iv=1/sqrtf(1+gx*gx+gy*gy);
   float d=(-gx*lx-gy*ly+lz)*iv/lz;d=d<0?0:d;d=d>2.4f?2.4f:d; float q=(sr[x]-h0[x])*.55f;q=q<0?0:q;q=q>1?1:q;d*=1-q;
   D[x]=d;AO[x]=.75f+.25f*iv;SP[x]=(g[x]>.9985f&&d>.8f)?.55f:0;GR[x]=.86f+.28f*g[x];}
  const float*cr=C+3*r;uint8_t*o=out+3*r; float V[3][w];
  for(int c=0;c<3;c++){float am=amb[c],su=sun[c];float*v_=V[c];for(int x=1;x<w-1;x++){float k_=cr[3*x+c];float v=k_*GR[x]*(am*AO[x]+su*D[x])+SP[x]*su+DD[x]*su*(.05f+k_*.55f);
   v=v<0?0:v;v*=.80f;v=v*(1+v*.10f)/(1+v*.62f);v=v>1?1:v;v_[x]=v*4096.f;}}
  for(int x=1;x<w-1;x++){o[3*x]=LUT[(int)V[0][x]];o[3*x+1]=LUT[(int)V[1][x]];o[3*x+2]=LUT[(int)V[2][x]];}
 }}

void nearest(int w,int h,int ox,int oy,int n,const float*P,const float*Q,float*S,float*D){
#pragma omp parallel for schedule(static)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){float b=1e12f;int j=0;float px=x-ox,py=y-oy;
  for(int i=0;i<n;i++){float a=P[2*i]-px,c=P[2*i+1]-py,d=a*a+c*c;if(d<b){b=d;j=i;}}
  float s=Q[j],best=b;for(int e=-1;e<1;e++){int i=j+e;if(i<0||i+1>=n)continue;float ux=P[2*i+2]-P[2*i],uy=P[2*i+3]-P[2*i+1],l=ux*ux+uy*uy;float k=((px-P[2*i])*ux+(py-P[2*i+1])*uy)/l;if(i>0||k>0)k=k<0?0:k;k=k>1?1:k;
   float a=P[2*i]+ux*k-px,c=P[2*i+1]+uy*k-py,d=a*a+c*c;if(d<best){best=d;s=Q[i]+(Q[i+1]-Q[i])*k;}}
  S[(size_t)y*w+x]=s;D[(size_t)y*w+x]=sqrtf(best);}}
