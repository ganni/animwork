from redo import *
def play(f,m,x,y,t,pz=None,rot=.60,k=None,**kw):       # playing the товшуур, sitting
    k=k or m.K; F=m.flip; ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),2.); st=9*sin(t*9)
    m.draw(f,x,y,k,t,pz or dict(F=('at',8+st*.3,2+st),R=('at',74+5*sin(t*1.7),-92+6*sin(t*1.7)),over=1,nod=.06),mid=lambda s:f.b(ts,x+16*k*F,y-22*k,k,F*(rot+.02*sin(t*2)),sh=.4),**kw)
def claw(col='#5d3a78',k=1.):
    return mk(f'claw{col}',520,900,260,560,lambda c:(c.fill([limb([(0,360),(10,120),(0,0)],[70,58,62])]+[limb([(q*46,-10),(q*78,-90-20*(2-abs(q))),(q*92,-170-26*(2-abs(q)))],[26,24,16]) for q in(-2,-.7,.7,2)]+[limb([(70,40),(150,0),(170,-50)],[26,22,14])],col,YEL,6,h=18,r=40),[c.fill(cr([(q*92-13,-170-26*(2-abs(q))),(q*96,-262-26*(2-abs(q))),(q*92+13,-170-26*(2-abs(q)))]),IV,INK,4,h=8,r=9,tex='silk') for q in(-2,-.7,.7,2)],c.fill(cr([(158,-46),(190,-130),(186,-40)]),IV,INK,4,h=8,r=9,tex='silk'),[c.cord(spiral(x,y,24,1.4),5,YEL) for x,y in((0,40),(4,170),(6,290))]),k)
@redo('o1',cam=[(0,960,360,1.0,960,400,1.10),(3.3,960,425,1.0,980,420,1.10),(6.7,960,425,1.16,960,425,1.)],light=[(-1,MOONL),(3.3,FIREL),(6.7,NIGHT)])
def _():
    B=bg('#101634','#33305e'); m1=mts('#1f2550','#5b62a8',260,3,'#8d94c8'); h1=hills('#24264f','#5b62a8',90,4); h2=hills('#171a38','#7a5a3a',60,7,orn=False); g=gerp('#cfc2a4',DRED,1.); s1=Fig('singer',.62,legs='sit'); S=Fig('singer',3.0,legs='sit',mood=0); S2=Fig('singer',1.75,legs='sit'); ls=[(Fig(n,k,fl,'sit',p) ,x,y,ps) for n,k,fl,p,x,y,ps in(('folk',1.2,-1,4,1450,720,'think'),('folkw',1.15,-1,4,1660,736,'clasp'),('boy',.95,-1,3,1290,770,'chin'),('elder',1.2,1,None,170,740,'sitrest'))]
    N=[rev(mk(f'son{i}',1300,260,20,130,lambda c,i=i:c.cord(cr([(j*92,(34+j*3)*sin(j*1.15+i)) for j in range(14)],False),7-i,[GOLD,TURQ,PINK][i])),'x',3.2) for i in range(3)]; J=ride('aranzal','jangar','high',1,.7,'spear',cp=RED); gl=glow('#e08840',330,260)
    def pic(f,t):
        if t<3.3:
            f.b(B,0,0); stars(f,t,2,70,600); f.b(moonp(),1500,190,1.5,d=.2); strip(f,m1,300,640,.4); strip(f,h1,500,700,.6); strip(f,h2,0,790,.9); f.b(g,1130,742,.62); f.b(gl,900,740,.7,a=.55+.06*sin(t*9)); s1.at(f,820,768,.42,t,'rest'); fire(f,905,772,.42,t); [Fig(n,.4,-1,'sit').at(f,x,768,.4,t,'rest') for n,x in(('folk',985),('folkw',1035),('elder',1080))]
        elif t<6.7:
            f.b(B,0,0); stars(f,t,2,30,500); f.b(gl,1240,860,2.1,a=.55+.05*sin(t*7)); play(f,S,820,690,t,mood=4 if t>5 else None); embers(f,t,14,1100,1800)
        else:
            f.b(B,0,0); stars(f,t,2,60,600); f.b(moonp(),1650,130,1.,d=.2); strip(f,m1,300,640,.4); strip(f,h1,500,700,.6)
            for i,r in enumerate(N): sew(f,r,700,330-i*80+12*sin(t*1.3+i),t,6.9+i*.45,a=.95)
            u=ss(8.2,9.6,t); f.b(J[int(t*36)],lerp(900,1480,ss(8.2,13,t)),250+14*sin(t*2),.72,a=.92*u,mul=(1.05,.92,.62),sh=.2)
            strip(f,h2,0,770,.9); f.b(g,330,700,1.3); f.b(gl,960,740,1.2,a=.5+.05*sin(t*8)); play(f,S2,640,672,t,sleep=t>8,mood=4); fire(f,1010,800,1.05,t); [q.at(f,x,y+60,None,t+i,ps) for i,(q,x,y,ps) in enumerate(ls)]; embers(f,t,10,900,1150)
    return pic
