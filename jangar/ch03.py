from redo import *; from ch01 import play
@redo('c1',cam=[(0,960,425,1.,960,400,1.10),(3.6,960,425,1.0,960,425,1.07),(6.02,960,425,1.07,960,425,1.0),(9.2,960,425,1.02,960,400,1.12)],light=[(-1,NIGHT)])
def _():
    B=bg('#1b2a5e','#6a4a8a'); w=mk('wheel2',860,860,430,430,lambda c:(c.cord(circ(0,0,400),15,GOLD,True),c.cord(circ(0,0,290),9,GOLD,True),[c.push(0,0,i*pi/6) and (c.cord([(0,-290),(0,-400)],7,GOLD),c.cord(spiral(90,-333,30,1.4),6,(TURQ,PINK)[i%2])) and c.pop() for i in range(12)]),1.3); ic=[sunp(k=.8),moonp(),gerp(k=.9),ride('aranzal','boyj','high',-1,.6,'sword',child=True)[8],palace(.34),tree(k=.45),flame(),mountain(420,380,'#7a94b8',IV,k=.5)]; ks=[.6,.75,.62,.46,.23,.36,.7,.36]; T=Fig('tseej',4.2,1,'ride'); T2=Fig('tseej',1.75,1,'sit'); vs=mk('viso2',560,560,280,280,lambda c:c.fill(circ(0,0,250),'#f3d890',GOLD,10,h=9,r=60,tex='silk')); st=mk('swirl',1500,1500,750,750,lambda c:[c.cord(rotp(spiral(0,0,680,1.6,0),i*pi*2/3),10,q) for i,q in enumerate((GOLD,TURQ,PINK))])
    def ring(f,an,cy,R,k,skip=()):
        for i,(s,z) in enumerate(zip(ic,ks)): a=an+i*pi/4-pi/2; f.b(s,960+R*1.5*cos(a),cy+R*.8*sin(a)+(70*k if i==4 else 44*k if i in(2,5,7) else 20*k if i==6 else 0),z*k)
    def pic(f,t):
        f.b(B,0,0); stars(f,t,8,46,800)
        if t<3.6: f.b(st,960,425,1.25,t*.35,a=.45,sh=.1); T.draw(f,960,1010,None,t,dict(F=(-.1,.1),R=('at',46,-106),over=1),sleep=1.2<t<2.0,rh='point')
        elif t<9.2:
            d=1 if t<6.02 else -1; an=.55*(t-3.6 if t<6.02 else 2.42-(t-6.02)); f.b(w,960,430,1.08,an*.9); ring(f,an,430,400,1.25); T2.draw(f,960,560,None,t,dict(F=('at',44,18) if d>0 else (-1.35-.2*sin(t*2),-1.9),R=(1.3+.2*sin(t*2),1.9) if d>0 else ('at',62,14),nod=.05),fh='flat',rh='flat',look=d)
        else:
            f.b(st,960,425,1.25,-t*.35,a=.35,sh=.1); u=out(9.2,10,t); T.draw(f,1400,1000,None,t,dict(F=('at',12,-88+9*sin(t*1.7)),R=(.15,.3)),look=-1); f.b(vs,560,380,1.4*u+.01); f.b(Bb,560,600,1.35*u+.01) ; K_.at(f,770,590,.55*u+.01,t,'offer',mood=4)
    Bb=palace(.4,(IV,GOLD,TURQ,RED),'old',3); K_=Fig('jangar',.8,-1,'stand',4); return pic
