from redo import *; from ch01 import play
def chain(f,L,t,gy,bob=18,sp=2.6,mood=2):       # a round dance, hand in hand; L: (figure, x)
    Y=[gy-abs(sin(t*sp+i*.9))*bob for i in range(len(L))]
    for i,(q,x) in enumerate(L):
        k=q.K; F=q.flip; a=(x+L[i-1][1])/2 if i else x-95*k; b=(x+L[i+1][1])/2 if i<len(L)-1 else x+95*k; ya=((Y[i]+(Y[i-1] if i else Y[i]))/2)-250*k*.95; yb=((Y[i]+(Y[i+1] if i<len(L)-1 else Y[i]))/2)-250*k*.95
        l,r=(('w',a,ya,1),('w',b,yb,1)); P=dict(F=l if F>0 else (*r[:3],1),R=r if F>0 else (*l[:3],1),bend=.05*sin(t*sp+i)); P['F']=(*P['F'][:3],-1); q.at(f,x,Y[i],None,t+i,P,mood=mood,lean=.05*sin(t*sp+i))
@redo('b1',cam=[(0,960,500,1.25,960,425,1.),(3.4,960,425,1.,960,430,1.08),(6.02,960,425,1.,980,425,1.06),(9.3,960,425,1.02,960,400,1.12)],light=[(-1,DAY),(9.3,WARM)])
def _():
    B=bg('#3aa5c4','#e3f2c4'); B2=bg('#f0a860','#f8e2b0',key='b1c'); h=hills('#4fa858',GOLD,70,4); h2=hills('#7cc06a',IV,120,2); mt=mts('#6fa8d0',IV,240,8); c=cloud(); g=gerp(k=1.2); tr=tree(k=1.6); bl=tree('#f2a0b4',WHITE,BRWN,2.,3,'#fbe3ea'); N=(('folk',1),('girl',-1),('mingyan',1),('folkw',-1),('gumbe',1),('girl2',-1),('elder',1),('wife2',-1)); L=[(Fig(n,.98,fl,'run' if i%2 else 'stand',2),150+i*230) for i,(n,fl) in enumerate(N)]; old=Fig('elder',1.25,1,'walk',-1,hold=IT('stick',lambda c:c.cord(cr([(0,150),(0,-30),(-14,-48),(-28,-34)],False),9,BRWN),180)); yg=Fig('folk',1.25,1,'run',2); F3=[Fig('girl',2.9,1,'ride',2),Fig('gumbe',3.0,-1,'ride',2),Fig('folkw',2.8,-1,'ride',2)]; hs=[ride(q,None,k=.5) for q in('white','bay','gold')]; sw=swan(.8); ln=lion(.7)
    def pic(f,t):
        if t<3.4:
            f.b(B,0,0); f.b(sunp(),1500,170,1.4,t*.1,d=.2); drift(f,c,((100,130,1.,14),(760,80,.8,10),(1300,250,.9,18)),t); strip(f,mt,100,560,.3); strip(f,h2,100,620,.5); [f.b(q[int(t*50+p)],(x+t*170)%2500-300,560+dy,.5,d=.6) for q,x,p,dy in zip(hs,(300,560,800),(0,13,21),(0,14,-8))]; f.b(tr,330,740,.8); [f.b(g,x,730,.7) for x in(1080,1360,1600)]; strip(f,h,0,770)
            for i in range(9): u=back(.2+i*.22,.9+i*.22,t); f.b(flower((RED,YEL,PINK,IV)[i%4],2.),110+i*215,890+i%2*30,(2.4+.4*(i%3))*max(u,.01),.07*sin(t*1.3+i),d=1.3)
            [dswan(f,sw,300+i*170+t*90,150+i*44,.8,t+i*.4) for i in range(3)]
        elif t<6.02:
            f.b(B,0,0); drift(f,c,((100,130,1.,14),(1300,170,.9,18)),t); strip(f,mt,100,540,.3); strip(f,h2,100,620,.5); strip(f,h,0,760); [q.H for q,_ in L]; chain(f,L,t,800); meadow(f,0,18,t,lambda x:835)
        elif t<9.3:
            f.b(B,0,0); strip(f,mt,100,540,.3); strip(f,h2,100,620,.5); strip(f,h,0,770); x=lerp(180,1500,(t-6.02)/3.1); z=x>930; f.b(bl,960,800,1.0,.01*sin(t))
            if not z: old.at(f,x,808,None,t*.8,dict(F=(.35,.9),R=(.1,.3),bend=.34,nod=-.1),it=.05)
            else: yg.at(f,x,808-abs(sin(t*6))*26,None,t*1.5,'cheer')
            f.b(bl,1010,830,.0001) ; [f.b(leaf(1.,'#f2a0b4'),760+i*47+50*sin(t+i),250+((t*.22+i*.137)%1)*580,.55,t*1.5+i) for i in range(12)]; burst(f,960,560,2.,(t-7.95)/.7,WHITE,14); meadow(f,0,12,t,lambda x:830)
        else:
            f.b(B2,0,0); f.b(sunp(ORNG,YEL,130),960,420,2.9,t*.06,d=.3); [q.draw(f,x,y+10*sin(t*6+i*1.4),None,t+i,dict(F=('at',18,-(66,84,78)[i]-3*sin(t*9+i)),R=(.2,.3),nod=.06*sin(t*6+i)),lean=l) for i,(q,x,y,l) in enumerate(((F3[1],1010,900,0.),(F3[0],420,960,.08),(F3[2],1570,960,.08)))]; [f.b(flower((RED,YEL,PINK,IV)[i%4]),(i*211)%1960+40*sin(t+i),-60+((t)*.24+i*.137)%1*960,1.1,t+i,sh=.2) for i in range(12)]
    return pic
