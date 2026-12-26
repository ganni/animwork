# New pictures for the old scenes. Captions and scene lengths come from film.py and stay as they are.
from rig import *; import film, cine; from film import *; from beasts import *; from cine import DAY,HALL,NIGHT,GRIM,GREYL,MAP,near
CLOSE=(960,400,820,1.14,.58,(1.05,1.,.93)); FIREL=(960,560,720,1.24,.42,(1.14,.98,.82)); MOONL=(960,300,760,1.16,.48,(.92,1.,1.14)); WARM=(960,380,900,1.14,.66,(1.08,1.,.90)); DARK=(960,425,560,1.18,.34,(1.04,.98,.98))
def redo(n,cam=None,light=None):
    # cam: shots as (start, x,y,zoom, x,y,zoom); light: (start, light)
    if cam:
        K=[]; E=film.D_[n].dur+.5
        for i,c in enumerate(cam): t1=(cam[i+1][0]-.001) if i+1<len(cam) else E; K+=[(c[0],*c[1:4]),(t1,*(c[4:7] if len(c)>4 else c[1:4]))]
        cine.CAM[n]=K
    if light: cine.LT2[n]=light if isinstance(light,list) else [(-1,light)]
    def deco(fn): cine.OVER[n]=fn; return fn
    return deco
W0=(960,425,1.); PUSH=(960,425,1.02,960,425,1.09)
# ---- pieces shared by many scenes
def soft_(key,w,h,fn,s=40):
    def go(): c=Cv(w,h,w/2,h/2,.25); fn(c); q=c.done(); im=cv2.GaussianBlur(cv2.copyMakeBorder(q.im,60,60,60,60,cv2.BORDER_CONSTANT),(0,0),s/4); return Spr(np.ascontiguousarray(im),q.ox+60,q.oy+60,q.k,None,False)
    return cached(f'sf|{key}|{w}|{h}|{s}',go)
def glow(col,rx=300,ry=None,s=70): return soft_(f'gl{col}{rx}{ry}',rx*2+80,(ry or rx)*2+80,lambda c:c.fill(circ(0,0,rx,ry or rx),col,h=0,r=2),s)
def swoosh(f,x,y,r,a,u,flip=1,col='#fff6dc',al=.62):     # the white trace of a blade, thin at both ends; u runs 0..1
    if not 0<u<1: return
    def dr(c): A=np.linspace(-1.9,.9,48); w=6+52*np.sin(np.linspace(0,pi,48))**.8; c.fill(np.vstack([np.stack([320*np.cos(A),320*np.sin(A)],1),np.stack([(320-w)*np.cos(A),(320-w)*np.sin(A)],1)[::-1]]),col,h=2,r=14,tex='silk')
    f.b(mk(f'swsh2{col}',700,700,350,350,dr),x,y,r/320*(.92+.12*u),a+flip*(u*.5-.25),al*sin(pi*min(1,u*1.15))**.6,sx=flip,sh=0)
def silk(f,x,y,k,rot,t,col=YEL,trim=RED,al=1.,n=24):     # a silk scarf held at (x,y), blowing to the left
    i=int(t*14)%n; ph=2*pi*i/n
    def dr(c):
        X=np.linspace(0,-560,40); g=np.clip(-X/200,0,1); y0=g*34*np.sin(X/92+ph)+X*.05; w=26+44*g+8*np.sin(X/60+ph*1); T_=np.stack([X,y0-w],1); D=np.stack([X+10*np.sin(ph),y0+w],1)
        for q in np.linspace(-.86,.86,9): yy=y0[-1]+w[-1]*q; c.cord([(-556,yy),(-604,yy+12*sin(ph+q*2)),(-632,yy+20*sin(ph+.6+q*2))],7,trim,tw=False)
        c.fill(np.vstack([T_,D[::-1]]),col,trim,6,h=9,r=26,tex='silk',gloss=.6)
        for q in(-.45,.1,.52): c.cord(np.stack([X[3:-3],(y0+w*q)[3:-3]],1),3,'#d9a02e',tw=False)
        for m in(12,22,32): c.cord(spiral(X[m],y0[m],20,1.4,.3*sin(ph)),4,trim)
    f.b(mk(f'silk{col}{i}',760,360,690,180,dr,2.),x,y,k,rot,al)
