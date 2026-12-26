# Figures with a waist, elbows and hands. A pose is a small dictionary, so two poses can be blended.
from figs import *
def mxd(c,q): return mixc(c,'#000000',q)
L1,L2,HA=57,50,17      # upper arm, forearm, wrist to the middle of the hand
def hand(c,n,kind='open',sx=1):      # wrist at 0,0, fingers downward, thumb on the forward side
    h=H_[n]; sk=h.get('sk',SKIN); q=1.12 if not h.get('fem') else .98; q*=min(h.get('fat',1.),1.15); c.push(0,0,0,q,sx); ln=mixc(sk,'#5a2412',.5); F=lambda p,w:c.fill(limb(p,w),sk,INK,2.4,h=5,r=6,tex='silk',gloss=.12)
    if kind=='open':
        for x,a,l in((-9,-.30,13),(-3.4,-.10,16),(2.6,.06,16),(8.,.20,13)): F([(x,17),(x+l*sin(a),19+l*cos(a))],[4.1,3.3])
        F([(8,8),(16,14),(18,21)],[4.6,4.2,3.]); c.fill(cr([(-9,-3),(9,-3),(12,9),(11,20),(0,22),(-12,20),(-12,8)]),sk,INK,2.4,h=7,r=10,tex='silk',gloss=.12)
    elif kind=='flat':
        F([(8,8),(18,9),(23,14)],[4.6,4.2,3.])
        for x,l in((-8.4,15),(-2.8,18),(2.8,18),(8.2,15)): F([(x,16),(x,18+l)],[4.,3.3])
        c.fill(cr([(-9,-3),(9,-3),(12,9),(11.5,20),(0,22),(-12,20),(-12,8)]),sk,INK,2.4,h=7,r=10,tex='silk',gloss=.12)
    elif kind=='point':
        F([(7,16),(8,42)],[4.4,3.4]); c.fill(cr([(-9,-3),(9,-3),(13,8),(11,21),(0,25),(-11,22),(-12,8)]),sk,INK,2.4,h=8,r=11,tex='silk',gloss=.12)
        for x in(-6,-.5,5): c.cord([(x,13),(x+.6,22)],1.7,ln,tw=False)
        F([(9,7),(10,14),(3,18)],[4.4,4.2,3.2])
    else:       # a fist
        c.fill(cr([(-9,-3),(9,-3),(14,7),(13,20),(3,26),(-9,24),(-13,12)]),sk,INK,2.4,h=9,r=12,tex='silk',gloss=.12)
        for y in(11,16.5): c.cord([(-10,y+1),(3,y)],1.7,ln,tw=False)
        F([(10,6),(12,14),(5,20)],[4.8,4.6,3.4])
    c.pop()
def _cf(n): h=H_[n]; return (h['coat'] if not h.get('arm') else mixc(h['coat'],'#ffffff',.10)),min(h.get('fat',1.),1.15),('silk' if h.get('pat') else 'felt')
def upper(c,n): co,f,tx=_cf(n); c.fill(limb([(0,-2),(0,L1*.55),(0,L1)],[21*f,18.5*f,16*f]),co,GOLD if co is not GOLD else INK,4,h=10,r=16,tex=tx)
def fore(c,n):
    co,f,tx=_cf(n); h=H_[n]; P=limb([(0,0),(0,L2*.5),(0,L2)],[16.4*f,15*f,14*f],n=10); e=P[(P[:,1]>5)]; k=len(e)//2
    for s in(-1,1): q=e[np.sign(e[:,0])==s]; q=q[(q[:,1]<L2)&(np.abs(q[:,0])>9)]; q=q[np.argsort(q[:,1])]; c.cord(q,4,GOLD)
    c.fill(P,co,h=10,r=16,tex=tx); c.fill(limb([(0,L2-9),(0,L2+3)],[16*f,18.5*f]),h['trim'],INK,2.4,h=6,r=8,tex='silk'); c.cord([(-15*f,L2-10),(15*f,L2-10)],2.6,GOLD if h['trim'] not in(GOLD,YEL) else INK)
