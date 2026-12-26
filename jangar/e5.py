# Jangar, e5: the spears (Ovla, 1908: five thousand strike him in the back, five thousand his horse; it rears, shakes itself, and they fall out like rain).
from stage import *; from e3 import Rider,gal; from e4 import Scene as E4
VO=(('e5a',.55),('e5b',3.4),('e5c',6.35),('e5d',7.75),('e5e',9.25)); C1,C2=5.95,12.3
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
    DUR=14.9; CUTS=(C1,C2)
    CAPS=(('Нуруунд нь таван мянган жад,',.55,3.3),('морины нь цээжинд\nтаван мянган жад шигдэв.',3.4,C1),('Хүлэг нь үсэрч,',6.35,9.1),('сүүлчийн жадыг унатал сэгсрэв.',9.25,C2+.3))
    def make(s):
        s.B=bg('#4a1f2c','#d9764a',key='e5a',y0=0,y1=790); s.h=hills('#3a1c26','#a85a34',34,5,n=2); s.h2=hills('#6a3038','#b86a4a',90,8); s.R=Rider(); s.near=P('sanal',q=3.5); s.R.F.gear=load(); s.hurt=load(TORN); s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.herd=gallop('black',None,k=.9,tag='h'); s.foe=Foes(); s.gr=cine.near('grass','#1a0c14'); s.sh=(shaft(0),shaft(1)); s.far=mk('e5far',70,16,35,8,lambda c:(c.cord([(-30,0),(22,0)],3,'#2a1a2a',tw=False),c.fill(cr([(20,-4),(32,0),(20,4)]),'#c9b8c8',INK,1.4,h=2,r=2)))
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
        for i in range(12): x=(-20+i*66) if i<5 else 1000+(i-5)*130; F=1 if i<5 else -1; s.foe.v(i).draw(f,x+F*(20*u if i<5 else -40*u),742+(i%2)*14,.70,t+i,F,h=146,lean=-.12,hands=((-30,30),(56,10)),hold=(None,(SPEAR,.05)),feel='shock',mul=(.80,.74,.78))
        strip(f,s.h,0,G+4); x=560+470*u+60*u*u; y=632; k=1.28
        for i,x0 in enumerate((1180,1360,1560,1760)): th=(x0-330-560)/545.+.02*i; E4.bad(s,f,u,x0,806+8*(i%2),1.22,-1,th,(560+60*i,640-50*i),2.2,seed=i+1)
        dust(f,x-60,800,t,1.2,'#c79a78'); X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; loaded(f,X,Y,r,k,TORN); sw=.5-.5*cos(u*5.2)
        s.R.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=.22+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),hands=((lerp(-30,72,sw),lerp(-88,0,sw)),(66,34)),hold=((YSWORD,lerp(-.6,1.6,sw)),None),back=(s.R.back[0],),wear=s.R.wear+BACK,feel='grit',nod=-.04,blink=False); s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def pic(s,f,t):
        if t>=C2: return s.out(f,t)
        if t>C1+1.: s.R.F.gear=s.hurt
        k=1.3; hk=k*HS; X0=930; up,q,jolt=s.pose(t); c=cams(t,(0,960,440,1.10),(3.2,930,440,1.22),(N1,965,447,1.28),(N1,1050,318,2.05),(C1,1058,314,2.2)) if t<C1 else cams(t,(C1,960,425,1.0),(C1+1.6,960,410,1.),(N5,960,425,1.02),(N5,1040,378,1.68),(11.12,1042,384,1.76),(11.62,1005,430,1.30),(12.25,1000,430,1.26)); land=shake(t,C1+3.9,10,.5); f.cam=(c[0],c[1]+land,c[2])
        f.b(s.B,0,0); strip(f,s.h2,0,742,.6); r=rn(6)
        for i in range(70):              # the sky is full of them
            x0,y0,v=r.uniform(-300,2200),r.uniform(20,430),r.uniform(1500,2100); d=1 if i<35 else -1; a=.5+1.9*r.uniform() if i<35 else 3.3+1.9*r.uniform(); w=t-a
            if 0<w<1.6: X=(-200+v*w) if d>0 else (2120-v*w); Y=y0-160*w+190*w*w; f.b(s.far,X,Y,.7+.5*r.uniform(),atan2((-160+380*w),v*1.)*d,sx=d,d=.7,sh=0)
        for i in range(9): X=1040+i*74+(i%3)*22+430*t; X<2300 and f.b(s.herd[int(t*62+i*7)%30],X,664+14*(i%3),.42,d=.8,sh=.3,mul=(.62,.60,.68))      # the herd runs on, home
        for i in range(16):              # the khan's men, a ring around him
            x=(-40+i*62) if i<8 else 1390+(i-8)*70; F=1 if i<8 else -1; back_=60*float(ss(C1+1.,C1+2.2,t))+240*(1-float(ss(-.35,.95,t))); st=float(ss(C1+1.,C1+1.6,t)); rn_=1-float(ss(.75,.98,t)); a_=t*10+i*1.3; s.foe.v(i).draw(f,x-F*back_,742+(i%2)*14,.66,t+i,F,h=146+5*rn_*abs(sin(a_)),feet=((-26-22*rn_*sin(a_),-13*rn_*max(0,cos(a_))),(24+22*rn_*sin(a_),-13*rn_*max(0,-cos(a_)))),lean=lerp(.10,-.16,st),hands=((-30,30),(56,lerp(-40,10,st))),hold=(None,(SPEAR,.35-.3*st)) if i%3 else (None,None),feel='grit' if st<.4 else 'shock',mul=(.80,.74,.78))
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
        who=s.near if N1<=t<C1 or t>=N5 else S_.S
        who.draw(f,X,Y,k,t,1,h=0,ride=True,lean=lean,feet=((46,112),(0,0)),frot=(-.1,0),hands=(('w',*Hd.at(44,-26)),('w',*Hd.at(62,-40))) if up>.2 or t>3.4 else ((44,46),('w',X+50*k,Y-46*k)),grip=(1,1),back=((cloak(t,wind=.35 if t<C1 else .8),) if t<CAPE else ())+tuple(S_.back),wear=S_.wear+(BACK if t>C1+1. else ()),feel='shut' if N1+.35<t<N1+.62 or 11.55<t<11.75 else 'pain' if (.75<t<C1 or 7.6<t<9.4) else 'grit' if t<11.6 else 'worn',nod=-.06*up+.10*float(ss(.7,1.5,t))*(1-float(ss(C1+.4,C1+1.,t)))+.06*q,side=(-1,1),legs=True)
        spears(0); spears(1); burst(f,X0+80*hk,G-2,(t-C1-3.9)/.9,.9,9,'#c79a78'); s.edge(f,s.gr,(90,935,1.,1),(1880,935,.9,-1)); return DUSK
    def at_(s,i,to):                    # where a spear is when it lets go
        k=1.3; hk=k*HS; up,q,_=s.pose(to); rot=-.74*up+.05*q; hx,hy=930-74*hk+16*hk*up,G-(164-34*up)*hk; O=T_(hx+74*cos(rot)*hk+7*q,hy+74*sin(rot)*hk,rot,hk); w,bx,by,an,_=s.J[i]
        if w: X,Y=O.at(bx,by); return X,Y,rot+an
        X,Y=O.at(-6,-58); ln=s.bend(to)+rot*.42+.10*up-.04*q; X,Y=T_(X,Y,ln,k).at(bx,by); return X,Y,ln+an
    def fall_(s,f,i,t,k):
        to=s.off[i]; u=t-to; X,Y,A=s.at_(i,to); _,vx,om,end,dy=s.fl_[i]; ox,oy=sin(A)*(300 if i!=15 else 60)+vx,-cos(A)*(260 if i!=15 else 40)-(180 if i!=15 else 30); g=1500.; gy=G+dy; T=(-oy+np.sqrt(oy*oy+2*g*max(gy-Y,1)))/g; e=min(u,T); b=u-T; fin=A+(om*T if i!=15 else 0); goal=round((fin-end)/(2*pi))*2*pi+end; an=lerp(A,goal,min(1.,e/T)); hop=22*sin(pi*min(1,b/.22)) if 0<b<.22 else 0; x_=X+ox*e; y_=Y+oy*e+.5*g*e*e-hop-(4 if b>0 else 0); slide=min(max(b,0),.22)*ox*.35
        f.b(s.sh[1],x_+slide,y_,k*.92,an,sh=.35)
if __name__=='__main__': main(Scene)
