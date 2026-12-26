from figs import *
rn=np.random.default_rng
def mk(key,w,h,ox,oy,fn,k=1.,flip=1,R=None,seed=1):
    def go():
        c=Cv(w,h,ox,oy,k,flip,seed=seed); fn(c); return c.done()
    return cached(f'p7|{key}|{w}|{h}|{k}|{flip}',go)
def bg(c0,c1,fn=None,key='',y0=0,y1=850,seed=2):      # the ground cloth, a little larger than the picture
    def go():
        c=Cv(2240,1010,160,80,1,bg=c0,seed=seed); c.grad(c0,c1,y0,y1); fn and fn(c); s=c.done(shadow=False); return s
    return cached(f'b7|{c0}|{c1}|{key}|{y0}|{y1}|{seed}',go)
def rev(sp,mode='x',dur=1.,noise=.0,cx=None,cy=None):   # same piece, but it is laid down stitch by stitch
    h,w=sp.im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=xx/w if mode=='x' else 1-xx/w if mode=='-x' else yy/h if mode=='y' else 1-yy/h if mode=='up' else np.hypot(xx-(w/2 if cx is None else cx),yy-(h/2 if cy is None else cy))/np.hypot(w/2,h/2) if mode=='r' else (np.arctan2(yy-h/2,xx-w/2)+pi/2)%(2*pi)/(2*pi)
    q=Spr.__new__(Spr); q.im,q.ox,q.oy,q.k,q.half,q.sh=sp.im,sp.ox,sp.oy,sp.k,None,None; q.R=np.ascontiguousarray((u*dur).astype(np.float32)); q.full=sp; return q
def sew(f,r,x,y,t,t0,**k):
    u=t-t0
    if u<=0: return
    if u>float(r.R.max())+.3: f.b(r.full,x,y,**k)
    else: f.b(r,x,y,t=u,**k)
def pop(f,sp,x,y,t,t0,k=1.,du=.5,**kw):
    if t>t0: f.b(sp,x,y,max(k*back(t0,t0+du,t),.02),a=min(1,(t-t0)*6)*kw.pop('a',1.),**kw)
# ------------- land and sky
def hills(col,cd,h=120,seed=1,w=2400,n=3,orn=True,base=260):
    def fn(c):
        r=rn(seed); ph=r.uniform(0,6,6); x=np.arange(0,w+1,12.); y=-sum(h/(i+1.4)*(.5+.5*np.sin(x/w*2*pi*(i*2+n)+ph[i])) for i in range(3)); P=np.vstack([np.stack([x,y],1),[[w+30,base],[-30,base]]]); P[0,0]=-30; P[len(x)-1,0]=w+30; c.fill(P,col,cd,6,h=9,r=26)
        if orn:
            for i in range(int(w/150)):
                X=75+i*150+r.uniform(-30,30); Y=np.interp(X,x,y)+r.uniform(50,80); c.cord(spiral(X,Y,22,1.3,r.uniform(0,6),1 if i%2 else -1),4,cd)
    return mk(f'hills{col}{cd}{h}{seed}{n}{orn}{base}',w,h*2+base,0,h*2,fn)
_ST={}
def feather(sp):      # tiles overlap by a soft edge, so no seam shows
    if id(sp) not in _ST:
        n=48; im=np.hstack([sp.im[:,-n:],sp.im]).astype(np.float32); im[:,:n]*=np.linspace(0,1,n)[None,:,None]; _ST[id(sp)]=(Spr(np.ascontiguousarray(im.astype(np.uint8)),sp.ox+n,sp.oy,sp.k,None,False),sp)
    return _ST[id(sp)][0]
def strip(f,sp,off,y,d=1.,w=2400,**k):
    sp=feather(sp)
    x=-160-(off%w)
    while x<2100: f.b(sp,x,y,d=d,sh=0,**k); x+=w
def cloud(col=IV,cd=BLUE,k=1.):
    def fn(c):
        P=[circ(-70,0,34),circ(-28,-22,42),circ(30,-28,48),circ(82,-4,36),limb([(-150,24),(-60,22),(60,24),(170,14)],[4,18,20,3])]; c.fill(P,col,cd,5,h=11,r=22); [c.cord(spiral(*q),4,cd) for q in((-70,2,20,1.2,2,1),(-24,-20,25,1.3,.5,-1),(34,-26,29,1.4,2,1),(84,-2,19,1.2,.3,-1))]
    return mk(f'cloud{col}{cd}',380,160,190,95,fn,k)
def sunp(col=RED,ray=GOLD,r=80,k=1.):
    def fn(c):
        for i in range(16): c.push(0,0,i*pi/8); c.fill(cr([(-9,-r-12),(0,-r-48-(i%2)*18),(9,-r-12)]),ray,INK,2.6,h=5,r=7,tex='silk'); c.pop()
        c.fill(circ(0,0,r),col,ray,7,h=16,r=44,tex='silk',gloss=.5); c.cord(spiral(0,0,r*.62,1.7),6,ray)
    return mk(f'sun{col}{ray}{r}',r*2+170,r*2+170,r+85,r+85,fn,k)
