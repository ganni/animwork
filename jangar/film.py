from props import *
import cine,figs
FILM=[]; T0=5.95; CH=dict(col='#5a1820',cd=GOLD)
def shot(n,a,b,dur=12):
    def deco(fn):
        ch=dict(CH)
        class S:
            pass
        S.name,S.dur,S.cap,S.kind=n,dur,(a,b),'shot'; S.ch=ch
        def init(s): figs.RES[0]=cine.res(n); s.pic=cine.OVER.get(n,fn)(); figs.RES[0]=1.; s.c1=capt(a); s.c2=capt(b); s.band=bandp(ch['col'],ch['cd'])
        def frame(s,t,cap=True):
            f=Fr(PH); f.cam=cine.cam(n,t); C0=f.cam; s.pic(f,t); f.cam=C0; (None if n in cine.OVER else cine.front(f,n,t)); cine.light(f.im,n,t); f.h=H; f.cam=(960,425,1.); f.im[PH:]=s.band
            if cap:
                for C,t0,t1 in((s.c1,.55,T0),(s.c2,T0+.35,dur+9)):
                    al=float(1-ss(t1-.3,t1,t))
                    if al>0 and t>t0:
                        for r,y,dl,_ in C:
                            u=t-t0-dl
                            if u>0: (f.b(r,960,y,t=u,a=al,soft=.3) if u<float(r.R.max())+.4 else f.b(r.full,960,y,a=al,sh=0))
            return f.im
        S.__init__=init; S.frame=frame; FILM.append((n,S)); return fn
    return deco
def card(n,num,title,col,cd=GOLD,ico=None):
    CH.update(col=col,cd=cd)
    class S: pass
    S.name,S.dur,S.kind,S.title,S.num=n,6,'card',title,num
    def init(s):
        def mkb():
            c=Cv(W,H,0,0,1,bg=col,seed=11); 
            for y,sg in((40,1),(H-62,1)): meander(c,30,W-30,y,26,cd,5); c.cord([(-10,y-16),(W+10,y-16)],6,cd); c.cord([(-10,y+44),(W+10,y+44)],6,cd)
            return c.done(shadow=False)
        s.bg=cached(f'card3{col}{cd}',mkb); s.k=rev(knot(1.,cd,11),'r',1.2)
        def orn():
            c=Cv(1500,300,750,150,1,seed=3)
            for sg in(-1,1):
                c.cord(cr([(sg*150,0),(sg*260,-46),(sg*360,20),(sg*470,-20),(sg*560,0)],False),8,cd)
                for i,(x,y,r) in enumerate(((250,30,30),(350,-42,30),(462,34,26),(590,0,30))): c.cord(spiral(sg*x,y,r,1.5,i*1.4,sg),7,cd)
            return c.done()
        s.o=rev(cached(f'orn{cd}',orn),'r',1.4)
        def tx(): c=Cv(1900,300,950,150,1,seed=5); z=150; z=min(z,150*1640/max(font(300).getlength(title)/2,1)); c.text(title,z,0,0,(1.2,1.12,.98),track=2,h=5,r=5,rim=('#1a0e10',4)); return c.done()
        s.t=rev(cached(f'ct4{title}{col}',tx),'x',1.3); s.n=rev(cached(f'cn4{num}{col}',lambda:(lambda c:(c.text(num,92,0,0,YEL,track=4,h=4,r=4,rim=('#1a0e10',3)),c.done())[1])(Cv(500,180,250,90,1))),'r',.6); s.ico=ico() if ico else None
    def frame(s,t,cap=True):
        f=Fr(H); f.cam=(960,425,1.); f.b(s.bg,0,0); f.cam=(960,425,1.01+.03*ss(0,6,t))
        sew(f,s.o,960,470,t,.35); 
        if s.ico: s.ico(f,t)
        else: sew(f,s.k,960,250,t,.1,k=.55)
        sew(f,s.n,960,470,t,.5); sew(f,s.t,960,680,t,.9); return f.im
    S.__init__=init; S.frame=frame; FILM.append((n,S))
run=lambda f,G,x,y,t,k=1.,ph=0,**kw:f.b(G[int(t*60+ph)%len(G)],x,y,k,**kw)
def dust(f,x,y,t,k=1.,col='#e9d2a4',dirn=-1,seed=0,a=.9):
    P=puff(col)
    for i in range(7):
        u=(t*1.25+i/7+seed*.37)%1; f.b(P,x+dirn*u*230*k-i%3*14,y-u*(30+26*(i%3))*k,k*(.25+.75*u),u*2+i,a*(1-u)**1.2,sh=.12)
def puff(col): return mk(f'puff{col}',150,130,75,65,lambda c:(c.fill([circ(-26,8,26),circ(8,-16,32),circ(34,12,24)],col,h=9,r=22),c.cord(spiral(6,-8,19,1.3),3.4,mixc(col,'#8a6a40',.5))))
def drift(f,sp,L,t,d=.4,**kw):       # clouds
    for x,y,k,v in L: X=(x+t*v+300)%2500-300; f.b(sp,X,y,k,d=d,**kw)
def shake(t,t0,a=14,du=.6): u=(t-t0)/du; return a*(1-u)**2*sin(t*55) if 0<u<1 else 0.
def stars(f,t,seed=2,n=26,y1=430,a=1.):
    r=rn(seed); S_=star()
    for i in range(n): x,y,k,p=r.uniform(20,1900),r.uniform(20,y1),r.uniform(.5,1.25),r.uniform(0,6); f.b(S_,x,y,k*(1+.16*sin(t*2+p)),d=.25,a=a,sh=.2)
def rider(coat,n,flip=1,hold=None,tag='',aim=None,**k): return gallop(coat,n,hold,k=.9,flip=flip,tag=tag,aim=aim,**k)
UP=(3.75,3.30,1.2,1.75)
KH=lambda flip=1:rider('grey','khongor',flip,spear(300,110,.25),'sp',UP); JA=lambda flip=1:rider('aranzal','jangar',flip); JS=lambda flip=1:rider('aranzal','jangar',flip,spear(300,110,.25),'sp',UP); SA=lambda flip=1:rider('bay','savar',flip,axe(190,.35),'ax',UP,sadc=DRED); SN=lambda flip=1:rider('roan','sanal',flip,spear(300,110,.25,('#2a2f4a','sun')),'fl',UP,sadc=NAVY); MI=lambda flip=1:rider('gold','mingyan',flip,sadc=PURP); GU=lambda flip=1:rider('black','gumbe',flip,sword(150,.4),'sw',UP,sadc=GREEN); FO=lambda flip=1:rider('black','foe',flip,spear(300,110,.25),'sp',UP,sadc=DRED); TS=lambda flip=1:rider('white','tseej',flip,sadc=BLUE)
def seat(col=RED,k=1.): return mk(f'seat{col}',420,130,210,30,lambda c:(c.fill(limb([(-160,20),(160,20)],[26,26]),col,GOLD,5,h=11,r=22,tex='silk'),c.fill(limb([(-176,62),(176,62)],[26,26]),TURQ if col!=TURQ else RED,GOLD,5,h=11,r=22,tex='silk'),[c.cord(spiral(x,20,13,1.3),3.4,GOLD) for x in range(-120,121,60)]),k)
def throne(k=1.,foe=False):        # no spirals at the height of a head: they looked like big ears. foe: the foreign khan's, of dark wood, with horns
    def fn(c):
        if foe:
            for q in(-1,1): c.fill(limb([(q*96,-296),(q*150,-352),(q*176,-420),(q*150,-478)],[22,17,11,2]),'#cbb692',INK,4,h=10,r=12,tex='silk',gloss=.5); [c.cord([(q*x-9,y),(q*x+9,y+7*q)],3,'#7a6240',tw=False) for x,y in((128,-322),(150,-350),(164,-380))]
            c.fill(np.array([(-150,60),(-172,-290),(-120,-318),(0,-300),(120,-318),(172,-290),(150,60)],float),'#4a2f2c',INK,5,h=14,r=24); c.fill(np.array([(-116,40),(-134,-262),(0,-252),(134,-262),(116,40)],float),'#5a1620',INK,3,h=6,r=14,tex='silk'); [c.fill(circ(q*x,y,8),GREY,INK,2,h=5,r=6,gloss=.8) for q in(-1,1) for x,y in((135,20),(139,-60),(144,-140),(149,-220))]
        else:
            c.fill(cr([(-150,60),(-160,-200),(-110,-300),(0,-370),(110,-300),(160,-200),(150,60)]),GOLD,INK,5,h=14,r=26,tex='silk',gloss=.7); c.fill(cr([(-122,40),(-130,-190),(-86,-270),(0,-326),(86,-270),(130,-190),(122,40)]),DRED,INK,3,h=6,r=14,tex='silk')
            c.cord(cr([(-104,30),(-111,-186),(-74,-254),(0,-304),(74,-254),(111,-186),(104,30)],False),4,GOLD); c.fill(circ(0,-346,18),TURQ,INK,3,h=9,r=14,tex='silk',gloss=1.)
        c.fill(np.array([(-190,30),(190,30),(206,92),(-206,92)],float),'#7a1a20' if foe else RED,GREY if foe else GOLD,6,h=10,r=18)
    return mk('throneF' if foe else 'throne2',460,600,230,500,fn,k)
def hall(key,wall='#8a2430',fl='#d9a44c'):
    def fn(c):
        for x in(60,420,1500,1860): c.fill(np.array([(x-34,-80),(x+34,-80),(x+34,640),(x-34,640)],float),'#b8322a',GOLD,6,h=14,r=30,tex='silk'); [c.cord(spiral(x,y,20,1.4,0,1),5,GOLD) for y in range(60,600,90)]; c.fill(np.array([(x-54,610),(x+54,610),(x+60,652),(x-60,652)],float),GOLD,INK,4,h=8,r=12)
        c.fill(np.array([(-170,650),(2090,650),(2090,940),(-170,940)],float),fl,GOLD,7,h=4,r=12); meander(c,-140,2080,672,26,DRED,5)
        P=[(-170,-90)]+[(x,(66 if i%2 else 18)) for i,x in enumerate(np.linspace(-170,2090,17))]+[(2090,-90)]; c.fill(cr(P,n=6),TURQ,GOLD,7,h=9,r=18,tex='silk')
    return bg(wall,mixc(wall,'#000000',.25) if 0 else wall,fn,key='hall3'+fl)
# ======================================================================== opening
CH.update(col='#1b2348',cd=GOLD)
@shot('o1','Хээр тал. Шөнө. Ганц гал.','Жангарч товшуураа хөглөж,\nтуулиа хайлж эхэллээ.')
def _():
    B=bg('#131a3a','#2f2a55'); h1=hills('#24264f','#5b62a8',110,4); h2=hills('#1a1c3a','#7a5a3a',70,7,orn=False); m=Man('singer','sit',1.5,front=None,rear=(.9,2.2),hold=None,rhold=None); g=gerp('#cfc2a4',DRED,1.); ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),1.5); ls=[Man(n,'sit',.95,flip=fl) for n,fl in(('folk',-1),('folkw',-1),('boy',1),('elder',1))]; N=[rev(mk(f'son{i}',1300,220,20,110,lambda c,i=i:c.cord(cr([(j*92,(26+j*2.2)*sin(j*1.25+i)) for j in range(14)],False),6-i,[GOLD,TURQ,PINK][i])),'x',3.2) for i in range(3)]; glow=mk('glow',900,700,450,350,lambda c:c.fill(circ(0,0,300,240),'#c8703a',h=0,r=2)); 
    glow=Spr(np.ascontiguousarray(cv2.GaussianBlur(cv2.copyMakeBorder(glow.im,230,230,230,230,cv2.BORDER_CONSTANT),(0,0),70)),glow.ox+230,glow.oy+230,glow.k,None,False)
    def pic(f,t):
        f.b(B,0,0); stars(f,t); f.b(moonp(),1560,150,d=.2); strip(f,h1,300,640,.5); strip(f,h2,0,770,.9); f.b(g,300,690,1.15); f.b(glow,820,690,1.1,a=.34+.05*sin(t*6)+.03*sin(t*13))
        for i,r in enumerate(N): sew(f,r,740,300-i*56+8*sin(t+i),t,6.4+i*.5,a=.95)
        m.draw(f,600,640,1.5,t); f.b(ts,628,648,1.5,.62+.03*sin(t*5),sh=.4); m2.draw(f,600,640,1.5,t,a=.10*sin(t*9))
        fire(f,960,790,.95,t); [q.draw(f,x,y,.95*k,t+i) for i,(q,x,y,k) in enumerate(zip(ls,(1290,1450,1180,1610),(740,770,790,735),(1,1,.75,1)))]
    m2=Man('singer','sit',1.5,front=(-.14,.66),rear=None,tag='only'); m2.o={'arm':m2.o['arm'],'body':None,'head':None}; return pic
class Title:
    name,dur,kind,title='o2',12,'title','Оршил'
    def __init__(s):
        s.B=bg('#1d5f93','#2f8f9e',key='t',y1=1000); s.J=JA(); s.h=hills('#c8402a',GOLD,90,3); s.h2=hills('#7a2f6a',GOLD,140,9); s.c=cloud(IV,BLUE); s.sun=rev(sunp(GOLD,RED,150),'r',1.0)
        def tx(): c=Cv(1700,420,850,210,1,seed=5); c.text('ЖАНГАР',285,0,0,(1.22,1.10,.86),track=16,h=9,r=9,rim=('#5a1014',9)); return c.done()
        def tx2(): c=Cv(1700,140,850,70,1,seed=5); c.text('Ойрад Монголын баатарлаг тууль',72,0,0,(1.25,1.2,1.1),track=2.4,h=3,r=3,rim=('#3a1014',4),bold=.9); return c.done()
        s.t=rev(cached('title5',tx),'x',2.2); s.t2=rev(cached('title6b2',tx2),'x',1.4)
    def frame(s,t,cap=True):
        f=Fr(H); f.cam=(960,425,1.03-.02*ss(0,12,t)); f.im[:]=cv2.resize(s.B.im[80:930,160:2080,:3],(W,H)); sew(f,s.sun,960,300,t,.3,k=1.25,d=.3); drift(f,s.c,((100,140,1.,-16),(1500,220,1.2,-20),(900,90,.7,-10),(2100,330,.9,-24)),t)
        strip(f,s.h2,t*120,920,.6); strip(f,s.h,t*430,1000); x=lerp(-420,2500,ss(4.6,12.6,t)*1.) if t>4.6 else -500; dust(f,x-130,920,t,1.1); run(f,s.J,x,800,t,.86); 
        sew(f,s.t,960,300,t,1.2); sew(f,s.t2,960,500,t,3.4); return f.im
FILM.append(('o2',Title))
# ======================================================================== I
card('x1','I','Өнчин хүү','#6e1a22')
@shot('a1','Жангарыг хоёр настай байхад\nдогшин мангас нутгийг нь дайлав.','Эцэг эхээ алдаж,\nтэр өнчин үлджээ.')
def _():
    B=bg('#4a1d3a','#c8562f'); h=hills('#3a2030','#c8562f',90,5); h2=hills('#5a2a35','#e2782a',130,2); mg=mangas(1.5); g=gerp(k=1.); kid=Man('boyj','stand',.8,front=(.9,2.0),rear=(.7,1.9),mood=3); S=steed('aranzal',1.,1,False); sm=cloud('#5b4a58','#2a1c2c')
    def pic(f,t):
        f.b(B,0,0); drift(f,sm,((200,110,1.4,20),(1100,70,1.7,26),(1800,190,1.2,18)),t); strip(f,h2,500,600,.5); u=out(.3,2.6,t); x=1330+shake(t,2.4,16); f.b(mg,x,lerp(1150,520,u),1.5,.03*sin(t*2.4)*1,sy=1+.012*sin(t*3)); strip(f,h,100,770)
        for i,(x,k) in enumerate(((330,1.),(620,.85),(900,.9))): f.b(g,x,740+i%2*18,k,.0 if t<2.5 else .05*(i-1)*ss(2.5,3.2,t)); a=ss(2.6+i*.4,3.4+i*.4,t); fire(f,x,720+i%2*18,1.25*k*a,t,i,a) if a>.02 else None
        q=ss(5.9,7.4,t)
        if q>0: dsteed(f,S,lerp(-330,215,q),668,1.,t); kid.draw(f,lerp(-160,430,q),735,.72,t,nod=-.12)
    return pic
@shot('a2','Гурван настайдаа\nАранзал зээрдээ унаж,','гурван их цайзын\nхаалгыг эвдэн оров.')
def _():
    B=bg('#e7b863','#f3dca0'); h=hills('#b5562a',GOLD,60,8); h2=hills('#d98a3a','#b5562a',150,3); G=rider('aranzal','boyj',child=True); fo=fort('#8c5a40',GOLD); D=[door(1),door(-1)]; c=cloud(IV,RED)
    def pic(f,t):
        off=t*560; f.b(B,0,0); drift(f,c,((300,120,1.,-40),(1300,190,.8,-30),(2000,90,1.1,-46)),t); strip(f,h2,off*.4,640,.5); strip(f,h,off,770)
        for i in range(3):
            x=2300+i*1750-off
            if -500<x<2600: hit=(x-820)/560; 
            else: continue
            f.b(fo,x,780,1.9); v=max(0,-hit)
            for s in(-1,1): X=x+s*95; f.b(D[0],X+s*0+v*900+ (0 if v==0 else 60),772-v*760+v*v*1200,1.55*(1 if 1 else 1),v*7*s+0,a=1 if v<1.2 else 0)
        dust(f,560,770,t); run(f,G,700,590,t,1.05)
    return pic
