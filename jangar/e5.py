# Jangar, e5: the khan catches him, and the spears (Ovla, 1908: their khan, enraged, rushes ahead on his bob-tailed Shara Tsokhor, as big as a hill, seizes
# Burul Galzan by his long tail, a million warriors close the ring, "Seize him!" he shouts, and lets go. Five thousand spears strike Sanal in the back, five
# thousand his horse; Sanal clenches his back teeth and shouts the war cry of Jangar; at that shout the horse bucks and bucks, and they fall out like rain).
from stage import *; from e3 import Rider,gal; from e4 import Scene as E4; from e7b import stand
A0=10.8                                 # the khan's chase; then the clock starts at 0 again
H1,GR,H2,SH,LG,H3=3.7,4.55,5.3,7.0,8.65,9.6      # he reaches; he has the tail; the horse is pulled back; he shouts (close); he lets go; Sanal's face
BACK_=LG-.45                            # from his shout back to the whole picture, in time to see the tail spring out of his hand
N1,CRY=5.4,7.45                         # from 0: to the two faces; Sanal's war cry
C1=9.4; C2=C1+6.7; C3=C2+2.6; SAY=C3+2.15        # at his cry the horse rears; he rides through them; those who stay behind; what they say
L5=C1+5.55; N5=C1+5.                    # the last spear falls; a cut to it, before that
CAPE=C1+2.3                             # his cape, nailed to him by the spears, is torn off his shoulders
VO=(('e5a',.4),('e5b',3.95),('e5c',SH),('e5d',8.75),('e5e',A0+.35),('e5f',A0+3.45),('e5g',A0+5.7),('e5h',A0+C1+.6),('e5i',A0+C1+2.45),('e5j',A0+C1+3.75),('e5k',A0+C3-.85),('e5l',A0+SAY))
QR,QX=.075,12.                          # how hard it shakes itself: its turn, and how far to the side
FLY=.50                                 # how long a spear is in the air
G=796
def shaft(tip):                         # a spear, its point at 0,0 and the shaft going up; without its point when it is stuck
    def go(c):
        c.cord([(0,-26 if tip else -2),(0,-250)],8.5,BRWN,tw=False); c.fill(limb([(0,-34),(-10,-50),(-6,-66)],[3,6,2]),'#8a2a20',h=4,r=5); c.cord([(-5,-128),(5,-131)],3,GOLD,tw=False)      # one ring only: with more of them it looked like an arrow
        if tip: c.fill(cr([(0,0),(-12,-34),(-3,-52),(3,-52),(12,-34)]),GREY,INK,3,h=7,r=8,tex='silk',gloss=1.)
        else: c.fill(circ(0,0,9,6),INK,h=2,r=3)
    return mk(f'e5sh3{tip}',60,280,30,264,go)
