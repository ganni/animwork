from redo import *; from ch01 import play
@redo('g1',cam=[(0,960,425,1.0,960,400,1.12),(3.5,960,425,1.0,960,425,1.10),(6.02,960,425,1.0,960,425,1.05),(9.2,960,425,1.05,960,425,1.0)],light=[(-1,CLOSE),(3.5,GREYL),(6.02,WARM),(9.2,DAY)])
def _():
    B=hall2('g1','#23405e','#4a5a6a','#6a3a4a'); J=Fig('jangar',4.4,1,'ride',-1); hd=mk('hnd',520,360,260,180,lambda c:(c.push(0,-40,-1.35,6.2),fore(c,'jangar') if 0 else hand(c,'jangar','open'),c.pop()),1.); L=[Fig(n,1.9,-1 if i else 1,'ride',3) for i,n in enumerate(('khongor','tseej'))]; HH=[ride(q,None,k=1.) for q in('dun','gold','white')]; wg=eagle(1.4)[1]; c=cloud(); B2=bg('#d9784a','#f5d090',key='g1'); B3=bg('#3a7ab0','#f0e0b8',key='g1b'); p=palace(.62); h=hills('#5aa850',GOLD,60,4); mt=mts('#6fa0c8',IV,240,8); J2=Fig('jangar',1.5,1,'sit',-1); th=throne(1.5)
    def pic(f,t):
        if t<3.5: f.b(B,0,-30); J.draw(f,940,1010,None,t*.6,dict(F=blend(dict(F=(-.1,.05)),dict(F=('at',18,-84)),ss(.5,1.6,t))['F'],R=(.1,.2),nod=.05),blink=False); tear(f,1036,322,t,.9,320,1.4); tear(f,928,326,t,2.0,320,1.4)
        elif t<6.02: f.b(B,0,0); f.b(th,960,760,1.35); J2.draw(f,960,690,None,t,dict(F=('at',30,-10),R=('at',20,-14),over=1,nod=.22)); [q.draw(f,x,900,None,t,dict(F=ff,R=(.2,.4),bend=.06)) for q,x,ff in((L[0],360,(.9,1.5)),(L[1],1560,('at',36,-126)))]; tear(f,995,455,t,3.9,150,.7)
        elif t<9.2:
            f.b(B2,0,0); f.b(sunp(ORNG,YEL,130),1500,230,1.8,t*.05,d=.2); u=back(6.4,7.6,t); drift(f,c,((100,740,1.8,-120),(1000,800,2.,-150),(1700,760,1.7,-130),(500,120,.8,-40)),t,.9); X=930+30*sin(t); Y=470+24*sin(t*2.2)-60*ss(7.4,9,t); q=.45*sin(t*5.5); f.b(wg,X-10,Y-90,2.0*max(u,.02),-.55+q,mul='#d8c8a8'); f.b(HH[1][int(t*40)%30],X,Y,1.7,-.12*ss(6.8,8,t)); f.b(wg,X-30,Y-70,2.2*max(u,.02),-.35+q); [f.b(star(10,YEL),X+(i*137)%700-350,Y+(i*91)%400-200,1.4,t+i,a=.6*sin(pi*clamp((t-6.4)/1.6,0,1)),sh=0) for i in range(12)]
        else:
            f.b(B3,0,0); f.b(sunp(),330,170,1.2,t*.1,d=.2); strip(f,mt,200,680,.3); f.b(p,1560,760,.72,d=.7); strip(f,h,0,790); drift(f,c,((300,560,1.3,-90),(1200,620,1.1,-80)),t,.8); u=(t-9.2)/2.8; r=rn(4)
            for i in range(11): k=r.uniform(.28,.62); x=-260+(i%4)*330+r.uniform(-60,60)+u*620*(.7+k); y=120+(i//4)*170+r.uniform(-30,30)+24*sin(t*2+i); q=.5*sin(t*6+i); f.b(wg,x-4,y-40*k*1.4,1.5*k,-.5+q,mul='#d8c8a8'); f.b(HH[i%3][int(t*50+i*7)%30],x,y,k*1.25); f.b(wg,x-10,y-32*k*1.4,1.65*k,-.3+q)
    return pic
@redo('g2',cam=[(0,960,425,1.05,960,425,1.0),(3.2,960,425,1.0,960,410,1.08),(6.02,960,425,1.0,960,400,1.10),(9.2,960,425,1.0,960,425,1.06)],light=[(-1,GREYL),(6.02,CLOSE),(9.2,WARM)])
def _():
    B=bg('#3a4a5a','#a8b0b0'); B2=bg('#4a6a6a','#e8d0a0',key='g2b'); h=hills('#3a4a48',GREY,40,5); sp=mk('lance',70,760,35,740,lambda c:(c.cord([(0,0),(0,-600)],12,'#5a6270',gloss=1.),c.fill(cr([(-5,-590),(-22,-630),(0,-720),(22,-630),(5,-590)]),'#dfe6ee',INK,4,h=10,r=11,tex='silk',gloss=1.))); R=R_('mingyan','reins',None,1,.8,gait='stand',cp=PURP); M=Fig('mingyan',2.9,1,'ride',0); G=Fig('girl2',2.7,-1,'ride',-1); G2=Fig('girl2',2.7,-1,'ride',4); m=Fig('mingyan',1.5,1,'stride',0,hold=IT('keyh',lambda c:(c.push(0,-6,pi/2-.0,.75),c.cord(circ(0,0,24),11,'#8a92a0',True,gloss=1.),c.cord([(24,0),(150,0)],11,'#8a92a0',gloss=1.),[c.cord([(x,0),(x,26)],10,'#8a92a0',gloss=1.) for x in(110,140)],c.pop()),160)); g=Fig('girl2',1.4,1,'stand',2); n=mk('ndl2',160,50,14,25,lambda c:(c.fill(limb([(0,0),(60,0),(136,0)],[6,4,1.2]),'#eef2f6',INK,2.4,h=6,r=6,gloss=1.),c.cord(circ(4,0,5),2.4,INK,True,tw=False)),1.5); ky=keyp(); thr=mk('ndlb',60,60,30,30,lambda c:c.fill(circ(0,0,16),RED,INK,3))
    def forest(f,t,u=0.,x0=700,rows=3,k0=.86,n=28,y0=790,up=1.):
        for r_ in range(rows):
            for i in range(n): x=x0+i*44+r_*17; o=(1 if x>1240 else -1)*u*300; f.b(sp,x+o,y0+r_*24+(1-up)*700,k0+.06*r_,.012*sin(t*1.5+i),sh=.3)
    def pic(f,t):
        if t<3.2: f.b(B,0,0); strip(f,h,0,760,.8); [f.b(sp,520+i*62+(i*37)%30,830-(i%3)*14,1.15+.10*(i%3),.012*sin(t*1.5+i),sh=.3) for i in range(25)]; f.b(R[int(t*8)%30],240,690,.82) ; f.cam=(f.cam[0]+shake(t,1.2,20),f.cam[1],f.cam[2])
        elif t<6.02: f.b(B,0,0); [f.b(sp,1080+i*78,1010-(i%2)*30,1.55,.01*sin(t*1.5+i),sh=.3) for i in range(12)]; u=ss(4.,4.8,t)-ss(5.2,5.6,t); M.draw(f,560,890,None,t,dict(F=blend(dict(F=(.4,1.1)),dict(F=(1.25,1.6)),u)['F'],R=('at',34,-120),over=1,nod=.04),mood=0 if t<5.3 else 3,fh='open'); v=clamp((t-4.7)/.6,0,1); f.b(n,lerp(870,1050,min(1,v*2)) if v<.5 else lerp(1050,830,(v-.5)*2),lerp(640,610,v)-120*(v>.5)*sin(pi*(v-.5)*2)+(v>=1)*(t-5.3)**2*900,1.0,v*7) if t>4.1 else None; burst(f,1050,610,.7,(t-5.)/.35,WHITE)
        elif t<9.2:
            f.b(B2,0,0); f.b(glow('#ffe8b0',800,520),960,330,1.3,a=.4); z=t>8.6; (G2 if z else G).draw(f,1290,890,None,t,dict(F=('at',26,-70) if z else (.2,.5),R=(.2,.5),nod=-.14+.10*ss(8.6,9,t))); P=sin((t-6.3)/.3*pi)**2 if 6.3<t<8.6 else 0; M.draw(f,600,900,None,t,dict(F=('w',1075-60*P,560-30*P,1),R=(.6,1.3),bend=.10,nod=.04),fh='point')
            for i in range(8):
                t1=6.45+i*.28; v=clamp((t-t1)/.4,0,1); a=-pi*.92+i*pi*.84/7
                if t>t1: f.b(n,lerp(1110,1300+300*cos(a),v),lerp(560,430+290*sin(a),v),lerp(.6,1.05,v),a if v>.9 else a+v*6); f.b(star(9,WHITE),lerp(1110,1300+300*cos(a),v),lerp(560,430+290*sin(a),v),1.4*sin(pi*v),t*3,sh=0)
        else:
            f.b(B2,0,0); u=ss(10.2,11.6,t); strip(f,h,0,760,.8); f.b(glow('#fff0b0',500,420),1240,560,1.4*u+.01,a=.6*u); forest(f,t,u,760,3,.86,26,800); g.at(f,330,815,None,t,dict(F=(1.35+.1*sin(t*4),1.8),R=('at',30,-70)),mood=2); m.at(f,700+30*u,825,None,t,dict(F=(1.35,1.5),R=(-.2,.1),bend=.12),it=pi/2+.9*ss(9.9,10.3,t)); burst(f,960,600,1.4,(t-10.1)/.6,YEL,14)
    return pic
@redo('g3',cam=[(0,960,425,1.0,960,400,1.12),(2.6,960,425,1.0,960,425,1.05),(6.02,960,425,1.0,960,425,1.06),(8.6,960,425,1.0,960,425,1.05)],light=[(-1,WARM),(6.02,GRIM),(8.6,DAY)])
def _():
    B=bg('#c9a03a','#f5e6a8'); B2=bg('#7a4a3a','#e0a868',key='g3b'); h=hills('#7a8a3a',GOLD,50,8); h2=hills('#a8a050','#f5e6a8',140,3); M=Fig('mingyan',3.9,1,'ride',2); HH=[gallop(c,None,k=.75) for c in('dun','gold','white','bay')]; Rm=R_('mingyan','high','whip',1,1.1,cp=PURP); r=rn(5); L=sorted([(r.uniform(-250,1950),r.uniform(470,740),r.integers(0,30),r.integers(0,4)) for _ in range(34)],key=lambda q:q[1]); wv_=mk('shoutw',700,700,350,350,lambda c:[c.cord(circ(0,0,r_,None,-.55,.55,20),12-i*2,YEL) for i,r_ in enumerate((150,215,280,335))]); m=Fig('mingyan',1.45,1,'kneel',-1); m2=Fig('mingyan',1.45,1,'stride',4); F=[Fig('foe',1.45,1,'stride',1,hold=SPEAR),Fig('foe',1.45,-1,'stride',1,hold=SWORD)]; rp=mk('rope',300,120,150,60,lambda c:[c.cord(circ(0,y,66,17),9,IV,True) for y in(-24,0,24)]); RS=R_('savar','cut','axe',1,1.15); RK=R_('khongor','charge','lance',1,1.15,cp=RED); RK0=R_('khongor','charge','lance',1,1.15,gait='stand',cp=RED); RK9=R_('savar','cut','axe',-1,1.15,gait='stand'); mt=mts('#8a5a48','#e0a868',220,5,None); hd=hills('#6a3a2a','#e0a868',50,5)
    def pic(f,t):
        if t<2.6:
            f.b(B,0,0); u=ss(.45,.8,t); f.cam=(f.cam[0]+shake(t,.8,30,1.1),f.cam[1],f.cam[2]); M.draw(f,640,990,None,t,dict(F=blend(dict(F=(.3,.6)),dict(F=('at',34,-128)),0)['F'] if u<.5 else ('at',58,-116),R=(.2,.4) if u<.5 else ('at',72,-150),bend=-.10*u+.06*(1-u),nod=-.06*u),mood=0 if u<.5 else 2,fh='flat')
            for i in range(4): v=(t-.8-i*.32)/.9; 0<v<1 and f.b(wv_,1000+v*620,440,1.0+1.7*v,0.,a=.9*(1-v),sh=.1)
        elif t<6.02:
            off=t*640; f.b(B,0,0); strip(f,h2,off*.4,580,.5); strip(f,h,off,780)
            for x,y,p,c in L: run(f,HH[c],x+50*sin(t*1.3+p),y,t,.50+(y-470)/520,p*2)
            [dust(f,x,810,t+x*.001,1.9) for x in(150,650,1150,1650)]; go(f,Rm,1050+30*sin(t),835,t,1.15)
        elif t<8.6:
            f.b(B2,0,0); strip(f,mt,200,660,.3); strip(f,hd,0,780); m.at(f,960,818,None,t,dict(F=('at',26,-34),R=('at',18,-30),over=1,nod=.24)); f.b(rp,966,560,1.25); F[0].at(f,470,815,None,t,dict(F=(1.25,1.5),R=(.8,1.3),bend=.10),it=1.35); F[1].at(f,1450,815,None,t,dict(F=(1.35,1.5),R=(.4,1.),bend=.10),it=.5); f.b(H1,1700+0*t,0,.01) if 0 else None; u=ss(7.6,8.6,t); [dust(f,120+i*90,770,t+i*.2,.5+.7*u) for i in range(2)]
        else:
            f.b(B2,0,0); strip(f,mt,200,660,.3); strip(f,hd,0,780); hit=(9.2,9.9); f.cam=(f.cam[0]+sum(shake(t,k,28,.4) for k in hit),f.cam[1],f.cam[2]); a,b=[clamp((t-k)/1.,0,1) for k in hit]
            F[0].draw(f,560+500*a if a else 560,(600 if not a else 600-900*sin(pi*a*.8)),1.4,t*2,'cheer' if a else 'guard',lean=a*5,mood=3 if a else 1) if a<1 else None; F[1].draw(f,1330-330*b,600-900*sin(pi*b*.8),1.4,t*2,'cheer' if b else 'guard',lean=-b*5,mood=3 if b else 1) if b<1 else None
            m2.at(f,960,820,None,t,'look' if t<10.2 else 'cheer') if t>9.9 else m.at(f,960,818,None,t,'sad'); t<10.0 and f.b(rp,966,560,1.25); t>=10. and t<11 and f.b(rp,966+80*(t-10),570+600*(t-10)**2,1.25,2*(t-10),a=11-t)
            go(f,RK if t<9.4 else RK0,lerp(-500,350,ss(8.6,9.4,t)),825,t if t<9.4 else t/8,1.05,du=t<10); burst(f,640,540,1.9,(t-9.2)/.5)
            go(f,RS_ if t<10.1 else RK9,lerp(2500,1560,ss(9.1,10.1,t)),825,t if t<10.1 else t/8,1.05,7,du=t<10.6); swoosh(f,1350,520,280,.2,(t-9.76)/.4,-1); burst(f,1330,540,1.9,(t-9.9)/.5)
    RS_=R_('savar','cut','axe',-1,1.15); return pic
@redo('g4',cam=[(0,960,425,1.0,960,425,1.05),(3.6,960,425,1.05,960,425,1.0),(6.02,960,425,1.0,960,425,1.05),(9.3,960,425,1.04,960,425,1.0)],light=[(-1,FIREL),(6.02,GREYL)])
def _():
    B=bg('#2a1c40','#c8603a',key='g4a'); h=hills('#3a1a2c','#e88a4a',60,6); mt=mts('#4a2444','#e88a4a',240,4,None); cm=camel(1.6,-1,1); Rr=R_('mingyan','high','sword',1,1.15,gait='rear',cp=PURP); Rg=R_('mingyan','reins',None,1,1.15,cp=PURP); Rc=R_('mingyan','cut','sword',1,1.15,cp=PURP); Rb=R_('mingyan','shoot',None,1,1.15,cp=PURP); fb=flame(cols=(YEL,WHITE,ORNG)); wp=wasp(1.8,-1); B2=bg('#3a4a6a','#a8a890',key='g4'); h3=hills('#4a5a4a',YEL,60,6); bw=mk('bow2',160,420,60,210,lambda c:(c.cord(cr([(-20,-190),(30,-120),(40,0),(30,120),(-20,190)],False),12,BRWN),c.cord([(-20,-190),(-20,190)],4,IV,tw=False)))
    def pic(f,t):
        if t<3.6:
            f.b(B,0,0); strip(f,mt,t*20,640,.4); strip(f,h,t*40,780); u=ss(.8,1.6,t); f.b(cm,1390-60*u,470+10*sin(t*4),1.32,-.05*u+.02*sin(t*4)); f.b((Rg if t<1.6 else Rr)[int(t*40)%30],lerp(200,500,ss(0,1.5,t)),595,1.1)
            for i in range(12): v=(t*1.1+i/12)%1; t>1.3 and f.b(fb,1010-v*470,350+v*120+46*sin(i*2.3)*v,.5+1.0*v,-pi/2+.3*sin(i),a=min(1,3*(1-v)),sh=.2)
            embers(f,t,14)
        elif t<6.02:
            hit=4.7; f.b(B,0,0); strip(f,mt,200+t*60,640,.4); strip(f,h,t*300 if t<hit else hit*300,780); f.cam=(f.cam[0]+shake(t,hit,30),f.cam[1],f.cam[2]); v=clamp((t-3.7)/1.6,0,1); x=lerp(420,1300,v); y=600-280*sin(pi*v); k=ss(hit,hit+.7,t); f.b(cm,1330+60*k,500+190*k,1.32,.62*k+.02*sin(t*4)); f.b((Rr if t<hit-.1 else Rc)[int(t*30)%30],x+330*max(0,t-5.3),y,1.1,-.25+.5*v); swoosh(f,x+230,y-10,320,.45,(t-hit+.14)/.42); burst(f,1230,400,2.2,(t-hit)/.55,ORNG,16); t<hit and [f.b(fb,1000-((t*1.1+i/9)%1)*700,430+90*((t*1.1+i/9)%1),.5+.9*((t*1.1+i/9)%1),-pi/2,a=min(1,3*(1-((t*1.1+i/9)%1))),sh=.2) for i in range(9)]; smoke(f,1100,640,t,1.1,'#5a3a34',5,360,.7*ss(hit,hit+.5,t))
        else:
            f.b(B2,0,0); strip(f,h3,t*330,780); hits=(8.3,10.6); f.cam=(f.cam[0]+sum(shake(t,k,20,.35) for k in hits),f.cam[1],f.cam[2])
            for i in range(2):
                k=clamp((t-hits[i])/.9,0,1); X=lerp(2300,1260+i*300,out(6.1+i*.3,7.2+i*.3,t))+50*sin(t*2.2+i*2)*(1-k)+200*k; Y=270+i*170+44*sin(t*3.1+i)*(1-k)+560*k*k; q=.5*sin(t*38+i)*(1-k); r=.08*sin(t*3)+2.6*k
                if k<1: f.b(wp[1],X+26,Y-26,1.15,.3+q+r,a=.8,mul=(.8,.8,.85)); f.b(wp[0],X,Y,1.15,r); f.b(wp[1],X+14,Y-20,1.15,-.1+q+r,a=.85)
            shot=t<9.3; f.b((Rb if shot else Rc if t>10.45 else Rr)[int(t*40)%30],500+260*ss(9.6,10.5,t),(590-(0 if shot else 150*sin(pi*clamp((t-9.6)/1.9,0,1)))),1.1); dust(f,360,800,t,1.2) if shot else None
            if shot: f.b(bw,700,486,.85,-.12); v=clamp((t-8.0)/.3,0,1); f.b(arrowp(l=200),lerp(620,1180,v),lerp(484,330,v),1.1,-.27) if t<8.35 else None
            else: swoosh(f,1060,430,320,.3,(t-10.45)/.42)
            burst(f,1230,300,1.5,(t-hits[0])/.45); burst(f,1420,430,1.8,(t-hits[1])/.5); rain(f,t,60)
    return pic
@redo('g5',cam=[(0,960,425,1.0,960,425,1.06),(3.3,1000,470,1.05,980,430,1.0),(6.02,960,425,1.0,960,425,1.05),(9.2,960,425,1.0,960,400,1.12)],light=[(-1,NIGHT),(3.3,DARK),(6.02,DAY),(9.2,WARM)])
def _():
    B=hall2('g5','#2a2348','#4a3a4a','#4a2a5a'); kh=Fig('khurmen',1.9,1,'stand',0); KH2=Fig('khurmen',3.6,1,'ride',0); bd=mk('bed2',1300,260,650,90,lambda c:(c.fill(limb([(-520,0),(520,0)],[46,46]),DRED,GOLD,6,h=16,r=36,tex='silk'),c.fill(np.array([(-600,50),(600,50),(600,130),(-600,130)],float),ORNG,GOLD,6,h=8,r=16),meander(c,-580,590,74,28,DRED,5),c.fill(limb([(-352,-44),(-206,-50)],[38,38]),IV,GOLD,5,h=14,r=30,tex='silk'))); sp_=spider(2.2); am=seal(1.2,TURQ,GOLD); G=Fig('girl',2.6,1,'ride',4); M=Fig('mingyan',2.6,-1,'ride',3); M2=Fig('mingyan',3.1,-1,'ride',4); sf=mk('scarf',520,220,40,110,lambda c:(c.fill(cr([(0,-40),(120,-70),(260,-30),(420,-60),(440,30),(280,66),(130,24),(10,50)]),YEL,RED,5,h=10,r=22,tex='silk',gloss=.6),[c.cord(spiral(x,-6,22,1.4,x),4,RED) for x in(90,210,340)]),2.); B2=bg('#2f7f8a','#f0d890',key='g5'); h=hills('#4a9a6a',GOLD,50,5); th=mk('silkth',12,900,6,890,lambda c:c.cord([(0,0),(0,-880)],3,IV,tw=False)); web=mk('web',700,700,350,350,lambda c:([c.cord([(0,0),(330*cos(a),330*sin(a))],3,IV,tw=False) for a in np.arange(0,2*pi,pi/5)],[c.cord(np.array([(r_*cos(a),r_*sin(a)) for a in np.arange(0,2*pi+.1,pi/5)]),2.4,IV,tw=False) for r_ in(80,150,220,300)]))
    def pic(f,t):
        if t<3.3: f.b(B,0,0); f.b(web,1760,60,1.3,a=.7,sh=.2); f.b(web,120,40,1.,a=.6,sh=.2); f.b(bd,960,760,1.25); kh.draw(f,1010,700,None,t*.6,dict(F=('at',40,-40),R=(.2,.3)),lean=-pi/2,sleep=True); u=ss(.3,2.9,t); y=lerp(-80,470,u); f.b(th,800,y-20,1.,sh=.2); f.b(am,800,640+4*sin(t*1.8),.5); f.b(sp_,800,y,.75,.06*sin(t*9))
        elif t<6.02: f.b(B,0,-60); KH2.draw(f,1010,980,None,t*.6,dict(F=('at',18,-66+4*sin(t*1.6)),R=(.1,.2),nod=.16),sleep=t<5.5,mood=3); v=ss(4.2,5.6,t); y=lerp(520,640,ss(3.3,3.9,t))-v*900; X=1010+330*ss(4.1,5.0,t); f.b(th,X,y-30,1.,sh=.2); f.b(am,X,730 if t<4.1 else y+110,.9,.15*sin(t*6)*(t>4.1)); f.b(sp_,X,y,1.35,.06*sin(t*9)); burst(f,1010,690,.8,(t-4.1)/.4)
        elif t<9.2:
            f.b(B2,0,0); strip(f,h,0,800); u=ss(7.6,8.4,t); M.draw(f,1360,890,None,t,dict(F=('at',34,-30),R=(.3,.9),nod=.08)); 
            if u<1: G.draw(f,600,890,2.6*(1-.5*u),t,dict(F=(1.25,1.7),R=('at',34,-60),nod=.06),al=1-u,fh='flat'); f.b(am,600+250*(1-u),700,.55*(1-u)+.01)
            spark(f,620,560,(t-7.4)/1.3,1.9,YEL,9); u>0 and silk(f,lerp(840,1010,ss(8,9.2,t)),470+20*sin(t*3),1.05*u,.10+.06*sin(t*2.4),t)
        else: f.b(B2,0,0); f.b(sunp(YEL,ORNG,150),960,380,2.8,t*.05,d=.2); silk(f,880,742,.98,.16+.03*sin(t*2.),t); M2.draw(f,1010,900,None,t,dict(F=('at',40,-56),R=('at',34,-34),over=1,nod=.12),sleep=t>10.4); M2.s_=0
    return pic
