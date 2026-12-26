from redo import *; from ch01 import play
def rope_(f,x0,y0,x1,y1,col=IV,w=1.): f.b(mk(f'rpx{col}',420,40,10,20,lambda c:c.cord([(0,0),(400,0)],9,col)),x0,y0,hypot(x1-x0,y1-y0)/400,atan2(y1-y0,x1-x0))
SHEEP=lambda:mk('sheep2',160,120,80,60,lambda c:([c.fill(limb([(x,20),(x,50)],[6,5]),INK,h=4,r=4) for x in(-30,-12,16,32)],c.fill([circ(-26,0,24),circ(0,-12,27),circ(28,0,24),circ(0,10,26)],WHITE,GREY,4,h=12,r=20),c.fill(cr([(38,-26),(64,-18),(62,2),(42,4)]),INK,h=6,r=9),c.cord(spiral(0,-2,13,1.3),3,GREY)),2.)
@redo('j1',cam=[(0,960,425,1.0,960,425,1.05),(3.1,960,440,1.0,960,430,1.08),(6.02,960,425,1.0,960,425,1.06),(8.8,960,425,1.05,960,425,1.0)],light=[(-1,GRIM),(6.02,DAY),(8.8,DAY)])
def _():
    B=bg('#9a5a3a','#e8c08a'); h=hills('#6a4a34',GOLD,50,8); h2=hills('#b5744a','#e8c08a',140,3); mt=mts('#a8684a','#e8c08a',230,5,None); F_=ride('black','foe','whip2',1,1.2,'whip',sadc=DRED); k=Fig('khongor',1.15,1,'stand',1); K=Fig('khongor',3.4,1,'ride',1); b=Fig('boy',2.8,1,'ride',3); br=Fig('boy',1.5,1,'run',3); sp=SHEEP(); p=palace(.6); B2=bg('#4a9ac0','#f0e0a8',key='j1b'); h3=hills('#6aa85a',GOLD,50,6); cl=cloud(); Fs=ride('black','foe','whip2',1,.6,'whip',sadc=DRED)
    def pic(f,t):
        if t<3.1:
            off=t*760; f.b(B,0,0); strip(f,mt,off*.15,600,.3); strip(f,h2,off*.4,660,.5); strip(f,h,off,780); y=748+11*sin(t*17); k.draw(f,470,y,None,t,dict(F=(2.9,3.1),R=(2.7,3.0)),lean=pi/2+.05*sin(t*15)); rope_(f,720,y-6,1130,600); [dust(f,x,806,t+x*.01,1.5) for x in(560,330)]; f.b(F_[int(t*60)%30],1390,590,1.2); dust(f,1270,806,t,1.3); wind(f,t,4,'#fff0c8',1500,300,760,.4)
        elif t<6.02:
            off=t*900; f.b(B,0,0); strip(f,h2,off*.4,560,.5); strip(f,h,off,700); j=9*sin(t*19); K.draw(f,560,700+j,None,t,dict(F=('w',1215,600+j,-1),R=('w',1235,580+j,1),nod=-.30),lean=.95+.02*sin(t*13)); rope_(f,1225,590+j,2050,520); [dust(f,x,860,t+x*.01,2.6) for x in(200,520,900)]; [f.b(star(8,'#e8c08a'),1900-((t*1.6+i*.17)%1)*2000,560+(i*67)%260,1.6,t*5+i,sh=0) for i in range(10)]
        elif t<8.8:
            f.b(B2,0,0); drift(f,cl,((300,120,1.,10),(1500,90,1.2,12)),t); strip(f,h3,300,620,.5); u=(t-6)/2.8; f.b(Fs[int(t*60)%30],lerp(1000,1500,u),540,.38); dust(f,lerp(900,1400,u),598,t,.7); f.b(sp,560,700,1.6); f.b(sp,1180,740,1.9,sx=-1); f.b(sp,1650,690,1.5); b.draw(f,820,960,None,t,dict(F=('at',30,-122) if t>6.8 else (.2,.5),R=('at',66,-134) if t>6.8 else (.4,1.),bend=-.03,over=1),look=1)
        else: off=t*760; f.b(B2,0,0); f.b(sunp(),300,170,1.2,t*.1,d=.2); u=(t-8.8)/3.2; strip(f,h3,off*.3,640,.5); f.b(p,1560-90*u,740,.9+.12*u,d=.7); strip(f,h,off,790,mul=(1.1,1.5,1.)); y=822-abs(sin(t*9.5))*16; br.at(f,820,y,None,t*2.1,dict(F=(1.1*sin(t*9.5),1.6+.8*sin(t*9.5)),R=(-1.1*sin(t*9.5),1.4-.8*sin(t*9.5)),bend=.20)); dust(f,700,812,t,1.); wind(f,t,4)
    return pic
