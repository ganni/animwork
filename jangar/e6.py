# Jangar, e6: Sanal carries his horse up the mountain (Ovla, 1908: at sunset it falls at the foot of the white mountain;
# he takes it on his shoulders, climbs to the top and lays it in a cave). A sample scene for the second version.
#   python e6.py sheet out.jpg 1,2,3...     stills      python e6.py part i n out.mp4   frames i of n, half size
from film import *
import sys,subprocess
from bearer import *; from math import log
C1,C2,C3,DUR=3.8,11.1,20.3,30.6         # the three cuts, and the length
CAPS=(('Цагаан уулын бэлд\nхүлэг нь цаашаа явж чадсангүй.',.45,5.0),('Тэгэхэд Санал морио\nөөрөө үүрээд',5.3,10.9),('уул өөд гарлаа.',11.95,18.6))
G=770; K1=1.4; HK=K1*HS
def key(t,*ks):                         # (time, value) with soft ways between
    if t<=ks[0][0]: return ks[0][1]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<b: return lerp(u,v,float(ss(a,b,t)))
    return ks[-1][1]
RP=cr([(-400,838),(-100,812),(220,762),(520,680),(800,575),(1080,462),(1360,342),(1660,226),(1960,96),(2300,-60)],False,24)
ridge=lambda x:float(np.interp(x,RP[:,0],RP[:,1]))
slope=lambda x:atan2(ridge(x+20)-ridge(x-20),40)
def slopep():
    def fn(c):
        P=np.vstack([RP,[[2300,1000],[-400,1000]]]); c.fill(P,'#cfc7e0','#f3dfa8',7,h=16,r=60); r=rn(5)
        for x in np.arange(-60,2200,150): X=x+r.uniform(-30,30); Y=ridge(X)+r.uniform(95,150); c.cord(spiral(X,Y,r.uniform(20,34),1.35,r.uniform(0,6),1 if r.uniform()<.5 else -1),4.5,'#8f82b4')
        for x in np.arange(300,2200,230): X=x+r.uniform(-40,40); Y=ridge(X)+r.uniform(230,330); c.cord(spiral(X,Y,r.uniform(28,44),1.4,r.uniform(0,6),1),5,'#8f82b4')
        top=[(x,ridge(x)+3) for x in np.arange(1180,2300,30)]; low=[(x,ridge(x)+4+(40+32*abs(sin(x*.021))+(x-1180)*.05)*min(1,(x-1180)/170)) for x in np.arange(2290,1180,-22)]; c.fill(np.array(top+low,float),'#fbf8f6','#8f82b4',4,h=9,r=16)
    return mk('e6slope4',2760,1130,430,100,fn)
def cavep():
    def fn(c):                          # a crag with a dark mouth, and a little snow on it
        c.fill(np.array([(-190,60),(-168,-8),(-128,-30),(-112,-96),(-62,-128),(-30,-186),(22,-168),(58,-206),(104,-140),(150,-118),(166,-44),(214,-14),(236,60)],float),'#a79cc6','#f3dfa8',6,h=15,r=26)
        c.fill(cr([(-46,-150),(-30,-186),(22,-168),(58,-206),(104,-140),(84,-146),(62,-168),(30,-140),(0,-152),(-22,-138)]),'#fbf8f6','#8f82b4',3.5,h=8,r=12)
        c.fill(cr([(-62,60),(-66,-16),(-38,-70),(4,-92),(44,-66),(66,-20),(60,60)]),'#1a1226','#6a5a90',4,h=3,r=10); c.cord([(-128,-30),(-104,-10),(-110,30)],4,'#8f82b4'); c.cord([(150,-118),(118,-74),(130,-20)],4,'#8f82b4')
    return mk('e6cave4',470,300,215,225,fn)