@redo('a1',cam=[(0,960,425,1.,960,400,1.06),(2.6,960,425,1.,960,440,1.12),(6.02,960,425,1.02,960,410,1.16),(9.2,960,425,1.14,960,425,1.)],light=[(-1,GRIM),(2.6,FIREL),(6.02,FIREL),(9.2,GREYL)])
def _():
    B=bg('#4a1d3a','#c8562f'); B2=bg('#2a1428','#a8402a',key='a1c'); B3=bg('#5a6272','#c2ab9a',key='a1d'); h=hills('#3a2030','#c8562f',80,5); h2=hills('#5a2a35','#e2782a',130,2); mg=mangas(2.); mg3=mangas(1.5,3,'#3f5a4a','g'); g=gerp(k=1.4); cl=claw(k=1.); P=[(Fig(n,k,1 if d>0 else -1,'run',md),x,d,ps) for n,k,md,x,d,ps in(('folkw',.62,3,760,-1,'cheer'),('folk',.66,3,1080,1,'cheer'),('girl',.58,3,520,-1,dict(F=(-.9,.2),R=(1.1,1.9))),('boy2',.42,3,1250,1,dict(F=(-.9,.2),R=(1.1,1.9))))]
    K=Fig('boyj',3.3,legs='ride',mood=3); K2=Fig('boyj',.72,mood=-1); S=steed('aranzal',.95,1,False,neck=.42); fa=Fig('folk',1.05,1,'stride',1,hold=SPEAR); fa2=Fig('elder',1.,1,'stride',1,hold=SWORD); sm=cloud('#5b4a58','#2a1c2c')
    def pic(f,t):
        if t<2.6:
            f.b(B,0,0); u=out(.5,2.4,t); drift(f,sm,((200,110,1.4,20),(1100,70,1.7,26),(1800,190,1.2,18)),t); strip(f,h2,500,620,.5); f.b(mg,960+shake(t,2.0,14),lerp(1300,560,u),2.0,.03*sin(t*2.4),mul=(.16,.08,.16)); strip(f,h,100,700); [f.b(g,x,770+i%2*20,k*.62) for i,(x,k) in enumerate(((330,1.),(620,.85),(1300,.9),(1600,1.05)))]; [q.at(f,x,820,.36,t,'look') for q,x in((K2,860),)]
        elif t<6.02:
            f.cam=(f.cam[0]+shake(t,3.4,26),f.cam[1],f.cam[2]); f.b(B,0,0); smoke(f,300,700,t,1.6); smoke(f,1650,700,t+2,1.7); f.b(mg,1240+20*sin(t*2),lerp(640,560,ss(2.6,4,t)),2.0,.05*sin(t*2.6),sy=1+.012*sin(t*3)); strip(f,h,100,770)
            for i,(x,k) in enumerate(((250,1.05),(620,.8))): f.b(g,x,770,k,-.05*i); fire(f,x,750,1.5*k,t,i)
            v=ss(2.9,3.4,t); f.b(cl,760,lerp(-700,250,v)-40*ss(4.2,5.2,t),1.,pi+.12,sh=.5); f.b(g,770,812,.9,.12*v,sy=1-.42*v); fire(f,770,800,1.1*v+.01,t,2)
            fa.at(f,1060,805,.95,t,dict(F=(1.1,1.5),R=('item',60),bend=.05),it=.75,mul=(.5,.32,.34)); fa2.at(f,930,812,.9,t,'swingup',it=-.6,mul=(.5,.32,.34))
            for i,(q,x,d,ps) in enumerate(P): q.at(f,x+d*(t-2.6)*170,835+i%2*8,None,t*1.6+i,ps); 
            embers(f,t,20)
        elif t<9.2:
            f.b(B2,0,0); [fire(f,x,900,3.0,t*.8,i,.55) for i,x in enumerate((200,520,1420,1760))]; f.b(glow('#ff8a3a',600,400),960,800,1.4,a=.32+.05*sin(t*9)); K.draw(f,960,900,None,t,dict(F=('at',20,-66),R=('at',30,-62),over=1,nod=.06),mood=3 if t<7.4 else -1,lean=.02*sin(t*14)*(t<7.4)); tear(f,930,335,t,7.7,230,1.2); tear(f,1062,335,t,8.3,230,1.1); embers(f,t,24)
        else:
            f.b(B3,0,0); strip(f,h2,500,600,.5,mul=(.62,.66,.76)); strip(f,h,100,770,mul=(.7,.74,.84)); [(f.b(g,x,775,.75*k,.10*(-1)**i,sy=.62,mul=(.34,.32,.36)),smoke(f,x,740,t+i,.8,'#6a6a74',5,560,.6)) for i,(x,k) in enumerate(((240,1.),(1530,1.1),(1780,.8)))]; dsteed(f,S,lerp(700,770,ss(9.2,10.6,t)),640,.95,t,1,.30+.03*sin(t*2)); K2.at(f,1080,800,.66,t,dict(F=(.1,.2),R=('at',36,-140),nod=.12))
            for i in range(26): v=(t*.13+i*.137)%1; f.b(star(8,'#8a8890'),(i*173)%1960+50*sin(t+i),-20+v*860,1.1,t+i,a=.8,sh=0)
    return pic