def moonp(r=70): return mk(f'moon{r}',r*2+30,r*2+30,r+15,r+15,lambda c:(c.fill(circ(0,0,r),'#f3ecd2','#c7b98a',5,h=14,r=36,tex='silk'),c.cord(spiral(-10,-6,r*.4,1.3),3.5,'#c7b98a'),c.cord(spiral(26,24,r*.2,1.2),3,'#c7b98a')))
def star(r=9,col=IV):
    r=r*.42 if r>=60 else r
    return mk(f'star3{r}{col}',2*int(r)+22,2*int(r)+22,int(r)+11,int(r)+11,lambda c:c.fill(np.array([((r if i%2==0 else r*.38)*sin(i*pi/4),-(r if i%2==0 else r*.38)*cos(i*pi/4)) for i in range(8)]),col,h=3,r=3,tex='silk'))
def mountain(w,h,col,cd,snow=IV,k=1.,seed=1):
    def fn(c):
        r=rn(seed); P=cr([(-w/2,0),(-w*.36,-h*.30),(-w*.22,-h*.52),(-w*.10,-h*.86),(0,-h),(w*.12,-h*.80),(w*.24,-h*.55),(w*.37,-h*.28),(w/2,0),(0,20)],n=8); c.fill(P,col,cd,7,h=16,r=50)
        if snow: c.fill(cr([(-w*.13,-h*.76),(-w*.06,-h*.93),(0,-h),(w*.08,-h*.88),(w*.135,-h*.76),(w*.08,-h*.70),(w*.04,-h*.78),(0,-h*.66),(-w*.05,-h*.76),(-w*.09,-h*.68)]),snow,cd,4,h=8,r=12)
        for i,(x,y,q) in enumerate(((-.2,.32,.10),(.16,.36,.11),(0,.2,.09),(-.33,.14,.06),(.33,.13,.06))): c.cord(spiral(x*w,-y*h,q*w*.6,1.4,i*2,1 if i%2 else -1),5,cd)
    return mk(f'mt{w}{h}{col}{cd}{snow}{seed}',w+40,h+60,w/2+20,h+25,fn,k)
def waves(col,crest,cd,w=2400,rows=5,seed=1):
    def fn(c):
        c.fill(np.array([(-20,0),(w+20,0),(w+20,rows*58+60),(-20,rows*58+60)],float),col,h=2,r=8)
        for j in range(rows):
            for i in range(int(w/120)+1):
                x=i*120+(60 if j%2 else 0); y=j*58+44
                for q,cc in((58,cd),(42,crest),(26,crest),(11,crest)): c.cord(circ(x,y,q,q*.86,pi,2*pi,20),6 if q==58 else 4,cc)
    return mk(f'wave{col}{crest}{cd}{w}{rows}',w,rows*58+60,0,10,fn)
def gerp(col=IV,tr=RED,k=1.):
    def fn(c):
        c.fill(np.array([(-120,-70),(120,-70),(116,20),(-116,20)],float),col,tr,5,h=9,r=18); c.fill(cr([(-128,-68),(-70,-122),(-18,-140),(18,-140),(70,-122),(128,-68),(0,-62)]),col,tr,5,h=12,r=26); c.fill(limb([(-18,-140),(18,-140)],[8,8]),tr,GOLD,3,h=5,r=6); c.fill(np.array([(-27,-58),(27,-58),(27,20),(-27,20)],float),tr,GOLD,5,h=5,r=8); c.cord(spiral(0,-22,15,1.3),3.4,GOLD); c.cord([(-118,-40),(-32,-40)],4,tr); c.cord([(118,-40),(32,-40)],4,tr)
        for s in(-1,1): c.cord(spiral(s*72,-96,14,1.3,0,s),3.4,tr)
    return mk(f'ger{col}{tr}',290,190,145,155,fn,k)
