# Jangar, e4: out of the khan's hall with his friends' weapons, the banner, the black horses (Ovla, 1908: ten thousand warriors rush at him from
# every side; he draws Gumbe's dagger, breaks out through fourteen doors, tears the black-motley banner, and drives off eighty thousand black horses).
from stage import *; from e2 import AX,SW,DG; from e3 import Rider,gal; from e6 import spearsp
A0=3.2                                  # he arrives; then the clock starts at 0 again
VO=(('e4a',A0+.5),('e4b',A0+3.5),('e4c',A0+9.25),('e4d',A0+12.25)); C0,C1,C2=2.9,5.7,9.0      # C0: the khan chooses; after it the clock starts once more
N4=1.15                                 # a cut inside the first shot, from the khan's face to the hall
def tread(t,*feet,d=.30):               # each foot: where it stands, and when it goes where; returns places, lifts and the middle
    o=[]
    for F in feet:
        x=F[0]; up=0.
        for a,b in F[1:]: e=float(ss(a,a+d,t)); x=lerp(x,b,e); up=max(up,sin(pi*e) if 0<e<1 else 0.)
        o.append((x,up))
    return o,(o[0][0]+o[1][0])/2
class Scene(Film_):
    DUR=A0+17.5; CUTS=(A0,A0+C0,A0+C0+C1,A0+C0+C2)
    CAPS=(('Хаан дайныг сонгов.',A0+.5,A0+C0),('Нөхдийнхөө зэвсгээр хааны\nордноос тулалдан гарч,',A0+C0+.6,A0+C0+C1),('тугийг нь урж аваад,',A0+C0+6.35,A0+C0+C2),('наян мянган хар адууг нь\nхөөгөөд одов.',A0+C0+9.35,A0+17.))
    def make(s):
        s.H=hall('e4','#3a2430','#8a5a34'); s.foe=Foes(); s.zan=P('foekhan'); s.zanC=P('foekhan',q=4.); s.th=throne(1.); s.S=P('sanal'); s.R=Rider(); s.dr=cine.near('drape','#14080e'); s.gr=cine.near('grass','#1a0c14'); s.gg=cine.near('grass','#5a3a12')
        s.B=bg('#2a1228','#b8482c',key='e1a',y0=0,y1=780); s.h=hills('#2c1420','#a8502c',40,5,n=2); s.pal=palace(.9,('#3a2430','#8a4a2a','#5a2a30','#a8683a'),'zan9',4,dark=True); s.fl=flags(MOTLEY,l=560,w=300,h=180,tag='big'); s.sp=spearsp()
        s.pole=mk('e4pole',90,640,45,600,lambda c:(c.cord([(0,0),(0,-560)],9,BRWN,tw=False),c.fill(circ(0,-570,11),GOLD,INK,2.6,h=7,r=9,tex='silk',gloss=1.),c.fill(np.array([(0,-552),(-22,-548),(-14,-520),(-26,-500),(-10,-470),(-20,-440),(-6,-410),(-14,-384),(0,-374)],float),'#17151d',GOLD,3,h=4,r=6,tex='silk')))
        s.cl=[mk(f'e4cl{i}',400,300,340,110,lambda c,i=i:banner(c,-60,MOTLEY,2*pi*i/16,300,170)) for i in range(16)]
        s.door=mk('e4door',420,760,210,700,lambda c:(c.fill(np.array([(-190,0),(-190,-520),(-120,-640),(0,-690),(120,-640),(190,-520),(190,0)],float),'#8a5a2a',GOLD,7,h=14,r=26),c.fill(np.array([(-140,0),(-140,-490),(-84,-580),(0,-616),(84,-580),(140,-490),(140,0)],float),'#e8783a','#5a1a14',5,h=3,r=8,tex='silk')))
        s.leaf=mk('e4leaf',170,640,8,600,lambda c:(c.fill(np.array([(0,0),(0,-600),(70,-572),(140,-490),(140,0)],float),'#5a2a22',GOLD,5,h=10,r=16),[c.fill(circ(x,y,9),GOLD,h=6,r=7,tex='silk',gloss=.9) for x in(34,104) for y in range(-450,-20,84)]))
        s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.herd=[gallop('black',None,k=.9,tag='h')]; s.B2=bg('#c8862a','#f4d890',key='e4g',y0=0,y1=780); s.g1=hills('#c89a4a','#8a5a1a',60,9); s.g2=hills('#a8762e','#6a4414',34,5,n=2); s.sun=sunp(RED,GOLD,120)
        def dais(c):                     # three steps up to his throne
            for i,(w,y) in enumerate(((400,0),(330,-50),(262,-100))): c.fill(np.array([(-w,y),(-w,y-50),(w,y-50),(w,y)],float),('#6a3a24','#7a4428','#8a4e2c')[i],GOLD,5,h=10,r=16)
            c.fill(np.array([(-150,0),(-118,-150),(118,-150),(150,0)],float),'#7a1a20',GOLD,4,h=5,r=14)
        s.dais=mk('e4dais',860,190,430,170,dais)
        s.fsh=mk('e3fl',320,320,160,160,lambda c:c.fill(cr([(cos(q)*(150 if i%2 else 34),sin(q)*(150 if i%2 else 34)) for i,q in enumerate(np.arange(0,2*pi,pi/8))],n=2),'#fff3c0',h=2,r=6))
    def come(s,f,t):                    # alone, at a walk, up to the black banner, between the spears of the khan's men
        f.cam=cams(t,(0,900,440,1.02),(A0,1010,430,1.13)); f.b(s.B,0,0); f.b(s.sp,-60,742,.95,d=.62,sh=0); f.b(s.sp,980,748,.95,d=.62,sh=0); f.b(s.pal,1540,786,1.,d=.8); strip(f,s.h,0,786); f.b(s.fl(t),1105,800,1.05,sh=.4); x=430+74*t
        for i in range(8): X=330+i*118+(i>5)*330; s.foe.v(i).draw(f,X,778-6*(i%2),.92,t+i,1 if X<x else -1,h=148,nod=.03*sin(t*1.3+i),hands=((-46,40),(50,14)),hold=(None,(SPEAR,.03*(1 if i%2 else -1))),feel='grit',mul=(.80,.72,.80),tw=max(.14,min(1.,abs(X-x)/34)))      # they turn to look after him
        s.R.walk(f,t,430,822,1.02,74.,feel='calm',nod=-.02,back=(cloak(t,wind=.35),)+tuple(s.R.back))
        for i,(X,F) in enumerate(((150,1),(1790,-1))): s.foe.v(i+1).draw(f,X,1010,1.75,t+i,F,h=148,hands=((-46,40),(52,10)),hold=(None,(SPEAR,.05)),mul=(.26,.20,.30))
        s.edge(f,s.gr,(120,935,1.,1),(1850,935,.9,-1)); return DUSK
    def refuse(s,f,t):                # Jangar's word has been said; the khan gets up from his throne, and points
        near=t<N4; f.cam=cams(t,(0,462,452,2.75),(N4,452,446,3.05),(N4,900,455,1.12),(2.0,870,450,1.18),(2.9,850,445,1.26)); f.b(s.H,0,0); f.b(s.th,420,748,1.45,mul=(.80,.62,.72)); up=float(ss(N4-.05,1.6,t)); pt=float(ss(1.5,1.75,t)); lw=float(ss(1.8,2.2,t)); f.cam=(f.cam[0]+shake(t,1.75,5,.4),)+tuple(f.cam[1:])
        if near:                        # his face alone: he hears it out, shuts his eyes, and has chosen
            s.zanC.draw(f,430,748,1.5,t,1,h=60,lean=.02+.04*float(ss(.6,1.,t)),nod=.09-.13*float(ss(.55,.95,t)),hands=((-44,56),(60,60)),grip=(1,1),feel='calm' if t<.42 else 'shut' if t<.62 else 'grit',blink=False); return (900,400,760,1.16,.48,(1.08,.95,.86))
        for i,(x,y,k) in enumerate(((1330,770,1.10),(1500,784,1.16),(1680,776,1.12))): s.foe.v(i+1).draw(f,x-40*lw,y,k,t+i,-1,h=147,lean=.12*lw,hands=((lerp(-46,10,lw),lerp(30,22,lw)),(lerp(52,62,lw),lerp(20,8,lw))),hold=(None,(SPEAR,lerp(.03,1.66,lw))),feel='calm' if lw<.4 else 'grit')
        s.S.draw(f,1010,812,1.36,t,-1,h=150,nod=-.05,lean=-.03-.04*lw,hands=REST,grip=(0 if lw<.5 else 1,)*2,feel='calm' if t<1.9 else 'grit',back=(cloak(t,wind=.25),)+tuple(s.R.back),wear=s.R.wear)
        s.zan.draw(f,430+70*up,lerp(748,800,up),1.5,t,1,h=lerp(60,150,up),lean=.02+.14*pt,nod=.02-.04*pt+.03*sin(t*17)*pt,hands=((-44,56),(lerp(60,104,pt),lerp(60,-30,pt)+3*sin(t*13)*pt)),grip=(1,1),feel='shock' if pt>.5 and int(t*5)%2==0 else 'grit',blink=False)
        s.edge(f,s.dr,(-90,470,1.,1),(2010,470,1.,-1)); return (900,420,900,1.18,.50,(1.08,.97,.88))
    def bad(s,f,t,x,y,k,F,th,v=(620,560),spin=2.4,come=0.,seed=0):       # one of the khan's men: he comes at him, and flies away when he is struck
        if t<th:
            q=float(ss(th-.75-come,th-.1,t)); u=t*2.2+seed; X=x+F*(-150*(1-q)); o=s.foe.v(seed).draw(f,X,y,k,t+seed,F,h=146-4*abs(sin(u*2)),lean=.10+.08*q,feet=((-30,-9*max(0,sin(u*2))*(1-q)),(30,-9*max(0,-sin(u*2))*(1-q))),hands=((10,22),(62,8)),hold=((None,None) if seed%2 else ((SPEAR,1.62),None)),feel='grit'); return
        u=t-th
        if u>1.5: return
        s.foe.v(seed).draw(f,x-F*v[0]*u,y-v[1]*u+620*u*u,k,t,F,h=130,lean=-spin*u-.3,nod=-.2,feel='shock',feet=((-20,-10),(66,-46)),frot=(-.4,-.7),hands=((-70,-70),(86,-80)),grip=(0,0),blink=False)
    def fight(s,f,t):
        f.cam=cams(t,(0,765,440,1.34),(1.1,795,442,1.31),(3.2,1010,452,1.22),(5.0,1330,455,1.30)); c0=f.cam; H_1,H_2,H_3=1.35,2.55,4.05; sk=shake(t,H_1,8,.4)+shake(t,H_2,9,.4)+shake(t,H_3,18,.6); f.cam=(c0[0]+sk,c0[1]+sk*.4,c0[2]); f.b(s.H,0,0); f.b(s.door,1640,744,1.)
        op=float(ss(H_3+.02,H_3+.40,t)); 
        for q in(-1,1): f.b(s.leaf,1640+q*140,744,1.,0,sx=-q*lerp(1.,.16,op),sh=.3)
        k=1.3; Y=800; f.b(s.dais,330,752,1.); f.b(s.th,318,606,1.18,mul=(.80,.62,.72))
        s.zan.draw(f,338,604,1.20,t,1,h=150,lean=.10+.03*sin(t*7),nod=.05*sin(t*11),hands=((-44,56),(106,-24+12*sin(t*8))),feel='shock' if int(t*4)%2 else 'grit',blink=False)      # on the step of his throne, over all their heads: "Take him!"
        for i,(x,F,th) in enumerate(((430,1,9),(1230,-1,H_3+.05),(1440,-1,H_3+.10))): s.bad(f,t if th<9 else min(t,8),x+(0 if th<9 else 90*float(ss(2.6,5.,t))),760,1.12,F,th,(500,640),2.,seed=i+3)
        (A,B_),m=tread(t,(724,(2.75,860),(3.35,1080),(4.35,1290),(4.95,1540)),(796,(.95,850),(1.7,800),(3.05,980),(3.65,1190),(4.65,1430),(5.25,1680)))
        # the strokes: dagger to the right, sword to the left, axe to the right with both hands
        F=1 if t<1.75 or t>=2.85 else -1; w=1 if t<1.75 else 2 if t<2.95 else 3
        c1=key(t,(.55,0),(1.05,1),(H_1,2),(1.6,2)); c2=key(t,(1.75,0),(2.2,1),(H_2,2),(2.8,2)); c3=key(t,(2.95,0),(3.6,1),(H_3,2),(4.6,2.0),(5.2,2.2))
        path=lambda c,a,b,d:(a[0]+(b[0]-a[0])*c,a[1]+(b[1]-a[1])*c,a[2]+(b[2]-a[2])*c) if c<=1 else (b[0]+(d[0]-b[0])*(c-1),b[1]+(d[1]-b[1])*(c-1),b[2]+(d[2]-b[2])*(c-1))
        if w==1: x,y,r=path(c1,(20,96,.4),(-30,20,.2),(100,-6,1.5)); hd=(((x,y),(-20,40)),(1,1),((DAGGER,r) if t>.55 else None,None)); ln=key(t,(.6,.04),(1.05,-.10),(H_1,.26),(1.7,.10))
        elif w==2: x,y,r=path(c2,(-34,80,.3),(-60,-70,-.7),(98,20,1.9)); hd=(((x,y),(40,44)),(1,1),((YSWORD,r),None)); ln=key(t,(1.75,.0),(2.2,-.16),(H_2,.26),(2.85,.12))
        else: x,y,r=path(c3,(-40,-20,-.5),(-44,-84,-.9),(92,24,1.75)); hd=(((x,y),(x+24*sin(r)*.6+6,y-24*cos(r))),(1,1),((AXE,r),None)); ln=key(t,(2.95,.05),(3.6,-.20),(H_3,.34),(4.7,.18))
        wear=((SDAG,*DG),) if w>1 or t<=.55 else (); back=(((lambda q:AXE(-q),*AX),) if w<3 else ())+(((YSWORD,*SW),) if w!=2 else ())
        rel=[((q-m)/k*F,-26*u) for q,u in(A,B_)]; rel=rel if F>0 else rel
        s.S.draw(f,m,Y,k,t,F,h=142+4*max(A[1],B_[1]),lean=ln,nod=-.05,feet=rel,frot=(-.25*A[1],-.25*B_[1]),hands=hd[0],grip=hd[1],hold=hd[2],side=(-1,1),back=(cloak(t,wind=.7),)+back,wear=wear,feel='grit',blink=False,knee=(1,1),tw=turnw(t,1.75,2.85))
        for i,(x,F2,th,v) in enumerate(((960,-1,H_1,(700,520)),(560,1,H_2,(640,600)),(470,1,H_2+.06,(700,480)),(1330,-1,H_3,(760,520)))): s.bad(f,t,x,812+6*i,1.3,F2,th,v,2.4,seed=i)
        for h_,x,y in((H_1,930,560),(H_2,610,560),(H_3,1290,560)):
            a=t-h_
            if 0<a<.15: f.b(s.fsh,x,y,.8+a*4,a*3,1-a/.15,sh=0)
        s.edge(f,s.dr,(2010,470,1.,-1)); return (1000,430,900,1.18,.50,(1.08,.97,.88))
    def cloth(s,f,t,B,h,k):              # the banner in his hand, streaming behind him
        p=B.at(-34,-98); w=B.at(h[0],h[1]-98); _,w=ik(p,w,56*B.k,56*B.k,-1); f.b(s.cl[int(t*13)%16],w[0]+10*k,w[1]-14*k,k,.04+.08*sin(t*5),sh=.4)
    def steal(s,f,t):
        u=t-C1; f.cam=cams(u,(0,960,440,1.06),(1.5,1000,420,1.12),(3.3,1120,430,1.04)); f.b(s.B,0,0); f.b(s.pal,470,760,1.,d=.7); strip(f,s.h,0,786)
        gx=1.72; x=lerp(-160,2300,(u+.15)/3.45); PX=-160+2460*(gx+.15)/3.45+70; y=636; k=1.24
        for i in range(6): s.foe.v(i).draw(f,-260-i*120+u*250+(i%2)*40,770+12*(i%3),.95,t+i,1,h=142+6*abs(sin(u*7.8+i)),lean=.22,feet=((-34*sin(u*7.8+i),-14*max(0,cos(u*7.8+i))),(34*sin(u*7.8+i),-14*max(0,-cos(u*7.8+i)))),hold=(None,(SPEAR,.3)),hands=((-30,30),(56,-30)),feel='shock' if u>gx+.2 else 'grit')
        if u<gx: f.b(s.fl(t),PX,806,1.,sh=.4)
        else: f.b(s.pole,PX,806,1.,.05*sin((u-gx)*14)*exp(-(u-gx)*2.2),sh=.4)
        X,Y,r,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; rch=float(ss(gx-.7,gx-.15,u)); hold_=u>=gx; dn=float(ss(gx+.1,gx+.65,u)); up=(lerp(40,-4,rch),lerp(38,-104,rch)) if not hold_ else (lerp(-4,-84,dn),lerp(-104,6,dn)+4*sin(t*9)); ln=.20+.05*sin(a+3.3)
        if hold_: s.cloth(f,t,T_(X,Y,ln,q),up,lerp(1.,.82,float(ss(gx,gx+.5,u))))
        o=s.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=ln,feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t),)+tuple(s.R.back),wear=s.R.wear,feel='grit' if u<gx+.3 else 'calm',hands=(up,(62,36)),grip=(1,1),nod=-.10*rch)
        dust(f,x-60,800,t,1.,'#8a4a34'); s.edge(f,s.gr,(120,935,1.,1),(1850,935,.9,-1)); return DUSK
    def horses(s,f,t):
        u=t-C2; f.cam=cams(u,(0,1130,470,1.16),(2.6,960,440,1.0),(5.6,930,440,1.02)); f.b(s.B2,0,0); f.b(s.sun,1560,330,1.1,t*.05,d=.25); strip(f,s.g1,t*220,740,.6); strip(f,s.g2,t*760,800); r=rn(12); L=[]
        for i in range(34): L.append((r.uniform(560,2250),r.uniform(0,1),r.uniform(0,30),r.uniform(-26,26),r.uniform(1.2,2.6)))
        L.sort(key=lambda q:q[1])
        for x,d,p,v,w in L:
            y=lerp(560,716,d); k=lerp(.56,1.0,d); X=x+v*u+30*sin(u*w+p); f.b(s.herd[0][int(t*62+p)%30],X,y,k,sh=.4,mul=(.62,.60,.68))
            if int(p*7)%3==0: dust(f,X-50,y+150*k,t+p,k*.8,'#e9cf98')
        x=lerp(250,330,float(ss(0,5,u))); y=690; k=1.12; X,Y,r_,a=gal(f,s.go,x,y,t,k); q=.92*k*.9; ln=.18+.05*sin(a+3.3); up=(-84,2+5*sin(t*9)); s.cloth(f,t,T_(X,Y,ln,q),up,.82); o=s.S.draw(f,X,Y,q,t,1,h=0,ride=True,lean=ln,feet=((40,108),(0,0)),frot=(-.1,0),back=(cloak(t),)+tuple(s.R.back),wear=s.R.wear,feel='calm',hands=(up,(62,36)),nod=-.05)
        dust(f,x-60,y+150,t,1.1,'#e9cf98'); s.edge(f,s.gg,(1920-(t*2300)%2900,945,1.1,1)); return DAYL
    def pic(s,f,t): return s.come(f,t) if t<A0 else s.refuse(f,t-A0) if t<A0+C0 else s.ride_(f,t-A0-C0)
    def ride_(s,f,t): return (s.fight if t<C1 else s.steal if t<C2 else s.horses)(f,t)
if __name__=='__main__': main(Scene)