@redo('a2',cam=[(0,960,425,1.,980,420,1.12),(3.1,960,425,1.06,960,425,1.),(6.2,960,425,1.02,960,425,1.02),(10.4,960,425,1.,960,400,1.14)],light=[(-1,WARM),(3.1,DAY),(10.4,WARM)])
def _():
    B=bg('#e7a653','#f7e2a8'); B2=bg('#d9642f','#f6d08a',key='a2b'); h=hills('#b5562a',GOLD,60,8); h2=hills('#d98a3a','#b5562a',150,3); hs=hills('#3a1a1c','#7a2f22',90,6,orn=False); G1=ride('aranzal','boyj','reins',1,1.7,None,cp=RED,child=True); G=ride('aranzal','boyj','high',1,1.,'sword',cp=RED,child=True); Rr=ride('aranzal','boyj','high',1,1.3,'sword',cp=RED,child=True,gait='rear'); fo=fort('#8c5a40',GOLD); D=[door(1),door(-1)]; c=cloud(IV,RED); gd=[Fig('foe',.8,-1,'stride',3) for _ in(0,1)]; pl=mk('plank',150,60,75,30,lambda c:c.fill(np.array([(-60,-12),(58,-16),(62,10),(-56,14)],float),DRED,GOLD,4,h=7,r=9)); T3=(6.6,7.8,9.0)
    def pic(f,t):
        if t<3.1:
            f.b(B,0,0); f.b(sunp(ORNG,YEL,120),1550,260,1.8,t*.1,d=.2); strip(f,h2,t*900,760,.5,mul=(1.,.95,.85)); wind(f,t,7); f.b(G1[int(t*60)],820,640,1.95); grass(f,t,'#5a2a18',1700)
        elif t<6.2:
            u=(t-3.1)/3.1; f.b(B2,0,0); f.b(sunp(YEL,ORNG,150),lerp(1000,960,u),430,2.5,t*.05,d=.2); strip(f,h2,t*50,700,.6,mul=(.75,.5,.5)); [f.b(fo,1500+i*190,650-i*8,.62-.08*i,mul=(.35,.2,.24)) for i in range(3)]; strip(f,hs,t*140,770); f.b(G[int(t*60)],lerp(380,1040,u),585,.5,mul=(.22,.12,.16)); dust(f,lerp(380,1040,u)-60,690,t,.6,'#c8703a')
        else:
            off=(t-6.2)*760; f.b(B,0,0); drift(f,c,((300,120,1.,-40),(1300,190,.8,-30),(2000,90,1.1,-46)),t); strip(f,h2,off*.4,640,.5); strip(f,h,off,770); z=ss(10.3,10.4,t)
            if t<10.4:
                for i,t1 in enumerate(T3):
                    x=1080-(t-t1)*760; v=max(0,t-t1)
                    if not -700<x<2700: continue
                    f.b(fo,x,790,2.3)
                    if v==0: [f.b(D[q],x+s*62*1.15,786,1.95) for q,s in((0,-1),(1,1))]
                    else:
                        [f.b(D[q],x+s*62+v*(900+q*260),700-v*(700+q*300)+v*v*1500,1.95,v*(7+q*2)*s,a=1. if v<1.4 else 0) for q,s in((0,-1),(1,1))]; burst(f,x+40,560,1.9,v/.55,IV,12)
                        for j in range(7): f.b(pl,x+v*(300+j*170),620-v*(900-j*90)+v*v*1500,.9+.1*(j%3),v*(5+j)) if v<1.3 else None
                        [q.draw(f,x+v*(500+j*330),520-v*620+v*v*1300,.8,t,'cheer',lean=-v*(3+j)) for j,q in enumerate(gd)] if v<1.2 else None
                f.cam=(f.cam[0]+sum(shake(t,q,22,.4) for q in T3),f.cam[1],f.cam[2]); go(f,G,760,792,t,1.25)
            else: f.b(sunp(YEL,ORNG,130),960,360,2.3,t*.1,d=.2); [f.b(fo,x,780,1.5,r,sy=.8,mul=(.8,.75,.75)) for x,r in((260,-.12),(1700,.14))]; [smoke(f,x,640,t+i,1.,'#c8a080',5,420,.6) for i,x in enumerate((260,1700))]; f.b(Rr[int(t*20)],960,585,1.35)
    return pic