def palace(k=1.,cols=(RED,GOLD,TURQ,IV),tag='',tiers=5,dark=False):
    def fn(c):
        a,b,d,e=cols; c.fill(np.array([(-330,-26),(330,-26),(360,20),(-360,20)],float),e,b,6,h=9,r=14); y=-26; w=270
        for i in range(tiers):
            hh=96-i*9; c.fill(np.array([(-w,y),(w,y),(w-6,y-hh),(-w+6,y-hh)],float),a if i%2==0 else d,b,5,h=8,r=16,tex='silk')
            n=max(1,int(w/62)); 
            for j in range(-n,n+1):
                X=j*w*.84/max(n,1); c.fill(np.array([(X-14,y-8),(X-14,y-hh*.55),(X,y-hh*.8),(X+14,y-hh*.55),(X+14,y-8)],float),YEL if not dark else ORNG,INK,3,h=4,r=6,tex='silk')
            y-=hh; q=w+58; c.fill(cr([(-q,y+4),(-q+22,y-6),(-w+20,y-30),(-w*.5,y-44),(0,y-48),(w*.5,y-44),(w-20,y-30),(q-22,y-6),(q,y+4),(q-26,y+13),(0,y+9),(-q+26,y+13)]),d if i%2==0 else a,b,5.5,h=11,r=18)
            for s in(-1,1): c.cord(spiral(s*(q+2),y-10,14,1.2,pi/2,-s),5,b); c.cord([(s*(q-12),y+8),(s*(q-12),y+30)],3,b); c.fill(circ(s*(q-12),y+34,6),RED if a!=RED else GOLD,h=4,r=5,tex='silk')
            for X in np.arange(-w*.7,w*.71,46): c.cord(spiral(X,y-17,9,1.2,0,1 if X>0 else -1),3,b)
            y-=44; w*=.74
        c.fill(cr([(-40,y+4),(-34,y-30),(0,y-86),(34,y-30),(40,y+4)]),b,INK,4,h=16,r=24,tex='silk',gloss=.9); c.fill(circ(0,y-96,13),RED,b,4,h=9,r=12,tex='silk',gloss=1.)
        c.fill(np.array([(-44,-26),(-44,-92),(0,-124),(44,-92),(44,-26)],float),DRED,b,6,h=6,r=10)
        for s in(-1,1): c.cord([(s*2,-26),(s*2,-112)],2.6,b); c.cord(spiral(s*22,-66,13,1.3,0,s),3.6,b)
    return mk(f'pal{cols}{tag}{tiers}{dark}',800,860,400,820,fn,k)
def tree(leaf=GREEN,cd=GOLD,trunk=BRWN,k=1.,seed=1,fruit=RED,bare=False):
    def fn(c):
        c.fill([limb([(0,0),(6,-90),(-4,-190),(0,-280)],[24,16,13,8]),limb([(0,-120),(-60,-190),(-110,-230)],[11,9,5]),limb([(0,-150),(60,-210),(112,-250)],[11,9,5]),limb([(-10,8),(-60,22)],[14,2]),limb([(10,8),(60,22)],[14,2])],trunk,cd,5,h=10,r=16); c.cord(spiral(2,-60,11,1.4),3,cd)
        if not bare:
            for i,(x,y,q) in enumerate(((-120,-250,58),(120,-268,60),(-60,-318,62),(66,-330,64),(0,-392,66),(0,-290,58))): c.fill([circ(x+q*.62*cos(a),y+q*.55*sin(a),q*.5) for a in np.arange(0,6.2,1.05)],leaf,cd,4.5,h=11,r=22); c.cord(spiral(x,y,q*.5,1.5,i),4.5,cd); 
            if fruit: [c.fill(circ(x,y,8),fruit,INK,2.4,h=7,r=8,tex='silk',gloss=.9) for x,y in((-150,-215),(-86,-272),(150,-232),(96,-300),(-30,-346),(34,-262),(30,-420),(-60,-370))]
    return mk(f'tree{leaf}{cd}{trunk}{fruit}{bare}',420,520,210,485,fn,k)
def flower(col=RED,k=1.):
    def fn(c):
        c.cord(cr([(0,0),(4,-22),(0,-44)],False),4,GREEN); c.fill([limb([(1,-14),(18,-26)],[5,1]),limb([(1,-10),(-16,-24)],[5,1])],GREEN,h=3,r=4)
        for a in np.arange(0,6.2,1.257): c.fill(circ(13*sin(a),-52-13*cos(a),9),col,IV,2,h=5,r=8,tex='silk')
        c.fill(circ(0,-52,7),YEL,h=5,r=6,tex='silk')
    return mk(f'fl{col}',70,90,35,82,fn,k)
def meadow(f,x0,n,t,y=lambda x:760,seed=3,k=1.,cols=(RED,YEL,PINK,IV),t0=-9,w=2000,d=1.):
    r=rn(seed)
    for i in range(n):
        x=x0+(i+.5)*w/n+r.uniform(-20,20); yy=y(x)+r.uniform(-12,46); q=k*r.uniform(.7,1.1); F_=flower(cols[i%len(cols)]); u=back(t0+i*.05,t0+i*.05+.5,t)
        if u>0: f.b(F_,x,yy,q*u,.10*sin(t*1.3+x*.01),sh=.25,d=d)
def flame(k=1.,cols=(ORNG,YEL,RED)):
    def fn(c):
        a,b,d=cols; c.fill(cr([(-46,0),(-64,-52),(-34,-92),(-40,-140),(-8,-112),(6,-186),(30,-120),(48,-140),(46,-88),(66,-50),(46,0),(0,12)]),d,GOLD,4.5,h=10,r=18,tex='silk'); c.fill(cr([(-32,0),(-42,-42),(-16,-74),(0,-120),(18,-76),(42,-42),(32,0),(0,8)]),a,h=8,r=14,tex='silk'); c.fill(cr([(-16,0),(-20,-26),(0,-66),(20,-26),(16,0),(0,5)]),b,h=6,r=10,tex='silk')
    return mk(f'flame{cols}',160,220,80,200,fn,k)
