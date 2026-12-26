from redo import *; from ch01 import play
@redo('d1',cam=[(0,960,425,1.0,960,400,1.10),(3.3,960,425,1.03,960,425,1.),(6.02,960,425,1.0,960,410,1.08),(9.,960,425,1.0,960,425,1.05)],light=[(-1,HALL),(3.3,DAY),(6.02,HALL),(9.,WARM)])
def _():
    B=hall2('d1','#2a4a7a','#c8954a',win=True); B2=bg('#4a9ad0','#f0e0b0'); B3=bg('#7a3a4a','#e8a060',key='d1c'); J=Fig('jangar',2.7,1,'ride',4); K=Fig('khongor',2.7,-1,'ride',4); T=Fig('tseej',3.1,1,'ride',3); J2=Fig('jangar',2.3,1,'ride',0); JR=R_('jangar','reins',None,1,1.1,cp=RED); JW=R_('jangar','wave',None,1,1.,gait='walk',cp=RED); h=hills('#5aa850',GOLD,60,4); h2=hills('#8ac070',IV,150,3); p=palace(.8); K2=Fig('khongor',1.05,1,'stand',2); hs=hills('#3a1a2c','#7a2f3a',90,6,orn=False); T2=Fig('tseej',1.6,1,'stand',-1,hold=IT('stick',lambda c:c.cord(cr([(0,150),(0,-30),(-14,-48),(-28,-34)],False),9,BRWN),180)); fw=[Fig(n,.8,1,'stand',2) for n in('folk','girl','wife2')]
    def pic(f,t):
        if t<3.3:
            f.b(B,0,0); u=ss(.5,1.1,t); J.draw(f,640,860,None,t,blend('rest',dict(F=(1.35,1.5),R=(.1,.4),bend=.06),u),nod=.03); K.draw(f,1210,880,None,t,dict(F=('at',36,-60),R=(.1,.3),over=0,nod=.12-.10*ss(1.2,1.8,t),bend=.03),look=1); 
        elif t<6.02: u=(t-3.3)/2.7; f.b(B2,0,0); f.b(sunp(),1560,180,1.2,t*.1,d=.2); strip(f,h2,300+t*30,620,.5); f.b(p,250-70*u,770,1.); strip(f,h,t*60,780); [q.at(f,x-90*u,806,None,t+i,'cheer') for i,(q,x) in enumerate(zip(fw,(90,210,330)))]; K2.at(f,480-90*u,812,None,t,dict(F=(3.8+.2*sin(t*8),3.3+.4*sin(t*8)),R=(-.2,.2)),mood=2); go(f,JR,lerp(900,1500,u),812,t,1.15); meadow(f,0,14,t,lambda x:830)
        elif t<9.: f.b(B,0,0); u=ss(7.6,8.2,t); J2.draw(f,1450+60*u,880,None,t,dict(F=('at',20,18),R=(.5,1.2),bend=-.04),look=-1 if 7<t<7.7 else 1,mood=0); T.draw(f,680,900,None,t,dict(F=(1.35+.05*sin(t*6),2.75+.12*sin(t*6)),R=('at',30,-60),bend=.12,nod=.03*sin(t*6)),fh='flat')
        else: u=(t-9)/3; f.b(B3,0,0); f.b(sunp(ORNG,YEL,130),1330,470,2.3,t*.05,d=.2); strip(f,hs,t*40,770); f.b(JR[int(t*60)],lerp(1080,1500,u),650,.5,mul=(.26,.13,.18)); dust(f,lerp(1010,1430,u),745,t,.5,'#a8603a'); T2.at(f,430,1010,1.9,t,dict(F=(.9,.35),R=('at',14,-40),nod=.14,bend=.10),it=0.)
    return pic
