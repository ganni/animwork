"""timeline, camera, light, captions; renders any moment of the film"""
import os,sys,time; from scenes import *
from paintlib import *
from paintlib import paint as paint_
from flakes import Chips
from sc import _p,_l,_u
from sc import _p,_l
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
HOLD=[(15.85,1.0),(55.2,2.4)]            # moments where the story waits (story time, how long)
def Q(t): return t+sum(h for a,h in HOLD if t>a)
def IQ(r):
    """story time at running time r"""
    for a,h in HOLD:
        if r<=a: return r
        r=max(r-h,a)
    return r
TC=(58.3,62.3)                         # the centuries
T_IN=(14.35,15.75); T_OUT=(35.2,37.9); T_END=(58.8,61.9)   # colour comes to Enkidu, leaves him, and in the end leaves everything
_r=ct.CDLL('/home/claude/g/r.so'); u8p=ct.POINTER(ct.c_uint8)
eio=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(u,0,1)); eo=lambda u:1-(1-np.clip(u,0,1))**3; seg=lambda t,a,b:float(np.clip((t-a)/(b-a),0,1))
def keys(K,t,ease=eio):
    if t<=K[0][0]: return np.array(K[0][1:],float)
    for a,b in zip(K,K[1:]):
        if t<=b[0]: u=ease((t-a[0])/(b[0]-a[0])); return np.array(a[1:],float)*(1-u)+np.array(b[1:],float)*u
    return np.array(K[-1][1:],float)