@shot('a3','Дөрөв, таван настайдаа\nмангас, шулмасын хаадыг дарав.','Гэвч Бөх Мөнгөн Шигшрэг\nтүүнийг олзолжээ.')
def _():
    B=bg('#28586e','#8fb0a0'); h=hills('#2f4a3f',GOLD,70,6); mg=[mangas(.8,3,c,str(i)) for i,c in enumerate(('#5d3a78','#7a3030','#2f5a50','#8a6a1a','#3a3f7a'))]; kid=Man('boyj','stand',1.1,front=(1.5,1.7),rear=(-1.3,-1.5),hold=sword(120,1.2),mood=1); si=Man('shigshirge','stand',1.75,flip=-1,front=(.6,1.5),rear=(.7,1.6)); rp=mk('rope',300,120,150,60,lambda c:[c.cord(circ(0,y,66,17),9,IV,True) for y in(-24,0,24)])
    def pic(f,t):
        f.b(B,0,0); strip(f,h,0,760)
        for i,m in enumerate(mg):
            u=ss(1.1+i*.75,1.7+i*.75,t); x=560+i*285; f.b(m,x+u*40,lerp(610,770,u),.8,1.45*u*(1 if i%2 else -1),sy=1+.02*sin(t*4+i),a=1-ss(5.6,6.2,t))
        j=max(0,sin(min(t,5.)*4.2))*46*(1-ss(5,5.4,t)); q=ss(6.1,7.2,t); X=lerp(lerp(240,360,ss(0,5,t)),760,ss(5.4,6.6,t)); kid.draw(f,X,690-j,1.1,t,a=-.4*sin(t*8.4)*(t<5.2)); si.draw(f,lerp(2200,1130,out(5.9,7.4,t)),560,1.75,t,lean=.04)
        if t>7.3: pop(f,rp,X,660,t,7.4,1.)
    return pic
@shot('a4','Дэлхийг эзлэх заяатай хүүг\nШигшрэг алахаар шийдэв.','Гэтэл таван настай хүү Хонгор нь\nтүүнийг биеэрээ халхлав.')
def _():
    B=hall('a4','#4a3550','#a8703a'); si=Man('shigshirge','stand',1.7,front=(3.7,3.35),rear=(.6,1.3),hold=sword(170,-.9),mood=1); j=Man('boyj','stand',1.05,flip=-1,front=(.3,.8),rear=(.3,.8),mood=3); k=Man('boyk','stand',1.15,flip=-1,front=(1.75,1.7),rear=(-1.5,-1.5),mood=1); gl=star(120,YEL)
    def pic(f,t):
        f.b(B,0,0); f.cam=(f.cam[0]+30*ss(6,8,t),f.cam[1],f.cam[2]); si.draw(f,560,540,1.7,t,lean=.05*ss(0,3,t),a=-.25*ss(5,6.2,t)+.2*ss(6.8,7.2,t)); j.draw(f,1330,670,1.05,t,lean=.05,nod=.1); u=back(6.1,6.8,t)
        if t>6.1: f.b(gl,1010,560,2.6*u,t*.15,a=.55,sh=0); k.draw(f,lerp(1750,1020,u),660,1.15,t)
    return pic
@shot('a5','Зургаан настайд нь Шигшрэг түүнийг\nАлтан Цээжийн адууг хөөж ирэхээр явуулав.','Мэргэн Алтан Цээжийн хортой сум\nдалыг нь онов.')
def _():
    B=bg('#3f7f9a','#e8cf90'); h=hills('#6f8f3f',GOLD,50,8); h2=hills('#4f7a6a',IV,150,3); G=rider('aranzal','boyj',child=True,tag='6'); H1=[gallop(c,None,k=.62) for c in('grey','white')]; T=Man('tseej','stand',1.15,flip=1,front=(1.55,1.55),rear=(1.5,1.5),hold=bow(110,26)); T0_=Man('tseej','stand',1.15,flip=1,front=(1.5,1.5),rear=(1.2,1.4),hold=bow(110,0,arrow=False)); ar=arrowp(1.,'#4a7a2a'); r=rn(4); L=sorted([(r.uniform(150,1500),r.uniform(560,700),r.integers(0,30),r.integers(0,2)) for _ in range(13)],key=lambda q:q[1])
    def pic(f,t):
        off=t*520; f.b(B,0,0); strip(f,h2,off*.35,600,.5); strip(f,h,off,760)
        for x,y,p,c in L: run(f,H1[c],x+500+40*sin(t+p),y+20,t,.62,p*2)
        dust(f,420,770,t,1.2); hx_=600+0*t; tw=8.1; run(f,G,hx_,600,t,.98)
        if t>5.8: u=out(5.8,6.6,t)-ss(9.3,10.2,t); (T if t<7.5 else T0_).draw(f,lerp(-260,150,u),610,1.15,t)
        if 7.5<t<tw: v=(t-7.5)/(tw-7.5); f.b(ar,lerp(230,440,v),lerp(495,505,v),1.,.03)
        if t>=tw: f.b(ar,470,512+9*sin(t*12.5+2),.8,.12)
    return pic
@shot('a6','Аранзал шархадсан эзнээ авчирлаа.','Хонгорын ээж дээгүүр нь гурав алхаж,\nзалбирахад сумны зэв унав.')
def _():
    B=bg('#7a3f5a','#e8a878'); h=hills('#a85a4a',GOLD,60,5); S=steed('aranzal',1.05,1); mo=Man('mother','stand',1.35,mood=-1,flip=-1,front=(.9,1.5),rear=(.7,1.3)); k=Man('boyk','stand',.95,front=(.7,1.4),rear=(.7,1.3),mood=-1); j=Man('boyj','stand',.95,front=(.15,.2),rear=(.1,.2),sleep=True); ar=arrowp(1.,'#4a7a2a'); g=gerp(k=1.); rg=mk('rug',620,120,310,60,lambda c:(c.fill(np.array([(-280,-22),(280,-22),(300,34),(-300,34)],float),RED,GOLD,6,h=6,r=12),meander(c,-270,270,-6,24,GOLD,4)))
    def pic(f,t):
        f.b(B,0,0); f.b(sunp(ORNG,YEL,70),1550,170,d=.2); strip(f,h,200,760); f.b(g,1560,720,1.5); dsteed(f,S,lerp(-250,300,out(0,2.2,t)),600,1.05,t,nod=.35*ss(2,3,t)); f.b(rg,860,765); X=860; j.draw(f,X+110,742,.95,t,lean=-pi/2+.0,br=.4); 
        k.draw(f,560,690,.95,t,nod=.15); p=clamp((t-6.2)/1.0,0,3.); i=int(min(p,2.999)); v=p-i; v=ss(0,1,v); a,b=((1130,640),(640,1130))[i%2] if p<3 else (640,640); x=lerp(1130,640,v) if i%2==0 else lerp(640,1130,v); y=520-90*sin(pi*v)*(p<3); mo.draw(f,x if p>0 else 1130,y,1.35,t)
        if t<9.4: f.b(ar,X-18,700,.75,pi*.5+.12,d=1)
        else: u=min((t-9.4)/.6,1); f.b(ar,X-18+u*120,700-60*sin(u*pi)+u*70,.75,pi*.5+.12+u*3.); 
    return pic
clamp=lambda x,a,b:min(max(x,a),b)
@shot('a7','Алтан Цээж хүүгийн ирээдүйг харж,\nсайн дураараа дагаар оров.','Долоон настайдаа\nЖангар хаан болов.')
def _():
    B=bg('#1f6fa0','#f0c878'); s=rev(sunp(GOLD,RED,150),'r',1.); th=throne(1.15); j=Man('boyj','sit',1.0,mood=4,front=(.4,1.2),rear=(.4,1.2)); T=Man('tseej','sit',1.2,front=(.9,2.),rear=(.9,2.)); k=Man('boyk','stand',1.05,mood=4,flip=-1,front=(.4,1.2),rear=(.4,1.2)); si=Man('shigshirge','sit',1.2,flip=-1,front=(.9,2.),rear=(.9,2.)); h=hills('#3f8f6a',GOLD,60,4); cr_=mk('kh',200,220,100,190,lambda c:hat(c,'khan')); st=seal(1.)
    def pic(f,t):
        f.b(B,0,0); sew(f,s,960,290,t,.2,k=1.5,d=.4); f.b(s.full,960,290,1.5,t*.05,d=.4) if t>1.6 else None; strip(f,h,0,780); f.b(th,960,700,1.15); j.draw(f,960,650,1.,t); b=.32*(.5-.5*cos(min(max(t-1.2,0),3)*2*pi/3)); T.draw(f,480,690,1.2,t,lean=.10+b,nod=b*.5); si.draw(f,1450,690,1.2,t,lean=.08+b*.8); k.draw(f,1210,640,1.05,t)
        if t>6.3: u=out(6.3,7.3,t); f.b(cr_,960,lerp(120,524,u),1.32)
        for i in range(12):
            a=i*pi/6+t*.1; pop(f,flower((RED,YEL,PINK,IV)[i%4]),960+470*cos(a),330+300*sin(a),t,7.4+i*.07,1.1) if sin(a)<.55 else None
    return pic
# ======================================================================== II
card('x2','II','Бумбын орон','#155a6e')
@shot('b1','Бумбын орон өвөлгүй,\nүргэлж хаврын хэвээр.','Тэнд үхэл үгүй.\nХүн бүр мөнхөд хорин таван настай.')
def _():
    B=bg('#3aa5c4','#d9f0c0'); h=hills('#4fa858',GOLD,80,4); h2=hills('#7cc06a',IV,150,2); c=cloud(); g=gerp(); tr=tree(); P=[Man(n,'stand',.95,flip=fl,front=(.5+.5*(i%2),1.2+.8*(i%2)),rear=(.5,1.3),mood=2,tag=str(i)) for i,(n,fl) in enumerate((('folk',1),('folkw',-1),('mingyan',1),('girl',-1),('boy2',1),('girl2',-1)))]; hs=gallop('white',None,k=.5); hb=gallop('bay',None,k=.5); sw=swan(.6)
    def pic(f,t):
        f.b(B,0,0); f.b(sunp(),1600,160,1.1,t*.1,d=.2); drift(f,c,((100,130,1.,14),(760,80,.8,10),(1300,250,.9,18)),t); strip(f,h2,100,570,.6); [run(f,q,(x+t*150)%2500-300,520+dy,t,.5,p,d=.6) for q,x,p,dy in((hs,0,0,0),(hb,260,13,14),(hs,560,21,-8))]; f.b(tr,240,700,1.15,.012*sin(t)); f.b(g,560,700,1.1); f.b(g,1660,690,1.25); strip(f,h,0,770)
        [dswan(f,sw,1900-t*120+i*110,150+i*40,.6,t+i*.4,1) if 0 else None for i in range(3)]
        for i,m in enumerate(P): u=back(4.+i*.2,4.6+i*.2,t) if 0 else 1; m.draw(f,730+i*165,668-abs(sin(t*2.6+i*.9))*14,.95*(.78 if i==4 else 1),t+i,a=.25*sin(t*2.6+i),lean=.03*sin(t*2.6+i))
        meadow(f,-20,22,t,lambda x:770)
    return pic
@shot('b2','Дунд нь Бумба далай мэлтэлзэж,','дэргэд нь Манхан Цагаан уул\nсүндэрлэнэ.')
def _():
    B=bg('#e88a5a','#f7d9a0'); m=mountain(1100,640,'#e9e6f2',BLUE,WHITE); m2=mountain(700,380,'#8f8fc0',IV,None,seed=3); w=waves('#1b7f9c','#8fe0dc',IV); c=cloud(IV,RED); sw=swan(1.); wh=whale(.7)
    def pic(f,t):
        f.cam=(960,lerp(520,380,ss(4.5,8,t)),1.12); f.b(B,0,0); f.b(sunp(),lerp(300,380,t/12),240,1.3,t*.08,d=.2); f.b(m2,330,640,d=.5); f.b(m2,1720,640,.9,d=.5); f.b(m,1050,lerp(760,690,ss(3,8,t)),1.,d=.6); drift(f,c,((0,330,1.2,22),(1000,250,1.,16),(1700,410,1.3,26)),t,.7)
        for i in range(4): strip(f,w,(t*(26+i*16)*(1 if i%2 else -1))+i*70,585+i*76+8*sin(t*1.2+i),.8+.08*i)
        [dswan(f,sw,(200+t*70+i*230),(330 if 0 else 300)+i*46+14*sin(t+i),.8,t+i*.5) for i in range(3)]
    return pic
@shot('b3','Зургаан мянган арван хоёр дархан\nЖангарт ордон барив.','Алтан Цээж: «Тэнгэрт тулгаж болохгүй.\nАрай доогуур барь.»')
def _():
    B=bg('#2f7fb0','#f0d9a0'); h=hills('#5a9a55',GOLD,50,5); p=rev(palace(1.),'up',6.5); W_=[Man(n,'stand',.62,flip=fl,front=(2.2,2.5),rear=(1.8,2.2),hold=axe(70,.2,20) if i%2 else None,tag='w') for i,(n,fl) in enumerate((('folk',1),('folk',-1),('elder',1),('folkw',-1)))]; T=Man('tseej','stand',2.6,flip=-1,front=(1.9,2.75),rear=(.4,1.)); c=cloud()
    def pic(f,t):
        f.b(B,0,0); drift(f,c,((200,110,1.3,10),(1500,90,1.4,8),(850,60,1.2,9)),t); strip(f,h,0,770); sew(f,p,840,790,t,.3,k=.88)
        for i in range(8): m=W_[i%4]; x=(300,440,1240,1380,200,1130,560,1480)[i]; m.draw(f,x,700+(i%3)*30,.62,t+i,a=.6*sin(t*6+i)*(t<7.2))
        if t>5.8: T.draw(f,lerp(2500,1640,out(5.8,6.8,t)),730,2.6,t,a=.05*sin(t*2.4))
    return pic
@shot('b4','Дөрвөн хааны охиноос татгалзаж,\nЖангар Агай Шавдалыг сонгов.','Түүний гэрэлд шөнө ч\nадуу манаж, оёдол оёдог байв.')
def _():
    B=bg('#1a1f4a','#4a3a7a'); h=hills('#2a3a5a','#8fa0d8',70,4); m=Man('shavdal','stand',1.6,mood=4,front=(.5,1.6),rear=(.5,1.6)); ry=mk('rays',1000,1000,500,500,lambda c:[c.fill(cr([(-16,-190),(0,-460 if i%2 else -380),(16,-190)]) if 0 else rotp(cr([(-15,-200),(0,-460 if i%2 else -370),(15,-200)]),i*pi/12),'#f6d774' if i%2 else '#f3b15a',h=5,r=8,tex='silk') for i in range(24)]); se=Man('folkw','sit',.95,flip=-1,front=(.9,2.),rear=(.8,1.9)); j=Man('jangar','stand',1.45,mood=4,front=(.4,1.2)); hs=steed('white',.62,-1,False); hs2=steed('bay',.62,1,False); th=mk('thr',400,120,10,60,lambda c:c.cord(cr([(0,0),(100,-26),(200,18),(300,-12),(370,0)],False),4,RED))
    def pic(f,t):
        f.b(B,0,0); stars(f,t,5); strip(f,h,0,760); u=out(3.8,6.6,t); g=.35+.65*u; f.b(ry,1010,430,1.15*g,t*.09,a=g,sh=.1); f.b(ry,1010,430,.8*g,-t*.07,a=g,sh=.1); j.draw(f,lerp(560,700,ss(0,3,t)),560,1.45,t); m.draw(f,1010,540,1.6,t); a=ss(6,7,t)
        dsteed(f,hs,1640,600,.8,t,-1,.4,mul=(.45+.55*a,.45+.55*a,.6+.4*a)); dsteed(f,hs2,1420,640,.8,t+2,1,.4,mul=(.45+.55*a,.45+.55*a,.6+.4*a)); se.draw(f,300,720,1.1,t,a=.25*sin(t*3)*a,mul=(.45+.55*a,.45+.55*a,.6+.4*a)); f.b(th,175,690,.4,a=a)
    return pic
@shot('b5','Баатрууд долоон дугараа сууж,\nарз, айраг ууна.','Энх цаг удаан үргэлжлэхэд\nтэд тулаанаа үгүйлж эхэлдэг.')
def _():
    B=bg('#8a2430','#c8562f',lambda c:[c.cord(circ(960,500,r*1.9,r),9,GOLD,True) for r in range(90,480,56)],key='feast'); N=['khongor','tseej','savar','sanal','mingyan','gumbe','shavdal','singer','folk','folkw','elder','girl']; M=[Man(n,'sit',.52,front=(.9,2.2),rear=(.5,1.6),hold=cup,tag='cup') for n in N]; j=Man('jangar','sit',.8,front=(.9,2.2),rear=(.5,1.6),hold=cup,tag='cup'); se=seat(TURQ,.8); L=[]
    for r_,n in((0,8),(1,13),(2,17)):
        for i in range(n): L.append((r_,2*pi*i/n+r_*.2,(i*5+r_*3)%len(M)))
    def pic(f,t):
        f.b(B,0,0); I=[]
        for r_,a,m in L: b=a+t*.05*(1 if r_%2 else -1); q=200+r_*118; I.append((470+sin(b)*q*.86,960+cos(b)*q*1.95,m,a))
        I.append((455,960,-1,0)); 
        for y,x,m,a in sorted(I):
            if m<0: f.b(se,960,470,1.); j.draw(f,960,450,.8,t,a=.3*max(0,sin(t*1.4)))
            else: M[m].draw(f,x,y+30,.6,t+a,a=.45*max(0,sin(t*1.5+a*3))*(1-ss(6,7,t)),nod=.16*ss(6,7.5,t),lean=0)
    return pic
# ======================================================================== III
card('x3','III','Баатрууд','#22306a')
@shot('c1','Баруун биеийн ахлагч Алтан Цээж\nирэх ерэн есөн жилийг тааж мэднэ,','өнгөрсөн ерэн есөн жилийг\nандахгүй хэлнэ.')
def _():
    B=bg('#1b2a5e','#6a4a8a'); T=Man('tseej','sit',2.0,front=(1.2,2.1),rear=(-.9,-1.9)); w=mk('wheel',760,760,380,380,lambda c:(c.cord(circ(0,0,350),12,GOLD,True),c.cord(circ(0,0,250),8,GOLD,True),[c.push(0,0,i*pi/6) and (c.cord([(0,-250),(0,-350)],6,GOLD),c.cord(spiral(78,-290,26,1.4),6,(TURQ,PINK)[i%2])) and c.pop() for i in range(12)])); ic=[sunp(k=.6),moonp(),gerp(k=.7),steed('aranzal',.45,1)['b'],palace(.25),tree(k=.35),flame(),mountain(420,380,'#7a94b8',IV,k=.4)]; ks=[.6,.7,.55,.42,.2,.32,.6,.32]
    def pic(f,t):
        f.b(B,0,0); stars(f,t,8,34,700); d=1 if t<6 else -1; an=.32*(t if t<6 else 12-t); f.b(w,960,430,1.12,an*.8)
        for i,(s,k) in enumerate(zip(ic,ks)): a=an+i*pi/4-pi/2; f.b(s,960+640*cos(a),420+320*sin(a)+(60 if i==4 else 40 if i in(2,5,7) else 20 if i==6 else 0),k*1.15)
        T.draw(f,960,560,2.,t,nod=.12*(1 if t<6 else -1)*0+.06*sin(t*.8))
    return pic
