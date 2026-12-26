# Jangar, e8: Savar holds Sanal in the middle of the battle (Ovla, 1908: "My Sanal, come here! Let us drive away the longing of our separation;
# where would those sheep go from us?" They jump off their horses, embrace and weep. Then the others come).
# In the song Jangar himself throws the khan down, and the khan bows three times at his feet and swears to pay him tribute; here Sanal bars his way,
# he goes down on his knees before Jangar, and bows. That Savar puts Sanal's helmet back on for him is ours.
# That Jangar receives the banner is ours: the epic goes straight home. But it was his order: tear down the banner, bring it, drive off the horses.
from stage import *; from e2 import AX,SW,DG; from e3 import Rider,gal; from e7 import column,mount,Host,Fade; from e7b import Mir,stand; from e4 import Scene as E4; from e6 import plainsun
C1,C2,C3=6.55,9.35,13.2; CH=C3+2.7; CA=CH+4.; B0=CA+3.; C4=B0+4.9; C5=C4+9.6      # C3: his helmet; CH: they ride; CA: the khan's way is blocked; B0: he bows
VO=(('e8a',3.7),('e8b',7.0),('e8c',9.75),('e8d',C3+.4),('e8e',CA+.35),('e8f',B0+.4),('e8g',C4+.45),('e8h',C4+3.3),('e8i',C4+5.9),('e8j',C5+.7))
BLOWS=(1.25,2.2)                        # two of the khan's men stand fast, and Sanal strikes them (from CH)
STEEP=(-12,-66,.16)                     # his axe upright, clear of a face beside him
BW=(1.0,2.15,3.35)                      # his three bows, from B0
N8=7.85                                 # a cut inside the second shot, to their two faces
N5=5.2                                  # and one after he has given the banner (from C4)
G=800
def spr(a,b,t,t0,t1): return lerp(a,b,float(ss(t0,t1,t)))
class Scene(Film_):
    DUR=C5+5.8; CUTS=(C1,C2,C3,CH,CA,B0,C4,C5)
    CAPS=(('«Санал минь, нааш ир!',3.7,C1),('Эхлээд санаснаа гаргая.',7.0,C2),('Энэ хонинууд хаачих вэ дээ?»',9.75,C3),('Удалгүй бусад нь ирж,',C3+.4,CH+1.6),('хамтдаа ялав.',CA+.35,B0),('Хаан Жангарт\nгурван удаа мөргөв.',B0+.4,C4),('«Тугийг нь, адууг нь\nавчирлаа» гэж Санал хэлэв.',C4+.45,C4+5.6),('Харин Жангар\nСаналаа л ширтэнэ.',C4+5.9,C5),('Санал нөхдийнхөө дунд\nнутаг буцлаа.',C5+.7,C5+5.3))
    def make(s):
        s.B=bg('#5a86ba','#f4d9b0',key='e8a',y0=0,y1=780); s.h=hills('#d8d2e6','#a79cc6',26,5,n=2); s.h2=hills('#b8c0dc','#e8dcea',80,8); s.mt=mountain(1150,640,'#dcd8ec','#8f82b4','#ffffff',seed=4); s.S,s.V,s.foe=P('sanal'),P('savar'),Foes(); s.two=(s.S,s.V); s.twoC=(P('sanal',q=3.6),P('savar',q=3.6)); s.JC=P('jangar',q=3.6); s.J,s.K,s.G,s.M=(P(n) for n in('jangar','khongor','gumbe','mingyan')); s.host=Host(); s.dawn=plainsun('#f4a23a','#ffe08a',190,1.6)
        s.bay=gallop('bay',None,dead=True,sadc=DRED,tag='e7'); s.gn=cine.near('grass','#4a4a6a'); s.gg=cine.near('grass','#5a3a14'); s.fly=mk('e8sp',90,560,45,410,spear(300,120),1.)
        s.fl=flags((YEL,'sun'),l=520,w=290,h=170,tag='bum'); s.B2=bg('#4a86c0','#fae6b0',key='e8e2',y0=0,y1=780); s.g1=hills('#7a9a50','#e8d088',60,9); s.g2=hills('#5a7a3a','#d9b85a',34,5,n=2); s.sun=plainsun('#f6b03a','#ffe48a',120,1.5); s.pal=palace(.55,(RED,GOLD,TURQ,IV),'e8',5)
        s.go=gallop('roan',None,dead=True,sadc=NAVY,tag='e3'); s.H=Rider().F; s.H.gear=load(SEWN); s.zan=P('foekhan'); s.herd=gallop('black',None,k=.9,tag='h'); s.W=[Rider('jangar','aranzal',RED,cp=RED),Rider('gumbe','black',GREEN,cp=GREEN),Rider(),Rider('savar','bay',DRED),Rider('khongor','grey',BLUE,cp=RED),Rider('mingyan','gold',TURQ,cp=PURP)]; s.W[2].F.gear=load(SEWN)[1:]; s.W[4].F.gear=load()      # on the way home the banner is behind Khongor's saddle
        s.cloth=mk('e8clo2',190,170,95,34,lambda c:(c.fill(cr([(-74,-10),(-62,-16),(-30,-4),(0,0),(30,-4),(62,-16),(74,-10),(72,40),(76,92),(56,106),(34,94),(12,108),(-12,96),(-36,108),(-58,96),(-76,102),(-72,44)]),'#17151d',GOLD,3.4,h=3,r=7),[c.fill(circ(x,y,q),GOLD,h=1.5,r=3) for x,y,q in((-44,26,8),(8,40,10),(46,22,7.5),(-24,72,7.5),(40,74,8.5))],[c.cord(cr(P_,False),2.6,'#3a3546',tw=False) for P_ in([(-60,2),(-56,40),(-62,84)],[(-12,12),(-16,50),(-10,88)],[(26,8),(22,50),(20,88)],[(60,2),(60,44),(62,86)])]))      # the khan's banner, opened
    def land(s,f,t,mx=1500,sun=(960,470),sk=1.,mid=None,gz=()): f.b(s.B,0,0); f.b(s.dawn,sun[0],sun[1]-2.*t,sk,t*.04,d=.35,sh=.1); f.b(s.mt,mx,800,1.,d=.4); mid and mid(); strip(f,s.h2,0,744,.6); gz and grazers(f,t,gz,d=.8); strip(f,s.h,0,G-6)
    def ring(s,f,t,L,back_=0.,feel='grit',sheep=0.,n0=0):       # the khan's men around them
        for i,(x,y,k,F) in enumerate(L):
            q=.5+.5*sin(t*1.7+i*2.3); w_=sin(t*1.3+i*1.9); turn_=sheep>.9 and w_>.35; s.foe.v(i+n0).draw(f,x-F*back_,y,k,t+i,-F if turn_ else F,h=147-3*abs(sin(t*3+i))*(1-sheep),lean=lerp(.12+.05*q,-.04,sheep),tw=max(.14,min(1.,abs(w_-.35)/.09)) if sheep>.9 else 1.,hands=((lerp(10,-56,sheep),lerp(22,30,sheep)),(lerp(62,48,sheep),lerp(8,46,sheep))),hold=((SPEAR,lerp(1.32,-.10+.06*sin(t+i),sheep)),None),feel=feel if not sheep else ('shock' if i%3==0 else 'worn'),nod=.12*sin(t*1.1+i*1.7)*sheep,look=1 if i%2 or sheep<.5 else -1)
    SIDE=[(150,770,1.0,1),(290,790,1.08,1),(1800,768,1.0,-1),(1690,790,1.08,-1),(1930,790,1.05,-1)]
    # he can hardly go on; then the red dust, and Savar
    def come(s,f,t):
        f.cam=cams(t,(0,1080,470,1.24),(1.7,1000,460,1.12),(3.2,930,450,1.08),(6.5,950,450,1.24)); hit=2.62; c=f.cam; f.cam=(c[0]+shake(t,hit,10,.5),c[1],c[2]); s.land(f,t,gz=[(1050+i*88+(i*37)%50,762+(i*7)%16,.27+.03*(i%3),1 if i%3 else -1) for i in range(10)]); a=float(ss(.9,1.6,t)); column(f,lerp(-60,240,float(ss(1.,2.4,t))),770,t,.95,7,a=a*float(1-ss(4.6,6.4,t)))
        s.ring(f,t,s.SIDE[2:]); stand(s.H,f,1330,G-8,1.02,t,neck=.10+.22*sin(t*2.3)**3+.05*sin(t*9)*(t<2),up=.3); X=1180; j=float(ss(2.95,3.5,t)); run_=t>=3.0
        for i,(x,y,k,F) in enumerate(((120,770,1.0,1),(300,790,1.08,1),(560,784,1.10,1))):        # these three are in Savar's way
            th=hit-.42+.2*i
            if t<th: s.ring(f,t+i,[(x,y,k,F)],n0=i)
            else: u=t-th; u<1.4 and s.foe.v(i).draw(f,x+(180+90*i)*u,y-(720-60*i)*u+640*u*u,k,t,-1,h=130,lean=-2.2*u-.3,feel='shock',feet=((-20,-10),(66,-46)),frot=(-.4,-.7),hands=((-70,-70),(86,-80)),grip=(0,0),blink=False)
        for x_,th_,i_ in((872,.42,1),(850,1.22,2)): E4.bad(s,f,t,x_,G+2,1.2,1,th_,(640,560),2.4,.15,i_)          # two who came too near
        # Savar: at a gallop, off his mare in a leap, and one hand held out to him. The mare runs on behind Sanal
        hx=-420+(t-1.75)*760 if t>1.75 else -900; jt=2.98; land_=3.52; JX=-420+(jt-1.75)*760
        if t>1.75: hx<3400 and reddust(f,hx-130,808,t,1.15,h=260,back=480); f.b(s.bay[int(t*60)%30],hx,652,1.2)
        if 1.75<t<jt: s.V.draw(f,hx-4*1.08,652-58*1.08,1.2*.828,t,1,h=0,ride=True,lean=.28,feet=((40,108),(0,0)),frot=(-.1,0),hands=((50,34),(82,14)),feel='grit',nod=-.08)
        cyc=t*2.1; sw=.5-.5*cos(min(cyc,2.75)*pi) if t<1.75 else 0.; lk=t>1.55; e_=float(ss(1.55,1.95,t))          # two tired blows, his horse behind his back; then he sees who is coming
        wm,wf,wr_,wi=walk(t,5.35,2,34,.5); wf=tuple((x_,y_) for x_,y_ in wf); o=s.S.draw(f,X-(wm*1.3 if t>5.3 else 0),G+6,1.3,t,-1,h=136-4*sw+5*float(ss(2.,2.6,t)),lean=lerp(.12+.14*sw if not lk else .24,.02,e_),nod=lerp(.08,.06*(1-a),e_),feet=((-34,0),(34,0)) if t<5.3 else wf,frot=(0,0) if t<5.3 else wr_,hands=((lerp(-36,84,sw),lerp(-76,6,sw)),(46,44)) if not lk else ((lerp(66,-50,e_),lerp(-6,46,e_)),(spr(spr(46,70,t,3.3,4.2),44,t,4.55,4.95),spr(spr(44,8,t,3.3,4.2),-64,t,4.55,4.95)) if t<5.05 else (spr(44,74,t,5.05,5.6),spr(-64,6,t,5.05,5.6))),bare=t>=5.05,hold=((YSWORD,lerp(-.7,1.75,sw) if not lk else lerp(1.38,2.7,e_)) if t<5.0 else None,None),side=(-1,1),back=((lambda F:AXE(-F),*AX),) if t<5.15 else (),wear=((SDAG,*DG),)+BACK,feel='grit' if t<1.45 else 'worn' if t<2.5 else 'tender',grip=(1 if t<5. else 0,0 if t>3.4 else 1))
        if t>=5.: v=t-5.; e=min(1.,v/.42); hop=16*sin(pi*min(1,(v-.42)/.2)) if .42<v<.62 else 0; f.b(YSWORD(1),X+62*1.3+10*e,G+6-(150+46)*1.3*(1-e*e)-10*e-hop,1.3,-2.7+4.2*e,sh=.35)
        if t>=5.15: v=t-5.15; e=min(1.,v/.50); hop=12*sin(pi*min(1,(v-.50)/.2)) if .50<v<.70 else 0; f.b(AXE(1),X+lerp(-AX[0]*1.3,215,e),lerp(G+6-(150-AX[1])*1.3,G+14,e*e)-hop,1.3*.9,lerp(-AX[2],1.46,e),sh=.35)      # and the axe
        if t>=5.05: v=t-5.05; e=min(1.,v/.55); hop=26*sin(pi*min(1,(v-.55)/.25)) if .55<v<.80 else 0; f.b(HELM(-1),X-4+lerp(0,150,e)+min(max(v-.55,0),.25)*60,lerp(G+6-(141+119+56)*1.3,G+4,e*e)-34*sin(pi*e)-hop,1.3*.95,lerp(0,2*pi+.12,min(1.,v/.80)),sh=.35)
        if t>=jt:
            bk=.5-.5*cos(max(0.,t-4.3)*6.5) if t<5.25 else 0.; near_h=float(ss(5.2,5.8,t))       # bk: "come here", with the whole hand
            u=float(np.clip((t-jt)/(land_-jt),0,1)); x=lerp(JX,720,u); y=lerp(590+150*1.12,G+6,u)-150*sin(pi*u); sq=sin(pi*float(ss(land_-.03,land_+.42,t))); op=float(ss(3.7,4.3,t)); m,ft,fr,ri=walk(t,5.3,2,44,.55); k=lerp(1.0,1.3,u)
            s.V.draw(f,x+m*k,y,k,t,1,h=lerp(120,150,u)-46*sq+ri,lean=.12*(1-u)+.16*sq-.03*op,feet=ft if u>=1 else ((-34,-16),(34,-26)),frot=fr if u>=1 else (.2,-.2),hands=((lerp(lerp(-60,14,op),40,near_h),lerp(lerp(-20 if u<1 else 30,30,op),22,near_h)),(lerp(70,106,op)-30*bk,lerp(-20 if u<1 else 30,-2,op)-24*bk)),grip=(0,0),side=(-1,1),palm=(None,None),feel='grit' if t<3.3 else 'tender'); burst(f,720,G+4,(t-land_)/.8,.6,7,'#e8e0f0')
        s.edge(f,s.gn,(90,940,1.,1),(1880,940,.95,-1)); return DAYL
    # they hold each other
    def hold(s,f,t,X,Y,k,u):
        g=float(ss(0,.8,u)); d=lerp(178,122,g); sob=.5+.5*sin(t*5.2); q=float(ss(.7,1.5,u)); xs,xv=X+d*k*.52,X-d*k*.48; hs=lerp(150,118,q)-2.5*q*sob; ls=.06*g+.12*q
        f.b(YSWORD(1),X+190*k,Y+16*k,k,1.50,sh=.3); f.b(HELM(-1),X+150*k,Y+2*k,k*.92,.12,sh=.3); f.b(AXE(1),X+236*k,Y+20*k,k*.9,1.46,sh=.3)      # his weapons lie where he dropped them
        S_,V_=s.two
        o2=V_.draw(f,xv,Y,k,t,1,h=150-2*q*sob,lean=.05*g+.03*q,nod=.03*q+.03*q*sob,arms=(1,0),hands=(('w',lerp(xv-70*k,xs-26*k,g),lerp(Y-190*k,Y-158*k,g)),(60,0)),grip=(0,0),side=(-1,1),feet=((-30,0),(28,0)),feel='tender' if u<1.6 else 'weep')
        o1=S_.draw(f,xs,Y+6,k,t,-1,h=hs,lean=ls,nod=.16*q,arms=(0,0),feet=((-30,0),(28,0)),wear=((SDAG,*DG),)+BACK,bare=True,feel='grief' if u<1.0 else 'weep')
        pat=9*sin(t*4.4)*q; pat_=lambda t:9*sin(t*3.7+1); B1,B2=o1['B'],o2['B']; m=lambda x:2*xs-x
        p=B1.at(30,-96); p=(m(p[0]),p[1]); to=(lerp(xs-96*k,xv-20*k,g),lerp(p[1]+20*k,Y-(150+44)*k+.6*pat_(t)*q,g)); s.reach(f,S_,p,to,k,-1)              # Sanal's arm around his waist
        p=B2.at(34,-90); to=(lerp(xv+100*k,xs+24*k,g),lerp(p[1]+6*k,Y-(hs+58)*k+pat,g)); s.reach(f,V_,p,to,k,-1); return o1,o2          # Savar's arm around his shoulders
    def reach(s,f,w,S_,to,k,side,n='open'):      # one arm alone, over everything, to a place on the picture
        el,wr=ik(S_,to,58*k,58*k,side)
        for q_,p,q in(('ua',S_,el),('fa',el,wr)): f.b(w.piece(q_,1),*p,k*1.03,turn(p,q),sh=.35)
        f.b(w.piece(n,1),*wr,k*1.02,turn(el,wr),sh=.3)
    def friend(s,f,x,y,k,t,u): stand(s.H,Mir(f,x),x,y,k,t,neck=lerp(.10,.40,float(ss(.9,1.9,u))),eye='open' if u<2.2 else 'half',up=.3)      # his horse, close behind them
    def near_(s,f,t):
        u=t-C1; n=N8-C1; s.two=s.twoC if u>=n else (s.S,s.V); f.cam=cams(u,(0,960,450,1.30),(n,962,445,1.40),(n,952,366,2.35),(2.8,952,372,2.6)); s.land(f,t,1540,(960,470) if u<n else (948,372),1. if u<n else 1.35); s.ring(f,t,[(300,760,.92,1),(430,776,.98,1),(1700,776,.98,-1),(1840,760,.92,-1)],10,sheep=float(ss(.6,1.4,u))); s.friend(f,1535,G+12,1.30,t,u); o1,o2=s.hold(f,t,960,G+30,1.62,u)
        for t0 in(1.25,2.1): tear(s,f,o1,u,t0,22,-40,1.,24)
        tear(s,f,o2,u,1.7,22,-40,1.,24); return DAYL
    def sheep(s,f,t):                   # and all around them the khan's men don't know what to do
        u=t-C2; s.two=(s.S,s.V); f.cam=cams(u,(0,960,455,1.16),(3.8,960,440,1.0)); up=float(ss(2.1,3.6,u))
        def mid():                       # behind the hill a yellow banner comes up, and spears: the others
            for i in range(11): f.b(s.fly,250+i*52+(i%3)*9,lerp(960,770-10*(i%4),up)+4*sin(t*7+i*2),.46,.10+.03*sin(t*5+i),d=.6,sh=0,mul=(.62,.60,.74))
            f.b(s.fl(t),560,lerp(1010,770,up)+4*sin(t*7),.70,.05,d=.6,sh=.2)
        s.land(f,t,1540,mid=mid if up>0 else None); s.ring(f,t,[(110,752,.86,1),(260,764,.94,1),(420,776,1.0,1),(1640,776,1.0,-1),(1770,764,.94,-1),(1890,752,.86,-1)],0,sheep=1.); s.friend(f,1404,G-2,1.0,t,9.); s.hold(f,t,960,G+10,1.25,u+4); s.ring(f,t+9,[(-10,836,1.22,1),(200,846,1.28,1),(1720,846,1.28,-1),(1930,836,1.22,-1)],0,sheep=1.); return DAYL
    # Savar puts his helmet back on for him; behind them the others come. Then he turns to his horse
    def helm(s,f,t):
        u=t-C3; f.cam=cams(u,(0,985,430,1.46),(2.7,1010,420,1.56)); k=1.5; Y=G+24; xv,xs=868,1052; fl=1 if u>=1.95 else -1
        def mid():
            D=Fade(f,1.,(.80,.76,.86))
            for i,(n,x0,y,p) in enumerate((('mingyan',-60,646,7),('gumbe',60,652,11),('khongor',180,642,20),('jangar',310,650,3))): x=x0+110*u; dust(f,x-30,y+66,t+p,.45,'#e8e0f0'); i==3 and D.b(s.fl(t),x-20,y-6,.42,.06,sh=.3); s.host.draw(D,n,x,y,t,.44,p)
        s.land(f,t,1540,mid=mid); hx=1490; Hd=stand(s.H,Mir(f,hx),hx,G+10,1.22,t,neck=.30-.16*float(ss(1.5,2.2,u)),up=.3)[1]
        bw=float(ss(.10,.60,u)*(1-ss(1.25,1.75,u))); z=float(ss(.15,.95,u)); on_=z>=1; press=sin(pi*float(ss(.95,1.25,u))); ln,nd=.04+.10*bw,.03+.12*bw+.03*press; hs=150-12*bw-3*press
        p=ontop(xs,Y+4,k,hs,ln,nd,-1); q=(xv+92*k,Y-196*k); X_=lerp(q[0],p[0],z); Y_=lerp(q[1],p[1],z)-54*sin(pi*z); go=float(ss(1.25,1.65,u)); rs=float(ss(1.75,2.45,u)); br=(2*hx-Hd.at(96,-48)[0],Hd.at(96,-48)[1]); g2=(xs+46*k,Y-170*k)
        s.twoC[0].draw(f,xs,Y+4,k,t,fl,h=hs,lean=ln if fl<0 else .05,nod=nd if fl<0 else 0.,feet=((-28,0),(28,0)),tw=turnw(u,1.95),bare=not on_,feel='tender' if u<1.35 else 'calm' if u<1.95 else 'grit',hands=((-50,46),(44,58)) if fl<0 else ((-46,58),('w',lerp(g2[0],br[0],rs),lerp(g2[1],br[1],rs))),hold=((YSWORD,2.7),None),grip=(1,1 if rs>.7 else 0),side=(-1,1),back=((lambda F:AXE(-F),*STEEP),),wear=((SDAG,*DG),)+BACK)
        if not on_: f.b(HELM(-1),X_,Y_,k,-(ln*.55+nd)*z,sh=.4)
        l1=float(ss(.15,.50,u)); h1=(lerp(q[0]-34*k,xv+10*k,l1),lerp(q[1]-4*k,Y-146*k,l1)); h2=(X_-lerp(-30,14,z)*k,Y_-lerp(2,20,z)*k); dn=float(ss(1.75,2.2,u)); r1=(lerp(xs-26*k,xv+76*k,dn),lerp(Y-(138+84)*k,Y-170*k,dn))      # one hand sets it on his head, so that no arm lies before a face; then it rests on his shoulder for a moment
        s.twoC[1].draw(f,xv,Y,k,t,1,h=150,lean=.05+.05*z*(1-go),nod=-.02*z*(1-go),feet=((-30,0),(28,0)),hands=(('w',*h1),('w',lerp(h2[0],r1[0],go),lerp(h2[1],r1[1],go))),grip=(1 if l1<.5 else 0,1 if go<.3 else 0),side=(-1,1),feel='tender' if u<1.9 else 'grit')
        return DAYL
    # the others
    def charge(s,f,t):
        u=t-CH; f.cam=cams(u,(0,900,450,1.10),(1.8,960,440,1.0),(4.,1130,440,1.06)); f.cam=(f.cam[0]+sum(shake(u,b,7,.35) for b in BLOWS),)+tuple(f.cam[1:]); s.land(f,t,1640)
        for i in range(9):               # they throw down their spears and run, one sooner than another
            x0=1210+i*96; t0=(.55,1.05,.45,1.30,.80,1.50,.62,1.15,.95)[i]; v=max(0.,u-t0); x=x0+(470,390,520,400,450,560,410,500,440)[i]*v*min(1,v*1.4)*.8; a1=v*9+i; y=752+18*(i%3); k=.92+.05*(i%3)
            if v<=0: s.ring(f,t+i,[(x0,y,k,-1)],sheep=float(1-ss(.2,.7,u))*.88,n0=i)
            else: s.foe.v(i).draw(f,x,y-10*abs(sin(a1)),k,t+i,1,h=143,lean=.24,feet=((-40*sin(a1),-18*max(0,cos(a1))),(40*sin(a1),-18*max(0,-cos(a1)))),hands=((-50,-70+14*sin(a1)),(66,-76-14*sin(a1))),grip=(0,0),feel='shock',blink=False); e=min(v,.55); f.b(s.fly,x0-70*e,y-190+520*e*e+(0 if v<.55 else 0),k,-.3-2.3*e,sh=.35)
        v=max(0.,u-.55); a1=v*9.5; x=1270+(500*v*min(1,v*2.2)*.9 if v>0 else 0); s.zan.draw(f,x,806-10*abs(sin(a1)),1.18,t,-1 if v<=0 else 1,h=146,lean=lerp(.02,-.10,float(ss(.15,.55,u))) if v<=0 else .24,feet=((-26,0),(26,0)) if v<=0 else ((-40*sin(a1),-18*max(0,cos(a1))),(40*sin(a1),-18*max(0,-cos(a1)))),hands=((-46,50),(lerp(56,84,float(ss(.1,.45,u))),lerp(50,-40,float(ss(.1,.45,u))))) if v<=0 else ((-50,-70+14*sin(a1)),(66,-76-14*sin(a1))),grip=(0,0),feel='grit' if u<.3 else 'shock',tw=turnw(u,.55),blink=False)      # their khan runs too
        for i,(x_,b) in enumerate(zip((1255,1555),BLOWS)): E4.bad(s,f,u,x_,808-8*i,1.08,-1,b,(560+90*i,640),2.3,0.,2+2*i)      # these two don't
        for i,(x0,y,k,p) in enumerate(((-560,588,.94,7),(-60,592,.95,20),(-310,622,1.02,11),(190,628,1.03,3),(395,650,1.10,14),(640,662,1.12,0))):      # all of them on horseback, Savar and Sanal in front
            x=x0+30*sin(u*1.3+i)+u*312; dust(f,x-50,y+150*k,t+p,k,'#e8e0f0'); a1=.5+.5*(cos(2*pi*(u-BLOWS[0])/(BLOWS[1]-BLOWS[0])) if i==5 else sin(t*6+i*1.5))
            if i<4: i==3 and f.b(s.fl(t),x-46,y-10,.92,.06,sh=.35); s.host.draw(f,('mingyan','khongor','gumbe','jangar')[i],x,y,t,k,p); continue
            q=.828*k; X,Y,r,a=gal(f,s.go if i==5 else s.bay,x,y,t,k,p); i==5 and loaded(f,X,Y,r,k,SEWN); (s.S if i==5 else s.V).draw(f,X,Y,q,t,1,h=0,ride=True,lean=.18+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),hands=((lerp(-34,56,a1),lerp(-92,-46,a1)),(66,34)),hold=((YSWORD,lerp(-.5,.8,a1)) if i==5 else (SPEAR,lerp(.35,1.15,a1)),None),wear=((SDAG,*DG),)+BACK if i==5 else (),back=((lambda F:AXE(-F),*AX),) if i==5 else (),feel='grit',nod=-.05)      # Savar's axe is still on Sanal's back
        s.edge(f,s.gn,(90,940,1.,1),(1880,940,.95,-1)); return DAYL
    def beaten(s,f,t,n=7):              # his men have put down their spears
        for i in range(n): x=1390+i*84+(i%2)*20; y=742+16*(i%3); s.foe.v(i+2).draw(f,x,y,.86+.04*(i%3),t+i,-1,h=148,lean=.10,nod=.20+.02*sin(t*1.4+i),hands=REST,grip=(0,0),feel='worn',mul=(.86,.82,.90))
        for x,y,r in((1300,812,1.44),(1480,822,-1.52),(1640,806,1.62),(1130,826,1.50)): f.b(s.fly,x,y,.92,r,sh=.35)
    def caught(s,f,t):                  # he runs, and Sanal is there before him; he turns round, and there is Jangar. He goes down on his knees
        u=t-CA; f.cam=cams(u,(0,1200,455,1.34),(.95,1260,452,1.32),(1.9,1000,446,1.05),(3.,1020,452,1.10)); s.land(f,t,1700,(690,300),.8); s.beaten(f,t)
        for i,x0,y,k,ph in((1,-260,764,.92,.2),(3,-40,776,1.0,.95),(0,205,800,1.10,.4)):
            i==0 and f.b(s.fl(t),x0+74*u+18,y-60,.95,.03,sh=.35); s.W[i].walk(f,u,x0,y,k,74.,t0=ph,feel='calm' if i==0 else 'grit',**(dict(hands=((-34,52),(64,18))) if i==3 else {}))
        k=1.18; x=1690; low=float(ss(1.7,2.4,u)); O,Hd=stand(s.H,Mir(f,x),x,G+12,k,t,neck=.08); X,Y=O.at(-6,-58); X=2*x-X; r=Hd.at(58,-44)      # Sanal has overtaken him. When the khan kneels, he lowers his sword
        s.S.draw(f,X,Y,k,t,-1,h=0,ride=True,lean=.06*(1-low),feet=((46,112),(0,0)),frot=(-.1,0),hands=((lerp(64,20,low),lerp(-16,56,low)),('w',X-46*k,Y-46*k)),hold=((YSWORD,lerp(1.20,2.5,low)),None),back=((lambda F:AXE(-F),*STEEP),),wear=((SDAG,*DG),)+BACK,feel='grit' if u<2. else 'calm',blink=False)
        run=1-min(1.,u/.90); a1=u*9.5; w=float(1-ss(.62,.92,u)); q=float(ss(1.62,2.30,u)); up=float(ss(.70,.98,u)*(1-ss(1.55,2.1,u))); k=1.28; x=1172-290*run**1.6-62*q*k; Y=806; F=1 if u<1.28 else -1; fr=lambda a,b:lerp(a,b,q)
        hr=((-44-26*sin(a1),42),(50+26*sin(a1),36)); hu=((-96,-14),(100,-8)); hd_=((20,56),(52,62)); H2=tuple(tuple(lerp(lerp(a,b,up) if u<1.3 else b,c,float(ss(1.55,2.2,u))) for a,b,c in zip(p1,p2,p3)) for p1,p2,p3 in zip(hr,hu,hd_))
        s.zan.draw(f,x,Y-10*w*abs(sin(a1)),k,t,F,h=fr(146,84),lean=lerp(lerp(.24*w-.10*up,.12,q),.12,q),nod=.10*q,feet=((fr(-26-14*w*sin(a1),-88),-18*w*max(0,cos(a1))-4*q),(fr(26+14*w*sin(a1),-62),-18*w*max(0,-cos(a1))-2*q)),frot=(1.15*q,1.15*q),sq=lerp(1.,.60,q) if q>0 else None,hands=H2,grip=(0,0),side=(-1,1),tw=turnw(u,1.28),look=-1 if u<.45 else 1,feel='shock' if u<1.75 else 'worn',blink=False)
        burst(f,x+40,Y+2,(u-2.12)/.8,.5,7,'#e8e0f0'); s.edge(f,s.gn,(90,940,1.,1),(1880,940,.95,-1)); return DAYL
    def bows(s,f,t):                    # the khan before Jangar, on his knees: three bows. Nobody laughs, and nobody holds a weapon at him
        u=t-B0; f.cam=cams(u,(0,960,450,1.10),(1.0,975,455,1.14),(4.9,1010,470,1.30)); s.land(f,t,1700,(690,300),.8); s.beaten(f,t)
        f.b(s.fl(t),300,790,1.15,sh=.4); s.M.draw(f,268,758,1.02,t,1,h=150,hands=REST,grip=(0,0),feel='calm'); s.K.draw(f,440,756,1.08,t,1,h=150,hands=REST,grip=(0,0),feel='calm'); s.G.draw(f,356,774,1.10,t,1,h=150,hands=REST,grip=(0,0),nod=.03,feel='worn'); s.V.draw(f,505,780,1.20,t,1,h=150,hands=REST,grip=(0,0),nod=.04,feel='calm')
        o=s.S.draw(f,640,790,1.22,t,1,h=146,lean=.04,nod=.08,hands=REST,grip=(0,0),feel='worn',bare=True,back=((lambda F:AXE(-F),*STEEP),(YSWORD,*SW)),wear=((SDAG,*DG),)+BACK)
        g=float(ss(3.95,4.45,u)); s.J.draw(f,850,802,1.42,t,1,h=150,lean=.02+.03*g,nod=.05+.05*g,hands=(REST[0],(lerp(45,104,g),lerp(99,6,g))),grip=(0,0),palm=(None,None if g<=0 else lerp(0,-1.5,g)),side=(-1,1),feel='calm')      # it is enough: he lets him get up
        q=max(float(ss(b-.48,b-.06,u)*(1-ss(b+.16,b+.58,u))) for b in BW); k=1.30; X=1262; Y=806; w=lambda a,b,z:('w',lerp(a[0],b[0],z),lerp(a[1],b[1],z))
        s.zan.draw(f,X,Y,k,t,-1,h=84-10*q,lean=.12+.92*q,nod=.10+.22*q,feet=((-88,-4),(-62,-2)),frot=(1.15,1.15),sq=.60,hands=(w((X-34*k,Y-74*k),(X-128*k,Y-10*k),q),w((X-66*k,Y-72*k),(X-162*k,Y-8*k),q)),grip=(0,0),side=(1,1),feel='shut' if q>.3 else 'worn',blink=False)
        s.edge(f,s.gn,(90,940,1.,1),(1880,940,.95,-1)); return DAYL
    # what he was sent for: the khan's banner and the horses. But Jangar has eyes only for him
    def herd_(s,f,u,y=700,k=.48,v=300.,n=26):
        for i in range(n): X=(i*151+(i%5)*37+v*u)%(n*151)-900; f.b(s.herd[int(u*58+i*7)%30],X,y+15*(i%3),k+.05*(i%3),d=.85,sh=.3,mul=(.62,.60,.68)); i%4==0 and dust(f,X-30,y+15*(i%3)+66,u+i,.42,'#eef0f8')
    def around(s,f,t,u,flag=True):      # the sun behind Jangar, and those who came with him
        s.land(f,t,1660,(690,262),.8); s.herd_(f,u); late=u>3.4
        if flag: f.b(s.fl(t),318,790,1.15,sh=.4); s.G.draw(f,410,776,1.14,t,1,h=150,hands=REST,grip=(0,0),nod=.02,feel='glad' if late else 'calm')
        s.M.draw(f,1545,770,1.10,t,-1,h=150,hands=REST,grip=(0,0),nod=.03,feel='warm' if late else 'calm'); s.V.draw(f,1690,780,1.24,t,-1,h=150,hands=REST,grip=(0,0),nod=.04,feel='warm' if late else 'tender')
    def gift(s,f,t):
        u=t-C4
        if u>=N5: return s.lift_(f,t,u-N5)
        f.cam=cams(u,(0,1020,486,1.52),(1.7,1010,478,1.48),(3.5,1085,452,1.10),(N5,1030,455,1.20)); s.around(f,t,u); Y=802; k=1.45; X=1165
        of=float(ss(.10,.80,u)); tk=float(ss(1.35,1.90,u)); ps=float(ss(2.35,3.10,u)); kh=float(ss(2.2,2.8,u)); pt=float(ss(3.25,3.8,u)*(1-ss(4.75,5.15,u))); st=float(ss(4.0,4.9,u)); dn=float(ss(3.2,3.7,u)); xj=838+46*st
        # the banner: open on Sanal's hands, then in Jangar's, then over Khongor's arm. (cx,cy): the middle of its upper edge; w: half of its width
        kx,ky=600+62*1.24,784-(150+40)*1.24; cx,cy,w=X-88*k,lerp(Y-(91+66)*k,Y-(91+92)*k,of),62*k
        if tk>0: cx,cy=lerp(cx,xj+88*k,tk),lerp(cy,Y-(150+34)*k,tk)
        if ps>0: cx,cy,w=lerp(xj+88*k,kx,ps),lerp(Y-(150+34)*k,ky,ps)-16*sin(pi*ps),lerp(62*k,40*1.24,ps)
        ck=1.45*lerp(1.,.86,ps); cl=lambda:f.b(s.cloth,cx,cy,ck,.03*sin(t*2.3),sx=w/(62*ck),sh=.35); rl=float(ss(1.55,1.95,u))      # rl: Sanal lets go
        g1,g2=('w',cx-w+10,cy-13),('w',cx+w-10,cy-13); mixw=lambda p,q,z:('w',lerp(p[1],q[1],z),lerp(p[2],q[2],z)); TS=T_(X,Y-(88+3*of)*k,.12-.05*of,k)
        def wS(q): p=TS.at(q[0],q[1]-98); return ('w',2*X-p[0],p[1])
        S1,S2=(lerp(74,-84,pt),lerp(14,-34,pt)),(lerp(96,62,rl),lerp(30,60,rl))                    # when he has let go, he points at the horses behind him
        s.S.draw(f,X,Y,k,t,-1,h=88+3*of,lean=.12-.05*of,nod=.10-.14*of,feet=((-86,-4),(40,0)),frot=(1.15,0),sq=.62,bare=True,look=1 if not(3.45<u<4.55) else -1,feel='tender',hands=(mixw(g2,wS(S1),rl),mixw(g1,wS(S2),rl)),grip=(1,1) if rl<.4 else (0,0),palm=(None if pt<=0 else lerp(-1.2,1.5,pt),None),side=(-1,1),back=((lambda F:AXE(-F),*AX),(YSWORD,*SW)),wear=((SDAG,*DG),)+BACK); f.b(HELM(-1),X-122*k,Y+4*k,k*.92,-.06,sh=.4)
        s.K.draw(f,600,784,1.24,t,1,h=150,lean=.05*kh*(1-dn),nod=.04,hands=((lerp(-47,30,kh),lerp(101,56,kh)),(lerp(45,94,kh),lerp(99,56,kh))),grip=(0,0),side=(-1,1),feel='calm' if u<3.4 else 'warm')
        if ps>=.5: cl()
        a2=(lerp(45,104,st),lerp(99,44,st)); T=T_(xj,Y-150*k,.02,k); wd=lambda q:('w',*T.at(q[0],q[1]-98))
        h1=mixw(wd((-47,101)),g1,tk) if ps<=0 else mixw(g1,wd((-47,101)),dn); h2=mixw(wd((45,99)),g2,tk) if ps<=0 else mixw(('w',xj+150*k-10,Y-(150+34)*k-13),wd(a2),float(ss(2.35,2.9,u)) if st<=0 else 1.)
        s.J.draw(f,xj,Y,k,t,1,h=150,lean=.02+.05*tk*(1-ps)+.07*st,nod=.08,feet=((-26,0),(24+72*st*(1-st),-32*st*(1-st))),hands=(h1,h2),grip=(1 if .6<tk and dn<.4 else 0,1 if .6<tk and ps<=.02 else 0),side=(-1,1),feel='calm' if u<.9 else 'tender')
        if ps<.5: cl()
        s.edge(f,s.gn,(90,940,1.,1),(1880,940,.95,-1)); return DAYL
    def lift_(s,f,t,v):                 # he raises him up, and strokes his hair, as on the day he sent him
        f.cam=cams(v,(0,1015,452,1.56),(1.3,1005,412,1.66),(4.4,1003,352,2.10)); s.around(f,t,v+N5,False); k=1.55; Y=800; up=float(ss(.20,1.25,v)); lo=1-up; X=lerp(1165,1128,up); xj=868
        s.K.draw(f,470,784,1.24,t,1,h=150,nod=.04,hands=((30,56),(94,56)),grip=(0,0),side=(-1,1),feel='warm'); f.b(s.cloth,470+62*1.24,784-190*1.24,1.247,.03*sin(t*2.3),sx=.64,sh=.35)
        q=float(ss(1.9,2.6,v)); br=.5+.5*sin(v*5.); f.b(HELM(-1),1165-122*k,Y+4*k,k*.92,-.06,sh=.4)
        o=s.twoC[0].draw(f,X,Y,k,t,-1,h=lerp(91,150,up)-1.2*br*q,lean=lerp(.07,.10+.05*q,up)+.10*sin(pi*up),nod=lerp(-.04,.06+.10*q,up),feet=((lerp(-26,-86,lo),-4*lo-14*sin(pi*lo)),(lerp(24,40,lo),0)),frot=(1.15*lo,0),sq=None if up>.5 else .62,bare=True,feel='tender' if v<2.3 else 'shut' if 2.95<v<3.15 else 'grief' if v<2.95 else 'warm',hands=((lerp(20,30,up),lerp(66,40,up)),(lerp(62,50,up),lerp(60,34,up))),grip=(0,0),side=(-1,1),back=((lambda F:AXE(-F),*AX),(YSWORD,*SW)),wear=((SDAG,*DG),)+BACK)
        st=sin((v-2.6)*2.3)*float(ss(2.6,2.9,v)); hx,hy=on(o,'head',6-12*st,-114+3*abs(st)); e1=on(o,'B',36,-52); e2=on(o,'B',-20,-64); g=float(ss(0,.22,v))
        s.JC.draw(f,xj,Y,k,t,1,h=150-10*sin(pi*up),lean=.12*lo+.05+.05*q+.05*sin(pi*up),nod=.10+.05*q,feet=((-30,0),(34,0)),hands=(('w',lerp(xj+60*k,e1[0],g),lerp(Y-190*k,e1[1],g)),('w',lerp(e2[0],hx,q)-120*sin(pi*q),lerp(e2[1],hy,q)-20*sin(pi*q))),grip=(0,0),side=(-1,1),feel='tender' if v<3.3 else 'warm',palm=(-1.1,lerp(-1.0,-1.9,q)+.12*st))
        for t0,b in((2.35,0),(3.2,1)): tear(s,f,o,v,t0,24 if b else -17,-38,1.,26)
        return DAYL
    # home, in the middle of his friends
    def home(s,f,t):
        u=t-C5; f.cam=cams(u,(0,1010,440,1.26),(2.6,985,430,1.06),(5.8,1000,425,1.0)); f.b(s.B2,0,0); f.b(s.sun,1560,500+5*u,1.35,t*.05,d=.25); f.b(s.pal,1745,752,.60,d=.5); strip(f,s.g1,0,748,.6)
        for i in range(24): X=-260+i*104+(i%3)*30+84*u; f.b(s.herd[int(t*46+i*7)%30],X,722+9*(i%3),.32,d=.7,sh=.3,mul=(.62,.60,.68))      # the black horses, on their way to Bumba
        strip(f,s.g2,0,804)
        P_=[(5,548,744,.84,.62,0),(1,60,752,.86,.2,0),(4,376,790,.94,.75,0),(0,1240,776,.96,.4,1),(3,712,808,1.02,.95,0),(2,906,828,1.06,.1,0)]
        for i,x0,y,k,ph,fl in P_:
            R=s.W[i]; warm='warm' if i!=2 else 'calm'; look=1; kw={}
            if i==3: kw=dict(hands=((-34,52),(96,20)),arms=(1,0),back=((lambda F:AXE(-F),*AX),),feel='warm')          # Savar lays a hand on his shoulder
            if i==2: kw=dict(look=-1 if 1.9<u<3.6 else 1,feel='calm' if u<1.9 else 'warm',nod=-.03,back=((YSWORD,*SW),),wear=((SDAG,*DG),(SEWN,-30,-72,.7),(SEWN,-20,-40,-.5)))
            if i==0: kw=dict(look=-1 if u<3.1 else 1,feel='tender' if u<3.1 else 'warm')       # Jangar rides before him with the banner, and looks back
            if fl: f.b(s.fl(t),x0+74*u+18,y-60,.86,.03,sh=.35)
            R.walk(f,u,x0,y,k,74.,t0=ph,**{**dict(feel=warm),**kw})
        o3,o2=s.W[3].S.out['B'],s.W[2].S.out['B']; z=float(ss(1.2,2.0,u)); p=o3.at(38,-98); a_=o3.at(52,-46); b_=o2.at(-40,-94); s.reach(f,s.W[3].S,p,(lerp(a_[0],b_[0],z),lerp(a_[1],b_[1]+4*sin(u*5)*z,z)),1.0,1 if z<.02 else 1)
        s.edge(f,s.gg,(80,940,1.,1),(1890,940,.95,-1)); return (1200,430,1000,1.14,.60,(1.06,.99,.88))
    def pic(s,f,t): return (s.come if t<C1 else s.near_ if t<C2 else s.sheep if t<C3 else s.helm if t<CH else s.charge if t<CA else s.caught if t<B0 else s.bows if t<C4 else s.gift if t<C5 else s.home)(f,t)
if __name__=='__main__': main(Scene)