ACT['whip2']=((2.5,3.0),(.6,1.4),.22,.5)
@redo('j2',cam=[(0,960,425,1.0,960,425,1.05),(3.1,960,425,1.05,960,425,1.0),(6.02,960,425,1.0,960,425,1.05),(8.3,960,425,1.0,960,425,1.08)],light=[(-1,WARM),(3.1,DAY),(6.02,GRIM),(8.3,WARM)])
def _():
    B=bg('#c8502f','#f5c870'); h=hills('#7a2a20',GOLD,50,8); h2=hills('#a83f2a','#f5c870',150,3); hs=hills('#3a1218','#7a2f22',70,6,orn=False); A=[R_(n,a,i,1,1.25,cp=q) for n,a,i,q in(('jangar','high','flagj',RED),('khongor','charge','lance',RED),('savar','slash','axe',None),('sanal','charge','spear',NAVY),('mingyan','high','sword',PURP),('gumbe','slash','sword',GREEN))]; F1=R_('foe','charge','spear',-1,1.2); F2=R_('foe','slash','sword',-1,1.2); F1r=R_('foe','charge','spear',-1,1.2,gait='rear'); F2r=R_('foe','slash','sword',-1,1.2,gait='rear'); KI=R_('kinnis','slash','sword',-1,1.3,gait='rear'); KC=R_('kinnis','cut','sword',-1,1.3,gait='stand'); JC=R_('jangar','cut','sword',1,1.3,gait='stand',cp=RED,mood=1); JS_=R_('jangar','slash','sword',1,1.3,gait='rear',cp=RED,mood=1); fl=Fig('foe',1.1,-1,'walk',3); SE=[bg('#e8b84a','#f8e8b0',key='s1'),bg('#c8562a','#f0b060',key='s2'),bg('#7a90b8','#e8eef4',key='s3'),bg('#5ab07a','#f0f0b8',key='s4')]; sn=mk('snowf',30,30,15,15,lambda c:c.fill(circ(0,0,7),WHITE,h=4,r=6)); sm=moonp(60); sn_=sunp(RED,YEL,60)
    def pic(f,t):
        if t<3.1:
            u=t/3.1; f.b(B,0,0); f.b(sunp(ORNG,YEL,150),960,400,2.8,t*.05,d=.2); strip(f,hs,t*80,790); mu=(.24,.12,.15)
            for i in range(9): f.b(A[(i*5)%6][int(t*30+i*7)%30],lerp(-250,250,u)+i*190,640+18*sin(i*1.7),.50,mul=mu)
        elif t<6.02:
            off=t*1300; f.b(B,0,0); strip(f,h2,off*.3,600,.5); strip(f,h,off,790); [go(f,A[i],x+26*sin(t*1.7+i),y,t,k,i*7) for i,x,y,k in((5,250,770,.8),(4,700,768,.8),(3,1150,776,.85),(2,420,836,1.12),(1,1330,840,1.15),(0,880,838,1.12))]; wind(f,t,7,v=2200)
        elif t<8.3:
            f.b(B,0,0); strip(f,h2,200,600,.5,mul=(.8,.7,.7)); strip(f,h,t*60,790); H=6.75; f.cam=(f.cam[0]+shake(t,H,34)+shake(t,7.5,20),f.cam[1],f.cam[2]); q=ss(6.02,H,t)
            [go(f,A[i],lerp(x-700,x,q)+190*max(0,t-H-.12),y,t,k,i*7) for i,x,y,k in((3,300,770,.8),(4,560,768,.8),(2,380,832,1.05),(1,760,838,1.1))]
            [go(f,g if t<H else gr,lerp(x+700,x,q)+40*max(0,t-H),y,t if t<H else t/3,k,i*9) for i,(g,gr,x,y,k) in enumerate(((F2,F2r,1700,768,.8),(F1,F1r,1430,770,.8),(F2,F2r,1640,832,1.05)))]; v=clamp((t-H)/1.,0,1); (go(f,F1,lerp(2000,1290,q),838,t,1.08) if v<=0 else fl.draw(f,1290+v*420,560-420*sin(pi*v*.85)+160*v,1.2,t*2,'cheer',lean=v*4.6)) if v<1 else None
            [burst(f,x,y,k,(t-t0)/.5,YEL,14) for x,y,k,t0 in((1100,560,2.4,H),(1020,430,1.3,H+.3),(1180,640,1.5,7.5))]; [dust(f,x,820,t+x*.01,1.6) for x in(700,1000,1300)]
        else:
            i=int(clamp((t-8.3)/.925,0,3)); f.b(SE[i],0,0); v=(t-8.3)*3.4; [f.b(q,960+780*cos(v+o-1.6),560+470*sin(v+o-1.6),1.5,d=.3) for q,o in((sn_,0),(sm,pi))]; strip(f,h2,200,640,.5,mul=((1,1,1),(.9,.8,.8),(1.3,1.7,2.2),(.7,1.6,1.))[i]); strip(f,h,0,790,mul=((1,1,1),(.9,.8,.8),(1.6,2.6,3.4),(.7,2.,1.))[i]); c=(t*1.7)%1; hit=c>.5; d=30*abs(sin(t*5.3)); f.b((JC if hit else JS_)[int(t*40)%30],690+d,582,1.2); f.b((KC if hit else KI)[int(t*40+9)%30],1250-d,582,1.2); burst(f,970,430,1.6,(c-.5)/.42); [dust(f,x,815,t+x*.01,1.2) for x in(560,1380)]
            if i==2: [f.b(sn,(k*173)%2000-((t*.9+k*.137)%1)*200,-20+((t*.9+k*.137)%1)*880,1.,sh=.1) for k in range(50)]
            elif i==1: [f.b(leaf(1.,'#e8a03a'),(k*233)%2000-((t*.6+k*.137)%1)*300,-20+((t*.6+k*.137)%1)*880,.9,t*2+k,sh=.2) for k in range(16)]
            elif i==3: rain(f,t,40,.5)
    return pic