def boot(c,x,y,a,col,s=1,k=1.):      # ankle at x,y; the leg above comes in at angle a
    c.push(x,y,-a*.8,k); c.fill(cr([(-13,-52),(13,-52),(14,-8),(34,-2),(48,-12),(52,-20),(50,8),(28,16),(-14,16),(-16,-10)]) if s>0 else cr([(13,-52),(-13,-52),(-14,-8),(-34,-2),(-48,-12),(-52,-20),(-50,8),(-28,16),(14,16),(16,-10)]),col,GOLD,3,h=8,r=11); c.cord([(-13,-44),(13,-44)],3,GOLD); c.pop()
def folds(c,n,xs,y0,y1,co,tx,sp=1.5):
    for x in xs: c.fill(limb([(x,y0),(x*(1+sp)*.5+x*.1,(y0+y1)/2),(x*sp,y1)],[2,6,8]),mixc(co,'#ffffff',.05),h=5,r=8,tex=tx)
def lower(c,n,kind='stand',p=None):   # hips at 0,0
    h=H_[n]; f=h.get('fat',1.); co,tr=h['coat'],h['trim']; tx='silk' if h.get('pat') else 'felt'; fem=h.get('fem'); b=(36 if not fem else 27)*f; bc=DRED if co!=RED else INK; gd=GOLD if co!=GOLD else INK; pc=GOLD if co!='#d9a02e' else '#a8641a'; tro=mixc(co,'#20141c',.55)
    if kind=='stand':
        for s in(-1,1): boot(c,s*(17+3*f)-2,181,-.0,bc)
        S=cr([(-b-1,-14),(b+1,-14),(b+13,40),(b+26,104),(b+40,150),(b+12,160),(4,163),(-b-10,162),(-b-36,152),(-b-24,104),(-b-13,40)]); c.fill(S,co,gd,4.6,h=12,r=24,tex=tx); folds(c,n,(-b*.62,b*.18,b*.8),6,150,co,tx)
        if h.get('pat'): pattern(c,h['pat'],-b-6,b+16,34,132,pc)
        c.fill(limb([(-b-34,152),(-b-8,161),(4,163),(b+14,160),(b+38,150)],[6.5]*5),tr,GOLD if tr!=GOLD else INK,2.4,h=4,r=6,tex='silk'); c.cord(cr([(-8,-4),(-13,70),(-22,154)],False),4.4,tr)
        if h.get('married'):
            ve=h['vest']
            for s in(-1,1): c.fill(cr([(s*9,-16),(s*(b+4),-16),(s*(b+18),50),(s*(b+36),146),(s*20,156),(s*14,60)]),ve,GOLD if ve!=GOLD else INK,4,h=8,r=14,tex='silk'); c.cord(spiral(s*(b+8),122,11,1.3,1,s),3,GOLD)
    elif kind=='sit':
        S=cr([(-b,-16),(b,-16),(b+40,6),(b+76,36),(b+66,62),(b+10,64),(-b-10,64),(-b-66,62),(-b-76,36),(-b-40,6)]); c.fill(S,co,gd,4.6,h=13,r=26,tex=tx)
        for s in(-1,1): c.fill(limb([(s*(b-4),6),(s*(b+34),26),(s*(b+30),46),(s*8,50)],[17,20,17,12]),mixc(co,'#ffffff',.05),h=9,r=18,tex=tx); c.fill(cr([(s*(b*.2),40),(s*(b+10),38),(s*(b+22),50),(s*(b+6),62),(s*4,62)]),bc,GOLD,3,h=6,r=8)
        if h.get('pat'): pattern(c,h['pat'],-b-36,b+46,20,30,pc)
        c.cord(cr([(-b-62,58),(-20,60),(20,60),(b+62,58)],False),5,tr)
    elif kind in('stride','kneel'):      # p: thigh and shin angle of the forward leg, then of the rear leg
        a1,s1,a2,s2=p or ((.62,-.05,-.50,-.62) if kind=='stride' else (1.35,.0,.05,-1.45)); T,Sh=92,96; K=[]
        for a,s,x0 in((a2,s2,-b*.3),(a1,s1,b*.3)): k=(x0+T*sin(a),4+T*cos(a)); q=(k[0]+Sh*sin(s),k[1]+Sh*cos(s)); K.append((k,q,s,x0))
        def leg(i): k,q,s,x0=K[i]; m=(k[0]*.45+q[0]*.55,k[1]*.45+q[1]*.55); c.fill(limb([(x0,0),k,m],[27*min(f,1.2),20,16]),tro,GOLD,3.4,h=9,r=15); c.push(0,0); boot(c,q[0],q[1],s,bc); c.pop(); c.fill(limb([m,(q[0]*.72+k[0]*.28,q[1]*.72+k[1]*.28)],[15,14]),bc,h=6,r=10)
        leg(0); (k2,q2,_,_),(k1,q1,_,_)=K; lo=max(k1[1],k2[1])
        r1=(k1[0]+20,k1[1]+10); r2=(k2[0]-20,k2[1]+14); mid=((k1[0]+k2[0])/2,max(min(lo,96),70)+4)
        S=cr([(-b-2,-14),(b+2,-14),((b+r1[0])/2+8,(r1[1]-14)/2-6),r1,(r1[0]-6,r1[1]+26),((r1[0]+mid[0])/2,mid[1]+18),(mid[0],mid[1]+6),((r2[0]+mid[0])/2,mid[1]+20),(r2[0],r2[1]+20),((-b+r2[0])/2-6,(r2[1]-14)/2)]); 
        c.fill(S,co,gd,4.6,h=12,r=24,tex=tx); leg1=limb([(b*.2,4),((b*.2+k1[0])/2,(4+k1[1])/2),k1],[24*min(f,1.2),24,21]); c.fill(leg1,mixc(co,'#ffffff',.06),h=10,r=20,tex=tx); leg_=K[1]
        k,q,s,x0=leg_; c.fill(limb([k,(q[0]*.72+k[0]*.28,q[1]*.72+k[1]*.28)],[17,14.5]),bc,GOLD,3,h=8,r=12); boot(c,q[0],q[1],s,bc); c.fill(cr([(k[0]-26,k[1]-12),(k[0]+14,k[1]-18),(k[0]+26,k[1]+4),(k[0]+14,k[1]+30),(k[0]-22,k[1]+26)]),mixc(co,'#ffffff',.04),h=8,r=14,tex=tx); c.cord(cr([(k[0]-24,k[1]+30),(k[0]+2,k[1]+35),(k[0]+24,k[1]+20)],False),6,tr)