@redo('a3',cam=[(0,960,425,1.02,960,425,1.06),(3.4,960,425,1.,960,380,1.12),(6.02,960,425,1.0,960,410,1.08),(9.,960,425,1.1,960,425,1.)],light=[(-1,GRIM),(3.4,WARM),(6.02,GRIM),(9.,GREYL)])
def _():
    B=bg('#28586e','#8fb0a0'); B2=bg('#e2a24a','#f5dfa0',key='a3b'); B3=bg('#2f3f5a','#9a8a8a',key='a3c'); h=hills('#2f4a3f',GOLD,70,6); cs=('#5d3a78','#7a3030','#2f5a50','#8a6a1a','#3a3f7a'); M=mangas(2.,3,cs[0],'L'); mg=[mangas(1.,3,c,str(i)) for i,c in enumerate(cs)]; K=Fig('boyj',1.15,1,'stride',1,hold=SWORD); K2=Fig('boyj',.95,1,'stand',2,hold=SWORD); si=Fig('shigshirge',3.1,-1,'ride'); kb=Fig('boyj',1.6,1,'stand',3); s2=Fig('shigshirge',1.65,-1,'stand',1,rh='fist'); kt=Fig('boyj',.85,1,'ride',1); tl=mk('tail3',1,1,0,0,lambda c:None) if 0 else None; rp=mk('ropeb',300,170,150,85,lambda c:[c.cord(circ(0,y,58,15),10,IV,True) for y in(-44,-18,8,34)]); ln=mk('ropeh',40,420,20,10,lambda c:c.cord([(0,0),(0,400)],9,IV)); lg=[mk(f'kidl{i}',160,200,80,20,lambda c,i=i:(c.fill(limb([(0,0),(10,50),(-6 if i else 22,92)],[24,18,13]),'#d9a02e',GOLD,4,h=9,r=16),boot(c,-6 if i else 22,120,.1,DRED))) for i in(0,1)]
    def pic(f,t):
        if t<3.4:
            hits=(.9,1.8,2.7); f.b(B,0,0); strip(f,h,0,790); w=sum(exp(-((t-q-.08)/.14)**2) for q in hits); f.b(M,1330+50*w,520+12*sin(t*3),2.0,.05*sin(t*3.2)+.14*w,mul=(1+.35*w,1-.2*w,1-.2*w)); i=sum(t>q for q in hits); u=(t-(0,.9,1.8,2.7)[i])/.9; x=lerp((430,760,520,800)[i],(760,520,800,560)[i],ss(0,1,u)); y=560-260*sin(pi*min(u,1)); n=min((abs(t-q),t-q) for q in hits)[1]; K.draw(f,x,y,None,t,blend('swingup','swing',ss(-.16,.06,n)-ss(.35,.7,n)),it=lerp(-.9,1.9,ss(-.16,.06,n)-ss(.35,.7,n)),lean=.18)
            for j,q in enumerate(hits): swoosh(f,1010,(400,560,360)[j],250,.2,(t-q+.06)/.4); burst(f,1130,(420,560,380)[j],1.3,(t-q)/.45,YEL)
        elif t<6.02:
            f.b(B2,0,0); f.b(sunp(RED,YEL,130),960,300,2.0,t*.08,d=.2); strip(f,h,0,800,mul=(1.1,.95,.6)); L=((480,760,1.35),(1440,760,-1.35),(760,700,1.7),(1170,705,-1.6),(960,620,1.5)); [f.b(mg[i],x,y,1.05,r+.01*sin(t*4+i)) for i,(x,y,r) in enumerate(L)]; K2.at(f,960,555,.95,t,'raiseF',it=.15+.1*sin(t*5),R=(-.2,.7)); f.b(star(130,WHITE),850,130,1.1*abs(sin(t*2)),t,a=.8,sh=0)
        elif t<9.:
            u=out(6.02,7.2,t); f.b(B3,0,0); strip(f,h,0,820,mul=(.6,.65,.75)); si.draw(f,1330,lerp(1300,760,u),None,t,dict(F=(.25,.9),R=(1.0,1.5),bend=.26,nod=.10)); kb.draw(f,430,860,1.7,t,dict(F=(-.2,.3),R=(1.2,2.3),nod=-.30,bend=-.10))
        else:
            f.b(B3,0,0); f.b(moonp(110),1500,230,1.4,d=.2); strip(f,h,0,790,mul=(.6,.65,.75)); s2.at(f,1080,812,None,t,dict(F=(-1.0,.62),R=(1.75,2.2),nod=.05),cp=None) if 0 else s2.at(f,1080,812,None,t,dict(F=(-1.0,.62),R=(1.75,2.2),nod=.05)); hx_,hy_=1080-1.65*150,812-197*1.65-1.65*120; sw=.16*sin(t*2.6); X=hx_+sin(-sw)*200*-1; f.b(ln,hx_,hy_,.52,sw,sh=.3); x,y=hx_-sin(sw)*330,hy_+cos(sw)*330
            [f.b(lg[i],x+(-1)**i*16,y,1.05,sw+.55*sin(t*9+i*pi)) for i in(0,1)]; kt.draw(f,x,y,.95,t,dict(F=(.2,.3),R=(.1,.2)),lean=sw,mood=1); f.b(rp,x,y-60,.95,sw)
    return pic