@redo('d2',cam=[(0,960,425,1.02,960,425,1.),(3.,960,425,1.0,960,380,1.14),(6.02,960,425,1.0,960,425,1.05),(9.1,960,425,1.04,960,425,1.0),(10.7,960,425,1.,960,425,1.05)],light=[(-1,FIREL),(6.02,GRIM),(10.7,MOONL)])
def _():
    B=hall2('d2','#4a2a5a','#6a3a4a','#8a3a5a'); B2=bg('#5a2a4a','#d9764a'); B3=bg('#141a3e','#4a3a6a',key='d2n'); a_=Fig('girl2',1.3,-1,'sit',2,rhold=CUP); b_=Fig('foe',1.5,1,'sit',2,rhold=CUP); K=Fig('khongor',4.,1,'ride',0); Kb=Fig('khongor',2.5,1,'ride',3); Kw=Fig('khongor',1.55,1,'stride',1); Fw=Fig('foe',1.6,-1,'stride',1); Kl=Fig('khongor',1.55,1,'stride',1); Ff=Fig('foe',1.5,-1,'walk',3); Ke=Fig('khongor',1.35,1,'stand',-1); h=hills('#3a2035','#d9764a',50,8); mt=mts('#4a2848','#d9764a',220,5,None); hn=hills('#1f2448','#6a70a8',50,8); th=throne(1.5); hm=mk('ftop',200,170,100,140,lambda c:(c.push(0,120,0,1.6),H_['foe'] and None,c.pop())); jr=mk('jar',300,360,150,330,lambda c:c.fill(circ(0,-100,60),RED,GOLD,5)); sm=moonp(60); sn=sunp(ORNG,YEL,60)
    lance_=spearp(l=420,broken=1); lance2=spearp(l=420,broken=2)
    def pic(f,t):
        if t<3.: f.b(B,0,0); f.b(th,1240,800,1.25); lantern(f,860,-30,t); lantern(f,1650,-30,t); u=max(0,sin(t*2.6)); b_.draw(f,1330,690,None,t,dict(F=(.6,1.2),R=(1.1,1.9+.5*u),bend=.02)); a_.draw(f,1090,715,None,t,dict(F=('w',1230,560,1),R=(1.2,2.2),bend=-.02),mood=4); Kb.draw(f,330+20*ss(0,3,t),950,None,t,dict(F=(.2,.4),R=(.5,1.1),bend=-.08))
        elif t<6.02: f.b(B,0,-40); f.b(glow('#ff6a3a',800,500),960,400,1.3,a=.42*ss(4.4,5.2,t)); q=ss(4.2,4.7,t); embers(f,t,int(14*q)); K.draw(f,930,1010,None,t,dict(F=blend(dict(F=(-.1,.2)),dict(F=('at',18,-82)),q)['F'],R=blend(dict(R=(.2,.3)),dict(R=('at',44,-34)),q)['R'],nod=.10*q),mood=-1 if t<4.4 else 1,rh='fist',fh='fist')
        elif t<9.1:
            f.b(B2,0,0); v=(t-6)*2.6; [f.b(q,960+760*cos(v+o-1.5),560+470*sin(v+o-1.5),1.5,d=.3) for q,o in((sn,0),(sm,pi))]; strip(f,mt,200,700,.4); strip(f,h,0,770); grapple(f,Kw,Fw,960,815,t); [dust(f,960+s*170,810,t+s*.2,1.3,dirn=s) for s in(-1,1)]
        elif t<10.7:
            f.b(B2,0,0); f.b(sunp(RED,YEL,110),960,420,2.2,t*.05,d=.2); strip(f,mt,200,700,.4); strip(f,h,0,770); f.cam=(f.cam[0]+shake(t,10.35,32),f.cam[1]+shake(t,10.38,18),f.cam[2]); u=clamp((t-9.7)/.65,0,1); P=blend(dict(F=(3.5,3.2),R=(2.9,3.1),bend=-.08),dict(F=(1.7,1.6),R=(1.3,1.4),bend=.36),ss(9.65,10.0,t)); Kl.at(f,820,815,None,t,P)
            if u<=0: Ff.draw(f,790+10*sin(t*20),330,None,t*2,'cheer',lean=-1.35)
            else: Ff.draw(f,lerp(790,1480,u),lerp(330,700,u*u)-160*sin(pi*u),None,t*2*(u<1),'cheer',lean=-1.35-3.4*u,sleep=u>=1); 
            burst(f,1490,740,2.2,(t-10.35)/.5); dust(f,1490,800,t,2.4) if t>10.35 else None
        else: f.b(B3,0,0); stars(f,t,12,40,460); f.b(moonp(),1450,190,1.3,d=.2); strip(f,mts('#262c5a','#6a70a8',220,5,None),200,700,.4); strip(f,hn,0,770); Ke.at(f,850,815,None,t,'sad'); f.b(lance_,1050,800,.8,-.12); f.b(lance2,1040,770,.8,.22); f.b(flower(PINK,1.),1240,806,1.1,1.5); [f.b(leaf(1.,'#f2a0b4'),1200+i*34,816-i%2*14,.5,i) for i in range(4)]
    return pic