def smooth(K,t):
    """monotone-ish cubic through keys: the camera never stops dead"""
    T=[k[0] for k in K]; t=min(max(t,T[0]),T[-1]); i=min(max(np.searchsorted(T,t)-1,0),len(K)-2); P=np.array([k[1:] for k in K],float); h=np.diff(T); D=np.diff(P,axis=0)/h[:,None]
    M=np.zeros_like(P); 
    for j in range(1,len(K)-1):
        a,b=D[j-1],D[j]; M[j]=np.where(a*b>0,2*a*b/(a+b+1e-12*np.sign(a+b)+1e-15),0)
    u=(t-T[i])/h[i]; H=h[i]; return (2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*H*M[i]+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*H*M[i+1]
C=lambda k:k*PW
REST=.935
ROLL=[(0,REST),(5.0,REST),(7.7,C(1.5)+.05),(10.7,C(1.5)+.05),(12.8,C(2.5)+.05),(15.9,C(2.5)+.05),(17.8,C(3.5)+.05),(21.0,C(3.5)+.05),(22.9,C(4.5)+.05),(26.0,C(4.5)+.05),(27.7,C(5.5)+.05),(31.9,C(5.5)+.05),(34.1,C(6.5)+.05),(46.4,C(6.5)+.05),(48.1,C(7.5)+.05),(55.4,C(7.5)+.05),(57.5,C(8)+1.06),(80,C(8)+1.06)]
SW=lambda u:(lambda x:x*x*(3-2*x))(np.clip(u,0,1))
def contact(t): t=IQ(t); return float(keys(ROLL,t,SW)[0])
def engraved(t):
    """panel cut into the stone, the strip x where the present roll began, and whether printed parts move on to the next panel"""
    k=1; t=IQ(t)
    for i in range(1,len(ROLL)-1,2):
        (ta,xa),(tb,_)=ROLL[i],ROLL[i+1]
        if t>=tb: k=min(k+1,8); continue
        if t>ta: return k,xa,1 if k<8 else 0
        break
    return k,0,0
#      t     cx            cy    height tilt yaw
CAM=[(0,   -.06,         -.02, 1.02,  37, -13),(3.0,-.02,-.085,1.17,34,-9),(5.2,.12,-.10,1.28,32,-4),(6.7,C(1)-.33,-.06,1.26,31,3),(8.2,C(1)+.02,-.095,1.34,29,5),(9.2,C(1)-.03,-.085,1.30,28,3),(10.5,C(1)-.25,.20,.56,24,-4),
     (12.5,C(2)-.02,-.02,1.08,27,-6),(13.6,C(2)+.14,.02,.90,27,-8),(14.9,C(2)+.03,-.09,1.31,28,-3),(15.7,C(2)+.06,-.085,1.27,28,1),(17.7,C(3)-.02,.03,1.06,26,6),(18.7,C(3)+.01,.115,.63,25,3),(19.8,C(3)+.0,.08,.88,25,-2),(20.6,C(3),-.09,1.29,28,-5),(21.2,C(3)+.08,-.09,1.30,28,-4),
     (23.0,C(4)-.12,-.085,1.30,29,5),(24.9,C(4)+.06,-.085,1.28,29,1),(26.2,C(4)+.16,.05,.92,27,-3),(27.6,C(5)-.10,-.08,1.28,31,-6),(29.4,C(5)+.02,-.08,1.27,29,0),(30.6,C(5)+.115,.06,.70,24,0),(31.6,C(5)+.115,.05,.74,24,2),
     (33.6,C(6)-.02,-.03,1.18,27,6),(34.9,C(6)+.06,.07,.86,26,3),(36.4,C(6)+.17,.09,.70,25,0),(37.9,C(6)+.17,.08,.74,25,-2),(39.6,C(6)+.08,.03,.95,26,-2),(41.2,C(6)+.0,.01,.95,26,-3),(42.7,C(6)-.115,.02,.66,25,-5),(43.5,C(6)-.115,.02,.62,25,-5),(44.7,C(6)+.0,-.09,1.29,28,-5),(46.4,C(6)+.03,-.09,1.29,29,-5),
     (48.1,C(7)-.12,-.085,1.28,30,-3),(49.7,C(7)+.0,-.09,1.25,29,2),(51.2,C(7)+.10,-.18,.74,26,5),(53.4,C(7)+.15,-.19,.66,25,4),(55.0,C(7)+.20,-.045,.95,27,5),(57.3,C(8)+.02,.0,1.16,28,-6),(58.6,C(8)-.02,-.005,1.24,28,-5),(62.0,C(8)+.02,-.005,1.24,28,-4),(63.7,C(8)+.13,-.01,1.20,28,-4),(68.2,C(8)+.16,-.05,1.60,31,-5)]
def camera(t): return smooth(CAM,t)
#      t   sun dir x,y,z          sun colour          sky              horizon         wet gobo expo
LIGHT=[(0,  -1,-.30,.26, 2.1,1.2,.66, .14,.20,.33, .55,.36,.30, .9,0,1.0),(2.6,-1,-.34,.30, 3.6,2.25,1.22, .17,.23,.36, .95,.60,.38, .9,0,1.0),(5.4,-1,-.42,.36, 3.9,2.7,1.6, .24,.30,.42, .95,.68,.46, .9,0,1.0),
       (8,-.45,-1,.40, 4.2,3.15,2.0, .30,.37,.48, .95,.78,.58, .85,0,1.0),(11,.45,-1,.34, 4.5,3.2,1.95, .31,.39,.49, .95,.8,.6, .85,0,1.0),(15.5,-.50,-.95,.44, 4.2,3.3,2.2, .32,.41,.48, .95,.82,.6, .8,0,1.0),
       (18,-.10,-1,.40, 4.0,2.95,1.75, .30,.34,.43, .95,.76,.5, .75,0,1.0),(21,.12,-1,.38, 4.2,2.9,1.6, .29,.33,.42, .95,.74,.48, .72,0,1.0),(23.2,.22,-1,.56, 5.6,4.9,3.0, .23,.35,.30, .6,.7,.45, .7,.80,1.0),(26,.30,-1,.52, 5.4,4.2,2.3, .19,.29,.28, .6,.6,.4, .7,.80,1.0),
       (26.9,1,-.35,.44, 5.2,3.2,1.5, .20,.25,.28, .6,.42,.27, .68,.5,1.0),(28,.42,1,.37, 4.9,2.35,.95, .19,.19,.27, .58,.28,.17, .65,.2,1.0),(30.6,.35,1,.33, 2.9,1.10,.40, .11,.115,.19, .5,.21,.12, .65,0,1.0),(31.8,.35,1,.31, .30,.22,.26, .07,.085,.15, .16,.14,.18, .6,0,1.0),
       (34,-.35,-1,.40, 1.30,1.62,2.20, .09,.12,.20, .20,.27,.43, .55,0,1.24),(38.5,.10,-1,.38, 1.30,1.62,2.20, .085,.12,.20, .26,.42,.72, .5,0,1.26),(42.8,.50,-.88,.40, 1.62,1.92,2.45, .085,.12,.20, .62,.96,1.50, .5,0,1.18),(46.6,.25,-1,.38, 1.30,1.62,2.20, .09,.125,.21, .25,.40,.68, .5,0,1.26),
       (48.5,-.30,-1,.48, 1.65,2.05,2.30, .085,.165,.25, .20,.34,.43, .8,-.62,1.18),(54.5,-.70,-.90,.46, 1.9,2.2,2.3, .10,.175,.26, .28,.37,.44, .8,-.62,1.12),(56.9,-1,-.42,.30, 3.0,1.9,1.15, .20,.25,.38, .85,.55,.42, .35,0,1.0),(58.3,-1,-.46,.36, 4.0,2.8,1.65, .27,.33,.46, .98,.72,.5, .25,0,1.0),(62.3,-1,-.46,.36, 4.0,2.8,1.65, .27,.33,.46, .98,.72,.5, .25,0,1.0),(68,-1,-.50,.40, 4.2,3.05,1.85, .30,.37,.49, .98,.76,.55, .25,0,1.0)]
# small acting: what eyes, brows and hands do (story time)
def king(t): b=math.sin(math.pi*seg(t,9.72,10.02))**.8; k=eio(seg(t,9.98,10.35)); return .95*b,(.75*k,-.9*k),-5*k*(1-.0*b)
def wrath(t): return float(eio(seg(t,30.02,30.42))),float(eio(seg(t,30.12,30.60))*(1-.35*eio(seg(t,31.0,31.7))))
def sorrow(t): k=float(round(eio(seg(t,38.6,39.6))*1.0,3)); return (.35*k,-.35*k*float(eio(seg(t,41.3,42.2))))
def fire(t): k=eo(seg(t,29.5,30.3))*(1-eio(seg(t,31.15,31.75))); fl=1+.10*math.sin(t*23)+.07*math.sin(t*37+1); return (FX5,-.42,.20),np.array([4.4,1.5,.35])*k*fl*.85
def sea(r):
    """everything that happens on the water at running time r"""
    t=IQ(r); t7=t-2.8; tt=max(r-Q(47.1),0); sn=.405*eio(seg(t7,46.6,49.0))**.9+.012*math.sin((t7-49)*5)*(t7>49)*(1-eio(seg(t7,49.5,50.3)))+.62*seg(r-3.8,49.75,53.4)**1.35; bite=float(eio(seg(t7,49.78,50.52))); see=float(eio(seg(t7,50.15,50.95))); g=float(eio(seg(r-3.8,51.15,52.0))); v=float(eio(seg(r-3.8,53.3,54.9)))
    return p7(tt,-.47+.045*min(tt,7),bite,sn,seg(t7,49.0,49.2),see,g,v)
def light(t):
    """the light at t; in the centuries the sun goes over again and again, with nights between"""
    t=IQ(t); L=keys(LIGHT,t,lambda u:SW(u))
    if TC[0]<t<TC[1]:
        u=(t-TC[0])/(TC[1]-TC[0]); a=2*math.pi*4*(u*u*(3-2*u)*.55+u*.45); e=min(1,min(u,1-u)*9); w=.5+.5*math.sin(a); L[0]=-math.cos(a)*e-(1-e); L[1]=-.46-.40*abs(math.sin(a))*e; L[2]=.36+.22*max(math.sin(a),0)*e
        n=np.array([.42,.55,.88]); d=np.array([4.9,4.1,3.0]); b=np.array(L[3:6]); c=n*(1-2*w)+b*2*w if w<.5 else b*(2-2*w)+d*(2*w-1); L[3:6]=b*(1-e)+c*e; k=.42+.58*min(1,2*w); L[6:9]=np.array(L[6:9])*(1-e+e*k*np.array([1,1.02,1.12])); L[9:12]=np.array(L[9:12])*(1-e+e*k)
    return L
GOUT=lambda t,T:float(eio(seg(t,*T))*.45+seg(t,*T)*.55)
TAB=lambda T:(np.linspace(T[0],T[1],400),np.array([GOUT(x,T) for x in np.linspace(T[0],T[1],400)]))
def g_enk(v): g=np.zeros(256,np.float32); g[20:29]=v; g[29]=1; return g
# ---------------------------------------------------------------- letters pressed into the clay
FD='/home/claude/g/fonts/node_modules/@fontsource/'
def fontset(name): 
    out=[]
    for sub in('cyrillic','cyrillic-ext','latin'):
        p=f'{FD}{name}/files/{name}-{sub}-400-normal.woff2'; q=f'/home/claude/g/work/{name}-{sub}.ttf'
        if not os.path.exists(q): f=TTFont(p); f.flavor=None; f.save(q)
        out.append((q,set(TTFont(q).getBestCmap())))
    return out
def line(txt,size,track=0,name='forum',pad=0):
    """one mask per letter and where it sits; size is in world units"""
    fs=[(ImageFont.truetype(q,int(size*S)),c) for q,c in fontset(name)]; x=pad; o=[]
    for ch in txt:
        f=next((f for f,c in fs if ord(ch) in c),None)
        if f is None: raise SystemExit(f'no letter {ch!r}')
        o.append((ch,f,x)); x+=f.getlength(ch)+track*S
    w=int(x-track*S)+8+pad; h=int(size*S*1.5); m=np.zeros((h,w),np.uint8); idx=np.zeros((h,w),np.uint8); n=0
    for ch,f,X in o:
        im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((X+4,int(size*S*.15)),ch,font=f,fill=255); a=np.array(im); 
        if ch!=' ': m=np.maximum(m,a); idx[cv2.dilate(a,np.ones((5+2*pad+(8 if pad else 0),)*2))>0]=n; n+=1
    return m,idx,n
def press(m,depth,edge=5.0,blur=1.0):
    d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); u=np.clip(d/edge,0,1); return cv2.GaussianBlur((1-(1-u)**1.7)*depth*S,(0,0),blur).astype(np.float32)
