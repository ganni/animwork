# the film as a whole: order, times, captions, soft cuts inside scenes, and the changes between scenes
from cam import *
LET='abcdefghijkl'; ORDER=['o1','o2']
for i_,l_ in enumerate(LET,1): ORDER+=[f'x{i_}']+[n for n in S if n[0]==l_ and n[1:].isdigit()]
ORDER+=['z1']; LEAF=5.; DUR={n:(LEAF if n[0]=='x' else float(S[n]['d'])) for n in ORDER}; START={}; _u=0.
for n in ORDER: START[n]=_u; _u+=DUR[n]
TOTAL=_u
CUT=dict(a4=6.6,b1=6.2,b2=5.4,b3=6.,b8=4.8,b9=6.,c1=5.,c3=5.,c5=6.2,c7=5.4,d1=5.4,d2=5.,e1=6.,e2=5.,e4=5.8,e5=5.8,f2=5.4,f6=5.6,f7=4.5,f8=4.6,g1=5.6,g3=5.,g4=5.4,g5=6.6,g6=7.,g7=5.4,h1=6.,h2=5.2,h3=5.2,h5=6.2,h6=5.6,h7=6.,h8=6.,i1=6.6,i3=5.6,i4=6.4,i5=5.6,j1=5.,j2=4.4,j3=6.6,o2=4.)
HARD={k:[v] for k,v in CUT.items() if k not in('b9','c5','c7','f6','f7','o2')}; HARD.update(f8=[4.6,7.4],f6=[6.4],i2=[6.442],l2=[3.4,5.7],k2=[5.5])      # the picture itself changes here
def cut(n): return CUT.get(n,DUR[n]/2)
def alphas(n,t):
    c,d=cut(n),DUR[n]; return min(ss(.55,1.05,t),1-ss(c-.42,c-.06,t)),min(ss(c+.22,c+.72,t),1-ss(d-.45,d-.05,t))
def raw(n,t,cap=None):
    g=G(bg='#08070c'); g.lx,g.ly=960,360
    if n[0]=='x': card(g,int(n[1:]),t)
    else:
        play(n,g,t); tc=t if cap is None else cap
        if n!='o2': caption(g,S[n],*alphas(n,tc))
        else: caption(g,dict(c1='',c2=S[n]['c2']),0,min(ss(4.4,5.2,tc),1-ss(DUR[n]-.45,DUR[n]-.05,tc)))
    return g.develop()
SOFT=.24
class Scene:
    def __init__(s,n): s.n=n; s.h={}
    def frame(s,t):
        f=raw(s.n,t)
        for c in HARD.get(s.n,()):
            if c<=t<c+SOFT:
                if c not in s.h: s.h[c]=raw(s.n,c-.002)
                w=ss(0,1,(t-c+.012)/SOFT); f=cv2.addWeighted(s.h[c],1-w,f,w,0)
        return f
# ---- changes: a book leaf lifted away (chapters), a border of cloud drawn in gold, a lotus opening, or a slow dissolve
Y_,X_=np.mgrid[0:H,0:W].astype(np.float32); FT=np.tile(FOIL.astype(np.float32),(2,2))[:H,:W]
def scal(u,p): q=(u/p)%1.; return np.sqrt(np.clip(1-(2*q-1)**2,0,1))                    # row of round cloud lobes
_e=X_-86*scal(Y_+40,236)-30*scal(Y_+150,91)-.10*(Y_-540); CL=_e
_a=np.arctan2(Y_-520,X_-960); _r=np.hypot(X_-960,Y_-520); LO=_r-120*np.abs(np.cos(_a*6))**.7*np.clip(_r/420,0,1)-26*np.abs(np.sin(_a*12))*np.clip(_r/420,0,1)
FADE={'a3','b10','c4','d3','f1','f8','g5','g6','g7','h1','h2','h4','j1','k3','l2','l4','z1','o2'}; LOTUS={'a2','c7','e4','h9','i4','i6','j4','j5','k1','b5'}
def kind(n):
    p=ORDER[ORDER.index(n)-1]
    if n[0]=='x' or p[0]=='x': return 'leaf'
    return 'fade' if n in FADE else 'lotus' if n in LOTUS else ('cl' if ORDER.index(n)%2 else 'cr')
def seam(a,b,d):            # b shows where d<0; gold border along d=0, shadow on the old picture
    o=a.astype(np.float32); o*=(1-.6*np.exp(-np.clip(d,0,None)/30)*(d>0))[:,:,None]; m=np.clip(.5-d,0,1)[:,:,None]; o=o*(1-m)+b*m
    for c0,w in((-2.,9.),(-24.,2.6)):
        v=(d-c0)/w; k=np.clip((1-np.abs(v))*w*.8,0,1); h=.42+.62*np.sqrt(np.clip(1-v*v,0,1))*(1-.35*v)+FT*.0042; o=o*(1-k[:,:,None])+np.float32([230,182,80])*(h*k)[:,:,None]
    return np.clip(o,0,255).astype(np.uint8)
def change(a,b,u,kd):
    v=u*u*(3-2*u)
    if kd=='fade': 
        q=cv2.addWeighted(a,1-v,b,v,0); return (q*(1-.35*np.sin(pi*u))).astype(np.uint8)
    if kd=='leaf':          # the old leaf is lifted upward, as the long leaves of a sutra are
        y=int(round(H*v*1.03)); o=b.astype(np.float32); 
        if y<H:
            e=H-y; o[e:]*=(1-.75*np.exp(-np.arange(H-e,dtype=np.float32)/90))[:,None,None]; top=a[y:].astype(np.float32); sh=(.55+.45*np.clip(np.arange(e)[::-1]/260,0,1)**.7) if e<H else np.ones(e); top*=(1-(1-sh)*min(1,u*5))[:,None,None]; o[:e]=top; w=min(12,e)
            q=(np.arange(w)-w/2+.5)/(w/2+.01); o[e-w:e]=np.float32([230,182,80])*np.clip((.45+.6*np.sqrt(1-q*q))[:,None]+FT[:w]*.0042,0,1.1)[:,:,None]
        return np.clip(o,0,255).astype(np.uint8)
    if kd=='lotus': return seam(a,b,LO-(-160+v*1480))
    return seam(a,b,(CL if kd=='cl' else CL[:,::-1])-(-140+v*2420))
