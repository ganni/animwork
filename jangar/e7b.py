# Jangar, e7b: dawn at the cave (Ovla, 1908: Sanal sees a thin column of red dust and knows Savar's mare. "At the feast he'll boast: I got to you first,
# and I alone saved you!" So he leads Burul Galzan out, and fights).
from stage import *; from e2 import AX,SW,DG; from e3 import Rider; from e7 import column,REDD
from e6 import wallp,ledgep,spearsp
VO=(('e7ba',1.7),('e7bb',5.75),('e7bc',8.55),('e7bd',11.55)); C1,C2=5.4,10.9
G=756; K_=1.2
class Mir:                              # the same drawing, looking the other way: everything sent through it is mirrored at cx
    def __init__(s,f,cx): s.f,s.cx=f,cx
    def b(s,sp,x=0,y=0,k=1.,rot=0.,sx=1.,skew=0.,**kw): s.f.b(sp,2*s.cx-x,y,k,-rot,sx=-sx,skew=-skew,**kw)
def hooves(x,y,k,tau=0.,v=74.,up=1.):   # where they stand after a time tau of walking from x; at 0 all are (nearly) on the ground
    hk=k*HS; T=1.15; L_=v*T; w=.68; q=tau+.97*T; H4=[]; x0=x-v*.97*T
    for ox,ph in((90,.0),(-74,.75),(108,.5),(-58,.25)):
        u=q/T+ph; n=int(np.floor(u)); p=u-n; X=lerp(n,n+1,float(ss(0,1,(p-w)/(1-w))) if p>w else 0.); H4.append((x0+ox*hk+L_*(X-ph+.34),y-22*hk*up*sin(pi*max(0,(p-w)/(1-w)))))
    return x+v*tau,H4
def stand(F,f,x,y,k,t,neck=.16,eye='open',tau=0.,up=.25,tail=None):      # a horse on its four legs, that breathes, and listens
    hk=k*HS; X,H4=hooves(x,y,k,tau,up=up); b=1.2*sin(t*1.9)+2.4*sin(4*pi*(tau/1.15+.97))*min(1,tau*2); return F.horse(f,X,y-(164+b)*hk,hk,.006*sin(t*1.9),H4,neck+.03*sin(t*1.3),eye,.32,.07*sin(t*2.2) if tail is None else tail)