def walk(n,k,flip,N=16,run=0.):
    def one(i):
        u=i/N*2*pi; A=.52+.30*run; a1=A*sin(u)+.12*run; a2=A*sin(u+pi)+.12*run; s1=a1-.18-(.55+.75*run)*max(0,cos(u)); s2=a2-.18-(.55+.75*run)*max(0,cos(u+pi)); c=Cv(460,440,230,150,k,flip,seed=5); (lower(c,n,'stride',(a1,s1,a2,s2))); return c.done()
    return cached(f'wk3|{n}|{k}|{flip}|{N}|{run}',lambda:[one(i) for i in range(N)])
def cape(col,k,flip,N=16,wind=.5,rim=GOLD):
    def one(i):
        p=i/N*2*pi; c=Cv(560,460,440,130,k,flip,seed=4); u=np.linspace(0,1,9); back=[(-14-(60+210*wind)*q**1.2+0,-118+ (250-90*wind)*q+ (12+16*wind)*q*sin(p-q*4.2)) for q in u]; front=[(24-(20+150*wind)*q**1.3,-112+(286-40*wind)*q+(12+16*wind)*q*sin(p-q*4.2-.9)) for q in u]; P=np.array(back+front[::-1]); c.fill(P,col,rim,5,h=11,r=26,tex='silk')
        for m in(.28,.52,.76): c.fill(limb([tuple(np.array(back[j])*(1-m)+np.array(front[j])*m) for j in range(1,9)],[2,5,6,7]),mixc(col,'#ffffff',.07),h=6,r=9,tex='silk')
        return c.done()
    return cached(f'cape2|{col}|{k}|{flip}|{N}|{wind}|{rim}',lambda:[one(i) for i in range(N)])