@redo('b2',cam=[(0,960,425,1.,960,425,1.08),(6.02,960,560,1.25,960,400,1.)],light=[(-1,WARM)])
def _():
    B=bg('#e88a5a','#f7d9a0'); m=mountain(1500,760,'#e9e6f2',BLUE,WHITE); m2=mountain(760,420,'#8f8fc0',IV,None,seed=3); w=waves('#1b7f9c','#8fe0dc',IV); c=cloud(IV,RED); sw=swan(2.); s1=swan(1.); fi=pike(.7,1); g=gerp(k=.6); J=ride('aranzal','jangar','reins',1,.5,None,cp=RED); hl=hills('#4fa858',GOLD,46,4)
    def pic(f,t):
        f.b(B,0,0)
        if t<6.02:
            f.b(sunp(ORNG,YEL,130),1400,420,2.3,t*.05,d=.2); drift(f,c,((200,150,1.2,22),(1200,90,1.,16)),t,.4)
            for i in range(4): strip(f,w,(t*(40+i*30)*(1 if i%2 else -1))+i*70,520+i*88+10*sin(t*1.2+i),.8+.1*i)
            v=clamp((t-2.2)/1.5,0,1); f.b(fi,1500-v*260,820-330*sin(pi*v),1.,-1.0+2.*v,sx=-1) if 0<v<1 else None
            dswan(f,sw,lerp(520,980,t/6),330+22*sin(t*1.6),2.0,t*.8); dswan(f,s1,lerp(180,560,t/6),230+16*sin(t*1.5+1),1.1,t*.8+.5); dswan(f,s1,lerp(1050,1600,t/6),190+16*sin(t*1.5+2),.95,t*.8+1.)
        else:
            f.b(sunp(ORNG,YEL,110),480,250,1.7,t*.05,d=.2); f.b(m2,250,690,1.3,d=.5); f.b(m2,1700,690,1.2,d=.5); f.b(m,1010,720,1.,d=.6); drift(f,c,((0,330,1.5,30),(1000,260,1.1,22),(1700,420,1.6,34)),t,.7); strip(f,hl,300,740,.8); [f.b(g,x,740,.62) for x in(420,560,1480)]; f.b(J[int(t*50)],lerp(500,1150,(t-6)/6),660,.42)
            for i in range(2): strip(f,w,(t*(26+i*16)*(1 if i%2 else -1))+i*70,755+i*60+8*sin(t*1.2+i),.9+.1*i)
            [dswan(f,s1,(200+(t-6)*110+i*200),330-i*50+14*sin(t+i),.8,t+i*.5) for i in range(3)]
    return pic