class Words:
    def __init__(s,txt,x,y,size,t0,rate=.05,depth=.0115,track=.004,ink=1,kind='line',bold=0):
        s.t0,s.rate,s.kind=t0,rate,kind; m,s.idx,s.n=line(txt,size,track,pad=bold)
        if bold: K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bold+1,)*2); m=cv2.dilate(m,K)
        s.bold=bold; s.d=press(m,depth,edge=.0052*S); s.ink=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.0).astype(np.float32)*ink; h,w=m.shape
        ys=np.where(m.max(1)>127)[0]; s.x=int(px(x)-w/2); s.y=int(py(y)-(ys.min()+ys.max())/2); s.w,s.h=w,h; s.m=m
    def amt(s,t): return np.array([eo((t-s.t0-i*s.rate)/.26) for i in range(s.n)],np.float32)
# every wedge of the poem's first words, from its head to the end of its tail (drawn at 400 px to the em)
WEDGE=[(103,240,103,575),(185,297,187,470),(282,240,282,315),(325,365,105,575),
 (575,385,785,278),(575,435,845,570),(655,378,655,537),(740,330,800,372),(718,365,803,425),(695,402,808,478),(675,438,812,530),(815,240,815,575),(845,322,1148,322),(845,483,1165,483),(952,265,957,527),(1077,263,1077,340),(1077,345,1079,527),(1171,240,1171,575),
 (1310,370,1540,292),(1310,455,1567,542),(1448,413,1590,413),(1569,240,1569,575),
 (1810,287,2037,287),(1810,403,2037,403),(1810,519,2037,519),(2040,345,2236,345),(2040,461,2236,461),
 (2318,418,2783,418),(2372,319,2420,319),(2432,319,2480,319),(2688,319,2740,319),(2370,515,2420,515),(2430,515,2480,515),(2688,515,2740,515),
 (2890,241,3108,241),(2948,264,3008,380),(3022,393,2950,500),(3088,264,3148,380),(3162,393,3082,515),(2874,528,3160,528)]