def ik(sx,sy,tx,ty,l1=L1,l2=L2+HA,bend=1):
    dx,dy=tx-sx,ty-sy; r=min(max(hypot(dx,dy),abs(l1-l2)+2),l1+l2-1); th=atan2(dx,dy); A=np.arccos(np.clip((l1*l1+r*r-l2*l2)/(2*l1*r),-1,1)); a1=th-bend*A; kx,ky=sx+l1*sin(a1),sy+l1*cos(a1); return a1,atan2(sx+r*sin(th)-kx,sy+r*cos(th)-ky)
# ---- poses. F: near arm, R: far arm. Two numbers are angles from straight down; ('at',x,y) puts the hand on a point of the body.
POSES=dict(
    rest=dict(F=(-.12,.10),R=(.10,.34)), belt=dict(F=('at',16,-14),R=(.12,.30)), hips=dict(F=(-1.0,.62),R=(1.0,-.52)), clasp=dict(F=('at',20,-26),R=('at',30,-30),over=1), chest=dict(F=('at',14,-84),R=(.12,.30)), back=dict(F=(-.55,.05),R=(.05,.2),bend=.03),
    chin=dict(F=(.10,.30),R=('at',24,-126),over=1,nod=.10), cross=dict(F=('at',34,-72),R=('at',-8,-64),over=1), bow=dict(F=('at',22,-60),R=(.35,.75),bend=.62,nod=.28), offer=dict(F=(.55,1.45),R=(.65,1.55),bend=.10), plead=dict(F=(1.1,1.75),R=(1.2,1.9),bend=.16,nod=-.12),
    point=dict(F=(1.45,1.60),R=(-.1,.2)), pointR=dict(F=(-.14,.12),R=(1.5,1.62)), stop=dict(F=(-.12,.16),R=(1.45,2.65),bend=-.04), cheer=dict(F=(3.95,3.35),R=(2.2,2.75),bend=-.05,nod=-.12), raiseF=dict(F=(3.85,3.3),R=(.1,.4)), shout=dict(F=(-.5,-.2),R=(-.3,.1),bend=-.10,nod=-.2),
    sad=dict(F=(.02,.12),R=(.14,.28),bend=.10,nod=.26), look=dict(F=(-.2,.1),R=('at',28,-172),over=1,bend=.06), lift=dict(F=(3.9,3.3),R=(2.25,2.95),nod=-.12), guard=dict(F=(.55,1.9),R=(.8,2.0),bend=.12), swingup=dict(F=(3.95,3.1),R=(1.1,1.7),bend=-.16), swing=dict(F=(1.35,1.15),R=(-.4,-.1),bend=.34), hug=dict(F=(1.0,1.65),R=(1.2,1.8),bend=.10),
    sitrest=dict(F=('at',44,18),R=('at',62,14)), pray=dict(F=('at',40,-92),R=('at',44,-94),over=1,bend=.12,nod=.18), laugh=dict(F=(-1.0,.62),R=(1.0,-.52),bend=-.14,nod=-.22), think=dict(F=('at',22,-34),R=('at',26,-124),over=1,nod=.14), sleepy=dict(F=('at',10,-4),R=('at',38,6),bend=.20,nod=.4))