@shot('c2','Зүүн биеийн ахлагч\nАрслангийн Араг Улаан Хонгор.','Хүнд цагт тэр\nхамгийн түрүүнд босдог.')
def _():
    B=bg('#d9822f','#f3cf7a'); K_=KH(); h=hills('#8a2a20',GOLD,60,8); h2=hills('#b5442a',YEL,170,3); li=lion(1.6); c=cloud(IV,RED)
    def pic(f,t):
        off=t*600; f.b(B,0,0); f.b(sunp(RED,YEL,110),1500,190,1.2,t*.1,d=.1); drift(f,c,((200,120,.9,-50),(1300,330,.7,-40)),t); strip(f,h2,off*.35,620,.5); u=ss(1.2,3,t); f.b(li,1130,400+10*sin(t*3),1.55,.02*sin(t*3),a=.95*u,sy=1+.01*sin(t*6),d=.7,mul=(1,.93,.8)); strip(f,h,off,770); dust(f,560,780,t,1.2); run(f,K_,820,560,t,1.1)
    return pic
@shot('c3','Гүзээн Гүмбэ суухдаа\nхорин хүний зай эзэлнэ.','Хүнд гарт Савар\nнаян нэгэн алд сүх барина.')
def _():
    B=hall('c3','#2f5a4a','#c8954a'); g=Man('gumbe','sit',2.1,front=(.7,2.),rear=(.5,1.6),hold=cup); sm=[Man(n,'sit',.7,flip=fl,front=(.6,1.6),rear=(.6,1.6),tag='s') for n,fl in(('folk',1),('elder',1),('folk',-1),('singer',-1))]; sv=Man('savar','stand',1.55,front=(1.9,2.3),rear=(.4,1.3),hold=axe(360,1.0,120),wide=80,tag='big'); st=mk('stone',420,300,210,260,lambda c:(c.fill(cr([(-170,0),(-150,-130),(-40,-210),(90,-190),(170,-90),(170,10)]),GREY,INK,6,h=22,r=50),c.cord(spiral(0,-90,44,1.5),6,INK))); h1=rev(st,'x',.1)
    def pic(f,t):
        f.b(B,0,0); u=ss(5.7,6.6,t); X=-1900*u; g.draw(f,960+X,600,2.1,t,a=.25*max(0,sin(t*2))); [m.draw(f,x+X+(-1 if i<2 else 1)*30*out(.8,1.4,t),720,.7,t+i,lean=(-.12 if i<2 else .12)*out(.8,1.4,t)*(1 if i<2 else 1)) for i,(m,x) in enumerate(zip(sm,(360,540,1390,1570)))]
        if t>5.6:
            x=2560+X; sw=-.9+1.75*ss(8.15,8.4,t)-.55*ss(9.2,10.2,t); s=shake(t,8.36,18); z=ss(8.36,9.2,t); f.cam=(f.cam[0]+s,f.cam[1],f.cam[2]); 
            for sg in(-1,1): f.b(half(st,sg),x+640+sg*70*z,780,1.15,sg*.18*z)
            sv.draw(f,x,560,1.55,t,a=sw)
    return pic
def half(sp,s):
    q=getattr(sp,f'h{s}',None)
    if q is None:
        im=sp.im.copy(); x=int(sp.ox); yy=np.arange(im.shape[0]); 
        for y in yy: e=x+int(9*(abs((y%36)-18)/18*2-1)); (im[y,e:] if s<0 else im[y,:e])[:]=0
        q=Spr(im,sp.ox,sp.oy,sp.k); setattr(sp,f'h{s}',q)
    return q
@shot('c4','Догшин Хар Санал эцэг, нутгаа орхиж\nЖангарыг дагасан.','Орчлонгийн сайхан Минъяан:\nтүүнээс сайн дуучин үгүй.')
def _():
    B=bg('#c9643f','#f0c98a'); h=hills('#5a3a5a',GOLD,60,8); h2=hills('#8a4a5a','#f0c98a',150,2); S_=SN(); m=Man('mingyan','sit',1.7,front=(-.14,.66),rear=(.9,2.2)); ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),1.5); g=[Man(n,'stand',.95,flip=fl,front=(.9,2.3),rear=(.8,2.2),tag='ad') for n,fl in(('girl',1),('folkw',1),('girl2',-1),('girl',-1))]; g0=gerp(k=1.); fl=[flower(c) for c in(RED,YEL,PINK,IV)]; f1=Man('elder','stand',.9,front=(2.4,2.8)); 
    def pic(f,t):
        f.b(B,0,0); f.b(sunp(ORNG,YEL,90),300,200,1.,t*.1,d=.2); u=ss(5.6,6.5,t); X=-2100*u; strip(f,h2,t*150+1000*u,620,.5); strip(f,h,t*140,770) 
        if t<6.6: x=lerp(520,1150,t/6)+X; f.b(g0,330+X-t*60,700,1.1); f1.draw(f,560+X-t*60,650,.9,t,a=.3*sin(t*5)); dust(f,x-120,780,t); run(f,S_,x,570,t,1.1)
        if t>5.6:
            x=3060+X; m.draw(f,x,610,1.7,t,nod=.05*sin(t*2)); f.b(ts,x+32,618,1.5,.62+.03*sin(t*4)); f.b(m.o['arm'],x-m.w*.72*1.7,610-98*1.7,1.7,.08*sin(t*8))
            for i,q in enumerate(g): q.draw(f,x+(-690,-500,500,690)[i],640,.95,t+i,lean=(.1 if i<2 else -.1),a=.1*sin(t*3+i))
            for i in range(9): v=((t*.22+i/9)%1); f.b(fl[i%4],x-520+i*130+30*sin(t+i),560-v*560,.8*(1-v*.3),.6*sin(t+i),a=min(1,4*v,4*(1-v)),sh=.2)
    return pic
@shot('c5','Аранзал зээрдийг\nсалхи ч гүйцдэггүй.','Баатрын морь зөвхөн хүлэг биш,\nхэлтэй, ухаантай нөхөр юм.')
def _():
    B=bg('#1f8a9a','#f0e0a8'); A_=gallop('aranzal',None,k=1.15); h=hills('#d98a3a',RED,50,8); h2=hills('#3f8f8a',IV,170,3); wd=mk('wind',900,160,450,80,lambda c:(c.cord(cr([(-420,20),(-200,-20),(60,20),(300,-10),(380,-50),(330,-74),(300,-46)],False),7,IV),c.cord(cr([(-300,50),(-60,30),(160,56),(260,40)],False),5,IV))); S=steed('aranzal',1.5,-1,True); j=Man('jangar','stand',1.5,mood=4,front=(1.45,1.7),rear=(.5,1.2))
    def pic(f,t):
        off=min(t,6.4)*900; u=ss(5.7,6.6,t); X=-2000*u; f.b(B,0,0); strip(f,h2,off*.3,620,.5); strip(f,h,off,790,)
        if t<6.7:
            for i in range(5): f.b(wd,(1900-(t*(1300+i*150)+i*517)%3300),130+i*110,.8+.1*i,a=.9)
            dust(f,680+X,790,t,1.5); run(f,A_,980+X,540+18*sin(t*2),t,1.3)
        if t>5.6: dsteed(f,S,3270+X,540,1.5,t,-1,.20+.10*sin(t*1.6)); j.draw(f,2590+X,560,1.5,t,a=.06*sin(t*2),nod=.05)
    return pic
# ======================================================================== IV
card('x4','IV','Хонгорын гэрлэлт','#8a2a4a')
@shot('d1','Хонгорыг арван найман нас хүрэхэд\nЖангар Зандан Гэрэлийг гуйхаар явав.','Мэргэн Алтан Цээж сэрэмжлүүлсэн ч\nЖангар тоосонгүй.')
def _():
    B=hall('d1','#2a4a7a','#c8954a'); th=throne(1.); j=Man('jangar','sit',1.1,front=(1.1,1.8),rear=(.4,1.3)); k=Man('khongor','stand',1.25,front=(.5,1.6),rear=(.5,1.5)); T=Man('tseej','stand',1.25,flip=-1,front=(1.5,2.6),rear=(.4,1.)); 
    def pic(f,t):
        f.b(B,0,0); f.b(th,960,680,1.2); j.draw(f,960,620,1.15,t,a=.25*ss(6.5,7.,t)*sin(t*6)*(t<8.6)); k.draw(f,lerp(200,560,out(.2,1.6,t)),570,1.25,t,lean=.16*ss(1.8,2.6,t)*(1-ss(3.6,4.4,t))); T.draw(f,lerp(2200,1400,out(4.8,6.1,t)),570,1.25,t,a=.2*sin(t*5)*(6<t<9),nod=.1*sin(t*5)*(6<t<9))
    return pic
@shot('d2','Хонгорыг очиход бүсгүй\nөөр баатартай суусан байлаа.','Тэр дөрвөн долоо хоног тулалдаж,\nхоёуланг нь хөнөөв.')
def _():
    B=bg('#5a2a4a','#d9764a'); h=hills('#3a2035','#d9764a',50,8); g=palace(.5,(PURP,GOLD,PINK,IV),'z',3); a_=Man('girl','stand',1.1,front=(.4,1.3),tag='z'); b_=Man('foe','stand',1.25,flip=1,front=(.5,1.2)); k=Man('khongor','stand',1.35,front=(1.3,1.5),rear=(1.2,1.6)); k2=Man('khongor','ride',1.5,front=(1.3,1.9),rear=(1.2,1.6),tag='wr',mood=1); b2=Man('foe','ride',1.5,flip=-1,front=(1.3,1.9),rear=(1.2,1.6),tag='wr'); sm=moonp(60); sn=sunp(ORNG,YEL,60)
    def pic(f,t):
        f.b(B,0,0); strip(f,h,0,760); f.b(g,1500,760,.9)
        if t<6: a_.draw(f,1240,620,1.1,t); b_.draw(f,1440,600,1.25,t); k.draw(f,lerp(-200,560,out(.3,2,t)),570,1.35,t,lean=-.10*ss(2.3,2.8,t),nod=-.1*ss(2.3,2.8,t))
        else:
            v=(t-6)*2.6
            for q,o in((sn,0),(sm,pi)): f.b(q,960+760*cos(v+o-1.5),520+420*sin(v+o-1.5),1.1,d=.3)
            x=960+50*sin(t*1.7); r=.10*sin(t*2.3); P=[(x-118,r),(x+118,r)]; [f.b(mk(f'lg{i}',220,260,110,30,lambda c,c_=(RED,'#2b2a38')[i],s=(1,-1)[i]:(c.fill([limb([(0,0),(-s*50,90),(-s*70,170)],[34,24,18]),limb([(0,0),(s*50,80),(s*30,170)],[34,24,18])],c_,GOLD,4.5,h=10,r=20),[c.fill(cr([(X-s*22,160),(X+s*16,160),(X+s*46,190),(X-s*22,190)]),DRED if i else INK,GOLD,3,h=6,r=8) for X in(-s*68,s*32)]),1.),P[i][0]-(-1)**i*20,590,1.18) for i in(0,1)]
            k2.draw(f,x-125,590+8*sin(t*5),1.5,t,lean=.34+r); b2.draw(f,x+125,590-8*sin(t*5),1.5,t,lean=-.34+r); dust(f,960,780,t,1.3); dust(f,960,780,t,1.3,dirn=1)
    return pic
@shot('d3','Уй гашууд автан төөрч,\nморьтойгоо говьд тамирдан унав.','Гурван цагаан хун\nтэднийг хооллож аварлаа.')
def _():
    B=bg('#f0b45a','#e8c890'); h=hills('#d99a4a','#a8603a',90,6); h2=hills('#e8b86a','#c8803a',150,3); S=steed('grey',1.05,1,True,neck=.75,legs=(1.25,1.0,1.1,1.0)); k=Man('khongor','stand',1.05,sleep=True,front=(.1,.2),rear=(.1,.2)); sw=swan(1.1,-1); bn=mk('skull',160,120,80,60,lambda c:(c.fill(cr([(-50,-20),(-10,-36),(40,-10),(60,10),(30,22),(-30,20)]),IV,INK,4,h=10,r=16),c.fill(circ(-12,-8,8),INK,h=0,r=3)))
    def pic(f,t):
        f.b(B,0,0); f.b(sunp(RED,YEL,120),960,170,1.4,t*.1,d=.2); strip(f,h2,300,620,.6); strip(f,h,900,760); f.b(bn,1640,770,.9); u=ss(1.,1.8,t); dsteed(f,S,560,lerp(620,690,u),1.05,t*.3,nod=.25*u,rot=.05*u); k.draw(f,lerp(900,1010,u),lerp(610,755,u),1.05,t*.4,lean=-pi/2*u*.97)
        for i in range(3): v=out(5.7+i*.35,7.8+i*.35,t); x=lerp(2300,1130+i*230,v); dswan(f,sw,x,lerp(60,545+i%2*60,v)+8*sin(t*2+i),1.05,t+i*.3,-1,fl=1-.75*ss(7.6,8.4,t))
        for i in range(8): 
            w=(t*.6+i/8)%1
            if t>8: f.b(drop(YEL),1050-60+i%3*22,600+w*130,.32,a=1-w,sh=.2)
    return pic
@shot('d4','Далайд аварга загас\nтүүнийг ёроол руу чирэв.','Хүлэг нь сүүлээ сунгаж,\nэзнээ татан гаргалаа.')
def _():
    B=bg('#0f3f66','#0a2340',y0=300,y1=850); w=waves('#1b6f94','#7fd0dc',IV,rows=2); wh=whale(1.25,-1); k=Man('khongor','ride',1.0,front=(3.6,3.3),rear=(2.6,2.9),tag='sw'); S=steed('grey',1.1,1); tl=mk('tail',120,520,60,20,lambda c:c.fill([limb([(x,0),(x*1.5+10*sin(i),160),(x*.8-8,320),(x*.4,470)],[9,10,8,3]) for i,x in enumerate((-22,-6,10,24))],'#eef2f4','#1c2c50',4,h=6,r=9)); bb=mk('bub',50,50,25,25,lambda c:c.cord(circ(0,0,16),5,'#bfeaf0',True)); lg=mk('klg',160,200,80,20,lambda c:(c.fill([limb([(-16,0),(-34,70),(-30,140)],[24,17,13]),limb([(16,0),(30,74),(44,136)],[24,17,13])],RED,GOLD,4,h=9,r=16)))
    def pic(f,t):
        f.b(B,0,0); u=ss(1.,5.2,t)-ss(7.2,10.4,t); y=lerp(330,640,u); x=lerp(900,1000,u); W_=ss(6.6,8.,t); f.b(wh,lerp(1180,1450,W_)+20*sin(t),y+90+W_*320,1.15,-.12*sin(t*1.3)-.15)
        for i in range(12): v=(t*.35+i/12)%1; f.b(bb,850+(i*137)%420+20*sin(t*3+i),820-v*560,.5+.5*(i%3)/2,a=min(1,5*(1-v)),sh=0)
        a=out(6.,7.2,t); Y=170; 
        if a>0: f.b(tl,x+6,lerp(-420,y-250-0*Y,a)-150,1.,.05*sin(t*2),sy=1.1); 
        f.b(lg,x,y,1.,.25*sin(t*4)); k.draw(f,x,y,1.,t,lean=.06*sin(t*2)); 
        [strip(f,w,(t*(30+i*22)*(1 if i%2 else -1)),118+i*44+8*sin(t*1.4+i),.9+.05*i) if 0 else None for i in range(2)]; f.b(mk('sky2',2240,740,160,620,lambda c:c.fill(np.array([(-200,-640),(2100,-640),(2100,60),(-200,60)],float),'#e8a060',h=0,r=2)),0,20,sh=0); strip(f,w0,t*30,52+6*sin(t*1.4)); dsteed(f,S,lerp(1000,1040,a),-20+70*0+6*sin(t*1.4),.62,t) 
    w0=waves('#1b6f94','#7fd0dc',IV,rows=1); w0=Spr(w0.im[:92].copy(),w0.ox,w0.oy,w0.k); return pic
