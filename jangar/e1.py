# Jangar, e1: Jangar sends Sanal out alone, and he weeps (Ovla, 1908: he takes off his helmet, bows, and names everyone he left;
# Jangar strokes his hair: "You are alone, but I won't leave you in trouble").
from stage import *; from e6 import spearsp
VO=(('e1a',.45),('e1b',4.35),('e1c',9.0),('e1d',13.1)); C1,C2,C3=3.75,8.3,16.0
class Scene(Film_):
    DUR=20.6; CUTS=(C1,C2,C3)
    CAPS=(('Зан тайж Бумбын орныг\nэзлэхээр завдав.',.45,C1),('Жангар Саналыг\nганцааранг нь илгээв.',4.35,C2),('«Би бүхнээ орхиж таныг дагасан.',9.0,12.9),('Харь газар намайг хэн санах вэ?»\nгэж Санал уйлав.',13.1,19.9))
    def make(s):
        s.B=bg('#2a1228','#b8482c',key='e1a',y0=0,y1=780); s.h=hills('#2c1420','#a8502c',40,5,n=2); s.h2=hills('#4a1f2c','#b8603a',90,8); s.sp=spearsp(); s.fl=flags(MOTLEY); s.pal=palace(.62,('#3a2430','#8a4a2a','#5a2a30','#a8683a'),'zan',4,dark=True)
        s.foe=Foes(); s.zan=P('foekhan'); s.H=hall('e1n','#7a2a34','#c8954a'); s.th=throne(1.); s.J,s.S,s.T,s.K,s.V,s.G,s.M=(P(n) for n in('jangar','sanal','tseej','khongor','savar','gumbe','mingyan')); s.dr=cine.near('drape','#3a0f1c'); s.gr=cine.near('grass','#1a0c14'); s.st=seat(DRED)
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
        for w,x,F,a in((s.T,760,1,.2),(s.K,945,1,0),(s.V,1130,1,.1),(s.G,1570,-1,.15),(s.M,1760,-1,.05)): f.b(s.st,x,716,.46); s.__dict__[w.n]=w.draw(f,x,712,.88,t,F,h=20,sit=True,nod=.24*dn*(1-a)+.02,hands=((-34,62),(38,64)),feel='calm' if dn<.5 else 'worn')
        up=float(ss(.95,1.75,u)); f.b(s.st,1350,716,.46); m,ft,fr,ri=walk(u,2.2,4,52,.52); X=1350-m*1.12
        if up<.02: s.S.draw(f,1350,712,.88,t,-1,h=20,sit=True,hands=((-34,62),(38,64)))
        else: v=float(ss(2.2,4.3,u)); y=lerp(738,806,v); k=lerp(.96,1.2,v); s.S.draw(f,X,y,k,t,-1,h=lerp(40,150,up)+ri,lean=.42*sin(pi*min(1,up*1.0))*(1-up*.6),feet=ft,frot=fr,hands=((-44,56),(44,56)),grip=(0,0),feel='worn' if u>1.4 else 'calm')
        s.edge(f,s.dr,(-60,470,1.,1),(1990,470,1.,-1)); return HALLL
    # he kneels, bareheaded
    def kneel(s,f,t,X,k,Y,low=0.):
        u=t-C2; sob=float(ss(4.3,5.2,u)); q=sob*.5*(sin(u*9.5)*.5+.5)**3
        f.b(HELM(-1),X-128*k,Y+2*k,k*.92,-.06,sh=.4)
        o=s.S.draw(f,X,Y,k,t,-1,h=88-2.5*q,lean=.16+.12*sob+.10*low+.03*q,feet=((-86,-4),(40,0)),frot=(1.15,0),nod=.06+.16*sob+.10*low+.05*q,feel='grief' if u<4.9 else 'weep',hands=((8,62),(62,66)),grip=(1,1),bare=True,sq=.62)
        return o
    def plead(s,f,t):
        u=t-C2; f.cam=cams(u,(0,860,470,1.12),(1.,860,470,1.14),(4.6,1010,470,1.75),(7.7,1035,480,1.92)); f.b(s.H,0,0); f.b(s.th,480,720,1.55); s.J.draw(f,480,720,1.55,t,1,h=22,sit=True,hands=((-44,66),(58,60)),nod=.05+.05*float(ss(3,5,u)),feel='calm' if u<2.3 else 'tender')
        o=s.kneel(f,t,1090,1.55,790)
        for t0,a in((2.6,0),(4.6,1),(6.2,0)): tear(s,f,o,u,t0,24 if a else -4,-38,1.,26)
        return HALLL
    def comfort(s,f,t):                 # Jangar has come down to him, and strokes his hair
        u=t-C3; f.cam=cams(u,(0,965,468,1.42),(4.6,985,476,1.58)); f.b(s.H,0,0); f.b(s.th,300,712,1.55); lo=float(ss(.9,1.9,u)); o=s.kneel(f,t,1165,1.55,790,lo)
        a=float(ss(.15,.95,u)); st=sin((u-1.)*2.6)*float(ss(1.,1.3,u)); hx,hy=on(o,'head',16-13*st,-90+3*abs(st)); r=a
        s.J.draw(f,800,800,1.55,t,1,h=150-4*a,lean=.10+.14*a,nod=.14*a,feet=((-30,0),(30,0)),hands=((-20,44),('w',lerp(930,hx,r),lerp(560,hy,r))),grip=(1,0),side=(-1,-1),feel='tender',palm=(None,lerp(-1.0,-1.45,a)+.12*st))
        for t0,b in((.2,1),(2.4,0)): tear(s,f,o,u,t0,24 if b else -4,-38,1.,26)
        return HALLL
    def pic(s,f,t): return s.host(f,t) if t<C1 else s.send(f,t) if t<C2 else s.plead(f,t) if t<C3 else s.comfort(f,t)
if __name__=='__main__': main(Scene)