def pose(p,**k): return {**(POSES[p] if isinstance(p,str) else p),**k}
class Fig:
    def __init__(s,n,k=1.,flip=1,legs='stand',mood=None,look=1,fh='open',rh='open',hold=None,rhold=None,sleep=False,hatless=False,cape_=None,wind=.5,p=None,skale=1.):
        s.n,s.flip,s.legs=n,flip,legs; s.k=round(max(k*RES[0],.3),2); s.K=k; h=s.h=H_[n]; s.f=min(h.get('fat',1.),1.35); s.w=(34 if not h.get('fem') else 27)*min(s.f,1.2); s.kid=h.get('kid'); s.mood,s.look,s.sleep,s.hatless=mood,look,sleep,hatless; s.fh,s.rh=fh,rh; s.p=p; s.H={}; s.I={}
        k_,fl=s.k,flip; bake=lambda key,w,h,ox,oy,fn,sd=5:cached(f'r9|{key}|{k_}|{fl}',lambda:(lambda c:(fn(c),c.done())[1])(Cv(w,h,ox,oy,k_,fl,seed=sd))); s.bake=bake
        s.body=bake(f'bd|{n}|{look}',240,190,120,160,lambda c:torso(c,n,look,'ride')); s.low=None if legs=='ride' else [bake(f'lw|{n}|{legs}|{p}',520,460,260,150,lambda c:lower(c,n,legs,p))] if legs in('stand','sit','stride','kneel') else walk(n,k_,fl,run=1. if legs=='run' else 0.)
        s.ua=bake(f'ua|{n}',70,110,35,28,lambda c:upper(c,n),7); s.fa=bake(f'fa|{n}',70,110,35,26,lambda c:fore(c,n),8); s.cp=cape(cape_,k_,fl,wind=wind) if cape_ else None
        s.fi,s.ri=(s.item(q) for q in(hold,rhold))
        if s.fi: s.fh='fist'
        if s.ri: s.rh='fist'
    def item(s,q):      # a thing in the hand: (name, function, size) or a finished sprite
        if q is None or isinstance(q,Spr) or callable(getattr(q,'pick',None)): return q
        name,fn,R=q; return s.bake(f'it|{name}',2*R,2*R,R,R,fn,3)
    def hd(s,kind): return s.H.setdefault('h'+kind,None) or s.H.__setitem__('h'+kind,s.bake(f'hd|{s.n}|{kind}',70,90,35,16,lambda c:hand(c,s.n,kind),9)) or s.H['h'+kind]
    def head(s,mood=None,look=None,sleep=None,hatless=None):
        m=s.mood if mood is None else mood; l=s.look if look is None else look; z=s.sleep if sleep is None else sleep; hl=s.hatless if hatless is None else hatless; q=(m,l,z,hl)
        if q not in s.H: s.H[q]=s.bake(f'he4|{s.n}|{q}',220,330,110,200,lambda c:head(c,s.n,l,0.,m,z,hl),6)
        return s.H[q]
    def draw(s,f,x,y,k=None,t=0.,pose_='rest',lean=0.,mood=None,look=None,sleep=None,hatless=None,it=None,rit=None,al=1.,d=1.,sh=.40,mul=None,br=1.,u=None,fh=None,rh=None,blink=True,lift=1.,mid=None,**over):
        P=dict(POSES[pose_] if isinstance(pose_,str) else pose_); P.update(over); q=s.K if k is None else k; F=s.flip; B=P.get('bend',0.)+.012*sin(t*2.1+len(s.n))*br; nod=P.get('nod',0.)+.018*sin(t*1.3)*br; kw=dict(a=al,d=d,mul=mul); hk=1.32 if s.kid else 1.
        cl,sl=cos(lean),sin(lean); G=lambda px,py:(x+(px*cl-py*sl)*F*q,y+(px*sl+py*cl)*q); th=lean+B; cb,sb=cos(B),sin(B); T=lambda px,py:G(px*cb-py*sb,px*sb+py*cb)
        yb=1+.006*sin(t*2.1)*br
        def solve(a,sx,sy,ex):
            if a[0]=='at': return ik(sx,sy,a[1],a[2],bend=a[3] if len(a)>3 else 1)
            if a[0]=='w': # a point in the picture
                X,Y=(a[1]-x)/q*F,(a[2]-y)/q; X,Y=X*cl+Y*sl,-X*sl+Y*cl; X,Y=X*cb+Y*sb,-X*sb+Y*cb; return ik(sx,sy,X,Y,bend=a[3] if len(a)>3 else 1)
            return a[0]+ex,a[1]+ex*1.2
        fs,rs=(-s.w*.78,-99),(s.w*.66,-99); A=solve(P.get('F',(-.1,.1)),*fs,.02*sin(t*1.9)*br)
        def arm_(a,sx,sy,hk_,itm,ang,part):
            kx,ky=sx+L1*sin(a[0]),sy+L1*cos(a[0]); wx,wy=kx+L2*sin(a[1]),ky+L2*cos(a[1])
            if part&1: f.b(s.ua,*T(sx,sy),q,F*(th-a[0]),sh=sh*.8,lift=lift*.8,**kw)
            if part&2:
                hx_,hy_=wx+HA*sin(a[1]),wy+HA*cos(a[1])
                if itm is not None: 
                    I=itm.pick(t) if hasattr(itm,'pick') else itm; g=(a[1]-pi/2-.25 if ang is None else ang); f.b(I,*T(hx_,hy_),q,F*(lean*0+g) if ang is not None else F*(th-(a[1]-pi/2)),sh=sh*.8,lift=lift,**kw)
                f.b(s.hd(hk_),*T(wx,wy),q,F*(th-a[1]),sh=sh*.7,lift=lift*.7,**kw); f.b(s.fa,*T(kx,ky),q,F*(th-a[1]),sh=sh*.55,lift=lift*.6,**kw)
            return wx+HA*sin(a[1]),wy+HA*cos(a[1])
        fx,fy=fs[0]+L1*sin(A[0])+(L2+HA)*sin(A[1]),fs[1]+L1*cos(A[0])+(L2+HA)*cos(A[1]); r_=P.get('R',(.1,.3))
        if r_[0]=='item': g=(it or 0.)-th; r_=('at',fx+r_[1]*sin(g),fy-r_[1]*cos(g))+tuple(r_[2:])
        Q=solve(r_,*rs,.02*sin(t*1.7+1)*br); ov=P.get('over',0); fh=fh or s.fh; rh=rh or s.rh
        if s.cp: f.b(s.cp[int(t*14)%len(s.cp)],*T(0,0),q,F*th*.7,sh=sh,lift=lift*1.3,**kw)
        arm_(Q,*rs,rh,s.ri,rit,1 if ov else 3)
        if s.low: L=s.low[0] if len(s.low)==1 else s.low[int((u if u is not None else t*1.1)*len(s.low))%len(s.low)]; f.b(L,*G(0,0),q,F*lean,sh=sh,lift=lift,**kw)
        f.b(s.body,*G(0,0),q,F*th,sy=yb,sh=sh,lift=lift,**kw)
        z=s.sleep if sleep is None else sleep; bl=blink and BLINK[0] and not z and mood!=2 and (t+len(s.n)*.37)%3.7<.13
        f.b(s.head(mood,look,True if bl else z,hatless),*T(0,-119),q*hk,F*(th+nod),sh=sh*.8,lift=lift*.7,**kw)
        s.T=T
        if mid: mid(s)
        if ov: arm_(Q,*rs,rh,s.ri,rit,2)
        arm_(A,*fs,fh,s.fi,it,3); s.hand_=T(fx,fy); s.T=T; return s
    def at(s,f,x,gy,k=None,t=0.,pose_='rest',**kw):      # stand on the ground line gy
        q=s.K if k is None else k; return s.draw(f,x,gy-GY[s.legs]*q,k,t,pose_,**kw)