@redo('c2',cam=[(0,960,425,1.,960,410,1.10),(3.1,960,425,1.05,960,425,1.),(6.02,960,425,1.0,960,425,1.04),(8.9,960,425,1.02,960,425,1.0)],light=[(-1,WARM),(6.02,GRIM)])
def _():
    B=bg('#d9822f','#f3cf7a'); B2=bg('#7a2a24','#e09a4a',key='c2c'); K1=Fig('khongor',4.3,1,'ride',1); h=hills('#8a2a20',GOLD,60,8); h2=hills('#b5442a',YEL,170,3); li=lion(1.6); L4=lion(3.); K_=R_('khongor','charge','lance',1,1.05,cp=RED); c=cloud(IV,RED); O=[Fig(n,1.05,1,'sit',0) for n in('savar','gumbe','sanal','mingyan')]; Ks=Fig('khongor',1.5,1,'stride',1,hold=SPEAR,cape_=RED,wind=.9); E=[Fig('foe',.85,-1,'stride',1,hold=SPEAR if i%2 else SWORD) for i in(0,1)]; Kr=R_('khongor','cut','sword',1,1.2,cp=RED); hr=mk('hornb',420,300,60,200,lambda c:(c.fill(limb([(0,0),(120,-10),(230,-70),(300,-170)],[12,18,32,54]),GOLD,INK,6,h=20,r=40,tex='silk',gloss=.8),[c.fill(limb([(x,y-20),(x+4,y+20)],[7,7]),RED,INK,3,h=5,r=6) for x,y in((90,-6),(180,-36))]))
    def pic(f,t):
        if t<3.1: f.b(B,0,0); f.b(sunp(RED,YEL,130),1500,250,1.6,t*.1,d=.2); u=ss(.8,2.4,t); f.b(L4,1130,560,3.0,.0,a=.85*u,mul=(1,.86,.62),sh=.1); wind(f,t,6,a=.4); K1.draw(f,760,1030,None,t,dict(F=('at',18,-78-6*abs(sin(t*2.4))),R=(.2,.4),nod=.03),mood=1,fh='fist'); embers(f,t,14)
        elif t<6.02: off=t*820; f.b(B,0,0); f.b(sunp(RED,YEL,110),1500,190,1.4,t*.1,d=.1); drift(f,c,((200,120,.9,-90),(1300,330,.7,-70)),t); strip(f,h2,off*.35,640,.5); f.b(li,560,470+14*sin(t*12.5),1.5,.05*sin(t*12.5),sy=1+.03*sin(t*12.5+1),mul=(1,.93,.8)); strip(f,h,off,780); go(f,K_,1080,800,t,1.2); wind(f,t,5)
        elif t<8.9:
            f.b(B2,0,0); strip(f,h2,300,620,.5,mul=(.7,.6,.6)); [E[i%2].at(f,1500+i%6*90+i//6*44,660+i//6*34,.55,t+i,'guard',it=.6,mul=(.55,.45,.5)) for i in range(12)]; strip(f,h,200,790,mul=(.8,.75,.75)); [q.at(f,x,y,.8,t+i,ps,nod=.2,mul=(.7,.66,.7)) for i,(q,x,y,ps) in enumerate(zip(O,(130,310,480,630),(800,826,800,826),('sleepy','think','sitrest','sleepy')))]
            u=back(6.2,6.8,t); Ks.at(f,960,lerp(900,812,u),None,t,blend('sad',dict(F=(3.9,3.35),R=(1.45,1.6),bend=-.05),ss(6.3,6.9,t)),it=.25,rh='point')
        else:
            v=(t-9.6); off=t*700; f.b(B2,0,0); f.b(sunp(ORNG,YEL,110),420,230,1.4,d=.2); strip(f,h2,off*.35,620,.5,mul=(.8,.7,.7)); strip(f,h,off,790); f.cam=(f.cam[0]+shake(t,9.6,24)+shake(t,10.5,18),f.cam[1],f.cam[2]); x=lerp(300,1000,ss(8.9,9.7,t)); r=rn(3)
            for i in range(14):
                t1=9.6+(i%7)*.13+(i//7)*.75; d=t-t1; X=1240+(i%7)*105; y=812-(i%3)*14
                if d<0: E[i%2].at(f,X+(9.6-t)*160*(t<9.6)+(i//7)*700*clamp((10.4-t)/.8,0,1),y,None,t+i,'guard',it=.7)
                elif d<1.3: E[i%2].draw(f,X+d*r.uniform(200,700),y-160-d*r.uniform(500,1000)+d*d*1100,None,t,'cheer',it=1.,lean=d*r.uniform(-6,7),mood=3)
            go(f,Kr,x,812,t,1.3); swoosh(f,x+200,540,300,.35,((t-9.55)%.75)/.5 if t>9.55 else -1); burst(f,x+330,560,1.6,(t-9.6)/.5); burst(f,x+330,540,1.4,(t-10.4)/.5)
    return pic
@redo('c3',cam=[(0,960,425,1.0,960,425,1.03),(4.1,960,425,1.0,960,400,1.1),(6.02,960,425,1.02,960,425,1.05),(9.7,960,425,1.02,960,410,1.12)],light=[(-1,HALL),(4.1,WARM),(9.7,CLOSE)])
def _():
    B=hall2('c3','#2f5a4a','#8a4a30','#a83a2a'); g0=Fig('gumbe',1.9,1,'stand',4); g=Fig('gumbe',2.1,1,'sit',2,rhold=CUP); sm=[(Fig(n,.95,fl,'sit',0),x) for n,fl,x in(('folk',1,250),('elder',1,470),('folk',-1,1460),('singer',-1,1690))]; G=Fig('gumbe',4.2,1,'ride',2,rhold=CUP); sv=Fig('savar',1.5,1,'stride',1,hold=BIGAXE); st=mk('stone2',520,400,260,340,lambda c:(c.fill(cr([(-220,10),(-205,-150),(-70,-290),(110,-260),(225,-110),(220,10)]),GREY,INK,7,h=30,r=70),c.cord(spiral(0,-130,60,1.5),7,INK),c.cord(spiral(-120,-60,26,1.3),5,INK),c.cord(spiral(130,-60,26,1.3,2),5,INK)),1.5); S4=Fig('savar',4.2,1,'ride',5,hold=IT('axG2',axe(118,0,60),230)); B3=bg('#2a1c1c','#a8502a',key='c3c'); bx=mk('axeb',620,700,120,560,lambda c:(c.push(0,0,0,3.2),axe(150,0,60)(c),c.pop()))
    def pic(f,t):
        if t<4.1:
            f.b(B,0,0); q=t>2.4; z=out(2.4,3.0,t); f.cam=(f.cam[0]+shake(t,2.4,26,.7),f.cam[1]+shake(t,2.42,14,.6),f.cam[2])
            for i,(m,x) in enumerate(sm): s=-1 if i<2 else 1; hop=abs(sin(pi*clamp((t-2.4)/.55,0,1)))*150; m.at(f,x+s*70*z*q,800-hop*q,None,t+i,'cheer' if 2.4<t<3.1 else 'sitrest',mood=3 if q else 0,lean=(-s*.35*sin(pi*clamp((t-2.4)/.55,0,1))))
            if not q: v=ss(1.9,2.4,t); g0.at(f,lerp(1180,960,ss(0,1.8,t)) if 0 else 960,lerp(812,870,v),1.9,t,dict(F=(-1.0,.62),R=(1.0,-.52),bend=.03+.1*v)) 
            else: g.at(f,960,812,None,t,dict(F=(-.7,.6),R=(1.3,2.1)),rit=.05,lean=0); [dust(f,960+s*260,810,t,1.8,dirn=s) for s in(-1,1)] if t<3.6 else None
        elif t<6.02: u=max(0,sin((t-4.1)*3.2)); f.b(B,0,-60,1.); f.b(glow('#ffb860',800,500),960,300,1.3,a=.22); G.draw(f,900,1000,None,t,dict(F=('at',20,-62+3*sin(t*9)),R=(lerp(.7,1.35,u),lerp(1.9,2.55,u)),bend=-.05,nod=-.10*u),rit=lerp(.1,-.7,u),mood=2)
        elif t<9.7:
            f.cam=(f.cam[0]+shake(t,7.9,34,.8),f.cam[1]+shake(t,7.93,18,.7),f.cam[2]); f.b(B,0,0); q=ss(7.72,7.9,t); z=ss(7.9,8.7,t)
            for sg in(-1,1): f.b(film.half(st,sg),1330+sg*150*z,800,1.05,sg*.34*z)
            P=blend(dict(F=(3.85,3.0),R=('item',-120),bend=-.20,nod=-.1),dict(F=(1.55,1.35),R=('item',-90),bend=.36,nod=.1),q); P['R']=('item',-110); sv.at(f,760,812,None,t,P,it=lerp(-1.1,1.35,q)+.10*sin(t*3)*(t<7.6)); swoosh(f,1010,430,390,.15,(t-7.74)/.4); burst(f,1330,470,2.2,(t-7.9)/.6,YEL,16)
            if t>7.9: [f.b(st,1330+(i-3.5)*170*(t-7.9)*1.6,560-(t-7.9)*(700-i%3*120)+(t-7.9)**2*1100,.10+.05*(i%3),(t-7.9)*(3+i)) for i in range(8)] if t<9.4 else None
        else: f.b(B3,0,0); embers(f,t,14); S4.draw(f,1080,980,None,t,dict(F=('at',-10,-62),R=(.1,.3),nod=.02),it=-.86,mood=5 if t<10.6 else 4)
    return pic
@redo('c4',cam=[(0,960,425,1.0,960,425,1.07),(3.2,960,425,1.04,960,425,1.),(6.02,960,425,1.0,960,400,1.09),(9.,960,425,1.02,960,425,1.0)],light=[(-1,WARM),(6.02,CLOSE),(9.,WARM)])
def _():
    B=bg('#c9643f','#f0c98a'); B2=bg('#3a5a7a','#e8b8a0',key='c4c'); h=hills('#5a3a5a',GOLD,60,8); h2=hills('#8a4a5a','#f0c98a',150,2); g0=gerp(k=1.4); fa=Fig('elder',1.2,1,'stride',-1); S0=R_('sanal','wave',None,1,1.2,gait='stand',look=-1,mood=-1); S1=R_('sanal','high','flag',1,.6,cp=NAVY); m=Fig('mingyan',3.3,1,'sit',4); m2=Fig('mingyan',1.45,1,'sit',4); bl=tree('#f2a0b4',WHITE,BRWN,2.,3,'#fbe3ea'); g=[(Fig('girl',1.,1,'sit',4),190,790,'chin'),(Fig('folkw',1.,1,'sit',4),390,816,'chest'),(Fig('girl2',1.,-1,'sit',4),1500,816,'chin'),(Fig('gumbe',1.15,-1,'sit',-1),1740,790,'pray')]; pt=leaf(1.,'#f2a0b4'); sw=swan(.6,-1); h3=hills('#4f8a6a',GOLD,50,4); hs=hills('#2a1424','#7a2f3a',80,6,orn=False)
    def pic(f,t):
        if t<3.2: f.b(B,0,0); f.b(sunp(ORNG,YEL,100),1450,300,1.7,t*.05,d=.2); strip(f,h2,300,620,.5); strip(f,h,100,780); f.b(g0,190,770,1.5); fa.at(f,520,806,None,t,'plead'); f.b(S0[int(t*20)%30],lerp(1120,1200,ss(0,3,t)),560,1.25)
        elif t<6.02: u=(t-3.2)/2.8; f.b(B,0,0); f.b(sunp(ORNG,YEL,150),1000,450,2.4,t*.05,d=.2); strip(f,h2,t*40,700,.6,mul=(.75,.5,.5)); strip(f,hs,t*150,770); f.b(S1[int(t*60)],lerp(560,1240,u),588,.62,mul=(.24,.13,.18)); dust(f,lerp(560,1240,u)-70,700,t,.6,'#a8603a')
        elif t<9.: f.b(B2,0,0); f.b(glow('#ffe0b0',700,500),960,330,1.3,a=.35); f.b(bl,1650,900,1.9,.01*sin(t)); play(f,m,830,740,t,mood=2 if int(t*1.6)%2 else 4,sleep=int(t*1.6)%2==0); [f.b(pt,(i*233+t*90)%2100-80,((t*.2+i*.137)%1)*980-60,.9,t*1.4+i,sh=.2) for i in range(16)]
        else: f.b(B2,0,0); f.b(sunp(ORNG,YEL,100),960,330,2.2,t*.05,d=.2); strip(f,h2,300,620,.5,mul=(.9,.9,1.05)); strip(f,h3,0,780); f.b(bl,560,790,1.0); f.b(bl,1360,790,.95); play(f,m2,930,742,t,mood=2); [q.at(f,x,y,None,t+i,ps,lean=.05*sin(t*1.6+i)) for i,(q,x,y,ps) in enumerate(g)]; [tear(f,1690,570,t,t0,90,.7) for t0 in(9.6,10.6)]; [dswan(f,sw,1300+i*150-60*(t-9),150+i*40,.9,t+i*.4,-1) for i in range(3)]; [f.b(pt,(i*233+t*90)%2100-80,((t*.2+i*.137)%1)*980-60,.6,t*1.4+i,sh=.2) for i in range(14)]
    return pic
@redo('c5',cam=[(0,960,425,1.0,980,425,1.09),(3.1,960,425,1.05,960,425,1.),(6.02,960,425,1.0,960,410,1.10),(9.6,960,425,1.,960,425,1.05)],light=[(-1,DAY),(6.02,CLOSE),(9.6,WARM)])
def _():
    B=bg('#1f8a9a','#f0e0a8'); B2=bg('#7a4a3a','#f0c080',key='c5c'); B3=bg('#d9642f','#f6d08a',key='c5d'); A1=ride('aranzal',None,k=2.); A_=ride('aranzal',None,k=1.1); h=hills('#d98a3a',RED,50,8); h2=hills('#3f8f8a',IV,170,3); S=steed('aranzal',3.,-1,True); S2=steed('aranzal',1.,-1,True); j=Fig('jangar',3.,1,'ride',4); j2=Fig('jangar',.95,1,'stand',4); eg=eagle(1.3); hs=hills('#3a1a1c','#7a2f22',90,6,orn=False); tr=tree('#3a1a1c','#7a2f22','#3a1a1c',1.2,2,None)
    def pic(f,t):
        if t<3.1: f.b(B,0,0); strip(f,h2,t*700,700,.5); strip(f,h,t*2200,880); wind(f,t*1.6,10); f.b(A1[int(t*60)],820,760,2.5)
        elif t<6.02:
            u=(t-3.1)/2.9; off=t*1100; f.b(B,0,0); f.b(sunp(YEL,ORNG,90),1550,190,1.4,t*.1,d=.1); strip(f,h2,off*.3,620,.5); strip(f,h,off,790); wind(f,t,6,v=1100); f.b(mk('wndb',1200,420,600,210,lambda c:[c.cord(cr([(-560,q*60+60),(-260,q*56-30),(120,q*50+20),(380,q*44-20),(470,q*40-90),(400,q*36-130),(340,q*36-80)],False),10,IV) for q in(-1,0,1,2)]),lerp(760,240,u),400+16*sin(t*4),1.0,a=.9); dswan(f,eg,lerp(900,420,u),190+14*sin(t*3),1.1,t*1.4); go(f,A_,lerp(980,1330,u),800,t,1.35,dk=1.6)
        elif t<9.6: f.b(B2,0,0); f.b(glow('#ffe0a0',800,520),960,300,1.3,a=.4); dsteed(f,S,1690,640,3.,t*.6,-1,.42+.02*sin(t*1.4)); j.draw(f,620,870,None,t,dict(F=('w',985,560,1),R=('w',1090,640,1),nod=.12,bend=.08),sleep=t>8.); f.b(star(130,WHITE),300+0*t,190,.01)
        else: f.b(B3,0,0); f.b(sunp(YEL,ORNG,150),960,470,2.6,t*.05,d=.2); strip(f,h2,300,700,.6,mul=(.75,.5,.4)); strip(f,hs,500,790); mu=(.24,.13,.15); f.b(tr,1480,770,1.05); dsteed(f,S2,1090,592,.95,t,-1,.36+.03*sin(t),mul=mu); j2.at(f,850,772,None,t,dict(F=('w',985,560,1),R=(.2,.5),nod=.08),mul=mu)
    return pic