@shot('d5','Хонгор нусгай хүү\nболон хувилж,','хааны хүүхдүүдтэй шагай наадаж,\nбүгдийг нь хожив.')
def _():
    B=bg('#4a9ab0','#d9e0a0'); h=hills('#5fa050',GOLD,60,4); p=palace(.62,(TURQ,GOLD,BLUE,IV),'cz',4); k=Man('khongor','stand',1.4,front=(.4,1.2),tag='d5'); b=Man('boy','stand',1.05,front=(1.0,1.5),rear=(.6,1.4)); O=[Man(n,'sit',.85,flip=-1,front=(.8,1.9),rear=(.7,1.8)) for n in('boy2','boy3')]+[Man('boy3','sit',.85,front=(.8,1.9),rear=(.7,1.8))]; sg=[shagai(c) for c in(IV,'#e8a0a0','#9ad0c0',YEL)]; sp=star(90,YEL)
    def pic(f,t):
        f.b(B,0,0); f.b(p,1500,640,.7,d=.7); strip(f,h,0,750); z=ss(1.9,2.3,t); x=lerp(620,560,z)
        if t<2.15: k.draw(f,x,560,1.4,t)
        else: b.draw(f,lerp(620,560,ss(5.4,6.2,t)),650,1.05,t,a=.7*max(0,sin((t-6.6)*3.6))*(t>6.4))
        if 1.7<t<2.9: [f.b(sp,620+150*cos(i),540+190*sin(i*2),1.6*sin((t-1.7)/1.2*pi),i+t) for i in range(6)]
        [q.draw(f,X,Y,.85,t+i,nod=.12*(t>9)) for i,(q,X,Y) in enumerate(zip(O,(1180,1390,860),(690,720,660)))]
        for i in range(12):
            t1=6.7+(i%6)*.35; hx0,hy=860+i*42,760+(i*37)%50; v=clamp((t-t1)/.5,0,1); X=lerp(650,hx0,v); w=ss(9+i*.05,9.8+i*.05,t); f.b(sg[i%4],lerp(X,430+(i%4)*52,w),lerp(lerp(640,hy,v)-120*sin(pi*v),800-(i//4)*34,w),.62,v*7+i+w*3,a=1. if t>t1 else 0)
    return pic
@shot('d6','Гэрэнзэл гүнж түүнийг танив:','«Хун ч, загас ч би байсан.\nЧамайг хүлээж байлаа.»')
def _():
    B=bg('#1d2f66','#7a5aa0'); tw=mk('glass',700,900,350,820,lambda c:([c.fill(np.array([(-260,0),(-240,-560),(240,-560),(260,0)],float),'#6fc0cf',IV,8,h=8,r=26,tex='silk',gloss=.5)],[c.fill(np.array([(x-34,y),(x-34,y-74),(x,y-104),(x+34,y-74),(x+34,y)],float),'#f6e08a',IV,5,h=4,r=8,tex='silk') for x in(-160,-54,54,160) for y in(-400,)],c.fill(cr([(-310,-552),(-240,-610),(0,-760),(240,-610),(310,-552),(0,-538)]),TURQ,GOLD,7,h=16,r=34),[c.cord(spiral(s*130,-596,26,1.4,0,s),5,GOLD) for s in(-1,1)],c.cord([(-256,-330),(256,-330)],6,IV))); g=Man('gerenzel','stand',1.35,mood=4,flip=-1,front=(1.3,1.7),rear=(.4,1.)); b=Man('boy','stand',.95,front=(.5,1.2),rear=(.5,1.2)); k=Man('khongor','stand',1.4,front=(1.3,1.7),rear=(.4,1.)); sw=swan(1.); wh=whale(.55); sp=star(90,YEL)
    def pic(f,t):
        f.b(B,0,0); stars(f,t,11,30,420); f.b(moonp(),240,170,1.1,d=.2); strip(f,hills('#2f3a6a','#8fa0d8',60,4),0,770); f.b(tw,1320,790,1.); g.draw(f,1300,575,1.35,t); z=t>9.2
        if t<9.4: b.draw(f,lerp(500,900,out(.3,2.4,t)),665,.95,t,lean=.02)
        else: k.draw(f,900,560,1.4,t)
        if 9<t<10.1: [f.b(sp,900+130*cos(i),560+190*sin(i*2),1.6*sin((t-9)/1.1*pi),i+t) for i in range(6)]
        a=ss(6,6.7,t); dswan(f,sw,430,300+12*sin(t*1.4),1.*max(a,.01),t,a=a); a=ss(7.2,7.9,t); f.b(wh,560,520+10*sin(t*1.2),.55*max(a,.05),.04*sin(t),a=a)
    return pic
@shot('d7','Эрийн гурван наадамд\nБумбын орны баатрууд түрүүлэв.','Дөчин есөн хоног найрлав.\nГэрэнзэл хун болон урд нь нисэв.')
def _():
    B=bg('#2f8fc0','#f5dc9a'); h=hills('#5aa850',GOLD,50,8); h2=hills('#8ac070',IV,140,3); A1=SA(); A2=rider('green','foe',1,None,'race'); K_=KH(); c=cloud(); sw=swan(1.25); g=gerp(); J=JA(); M_=MI()
    def pic(f,t):
        off=t*480; f.b(B,0,0); f.b(sunp(),300,170,1.,t*.1,d=.2); drift(f,c,((500,110,1.,-40),(1500,170,.9,-34)),t); strip(f,h2,off*.4,600,.5); strip(f,h,off,770)
        if t<6.3: X=-2300*ss(5.5,6.3,t); dust(f,300+X,780,t); run(f,A2,lerp(760,330,t/6)+X,560,t,.95,9); dust(f,760+X,790,t+.3); run(f,A1,lerp(700,1250,t/6)+X,590,t,1.02)
        else:
            u=out(5.8,7.6,t); X=lerp(-900,0,u)
            for i,(q,x,y,k) in enumerate(((M_,250,560,.8),(J,560,600,.92),(K_,980,590,.98))): dust(f,x+X-120,780,t+i,.9); run(f,q,x+X,y,t,k,i*9)
            dswan(f,sw,1500+X*.8+30*sin(t),300+26*sin(t*1.7),1.25,t)
            for i in range(8): v=(t*.3+i/8)%1; f.b(flower((RED,YEL,PINK,IV)[i%4]),2000-v*2200,140+(i*83)%400,.7,t+i,sh=.2)
    return pic
# ======================================================================== V
card('x5','V','Элч Санал','#2a3a50')
@shot('e1','Зан тайж Бумбын орныг довтлохоор завдав.\nЖангар Саналыг ганцааранг нь илгээв.','Баатрууд түүнд\nзэр зэвсгээ өглөө.')
def _():
    B=hall('e1','#5a3a2a','#c8954a'); s=Man('sanal','stand',1.6,front=(.6,1.6),rear=(.6,1.6)); a=Man('savar','stand',1.3,front=(1.3,1.7),hold=axe(190,.1),tag='gv'); b=Man('khongor','stand',1.3,flip=-1,front=(1.3,1.7),hold=sword(170),tag='gv'); c_=Man('gumbe','stand',1.3,flip=-1,front=(1.3,1.7),hold=spear(260,120),tag='gv')
    def pic(f,t):
        f.b(B,0,0); s.draw(f,960,560,1.6,t,lean=.12*ss(1,2,t)*(1-ss(3.4,4.4,t)),nod=.08*(t<4)); a.draw(f,lerp(-300,520,out(5.2,6.4,t)),580,1.3,t); b.draw(f,lerp(2200,1400,out(5.6,6.8,t)),580,1.3,t); c_.draw(f,lerp(2500,1680,out(6.,7.2,t)),580,1.3,t)
    return pic
@shot('e2','Замд нь нэг бүсгүй\nаяга сархад барив.','Гэвч тэр нь төмөр хошуут\nшулмас байлаа.')
def _():
    B=bg('#7a5a8a','#e8b080'); B2=bg('#2a1530','#7a2a3a',key='n'); h=hills('#5a4a6a',GOLD,60,4); S=steed('roan',1.15,-1); R=rider('roan','sanal',-1,sword(150,.4),'sw',UP,sadc=NAVY); s=Man('sanal','stand',1.3,flip=-1,front=(.5,1.),mood=1); g=Man('girl','stand',1.3,front=(1.3,1.8),hold=cup,tag='sh'); bk=beak(1.2); tr=tree('#8a5a7a',YEL); h3=hills('#1c1226','#a8323a',60,4)
    def pic(f,t):
        if t<6.1: f.b(B,0,0); f.b(tr,180,770,1.2); strip(f,h,0,760); dsteed(f,S,1450,600,1.15,t,-1); s.draw(f,1090,590,1.3,t,lean=.05*ss(3,4,t)); g.draw(f,lerp(520,720,out(.4,2,t)),590,1.3,t); 
        if 5.7<t<6.3: v=sin((t-5.7)/.6*pi); [f.b(star(120,PURP),720+120*cos(i),520+200*sin(i*2),2.2*v,t*3+i) for i in range(7)]
        if t>=6.1: off=-(t-6)*560; f.b(B2,0,0); strip(f,h3,off,770); x=lerp(1000,1350,ss(6.1,9,t)); dust(f,x+130,780,t,1.1,'#7a4a5a',1); run(f,R,x,590,t,1.); f.b(bk,lerp(520,640,ss(6.1,9,t))+30*sin(t*3),470+26*sin(t*4.1),1.2*back(5.9,6.7,t),.14+.08*sin(t*5))
    return pic
@shot('e3','Санал дайсны тугийг булааж,','наян мянган адууг нь\nхөөгөөд гарав.')
def _():
    B=bg('#d9a040','#f3dfa8'); h=hills('#8a6a3a',GOLD,50,8); h2=hills('#b58a4a','#f3dfa8',150,3); R=rider('roan','sanal',1,spear(300,110,.25,('#1c1a22','dots')),'flag3',UP,sadc=NAVY,h=980,oy=690); HH=[gallop(c,None,k=.62) for c in('black','bay','dun','gold')]; ft=fort('#4a3a4a',ORNG,tag='z'); r=rn(8); L=sorted([(r.uniform(900,2100),r.uniform(500,690),r.integers(0,30),r.integers(0,4)) for _ in range(20)],key=lambda q:q[1])
    def pic(f,t):
        off=t*560; f.b(B,0,0); strip(f,h2,off*.35,600,.5); f.b(ft,300-off*.6,720,1.7); strip(f,h,off,770); u=out(5.,7.,t)
        for x,y,p,c in L: run(f,HH[c],x+lerp(1500,-60,u)+40*sin(t+p),y,t,.62,p*2)
        dust(f,900,780,t,1.7); dust(f,1300,780,t+.4,1.6); run(f,R,lerp(760,480,u),600,t,.98)
    return pic
@shot('e4','Жаданд шархадсан хүлэг нь үсэрсээр\nбүх жадыг сэгсрэн унагав.','Алтан Цээж алсаас харж,\nБумбын орноос тусламж илгээв.')
def _():
    B=bg('#6a3a3a','#d98a5a'); h=hills('#4a2a30','#d98a5a',60,5); S=steed('roan',1.5,1,sadc=NAVY); s=Man('sanal','ride',1.35,front=(3.75,3.3),rear=(1.,1.6),hold=sword(150,.3),tag='e4',mood=1); sp=spearp(1.,330); T=Man('tseej','stand',1.7,front=(1.7,2.7),rear=(.4,1.),tag='look'); R=[JS(-1),SA(-1),KH(-1)]; h3=hills('#5a7a5a',GOLD,60,5); B2=bg('#3a6a9a','#e8c890',key='e4')
    def pic(f,t):
        u=ss(5.7,6.5,t); X=-2000*u; f.b(B if t<6.1 else B2,0,0); 
        if t<6.6:
            strip(f,h,-X,770); z=ss(2.8,3.3,t); y=545-120*abs(sin((t-2.8)*4.4))*(2.8<t<4.94); jx=10*sin(t*40)*(2.8<t<4.9); dsteed(f,S,900+X+jx,y,1.5,t,1,.1*sin(t*6),rot=-.10*(2.8<t<4.9)); s.draw(f,890+X+jx,y-84,1.35,t)
            for i in range(9):
                a=pi+(i-4)*.33 if i%2 else (i-4)*.33; t1=.3+i*.2; v=clamp((t-t1)/.25,0,1); d_=150-(1-v)*900; q=clamp((t-3.-i*.12)/.8,0,1); x0=900+cos(a)*d_*1.2; y0=y-10+sin(a)*d_*.55; f.b(sp,x0+X+cos(a)*(330+q*300),y0+sin(a)*200+q*q*560-q*120,1.,a+pi+q*4,a=1 if t>t1 else 0)
        if t>5.6:
            x=2000+X; strip(f,h3,(t-6)*0-X,770); T.draw(f,x+430,540,1.7,t,nod=-.05)
            for i,q in enumerate(R): X2=lerp(2700,1080+i*350,out(7.3,9.6,t)); dust(f,X2+120,780,t+i,1.,dirn=1); run(f,q,X2,590+(i%2)*24,t,.86,i*11)
    return pic
# ======================================================================== VI
card('x6','VI','Саварын гомдол','#4a2a1c',ORNG)
@shot('f1','Хилгэн хааны элч\nАгай Шавдал, Аранзал, Минъяан гурвыг нэхэв.','Бүгд дуугүй байхад\nганц Хонгор л хариу хэлэв.')
def _():
    B=hall('f1','#6a2a30','#c8954a'); e=Man('foe','stand',1.55,flip=-1,front=(1.4,1.6),rear=(.4,1.1),mood=1); L=[Man(n,'sit',.95,front=(.4,1.3),rear=(.4,1.3),tag='q') for n in('savar','sanal','gumbe','mingyan')]; j=Man('jangar','sit',1.15,front=(.4,1.3)); th=throne(1.1); k=Man('khongor','stand',1.5,front=(1.5,1.7),rear=(-.4,-.9),mood=1); bb=[mk('bubb',300,250,150,125,lambda c:c.fill([circ(0,-10,104,84),circ(104,86,14)],IV,GOLD,5,h=7,r=20)),Man('shavdal','ride',.5),steed('aranzal',.42,1),Man('mingyan','ride',.5)]
    def pic(f,t):
        f.b(B,0,0); f.b(th,330,690,1.1); j.draw(f,330,632,1.1,t,nod=.08); [m.draw(f,600+i*150,745-i%2*40,.95,t+i,nod=.14+.05*(t>3)) for i,m in enumerate(L)]; e.draw(f,lerp(2200,1580,out(0,1.5,t)),560,1.55,t,a=.12*sin(t*4)*(t<5.5),lean=-.0+.10*ss(7.2,7.8,t)*1)
        for i in range(3):
            q=back(1.8+i*.9,2.3+i*.9,t)*(1-ss(5.6,6.1,t)); x,y=690+i*300,250-i%2*36
            if q>.02: f.b(bb[0],x,y,q); (bb[1].draw(f,x-6,y+56,.62*q,t) if i==0 else dsteed(f,bb[2],x-14,y+4,.44*q,t) if i==1 else bb[3].draw(f,x-6,y+56,.62*q,t))
        u=back(6.2,6.9,t)
        if t>6.2: k.draw(f,1130,lerp(900,560,u),1.5,t,a=.1*sin(t*5))
    return pic
@shot('f2','Жангар дуугүй суусан баатруудаа\nзэмлэв.','Савар гомдож,\nөөр хаадыг зорин явлаа.')
def _():
    B=hall('f2','#6a2a30','#c8954a'); B2=bg('#3a3a6a','#c8785a',key='f2'); j=Man('jangar','stand',1.5,front=(1.4,1.6),rear=(.3,1.),mood=1); s=Man('savar','sit',1.45,flip=-1,front=(.3,1.),mood=1); s2=Man('savar','stand',1.5,flip=1,front=(.3,.6),mood=1); R=SA(1); h=hills('#4a3a4a',ORNG,60,8); h2=hills('#7a4a5a','#e8a070',150,3); th=throne(1.1); p=palace(.5)
    def pic(f,t):
        if t<6.05: f.b(B,0,0); f.b(th,480,690,1.1); j.draw(f,640,560,1.5,t,a=.12*sin(t*6)); [Q.draw(f,X,720,.9,t+i,nod=.2) for i,(Q,X) in enumerate(zip(L,(1130,1700)))]; (s.draw(f,1420,690,1.45,t,nod=.12) if t<4.3 else s2.draw(f,1420+(t-4.3)**2*170,560,1.5,t))
        else: off=(t-6)*420; f.b(B2,0,0); f.b(sunp(ORNG,YEL,90),1500,300,1.1,d=.2); strip(f,h2,off*.4+300,620,.5); f.b(p,420-off*.42,700,.7,d=.7); strip(f,h,off,770); x=lerp(850,1080,ss(6,12,t)); dust(f,x-140,780,t); run(f,R,x,580,t,1.05)
    L=[Man(n,'sit',.95,flip=-1,front=(.4,1.3),rear=(.4,1.3),tag='q') for n in('sanal','gumbe')]; return pic
@shot('f3','Шөнө морь нь\nүүдийг нь мөргөв:','«Жангар олзлогдлоо.\nТэр чамайг санаж байна.»')
def _():
    B=bg('#141a3c','#3a3260'); S=steed('bay',1.7,-1,True,sadc=DRED); s=Man('savar','sit',1.35,front=(.5,1.2),rear=(.4,1.),sleep=True,hatless=True); s2=Man('savar','sit',1.35,front=(.9,1.8),rear=(.5,1.2),hatless=True); w=mk('wall',1000,900,60,60,lambda c:(c.fill(np.array([(-50,-50),(520,-50),(520,800),(-50,800)],float),'#4a3550',ORNG,8,h=10,r=30),c.fill(np.array([(520,-50),(900,-50),(900,60),(520,60)],float),'#4a3550',ORNG,8,h=10,r=30),[c.cord(spiral(x,y,34,1.5,x),6,ORNG) for x in(80,250,420) for y in(90,)])); b=mk('bubl',640,440,320,220,lambda c:(c.fill([circ(0,-10,270,170),circ(236,176,24),circ(276,206,12)],'#e8dcc0',GOLD,6,h=8,r=26))); j=Man('jangar','sit',.95,front=(.1,.3),rear=(.1,.3),mood=-1); ch=mk('chain',360,140,180,70,lambda c:[c.cord(circ(x,8*sin(x*.03),17,10),7,'#6a7280',True,gloss=1.) for x in range(-130,131,26)]); h=hills('#23264a','#7a80c0',50,4)
    def pic(f,t):
        f.b(B,0,0); stars(f,t,4); f.b(moonp(),1650,150,1.,d=.2); strip(f,h,0,790); f.b(w,-20,20,1.); (s if t<3.4 else s2).draw(f,300,690,1.35,t); k=max(0,sin(t*5.2))*(t<3.3); dsteed(f,S,1290-k*24,530,1.6,t,-1,.10+.2*k); u=back(6.,6.8,t)
        if t>6: f.b(b,650,215,u); j.draw(f,640,265,.95*u,t,nod=.2); f.b(ch,640,247,.8*u)
    return pic
@shot('f4','Савар найман сар тулалдаж,\nхааныг ялав.','Мөнхийн усаар нөхдөө эдгээв.\nГомдол нь мартагдлаа.')
def _():
    B=bg('#8a3a2a','#e8a85a'); h=hills('#4a2a24',ORNG,60,5); R=SA(1); K_=rider('green','foekhan',-1,sword(150,.4),'fk',UP,sadc=INK); B2=bg('#3a8a8a','#f0e0a0',key='f4'); h2=hills('#5aa060',GOLD,60,5); s=Man('savar','stand',1.5,mood=4,front=(1.2,1.6),hold=cup,tag='pour'); j=Man('jangar','stand',1.5,mood=4,flip=-1,front=(1.1,1.5),rear=(1.,1.5)); O=[Man(n,'sit',1.,mood=4,flip=-1,front=(.5,1.4),tag='h') for n in('khongor','sanal')]; D=drop(); sp=star(130,YEL)
    def pic(f,t):
        if t<6.1:
            f.cam=(f.cam[0]+shake(t,1.6)+shake(t,3.2)+shake(t,4.8),f.cam[1],f.cam[2]); f.b(B,0,0); strip(f,h,0,770); v=t*pi/1.6; d=270+230*abs(cos(v)); u=ss(4.9,5.6,t); dust(f,960-d,790,t,1.1); run(f,R,960-d+u*160,570,t,1.); f.b(K_[int(t*60)%30],960+d+u*140,570+u*160,1.,u*1.3); 
            for t1 in(1.6-.8,2.4,4.): z=(t-t1)/.5; f.b(sp,960,470,1.6*sin(z*pi),z*2) if 0<z<1 else None
        else:
            f.b(B2,0,0); f.b(sunp(),1550,170,1.1,t*.1,d=.2); strip(f,h2,0,770); [q.draw(f,x,730,1.,t+i,nod=.2*(1-ss(7.5,8.6,t))) for i,(q,x) in enumerate(zip(O,(1330,1580)))]; z=ss(8.4,9.8,t); s.draw(f,lerp(560,760,z),570,1.5,t,a=.35*sin(t*3)*(t<8.4)); j.draw(f,lerp(1090,1010,z),570,1.5,t,nod=.18*(1-ss(7,8.2,t)))
            for i in range(16): w=(t*.8+i/16)%1; f.b(D,700+(i*173)%1000,120+w*560,.55,a=min(1,6*w,5*(1-w))*(1-ss(10.6,11.4,t)),sh=.2)
    return pic
# ======================================================================== VII
card('x7','VII','Минъяаны аян','#12605a')
@shot('g1','Жангар гэнэт\nхоёр дусал нулимс унагав.','Түрэг хааны адуу удахгүй жигүүр ургаж,\nБумбын орон руу нисэх байлаа.')
def _():
    B=bg('#2a4a6a','#7a8ab0'); j=Man('jangar','sit',2.7,front=(.3,1.2),rear=(.3,1.2),mood=-1); D=drop(); HH=[gallop(c,None,k=.8) for c in('dun','gold')]; w=eagle(.8)[1]; c=cloud(); B2=bg('#d9784a','#f5d090',key='g1')
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); f.b(throne(2.1),960,900,2.1); j.draw(f,960,790,2.7,t,nod=.05)
            for i,(x,t1) in enumerate(((960+22,1.4),(960+60,2.6))): 
                u=t-t1
                if u>0: v=min(u/1.6,1); f.b(D,x+2,365+v*v*470,1.1*min(1,u*3),a=1-ss(.92,1,v))
        else:
            f.b(B2,0,0); drift(f,c,((100,640,1.6,-90),(900,740,1.8,-120),(1700,680,1.5,-100),(500,120,.8,-40),(1500,90,.9,-46)),t,.9)
            for i,(x,y,k) in enumerate(((420,300,.8),(1500,260,.85),(960,470,1.15),(300,610,.8),(1580,600,.9))):
                X=x+40*sin(t+i); Y=y+30*sin(t*2+i); q=.5*sin(t*6+i); z=back(6.3+i*.25,7.1+i*.25,t); f.b(w,X+0*k,Y-40*k,1.25*k*max(z,.01),-.5+q,mul='#d8c8a8'); run(f,HH[i%2],X,Y,t,k,i*7); f.b(w,X+10*k,Y-30*k,1.35*k*max(z,.01),-.3+q)
    return pic
@shot('g2','Замыг нь зүү ч багтамгүй\nган жадны ой хаалаа.','Хэлгүй бүсгүйн хоолойноос\nнайман зүү авахад тэр түлхүүрээ өгөв.')
def _():
    B=bg('#3a4a5a','#a8b0b0'); h=hills('#3a4a48',GREY,40,5); sp=mk('lance',70,760,35,740,lambda c:(c.cord([(0,0),(0,-600)],12,'#5a6270',gloss=1.),c.fill(cr([(-5,-590),(-22,-630),(0,-720),(22,-630),(5,-590)]),'#dfe6ee',INK,4,h=10,r=11,tex='silk',gloss=1.))); S=steed('gold',1.05,1,sadc=PURP); m=Man('mingyan','stand',1.25,front=(.9,1.6),rear=(.6,1.4)); g=Man('girl','stand',1.25,flip=-1,front=(1.2,1.8),rear=(.5,1.2)); n=mk('ndl',70,20,5,10,lambda c:(c.cord([(0,0),(56,0)],4,'#dfe6ee',tw=False,gloss=1.),c.cord(circ(2,0,4),2,'#dfe6ee',True,tw=False))); ky=keyp()
    def pic(f,t):
        f.b(B,0,0); u=ss(9.6,11.4,t); strip(f,h,0,720,.8)
        for r_ in range(3):
            for i in range(26): x=990+i*44+r_*17; o=(1 if x>1440 else -1)*u*230 if r_<9 else 0; X=x+o; f.b(sp,X,790+r_*22-(1-out(.1+i*.03,.8+i*.03,t))*0+ (1-out(.1+i*.03,.8+i*.03,t))*700,.86+.06*r_,.012*sin(t*1.5+i),sh=.3)
        dsteed(f,S,260,610,1.05,t); m.draw(f,560,590,1.25,t,a=.12*sin(t*3)*(6<t<8.6)); 
        if t>5.5: g.draw(f,lerp(1100,820,out(5.5,6.4,t)),590,1.25,t)
        for i in range(8):
            t1=6.7+i*.2; v=clamp((t-t1)/.5,0,1)
            if t>t1: a=i*pi/4; f.b(n,lerp(810,690+90*cos(a),v),lerp(450,330+90*sin(a),v),1.3,a,a=1-ss(9,9.5,t))
        if t>8.8: v=back(8.8,9.5,t); f.b(star(100,YEL),770,190,1.8*v,t*.3,a=.35,sh=0); f.b(ky,650,190,1.7*max(v,.01),-.15+.05*sin(t*2)) 
    return pic
@shot('g3','Түүнийг хашгирахад\nтүмэн адуу үргэн давхив.','Минъяан олзлогдсон ч\nСавар, Хонгор хоёр аварлаа.')
def _():
    B=bg('#c9a03a','#f5e6a8'); h=hills('#7a8a3a',GOLD,50,8); h2=hills('#a8a050','#f5e6a8',140,3); HH=[gallop(c,None,k=.62) for c in('dun','gold','white','bay')]; M_=MI(); r=rn(5); L=sorted([(r.uniform(-100,1900),r.uniform(430,700),r.integers(0,30),r.integers(0,4)) for _ in range(30)],key=lambda q:q[1]); A=[SA(),KH()]; F_=FO(-1); m=Man('mingyan','stand',1.15,front=(.2,.4),rear=(.2,.4),mood=-1); rp=mk('rope',300,120,150,60,lambda c:[c.cord(circ(0,y,66,17),9,IV,True) for y in(-24,0,24)])
    def pic(f,t):
        off=t*620; f.b(B,0,0); strip(f,h2,off*.4,580,.5); strip(f,h,off,770)
        if t<6.4:
            X=2400*ss(5.4,6.4,t)
            for x,y,p,c in L:
                if y>590 and x<0: continue
                run(f,HH[c],x+X+50*sin(t*1.3+p),y,t,.62,p*2)
            dust(f,500+X,790,t,1.8); dust(f,1200+X,790,t+.3,1.8); run(f,M_,700+X,600,t,1.)
        else:
            u=out(6.4,8,t); w=ss(8.6,9.4,t); m.draw(f,1360,600,1.15,t,a=-.0); f.b(rp,1360,570,1.05,a=1-ss(9.2,9.8,t)) if t<9.8 else None; f.b(F_[int(t*60)%30],1680+w*700,590-120*sin(w*pi),.95,w*1.6); [ (dust(f,lerp(-900,x,u)-130,790,t+i,1.),run(f,q,lerp(-900,x,u),590+i*16,t,.98,i*11)) for i,(q,x) in enumerate(zip(A,(380,840)))]
    return pic
@shot('g4','Дараа нь тэр Хүрмэн хааныг зорив.\nЗамд нь галт тэмээ,','шар жигүүрт\nхоёр аварга зөгий тааралдав.')
def _():
    B=bg('#a83a2a','#f0b050'); h=hills('#6a2a24',GOLD,60,6); M_=rider('gold','mingyan',1,sword(160,.4),'sw',UP,sadc=PURP); cm=camel(1.2,-1); wp=wasp(1.3,-1); B2=bg('#3a4a6a','#a8a890',key='g4'); h3=hills('#4a5a4a',YEL,60,6); rn_=mk('rain',30,120,15,60,lambda c:c.cord([(5,-46),(-5,46)],4,'#bfe0ee',tw=False)); fb=flame(cols=(YEL,WHITE,ORNG))
    def pic(f,t):
        w=t>=6.05; f.b(B2 if w else B,0,0); strip(f,h3 if w else h,t*330,770); y=590-130*max(0,sin(t*2.4)); dust(f,330,785,t); run(f,M_,480,y,t,1.05)
        if not w:
            f.b(cm,1370+20*sin(t*2),470+12*sin(t*4),1.2,.03*sin(t*4)); 
            for i in range(9): v=(t*1.1+i/9)%1; f.b(fb,980-v*430,330+v*70+36*sin(i*2.3)*v,.45+.8*v,-pi/2+.3*sin(i),a=min(1,3*(1-v)),sh=.2)
        else:
            for i in range(2): X=lerp(2300,1180+i*420,out(6.1,7.3,t))+60*sin(t*2.2+i*2); Y=300+i*150+50*sin(t*3.1+i); q=.5*sin(t*38+i); f.b(wp[1],X+20,Y-20,1.3,.3+q,a=.8,mul=(.8,.8,.85)); f.b(wp[0],X,Y,1.3,.08*sin(t*3)); f.b(wp[1],X+10,Y-16,1.3,-.1+q,a=.85)
            for i in range(40): v=(t*1.6+i*.137)%1; f.b(rn_,(i*211)%2000-v*60,-60+v*980,.8,a=.7,sh=0)
    return pic
@shot('g5','Хүрмэний хүч сахиусанд нь байв.\nБүсгүй аалз болж түүнийг хулгайлав.','Дараа нь тэр бүсгүй\nшар алчуур болон хувилав.')
def _():
    B=hall('g5','#2a2348','#6a4a3a'); kh=Man('khurmen','stand',2.0,front=(.1,.15),rear=(.1,.15),sleep=True); bd=mk('bed2',1300,260,650,90,lambda c:(c.fill(limb([(-520,0),(520,0)],[46,46]),DRED,GOLD,6,h=16,r=36,tex='silk'),c.fill(np.array([(-600,50),(600,50),(600,130),(-600,130)],float),ORNG,GOLD,6,h=8,r=16),meander(c,-580,590,74,28,DRED,5),c.fill(limb([(-352,-44),(-206,-50)],[38,38]),IV,GOLD,5,h=14,r=30,tex='silk'))); sp_=spider(1.1); am=seal(.6,TURQ,GOLD); g=Man('girl','stand',1.5,front=(1.2,1.8),rear=(.5,1.3)); m=Man('mingyan','stand',1.5,flip=-1,front=(1.2,1.8),rear=(.5,1.3)); sf=mk('scarf',520,220,40,110,lambda c:(c.fill(cr([(0,-40),(120,-70),(260,-30),(420,-60),(440,30),(280,66),(130,24),(10,50)]),YEL,RED,5,h=10,r=22,tex='silk',gloss=.6),[c.cord(spiral(x,-6,22,1.4,x),4,RED) for x in(90,210,340)])); B2=bg('#2f7f8a','#f0d890',key='g5'); sh_=star(110,YEL)
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); f.b(bd,960,700,1.15); kh.draw(f,1000,640,1.75,t,lean=-pi/2,br=1.5); u=ss(.4,2.8,t); v=ss(3.4,5.6,t); y=lerp(-60,520,u)-v*520; x=850; th=mk('silkth',12,900,6,890,lambda c:c.cord([(0,0),(0,-880)],3,IV,tw=False)); f.b(th,x,y-30,1.,sh=.2); f.b(am,x,560 if t<3.4 else y+78,.62); f.b(sp_,x,y,1.1,.06*sin(t*9))
        else:
            f.b(B2,0,0); strip(f,hills('#4a9a6a',GOLD,50,5),0,770); m.draw(f,1330,570,1.5,t,nod=.06); u=ss(7.6,8.6,t); 
            if u<1: g.draw(f,640,570+u*0,1.5*(1-u*.6),t,al=1-u)
            if 7.5<t<9: [f.b(sh_,640+130*cos(i),520+190*sin(i*2),1.5*sin((t-7.5)/1.5*pi),t+i) for i in range(6)]
            if u>0: w=ss(9,10.6,t); f.b(sf,lerp(560,990,w),lerp(520,470,w)+16*sin(t*3)-90*sin(w*pi),lerp(1.1,.5,w),.12*sin(t*2.4),a=u,sy=1+.12*sin(t*4),skew=.15*sin(t*3))
    return pic
# ======================================================================== VIII
card('x8','VIII','Гурван хүү','#2a5a34')
@shot('h1','Аварга Бадмин Улаан заналхийлэв.\nЯвахыг хэн ч зүрхэлсэнгүй.','Шагай наадаж суусан\nгурван настай хүү босов: «Би явна.»')
def _():
    B=bg('#5a8a9a','#e8d8a0'); h=hills('#6a9a4a',GOLD,60,4); h2=hills('#8ab060',IV,140,3); gt=Man('badmin','stand',2.6,flip=-1,front=(1.4,1.7),rear=(.4,1.2),mood=1,tag='gi'); L=[Man(n,'stand',.95,front=(.2,.5),rear=(.2,.5),mood=-1,tag='sad') for n in('sanal','gumbe','folk','mingyan')]; b=Man('boyk','sit',1.0,front=(.7,1.7),rear=(.6,1.6)); b2=Man('boyk','stand',1.15,front=(3.7,3.3),rear=(.3,.8),mood=1); sg=[shagai(c) for c in(IV,'#e8a0a0','#9ad0c0')]; c=cloud('#6a6a80',INK)
    def pic(f,t):
        f.b(B,0,0); drift(f,c,((300,100,1.2,14),(1200,80,1.5,18)),t); strip(f,h2,0,600,.5); u=ss(5.6,6.8,t); gt.draw(f,1500+u*120,560+(1-out(0,1.6,t))*700,2.3,t,a=.1*sin(t*3)); strip(f,h,0,770); [m.draw(f,190+i*170-u*40,660,.95,t+i,nod=.22,lean=-.05) for i,m in enumerate(L)]
        z=back(8.3,8.9,t); X=1010; (b.draw(f,X,745,.85,t,a=.4*max(0,sin(t*4))) if t<8.3 else b2.draw(f,X,lerp(760,680,z),.95,t))
        for i in range(6): v=max(0,sin(t*4+0))*(i==0)*(t<8.3); f.b(sg[i%3],X+80+i*40,795-(i%2)*20-v*90,.55,i+v*4)
    return pic
@shot('h2','Гурван хүү\nгурван хүлгээр мордов.','Тэднийг цангаж унахад өвгөн хүлэг\nхүний хэлээр ярьж, дахин босгов.')
def _():
    B=bg('#2f8fb0','#f0dca0'); h=hills('#7a9a4a',GOLD,50,8); h2=hills('#a8b060',IV,140,3); R=[rider(c,n,child=True,tag='h2') for c,n in(('aranzal','boyk'),('dun','boy2'),('gold','boy3'))]; B2=bg('#e89a4a','#e8c080',key='h2'); d=hills('#c8803a','#8a4a2a',60,6); S=steed('dun',1.35,1,True,neck=.75,legs=(1.25,1.,1.1,1.),sadc=BLUE); S2=steed('dun',1.35,1,True,sadc=BLUE); K_=[Man(n,'stand',.8,sleep=True,front=(.1,.2),rear=(.1,.2)) for n in('boyk','boy2','boy3')]; K2=[Man(n,'stand',.8,flip=-1,front=(3.7,3.3),rear=(2.5,2.9),mood=2,tag='joy') for n in('boyk','boy2','boy3')]
    def pic(f,t):
        if t<6.05: off=t*560; f.b(B,0,0); f.b(sunp(),1600,160,1.,t*.1,d=.2); strip(f,h2,off*.4,600,.5); strip(f,h,off,770); [(dust(f,x-120,785,t+i,.9),run(f,q,x+30*sin(t+i),600+i%2*20,t,.92,i*9)) for i,(q,x) in enumerate(zip(R,(380,900,1430)))]
        else:
            f.b(B2,0,0); f.b(sunp(RED,YEL,120),1500,170,1.4,t*.1,d=.2); strip(f,d,0,770); z=ss(9.,9.9,t); dsteed(f,S if z<.5 else S2,640,lerp(690,560,z),1.35,t*(1+z),nod=.25*(1-ss(8,8.8,t))-.08*ss(8,8.8,t)*sin(t*7)*(z<.5)); w=z>.6; [(K2 if w else K_)[i].draw(f,1080+i*230,(690-abs(sin(t*5+i))*30) if w else 770,.8,t*(1 if w else .3)+i,lean=0 if w else -pi/2*.97) for i in range(3)]
    return pic
@shot('h3','Хошуун Улаан могой болж,\nгучин мянган харуулын дундуур өнгөрөв.','Аваргыг уутанд хийж,\nЖангарт авчирлаа.')
def _():
    B=bg('#1c2a3a','#4a4a5a'); h=hills('#2a3a34',GOLD,40,5); G_=[Man('foe','stand',1.05,flip=fl,front=(.5,.9),rear=(1.2,1.6),rhold=spear(230,150),sleep=sl,tag=f'gd{sl}') for fl,sl in((1,False),(-1,True))]; sn=snake(); ft=fort('#4a4054',ORNG,tag='h3'); B2=bg('#d9903f','#f5dc98',key='h3'); h2=hills('#6a9a4a',GOLD,50,8); R=rider('aranzal','boyk',child=True,tag='h2'); R2=rider('gold','boy3',child=True,tag='h2'); bag=mk('bag',380,420,190,210,lambda c:(c.fill(cr([(-40,-130),(-130,-60),(-160,60),(-110,150),(0,170),(110,150),(160,60),(130,-60),(40,-130)]),'#a8743f',INK,6,h=24,r=60),c.fill(cr([(-40,-128),(-60,-180),(0,-160),(60,-180),(40,-128)]),'#a8743f',INK,5,h=9,r=14),c.cord([(-50,-128),(50,-128)],14,RED),c.fill([circ(-40,0,13),circ(40,0,13)],YEL,INK,4,h=5,r=8),c.fill([circ(-38,2,5),circ(42,2,5)],INK,h=2,r=3),[c.cord([(-62,-26),(-22,-14)],7,INK,tw=False),c.cord([(62,-26),(22,-14)],7,INK,tw=False)],c.cord(cr([(-30,52),(0,40),(30,52)],False),6,INK,tw=False)))
    def pic(f,t):
        if t<6.05: f.b(B,0,0); stars(f,t,9); f.b(ft,1500,760,2.); strip(f,h,0,770); [G_[i%2].draw(f,150+i*215,635-(i%2)*18,1.05,t+i,nod=.15*(i%2)) for i in range(6)]; f.b(sn[int(t*22)%24],lerp(-200,1560,t/6),800,1.)
        else: off=t*520; f.b(B2,0,0); f.b(sunp(),300,170,1.,t*.1,d=.2); strip(f,h2,off,770); X=lerp(-900,0,out(6,7.4,t)); dust(f,300+X,790,t,1.1); run(f,R2,350+X,620,t,.9,9); f.b(bag,960+X,430+16*sin(t*12.5+2),1.05,.09*sin(t*7)); dust(f,840+X,790,t+.4,1.1); run(f,R,980+X,610,t,1.05)
    return pic
# ======================================================================== IX
card('x9','IX','Эзэнгүй орон','#1c1420',RED)
@shot('i1','Нэг өглөө Жангар дуугаа хураав.\nТэгээд юу ч хэлэлгүй явлаа.','Баатрууд нь ч\nар араасаа одов.')
def _():
    B=bg('#6a7a8a','#c8b8a0'); h=hills('#5a7a5a',GREY,60,5); p=palace(.8); J=JA(1); R=[TS(1),GU(-1),SN(1),MI(-1)]; m=Man('khongor','stand',1.05,front=(1.2,1.6),rear=(.3,.9),mood=-1); c=cloud('#9aa0b0','#5a6070')
    def pic(f,t):
        f.b(B,0,0); drift(f,c,((200,110,1.3,12),(1200,80,1.5,16),(1900,200,1.,10)),t); f.b(p,960,770,.86); strip(f,h,0,775); m.draw(f,960,690,.95,t,nod=.1); 
        if t<6.6: x=lerp(1080,2400,ss(1.2,6.6,t)); dust(f,x-120,785,t,.8); run(f,J,x,620,t,.85)
        for i,q in enumerate(R): t1=5.6+i*1.; u=(t-t1)/3.; s=1 if i%2==0 else -1; x=960+s*(100+u*1500); (dust(f,x-s*110,790,t+i,.8,dirn=-s),run(f,q,x,640,t,.8,i*7)) if 0<u<1 else None
    return pic
@shot('i2','Ганц Хонгор л үлдэв.','Шулмасын хаан Шар Гүргүү\nгурван их цэрэг дагуулан ирлээ.')
def _():
    B=bg('#3a1c28','#a8482a'); h=hills('#2a1a20','#a8482a',50,5); h2=hills('#3a2028','#c8562f',140,3); k=Man('khongor','stand',1.35,front=(.4,1.1),rear=(1.2,1.6),rhold=spear(300,170),mood=1,tag='i2'); s=Man('shar','stand',2.2,flip=-1,front=(1.4,1.7),rear=(.4,1.2),mood=1); G_=[Man('foe','stand',.7,flip=-1,front=(.5,1.),rear=(1.2,1.6),rhold=spear(240,150),tag='ar'),Man('foe','stand',.7,flip=-1,front=(3.7,3.3),rear=(.6,1.),hold=sword(130,-.3),tag='ar2')]; c=cloud('#4a2a38',INK); fl=[mk(f'flg{i}',260,420,220,400,lambda c:(c.cord([(0,0),(0,-380)],8,BRWN,tw=False),banner(c,-370,('#1c1a22','dots'),i*.52)),1.) for i in range(12)]
    def pic(f,t):
        f.b(B,0,0); drift(f,c,((100,90,1.6,24),(1000,60,1.8,30),(1800,120,1.5,20)),t); strip(f,h2,0,640,.6); u=out(5.4,8.4,t); s.draw(f,lerp(2500,1560,u),560,2.,t,a=.1*sin(t*3)); strip(f,h,0,780)
        for r_ in range(3):
            [f.b(fl[int(t*14+i*3)%12],lerp(2300,1065,u)+i*330+r_*90,600+r_*40,.8) for i in range(4)] if r_==0 else None
            for i in range(9): G_[(i+r_)%2].draw(f,lerp(2300,980,u)+i*125+r_*52,690+r_*42+8*abs(sin(t*6+i)),.7,t+i)
        k.draw(f,330,590,1.35,t)
    return pic
@shot('i3','Хонгор хоёр долоо хоног\nганцаараа харваж тулалдав.','Арван дөрвөн мянган шархтай ч\nтэр инээсээр босов.')
def _():
    B=bg('#5a1c20','#d9642a'); h=hills('#2a1418',ORNG,50,5); k=Man('khongor','stand',1.6,front=(1.45,1.5),rear=(1.5,1.55),hold=bow(120,34),mood=1,tag='bw'); k1=Man('khongor','stand',1.6,front=(1.45,1.5),rear=(1.5,1.55),hold=bow(120,0,arrow=False),mood=1,tag='bw0'); k2=Man('khongor','stand',1.7,front=(3.7,3.35),rear=(-2.6,-2.9),tag='lau',mood=-1); k3=Man('khongor','stand',1.7,front=(3.7,3.35),rear=(-2.6,-2.9),tag='lau',mood=2); ar=arrowp(1.); a2=arrowp(1.,INK,l=120); G_=Man('foe','stand',.75,flip=-1,front=(3.7,3.3),rear=(.6,1.),hold=sword(130,-.3),tag='ar2')
    def pic(f,t):
        f.cam=(f.cam[0]+shake(t,8.2,16,1.),f.cam[1],f.cam[2]); f.b(B,0,0); f.b(sunp(RED,ORNG,110),960,210,1.5,t*.1,d=.2); strip(f,h,0,780)
        if t<6:
            c=(t*1.6)%1; (k if c>.35 else k1).draw(f,360,560,1.6,t)
            for i in range(9): x=1150+(i%5)*170+(i//5)*70; p=(t*.5+i*.31)%1; dn=ss(.55,.75,p); G_.draw(f,x+lerp(300,-60,min(p/.55,1)),690+(i//5)*46,.75,t+i,lean=1.4*dn,al=1-ss(.85,1,p))
            for i in range(5): v=(t*1.6+i*.2)%1; f.b(ar,520+v*1500,440+v*v*170+i*9,1.,.12+v*.2)
        else:
            z=ss(6.2,7,t)-ss(7.4,8.2,t); y=560+z*150; (k2 if t<8.4 else k3).draw(f,960,y,1.7,t,lean=.3*z,nod=-.18*ss(8.2,8.8,t)+.05*sin(t*14)*(t>8.4),a=.08*sin(t*7)*(t>8.4),r=.08*sin(t*7)*(t>8.4))
            r=rn(3)
            for i in range(13): a=r.uniform(-.7,.7)+(pi if i%2 else 0); ox,oy=r.uniform(-50,50),r.uniform(-150,190); q=clamp((t-5.9-i*.06)/.2,0,1); f.b(a2,960+ox*(1)+cos(a+pi)*(110+900*(1-q))+.3*z*(-oy),y+oy+sin(a+pi)*110,.8,a+.3*z,a=float(q>0))
    return pic
@shot('i4','Эцэст нь түүнийг гинжилж,\nдоод ертөнцөд хаяв.','Бумбын орныг шатааж,\nард түмнийг нь туун одов.')
def _():
    B=bg('#2a1a30','#08060e',y0=0,y1=700); k=Man('khongor','stand',1.25,front=(3.6,3.3),rear=(-2.6,-2.9),sleep=True,tag='fall'); ch=mk('chainv',60,900,30,890,lambda c:[c.cord(circ(0,-y,11 if i%2 else 7,20),8,'#7a828f',True,gloss=1.) for i,y in enumerate(range(20,880,31))]); rk=mk('rockw',520,1900,20,950,lambda c:(c.fill(cr([(-60,-960),(300,-960),(250,-700),(330,-450),(240,-200),(340,60),(250,300),(330,560),(260,960),(-60,960)]),'#3a2a44','#8a5a9a',7,h=18,r=50),[c.cord(spiral(120,y,54,1.5,y),6,'#8a5a9a') for y in range(-840,900,260)])); rk2=mk('rockw2',520,1900,500,950,lambda c:(c.fill(-cr([(-60,-960),(300,-960),(250,-700),(330,-450),(240,-200),(340,60),(250,300),(330,560),(260,960),(-60,960)]),'#3a2a44','#8a5a9a',7,h=18,r=50),[c.cord(spiral(-120,y,54,1.5,y),6,'#8a5a9a') for y in range(-840,900,260)]),flip=1,seed=2); B2=bg('#1c0f18','#b5401f',key='i4'); p=palace(.8,('#3a2028',ORNG,'#2a1a20','#4a3038'),'burn',5,True); h=hills('#1a0f14','#b5401f',50,5); L=[Man(n,'stand',.72,front=(.3,.6),rear=(.3,.6),mood=-1,tag='go') for n in('folk','folkw','elder','boy','crone','girl')]; e=steed('dun',.6,1,False)
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); y=(t*520)%900; [ (f.b(r,x,425-y+j*900-450,1.,d=1.1)) for j in range(3) for r,x in((rk,-60),(rk2,1980))]; yy=lerp(200,520,ss(0,5,t)); f.b(ch,850,yy-60,1.,.10+.05*sin(t*2)); f.b(ch,1070,yy-60,1.,-.10+.05*sin(t*2)); k.draw(f,960,yy+20*sin(t*1.5),1.35*(1-.25*ss(3,6,t)),t,lean=.18*sin(t*1.4))
        else:
            f.b(B2,0,0); f.b(p,1180,780,.9); [fire(f,900+i*105,(770,650,540,560,640,760)[i],1.2,t,i) for i in range(6)]; strip(f,h,0,775); [m.draw(f,(1500 if 0 else 1180)-(t-6)*95+i*150-200,700+(i%2)*26-4*abs(sin(t*4+i)),.72*(.75 if i==3 else 1),t+i,nod=.25,lean=-.08*(1)) for i,m in enumerate(LL)]
            for i in range(12): v=(t*.4+i/12)%1; f.b(star(8,ORNG),850+(i*97)%720+30*sin(t*2+i),760-v*700,1.,t,a=1-v,sh=0)
    LL=[Man(n,'stand',.72,flip=-1,front=(.3,.6),rear=(.3,.6),mood=-1,tag='go') for n in('folk','folkw','elder','boy','crone','girl')]; return pic
@shot('i5','Алс газар Жангар гэр бүлтэй болж,\nхүү Шовшуур нь төрөв.','Нэг өдөр хүү нь\nБумбын орны тамгатай хөх сум авчрав.')
def _():
    B=bg('#4a9ac0','#e8e0b8'); w=waves('#2f8fae','#a8e6e0',IV,rows=3); h=hills('#7ab068',GOLD,50,4); tw=palace(.6,(IV,GOLD,GREY,WHITE),'wt',4); j=Man('jangar','stand',1.4,mood=4,front=(.4,1.2),rear=(.4,1.2)); wf=Man('gerenzel','stand',1.25,flip=-1,front=(.5,1.3),tag='wf') if 0 else Man('wife2','stand',1.25,mood=4,flip=-1,front=(.5,1.3)); b=Man('boy2','stand',1.0,flip=-1,front=(1.4,1.7),rear=(1.2,1.6),mood=2); ar=arrowp(1.5,BLUE,'#2f5fa8',190,True); gl=star(140,YEL)
    def pic(f,t):
        f.b(B,0,0); f.b(sunp(GOLD,YEL,60),400,150,1.,t*.1,d=.2); strip(f,w,t*30,520,.6); f.b(tw,1520,690,.8,d=.8); strip(f,h,0,765); j.draw(f,620,570,1.4,t,nod=.1*(t>8)); wf.draw(f,880,585,1.25,t); u=out(5.6,7.2,t); X=lerp(1080,1010,0) if t<5.4 else lerp(1080,1100,u); b.draw(f,X,680-abs(sin(t*4))*(26 if t<5 else 0),.9,t)
        v=back(7.2,8.,t)
        if t>7.2: f.b(gl,1190,350,2.*v,t*.2,a=.6,sh=0); f.b(ar,1190-150*v,360+6*sin(t*2),1.5*max(v,.01),-.06)
    return pic
@shot('i6','Жангар бүгдийг санав.','Буцаж ирэхэд нь ордны оронд\nзэрлэг өвс ургасан байв.')
def _():
    B=bg('#22305a','#8a5a7a'); j=Man('jangar','ride',2.8,front=(.2,.5),rear=(.2,.5),mood=-1); bb=[palace(.32),Man('khongor','ride',.75),Man('tseej','ride',.75),steed('grey',.55,1),Man('savar','ride',.75)]; B2=bg('#7a8088','#c0b090',key='i6'); h=hills('#7a7a50','#c0b090',50,5); gr=mk('grass',120,190,60,180,lambda c:c.fill([limb([(x*.4,0),(x*.8,-70),(x*1.5,-120-abs(x))],[6,5,1]) for x in(-30,-14,0,16,32)],'#8a8a48','#4a4a28',3,h=5,r=6)); J=steed('aranzal',1.,1); m=Man('jangar','stand',1.2,front=(.2,.4),rear=(.2,.4),mood=-1); rn2=mk('ruin',500,200,250,160,lambda c:(c.fill(np.array([(-200,0),(-190,-60),(-120,-70),(-110,-20),(20,-26),(30,-90),(80,-80),(90,0)],float),'#8a4a40',GOLD,5,h=9,r=14),c.fill(np.array([(120,0),(130,-40),(200,-30),(210,0)],float),'#4a8a88',GOLD,4,h=7,r=10))); bub=mk('mem',340,300,170,150,lambda c:c.fill(circ(0,0,140,120),'#f0dfb8',GOLD,6,h=8,r=26))
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); j.draw(f,960,880,2.8,t,nod=-.03)
            for i,(x,y) in enumerate(((320,250),(560,520) if 0 else (300,600),(1600,240),(1620,600),(1330,130) if 0 else (960,-300))):
                if i==4: continue
                u=back(.6+i*.7,1.2+i*.7,t)
                if u>.02: y+=10*sin(t*1.3+i); f.b(bub,x,y,1.25*u); (f.b(bb[0],x,y+92,.3*u) if i==0 else dsteed(f,bb[3],x-14,y+4,.6*u,t) if i==3 else bb[i].draw(f,x,y+84,.85*u,t))
        else:
            f.b(B2,0,0); strip(f,h,0,760); f.b(rn2,1250,770,1.2); r=rn(6); [f.b(gr,60+i*76,792+r.uniform(-20,26),r.uniform(.7,1.15),.10*sin(t*1.4+i*.6),skew=.1*sin(t*1.4+i*.6)) for i in range(26)]; X=lerp(-300,330,out(6,8,t)); dsteed(f,J,X,610,1.,t,nod=.25*ss(8,9,t)); m.draw(f,X+330,630,1.2,t,nod=.2*ss(8.4,9.4,t))
    return pic