def burst(f,x,y,k,u,col=YEL,n=10):
    if not 0<u<1: return
    z=out(0,1,u); f.b(star(130,col),x,y,k*1.5*sin(pi*u)**.7,u*1.2,sh=.1); f.b(star(130,WHITE),x,y,k*.8*sin(pi*u)**.7,-u,sh=0)
    for i in range(n): a=i*2*pi/n+.3; f.b(star(8,col),x+cos(a)*230*z*k,y+sin(a)*190*z*k+90*z*z*k,k*1.3*(1-u),i+u*5,sh=0)
def mts(col,cd,h=260,seed=1,snow=IV,n=7,w=2400):
    def fn(c):
        r=rn(seed); xs=np.linspace(0,w,n*2+1); ys=[-h*(r.uniform(.68,1.) if i%2 else r.uniform(.12,.34)) for i in range(len(xs))]; ys[-1]=ys[0]; P=[(-30,140)]
        for i,(x,y) in enumerate(zip(xs,ys)):
            P.append((x+(r.uniform(-30,30) if 0<i<len(xs)-1 else 0),y))
            if i<len(xs)-1: P.append(((x+xs[i+1])/2+r.uniform(-20,20),(y+ys[i+1])/2+r.uniform(-14,14)))
        P.append((w+30,140)); P=np.array(P); c.fill(cr(P,False,5),col,cd,6,h=12,r=34)
        if snow:
            for i in range(1,len(P)-1):
                x,y=P[i]
                if y<-h*.6: c.fill(cr([(x-h*.16,y+h*.27),(x-h*.07,y+h*.09),(x,y-1),(x+h*.08,y+h*.11),(x+h*.17,y+h*.27),(x+h*.09,y+h*.21),(x+h*.03,y+h*.33),(x-h*.05,y+h*.2)]),snow,cd,3.4,h=7,r=10)
    return mk(f'mts{col}{cd}{h}{seed}{snow}{n}',w,h+190,0,h+30,fn)
def hall2(key,wall='#7a2430',fl='#a8482a',pil='#b8322a',win=False):
    def fn(c):
        dk=mixc(wall,'#000000',.30); lt=mixc(wall,'#ffffff',.10)
        for x in np.arange(-100,2100,120):
            for j,y in enumerate((210,330,450)): c.cord(np.array([(x+60*(j%2),y-34),(x+34+60*(j%2),y),(x+60*(j%2),y+34),(x-34+60*(j%2),y),(x+60*(j%2),y-34)],float),3,lt,tw=False); c.cord(spiral(x+60*(j%2),y,13,1.3),3,lt,tw=False)
        c.fill(np.array([(-170,560),(2090,560),(2090,640),(-170,640)],float),dk,GOLD,5,h=5,r=10); meander(c,-150,2080,582,30,GOLD,4)
        if win:
            for x in(250,1670): c.fill(circ(x,300,120,130),mixc('#f6d98a',wall,.15),GOLD,9,h=3,r=20,tex='silk'); [c.cord([(x-120*cos(a),300-130*sin(a)),(x+120*cos(a),300+130*sin(a))],6,GOLD) for a in(0,pi/3,2*pi/3)]
        c.fill(np.array([(-170,640),(2090,640),(2090,940),(-170,940)],float),fl,GOLD,7,h=4,r=12)
        c.fill(np.array([(520,672),(1400,672),(1720,900),(200,900)],float),mixc(RED,'#5a1010',.35),GOLD,7,h=5,r=12,tex='silk'); c.cord(np.array([(560,694),(1360,694),(1620,880),(300,880),(560,694)],float),4,GOLD); [c.cord(spiral(960+s*q,790,34,1.5,0,s),5,GOLD) for s in(-1,1) for q in(120,330)]
        for x in(70,470,1450,1850):
            c.fill(np.array([(x-38,-80),(x+38,-80),(x+38,650),(x-38,650)],float),pil,GOLD,6,h=17,r=36,tex='silk'); q=cr([(x+26*sin(y*.021),y) for y in range(90,600,18)],False); c.cord(q,9,GOLD); [c.cord(spiral(x-18*sin(y*.021),y,10,1.2,1),3,GOLD) for y in range(120,600,75)]
            c.fill(np.array([(x-60,622),(x+60,622),(x+68,668),(x-68,668)],float),GOLD,INK,4,h=8,r=12); c.fill(limb([(x-62,70),(x,84),(x+62,70)],[16,18,16]),TURQ,GOLD,5,h=8,r=12)
        P=[(-170,-90)]+[(x,(74 if i%2 else 26)) for i,x in enumerate(np.linspace(-170,2090,17))]+[(2090,-90)]; c.fill(cr(P,n=6),TURQ,GOLD,7,h=9,r=18,tex='silk'); [c.fill(circ(x,(74 if i%2 else 26)+10,8),RED,GOLD,2.4,h=6,r=7,tex='silk') for i,x in enumerate(np.linspace(-170,2090,17))]
    return bg(wall,mixc(wall,'#000000',.18),fn,key='hall4'+fl+pil+str(win))