def fire(f,x,y,k,t,ph=0.,a=1.,**kw):
    F_=flame()
    for dx,q,p in((-34,.62,1.),(36,.7,2.1),(0,1.,0.)): f.b(F_,x+dx*k,y,k*q,0,a,sy=1+.10*sin(t*7+p+ph)+.05*sin(t*13+p),sx=1+.05*sin(t*9+p*2),skew=.10*sin(t*4.3+p+ph),sh=0,**kw)
def fort(col,cd,k=1.,broken=False,tag=''):
    def fn(c):
        for s in(-1,1): 
            c.fill(np.array([(s*150-54,0),(s*150-46,-250),(s*150+46,-250),(s*150+54,0)],float),col,cd,6,h=12,r=24)
            for x in(-34,0,34): c.fill(np.array([(s*150+x-11,-246),(s*150+x-11,-276),(s*150+x+11,-276),(s*150+x+11,-246)],float),col,cd,4,h=7,r=9)
            c.fill(np.array([(s*150-10,-150),(s*150-10,-180),(s*150,-194),(s*150+10,-180),(s*150+10,-150)],float),INK,cd,3,h=0,r=4); c.cord(spiral(s*150,-84,24,1.4,0,s),5,cd)
        c.fill(np.array([(-110,-232),(110,-232),(110,-176),(-110,-176)],float),col,cd,6,h=9,r=16); c.cord(cr([(-90,-204),(-45,-216),(0,-196),(45,-216),(90,-204)],False),4,cd)
        c.fill(np.array([(-104,-172),(104,-172),(104,0),(-104,0)],float),'#120d14',h=0,r=4)
    return mk(f'fort{col}{cd}{tag}',430,310,215,290,fn,k)
def door(s,k=1.): return mk(f'door{s}',130,200,65,190,lambda c:(c.fill(np.array([(-50,0),(-50,-170),(50,-170),(50,0)],float),DRED,GOLD,5,h=8,r=12),[c.fill(circ(x,y,5.5),GOLD,INK,2,h=5,r=6,tex='silk',gloss=1.) for x in(-34,0,34) for y in(-150,-112,-60,-22)],c.cord(spiral(0,-86,16,1.3),4,GOLD)),k)
# ------------- creatures
def swan(k=1.,flip=1):
    b=lambda c:(c.fill([cr([(-70,-4),(-30,-34),(30,-26),(58,-2),(30,26),(-30,22),(-92,-18)]),limb([(48,0),(76,-34),(70,-76),(96,-96)],[17,10,8,11])],WHITE,BLUE,4,h=12,r=22,tex='silk',gloss=.15),c.fill(cr([(102,-104),(130,-92),(103,-88)]),ORNG,INK,2.6,h=5,r=6),c.fill(circ(97,-99,3),INK,h=2,r=3))
    w=lambda c:(c.fill([limb([(10-i*8,0),(-10-i*16,-60+i*6),(-26-i*24,-124+i*14),(-44-i*34,-196+i*34)],[20,21,17,4]) for i in range(5)],WHITE,BLUE,4,h=9,r=14,tex='silk',gloss=.15),[c.cord(cr([(4-i*8,-14),(-14-i*18,-76+i*8),(-40-i*31,-176+i*30)],False),2.4,BLUE,tw=False) for i in range(5)])
    return mk('swb',260,190,120,130,b,k,flip),mk('sww2',300,260,220,230,w,k,flip)
def dswan(f,o,x,y,k,t,flip=1,rot=0.,a=1.,fl=1.,**kw):
    q=.65*sin(t*5)*fl-.15; f.b(o[1],x-4*k*flip,y-14*k,k*.92,(rot+q*.8-.2)*flip,a,mul='#c9d6e2',**kw); f.b(o[0],x,y,k,rot*flip,a,**kw); f.b(o[1],x-2*k*flip,y-10*k,k,(rot+q)*flip,a,**kw)
def eagle(k=1.,flip=1):
    b=lambda c:(c.fill([cr([(-90,14),(-40,-22),(30,-26),(62,-10),(40,20),(-30,26),(-112,34)])],BRWN,GOLD,4.5,h=12,r=20),c.fill(cr([(38,-28),(64,-44),(90,-32),(84,-8),(52,2)]),IV,GOLD,4,h=9,r=14),c.fill(cr([(86,-34),(112,-22),(108,-6),(98,-14),(84,-12)]),YEL,INK,3,h=6,r=7),c.fill(circ(74,-28,4),INK,h=2,r=3),c.cord([(64,-38),(82,-34)],3,INK,tw=False))
    w=lambda c:(c.fill([limb([(0,0),(-30,-70),(-70+i*26,-140),(-150+i*42,-206+i*10)],[24,22,15,4]) for i in range(5)],BRWN,GOLD,4.5,h=9,r=14),c.fill(limb([(0,0),(-26,-60),(-20,-110)],[20,18,6]),'#9a6236',GOLD,3,h=7,r=12))
    return mk('egb',270,130,130,70,b,k,flip),mk('egw',300,270,200,240,w,k,flip)