class Scene(Film_):
    DUR=15.8; CUTS=(C1,C2)
    CAPS=(('Санал улаан тоосыг хараад\nхэн ирж явааг мэдэв.',1.7,C1),('«Савар одоо найр болгонд',5.75,8.4),('„Чамайг би ганцаараа аварсан“\nгэж сайрхах нь дээ!»',8.55,C2),('Тэгээд морио хөтлөн гарч,\nдахин тулалдав.',11.55,15.4))
    def make(s):
        s.B=bg('#5468a4','#f6b48c',key='e7ba',y0=0,y1=760); s.wall=wallp(); s.ledge=ledgep(); s.plain=hills('#4a4678','#8a7aa8',40,12,n=2); s.far=mountain(900,420,'#7a6fa8','#b79ac0','#e8d0dc',seed=3); s.sp=spearsp(); s.mist=puff('#e4e6f4')
        s.R=Rider(); s.F=s.R.F; g_=((YSWORD(1),-40,-2,1.30,'horse','front',1.),(AXE(1),-70,-26,1.42,'horse','front',1.),(SDAG(1),15,-4,-.55,'man','front',1.))+tuple((m(1),x,y,r,'man','front',1.) for m,x,y,r in BACK); s.g=(load(SEWN),load(SEWN)+g_); s.thr=mk('e7bthr',220,14,8,7,lambda c:c.cord([(0,0),(200,0)],4.2,'#f2c33c'),1.); s.S,s.V,s.G,s.M=(P(n) for n in('sanal','savar','gumbe','mingyan')); s.sun=sunp('#f0a050',GOLD,90)
        def vis(c): c.fill(circ(0,0,236),'#9a2a30',GOLD,12,h=14,r=26,tex='silk'); [c.cord(spiral(q*150,-110,22,1.4,0,q),4.5,GOLD) for q in(-1,1)]; c.fill(cr([(-206,104),(0,96),(206,104),(168,158),(96,204),(0,222),(-96,204),(-168,158)]),'#d9a02e',RED,4,h=8,r=18)
        s.vis=mk('e7bvis',560,560,280,280,vis,1.6); s.halo=mk('e7halo',640,640,320,320,lambda c:[c.cord(circ(0,0,262),5,GOLD,True)]+[c.cord(spiral(280*cos(q),280*sin(q),16,1.3,q),4,GOLD) for q in np.arange(0,6.2,pi/8)],1.2); s.peb=star(9,GOLD)
    def place(s,f,t,far=0.):
        f.b(s.B,0,0); f.b(s.sun,560,655-6*t,1.,t*.05,d=.35); f.b(s.far,120,800,.9,d=.45); strip(f,s.plain,0,716,.6); f.b(s.sp,-240+t*4,742,.62,d=.62,sh=0); column(f,250+t*14,735,t,.62+.10*far,9,a=.95)
        f.b(s.wall,1180,G-10,1.); f.b(s.ledge,0,G-18)
    # he has sat with it all night
    def dawn(s,f,t):
        z=float(ss(2.7,4.2,t)); f.cam=(lerp(1000,770,z),lerp(572,455,z),lerp(1.78,1.06,z)); s.place(f,t); m=Mir(f,1100); k=K_; g=G; F=s.F; F.gear=s.g[1]
        hd=float(ss(1.95,2.75,t)); lk=float(ss(2.5,3.1,t)); br=sin(t*2.5)*.022; X=1100-62*k+22*k; nx=key(t,(.08,106),(.72,86),(1.0,106),(1.1,106),(1.65,80)); ny=key(t,(.08,-8),(.72,-126),(1.0,-8),(1.1,-8),(1.65,-140)); nb=1-float(ss(1.8,2.4,t))
        O=F.carry(m,X,g-92*k,k,.50-.10*lk,((X-12*k,g),(X+76*k,g)),(0,0),hrot=0.,neck=.86-.34*hd+.012*sin(t*2.5),eye='shut' if t<2. else 'half' if t<2.3 else 'open',face='tender' if t<2.7 else 'set',nod=.24-.30*lk,tail=.55+.04*sin(t*1.7),sq=.82,lie=(1100,g-8,0.,0.,0.),grab=(0.,0.),breath=br,needle=(nx,ny,nb))
        if t<1.85:                       # the last stitch: a golden thread from the seam to his hand
            p=O.at(108,-2); S_=T_(X,g-92*k,.50,k).at(34,-98); _,h=ik(S_,O.at(nx,ny),56*k,56*k,1); L=hypot(h[0]-p[0],h[1]-p[1]); m.b(s.thr,p[0],p[1],1.,atan2(h[1]-p[1],h[0]-p[0]),sx=max(.05,L/200.),a=float(1-ss(1.7,1.85,t)),sh=.25)
        N=O.to(94,-30,.86-.34*hd).at(156,-40)
        for i in range(3):
            v=(t-.3-1.5*i)/1.5
            if 0<v<1: m.b(s.mist,N[0]+34*v,N[1]-30*v,.16+.36*v,v,a=.36*(1-v)**1.2*min(1,v*6),sh=0)
        return (760,470,1050,1.14,.56,(1.08,.97,.96))
    # what he will have to listen to
    def boast(s,f,t):
        u=t-C1; f.cam=cams(u,(0,960,430,1.10),(5.5,945,425,1.20)); f.b(s.B,0,0); f.b(s.wall,1560,G+60,1.25); f.b(s.ledge,0,G+50,1.); a=float(ss(.2,.95,u)); X,Y=600,392
        fp=float(ss(3.7,4.15,u)); th=float(ss(.7,1.3,u)); o=s.S.draw(f,1330,858,1.75,t,-1,h=150,lean=-.02+.05*fp,nod=-.06+.05*th+.16*fp,look=1,hands=((lerp(-46,-6,th),lerp(56,50,th)),(lerp(46,14,th),lerp(56,2,th))) if fp<=0 else ((-6,50),(lerp(14,16,fp),lerp(2,-62,fp))),grip=(1,0),side=(-1,1),palm=(None,lerp(0,-1.0,th)-.7*fp),feel='calm' if u<3.0 else 'worn' if u<3.95 else 'shut',back=s.R.back,wear=s.R.wear+BACK)
        if a>0:
            z=1.38*(.35+.65*a); f.b(s.halo,X,Y,z,t*.08,a=a,sh=.3); f.b(s.vis,X,Y,z,0,a=a,sh=.45)
            q=float(ss(.7,1.,a))
            if q>0:                      # Savar with his cup, and those who have heard it before
                b_=.5+.5*sin(t*5.2); say=float(ss(2.7,3.1,u)); yf=Y+208
                s.G.draw(f,X-196,yf-8,.84,t,1,h=146-5*abs(sin(t*6)),lean=-.05+.05*sin(t*6),hands=((-20,54),(30,50)),grip=(0,0),feel='laugh',a=q,blink=False); s.M.draw(f,X+196,yf-8,.80,t+1,-1,h=148,nod=.05*sin(t*3),hands=((-46,56),(54,-20)),hold=(None,(CUP,0)),grip=(1,1),feel='warm',a=q)
                s.V.draw(f,X,yf+34,1.16,t,1,h=150+3*say*abs(sin(t*5)),lean=-.07*say+.03*sin(t*2.6),nod=-.10*say+.05*sin(t*5),hands=((lerp(-46,-2,say),lerp(56,28+7*b_,say)),(lerp(56,72,say),lerp(10,-58+10*b_,say))),hold=(None,(CUP,.12*sin(t*5.2))),grip=(1,1),side=(-1,1),feel='glad' if u<2.8 else 'laugh',a=q,blink=False)
        return (860,420,1000,1.14,.60,(1.08,.98,.94))
    # it gets up
    def rise(s,f,t):
        s.F.gear=s.g[0]; u=t-C2; f.cam=cams(u,(0,960,500,1.30),(2.3,930,455,1.12),(4.9,880,450,1.10)); s.place(f,t,1.); k=K_; hk=k*HS; g=G; x=1120; m=Mir(f,x); q=lambda *ks:key(u,*ks)
        tau=max(0.,u-3.35); tau=tau*tau/(tau+.35) if tau>0 else 0.; X,H4=hooves(x,g,k,tau,up=min(1.,.25+tau*2)); st=float(ss(1.95,2.15,u))
        hh=q((.35,60),(.95,112),(1.25,116),(1.85,171),(2.2,163)); rot=q((.35,0),(1.0,-.34),(1.25,-.36),(1.85,.05),(2.15,0.)); up=q((.4,1.18),(1.25,1.02),(1.9,.32)); ff=q((.10,0),(.55,1.)); fn=q((.35,0),(.8,1.)); fh=q((1.2,0),(1.75,1.))
        lie=((84,9),(106,11),(-20,8),(10,9)); L4=[(x+a_*hk,g-b_*hk) for a_,b_ in(lie[0],lie[2],lie[1],lie[3])]; H=[(lerp(p[0],r_[0],e),lerp(p[1],r_[1],e)-20*hk*sin(pi*e)) for p,r_,e in zip(L4,H4,(fn,fh,ff,fh))]
        str_=ss(.4,.7,u)*(1-ss(1.8,2.,u)); tr=str_*sin(u*47)*1.6; shk=float(ss(2.3,2.45,u)*(1-ss(2.85,3.05,u))); bx=X-6*hk*sin(pi*min(1,max(0,(u-.4)/1.5))); nk=q((0,.52),(.5,.70),(1.0,.18),(1.6,.42),(2.2,.12))+.16*shk*sin(u*24)
        lead=float(ss(3.0,3.3,u)); O,Hd=s.F.horse(m,bx+tr,g-(hh+2.4*sin(4*pi*tau/1.15)*min(1,tau*2))*hk,hk,rot,H,nk,'shut' if .45<u<.9 or shk>.6 else 'open',up,.55*(1-st)+.07*sin(t*2.2)+.2*shk*sin(u*20))
        burst(f,2*x-(x-70*hk),g-2,(u-1.9)/.9,.55,7,'#e8e6f4')
        if u>2.35: v=(u-2.4)/.8; N=Hd.at(150,-38); 0<v<1 and [m.b(s.mist,N[0]+(50+30*i)*v,N[1]+(20-26*i)*v,.20+.42*v,v+i,a=.5*(1-v)*min(1,v*8),sh=0) for i in(0,1)]
        tx,ty=Hd.at(96,-48); tx=2*x-tx                       # its bridle, on the picture
        tw=turnw(u,3.12); F_=1 if u<3.12 else -1; mw,ft,fr,ri=walk(u,3.4,3,60,.48); X_=640-mw*k; sw=float(ss(3.2,3.6,u)); back=(s.R.back[0],) if u>3.12 else s.R.back
        hb=(('w',tx,ty)); s.S.draw(f,X_,g,k,t,F_,h=q((0,118),(.4,112),(1.7,146),(2.,150))+ri*(u>3.4),lean=q((0,.10),(.5,-.10),(1.7,-.05),(2.1,.04)) if F_>0 else .05,nod=q((0,.14),(1.6,-.05),(2.2,.02)) if F_>0 else -.03,feet=((-30,0),(34,0)) if u<3.12 else ft,frot=(0,0) if u<3.12 else fr,hands=((lerp(-34,30,1-st),lerp(50,40,1-st)),hb) if F_>0 else ((lerp(10,40,sw),lerp(40,-52,sw)),(-70,30)),hold=(None,None) if F_>0 else ((YSWORD,lerp(2.7,.42,sw)),None),grip=(1,1),side=(-1,1),tw=tw,feel='strain' if .45<u<1.8 else 'glad' if 1.9<u<3.12 else 'calm',back=back,wear=s.R.wear+BACK,blink=False)
        return (760,470,1050,1.14,.58,(1.08,.98,.95))
    def pic(s,f,t): return (s.dawn if t<C1 else s.boast if t<C2 else s.rise)(f,t)
if __name__=='__main__': main(Scene)