def lantern(f,x,y,t,k=1.):
    s=mk('lantern',160,300,80,20,lambda c:(c.cord([(0,-10),(0,60)],4,GOLD),c.fill(cr([(-46,70),(0,58),(46,70),(58,120),(46,170),(0,182),(-46,170),(-58,120)]),'#f0a83a',GOLD,5,h=16,r=34,tex='silk',gloss=.6),[c.cord(cr([(q*46,70),(q*58,120),(q*46,170)],False),3,DRED) for q in(-.6,0,.6)],c.fill(limb([(-30,60),(30,60)],[9,9]),RED,GOLD,3,h=6,r=8),c.fill(limb([(-30,180),(30,180)],[9,9]),RED,GOLD,3,h=6,r=8),c.fill(limb([(0,190),(3,250)],[4,8]),RED,h=5,r=6)))
    f.b(glow('#ffc060',150),x,y+120*k,1.2*k,a=.35+.05*sin(t*7+x)); f.b(s,x,y,k,.03*sin(t*1.1+x))
def grass(f,t,col,v=0.,k=1.):       # blurred grass close to the eye
    s=near('grass',col); c0=f.cam; f.cam=(960,425,1.)
    if v:
        for i in range(2): X=((i*1500+200-v*t)%3000)-500; f.b(s,X,965+20*i,.95*k,.02*sin(t*2+i),sh=0,skew=-.12*np.sign(v))
    else: f.b(s,30,905,1.1*k,.02*sin(t*1.3),sh=0); f.b(s,1900,915,1.0*k,.02*sin(t*1.1+2),sh=0,sx=-1)
    f.cam=c0
def drapes(f,t,col='#3a1016'): s=near('drape',col); c0=f.cam; f.cam=(960,425,1.); f.b(s,20,425,1.,.006*sin(t*1.1),sh=0); f.b(s,1900,425,1.,-.006*sin(t),sh=0,sx=-1); f.cam=c0
def wind(f,t,n=6,col=IV,v=1500,y0=80,y1=700,a=.55):
    s=mk(f'wnd{col}',900,160,450,80,lambda c:(c.cord(cr([(-420,20),(-200,-20),(60,20),(300,-10),(380,-50),(330,-74),(300,-46)],False),7,col),c.cord(cr([(-300,50),(-60,30),(160,56),(260,40)],False),5,col)))
    for i in range(n): f.b(s,2300-(t*(v+i*130)+i*613)%3500,y0+(i*197)%max(1,(y1-y0)),.7+.1*(i%4),a=a,sh=.12)
def embers(f,t,n=16,x0=0,x1=1920,col=ORNG,y=850,k=1.):
    for i in range(n): v=(t*.42+i*.137)%1; f.b(star(8,col),x0+(i*197)%(x1-x0)+40*sin(t*2+i),y-v*900,k*(.7+.5*(i%3)),t+i,a=1-v,sh=0)
def smoke(f,x,y,t,k=1.,col='#4a4048',n=6,h=500,a=.75):
    for i in range(n): v=(t*.16+i/n)%1; f.b(puff(col),x+60*sin(v*5+i)*k,y-v*h*k,k*(1.+2.2*v),t*.2+i,a=a*sin(pi*v)**.7,sh=.1)
def rain(f,t,n=44,a=.7,col='#bfe0ee',v=1.6):
    s=mk(f'rain{col}',30,120,15,60,lambda c:c.cord([(5,-46),(-5,46)],4,col,tw=False)); c0=f.cam; f.cam=(960,425,1.)
    for i in range(n): q=(t*v+i*.137)%1; f.b(s,(i*211)%2000-q*60,-60+q*980,.8,a=a,sh=0)
    f.cam=c0
