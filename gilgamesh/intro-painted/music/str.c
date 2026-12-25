// plucked gut string: fractional-delay loop with loss, pick position, slow pitch settle and a light bridge buzz
#include <math.h>
#include <stdlib.h>
#include <string.h>
void pluck(float*out,int n,float sr,float f,float vel,float pos,float bright,float t60,float buzz,unsigned seed){
  int M=(int)(sr/f*1.2f)+64; float*d=calloc(M,4); int L=(int)(sr/f); unsigned s=seed*747796405u+1; float lp=0; float a=.10f+.75f*bright*(.55f+.45f*vel);
  float*e=calloc(L+1,4); float mean=0; for(int i=0;i<L;i++){ s^=s<<13;s^=s>>17;s^=s<<5; float w=((s&0xffff)/32768.f-1); float tri=(i<L*pos)? i/(L*pos):(L-i)/(L*(1-pos)); lp+=a*(w*.55f+tri*1.1f-lp); e[i]=lp; mean+=lp; } mean/=L; for(int i=0;i<L;i++)e[i]=(e[i]-mean);
  for(int i=0;i<L;i++){ int k=i-(int)(L*pos); e[i]=e[i]-(k>=0? .55f*e[k]:0); } for(int i=0;i<L;i++) d[i]=e[i]*vel; int w=L; float y1=0,ap=0,apx=0; float g=powf(10,-3.f/(f*t60)); float dmp=.5f-.42f*bright; float dc=0,px=0;
  for(int i=0;i<n;i++){ float t=i/sr; float ff=f*(1+.0035f*vel*expf(-t*9)); float del=sr/ff-.5f-dmp; int di=(int)del; float fr=del-di; float r0=d[(w-di+M*4)%M],r1=d[(w-di-1+M*4)%M]; float x=r0+(r1-r0)*fr; float y=(1-dmp)*x+dmp*y1; y1=x; y*=g; if(buzz>0){ float lim=.16f; if(y>lim) y=lim+(y-lim)*(1-buzz); } d[w]=y; w=(w+1)%M; float o=y; dc=o-px+.997f*dc; px=o; out[i]+=dc; }
  free(d);free(e);(void)ap;(void)apx;}