GY=dict(stand=197,stride=197,sit=64,kneel=136,walk=200,run=196,ride=0)
def blend(a,b,u):      # between two poses; both must give angles
    a,b=(dict(POSES[q]) if isinstance(q,str) else dict(q) for q in(a,b)); o={}
    for k in set(a)|set(b):
        x,y=a.get(k),b.get(k)
        if k in('F','R') and 'item' in(x and x[0],y and y[0]): o[k]=(x if u<.5 else y) or y or x
        elif k in('F','R'):
            sx=(-26 if k=='F' else 22); g=lambda q:ik(sx,-99,*q[1:3]) if q and q[0]=='at' else (q or (0,.2)); x,y=g(x),g(y); o[k]=(lerp(x[0],y[0],u),lerp(x[1],y[1],u))
        elif k=='over': o[k]=x if u<.5 else y
        else: o[k]=lerp(x or 0.,y or 0.,u)
    return o
def beats(t,*ks):      # ((time, pose), ...) with smooth changes that last a third of a second or as given
    p=ks[0][1]
    for q in ks[1:]:
        d=q[2] if len(q)>2 else .4
        if t>=q[0]+d: p=q[1]
        elif t>q[0]: return blend(p,q[1],ss(q[0],q[0]+d,t))
        else: break
    return p if not isinstance(p,str) else dict(POSES[p])
