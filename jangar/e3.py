# Jangar, e3: the lovely woman on the road and her beak of black steel (Ovla, 1908: "Girl, I ride on urgent business. I'll taste it on my way back." - "When I sink
# my black steel beak into your heart and suck your blood, then you, who would not taste my food, will know me!" For forty-nine days she runs behind him;
# then he slides back onto the horse's rump and cuts the beak off with Khongor's yellow sword).
from stage import *; from e2 import AX,SW,DG; from e6 import plainsun; from beasts import _dparts
VO=(('e3a',.5),('e3b',4.95),('e3c',7.35),('e3d',9.7),('e3e',13.35),('e3f',14.95),('e3g',17.55),('e3h',19.95),('e3i',23.5),('e3j',25.55)); C1,C2,C3,C4=7.1,19.7,25.3,27.9
BK,CH,LP=2.75,5.9,11.75                # from C1: her beak begins to grow; all of her changes; she flies at him
X1,X2=14.85,17.42                      # he spurs his horse; her face again, as she threatens him
class Rider:                            # Sanal on his roan, with his friends' weapons
    def __init__(s,n='sanal',coat='roan',cloth=NAVY,cp=None):       # cp: the colour of his cape, if he wears one
        import bearer as b; o=(b.M_,b.DK,b.MANE,b.CD,b.NAVY,b.pc); s.S=P(n); s.cp=cp
        if coat!='roan': b.M_,b.DK,b.MANE,b.CD=COAT[coat]; b.NAVY=cloth; b.pc=lambda key,w,h,ox,oy,fn:mk('br6'+coat+key,w,h,ox,oy,fn,b.Q,seed=6)
        s.F=Figs(); b.M_,b.DK,b.MANE,b.CD,b.NAVY,b.pc=o
        if n!='sanal': s.back=(); s.wear=()
    back=((lambda F:AXE(-F),*AX),(YSWORD,*SW)); wear=((SDAG,*DG),)
    def walk(s,f,t,x0,y,k,v,t0=0.,**kw):      # the horse at a walk, x = x0+v*t; every hoof stands still while it carries
        hk=k*HS; T=1.15; L_=v*T; x=x0+v*t; w=.68; H4=[]; tt=t; t=t+t0; x0=x0-v*t0
        for ox,ph in((90,.0),(-74,.75),(108,.5),(-58,.25)):
            u=t/T+ph; n=floor(u); p=u-n; X=lerp(n,n+1,float(ss(0,1,(p-w)/(1-w))) if p>w else 0.); H4.append((x0+ox*hk+L_*(X-ph+.34),y-22*hk*sin(pi*max(0,(p-w)/(1-w)))))
        b=2.6*sin(4*pi*t/T); hy=y-(164+b)*hk; O,Hd=s.F.horse(f,x,hy,hk,.012*sin(2*pi*t/T),H4,.16+.05*sin(4*pi*t/T+1),'open',.32,.07*sin(t*2.2)); s.sit(f,O,k,t,Hd,**kw); s.log=H4; return O,Hd
    def sit(s,f,O,k,t,Hd,hands=None,rein=True,**kw):
        X,Y=O.at(-6,-58); r=Hd.at(58,-44) if Hd else None; h=hands or ((-34,52),('w',X+46*k,Y-46*k)); kw={**dict(feel='calm',back=s.back,wear=s.wear),**kw}
        if s.cp: kw['back']=(cloak(t,s.cp,.2),)+tuple(kw['back'])
        s.S.draw(f,X,Y,k,t,1,h=0,ride=True,feet=((46,112),(0,0)),frot=(-.1,0),hands=h,**kw)
def floor(u): return int(np.floor(u))
def gal(f,G,x,y,t,k,ph=0.):             # a baked galloping horse with a saddle; back: where its rider sits, and how the back tilts
    n=len(G); i=int(t*60+ph)%n; f.b(G[i],x,y,k); a=i/n*2*pi; return x-4*.9*k,y+(-58+9*sin(a+2.1))*.9*k,.055*sin(a+.6),a