@redo('a4',cam=[(0,960,425,1.1,960,400,1.22),(2.9,960,425,1.,960,440,1.10),(6.02,960,425,1.02,960,425,1.06),(8.7,960,425,1.02,960,410,1.14)],light=[(-1,DARK),(2.9,HALL),(8.7,CLOSE)])
def _():
    B=hall2('a4','#4a3550','#7a4a3a','#6a3a5a',win=True); B2=bg('#2a1c34','#6a2a34',key='a4c'); si=Fig('shigshirge',4.4,1,'ride',1); bl=mk('blade',240,1100,120,1050,lambda c:(c.fill(cr([(-46,0),(-58,-520),(18,-1010),(74,-980),(44,-500),(44,0)]),'#cfd6de',INK,7,h=16,r=40,tex='silk',gloss=1.),c.cord([(-16,-30),(-22,-520),(30,-940)],5,'#9aa4b0',tw=False))); s=Fig('shigshirge',1.42,1,'stride',1,hold=IT('bigsw',sword(200),240)); j=Fig('boyj',1.05,-1,'kneel',3); k=Fig('boyk',1.05,-1,'run',1); k2=Fig('boyk',1.15,-1,'stride',1); J=Fig('boyj',2.9,-1,'ride',3); Kb=Fig('boyk',3.3,-1,'ride',1); lb=mk('beam',700,1000,350,40,lambda c:c.fill(np.array([(-60,0),(60,0),(300,940),(-200,940)],float),'#f6dfa0',h=0,r=2)); lb=soft_('beam',900,1000,lambda c:c.fill(np.array([(-90,-460),(60,-460),(360,460),(-220,460)],float),'#f6dfa0',h=0,r=2),60)
    def pic(f,t):
        if t<2.9:
            f.b(B2,0,0); si.draw(f,1100,1010,None,t,dict(F=('at',20+.7*sin(t*23),-80),R=(.1,.2),nod=.04),fh='fist'); u=out(.5,1.7,t); f.b(bl,lerp(330,470,u),lerp(2000,960,u),1.,.10); f.b(star(130,WHITE),540,190,2.2*sin(pi*clamp((t-1.6)/.8,0,1)),t,sh=0)
        elif t<8.7:
            f.b(B,0,0); f.b(lb,1130,430,1.,a=.30); z=ss(7.25,7.5,t); w=ss(7.0,7.25,t); s.at(f,640,800,None,t,blend(dict(F=(3.95,3.1),R=(1.1,1.7),bend=-.16),dict(F=(2.6,2.2),R=(1.1,1.7),bend=.05),w*(1-.55*z)),it=lerp(-.75,.35,w)-.35*z); j.at(f,1230,800,None,t,dict(F=('at',30,-20),R=('at',32,-18),over=1,bend=.18,nod=.12),mood=3 if t>6 else -1)
            if t>6.02:
                u=clamp((t-6.05)/1.05,0,1); (k.at(f,lerp(2150,1100,u),800,.95,t*1.7,dict(F=(1.3,1.5),R=(1.5,1.9),bend=.3)) if u<1 else k2.at(f,1075,800,1.0,t,dict(F=(-1.75,-1.65),R=(1.75,1.85),bend=-.03,nod=-.18))); burst(f,1000,420,1.2,(t-7.25)/.5,YEL)
        else:
            f.b(B2,0,0); f.b(glow('#ffb060',700,500),900,420,1.3,a=.35); J.draw(f,1420,900,None,t,dict(F=(.1,.2),R=(.1,.2),nod=.05),mood=3); Kb.draw(f,820,960,None,t,dict(F=(-1.55,-1.5),R=(1.7,1.75),nod=-.05)); f.b(bl,lerp(250,30,ss(9.4,11.4,t)),lerp(560,1050,ss(9.4,11.4,t)),.8,.62)
    return pic
