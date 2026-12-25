"""heads carved as clean court-style profiles: silhouette first, then the eye, ear, lips, and a beard that follows the jaw"""
import numpy as np, math
from sc import *
R=math.radians
def _arc(cx,cy,r,a0,a1,n=16,ry=None): t=np.linspace(R(a0),R(a1),n); return np.column_stack([cx+r*np.cos(t),cy+(ry or r)*np.sin(t)])
def snail(c,x,y,r,z,flip=1,h=.055):
    """one tight curl: a small dome with a spiral cut into it"""
    c.ell(x,y,r,r*1.04,h,z,kk=.004)
    t=np.linspace(.3,3.3*math.pi,26); q=r*(.86-.74*t/t[-1]); c.sweep(np.column_stack([x+flip*q*np.cos(t),y+q*np.sin(t)]),.0115,0,-1,'carve',0,.026,.02)
PROF=[(.262,.42),(.305,.30),(.326,.215),(.330,.165),(.312,.115),(.326,.065),(.368,-.015),(.425,-.092),(.440,-.128),(.418,-.156),(.368,-.166),(.350,-.180),(.374,-.208),(.380,-.232),(.350,-.250),(.368,-.272),(.362,-.302),(.332,-.322),(.344,-.362),(.338,-.420),(.285,-.468),(.17,-.455),(.02,-.385),(-.10,-.29),(-.20,-.34),(-.34,-.29),(-.43,-.08),(-.46,.18),(-.38,.42),(-.16,.56),(.10,.56)]
def face(c,lid=0):
    """profile head, facing +x, chin -.46 .. crown +.56; one large eye seen from the front, as on the old reliefs"""
    c.plate(spline(PROF,220,True),.205,.115,.02,kk=.02,blur=1.2)
    c.ell(.00,.10,.34,.36,.238,.02,kk=.06)                                                                       # temple and side of the skull
    c.ell(.135,-.120,.185,.125,.236,.02,rot=-.35,kk=.06)                                                         # cheek
    c.sweep([(.318,.150),(.332,.055),(.372,-.030),(.402,-.098)],[.030,.031,.038,.046],.150,1.0,kk=.03,sp=14)      # bridge and tip of the nose
    c.ell(.348,-.114,.042,.036,.222,.02,rot=.15,kk=.02); c.sweep([(.306,-.074),(.297,-.112),(.316,-.146)],.012,0,-1,'carve',0,.020,.02,10)   # nostril wing
    c.ell(.335,-.212,.060,.023,.215,.02,rot=-.16,kk=.010); c.ell(.328,-.274,.052,.024,.210,.02,rot=.14,kk=.010)   # lips
    c.sweep([(.378,-.243),(.335,-.240),(.272,-.247)],[.011,.012,.007],0,-1,'carve',0,.040,.02,10)
    c.ell(.180,.045,.158,.104,0,0,mode='carve',depth=.052,clip=.001,rot=-.05,pw=1)                               # socket
    c.ell(.178,.040,.112,.060,.235,.02,rot=-.05,kk=.008)                                                         # eyeball
    gx,gy=getattr(c,'gz',(0,0)); y=.050-.026*lid+.022*gy; ex=.194+.040*gx; c.tint(.178,.040,.108,.056,5,-.05); kg=c.base==10; c.tint(ex,y-.002,.0375,.0420,9 if kg else 6,only=c.base+5); kg and c.tint(ex,y-.002,.0185,.0215,6,only=c.base+9); c.ell(ex,y,.036,.0405,.0,0,mode='add',depth=.014,clip=.02,pw=.5); c.ell(ex,y,.0150,.0175,0,0,mode='carve',depth=.014,clip=.02,pw=1)
    c.tint(.335,-.212,.056,.020,7,-.16,only=c.base); c.tint(.328,-.274,.048,.021,7,.14,only=c.base)
    g=.075*lid; up=[(.050,.022),(.105,.088-g*.8),(.180,.112-g),(.255,.090-g*.9),(.306,.032)]
    if lid>0: c.plate(spline(np.array([(.050,.024),(.105,.090),(.180,.114),(.255,.092),(.306,.034),(.255,.088-g*.9),(.180,.110-g),(.105,.086-g*.8)]),60,True),.232,.05,.02,kk=.006)
    lo=[(.050,.022),(.115,-.022),(.190,-.034),(.255,-.012),(.306,.032)]
    c.stroke(up,[.010,.022,.026,.023,.010],6,20); c.sweep(up,[.013,.023,.026,.024,.012],.250,.75,kk=.004,sp=20,lab=c.base+6); c.sweep(lo,[.012,.015,.016,.015,.012],.238,.75,kk=.004,sp=20,lab=c.base+6); c.stroke(lo,[.008,.012,.013,.012,.008],6,20)
    c.sweep([(-.005,.120),(.070,.182),(.170,.208),(.265,.188),(.322,.142)],[.012,.030,.034,.031,.020],.238,.85,kk=.008,sp=20,lab=c.base+6)      # brow