@redo('d3',cam=[(0,960,425,1.,960,425,1.06),(3.2,960,425,1.05,960,440,1.0),(6.02,960,425,1.0,960,425,1.05),(9.,960,425,1.0,960,410,1.10)],light=[(-1,WARM)])
def _():
    B=bg('#f0b45a','#e8c890'); h=hills('#d99a4a','#a8603a',90,6); h2=hills('#e8b86a','#c8803a',150,3); R=ride('grey','khongor','sad',1,.6,None,gait='walk',mood=-1,sadc=RED,sleep=True); S=steed('grey',1.05,1,True,neck=.75,legs=(1.25,1.0,1.1,1.0)); kk=Fig('khongor',1.25,1,'kneel',-1); kl=Fig('khongor',1.3,1,'stand',0); K=Fig('khongor',3.6,1,'ride',0); sw=swan(1.3,-1); sw3=swan(2.6,-1); bn=mk('skull',160,120,80,60,lambda c:(c.fill(cr([(-50,-20),(-10,-36),(40,-10),(60,10),(30,22),(-30,20)]),IV,INK,4,h=10,r=16),c.fill(circ(-12,-8,8),INK,h=0,r=3))); sd=mk('shad',300,60,150,30,lambda c:c.fill(circ(0,0,130,22),'#8a5a2a',h=0,r=3)); cl=cloud('#fff3d8',GOLD)
    def pic(f,t):
        if t<3.2: f.b(B,0,0); f.b(sunp(RED,YEL,130),1250,260,2.0,t*.08,d=.2); strip(f,h2,300,600,.5); strip(f,h,900,740); u=t/3.2; f.b(R[int(t*18)],lerp(640,860,u),618,.62); [f.b(mk('pr',30,16,15,8,lambda c:c.fill(circ(0,0,10,5),'#a8703a',h=0,r=2)),lerp(640,860,u)-90-i*52,742+i*3,.9,sh=0) for i in range(11)]; f.b(bn,1560,800,1.7); wind(f,t,3,'#fff0c8',700,480,700,.5)
        elif t<6.02: f.b(B,0,0); f.b(sunp(RED,YEL,130),960,210,2.2,t*.08,d=.2); strip(f,h2,300,620,.5); strip(f,h,900,770); u=ss(3.5,4.1,t); w=ss(4.3,4.9,t); dsteed(f,S,560,lerp(600,700,u),1.15,t*.3,nod=.30*u,rot=.05*u); [kk.at(f,1080,815,None,t,'sad',lean=.1+.0*w) if t<4.5 else kl.draw(f,1140,lerp(700,768,w),None,t*.3,dict(F=(.3,.5),R=(.2,.4)),lean=pi/2*lerp(.45,.97,w),sleep=True)]; dust(f,1240,806,t,1.6) if 4.7<t<5.7 else None; wind(f,t,3,'#fff0c8',700,480,700,.5)
        elif t<9.:
            f.b(B,0,0); f.b(sunp(RED,YEL,130),960,210,2.2,t*.08,d=.2); strip(f,h2,300,620,.5); strip(f,h,900,770); dsteed(f,S,560,700,1.15,t*.3,nod=.30-.16*ss(8,8.8,t),rot=.05); kl.draw(f,1140,768,None,t*.3,dict(F=(.3,.5),R=(.2,.4)),lean=pi/2*.97,sleep=True)
            for i in range(3): v=out(6.1+i*.3,8.3+i*.3,t); f.b(sd,(560,1000,1340)[i],824,1.*v+.01,a=.4*v,sh=0); dswan(f,sw,lerp(2300,(700,1180,1480)[i],v),lerp(60,(520,560,610)[i],v)+10*sin(t*2+i),1.2,t+i*.3,-1,fl=1-.7*ss(8,8.8,t))
        else: f.b(B,0,0); f.b(glow('#fff0b8',800,520),960,330,1.3,a=.5); f.b(cl,1500,140,2.,d=.6); K.draw(f,520,930,None,t*.5,dict(F=('w',770,650,1),R=('w',800,630,1),bend=-.20,nod=-.20),sleep=t<10.6,mood=4,look=1); dswan(f,sw3,1330+8*sin(t),540+12*sin(t*1.6),2.5,t*.7,-1,rot=.10,fl=.5); [f.b(drop(YEL,2.),lerp(1060,790,((t*.5+i/4)%1)),lerp(330,600,((t*.5+i/4)%1)**2),.75,.6,a=min(1,4*(1-(t*.5+i/4)%1)),sh=.2) for i in range(4)]
    return pic
