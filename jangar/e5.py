# Jangar, e5: the khan catches him, and the spears (Ovla, 1908: their khan, enraged, rushes ahead on his bob-tailed Shara Tsokhor, as big as a hill, seizes
# Burul Galzan by his long tail, a million warriors close the ring, "Seize him!" he shouts, and lets go. Five thousand spears strike Sanal in the back, five
# thousand his horse; it rears, shakes itself, and they fall out like rain).
from stage import *; from e3 import Rider,gal; from e4 import Scene as E4; from e7b import stand
A0=10.5                                 # the khan's chase; then the clock starts at 0 again
H1,GR,H2,SH,LG,H3=3.7,4.55,5.3,7.0,8.35,9.3      # he reaches; he has the tail; the horse is pulled back; he shouts (close); he lets go; Sanal's face
C1,C2,C3,SAY=5.95,12.3,14.9,17.0        # two faces and the horse that rears; he rides through them; those who stay behind; what they say
VO=(('e5a',.4),('e5b',3.95),('e5c',SH),('e5d',8.6),('e5e',A0+.55),('e5f',A0+3.4),('e5g',A0+6.35),('e5h',A0+7.75),('e5i',A0+9.25),('e5j',A0+14.0),('e5k',A0+SAY))
N1,N5=4.75,10.45                        # cuts inside a shot: to the two faces; to the last spear
CAPE=8.15                               # his cape, nailed to him by the spears, is torn off his shoulders
G=796
def shaft(tip):                         # a spear, its point at 0,0 and the shaft going up; without its point when it is stuck
    def go(c):
        c.cord([(0,-26 if tip else -2),(0,-250)],7,BRWN,tw=False); c.fill(limb([(0,-34),(-8,-48),(-5,-60)],[3,5,2]),'#7a2a20',h=4,r=5); [c.cord([(-4,y),(4,y-3)],2.4,GOLD,tw=False) for y in(-120,-180,-238)]
        if tip: c.fill(cr([(0,0),(-12,-34),(-3,-52),(3,-52),(12,-34)]),GREY,INK,3,h=7,r=8,tex='silk',gloss=1.)
        else: c.fill(circ(0,0,9,6),INK,h=2,r=3)
    return mk(f'e5sh2{tip}',60,280,30,264,go)