@redo('a5',cam=[(0,960,425,1.,980,425,1.05),(3.6,960,425,1.0,960,425,1.06),(6.02,960,425,1.02,980,400,1.14),(8.15,960,425,1.,960,425,1.),(9.03,960,425,1.1,960,425,1.02)],light=[(-1,DAY),(6.02,CLOSE),(8.15,DAY),(9.03,GRIM)])
def _():
    B=bg('#3f7f9a','#e8cf90'); B2=bg('#2a4a5a','#a8b890',key='a5c'); B3=bg('#8a4a3a','#e8b878',key='a5d'); h=hills('#6f8f3f',GOLD,50,8); h2=hills('#4f7a6a',IV,150,3); mt=mts('#5a86a0',IV,240,5); G=ride('aranzal','boyj','wave',1,1.2,None,child=True); H1=[ride(c,None,k=.9) for c in('grey','white','dun','bay')]; hs=[ride(c,None,k=.4) for c in('grey','white','dun','bay')]; g2=ride('aranzal','boyj','wave',1,.4,None,child=True); T=Fig('tseej',2.9,1,'ride',1); r=rn(4); L=sorted([(r.uniform(-100,2000),r.uniform(690,860),r.integers(0,30),r.integers(0,4)) for _ in range(13)],key=lambda q:q[1]); L2=sorted([(r.uniform(0,1),r.uniform(-1,1),r.integers(0,30),r.integers(0,4)) for _ in range(70)],key=lambda q:q[1]); bw=[mk(f'bow{i}',620,720,330,360,lambda c,i=i:bow(300,(26,130)[i],0.,False)(c)) for i in(0,1)]; ar=arrowp(2.,'#4a7a2a',BRWN,300); a2=arrowp(1.6,'#4a7a2a'); Gd=ride('aranzal','boyj','sad',1,1.25,None,child=True,mood=-1,tag='hit')
    def pic(f,t):
        if t<3.6:
            f.b(B,0,0); strip(f,mt,t*40,600,.3); strip(f,h2,t*260,680,.5); strip(f,h,t*700,770); [f.b(H1[c][int(t*60)+p*2],x+70*sin(t*1.1+p),y-150,.7+.0016*(y-690),mul=(.96,.97,1.)) for x,y,p,c in L if y<770]; go(f,G,760,800,t,1.1); [f.b(H1[c][int(t*60)+p*2],(x*1.4+t*160)%2900-400,y-130,1.,) for x,y,p,c in L if y>=770]; dust(f,1300,850,t,2.2); dust(f,500,850,t+.4,2.2)
        elif t<6.02:
            f.b(B,0,0); strip(f,mt,300,430,.3); strip(f,h2,100,560,.5); [strip(f,h,200+i*500,640+i*90) for i in range(3)]
            for u,v,p,c in L2: q=(u+t*.07)%1; X=lerp(-200,2150,q); Y=700-150*sin(q*2.6)+v*78; f.b(hs[c][int(t*60)+p*2],X,Y,.27+.0003*(Y-500)); 
            q=.16; X=lerp(-200,2150,q); f.b(g2[int(t*60)],X+165*(t-3.6),660,.42); [dust(f,300+i*330,770,t+i*.3,1.5,a=.6) for i in range(5)]
        elif t<8.15:
            f.b(B2,0,0); f.b(sunp(YEL,ORNG,90),1500,200,1.4,d=.2); u=ss(6.2,7.4,t); x,y=640,900; hx,hy=x+410,560; T.draw(f,x,y,None,t,dict(F=('w',hx-lerp(110,236,u),hy+6,1),R=('w',hx+8,hy),bend=.02),fh='fist',rh='fist',mid=lambda s:(f.b(bw[1 if u>.5 else 0],hx,hy,1.05,sh=.4),f.b(ar,hx-lerp(60,176,u),hy,1.0))); f.b(star(130,WHITE),hx+230,hy-16,1.2*sin(pi*clamp((t-7.4)/.7,0,1)),t,sh=0)
        elif t<9.03:
            f.b(B,0,0); strip(f,h2,(t-8.15)*2600,700,.5); strip(f,h,(t-8.15)*5200,800); wind(f,t*2.4,9); f.b(a2,700,420+6*sin(t*60),1.8,.05); f.cam=(f.cam[0]+4*sin(t*70),f.cam[1],1.)
        else:
            u=ss(9.1,11.6,t); f.b(B3,0,0); f.b(sunp(ORNG,YEL,110),300,240,1.5,d=.2); strip(f,h2,t*120,680,.5,mul=(.9,.7,.6)); strip(f,h,t*500,790,mul=(1.,.75,.6)); burst(f,820,400,1.4,(t-9.03)/.5,RED); G9=Gd; x=lerp(860,1080,u); go(f,G9,x,806,t,1.35); f.b(a2,x-120,380+11*sin(t*12.5+2),.95,.10)
    return pic