def whale(k=1.,flip=1): return mk('whale',820,420,430,210,lambda c:(c.fill([cr([(-330,-20),(-250,-70),(-60,-130),(150,-128),(300,-60),(330,10),(270,80),(80,120),(-140,90),(-270,30)]),cr([(-300,-14),(-380,-110),(-350,-20),(-400,70),(-290,18)])],'#2b5f8f',IV,6,h=20,r=60),c.fill(cr([(326,14),(270,82),(80,120),(-60,104),(90,78),(230,42)]),IV,BLUE,4,h=8,r=20),c.fill(cr([(60,70),(10,170),(-40,180),(-10,90)]),'#234f78',IV,5,h=9,r=18),c.fill(circ(238,-24,13,10),WHITE,INK,4,h=4,r=6,tex='silk'),c.fill(circ(241,-24,6),INK,h=2,r=4),[c.cord(cr([(110+i*40,102-i*12),(170+i*40,66-i*12)],False),3,BLUE) for i in range(4)],[c.cord(spiral(-160+i*120,-46,34,1.5,i,1),5,IV) for i in range(3)]),k,flip)
def pike(k=1.,flip=1,open_=0): return mk(f'pike{open_}',900,360,470,180,lambda c:(c.fill([cr([(-340,0),(-200,-66),(40,-86),(200,-60),(390,-22-open_*30),(395,-6-open_*22),(260,8),(395,16+open_*46),(300,58),(120,76),(-60,72),(-230,44)]),cr([(-320,0),(-410,-90),(-380,0),(-410,90)])],'#4f8a62',YEL,6,h=18,r=46),[c.fill(cr([(x,-74),(x+30,-128),(x+70,-76)]),'#3a6b4a',YEL,4,h=6,r=10) for x in(-120,-60)],c.fill(cr([(20,64),(-10,128),(60,74)]),'#3a6b4a',YEL,4,h=6,r=10),c.fill(circ(250,-28,14),YEL,INK,4,h=4,r=6,tex='silk'),c.fill(circ(253,-28,7),INK,h=2,r=4),[c.fill(np.array([(280+i*24,-2-i*2-open_*(6+i*4)),(288+i*24,14-i*2-open_*(6+i*4)),(296+i*24,-3-i*2-open_*(6+i*4))],float),WHITE,h=3,r=3) for i in range(4)],[c.fill(circ(-170+i*62,(-24 if i%2 else 18),12,9),'#cfe08a',h=4,r=6) for i in range(6)]),k,flip)
def lion(k=1.,flip=1): return mk('lion',520,380,250,230,lambda c:(c.fill(limb([(-130,-40),(-200,-60),(-190,-130),(-220,-160)],[9,8,8,14]),ORNG,INK,4,h=6,r=9),[c.fill(limb([(x,20),(x+4,70),(x+14,112)],[24,16,17]),'#d9912e',INK,4.5,h=8,r=14) for x in(-86,62)],c.fill([cr([(-150,-40),(-90,-74),(40,-70),(100,-50),(100,30),(0,44),(-110,40)]),limb([(-110,10),(-124,64),(-104,114)],[34,18,18]),limb([(86,10),(92,64),(106,114)],[32,18,18])],'#eaa73a',INK,5,h=14,r=30),c.fill([circ(110+62*cos(a),-74+62*sin(a),27) for a in np.arange(0,6.2,.62)],RED,GOLD,4.5,h=10,r=18),[c.cord(spiral(110+62*cos(a),-74+62*sin(a),14,1.2,a),3,GOLD) for a in np.arange(0,6.2,.62)],c.fill(circ(112,-74,50,46),'#eaa73a',INK,4,h=13,r=28),[c.fill(circ(112+s*20,-84,6),INK,h=3,r=4,gloss=1.) for s in(-1,1)],c.fill(cr([(100,-66),(126,-66),(113,-54)]),INK,h=4,r=5),c.cord(cr([(94,-46),(113,-54),(132,-46)],False),3.4,INK,tw=False)),k,flip)
def camel(k=1.,flip=1): return mk('camel',720,600,350,330,lambda c:([c.fill(limb([(x,60),(x+6,140),(x,220)],[26,14,16]),'#7a3b1c',GOLD,5,h=8,r=14) for x in(-130,110)],c.fill([cr([(-200,-10),(-160,-70),(-110,-150),(-60,-80),(0,-70),(50,-150),(100,-80),(170,-40),(180,30),(90,80),(-120,80),(-200,50)]),limb([(150,0),(230,30),(262,-60),(280,-130)],[44,34,26,24]),cr([(262,-150),(300,-168),(360,-132),(364,-112),(310,-104),(268,-112)]),limb([(-160,40),(-170,130),(-160,220)],[40,18,18]),limb([(130,50),(140,140),(136,220)],[36,17,18])],'#b5562a',GOLD,6,h=17,r=36),[c.cord(spiral(x,-84,22,1.4),4.5,GOLD) for x in(-110,50)],c.fill(circ(308,-140,7),YEL,INK,3,h=4,r=5,tex='silk'),c.cord(cr([(200,40),(214,84),(232,40)],False),5,INK)),k,flip)
def wasp(k=1.,flip=1):
    b=lambda c:(c.fill([circ(-60,6,58,34),circ(16,-4,32,28),circ(64,-8,24,22)],YEL,INK,5,h=14,r=24),[c.fill(limb([(x,-22+abs(x+60)*.2),(x-3,34-abs(x+60)*.2)],[7,7]),INK,h=4,r=6) for x in(-94,-66,-38)],c.fill(cr([(-116,2),(-150,10),(-114,14)]),INK,h=4,r=5),c.fill(circ(72,-12,8),RED,INK,3,h=5,r=6,gloss=1.),[c.cord(cr([(76,-26),(96,-50),(112+i*10,-52)],False),3,INK) for i in(0,1)],[c.cord(cr([(x,22),(x-8,50),(x+6,66)],False),3.6,INK) for x in(-10,14,34)])
    w=lambda c:(c.fill([limb([(0,0),(-30,-60),(-70,-130)],[8,28,18])],'#f6dd8a',ORNG,4,h=6,r=14,tex='silk',gloss=.7),c.cord(cr([(-4,-10),(-34,-70),(-66,-124)],False),2.6,ORNG))
    return mk('waspb',300,170,160,85,b,k,flip),mk('waspw',170,190,130,170,w,k,flip)