class Scene(Film_):
    DUR=A0+21.; CUTS=(H1,H2,SH,LG-.15,H3,A0,A0+C1,A0+C2,A0+C3)
    CAPS=(('Хаан цэргээ дагуулан\nараас нь нэхэв.',.4,H1),('Саналын морийг\nсүүлнээс нь шүүрч авав.',3.95,6.8),('«Барьж ав!» гэхэд',SH,8.5),('цэргүүд нь тал талаас нь\nбүслэн авав.',8.6,A0+.3),('Нуруунд нь таван мянган жад,',A0+.55,A0+3.3),('морины нь цээжинд\nтаван мянган жад шигдэв.',A0+3.4,A0+C1),('Хүлэг нь үсэрч,',A0+6.35,A0+9.1),('сүүлчийн жадыг унатал сэгсрэв.',A0+9.25,A0+C2+.3),('Ард нь хоцорсон цэргүүд хэлэв:',A0+14.0,A0+SAY-.1),('«Хүчит хааны жинхэнэ элч\nгэж энэ дээ!»',A0+SAY,A0+20.8))
    def make(s):
        s.B=bg('#4a1f2c','#d9764a',key='e5a',y0=0,y1=790); s.h=hills('#3a1c26','#a85a34',34,5,n=2); s.h2=hills('#6a3038','#b86a4a',90,8); s.R=Rider(); s.near=P('sanal',q=3.5); s.R.F.gear=load(); s.hurt=load(TORN); s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.herd=gallop('black',None,k=.9,tag='h'); s.foe=Foes(); s.gr=cine.near('grass','#1a0c14'); s.sh=(shaft(0),shaft(1)); s.big=mk('e5big',110,560,55,60,lambda c:(c.cord([(0,30),(0,480)],11,BRWN,tw=False),c.fill(limb([(0,36),(-11,54),(-6,78)],[5,8,2]),'#7a2a20',h=4,r=6),c.fill(cr([(0,-44),(-17,2),(-5,30),(5,30),(17,2)]),GREY,INK,3.4,h=9,r=11,tex='silk',gloss=1.)),1.6); s.far=mk('e5far',70,16,35,8,lambda c:(c.cord([(-30,0),(22,0)],3,'#2a1a2a',tw=False),c.fill(cr([(20,-4),(32,0),(20,4)]),'#c9b8c8',INK,1.4,h=2,r=2)))
        s.sun=sunp(RED,GOLD,120); s.K=P('foekhan',q=3.);s.Kr=Rider('foekhan','tsokhor',DRED); s.kg=gallop('tsokhor',None,dead=True,sadc=DRED,tag='kh',k=1.3,w=1100,h=1100,oy=680,ox=580); s.nt=gallop('roan',None,dead=True,sadc=NAVY,tag='e5nt',tail=False); s.cav=gallop('black','foe',hold=spear(230,110),aim=(.9,1.7,.8,1.6),k=.6,tag='cav')
        def hair(kind,i):                # the long tail, from its root to the left: it streams, or is pulled tight
            A=(18,3)[kind]; w=lambda j,q:A*q*sin(i*pi/4+j-1.1*q*2.6); E=((-26,18),(4,0),(24,30),(-8,44),(12,12)) if kind==0 else ((-20,-10),(26,-26),(6,-38),(-6,-4),(16,-16)); LK=COAT['roan'][2]
            return lambda c:(c.fill([limb([(10,(j-2)*2),(-60,(j-2)*(7,8)[kind]+w(j,.3)),(-150,(j-2)*(10,8)[kind]+w(j,.6)),(-240,(j-2)*(9,4)[kind]+w(j,.9)),(-300-(0,40)[kind]+ex*(1,-1)[kind]*.6,ey+w(j,1.2))],[9,12,12,(9,7)[kind],2]) for j,(ey,ex) in enumerate(E)],LK,COAT['roan'][3],4.,h=7,r=9),[c.cord(cr([(-14,q*.4),(-90,q*(1.0,1.1)[kind]+w(1,.4)),(-180,q*(1.1,.9)[kind]+w(1,.7)),(-258,q*(.9,.3)[kind]+w(1,1.))],False),2.,mixc(LK,'#f7ead0',.28),tw=False) for q in(-14,-5,5,14)])
        s.tl=[[mk(f'e5tm{q}{i}',430,190,390,95,hair(q,i),1.6) for i in range(8 if q==0 else 1)]*(1 if q==0 else 8) for q in(0,1)]
        r=rn(31); s.J=[]                # where they stick: on him (0) or on his horse (1), the way the shaft points out, when they come, when they fall
        for i in range(15): s.J.append((0,-30+r.uniform(-8,10),-104+r.uniform(0,86),-1.35+r.uniform(-.42,.36),.75+i*.13+r.uniform(-.03,.03)))
        for i in range(15): u=i/14; s.J.append((1,lerp(128,20,(i*5%15)/14.)+r.uniform(-6,6),lerp(-12,34,r.uniform())+ (4 if i%2 else -4),1.55+r.uniform(-.40,.55)+(.5 if (i*5%15)>8 else 0),3.55+i*.12+r.uniform(-.03,.03)))
        order=[i for i in np.argsort(r.uniform(0,1,30)) if i!=15]; s.off=[0.]*30
        for j,i in enumerate(order): s.off[i]=C1+1.72+j*.088+r.uniform(-.03,.03)
        s.off[15]=11.15; s.J[15]=(1,112,14,1.42,3.55)          # the last one
        s.fl_=[(r.uniform(-.6,.6),r.uniform(-90,90),r.uniform(3,7)*(1 if r.uniform()<.5 else -1),r.uniform(1.25,1.75)*(1 if r.uniform()<.5 else -1),r.uniform(-4,16)) for _ in range(30)]
    def pose(s,t):                      # the horse: how high its forehand, how it shakes, how it is struck
        u=t-C1; jolt=sum(exp(-(t-j[4])*9)*.8 for j in s.J if t>j[4]) if t<C1+.5 else 0.
        up=key(t,(C1+.35,0),(C1+1.35,1.),(C1+3.1,1.06),(C1+3.95,0.)); sh_=ss(C1+1.55,C1+1.8,t)*(1-ss(C1+3.2,C1+3.6,t))+.8*ss(10.65,10.8,t)*(1-ss(11.25,11.5,t)); q=float(sh_)*sin(t*33)
        return up,q,jolt
    def bend(s,t): return .02+.24*float(ss(.75,2.7,t))*(1-float(ss(C1+.4,C1+1.2,t)))       # they press him down over its neck, until it rears
    def out(s,f,t):                     # and he rides right through them
        u=t-C2; f.cam=cams(u,(0,900,440,1.10),(2.6,1060,440,1.0)); f.b(s.B,0,0); strip(f,s.h2,0,742,.6)
        s.looks(f,t)
        for i in range(12): x=(-20+i*66) if i<5 else 1000+(i-5)*130; F=1 if i<5 else -1; s.foe.v(i).draw(f,x+F*(20*u if i<5 else -40*u),(796 if i<5 else 742)+(i%2)*14,.72,t+i,F,h=146,lean=-.12,hands=((-30,30),(56,10)),hold=(None,(SPEAR,.05)),feel='shock',mul=(.80,.74,.78))
        strip(f,s.h,0,G+4); x=560+470*u+60*u*u; y=632; k=1.28
        for i,x0 in enumerate((1180,1360,1560,1760)): th=(x0-330-560)/545.+.02*i; E4.bad(s,f,u,x0,806+8*(i%2),1.22,-1,th,(560+60*i,640-50*i),2.2,seed=i+1)
        dust(f,x-60,800,t,1.2,'#c79a78'); X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; loaded(f,X,Y,r,k,TORN); sw=.5-.5*cos(u*5.2)
        s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.22+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),hands=((lerp(-30,72,sw),lerp(-88,0,sw)),(66,34)),hold=((YSWORD,lerp(-.6,1.6,sw)),None),back=(s.R.back[0],),wear=s.R.wear+BACK,feel='grit',nod=-.04,blink=False); s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def after(s,f,t):                    # those who stay behind look after him, among their own spears; he rides into the sun
        u=t-C3; sy=SAY-C3; f.cam=cams(u,(0,1010,425,1.03),(6.2,960,428,1.10)); f.b(s.B,0,0); f.b(s.sun,1500,606,1.15,t*.05,d=.35,mul=(1.,.92,.86)); strip(f,s.h2,0,742,.6); e=u/6.2; dk=(lerp(.8,.42,e),lerp(.7,.30,e),lerp(.75,.36,e))
        for i in range(8): X=1560+i*44+46*u; f.b(s.herd[int(t*62+i*7)%30],X,682+5*(i%3),.17,d=.8,sh=.2,mul=dk)
        k=lerp(.56,.36,e); x=lerp(1215,1500,e**.85); y=lerp(690,622,e); dust(f,x-100*k,lerp(774,686,e),t,1.5*k,'#a8563c')
        D=s.dark(f,dk); X,Y,r,a=gal(D,s.go,x,y,t,k); loaded(D,X,Y,r,k); s.R.S.draw(f,X,Y,.92*k*.9,t,1,h=0,ride=True,lean=.20+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),back=(s.R.back[0],),wear=s.R.wear,hands=((44,38),(66,34)),mul=dk,sh=.2)
        strip(f,s.h,0,G+4)
        for i,(x0,y0,rr,q) in enumerate(((715,800,-.34,.9),(1190,812,.30,1.),(1262,790,-.62,.7),(1690,806,-.30,.9),(1765,824,.34,1.),(1868,800,-.14,.85),(500,832,.5,1.))):f.b(s.sh[1],x0,y0,q,rr,sh=.3,mul=(.80,.70,.74))      # their spears, where they fell
        for x0,y0,rr in((1190,838,1.42),(1480,842,-1.36),(1720,840,1.50)): f.b(s.sh[0],x0,y0,.95,rr,sh=.4,mul=(.80,.70,.74))
        hears=float(ss(sy+1.4,sy+2.0,u)); s.khan_(f,*stand(s.Kr.F,f,236,G+8,1.45,t,eye='open',neck=.10+.10*hears)[0].at(-6,-58),1.45,t,feel='shock' if u<sy+1.4 else 'grit',lean=.06+.05*hears,nod=.16*hears,feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),hands=((44,38),(60,34)))
        for i,x0 in((0,600),(2,800),(1,1015)):      # the last one speaks, and points after him
            me=i==1; say=float(ss(sy-.25,sy+.15,u)); low=float(ss(.4+.3*i,1.5+.3*i,u)); nd=.07*max(0,sin((u-sy)*5.2))*(sy<u<sy+3.1) if me else .10*float(ss(sy+1.5,sy+1.9,u))*max(0,sin((u-sy)*3.2+i))
            s.foe.L[i].draw(f,x0,814+(6 if me else 0),1.16,t+i*1.7,1,h=150,lean=.05-.05*low,hands=(((-46,6),(lerp(56,118,say),lerp(26,-16,say))) if me else ((-34,30),(58,lerp(-34,8,low)))),grip=(1,0) if me else (1,1),hold=((SPEAR,-.10),None) if me else (None,(SPEAR,lerp(.30,.06,low))),feel='warm' if me and u>sy-.2 else 'shock' if u<.9+.4*i else 'calm',look=-1 if not me and sy+1.6<u<sy+2.7 and i==2 else 1,nod=nd,mul=(.92,.84,.86))
        return DUSK
    def looks(s,f,t):                    # their khan, behind his men on the left
        s.khan_(f,*stand(s.Kr.F,f,140,G-30,1.25,t,eye='open')[0].at(-6,-58),1.25,t,feel='grit' if t<C1+1.1 else 'shock',lean=.06,feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),hands=((44,38),(60,34)))
    def dark(s,f,m):                     # everything drawn through it is darker
        class D: b=staticmethod(lambda *a,**k: f.b(*a,**{**k,'mul':m}))
        return D
    def hair_(s,f,p,q,k,t,kind=0):      # the tail between two places: it streams (0), or is pulled tight (1)
        f.b(s.tl[kind][int(t*14)%8],*p,k,atan2(p[1]-q[1],p[0]-q[0]),sx=hypot(q[0]-p[0],q[1]-p[1])/(300*k),sh=.35)
    def khan_(s,f,X,Y,q,t,a=0.,**kw):     # their khan in the saddle
        s.K.draw(f,X,Y,q,t,1,h=0,ride=True,**{**dict(lean=.24+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t,ORNG,1.),),feel='grit',hands=((44,38),(66,30)),blink=False),**kw})
    def hunt(s,f,t):                      # he comes after him himself, on his spotted horse as big as a hill, and behind him his whole army
        f.cam=cams(t,(0,1080,440,1.10),(1.5,960,440,1.0),(H1,1000,440,1.08)); f.b(s.B,0,0); strip(f,s.h2,t*220,742,.6); r=rn(8); in_=1-float(ss(.0,2.3,t))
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
        u=t-H1; g=GR-H1; had=u>g+.05; pl=float(ss(g+.05,g+.42,u)); f.cam=cams(u,(0,905,410,1.55),(g,950,440,1.80),(H2-H1,910,430,1.86)); f.cam=(f.cam[0]+shake(u,g+.05,12,.5),f.cam[1]+shake(u,g+.07,7,.5),f.cam[2]); f.b(s.B,0,0); strip(f,s.h2,t*220,742,.6)
        for i in range(12): f.b(s.cav[int(t*62+i*5)%30],-60+i*92+20*sin(t*1.7+i),640+16*(i%2),.50,d=.8,sh=.3,mul=(.86,.70,.74))
        strip(f,s.h,t*760,G+4); kk=1.72; xk=lerp(490,625,float(ss(0,g,u)))-46*pl; X,Y,_,a=gal(f,s.kg,xk,574,t,kk,11); Q_=.92*kk*.9
        k=1.5; x=1350+20*sin(u*2.)-84*float(ss(g+.1,g+.55,u)); y=600; bob=9*sin((t*62)/30*2*pi+2.1)*k*.9; root=(x-112*k*.9,y-34*k*.9+bob*.5)
        wave=20*sin(t*7.); near_=float(ss(.05,g,u)); ln=.24+.04*sin(a+3.3)+.30*near_-.36*pl; sh_=T_(X,Y,ln,Q_).at(s.K.w,-98)      # his far shoulder: the hand goes no farther than the arm
        e0=(root[0]-372,root[1]-18+wave*(1-near_)); hx,hy=(lerp(lerp(X+150*Q_,e0[0]+34,near_),root[0]-372,pl),lerp(lerp(Y-96*Q_,e0[1],near_),root[1]-120,pl)); z=min(1.,111*Q_/hypot(hx-sh_[0],hy-sh_[1])); hx,hy=sh_[0]+(hx-sh_[0])*z,sh_[1]+(hy-sh_[1])*z
        end=(hx-8,hy) if had else e0
        s.hair_(f,root,end,1.35,t,1 if had else 0); s.khan_(f,X,Y,Q_,t,a,lean=ln,hands=((44,38),('w',hx,hy)),grip=(1,1 if had else 0))
        X,Y,rr,a=gal(f,s.nt,x,y,t,k); loaded(f,X,Y,rr,k); q=.92*k*.9; s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.20+.05*sin(a+3.3)-.42*float(ss(g+.08,g+.34,u)),feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t,wind=.6),)+tuple(s.R.back),wear=s.R.wear,hands=((44,38),(66,34)),look=-1,feel='shock' if had else 'grit'); return DUSK
    def pull(s,f,t):                      # the horse is dragged back on its haunches; "Seize him!" - he lets go, and his men come running from both sides
        u=t-H2; lg=LG-H2; hold=1-float(ss(lg,lg+.12,u)); aft=max(0.,u-lg); f.cam=cams(u,(0,780,410,1.10),(SH-H2,806,413,1.05),(SH-H2,345,240,1.92),(lg-.15,335,234,2.10),(lg-.15,850,416,1.04),(H3-H2,930,425,1.0)); f.cam=(f.cam[0]+shake(u,lg+.30,7,.4),)+tuple(f.cam[1:])
        f.b(s.B,0,0); strip(f,s.h2,0,742,.6); k=1.3; hk=k*HS
        for i in range(9): X=1240+i*74+(i%3)*22+300*u; X<2400 and f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))
        def men(F,x0,dx,y,q):            # one side of the ring; on the left they run past their khan's horse, nearer to us
          for j in range(12):
            i=j if F>0 else j+12; x=x0-F*j*dx; st=SH+.2-H2+.05*j; b=float(ss(st,st+1.75,u)); a_=t*10+i*1.3; s.foe.v(i).draw(f,x-F*(1150*(1-b)+100*(1-float(ss(lg,H3-H2,u)))),y+(i%2)*14,q,t+i,F,h=146+5*abs(sin(a_)),feet=((-26-22*sin(a_),-13*max(0,cos(a_))),(24+22*sin(a_),-13*max(0,-cos(a_)))),lean=.12,hands=((-30,30),(56,-40)),hold=(None,(SPEAR,.35)) if i%3 else (None,None),feel='grit',mul=(.80,.74,.78))
        men(-1,1390,70,742,.66); strip(f,s.h,0,G+4); up=.44*hold*(.86+.14*sin(u*6.3))+.10*sin(pi*min(1.,aft/.5)); tug=(-30+12*sin(u*8.2))*hold+34*float(ss(lg+.05,lg+.45,u)); a=-.74*up; px=930-74*hk; hx=px+16*hk*up+tug*.7; hipy=G-(164-30*up)*hk; O=T_(hx+74*cos(a)*hk,hipy+74*sin(a)*hk,a,hk); paw=sin(t*8.5); w_=min(1,up*2.2)
        def fh(X0,px_,py_): q=O.at(px_,py_); return (lerp(X0,q[0],w_),lerp(G,q[1],w_))
        fr=[fh(930+90*hk,150+12*paw,58-22*paw),(930-86*hk,G),fh(930+112*hk,168-10*paw,30+22*paw),(930-54*hk,G)]
        xk=252; kk=1.52; bk=G+16; OK,HK=stand(s.Kr.F,f,xk,bk,kk,t,neck=.10-.10*hold+.05*sin(u*7)*hold,eye='open',tail=.2*sin(t*3)); hips=OK.at(-6,-58); hip=O.at(-122,-34); pt=float(ss(lg+.06,lg+.30,u))
        hw=(xk+203+6*sin(u*8.2),bk-420+5*sin(u*8.2)); hw=(lerp(hw[0],hips[0]+205,pt),lerp(hw[1],hips[1]-212,pt)); f_='shout' if SH-H2-.05<u<SH-H2+1.0 or u>lg else 'grit'
        if hold>.02: s.hair_(f,hip,hw,1.2,t,1)
        s.khan_(f,*hips,kk,t,lean=.16-.20*hold+.03*sin(u*8.2)*hold+.12*pt,feet=((46,112),(0,0)),back=(cloak(t,ORNG,.3),),hands=(('w',lerp(OK.x+46*kk,hw[0]-38,hold*.9),lerp(hips[1]-46*kk,hw[1]+10,hold*.9)),('w',*hw)),grip=(1,1 if hold>.4 else 0),feel=f_,nod=-.04); men(1,560,70,806,.76)
        look=-1 if u<lg+.55 else 1; O2,Hd=s.R.F.horse(f,O.x,O.y,hk,a,fr,.14+.42*up,'open',lerp(.32,.75,up),None if hold>.02 else .5*exp(-aft*3)*cos(aft*9)+.05*sin(t*2)); X,Y=O2.at(-6,-58); ln=.02+a*.42-.16*hold
        s.R.S.draw(f,X,Y,k,t,1,h=0,ride=True,lean=ln,feet=((46,112),(0,0)),frot=(-.1,0),hands=(('w',*Hd.at(30,-20)),('w',*Hd.at(48,-34))),grip=(1,1),back=(cloak(t,wind=.35),)+tuple(s.R.back),wear=s.R.wear,feel='strain' if u<.9 else 'grit',look=look,blink=False)
        burst(f,930-70*hk,G-2,(u-.02)/.9,1.,9,'#c79a78'); dust(f,930-60*hk,G-6,t,.8*hold+.01,'#c79a78'); burst(f,930+90*hk,G-2,(aft-.32)/.7,.7,7,'#c79a78'); SH<=t<LG-.15 or s.edge(f,s.gr,(40,970,.9,1),(1880,950,.9,-1)); return DUSK
    def pic(s,f,t): return s.hunt(f,t) if t<H1 else s.hand_(f,t) if t<H2 else s.pull(f,t) if t<H3 else s.ring(f,t-A0)
    def ring(s,f,t):                      # before 0: Sanal's face, and the points of their spears around it
        if t>=C2: return s.out(f,t) if t<C3 else s.after(f,t)
        if t>C1+1.: s.R.F.gear=s.hurt
        k=1.3; hk=k*HS; X0=930; up,q,jolt=s.pose(t); c=cams(t,(0,960,440,1.10),(3.2,930,440,1.22),(N1,965,447,1.28),(N1,1050,318,2.05),(C1,1058,314,2.2)) if 0<=t<C1 else cams(t,(H3-A0,1040,330,1.95),(0,1046,322,2.06)) if t<0 else cams(t,(C1,960,425,1.0),(C1+1.6,960,410,1.),(N5,960,425,1.02),(N5,1040,378,1.68),(11.12,1042,384,1.76),(11.62,1005,430,1.30),(12.25,1000,430,1.26)); land=shake(t,C1+3.9,10,.5); f.cam=(c[0],c[1]+land,c[2])
        f.b(s.B,0,0); strip(f,s.h2,0,742,.6); r=rn(6)
        for i in range(70):              # the sky is full of them
            x0,y0,v=r.uniform(-300,2200),r.uniform(20,430),r.uniform(1500,2100); d=1 if i<35 else -1; a=.5+1.9*r.uniform() if i<35 else 3.3+1.9*r.uniform(); w=t-a
            if 0<w<1.6: X=(-200+v*w) if d>0 else (2120-v*w); Y=y0-160*w+190*w*w; f.b(s.far,X,Y,.7+.5*r.uniform(),atan2((-160+380*w),v*1.)*d,sx=d,d=.7,sh=0)
        for i in range(9): X=1420+i*74+(i%3)*22+430*t; X<2300 and f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))      # the herd runs on, home
        if t>=0: s.looks(f,t)
        for i in range(16):              # the khan's men, a ring around him
            x=(-40+i*62) if i<8 else 1390+(i-8)*70; F=1 if i<8 else -1; back_=60*float(ss(C1+1.,C1+2.2,t))+240*(1-float(ss(-.35,.95,t))); st=float(ss(C1+1.,C1+1.6,t)); rn_=1-float(ss(.75,.98,t)); a_=t*10+i*1.3; s.foe.v(i).draw(f,x-F*back_,(796 if i<8 else 742)+(i%2)*14,.74 if i<8 else .66,t+i,F,h=146+5*rn_*abs(sin(a_)),feet=((-26-22*rn_*sin(a_),-13*rn_*max(0,cos(a_))),(24+22*rn_*sin(a_),-13*rn_*max(0,-cos(a_)))),lean=lerp(.10,-.16,st),hands=((-30,30),(56,lerp(-40,10,st))),hold=(None,(SPEAR,.35-.3*st)) if i%3 else (None,None),feel='grit' if st<.4 else 'shock',mul=(.80,.74,.78))
        strip(f,s.h,0,G+4)
        # the horse: it stands, rears over its hind hooves, and comes down
        a=-.74*up; tr=0.; px=X0-74*hk; hipy=G-164*hk+jolt*2.; hx,hy=px+16*hk*up,G-(164-34*up)*hk; rot=a+.05*q; x=hx+(74*cos(rot)-0)*hk; y=hy+(74*sin(rot))*hk
        O=T_(x+7*q-jolt*2.+tr*4,y,rot,hk); paw=sin(t*8.5)*up
        fr=[(lerp(X0+90*hk,O.at(150+12*paw,58-22*paw)[0],up),lerp(G,O.at(150+12*paw,58-22*paw)[1],up)),(X0-86*hk,G),(lerp(X0+112*hk,O.at(168-10*paw,30+22*paw)[0],up),lerp(G,O.at(168-10*paw,30+22*paw)[1],up)),(X0-54*hk,G)]
        Hd0=None; S_=s.R; lean=s.bend(t)+rot*.42+.10*up+.07*jolt*(1 if t<3.4 else -.5)-.04*q
        O2,Hd=S_.F.horse(f,O.x,O.y,hk,rot,fr,.14+.34*up+.20*q+.04*sin(t*2)+.03*jolt,'shut' if (3.55<t<3.95 or 4.35<t<4.62 or N1+.55<t<C1) else 'half' if 3.95<=t<N1+.55 else 'open' if t<12.3 else 'half',lerp(.32,.75,up),.10*sin(t*2)+.5*q*up)
        def stick(j,B):
            i=j; w,bx,by,an,ti=s.J[i]; rel_=B[w]; X,Y=rel_.at(bx,by); return X,Y,rel_.r+an
        X,Y=O2.at(-6,-58); Bm=T_(X,Y,lean,k); B={0:Bm,1:O2}
        def spears(w):
            for i,(w_,bx,by,an,ti) in enumerate(s.J):
                if w_!=w: continue
                X,Y,A=stick(i,B); to=s.off[i]
                if t<ti:                 # it comes in, along its own line, bending down a little
                    z=ti-t
                    if z<.55: f.b(s.sh[1],X+sin(A)*1500*z,Y-cos(A)*1500*z-420*z*(1-z),k*.92,A,sh=.3)
                elif t<to: wob=.10*exp(-(t-ti)*7)*sin((t-ti)*60); f.b(s.sh[0],X,Y,k*.92,A+wob+.05*q,sh=.35)
                else: s.fall_(f,i,t,k)
        s.last=(t,B); spears_h=lambda:spears(1)
        if t>=CAPE:                      # torn off, it sails away behind him and comes down among the spears
            v=t-CAPE; e=min(1.,v/1.25); cy=lerp(425,G-6,e**1.7)-70*sin(pi*e)*(1-e); f.b(cape(NAVY,Q,1,16,1.)[int(min(v,1.25)*13)%16],880-330*(1-(1-e)**1.7),cy,k*lerp(1.,.92,e),-.25*sin(v*5)*(1-e)+.62*e,sy=lerp(1.,.30,float(ss(.75,1.,e))),sh=.35)
        who=s.near if t<0 or N1<=t<C1 or t>=N5 else S_.S
        who.draw(f,X,Y,k,t,1,h=0,ride=True,lean=lean,feet=((46,112),(0,0)),frot=(-.1,0),hands=(('w',*Hd.at(44,-26)),('w',*Hd.at(62,-40))) if up>.2 or t>3.4 else ((44,46),('w',X+50*k,Y-46*k)),grip=(1,1),back=((cloak(t,wind=.35 if t<C1 else .8),) if t<CAPE else ())+tuple(S_.back),wear=S_.wear+(BACK if t>C1+1. else ()),feel='shut' if N1+.35<t<N1+.62 or 11.55<t<11.75 else 'pain' if (.75<t<C1 or 7.6<t<9.4) else 'grit' if t<11.6 else 'worn',nod=-.06*up+.10*float(ss(.7,1.5,t))*(1-float(ss(C1+.4,C1+1.,t)))+.06*q,side=(-1,1),legs=True,look=-1 if t<-.62 else 1)
        spears(0); spears(1); t<0 and s.points(f,t-H3+A0); burst(f,X0+80*hk,G-2,(t-C1-3.9)/.9,.9,9,'#c79a78'); t>=0 and s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def points(s,f,u):                    # the points of their spears, from the left and from the right
        for i,(y,r_,d,L) in enumerate(((452,.10,0,150),(300,-.05,.10,120),(196,-.16,.22,170),(520,.02,.30,110),(470,-.08,.05,130),(350,.06,.16,100),(240,.15,.27,150),(540,.0,.36,120))):
            F=1 if i<4 else -1; e=float(ss(d,d+.42,u)); X=1040-F*480+F*(L*1.25*e-230*(1-e))+F*7*sin(u*5+i); f.b(s.big,X,y,1.,F*pi/2+r_*F,sh=.5,mul=(.62,.52,.60))
    def at_(s,i,to):                    # where a spear is when it lets go
        k=1.3; hk=k*HS; up,q,_=s.pose(to); rot=-.74*up+.05*q; hx,hy=930-74*hk+16*hk*up,G-(164-34*up)*hk; O=T_(hx+74*cos(rot)*hk+7*q,hy+74*sin(rot)*hk,rot,hk); w,bx,by,an,_=s.J[i]
        if w: X,Y=O.at(bx,by); return X,Y,rot+an
        X,Y=O.at(-6,-58); ln=s.bend(to)+rot*.42+.10*up-.04*q; X,Y=T_(X,Y,ln,k).at(bx,by); return X,Y,ln+an
    def fall_(s,f,i,t,k):
        to=s.off[i]; u=t-to; X,Y,A=s.at_(i,to); _,vx,om,end,dy=s.fl_[i]; ox,oy=sin(A)*(300 if i!=15 else 60)+vx,-cos(A)*(260 if i!=15 else 40)-(180 if i!=15 else 30); g=1500.; gy=G+dy; T=(-oy+np.sqrt(oy*oy+2*g*max(gy-Y,1)))/g; e=min(u,T); b=u-T; fin=A+(om*T if i!=15 else 0); goal=round((fin-end)/(2*pi))*2*pi+end; an=lerp(A,goal,min(1.,e/T)); hop=22*sin(pi*min(1,b/.22)) if 0<b<.22 else 0; x_=X+ox*e; y_=Y+oy*e+.5*g*e*e-hop-(4 if b>0 else 0); slide=min(max(b,0),.22)*ox*.35
        f.b(s.sh[1],x_+slide,y_,k*.92,an,sh=.35)
if __name__=='__main__': main(Scene)