@shot('i7','Тэр Хонгорыг хайж\nдоод ертөнцөд буув.','Гуяа хугалаад хэвтэхдээ\nхулгана навчаар эдгэрэхийг харав.')
def _():
    B=bg('#241a3a','#0c0a18'); h=hills('#2a2038','#7a5a9a',60,5); j=Man('jangar','stand',1.2,front=(3.5,3.25),rear=(.3,.8)); rp=mk('ropev',30,1000,15,990,lambda c:c.cord([(0,0),(0,-980)],10,IV)); mg=mangas(.9,3,'#4a2a5a','u'); j2=Man('jangar','stand',1.25,front=(.4,1.1),rear=(.4,1.1),mood=-1); ms=mouse(1.1,-1); lf=leaf(); tr=tree('#3f9a5a',YEL,k=1.); st=star(120,YEL)
    def pic(f,t):
        f.b(B,0,0)
        if t<6.05: f.b(mg,480,820,.9,.03*sin(t*2),a=ss(1.5,3,t)); f.b(mg,1500,840,1.,.03*sin(t*2+2),a=ss(2.2,3.6,t)); y=lerp(-200,560,ss(0,5.4,t)); f.b(rp,906,y-190,1.,.03*sin(t*1.6)); j.draw(f,960,y,1.2,t,lean=.05*sin(t*1.6)); strip(f,h,0,800)
        else:
            f.b(st,1500,400,3.4,t*.1,a=.25,sh=0); f.b(tr,1500,780,1.25,.012*sin(t)); strip(f,h,0,770); j2.draw(f,700,745,1.25,t,lean=-1.22,nod=.9); x=lerp(1700,1010,out(6.2,8.2,t)); hop=abs(sin(t*9))*10*(t<8.2); f.b(ms,x,745-hop,.95); f.b(ms,x+190,765-abs(sin(t*9+1))*10*(t<8.6),.8); f.b(lf,x-120,725-hop,.9,.4); 
            for i in range(6): v=(t*.25+i/6)%1; f.b(lf,1300+i*70+40*sin(t+i),380+v*360,.6,t+i,a=min(1,4*(1-v)))
            f.b(st,lerp(880,900,1),730,1.2*back(9.2,9.9,t),t*.4,a=.6*(t>9.2),sh=0)
    return pic
