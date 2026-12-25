# Jangar, e3: the lovely woman on the road and her beak of black steel (Ovla, 1908: he doesn't dismount; for forty-nine days she runs behind him;
# then he slides back onto the horse's rump and cuts the beak off with Khongor's yellow sword).
from stage import *; from e2 import AX,SW,DG
VO=(('e3a',.5),('e3b',5.35),('e3c',8.6),('e3d',11.0)); C1,C2,C3,C4=4.75,8.25,10.75,13.35
FEEL['witch']=(1,False,dict(eye='glare',iris='#c21a12',brow='angry',by=-58,blush=.1)); FEEL['witchcut']=(3,False,dict(eye='glare',iris='#c21a12',brow='sad',by=-60,blush=.1))
def beakp(part):                        # the beak of black steel: whole, its end, its stump
    def go(c):
        U=[(-16,-10),(0,-20),(46,-19),(110,-9),(176,12),(118,8),(40,5),(-14,4)]; L_=[(-14,4),(40,7),(100,11),(150,17),(92,22),(30,19),(-10,14)]
        if part=='end': U=[(62,-18),(110,-9),(176,12),(118,8),(70,6),(76,-6)]; L_=[(72,9),(100,11),(150,17),(92,22),(66,21)]
        if part=='stump': U=[(-16,-10),(0,-20),(46,-19),(60,-17),(72,-6),(64,6),(40,5),(-14,4)]; L_=[(-14,4),(40,7),(66,9),(60,20),(30,19),(-10,14)]
        c.fill(np.array(L_,float) if part!='whole' else cr(L_),'#23202e',GREY,2.4,h=6,r=8,tex='silk',gloss=1.); c.fill(np.array(U,float) if part!='whole' else cr(U),'#3a3648',GREY,2.8,h=9,r=11,tex='silk',gloss=1.)
        if part!='end': c.cord([(4,-12),(16,-13)],2.4,INK,tw=False)
    return held('beak'+part,240,80,40,40,go)
BEAK={k:beakp(k) for k in('whole','end','stump')}
class Rider:                            # Sanal on his roan, with his friends' weapons
    def __init__(s,n='sanal',coat='roan',cloth=NAVY):
        import bearer as b; o=(b.M_,b.DK,b.MANE,b.CD,b.NAVY,b.pc); s.S=P(n)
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
        s.S.draw(f,X,Y,k,t,1,h=0,ride=True,feet=((46,112),(0,0)),frot=(-.1,0),hands=h,**kw)
def floor(u): return int(np.floor(u))
def gal(f,G,x,y,t,k,ph=0.):             # a baked galloping horse with a saddle; back: where its rider sits, and how the back tilts
    n=len(G); i=int(t*60+ph)%n; f.b(G[i],x,y,k); a=i/n*2*pi; return x-4*.9*k,y+(-58+9*sin(a+2.1))*.9*k,.055*sin(a+.6),a