@redo('j3',cam=[(0,960,425,1.0,960,425,1.04),(3.2,960,425,1.0,960,410,1.09),(6.02,960,425,1.0,960,425,1.05),(9.2,960,425,1.0,960,425,1.06)],light=[(-1,GRIM),(3.2,GRIM),(6.02,FIREL)])
def _():
    B=bg('#5a2030','#d9803f'); h=hills('#3a1420','#d9803f',50,6); JR=R_('jangar','charge',None,1,1.35,cp=RED,mood=5); Kr=R_('kinnis','slash','sword',-1,1.35); Kr0=R_('kinnis','cut','sword',-1,1.35,gait='stand'); JR0=R_('jangar','charge',None,1,1.35,gait='stand',cp=RED,mood=5); a_,b_=spearp(1.7,560,1),spearp(1.7,560,2); full=spearp(1.7,560); J=Fig('jangar',3.3,1,'ride',3,hold=IT('brsp',lambda c:(c.cord([(0,120),(0,-120)],11,BRWN),c.fill(limb([(0,40),(0,-20)],[8,8]),RED,GOLD,2.6,h=5,r=7),c.fill(np.array([(-7,-112),(-9,-150),(-3,-132),(1,-164),(4,-134),(9,-148),(7,-112)],float),'#d9a36a',INK,2,h=3,r=4)),190)); B2=hall2('forge','#3a2228','#4a3028','#5a2a22'); sm=Fig('elder',1.75,1,'stride',0,hold=IT('ham2',lambda c:(c.cord([(0,50),(0,-90)],11,BRWN,tw=False),c.fill(np.array([(-46,-124),(46,-124),(46,-74),(-46,-74)],float),'#7a828f',INK,4,h=11,r=15,tex='silk',gloss=1.)),170)); b=Fig('boyj',1.25,-1,'stride',0); bt=Fig('boyj',3.,-1,'ride',4); an=mk('anvil',340,220,170,120,lambda c:(c.fill(cr([(-150,-60),(110,-62),(150,-40),(70,-10),(50,40),(80,80),(-80,80),(-50,40),(-70,-10)]),'#5a6270',INK,6,h=16,r=26,tex='silk',gloss=.9)),2.); fg=mk('forge',460,420,230,380,lambda c:(c.fill(np.array([(-200,0),(-190,-300),(190,-300),(200,0)],float),'#7a4a3a',GOLD,6,h=14,r=30),c.fill(cr([(-120,-6),(-110,-170),(0,-220),(110,-170),(120,-6)]),'#1a0c0c',ORNG,6,h=0,r=6))); bl=lambda s:mk('bello',260,200,130,100,lambda c:(c.fill(cr([(-110,-60),(60,-70),(110,0),(60,70),(-110,60)]),'#a8623a',INK,5,h=16,r=34),[c.cord([(x,-60),(x,60)],4,INK,tw=False) for x in(-70,-30,10,50)])); hb=mk('hamc',1100,360,980,180,lambda c:(c.cord([(0,0),(-960,30)],34,BRWN,tw=False),c.fill(np.array([(-78,-150),(78,-150),(84,150),(-84,150)],float),'#7a828f',INK,8,h=26,r=40,tex='silk',gloss=1.),[c.fill(np.array([(-86,y-14),(86,y-14),(86,y+14),(-86,y+14)],float),GOLD,INK,4,h=8,r=10) for y in(-70,70)])); st=star(150,YEL)
    def hits(t): return [6.3+i*.588 for i in range(9)]
    def pic(f,t):
        hq=0; last=max([k for k in hits(t) if k<=t] or [-9]); nx=min([k for k in hits(t) if k>t] or [99]); up=ss(last+.1,last+.36,t) if nx>=99 else ss(nx-.42,nx-.16,t)*(1-ss(nx-.09,nx,t)); spk=(t-last)/.45
        if t<3.2:
            H=2.3; f.cam=(f.cam[0]+shake(t,H,34),f.cam[1],f.cam[2]); f.b(B,0,0); f.b(sunp(ORNG,YEL,120),960,330,2.4,t*.1,d=.3); strip(f,h,0,790); u=(clamp(t/H,0,1))**1.5; v=max(0,t-H); x=lerp(-330,560,u); go(f,JR if v<=0 else JR0,x-60*v,828,t if v<=0 else t/4,1.25); go(f,Kr if v<=0 else Kr0,lerp(2330,1430,u)+40*v,828,t if v<=0 else t/4,1.25,9); X=x+150-60*v
            if v<=0: f.b(full,X-160,500,1.25,.03)
            else: f.b(a_,X-160,500,1.25,.03-.2*v); f.b(b_,X+80+260*v,500-340*v+520*v*v,1.25,.03-5*v)
            burst(f,1150,500,2.4,v/.55,YEL,16)
        elif t<6.02: f.b(B,0,0); embers(f,t,12); J.draw(f,860,930,None,t,dict(F=('at',6,-6),R=('at',30,-70),nod=.14,over=0),it=1.0,rh='open',mood=3 if t<4.7 else 1)
        elif t<9.2:
            f.b(B2,0,0); f.b(fg,1560,800,1.55); f.b(glow('#ff9a3a',340,300),1560,700,1.4,a=.5+.08*sin(t*9)); fire(f,1560,780,1.3+.15*sin(t*3),t); f.b(an,830,800,1.35); f.cam=(f.cam[0]+shake(t,last,9,.2),f.cam[1]+shake(t,last,9,.2),f.cam[2]); f.b(full,560,712,.86,0.,mul=(1.1,.95,.8)); sm.at(f,480,830,None,t,blend(dict(F=(1.05,1.25),R=(.6,1.2),bend=.32),dict(F=(3.95,3.15),R=(.5,1.1),bend=-.06),up),it=lerp(1.9,-.5,up)); burst(f,850,700,1.0,spk,YEL,12); q=.5+.5*sin(t*4.2); f.b(bl(0),1330,770,1.0,sy=.75+.35*q); b.at(f,1180,836,None,t,dict(F=('w',1255,700-50*q,1),R=('w',1270,690-50*q,1),bend=.16+.12*(1-q),nod=.04)); embers(f,t,14,1300,1800)
        else:
            f.b(B2,0,-120); f.b(glow('#ff9a3a',800,500),700,600,1.4,a=.45+.05*sin(t*9)); bt.draw(f,1500,900,None,t,dict(F=('at',40,-40),R=(.2,.4),nod=.10,bend=.06)); f.b(an,680,860,2.5); f.cam=(f.cam[0]+shake(t,last,12,.2),f.cam[1]+shake(t,last,12,.2),f.cam[2]); f.b(full,60,695,1.9,0.,mul=(1.25,.95+.25*exp(-max(0,t-last)*5),.75)); f.b(hb,700-50*up,lerp(530,250,up),1.0,-.38*up); burst(f,700,670,2.0,spk,YEL,18); embers(f,t,16)
    return pic