def spider(k=1.): return mk('spider',200,170,100,85,lambda c:([c.cord(cr([(s*16,-4+i*7),(s*(48+4*i),-34+i*17),(s*(70+(i%2)*8),4+i*18)],False),4.4,INK) for s in(-1,1) for i in range(4)],c.fill([circ(0,12,28,32),circ(0,-24,17,15)],'#3a2a55',GOLD,4,h=12,r=20),c.cord(spiral(0,14,14,1.4),3.4,GOLD),[c.fill(circ(s*6,-28,3.4),YEL,h=2,r=3,gloss=1.) for s in(-1,1)]),k)
def mouse(k=1.,flip=1): return mk('mouse',240,130,120,80,lambda c:(c.cord(cr([(-62,14),(-92,0),(-106,22)],False),5,PINK),c.fill([cr([(-66,20),(-50,-24),(0,-36),(40,-20),(86,14),(50,28),(-40,30)])],GREY,INK,4,h=12,r=22),c.fill(circ(30,-30,13),PINK,INK,3,h=5,r=9),c.fill(circ(56,-4,4.6),INK,h=3,r=4,gloss=1.),c.fill(circ(87,13,4.6),PINK,INK,2,h=3,r=4)),k,flip)
def mangas(k=1.,heads=5,col='#5d3a78',tag='',flip=1):
    def fn(c):
        c.fill([limb([(-46,120),(-62,180),(-56,240)],[42,30,34]),limb([(46,120),(62,180),(66,240)],[42,30,34]),cr([(-130,-60),(-60,-110),(60,-110),(130,-60),(120,60),(80,150),(-80,150),(-120,60)])],col,YEL,6.5,h=20,r=46)
        for y in(-30,10,50,90): c.cord(cr([(-60,y),(0,y+16),(60,y)],False),5,YEL)
        c.fill(cr([(-104,110),(104,110),(120,180),(60,160),(30,196),(0,162),(-34,196),(-60,160),(-120,180)]),DRED,GOLD,5,h=8,r=14)
        for s in(-1,1): c.fill([limb([(s*110,-60),(s*190,-20),(s*200,70)],[34,28,24])],col,YEL,6,h=14,r=26); [c.fill(cr([(s*200+x-7,84),(s*200+x+s*4,122),(s*200+x+7,84)]),IV,INK,3,h=5,r=5) for x in(-18,0,18)]
        L=[(0,-168,1.12)]+[(s*(96*j),-150+26*j*j-10,.84-.06*j) for j in(1,2) for s in(-1,1)]
        for x,y,q in L[:heads][::-1]:
            c.push(x,y,x*.0022,q); c.fill([circ(0,0,54,50)],col,YEL,5.5,h=16,r=32,tex='silk',gloss=.1); [c.fill(cr([(s*30,-38),(s*52,-88),(s*48,-32)]),IV,INK,3.4,h=7,r=9) for s in(-1,1)]; [c.fill(circ(s*20,-8,13,11),YEL,INK,4,h=5,r=8,tex='silk') for s in(-1,1)]; [c.fill(circ(s*18,-6,5.4),INK,h=3,r=4,gloss=1.) for s in(-1,1)]; [c.cord([(s*36,-30),(s*8,-19)],7,INK,tw=False) for s in(-1,1)]; c.fill(cr([(-32,16),(0,12),(32,16),(20,38),(0,43),(-20,38)]),DRED,INK,3.4,h=2,r=6); [c.fill(np.array([(X-6,15),(X,31),(X+6,15)],float),IV,h=4,r=3) for X in(-22,-8,8,22)]; c.fill(cr([(-8,2),(0,-4),(8,2),(0,9)]),'#432858',h=4,r=5); c.pop()
    return mk(f'mang{heads}{col}{tag}',680,640,340,350,fn,k,flip)