@redo('a6',cam=[(0,960,425,1.06,960,425,1.),(6.02,960,425,1.0,960,425,1.06),(9.35,960,425,1.02,960,400,1.12)],light=[(-1,WARM),(9.35,CLOSE)])
def _():
    B=bg('#7a3f5a','#e8a878'); B2=bg('#a85a4a','#f0c890',key='a6c'); h=hills('#a85a4a',GOLD,60,5); mt=mts('#8a5a78','#e8b098',240,6,'#f4d9c8'); Hw=ride('aranzal','boyj','sad',1,1.,None,child=True,mood=-1,sleep=True,gait='walk'); mo=Fig('mother',1.35,-1,'walk',-1); mo2=Fig('mother',1.35,1,'walk',-1); mb=Fig('mother',2.7,-1,'ride',-1); k=Fig('boyk',.85,1,'stride',3); kr=Fig('boyk',.85,-1,'run',3); kk=Fig('boyk',.95,1,'kneel',-1); j=Fig('boyj',.95,1,'stand',sleep=True); ar=arrowp(1.6,'#4a7a2a'); g=gerp(k=1.4); Jh=Fig('boyj',3.1,1,'ride',0); rg=mk('rug',620,120,310,60,lambda c:(c.fill(np.array([(-280,-22),(280,-22),(300,34),(-300,34)],float),RED,GOLD,6,h=6,r=12),meander(c,-270,270,-6,24,GOLD,4)),1.4); pil=mk('pillow',500,260,250,130,lambda c:(c.fill(cr([(-220,-60),(0,-84),(220,-60),(232,60),(0,90),(-232,60)]),TURQ,GOLD,7,h=24,r=60,tex='silk'),[c.cord(spiral(s*150,0,34,1.4,0,s),5,GOLD) for s in(-1,1)]),1.6)
    def pic(f,t):
        if t<6.02:
            f.b(B,0,0); f.b(sunp(ORNG,YEL,110),420,300,1.8,t*.05,d=.2); strip(f,mt,500,640,.4); strip(f,h,200,770); f.b(g,1580,780,1.55); x=lerp(180,860,t/6); f.b(Hw[int(t*24)],x,650,1.25); f.b(ar,x-88,430+4*sin(t*5),.62,.15); mo.at(f,lerp(1480,1370,ss(2,4,t)),800,.95,t if 2<t<4 else 0,'cheer' if t<3 else 'offer',mood=3); u=ss(2.4,4.6,t); (k if u>=1 else kr).at(f,lerp(1700,1130,u),815,.72,t*1.7 if u<1 else t,dict(F=(1.1,1.6),R=(1.3,1.9),bend=.15)) if t>2.3 else None
        elif t<9.35:
            f.b(B,0,0); strip(f,mt,500,600,.4); strip(f,h,200,740); f.b(g,1620,760,1.7); f.b(rg,960,800,1.5); j.draw(f,1110,772,1.05,t,dict(F=(.12,.2),R=(.1,.2)),lean=-pi/2,br=.4); f.b(ar,935,742,.62,pi/2+.1); kk.at(f,560,812,None,t,'pray')
            p=clamp((t-6.25)/1.0,0,3); i=int(min(p,2.999)); v=ss(0,1,p-i); d=-1 if i%2==0 else 1; x=lerp(1230,700,v) if d<0 else lerp(700,1230,v); (mo if d<0 else mo2).draw(f,x,500-70*sin(pi*v),None,t*1.0,'pray',u=(p-i)*.5+.10)
        else:
            f.b(B2,0,0); f.b(glow('#ffe0a0',800,560),900,300,1.2,a=.4); mb.draw(f,1390,820,None,t,dict(F=('at',60,-62),R=('at',44,-84),over=1,bend=.22,nod=.22),mood=4 if t>10.6 else -1); f.b(pil,620,770,1.6); w=t>10.2; Jh.draw(f,760,1080,None,t,dict(F=(.1,.2),R=(.1,.2)),lean=-.26,sleep=not w,mood=4 if w else None); u=clamp((t-9.4)/.8,0,1); f.b(ar,lerp(700,1000,u),lerp(840,120,u)+260*u*u,1.25,pi/2+.2+u*4,a=1-ss(.85,1,u)); burst(f,740,760,1.,(t-9.4)/.5,WHITE); tear(f,1240,470,t,9.9,150,1.1)
    return pic