@redo('b3',cam=[(0,960,425,1.12,960,425,1.0),(4.2,960,560,1.2,960,400,1.),(6.6,960,425,1.0,980,400,1.08)],light=[(-1,DAY)])
def _():
    B=bg('#2f7fb0','#f0d9a0'); B2=bg('#3a6fb4','#f3d6a4',key='b3c'); h=hills('#5a9a55',GOLD,50,5); mt=mts('#6fa0c8',IV,220,8); p=rev(palace(1.),'up',5.4); hm=IT('hammer',lambda c:(c.cord([(0,50),(0,-90)],9,BRWN,tw=False),c.fill(np.array([(-38,-118),(38,-118),(38,-76),(-38,-76)],float),'#9aa4b0',INK,4,h=10,r=14,tex='silk',gloss=1.)),160); a=Fig('folk',1.7,1,'stride',0,hold=hm); a2=Fig('elder',1.5,-1,'stride',0,hold=hm); bm=[Fig(n,1.15,1,'walk',0) for n in('folk','folkw','boy2')]; beam=mk('beamw',900,70,450,35,lambda c:c.cord([(-430,0),(430,0)],38,'#a8622f')); blk=mk('blk',360,200,180,190,lambda c:(c.fill(np.array([(-160,0),(-160,-120),(160,-120),(160,0)],float),RED,GOLD,7,h=12,r=24),c.cord(spiral(0,-60,38,1.5),6,GOLD))); wk=[Fig(n,.42,fl,'stand',0,hold=hm) for n,fl in(('folk',1),('elder',-1),('folkw',1),('folk',-1))]; T=Fig('tseej',3.3,-1,'ride',0); c=cloud(k=1.6); top=mk('ptop',1000,760,500,700,lambda c:(c.push(0,0,0,1.75),c.fill(np.array([(-150,30),(150,30),(144,-78),(-144,-78)],float),RED,GOLD,6,h=9,r=18,tex='silk'),[c.fill(np.array([(x-20,10),(x-20,-34),(x,-58),(x+20,-34),(x+20,10)],float),YEL,INK,4,h=4,r=7,tex='silk') for x in(-92,-30,30,92)],c.fill(cr([(-240,-74),(-200,-96),(-140,-128),(0,-150),(140,-128),(200,-96),(240,-74),(200,-58),(0,-64),(-200,-58)]),TURQ,GOLD,7,h=12,r=20),[c.cord(spiral(s*244,-88,18,1.3,pi/2,-s),6,GOLD) for s in(-1,1)],c.pop())); fin=mk('fin',240,300,120,280,lambda c:(c.fill(cr([(-70,0),(-60,-60),(0,-170),(60,-60),(70,0)]),GOLD,INK,6,h=22,r=36,tex='silk',gloss=.9),c.fill(circ(0,-196,28),RED,GOLD,6,h=14,r=20,tex='silk',gloss=1.))); w1=[Fig(n,.8,fl,'kneel',0) for n,fl in(('folk',1),('elder',-1))]
    def pic(f,t):
        if t<4.2:
            f.b(B,0,0); strip(f,mt,300,560,.3); strip(f,h,0,790); c_=((t-.9)%.75)/.75; q=ss(.72,1.,c_)+(1-ss(0,.45,c_)); f.b(blk,1120,800,1.3); f.b(blk,1480,800,1.15); f.b(blk,1300,645,1.05)
            u=t/4.2; X=lerp(200,620,u); [m.at(f,X-330+i*310,(690 if i!=1 else 690),.72,t+i*.3,dict(F=(3.7,3.2),R=(2.6,2.9),nod=.1)) for i,m in enumerate(bm)]; f.b(beam,X-10,468,.85,.02*sin(t*5))
            P=blend('swingup',dict(F=(1.55,1.5),R=(-.3,.1),bend=.30),1-q); a.at(f,780,828,None,t,P,it=lerp(1.9,-.8,q),br=0); q2=.5+.5*cos((t-.9)/.75*2*pi); a2.at(f,1660,828,None,t,blend('swingup',dict(F=(1.55,1.5),R=(-.3,.1),bend=.30),1-q2),it=-lerp(1.9,-.8,q2),br=0); burst(f,1000,640,.9,c_/.5 if t>.9 else -1,YEL,8)
        elif t<6.6:
            f.b(B,0,0); drift(f,c,((200,110,1.,10),(1500,190,.9,8)),t); strip(f,mt,300,560,.3); strip(f,h,0,790); f.b(p if t<5.5 else p.full,960,800,.95,t=t); [m.at(f,x,y,.42,t+i,'swingup' if int(t*2.6+i)%2 else 'swing',it=-.7 if int(t*2.6+i)%2 else 1.5) for i,(m,x,y) in enumerate(zip(wk*2,(560,700,1240,1390,460,1500,640,1290),(812,800,802,812,830,832,834,836)))]
        else:
            f.b(B2,0,0); [strip(f,feath(c),0,0) if 0 else f.b(c,x+(t-6)*v,y,k,d=.6) for x,y,k,v in((240,690,1.6,14),(760,760,1.8,-10),(1500,720,1.7,12),(1750,200,1.,8))]; f.b(sunp(GOLD,YEL,90),1640,200,1.1,t*.1,d=.2); f.b(top,560,820,1.); u=ss(7.0,8.6,t); f.b(fin,560,lerp(260,562,u),1.); [m.at(f,x,y-80,.8,t,dict(F=('w',560-sg*36,lerp(260,562,u)-60,1),R=('w',560-sg*30,lerp(260,562,u)-110,1),over=1)) for m,x,y,sg in((w1[0],330,680,1),(w1[1],800,680,-1))]
            [f.b(c,x-(t-6)*20,y,k,d=1.2) for x,y,k in((120,860,1.4),(1010,890,1.5))]; T.draw(f,1500,960,None,t,dict(F=(.0,.1),R=(1.25,2.75),bend=.03,nod=-.10+.05*sin(t*3)*(t>8)),rh='flat')
    return pic
