"""clay strip, textures, captions -> work/*.npy"""
import os,sys,time; from scenes import *
from paintlib import *
from paintlib import paint as paint_
from sc import _p,_l,_u
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
if not os.path.exists('work/wn.npy'): np.save('work/wn.npy',noises(1)[0][200:1224,300:1324]); wear_texture(np.load('work/wn.npy'))
os.makedirs('work',exist_ok=True); g=np.random.default_rng(11); t0=time.time()
sv=lambda n,a:np.save(f'work/{n}.npy',np.ascontiguousarray(a))
def noise(h,w,cell,oct=4,fall=.5,seed=0,st=(1,1)):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1
    for i in range(oct):
        c=max(cell/2**i,2); q=r.normal(0,1,(int(h/c/st[1])+3,int(w/c/st[0])+3)).astype(np.float32); o+=a*cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC); a*=fall
    return o/1.2
def tile(n,lo,hi,seed,pw=1.0):
    """seamless band-limited noise"""
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.normal(0,1,(n,n))); k=np.hypot(np.fft.fftfreq(n)[:,None]*n,np.fft.rfftfreq(n)[None]*n); k[0,0]=1; m=np.exp(-(k/hi)**2)*(1-np.exp(-(k/lo)**2))/k**pw; q=np.fft.irfft2(f*m,(n,n)); return (q/q.std()).astype(np.float32)
# --- tiles
sv('grain',tile(1024,20,300,1,.6)*1.1+tile(1024,150,500,2,.2)*.5)
n=1024; y,x=np.mgrid[0:n,0:n].astype(np.float32); k=16; u=x/n*k; v=y/n*k; over=((np.floor(u)+np.floor(v))%2)
fu,fv=u%1-.5,v%1-.5; hor=np.sqrt(np.clip(1-(fv/.47)**2,0,1)); ver=np.sqrt(np.clip(1-(fu/.47)**2,0,1)); hw=np.cos(np.pi*fu)*.8+.2; vw=np.cos(np.pi*fv)*.8+.2
A=hor*(.45+.55*hw)*np.where(over>0,1,.45); B=ver*(.45+.55*vw)*np.where(over>0,.45,1); mat=np.maximum(A,B); fib=tile(n,40,400,5,.3); sv('mat',(mat*24+fib*.8).astype(np.float32)); r=np.random.default_rng(3); ca=np.repeat(np.repeat(r.uniform(.72,1.05,(k,k)),n//k,0),n//k,1); sv('matc',np.clip((mat*.75+.22)*ca*(1+fib*.09)*200,0,255).astype(np.uint8))
n=1536; a=tile(n,3,40,21,1.2); b=tile(n,6,90,22,1.0); c_=tile(n,40,500,23,.5); m=np.clip(.45+.20*a+.12*b+.05*c_,0,1)[...,None]
lap=np.array([.085,.165,.42])*(1-m)+np.array([.165,.32,.70])*m; vein=np.clip(1-np.abs(tile(n,3,30,24,1.3))*9,0,1)*np.clip(tile(n,2,12,25,1.2)-.55,0,1); lap=lap*(1-vein[...,None]*.75)+np.array([.78,.80,.86])*vein[...,None]*.75; lap*=1+.05*c_[...,None]
pyr=np.clip((tile(n,80,420,26,.2)-2.35)*3,0,1)*np.clip(tile(n,3,16,27,1.1)+.35,0,1); sv('lapis',np.dstack([np.clip(lap,0,1),np.clip(pyr*1.6,0,1)]).__mul__(255).astype(np.uint8))
n=1024; r=np.random.default_rng(5); lf=np.full((n,n),255,np.uint8)
for i in range(330):
    X,Y=r.uniform(0,n,2); an=r.uniform(0,180); L=r.uniform(26,60)
    for dx in(-n,0,n):
        for dy in(-n,0,n): cv2.ellipse(lf,(int(X+dx),int(Y+dy)),(int(L),int(L*.22)),an,0,360,0,-1)
pad=np.pad(lf,64,'wrap'); sv('leaves',cv2.GaussianBlur(pad,(0,0),9)[64:-64,64:-64])
q=np.minimum(np.abs(tile(n,3,8,31,.8)),np.abs(tile(n,3,8,32,.8))); sv('caust',np.clip(255*np.exp(-q*3.0),0,255).astype(np.uint8))
print('tiles',time.time()-t0)
# --- the slab
xs=(np.arange(MW)/S+X0).astype(np.float32); ys=(YT-np.arange(MH)/S).astype(np.float32)
w1=lambda L,c,o,s:noise(1,L,c,o,.55,s)[0]
top=.655+.010*w1(MW,900,5,41); bot=-.800+.011*w1(MW,800,5,42); left=-1.335+.016*w1(MH,500,5,43); right=15.44+.050*w1(MH,420,6,44)+.02*np.sign(w1(MH,160,2,45))*w1(MH,60,2,46)
raw=np.empty((MH,MW),np.float32); n1=noise(MH,MW,700,4,.5,51); n2=noise(MH,MW,46,3,.6,52,(3,1)); n3=noise(MH,MW,9,2,.6,53); surf=(n1*5.0+n2*1.0+n3*.42).astype(np.float32); del n1,n2,n3
Rr=.115*S; Rb=.050*S; rough=cv2.GaussianBlur(noise(MH,MW,120,2,.5,57)*8+noise(MH,MW,20,2,.5,58)*.35,(0,0),7)
for j in range(0,MH,256):
    Y=ys[j:j+256,None]; d=np.minimum(np.minimum(top[None]-Y,Y-bot[None]),np.minimum(xs[None]-left[j:j+256,None],1e9))*S; dr=(right[j:j+256,None]-xs[None])*S; q=rough[j:j+256]; dd=np.clip(d+q*.9*np.clip(1-d/(1.4*Rr),0,1),0,Rr); f=np.sqrt(np.maximum(1-(1-dd/Rr)**2,0))**1.15; Hh=(RAW-TABLE)*S; e=TABLE*S+Hh*f+surf[j:j+256]*np.clip(d/40+.3,0,1); d2=np.clip(dr+q*2.6,0,Rb); f2=(d2/Rb)**.55; e=np.minimum(e,TABLE*S+Hh*f2+surf[j:j+256]+q*1.3*np.clip(1-dr/(2.2*Rb),0,1)); raw[j:j+256]=np.where((d>0)&(dr>0),np.maximum(e,TABLE*S),TABLE*S)
mt=np.load('work/mat.npy'); isT=raw<=TABLE*S+.5
for j in range(0,MH,256): raw[j:j+256]+=np.where(isT[j:j+256],mt[(np.arange(j,min(j+256,MH))%1024)[:,None],(np.arange(MW)%1024)[None]],0)
# small pits, straws and hairline cracks in the untouched clay
for i in range(2600):
    X,Y=g.uniform(20,MW-20),g.uniform(.22*S,MH-.26*S); r_=g.uniform(1.5,5); c=np.s_[max(0,int(Y)-8):int(Y)+8,max(0,int(X)-8):int(X)+8]; yy,xx=np.mgrid[c]; 
    if abs(YT-Y/S-CAPY)<.105: continue                      # no pits near the captions: they read as accents
    if xx.size: raw[c]-=np.where(raw[c]>0,np.clip(1-((xx-X)**2+(yy-Y)**2)/r_**2,0,1)*r_*.7,0)
sv('raw',raw); print('raw',time.time()-t0)
tex=(surf*.42).astype(np.float32); sv('tex',tex[int(py(.56)):int(py(-.56))]); del isT
# --- the rolled frieze (each panel as the seal leaves it)
r0,r1=int(round(py(.5))),int(round(py(.5)))+S; HP=np.zeros((MH,MW),np.float32); w=round(PW*S); HN=np.zeros((MH//2,MW//2),np.float32)
first=[None,p1,lambda:p2(0),lambda:p3(0),lambda:p4(0,-.26),lambda:p5(0),lambda:p6(0,0),lambda:p7(0,-.47),p8,p9]; KEEP=[]
for k in range(1,10):
    X=int(round(px(k*PW-PW/2))); X-=X%2; b,I,T=compose(k,first[k]()); e=min(w,MW-X); HP[r0:r1,X:X+e]=b[:,:e]; KEEP.append((k,b,I,T,X,e)); q=cv2.resize(cv2.GaussianBlur(b+T.astype(np.float32)/255*6.5,(0,0),2.3),(w//2,S//2),interpolation=cv2.INTER_AREA); HN[r0//2:r0//2+S//2,X//2:X//2+e//2]=q[:,:e//2]
np.save('work/hp2.npy',HN)
def ao8(b): return (np.clip(ao(np.ascontiguousarray(cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))*.5,(2,6,18,45)),0,1)*255).astype(np.uint8)
sv('aor',ao8(np.maximum(raw,-120))); 
sv('aop',ao8(HP)); print('ao',time.time()-t0,HP.max()/S)
# --- colour of the clay
h2,w2=MH//2,MW//2; c1=noise(h2,w2,420,4,.55,61); c2=noise(h2,w2,60,3,.6,62,(3.5,1)); c3=noise(h2,w2,5,2,.7,63); v=1+.055*c1+.035*c2+.03*c3; alb=np.dstack([188*v+3*c1,163*v,133*v-4*c1]); sp=(g.random((h2,w2))>.99965).astype(np.float32); sp=cv2.GaussianBlur(sp,(0,0),1.1)*7; alb*=(1-.35*np.clip(sp,0,1))[...,None]; sv('alb',np.clip(alb,0,255).astype(np.uint8))
xf=np.linspace(X0,X1,w2,dtype=np.float32); dry=np.interp(xf,[-1,3,9,12,14],[1,.85,.6,.45,.22]); sv('wet',np.clip((.62+.22*noise(h2,w2,300,4,.6,65))*dry[None]*255,0,255).astype(np.uint8))
print('colour',time.time()-t0)

# --- the colour the stone leaves behind
y=np.arange(MH); d=np.minimum(y-r0,r1-1-y).astype(np.float32); bw=np.clip((d+7)/14,0,1); bw=bw**2*(3-2*bw); bwp=np.ascontiguousarray(bw[r0:r1],np.float32); A0=np.load('work/alb.npy'); h2=MW//2*3; AP=np.ascontiguousarray(np.repeat(np.repeat(A0[r0//2:r0//2+S//2],2,0),2,1)[:S,:MW])
for k,b,I,T,X,e in KEEP:
    g_=np.zeros(256,np.float32)
    if k==2: g_[20:30]=1.
    th=paint_(k,b,I,T,low(b),g_,1.,bwp,ct.cast(A0.ctypes.data+(r0//2)*h2+(X//2)*3,u8p),h2,ct.cast(AP.ctypes.data+X*3,u8p),MW*3,0,e); HP[r0:r1,X:X+e]+=cv2.GaussianBlur(th,(0,0),.6)[:,:e]
sv('albp',AP); sv('hp',HP); print('paint',time.time()-t0)