def beak(k=1.,flip=1): return mk('beak',560,560,260,300,lambda c:(c.fill([limb([(-20*s,-20),(-150,-120-s*50),(-230,-90-s*90)],[22,18,3]) for s in(0,1,2)],'#2c2838',RED,4.5,h=8,r=14),c.fill([cr([(-60,-70),(0,-96),(60,-70),(74,40),(40,190),(0,220),(-60,180),(-80,40)])],'#8a2a3a',GOLD,5.5,h=16,r=34),[c.fill([limb([(s*50,-50),(s*110+30,10),(s*70+90,60)],[17,13,8])],'#8a2a3a',GOLD,5,h=9,r=14) for s in(-1,1)],c.fill(cr([(-44,-100),(-48,-160),(0,-190),(46,-160),(44,-104),(0,-84)]),'#c9b36a',INK,4.5,h=13,r=26,tex='silk',gloss=.1),c.fill(cr([(8,-146),(80,-140),(196,-96),(90,-112),(20,-110)]),GREY,INK,4.5,h=10,r=14,tex='silk',gloss=1.),c.fill(cr([(14,-112),(86,-108),(140,-88),(70,-92)]),GREY,INK,4,h=6,r=9,tex='silk',gloss=1.),c.fill(circ(10,-152,9),RED,INK,3.4,h=5,r=7,gloss=1.),[c.fill(limb([(-30+i*16,-176),(-60+i*14,-230),(-110+i*20,-240+i*10)],[9,8,2]),INK,h=5,r=7) for i in range(4)]),k,flip)
def snake(col=GREEN,k=1.,N=24):     # crawling loop
    def one(i):
        c=Cv(620,170,310,85,k,seed=2); p=i/N*2*pi; u=np.linspace(0,1,40); x=-270+510*u; y=34*np.sin(u*9-p)*(.35+.65*(1-u)); q=np.stack([x,y],1); c.fill(limb(q[::4],[3,11,15,16,15,14,12],6),col,GOLD,4,h=10,r=14); c.fill(cr([q[-1]+d for d in((-10,-14),(24,-13),(44,0),(24,13),(-10,14))]),col,GOLD,4,h=11,r=14); [c.fill(q[-1]+circ(20,s*7,3.4),INK,h=2,r=3,gloss=1.) for s in(-1,1)]; c.cord([q[-1]+[44,0],q[-1]+[62,0]],2.6,RED,tw=False)
        for j in range(4,36,4): c.fill(q[j]+circ(0,0,6),YEL,h=3,r=5)
        return c.done()
    return cached(f'snk{col}{k}{N}',lambda:[one(i) for i in range(N)])
# ------------- things
def shagai(col=IV,k=1.): return mk(f'shag{col}',90,70,45,35,lambda c:(c.fill(cr([(-32,-14),(-10,-20),(6,-12),(26,-22),(34,-4),(26,18),(4,12),(-12,20),(-34,12),(-26,0)]),col,INK,3.4,h=10,r=14,tex='silk',gloss=.4),c.cord(cr([(-14,-8),(0,0),(14,-6)],False),2.6,BRWN)),k)
def arrowp(k=1.,fe=BLUE,col=BRWN,l=170,brand=False,flip=1): return mk(f'arw{fe}{col}{l}{brand}',l+60,60,10,30,lambda c:(arr(c,0,0,l,0,col,fe),brand and c.fill(circ(l*.55,0,11),GOLD,INK,2.6,h=5,r=7,tex='silk')),k,flip)
def spearp(k=1.,l=560,broken=0): 
    def fn(c):
        if broken!=2: c.cord([(0,0),(l if not broken else l*.5,0)],11,BRWN); [c.cord([(x,-6),(x,6)],7,GOLD,tw=False) for x in np.arange(40,l*(.5 if broken else 1),90)]
        if broken==1: c.fill(np.array([(l*.5-4,-6),(l*.5+26,-4),(l*.5+8,0),(l*.5+20,5),(l*.5-4,6)],float),'#d9a36a',h=3,r=3)
        if broken!=1:
            if broken==2: c.cord([(l*.5,0),(l,0)],11,BRWN); c.fill(np.array([(l*.5+4,-6),(l*.5-22,-3),(l*.5-6,1),(l*.5-24,5),(l*.5+4,6)],float),'#d9a36a',h=3,r=3)
            c.fill(cr([(l-4,-7),(l+30,-22),(l+110,0),(l+30,22),(l-4,7)]),'#d3dae2',INK,4,h=10,r=12,tex='silk',gloss=1.); c.fill(limb([(l-10,4),(l-26,34),(l-58,40)],[6,9,2]),RED,GOLD,2.6,h=5,r=7)
    return mk(f'spr{l}{broken}',l+140,120,10,60,fn,k)