def ear(c,x=-.155,y=-.005,ring=True):
    c.ell(x,y,.084,.130,.262,.055,rot=.16,kk=.004)
    c.ell(x+.012,y+.012,.050,.086,0,0,mode='carve',depth=.050,clip=.02,rot=.16,pw=.8); c.sweep(_arc(x+.004,y+.004,.026,40,250,ry=.052),.0145,.262,.8,kk=.004)
    c.ell(x+.014,y-.108,.036,.038,.262,.050,kk=.006); c.ell(x+.062,y-.018,.020,.026,.262,.045,kk=.005)
    if ring: c.sweep(_arc(x+.014,y-.178,.042,-215,35,14),[.010,.018,.022,.018,.010],.262,.8,kk=.003,lab=c.base+3)
def jaw_line(a):
    """upper edge of the beard, a=0 by the ear .. 1 under the lip"""
    p=spline([(-.075,-.055),(-.030,-.150),(.055,-.222),(.150,-.262),(.245,-.282),(.300,-.325),(.350,-.345)],60); return p[int(round(a*(len(p)-1)))]
def lift(y,k=.19): q=np.clip((-.38-np.asarray(y,float))/.34,0,1); return k*q*q*(3-2*q)      # below the chin the beard hangs over the chest
def taper(r,n,e=.28): t=np.linspace(0,1,n); return np.maximum(r*np.minimum(np.minimum(t,1-t)/e,1)**.6,r*.12)
@part(2)
def moustache(c):
    p=[(.356,-.184),(.300,-.182),(.236,-.204),(.182,-.244),(.150,-.262)]
    c.sweep(p,[.018,.029,.033,.027,.010],.240,.8,kk=.006,sp=20)
    q=spline(p,20); d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]; n=np.column_stack([-d[:,1],d[:,0]])
    [c.sweep(q[3:-3]+n[3:-3]*o,.0095,0,-1,'carve',0,.013,.03) for o in(-.011,.011)]
@part(2)
def beard(c,L=1.05,curls=True,**k):
    """court beard: snail curls along the jaw, then waved strands broken by a row of curls and squared off at the end"""
    bot=-.46-L*.62; top=-.40
    fx=lambda y:.352-.085*np.clip((top-y)/(top-bot),0,1); bx=lambda y:-.055+.055*np.clip((top-y)/(top-bot),0,1)
    J=np.array([jaw_line(a) for a in np.linspace(0,1,16)])
    poly=np.vstack([J,[(.372,-.40),(fx(-.5)+.012,-.50),(fx(bot),bot+.03),(fx(bot)-.03,bot),(bx(bot)+.03,bot),(bx(bot),bot+.03),(bx(-.6),-.60),(-.085,-.42),(-.115,-.22)]])
    c.plate(poly,.185,.07,.06,kk=.012,blur=1.2); lo=poly[(poly[:,1]<-.55)]; lo=np.vstack([[(fx(-.52),-.52)],lo,[(bx(-.52),-.52)]]); c.plate(lo,.18,.05,.06+.085,kk=.03,blur=2.0)
    n=6; W=6.0
    def strands(y0,y1,ph=0):
        for i in range(n):
            u=(i+.5)/n; ys=np.linspace(y0,y1,40); xs=bx(ys)+(fx(ys)-bx(ys))*u+.0125*np.sin((ys-y0)/(-.115)*math.pi*1.0+ph)
            c.sweep(np.column_stack([xs,ys]),(fx(ys)-bx(ys)).mean()/n*.56,list(.212+lift(ys)),.95,kk=.002)
            c.sweep(np.column_stack([xs-.002,ys]),taper(.0105,40,.1),0,-1,'carve',0,.022,.04)
    def row(y,r=.040,z=.225):
        for i in range(n): u=(i+.5)/n; snail(c,float(bx(y)+(fx(y)-bx(y))*u),y,r*(fx(y)-bx(y))/.36,z+float(lift(y)),1 if i%2 else -1)
    if curls:
        m=.5*(top-.10+bot)-.02
        strands(-.44,bot+.04); row(m); row(m-.078); row(bot+.105); row(bot+.034)
    else: strands(-.44,bot-.02)
    # curls that follow the jaw, two rows deep, over the roots of the strands
    for r,(k0,off,z) in enumerate(((10,.150,.205),(9,.082,.215),(9,.020,.225))):
        for i in range(k0):
            a=.10+.90*(i+.5*(r%2)+.1)/k0; p=jaw_line(min(a,1)); q=jaw_line(max(a-.05,0)); w=jaw_line(min(a+.05,1)); d=w-q; d/=np.hypot(*d); nn=np.array([d[1],-d[0]]); e=p+nn*(off+.018)
            if e[0]>.352 or e[1]<-.50: continue
            snail(c,float(e[0]),float(e[1]),.039,z,-1)
    moustache(c)