MOUTH=[(-420,40),(-452,-120),(-430,-300),(-350,-440),(-230,-520),(-60,-566),(120,-560),(290,-500),(400,-390),(455,-230),(470,-60),(450,40)]
def wallp():                            # the cave at the top, from near: a wall of rock and its dark mouth, with ice on the lip
    def fn(c):
        c.fill(np.array([(-560,60),(-548,-90),(-590,-170),(-520,-330),(-540,-420),(-420,-560),(-400,-690),(-240,-740),(-180,-860),(1200,-880),(1200,60)],float),'#8f86bb','#d9cfa6',7,h=20,r=60)
        for x,y,q in((-500,-250,30),(560,-420,54),(640,-160,44),(760,-560,60),(200,-700,40),(-150,-690,30),(900,-250,58)): c.cord(spiral(x,y,q,1.5,x*.01),5,'#6a6198')
        for P in([(-540,-420),(-470,-380),(-480,-300)],[(-400,-690),(-330,-640),(-350,-560)],[(420,-880),(470,-740),(560,-700)],[(520,60),(560,-60),(640,-90)]): c.cord(cr(P,False),5,'#6a6198')
        c.fill(cr(MOUTH),'#120d20','#5d5488',7,h=4,r=16)
        for x,y,q in((-180,-330,60),(170,-360,72),(20,-180,50)): c.cord(spiral(x,y,q,1.4,x*.02),4,'#231b3a')
        r=rn(3); E=cr(MOUTH); I=[]
        for x in np.arange(-330,380,44):
            u=E[E[:,1]<-200]; y=float(np.interp(x,*(lambda a:(a[:,0],a[:,1]))(u[np.argsort(u[:,0])]))); l=r.uniform(26,92)*(1-.35*abs(x)/400)*(.45+.55*sin(x*.019+1)**2); X=x+r.uniform(-15,15); r.uniform()<.52 and I.append(np.array([(X-10,y-7),(X+10,y-7),(X+2,y+l)],float))
        c.fill(I,'#dfe8f6','#8f9fcc',3,h=7,r=7,tex='silk',gloss=.8)
        c.fill(cr([(-600,-160),(-530,-330),(-548,-428),(-424,-572),(-404,-704),(-240,-752),(-180,-872),(-120,-860),(-170,-760),(-226,-690),(-350,-640),(-372,-540),(-486,-410),(-478,-326),(-560,-190)]),'#eef0f8','#8f82b4',4,h=9,r=14)
    return mk('e6wall4',1840,980,620,900,fn)