def keyp(k=1.): return mk('key',220,90,40,45,lambda c:(c.cord(circ(0,0,24),11,'#5a6270',True,gloss=1.),c.cord([(24,0),(150,0)],11,'#5a6270',gloss=1.),[c.cord([(x,0),(x,26)],10,'#5a6270',gloss=1.) for x in(118,146)]),k)
def leaf(k=1.,col='#5fb35a'): return mk(f'leaf{col}',90,60,10,30,lambda c:(c.fill(cr([(0,0),(24,-20),(66,-3),(26,17)]),col,GOLD,3.4,h=8,r=11,tex='silk',gloss=.5),c.cord([(2,0),(56,-2)],2.4,GOLD,tw=False)),k)
def drop(col='#7cc6e8',k=1.): return mk(f'drop{col}',50,70,25,40,lambda c:c.fill(cr([(0,-32),(13,-6),(14,8),(0,20),(-14,8),(-13,-6)]),col,WHITE,3,h=10,r=13,tex='silk',gloss=1.),k)
def seal(k=1.,col=RED,cd=GOLD): 
    def fn(c):
        c.fill(circ(0,0,88),col,cd,8,h=12,r=26); c.cord(circ(0,0,70),4,cd,True)
        for a in range(4): c.push(0,0,a*pi/2); c.cord(np.array([(0,-52),(22,-30),(0,-8),(-22,-30),(0,-52)],float),8,cd); c.pop()
        c.fill(circ(0,0,13),cd,INK,3,h=8,r=12,tex='silk',gloss=1.)
    return mk(f'seal{col}{cd}',210,210,105,105,fn,k)
def knot(k=1.,cd=GOLD,w=13):      # endless knot
    def fn(c):
        p=[]; s=46
        P=[(-1,-3),(1,-3),(3,-1),(3,1),(1,3),(-1,3),(-3,1),(-3,-1)]
        for a in(-2,0,2):
            c.cord(np.array([((a-1.5)*s,(a*0-3.2)*s*.5+a*0),((a+1.5)*s*1.,3.2*s*.5)],float)*1.0,w,cd) if 0 else None
        for i in range(-1,2): c.cord(np.array([(i*s-1.5*s+0,i*s+1.5*s),(i*s+1.5*s,i*s-1.5*s)],float),w,cd)
        for i in range(-1,2):
            for u in range(3):       # over and under
                a=np.array([i*s-1.5*s+u*s,-i*s-1.5*s+u*s]); c.cord(np.array([a,a+s]),w,cd)
        for i in(-1,0): 
            for sx,sy in((1,1),(-1,-1),(1,-1),(-1,1)): pass
        E=lambda x,y,r,a0,a1:c.cord(circ(x*s,y*s,r*s,None,a0,a1,20),w,cd)
        for q in range(4):
            c.push(0,0,q*pi/2); E(1,-2,.707,-pi*.75-pi/2+pi*.0,pi*.25); c.pop()
    return mk('knot',420,420,210,210,fn,k)
def meander(c,x0,x1,y,s=22,cd=GOLD,w=5):
    x=x0; P=[]
    while x<x1: P+=[(x,y+s),(x,y),(x+s*2.2,y),(x+s*2.2,y+s*.72),(x+s*1.0,y+s*.72),(x+s*1.0,y+s*.36),(x+s*1.6,y+s*.36)]; c.cord(np.array(P[-7:],float),w,cd); c.cord(np.array([(x+s*2.2,y+s*1.0),(x+s*3.,y+s)],float),w,cd) if 0 else None; x+=s*3.1; 
def bandp(col,cd):
    def go():
        c=Cv(W,H-PH+14,0,14,1,bg=col,seed=9); c.fill(np.array([(-20,-30),(W+20,-30),(W+20,4),(-20,4)],float),mixc(col,'#000000',.35),h=0,r=3); c.cord([(-20,6),(W+20,6)],9,cd); meander(c,6,W,17,20,cd,4); c.cord([(-20,46),(W+20,46)],5,cd); return c.flat()[14:]
    return cached(f'band4{col}{cd}',go)
def capt(s,size=74):
    L=s.split('\n'); o=[]
    for i,l in enumerate(L):
        z=size
        while font(z*2).getlength(l)/2>1700: z-=2
        def go(l=l,z=z): c=Cv(1900,120,950,60,1,seed=4); c.text(l,z,0,0,(1.2,1.15,1.04),track=1.6,h=2.8,r=2.8,rim=('#130d10',2.6),bold=.75); return c.done()
        sp=cached(f'cap8|{l}|{z}',go); o.append((rev(sp,'x',.55+len(l)*.012),982 if len(L)==1 else 947+i*77,i*.45,len(l)))
    return o