@shot('i8','Тэр навчаар\nХонгорыг яснаас нь амилуулав.','Шовшуур Шар Гүргүүг дарснаар\nБумбын орон дахин мандлаа.')
def _():
    B=bg('#1f2a4a','#4a3a6a'); h=hills('#2f3a4a',TURQ,50,5); bn=mk('bones',620,200,310,100,lambda c:([c.fill([limb([(x,y),(x+l*cos(a),y+l*sin(a))],[8,8]),circ(x,y-6,11),circ(x,y+7,11),circ(x+l*cos(a),y+l*sin(a)-6,11),circ(x+l*cos(a),y+l*sin(a)+7,11)],IV,INK,3.4,h=8,r=10) for x,y,l,a in((-240,30,90,.1),(-110,50,100,-.2),(40,40,90,.15),(170,20,80,-.3),(-60,0,70,.5))],c.fill(cr([(-190,-50),(-140,-62),(-100,-40),(-104,-8),(-130,8),(-176,4),(-196,-20)]),IV,INK,3.6,h=11,r=18),[c.fill(circ(x,-26,8),INK,h=0,r=3) for x in(-164,-134)])); j=Man('jangar','stand',1.4,mood=4,front=(1.2,1.6),rear=(.4,1.2)); k=Man('khongor','stand',1.5,flip=-1,front=(1.2,1.6),rear=(.4,1.2),mood=2,tag='rv'); lf=leaf(); st=star(140,YEL); B2=bg('#2f9fc0','#f5e0a0',key='i8'); h2=hills('#5aa850',GOLD,60,5); S=rider('white','boy2',1,sword(150,.4),'sh',UP,child=True); sg=Man('shar','stand',1.5,flip=-1,front=(.5,1.2),mood=-1); p=rev(palace(.85),'up',2.6); fl=[flower(c) for c in(RED,YEL,PINK,IV)]
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); strip(f,h,0,770); j.draw(f,520,570,1.4,t,a=.15*sin(t*2)); u=ss(2.6,3.6,t); v=clamp((t-.8)/1.6,0,1); f.b(lf,lerp(690,1080,v),lerp(500,690,v)-150*sin(v*pi),1.1,v*5+t*.4,a=1-ss(2.6,3,t)); f.b(st,1120,560,3.*sin(clamp((t-2.3)/2.2,0,1)*pi),t*.4,a=.7,sh=0); f.b(bn,1120,750,1.,a=1-u); k.draw(f,1120,lerp(640,560,u),1.5,t,al=u)
        else:
            f.b(B2,0,0); f.b(sunp(),1600,170,1.2,t*.1,d=.2); sew(f,p,1180,790,t,8.,k=.8); strip(f,h2,0,775); w=ss(7.4,8.2,t); x=lerp(-300,620,out(6,7.8,t)); sg.draw(f,960+w*520,600+w*120,1.5,t,lean=1.45*w,al=1-ss(8.6,9.2,t)); dust(f,x-120,790,t,1.,a=.9*(t<8.4)); run(f,S,x,610,min(t,99),1.); meadow(f,0,20,t,lambda x:790,t0=8.6)
    return pic