@part(3)
def cap(c):
    """royal cap with a rolled brim"""
    dome=[(.29,.27),(.27,.44),(.15,.575),(-.06,.625),(-.27,.565),(-.42,.41),(-.465,.20),(-.40,.13),(0,.22)]
    c.plate(spline(dome,90,True),.27,.24,.05,kk=.02,blur=1.4)
    q=[(.338,.250),(.2,.305),(-.05,.285),(-.30,.195),(-.452,.100)]
    c.sweep(q,[.066,.076,.080,.076,.064],.180,.95,kk=.008,sp=30); p=spline(q,60); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]; n=np.column_stack([-d[:,1],d[:,0]])
    for o in(-.034,.034): c.sweep((p+n*o)[1:-1],.0115,0,-1,'carve',0,.024,.03)
    for i in range(3,len(p)-2,4): c.sweep([p[i]+n[i]*.030,p[i]-n[i]*.030],.0110,0,-1,'carve',0,.020,.03)
@part(2)
def bun(c):
    """hair gathered at the nape in rolls"""
    for i,(x,y,r) in enumerate([(-.455,.005,.098),(-.452,-.095,.104),(-.430,-.195,.100),(-.385,-.285,.082)]): c.sweep([(x-r*.55,y-.012),(x+r*.75,y+.022)],[.050,.056],.13,1.0,kk=.004)
def lock(c,p,r,z,g=2,kk=.004,deep=.022,hang=0):
    """one lock of hair: a round strand with soft lines along it"""
    t=np.linspace(0,1,len(p)); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]+1e-9; n=np.column_stack([-d[:,1],d[:,0]]); rr=np.interp(t,np.linspace(0,1,len(r)),r)
    zz=z+(lift(p[:,1],hang) if hang else 0*t); c.sweep(p,rr,list(zz),.9,kk=kk)
    for o in ((-.38,.38) if g==2 else (0,)): a=slice(2,-2); c.sweep(p[a]+n[a]*(rr[a,None]*o),np.minimum(taper(.0115,len(p)-4),rr[a]*.28),0,-1,'carve',0,deep,.04)
@part(2)
def wild(c,L=1.35,seed=3,blow=0,z=.05,front=False,sw=0):
    """a mane of long heavy locks falling down the back"""
    g=np.random.default_rng(seed); n=11
    c.plate(spline([(.24,.34),(.18,.52),(-.05,.63),(-.32,.58),(-.55,.36),(-.66,.0),(-.70,-.4),(-.58,-.75),(-.34,-.80),(-.24,-.4),(-.20,.05),(0,.2)],80,True),.16,.2,z,kk=.03)
    for j,i in enumerate(sorted(range(n),key=lambda i:(i%2,i))):
        u=i/(n-1); st=np.array([.20-.42*u,.52-.36*u*u]); r0=.60-.34*u
        e=np.array([-.98+.80*u+blow*.35,-.42-.62*math.sin(u*2.2)*L*.8-.10*g.random()])
        w1=np.array([-.02-r0*.72,.42-.34*u+.10*(1-u)]); w2=np.array([-.12-r0*.98,-.05-.10*u]); w3=(w2*.45+e*.55)+[.05,-.02]
        p=spline([st,w1,w2,w3,e],44); t=np.linspace(0,1,len(p)); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]; nn=np.column_stack([-d[:,1],d[:,0]])
        p=p+nn*(.040*np.sin(t*12+i*1.7+sw)*t**.7)[:,None]
        lock(c,p,[.05,.078,.084,.078,.060,.022],z+.10+.05*(i%2),hang=.15); q=p[-1]