@redo('a7',cam=[(0,960,425,1.02,960,400,1.12),(3.,960,425,1.,960,425,1.05),(6.02,960,425,1.18,960,425,1.)],light=[(-1,NIGHT),(3.,WARM),(6.02,WARM)])
def _():
    B0=bg('#1a2458','#5a3a7a',key='a7a'); B=bg('#1f6fa0','#f0c878'); s=rev(sunp(GOLD,RED,150),'r',1.); th=throne(1.5); T0=Fig('tseej',3.4,1,'ride'); T=Fig('tseej',1.3,1,'kneel'); j0=Fig('boyj',1.0,-1,'stand',0); j=Fig('boyj',1.15,1,'sit',4); T2=Fig('tseej',1.35,1,'stand',4); S2=Fig('shigshirge',1.45,-1,'stand',4); k=Fig('boyk',.9,-1,'stand',2); h=hills('#3f8f6a',GOLD,60,4); mt=mts('#4a7ab0',IV,260,3); cr_=mk('kh',200,220,100,190,lambda c:hat(c,'khan'),1.6); vis=mk('viso',760,760,380,380,lambda c:(c.fill(circ(0,0,330),'#f3d890',GOLD,12,h=10,r=60,tex='silk'),c.cord(circ(0,0,300),5,RED,True))); p=palace(.62); cw=[(Fig(n,.8,fl,'stand',2),x) for n,fl,x in(('folk',1,150),('folkw',1,300),('elder',-1,1640),('girl',-1,1790))]; tg=tug(); J1=ride('aranzal','jangar','high',1,.7,'flagj',cp=RED)
    def pic(f,t):
        if t<3.:
            f.b(B0,0,0); stars(f,t,5,60,800); u=back(.5,1.4,t); f.b(vis,1400,390,1.12*max(u,.01),.0); f.b(p,1400,650,.62*max(u,.01)); f.b(J1[int(t*30)],1390,560,.36*max(u,.01)); T0.draw(f,560,960,None,t,dict(F=(-.1,.1),R=('at',26,-128),over=1,nod=.0),sleep=t<.9)
        elif t<6.02:
            f.b(B,0,0); strip(f,mt,200,600,.4); strip(f,h,0,770); f.b(tg,1560,800,1.); b=ss(3.6,4.5,t); T.at(f,760,808,None,t,blend('clasp',dict(F=('at',40,-60),R=('at',44,-56),bend=.62,nod=.3),b)); j0.at(f,1220,808,None,t,'rest',nod=.05,mood=3 if t<4.8 else 4); meadow(f,0,16,t,lambda x:800)
        else:
            f.b(B,0,0); sew(f,s,960,330,t,6.1,k=1.7,d=.4) if t<7.4 else f.b(s.full,960,330,1.7,t*.05,d=.4); strip(f,mt,200,640,.4); strip(f,h,0,770); [f.b(tg,x,790,.95) for x in(420,1500)]; f.b(th,960,760,1.35); [q.at(f,x,815,None,t+i,'cheer' if t>8.9 else 'rest',mood=2 if t>8.9 else 4) for i,(q,x) in enumerate(cw)]; j.draw(f,960,700,None,t,'sitrest'); u=ss(7.4,9.,t); hy=lerp(170,546,u); hx=960
            T2.at(f,610,812,None,t,dict(F=(.1,.4),R=('w',hx-52,hy-20,1),bend=.10)) ; S2.at(f,1320,812,None,t,dict(F=('w',hx+52,hy-20,1),R=(.1,.4),bend=.08)); f.b(cr_,hx,hy,1.52); burst(f,960,420,1.9,(t-9.)/.7,YEL,14); k.at(f,1130,835,.72,t,'cheer' if t>9 else 'rest')
            if t>9: [f.b(flower((RED,YEL,PINK,IV)[i%4]),(i*151)%1960+40*sin(t+i),-60+((t-9)*.34+i*.137)%1*960,.9,t+i,sh=.2) for i in range(18)]
    return pic