@redo('j4',cam=[(0,960,425,1.0,960,410,1.07),(3.1,960,425,1.0,960,400,1.08),(6.02,960,425,1.05,960,425,1.0),(9.2,960,425,1.0,960,400,1.12)],light=[(-1,WARM),(3.1,DAY),(6.02,DAY),(9.2,WARM)])
def _():
    B=bg('#c88a4a','#f3dca0',key='j4a'); B1=bg('#4a8ab0','#e8dcb0',key='j4b'); h=hills('#a8783a',GOLD,60,5); mt=mts('#6f94b8',IV,240,8); li=lion(2.6,-1); eg=eagle(2.); J=Fig('jangar',2.7,1,'ride',-1); J2=Fig('jangar',2.8,1,'ride',-1); B2=bg('#e08a5a','#f3d9a0',key='j4s'); w=waves('#1b6f94','#7fd0dc',IV,rows=3); sand=hills('#d9b06a',GOLD,34,9); pk=[pike(2.,1,o) for o in(0,1)]; k=Fig('khongor',1.45,1,'walk',2); j2=Fig('jangar',1.5,-1,'stride',0); J3=Fig('jangar',3.,-1,'ride',2); K3=Fig('khongor',3.,1,'ride',2)
    def pic(f,t):
        sh_=sin(t*7)
        if t<3.1: f.b(B,0,0); f.b(sunp(ORNG,YEL,100),1650,170,1.3,t*.1,d=.2); strip(f,h,300,700); J.draw(f,520,920,None,t,dict(F=(.2,.4),R=(1.0,1.75),nod=.04)); f.b(li,1330,640+4*sin(t*2),2.3,.055*sh_*(1.<t<2.8))
        elif t<6.02: f.b(B1,0,0); strip(f,mt,300,700,.3); u=out(3.1,3.9,t); J2.draw(f,700,930,None,t,dict(F=(.1,.3),R=(1.45,1.75),nod=-.05)); dswan(f,eg,lerp(1900,1105,u),lerp(80,520,u)+8*sin(t*2),2.0,t*.8,1,rot=.10*sh_*(4.1<t<5.7),fl=1-.75*u)
        elif t<9.2:
            f.b(B2,0,0); f.b(sunp(ORNG,YEL,110),1500,220,1.4,d=.2); [strip(f,w,t*(26+i*18)*(1 if i%2 else -1),420+i*62+6*sin(t*1.3+i)) for i in range(2)]; strip(f,sand,300,640); u=ss(7.4,7.9,t); v=ss(7.8,9.0,t); x,y=640,690; f.b(pk[1 if u>.4 else 0],x,y,1.6,.03*sin(t*9)*(1-v)); f.cam=(f.cam[0]+shake(t,7.8,20),f.cam[1],f.cam[2])
            if v>0: k.draw(f,lerp(x+520,1290,v),lerp(y-20,540,v)-190*sin(pi*v),lerp(.9,1.35,v),t,'cheer',lean=lerp(1.4,0,v))
            j2.at(f,1690,830,None,t,dict(F=('w',1240,650,1),R=('w',1250,690,1),bend=-.22+.04*sin(t*8)) if v<=0 else 'cheer',mood=1 if v<=0 else 2,lean=.1*(v<=0)); v<=0 and rope_(f,1235,665,1590,650); [f.b(drop('#7cc6e8'),x+520+i*36*((t-7.8)*1.6),y-260*sin(pi*clamp((t-7.8)/.9,0,1))*(.5+.1*(i%5)),1.,a=1-clamp((t-7.8)/.9,0,1),sh=.2) for i in range(-3,9)] if t>7.8 else None
        else: f.b(B2,0,0); f.b(sunp(YEL,ORNG,150),960,380,2.9,t*.05,d=.2); u=ss(9.4,10.2,t); K3.draw(f,lerp(520,770,u),900,None,t,dict(F=(1.25,1.65),R=(1.1,1.6),bend=.05+.06*u,nod=.10*u),sleep=t>10.6,mood=2 if t<10.6 else 4); J3.draw(f,lerp(1430,1140,u),900,None,t,dict(F=(1.2,1.6),R=(1.1,1.7),bend=.05+.06*u,nod=.10*u),sleep=t>10.4,mood=2 if t<10.4 else 4)
    return pic