@redo('d4',cam=[(0,960,425,1.0,960,440,1.06),(3.,960,400,1.05,960,460,1.0),(6.02,960,425,1.0,960,425,1.10),(8.8,960,460,1.05,960,400,1.0)],light=[(-1,DAY),(3.,(960,120,900,1.10,.32,(.86,1.,1.10))),(6.02,(960,120,900,1.16,.40,(.90,1.,1.08))),(8.8,WARM)])
def _():
    B=bg('#e88a5a','#f7d9a0'); U=bg('#125a86','#04142c',key='d4u'); w=waves('#1b6f94','#7fd0dc',IV); wh=whale(1.4,-1); wh2=whale(2.4,1); k=Fig('khongor',1.25,1,'ride',3); ks=Fig('khongor',1.15,1,'kneel',3); K=Fig('khongor',3.1,1,'ride',1); S=steed('grey',1.15,1,True); S2=steed('grey',1.5,1,True); h=hills('#d99a4a','#a8603a',40,6); jw=mk('jaw',900,520,450,260,lambda c:(c.fill(cr([(-420,-20),(-300,-190),(0,-240),(300,-190),(420,-20),(0,40)]),'#27506e',INK,7,h=24,r=60),c.fill(cr([(-380,0),(-250,190),(0,240),(250,190),(380,0),(0,60)]),'#e8e2d0',INK,7,h=20,r=50),[c.fill(np.array([(x-24,-14),(x+24,-14),(x,46)],float),IV,INK,3,h=6,r=9) for x in range(-300,301,75)],[c.fill(circ(s*250,-120,24),YEL,INK,5,h=9,r=12) for s in(-1,1)])); sp=splash() if 'splash' in globals() else None; Kp=Fig('khongor',1.2,1,'stride',1)
    def pic(f,t):
        if t<3.:
            f.b(B,0,0); f.b(sunp(ORNG,YEL,110),420,230,1.5,t*.1,d=.2); strip(f,w,t*30,440,.7); u=ss(.3,1.,t); g=ss(1.5,2.1,t); f.b(jw,1060,lerp(1050,640,g),1.0,.04*sin(t*5)); y=lerp(500,540,g)+14*sin(t*2.4); dsteed(f,S,560,y+10,1.1,t,1,.55+.05*sin(t*5)); k.draw(f,1060,y+70,None,t,dict(F=(3.7+.2*sin(t*9),3.2),R=(2.7,3.0+.2*sin(t*8)),bend=.05*sin(t*7)))
            for i in range(3): strip(f,w,(t*(40+i*22)*(1 if i%2 else -1))+i*70,570+i*84+10*sin(t*1.4+i),1.+.05*i)
        elif t<6.02:
            f.b(U,0,0); [f.b(glow('#5ab0d8',120,520),300+i*420,120,1.3,.18,a=.22) for i in range(4)]; u=(t-3)/3; x=lerp(760,1080,u); y=lerp(180,520,u); f.b(wh,x+360,y+160,1.2,.42+.05*sin(t*3)); bubs(f,t,x-300,x+420,16); ks.draw(f,x-70,y,1.15,t,dict(F=(-2.7,-2.9+.1*sin(t*7)),R=(-2.2,-2.6),bend=-.05),lean=-.55)
        elif t<8.8:
            f.b(U,0,0); [f.b(glow('#5ab0d8',120,520),300+i*420,120,1.3,.18,a=.35) for i in range(4)]; bubs(f,t,500,1500,14); q=ss(6.6,7.4,t); g=t>7.4; f.b(wh2,560,960+70*g*ss(7.4,8.4,t),1.,-.30+.03*sin(t*2)); f.b(tail(),1190,lerp(-660,-110,q),1.6,.05*sin(t*2.4)*(not g)-.02); K.draw(f,880,930-30*ss(7.6,8.8,t),None,t,dict(F=('at',38,30) if 0 else (.2,.6),R=('w',1180,lerp(330,300,ss(7,7.5,t)),1),nod=-.10,bend=.05),rh='fist' if g else 'open',mood=1 if g else 3); f.b(glow('#ffffff',90),1190,310,1.6,a=.4*sin(pi*clamp((t-7.35)/.5,0,1)))
        else:
            f.b(B,0,0); f.b(sunp(ORNG,YEL,130),1420,300,2.0,t*.05,d=.2); strip(f,w,t*30,560,.7); u=ss(8.8,10.4,t); x=lerp(560,900,u); y=lerp(770,540,u); f.b(wh,250,lerp(700,980,ss(9.3,10.6,t)),1.1,-.5); tx,ty=x-20,y-40; f.b(tail(),x+230,y-70,1.12,1.18+.03*sin(t*6),d=1.2); Kp.draw(f,x-190,y+30,None,t,dict(F=('w',x-85,y+52,1),R=('w',x-60,y+40,1),bend=.3),lean=-.55*(1-u)); dsteed(f,S2,x+430,y-60,1.35,t,1,.5+.06*sin(t*6),rot=-.10*(1-ss(10,10.8,t)))
            for i in range(2): strip(f,w,(t*(40+i*22)*(1 if i%2 else -1))+i*70,690+i*84+10*sin(t*1.4+i),1.+.05*i)
            for i in range(16): v=((t*.9+i*.137)%1); f.b(drop('#7cc6e8'),x-160+(i-8)*44*v*1.6,y+120-300*sin(pi*v)*(.5+.1*(i%5)),.8,a=1-v,sh=.2)
    return pic