class Scene(Film_):
    DUR=A0+SAY+4.05; CUTS=(H1,H2,SH,BACK_,H3,A0,A0+N1,A0+C1,A0+N5,A0+C2,A0+C3)
    CAPS=(('Хаан цэргээ дагуулан\nараас нь нэхэв.',.4,H1),('Саналын морийг\nсүүлнээс нь шүүрч авав.',3.95,6.8),('«Барьж ав!» гэхэд',SH,8.65),('цэргүүд нь тал талаас нь\nбүслэн авав.',8.75,A0+.25),('Саналын нуруунд\nтаван мянган жад,',A0+.35,A0+3.35),('морины нь цээжинд\nтаван мянган жад шигдэв.',A0+3.45,A0+N1+.2),('Санал шүдээ зууж,\nЖангарын уриаг хашхирав.',A0+5.7,A0+C1+.4),('Тэгэхэд хүлэг нь цоройж,',A0+C1+.6,A0+C1+3.6),('сүүлчийн жадыг унатал сэгсрэв.',A0+C1+3.75,A0+C2+.3),('Ард нь хоцорсон цэргүүд хэлэв:',A0+C3-.85,A0+SAY-.1),('«Хүчит хааны жинхэнэ элч\nгэж энэ дээ!»',A0+SAY,A0+SAY+3.85))
    def make(s):
        s.B=bg('#4a1f2c','#d9764a',key='e5a',y0=0,y1=790); s.h=hills('#3a1c26','#a85a34',34,5,n=2); s.h2=hills('#6a3038','#b86a4a',90,8); s.R=Rider(); s.near=P('sanal',q=3.5); s.R.F.gear=load(); s.hurt=load(TORN); s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.herd=gallop('black',None,k=.9,tag='h'); s.foe=Foes(); s.gr=cine.near('grass','#1a0c14'); s.sh=(shaft(0),shaft(1)); s.big=mk('e5big',110,560,55,60,lambda c:(c.cord([(0,30),(0,480)],11,BRWN,tw=False),c.fill(limb([(0,36),(-11,54),(-6,78)],[5,8,2]),'#7a2a20',h=4,r=6),c.fill(cr([(0,-44),(-17,2),(-5,30),(5,30),(17,2)]),GREY,INK,3.4,h=9,r=11,tex='silk',gloss=1.)),1.6)
        def mounted(c):                  # one of his horsemen, standing: they have ridden up behind the men on foot
            c.push(-4,-58,.03,.92); arm(c,'foe',20,-98,1.2,1.75); c.pop(); horse(c,'black',0.,(.06,.10,-.06,-.12),.22,0.,sadc=DRED); c.push(-4,-58,0,.92); c.fill(limb([(-6,0),(34,34),(26,84)],[24,20,14]),H_['foe']['coat'],GOLD,4,h=9,r=15); c.fill(cr([(12,76),(40,76),(38,104),(66,110),(70,98),(66,122),(14,120)]),DRED,GOLD,3,h=6,r=8); c.pop()
            c.push(-4,-58,.03,.92); torso(c,'foe',1,'ride'); c.push(5,-122); head(c,'foe',1,0.); c.pop(); arm(c,'foe',-24,-98,.9,1.7,hold=spear(230,110)); c.pop()
        s.std=mk('e5std',760,760,400,470,mounted,.7)
        s.sun=sunp(RED,GOLD,120); s.K=P('foekhan',q=3.);s.Kr=Rider('foekhan','shara',DRED); s.kg=gallop('shara',None,dead=True,sadc=DRED,tag='kh2',k=1.3,w=1100,h=1100,oy=680,ox=580); s.nt=gallop('roan',None,dead=True,sadc=NAVY,tag='e5nt',tail=False); s.cav=gallop('black','foe',hold=spear(230,110),aim=(.9,1.7,.8,1.6),k=.6,tag='cav')
        def hair(kind,i):                # the long tail, from its root to the left: it streams, or is pulled tight
            A=(18,3)[kind]; w=lambda j,q:A*q*sin(i*pi/4+j-1.1*q*2.6); E=((-26,18),(4,0),(24,30),(-8,44),(12,12)) if kind==0 else ((-20,-10),(26,-26),(6,-38),(-6,-4),(16,-16)); LK=COAT['roan'][2]
            return lambda c:(c.fill([limb([(10,(j-2)*2),(-60,(j-2)*(7,8)[kind]+w(j,.3)),(-150,(j-2)*(10,8)[kind]+w(j,.6)),(-240,(j-2)*(9,4)[kind]+w(j,.9)),(-300-(0,40)[kind]+ex*(1,-1)[kind]*.6,ey+w(j,1.2))],[9,12,12,(9,7)[kind],2]) for j,(ey,ex) in enumerate(E)],LK,COAT['roan'][3],4.,h=7,r=9),[c.cord(cr([(-14,q*.4),(-90,q*(1.0,1.1)[kind]+w(1,.4)),(-180,q*(1.1,.9)[kind]+w(1,.7)),(-258,q*(.9,.3)[kind]+w(1,1.))],False),2.,mixc(LK,'#f7ead0',.28),tw=False) for q in(-14,-5,5,14)])
        s.tl=[[mk(f'e5tm{q}{i}',430,190,390,95,hair(q,i),1.6) for i in range(8 if q==0 else 1)]*(1 if q==0 else 8) for q in(0,1)]
        r=rn(31); s.J=[]                # where they stick: on him (0) or on his horse (1), the way the shaft points out, when they come, when they fall
        for i in range(15): s.J.append((0,-30+r.uniform(-8,10),-104+r.uniform(0,86),-1.35+r.uniform(-.42,.36),.75+i*.13+r.uniform(-.03,.03)))
        for i in range(15): u=i/14; s.J.append((1,lerp(128,20,(i*5%15)/14.)+r.uniform(-6,6),lerp(-12,34,r.uniform())+ (4 if i%2 else -4),1.55+r.uniform(-.40,.55)+(.5 if (i*5%15)>8 else 0),3.55+i*.12+r.uniform(-.03,.03)))
        order=[i for i in np.argsort(r.uniform(0,1,30)) if i!=15]; s.off=[0.]*30
        for j,i in enumerate(order): s.off[i]=C1+2.35+j*.078+r.uniform(-.03,.03)
        s.off[15]=L5; s.J[15]=(1,112,14,1.42,3.55)          # the last one
        # his men, seven on each side: place, size, which way they look; and when each of them throws (the spears that strike, and those that fly over)
        s.ML=[(-36+i*72,800+(i%2)*14,.90,1) for i in range(7)]+[(1436+i*80,772+(i%2)*14,.84,-1) for i in range(7)]; s.rel=[[] for _ in s.ML]; s.by=[0]*30; s.miss=[]
        for i in range(37): m=(i*3)%7; t_=s.J[i][4]-FLY if i<15 else .25+.13*i; s.rel[m].append(t_); s.by.__setitem__(i,m) if i<15 else s.miss.append((m,t_,r.uniform(-120,420),r.uniform(330,480)))
        for i in range(37): m=7+(i*3)%7; t_=.3+.12*i if i<22 else s.J[i-7][4]-FLY; s.rel[m].append(t_); s.by.__setitem__(i-7,m) if i>=22 else s.miss.append((m,t_,r.uniform(-120,420),r.uniform(330,480)))
        s.many=[(r.uniform(-260,330),r.uniform(480,980),r.uniform(.2,5.),r.uniform(300,520),1) for _ in range(34)]+[(r.uniform(1540,2140),r.uniform(900,1420),r.uniform(.2,5.),r.uniform(300,520),-1) for _ in range(34)]      # and those of the rows behind them
        s.fl_=[(r.uniform(-.6,.6),r.uniform(-90,90),r.uniform(3,7)*(1 if r.uniform()<.5 else -1),r.uniform(1.25,1.75)*(1 if r.uniform()<.5 else -1),r.uniform(-4,16)) for _ in range(30)]
    def pose(s,t):                      # the horse: how high its forehand, how it shakes, how it is struck
        jolt=sum(exp(-(t-j[4])*9)*.8 for j in s.J if t>j[4]) if t<C1+.5 else 0.
        up=key(t,(C1+.25,0),(C1+1.2,1.),(C1+3.8,1.06),(C1+4.65,0.)); sh_=ss(C1+2.1,C1+2.4,t)*(1-ss(C1+4.,C1+4.4,t))+.8*ss(L5-.5,L5-.35,t)*(1-ss(L5+.1,L5+.35,t)); q=float(sh_)*sin(t*33)
        return up,q,jolt
    def bend(s,t): return .02+.24*float(ss(.75,2.7,t))*(1-float(ss(6.75,CRY+.1,t)))       # they press him down over its neck, until he straightens up and shouts
    def sky(s,f,t): f.b(s.B,0,0); f.b(s.sun,1500,606,1.15,t*.05,d=.35,mul=(1.,.92,.86))      # the same low sun in every shot
    def stands(s,f,a=0.,b=0.):          # the horsemen behind the men on foot; a, b: how far they still are to the left and to the right
        for i in range(5): f.b(s.std,-70+i*94-a,626,.62,d=.92,sh=.3,mul=(.66,.54,.60))
        for i in range(5): f.b(s.std,1470+i*100+b,622,.60,sx=-1,d=.92,sh=.3,mul=(.66,.54,.60))
    def flight(s,a,b,c,u):              # a spear in the air from a to b, bent towards c: its point, and the way its shaft lies
        P_=lambda v:((1-v)**2*a[0]+2*v*(1-v)*c[0]+v*v*b[0],(1-v)**2*a[1]+2*v*(1-v)*c[1]+v*v*b[1]); T=(2*(1-u)*(c[0]-a[0])+2*u*(b[0]-c[0]),2*(1-u)*(c[1]-a[1])+2*u*(b[1]-c[1])); return (*P_(u),atan2(-T[0],T[1]))
    def hand(s,m): x,y,q,F=s.ML[m]; return x+F*92*q,y-306*q      # where his spear leaves his hand
    def man(s,f,m,t):                    # one of the ring: he aims, throws, takes another; and when the horse rears he shrinks back
        x,y,q,F=s.ML[m]; st=float(ss(C1+.1,C1+.7,t)); bk=60*float(ss(C1+.3,C1+1.5,t))+70*(1-float(ss(-.2,.45,t))); rn_=1-float(ss(.15,.35,t)); a_=t*10+m*1.3; h=(56,-22); an=1.40; ln=.10; has=True
        n=min(s.rel[m],key=lambda r_:abs(t-r_-.05)) if t>0 else 9.; u=t-n
        if -.42<u<=0: w=float(ss(-.42,-.14,u)); g=float(ss(-.13,0,u)); h=(lerp(lerp(56,-6,w),92,g),lerp(lerp(-22,-74,w),-58,g)); an=lerp(1.40,1.30,w); ln=lerp(lerp(.10,-.10,w),.26,g)
        elif 0<u<.55: w=float(ss(.06,.28,u)); g=float(ss(.28,.55,u)); has=u>.28; h=(lerp(lerp(96,20,w),56,g),lerp(lerp(-40,34,w),-22,g)); an=lerp(.5,1.40,g); ln=lerp(.26,.10,w)
        s.foe.v(m).draw(f,x-F*bk,y,q,t+m,F,h=146+5*rn_*abs(sin(a_)),feet=((-26-22*rn_*sin(a_),-13*rn_*max(0,cos(a_))),(24+22*rn_*sin(a_),-13*rn_*max(0,-cos(a_)))),lean=lerp(ln,-.16,st),hands=((-30,30),(lerp(h[0],56,st),lerp(h[1],10,st))),hold=(None,(SPEAR,lerp(an,.05,st))) if has else (None,None),feel='shock' if st>.4 else 'shout' if 0<=u<.3 or -.1<u<0 else 'grit',mul=(.80,.74,.78))
    def out(s,f,t):                     # and he rides right through them
        u=t-C2; f.cam=cams(u,(0,900,440,1.10),(2.6,1060,440,1.0)); s.sky(f,t); strip(f,s.h2,0,742,.6)
        s.stands(f,60.,60.); s.looks(f,t)
        for i in range(12): x=(-36+i*72) if i<6 else 1100+(i-6)*130; F=1 if i<6 else -1; s.foe.v(i).draw(f,x-F*60+F*(20*u if i<6 else -40*u),(800 if i<6 else 768)+(i%2)*14,.90 if i<6 else .84,t+i,F,h=146,lean=-.12,hands=((-30,30),(56,10)),hold=(None,(SPEAR,.05)),feel='shock',mul=(.80,.74,.78))
        strip(f,s.h,0,G+4); x=560+470*u+60*u*u; y=632; k=1.28
        for x0,y0,rr in((690,812,1.44),(905,806,-1.50),(1010,828,1.62),(780,836,-1.38),(1190,820,1.50)): f.b(s.sh[1],x0,y0,1.1,rr,sh=.35,mul=(.92,.84,.86))      # the spears that lie where he has just stood
        for i,x0 in enumerate((1180,1360,1560,1760)): th=(x0-330-560)/545.+.02*i; E4.bad(s,f,u,x0,806+8*(i%2),1.0,-1,th,(560+60*i,640-50*i),2.2,seed=i+1)
        dust(f,x-60,800,t,1.2,'#c79a78'); X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; loaded(f,X,Y,r,k,TORN); sw=.5-.5*cos(u*5.2)
        s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.22+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),hands=((lerp(-30,72,sw),lerp(-88,0,sw)),(66,34)),hold=((YSWORD,lerp(-.6,1.6,sw)),None),back=(s.R.back[0],),wear=s.R.wear+BACK,feel='grit',nod=-.04,blink=False); s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def after(s,f,t):                    # those who stay behind look after him, among their own spears; he rides into the sun
        u=t-C3; sy=SAY-C3; f.cam=cams(u,(0,1010,425,1.03),(6.2,960,428,1.10)); s.sky(f,t); strip(f,s.h2,0,742,.6); e=u/6.2; dk=(lerp(.8,.42,e),lerp(.7,.30,e),lerp(.75,.36,e))
        for i in range(8): X=1560+i*44+46*u; f.b(s.herd[int(t*62+i*7)%30],X,682+5*(i%3),.17,d=.8,sh=.2,mul=dk)
        k=lerp(.50,.31,e); x=lerp(1340,1530,e**.85); y=lerp(686,622,e); dust(f,x-100*k,lerp(764,680,e),t,1.5*k,'#a8563c')      # already far off: near the man's hand he looked like a toy
        D=s.dark(f,dk); X,Y,r,a=gal(D,s.go,x,y,t,k); loaded(D,X,Y,r,k); s.R.S.draw(f,X,Y,.92*k*.9,t,1,h=0,ride=True,lean=.20+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),back=(s.R.back[0],),wear=s.R.wear,hands=((44,38),(66,34)),mul=dk,sh=.2)
        strip(f,s.h,0,G+4)
        for i,(x0,y0,rr,q) in enumerate(((715,800,-.34,.9),(1190,812,.30,1.),(1262,790,-.62,.7),(1690,806,-.30,.9),(1765,824,.34,1.),(1868,800,-.14,.85),(500,832,.5,1.))):f.b(s.sh[1],x0,y0,q,rr,sh=.3,mul=(.80,.70,.74))      # their spears, where they fell
        for x0,y0,rr in((1190,838,1.42),(1480,842,-1.36),(1720,840,1.50)): f.b(s.sh[0],x0,y0,.95,rr,sh=.4,mul=(.80,.70,.74))
        hears=float(ss(sy+1.4,sy+2.0,u)); s.khan_(f,*stand(s.Kr.F,f,236,G+8,1.45,t,eye='open',neck=.10+.10*hears)[0].at(-6,-58),1.45,t,feel='shock' if u<sy+1.4 else 'grit',lean=.06+.05*hears,nod=.16*hears,feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),hands=((-34,58),(84,8)))
        for i,x0 in((0,600),(2,800),(1,1015)):      # the last one speaks, and points after him
            me=i==1; say=float(ss(sy-.25,sy+.15,u)); low=float(ss(.4+.3*i,1.5+.3*i,u)); nd=.07*max(0,sin((u-sy)*5.2))*(sy<u<sy+3.1) if me else .10*float(ss(sy+1.5,sy+1.9,u))*max(0,sin((u-sy)*3.2+i))
            s.foe.L[i].draw(f,x0,814+(6 if me else 0),1.16,t+i*1.7,1,h=150,lean=.05-.05*low,hands=(((-46,6),(lerp(56,118,say),lerp(26,-16,say))) if me else ((-34,30),(58,lerp(-34,8,low)))),grip=(1,0) if me else (1,1),hold=((SPEAR,-.10),None) if me else (None,(SPEAR,lerp(.30,.06,low))),feel='warm' if me and u>sy-.2 else 'shock' if u<.9+.4*i else 'calm',look=-1 if not me and sy+1.6<u<sy+2.7 and i==2 else 1,nod=nd,mul=(.92,.84,.86))
        return DUSK
    def looks(s,f,t):                    # their khan, behind his men on the left
        sc=float(ss(C1+.5,C1+.9,t)); rg=float(ss(C2-1.6,C2-1.,t)); b=.5+.5*sin(t*7.)      # he drives them on with his arm; the horse rears, and he pulls back his reins; then he rages, and shakes his fist
        s.khan_(f,*stand(s.Kr.F,f,140-34*sc,G-30,1.25,t,eye='open',neck=.16-.14*sc)[0].at(-6,-58),1.25,t,feel='shout' if (sc<.5 and int(t*1.1)%2==0) or rg>.5 else 'grit' if sc<.5 else 'shock',lean=.12-.26*sc*(1-rg)+.10*rg,nod=.03*sin(t*7.),feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),grip=(1,1),
            hands=((lerp(44,26,sc),lerp(38,30,sc)),(lerp(lerp(104,48,sc),62,rg),lerp(lerp(-34+12*b,24,sc),-92+34*b,rg))))
    def dark(s,f,m):                     # everything drawn through it is darker
        class D: b=staticmethod(lambda *a,**k: f.b(*a,**{**k,'mul':m}))
        return D
    def hair_(s,f,p,q,k,t,kind=0):      # the tail between two places: it streams (0), or is pulled tight (1)
        f.b(s.tl[kind][int(t*14)%8],*p,k,atan2(p[1]-q[1],p[0]-q[0]),sx=hypot(q[0]-p[0],q[1]-p[1])/(300*k),sh=.35)
    def khan_(s,f,X,Y,q,t,a=0.,**kw):     # their khan in the saddle
        s.K.draw(f,X,Y,q,t,1,h=0,ride=True,**{**dict(lean=.24+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t,ORNG,1.),),feel='grit',hands=((44,38),(66,30)),blink=False),**kw})
    def hunt(s,f,t):                      # he comes after him himself, on his spotted horse as big as a hill, and behind him his whole army
        f.cam=cams(t,(0,1080,440,1.10),(1.5,960,440,1.0),(H1,1000,440,1.08)); s.sky(f,t); strip(f,s.h2,t*220,742,.6); r=rn(8); in_=1-float(ss(.0,2.3,t))
        for i in range(26): p=r.uniform(0,30); X=-520+i*62+r.uniform(-14,14)-900*in_+18*sin(t*1.3+p); f.b(s.cav[int(t*62+p)%30],X,634+6*(i%3),.36,d=.8,sh=.3,mul=(.98,.74,.74))      # far off, a whole line of them
        dust(f,820-900*in_,676,t,1.3,'#a8563c',seed=.7); L=sorted([(r.uniform(0,1),i,r.uniform(0,30)) for i in range(17)],key=lambda q:q[0])
        for i in range(9): X=1500+i*84+(i%3)*20+60*t; f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))
        for d,i,p in L:
            X=-640+i*84-1000*in_+24*sin(t*1.7+p); f.b(s.cav[int(t*62+p)%30],X,lerp(664,704,d),lerp(.54,.68,d),d=.9,sh=.3,mul=(.80,.68,.74))
            if i%3==0: dust(f,X-40,lerp(730,770,d),t+p,.8,'#8a4a34')
        strip(f,s.h,t*760,G+4); x=1330-90*float(ss(1.,H1,t)); k=1.12; y=618; dust(f,x-60,794,t,1.,'#c07a50'); X,Y,_,a=gal(f,s.go,x,y,t,k); loaded(f,X,Y,_,k); q=.92*k*.9; bk=t>1.55
        s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.20+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t),)+tuple(s.R.back),wear=s.R.wear,hands=((44,38),(66,34)),look=-1 if bk else 1,feel='grit' if bk else 'calm',nod=-.03)
        x=lerp(-460,590,float(ss(.55,H1+.2,t)))+16*sin(t*2.1); k=1.72; y=566; dust(f,x-120,820,t,1.7,'#8a4a34',seed=.3); X,Y,_,a=gal(f,s.kg,x,y,t,k,11); rc=float(ss(2.5,3.4,t)); s.khan_(f,X,Y,.92*k*.9,t,a,hands=((44,38),(lerp(66,94,rc),lerp(30,2,rc))),grip=(1,1 if rc<.3 else 0))
        s.edge(f,s.gr,(1920-(t*2500)%2900,960,1.,1)); return DUSK
    def hand_(s,f,t):                     # along his horse's neck he reaches for the tail, and has it
        u=t-H1; g=GR-H1; had=u>g+.05; pl=float(ss(g+.05,g+.42,u)); f.cam=cams(u,(0,905,410,1.55),(g,950,440,1.80),(H2-H1,910,430,1.86)); f.cam=(f.cam[0]+shake(u,g+.05,12,.5),f.cam[1]+shake(u,g+.07,7,.5),f.cam[2]); s.sky(f,t); strip(f,s.h2,t*220,742,.6)
        for i in range(12): f.b(s.cav[int(t*62+i*5)%30],-60+i*92+20*sin(t*1.7+i),640+16*(i%2),.50,d=.8,sh=.3,mul=(.86,.70,.74))
        strip(f,s.h,t*760,G+4); kk=1.72; xk=lerp(490,625,float(ss(0,g,u)))-46*pl; X,Y,_,a=gal(f,s.kg,xk,574,t,kk,11); Q_=.92*kk*.9
        k=1.5; x=1350+20*sin(u*2.)-84*float(ss(g+.1,g+.55,u)); y=600; bob=9*sin((t*62)/30*2*pi+2.1)*k*.9; root=(x-112*k*.9,y-34*k*.9+bob*.5)
        wave=20*sin(t*7.); near_=float(ss(.05,g,u)); ln=.24+.04*sin(a+3.3)+.30*near_-.36*pl; sh_=T_(X,Y,ln,Q_).at(s.K.w,-98)      # his far shoulder: the hand goes no farther than the arm
        e0=(root[0]-372,root[1]-18+wave*(1-near_)); hx,hy=(lerp(lerp(X+150*Q_,e0[0]+34,near_),root[0]-372,pl),lerp(lerp(Y-96*Q_,e0[1],near_),root[1]-120,pl)); z=min(1.,111*Q_/hypot(hx-sh_[0],hy-sh_[1])); hx,hy=sh_[0]+(hx-sh_[0])*z,sh_[1]+(hy-sh_[1])*z
        end=(hx-8,hy) if had else e0
        s.hair_(f,root,end,1.35,t,1 if had else 0); s.khan_(f,X,Y,Q_,t,a,lean=ln,hands=((44,38),('w',hx,hy)),grip=(1,1 if had else 0))
        X,Y,rr,a=gal(f,s.nt,x,y,t,k); loaded(f,X,Y,rr,k); q=.92*k*.9; s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.20+.05*sin(a+3.3)-.42*float(ss(g+.08,g+.34,u)),feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t,wind=.6),)+tuple(s.R.back),wear=s.R.wear,hands=((44,38),(66,34)),look=-1,feel='shock' if had else 'grit'); return DUSK
    def pull(s,f,t):                      # the horse is dragged back on its haunches; "Seize him!" - he lets go, and his men come running from both sides
        u=t-H2; lg=LG-H2; bk_=BACK_-H2; hold=1-float(ss(lg,lg+.12,u)); aft=max(0.,u-lg); f.cam=cams(u,(0,780,410,1.10),(SH-H2,806,413,1.05),(SH-H2,345,240,1.92),(bk_,335,234,2.10),(bk_,770,416,1.10),(lg,776,416,1.10),(H3-H2,900,425,1.0)); f.cam=(f.cam[0]+shake(u,lg+.30,7,.4),)+tuple(f.cam[1:])
        s.sky(f,t); strip(f,s.h2,0,742,.6); k=1.3; hk=k*HS; ar=1-float(ss(.2,2.6,u)); rd=1-float(ss(lg-.5,H3-H2+.1,u))
        if ar<=.01: s.stands(f,0.,1000*rd)      # his horsemen ride up behind him, and round to the other side
        else: [f.b(s.cav[int(t*62+i*5)%30],-70+i*94-800*ar,626,.62,d=.92,sh=.3,mul=(.66,.54,.60)) for i in range(5)]
        for i in range(9): X=1240+i*74+(i%3)*22+300*u; X<2400 and f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))
        def men(side):                   # one side of the ring; on the left they run past their khan's horse, nearer to us
          for j in range(7):
            m=j+7*side; x,y,q,F=s.ML[m]; st=SH+.35-H2+.06*(6-j if F>0 else j); b=float(ss(st,st+1.75,u)); a_=t*10+m*1.3; s.foe.v(m).draw(f,x-F*(1050*(1-b)+70),y,q,t+m,F,h=146+5*abs(sin(a_)),feet=((-26-22*sin(a_),-13*max(0,cos(a_))),(24+22*sin(a_),-13*max(0,-cos(a_)))),lean=.12,hands=((-30,30),(56,-22)),hold=(None,(SPEAR,lerp(.35,1.40,float(ss(.75,1.,b))))),feel='grit',mul=(.80,.74,.78))
        men(1); strip(f,s.h,0,G+4); up=.44*hold*(.86+.14*sin(u*6.3))+.10*sin(pi*min(1.,aft/.5)); tug=(-30+12*sin(u*8.2))*hold+34*float(ss(lg+.05,lg+.45,u)); a=-.74*up; px=930-74*hk; hx=px+16*hk*up+tug*.7; hipy=G-(164-30*up)*hk; O=T_(hx+74*cos(a)*hk,hipy+74*sin(a)*hk,a,hk); paw=sin(t*8.5); w_=min(1,up*2.2)
        def fh(X0,px_,py_): q=O.at(px_,py_); return (lerp(X0,q[0],w_),lerp(G,q[1],w_))
        fr=[fh(930+90*hk,150+12*paw,58-22*paw),(930-86*hk,G),fh(930+112*hk,168-10*paw,30+22*paw),(930-54*hk,G)]
        xk=252; kk=1.52; bk=G+16; OK,HK=stand(s.Kr.F,f,xk,bk,kk,t,neck=.10-.10*hold+.05*sin(u*7)*hold,eye='open',tail=.2*sin(t*3)); hips=OK.at(-6,-58); hip=O.at(-122,-34); pt=float(ss(lg+.06,lg+.30,u))
        hw=(xk+203+6*sin(u*8.2),bk-420+5*sin(u*8.2)); hw=(lerp(hw[0],hips[0]+205,pt),lerp(hw[1],hips[1]-212,pt)); f_='shout' if SH-H2-.05<u<SH-H2+1.0 or u>lg else 'grit'
        if hold>.02: s.hair_(f,hip,hw,1.2,t,1)
        elif aft<.72:                    # it springs out of his hand, and swings down
            w0=(xk+203,bk-420); an0=atan2(w0[1]-hip[1],w0[0]-hip[0]); L0=hypot(w0[0]-hip[0],w0[1]-hip[1]); e_=float(ss(.06,.72,aft)); th_=lerp(an0,1.80-(2*pi if an0<0 else 0),e_); L_=lerp(L0*.94,236,float(ss(.06,.45,aft))); s.hair_(f,hip,(hip[0]+cos(th_)*L_,hip[1]+sin(th_)*L_),1.2,t,0)
        s.khan_(f,*hips,kk,t,lean=.16-.20*hold+.03*sin(u*8.2)*hold+.12*pt,feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),hands=(('w',lerp(OK.x+46*kk,hw[0]-38,hold*.9),lerp(hips[1]-46*kk,hw[1]+10,hold*.9)),('w',*hw)),grip=(1,1 if hold>.4 else 0),feel=f_,nod=-.04); men(0)
        look=-1 if u<lg+.55 else 1; O2,Hd=s.R.F.horse(f,O.x,O.y,hk,a,fr,.14+.42*up,'open',lerp(.32,.75,up),None if hold>.02 or aft<.72 else .05*sin(t*2)+.10*sin((aft-.72)*8)*exp(-(aft-.72)*3)); X,Y=O2.at(-6,-58); ln=.02+a*.42-.16*hold
        s.R.S.draw(f,X,Y,k,t,1,h=0,ride=True,lean=ln,feet=((46,112),(0,0)),frot=(-.1,0),hands=(('w',*Hd.at(30,-20)),('w',*Hd.at(48,-34))),grip=(1,1),back=(cloak(t,wind=.35),(lambda F:AXE(-F),-12,-66,.16),s.R.back[1]),wear=s.R.wear,feel='strain' if u<.9 else 'grit',look=look,blink=False)      # the axe a little steeper, so that it doesn't hide the other horse's face
        burst(f,930-70*hk,G-2,(u-.02)/.9,1.,9,'#c79a78'); dust(f,930-60*hk,G-6,t,.8*hold+.01,'#c79a78'); burst(f,930+90*hk,G-2,(aft-.32)/.7,.7,7,'#c79a78'); SH<=t<BACK_ or s.edge(f,s.gr,(40,970,.9,1),(1880,950,.9,-1)); return DUSK
    def pic(s,f,t): return s.hunt(f,t) if t<H1 else s.hand_(f,t) if t<H2 else s.pull(f,t) if t<H3 else s.ring(f,t-A0)
    def ring(s,f,t):                      # before 0: Sanal's face, and the points of their spears around it
        if t>=C2: return s.out(f,t) if t<C3 else s.after(f,t)
        if t>C1+1.: s.R.F.gear=s.hurt
        k=1.3; hk=k*HS; X0=930; up,q,jolt=s.pose(t); c=cams(t,(0,960,440,1.10),(3.2,930,440,1.16),(N1,955,445,1.20),(N1,1050,318,2.05),(6.8,1054,316,2.12),(CRY+.15,1004,296,1.96),(C1,996,290,2.06)) if 0<=t<C1 else cams(t,(H3-A0,1040,330,1.95),(0,1046,322,2.06)) if t<0 else cams(t,(C1,960,425,1.0),(C1+1.6,960,410,1.),(N5,960,425,1.02),(N5,1040,378,1.68),(L5-.03,1042,384,1.76),(L5+.47,1005,430,1.30),(C2,1000,430,1.26)); land=shake(t,C1+4.6,10,.5)+(shake(t,CRY,5,.6) if t<C1 else 0); f.cam=(c[0],c[1]+land,c[2])
        s.sky(f,t); strip(f,s.h2,0,742,.6)
        for i in range(9): X=1420+i*74+(i%3)*22+430*t; X<2300 and f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))      # the herd runs on, home
        s.stands(f,60*float(ss(C1+.3,C1+1.5,t)),60*float(ss(C1+.3,C1+1.5,t)))
        for x0,x1,t0,hi,F in s.many:     # five thousand: those of the rows behind fly over the men's heads, and past him
            w=(t-t0)/.85
            if 0<w<1: X,Y,A=s.flight((x0,600),(x1,790),((x0+x1)/2,600-hi*1.5),w); f.b(s.sh[1],X,Y,.62,A,d=.95,sh=.15,mul=(.70,.58,.62))
        if t>=0: s.looks(f,t)
        for m in range(14): s.man(f,m,t)      # the khan's men, a ring around him
        for m,t0,dx,hi in s.miss:
            w=(t-t0)/.70
            if 0<w<1: F=s.ML[m][3]; h_=s.hand(m); e_=(X0+F*dx,812); X,Y,A=s.flight(h_,e_,((h_[0]+e_[0])/2,h_[1]-hi),w); f.b(s.sh[1],X,Y,k*.86,A,sh=.25,mul=(.90,.82,.84))
        strip(f,s.h,0,G+4)
        # the horse: it stands, rears over its hind hooves, and comes down
        a=-.74*up; tr=0.; px=X0-74*hk; hipy=G-164*hk+jolt*2.; hx,hy=px+16*hk*up,G-(164-34*up)*hk; rot=a+QR*q; x=hx+(74*cos(rot)-0)*hk; y=hy+(74*sin(rot))*hk
        O=T_(x+QX*q-jolt*2.+tr*4,y,rot,hk); paw=sin(t*8.5)*up
        fr=[(lerp(X0+90*hk,O.at(150+12*paw,58-22*paw)[0],up),lerp(G,O.at(150+12*paw,58-22*paw)[1],up)),(X0-86*hk,G),(lerp(X0+112*hk,O.at(168-10*paw,30+22*paw)[0],up),lerp(G,O.at(168-10*paw,30+22*paw)[1],up)),(X0-54*hk,G)]
        Hd0=None; S_=s.R; lean=s.bend(t)+rot*.42+.10*up+.07*jolt*(1 if t<3.4 else -.5)-.04*q
        O2,Hd=S_.F.horse(f,O.x,O.y,hk,rot,fr,.14+.34*up+.20*q+.04*sin(t*2)+.03*jolt-.12*float(ss(CRY+.1,CRY+.7,t))*(1-up),'shut' if (3.55<t<3.95 or 4.35<t<4.62 or N1+.35<t<CRY+.25) else 'half' if .8<t<N1+.35 or t>C2-.1 else 'open',lerp(.32,.75,up),.10*sin(t*2)+.5*q*up)
        def stick(j,B):
            i=j; w,bx,by,an,ti=s.J[i]; rel_=B[w]; X,Y=rel_.at(bx,by); return X,Y,rel_.r+an
        X,Y=O2.at(-6,-58); Bm=T_(X,Y,lean,k); B={0:Bm,1:O2}
        def spears(w):
            for i,(w_,bx,by,an,ti) in enumerate(s.J):
                if w_!=w: continue
                X,Y,A=stick(i,B); to=s.off[i]
                if t<ti:                 # it comes from the hand that threw it, and goes in the way it will stick
                    if ti-t<FLY: h_=s.hand(s.by[i]); D=.42*hypot(X-h_[0],Y-h_[1]); x_,y_,A_=s.flight(h_,(X,Y),(X+sin(A)*D,Y-cos(A)*D),1-(ti-t)/FLY); f.b(s.sh[1],x_,y_,k*.92,A_,sh=.3)
                elif t<to: wob=.10*exp(-(t-ti)*7)*sin((t-ti)*60); f.b(s.sh[0],X,Y,k*.92,A+wob+.11*q*sin(i*2.1),sh=.35)
                else: s.fall_(f,i,t,k)
        s.last=(t,B); spears_h=lambda:spears(1)
        if CAPE<=t<CAPE+1.5:             # torn off, it sails away behind him, over the heads of the khan's men
            v=t-CAPE; f.b(cape(NAVY,Q,1,16,1.)[int(v*13)%16],880-560*v-260*v*v,400-190*v+60*v*v,k*(1-.12*v),-.30*sin(v*5)-.35*v,sh=.35)
        who=s.near if t<0 or N1<=t<C1 or t>=N5 else S_.S; w_=lambda a,b,z:('w',lerp(a[0],b[0],z),lerp(a[1],b[1],z))
        fist=float(ss(CRY-.35,CRY+.05,t)*(1-ss(C1+1.3,C1+1.9,t))); hold_=max(float(ss(.7,1.1,t)),0.); tr_=1.6*sin(t*41)*float(ss(N1+.4,N1+.8,t)*(1-ss(CRY-.3,CRY,t)))      # he clenches his teeth until he trembles; then his fist goes up with his voice
        r1,r2=(X+44*k,Y-52*k),(X+50*k,Y-46*k); n1=w_(r1,Hd.at(44,-26),hold_); n2=w_(w_(r2,Hd.at(62,-40),hold_)[1:],Bm.at(100,-186+4*sin(t*23)*fist),fist)      # the fist before him: behind him it lay on the axe, as if he drew it
        who.draw(f,X+tr_,Y,k,t,1,h=0,ride=True,lean=lean,feet=((46,112),(0,0)),frot=(-.1,0),hands=(n1,n2),grip=(1,1),back=((cloak(t,wind=.35 if t<C1 else .8),) if t<CAPE else ())+tuple(S_.back),wear=S_.wear+(BACK if t>C1+1. else ()),
            feel='shut' if N1+.05<t<N1+.45 or L5+.40<t<L5+.60 else 'pain' if .75<t<N1+.45 else 'teeth' if 0<t<CRY else 'shout' if CRY<=t<C1+1.5 else 'pain' if C1+2.2<t<C1+4.1 else 'grit' if t<L5+.45 else 'worn',nod=-.06*up+.10*float(ss(.7,1.5,t))*(1-float(ss(CRY-.4,CRY,t)))-.10*fist+.06*q,side=(-1,1),legs=True,look=-1 if t<-.62 else 1)
        spears(0); spears(1); t<0 and s.points(f,t-H3+A0); burst(f,X0+80*hk,G-2,(t-C1-4.6)/.9,.9,9,'#c79a78'); t>=0 and s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def points(s,f,u):                    # the points of their spears, from the left and from the right
        for i,(y,r_,d,L) in enumerate(((452,.10,0,150),(300,-.05,.10,120),(196,-.16,.22,170),(520,.02,.30,110),(470,-.08,.05,130),(350,.06,.16,100),(240,.15,.27,150),(540,.0,.36,120))):
            F=1 if i<4 else -1; e=float(ss(d,d+.42,u)); X=1040-F*480+F*(L*1.25*e-230*(1-e))+F*7*sin(u*5+i); f.b(s.big,X,y,1.,F*pi/2+r_*F,sh=.5,mul=(.84,.74,.78))
    def at_(s,i,to):                    # where a spear is when it lets go
        k=1.3; hk=k*HS; up,q,_=s.pose(to); rot=-.74*up+QR*q; hx,hy=930-74*hk+16*hk*up,G-(164-34*up)*hk; O=T_(hx+74*cos(rot)*hk+QX*q,hy+74*sin(rot)*hk,rot,hk); w,bx,by,an,_=s.J[i]
        if w: X,Y=O.at(bx,by); return X,Y,rot+an
        X,Y=O.at(-6,-58); ln=s.bend(to)+rot*.42+.10*up-.04*q; X,Y=T_(X,Y,ln,k).at(bx,by); return X,Y,ln+an
    def fall_(s,f,i,t,k):
        to=s.off[i]; u=t-to; X,Y,A=s.at_(i,to); _,vx,om,end,dy=s.fl_[i]; ox,oy=sin(A)*(300 if i!=15 else 60)+vx,-cos(A)*(260 if i!=15 else 40)-(180 if i!=15 else 30); g=1500.; gy=G+dy; T=(-oy+np.sqrt(oy*oy+2*g*max(gy-Y,1)))/g; e=min(u,T); b=u-T; fin=A+(om*T if i!=15 else 0); goal=round((fin-end)/(2*pi))*2*pi+end; an=lerp(A,goal,min(1.,e/T)); hop=22*sin(pi*min(1,b/.22)) if 0<b<.22 else 0; x_=X+ox*e; y_=Y+oy*e+.5*g*e*e-hop-(4 if b>0 else 0); slide=min(max(b,0),.22)*ox*.35
        f.b(s.sh[1],x_+slide,y_,k*.92,an,sh=.35)
if __name__=='__main__': main(Scene)