@redo('b4',cam=[(0,960,425,1.0,960,425,1.05),(3.3,960,425,1.02,960,410,1.12),(6.02,960,425,1.0,960,425,1.06)],light=[(-1,NIGHT),(3.3,(960,420,760,1.24,.42,(1.08,1.,.92))),(6.02,(980,330,640,1.32,.44,(1.10,1.,.86)))])
def _():
    B=bg('#1a1f4a','#4a3a7a'); h=hills('#2a3a5a','#8fa0d8',70,4); mt=mts('#2a3468','#8fa0d8',230,3,'#a8b0e0'); pr=[Fig(n,1.05,-1,'stand',m) for n,m in(('girl',-1),('girl2',-1),('gerenzel',1),('wife2',-1))]; J0=Fig('jangar',1.15,1,'walk',0); S0=Fig('shavdal',1.12,-1,'stand',4); J=Fig('jangar',3.,1,'ride',4); S=Fig('shavdal',3.,-1,'ride',4); S1=Fig('shavdal',1.25,1,'stand',4); ry=mk('rays2',1200,1200,600,600,lambda c:[c.fill(rotp(cr([(-13,-170),(0,-570 if i%2 else -430),(13,-170)]),i*pi/14),'#f6d774' if i%2 else '#f3b15a',h=5,r=8,tex='silk') for i in range(28)]); gl=glow('#ffe39a',420); se=Fig('folkw',2.0,1,'sit',4); hd=Fig('folk',1.1,-1,'stand',4); hs=[steed(c,1.,fl,False) for c,fl in(('white',-1),('bay',1),('gold',-1))]; cl=mk('cloth',420,240,210,40,lambda c:(c.fill(cr([(-190,0),(-60,-20),(80,0),(190,-14),(180,120),(60,170),(-80,150),(-180,110)]),RED,GOLD,6,h=9,r=20,tex='silk'),[c.cord(spiral(x,70,26,1.4,x),5,GOLD) for x in(-110,0,110)]),2.); nd=mk('nd2',90,20,10,10,lambda c:c.cord([(0,0),(70,0)],5,'#eef2f6',tw=False,gloss=1.),2.); g=gerp(k=1.)
    def pic(f,t):
        if t<3.3:
            f.b(B,0,0); stars(f,t,5,60,500); strip(f,mt,200,560,.3); strip(f,h,0,770); [q.at(f,x,802,None,t+i,ps,nod=.0) for i,(q,x,ps) in enumerate(zip(pr,(560,790,1020,1250),('clasp','hips','cross','chest')))]; u=ss(.2,3.,t); f.b(gl,1660,520,1.1,a=.4); S0.at(f,1660,802,None,t,'clasp'); J0.at(f,lerp(240,1400,u),822,None,t*1.2,dict(F=(-.2,.2),R=(-1.0,-1.5) if 0 else (.2,.5)))
        elif t<6.02:
            f.b(B,0,0); stars(f,t,5,60,800); u=ss(3.6,5.4,t); f.b(ry,1250,400,1.2*u+.01,t*.08,a=.6*u,sh=0); f.b(gl,1250,420,1.8,a=.3+.45*u); J.draw(f,600,900,None,t,dict(F=('w',955,770,1),R=('w',985,740,1),nod=.03,bend=.05)); S.draw(f,1330,900,None,t,dict(F=('w',975,745,1),R=('w',945,730,1),nod=.05,bend=.05))
        else:
            f.b(B,0,0); stars(f,t,5,60,500); strip(f,mt,200,560,.3); u=out(6.1,7.4,t); f.b(gl,960,330,2.6,a=.65*u); f.b(ry,960,330,1.35*u+.01,t*.09,a=.95*u,sh=.1); f.b(ry,960,330,1.0*u+.01,-t*.07,a=.9*u,sh=.1); strip(f,hills('#3f6a5a','#d8d8a0',80,4),0,640,.8); S1.at(f,960,610,.92,t,dict(F=(-.7,-.35),R=(.75,.45),nod=-.06)); strip(f,h,900,790,1.,mul=(1.25,1.3,1.)); q=ss(6.4,7.2,t); mu=(.4+.6*q,.4+.6*q,.55+.45*q)
            [dsteed(f,s,x,660,.72,t+i,fl,.45+.05*sin(t+i),mul=mu) for i,(s,x,fl) in enumerate(zip(hs,(1240,1480,1700),(-1,1,-1)))]; hd.at(f,1810,835,.95,t,'back',mul=mu); se.at(f,330,870,None,t,dict(F=('at',30+24*max(0,sin(t*2.4)),-52-34*max(0,sin(t*2.4))),R=('at',62,-34),over=1,nod=.30),mul=mu,mid=lambda s:f.b(cl,440,745,.62,mul=mu)); hx,hy=se.hand_; f.b(nd,hx+4,hy+16,.8,.5,mul=mu); f.b(star(130,WHITE),hx+52,hy+44,.7*abs(sin(t*2.4)),t,sh=0)
    return pic