# ======================================================================== X
card('x10','X','Догшин Хар Киннис','#3a1a14',ORNG)
@shot('j1','Хар Киннис хааны баатар Хонгорыг ялж,\nморины сүүлнээс уяж чирэв.','Үүнийг харсан хоньчин хүү\nЖангарын ордон руу гүйлээ.')
def _():
    B=bg('#9a5a3a','#e8c08a'); h=hills('#6a4a34',GOLD,50,8); h2=hills('#b5744a','#e8c08a',140,3); F_=rider('black','foe',1,None,'dr',sadc=DRED); k=Man('khongor','stand',.95,front=(3.4,3.2),rear=(2.9,3.1),sleep=True,tag='dg'); rp=mk('rph',420,40,10,20,lambda c:c.cord([(0,0),(400,0)],8,IV)); b=Man('boy','stand',.95,front=(1.3,2.0),rear=(-1.,-.2),mood=3); sp=mk('sheep',160,120,80,60,lambda c:([c.fill(limb([(x,20),(x,50)],[6,5]),INK,h=4,r=4) for x in(-30,-12,16,32)],c.fill([circ(-26,0,24),circ(0,-12,27),circ(28,0,24),circ(0,10,26)],WHITE,GREY,4,h=12,r=20),c.fill(cr([(38,-26),(64,-18),(62,2),(42,4)]),INK,h=6,r=9),c.cord(spiral(0,-2,13,1.3),3,GREY)))
    def pic(f,t):
        off=t*470; f.b(B,0,0); strip(f,h2,off*.35,600,.5); strip(f,h,off,770); u=ss(5.5,6.8,t); X=u*2300; 
        if t<7: y=745+9*sin(t*17); k.draw(f,500+X,y,.95,t,lean=pi/2+.04*sin(t*15),br=0); f.b(rp,640+X,y-10,1.,-.28); dust(f,560+X,790,t,1.3); run(f,F_,1240+X,590,t,1.02); 
        for i in range(4): f.b(sp,((300+i*170-off*1.)%3000)-300,762+i%2*20,.9)
        if t>5.8: v=out(5.8,7.6,t); x=lerp(-200,860,v); b.draw(f,x,665-abs(sin(t*9))*34,.95,t,lean=.16,a=.5*sin(t*9),r=-.9*sin(t*9),br=0); dust(f,x-60,790,t,.7)
    return pic
@shot('j2','Зургаан мянган арван хоёр баатар\nмордов.','Тулаан дөрвөн сар үргэлжлэв.')
def _():
    B=bg('#c8502f','#f5c870'); h=hills('#7a2a20',GOLD,50,8); h2=hills('#a83f2a','#f5c870',150,3); A=[JS(),SA(),SN(),GU(),KH() if 0 else MI(),TS()]; F_=FO(-1); K_=rider('green','kinnis',-1,sword(150,.4),'fk',UP,sadc=INK); c=cloud(IV,RED); sm=moonp(60); sp=star(130,YEL)
    def pic(f,t):
        off=min(t,6)*620+max(0,t-6)*60; f.b(B,0,0); w=ss(5.8,6.4,t); 
        if w<1: f.b(sunp(RED,YEL,120),960,230,1.5,t*.1,d=.1)
        if t>6: v=(t-6)*4.2; [f.b(q,960+700*cos(v+o),470+360*sin(v+o),1.,d=.2) for q,o in((sunp(RED,YEL,70),0),(sm,pi))]
        strip(f,h2,off*.4,610,.5); strip(f,h,off,775); P=((330,470,.62),(760,450,.62),(1180,470,.62),(240,610,.85),(1100,600,.85),(690,620,1.))
        for i,(x,y,k) in enumerate(P): q=A[(5,4,3,2,1,0)[i]]; X=x+30*sin(t*1.3+i)-w*(260 if x>600 else 120); X=min(X,820) if t>6.4 else X; dust(f,X-110*k,y+190*k,t+i*.3,k); run(f,q,X,y,t,k,i*8)
        for i,(x,y,k,q) in enumerate(((1330,450,.62,F_),(1650,470,.62,F_),(1250,600,.85,F_),(1640,610,.95,K_))): 
            X=lerp(2600,x,out(5.9,7.2,t))+40*sin(t*3+i); (dust(f,X+110*k,y+190*k,t+i*.4,k,dirn=1),run(f,q,X,y,t,k,i*8)) if t>5.9 else None
        for i in range(5): z=((t*1.3+i*.4)%2)/.5; f.b(sp,900+(i*131)%360,420+(i*97)%220,1.1*sin(z*pi),i) if 0<z<1 and t>7.2 else None
    return pic
@shot('j3','Жангарын зандан жад хугарав.','Тэр хүү болон хувилж,\nжадаа дархан Хөхөөр засуулав.')
def _():
    B=bg('#5a2030','#d9803f'); a_,b_=spearp(1.7,560,1),spearp(1.7,560,2); full=spearp(1.7,560); st=star(150,YEL); B2=bg('#2a1a1c','#7a3a20',key='j3'); sm=Man('folk','stand',1.5,front=(2.2,2.6),rear=(.7,1.4),hold=mk_hammer,tag='smith'); b=Man('boyj','stand',1.0,flip=-1,front=(1.,1.6),rear=(1.,1.6)); an=mk('anvil',340,220,170,120,lambda c:(c.fill(cr([(-150,-60),(110,-62),(150,-40),(70,-10),(50,40),(80,80),(-80,80),(-50,40),(-70,-10)]),'#5a6270',INK,6,h=16,r=26,tex='silk',gloss=.9))); fl=mk('forge',460,420,230,380,lambda c:(c.fill(np.array([(-200,0),(-190,-300),(190,-300),(200,0)],float),'#7a4a3a',GOLD,6,h=14,r=30),c.fill(cr([(-120,-6),(-110,-170),(0,-220),(110,-170),(120,-6)]),'#1a0c0c',ORNG,6,h=0,r=6)))
    def pic(f,t):
        if t<6.05:
            u=ss(2.2,2.5,t); f.cam=(f.cam[0]+shake(t,2.25,22),f.cam[1],f.cam[2]); f.b(B,0,0); f.b(sunp(ORNG,YEL,120),960,360,1.7,t*.1,a=.9,d=.4)
            if t<2.3: f.b(full,-60+ss(0,2.2,t)*180,470,1.7,-.08)
            else: v=(t-2.3); f.b(a_,120-v*14,470+v*v*9,1.7,-.08+.05*v); f.b(b_,120+v*22,470+v*v*11,1.7,-.08-.045*v); f.b(st,600,420,2.4*max(0,1-v*1.4),v*2)
        else:
            f.b(B2,0,0); f.b(fl,1480,760,1.35); fire(f,1480,745,1.15,t); f.b(an,900,720,1.2); c=(t*1.7)%1; hit=exp(-((c-.5)/.09)**2); f.b(full,560,642,.62,0.,mul=(1.,1.-.3*hit,1.-.5*hit)) ; f.b(st,905,640,.75*hit,t*3); [f.b(star(8,YEL),905+cos(i)*(30+260*((c-.5)%1)),640+sin(i*1.7)*120*((c-.5)%1)-40,1.,t,a=max(0,1-((c-.5)%1)*1.6),sh=0) for i in range(8)]
            sm.draw(f,640 if 0 else 1190,560,1.4,t) if 0 else sm.draw(f,640,540,1.4,t,a=.9*(1-ss(.3,.5,c)+ss(.55,1.,c))*(-1)+.35); b.draw(f,1190,670,1.,t,a=.1*sin(t*3))
    return pic
def mk_hammer(c): c.cord([(0,40),(0,-90)],9,BRWN,tw=False); c.fill(np.array([(-40,-118),(40,-118),(40,-74),(-40,-74)],float),'#7a828f',INK,4,h=10,r=14,tex='silk',gloss=1.)
@shot('j4','Хонгор хаана байна?\nАрслан, бүргэд хоёр «үгүй» гэв.','Тэр аварга цурхайн\nгэдсэнд байжээ.')
def _():
    B=bg('#5a8a9a','#e8d090'); h=hills('#8a8a48',GOLD,60,5); li=lion(1.25); eg=eagle(1.2,-1); j=Man('jangar','stand',1.35,front=(1.2,1.7),rear=(.4,1.2)); B2=bg('#e08a5a','#f3d9a0',key='j4s'); w=waves('#1b6f94','#7fd0dc',IV,rows=3); sand=hills('#d9b06a',GOLD,34,9); pk=[pike(1.35,1,o) for o in(0,1)]; k=Man('khongor','stand',1.0,flip=1,front=(3.7,3.3),rear=(.4,.9),tag='pk'); j2=Man('jangar','stand',1.15,flip=-1,front=(1.9,2.4),rear=(.4,1.2),tag='sh')
    def pic(f,t):
        if t<6.05: f.b(B,0,0); strip(f,h,0,770); j.draw(f,330,580,1.35,t); f.b(li,960,640,1.25,.05*sin(t*7)*(1.<t<3)); dswan(f,eg,1540,270+18*sin(t*2),1.2,t,-1,rot=.12*sin(t*7)*(2.6<t<4.6))
        else:   # the pike lies on the shore; its mouth opens and Khongor jumps out onto the sand
            f.b(B2,0,0); [strip(f,w,t*(26+i*18)*(1 if i%2 else -1),430+i*62+6*sin(t*1.3+i)) for i in range(2)]; strip(f,sand,300,650)
            u=ss(8.4,9.,t); v=ss(8.9,10.2,t); x,y=625,690; j2.draw(f,1700,600,1.15,t)
            if 0<v<1: k.draw(f,lerp(x+400,1310,v**.6),lerp(y+30,612,v)-150*sin(pi*v**1.7),lerp(.5,1.1,v),t,lean=lerp(1.4,0,v),al=ss(0,.12,v))
            f.b(pk[1 if u>.5 else 0],x,y,1.35,.035*sin(t*2.6)*(1-v)+.05*exp(-((t-9.)/.15)**2))
            if v>=1: k.draw(f,1310,612,1.1,t)
    return pic
@shot('j5','Рашаан билгийн хур орж,\nунасан баатрууд босов.','Энгийн ардыг өршөөж,\nмянган нэгэн жил үнэнч байхыг тангараглуулав.')
def _():
    B=bg('#4a7a9a','#d9d8a8'); h=hills('#6a9a5a',GOLD,50,5); L=[Man(n,'stand',1.15,mood=4,flip=fl,front=(.9,1.7),rear=(.4,1.2),tag='ri') for n,fl in(('savar',1),('sanal',1),('tseej',-1),('gumbe',-1))]; D=drop(); c=cloud('#d8e4ee',BLUE); B2=hall('j5','#2a5a6a','#d9a44c'); th=throne(1.2); j=Man('jangar','sit',1.2,mood=4,front=(.9,2.),rear=(.4,1.2),hold=cup,tag='cup'); e=Man('kinnis','sit',1.35,front=(.9,2.),rear=(.6,1.7),mood=-.5,tag='pe'); k=Man('khongor','sit',1.35,mood=4,flip=-1,front=(.9,2.),rear=(.5,1.5),hold=cup,tag='cup'); se=seal(1.); rb=mk('rainb',1700,760,850,740,lambda c:[c.cord(circ(0,0,800-i*30,680-i*30,None,pi,2*pi) if 0 else circ(0,0,800-i*30,680-i*30,pi,2*pi),26,q) for i,q in enumerate((RED,ORNG,YEL,GREEN,BLUE,PURP))]); rb_=rev(rb,'x',1.6)
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); sew(f,rb_,960,800,t,2.8,a=.9); drift(f,c,((100,90,1.6,20),(700,60,1.8,24),(1300,100,1.6,18),(1900,70,1.7,22)),t); strip(f,h,0,775)
            for i,m in enumerate(L): u=back(1.8+i*.4,2.6+i*.4,t); m.draw(f,370+i*390,lerp(750,610,u),1.15,t+i,lean=(-1 if i<2 else 1)*pi/2*.95*(1-u))
            for i in range(34): w=(t*.9+i*.137)%1; f.b(D,(i*211)%1950,150+w*660,.5,a=min(1,6*w,5*(1-w)),sh=.2)
        else: f.b(B2,0,0); f.b(th,960,680,1.2); j.draw(f,960,622,1.2,t,a=.2*max(0,sin(t*2))); e.draw(f,450,690,1.35,t,lean=.10); k.draw(f,1480,690,1.35,t,a=.2*max(0,sin(t*2+1))); pop(f,se,700,330,t,7.2,1.35,.45,lift=1.5)
    return pic
# ======================================================================== XI
card('x11','XI','Энэ тууль юуны тухай вэ?','#4a2a5a')
@shot('k1','Нүүдэлчид үхэл ч, өлсгөлөн ч үгүй\nорныг мөрөөддөг байв.','Бумбын орон газрын зураг дээр үгүй.\nГэвч туульд үүрд амьд.')
def _():
    B=bg('#8a94b0','#d8d0c8'); h=hills('#c8c4c0','#6a7090',60,8); h2=hills('#a8aac0',IV,140,3); cm=mk('cart',420,320,210,230,lambda c:(c.fill(np.array([(-150,-20),(150,-20),(140,16),(-140,16)],float),BRWN,GOLD,5,h=8,r=12),c.fill(cr([(-120,-24),(-110,-110),(0,-160),(110,-110),(120,-24)]),IV,RED,5,h=14,r=30),[c.cord(spiral(s*50,-84,18,1.3,0,s),4,RED) for s in(-1,1)])); wh=mk('whl',170,170,85,85,lambda c:(c.cord(circ(0,0,62),14,BRWN,True),[c.cord([(62*cos(a),62*sin(a)),(-62*cos(a),-62*sin(a))],7,BRWN,tw=False) for a in np.arange(0,3.1,.785)],c.fill(circ(0,0,13),GOLD,INK,3,h=6,r=9))); S=steed('bay',.95,1,False); F_=[Man(n,'stand',.95,front=(.4,1.1),rear=(.4,1.),mood=-1,tag='wk') for n in('folkw','folk','boy')]; sn=mk('snowf',30,30,15,15,lambda c:c.fill(circ(0,0,7),WHITE,h=4,r=6)); vis=mk('vis',900,640,450,320,lambda c:c.fill([circ(0,0,360,230),circ(-240,60,150,120),circ(240,60,150,120)],'#f6e2a0',GOLD,8,h=10,r=40)); p=palace(.45); tr=tree(k=.6); mt=mountain(420,380,'#7a94b8',IV,k=.7)
    def pic(f,t):
        off=t*70; f.b(B,0,0); strip(f,h2,off*.4,600,.5); u=back(5.6,6.8,t)
        if t>5.6: f.b(vis,1180,290,1.05*max(u,.01)); f.b(mt,1330,430,.62*u); f.b(p,1130,440,.42*u); f.b(tr,930,430,.5*u); f.b(sunp(k=.4),1420,170,.42*u,t*.2)
        strip(f,h,off,775); f.b(cm,560,650,1.25,.012*sin(t*3)); [f.b(wh,560+s*105,720,1.05,t*.9) for s in(-1,1)]; dsteed(f,S,980,610,.95,t,nod=.12+.04*sin(t*3),rot=.008*sin(t*4)); [m.draw(f,(1260,1420,1560)[i],665-3*abs(sin(t*3+i)),.95*(.72 if i==2 else 1),t+i,nod=.14-.3*ss(6,7,t),lean=.05) for i,m in enumerate(F_)]
        for i in range(46): w=(t*.22+i*.137)%1; f.b(sn,((i*173)%2000-w*160+20*sin(t+i)),-20+w*880,.6+.5*(i%3)/2,a=.95*(1-.6*ss(6,8,t)),sh=.2)
    return pic
@shot('k2','Жангар ганцаараа ялах нь ховор.','Хүч нь нөхөрлөлдөө:\nнэг нь унахад нөгөө нь ирдэг.')
def _():
    B=bg('#1f3f6a','#5a7aa8',lambda c:c.cord(circ(960,430,590,330),10,GOLD,True),key='k2'); N=('khongor','tseej','savar','sanal','mingyan','gumbe'); M=[Man(n,'stand',.9,flip=1 if i in(0,1,2) else -1,front=(1.35,1.45),rear=(1.35,1.45),tag='ar') for i,n in enumerate(N)]; j=Man('jangar','stand',1.35,front=(.5,1.2),rear=(.5,1.2)); k=knot(1.,GOLD,11); arr_=[arrowp(1.2,c) for c in(RED,BLUE,GREEN,YEL,PINK)]
    def pic(f,t):
        f.b(B,0,0); g=ss(1.,2.6,t); f.b(k,960,400,2.,t*.05,a=.5*ss(6,7,t)); P=[]
        for i in range(6): a=(-300,-540,-780,300,540,780)[i]; r=lerp(2.6,1.,out(5.6+i*.18,6.7+i*.18,t)); P.append((610-abs(a)*.10,960+a*r,i))
        j.draw(f,960,560,1.35,t,nod=.1*(1-ss(6,7,t)))
        for y,x,i in sorted(P): M[i].draw(f,x,y+40,.9,t+i,a=.05*sin(t*2+i))
    return pic