def ledgep():                           # the ledge in front of it: snow, and at the left the edge of the mountain
    def fn(c):
        top=cr([(300,130),(330,60),(390,16),(500,2),(760,0),(1200,4),(2100,0)],False); c.fill(np.vstack([top,[[2100,240],[260,240]]]),'#cfc7e0','#f3dfa8',6,h=14,r=40)
        for x in range(520,2000,170): c.cord(spiral(x,74+(x//17%3)*12,22,1.35,x*.1,1 if x%340 else -1),4.5,'#8f82b4')
    return mk('e6ledge2',1960,320,-240,40,fn)
def gait(t,ST,x0,L,gy,sl,k,up=30.,D=.78):    # steps from one planted footprint to the next: near foot, far foot (x, y, tilt), which step, how far in it, the two together
    n=sum(t>=a for a in ST)-1; e=float(ss(0,D,t-ST[n])) if n>=0 else 0.; sx=lambda i:x0+i*L*k
    def foot(j):
        if n>=0 and n%2==j: X=sx(lerp(n-1,n+1,e)); return X,gy(X)-sin(pi*e)*up*k-3*k,sl(X)-.30*sin(pi*e)
        X=sx(n if n>=0 else j-1); return X,gy(X)-3*k,sl(X)
    return foot(0),foot(1),n,e,n+e if n>=0 else 0.,sx
def spearsp():                          # the enemy, far away: only their spears show over the hill
    def fn(c):
        r=rn(9)
        for i in range(46):
            x=20+i*30+r.uniform(-9,9); h=r.uniform(70,120); a=r.uniform(-.10,.10); c.push(x,0,a); c.cord([(0,20),(0,-h)],4,'#2a1a2a',tw=False); c.fill(cr([(-5,-h),(0,-h-26),(5,-h)]),'#c9b8c8',INK,1.6,h=3,r=3,tex='silk',gloss=.8)
            if i%7==3: c.fill(cr([(0,-h+6),(-46,-h+12),(-40,-h+24),(-50,-h+40),(0,-h+36)]),'#5a1a24',GOLD,2,h=4,r=6,tex='silk')
            c.pop()
    return mk('e6spears',1420,190,20,150,fn)
def pebble(): return mk('e6peb',30,30,15,15,lambda c:c.fill(cr([(-8,-3),(-2,-8),(7,-5),(9,3),(1,8),(-8,5)]),'#9a8fba',INK,2,h=5,r=6))
def burst(f,x,y,u,k=1.,n=9,col='#c79a78'):
    if not 0<u<1: return
    P=puff(col)
    for i in range(n): s_=(i/(n-1)-.5)*2; f.b(P,x+s_*(150+230*(1-(1-u)**2))*k,y-(26+34*(i%3))*u*k,k*(.35+.65*u),u*2+i,.9*(1-u)**1.3,sh=.1)
def plainsun(col,ray,r,k):              # the sun without its spiral: half hidden, the spiral looks like a grin
    def fn(c):
        for i in range(16): c.push(0,0,i*pi/8); c.fill(cr([(-9,-r-12),(0,-r-48-(i%2)*18),(9,-r-12)]),ray,INK,2.6,h=5,r=7,tex='silk'); c.pop()
        c.fill(circ(0,0,r),col,ray,7,h=16,r=44,tex='silk',gloss=.5)
    return mk(f'psun{col}{ray}{r}',r*2+170,r*2+170,r+85,r+85,fn,k)
M1,M2=3.0,5.62                         # two cuts inside the climb: to the big sun, and to their faces
class Dark:                             # everything sent through it is black, before the light
    def __init__(s,f): s.f=f
    def b(s,sp,x=0,y=0,k=1.,rot=0.,a=1.,mul=None,sh=None,**kw): s.f.b(sp,x,y,k,rot,a=a,mul=(.17,.11,.20),sh=0,**kw)
class Scene:
    def __init__(s):
        import bearer as b; q_=b.Q; b.Q=3.2; s.FC=Figs(); b.Q=q_; s.big=plainsun('#d63a22','#f0a040',235,1.7); s.low=plainsun(RED,GOLD,120,1.8)
        from stage import SDAG,TORN,BACK,load,hung,ground,grazers; s.gz=grazers; s.g=ground('#7e4e4e','#b87a56','#4a2a34',3); s.set=plainsun('#e2602f','#f4b050',105,1.6); s.F=Figs(); s.F.gear=load(TORN)+hung()+((SDAG(1),15,-4,-.55,'man','front',1.),)+tuple((m(1),x,y,r,'man','front',1.) for m,x,y,r in BACK); s.FC.gear=s.F.gear; s.band=bandp('#2a3a50',GOLD); s.B=bg('#33244f','#ea935c',key='e6a',y0=40,y1=800); s.B3=bg('#33244f','#f0a262',key='e6b',y0=0,y1=760); s.h2=hills('#6f4460','#b9789a',90,8); s.mt=mountain(1250,820,'#cfc7e0','#8f82b4',IV); s.sp=spearsp(); s.sl=slopep(); s.cave=cavep(); s.peb=pebble(); s.tear=drop('#7cc6e8'); s.far=mountain(900,420,'#8a6a9a','#c79ab8','#e8c8d0',seed=3); s.gr=cine.near('rock','#3a2030');s.caps=[(capt(a),t0,t1) for a,t0,t1 in CAPS]
        s.B4=bg('#141230','#3d3a70',key='e6n',y0=0,y1=760); s.moon=moonp(64); s.wall=wallp(); s.ledge=ledgep(); s.plain=hills('#1d1834','#3b3466',40,12,n=2); s.far4=mountain(900,420,'#3a3566','#5a5590','#8f93c4',seed=3); s.flake=mk('e6flake',16,16,8,8,lambda c:c.fill(circ(0,0,4.5),IV,h=2,r=3)); s.mist=puff('#c9d2ee')
    def place(s,f,t):                   # the dry land and the sun of e5b, on the same side, a little lower
        f.b(s.B,0,0); f.b(s.set,400,606+3*t,1.,t*.04,d=.25,sh=.1); f.b(s.mt,1690,800,1.,d=.5); strip(f,s.h2,0,740,.6); f.b(s.sp,-60+t*5,700,.8,d=.62,sh=0); f.b(s.sp,-560+t*5,706,.9,d=.64,sh=0); s.gz(f,t,[(1230+i*74+(i*41)%46,698+(i*7)%15,.25+.03*(i%3),1 if i%3 else -1) for i in range(9)],(.56,.48,.56),.8); strip(f,s.g,0,G-62)      # the herd has found grass at the foot of the mountain
    # ---------- the horse falls
    def fall(s,f,t):
        s.place(f,t); F=s.F; X=880
        w=ss(0,.9,t)*(1-ss(.95,1.1,t)); tr=w*sin(t*31)*2.2
        h=key(t,(0,166),(.95,158),(1.45,118),(1.85,60),(2.02,64),(2.2,60)); rot=key(t,(0,.02),(.95,.05),(1.4,.20),(1.9,-.02),(2.1,.0)); x=X+key(t,(0,0),(.9,8),(1.9,34)); y=G-h*HK
        fr=key(t,(.95,98),(1.7,84)); fy=key(t,(1.,14),(1.8,9)); rr=key(t,(1.35,-104),(2.,-20)); up=key(t,(1.2,.30),(2.,LIE)); ry=key(t,(1.3,14),(2.,8)); g=lambda a,b:(x+a*HK,G-b*HK)
        breath=ss(2.2,2.6,t)*sin((t-2.2)*3.1); neck=key(t,(0,.62),(.95,.78),(1.5,.55),(2.2,.86),(2.7,.94))+.012*breath; eye='open' if t<.8 else 'half' if t<2.5 else 'shut'
        # Sanal stands behind it, and goes down with it
        mh=key(t,(0,170),(1.15,168),(2.05,100),(2.9,92)); ml=key(t,(0,.04),(1.,.10),(2.,.30),(2.9,.58)); mx=X+key(t,(0,150),(1.2,150),(2.1,128),(2.9,122)); Gm=G-16; my=Gm-mh*K1; nod=key(t,(0,.10),(1.9,.05),(2.9,.24)); face='set' if t<1.0 else 'grief' if t<2.55 else 'weep'; lx=X+150
        F.upper(f,mx,my,K1,ml,nod,face,'body',feet=((lx-34*K1,Gm),(lx+26*K1,Gm)) if mh>128 else None,sq=key(t,(1.3,1.),(2.1,.86)))
        O,Hd=F.horse(f,x+tr,y,HK,rot,(g(fr,fy),g(rr,ry),g(fr+22,fy+2),g(rr+30,ry+1)),neck,eye,up,tail=.05*sin(t*1.9)+.5*ss(1.3,2.,t)*1.0,part='all')
        F.upper(f,mx,my,K1,ml,nod,face,'arms',(Hd.at(100,-70),Hd.at(26,-34)),(1,-1))
        burst(f,x,G-4,(t-1.72)/1.15,1.15)
        if t>2.75: u=t-2.75; hx_,hy_=T_(mx,my,ml,K1).to(4,-118,ml*.7-ml+nod).at(20,-42); v=max(0,u-.28); f.b(s.tear,hx_+5*u,hy_+42*min(u,.28)+900*v*v*.5+42*v,.40*min(1,.4+u*2.2),a=min(1,u*8)*(1 if v<.40 else 0),sh=.2)
    # ---------- he gets under it, and up
    def lift(s,f,t):
        s.place(f,t+C1); F=s.F; x=900; U=2.5
        if t<U:                                       # he ducks, pulls its legs over his shoulders one after the other, and takes it on his back
            z=t-U+.6; hh=key(t,(0,90),(.4,88),(1.05,50),(1.75,52),(U,66)); lean=key(t,(0,.50),(.4,.56),(1.05,1.22),(1.75,1.18),(U,.98)); off=key(t,(0,-34),(1.05,-50),(U,-22)); hr=key(t,(1.1,0),(1.85,-.30),(U,-.36))
            pull=ss(1.1,1.4,t)*(1-ss(2.1,2.4,t)); q=pull*sin(t*44)*1.2
            F.carry(f,x+off*K1+q*.5,G-hh*K1,K1,lean,((x-56*K1,G),(x+50*K1,G)),hrot=hr,neck=key(t,(0,.94),(1.3,.94),(2.4,1.46))+.05*sin(z*2.2)*ss(1.3,2.4,t),eye='shut',face='grief' if t<.75 else 'strain' if 1.05<t<2.2 else 'shut',nod=key(t,(0,.26),(.4,.26),(1.05,.0),(U,.02)),tail=key(t,(0,.55),(1.2,.55),(U,.12))+.06*sin(z*2.4),sq=key(t,(0,.8),(1.05,.56),(U,.62)),lag=q*.3,
                lie=(x+62*K1,G-8,key(t,(1.15,0),(2.4,1)),key(t,(1.1,0),(1.75,1)),key(t,(1.5,0),(2.2,1))),grab=(key(t,(.45,0),(1.05,1)),key(t,(.6,0),(1.3,1))))
            return
        t=t-U+.6; u=key(t,(0,0),(.75,0),(1.35,.30),(1.55,.31),(2.05,.04),(2.55,.02),(3.0,.34),(3.4,.42),(4.3,1.0),(4.75,.94),(5.2,.97))
        strain=ss(.7,1.2,t)*(1-ss(1.55,1.9,t))+ss(2.5,2.9,t)*(1-ss(4.2,4.6,t)); q=strain*sin(t*46)*1.5; q2=strain*sin(t*39+1)*.008
        stag=ss(4.25,4.75,t); fx=(-56,lerp(50,66,stag)); lift_=sin(pi*stag)*16
        hh=lerp(66,150,u); lean=lerp(.98,.26,u)+q2; hr=lerp(-.36,-.07,u)-q2*2+.05*sin(stag*pi); sq=lerp(.62,1.,ss(0,.7,u)); hipx=x+lerp(-22,6,u)*K1+q*.5+stag*8
        eye='shut'; F.carry(f,hipx,G-hh*K1+q*.3,K1,lean,((x+fx[0]*K1,G),(x+fx[1]*K1,G-lift_)),hrot=hr,neck=lerp(1.46,1.27,u)+q2*3+.05*sin(t*2.2),eye=eye,face='strain' if strain>.15 else 'shut' if t<.8 or 1.7<t<2.45 else 'worn',nod=lerp(.02,.14,u),tail=.06*sin(t*2.4)+.12*(1-u),sq=sq,lag=q*.3)
        burst(f,x+70*K1,G-2,(t-4.7)/.8,.45,7)
    # ---------- he climbs
    ST=[.35+i*1.06 for i in range(5)]+[7.15,8.25,9.35]; L=76.; K3=.80; X0=560
    def climb(s,f,t,how=''):            # how: '' the whole mountain; 'dark' the two of them black before the sun; 'near' their faces
        F=s.FC if how=='near' else s.F; k=s.K3; f.b(s.B3,0,0)
        if how=='dark': f.b(s.big,800,392,1.,t*.03,sh=0); f=Dark(f); f.b(s.sl,0,0,sh=0)
        else: stars(f,t,4,20,250,.75*ss(1,8,t)); f.b(s.far,210,820,1.,d=.45); f.b(s.low,952,372+7*t,1.75,t*.05,d=.55); strip(f,s.h2,300,852,.6); f.b(s.sp,-250+t*7,835,.95,d=.62,sh=0); f.b(s.cave,1600,ridge(1600)+14,1.,slope(1600)*.6); f.b(s.sl,0,0,sh=0)
        A,B_,n,e,ph,sx=gait(t,s.ST,s.X0,s.L,ridge,slope,k); s.log=(A,B_,n,e)
        hi=ss(5.75,6.15,t)*(1-ss(6.2,6.42,t)); hop=ss(6.2,6.4,t)*(1-ss(6.4,6.9,t))        # he stops, and shifts the weight
        bx=sx(ph-.5)+9*k; hh=139+9*sin(pi*e)-13*hi+7*hop; by=lerp(ridge(bx),(A[1]+B_[1])/2,.5)-hh*k; vel=sin(pi*e)
        for i,a in enumerate(s.ST):                   # small stones roll away behind his boots
            for j in range(3):
                v=t-a-.70-.05*j
                if 0<v<1.6: X=sx(i+1)-30-(70+30*j)*v*v*.9-20*v; f.b(s.peb,X,ridge(X)-5-abs(sin(v*9+j))*12*(1-v/1.6),(.5+.18*j)*k,-v*7-j,a=min(1,(1.6-v)*3),sh=.3)
        wake=ss(6.7,7.3,t); O=F.carry(f,bx,by,k,.38-.06*vel+.06*hi-.06*hop,((A[0],A[1]),(B_[0],B_[1])),(A[2],B_[2]),hrot=-.20+.025*sin(ph*pi)+.05*hop,lag=-4*vel,hy=-46-12*hop+3*hi,neck=1.24+.05*sin(ph*pi-.8)-.26*wake+.05*hop,eye='shut' if t<6.75 else 'half',face='strain' if hi>.2 or .02<hop else 'worn',nod=.10-.10*wake*(1-ss(8.3,8.9,t)),tail=.10*sin(ph*pi-.6)+.03*sin(t*2),skew=.10*(vel-.5))
    # ---------- he lays it in the cave at the top, and looks back
    S4=[.15,1.05,1.95,2.85]; K4=1.2; G4=742
    def arrive(s,f,t):
        F=s.F; k=s.K4; g=s.G4; f.b(s.B4,0,0); stars(f,t+9,4,34,430,1.); f.b(s.moon,250,190,1.,d=.3,mul=(1.75,1.75,1.6)); f.b(s.far4,120,800,.9,d=.45); strip(f,s.plain,0,716,.6)
        for i in range(11): r=rn(20+i); fire(f,20+i*37+r.uniform(-12,12),748+r.uniform(-14,22),.10+.05*r.uniform(),t,i*1.7,d=.62)       # the enemy's fires, far below
        f.b(s.wall,1180,g+4,1.); f.b(s.ledge,0,g-4)
        A,B_,n,e,ph,sx=gait(t,s.S4,690,84,lambda X:g+14,lambda X:0.,k,22.); s.log=(A,B_,n,e); vel=sin(pi*e); x=sx(3.5); D_=3.75        # x: between his feet, when he stands still
        d=ss(D_,D_+.95,t); hh=key(t,(D_,139),(D_+.95,64),(D_+1.7,50),(5.9,50),(7.0,92)); lean=key(t,(D_,.26),(D_+.95,.98),(D_+1.7,1.18),(5.9,1.18),(7.0,.44)); off=lerp(6,-22,d)-28*ss(D_+.95,D_+1.7,t)+16*ss(5.9,7.,t)
        w=1-ss(D_+.95,D_+2.0,t); wf=1-ss(D_+1.35,D_+2.05,t); wh=1-ss(D_+1.05,D_+1.75,t); low=ss(D_+.3,D_+.8,t)*(1-ss(D_+1.6,D_+2.1,t)); q=low*sin(t*43)*1.1
        br=ss(6.2,6.8,t)*sin((t-6.2)*2.5)*.022; look=ss(8.15,8.55,t); O=F.carry(f,(sx(ph-.5) if n<3 or e<1 else x)+off*k+q*.5,g+14-hh*k-6*vel*k,k,lean-.04*vel,((A[0],A[1]),(B_[0],B_[1])),(A[2],B_[2]),hrot=key(t,(D_,-.08),(D_+.95,-.34),(D_+1.95,0))+.02*sin(ph*pi)*(1-d),lag=-3*vel+q*.3,
            neck=key(t,(D_,1.27),(D_+.95,1.44),(D_+2.,.95),(7.2,.95),(7.9,.86))+.012*sin((t-6.2)*2.5)*ss(6.2,6.8,t)+.04*sin(ph*pi-.8)*(1-d),eye='shut' if t<7.35 else 'half',face='strain' if low>.2 else 'worn' if t<6.1 else 'tender' if t<8.25 else 'front' if t<8.4 else 'back',
            nod=key(t,(D_,.10),(D_+.95,.02),(5.9,.02),(6.9,.24),(8.1,.24),(8.6,-.06)),tail=key(t,(D_+.95,.05),(D_+2.,.55))+.04*sin(t*1.7),skew=.08*(vel-.5)*(1-d),sq=key(t,(D_,1.),(D_+.95,.62),(5.9,.56),(7.,.82)),lie=(x+62*k,g+6,w,wf,wh),grab=(1-ss(5.75,6.5,t),1-ss(5.8,6.6,t)),pat=16*sin((t-6.5)*2.1)*ss(6.5,7.,t)*(1-ss(8.,8.4,t)),breath=br)
        N=O.to(94,-30,.95).at(156,-40)
        for i in range(3):                            # its breath in the cold: it lives
            v=(t-6.75-2.51*i)/1.7
            if 0<v<1: f.b(s.mist,N[0]+34*v,N[1]-30*v,.16+.40*v,v,.34*(1-v)**1.2*min(1,v*6),sh=0)
        r=rn(8)
        for i in range(46): vx,vy,p,q_=r.uniform(-34,-12),r.uniform(26,58),r.uniform(0,6),r.uniform(.45,1.1); X=(r.uniform(0,2000)+vx*t)%2000-40; Y=(r.uniform(0,900)+vy*t)%900-20; f.b(s.flake,X+9*sin(t*1.2+p),Y,q_,a=.85*(1-ss(620,760,X)*.75),sh=.15)
    def frame(s,t):
        f=Fr(PH)
        if t<C1: f.cam=(lerp(1010,1030,t/C1),lerp(452,560,float(ss(.9,3.4,t))),lerp(1.05,1.42,float(ss(.6,3.7,t)))); c0=f.cam; s.fall(f,t); L_=(930,520,820,1.16,.52,(1.06,.97,.94))
        elif t<C2: u=t-C1; z0=float(ss(.3,2.4,u)); z=float(ss(4.5,6.3,u)); f.cam=(960+shake(u,6.62,3),lerp(lerp(566,520,z0),430,z),lerp(lerp(1.46,1.34,z0),1.12,z)); c0=f.cam; s.lift(f,u); L_=(930,500,820,1.16,.52,(1.06,.97,.94))
        elif t>=C3: u=t-C3; z=float(ss(2.8,7.,u)); z2=float(ss(8.,10.2,u)); f.cam=(lerp(lerp(930,1010,z),905,z2),lerp(lerp(432,520,z),462,z2),lerp(lerp(1.03,1.26,z),1.10,z2)); c0=f.cam; s.arrive(f,u); L_=(1000,500,980,1.10,.50,(.90,.98,1.16))
        else:
            u=t-C2; L_=(930,380,900,1.16,.56,(1.05,.98,.96))
            if u<M1: z=float(ss(.3,M1+1.,u)); f.cam=(lerp(960,900,z),lerp(425,432,z),lerp(1.,1.16,z)); how=''
            elif u<M2: z=(u-M1)/(M2-M1); f.cam=(lerp(790,812,z),lerp(412,398,z),lerp(1.50,1.66,z)); how='dark'; L_=(960,400,900,1.12,.60,(1.04,.98,.96))
            else: z=float(ss(M2,C3-C2,u)); f.cam=(lerp(962,1072,z),lerp(336,274,z),lerp(2.9,3.25,z)); how='near'
            c0=f.cam; s.climb(f,u,how)
        z=c0[2]; zz=1+(z-1)*.5; ox=(960-c0[0])*.55; f.cam=(960,425,1.)
        if t<C2: f.b(s.gr,40+ox,965,.9*zz,sh=0); f.b(s.gr,1890+ox,980,.8*zz,sh=0,sx=-1)
        f.im[:PH]=cv2.multiply(f.im[:PH],cine.lightmap(L_),scale=1/128.); f.h=H; f.im[PH:]=s.band
        for C,t0,t1 in s.caps:
            al=float(1-ss(t1-.3,t1,t))
            if al>0 and t>t0:
                for r,y,dl,_ in C:
                    u=t-t0-dl
                    if u>0: (f.b(r,960,y,t=u,a=al,soft=.3) if u<float(r.R.max())+.4 else f.b(r.full,960,y,a=al,sh=0))
        return f.im
if __name__=='__main__':
    from math import log
    if sys.argv[1]=='sheet':
        S=Scene(); ts=[float(x) for x in sys.argv[3].split(',')]; w=int(sys.argv[4]) if len(sys.argv)>4 else 640; c=int(sys.argv[5]) if len(sys.argv)>5 else 3; I=[]
        for t in ts: x=cv2.resize(S.frame(t),(w,w*9//16),interpolation=cv2.INTER_AREA); x=np.ascontiguousarray(x); cv2.putText(x,f'{t:.2f}',(6,18),0,.5,(255,255,255),1); I.append(x)
        while len(I)%c: I.append(np.zeros_like(I[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)])[:,:,::-1],[1,90])
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]); N=int(DUR*60); a,b=N*i//n,N*(i+1)//n; S=Scene(); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','60','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for j in range(a,b): p.stdin.write(cv2.resize(S.frame(j/60),(960,540),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