@part(2)
def wild_front(c):
    """short locks over the brow and in front of the ear"""
    for i in range(6):
        a=i/5; x=.285-.46*a; y=.31+.11*math.sin(a*2.4)
        p=spline([(x-.12,y+.19),(x-.01,y+.12),(x+.030,y+.00),(x-.005,y-.085-.03*a)],18); lock(c,p,[.040,.054,.050,.014],.205+.022*(i%2),1)
    for i,(x,y,l) in enumerate([(-.21,.20,.52),(-.13,.16,.42)]):
        p=spline([(x,y+.06),(x+.035,y-l*.3),(x-.012,y-l*.65),(x+.018,y-l)],22); lock(c,p,[.040,.052,.046,.013],.215+.012*i,1)
@part(2)
def shag(c,L=.95,z=.07,seed=5):
    """a wild beard: overlapping pointed tufts that start at the jaw, cheek left bare"""
    g=np.random.default_rng(seed); bot=-.46-L*.52
    J=np.array([jaw_line(a) for a in np.linspace(0,1,16)])
    poly=np.vstack([J,[(.375,-.42),(.350,-.62),(.255,bot+.06),(.150,bot),(.03,bot+.12),(-.075,-.60),(-.12,-.40),(-.13,-.20)]])
    c.plate(poly,.17,.09,z,kk=.012,blur=1.4); lo=np.array([(.352,-.60),(.255,bot+.06),(.150,bot),(.03,bot+.12),(-.070,-.60),(-.02,-.50),(.30,-.50)]); c.plate(lo,.15,.07,z+.075,kk=.03,blur=2.0)
    rows=[]
    for r in range(5):
        for i in range(5):
            u=(i+.5+.5*(r%2)-.25)/5; b=jaw_line(u); y=b[1]-.055-.125*r-.03*(1-abs(2*u-1)); x=b[0]*(1-.10*r)+.015*r
            if y<bot+.10: continue
            rows.append((r,x,y,.20+.05*g.random(),g.uniform(-.03,.03)))
    for r,x,y,l,s in sorted(rows,key=lambda q:-q[0]):
        p=spline([(x,y+.055),(x+.016,y-l*.35),(x+s*.5-.006,y-l*.7),(x+s,y-l)],16); lock(c,p,[.030,.047,.036,.008],.165+.012*(4-r),1,kk=.003,hang=.17)
    moustache(c)
def head(c,ne,kind,tilt=0,s=.163,lid=0,**k):
    ne=np.array(ne); r=R(tilt)
    c.push(*(ne+np.array([.012,.0])+np.array([-math.sin(r),math.cos(r)])*(.066)),s,r)
    if kind=='king': bun(c); face(c,lid); c.tint(-.30,.06,.24,.26,2,only=c.base); cap(c); beard(c,**k); ear(c)
    elif kind=='worker': face(c); c.tint(-.10,.36,.40,.24,2,only=c.base); c.tint(-.36,.10,.12,.24,2,only=c.base); ear(c,ring=False); c.sweep([(.31,.26),(.0,.33),(-.42,.20)],.016,0,-1,'carve',0,.03,.02,12)
    elif kind=='wild': wild(c,**k); face(c,lid); shag(c); wild_front(c)
    elif kind=='loose': wild(c,**k); face(c,lid); beard(c,L=.8,curls=False); wild_front(c)
    c.pop()
if __name__=='__main__':
    import sys; out=[]
    for sc_ in (182,520):
        c=Canvas(3.0*sc_,2.15*sc_,sc_,.95*sc_,.85*sc_); head(c,(-.012,-.066),'king',0,1); c.push(1.45,0,1,0,True) if 0 else None
        d=Canvas(3.0*sc_,2.15*sc_,sc_,1.25*sc_,.85*sc_); head(d,(-.012,-.066),'wild',0,1)
        r=[]
        for q in(c,d): b=finish(q.b,5,1.15) if sc_==182 else cv2.GaussianBlur(q.b,(0,0),2); r.append(cv2.resize(preview(b),(1000,717),interpolation=cv2.INTER_CUBIC))
        out.append(np.hstack(r))
    cv2.imwrite('nh.jpg',np.vstack(out),[1,92])
