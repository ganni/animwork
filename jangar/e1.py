# Jangar, e1: Jangar sends Sanal out alone, and he weeps (Ovla, 1908: he takes off his helmet, bows, and names everyone he left;
# Jangar strokes his hair: "You are alone, but I won't leave you in trouble"; and Altan Tseej says why it is Sanal who goes: he can do a hard
# thing in a strange land, as clever as Tseej himself, as brave as Khongor).
from stage import *; from e6 import spearsp
VO=(('e1a',.45),('e1b',4.35),('e1c',8.65),('e1d',12.45),('e1e',13.65),('e1f',16.8),('e1g',20.9),('e1h',25.1),('e1i',27.8),('e1j',30.65),('e1k',34.85),('e1l',36.75)); C1,C0,C2,C3,C4=3.75,8.3,16.1,23.8,30.2
N0,N2,N4=12.2,20.75,36.4              # cuts inside a shot: from Jangar's face to the whole hall; to Sanal's face; from Tseej to Khongor
class Scene(Film_):
    DUR=39.3; CUTS=(C1,C0,C2,C3,C4)
    CAPS=(('Зан тайж Бумбын орныг\nэзлэхээр завдав.',.45,C1),('Жангар Саналыг\nганцааранг нь илгээв.',4.35,C0),('«Хаан эв хүсвэл\nүгийг нь авчир.',8.65,12.3),('Дайн хүсвэл тугийг нь,\nадууг нь авчир» гэв.',12.45,C2),('«Би бүхнээ орхиж таныг дагасан.',16.8,20.7),('Харь газар намайг хэн санах вэ?»\nгэж Санал уйлав.',20.9,24.9),('«Чи зовлонд унавал\nби чамайг орхихгүй» гэж Жангар хэлэв.',25.1,C4),('«Энэ хатуу үйлийг Санал чадна»\nгэж мэргэн Алтан Цээж хэлэв.',30.65,34.65),('«Мэдэхдээ надаас дутахгүй,',34.85,N4),('зоригоороо Хонгороос дутахгүй».',36.75,38.9))
    def make(s):
        s.B=bg('#2a1228','#b8482c',key='e1a',y0=0,y1=780); s.h=hills('#2c1420','#a8502c',40,5,n=2); s.h2=hills('#4a1f2c','#b8603a',90,8); s.sp=spearsp(); s.fl=flags(MOTLEY); s.pal=palace(.62,('#3a2430','#8a4a2a','#5a2a30','#a8683a'),'zan',4,dark=True)
        s.foe=Foes(); s.zan=P('foekhan'); s.H=palacehall(); s.th=throne(1.); s.SC,s.JC,s.TC=P('sanal',q=4.),P('jangar',q=3.),P('tseej',q=4.); s.J,s.S,s.T,s.K,s.V,s.G,s.M=(P(n) for n in('jangar','sanal','tseej','khongor','savar','gumbe','mingyan')); s.dr=cine.near('drape','#3a0f1c'); s.gr=cine.near('grass','#1a0c14'); s.st=seat(DRED); s.herd=gallop('black',None,k=.9,tag='h'); s.fl2=flags(MOTLEY,l=420,w=250,h=150,tag='o')
        s.vis=mk('e1vis',560,560,280,280,lambda c:(c.fill(circ(0,0,236),'#c8582c',GOLD,12,h=14,r=26,tex='silk'),c.fill(cr([(-214,64),(-90,40),(40,60),(214,44),(196,120),(120,196),(0,222),(-120,196),(-196,120)]),'#6a2a24',GOLD,4,h=8,r=18)),1.5); s.halo=mk('e7halo',640,640,320,320,lambda c:[c.cord(circ(0,0,262),5,GOLD,True)]+[c.cord(spiral(280*cos(q),280*sin(q),16,1.3,q),4,GOLD) for q in np.arange(0,6.2,pi/8)],1.2)
    # the foreign khan: his banner, his host, and his arm
    def host(s,f,t):
        f.cam=cams(t,(0,930,470,1.02),(C1,1000,455,1.12)); f.b(s.B,0,0); f.b(s.pal,1500,705,1.,d=.5); strip(f,s.h2,0,760,.6); f.b(s.sp,-40+t*7,722,.9,d=.62,sh=0); f.b(s.sp,860+t*7,730,.9,d=.62,sh=0); strip(f,s.h,0,790)
        up=float(ss(1.5,1.95,t)); f.b(s.fl(t),1330,770,1.25,sh=.4)
        s.zan.draw(f,1530,775,1.35,t,-1,feel='calm',hands=((-30,30),(lerp(60,96,up),lerp(20,-62,up))),grip=(1,0),nod=-.06*up,lean=.05*up)
        for row,(y,k,n) in enumerate(((776,.95,6),(836,1.22,5))):          # they stamp, and the spears go up
            for i in range(n):
                x=(110 if row else 200)+i*(230 if row else 205); ph=t*2.4+i*.13+row*.5; st=abs(sin(pi*ph/2)); r=float(ss(1.75+.05*i+.09*row,2.1+.05*i+.09*row,t)); hy=lerp(2,-52,r)-8*r*abs(sin(t*8+i))
                s.foe.v(i+2*row).draw(f,x,y,k,t+i*.7,1,h=150-3*st,hands=((-46,20),(52,hy)),feet=((-26,0),(24,-10*max(0,sin(pi*ph)))),hold=(None,(SPEAR,.05+.10*r)),nod=-.05*r,mul=(.92,.86,.9) if row==0 else None)
        s.edge(f,s.gr,(120,930,1.,1),(1850,935,.9,-1)); return DUSK
    # Jangar's hall: one man stands up
    def send(s,f,t):
        u=t-C1; f.cam=cams(u,(0,930,450,1.0),(4.5,1010,470,1.16)); f.b(s.H,0,0); f.b(s.th,440,690,1.12)
        pt=float(ss(.55,1.2,u)); s.J.draw(f,440,690,1.12,t,1,h=22,sit=True,feel='calm',hands=((-44,66),(lerp(60,106,pt),lerp(62,-14,pt))),grip=(1,0),lean=.05*pt)
        dn=float(ss(2.7,3.4,u))
        for w,x,F,a in((s.T,760,1,.2),(s.V,945,1,0),(s.K,1130,1,.1),(s.G,1570,-1,.15),(s.M,1760,-1,.05)): f.b(s.st,x,716,.46); s.__dict__[w.n]=w.draw(f,x,712,.88,t,F,h=20,sit=True,nod=.24*dn*(1-a)+.02,hands=((-34,62),(38,64)),feel='calm' if dn<.5 else 'worn')
        up=float(ss(.95,1.75,u)); f.b(s.st,1350,716,.46); m,ft,fr,ri=walk(u,2.2,4,52,.52); X=1350-m*1.12
        if up<.02: s.S.draw(f,1350,712,.88,t,-1,h=20,sit=True,hands=((-34,62),(38,64)))
        else: v=float(ss(2.2,4.3,u)); y=lerp(738,806,v); k=lerp(.96,1.2,v); s.S.draw(f,X,y,k,t,-1,h=lerp(40,150,up)+ri,lean=.42*sin(pi*min(1,up*1.0))*(1-up*.6),feet=ft,frot=fr,hands=REST,grip=(0,0),feel='worn' if u>1.4 else 'calm')
        s.edge(f,s.dr,(-60,470,1.,1),(1990,470,1.,-1)); return HALLL
    # what he is to bring back: a word, or a banner and a herd
    def order(s,f,t):
        u=t-C0; n=N0-C0; f.cam=cams(u,(0,640,520,1.86),(n,665,512,2.0),(n,930,470,1.12),(7.8,960,455,1.20)); f.b(s.H,0,0); f.b(s.th,430,730,1.45); pk=float(ss(.3,.9,u)); wr=float(ss(3.8,4.25,u)); fist=wr
        (s.JC if u<n else s.J).draw(f,430,730,1.45,t,1,h=22,sit=True,hands=((-44,66),(lerp(58,lerp(84,96,wr),pk),lerp(60,lerp(18,-34,wr),pk)+3*sin(u*4))),grip=(1,1 if fist>.5 else 0),palm=(None,None if fist>.5 else lerp(0,-1.9,pk)),nod=.03+.03*sin(u*3.1),feel='calm')
        s.S.draw(f,1400,806,1.45,t,-1,h=150,nod=lerp(.05,.16,float(ss(6.3,7.3,u))),hands=FOLD,feel='calm' if u<4.4 else 'worn')
        a=float(ss(3.95,4.6,u)); X,Y=940,338; z=.84*(.35+.65*a)
        if a>0:
            f.b(s.halo,X,Y,z,t*.08,a=a,sh=.3); f.b(s.vis,X,Y,z,0,a=a,sh=.45); q=float(ss(.7,1.,a)); h_=float(ss(5.9,6.6,u))
            if h_>0: [f.b(s.herd[int(t*60+p)%30],X+dx+90*(1-h_),Y+dy,.40,a=h_,sh=.3,mul=(.62,.60,.68)) for dx,dy,p in((-96,52,4),(66,58,17),(-14,92,9))]
            f.b(s.fl2(t),X+(70 if 1 else 0),Y+58,.44*(.5+.5*q),0,a=q,sh=.35)
        s.edge(f,s.dr,(-60,470,1.,1),(1990,470,1.,-1)); return HALLL
    # he kneels, bareheaded
    def kneel(s,f,t,X,k,Y,low=0.,w=None,up=0.):     # up: he lifts his face again
        u=t-C2; sob=float(ss(4.3,5.2,u))*(1-up); q=sob*.5*(sin(u*9.5)*.5+.5)**3
        z=float(ss(.45,1.25,u)); hp=ontop(X,Y,k,88,.16,.06,-1); hx=lerp(hp[0],X-128*k,z)-46*k*sin(pi*z); hy=lerp(hp[1],Y+2*k,z**1.4); off=u>.42; bk=float(ss(1.25,1.65,u))      # first he takes off his helmet, and puts it down before him
        z>=1 and f.b(HELM(-1),hx,hy,k*.92,-.06,sh=.4); g=lambda dx,q_:('w',lerp(hx+dx*k,X-q_[0]*k,bk),lerp(hy-6*k,Y-(88+98-q_[1])*k,bk))
        o=(w or s.S).draw(f,X,Y,k,t,-1,h=88-9*low-2.5*q,lean=.16+.12*sob+.17*low+.03*q,feet=((-86,-4),(40,0)),frot=(1.15,0),nod=.06+.16*sob+.20*low+.05*q-.10*up,feel='tender' if up>.55 else 'grief' if u<4.9 else 'weep',hands=((8,62),(62,66)) if bk>=1 else (g(26,(-14,62)),g(-34,(36,66))),grip=(1,1),bare=off,sq=.62)
        if off and z<1: f.b(HELM(-1),hx,hy,k*lerp(1.,.92,z),-.06*z,sh=.4)
        return o
    def plead(s,f,t):
        u=t-C2; n=N2-C2
        if u>=n:                         # his face alone: who will think of me, out there?
            f.cam=cams(u,(n,1040,446,2.8),(7.7,1034,452,3.15)); f.b(s.H,0,0); o=s.kneel(f,t,1090,1.55,790,w=s.SC)
            for t0,a in((n+.05,0),(n+1.05,1),(n+1.75,0)): tear(s,f,o,u,t0,21 if a else -19,-36,.85,24)
            return (960,400,820,1.14,.54,(1.05,1.,.92))
        f.cam=cams(u,(0,860,470,1.12),(1.,860,470,1.14),(4.6,985,470,1.62)); f.b(s.H,0,0); f.b(s.th,480,720,1.55); s.J.draw(f,480,720,1.55,t,1,h=22,sit=True,hands=((-44,66),(58,60)),nod=.05+.05*float(ss(3,5,u)),feel='worn' if u<.35 else 'tender')
        o=s.kneel(f,t,1090,1.55,790)
        for t0,a in((2.6,0),): tear(s,f,o,u,t0,24 if a else -15,-38,1.,26)
        return HALLL
    def comfort(s,f,t):                 # Jangar has come down to him, and strokes his hair
        u=t-C3; f.cam=cams(u,(0,985,462,1.42),(1.,985,452,1.55),(4.6,1010,412,1.95),(6.4,1013,408,2.0)); f.b(s.H,0,0); f.b(s.th,300,712,1.55); up=float(ss(3.7,4.7,u)); o=s.kneel(f,t,1165,1.55,790,0.,w=s.SC,up=up)
        a=float(ss(.1,.85,u)); st=sin((u-1.4)*2.3)*float(ss(1.4,1.7,u)); q=float(ss(.55,1.3,u)); hx,hy=on(o,'head',6-12*st,-112+3*abs(st)); sx_,sy_=on(o,'B',42,-78); X=872         # he goes down on his knee as well, to be no higher than he is
        s.JC.draw(f,X,794,1.55,t,1,h=lerp(150,94,a),lean=.06+.10*a,nod=.10*a,feet=((lerp(-30,-86,a),-4*a-12*sin(pi*a)),(lerp(30,40,a),0)),frot=(1.15*a,0),hands=(('w',lerp(X-20,sx_,q),lerp(620,sy_,q)),('w',lerp(X+70,hx,q),lerp(560,hy-22*sin(pi*q),q))),grip=(0,0),side=(-1,-1),feel='tender',palm=(None,lerp(-1.0,-1.9,q)+.12*st))
        for t0,b in((.2,1),(1.5,0)): tear(s,f,o,u,t0,24 if b else -17,-38,1.,26)
        return HALLL
    def praise(s,f,t):                  # why it is Sanal who goes: old Altan Tseej says so, and names Khongor beside him
        u=t-C4; n=N4-C4; f.b(s.H,0,0)
        if u<n:                          # his open hand towards Sanal; then he strokes his beard: as clever as I am
            f.cam=cams(u,(0,900,505,1.85),(3.6,890,502,1.92),(n,800,496,2.2)); f.b(HELM(-1),1240-128*1.5,818,1.4,-.06,sh=.4); s.S.draw(f,1240,814,1.5,t,-1,h=88,lean=.16,feet=((-86,-4),(40,0)),frot=(1.15,0),nod=.04,bare=True,feel='tender',hands=((8,62),(62,66)),grip=(1,1)); pt=float(ss(.45,1.0,u)*(1-ss(3.7,4.25,u))); b=float(ss(3.95,4.5,u)); q=b*(.5-.5*cos(max(0.,u-4.5)*4.2)); f.b(s.st,700,810,.86)
            s.TC.draw(f,700,802,1.7,t,1,h=20,sit=True,lean=.05*pt-.02*b,nod=.05*pt+.05*b+.03*sin(u*2.6),hands=((-36,60),(lerp(lerp(38,104,pt),14,b),lerp(lerp(64,-6,pt),lerp(8,42,q),b))),grip=(1,0 if b<.35 else 1),palm=(None,lerp(0.,-1.5,pt) if b<.35 else -2.3),arms=(1,1 if b<.35 else 0),feel='calm' if u<.55 else 'warm'); b>=.35 and s.TC.arm_(1)
        else:                            # Khongor hears his name, looks at Sanal, and lays his fist on his heart
            v=u-n; f.cam=cams(v,(0,1110,548,1.95),(2.9,1150,552,2.2))
            for w,x,F in((s.T,640,1),(s.V,800,1),(s.G,1400,-1),(s.M,1590,-1)): f.b(s.st,x,716,.46); w.draw(f,x,712,.88,t,F,h=20,sit=True,nod=.10,hands=((-34,62),(38,64)),feel='calm')
            h_=float(ss(.55,1.0,v)*(1-ss(2.3,2.8,v))); nd=sin(pi*float(ss(1.25,1.95,v))); f.b(s.st,1210,716,.46); s.K.draw(f,1210,712,.88,t,-1,h=20,sit=True,nod=.10*(1-h_)+.16*nd,lean=.05*nd,hands=((-34,62),(lerp(38,6,h_),lerp(64,22,h_))),feel='calm' if v<.7 else 'warm')
            f.b(HELM(-1),1005-128*1.3,815,1.2,-.06,sh=.4)      # and Sanal bows his head at such praise
            bw=float(ss(1.2,2.0,v)); s.S.draw(f,1005,812,1.3,t,-1,h=88,lean=lerp(.16,.23,bw),feet=((-86,-4),(40,0)),frot=(1.15,0),nod=lerp(.04,.24,bw),bare=True,feel='tender',hands=((8,62),(62,66)),grip=(1,1))
        return HALLL
    def pic(s,f,t): return s.host(f,t) if t<C1 else s.send(f,t) if t<C0 else s.order(f,t) if t<C2 else s.plead(f,t) if t<C3 else s.comfort(f,t) if t<C4 else s.praise(f,t)
if __name__=='__main__': main(Scene)