class Scene(Film_):
    DUR=29.95; CUTS=(C1,X1,X2,C2,C3)
    CAPS=(('Замд нь үзэсгэлэнт бүсгүй\nидээ ундаа барив.',.5,4.75),('«Яаралтай явна, буцахдаа\nамсъя» гэж Санал хэлэв.',4.95,9.4),('Гэтэл нүүрнээс нь\nхар ган хошуу ургав.',9.7,13.2),('Тэр чинь шулам байжээ.',13.35,14.8),('«Идээг минь амсаагүй чиний\nзүрхийг хошуугаараа амсъя!»',14.95,C2),('Дөчин есөн хоног\nхойноос нь нисэн хөөв.',19.95,23.3),('Морийг нь гүйцэх шахахад',23.5,C3),('Хонгорын сэлэм\nхошууг нь тас цавчив.',25.55,29.2))
    def make(s):
        s.B=bg('#6a4a8a','#f0b078',key='e3a',y0=0,y1=780); s.N=bg('#1c1030','#8a2c3c',key='e3b',y0=0,y1=800); s.h=hills('#6a4a5a','#e0a070',36,5,n=2); s.h2=hills('#8a6a8a','#d9a890',100,8); s.nh=hills('#1c1020','#7a3040',36,5,n=2); s.nh2=hills('#3a1a34','#8a3a4a',110,8)
        s.R=Rider(cp=NAVY); s.W=P('girl',long=True); s.gr=cine.near('grass','#2a1a34'); s.gn=cine.near('grass','#120812'); s.tree=tree('#8a5a7a',YEL); s.moon=moonp(70); s.tab=mk('e3tab3',240,200,120,120,lambda c:([c.fill(limb([(q,20),(q*1.1,66)],[8,7]),BRWN,GOLD,3,h=5,r=7) for q in(-70,70)],c.fill(limb([(-88,16),(88,16)],[13,13]),RED,GOLD,4,h=8,r=12),[c.fill(circ(q,y,13),'#c4281f','#7f1a1c',2.6,h=8,r=11,tex='silk',gloss=.8) for q,y in((-62,-22),(-38,-26),(-14,-22),(-50,-42),(-26,-43))],c.fill(cr([(-80,-18),(4,-18),(-8,6),(-24,12),(-52,12),(-68,6)]),'#f2ead6',BLUE,3.4,h=8,r=14,tex='silk',gloss=.6),
            c.cord(cr([(66,-70),(92,-62),(90,-28),(70,-20)],False),6,'#8a4f1c',tw=False),c.fill(limb([(34,-26),(16,-52),(12,-72)],[9,6,5]),'#b9743a','#6b3a16',3,h=6,r=8,tex='silk'),c.fill(cr([(30,10),(34,-40),(42,-84),(60,-84),(68,-40),(74,10)]),'#b9743a','#6b3a16',3.4,h=10,r=18,tex='silk',gloss=.8),[c.fill(limb([(a_,y),(b_,y)],[4,4]),GOLD,h=3,r=4,tex='silk') for a_,b_,y in((36,68,-34),(33,71,-6))],c.fill(circ(51,-91,15,8),GOLD,'#6b3a16',2.6,h=5,r=7,tex='silk')),1.)      # a bowl of red fruit, a tall copper teapot
        s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.smk=[dustp(c) for c in('#17101f','#251a30','#0f0a16')]; s.hair,s.beak=_dparts(3.,1,True,parts=True); s.sun=plainsun('#f4a23a','#ffe08a',95,1.5); s.milk=puff('#fbf6ea')
    # on the road
    def road(s,f,t):
        f.cam=cams(t,(0,1000,480,1.16),(4.8,1050,470,1.26),(C1,1070,470,1.28)); f.b(s.B,0,0); strip(f,s.h2,t*4,740,.6); f.b(s.tree,1690,770,1.15); strip(f,s.h,0,776)
        X=1370; Y=800; lift=float(ss(.9,1.6,t)); tn=float(ss(5.6,6.0,t)); f.b(s.tab,X+150,Y-52,1.2,sh=.4)
        s.W.draw(f,X,Y,1.32,t,-1,nod=.05*lift-.03*tn,lean=.05*lift,hands=((lerp(24,58,lift),lerp(24,2,lift)),(lerp(50,86,lift),lerp(24,-6,lift))),hold=(None,(CUP,0)),grip=(0,1),feel='warm' if t<6.1 else 'calm')
        no=float(ss(4.6,5.1,t)); s.R.walk(f,t,400,Y+30,1.22,66.,nod=.06*float(ss(.8,1.4,t)),hands=((lerp(-34,60,no),lerp(52,-6,no)),(52,46)),grip=(0 if no>.3 else 1,1),palm=(lerp(0,-2.4,no) if no>.02 else None,None),feel='calm'); s.edge(f,s.gr,(60,930,1.1,1),(1880,935,1.,-1)); return DAYL
    # he rides on; and in plain view, on the same spot and in the same dress, a beak of black steel grows out of her lovely face
    def turn(s,f,t):
        u=t-C1; X=760; Y=800; k=1.5; dk=float(ss(BK,CH+.4,u)); w=float(ss(CH,CH+.09,u)); up=float(ss(CH+.05,CH+1.1,u)); lp=max(0.,u-LP)
        f.cam=cams(u,(0,985,470,1.24),(2.3,900,440,1.40),(BK+.3,835,392,1.86),(CH-.2,850,384,1.94),(CH+.7,1010,372,1.22),(X2-C1,1020,364,1.24),(X2-C1,880,300,1.62),(LP,890,300,1.70),(12.6,1080,360,1.34)); q=shake(u,CH+.15,14,.7); f.cam=(f.cam[0]+q,f.cam[1]+q*.5,f.cam[2])
        f.b(s.B,0,0); dk>0 and f.b(s.N,0,0,a=dk,sh=0); f.b(s.moon,560,150,1.,d=.4,a=dk); strip(f,s.h2,0,740,.6); dk>0 and strip(f,s.nh2,0,740,.6,a=dk); m=tuple(lerp(1.,q,dk) for q in(.50,.44,.60)); f.b(s.tree,1240,768,1.05,mul=m); strip(f,s.h,0,776); dk>0 and strip(f,s.nh,0,776,a=dk)
        bk_=u<1.7 or u>6.75; wv=float(ss(.1,.45,u)*(1-ss(1.5,1.95,u)))
        if t<X2: s.R.walk(f,u,1120,792,1.02,54.,look=-1 if bk_ else 1,hands=((lerp(-34,-84,wv),lerp(52,14,wv)),(52,46)),grip=(0 if wv>.3 else 1,1),feel='calm' if u<6.75 else 'shock')      # "on my way back": he waves, and rides on; then he looks round
        f.b(s.tab,X+165,Y-54,1.2,sh=.4,mul=m); T=T_(X,Y-150*k-110*up,.03,k); H=T.to(3,-119,.02+.05*float(ss(2.2,2.7,u))); jr=(sin(u*43)*.02)*float(ss(BK,BK+.2,u)*(1-w)); H.r+=jr
        if u>CH-.9: g=float(ss(CH-.9,CH+.1,u)); f.b(s.hair,H.x,H.y,k*g,H.r+.10*sin(t*5),a=1.-w,sh=.3)
        dr=float(ss(2.35,2.55,u)); hb=lerp(0.,1.,float(ss(.2,.9,u)))        # the bowl: she lowers it, and lets it fall
        if w<1: s.W.draw(f,X,Y-110*up,k,t,1,lean=.03,nod=H.r-.03*.55-.012*sin((t+2.44)*1.3),hands=((lerp(lerp(58,30,hb),-40,dr),lerp(lerp(2,46,hb),64,dr)),(lerp(lerp(86,62,hb),70,dr),lerp(lerp(-6,34,hb),46,dr))),hold=(None,(CUP,0) if u<2.45 else None),grip=(0,1 if u<2.45 else 0),feel='warm' if u<2.35 else 'grit',blink=False,a=1-float(ss(.55,1.,w)))
        if u>=2.45:
            v=u-2.45; e=min(1.,v/.42); bx,by=X+62*k+30*e,Y-(150+98-36)*k; by=lerp(by,Y+2,e*e); f.b(CUP(1),bx,by,k,1.75*e,sh=.35,mul=m if dk>.1 else None)
            if 0<v-.40<.7: z=(v-.40)/.7; [f.b(s.milk,bx+(28+26*i)*z*(1 if i%2 else -.5),Y-6-60*sin(pi*min(1,z*1.2))*(.5+.25*i),.20*(1-z)+.08,i+z*2,a=(1-z),sh=.1) for i in range(5)]
        g=key(u,(BK,0.),(BK+.55,.26),(BK+1.0,.30),(BK+1.6,.72),(BK+1.95,.74),(BK+2.5,1.06),(BK+2.7,1.))      # in three pushes
        if g>0 and w<1: gy=lerp(.50,1.,min(1.,g)) if g<=1 else g; gy*=float(ss(0,.12,g)); p=H.at(lerp(0,6,min(1.,g))-14*g,lerp(-27,-36,min(1.,g))+36*gy); f.b(s.beak,*p,k,H.r,sx=g,sy=gy,sh=.35)      # broad from the first: her nose and her mouth turn into a crow's beak, and it grows longer
        if w>0:                          # and all of her follows: hair, claws, the red eye
            tk=sin(u*7.5)*float(ss(8.,8.2,u)*(1-ss(12.0,12.2,u))); re=.15+.30*float(ss(7.3,8.2,u))+.40*float(ss(10.2,10.8,u))+.10*sin(t*6); lr=lp/.8
            demon(f,H.x-8*k+250*lr*lr,H.y+66*k-70*sin(pi*min(1,lr*.7)),k*(1+.10*up),t,lerp(.03+.03*sin(t*4)*w,1.0,min(1,lr*1.3)),reach=re,steel=True,al=w,nod=lerp(H.r-.13-.07*sin(t*5.),-.10+.07*tk,up)-.60*min(1,lr*1.3))
        for i in range(26):              # black smoke whirls up round her from the ground, while the last of the woman goes
            q=(u-CH+.20-.012*i)/.95; z=i*2.4+q*4.2
            if 0<q<1: up_=(i/26+.55*q); rd=(120+30*(i%3))*(1-.45*up_)*(.55+.75*q); f.b(s.smk[i%3],H.x+4+rd*cos(z),Y+10-430*up_+26*sin(z),(1.45-.10*(i%4))*sin(pi*min(1.,.20+.80*q)),.35*sin(z),sy=.85,a=min(1,(1-q)*2.6),sh=.12)
        return mixL(DAYL,(900,400,760,1.18,.46,(1.06,.94,1.04)),dk)
    def spur(s,f,t):                    # he sees her, and rides for his life
        u=t-X1; off=200*u+350*u*u if u<1 else 550+900*(u-1); f.cam=cams(u,(0,930,400,1.34),(X2-X1,1130,400,1.56)); f.b(s.N,0,0); f.b(s.moon,560-.05*off,150,1.,d=.25); strip(f,s.nh2,off*.35,740,.6); m=(.50,.44,.60)
        f.b(s.tree,860-off,768,1.05,mul=m); strip(f,s.nh,off,776); 440-off>-500 and demon(f,440-off,800-276*1.5,1.5,t,.03*sin(t*4),reach=.45+.1*sin(t*6),steel=True,nod=-.10+.07*sin(u*7.5))
        x=1010+170*float(ss(0,2.2,u)); dust(f,x-60,806,t,1.1,'#7a4a5a'); s.ride(f,x,640,t,1.28,look=-1,feel='shock',nod=.02); s.edge(f,s.gn,(1900-1.6*off%2900,940,1.1,1)); return (900,400,760,1.18,.46,(1.06,.94,1.04))
    def land(s,f,t,v,sky=0.,arc=None):      # sky: how much of it is day; arc: days gone by, the moon stands highest at 0, 1, 2...
        f.b(s.N,0,0); sky>0 and f.b(s.B,0,0,a=sky,sh=0); stars(f,t,3,26,380,.8*(1-sky))
        if arc is None: f.b(s.moon,690,170,1.,d=.25)
        else:
            for sp,z in((s.moon,(arc+.5)%1-.5),(s.sun,arc%1-.5)):
                if abs(z)<.42: f.b(sp,690+1900*z,170+3300*z*z,1.,z*3,d=.25)
        for a_,b_,y,sp in((s.nh2,s.h2,744,.35),(s.nh,s.h,786,1.)): strip(f,a_,t*v*sp,y,*((.6,) if sp<1 else ())); sky>0 and strip(f,b_,t*v*sp,y,*((.6,) if sp<1 else ()),a=sky)
    def ride(s,f,x,y,t,k,flip=1,dx=0.,**kw):
        X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; kw={**dict(back=s.R.back,wear=s.R.wear,feel='grit',hands=((44,38),(66,34))),**kw}; kw['back']=(cloak(t,NAVY,1.,back=flip<0),)+tuple(kw['back']); s.R.S.draw(f,X+dx*q,Y,q,t,flip,h=0,ride=True,lean=(.20+.05*sin(a+3.3)),feet=((40,108),(0,0)),frot=(-.1,0),**kw)
    # forty-nine days: the sun and the moon run over them
    def chase(s,f,t):
        u=t-C2; f.cam=cams(u,(0,960,450,1.02),(3.4,965,448,1.05),(5.6,1010,440,1.20)); c=3*float(ss(-.2,3.8,u)) if u<3.8 else 3.; q=float(ss(.16,.40,.5-abs(c%1-.5)))
        s.land(f,t,900,sky=q,arc=c); x=1290+14*sin(u*1.7); y=610; dust(f,x-60,796,t,1.,'#7a4a5a'); s.ride(f,x,y,t,1.12,nod=-.05)
        near_=float(ss(.3,5.3,u)); demon(f,lerp(330,700,near_)+10*sin(u*5),545+16*sin(u*3.1),1.02,t,1.02+.05*sin(u*4),reach=.7+.3*sin(u*7),nod=-.84,steel=True); s.edge(f,s.gn,(1920-(t*2600)%2700,940,1.1,1)); return mixL((1000,430,860,1.18,.50,(1.08,.94,1.02)),DAYL,q)
    # the yellow sword
    def cut(s,f,t):
        u=t-C3; hit=1.42; z=float(ss(hit-.05,hit+.05,u)); f.cam=cams(u,(0,900,400,1.42),(1.2,880,400,1.55),(2.6,900,410,1.42)); c0=f.cam; f.cam=(c0[0]+shake(u,hit,12,.5),c0[1],c0[2]); s.land(f,t,900); x=1200; y=640; k=1.42; dust(f,x-60,820,t,1.,'#7a4a5a')
        bk=float(ss(.15,.65,u)); sw=key(u,(.5,0.),(1.15,1.),(hit+.08,2.),(1.9,2.0)); a1=lerp(-.5,-2.0,min(sw,1.)); h_=(lerp(40,24,min(sw,1)),lerp(20,-86,min(sw,1))) if sw<=1 else (lerp(24,86,sw-1),lerp(-86,10,sw-1)); rr=lerp(.3,-.55,min(sw,1)) if sw<=1 else lerp(-.55,1.95,sw-1)
        s.ride(f,x,y,t,k,-1,-46*bk-10,hands=((-30,44),h_),hold=(None,(YSWORD,rr)),back=(s.R.back[0],),feel='grit',nod=.04)
        away=max(0.,u-hit); wx=lerp(500,616,float(ss(0,hit,u)))-(120*away+150*away*away); wy=575+10*sin(min(u,hit)*4)+190*away*away
        X,Y,r=demon(f,wx,wy,1.16,t if u<hit else t*1.6,1.0-.95*float(ss(0,.8,away)),reach=.9 if u<hit else .9-1.3*float(ss(0,.4,away)),nod=-.82+.30*float(ss(0,.5,away)),steel=True,cut=u>=hit)
        if u<hit: s.tip=(X,Y,r)
        X,Y,r=getattr(s,'tip',(735,462,.2))
        if u>=hit: f.b(beakend(),X+60*away,Y-620*away+980*away*away,1.35,r+7*away,sh=.4,mul=(1.35,1.32,1.35))      # it spins away
        if 0<away<.16: f.b(mk('e3fl',320,320,160,160,lambda c:c.fill(cr([(cos(q)*(150 if i%2 else 34),sin(q)*(150 if i%2 else 34)) for i,q in enumerate(np.arange(0,2*pi,pi/8))],n=2),'#fff3c0',h=2,r=6)),X,Y,.9+away*4,away*3,1-away/.16,sh=0)
        return (900,420,860,1.18,.50,(1.08,.94,1.02))
    def off(s,f,t):                     # she falls, and stays behind; he rides on, the sword shines
        u=t-C4; f.cam=cams(u,(0,960,440,1.10),(2.1,960,430,1.02)); s.land(f,t,760); x=lerp(1060,1350,u/2.05); hit=.46; e=min(1.,u/hit); r_=700*max(0.,u-hit); X=500-60*u-r_
        X>-500 and demon(f,X,lerp(600,770,e*e),.80,t*1.3 if u<hit else 0.,lerp(-.5,-1.45,e),reach=-.4,nod=lerp(.45,.15,e),steel=True,cut=True); burst(f,X+10,800,(u-hit)/.8,1.1,9,'#7a4a5a')
        dust(f,x-60,790,t,.9,'#7a4a5a'); s.ride(f,x,620,t,1.,hands=((34,40),(56,-40)),hold=(None,(YSWORD,.35+.05*sin(t*6))),back=(s.R.back[0],),nod=-.03,feel='calm'); return (1000,430,860,1.18,.50,(1.08,.94,1.02))
    def pic(s,f,t): return (s.road if t<C1 else s.spur if X1<=t<X2 else s.turn if t<C2 else s.chase if t<C3 else s.cut if t<C4 else s.off)(f,t)
if __name__=='__main__': main(Scene)