def tug(col=WHITE,k=1.):       # horse-tail standard
    return mk(f'tug{col}',160,640,80,600,lambda c:(c.cord([(0,20),(0,-500)],10,BRWN),c.fill([limb([(x*.35,-470),(x,-400),(x*1.15,-300),(x*.8,-230)],[9,11,9,2]) for x in(-44,-24,-6,12,30,46)],col,INK if col!=INK else GOLD,2.6,h=7,r=10),c.fill(limb([(-30,-474),(30,-474)],[13,13]),GOLD,INK,3,h=8,r=11,tex='silk',gloss=.9),c.fill(cr([(-12,-486),(-16,-520),(0,-572),(16,-520),(12,-486)]),GOLD,INK,3,h=9,r=12,tex='silk',gloss=1.)),k)
def G_(coat,n,act='reins',item=None,flip=1,k=.9,**kw): return ride(coat,n,act,flip,k,item,**kw)
HORSE=dict(jangar='aranzal',khongor='grey',savar='bay',sanal='roan',mingyan='gold',gumbe='black',tseej='white',foe='black',kinnis='green',foekhan='green')
SADC=dict(savar=DRED,sanal=NAVY,mingyan=PURP,gumbe=GREEN,foe=DRED,tseej=BLUE,kinnis=INK,foekhan=INK)
def R_(n,act='reins',item=None,flip=1,k=.9,cp=None,**kw): return ride(HORSE[n],n,act,flip,k,item,cp=cp,sadc=SADC.get(n),**kw)
def go(f,G,x,y,t,k=1.,ph=0,du=True,dk=1.,**kw):       # a rider with dust behind; y is the ground
    fl=-1 if getattr(G,'fl',1)<0 else 1; f.b(G[int(t*60+ph)%len(G)],x,y-196*k,k,**kw); du and dust(f,x-120*k*fl,y-4,t+ph*.1,k*dk,dirn=-fl)
_ride=ride
def ride(coat,n,act='reins',flip=1,*a,**k): G=_ride(coat,n,act,flip,*a,**k); G.fl=flip; G.gait=k.get("gait","gallop"); G.who=n; return G
def tovshuur(m,x,y,k,t,rot=.62):      # the lute lies on the knee, one hand on the neck, one on the strings
    ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),2.); return dict(mid=lambda s,f=None:None)
def tear(f,x,y,t,t0,l=120,k=1.):
    u=t-t0
    if u>0: v=min(u/1.6,1); f.b(drop(k=2.),x,y+v*v*l,k*min(1,u*3),a=1-ss(.9,1,v),sh=.2)
def grapple(f,A,B,x,gy,t,k=None,sway=1.,**kw):       # two wrestlers, each with a hold on the other
    r=.07*sway*sin(t*2.3); d=112*(k or A.K); X=x+26*sway*sin(t*1.7); ka=k or A.K; y=gy-150*ka
    B.at(f,X+d,gy,k,t*1.3+1,dict(F=('w',X-d*.62,y-118*ka,1),R=('w',X-d*.2,y-30*ka,1),bend=.50-r,nod=.06),mood=1,**kw)
    A.at(f,X-d,gy,k,t*1.3,dict(F=('w',X+d*.62,y-112*ka,1),R=('w',X+d*.2,y-26*ka,1),bend=.50+r,nod=.06),mood=1,**kw)
def memo(f,x,y,k,u,col='#f3d890',rim=GOLD,a=1.):       # a round cloth for a memory or a thought
    if u>0: s=mk(f'memo{col}{rim}',560,560,280,280,lambda c:(c.fill(circ(0,0,250),col,rim,11,h=9,r=60,tex='silk'),c.cord(circ(0,0,228),5,rim,True))); f.b(s,x,y,k*u,a=a)
def tail(col='#eef2f4'): return mk(f'tail{col}',120,520,60,20,lambda c:c.fill([limb([(x,0),(x*1.5+10*sin(i),160),(x*.8-8,320),(x*.4,470)],[9,10,8,3]) for i,x in enumerate((-22,-6,10,24))],col,'#1c2c50',4,h=6,r=9))
def bubs(f,t,x0,x1,n=12,k=1.):
    bb=mk('bub',50,50,25,25,lambda c:c.cord(circ(0,0,16),5,'#bfeaf0',True))
    for i in range(n): v=(t*.35+i/n)%1; f.b(bb,x0+(i*137)%(x1-x0)+20*sin(t*3+i),860-v*860,k*(.5+.5*(i%3)/2),a=min(1,5*(1-v)),sh=0)
def spark(f,x,y,u,k=1.,col=YEL,n=6):       # the flash of a change of shape
    if 0<u<1: [f.b(star(90,col),x+150*k*cos(i*2.1),y+190*k*sin(i*2),1.6*k*sin(u*pi),i+u*3,sh=.2) for i in range(n)]
