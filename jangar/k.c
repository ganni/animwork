#include <stdint.h>
#include <math.h>
static inline int imin(int a,int b){return a<b?a:b;} static inline int imax(int a,int b){return a>b?a:b;}
/* clip the run of x where 0<=u0+ux*x<lim */
static void clipr(float u0,float ux,float lim,int*a,int*b){ if(fabsf(ux)<1e-7f){if(u0<0||u0>=lim)*b=*a;return;} float p=(0-u0)/ux,q=(lim-u0)/ux; if(p>q){float s=p;p=q;q=s;} *a=imax(*a,(int)ceilf(p)); *b=imin(*b,(int)floorf(q)+1); while(*a<*b){float v=u0+ux**a;if(v>=0&&v<lim)break;++*a;} while(*b>*a){float v=u0+ux*(*b-1);if(v>=0&&v<lim)break;--*b;} }
/* premultiplied RGBA sprite, m = inverse map (dst->src), R = reveal times */
void blit(uint8_t*F,int W,int x0,int y0,int x1,int y1,const uint8_t*S,int sw,int sh,const float*m,float al,const float*R,float t,float soft,const float*mul){
 for(int y=y0;y<y1;y++){ float u0=m[1]*y+m[2]-.0f,v0=m[4]*y+m[5]; int a=x0,b=x1; clipr(u0,m[0],sw-1.001f,&a,&b); clipr(v0,m[3],sh-1.001f,&a,&b);
  uint8_t*d=F+3*((long)y*W+a); int ux=(int)(m[0]*65536),vx=(int)(m[3]*65536); int u=(int)((u0+m[0]*a)*65536),v=(int)((v0+m[3]*a)*65536); int umax=(sw-1)*65536-1,vmax=(sh-1)*65536-1;
  int ial=(int)(al*256+.5f); int M0=(int)(mul[0]*256),M1=(int)(mul[1]*256),M2=(int)(mul[2]*256);
  for(int x=a;x<b;x++,d+=3,u+=ux,v+=vx){ int uu=u<0?0:u>umax?umax:u,vv=v<0?0:v>vmax?vmax:v; int i=uu>>16,j=vv>>16,fx=(uu>>8)&255,fy=(vv>>8)&255; const uint8_t*p=S+4*((long)j*sw+i),*q=p+4*sw;
   int w11=fx*fy>>8,w10=fy-w11,w01=fx-w11,w00=256-fx-fy+w11; int A=(p[3]*w00+p[7]*w01+q[3]*w10+q[7]*w11)>>8; if(!A)continue;
   int k=ial; if(R){float r=(t-R[(long)j*sw+i])/soft; if(r<=0)continue; if(r<1)k=(int)(k*r*r*(3-2*r));}
   int c0=(p[0]*w00+p[4]*w01+q[0]*w10+q[4]*w11)>>8,c1=(p[1]*w00+p[5]*w01+q[1]*w10+q[5]*w11)>>8,c2=(p[2]*w00+p[6]*w01+q[2]*w10+q[6]*w11)>>8;
   c0=c0*M0>>8;c1=c1*M1>>8;c2=c2*M2>>8; int ia=65280-A*k; /* 255*256 */
   int r0=(d[0]*(ia+(ia>>8))+c0*k*256+32768)>>16,r1=(d[1]*(ia+(ia>>8))+c1*k*256+32768)>>16,r2=(d[2]*(ia+(ia>>8))+c2*k*256+32768)>>16; d[0]=r0>255?255:r0;d[1]=r1>255?255:r1;d[2]=r2>255?255:r2;
 }}}
/* soft shadow: single channel, darkens */
void shad(uint8_t*F,int W,int x0,int y0,int x1,int y1,const uint8_t*S,int sw,int sh,const float*m,float al){
 for(int y=y0;y<y1;y++){ float u0=m[1]*y+m[2],v0=m[4]*y+m[5]; int a=x0,b=x1; clipr(u0,m[0],sw-1.001f,&a,&b); clipr(v0,m[3],sh-1.001f,&a,&b);
  uint8_t*d=F+3*((long)y*W+a); int ux=(int)(m[0]*65536),vx=(int)(m[3]*65536); int u=(int)((u0+m[0]*a)*65536),v=(int)((v0+m[3]*a)*65536); int umax=(sw-1)*65536-1,vmax=(sh-1)*65536-1; int k=(int)(al*256);
  for(int x=a;x<b;x++,d+=3,u+=ux,v+=vx){ int uu=u<0?0:u>umax?umax:u,vv=v<0?0:v>vmax?vmax:v; int i=uu>>16,j=vv>>16,fx=(uu>>8)&255,fy=(vv>>8)&255; const uint8_t*p=S+(long)j*sw+i,*q=p+sw;
   int w11=fx*fy>>8,w10=fy-w11,w01=fx-w11,w00=256-fx-fy+w11; int A=((p[0]*w00+p[1]*w01+q[0]*w10+q[1]*w11)>>8)*k>>8; if(!A)continue; int z=256-A; d[0]=d[0]*z>>8;d[1]=d[1]*z>>8;d[2]=d[2]*z>>8;
 }}}