@redo('d5',cam=[(0,960,425,1.0,960,410,1.08),(3.,960,425,1.02,960,425,1.),(6.02,960,425,1.,960,440,1.08),(9.,960,425,1.02,960,410,1.1)],light=[(-1,DAY)])
def _():
    B=bg('#4a9ab0','#d9e0a0'); h=hills('#5fa050',GOLD,60,4); h2=hills('#8ac070',IV,140,3); p=palace(.62,(TURQ,GOLD,BLUE,IV),'cz',4); k=Fig('khongor',2.6,1,'ride',4); b3=Fig('boy',2.5,1,'ride',4); b=Fig('boy',1.5,1,'walk',2); bs=Fig('boy',1.7,1,'kneel',0); bl=Fig('boy',3.2,1,'ride',2); O=[Fig('boy2',1.7,-1,'kneel',0),Fig('boy3',1.5,-1,'sit',3),Fig('boy2',1.4,1,'sit',3)]; O3=[Fig('boy2',2.2,-1,'ride',3),Fig('boy3',2.2,-1,'ride',-1)]; sg=[shagai(c) for c in(IV,'#e8a0a0','#9ad0c0',YEL)]; gr=mk('grnd',2240,420,160,20,lambda c:c.fill(np.array([(-200,0),(2100,0),(2100,420),(-200,420)],float),'#6fae58',GOLD,6,h=8,r=20)); rug=mk('rug',1300,260,650,130,lambda c:(c.fill(circ(0,0,600,96),'#a83a2a',GOLD,8,h=6,r=16),c.cord(circ(0,0,540,78),5,GOLD,True)))
    def pic(f,t):
        if t<3.: 
            f.b(B,0,0); strip(f,h2,300,640,.5); f.b(p,1560,700,.8,d=.7); strip(f,h,0,800); z=ss(1.7,2.0,t)
            if t<1.85: k.draw(f,820,900,None,t,dict(F=('at',46,-150),R=(.2,.4),bend=.02,over=1),fh='point',look=1,mood=2)
            else: b3.draw(f,820,980,back(1.85,2.2,t)*2.5+.01,t,dict(F=('at',26,-138),R=(.2,.5),over=1),fh='fist')
            spark(f,820,480,(t-1.5)/.8,1.7,YEL,9)
        elif t<6.02: f.b(B,0,0); strip(f,h2,300,640,.5); f.b(p,1130,760,1.25,d=.8); strip(f,h,0,780); [q.at(f,x,815,None,t+i,ps,look=-1) for i,(q,x,ps) in enumerate(((Fig('boy2',1.2,-1,'stand',0),1330,'hips'),(Fig('boy3',1.2,-1,'stand',2),1520,'point'),(Fig('girl',1.2,-1,'stand',4),1700,'clasp')))]; b.at(f,lerp(260,1010,ss(3.,5.7,t)),822,None,t*1.5,dict(F=(.5*sin(t*9),.7),R=(-.5*sin(t*9),.3),nod=.04*sin(t*9))); meadow(f,0,12,t,lambda x:835)
        elif t<9.:
            f.b(B,0,0); strip(f,h2,300,540,.5); f.b(gr,0,600); f.b(rug,980,745,1.25); bs.at(f,480,850,None,t,dict(F=(.95,1.45),R=(.3,.9),bend=.44,nod=.02)); O[2].at(f,1010,650,1.2,t,'sitrest',mood=3 if t>7.6 else 0); O[0].at(f,1500,850,None,t,dict(F=('at',40,20),R=(.4,1.),bend=.34,nod=.08)); O[1].at(f,1740,800,None,t,'chin')
            for i in range(12):
                t1=6.7+(i%4)*.5; X=820+(i%6)*92; Y=730+(i//6)*56+(i*37)%24; d=t-t1; hit=i%3==0; v=clamp(d/.35,0,1); f.b(sg[i%4],X+(120*v if hit and d>0 else 0),Y-60*sin(pi*v)*hit,1.05,i+v*6*hit)
            for j in range(4): t1=6.35+j*.5; v=(t-t1)/.35; (0<v<1) and f.b(sg[3],lerp(660,820+((j*4)%6)*92,v),lerp(735,730+((j*4)//6)*56,v),1.05,v*9); burst(f,830+((j*4)%6)*92,735+((j*4)//6)*50,.55,(v-1)/.9)
        else:
            f.b(B,0,0); strip(f,h2,300,640,.5); strip(f,h,0,700); [q.draw(f,x,960,None,t+i,ps) for i,(q,x,ps) in enumerate(((O3[0],1330,dict(F=('at',40,-150),R=(.3,.5),over=1)),(O3[1],1640,'chin')))]; bl.draw(f,620,1010+6*sin(t*9),None,t,dict(F=(.55,1.9),R=(.6,2.0),bend=-.04,over=1)); r=rn(4)
            for j in range(9):
                for i in range(9-j): f.b(sg[(i+j)%4],620-200+i*50+j*25,850-j*30,.95,(i*3+j)*.7)
            [f.b(sg[i%4],620+(i-2)*120,420-abs(sin(t*3+i*.8))*160,.9,t*5+i) for i in range(5)]
    return pic
@redo('d6',cam=[(0,960,425,1.0,960,425,1.05),(3.1,960,425,1.,960,400,1.12),(6.02,960,425,1.0,960,425,1.05),(9.,960,425,1.0,960,400,1.12)],light=[(-1,NIGHT),(3.1,(960,360,760,1.20,.42,(1.02,1.,1.04)))])
def _():
    B=bg('#1d2f66','#7a5aa0'); h=hills('#2f3a6a','#8fa0d8',60,4); mt=mts('#2a3468','#8fa0d8',230,3,'#a8b0e0'); tw=mk('glass3',760,1000,380,900,lambda c:(c.fill(np.array([(-280,0),(-250,-600),(250,-600),(280,0)],float),'#6fc0cf',IV,8,h=8,r=26,tex='silk',gloss=.5),c.fill(np.array([(-110,-250),(-110,-430),(0,-520),(110,-430),(110,-250)],float),'#2a2f5a',GOLD,8,h=3,r=8,tex='silk'),c.fill(cr([(-340,-590),(-260,-650),(0,-840),(260,-650),(340,-590),(0,-572)]),TURQ,GOLD,7,h=16,r=34),[c.cord(spiral(s*140,-640,30,1.4,0,s),6,GOLD) for s in(-1,1)],c.fill(limb([(-140,-240),(140,-240)],[16,16]),RED,GOLD,5,h=9,r=14))); g=Fig('gerenzel',1.0,-1,'ride',4); bd=Fig('boy',1.0,1,'stand',0); g1=Fig('gerenzel',2.9,-1,'ride',4); b1=Fig('boy',2.6,1,'ride',3); g2=Fig('gerenzel',2.4,-1,'ride',4); b2=Fig('boy',2.2,1,'ride',0); k=Fig('khongor',2.9,1,'ride',4); g3=Fig('gerenzel',2.8,-1,'ride',4); sw=swan(1.3); wh=whale(.8); wv=waves('#1b6f94','#7fd0dc',IV)
    def pic(f,t):
        f.b(B,0,0); stars(f,t,11,34,700)
        if t<3.1: f.b(moonp(),330,190,1.4,d=.2); strip(f,mt,200,600,.3); strip(f,h,0,780); f.b(tw,1330,800,1.); g.draw(f,1330,560,1.05,t,dict(F=('at',36,-128),R=(.5,1.3),bend=.10,nod=.14),look=1); bd.at(f,lerp(560,860,ss(.2,2.4,t)),822,1.0,t,dict(F=(.2,.5),R=(-.1,.2),nod=-.20*ss(2,2.6,t))); f.b(glow('#ffe0a0',200),1330,470,1.2,a=.3)
        elif t<6.02: u=ss(3.7,4.5,t); f.b(glow('#c8a0ff',800,500),960,380,1.2,a=.35); b1.draw(f,640,960,None,t,dict(F=(.1,.3),R=(.1,.3),nod=-.12)); g1.draw(f,1330,900,None,t,dict(F=('w',lerp(1130,850,u),lerp(700,560,u),1),R=(.2,.6),bend=.16,nod=.10),fh='flat',look=1)
        elif t<9.:
            memo(f,560,330,1.05,back(6.1,6.7,t),'#e8b86a'); u=back(6.2,6.8,t); dswan(f,sw,560,330+10*sin(t*2),1.15*max(u,.01),t) if u>0 else None; memo(f,1360,330,1.05,back(7.2,7.8,t),'#8ad0dc'); u=back(7.3,7.9,t); f.b(wh,1370,340+8*sin(t*1.6),.62*u,.05*sin(t)) if u>0 else None
            g2.draw(f,1010,990,None,t,dict(F=blend(dict(F=('at',26,-60)),dict(F=(1.5,1.9)),ss(6.2,6.8,t)*(1-ss(7.6,8.2,t)))['F'],R=(-.3-.0,-.4) if t<7.2 else (-1.3,-1.8),nod=.02),fh='flat',rh='flat')
        else:
            f.b(moonp(),960,300,3.2,d=.2); z=t>9.75
            if not z: b2.draw(f,660,1050,None,t,dict(F=(.4,.9),R=(.3,.7)))
            else: k.draw(f,680,910,None,t,dict(F=('w',985,700,1),R=('w',960,670,1),nod=.07,bend=.06))
            g3.draw(f,1260,900,None,t,dict(F=('w',955,690,1),R=('w',990,660,1),nod=.07,bend=.06)); spark(f,680,520,(t-9.45)/.8,1.7,YEL,9)
    return pic
from ch09 import archer
@redo('d7',cam=[(0,960,425,1.05,960,425,1.),(3.,960,425,1.,960,425,1.03),(6.02,960,425,1.0,960,425,1.06),(9.,960,425,1.0,960,425,1.05)],light=[(-1,DAY),(6.02,FIREL),(9.,WARM)])
def _():
    B=bg('#2f8fc0','#f5dc9a'); B2=bg('#7a1f3a','#e08a4a',key='d7f'); B3=bg('#d9704a','#f8dca0',key='d7e'); h=hills('#5aa850',GOLD,50,8); h2=hills('#8ac070',IV,140,3); A1=R_('sanal','flat',None,1,1.3); A2=ride('green','foe','flat',1,1.0,None,sadc=INK); A3=ride('bay','folk','flat',1,.9,None,sadc=BLUE); c=cloud(); sw=swan(1.5); g=gerp(); Rs=[R_(n,a,None,1,.8,cp=q) for n,a,q in(('khongor','reins',RED),('jangar','reins',RED),('savar','wave',None),('mingyan','reins',PURP))]; pn=[mk(f'pan{i}',700,900,350,450,lambda c,q=q:c.fill(np.array([(-318,-400),(318,-400),(318,400),(-318,400)],float),q,GOLD,12,h=10,r=30,tex='silk')) for i,q in enumerate(('#2f8fc0','#c8803a','#3f8a5a'))]; ar=Fig('khongor',1.5,1,'stride',1); bowp=mk('bow2',160,420,60,210,lambda c:c.cord(cr([(-20,-190),(30,-120),(40,0),(30,120),(-20,190)],False),12,BRWN)); tg=mk('targ',240,240,120,120,lambda c:[c.fill(circ(0,0,r),q,GOLD,5,h=6,r=10,tex='silk') for r,q in((100,IV),(66,RED),(30,YEL))]); w1=Fig('savar',1.25,1,'stride',1); w2=Fig('foe',1.15,-1,'walk',3); Rh=R_('sanal','cut','whip',1,.8); K2=Fig('khongor',1.35,1,'run',2); G2=Fig('gerenzel',1.25,-1,'stand',4); F_=[Fig(n,.95,fl,'run' if i%2 else 'stand',2) for i,(n,fl) in enumerate((('gumbe',1),('girl',1),('folk',-1),('wife2',-1)))]; hs=hills('#4a1f2c','#8a3a3a',80,6,orn=False)
    def pic(f,t):
        if t<3.: off=t*1500; f.b(B,0,0); f.b(sunp(),300,170,1.1,t*.1,d=.2); strip(f,h2,off*.35,600,.5); [f.b(mk('tugr',160,640,80,600,lambda c:(c.cord([(0,20),(0,-500)],10,BRWN),c.fill(np.array([(6,-490),(190,-440),(6,-390)],float)*np.array([.4,1]),RED,GOLD,4,h=6,r=9,tex='silk'))),(i*700-off)%2800-300,790,.8) for i in range(4)]; strip(f,h,off,780); u=t/3; go(f,A3,lerp(700,240,u),770,t,.95,20,dk=.8); go(f,A2,lerp(1000,620,u),790,t,1.1,9); go(f,A1,lerp(760,1240,u),815,t,1.25); wind(f,t,5)
        elif t<6.02:
            f.b(B2,0,0); X=(320,960,1600); u=[back(3.+i*.35,3.5+i*.35,t) for i in range(3)]
            for i in range(3): u[i]>0 and f.b(pn[i],X[i],425,.96*u[i])
            if u[0]>.9: f.b(Rh[int(t*50)],330,530+8*sin(t*3),.86); dust(f,200,712,t,1.)
            if u[1]>.9: q=clamp((t-4.6)/.16,0,1); f.b(tg,1178,498,.9); hx,hy=archer(f,ar,800,745,t,(4.6,),1.12); t>=4.6 and f.b(arrowp(l=170),lerp(hx,1040,q),lerp(hy,494,q),.9); burst(f,1178,498,1.,(t-4.76)/.5)
            if u[2]>.9: v=clamp((t-5.)/.4,0,1); w1.at(f,1520,740,None,t,blend(dict(F=(3.4,3.1),R=(2.9,3.1)),dict(F=(1.6,1.5),R=(1.3,1.4),bend=.3),v)); w2.draw(f,lerp(1530,1760,v),lerp(330,680,v*v),None,t*2,'cheer',lean=-1.35-2.*v); burst(f,1750,690,1.2,(t-5.4)/.5)
        elif t<9.:
            f.b(B2,0,0); [lantern(f,x,-40,t) for x in(260,660,1260,1660)]; strip(f,hills('#8a2a3a',GOLD,30,7),0,770); fire(f,960,800,1.5,t); [q.at(f,x,802-abs(sin(t*5+i))*18,None,t+i,'cheer' if i%2 else 'hips',lean=.05*sin(t*5+i)) for i,(q,x) in enumerate(zip(F_,(170,380,1560,1750)))]; K2.at(f,740,815-abs(sin(t*5))*16,None,t,dict(F=('w',960,470,1),R=(-.9,-1.6),bend=.03)); G2.at(f,1170,815,None,t,dict(F=('w',965,475,1),R=(.8,1.5),bend=.03,nod=.05)); embers(f,t,16)
        else:
            off=t*420; f.b(B3,0,0); f.b(sunp(ORNG,YEL,150),1240,420,2.6,t*.05,d=.2); strip(f,h2,off*.3,640,.5,mul=(.85,.6,.5)); strip(f,hs,off,780); u=(t-9)/3; [go(f,q,x+60*u,y,t,.72,i*9,dk=.7) for i,(q,x,y) in enumerate(zip((Rs[3],Rs[2],Rs[1],Rs[0]),(180,420,680,960),(782,800,790,812)))]; dswan(f,sw,1420+90*u,250+26*sin(t*1.7),1.5,t)
            [f.b(flower((RED,YEL,PINK,IV)[i%4]),2000-((t*.3+i/8)%1)*2200,140+(i*83)%400,.7,t+i,sh=.2) for i in range(8)]
    return pic