@shot('k3','Дайсныг алснаар биш, ширээндээ\nсуулгаснаар төгсдөг бүлэг олон.','Хацар дээрх тамга,\nмянган нэгэн жилийн тангараг.')
def _():
    B=bg('#a8322a','#d9763a',lambda c:(c.fill(circ(960,560,620,250),'#e8b860',GOLD,9,h=8,r=30,tex='silk'),c.cord(circ(960,560,540,205),6,RED,True)),key='k3'); A=[Man(n,'sit',1.05,flip=fl,front=(.9,2.1),rear=(.5,1.5),hold=cup,tag='cup') for n,fl in(('jangar',1),('khongor',1),('foekhan',-1),('foe',-1))]; hf=Man('foekhan','stand',5.7,front=None,rear=None).o['head']; se=seal(1.); vs=mk('vessel',300,300,150,250,lambda c:(c.fill(cr([(-46,-190),(46,-190),(40,-140),(110,-70),(80,10),(-80,10),(-110,-70),(-40,-140)]),TURQ,GOLD,6,h=20,r=44,tex='silk',gloss=.7),c.cord(spiral(0,-66,40,1.6),6,GOLD)))
    def pic(f,t):
        if t<6.05: f.b(B,0,0); [m.draw(f,x,y,k,t+i,a=.3*max(0,sin(t*2+i*1.5))) for i,(m,x,y,k) in enumerate(zip(A,(690,430,1230,1490),(400,560,400,560),(1.05,1.25,1.05,1.25)))]; f.b(vs,960,640,1.)
        else: f.b(B2,0,0); f.b(hf,900,735,5.7,.01*sin(t)); u=(t-7.2)/.35; q=clamp(u,0,1); f.cam=(f.cam[0]+shake(t,7.55,14),f.cam[1],f.cam[2]); f.b(se,1065 if 0 else 1100,575,lerp(3.,.82,q),lerp(.5,-.12,q),a=min(1,max(u*3,0)),lift=lerp(6,.6,q))
    B2=bg('#2a3a5a','#6a5a7a',key='k3b'); return pic
@shot('k4','Хамгийн том аюул гаднаас ирдэггүй.','Жангарыг явахад Бумбын орон сүйрэв.\nЭзэнгүй орон тогтдоггүй.')
def _():
    B=bg('#4a5a78','#a89a90'); h=hills('#4a5a50',GREY,50,5); p=palace(.95); th=throne(1.5); B2=hall('k4','#3a3a50','#7a6a5a'); w=rev(p,'y',1.)
    def pic(f,t):
        if t<6.05: f.b(B2,0,0); f.b(th,960,690,1.6); [f.b(leaf(1.,'#b5763a'),(200+i*260+90*sin(t*.8+i)),-60+((t*.16+i*.21)%1)*900,1.,t*.8+i) for i in range(7)]
        else:
            f.b(B,0,0); u=ss(7.4,11.6,t); s=sin(t*30)*3*(7.2<t<11.4); yy=790+u*560; strip(f,h,0,640,.7); f.b(p,960+s,yy,.95,.05*u); strip(f,h,0,775); [dust(f,700+i*170,800,t+i*.3,1.4*ss(7.4,8.2,t)+.01,'#b5aa98',(-1)**i) for i in range(4)]; J=JR; x=1500+(t-6)*60; f.b(J[int(t*60)%30],x,560,.32*(1-u*.4),d=.7)
    JR=JA(); return pic
# ======================================================================== XII
card('x12','XII','Туулийн түүх','#1f4a3a')
def mapbg(): return bg('#d9bf8a','#c8a870',lambda c:(c.fill(cr([(-40,520),(60,470),(180,500),(210,600),(150,700),(20,720),(-60,650)]),'#4a90a8',IV,6,h=4,r=14),c.cord(cr([(330,-20),(300,120),(350,240),(250,340),(170,420),(110,520)],False),12,'#4a90a8'),[c.fill(cr([(x-60,y),(x-20,y-50),(x,y-86),(x+24,y-44),(x+64,y)]),'#a8764a',BRWN,4,h=10,r=24) for x,y in((1180,560),(1270,530),(1360,560),(1450,520),(1000,600),(1540,590),(1630,540),(760,180),(770,280),(750,380))],c.fill(cr([(1500,170),(1560,130),(1600,180),(1550,240)]),'#4a90a8',IV,5,h=3,r=10)),key='map')
@shot('l1','Тууль XV–XVII зуунд\nойрадуудын дунд бүрэлджээ.','XVII зуунд халимагууд түүнийг\nИжил мөрний хөвөөнд авчрав.')
def _():
    B=mapbg(); g=gerp(k=.7); R=[gallop(c,n,k=.45,flip=-1,tag='sm') for c,n in(('aranzal','jangar'),('white','folk'),('bay','singer'))]; pts=cr([(1480,430),(1200,390),(900,470),(600,380),(330,440)],False,14); pth=rev(mk('path2',1700,300,0,300,lambda c:[c.cord(pts[i:i+3]-[0,520],7,RED) for i in range(0,len(pts)-2,4)]),'-x',4.); lb=[label_(s) for s in('Алтай','Ижил мөрөн')]
    def pic(f,t):
        f.b(B,0,0); [pop(f,g,x,y,t,.5+i*.25,.62) for i,(x,y) in enumerate(((1330,400),(1480,360),(1600,420),(1420,470)))]; pop(f,lb[0],1470,650,t,1.); 
        if t>6: sew(f,pth,0,520,t,6.2); u=clamp((t-6.2)/4.6,0,1); [ (lambda q:run(f,R[i],q[0]+0,q[1]-50,t,.5,i*9))(pts[int(clamp(u*1.12-i*.06,0,1)*(len(pts)-1))]) for i in(2,1,0)]; [pop(f,g,x,y,t,10.4+i*.2,.62) for i,(x,y) in enumerate(((500,300),(630,340)))]; pop(f,lb[1],360,640,t,9.8)
    return pic
def label_(s,z=56,c='#5a1418'): z=round(z*1.12); return cached(f'lab2{s}{z}{c}',lambda:(lambda q:(q.text(s,z,0,0,c,track=1.6,h=3,r=3,bold=.8),q.done())[1])(Cv(900,140,450,70,1.)))
def book(k=1.): return mk('book',900,560,450,280,lambda c:([c.fill(np.array([(s*6,-200),(s*400,-220),(s*410,200),(s*6,220)],float),'#f3e6c4',BRWN,6,h=12,r=40,tex='silk',gloss=.1) for s in(-1,1)],c.cord([(0,-206),(0,216)],9,RED)),k)
def script(k=1.): # upright strokes in the manner of the old vertical script, ornament only
    def fn(c):
        r=rn(5)
        for x in range(-340,341,62):
            if abs(x)<40: continue
            c.cord([(x,-160),(x,160)],5,INK,tw=False); y=-150
            while y<150:
                q=r.integers(0,3); (c.cord([(x,y),(x-16,y+8)],5,INK,tw=False) if q==0 else c.cord(cr([(x,y),(x+17,y+6),(x,y+16)],False),4.4,INK,tw=False) if q==1 else c.cord([(x,y),(x-18,y+3),(x-4,y+14)],4.4,INK,tw=False)); y+=r.integers(18,32)
    return mk('script',900,400,450,200,fn,k)
@shot('l2','1800-аад оны эхээр Бергман\nтуулийг Европт анх танилцуулав.','1908 онд Номт Очиров\nжангарч Ээлян Овлаагаас арван бүлэг бичиж авав.')
def _():
    B=bg('#5a3a2a','#b5824a'); bk=book(); sc=rev(script(),'x',5.); s=Man('singer','sit',1.35,front=(-.14,.66),rear=(.9,2.2),tag='l2'); ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),1.5); o=Man('folk','sit',1.35,flip=-1,front=(.9,1.7),rear=(.5,1.4),hatless=True,tag='wr'); y1,y2=label_('1802–1804',84,GOLD),label_('1908',110,GOLD); qu=mk('quill',60,190,20,170,lambda c:(c.fill(cr([(0,0),(8,-70),(30,-160),(34,-90),(10,-20)]),WHITE,BLUE,3,h=6,r=10,tex='silk'),))
    def pic(f,t):
        f.b(B,0,0); u=ss(5.6,6.4,t); f.b(bk,960,430-u*150,1.15-.38*u); 
        if t<5.8: sew(f,sc,960,440,t,.8,k=1.15); f.b(qu,560+min((t-.8)/5,1)*820 if t>.8 else 560,440+120*sin(t*7),1.2,.2); pop(f,y1,960,95,t,.4)
        else: f.b(sc.full,960,440-u*150-8*u,1.15-.38*u); s.draw(f,lerp(-300,400,u),690,1.35,t); f.b(ts,lerp(-300,400,u)+26,696,1.35,.62+.03*sin(t*5)); f.b(s.o['arm'],lerp(-300,400,u)-s.w*.72*1.35,690-98*1.35,1.35,.08*sin(t*8)); o.draw(f,lerp(2220,1520,u),690,1.35,t,a=.08*sin(t*9)); f.b(qu,lerp(2220,1520,u)-90+5*sin(t*9),640,.9,.2) ; pop(f,y2,960,640,t,6.6)
    return pic
@shot('l3','1943 онд халимагуудыг\nСибирь рүү цөлөв.','1957 онд тэд буцаж ирэв.\nТууль ч тэдэнтэй хамт амьд үлджээ.')
def _():
    B=bg('#3a4258','#8a92a8'); B2=bg('#5aa0b8','#f0dca0',key='l3'); h=hills('#d8dce6','#6a7090',40,8); h2=hills('#6aa85a',GOLD,50,8); wg=mk('wagon',560,320,280,250,lambda c:(c.fill(np.array([(-240,-190),(240,-190),(240,10),(-240,10)],float),'#6a4034',INK,7,h=8,r=18),[c.cord([(x,-184),(x,4)],4,INK,tw=False) for x in range(-200,201,50)],c.fill(np.array([(-60,-150),(60,-150),(60,-80),(-60,-80)],float),'#1a1418',GREY,5,h=0,r=4),[c.cord([(x,-150),(x,-80)],5,GREY,tw=False) for x in(-30,0,30)],c.cord([(-240,20),(240,20)],14,INK,tw=False),[(c.fill(circ(x,40,30),GREY,INK,6,h=9,r=16,tex='silk',gloss=.8),c.cord([(x-22,40),(x+22,40)],5,INK,tw=False)) for x in(-160,160)])); sn=mk('snowf',30,30,15,15,lambda c:c.fill(circ(0,0,7),WHITE,h=4,r=6)); L=[Man(n,'stand',1.05,mood=4,front=(.4,1.1),rear=(.4,1.),tag='bk') for n in('folkw','folk','elder','boy2','girl')]; g=gerp(k=1.); y=[label_('1943',110,IV),label_('1957',110,RED)]; gl=star(60,YEL)
    def pic(f,t):
        if t<6.05:
            f.b(B,0,0); strip(f,h,t*260,740); [f.b(wg,((i*590+t*170)%3000)-560,700+3*sin(t*20+i),1.) for i in range(5)]; [f.b(gl,((i*590+t*170)%3000)-560,585,.7,t*.3,a=.45+.2*sin(t*3+i),sh=0) for i in range(5)]
            for i in range(80): w=(t*.45+i*.137)%1; f.b(sn,((i*173)%2300-w*700),-20+w*880,.6+.7*(i%3)/2,sh=.15)
            pop(f,y[0],960,170,t,.6)
        else: f.b(B2,0,0); f.b(sunp(),1560,180,1.2,t*.1,d=.2); strip(f,h2,(t-6)*50,770); pop(f,y[1],960,170,t,6.5); f.b(g,300-(t-6)*20,730,1.3); [m.draw(f,lerp(1100+i*180,620+i*200,out(6,10,t)),650-5*abs(sin(t*3.4+i)),1.05*(.74 if i==3 else 1),t+i) for i,m in enumerate(LL)]; meadow(f,0,22,t,lambda x:795,t0=7.5)
    LL=[Man(n,'stand',1.05,mood=4,flip=-1,front=(.4,1.1),rear=(.4,1.),tag='bk') for n in('folkw','folk','elder','boy2','girl')]; return pic
@shot('l4','Шинжаанд зуу гаруй жангарч бүртгэгджээ.\nЗарим нь хорь гаруй бүлэг мэддэг.','Тууль Халимаг, Шинжаан, Монголд\nөнөө ч амьд.')
def _():
    B=mapbg(); s=[Man(n,'sit',.95,flip=fl,front=(-.14,.66),rear=(.9,2.2),tag='l4') for n,fl in(('singer',1),('elder',1),('folk',1))]; ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),1.); lb=[label_(x) for x in('Халимаг','Шинжаан','Монгол')]; P=((330,430),(960,560),(1500,400)); sm=Man('singer','sit',.5,front=(-.14,.66),rear=(.9,2.2),tag='l4'); th=[rev(mk(f'lnk{i}',800,300,100,200,lambda c,a=a,b=b:c.cord(cr([(0,0),((b[0]-a[0])/2,-90),(b[0]-a[0],b[1]-a[1])],False),8,RED)),'x',1.2) for i,(a,b) in enumerate(((P[0],P[1]),(P[1],P[2])))]; r=rn(3); Q=[(r.uniform(760,1180),r.uniform(420,700)) for _ in range(16)]
    def pic(f,t):
        f.b(B,0,0); u=ss(5.5,6.3,t)
        for i,(x,y) in enumerate(sorted(Q,key=lambda q:q[1])): z=back(.4+i*.13,.9+i*.13,t)*(1-u); sm.draw(f,x,y,.5*z,t+i) if z>.02 else None
        for i,q in enumerate(th): sew(f,q,P[i][0],P[i][1]-90,t,8.+i*.9)
        for i,(m,(x,y)) in enumerate(zip(s,P)):
            z=back(6.1+i*.6,6.8+i*.6,t)
            if t>6.1+i*.6: m.draw(f,x,y+60,1.05*max(z,.01),t+i); f.b(ts,x+20,y+65,1.05*max(z,.01),.62+.03*sin(t*5)); f.b(m.o['arm'],x-m.w*.75*m.flip,y+60-103,1.05*max(z,.01),.08*sin(t*8+i)); pop(f,lb[i],x,y+185 if i<2 else 95,t,6.4+i*.6,.9)
    return pic
CH.update(col='#1b2348',cd=GOLD)
@shot('z1','Гал унтарч, товшуурын эгшиг намдав.','Гэвч Бумбын оронд\nодоо ч хавар.',18)
def _():
    B=bg('#131a3a','#2f2a55'); h1=hills('#24264f','#5b62a8',110,4); h2=hills('#1a1c3a','#7a5a3a',70,7,orn=False); m=Man('singer','sit',1.5,front=(.2,.7),rear=(.5,1.2),tag='end'); g=gerp('#cfc2a4',DRED,1.); ts=mk('tovs',240,340,120,250,lambda c:tovsh(c,0),1.5); B2=bg('#3aa5c4','#f5e0b0',key='z'); p=palace(.62); h=hills('#4fa858',GOLD,60,8); hh=hills('#7cc06a',IV,150,2); c=cloud(); R=[JA(),KH(),MI(),SA(),TS()]; sw=swan(.9); fin=rev(cached('fin3',lambda:(lambda q:(q.text('Төгсөв',150,0,0,(1.22,1.1,.86),track=8,h=6,r=6,rim=('#5a1014',6)),q.done())[1])(Cv(1100,300,550,150,1))),'x',1.4)
    def pic(f,t):
        if t<6.3:
            f.b(B,0,0); stars(f,t); f.b(moonp(),1560,150,d=.2); strip(f,h1,300,640,.5); strip(f,h2,0,770,.9); f.b(g,300,690,1.15); m.draw(f,600,640,1.5,t,nod=.12); f.b(ts,780,760,1.4,1.25); q=1-ss(1.,4.6,t); fire(f,1290,790,.95*q+.02,t,a=min(1,q*3)); [f.b(puff('#5a5a70'),1290+30*sin(t+i),780-((t*.2+i/4)%1)*420,.5+((t*.2+i/4)%1),t*.3+i,a=.6*(1-((t*.2+i/4)%1))*(1-q)) for i in range(4)]
        if t>5.9:
            f2=f if t>=6.3 else Fr(PH); f2.cam=f.cam; off=t*430; f2.b(B2,0,0); f2.b(sunp(GOLD,RED,110),960,230,1.7,t*.1,d=.2); drift(f2,c,((100,130,1.,-30),(1300,90,.9,-24),(1900,260,1.,-34)),t); strip(f2,hh,off*.3,590,.5); strip(f2,h,off,770); u=out(6,8.6,t); [dswan(f2,sw,1250+i*200+20*sin(t+i),150+i*56,.8,t+i*.4) for i in range(3)]; [(dust(f2,lerp(-700,x,u)-110,785,t+i*.3,.8),run(f2,q,lerp(-700,x,u)+24*sin(t+i),y,t,k,i*7)) for i,(q,x,y,k) in enumerate(((R[4],250,560,.72),(R[3],560,575,.76),(R[2],1330,570,.76),(R[1],1050,590,.84),(R[0],760,610,.95)))]
            for i in range(10): v=(t*.25+i/10)%1; f2.b(flower((RED,YEL,PINK,IV)[i%4]),2050-v*2300,100+(i*83)%440,.7,t+i,sh=.2)
            sew(f2,fin,960,215,t,11.2)
            if f2 is not f: a=(t-5.9)/.4; f.im[:PH]=cv2.addWeighted(f2.im[:PH],a,f.im[:PH],1-a,0)
    return pic
D_=dict(FILM); NAMES=[n for n,_ in FILM]; TOTAL=sum(c.dur for _,c in FILM)
if __name__=='__main__': print(len(FILM),TOTAL)