T0W=[-5.55,-4.95,-4.55,-4.12]+[-3.62+.187*i for i in range(14)]+[-.90,-.68,-.48,-.27]+[.12+.150*i for i in range(18)]         # when the reed touches down
class Signs:
    """the poem's first words in cuneiform, pressed wedge after wedge"""
    kind="signs"
    def __init__(s,groups,x,y,size):
        q='/home/claude/g/work/cun.ttf'
        if not os.path.exists(q): f=TTFont(f'{FD}noto-sans-cuneiform/files/noto-sans-cuneiform-cuneiform-400-normal.woff2'); f.flavor=None; f.save(q)
        e=size*S/400; f=ImageFont.truetype(q,int(round(size*S))); w,h=int(3240*e),int(400*e); y00=200; m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); X=20
        for g in groups:
            for c in g: d.text((X*e,(350-y00)*e),c,font=f,fill=255,anchor='lm'); X+=f.getlength(c)/e
            X+=115
        m=np.array(m); s.n=len(WEDGE); s.t=list(T0W); sc_=max(1,int(e*.6)); Y_,X_=np.mgrid[0:h:sc_,0:w:sc_].astype(np.float32); best=np.full(Y_.shape,1e9,np.float32); idx=np.zeros(Y_.shape,np.uint8); s.head=[]
        for i,(a,b,c_,d_) in enumerate(WEDGE):
            ax,ay,bx,by=a*e,(b-y00)*e,c_*e,(d_-y00)*e; dx,dy=bx-ax,by-ay; L=math.hypot(dx,dy); u=np.clip(((X_-ax)*dx+(Y_-ay)*dy)/L**2,0,1); D=np.hypot(X_-ax-u*dx,Y_-ay-u*dy)/(1.25-.85*u); g=D<best; best[g]=D[g]; idx[g]=i
        s.idx=cv2.resize(idx,(w,h),interpolation=cv2.INTER_NEAREST); s.d=press(m,.030*size/.258,edge=.017*S*size/.258,blur=1.2*K**.6); s.ink=np.zeros((h,w),np.float32); s.x=int(px(x)-w/2); s.y=int(py(y)-(410-y00)*e); s.w,s.h=w,h; s.m=m
        for i,(a,b,c_,d_) in enumerate(WEDGE):
            ax,ay,bx,by=a*e,(b-y00)*e,c_*e,(d_-y00)*e; L=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/L,(by-ay)/L; q=min(24*e,L*.4); hx,hy=ax+ux*q,ay+uy*q; zz=float(s.d[min(max(int(hy),0),h-1),min(max(int(hx),0),w-1)]); s.head.append(((s.x+hx)/S+X0,YT-(s.y+hy)/S,zz/S,ux,-uy))      # where the corner of the reed goes in, how deep, and which way the tail runs
        s.head=np.array(s.head)
    def amt(s,t): return np.array([eo((t-a)/.10) for a in s.t],np.float32)
    def reed(s,t,z0):
        """tip and direction of the reed at t; it hops from wedge to wedge. z0: height of the clay"""
        T=s.t; H=s.head; n=len(T); ax=lambda i:(lambda v:v/np.hypot(*v))(np.array([H[i,3]*.50+.62,H[i,4]*.50-.50]))
        if t<T[0]: u=eio(1+(t-T[0])/.75); a=b=0; p=H[0,:2]+np.array([.10,-.03])*(1-u); d=ax(0); z=z0+.16*(1-u)**1.0-H[0,2]*eo((t-T[0])/.1+.0)
        else:
            i=min(int(np.searchsorted(T,t,side='right'))-1,n-1); dn=eo((t-T[i])/.09)
            if i==n-1: u=eio((t-T[i]-.18)/.9); p=H[i,:2]+np.array([.10,.42])*u; d=ax(i); z=z0-H[i,2]*dn*(1-min(u*9,1))+1.15*u**1.3
            else:
                g=T[i+1]-T[i]; a_=min(.11,g*.5); u=np.clip((t-T[i]-a_)/(g-a_),0,1); v=u*u*(3-2*u); p=H[i,:2]*(1-v)+H[i+1,:2]*v; d=ax(i)*(1-v)+ax(i+1)*v; d/=np.hypot(*d); hop=min(.045,.020+.10*np.hypot(*(H[i+1,:2]-H[i,:2]))); z=z0-H[i,2]*dn*(1-min(u*5,1))+hop*math.sin(math.pi*min(u,1))**.8
        el=R(47); return (p[0],p[1],z,d[0]*math.cos(el),d[1]*math.cos(el),math.sin(el),.0185*(H[0,2]/.0227 if 0 else 1))