class Scene(Film_):
    DUR=15.4; CUTS=(C1,C2,C3)
    CAPS=(('Замд нь үзэсгэлэнт бүсгүй\nидээ ундаа барив.',.5,C1),('Гэтэл тэр хар ган хошуутай\nшулам байжээ.',5.35,C2),('Морийг нь гүйцэх шахахад',8.6,C3),('Хонгорын сэлэм\nхошууг нь тас цавчив.',11.0,14.6))
    def make(s):
        s.B=bg('#6a4a8a','#f0b078',key='e3a',y0=0,y1=780); s.N=bg('#1c1030','#8a2c3c',key='e3b',y0=0,y1=800); s.h=hills('#6a4a5a','#e0a070',36,5,n=2); s.h2=hills('#8a6a8a','#d9a890',100,8); s.nh=hills('#1c1020','#7a3040',36,5,n=2); s.nh2=hills('#3a1a34','#8a3a4a',110,8)
        s.R=Rider(); s.W=P('girl',long=True); s.gr=cine.near('grass','#2a1a34'); s.gn=cine.near('grass','#120812'); s.tree=tree('#8a5a7a',YEL); s.moon=moonp(70); s.tab=mk('e3tab',240,120,120,40,lambda c:([c.fill(limb([(x,20),(x*1.1,66)],[8,7]),BRWN,GOLD,3,h=5,r=7) for x in(-70,70)],c.fill(limb([(-88,16),(88,16)],[13,13]),RED,GOLD,4,h=8,r=12),[c.fill(circ(x,-6-8*(x==0),16,13),q,GOLD,2.6,h=7,r=9,tex='silk') for x,q in((-46,'#f7f1e4'),(-14,'#e8b34a'),(0,'#f7f1e4'),(18,'#e8b34a'),(50,'#f7f1e4'))]),1.)
        s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.robe=[mk(f'e3robe{i}',520,260,60,120,s.trail(i/12*2*pi),1.) for i in range(12)]
    def trail(s,a):                     # her robe streaming behind her
        def go(c):
            for dy,l,col in((24,330,'#a8761e'),(-20,370,'#c8941e'),(4,410,YEL)):
                u=np.linspace(0,1,9); top=[(l*q,dy-34*(1-q*.5)+16*q*sin(a+q*5+dy)) for q in u]; bot=[(l*q*.97,dy+34*(1-q*.75)+16*q*sin(a+q*5+dy)) for q in u]; c.fill(np.array(top+bot[::-1]),col,DRED,4.5,h=8,r=16,tex='silk')
        return go
    # on the road
    def road(s,f,t):
        f.cam=cams(t,(0,1000,480,1.16),(C1,1060,470,1.28)); f.b(s.B,0,0); strip(f,s.h2,t*4,740,.6); f.b(s.tree,1690,770,1.15); strip(f,s.h,0,776)
        X=1370; Y=800; lift=float(ss(.9,1.6,t)); tn=float(ss(3.2,3.6,t)); f.b(s.tab,X+150,Y-52,1.2,sh=.4)
        s.W.draw(f,X,Y,1.32,t,-1,nod=.05*lift-.03*tn,lean=.05*lift,hands=((lerp(24,58,lift),lerp(24,2,lift)),(lerp(50,86,lift),lerp(24,-6,lift))),hold=(None,(CUP,0)),grip=(0,1),feel='warm' if t<3.9 else 'calm')
        no=float(ss(2.3,2.8,t)); s.R.walk(f,t,480,Y+30,1.22,84.,nod=.06*float(ss(.8,1.4,t)),hands=((lerp(-34,60,no),lerp(52,-6,no)),(52,46)),grip=(0 if no>.3 else 1,1),palm=(lerp(0,-2.4,no) if no>.02 else None,None),feel='calm'); s.edge(f,s.gr,(60,930,1.1,1),(1880,935,1.,-1)); return DAYL
    # her sleeve goes up before her face, and comes down
    def turn(s,f,t):
        u=t-C1; dk=float(ss(1.2,2.0,u)); f.cam=cams(u,(0,960,360,1.75),(3.4,985,352,2.05)); f.b(s.B,0,0); strip(f,s.h2,0,740,.6)
        if dk>0: f.b(s.N,0,0,a=dk,sh=0); f.b(s.moon,600,170,1.,d=.4,a=dk); strip(f,s.nh2,0,740,.6,a=dk)
        up=float(ss(.15,.75,u))*(1-float(ss(1.2,1.55,u))); w=u>1.0; hx,hy=lerp(-30,16,up),lerp(50,-70,up)
        o=s.W.draw(f,900,800,1.7,t,1,nod=.05-.10*up+(.10+.03*sin(u*9))*float(ss(1.6,2.,u)),lean=.03+.05*dk,hands=((lerp(-34,34,up),lerp(50,-60,up)),(40,44)),feel='witch' if w else 'warm',grip=(0,0),blink=False)
        if w: g=float(ss(1.05,1.5,u)); X,Y=on(o,'head',12,-26); f.b(BEAK['whole'](1),X,Y,1.7*(.25+.75*g),.03+.06*sin(u*9)*float(ss(1.8,2.,u)),sh=.4)
        B=o['B']; S_=B.at(-27,-98); to=B.at(hx+14*up,hy-98+4) ; k=1.7
        if up>.01:                      # the sleeve, wide, over everything
            sl=getattr(s,'sl',None) or mk('e3sl',200,170,30,40,lambda c:(c.fill(cr([(-6,-22),(80,-26),(150,-18),(150,110),(96,96),(40,40),(-12,20)]),YEL,DRED,4.5,h=11,r=22,tex='silk'),pattern(c,'flower',20,140,6,80,DRED)),1.5); s.sl=sl; f.b(sl,S_[0]+lerp(-20,-6,up),S_[1]+lerp(150,-104,up),k,lerp(.9,-.02,up),sh=.4,a=min(1,up*2.4))
        return mixL(DUSK,(960,400,760,1.18,.48,(1.08,.95,1.)),ss(1.15,2.0,u))
    def fly(s,f,x,y,k,t,lean=1.02,part='whole',feel='witch',reach=1.,nod=0.,rot=0.):      # she flies after him
        o0=T_(x,y,rot,k); f.b(s.robe[int(t*14)%12],*o0.at(0,-4),k*.95,pi+rot+.10,sh=.35)
        o=s.W.draw(f,x,y,k,t,1,h=0,legs=False,ride=True,lean=lean+rot,nod=nod-.62,hands=((lerp(40,46,reach),-44-22*reach),(74,-52-22*reach)),grip=(0,0),side=(1,-1),feel=feel,blink=False); X,Y=on(o,'head',12,-26); r=o['head'].r+.02
        f.b(BEAK[part](1),X,Y,k,r,sh=.4); return o,(X,Y,r)
    def land(s,f,t,v): f.b(s.N,0,0); f.b(s.moon,690,170,1.,d=.25); stars(f,t,3,26,380,.8); strip(f,s.nh2,t*v*.35,744,.6); strip(f,s.nh,t*v,786)
    def ride(s,f,x,y,t,k,flip=1,dx=0.,**kw):
        X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; s.R.S.draw(f,X+dx*q,Y,q,t,flip,h=0,ride=True,lean=(.20+.05*sin(a+3.3)),feet=((40,108),(0,0)),frot=(-.1,0),**{**dict(back=s.R.back,wear=s.R.wear,feel='grit',hands=((44,38),(66,34))),**kw})
    def chase(s,f,t):
        u=t-C2; f.cam=cams(u,(0,960,450,1.02),(2.5,1010,440,1.20)); s.land(f,t,900); x=1290+14*sin(u*1.7); y=610; dust(f,x-60,796,t,1.,'#7a4a5a'); s.ride(f,x,y,t,1.12,nod=-.05)
        near_=float(ss(0,2.4,u)); s.fly(f,lerp(470,770,near_)+10*sin(u*5),565+16*sin(u*3.1),1.15,t); s.edge(f,s.gn,(1920-(t*2600)%2700,940,1.1,1)); return (1000,430,860,1.18,.50,(1.08,.94,1.02))
    # the yellow sword
    def cut(s,f,t):
        u=t-C3; hit=1.42; z=float(ss(hit-.05,hit+.05,u)); f.cam=cams(u,(0,900,400,1.42),(1.2,880,400,1.55),(2.6,900,410,1.42)); c0=f.cam; f.cam=(c0[0]+shake(u,hit,12,.5),c0[1],c0[2]); s.land(f,t,900); x=1200; y=640; k=1.42; dust(f,x-60,820,t,1.,'#7a4a5a')
        bk=float(ss(.15,.65,u)); sw=key(u,(.5,0.),(1.15,1.),(hit+.08,2.),(1.9,2.0)); a1=lerp(-.5,-2.0,min(sw,1.)); h_=(lerp(40,24,min(sw,1)),lerp(20,-86,min(sw,1))) if sw<=1 else (lerp(24,86,sw-1),lerp(-86,10,sw-1)); rr=lerp(.3,-.55,min(sw,1)) if sw<=1 else lerp(-.55,1.95,sw-1)
        s.ride(f,x,y,t,k,-1,-46*bk-10,hands=((-30,44),h_),hold=(None,(YSWORD,rr)),back=(s.R.back[0],),feel='grit',nod=.04)
        away=max(0.,u-hit); wx=lerp(520,632,float(ss(0,hit,u)))-(420*away+260*away*away); wy=560+10*sin(u*4)+240*away*away
        o,(X,Y,r)=s.fly(f,wx,wy,1.42,t,part='whole' if u<hit else 'stump',feel='witch' if u<hit else 'witchcut',rot=-.55*float(ss(0,.8,away)),nod=.0-.25*z)
        if u>=hit: f.b(BEAK['end'](1),738+110*away,522-420*away+900*away*away,1.42,.3+8*away,sh=.4)
        if 0<away<.16: f.b(mk('e3fl',320,320,160,160,lambda c:c.fill(cr([(cos(q)*(150 if i%2 else 34),sin(q)*(150 if i%2 else 34)) for i,q in enumerate(np.arange(0,2*pi,pi/8))],n=2),'#fff3c0',h=2,r=6)),842,536,.9+away*4,away*3,1-away/.16,sh=0)
        return (900,420,860,1.18,.50,(1.08,.94,1.02))
    def off(s,f,t):                     # he rides on, and wipes nothing: the sword shines
        u=t-C4; f.cam=cams(u,(0,960,440,1.10),(2.1,960,430,1.02)); s.land(f,t,760); x=lerp(760,1180,u/2.05); dust(f,x-60,790,t,.9,'#7a4a5a'); s.ride(f,x,620,t,1.,hands=((34,40),(56,-40)),hold=(None,(YSWORD,.35+.05*sin(t*6))),back=(s.R.back[0],),nod=-.03,feel='calm'); return (1000,430,860,1.18,.50,(1.08,.94,1.02))
    def pic(s,f,t): return (s.road if t<C1 else s.turn if t<C2 else s.chase if t<C3 else s.cut if t<C4 else s.off)(f,t)
if __name__=='__main__': main(Scene)