@redo('b5',cam=[(0,960,425,1.16,960,425,1.02),(6.02,960,425,1.0,960,415,1.12)],light=[(-1,HALL)])
def _():
    B=bg('#8a2430','#c8562f',lambda c:[c.cord(circ(960,500,r*1.9,r),9,GOLD,True) for r in range(90,480,56)],key='feast'); N=['khongor','tseej','savar','sanal','mingyan','gumbe','shavdal','singer','folk','folkw','elder','girl']; M=[Fig(n,.52,1 if i%2 else -1,'sit',2 if i%3 else 4,rhold=CUP) for i,n in enumerate(N)]; j=Fig('jangar',.8,1,'sit',4,rhold=CUP); se=seat(TURQ,.8); L=[]; B2=hall2('b5','#6a2430'); k=Fig('khongor',2.3,1,'ride',0); sv=Fig('savar',2.3,-1,'ride',0); gu=Fig('gumbe',2.2,1,'ride',-1,hold=CUP); ja=Fig('jangar',1.55,1,'sit',-1); tb=mk('table',2100,330,1050,60,lambda c:(c.fill(np.array([(-1040,0),(1040,0),(1040,260),(-1040,260)],float),'#a8482a',GOLD,8,h=12,r=30),meander(c,-1000,1010,60,44,GOLD,7),c.fill(np.array([(-1050,-36),(1050,-36),(1050,16),(-1050,16)],float),'#c8703a',GOLD,6,h=10,r=16,tex='silk'))); jr=mk('jar',300,360,150,330,lambda c:(c.fill(cr([(-50,-270),(50,-270),(44,-210),(110,-130),(90,0),(-90,0),(-110,-130),(-44,-210)]),TURQ,GOLD,6,h=22,r=46,tex='silk',gloss=.7),c.cord(spiral(0,-110,44,1.6),6,GOLD))); th=throne(1.5); z_=[cached(f'zz{i}',lambda i=i:(lambda c:(c.text('Z' if 0 else 'з',150,0,0,IV,rim=(NAVY,5)),c.done())[1])(Cv(260,260,130,130,1.))) for i in(0,)]
    for r_,n in((0,8),(1,13),(2,17)):
        for i in range(n): L.append((r_,2*pi*i/n+r_*.2,(i*5+r_*3)%len(M)))
    def pic(f,t):
        if t<6.02:
            f.b(B,0,0); I=[]
            for r_,a,m in L: b=a+t*.07*(1 if r_%2 else -1); q=200+r_*118; I.append((470+sin(b)*q*.86,960+cos(b)*q*1.95,m,a))
            I.append((455,960,-1,0))
            for y,x,m,a in sorted(I):
                u=max(0,sin(t*1.8+a*3)); P=dict(F=(-.6,.55),R=(.9+1.1*u,1.9+.5*u))
                if m<0: f.b(se,960,470,1.); j.draw(f,960,450,.8,t,dict(F=(-.6,.55),R=(1.9,2.4)),rit=.05)
                else: M[m].draw(f,x,y+30,.6,t+a,P,rit=0.)
        else:
            f.b(B2,0,0); f.b(th,960,760,1.35); ja.draw(f,960,672,1.45,t,dict(F=('at',44,18),R=('at',24,-126),over=1,nod=.16)); lantern(f,560,-20,t); lantern(f,1360,-20,t)
            sv.draw(f,1520,800,None,t,dict(F=('at',40,-52),R=('at',50,-46),over=1,bend=.38+.02*sin(t*1.8),nod=.34),sleep=True); k.draw(f,420,800,None,t,dict(F=('at',46,-44),R=('at',34,-128),over=1,nod=.20 if t<8.6 else .12,bend=.10),mood=0 if not 8.8<t<10.4 else 3,sleep=8.8<t<10.4)
            f.b(tb,960,800,1.); f.b(jr,1200,796,.62); f.b(mk('cup2',140,120,70,70,cup,2.),690,800,2.0,2.7); f.b(mk('cup2',140,120,70,70,cup,2.),960,790,1.7)
            for i in range(3): v=((t*.35+i/3)%1); f.b(z_[0],1600+90*v+20*sin(v*7),330-240*v,.35+.5*v,.2*sin(v*6),a=sin(pi*v),sh=.2)
    return pic