@redo('j5',cam=[(0,960,425,1.0,960,425,1.05),(3.1,960,425,1.0,960,400,1.10),(6.02,960,425,1.0,960,400,1.10),(9.1,960,425,1.0,960,425,1.05)],light=[(-1,GREYL),(3.1,DAY),(6.02,HALL),(9.1,WARM)])
def _():
    B=bg('#4a7a9a','#d9d8a8'); h=hills('#6a9a5a',GOLD,50,5); mt=mts('#6f94a8',IV,220,8); N=('savar','sanal','tseej','gumbe'); L=[Fig(n,1.0,1 if i<2 else -1,'stand',4) for i,n in enumerate(N)]; Lk=[Fig(n,1.15,1 if i<2 else -1,'kneel',4) for i,n in enumerate(N)]; F1=Fig('sanal',2.9,1,'ride',4); F2=Fig('savar',2.9,-1,'ride',2); c=cloud('#d8e4ee',BLUE); B2=hall2('j5','#2a5a6a','#d9a44c'); Kn=Fig('kinnis',3.6,1,'ride',-1); Jh=Fig('jangar',3.3,-1,'ride',0,rhold=None); se=seal(1.); th=throne(1.4); j=Fig('jangar',1.3,1,'sit',4,rhold=CUP); e=Fig('kinnis',1.6,1,'sit',4,rhold=CUP); k=Fig('khongor',1.6,-1,'sit',2,rhold=CUP); fo=[Fig(n,1.2,fl,'kneel',4) for n,fl in(('folk',1),('foe',-1))]; rb=mk('rainb',1700,760,850,740,lambda c:[c.cord(circ(0,0,800-i*30,680-i*30,pi,2*pi),26,q) for i,q in enumerate((RED,ORNG,YEL,GREEN,BLUE,PURP))]); rb_=rev(rb,'x',1.4); hd=mk('stamp',200,360,100,300,lambda c:(c.fill(limb([(0,0),(0,-46)],[62,56]),GOLD,INK,5,h=14,r=24,tex='silk',gloss=.8),c.fill(limb([(0,-46),(0,-120)],[24,30]),RED,GOLD,5,h=14,r=22,tex='silk')))
    def pic(f,t):
        if t<3.1:
            f.b(B,0,0); strip(f,mt,200,660,.3); drift(f,c,((100,90,1.6,20),(700,60,1.8,24),(1300,100,1.6,18),(1900,70,1.7,22)),t); strip(f,h,0,780)
            for i,m in enumerate(L):
                w=1.7+i*.35; x=300+i*440
                if t<w: m.draw(f,x,784+i%2*18,None,t*.3,dict(F=(.3,.4),R=(.2,.3)),lean=(-1 if i<2 else 1)*pi/2*.97,sleep=True)
                else: Lk[i].at(f,x,816+i%2*14,None,t+i,'look')
            rain(f,t,60,.8)
        elif t<6.02: f.b(B,0,0); f.cam=f.cam; sew(f,rb_,960,860,t,3.3,a=.95,k=1.1); drift(f,c,((100,60,1.4,20),(1800,60,1.4,22)),t); F1.draw(f,560,930,None,t,dict(F=(1.1,2.0),R=(1.3,2.2),bend=-.06,nod=-.16),sleep=t<5.0); F2.draw(f,1370,930,None,t,dict(F=('at',40,-150),R=(1.0,1.8),bend=-.05,nod=-.10,over=0)); rain(f,t,34,.55); [f.b(drop(k=2.),(i*211)%1950,((t*.9+i*.137)%1)*900-40,.7,sh=.2) for i in range(14)]
        elif t<9.1:
            H=7.2; f.b(B2,0,-30); f.cam=(f.cam[0]+shake(t,H,16),f.cam[1],f.cam[2]); u=ss(6.7,H,t); v=ss(H+.35,H+1.,t); Kn.draw(f,720,960,None,t*.6,dict(F=('at',30,-60),R=(.1,.3),nod=.05+.02*(t>H)),mood=-1 if t<8.2 else 4,sleep=6.8<t<8.0); X,Y=797,446; qx=lerp(lerp(1000,X+4,u),1010,v); qy=lerp(lerp(400,Y,u),420,v); X2,Y2=Kn.T(18,-144); t>=H and f.b(se,X2,Y2,.38,-.10,sh=.3); Jh.draw(f,1330,930,None,t,dict(F=('w',qx+104,qy+10,1),R=(.2,.5),nod=.05)); f.b(hd,qx+20,qy,1.05,pi/2-.0); burst(f,X,Y,1.0,(t-H)/.45,GOLD,12)
        else:
            f.b(B2,0,0); f.b(th,960,740,1.25); q=max(0,sin(t*2.2)); j.draw(f,960,680,None,t,dict(F=(-.6,.55),R=(1.4+.4*q,2.0+.4*q)),rit=0.); e.at(f,470,815,None,t,dict(F=('at',34,-60),R=(1.5+.4*q,2.0+.4*q)),rit=0.); k.at(f,1450,815,None,t,dict(F=(.5,1.2),R=(1.5+.4*q,2.0+.4*q)),rit=0.); f.b(se,*e.T(17,-146),.18,-.1,sh=.2); lantern(f,700,-30,t); lantern(f,1220,-30,t)
    return pic