# items, hand at the middle
IT=lambda name,fn,R=300:(name,fn,R)
SPEAR=IT('spear',spear(230,190),340); LANCE=IT('lance',spear(330,190),440); SWORD=IT('sword',sword(150),190); AXE=IT('axe',axe(190,0,90),280); BIGAXE=IT('bigaxe',axe(330,0,150),440); CUP=IT('cup',cup,60)
def flagit(cols,l=300): return IT(f'flag{cols}{l}',spear(l,170,0.,cols),l+110)

# ---- riders. Every frame is baked when it is first needed.
class Lazy:
    def __init__(s,n,fn): s.n,s.fn,s.o=n,fn,{}
    def __len__(s): return s.n
    def __getitem__(s,i):
        i%=s.n
        if i not in s.o: s.o[i]=s.fn(i)
        return s.o[i]
def arm2(c,n,x,y,a1,a2,kind='fist',item=None,g=0.):      # a whole arm on one piece of cloth; g: angle of the thing held, 0 is up
    c.push(x,y,-a1); upper(c,n); c.pop(); kx,ky=x+L1*sin(a1),y+L1*cos(a1); wx,wy=kx+L2*sin(a2),ky+L2*cos(a2); hx_,hy_=wx+HA*sin(a2),wy+HA*cos(a2)
    if item: c.push(hx_,hy_,g); item(c); c.pop()
    c.push(wx,wy,-a2); hand(c,n,kind); c.pop(); c.push(kx,ky,-a2); fore(c,n); c.pop(); return hx_,hy_
ACT=dict(      # near arm, far arm, lean, thing, its angle
    reins=((.45,1.25),(.55,1.3),.20,0.), charge=((-.35,1.15),(.6,1.4),.42,1.47), slash=((3.75,2.9),(.6,1.4),.10,-.75), cut=((1.25,1.05),(.6,1.4),.46,1.75), high=((3.75,3.3),(.6,1.4),.05,.12), point=((.5,1.3),(1.5,1.6),.22,0.), flat=((.75,1.45),(.85,1.5),.72,0.), sad=((.25,.95),(.3,1.),.30,0.), shoot=((-1.35,1.75),(1.5,1.57),.06,0.), wave=((.45,1.25),(2.3,2.85),.02,0.))
