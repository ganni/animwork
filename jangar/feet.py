# finds riders and walkers whose legs move while they stay in one place (or slide backwards). No pictures are drawn.
import sys,os,importlib
import eng,rig,redo,props
from redo import *
import film,cine
REC=[]; GR=[]
class D:
    def __init__(s,g): s.g=g; s.im=np.zeros((4,4,4),np.uint8)
    def __getattr__(s,k): return getattr(s.g,k)
gi=rig.Lazy.__getitem__
def getit(s,i): return D(s) if hasattr(s,'gait') else gi(s,i)
rig.Lazy.__getitem__=getit
C=type(Fr(8))
def nb(self,sp,x=0,y=0,k=1.,*a,**kw):
    if isinstance(sp,D): REC.append(('ride',id(sp.g),str(sp.g.who)+'/'+sp.g.gait,sp.g.fl,x,k,kw.get('a',1)))
C.b=nb
od=rig.Fig.draw
def dr(s,f,x,y,k=None,*a,**kw):
    if s.legs in('walk','run') and kw.get('u') is None: REC.append(('fig',id(s),s.n+'/'+s.legs,s.flip,x,k or s.K,kw.get('al',1)))
    return od(s,f,x,y,k,*a,**kw)
rig.Fig.draw=dr
for c in sorted(f[:-3] for f in os.listdir('.') if f.startswith('ch') and f.endswith('.py')):
    m=importlib.import_module(c); m.strip=lambda f,sp,off,y,d=1.,w=2400,**k:GR.append((y,off))
def chk(n):
    s=film.D_[n](); cuts=[k[0] for k in cine.CAM.get(n,[(0,),(99,)])[::2]]; P={}; out={}; f=Fr(8)
    if not hasattr(s,'pic'): return n,[]
    t=0.05; dt=.1
    while t<s.dur:
        REC.clear(); GR.clear(); f.cam=cine.cam(n,t); s.pic(f,t); g=max(GR)[1] if GR else 0; seen={}
        for K,i,w,fl,x,k,a in REC:
            j=seen.get(i,0); seen[i]=j+1; q=(i,j)
            if a<.3: continue
            if q in P and P[q][0]>t-dt*1.5 and sum(c<=t for c in cuts)==P[q][4]:
                v=((x-P[q][1])+(g-P[q][3]))/dt*fl; lim=170*k if K=='ride' and 'gallop' in w else 45*k if K=='ride' and 'walk' in w else 0 if K=='ride' else (90 if 'run' in w else 25)*k
                if abs(v)<3000 and v<lim and lim: out.setdefault((w,q),[]).append((round(t,2),round(v)))
            P[q]=(t,x,0,g,sum(c<=t for c in cuts))
        t+=dt
    return n,[(w,r[0][0],r[-1][0],len(r),round(sum(v for _,v in r)/len(r))) for (w,_),r in out.items() if len(r)>=4]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:
        for n,r in p.imap(chk,[n for n in film.NAMES if n[0]!='x'],chunksize=1):
            if r: print(n,sorted(set(r)))