CAP=dict(y=CAPY,size=.108)
def opening(): return Signs(['𒃻','𒅘𒁀','𒄿𒈬𒊒'],-.415,.045,.197)
def words():
    W=[opening(),
       Words('Далдын далдыг үзсэн эр…',-.215,**CAP,t0=2.85,rate=.052),
       Words('Гилгамеш. Тэнцэх хүнгүй хаан.',C(1),**CAP,t0=7.1),
       Words('Шавраас төрсөн Энкиду.',C(2),**CAP,t0=13.9),
       Words('Тэд анд бололцов.',C(3),**CAP,t0=19.6),
       Words('Хуш модны ойд хамтдаа…',C(4)+.02,**CAP,t0=22.9),
       Words('Ойн сахиул Хумбаба.',C(5),**CAP,t0=27.9),
       Words('Анд минь шавар болжээ.',C(6),**CAP,t0=44.0,rate=.055),
       Words('Мөнх амийг эрэн…',C(7)-.05,**CAP,t0=48.0)]
    T=Words('ГИЛГАМЕШ',C(8)+.205,.175,.186,62.5,.13,.016,.018,bold=8); T.kind='title'; T2=Words('Номын тойм',C(8)+.205,.012,.092,64.1,.06,.010,.014,bold=3); T2.kind='title'; return W+[T,T2]