def ride(coat,n,act='reins',flip=1,k=.9,item=None,iname='',cp=None,child=False,sadc=None,gait='gallop',mood=None,tag='',N=30,look=1,sleep=False,rot=0.):
    W0,H0,oy,ox=980,1020,660,500; f1=THINGS.get(item) if isinstance(item,str) else item; key=f'rd6|{coat}|{n}|{act}|{flip}|{k}|{item if isinstance(item,str) else iname}|{cp}|{child}|{sadc}|{gait}|{mood}|{tag}|{N}|{look}|{sleep}|{rot}'
    F,R,le,g=ACT[act] if isinstance(act,str) else act; h_=H_.get(n)
    def one(i):
        ph=i/N*2*pi; c=Cv(W0,H0,ox if flip>0 else W0-ox,oy,k,flip,seed=3); go_=gait=='gallop'
        if go_: bob,pit,st,nk=9*sin(ph+2.1),.055*sin(ph+.6),None,.36+.07*sin(ph+.9)
        elif gait=='walk': bob,pit,st,nk=3*sin(2*ph),.012*sin(2*ph),(.30*sin(ph),-.05+.30*sin(ph+pi*.5),.30*sin(ph+pi),.05+.30*sin(ph+pi*1.5)),.10+.05*sin(2*ph)
        elif gait=='rear': bob,pit,st,nk=0,-.62+.04*sin(ph),(1.15,-.25,.9,-.1),.30
        else: bob,pit,st,nk=0,0,(.03,.02,-.06,.12),-.02+.05*sin(ph)
        if act=='sad': nk+=.35
        c.push(0,bob,pit+rot); q=.72 if child else .92; seat_=(-4,-58)
        def far():
            c.push(*seat_,le+.04*sin(ph+3.3)-pit*.7,q); arm2(c,n,22,-98,R[0]+.05*sin(ph+2.6),R[1]+.05*sin(ph+3)); c.pop()
        def near_():
            c.push(*seat_,le+.04*sin(ph+3.3)-pit*.7,q); torso(c,n,look,'ride'); c.push(5,-122,-le*.8+.03*sin(ph)+pit*.5,1.22 if child else 1.); head(c,n,look,ph,mood,sleep); c.pop(); a=(F[0]+.05*sin(ph+3),F[1]+.05*sin(ph+3.4)); p=arm2(c,n,-24,-98,*a,item=f1,g=g-le); c.pop(); return p
        if n and cp:
            p=ph; c.push(*seat_,le*.5,q*1.05); u=np.linspace(0,1,9); wn=1. if go_ else .25; back=[(-20-(90+210*wn)*z**1.1,-118+(190-150*wn)*z+(10+20*wn)*z*sin(p-z*4.2)) for z in u]; fr=[(6-(30+210*wn)*z**1.2,-104+(236-96*wn)*z+(10+20*wn)*z*sin(p-z*4.2-.8)) for z in u]; c.fill(np.array(back+fr[::-1]),cp,GOLD,5,h=11,r=26,tex='silk'); [c.fill(limb([tuple(np.array(back[j])*(1-m)+np.array(fr[j])*m) for j in range(1,9)],[2,5,6,7]),mixc(cp,'#ffffff',.07),h=6,r=9,tex='silk') for m in(.3,.55,.78)]; c.pop()
        if n: far()
        horse(c,coat,ph,st,nk,ph,sadc=sadc or RED,saddle=bool(n),wild=not n)
        if n:
            c.push(*seat_,0,q); tx='silk' if h_.get('pat') else 'felt'; c.fill([limb([(-6,0),(34,34),(26,84)],[25,22,15])],h_['coat'],GOLD if h_['coat']!=GOLD else INK,4,h=10,r=16,tex=tx); c.fill(limb([(29,62),(27,92)],[15,14]),DRED if h_['coat']!=RED else INK,h=6,r=9); boot(c,26,104,-.12,DRED if h_['coat']!=RED else INK); c.cord([(24,26),(26,-2)],3,GOLD); c.pop()
            c.cord(cr([(196,-96),(130,-92),(60,-104)],False),3.4,GOLD) if act in('reins','flat','sad') and go_ else None; near_()
        return c.done()
    return Lazy(N if gait!='stand' else N,lambda i:cached(f'{key}|{i}',lambda:one(i)))
THINGS=dict(spear=spear(300,170),lance=spear(330,150),sword=sword(150),axe=axe(190,0,90),flag=spear(300,150,0.,('#2a2f4a','sun')),flagd=spear(300,150,0.,('#1c1a22','dots')),flagj=spear(300,150,0.,(RED,'sun')),whip=lambda c:(c.cord([(0,20),(0,-60)],7,BRWN),c.cord(cr([(0,-60),(-30,-100),(-80,-104),(-130,-70)],False),4,INK)))
def fig_gallop(f,G,x,y,t,k=1.,ph=0,**kw): f.b(G[int(t*60+ph)%len(G)],x,y,k,**kw)
