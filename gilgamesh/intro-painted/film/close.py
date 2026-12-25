"""the close-ups: what happens in each of them, and its own camera, focus and light.  python3 close.py name r1,r2,.. [scale] -> sheet"""
import sys,os; from shots import *
NAME=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in [s[0] for s in SHOTS] else os.environ.get('SHOT','king'); os.environ['CLAY_K']=str(KS_.get(NAME,3))
from macro import *; from film import IQ,Q,king,wrath,sorrow,sea,fire
from flakes import Chips
from paintlib import PALA
SH=dict((s[0],s) for s in SHOTS)
class MChips(Chips):
    """loose paint seen from close by"""
    def __init__(s,c,sel,tab,every=1.,seed=0,wind=(1,-.16),speed=1.):
        fl=c.fl; r=np.random.default_rng(900+c.k+seed); x=(fl[:,0]*K-c.w[0]).astype(int); y=(fl[:,1]*K-c.w[1]).astype(int); g=(x>=0)&(y>=0)&(x<c.W)&(y<c.h); fl,x,y=fl[g],x[g],y[g]; I=(c.memo[1]&255); L=I[y,x]; g=sel(L)&(L!=29)&(r.random(len(x))<every); fl,x,y,L=fl[g],x[g],y[g],L[g]; n=len(fl); s.n=n
        s.p=np.column_stack([x,y]).astype(float); s.r=fl[:,3]*K*r.uniform(.75,1.12,n); s.t0=pl_lift(fl[:,2],tab)+r.uniform(-.03,.05,n); s.life=r.uniform(1.0,2.1,n); nv=c.nv[y,x]/255.-.5; s.c=PALA[L]*(1+.34*nv)[:,None]; s.v=np.column_stack([r.uniform(.30,1.0,n)*wind[0],r.normal(wind[1],.20,n)])*S*speed; s.up=r.uniform(50,300,n)*K; s.sw=r.uniform(8,46,n)*K; s.ph=r.uniform(0,6.28,(n,3)); s.om=np.column_stack([r.normal(0,7,n),r.normal(0,7,n),r.normal(0,4,n)]); s.k=r.integers(5,8,n); s.rad=r.uniform(.60,1.12,(n,7)); s.a0=r.uniform(0,6.28,n); s.ja=r.uniform(-.36,.36,(n,7)); s.el=r.uniform(.6,1.0,n); s.r=s.r*r.choice([1,.8,.5],n,p=[.45,.35,.2]); s.z0=c.H[y,x]+1.5*K
from flakes import lift_time as pl_lift
TAB=FM.TAB; GAIN=dict(bite=1.28,sees=1.22,hands=1.12,grief=1.10,faces=1.05,king=1.05)      # faces and hands may be a little brighter than the wide shots
class Shot:
    def __init__(s,name):
        s.n=name; s.sh=SH[name]; s.rate=s.sh[4]
        if name=='open': s.xk=-.62; s.c=Raw(s.xk,-.76,-.28,.44,.30)
        else: s.k,*w=WINDOW[name]; s.c=Close(s.k,*w); s.xk=0
        s.chips=None
    def cam(s,r): q=smooth(s.sh[5],r); q[0]-=s.xk; return q
    def pose(s,r):
        t=IQ(r); c=s.c; n=s.n; R3=lambda *a:tuple(np.round(np.hstack(a),4)); soft=lambda d,k:d-k*(1-math.exp(-d/k)) if d>0 else 0
        if n=='open': c.write(r)
        elif n=='king': q=king(t); c.set(p1(soft(t-6.3,.3),0,*q),tag=R3(soft(t-6.3,.3),*q))
        elif n=='touch': f=1.; c.set(p2(f,max(t-12.4,0),eio(seg(t,14.75,15.75))),g_enk(1-GOUT(t,T_IN)))
        elif n=='faces': a=.022*math.sin((r-18.8)*2*math.pi*2.3)*math.sin((r-18.8)*7.1+1)-.012; c.set(p3(a))
        elif n=='cedar': d=soft(min(max(t-22.3,0),4.2),.35); c.set(p4(d*2.0,-.26+.150*d))
        elif n=='wrath': u=seg(t,27.3,29.7); u=.5*u+.5*eio(u); e=eo(seg(t,29.6,30.1)); cr=eo(seg(t,31.0,31.7)); k=eio(seg(t,30.15,30.45)); c.set(p5(u,e,cr,k,*wrath(t)))
        elif n in('hands','grief'): m=seg(t,38.0,40.8)**1.15; b=seg(t,41.0,43.1); c.set(p6(m,b,sorrow(t)),g_enk(GOUT(t,T_OUT)))
        elif n in('bite','sees'): c.set(sea(r))
        elif n=='years': c.set(sea(r),ALL*GOUT(t,T_END))
    def fly(s,c,t,P,w,h,o,z,vel,lens,part):
        if s.n=='hands':
            if s.chips is None: s.chips=[MChips(c,lambda L:(L>=20)&(L<29),TAB(T_OUT),1.,q,(1,-.13),.80) for q in(0,1)]
        elif s.n=='years':
            if s.chips is None: s.chips=[MChips(c,lambda L:L>=0,TAB(T_END),.55,q,(1,-.10),.9) for q in(0,1)]
        for q in s.chips or []: q.draw(IQ(t),P,w,h,o,z,vel,q.z0,P[7:10],P[10:13],P[13:16],dt=.55/60*s.rate,lens=lens,part=part)
    def frame(s,r,w=1920,h=1080,pose=True):
        if pose: s.pose(r)
        dt=.55/60*s.rate; L=light(r); k={}; t=IQ(r)
        if s.n=='open': st=lambda q:(q[0]-s.xk,*q[1:]); k=dict(stylus=(st(s.c.sg.reed(r,RAW+.003)),st(s.c.sg.reed(r+dt,RAW+.003))),seal=(REST_,1,0,0))
        if s.n=='wrath': lp,lam=fire(t); k=dict(lamp=((lp[0],lp[1],lp[2]),lam))
        if s.n in('hands','years'): k['fly']=s.fly
        if s.n=='cedar': k['blur']=(34,15)
        if s.n in GAIN: k['expo']=L[14]*GAIN[s.n]
        return s.c.frame(r,s.cam(r),L,w,h,cam2=s.cam(r+dt),**k)
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[3]) if len(sys.argv)>3 else .5; a=time.time(); q=Shot(NAME); print(NAME,q.c.W,q.c.h,'start',round(time.time()-a,1)); o=[]
    for r in ts: a=time.time(); q.pose(r); b=time.time(); o.append(q.frame(r,int(1920*sc_),int(1080*sc_),False)); print(r,'pose %.2f render %.2f'%(b-a,time.time()-b),flush=True)
    while len(o)%2: o.append(o[0]*0)
    cv2.imwrite(f'cu_{NAME}.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)])[...,::-1],[1,91])