TX=C(8)-.30
class M_(ct.Structure): _fields_=[('H',fp),('AO',u8p),('INK',u8p),('WET',u8p),('ALB',u8p),('W',ct.c_int),('h',ct.c_int),('HP',fp),('MAT',fp),('MATC',u8p),('mw',ct.c_int),('table',F),('LAP',u8p),('lw',ct.c_int),('GR',fp),('gw',ct.c_int),('G1',u8p),('G2',u8p),('g1w',ct.c_int),('GLD',u8p),('hpw',ct.c_int),('hph',ct.c_int),('hpx',F),('hpy',F),('hpk',F)]
def tone(q,w,h,expo,fade,seed):
    """bloom, vignette, film curve, grain"""
    sm=cv2.resize(np.minimum(q,6),(w//4,h//4),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(np.maximum(sm-.55,0)*1.0+sm*.35,(0,0),w/4/26); bl=cv2.resize(bl,(w,h),interpolation=cv2.INTER_LINEAR); out=np.empty((h,w,3),np.uint8); lift=(np.array([.012,.012,.020])*fade).astype(np.float32)
    _r.finish(_p(np.ascontiguousarray(q)),_p(np.ascontiguousarray(bl)),w,h,F(.80*fade*expo),F(.13),F(.62),F(.020),ct.c_uint32(seed),_p(lift),out.ctypes.data_as(u8p)); return out
def params_common(s,cam,L,t,lamp=None,stylus=None,seal=None):
    """camera and light for a close-up window: positions in panel units, turned into the window's own pixels"""
    cx,cy,fh,tl,yw=cam[:5]; fov=R(cam[5] if len(cam)>5 else 26); D=fh/2/math.tan(fov/2); a,b=R(tl),R(yw); X=lambda x:(PW/2+x)*S-s.w[0]; Y=lambda y:(.5-y)*S-s.w[1]; zc=(cam[6] if len(cam)>6 else RAW+.012)*S
    dv=np.array([math.sin(b)*math.cos(a),-math.sin(a),math.cos(a)*math.cos(b)]); dv/=np.linalg.norm(dv); tgt=(X(cx),Y(cy),zc); c=(tgt[0]+dv[0]*D*S,tgt[1]-dv[1]*D*S,zc+dv[2]*D*S); lp,lam=lamp if lamp else ((0,0,1),(0,0,0)); st=stylus or (0,)*9; hm=float(s.H.max())+3; fl=float(s.H.min())-3
    sx,sk,sxa,ssw=seal if seal else (0,1,0,0); Xs=lambda x:(x-(s.k*PW-PW/2))*S-s.w[0]
    P=[*c,*tgt,fov,*L[0:3],*L[3:6],*L[6:9],.055,hm,Xs(sx),PW*S/(2*math.pi),.5*S,Xs(sk*PW-PW/2),PW*S,Y(0),1 if seal else 0,L[12],L[13],t,*L[9:12],1,.058*S,X(lp[0]),Y(lp[1]),lp[2]*S,*lam,.75,1e9,Xs(sxa),ssw,K,fl,1 if stylus else 0,*( (X(st[0]),Y(st[1]),st[2]*S,st[3],-st[4],st[5],st[6]*S) if stylus else (0,0,0,0,0,1,0)),0]
    return np.array(P,np.float32),D*S
class Film:
    def __init__(s):
        L=lambda n,m='r':np.load(f'work/{n}.npy',mmap_mode=m)
        s.raw,s.hp,s.tex,s.aor,s.aop,s.alb,s.wet=[L(n) for n in('raw','hp','tex','aor','aop','alb','wet')]; s.tiles={n:np.load(f'work/{n}.npy') for n in('grain','mat','matc','lapis','leaves','caust')}
        s.albp=L('albp'); s.alb0=np.array(s.alb); s.alb=np.repeat(np.repeat(s.alb0,2,0),2,1)[:MH,:MW]; s.H=np.array(s.raw); s.memo={}; s.cam=None; s.bare=False; s.chips=None; s.AO=np.array(s.aor); s.INK=np.zeros((MH,MW),np.uint8); s.GLD=np.zeros((MH,MW),np.uint8); s.r0=int(round(py(.5))); s.r1=s.r0+S; s.words=words(); s.last={}
        hp2='work/hp2.npy'
        if not os.path.exists(hp2): np.save(hp2,cv2.resize(cv2.GaussianBlur(np.array(s.hp),(0,0),2.3),(MW//2,MH//2),interpolation=cv2.INTER_AREA))
        s.hp2=np.load(hp2)
        # rolled band: how far each row lies inside it, and the ridge squeezed up along its edge
        y=np.arange(MH); d=np.minimum(y-s.r0,s.r1-1-y).astype(np.float32); s.bw=np.clip((d+7)/14,0,1); s.bw=s.bw**2*(3-2*s.bw); s.berm=7.0*np.exp(-((d+12)/13)**2); s.a0,s.a1=s.r0-40,s.r1+40; s.x=None; s.state=None
        s.SR=PW*S/(2*math.pi)
    def bwp(s): return np.ascontiguousarray(s.bw[s.r0:s.r1],np.float32)
    def lay(s,k,gone,wear=1.):
        """put the paint of panel k down (again) from what was last carved there"""
        b,I,T,lo,X,e,base=s.memo[k]; h2=MW//2*3; th=paint_(k,b,I,T,lo,gone,wear,s.bwp(),s.alb0[s.r0//2:].ctypes.data_as(u8p) if 0 else ct.cast(s.alb0.ctypes.data+(s.r0//2)*h2+(X//2)*3,u8p),h2,ct.cast(s.alb.ctypes.data+(s.r0*MW+X)*3,u8p),MW*3,0,e)
        s.H[s.r0:s.r1,X:X+e]=(base+cv2.GaussianBlur(th,(0,0),.6)*1.0)[:,:e]
        if k==8: [s.last.pop(i,None) for i,w in enumerate(s.words) if w.kind=='title']; s.t8=(X,base)
    def cols(s,xa,xb):
        """lay down the print between two columns"""
        if xb<=xa: return
        a,b=s.a0,s.a1; w=s.bw[a:b,None]; t=np.zeros((b-a,xb-xa),np.float32); q0=int(py(.56)); t[:]=s.tex[a-q0:b-q0,xa:xb]; s.H[a:b,xa:xb]=s.raw[a:b,xa:xb]*(1-w)+(s.hp[a:b,xa:xb]+t)*w+s.berm[a:b,None]; s.alb[s.r0:s.r1,xa:xb]=s.albp[:,xa:xb]
        A,B=a//2,b//2; X,Y=xa//2,(xb+1)//2; ww=w[::2][:B-A]; s.AO[A:B,X:Y]=(s.aor[A:B,X:Y]*(1-ww)+s.aop[A:B,X:Y]*ww).astype(np.uint8)
    def setx(s,xc):
        c=int(round(px(xc))); c=min(max(c,0),MW-1); a,b=s.a0,s.a1; start=int(px(REST))
        if s.x is None or c<s.x: s.H[a:b]=s.raw[a:b]; s.AO[a//2:b//2]=s.aor[a//2:b//2]; s.x=start; s.state=None; s.last={}; s.alb[s.r0:s.r1]=np.repeat(np.repeat(s.alb0[s.r0//2:s.r0//2+S//2],2,0),2,1)[:S,:MW]
        # restore what the seal bent last time, then print up to the line of contact
        e=min(s.x+int(.30*S),MW); s.H[a:b,s.x:e]=s.raw[a:b,s.x:e]; s.cols(max(s.x-2,start),c); 
        n=min(int(.30*S),MW-c); dx=np.arange(n,dtype=np.float32); R_=s.SR; cyl=np.where(dx<R_*.98,R_-np.sqrt(np.maximum(R_*R_-dx*dx,1)),1e6); bulge=.0065*S*np.exp(-((dx-.155*S)/(.045*S))**2); w=s.bw[a:b,None]; q=s.raw[a:b,c:c+n]
        s.H[a:b,c:c+n]=np.minimum(q+bulge[None]*w,cyl[None]*w+1e6*(1-w)); s.x=c
    def put(s,k,b,tag,gone=None,wear=1.):
        """an animated panel replaces its first print (left of the seal)"""
        w=round(PW*S); X=int(round(px(k*PW-PW/2))); X-=X%2; e=min(X+w,s.x,MW)-X; tag=(tag,e,None if gone is None else gone.tobytes(),wear)
        if s.state==(k,tag) or e<=0: return
        b,I,T=compose(k,b); a0,a1=s.r0,s.r1; ww=s.bw[a0:a1,None]; q0=int(py(.56)); e_=min(w,MW-X); base=np.zeros((S,w),np.float32); base[:,:e_]=s.raw[a0:a1,X:X+e_]*(1-ww)+(b[:,:e_]+s.tex[a0-q0:a1-q0,X:X+e_])*ww+s.berm[a0:a1,None]
        s.memo[k]=(b,I,T,low(b),X,e,base); s.lay(k,ALL*0 if gone is None else gone,wear)
        h=cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)*.5; A=np.clip(ao(h,(2,6,18,45))*255,0,255); e2=e//2; w2=ww[::2]; s.AO[a0//2:a0//2+S//2,X//2:X//2+e2]=(A[:,:e2]*w2+s.aor[a0//2:a0//2+S//2,X//2:X//2+e2]*(1-w2)).astype(np.uint8); s.state=(k,tag)
        if k==8: [s.last.pop(i,None) for i,w in enumerate(s.words) if w.kind=='title']
    def letters(s,t):
        for i,w in enumerate(s.words):
            a=w.amt(t); key=a.tobytes(); fill=0
            if w.kind=='title': f=np.array([eo((t-w.t0-.30-j*w.rate)/.5) for j in range(w.n)],np.float32); key+=f.tobytes()
            if a.max()<=0 and i not in s.last: continue
            if s.last.get(i)==key and w.kind!='title': continue
            y0,y1,x0,x1=w.y,w.y+w.h,w.x,w.x+w.w
            if w.kind=='title': base=s.t8[1][y0-s.r0:y1-s.r0,x0-s.t8[0]:x1-s.t8[0]]
            else: base=s.raw[y0:y1,x0:x1]
            A=a[w.idx]
            if w.kind=='title':
                if s.last.get(i)==key: continue
                Fm=f[w.idx]; g=np.clip(w.d/w.d.max()*1.6,0,1); s.H[y0:y1,x0:x1]=base-w.d*A*(1-Fm)+Fm*np.sqrt(g)*.0052*S*(w.m>40); s.INK[y0:y1,x0:x1]=np.clip(w.ink*Fm,0,255)
                m=w.m; o=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),1).astype(np.float32)-cv2.GaussianBlur(m,(0,0),1),0,255) if w.h>.2*S else np.zeros_like(w.ink); s.GLD[y0:y1,x0:x1]=np.clip(o*Fm,0,255); s.H[y0:y1,x0:x1]+=o/255*Fm*.006*S
            else: s.H[y0:y1,x0:x1]=base-w.d*A; s.INK[y0:y1,x0:x1]=np.clip(w.ink*A,0,255)
            s.last[i]=key
    def hpb(s,y0,y1,x0,x1): q0=int(py(.56)); w=s.bw[y0:y1,None]; return s.raw[y0:y1,x0:x1]*(1-w)+(s.hp[y0:y1,x0:x1]+s.tex[y0-q0:y1-q0,x0:x1])*w+s.berm[y0:y1,None]
    def pose(s,r):
        t=IQ(r)
        st=lambda v,n=60:round(float(v)*n)/n
        s.setx(contact(r)); soft=lambda d,k:d-k*(1-math.exp(-d/k)) if d>0 else 0
        if 5.6<t<12.4:                                                   # Uruk: the workers walk, the king strikes his staff on the ground
            w=soft(t-6.3,.3); li=eio(seg(t,8.55,9.02))*(1-eio(seg(t,9.10,9.25))**.7); s.put(1,p1(w,li,*king(t)),(round(w,3),round(li,3))+tuple(np.round(np.hstack(king(t)),3)))
        if 12.0<t<18.2: f=eio(seg(t,12.9,15.2)); s.put(2,p2(f,max(t-12.4,0),eio(seg(t,14.75,15.75))),('f',round(t,3)),g_enk(1-GOUT(t,T_IN)))
        if 17<t<26: u=eio(seg(t,18.5,19.9)); s.put(3,p3(u),('m',round(u,4)))
        if 21.4<t<30: d=soft(min(max(t-22.3,0),4.2),.35); s.put(4,p4(d*2.0,-.26+.150*d),('w',round(d,4)))
        if 26.6<t<33.5:
            u=seg(t,27.3,29.7); u=.5*u+.5*eio(u); e=eo(seg(t,29.6,30.1)); c=eo(seg(t,31.0,31.7)); k=eio(seg(t,30.15,30.45)); gl,jw=wrath(t); s.put(5,p5(u,e,c,k,gl,jw),(round(u,4),round(e,3),round(c,3),round(k,3),round(gl,3),round(jw,3)))
        if 33.0<t<48.2: m=seg(t,38.0,40.8)**1.15; b=seg(t,41.0,43.1); s.put(6,p6(m,b,sorrow(t)),(round(m,4),round(b,4))+sorrow(t),g_enk(GOUT(t,T_OUT)))
        if 47.1<t<57.7: s.put(7,sea(r),('s',round(r,3)))                    # the snake comes, waits, pulls the plant out and leaves with it; he sees it too late
        if 56.0<t<58.2: s.put(8,p8(0),'t')
        if 57.7<=t:                                                      # wind and years: the colour goes, the carving and the writing stay
            if 9 not in s.memo: s.put(9,p9(),'e')
            g=ALL*GOUT(t,T_END); [s.lay(k,g) for k in((7,8,9) if t<62.2 else ()) if k in s.memo]
            if t>=62.2 and not s.bare: [s.lay(k,ALL) for k in(7,8,9) if k in s.memo]; s.bare=True
            if 62.2<t<64.2: u=eio(seg(t,62.3,63.6)); s.put(8,p8(u),('t',round(u,4)),ALL)
        s.letters(t)
    def warm(s,t):
        s.bare=False
        for q in(12.3,18.1,25.9,29.9,33.4,48.15,57.6,58.1,58.4,62.25,64.1):
            if Q(q)<t: s.pose(Q(q))
    def params(s,t,w,h):
        cx,cy,fh,tl,yw=(s.cam or camera)(t); L=light(t); sun=L[0:3]; fov=R(26); D=fh/2/math.tan(fov/2); a,b=R(tl),R(yw)
        brt=1; lam=(0,0,0); lp=(0,0,1)
        dv=np.array([math.sin(b)*math.cos(a)*1.0,-math.sin(a),math.cos(a)*math.cos(b)]); dv/=np.linalg.norm(dv)
        if 30.4<t<33.5: lp_,lam=fire(IQ(t)); lp=(px(C(5)+lp_[0]),py(lp_[1]),lp_[2]*S)
        tgt=(px(cx),py(cy),0); cam=(tgt[0]+dv[0]*D*S,tgt[1]-dv[1]*D*S,dv[2]*D*S); k,xa,sw=engraved(t); g=L[13]
        s.expo=L[14]; st=(0,)*8
        if t<4.3: q=s.words[0].reed(t,RAW+.003); st=(1,px(q[0]),py(q[1]),q[2]*S,q[3],-q[4],q[5],q[6]*S)
        P=[*cam,*tgt,fov,*sun,*L[3:6],*L[6:9],.055,.112*S,px(contact(t)),s.SR,.5*S,px(k*PW-PW/2),PW*S,py(0),1,L[12],g,t,*L[9:12],1,.058*S,*lp,*lam,.75,px(TX),px(xa),sw,1,TABLE*S,*st,0]
        return np.array(P,np.float32),D*S
    def fly(s,t,P,W,Hh,o,z,vel):
        a=None; t=IQ(t)
        if T_OUT[0]-.2<t<T_OUT[1]+2.3:
            if s.chips is None or s.chips[0]!=6: I=np.asarray(ids(p6(0,0))); s.chips=(6,[Chips(6,(I>=20)&(I<29),I,TAB(T_OUT),1.,q,(1,-.13),.80) for q in(0,1)])
            a=s.chips[1]
        elif T_END[0]-.2<t<T_END[1]+2.3 and 8 in s.memo and 9 in s.memo:
            if s.chips is None or s.chips[0]!=8: s.chips=(8,[Chips(k,s.memo[k][1]>=0,s.memo[k][1]&255,TAB(T_END),.42,0,(1,-.10),1.25) for k in(7,8,9)])
            a=s.chips[1]
        if a: [c.draw(t,P,W,Hh,o,z,vel,.034*S,P[7:10],P[10:13],P[13:16]) for c in a]
    def frame(s,t,w=1920,h=1080,ss=1.0,pose=True):
        if pose: s.pose(t)
        P,D=s.params(t,w,h); W,Hh=int(w*ss),int(h*ss); T=s.tiles
        M=M_
        b=lambda a:a.ctypes.data_as(u8p); m=M(_p(s.H),b(s.AO),b(s.INK),b(s.wet),b(s.alb),MW,MH,_p(s.hp2),_p(T['mat']),b(T['matc']),1024,TABLE*S,b(T['lapis']),1536,_p(T['grain']),1024,b(T['leaves']),b(T['caust']),1024,b(s.GLD),MW//2,MH//2,0,0,1)
        P2,_=s.params(t+.55/60,w,h); vel=np.empty((Hh,W,2),np.float32); o=np.empty((Hh,W,3),np.float32); z=np.empty((Hh,W),np.float32); _r.render(ct.byref(m),_p(P),W,Hh,_p(o),_p(z),0,Hh,_p(P2),_p(vel))
        s.fly(t,P,W,Hh,o,z,vel)
        q=np.empty_like(o); _r.dof(_p(o),_p(z),W,Hh,F(D),F(19*ss*w/1920),F(12*ss*w/1920),_p(q))
        q2=np.empty_like(q); _r.mblur(_p(q),_p(vel),W,Hh,_p(q2)); q=q2
        if ss!=1: q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)
        fade=1-eio(seg(IQ(t),67.2,68.2)); return tone(q,w,h,s.expo,fade,int(t*60)+7)
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[1].split(',')]; sc=float(sys.argv[2]) if len(sys.argv)>2 else 1; ss=float(sys.argv[3]) if len(sys.argv)>3 else 1; f=Film(); f.warm(ts[0]); o=[]
    for t in ts:
        a=time.time(); (f.warm(t) if t>59.4 and 8 not in f.memo else 0); f.pose(t); b=time.time(); im=f.frame(t,int(1920*sc),int(1080*sc),ss,False); print(t,'pose %.2f render %.2f'%(b-a,time.time()-b),flush=True); cv2.imwrite(f'work/f{t}.png',im[...,::-1]); o.append(im)
    if len(o)>1:
        while len(o)%2: o.append(o[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)])[...,::-1],[1,91])
