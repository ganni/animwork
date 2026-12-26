from beasts import *; from words import S,CH; from bichig import hand_word,Written,at,bir
G0=880      # where people stand
def cam(g,x=960,y=540,z=1.): g.push(960,540,0,z); 
def look(g,x,y,z): g.push(960-x*z,540-y*z,0,z)
_C={}
def once(key,w,h,fn,ox=0,oy=0,bg=None):
    if key not in _C: q=G(w,h,bg); fn(q); _C[key]=q.stamp(ox,oy)
    return _C[key]
def shade(g,fn,c='#0a0a16',a=.94,soft=1.6):       # a figure as a shadow: only its outline is kept
    q=G(W,H); fn(q); al=cv2.GaussianBlur(q.A[:,:,3],(0,0),soft).astype(np.uint16); im=np.zeros((H,W,4),np.uint8); im[:,:,3]=al
    for i,v in enumerate(hx(c)): im[:,:,i]=al*int(v)//255
    bl=np.zeros((H,W,4),np.uint8); bl[:,:,3]=al; p=skia.Paint(Alphaf=a); [cv.drawImage(skia.Image.fromarray(b,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),0,0,skia.SamplingOptions(skia.FilterMode.kLinear),p) for cv,b in((g.c,im),(g.m,bl))]
def lerp2(a,b,k): return (lerp(a[0],b[0],k),lerp(a[1],b[1],k))
def trooper(kind,p,w=0):      # one rider of a host: 20 steps of the gallop; w: spear or sword
    def f(q):
        c={'w':('#e6dfcf','white'),'y':(ORP,'dun'),'k':('#2a2632','black'),'g':(CINN,'bay'),'b':(LAPIS,'blue'),'gr':(MALA,'grey')}[kind]; q.push(210,300,0,.62); horse(q,0,0,1,1,c[1],p*2*pi/20,'gallop',t=0.,cloth=c[0],rider=rider(c[0],None,hd=dict(fc='folk0',sk=SKIN,must=1,hat='steel',hc=c[0]),held=spear(-1.25,150,70) if w else sword(-.9,110),R=(46,-124),t=0.)); q.pop()
    return once(f'tr{kind}{p}.{w}',440,340,f,210,300)
def host(g,x0,x1,y,k,n,kinds='wyk',t=0.,flip=1,seed=0,sp=0,a=1.):
    r=rn(seed); W_=x1-x0
    for i in range(n): x=x0+((i+r.uniform(-.3,.3))/n*W_+t*sp*flip)%W_; g.img(trooper(kinds[int(r.integers(len(kinds)))],int(t*30+r.integers(20))%20,i%2),x,y+r.uniform(-16,16)*k,k*r.uniform(.92,1.08),0,a,flip)
def folk(kind,i):
    def f(q):
        c=[CINN,LAPIS,MALA,'#6a4a34',VIOL,ORP][i%6]; q.push(110,330,0,1.); h=[dict(fc='folk0',must=1,hat='fur',hc=c),dict(fc='folkf0',fem=True,hat='braids',hc=c,sk=FAIR,vest=mix(c,'#000000',.55)),dict(fc='folk1',must=1,beard=1,old=True,hat='fur',hc=c,hair='#e8e2d8'),dict(fc='zhur',kid=True,hat='messy'),dict(fc='folk2',must=1,hat='khan',hc=c),dict(fc='folkf1',fem=True,hat='girl',hc=c,sk=FAIR)][i%6]
        P={'stand':dict(R=(34,-140)),'weep':dict(R=(18,-236),Lh=(-4,-232),lean=.16),'laugh':dict(R=(56,-210),rh='point',hd_=dict(mouth='laugh')),'bow':dict(pose='kneel',lean=.55,R=(60,-120),Lh=(40,-118),rh='open'),'awe':dict(R=(50,-250),rh='open',hd_=dict(mouth='open',op=1.4))}[kind]; P=dict(P); h.update(P.pop('hd_',{})); 
        if kind=='weep': h.update(mood=1,tear=.6,mouth='sad',op=.6)
        man(q,0,0,1.,1,c,['cloud','flower','lat','dot',None,'ring'][i%6],[CORAL,TURQ,ORP][i%3],hd=h,**P); q.pop()
    return once(f'fk{kind}{i}',240,380,f,110,330)
def crowd(g,x0,x1,y,k,n,kind='stand',flip=0,seed=0,t=0.,a=1.):
    r=rn(seed)
    for i in range(n): x=lerp(x0,x1,(i+.5+r.uniform(-.25,.25))/n); g.img(folk(kind,int(r.integers(6))),x,y+r.uniform(-10,10)*k+(5*sin(t*6+i*2) if kind=='laugh' else 0),k*r.uniform(.93,1.06),0,a,(flip or (1 if r.random()<.5 else -1)))
def snow(g,t,n=160,seed=5,a=.8,k=1.,c='#ffffff',vy=60,vx=-24):
    r=rn(seed); P=skia.Path()
    for i in range(n): z=r.uniform(1.2,4.2)*k; P.addCircle((r.uniform(0,W)+vx*t*z*.5)%W,(r.uniform(0,H)+vy*t*z*.4)%H,z)
    g.f(P,c,a)
def sparks(g,x,y,t,n=60,seed=1,spread=500,up=500,c='#ffb84a',a=1.):
    r=rn(seed); P=skia.Path()
    for i in range(n): u=(t*r.uniform(.12,.3)+r.random())%1; P.addCircle(x+r.uniform(-1,1)*spread*(.4+.6*u)+20*sin(t*2+i),y-up*u*r.uniform(.6,1.2),(1-u)*r.uniform(1.4,4.4))
    g.f(P,c,a,None,0,1.)
def spark(g,x,y,r=20,c=IVORY,a=1.): g.halo(x,y,r*4,c,.55*a,.4); g.leaf(poly([(x+(r if i%2==0 else r*.16)*cos(i*pi/4),y+(r if i%2==0 else r*.16)*sin(i*pi/4)) for i in range(8)]),a,0,IVORY,glow=.8)
def tentin(g,c=UMB,t=0.):     # inside the felt tent: lattice wall and roof poles
    g.f(rect(-300,-300,W+300,H+300),mix(c,'#050308',.45)); Q=skia.Path()
    for i in range(-14,60): Q.addPath(poly([(i*60,420),(i*60+300,760)],False)); Q.addPath(poly([(i*60+300,420),(i*60,760)],False))
    g.leaf(Q,.35,3); g.f(rect(-300,412,W+300,428),CINN); g.leaf(rect(-300,410,W+300,430),.9,2.4); g.f(rect(-300,752,W+300,770),CINN); g.leaf(rect(-300,752,W+300,770),.9,2.4)
    for i in range(-9,10): g.ln([(960+i*36,-60),(960+i*130,410)],8,mix(CINN,'#000000',.35),1,0,False); g.ln([(960+i*36+3,-60),(960+i*130+3,410)],2,GOLD,.6)
    g.grad(rect(-300,768,W+300,H+300),mix(c,CINN,.3),'#0a0608',0,768,0,1000); g.halo(960,-60,520,'#8fb0e8',.4)
def hearth(g,x,y,k=1.,t=0.): g.push(x,y,0,k); flame(g,0,-14,.62,t,2); g.body(cr([(-70,-30),(70,-30),(56,16),(0,26),(-56,16)]),SMOKE,GOLD,2.6,.6); [g.body(limb([(a,10),(a*1.2,44)],[7,6],2),SMOKE,GOLD,2,.6) for a in(-44,44)]; g.pop()
def lamp(g,x,y,k=1.,t=0.,a=1.): g.halo(x,y-24*k,90*k,'#ffb84a',.6*a,.4); g.leaf(cr([(x-14*k,y-8*k),(x+14*k,y-8*k),(x+8*k,y+6*k),(x+3*k,y+16*k),(x+10*k,y+26*k),(x-10*k,y+26*k),(x-3*k,y+16*k),(x-8*k,y+6*k)]),a); h=22*k*(1+.12*sin(t*9+x)); g.f(cr([(x-5*k,y-9*k),(x-3*k,y-9*k-h*.6),(x+sin(t*6+x)*2,y-9*k-h),(x+4*k,y-9*k-h*.5),(x+5*k,y-9*k)]),'#ffe08a',a,None,0,1.)
def throne(g,x,y,k=1.,c=CINN): g.push(x,y,0,k); P=cr([(-150,0),(-164,-160),(-150,-300),(-100,-350),(-50,-342),(0,-396),(50,-342),(100,-350),(150,-300),(164,-160),(150,0)]); g.body(P,c,GOLD,5,.5); g.pat(P,'cloud',1.,.8); [g.leaf(circ(a,b,9)) for a,b in((-150,-306),(150,-306),(0,-404))]; g.body(rect(-190,-34,190,14,8),DGOLD,GOLD,4,.4); g.pat(rect(-190,-34,190,14,8),'ring',.9,.9); g.body(rect(-220,14,220,54,6),DMAL,GOLD,3,.5); g.pop()
def vig(g,a=.8,y0=700): g.f(rect(-10,y0,W+10,H+10),'#000000',1,skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,H)],[C('#000000',0),C('#000000',a)]))
_CP={}
def caption(g,s,a1,a2):
    txt,a=(s['c2'],a2) if a2>a1 else (s['c1'],a1)
    if a<=0 or not txt: return
    if txt not in _CP:            # drawn once, then laid on
        q=G(W,420); q.push(0,-(H-420)); P=skia.Path(); L=txt.split('\n'); z=56
        for i,l in enumerate(L): P.addPath(textpath(l,z,960,1016-(len(L)-1-i)*66)[0])
        y0=1016-len(L)*66-50; sh=lambda c:skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,H)],[C(c,0),C(c,.72),C(c,.9)],[0,.45,1])
        q.c.drawRect(skia.Rect.MakeLTRB(0,y0,W,H),q._p('#000000',1,0,sh('#040208'))); q.m.drawRect(skia.Rect.MakeLTRB(0,y0,W,H),q._p('#000000',1,0,sh('#000000')))
        q.c.drawPath(P,q._p('#000000',.8,9,None,4)); q.m.drawPath(P,q._p('#000000',.9,6)); q.f(P,'#fdf1d2',1); q.pop(); _CP[txt]=[skia.Image.fromarray(b.copy(),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType) for b in(q.A,q.B)]
    p=skia.Paint(Alphaf=a); [cv.drawImage(im,0,H-420,skia.SamplingOptions(),p) for cv,im in zip((g.c,g.m),_CP[txt])]
# ================================================================= Оршил
def leaf_l(g,t):              # left picture on the first page of the 1716 book: Хурмаст on an elephant, with two attendants
    g.push(-6,0); g.halo(306,440,330,'#ffcf6a',.55); [g.leaf(brush([(306+a*150,404+b*150),(306+a*430,404+b*430)],3.2),.5) for a,b in[(cos(q),sin(q)) for q in np.arange(24)*pi/12]]; cloud(g,204,262,.62,DLAP); cloud(g,418,300,.5,DLAP,flip=-1); g.push(292,738,0,.76)
    man(g,-128,4,.86,1,MALA,'flower',GOLD,hd=dict(fc='folk2',sk=FAIR,hat='dagina',must=0,fem=1),R=(26,-150),Lh=(-14,-150),shawl=CORAL,t=t); man(g,150,4,.86,-1,AZUR,'cloud',GOLD,hd=dict(fc='folk0',sk='#d9a884',hat='dagina',must=0,fem=1),R=(26,-150),Lh=(-14,-150),shawl=JADE,t=t)
    elephant(g,0,0,1.32,1,IVORY,t); man(g,-8,-226,.98,1,LAPIS,'cloud',GOLD,pose='sit',hd=KHOR(),R=(52,-120),Lh=(-52,-118),shawl=CORAL,t=t); g.pop(); cloudband(g,772,4,.62,'#24449a',seed=2,t=t); g.pop()
def leaf_r(g,t):              # right picture: Гэсэр on his horse, with two warriors
    x=W-300; g.halo(x,440,330,'#ff9a4a',.5); sun(g,x,384,92,t,CINN,24); cloud(g,x-120,290,.5,'#4a1c30'); cloud(g,x+112,262,.58,'#4a1c30',flip=-1); g.push(x-2,738,0,.76)
    man(g,-158,2,.9,1,MALA,'dot',CORAL,hd=TSAS(hat='helm'),arm_=True,R=(40,-150),t=t); man(g,172,2,.9,-1,VIOL,'dot',GOLD,hd=dict(fc='nanchun',sk='#d99a66',hat='helm',must=.6),arm_=True,R=(40,-150),t=t)
    horse(g,0,0,1.12,1,'bay',0,'stand',t=t,wind=.4,rider=rider(CINN,hd=GES(),cape=LAPIS,held=sword(-1.0,110),R=(56,-132),t=t)); g.pop(); cloudband(g,772,4,.62,'#5a2438',seed=5,t=t)
O1=dict(z=127,x=(508,758,866,1050,1174,1352),y=196,start=.7,write=5.1,light=(6.1,7.7),into=(9.9,12.7))      # letter height, columns, and the times: writing, the light that prints the page, the way into the right picture
def o1_words():
    if 'o1' not in _C: P=[hand_word(i,O1['z']) for i in range(6)]; L=[(p,x,O1['y']-p.getBounds().top()) for p,x in zip(P,O1['x'])]; w=[Written(i,*q,O1['z']) for i,q in enumerate(L)]; n=np.array([q.len+60 for q in w]); _C['o1']=(L,w,np.r_[0,np.cumsum(n)]/n.sum()*O1['write']+O1['start'])
    return _C['o1']
def o1_tip(t):                # where the brush is: it writes a word, then moves on to the next; at last it goes away
    L,w,E=o1_words(); i=int(np.clip(np.searchsorted(E,t,'right')-1,0,5)); q=w[i]; e=E[i]+(E[i+1]-E[i])*q.len/(q.len+60); x,y,l=q.tip(min(1,max(0,(t-E[i])/(e-E[i])))); inn=1-ss(0,E[0],t); away=ss(E[6]+.05,E[6]+.95,t)
    if t>e and i<5: v=ss(e,E[i+1],t); a,b,_=w[i+1].tip(0); x,y=lerp(x,a,v),lerp(y,b,v); l=max(l,2*sin(pi*v))
    return x+520*away+260*inn,y-1000*away-620*inn-26*l,l+2*away+inn
def o1(g,t):                  # a brush writes the title. A light passes, and it is the first page of the printed book, with its two pictures. Then into the right one, where Гэсэр is
    L,w,E=o1_words(); p=ss(*O1['into'],t); g.lx=lerp(760,1500,p); g.ly=390; look(g,lerp(960,W-300,p),lerp(540,470,p),(1.03+.004*t)*(1-p)+1.95*p)
    g.f(rect(-200,-200,W+200,H+200),'#0a0910'); P=rect(90,120,W-90,H-240); g.grad(P,'#15131c','#08070c',0,100,0,900); g.leaf(P,1,5); g.leaf(rect(108,138,W-108,H-258),.8,1.8)
    s=ss(*O1['light'],t); X=lerp(40,1900,s)      # how far the light has come
    for x0,x1,c0,c1,f in((130,470,'#101c48','#2a1a3a',leaf_l),(W-470,W-130,'#2a1024','#5a2420',leaf_r)):
        P=rect(x0,160,x1,H-280)
        if X>x0: g.clip(rect(x0,160,min(x1,X),H-280)); g.grad(P,c0,c1,0,160,0,H-280); f(g,t); g.pop()
        g.leaf(P,1,4); g.leaf(rect(x0+9,169,x1-9,H-289),.8,1.4)
    if s<1:                   # written, right of the light
        g.clip(rect(X if s else -200,60,W+200,900))
        for i,q in enumerate(w):
            e=E[i]+(E[i+1]-E[i])*q.len/(q.len+60)
            if t>=e: P=at(*L[i]); c=max(0,1-(t-e)/.5); g.leaf(P,1,0,mix(GOLD,'#ffeeb0',.6*c),glow=.25+.3*c); g.leaf(P,1,2.,glow=.25)
            elif t>E[i]: q.draw(g,(t-E[i])/(e-E[i]))
        g.pop()
    if s>0:                   # printed, left of it: the same letters, cut broader
        g.clip(rect(-200,60,X if s<1 else W+200,900)); h=.2+.5*exp(-max(0,t-O1['light'][0]-.8)/.6); [(g.leaf(P,1,0,GOLD,glow=h),g.leaf(P,1,6.,glow=h)) for P in(at(*q) for q in L)]; g.pop()
        if s<1: k=sin(pi*s)**.5; g.halo(X,480,190,'#ffd98a',.75*k,.5,ry=520); g.halo(X,480,36,'#fff2cf',.9*k,.9,ry=430)
    if t<E[6]+1.1:            # the way of the last third of a second bends the hair and swings the tassel
        x,y,l=o1_tip(t); a,b=o1_tip(t-.2),o1_tip(t-.32); g.halo(x,y,70,'#ffe0a0',.5*(1-.6*min(1,l)),.4); bir(g,x,y,l,((x-a[0])*2.5+(x-b[0])*1.56,(y-a[1])*2.5+(y-b[1])*1.56),t,1.12)
    g.pop()
def o2(g,t):
    g.ly=380; sky(g,'#0b1238','#2a2a6a','#7a2a3a',stars=160,t=t,h=900); sun(g,960,560,200,t,CINN,40); rays(g,960,560,330,1400,90,t,.28)
    cloudband(g,760,7,1.3,'#2a2a6a',seed=3,t=t); g.push(985,890+10*sin(t),-.04); horse(g,0,0,1.0,1,'bay',t*6,'gallop',t=t,glow=.35,rider=rider(CINN,hd=GES(),cape=LAPIS,held=sword(-1.0,120),R=(56,-132),t=t)); g.pop(); cloudband(g,960,6,1.7,DLAP,seed=4,t=t,sp=26); 
    a=ss(1.2,2.6,t); 
    if a: P,_=textpath('ГЭСЭР',236,960,262,60); g.c.drawPath(P,g._p('#05030a',.75*a,26,None,12)); g.leaf(P,a,0,GOLD,glow=.12); g.c.drawPath(P,g._p('#3a1a08',.8*a,2.4))
    b=ss(3,4,t); P,_=textpath('Арван зүгийн эзэн Гэсэр хааны тууж',58,960,1010); g.c.drawPath(P,g._p('#05030a',.9*b,12,None,5)); g.f(P,'#fdf1d2',b)
def banner_h(t): return lambda g,x,y:banner(g,x,y+60,.95,CINN,t,280,spirit=True)
# ================================================================= I
def god(g,x,y,k,i,flip=1,t=0.,a=1.):
    c=[LAPIS,CINN,MALA,VIOL,ORP,TURQ][i%6]
    def f(q): q.push(170,360,0,1.); q.halo(0,-240,120,GOLD,.7,.2); q.leaf(circ(0,-250,58),.9,3); q.body(circ(0,-250,55),mix(c,'#000000',.5),None,0,.2,.1,8); man(q,0,0,1.,1,c,['cloud','flower','lat','wave'][i%4],GOLD,hd=dict(fc=['folk0','khurmast','dagina','folk2'][i%4],sk='#e6b86a' if i%3 else '#d9a884',fem=i%4==2,must=0 if i%4==2 else 1,hat='dagina' if i%4==2 else 'crown'),R=(20,-172),Lh=(8,-170),rh='open',lh='open',pose='sit',shawl=[JADE,CORAL,AZUR][i%3]); q.pop()
    g.img(once(f'god{i%12}',340,420,f,170,360),x,y,k,0,a,flip)
def a1(g,t):
    g.ly=330; sky(g,'#0a1440','#1c3a86','#3a2a6a',stars=220,t=t); rays(g,960,330,120,1200,80,t,.35); g.halo(960,330,700,'#ffcf6a',.5); look(g,960,540+60*(1-out(0,10,t)),1.0+.05*t/10)
    for r,n,s in((2,13,.62),(1,10,.8)):
        for i in range(n): u=(i-(n-1)/2)/((n-1)/2); X=960+u*(860 if r==1 else 940); Y=(560 if r==1 else 330)+90*u*u*(-1)+ (150*abs(u)); god(g,X,Y,s,i*5+r,1 if u<0 else -1) if abs(u)>.22 else None
        cloudband(g,(640 if r==1 else 430),8,1.1,'#24449a',seed=r+3,t=t,sp=5)
    throne(g,960,760,1.35,CINN); man(g,960,752,1.75,1,LAPIS,'cloud',GOLD,pose='sit',hd=KHOR(),R=(52,-120),Lh=(-52,-118),shawl=CORAL,t=t); cloudband(g,860,7,1.5,DLAP,seed=8,t=t,sp=14); g.pop()
def a2(g,t):
    g.ly=300; g.vig=.5; sky(g,'#140a20','#3a1a3a','#0a0810',stars=120,t=t); z=1.16-.12*out(0,9,t); look(g,960,470,z); buddha(g,960,660,1.42,t); cloudband(g,930,7,1.3,'#3a1a4a',seed=2,t=t); g.pop(); man(g,430,960,.62,1,LAPIS,'cloud',GOLD,pose='kneel',hd=KHOR(mouth='calm'),R=(36,-176),Lh=(24,-176),rh='open',lh='open',shawl=CORAL,t=t)
def a3(g,t):
    g.lx=700; sky(g,'#0a1030','#182a66','#0a0a20',stars=260,t=t); 
    for i in range(7): ph=(t*.35+i/7)%1; b=-2.75+i*.40; off=.12+4.1*ph if ph<.5 else -.12-4.1*(1-ph); moon(g,960+800*cos(b),760+610*sin(b),62,1.,.45+.55*min(1,abs(off)/1.6),off)
    cloudband(g,900,6,1.6,DLAP,seed=6,t=t*6,sp=20); look(g,960,540,1.02); man(g,900,1560,3.6,1,LAPIS,'cloud',GOLD,hd=KHOR(op=.42-.4*ss(1,4,t),mouth='smile',mood=.4,look=(.1,.4)),hrot=.12+.03*sin(t),R=(66,-60),shawl=CORAL,t=t*.5); g.pop()
def wallseg(g,x,y,w,h,c='#a8803a',rot=0.):
    g.push(x,y,rot); P=rect(-w/2,-h,w/2,0); g.body(P,c,GOLD,2.4,.55); L=skia.Path()
    for j in range(int(h//34)): 
        L.addPath(poly([(-w/2,-j*34),(w/2,-j*34)],False)); 
        for i in range(int(w//60)+1): X=-w/2+i*60+(30 if j%2 else 0); L.addPath(poly([(min(X,w/2),-j*34),(min(X,w/2),-j*34-34)],False))
    g.leaf(L,.55,1.8); [g.body(rect(-w/2+i*46,-h-30,-w/2+i*46+28,-h),c,GOLD,2,.3) for i in range(int(w//46)+1) if -w/2+i*46+28<=w/2+2]; g.pop()
def a4(g,t):
    if t<6.6:
        g.lx=600; sky(g,'#0c1236','#2a3a86','#6a3a5a',stars=100,t=t); look(g,900+30*sin(t*22)*ss(1,1.6,t)*(1-ss(3,5,t))*.3,520,1.06); [palace(g,x,560,k,3,c) for x,k,c in((300,1.1,CINN),(620,.85,MALA),(80,.8,VIOL))]
        for i in range(6): wallseg(g,40+i*150,760,152,230)
        for i in range(7): u=max(0,t-1.-i*.32); wallseg(g,940+i*150+60*u*.4,760+150*u*u,152,230-20*(i%3),'#a8803a',.16*u*(1 if i%2 else -1)*1.6)
        r=rn(4)
        for i in range(46): u=max(0,t-1.-r.uniform(0,2.4)); X=r.uniform(860,1900); 
        for i in range(44):
            u=max(0,t-1.2-i*.05); q=rn(i); X=880+q.uniform(0,1000)+q.uniform(-60,60)*u; Y=q.uniform(500,740)+190*u*u-60*u
            if u>0: g.push(X,Y,q.uniform(-3,3)*u); g.body(rect(-26,-15,26,15),'#a8803a',GOLD,2,.5); g.pop()
        if t>1: [g.f(circ(900+i*130,800-20*(i%3),90+30*min(t,4)),'#cbb58a',.16,None,30) for i in range(8)]
        cloudband(g,880,8,1.35,DLAP,seed=9,t=t,sp=16); g.pop()
    else:
        u=t-6.6; sky(g,'#1a0a24','#4a1a3a','#0a0810',stars=80,t=t); g.lx,g.ly=1050,420; look(g,960,540,1.+.03*u); rays(g,1000,480,200,1300,60,t,.25); g.halo(1000,460,500,'#ff9a4a',.3); man(g,930,3560,12.2,1,LAPIS,'cloud',GOLD,hd=KHOR(mood=.9,op=1.45,look=(.05,-.1),mouth='open',glow=0),t=t); g.pop()
def shaft(g,x,y,w,c,a): g.c.drawPath(poly([(x-w*.35,-80),(x+w*.35,-80),(x+w,y),(x-w,y)]),g._p(c,a,0,skia.GradientShader.MakeLinear([skia.Point(0,-80),skia.Point(0,y)],[C(c,.75),C(c,.10)]),14,mode=skia.BlendMode.kScreen)); g.halo(x,y,w*1.3,c,a*.8,.1,w*.3)
def a5(g,t):
    g.lx=960; g.ly=480; sky(g,'#070a1c','#101a44','#070610',stars=90,t=t); d1=1-ss(1.6,2.6,t); d2=1-ss(3.2,4.2,t); c3=ss(4.6,5.8,t)
    cloudband(g,960,7,1.5,DLAP,seed=3,t=t); shaft(g,440,900,190,'#8fb8ff',.55*d1+.03); shaft(g,1480,900,190,'#8fe0c0',.55*d2+.03); shaft(g,960,930,230,'#ffc95a',.35+.5*c3)
    for x,c,d,s,h in((440,LAPIS,d1,-1,TSAS(hat='crown',mood=.2)),(1480,MALA,d2,1,dict(fc='nanchun',sk=FAIR,hat='crown',mouth='calm'))): man(g,x+s*46*(1-d),900,1.7,(-s if d>.5 else s),c,'cloud',GOLD,hd=h,R=(60,-196) if d>.5 else (30,-140),rh='open',shawl=JADE if x<900 else CORAL,t=t); g.dark(x+s*46*(1-d),660,380,.72*(1-d),420)
    man(g,960,930-20*c3,1.95+.12*c3,1,CINN,'cloud',GOLD,hd=dict(fc='geser',sk='#cf8a56',hat='crown',mouth='grim' if c3>.3 else 'calm',mood=-.3),R=(14,-196) if c3>.4 else (34,-140),Lh=(6,-194) if c3>.4 else (-30,-140),rh='open',lh='open',shawl=ORP,t=t,cape=LAPIS); cloudband(g,1050,6,1.5,'#152450',seed=5,t=t,sp=12)
def a6(g,t):
    g.lx,g.ly=960,460; g.f(rect(0,0,W,H),'#0a0910'); g.halo(960,450,760,'#5a3a8a',.4); rays(g,960,450,170,1200,64,t*2,.28); R=lambda r,w,a=1:g.leaf(circ(960,450,r),a,w); R(420,4); R(396,1.6); R(170,3)
    g.push(960,450,t*.05); [g.leaf(curl(408*cos(b),408*sin(b),14,1,b),.9,2) for b in np.arange(36)*2*pi/36]; g.pop(); ap=lambda i:back(.3+i*.75,1.2+i*.75,t) if t>.3+i*.75 else 0
    def at(i,x,y,f): 
        k=ap(i)
        if k>0: g.halo(x,y,190,'#ffca6a',.45*min(1,k)); g.push(x,y+6*sin(t*1.4+i),0,k); f(); g.pop()
    def armour():
        P=cr([(-66,-96),(-34,-116),(0,-104),(34,-116),(66,-96),(104,-60),(78,-24),(66,-40),(60,30),(84,112),(0,132),(-84,112),(-60,30),(-66,-40),(-78,-24),(-104,-60)]); g.body(P,'#20202c',GOLD,4,.5); g.pat(P,'scale',1.1,.95,'#d8c48a',.4); g.body(limb([(-60,30),(0,38),(60,30)],[9,10,9]),CINN,GOLD,3); g.leaf(circ(0,-30,27)); g.rad(circ(0,-30,20),'#ffffff','#8d98a8',-6,-38,30); [spark(g,a,b,9*(.6+.4*sin(t*5+a))) for a,b in((-46,-70),(40,60),(-30,90),(52,-60),(16,4))]
    at(0,960,450,armour); at(1,640,300,lambda:(g.push(0,110,0,1.25),headgear(g,0,0,1.,'helm',t=t,c=CINN),g.pop())); at(2,1290,300,lambda:bow(0,1.55,arrow=False)(g,20,0)); at(3,640,640,lambda:sword(-.75,250)(g,-90,90))
    at(4,1290,640,lambda:[arrowg(g,-90+4*i,-64+i*14,-.5+.02*i,150) for i in range(10)])
    k=ss(5.6,7.4,t)
    if k: g.push(960,1010,0,.9+.08*k); g.layer(k); horse(g,20,-60,1.75,1,'bay',0,'stand',t=t,glow=.6,neck=-.05,tack=True); g.pop(); g.pop(); [spark(g,960+cos(i*2.1)*360,560+sin(i*1.3)*230,10+6*sin(t*4+i),a=k) for i in range(9)]
# ================================================================= II
def b1(g,t):
    if t<6.2:
        g.lx=960; sky(g,'#1a0608','#5a120e','#1a0608'); look(g,960,540,1.02+.012*t)
        for x,y,k,c in((420,330,1.9,'#4a1a5a'),(1500,340,1.9,'#1a4a4a'),(960,270,2.3,'#7a1a1a')): g.layer(.82); wrath(g,x,y+10*sin(t+x),k,c,t+x,.5+.5*sin(t*2+x)**2,look=.2); g.pop()
        g.f(rect(-100,420,W+100,H),'#1a0608',1,skia.GradientShader.MakeLinear([skia.Point(0,420),skia.Point(0,760)],[C('#1a0608',0),C('#12050a',.95)])); hills(g,790,90,4,'#2a1014'); [(ger(g,x,860+(i%2)*30,.8,t=t),flame(g,x+20,840+(i%2)*30,.75,t,i)) for i,x in enumerate((240,620,1180,1640))]; hills(g,940,40,6,'#150a10'); sparks(g,960,900,t,120,2,1000,800); [g.img(folk('weep',i),760+i*90,920,.55) for i in range(4)]; g.pop()
    else:
        u=t-6.2; g.lx,g.ly=960,330; sky(g,'#0a1030','#1c2a5a','#101426',stars=200,t=t); look(g,960,560,1.1-.03*u); hills(g,720,120,8,'#14304a'); g.halo(960,430,560,'#ffd27a',.6,.3); hills(g,830,40,3,DMAL); g.body(cr([(560,860),(700,640),(860,540),(960,510),(1060,540),(1220,640),(1360,860)]),MALA); rock(g,960,520,150,120,SMOKE,3); banner(g,960,430,.5,ORP,t,200,spirit=True); spark(g,960,250,26)
        crowd(g,560,820,850,.62,5,'awe',1,3); crowd(g,1110,1380,850,.62,5,'awe',-1,4); deer(g,430,860,.9,1,t=t); horse(g,230,900,.62,1,'white',0,'stand',tack=False,t=t); elephant(g,1590,890,.75,-1,t=t); bull(g,1800,920,.62,-1,'#6a3a24',t=t,charge=0,star=False); donkey(g,350,960,.45,1,t=t); snake(g,[(1240,950),(1300,930),(1360,955),(1420,925)][::-1],JADE,9,t); [bird(g,960+cos(i*1.26+t*.3)*(330+30*i),240+sin(i*1.26+t*.3)*90,.5,1 if i%2 else -1,('crane','hawk','parrot','garuda','raven')[i%5],t+i) for i in range(7)]; hills(g,985,14,5,DMAL); g.pop()
def b2(g,t):
    g.lx=1500; g.ly=420; sky(g,'#1a1440','#8a3a4a','#e89a4a',h=760); sun(g,1500,560,84,t,ORP,24); hills(g,690,150,5,VIOL); hills(g,800,80,7,'#5a2a4a'); 
    if t<5.4:
        crowd(g,40,300,800,.8,4,'stand',1,5); hills(g,900,30,2,'#3a1c2c'); man(g,560,1130,2.6,1,DVIO,'lat',ORP,hd=TSOTON(mouth='shout',mood=-.8),R=(120,-216),rh='point',t=t,bendR=-1,Lh=(-44,-150)); u=ss(0,5.4,t); [man(g,x+140*u,900,.72,1,c,p,s,hd=h,R=(40,-120),t=t*3) for x,c,p,s,h in((1310,'#6a4a34',None,UMB,SENL(mood=.8)),(1180,MALA,'dot',ORP,MOM(mood=1)))]
    else:
        u=t-5.4; look(g,1000,560,1.12-.02*u); hills(g,900,26,2,'#33261f'); 
        for i,(a,b) in enumerate(((-100,700),(900,690),(1700,700))): P=brush([(a,b+40),(a+200,b+110),(960,960),(960+ (i-1)*60,1160)],64,.5,1.6); g.f(P,AZUR,.9); g.leaf(P,1,2.4); g.ln([(a,b+44),(a+200,b+116),(960,966),(960+(i-1)*60,1160)],3,IVORY,.6,.6)
        ger(g,1000,860,1.15,'#8a7a62',UMB,True,t,UMB); [g.ln([(930+i*40,740-i%2*10),(944+i*42,770),(934+i*44,800)],7,INK,.8,0,False) for i in range(4)]; man(g,1230,900,.85,-1,MALA,'dot',ORP,hd=MOM(),R=(30,-130),t=t); man(g,790,910,.85,1,'#6a4a34',None,UMB,hd=SENL(mood=.8),R=(40,-120),held=staff(-1.5,120),t=t); deer(g,1420,920,.6,-1,'#8a7a62',t,False); g.pop()
def b3(g,t):
    if t<6:
        g.lx,g.ly=1200,200; g.f(rect(0,0,W,H),'#1a2438'); g.rad(rect(0,0,W,H),'#5a78a8','#121a30',1200,200,1500); look(g,960,540,1.04); r=rn(3)
        for i in range(26): X,Y=r.uniform(-40,W),r.uniform(-40,H); g.ln([(X,Y),(X+90,Y-12),(X+200,Y+6)],3,'#a8c4e8',.35,0,False)
        for i in range(5):
            X,Y=250+i*350,800-i*150+(70 if i%2 else -70); g.push(X,Y,1.1,1.22); P=union(cr([(-54,130),(-62,20),(-70,-80),(-30,-130),(30,-128),(66,-74),(50,20),(46,130),(0,160)]),*[circ(-56+j*29,-158+abs(j-1)*10,20-j*2) for j in range(5)]); g.f(P,'#0c1428',.85); g.leaf(P,.9,3,SILV,1); g.ln([(-46,120),(-54,20),(-60,-74)],8,'#050a18',.8,0,False); g.pop()
        u=ss(0,6,t); X=250+1100*u; Y=800-470*u; g.dark(X+60,Y+30,70,.7,26); man(g,X,Y+50,.62,1,MALA,'dot',ORP,hd=MOM(look=(.3,.5)),R=(34,-160),rh='open',t=t*2); snow(g,t,120,a=.6); g.pop()
    else:
        u=t-6; g.lx,g.ly=960,420; g.f(rect(0,0,W,H),'#0a0608'); g.halo(960,430,900,'#ffb040',.75,.25); rays(g,960,400,200,1100,60,t,.3); look(g,960,540,1.+.02*u); throne(g,960,850,1.55,DVIO); man(g,960,840,2.25,1,'#e0902a','tiger',CINN,pose='sit',hd=CAVE(),R=(26,-196-6*sin(t*3)),Lh=(-50,-110),rh='open',t=t); banner(g,1330,860,1.7,'#e0902a',t,330,'tiger'); P=cr([(-100,-100),(560,-100),(470,60),(330,140),(400,330),(290,520),(360,760),(240,900),(300,1200),(-100,1200)]); Q=cr([(2020,-100),(1330,-100),(1440,70),(1600,150),(1530,340),(1650,530),(1570,760),(1700,900),(1620,1200),(2020,1200)]); [g.body(p,'#1c1826',GOLD,4,.5,.3,60) for p in(P,Q)]; g.pop(); man(g,560,1010,.95,1,MALA,'dot',ORP,hd=MOM(op=1.4,mouth='open'),R=(20,-200),rh='open',t=t)
def babyglow(g,x,y,k,c): g.halo(x,y-20,120*k,c,.8,.5); face(g,x,y-30*k,.24*k,1,0,FAIR,fc='zhur',kid=True,mouth='smile',op=.5,neck=False); headgear(g,x,y-30*k,.24*k,'crown'); g.body(cr([(x-24*k,y-12*k),(x+24*k,y-12*k),(x+20*k,y+30*k),(x,y+40*k),(x-20*k,y+30*k)]),c,GOLD,2)
def b4(g,t):
    g.lx,g.ly=960,300; sky(g,'#0a1238','#24407a','#1a1a3a',stars=170,t=t); look(g,960,540,1.02); u=out(2.5,10,t)
    peak(g,960,720,1300,430,'#22386a',seed=2); waves(g,800,5,DLAP,t=t,k=1.1); P=cr([(620,960),(700,800),(860,745),(1060,745),(1220,800),(1300,960)]); g.body(P,DMAL); man(g,900,850,1.05,1,MALA,'dot',ORP,pose='kneel',hd=MOM(tear=.3,mood=.8,look=(.2,-.6)),R=(50,-190),rh='open',Lh=(-50,-190),lh='open',t=t)
    for x,y,k,fl,c,ec in((960,lerp(700,210,u),1.0,1,GOLD,ORP),(lerp(1060,1640,u),lerp(720,420,u),.95,1,CORAL,AZUR),(lerp(840,330,u),lerp(760,760,u),.95,-1,JADE,TURQ)):
        g.halo(x,y-80,260,c,.4,.1); elephant(g,x,y,k,fl,ec,t); babyglow(g,x-6*fl*k,y-205*k,1.15*k,c); cloud(g,x,y+24,.75*k,'#2a4a9a')
    waves(g,980,3,DLAP,t=t,k=1.1); 
    if t>6.5: g.layer(ss(6.5,7.5,t)); spark(g,1010,830,22+5*sin(t*4)); babyglow(g,1010,840,1.,ORP); g.pop()
    g.pop()
def b5(g,t):
    g.lx,g.ly=960,420; tentin(g,UMB,t); hearth(g,1700,880,1.5,t); z=1.02+.02*t; look(g,960,560,z); 
    man(g,330,1090,2.35,1,MALA,'dot',ORP,hd=MOM(op=1.4,mouth='open',mood=.9,look=(.6,.4)),R=(60,-190),rh='open',t=t,lean=.1); man(g,1640,1100,2.35,-1,'#6a4a34',None,UMB,hd=SENL(op=1.4,mouth='open',look=(.6,.4)),R=(66,-180),rh='open',t=t)
    g.body(cr([(520,760),(700,1000),(1220,1000),(1400,760),(1330,1100),(590,1100)]),CINN,GOLD,5); g.pat(cr([(520,760),(700,1000),(1220,1000),(1400,760),(1330,1100),(590,1100)]),'flower',1.3,.8); P=cr([(640,1040),(620,820),(740,700),(960,740),(1180,700),(1300,820),(1280,1040)]); g.body(P,'#a88a5a',GOLD,4); [g.ln([(660,820+i*70),(960,900+i*70),(1260,820+i*70)],10,CINN,1,0,False) for i in range(3)]
    zhur_face(g,960,560,2.6,t,grin=ss(3,4.4,t)); g.pop()
def zhur_face(g,x,y,k,t,grin=1.,flip=1,hat='tuft',**kw):
    d={**dict(fc='zhur',sk='#d09a68',kid=True,squint=True,mouth='calm',mood=-.3+.4*grin,dirt=False,snot=0,op=1.1,look=(-.05,0),neck=False),**kw}; face(g,x,y,k,flip,.03*sin(t*1.5),**d); headgear(g,x,y,k,hat,flip,.03*sin(t*1.5),t=t)
    if grin>.05:
        g.push(x,y,.03*sin(t*1.5),k,flip); h=5+19*grin; M=cr([(-14,42),(24,48),(56,40),(48,48+h*.8),(22,50+h),(-6,48+h*.8)]); g.f(M,'#3a0a0c'); g.clip(M)
        for r_ in(0,1):
            for i in range(9): a=-14+i*8; q=rect(a+.5,(38 if r_==0 else 50+h*.52),a+7.3,(46+h*.44 if r_==0 else 62+h),2); g.f(q,'#fffdf4'); g.c.drawPath(q,g._p('#8a6a4a',1,.8))
        g.pop(); g.c.drawPath(M,g._p('#a8281e',1,3.4)); g.pop()
def b6(g,t):
    g.lx,g.ly=700,420; sky(g,'#14080e','#4a1420','#120a14',stars=50,t=t); moon(g,1540,220,96,1); hills(g,880,70,3,'#1a0f1c'); ger(g,1500,900,1.2,'#7a6a56',UMB,True,t,UMB)
    u=ss(0,4.6,t); shut=t>5.6; bx,by,bk=lerp(1500,790,u),lerp(120,470,u),lerp(1.2,4.2,u); 
    if not shut: bird(g,bx,by,bk,-1,'raven',t,None,-.42+.1*sin(t))
    g.body(cr([(330,960),(300,800),(400,770),(690,770),(790,800),(760,960)]),CINN,GOLD,4.5); g.pat(cr([(330,960),(300,800),(400,770),(690,770),(790,800),(760,960)]),'flower',1.1,.8); g.body(limb([(270,960),(545,1010),(820,960)],[14,16,14]),UMB,GOLD,3.4); g.body(cr([(420,800),(400,740),(470,700),(600,700),(680,740),(660,800)]),'#a88a5a',GOLD,3); zhur_face(g,545,640,1.05,t,grin=.8 if shut else .1,op=1.2,look=(.4,-.8))
    if shut:
        v=out(5.6,6.4,t); bird(g,1010,560,2.5,-1,'raven',t*2,None,.5+.1*sin(t*9),eyec='#ff5a1a'); L=skia.Path(); c=(1010,520)
        for i in range(11): a=-1.2+i*.24; L.addPath(cr([(c[0]-350+i*70,c[1]-280*v-40*cos(a)),(c[0]-300+i*60,c[1]),(c[0]-160+i*32,c[1]+300),(c[0],c[1]+400)],False))
        for j in range(8): w=350*(1-(j/8)**2*.8); y=c[1]-280+j*85; L.addPath(cr([(c[0]-w,y),(c[0],y+44),(c[0]+w,y)],False))
        g.leaf(L,1,4.4); g.ln([(c[0],c[1]+400),(860,900),(700,760),(650,730)],8,GOLD); r=rn(4); [(g.push(r.uniform(500,1600),(r.uniform(-200,700)+130*(t-5.6)*1.5)%1000,r.uniform(-2,2)+sin(t+i)),g.body(cr([(-34,0),(0,-9),(40,0),(0,9)]),'#1a1724',GOLD,2),g.pop()) for i in range(16)]
def b7(g,t):
    g.lx,g.ly=760,420; tentin(g,'#7a4a24',t); hearth(g,480,960,1.6,t); s=ss(5.6,6.4,t); g.push(1420,520,0,1); g.layer(.88); K='#08040a'; k=2.25+.25*s+.05*sin(t*3)
    P=union(cr([(-84,-40),(-60,-90),(0,-104),(60,-90),(84,-40),(80,50),(40,110+40*s),(0,120+50*s),(-40,110+40*s),(-80,50)]),limb([(50,-70),(110,-120),(120,-190),(90,-240)],[22,18,11,1]),limb([(-50,-70),(-110,-120),(-120,-190),(-90,-240)],[22,18,11,1]),cr([(-60,90),(60,90),(170,330),(-170,330)])); g.push(0,0,0,k*.86); g.f(P,K); g.leaf(P,.5,2); [g.f(circ(a,-20,13,9),'#ff4a1a',1,None,0,.9) for a in(-34,34)]; M=cr([(-44,34),(0,44),(44,34),(30,60+50*s),(0,70+60*s),(-30,60+50*s)]); g.f(M,'#ff6a2a',1,None,0,.7); [g.f(poly([(i*16-8,34),(i*16+8,34),(i*16,54+6*s)]),K) for i in range(-2,3)]; g.pop(); g.pop(); g.pop()
    man(g,1040,1110,2.7,-1,CINN,'lat',ORP,hd=LAMA(sk='#d8a878',mouth='smile' if s<.3 else 'shout',mood=.2 if s<.3 else 1.,op=.55 if s<.3 else 1.5,must=1,beard=.8,old=True),R=(86,-196) if s<.3 else (30,-250),rh='open',lean=.22-.34*s,t=t,Lh=(60,-150)); P=cr([(330,1100),(330,930),(430,860),(640,860),(740,940),(740,1100)]); g.body(P,'#a88a5a',GOLD,4); [g.ln([(350,940+i*60),(540,990+i*60),(730,940+i*60)],10,CINN,1,0,False) for i in range(3)]; zhur_face(g,540,760,1.5,t,grin=1.*s+.15,op=1.2,look=(.6,-.3))
    if s>.2: g.ln([(655,800),(760,770+10*sin(t*20)),(850,680),(880,610)],26,'#c2304a',1,0,False)
def flock(g,t,n,seed,x0,x1,y0,y1,grow=1.):
    r=rn(seed); q=sorted([(r.uniform(y0,y1),r.uniform(x0,x1),int(r.integers(4)),r.random()) for i in range(n)])
    for i,(y,x,k,f) in enumerate(q):
        if r.random()>grow: continue
        z=lerp(.3,.62,(y-y0)/(y1-y0+1)); x+=18*t*(1 if f>.5 else -1); 
        if k==0: g.img(once(f'hs{int(f*3)}',420,420,lambda q:horse(q,190,390,1,1,('bay','white','dun')[int(f*3)],0,'stand',tack=False),190,390),x,y,z,0,1,1 if f>.5 else -1)
        elif k==1: g.img(once('cow',520,380,lambda q:bull(q,240,360,.95,1,'#7a3a20',charge=0,star=False,horn=.6),240,360),x,y,z*.8,0,1,1 if f>.5 else -1)
        else: g.img(once(f'sh{k}',240,200,lambda q:sheep(q,110,180,1.,'#efe6d2' if k==2 else '#2a2430'),110,180),x,y,z*1.1,0,1,1 if f>.5 else -1)
def sheep(g,x,y,k=1.,c='#efe6d2'): g.push(x,y,0,k); [g.body(limb([(a,-40),(a,0)],[7,5]),'#2a1c18',GOLD,1.6) for a in(-40,-22,18,36)]; P=union(*[circ(-6+48*cos(b),-66+26*sin(b),24) for b in np.arange(9)*2*pi/9],circ(-6,-66,50,32)); g.body(P,c,GOLD,2.2,.4); [g.leaf(curl(-40+i*26,-66+10*(i%2),9),.7,1.8) for i in range(4)]; g.body(cr([(40,-96),(62,-100),(84,-78),(78,-66),(52,-70)]),'#2a1c18',GOLD,2); g.leaf(curl(50,-98,13,1,2),1,4); g.pop()
def b8(g,t):
    g.lx=900; sky(g,'#2a4a8a','#c88a5a','#e8c07a',h=700); peak(g,1300,715,1260,435,'#3a4a7a',seed=5); hills(g,650,110,6,'#2a6a5a'); hills(g,760,50,9,MALA); flock(g,t,14+int(60*ss(4,8,t)),3,-60,W+60,640,840); hills(g,930,26,4,DMAL)
    if t<4.8: crowd(g,980,1840,960,1.5,6,'laugh',-1,8,t); zx=520
    else: zx=520
    man(g,zx,1010,1.75,1,'#6a4a34',None,UMB,hd=ZHUR(mouth='smile',look=(.4,0)),R=(64,-206+14*sin(t*4)),rh='fist',held=lambda g,x,y:[g.ln([(x,y),(x+30+i*6,y-60),(x+50+i*12+10*sin(t*4),y-120+i*10)],5,ORP if i else MALA) for i in range(3)],hk=1.4,t=t,sway=5); grass(g,-20,W+20,1080,60,90,DMAL,3,t)
def b9(g,t):
    g.lx,g.ly=1500,300; sky(g,'#1a2a4a','#4a7a8a','#c8a06a',h=620); sun(g,1560,250,70,t,ORP,20); waves(g,600,4,'#1a5a6a',t=t,k=.9); k=ss(5.6,9.4,t); CS=['#7a2a3a',LAPIS,MALA,'#8a5a1a',VIOL,'#4a4a5a',CINN]
    for i in range(7):
        x=360+i*170+lerp(0,90,min(1,t/6)); y=880+14*sin(t*2+i)+380*k; 
        if t<9: g.push(x,y,0,.95); g.body(cr([(-46,-120),(46,-120),(70,40),(0,60),(-70,40)]),mix(CS[i],'#000000',.3),GOLD,3); g.body(limb([(30,-104),(70,-60),(76,-20)],[16,14,11]),CS[i],GOLD,2.6); staff(-1.5,200)(g,76,-20) if k<.1 else None; g.leaf(limb([(76,60),(76,-250)],[5,5],2),1,0,IVORY,1); wrath(g,0,-190,.62,CS[i],t+i,.2 if k<.05 else 1.,hair='#3a2a2a' if i%2 else '#d8481c',crown=False,horns=i%3==0,look=.6); g.pop()
        if t>8: g.push(x+16*sin(t+i),815+8*sin(t*2+i),1.3+.3*sin(i*2.)); g.leaf(limb([(-130,0),(130,0)],[6,5],2),ss(8,9,t),0,IVORY,1); g.pop()
    waves(g,860,5,'#124a5a',t=t*1.2,k=1.15); hills(g,1010,20,3,'#3a2c24',x if 0 else GOLD); man(g,190,1010,1.25,1,'#6a4a34',None,UMB,hd=ZHUR(),R=(56,-200),rh='open',hk=1.4,t=t)
def b10(g,t):
    g.lx,g.ly=960,420; sky(g,'#0a1234','#1c3a6a','#24507a',stars=180,t=t,h=700); moon(g,1420,190,84,1); hills(g,470,110,4,'#16305a'); hills(g,560,34,9,DMAL); look(g,980,540,1.02+.01*t); horse(g,1420,636,1.05,-1,'grey',0,'stand',t=t,wings=1,cloth=LAPIS); L=rect(-300,626,W+300,1400); g.grad(L,'#1c3f72','#060a18',0,626,0,1080); g.leaf(poly([(-300,626),(W+300,626)],False),1,3); [g.ln([(300+i*170,690+70*(i%3)),(400+i*170,686+70*(i%3)),(480+i*170,692+70*(i%3))],3,SILV,.5,1) for i in range(8)]
    a=ss(5.4,7.4,t); g.push(1010,664,0,1.0,1,-1); g.layer(.35+.0*a); man(g,-170,0,1.35,1,LAPIS,'cloud',CORAL,hd=TSAS(),pose='kneel',R=(70,-130),arm_=True); g.pop(); 
    if a: g.layer(a*.95); g.halo(0,-200,330,'#ffcf6a',.7,.2); man(g,10,0,1.0,-1,CINN,'cloud',GOLD,hd=GES(),arm_=True,R=(60,-160),rh='open',cape=LAPIS,t=t); g.pop()
    g.pop(); man(g,850,656,1.35,1,LAPIS,'cloud',CORAL,hd=TSAS(mood=.5,tear=.0,op=.8),pose='kneel',R=(94,-150),Lh=(90,-190),rh='open',lh='open',arm_=True,cape=CINN,t=t); man(g,1020,656,1.0,-1,'#6a4a34',None,UMB,hd=ZHUR(squint=t<5,snot=1,mouth='smile',op=1.),hk=1.4,R=(40,-180),rh='open',t=t); g.pop()
# ================================================================= III
def c1(g,t):
    if t<5:
        g.lx,g.ly=900,380; sky(g,'#2a0f2a','#8a2a3a','#e8a04a'); rays(g,960,480,200,1300,60,t,.2); look(g,960,540,1.1-.012*t); o=.35+.75*ss(1,2.2,t); man(g,900,3640,12.6,1,CINN,'flower',TURQ,hd=ROGMOG(op=o,look=(.15,.5-.5*ss(1,2.4,t))),t=t); [lotus(g,120+i*1680,1120,2.2,PINK) for i in(0,1)]; g.pop()
    else:
        u=t-5; g.lx=960; sky(g,'#24408a','#7aa0d0','#e8c88a',h=760); look(g,960,540,1.14-.02*u); cloudband(g,190,5,.8,AZUR,seed=4,t=t); hills(g,610,110,6,'#2a5a7a'); hills(g,720,50,9,MALA); ger(g,960,790,2.1,CONCH,CINN,False,t); [banner(g,x,800,.95,c,t,330) for x,c in((620,LAPIS),(1300,CINN))]
        crowd(g,-60,560,800,.75,9,'stand',1,3); crowd(g,1370,1990,800,.75,9,'stand',-1,4); 
        for i in range(3): man(g,560-120*i,930+10*i,1.15,1,[LAPIS,VIOL,MALA][i],'cloud',CORAL,hd=dict(fc=['folk0','folk1','tsas'][i],sk=SKIN,must=1,hat='fur',hc=[LAPIS,VIOL,MALA][i]),R=(56,-168),heldl=None,held=bow(0,.9,arrow=False),t=t+i)
        for i in range(3): man(g,1370+130*i,930+10*i,1.25,-1,[BRONZE,'#9a5a34',SKIN][i],None,CINN,hd=dict(fc=['shuumar','folk2','white'][i],sk=[BRONZE,'#9a5a34',SKIN][i],must=1.2,hat='kegul',mood=-.6,mouth='grim'),R=(30,-122),Lh=(-34,-120),bendR=-1,t=t+i)
        man(g,960,950,1.45,1,CINN,'flower',TURQ,hd=ROGMOG(),R=(40,-168),rh='open',shawl=JADE,cape=None,t=t); g.pop()
def c2(g,t):
    g.lx,g.ly=960,380; u=ss(.3,3.4,t); sky(g,'#0e1a4a','#3a5aa0','#e8b070',h=900,stars=70,t=t); moon(g,1560,170,70,1); hills(g,900,60,5,'#24406a'); z=lerp(.9,2.9,u); peak(g,480,1010,760,lerp(300,470,u),'#2a4a7a',seed=3); waves(g,880,3,'#1a5a7a',t=t,k=.8)
    x,y=930,lerp(900,1010,u); hy=y-175*z*1.0
    g.body(limb([(x-20*z,hy),(lerp(x-60,560,u),lerp(y-90,700,u)),(lerp(x-60,500,u),lerp(y-10,585,u))],[24*z*.8,20*z*.7,14*z*.7]),'#4a3222',GOLD,3); g.body(limb([(x+20*z,hy),(lerp(x+50,1260,u),lerp(y-90,680,u)),(lerp(x+50,1390,u),lerp(y-10,905,u))],[24*z*.8,20*z*.7,14*z*.7]),'#5a3e2a',GOLD,3)
    for a,b in((lerp(x-60,490,u),lerp(y,600,u)),(lerp(x+60,1400,u),lerp(y,925,u))): g.push(a,b,0,z*.62); g.body(cr([(-20,-40),(16,-40),(20,-14),(54,-8),(66,-18),(60,8),(-20,8)]),'#3a1c16',GOLD,2.6); g.pop()
    g.push(x,hy+128*z); man(g,0,0,z,1,'#6a4a34',None,UMB,hd=ZHUR(mouth='laugh',squint=False),pose='none' if 0 else 'run',R=(96,-250) if t>4 else (60,-180),rh='open',Lh=(-90,-250),lh='open',hk=1.3,bendR=-1,bendL=-1,t=t) if 0 else upper(g,z,t); g.pop()
    cloudband(g,800,6,.8,'#3a5a9a',seed=7,t=t,sp=16,a=.93)
    if t>4:
        for i in range(3): v=(t-4-i*.5)/6; 
        for i in range(3):
            v=min(1.2,max(0,(t-4-i*.4)/5)); X=1130+v*900*(1-.25*i); Y=330-(520-90*i)*sin(min(v,1)*2.2)*.7+i*50; k=.8*(1-.45*v); g.push(X,Y,t*3+i*2); man(g,0,120*k,k,1,[BRONZE,'#9a5a34',SKIN][i],None,CINN,hd=dict(fc=['shuumar','folk2','white'][i],sk=[BRONZE,'#9a5a34',SKIN][i],must=1.2,hat='kegul',mouth='shout',op=1.4,mood=.8),pose='run',R=(90,-250),Lh=(-90,-250),rh='open',lh='open',bendR=-1,bendL=-1); g.pop(); g.ln([(X-190,Y+120),(X-110,Y+50),(X-50,Y+20)],6,IVORY,.7)
def upper(g,z,t):      # the boy from the belt up
    g.push(0,0,0,z); SL,SR=(-24,-210),(26,-209); a=5*sin(t*2); arm(g,SL,(-104,-262+a),'#5a3e2a',None,'#d09a68',1,h='open'); T=cr([(-32,-126),(-36,-170),(-42,-196),(-32,-218),(-8,-227),(12,-227),(34,-218),(43,-195),(37,-170),(33,-126)]); g.body(T,'#6a4a34',GOLD,2.6); g.f(poly([(-9,-228),(12,-228),(8,-200)]),IVORY); g.ln([(10,-226),(-2,-204),(-26,-178),(-29,-140)],5,IVORY,1,0,False); g.body(limb([(-34,-130),(0,-124),(34,-130)],[9,10,9],6),UMB,GOLD,2.2); face(g,6,-258,.30,1,.04*sin(t*2),'#d09a68',fc='zhur',kid=True,mouth='laugh',snot=1,dirt=True,op=.8,look=(.5,-.3)); headgear(g,6,-258,.30,'messy',1,.04*sin(t*2)); arm(g,SR,(104,-250-a),'#6a4a34',None,'#d09a68',-1,h='open'); g.pop()
def c3(g,t):
    if t<5:
        g.lx,g.ly=1100,200; sky(g,'#0c1a5a','#3a70c0','#c8d8e8',h=1100); look(g,960,540+40*t,1.); [cloudband(g,150+i*330,5,1.0+.2*i,['#2a4a9a','#4a70b8','#86a8d8'][i],seed=i+2,t=t,sp=10+20*i) for i in range(3)]; k=ss(0,5,t); x,y=lerp(500,1250,k),lerp(1050,330,k); g.ln([(x-720,y+900),(x-300,y+350),(x,y)],10,IVORY,.6,.6); g.halo(x,y,230,'#ffe8b0',.7,.3); arrowg(g,x-190,y+212,-.84,250,1.35); [bird(g,x+cos(i*2.1)*(300+60*i)+30*t,y+sin(i*2.1)*200+90,.45,1,'crane',t+i) for i in range(4)]; hills(g,1110,40,3,MALA); g.pop()
    else:
        u=t-5; g.lx,g.ly=960,330; g.vig=.8; sky(g,'#120a10','#4a2414','#120a10'); g.halo(960,330,620,'#ffb040',.8,.3); sun(g,960,330,150,t,ORP,36); r=rn(2)
        for i in range(46): a=r.uniform(0,6.28); q=r.uniform(330,1000); k=r.uniform(.18,.5); bird(g,960+q*cos(a+u*.1),360+q*.55*sin(a+u*.1),k,1 if cos(a)<0 else -1,('raven','crane','hawk')[i%3],t+i)
        y=lerp(120,480,ss(0,6,u)); bird(g,960,y,3.1,1,'garuda',t,None,.55); arrowg(g,1010,y+10,.9,300,1.7); hills(g,940,30,4,'#160e12'); crowd(g,120,800,970,.55,10,'awe',1,4); crowd(g,1120,1840,970,.55,10,'awe',-1,5)
def c4(g,t):
    g.lx,g.ly=800,400; tentin(g,'#6a1c24',t); crowd(g,980,1900,900,1.35,6,'laugh',-1,8,t); g.dark(700,500,800,.35); look(g,900,540,1.02+.008*t); 
    man(g,1390,1500,3.4,-1,'#6a4a34',None,UMB,hd=ZHUR(mouth='laugh' if t>4.5 else 'smile',look=(.5,.2)),R=(50,-190),rh='open',hk=1.35,t=t); man(g,620,2260,6.6,1,CINN,'flower',TURQ,hd=ROGMOG(mood=1.,mouth='sad',op=.55,look=(.2,.7),tear=.2+t*.2),R=(24,-140),rh='open',t=t,hrot=.06,lean=.04); g.pop()
def c5(g,t):
    f=ss(6,8,t); g.lx,g.ly=900,430; v=t*700; sky(g,'#1a2a6a','#7a86b0','#e8b87a',h=760); sun(g,1560,300,80,t,ORP,24); hills(g,640,130,4,'#3a4a7a'); hills(g,740,60,7,'#4a6a5a'); hills(g,860,30,9,'#8a6a34',base=H+300); 
    host(g,-200,W+300,830,.62,13,'wygkb',t,1,3,60); host(g,-200,W+300,900,.8,8,'kgyb',t,1,5,20) if t<7.5 else None
    [g.f(circ((i*230-v*.6)%2300-150,930+12*sin(i),70),'#d8b888',.22,None,26) for i in range(10)]
    if t<6.2: man_=None; horse(g,820,1000,1.35,1,('#7c4c30','#3a3028'),t*4,'gallop',.28,.1,0,True,'#5a4634',t=t,scab=True,rider=rider('#6a4a34',None,UMB,hd=ZHUR(mouth='open',squint=False),arm_=False,hk=1.35,R=(70,-116),t=t),eye_='sad'); g.f(circ(560,980,60),'#d8b888',.3,None,20)
    else:
        rays(g,1000,640,240,1500,60,t*3,.4*f); g.halo(1000,640,620,'#ffd070',.7*f,.25); c=(mix('#7c4c30','#a03c1c',f),mix('#3a3028','#1a0f10',f)); horse(g,lerp(820,1000,f),lerp(1000,930,f),lerp(1.35,1.75,f),1,c,t*7,'gallop',lerp(.28,-.02,f),lerp(.1,-.1,f),-.06*f,True,CINN,t=t,wings=0,scab=f<.4,glow=.5*f,eye_='wild',rider=rider('#6a4a34',None,UMB,hd=ZHUR(mouth='laugh',squint=False,snot=0),arm_=False,hk=1.35,R=(76,-104),t=t,lean=.24)); [spark(g,1000-i*110,900-60*(i%3)+20*sin(t*5+i),10+6*(i%2),a=f) for i in range(8)]
    [g.ln([(X,Y),(X+240,Y),(X+420,Y)],4,IVORY,.4) for X,Y in(((i*517-v*2.2)%2700-400,300+i*83) for i in range(8))]
def c6(g,t):
    g.lx,g.ly=1300,360; sky(g,'#0c2a3a','#1a6a7a','#e8c08a',h=700); moon(g,960,220,90,1); hills(g,620,60,3,'#123a4a'); waves(g,660,3,'#146a72',t=t,k=1.); 
    P=[(1700,1000),(1500,900),(1640,760),(1500,640),(1310,700),(1330,840),(1200,900)]; snake(g,[(a,b) for a,b in P],TURQ,34,t,False); man(g,1400,760,1.65,-1,TURQ,'wave',CORAL,hd=AJU(),arm_=True,R=(-20,-206),Lh=(78,-206),heldl=lambda g,x,y:(g.push(x,y,0,1.2),g.body(limb([(-20,-84),(4,-44),(10,0),(4,44),(-20,84)],[2.5,5,6,5,2.5]),CINN,GOLD,2.2),g.ln([(-20,-84),(-86,2),(-20,84)],1.8,IVORY,1,0,False),g.pop()),shawl=CORAL,cape=LAPIS,t=t); waves(g,800,3,'#125a66',t=t,k=1.1); hills(g,960,24,5,DMAL,x if 0 else GOLD); man(g,430,960,1.65,1,'#6a4a34',None,UMB,hd=ZHUR(squint=False,snot=0,mouth='smirk'),hk=1.25,R=(-14,-206),Lh=(76,-206),heldl=lambda g,x,y:(g.push(x,y,0,1.2),g.body(limb([(-20,-84),(4,-44),(10,0),(4,44),(-20,84)],[2.5,5,6,5,2.5]),UMB,GOLD,2.2),g.ln([(-20,-84),(-80,2),(-20,84)],1.8,IVORY,1,0,False),g.pop()),t=t)
    u=ss(2.4,4.,t); a,b=lerp(600,925,u),lerp(1230,995,u); y=610-60*sin(u*pi)
    if u>0: arrowg(g,a-170,y+4,0,150,1.2); g.push(b+170,y+4,0,1.2,-1); arrowg(g,0,0,0,150); g.pop()
    if u>=1: k=out(4,4.6,t); g.halo(960,y,300,'#ffe0a0',.8,.4); rays(g,960,y,20,190*k,16,t,.9,IVORY,.5); spark(g,960,y,70*k+8*sin(t*7))
def bolt(g,x,y0,y1,seed,a=1.,w=9):
    r=rn(seed); p=[(x,y0)]
    while p[-1][1]<y1: p.append((p[-1][0]+r.uniform(-60,60),p[-1][1]+r.uniform(40,90)))
    g.f(limb(p,[w,w*.7,w*.3],2),'#eaf2ff',a,None,0,1.); g.halo(x,(y0+y1)/2,560,'#8ab0ff',.5*a,.2)
    for i in(2,4,6):
        if i<len(p): q=[p[i]]; [q.append((q[-1][0]+r.uniform(10,60)*(1 if i%4 else -1),q[-1][1]+r.uniform(30,60))) for j in range(4)]; g.f(limb(q,[w*.5,1],2),'#eaf2ff',.8*a,None,0,1.)
def c7(g,t):
    g.lx,g.ly=960,300; f=max(0,sin(t*2.3))**8 if t<7 else .25+.2*sin(t*9)**2; sky(g,'#0a0e24','#1a2450','#0a0c1a'); cloudband(g,110,6,1.5,'#1a2040',seed=2,t=t,sp=30); cloudband(g,220,5,1.2,'#141a36',seed=5,t=t,sp=-20); hills(g,830,130,4,'#101a34'); hills(g,930,40,8,'#0c1424')
    for i,(x,s) in enumerate(((420,3),(1530,8),(1100,12))): bolt(g,x,60,800,s,(1 if int(t*1.1)%3==i or t>7 and i<2 else .12))
    u=ss(4.4,6.4,t)
    if t<5.4: g.halo(960,700,420,'#8ab0ff',.4+.5*f); man(g,960,960,1.5+.3*ss(1,5,t),1,'#6a4a34',None,UMB,hd=ZHUR(squint=False,mouth='calm',look=(.2,-.5)),hk=1.35,R=(70,-180),Lh=(-70,-180),rh='open',lh='open',t=t*3)
    else: k=out(5.4,6.6,t); rays(g,960,480,160,1500,56,t,.55); g.halo(960,460,700,'#ffd27a',.75,.25); look(g,960,540,1.12-.1*k); man(g,940,1010,2.5,1,CINN,'cloud',GOLD,hd=GES(),arm_=True,cape=LAPIS,R=(70,-204),held=sword(-1.45,150),Lh=(-40,-150),t=t*1.6); g.pop()
    r=rn(3); P=skia.Path()
    for i in range(170): x=(r.uniform(0,2100)-t*260)%2100-60; y=(r.uniform(0,H)+t*1500)%1200-60; P.addPath(poly([(x,y),(x+2,y),(x-14,y+60),(x-15,y+60)]))
    g.f(P,'#bcd0f0',.42)
# ================================================================= IV
def d1(g,t):
    if t<5.4: g.lx,g.ly=1500,300; sky(g,'#241a3a','#8a4a3a','#e8a860',h=700); sun(g,300,330,80,t,CINN,24); look(g,980,600,1.5); tiger(g,820,1010,1.2,1,t,.0,0,.03); g.pop(); hills(g,900,30,4,'#2a1a20'); host(g,-100,2000,930,.42,14,'gbygk',t,1,4,60)
    else: u=t-5.4; g.lx,g.ly=1300,420; sky(g,'#1a0f1e','#6a2a24','#1a0f14',h=900); cloudband(g,150,6,1.1,'#4a2430',seed=2,t=t); look(g,960,560,1.+.012*u); tiger(g,760,990,1.42,1,t,.3+.2*sin(t*2),1.,ss(0,.8,u)*1.); hills(g,985,16,4,'#160c10'); sparks(g,1450,620,t,70,2,300,600); host(g,40,560,1000,.3,6,'gb',t,1,4,0); g.pop()
def d2(g,t):
    if t<5: 
        g.lx=960; g.f(rect(0,0,W,H),'#12060a'); m=ss(.5,4.6,t); g.halo(960,560,900,'#ff8a3a',.7*(1-m)+.1,.2); sky(g,'#24305a','#c87a4a',h=900) if m<.93 else None; g.f(rect(0,0,W,H),'#12060a',ss(.45,.92,m)); k=.36*(1-.5*m); horse(g,960,760-30*m,1.*(1-.2*m),1,'bay',t*6,'rear',t=t,rider=rider(CINN,hd=GES(mood=-.8,mouth='shout'),cape=LAPIS,held=sword(-1.2,130),t=t),eye_='wild'); o=lerp(560,60,m)
        U=cr([(-200,-300),(2120,-300),(2120,440-o*.7),(1500,500-o),(960,540-o),(420,500-o),(-200,440-o*.7)]); Lw=cr([(-200,1380),(2120,1380),(2120,660+o*.7),(1500,600+o),(960,560+o),(420,600+o),(-200,660+o*.7)]); 
        for P,s,y in((U,1,1),(Lw,-1,-1)):
            for i in range(-6,7):
                X=960+i*150; h=(250 if abs(i)==2 else 130); yb=(530-o-abs(i)**1.5*4) if s>0 else (570+o+abs(i)**1.5*4); g.body(cr([(X-56,yb-s*50),(X+56,yb-s*50),(X+34,yb+s*h*.6),(X,yb+s*h),(X-34,yb+s*h*.6)]),CONCH,GOLD,4,.45,.1,20)
            g.body(P,'#7a1c20',GOLD,6,.6,.2,60); [g.ln([(200+i*260,(300-o if s>0 else 800+o)),(300+i*260,(350-o if s>0 else 760+o)),(420+i*260,(310-o if s>0 else 790+o))],8,'#4a0c10',.8,0,False) for i in range(6)]
    else:
        u=t-5; g.lx,g.ly=1350,420; sky(g,'#1a0f1e','#5a241e','#120a0e',h=900); look(g,960,540,1.+.015*u); g.push(-560,60,0,2.35); tiger(g,400,560,1.15,1,t,.55,.7); g.pop(); hills(g,960,20,4,'#160c10'); g.halo(420,860,240,'#ffca7a',.5); man(g,400,985,.92,1,LAPIS,'cloud',CORAL,hd=TSAS(mood=-.7,mouth='shout'),arm_=True,cape=CINN,R=(70,-222),held=sword(-1.1,130),lean=-.05,t=t*2); host(g,-300,300,900,.34,6,'wkb',t,-1,3,140); g.pop()
def d3(g,t):
    u=ss(6,8.4,t); g.lx,g.ly=960,520; g.f(rect(0,0,W,H),'#1a0406'); look(g,960,540,1.02+.008*t+.008*sin(t*5)); b=8*sin(t*3)
    g.rad(rect(-100,-100,W+100,H+100),'#d84a3a','#2a0608',960,560,1050); [g.f(circ(960,560,q,q*.72),c) for q,c in((330,'#6a1216'),(230,'#3a0a0e'),(140,'#140304'))]; [g.leaf(circ(960,560,q,q*.72),.5,3) for q in(330,230,140)]
    P=cr([(-200,-200),(2120,-200),(2120,200),(1500,250+b),(960,215+b),(420,250+b),(-200,200)]); g.body(P,'#b8302e',GOLD,5,.55,.2,40); [g.ln([(500+i*0,60+i*48+b),(960,20+i*48+b),(1420,60+i*48+b)],5,'#6a1418',.7,0,False) for i in range(4)]
    P=cr([(-200,1300),(2120,1300),(2120,900),(1500,880-b),(960,905-b),(420,880-b),(-200,900)]); g.body(P,'#a82a2c',GOLD,5,.55,.2,40); P=cr([(520,1200),(620,960),(800,890-b),(960,905-b),(1120,890-b),(1300,960),(1400,1200)]); g.body(P,'#d8605a',GOLD,4,.45,.2,30); g.ln([(960,915-b),(958,1010),(960,1150)],7,'#8a2a2c',.8,0,False)
    for i in range(8):
        x=[60,190,320,450,1470,1600,1730,1860][i]; c_=i in(2,3,4,5); h=250 if i in(2,5) else 120; g.body(cr([(x-52,212+b),(x+52,212+b),(x+30,220+h*.6+b),(x,220+h+b),(x-30,220+h*.6+b)]),'#f0e6cc',GOLD,4,.4,.2,14); h=210 if i in(3,4) else 110; g.body(cr([(x-50,900-b),(x+50,900-b),(x+28,890-h*.6-b),(x,890-h-b),(x-28,890-h*.6-b)]),'#e8dcc0',GOLD,4,.4,.2,14)
    g.halo(960,600,560,'#ffd070',.8,.3); man(g,960,905-b,2.12,1,CINN,'cloud',GOLD,hd=GES(mood=-.7,mouth='grim',op=1.1),arm_=True,cape=LAPIS,R=(150,-246),held=sword(-.35,130),rh='fist',Lh=(-140,-262),lh='open',t=t)
    if u>0: x0,y0=1330,470; g.f(limb([(x0,y0),(lerp(x0,1640,u),lerp(y0,330,u)),(lerp(x0,2000,u),lerp(y0,120,u))],[4,34*u,66*u]),'#fff6dc',1,None,3,1.); g.halo(1640,330,800*u,'#fff0c8',.9,.5)
    g.pop()
def knot(g,x,y,k=1.,c=CINN):
    g.push(x,y,0,k)
    for a in(0,1,2): b=-pi/2+a*2*pi/3; P=cr([(0,0),(44*cos(b-.55),44*sin(b-.55)),(66*cos(b),66*sin(b)),(44*cos(b+.55),44*sin(b+.55))]); g.leaf(P,1,17); g.f(P,c,0); g.c.drawPath(P,g._p(c,1,11)); g.m.drawPath(P,g._p('#000000',1,11))
    g.leaf(circ(0,0,15)); g.f(circ(0,0,9),c); g.pop()
# ================================================================= V
def e1(g,t):
    if t<6:
        g.lx,g.ly=960,480; g.f(rect(0,0,W,H),'#0d0a14'); g.halo(960,520,900,'#6a4a8a',.4); look(g,960,540,1.12-.015*t); 
        for x in(150,520,1400,1770): g.body(rect(x-34,-60,x+34,900),DCIN,GOLD,3.4,.5); g.pat(rect(x-34,-60,x+34,900),'cloud',1.1,.7)
        [g.body(cr([(x,-60),(x+s*230,-60),(x+s*190,200),(x+s*60,420),(x-s*10,700)]),'#2a2438',GOLD,3) for x,s in((560,1),(1360,-1))]; throne(g,960,850,1.35,'#2a2438'); man(g,960,860,2.05,1,ORP,'cloud',CINN,pose='sit',hd=GONMA(mood=1,mouth='sad',op=.6,look=(.3,.6),tear=.3+t*.2),R=(70,-104),Lh=(-70,-104),lean=.12,hrot=.18,t=t*.3)
        g.push(960,842,-.12); P=cr([(-330,4),(-300,-40),(-120,-62),(110,-76),(170,-50),(150,-12),(0,14),(-200,30)]); g.body(P,'#dfe6ee',GOLD,3.4,.45,.2,20); g.pat(P,'flower',1.,.6); face(g,196,-70,.42,1,-1.35,'#c4ccd4',fc='folkf0',fem=True,op=0,mouth='calm',neck=False); headgear(g,196,-70,.42,'cnlady',1,-1.35,c='#5a6a8a'); g.ln([(120,-60),(150,10),(130,90)],16,INK,1,0,False); g.pop(); r=rn(5); [lamp(g,r.uniform(40,1880),r.uniform(900,1010),r.uniform(1.2,2.4),t+i) for i in range(34)]; g.pop()
    else:
        g.lx,g.ly=960,260; sky(g,'#101628','#3a4060','#1a1a28',h=900); [palace(g,x,y,k,3,c,'#2a3a5a',.3) for x,y,k,c in((330,700,.9,SMOKE),(1590,700,.9,SMOKE),(700,690,1.,'#5a3a4a'),(1230,690,1.,'#5a3a4a'),(960,700,1.35,DCIN))]; g.f(rect(-10,696,W+10,H+10),'#1c1a26'); [crowd(g,-40+(i%2)*50,W+40,800+i*62,.62+.1*i,int(17-2.4*i),'bow' if i%2 else 'weep',1 if i%2 else -1,i+3) for i in range(4)]; r=rn(6); P=skia.Path(); [P.addPath(brush([(x,y),(x-3,y+26)],3)) for x,y in((r.uniform(0,W),(r.uniform(0,H)+t*500)%H) for i in range(150))]; g.f(P,'#a8b8d0',.4)
def dog(g,x,y,k=1.,c='#4a4048',flip=1):
    g.push(x,y,0,k,flip); g.body(cr([(-150,20),(-120,-40),(20,-54),(120,-40),(150,0),(90,36),(-90,40)]),c,GOLD,3); [g.body(limb([(a,20),(a+20,66),(a+50,80)],[15,10,8]),c,GOLD,2.4) for a in(-110,-70,60,100)]; g.body(cr([(110,-60),(150,-86),(200,-70),(270,-44),(280,-22),(220,-8),(150,-4),(112,-20)]),c,GOLD,3); g.body(cr([(130,-70),(112,-30),(140,14),(162,-20),(156,-64)]),mix(c,'#000000',.4),GOLD,2.4); g.ln([(196,-58),(210,-44)],5,INK,1,0,False); g.ln([(210,-58),(196,-44)],5,INK,1,0,False); g.f(circ(276,-36,10,8),INK); g.body(cr([(214,-10),(240,-10),(236,26),(220,30)]),ROSE,INK,2); g.ln([(-146,0),(-210,-20),(-240,-60)],14,c,1,0,False); g.pop()
def e2(g,t):
    g.lx,g.ly=900,420; tentin(g,'#3a2a4a',t); look(g,960,540,1.02+.012*t)
    if t<5:
        g.halo(560,560,500,'#ffb84a',.4); g.body(cr([(-60,900),(-40,700),(200,660),(1000,670),(1140,740),(1140,960),(-60,960)]),ORP,GOLD,5); g.pat(cr([(-60,900),(-40,700),(200,660),(1000,670),(1140,740),(1140,960),(-60,960)]),'cloud',1.4,.8); face(g,440,600,1.35,1,-1.1,'#e2bd92',fc='gonma',op=0,must=1.3,beard=1.9,jaw=.18,es=.85,mouth='smile',mood=.4,neck=False); headgear(g,440,600,1.35,'mian',1,-1.1,ORP); man(g,1420,1090,2.4,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',look=(-1,0),op=.9),R=(90,-172),Lh=(60,-150),rh='open',lh='open',t=t*3,heldl=lambda g,x,y:(g.push(x+30,y-4,-.1,.62),g.body(cr([(-190,0),(-160,-40),(60,-60),(170,-50),(190,-10),(60,22),(-120,24)]),'#dfe6ee',GOLD,3),face(g,226,-40,.40,1,-1.2,'#c4ccd4',fc='folkf0',fem=True,op=0,neck=False),headgear(g,226,-40,.40,'cnlady',1,-1.2,c='#5a6a8a'),g.pop()))
    else: u=t-5; o=0 if u<1. else 1.3; g.body(cr([(-100,1180),(-60,760),(300,690),(1700,700),(2000,780),(2020,1180)]),ORP,GOLD,5); g.pat(cr([(-100,1180),(-60,760),(300,690),(1700,700),(2000,780),(2020,1180)]),'cloud',1.6,.8); dog(g,1090,650,2.3); face(g,690,480,2.35,1,-.3,'#e2bd92',fc='gonma',op=o,must=1.3,beard=1.9,jaw=.18,es=.85,mouth='smile' if o==0 else 'shout',mood=.3 if o==0 else 1.,look=(1.,.4),neck=True); headgear(g,690,480,2.35,'mian',1,-.3,ORP); arm(g,(700,880),(1160,730),ORP,'cloud','#e2bd92',-1,w=(80,70,60,72),L=(280,260),h='open') if 0 else None; g.body(limb([(420,960),(760,900),(1080,770)],[90,78,60]),ORP,GOLD,4); g.pat(limb([(420,960),(760,900),(1080,770)],[90,78,60]),'cloud',1.4,.7); hand(g,1110,756,-.35,'#e2bd92','open',5.6)
    g.pop()
def e3(g,t):
    g.lx,g.ly=960,520; g.f(rect(0,0,W,H),'#08100e'); g.rad(rect(0,0,W,H),'#1a4a3a','#040806',960,520,1100); look(g,960,540,1.16-.012*t); r=rn(9); CS=[MALA,'#6a8a2a',TURQ,'#8a6a1a','#5a3a6a','#a8482a']
    for j in range(26):
        a=r.uniform(0,6.28); q=r.uniform(380,980); X,Y=960+q*1.05*cos(a),540+q*.62*sin(a); b=r.uniform(0,6.28); snake(g,[(X+i*85*cos(b+.9*sin(i*1.1+j)),Y+i*85*sin(b+.9*sin(i*1.1+j))) for i in range(6)],CS[j%6],r.uniform(17,34),t+j)
    for i in range(4): snake(g,[(700+k*125,800+i*24-14*sin(k*1.9+i)) for k in range(8)][::(1 if i%2 else -1)],CS[(i*2)%6],17,t*.6+i,True)
    g.halo(960,700,560,'#ffd27a',.45); snake(g,[(330,800),(300,730),(420,720),(560,735),(700,745),(760,800),(620,838),(450,826),(360,870)],JADE,62,t*.5,True); b=6*sin(t*1.6)
    P=cr([(700,720),(860,660-b),(1100,680-b),(1360,720),(1500,770),(1360,800),(900,800),(700,780)]); g.body(P,CINN,GOLD,4); g.pat(P,'cloud',1.3,.8); g.body(limb([(840,730),(960,700-b),(1060,740)],[34,30,22]),mix(CINN,'#000000',.15),GOLD,3); hand(g,1072,744,.4,'#cf8a56','open',2.2); g.body(cr([(1480,760),(1570,730),(1590,690),(1620,700),(1610,790),(1490,800)]),'#3a1c16',GOLD,3); face(g,650,640,1.05,1,-1.15+.02*sin(t*1.6),'#cf8a56',fc='geser',op=0,must=1,beard=.5,jaw=.1,bw_=1.25,mouth='smile',mood=.3,neck=False); headgear(g,650,640,1.05,'kegul',1,-1.15+.02*sin(t*1.6)); g.pop()
def e4(g,t):
    if t<5.8:
        g.lx,g.ly=960,300; g.f(rect(0,0,W,H),'#050408'); u=ss(.6,2.6,t); [rock(g,x,1160,560,h,'#1c1a26',s) for x,h,s in((120,1250,2),(1800,1250,5),(430,820,7),(1500,840,8))]; g.halo(500,300,760*u,'#ffa040',.85,.3); g.halo(1420,300,700*u,'#9ac0ff',.8,.3); look(g,960,560,1.02); 
        man(g,960,1010,2.35,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',look=(.3,-.4)),R=(150-70*(1-u),-262+60*(1-u)),Lh=(-150+70*(1-u),-262+60*(1-u)),rh='open',lh='open',bendR=-1,bendL=-1,cape=LAPIS,t=t); a,b=lerp(780,560,u),lerp(520,300,u); sun(g,a-30,b-30,110*max(.2,u),t,CINN,24); moon(g,lerp(1140,1370,u)+20,b-30,104*max(.2,u),1); g.pop()
    else:
        u=t-5.8; g.lx,g.ly=960,480; g.f(rect(0,0,W,H),'#0a1024'); k=ss(0,2,u)
        g.clip(rect(-10,-10,960,H+10)); waves(g,60,12,'#134a6a',t=t,k=1.4); g.pop(); g.clip(rect(960,-10,W+10,H+10)); g.f(rect(960,0,W,H),'#4a0c0a'); [flame(g,1000+i%6*180,560+i//6*330,1.9,t,i,n=7) for i in range(18)]; g.pop()
        Q=cr([(960,-200),(960+430*k,200),(960+520*k,620),(960+470*k,1300),(960-470*k,1300),(960-520*k,620),(960-430*k,200)]); g.f(Q,'#0d0a14'); g.leaf(Q,1,5); g.halo(960,560,540,'#ffd27a',.8,.2); g.clip(Q); rays(g,960,480,120,900,48,t,.5); g.pop(); man(g,960,1000,2.1,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=.5,mouth='smile'),R=(112,-196),Lh=(-108,-192),rh='open',lh='open',bendR=-1,bendL=-1,cape=LAPIS,t=t)
def e5(g,t):
    if t<5.8:
        g.lx,g.ly=1100,420; sky(g,'#24306a','#c87a6a','#f0c080',h=800); sun(g,420,300,80,t,CINN,24); [palace(g,x,1010,k,4,c,MALA if i%2 else LAPIS,.6) for i,(x,k,c) in enumerate(((180,.95,CINN),(620,.75,'#8a3a2a'),(1050,.62,CINN),(1420,.8,'#8a3a2a'),(1790,1.05,CINN)))]; cloudband(g,930,7,1.,'#7a5a86',seed=3,t=t); x,y=lerp(600,1330,t/5.8),lerp(560,400,t/5.8)+24*sin(t*2); L=[(-60,860),(220,700+20*sin(t)),(x-420,y+190+30*sin(t*1.4)),(x-200,y-10),(x-40,y+40)]; g.ln(L,15,CINN,1,0,False); g.ln(L,4); bird(g,x,y,2.,1,'parrot',t)
    else:
        u=t-5.8; g.lx,g.ly=960,420; tentin(g,'#7a1c24',t); g.halo(960,520,760,'#ffc060',.55); look(g,960,560,1.02+.012*u); man(g,1330,1040,2.25,-1,JADE,'flower',CINN,hd=GUNE(mood=.2,mouth='smile',op=.8,look=(.3,.3)),R=(110,-172),rh='open',shawl=CORAL,t=t); man(g,610,1040,2.35,1,CINN,'cloud',GOLD,hd=GES(mouth='smile',op=.8),R=(108,-168),rh='open',cape=LAPIS,t=t); L=[(700,560),(860,660),(900,640),(960,690),(1030,640),(1080,670),(1230,540)]; g.ln(L,13,CINN,1,0,False); g.ln(L,3.6); knot(g,960,640,1.); bird(g,960,420,.95,1,'parrot',t,sit=False); g.pop(); man(g,1790,1010,1.1,-1,ORP,'cloud',CINN,hd=GONMA(mood=1,mouth='open',op=1.3),R=(20,-196),rh='open',t=t)
# ================================================================= VI
def f1(g,t):
    g.lx,g.ly=500,420; B=[('#d8dde2','#8a98a8','#eef0ee'),('#e8b84a','#9a6a1a','#d8a030'),('#241a34','#0a0810','#1a1428')]; off=lerp(0,1900,ss(0,10.5,t))
    for i,(a,b,c) in enumerate(B): x=i*1300-off; g.clip(rect(x-40,-10,x+1300,H+10)); g.grad(rect(x-40,0,x+1300,H),a,b,0,0,0,H); g.push(x,0); hills(g,700,120,4+i,mix(c,'#000000',.2),GOLD); hills(g,860,40,7+i,mix(c,'#000000',.1),GOLD); g.pop(); g.pop()
    x=2*1300-off; g.halo(x+760,420,620,'#a81e14',.5); g.layer(.95) if 0 else None; mangas(g,x+760,900,.92,c='#2a1a4a',t=t,mouth=.4+.3*sin(t)); hills(g,970,20,3,'#0c0a14') if t>7 else hills(g,970,20,3,'#6a5a3a')
    [tree(g,q-off,900,.9,m,i,leaf=m is not None) for i,(q,m) in enumerate(((240,'#a8b4ac'),(1050,'#a8b4ac'),(1700,ORP),(2300,'#c88a2a')))]; man(g,640,960,1.75,1,MALA,'flower',ORP,hd=ARLAN(mood=.9,mouth='sad',tear=.3+t*.1),R=(34,-150),rh='open',shawl=IVORY,cape='#3a2a4a',t=t*1.6,lean=.05); snow(g,t,90,a=.7*(1-ss(3,6,t)))
def f2(g,t):
    if t<5.4:
        g.lx,g.ly=1000,480; tentin(g,'#3a3a2a',t); [lamp(g,x,860,2.2,t+x) for x in(140,330,1600,1790)]; look(g,960,540,1.02+.02*t); g.body(cr([(-100,1180),(0,840),(500,760),(1900,780),(2020,1180)]),CONCH,GOLD,4); g.push(960,560,-1.2+.0*t); face(g,0,0,2.5,1,0,'#b8a088',fc='tsoton',op=1.25,look=(.8*sin(t*2.2),.6*cos(t*1.7)),must=2.1,beard=1.5,jaw=-.24,long=.20,nz=1.5,es=.86,old=True,mouth='grim',hair='#6a5a56',neck=True,brow='#3a3236'); 
        g.push(0,0,0,2.5); g.f(cr([(-40,-22),(-14,-22),(10,-16),(8,6),(-14,6),(-38,6)]),'#b8a088'); g.ln([(-34,0),(-14,5),(10,-1)],7,INK,1,0,False); [g.ln([(a,3),(a-2,10)],3,INK,1,0,False) for a in(-28,-14,0)]; g.pop(); headgear(g,0,0,2.5,'fox',1,0,DVIO); g.pop(); fx,fy=960+330*sin(t*2.2),330+150*cos(t*1.7*1.3); g.push(fx,fy,t*2); g.f(circ(0,0,15,10),INK); [g.f(circ(s*12,-10,13,6),'#c8d8e8',.8) for s in(-1,1)]; g.leaf(circ(0,0,15,10),1,2); g.pop(); g.pop()
    else:
        u=t-5.4; g.lx,g.ly=960,640; sky(g,'#1a1430','#5a2a3a','#1a0f14',h=900); hills(g,800,80,6,'#1c1424'); [tree(g,x,900,1.7,None,3,leaf=False) for x in(330,1590)]; g.ln([(330,520),(960,560),(1590,520)],12,UMB); flame(g,960,960,2.2,t,3,n=9); y=430-60*abs(sin(u*5)); man(g,960,y+390,1.35,1,DVIO,'lat',ORP,hd=TSOTON(mouth='shout',mood=1.,op=1.5),pose='run',R=(86,-280),Lh=(-86,-280),rh='open',lh='open',bendR=-1,bendL=-1,t=t*6); g.ln([(960,540),(960,y+210)],7,UMB); [g.body(limb([(700+i*60,990-(i%2)*30),(860+i*60,950+(i%2)*20)],[14,14],2),UMB,GOLD,2.4) for i in range(7)]; man(g,330,1010,1.5,1,CINN,'cloud',GOLD,hd=GES(mouth='smirk'),arm_=True,cape=LAPIS,R=(76,-160),held=lambda g,x,y:(g.body(limb([(x-20,y+30),(x+40,y-60)],[5,5],2),UMB,GOLD,2),flame(g,x+42,y-56,.3,t,1)),t=t); sparks(g,960,900,t,90,3,500,900); crowd(g,1300,1880,1000,.95,5,'laugh',-1,8,t)
def f3(g,t):
    g.lx,g.ly=1300,300; sky(g,'#0a1030','#3a2a6a','#8a3a4a',stars=220,t=t,h=900); moon(g,300,200,76,.7); hills(g,820,90,4,'#1a1838'); g.halo(1200,460,700,'#7a4ab0',.4); u=ss(6.6,7.6,t); w=ss(7.7,9.9,t); w*=w; g.push(1180+10*sin(t)-40*w,1010+370*w,.10*u*(1-w)-.30*w,2.75,-1); bull(g,0,0,1.,1,'#1a1624',t,.0+.12*sin(t),True,1.35); g.pop(); d=ss(9.3,10.4,t); [g.f(circ(620+i*130+(i-4)*50*d,930-70*d-20*(i%3),40+110*d),'#8a7aa8',.34*ss(9.2,9.7,t)*(1-.55*d),None,26) for i in range(9) if d>0]; hills(g,950,26,9,'#120f1e'); hills(g,1010,14,3,'#0c0a14'); 
    [g.f(circ(640-60*i-40*(t%1.5),650+30*i,50+30*i),'#c8b8d8',.16*(1-w),None,22) for i in range(4)]
    horse(g,250,1010,.8,1,'bay',0,'rear' if t>4 else 'stand',t=t,rider=rider(CINN,hd=GES(mood=-.6),cape=LAPIS,held=bow(-.3,1.,.6,t<6),R=(76,-120),t=t)); x1,y1=752,318
    if t>6: v=ss(6,7,t); x,y=lerp(330,x1,v),lerp(700,y1,v); g.ln([(330,700),((330+x)/2,(700+y)/2-4),(x,y)],14,IVORY,1-ss(7.2,7.9,t),.6*(1-ss(7.2,7.9,t))); g.halo(x,y,200+240*u,'#fff0c8',.9*(1-ss(7.6,8.6,t)),.6*(1-ss(7.6,8.6,t))); 
    if u and w<.4: rays(g,x1,y1,20,420*u,20,t,.9*(1-ss(7.6,8.5,t)),IVORY,.5)
def f4(g,t):
    g.lx,g.ly=960,480; k=abs(sin(t*.8)); gap=lerp(150,440,k) if t<7 else lerp(lerp(150,440,abs(sin(5.6))),40,ss(7,9,t)); sky(g,'#3a5a9a','#c8d0d8','#e8b87a',h=1000); g.halo(960,460,700,'#fff0c8',.8,.3); waves(g,900,3,'#2a5a6a',t=t); 
    if t>3.4: v=ss(4,9,t); horse(g,960-420*(1-out(3.4,4.8,t)),1000,lerp(.55,1.25,v),1,'bay',t*7,'gallop',t=t,rider=rider(CINN,hd=GES(mouth='grim'),cape=LAPIS,t=t,lean=.34,R=(70,-90)),eye_='wild')
    for s in(-1,1):
        g.push(960+s*(gap+0),0,0,1,-s); P=cr([(0,1200),(-14,930),(26,800),(-20,640),(40,500),(-10,330),(50,160),(10,-100),(-1100,-100),(-1100,1200)]) if 0 else poly([(0,1200),(-14,930),(30,800),(-20,640),(44,500),(-10,330),(54,160),(10,-100),(-1100,-100),(-1100,1200)]); g.body(P,'#4a4252',GOLD,5,.6,.25,60); r=rn(3 if s<0 else 5)
        for i in range(26): X,Y=-r.uniform(40,860),r.uniform(0,1000); g.ln([(X,Y),(X+40,Y+70),(X+10,Y+150),(X+60,Y+220)],6,GOLD,.45)
        mood=1; g.push(-330,420); [g.body(circ(a,-60,62,40),'#1a141e',GOLD,4) for a in(-90,90)]; [g.f(circ(a+16,-52,18),'#ff8a2a',1,None,0,.8) for a in(-90,90)]; [g.body(poly([(a*.25,-110),(a*1.7,-190),(a*1.8,-140),(a*.4,-70)]),'#5e5468',GOLD,4) for a in(-90,90)]; g.body(poly([(-26,-60),(30,-60),(60,60),(-50,60)]),'#5e5468',GOLD,4); M=poly([(-130,120),(150,110),(130,220),(-110,230)]); g.f(M,'#120a10'); g.leaf(M,1,4); [g.body(poly([(-120+i*54,120),(-76+i*54,118),(-98+i*54,170)]),'#8a8094',GOLD,2.4) for i in range(5)]; g.pop(); g.pop()
    if t>7: r=rn(8); [(g.push(960+r.uniform(-260,260),r.uniform(-1300,-40)+300*(t-7)+190*(t-7)**2,r.uniform(0,3)+t*1.5),g.body(poly([(-26,-14),(18,-24),(30,10),(-10,22)]),'#5e5468',GOLD,2.4),g.pop()) for i in range(22)]
def f5(g,t):
    g.lx,g.ly=960,900 if t<4 else 420; g.f(rect(0,0,W,H),'#140c1c'); g.halo(960,380,900,'#7a1a2a',.6); tilt=lerp(560,520,ss(0,10,t)); look(g,960,540,1.02)
    for x in(130,1790): g.body(rect(x-46,-60,x+46,690),DCIN,GOLD,4); g.pat(rect(x-46,-60,x+46,690),'cloud',1.2,.7)
    mangas(g,960,700,.98,c='#3a2a6a',t=t,mouth=.05,smell=.5+.5*sin(t*6),look=.4*sin(t*1.3)); g.f(poly([(-60,680),(1980,680),(1980,1140),(-60,1140)]),'#24161a'); g.leaf(poly([(-60,680),(1980,680)],False),1,5); g.pat(rect(-60,684,1980,712),'lat',1.,.8); r=rn(3); [g.ln([(X,Y),(X+40,Y+6),(X+90,Y-4)],4,GOLD,.25) for X,Y in((r.uniform(-60,1900),r.uniform(730,1080)) for i in range(60))]
    Pt=cr([(760,712),(1160,712),(1230,800),(1210,990),(960,1050),(710,990),(690,800)]); g.f(Pt,'#08050a'); g.leaf(Pt,1,4); g.clip(Pt); g.halo(960,860,300,'#ffc060',.75,.2); man(g,960,1130,1.35,1,CINN,'cloud',GOLD,hd=GES(hat='helm',op=1.35,look=(.1,-1),mouth='grim',mood=.2),arm_=True,R=(10,-196),held=sword(-1.0,90),t=0) ; g.pop(); g.body(rect(800,694,1120,722,6),CONCH,GOLD,3); hearth(g,960,650,1.05,t); man(g,1420,690,1.0,-1,MALA,'flower',ORP,hd=ARLAN(op=1.3,mood=.9,look=(.4,.4)),R=(30,-150),rh='open',t=t); g.pop()
def f6(g,t):
    g.lx,g.ly=960,460; sky(g,'#1a0410','#4a0a1a','#0c0408',h=1000); g.halo(960,500,800,'#a81e2a',.4); hills(g,840,40,5,'#1c0a12'); hb=lambda i:.6+.4*max(0,sin(t*4+i))**4
    for i in range(9): x=110+i*214; d=abs(x-960)/900; tree(g,x,900-40*(i%2),1.75-.3*(i%2),CINN if i%2 else '#8a1420',i,DCIN,sway=5*sin(t+i))
    def soul(x,y,i): g.halo(x,y,110,'#ffd070',.8*hb(i),.5); g.leaf(circ(x,y,13*hb(i)),1,0,IVORY,glow=.8)
    if t<6.4:
        look(g,960,640,1.08); bull(g,520,1000,1.25,1,'#efe6d8',t,.3,False,.9); bull(g,1400,1000,1.25,-1,'#15111c',t,.3,False,.9); soul(500,790,0); soul(1420,790,1); g.pop()
    else:
        look(g,960,600,1.08); [ (deer(g,x,980+y,1.25,f,ORP if i!=1 else '#e8dcc8',t),soul(x-4*f,980+y-125,i)) for i,(x,y,f) in enumerate(((250,0,1),(520,30,1),(1660,10,-1)))]; [(cloud(g,x,y+80,.5,'#5a1424'),man(g,x,y+80,.85,1 if i<1 else -1,[CORAL,PINK,ROSE][i],'flower',GOLD,pose='sit',hd=DAG(hc=CINN,op=.3,mouth='smile'),shawl=IVORY,t=t+i),soul(x,y-30,i+3)) for i,(x,y) in enumerate(((860,430),(1130,330),(1370,470)))]; g.pop()
def f7(g,t):
    g.lx,g.ly=960,420; cuts=0 if t<4.5 else min(9,int((t-4.5)/.62)+1); sky(g,'#16040c','#5a0e14','#0c0408',h=1000); rays(g,960,430,240,1500,64,t,.22,CINN); look(g,960,500+8*sin(t*17)*(t>4.5),1.04); [flame(g,x,1060,1.7,t,i,n=7) for i,x in enumerate((60,420,1500,1860))]; mangas(g,960,1010,1.42,c='#3a2a6a',t=t*1.6,mouth=1.,cuts=cuts,claw=.5+.5*sin(t*3),age=lambda i:t-4.5-.62*i); g.pop()
    if t<4.5: man(g,330,1040,1.05,1,CINN,'cloud',GOLD,hd=GES(mood=-.7,mouth='grim'),arm_=True,cape=LAPIS,R=(74,-210),held=sword(-1.1,140),t=t*2)
    else: u=(t*.8)%1; x,y=lerp(520,1400,.5+.42*sin(t*2)),560-60*sin(t*4); g.f(cr([(x-430,y+190),(x-160,y-150),(x+260,y-230),(x-90,y-80)]),'#fff4dc',.8,None,2,.9); g.push(x,y+140,-.2); man(g,0,0,1.25,1,CINN,'cloud',GOLD,hd=GES(mood=-.8,mouth='shout'),arm_=True,cape=LAPIS,pose='run',R=(86,-250),held=sword(-.8,190),t=t*4); g.pop(); sparks(g,960,700,t*2,90,4,800,600)
def f8(g,t):
    if t<4.6: 
        g.lx,g.ly=960,640; tentin(g,'#24403a',t); look(g,960,540,1.+.02*t); man(g,1040,2520,7.4,-1,MALA,'flower',ORP,hd=ARLAN(mood=.9,mouth='sad',op=.8,look=(.4,.4)),t=t); k=1.+.06*t; g.push(760,800,0,k); [hand(g,s*190,40,pi if s>0 else 0,'#efc6a0','open',5) for s in(-1,1)]; P=cr([(-210,-70),(210,-70),(150,90),(60,140),(-60,140),(-150,90)]); g.leaf(P); g.leaf(rect(-80,140,80,164,8)); g.pat(P,'cloud',1.4,.8,DGOLD); g.f(circ(0,-70,210,46),'#0c0508'); g.leaf(circ(0,-70,210,46),1,8); g.halo(0,-90,260,'#4a1a6a',.6); [g.ln([(-60+i*60,-90),(-80+i*60+20*sin(t+i),-170),(-50+i*60,-250),(-90+i*60+20*sin(t*1.3+i),-330)],16,'#6a4a8a',.5,0,False) for i in range(3)]; g.pop(); g.pop()
    elif t<7.4: u=t-4.6; g.lx,g.ly=960,460; g.f(rect(0,0,W,H),'#0c0a14'); g.halo(960,480,800,'#5a3a8a',.4); look(g,960,540,1.02); man(g,920,3560,12.2,1,CINN,'cloud',GOLD,hd=GES(op=lerp(.95,.55,ss(0,2,u)),mood=.3,look=(0,0),mouth='calm'),t=t); g.pop(); P=skia.Path(); 
    else:
        u=t-7.4; g.lx,g.ly=1300,360; sky(g,'#26324e','#8a98b4','#c8ccd8',h=800); hills(g,660,130,4,'#7a88a4',SILV); hills(g,800,60,8,'#a8b2c4',SILV); ger(g,1420,900,2.1,'#dfe4ea',DMAL,True,t); g.halo(1420,850,160,'#ffb84a',.6); horse(g,620,960,1.5,1,'bay',0,'stand',.32,.2,t=t,eye_='sad'); s=.35+.13*u; P=cr([(500,680),(560,655),(640,640),(700,655),(720,690),(640,672),(560,690)]); g.body(P,'#eef2f8',SILV,2); hills(g,960,24,3,'#e4e8f0',SILV); snow(g,t,420,a=.95,k=1.4); [g.ln([(180,850+0),(180,850-i*0-0)],1) for i in range(0)]
        for i in range(9): moon(g,300+i*165,250-95*sin(i*pi/8),25,1,ss(i*.35,i*.35+.3,u))
# ================================================================= VII
def worldmap(g,t,a=1.):
    g.f(rect(0,0,W,H),'#0e1020'); g.leaf(rect(50,40,W-50,H-40),.8,4); g.leaf(rect(66,56,W-66,H-56),.6,1.6); L=[cr([(180,300),(420,180),(760,220),(1000,140),(1360,190),(1700,170),(1780,420),(1640,640),(1480,800),(1160,820),(900,900),(640,820),(420,780),(220,600)])]; g.body(L[0],'#1c3a3a',GOLD,3,.35,.15,30); [g.ln([(300+i*60,420+i*50),(520+i*70,400+i*60),(700+i*80,470+i*40),(900+i*90,430+i*50)],5,AZUR,.8,0,False) for i in range(4)]
    r=rn(5); [peak(g,r.uniform(400,1600),r.uniform(320,760),110,70,'#3a4a6a',seed=i) for i in range(16)]
def g1(g,t):
    if t<5.6:
        g.lx,g.ly=960,480; worldmap(g,t); u=ss(.3,5.6,t)
        for i,(a,k,kd) in enumerate(((-2.5,1.1,'hawk'),(-.6,1.1,'parrot'),(.5,1.1,'peacock'),(2.6,1.2,'raven'))): d=80+620*u; x,y=960+d*cos(a),520+d*.62*sin(a); g.ln([(960,520),((960+x)/2,(520+y)/2-30),(x,y)],5,GOLD,.6); bird(g,x,y,k*1.25,1 if cos(a)>0 else -1,kd,t+i)
        [ger(g,960+q*100,570+abs(q)*20,.5,c,CINN,False,t) for q,c in((-1,ORP),(1,'#2a2632'),(0,CONCH))]
    else:
        u=t-5.6; g.lx,g.ly=960,420; tentin(g,'#8a8478',t); look(g,960,540,1.02+.012*u); throne(g,880,1040,1.9,'#d8d2c4'); man(g,880,2160,6.2,1,CONCH,'cloud',GOLD,hd=WHITE(mood=-.6,mouth='smirk',look=(1.,-.2),op=1.),t=t); g.push(1470,540); bird(g,0,0,3.1,-1,'raven',t,None,0,True); g.pop(); g.pop()
def g2(g,t):
    g.lx,g.ly=960,300; sky(g,'#080c22','#1c2250','#3a1a2a',stars=260,t=t,h=900); r=rn(4)
    for i in range(26): u=(t*.35+r.random())%1; x0,y0=r.uniform(0,1900),r.uniform(-100,200); x,y=x0-260*u,y0+620*u; g.ln([(x+120*(1-u*.3),y-280*(1-u*.3)),(x+40,y-90),(x,y)],7,IVORY,.8*(1-u*.4),.6); spark(g,x,y,12,a=1-u*.3)
    hills(g,690,110,5,'#1a1a3a'); 
    for j,(c,k,y,x0,x1) in enumerate((('w',.44,730,-60,760),('y',.44,730,660,1330),('k',.44,730,1230,2000),('w',.62,820,-60,760),('y',.62,820,640,1340),('k',.62,820,1220,2020),('w',.85,935,-60,740),('y',.85,935,640,1330),('k',.85,935,1220,2020))): 
        hills(g,y+16,14,j,mix('#1c1830','#0a0810',j/9)) if j%3==0 else None; host(g,x0,x1,y,k,int(9-.6*j),c,t,1,j,20); [banner(g,x0+100+q*230,y,k*.95,{'w':CONCH,'y':ORP,'k':'#2a2632'}[c],t+q,360) for q in range(3)]
    [lamp(g,40+i*92,770+(i*37)%180,1.1,t+i) for i in range(21)]
def stoneman(g,x,y,k,i,t):
    g.push(x,y,0,k); rock(g,0,10,130,230,'#6a6478',i); rock(g,4,-196,74,84,'#7a7488',i+4); headgear(g,0,-226,.42,'steel',1,.06*(-1)**i,[CINN,LAPIS,MALA][i%3],t); P=cr([(-60,-170),(0,-186),(58,-170),(66,-60),(0,-40),(-66,-60)]); g.body(P,'#2a2a34',GOLD,2.4); g.pat(P,'scale',.8,.95,'#d8c48a',.3); spear(-1.5,130,170)(g,70,-100); g.pop()
def g3(g,t):
    if t<5: g.lx,g.ly=960,360; sky(g,'#3a1a3a','#b85a3a','#f0b060',h=860); sun(g,960,560,150,t,CINN,36); hills(g,760,50,4,'#2a1424'); look(g,960,560,1.1-.012*t); hills(g,900,24,7,'#160c18'); [horse(g,x,900+y,1.3,f,c,0,'rear' if i==1 else 'stand',t=t,wings=w,cloth=cl,rider=rider(cl,hd=h,cape=cp,held=hl,R=(54,-138),t=t)) for i,(x,y,f,c,w,cl,h,cp,hl) in enumerate(((470,6,1,'blue',0,MALA,SHUUM(mood=-.4),ORP,spear(-1.3,150,80)),(960,-6,1,'grey',1,LAPIS,TSAS(mood=-.6,mouth='shout'),CINN,sword(-1.2,140)),(1450,6,-1,'dun',0,VIOL,NANCH(mood=-.3),TURQ,bow(0,1.,arrow=False))))]; g.pop()
    else: u=t-5; g.lx,g.ly=960,380; sky(g,'#2a1a3a','#a8503a','#e8a860',h=860); hills(g,720,70,4,'#3a1c2c'); hills(g,920,18,7,'#1c1018'); off=130*u; [stoneman(g,-40+i*250+(140 if j else 0)-off*(.7 if j==0 else 1)+200,860+110*j,1.05+.55*j,i+j,t) for j in(0,1) for i in range(11 if j==0 else 9)]; [banner(g,140+i*420-off,860,1.4,[CINN,LAPIS,ORP][i%3],t+i,360) for i in range(6)]; man(g,1700-off*.5,1010,1.3,-1,VIOL,'cloud',CORAL,hd=NANCH(mouth='laugh'),arm_=True,R=(66,-190),rh='open',t=t)
def g4(g,t):
    if t<5.4: g.lx,g.ly=960,500; g.f(rect(0,0,W,H),'#0c0810'); g.halo(960,620,760,'#ff9a3a',.5); look(g,960,540,1.02+.012*t); man(g,560,2060,6.,1,DVIO,'lat',ORP,hd=TSOTON(mouth='smirk',mood=-.7,look=(.9,0)),R=(30,-140),t=t); man(g,1400,2110,6.,-1,CONCH,'cloud',GOLD,hd=WHITE(mood=-.7,look=(.6,0)),t=t); lamp(g,975,850,5.,t); g.pop()
    else:
        u=t-5.4; g.lx,g.ly=500,340; sky(g,'#2a1420','#8a3a2a','#d8904a',h=820); hills(g,760,60,4,'#2a141c'); host(g,900,2100,790,.5,14,'wyk',t,-1,3,40); hills(g,930,24,7,'#1a0e14'); 
        r=rn(6)
        for i in range(13): x,y=r.uniform(60,1880),r.uniform(850,990); d=ss(i*.35,i*.35+1.2,u) if i%2 else 1; g.push(x,y,1.35*d*(1 if i%3 else -1)); banner(g,0,0,.95,[CINN,LAPIS,MALA,ORP][i%4],t+i,300); g.pop()
        g.push(500,1000,-.06*sin(u)); horse(g,0,0,1.2,1,'red',t*4,'gallop',t=t,rider=rider(MALA,hd=dict(fc='folk2',sk=BRONZE,must=1.4,beard=.8,hat='steel',hc=MALA,op=.45,mouth='shout',mood=.2),lean=-.12,held=sword(-1.8,120),cape=ORP,t=t)); g.pop(); grass(g,-20,W+20,1080,90,110,'#3a1c1c',3,t); [horse(g,x,880,.55,f,c,0,'stand',.4,.2,t=t) for x,f,c in((1250,1,'dun'),(1560,-1,'grey'))]
def g5(g,t):
    big=1-ss(6,10,t); g.lx,g.ly=960,480; sky(g,'#14060c','#5a140e','#0c0508',h=900); hills(g,740,70,5,'#1c0a10')
    if t<6.6:
        host(g,-100,640,800,.55,6,'wk',t,-1,3,160); host(g,1300,2060,800,.55,6,'yk',t,1,4,160); hills(g,920,20,8,'#160a0e'); [flame(g,x,960,1.25+.5*sin(i*2.1),t,i,n=6) for i,x in enumerate(range(-20,1960,150))]
        look(g,960,600,1.06); flame(g,840,1000,2.3,t,2,n=11,w=1.9); horse(g,780,990,1.7,1,('#c8301a','#ffb030'),t*4,'gallop',t=t,glow=.6,eye_='wild',cloth=ORP,rider=rider(CINN,hd=BUTA(mood=-.7,mouth='shout',hair='#7a1a10'),cape=ORP,arm_=False,R=(74,-150),held=ladle(-.35+.2*sin(t*3),60),t=t)); r=rn(6)
        for q in range(26): v=((t*.55)+q/26)%1; x=1130+v*r.uniform(300,820); y=430-520*v*(1-v)*r.uniform(.6,1.2)+430*v*v; g.halo(x,y,60,'#ff8a2a',.7,.5); g.f(circ(x,y,7+7*(1-v)),'#ffd25a',1,None,0,.8)
        sparks(g,960,980,t,160,2,900,1000); g.pop()
    else: hills(g,900,20,8,'#120a10'); g.halo(960,880,420,'#e8541c',.5); [g.f(circ(960+60*sin(i*2.+t*.3),840-i*90,70+26*i),'#6a606a',.20,None,26) for i in range(8)]; man(g,960,960,1.5,1,'#4a1a14','cloud',ORP,pose='kneel',hd=BUTA(sk='#a8543a',mood=.9,mouth='sad',op=.2,hair='#3a1a14'),lean=.35,R=(50,-110),t=t*.4,hrot=.3); flame(g,1150,960,.34,t,2); sparks(g,1100,960,t,40,2,200,500); [banner(g,x,960,.9,'#3a1c1c',t*.5,280) for x in(500,1500)]
def g6(g,t):
    if t<7: g.lx,g.ly=760,360; sky(g,'#1c0c18','#6a1c24','#2a0c14',h=760); moon(g,1480,200,90,1); hills(g,640,110,4,'#24101c'); [banner(g,x,690,.6,'#4a1a20',t+x,300) for x in(1240,1420,1700)]; hills(g,740,24,3,'#1a0c14'); waves(g,790,5,'#7a1218',t=t*.7,k=1.05,hi='#d8402a'); man(g,800,900,2.3,1,LAPIS,'cloud',CORAL,pose='kneel',hd=TSAS(op=.4,mood=.9,mouth='open'),arm_=True,cape=CINN,lean=.42,R=(96,-104),Lh=(76,-96),rh='open',lh='open',t=t*.5,hrot=.16); waves(g,960,3,'#6a0e14',t=t*.8,k=1.2,hi='#c8302a'); horse(g,240,800,1.05,1,'grey',0,'stand',.25,.1,t=t,wings=1,cloth=LAPIS,eye_='sad')
    else:
        u=t-7; g.lx,g.ly=960,460; sky(g,'#141828','#4a4a60','#8a7a80',h=800); hills(g,680,90,4,'#2a2a3a',SILV); hills(g,860,30,8,'#a8a8b8',SILV); look(g,960,600,1.+.015*u); horse(g,1040,930,1.75,-1,'grey',0,'stand',.5,.25,t=t*.5,wings=1,cloth=LAPIS,eye_='sad',tear=u*.3); g.halo(560,850,260,'#9ac0ff',.4); headgear(g,560,930,1.1,'hawk',1,.35,LAPIS,t); g.push(500,960,.1); sword(0,300)(g,-60,20); g.pop(); snow(g,t,260,a=.85,k=1.2); hills(g,985,14,3,'#c8ccd8',SILV); g.pop()
def g7(g,t):
    if t<5.4: g.lx,g.ly=700,360; sky(g,'#2a1a4a','#c85a4a','#f0b86a',h=820); [peak(g,x,930,800,h+70,'#3a3a6a',seed=i) for i,(x,h) in enumerate(((1100,330),(1500,470),(1880,380)))]; hills(g,890,30,4,'#241428'); man(g,430,1010,2.3,1,CINN,'flower',TURQ,hd=ROGMO(mood=.7,mouth='calm',look=(.6,-.6),tear=.4),R=(-10,-214),Lh=(78,-226),heldl=lambda g,x,y:(g.push(x,y,-.45,1.2),g.body(limb([(-20,-84),(4,-44),(10,0),(4,44),(-20,84)],[2.5,5,6,5,2.5]),UMB,GOLD,2.2),g.ln([(-20,-84),(-20,84)],1.8,IVORY,1,0,False),g.pop()),shawl=JADE,t=t); u=ss(1.,5,t); x,y=lerp(700,1640,u),lerp(420,150,u)-60*sin(u*pi); g.ln([(660,440),((660+x)/2,(440+y)/2-60),(x,y)],7,IVORY,.7,.5); g.push(x,y,-.25+.4*u); arrowg(g,-90,0,0,190,1.4); g.body(cr([(-60,8),(30,8),(34,46),(-56,46)]),IVORY,GOLD,2.4); [g.ln([(-46,18+i*9),(20,18+i*9)],3,INK,1,0,False) for i in range(3)]; g.pop()
    else: u=t-5.4; g.lx,g.ly=1200,460; sky(g,'#1a0a14','#8a2a1c','#e8803a',h=900); [ (ger(g,x,760,.95,'#a89a88',DCIN,False,t),flame(g,x,750,1.35,t,i)) for i,x in enumerate((1180,1480,1780))]; host(g,900,2000,850,.55,8,'wyk',t,-1,3,30); hills(g,910,20,6,'#1c0c12'); look(g,960,540,1.+.014*u); man(g,700,2100,6.,1,CINN,'flower',TURQ,hd=ROGMO(mood=1.,mouth='sad',look=(1.,0),tear=.3+u*.2,op=.85),t=t); [g.body(limb([(80+i*250,700),(80+i*250,1200)],[17,17],2),UMB,GOLD,4) for i in range(6)]; g.body(limb([(-60,800),(1500,800)],[24,24],2),UMB,GOLD,4); sparks(g,1300,900,t,90,3,800,900); g.pop()
# ================================================================= VIII
def h1(g,t):
    if t<6:
        g.lx,g.ly=960,360; sky(g,'#1c2446','#5a6a94','#b8a890',h=900); cloudband(g,150,6,1.5,'#4a5888',seed=2,t=t,sp=12); hills(g,800,90,4,'#2a3a5a'); hills(g,920,30,8,'#1c2a3e'); [bird(g,x+34*t,y+16*sin(t+i),1.7,1,'crane',t+i*.8) for i,(x,y) in enumerate(((560,330),(860,230),(1040,420)))]; r=rn(3); WD=['Гэсэр','Рогмо','Лин','минь','эх','Цас','буц','нутаг','санаарай']
        for i in range(46): x=r.uniform(20,1900); y=(r.uniform(0,H)+t*(120+10*(i%5)))%1050-20; P,_=textpath(WD[i%9],r.uniform(24,44),x,y); g.leaf(P,.85*ss(130,300,y),0,GOLD,glow=.3)
        P=skia.Path(); [P.addPath(poly([(x,y),(x+2,y),(x-3,y+44),(x-4,y+44)])) for x,y in((r.uniform(0,W),(r.uniform(0,H)+t*800)%H) for i in range(120))]; g.f(P,'#c8d8f0',.35); man(g,960,985,1.2,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=.5,look=(0,-1)),R=(70,-200),Lh=(-70,-200),rh='open',lh='open',t=t)
    else:
        u=t-6; k=ss(1.4,4,u); g.lx,g.ly=1050,440; sky(g,'#141a34','#3a3a5a','#1a1420'); g.halo(1000,470,900,'#ffb84a',.55*k); look(g,960,540,1.02+.01*t); horse(g,40,2080,4.7,1,'bay',0,'stand',.05,.12,t=t*.6,eye_='sad',tear=u*.33,tack=True); man(g,1400,3230,10.6,-1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=lerp(.55,1.2,k),mood=.8*k,look=(.7,0),tear=.35*k,mouth='open' if k>.6 else 'calm'),t=t); g.pop()
def h2(g,t):
    k=ss(4.8,6.4,t); g.lx,g.ly=960,360; sky(g,'#6a6a7a','#b8a898','#d8b880',h=900); hills(g,640,40,3,'#8a7a66'); hills(g,760,24,9,'#6a5a48'); P=poly([(-100,1200),(700,1200),(1010,640),(985,640)]); g.f(P,'#c8ac84',.8); g.leaf(P,.7,2); look(g,960,600,1.+.10*k)
    [ger(g,x,740,.42,'#8a8074',UMB,False) for x in(300,1500)]; grass(g,-20,W+20,1000,40,120,'#8a7a4a',5,t)
    if t<5.2: man(g,1010+12*t,900,1.35,1,'#4a5a4a',None,UMB,hd=MOMO(mood=1,op=.6,tear=.4,mouth='sad'),R=(56,-130),held=staff(-1.45,110),lean=.38,t=t); horse(g,120+40*t,820,.5,1,'bay',t*5,'gallop',t=t,rider=rider(CINN,hd=GES(),cape=LAPIS,t=t))
    else: horse(g,420,960,1.6,1,'bay',0,'stand',.3,.15,t=t,eye_='sad'); man(g,860,990,2.05,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=.05,mood=.9,mouth='sad',tear=.4),R=(100,-150),Lh=(96,-196),rh='open',lh='open',lean=.10,cape=LAPIS,t=t,bendR=-1); man(g,1010,990,1.65,-1,'#4a5a4a',None,UMB,hd=MOMO(mood=1,op=.05,mouth='smile',tear=.4),R=(66,-176),rh='open',lean=.16,t=t); 
    g.pop()
GULP=np.cumsum([.2]+[.93*x for x in(1.4,.98,.7,.55,.45,.4,.36,.34,.32)])      # nine swallows, each quicker than the one before
def gulp(g,t,u):      # h3: the horse swallows Цотон, he flies out behind, over its back, and lands before it again
    n=int(np.searchsorted(GULP,u,'right'))-1; v=0. if n<0 else 1. if n>8 else (u-GULP[n])/(GULP[n+1]-GULP[n]); F=(1450,880); end=n>=9 or(n==8 and v>.62)
    q=0 if n<0 or n>8 else ss(0,.24,v)*(1-ss(.3,.52,v)); nk,hd=lerp(-.02,.62,q),lerp(.02,-.12,q); dip=10*sin(pi*min(1,max(0,(v-.3)/.4))) if 0<=n<9 else 0
    c1,s1=cos(nk),sin(nk); hx,hy=84+56*c1+122*s1,-34+56*s1-122*c1; r=nk+hd+.62; M=(800+2.2*(hx+92*cos(r)-8*sin(r)),985+2.2*(-205+hy+92*sin(r)+8*cos(r)))
    for i in range(9): x=560+(i-4)*66; on=i<n or(i==n and v>.95) or n>8; g.f(circ(x,150,22),'#1a1420',.8); g.leaf(circ(x,150,22),.8,2.5); g.leaf(circ(x,150,17),1) if on else None      # counts the nine
    horse(g,800,985+dip*.4,2.2,1,'bay',0,'stand',nk,hd,t=t,eye_='wild' if q<.4 else 'calm',mouth=1.2*q)
    who=lambda X,Y,rot,k: (g.push(X,Y,rot,k),man(g,0,90,1.35,-1,DVIO,'lat',ORP,hd=TSOTON(mouth='shout',op=1.5,mood=1.),pose='run',R=(90,-250),Lh=(-90,-250),rh='open',lh='open',bendR=-1,bendL=-1,t=t*4),g.pop())
    if n<0 or(n<9 and v<.3): w=ss(.08,.3,v) if n>=0 else 0; who(lerp(F[0],M[0],w),lerp(F[1],M[1],w)-60*sin(pi*w),-.9*w,lerp(1,.16,w))
    elif n<9 and v<.62:
        w=(v-.3)/.32; N=(985,560); C=(900,560); T=(560,560); P=[M,(800+2.2*(84+30*c1+62*s1),985+2.2*(-239+30*s1-62*c1)),N,(780,575),T]; k=w*4; i=min(3,int(k)); k-=i; x,y=lerp(P[i][0],P[i+1][0],k),lerp(P[i][1],P[i+1][1],k); R=lerp(34,56,min(1,w*2)); B=circ(x,y,R,R*.86); g.f(B,'#a8502a',.8); g.leaf(B,.85,3)
    else: w=(v-.62)/.38 if n<9 else 1.; X=lerp(545,F[0],w); Y=lerp(560,F[1],w)-2150*w*(1-w); who(X,Y,(2*pi+(1.5 if end else 0))*w,lerp(.3,1,min(1,w*2.2))); [g.f(circ(545-26*i,565+10*i,(30-7*i)*(1-w)),'#a8d0d8',.6*(1-w)) for i in range(3)] if w<1 else None
def h3(g,t):
    if t<5.2:
        g.lx,g.ly=960,520; tentin(g,'#4a3a1a',t); look(g,960,560,1.04+.014*t); sh=5*sin(t*38); [g.body(cr([(x-60,960),(x-70,840),(x-40,790),(x+40,790),(x+70,840),(x+60,960)]),'#6a4a2a',GOLD,3) for x in(300,470,1500,1660)]; g.push(960+sh,0); P=cr([(-330,1010),(-370,760),(-290,520),(-130,400),(130,400),(290,520),(370,760),(330,1010),(0,1040)]); g.body(P,'#8a5a2a',GOLD,6,.55,.2,50); [g.ln([(a,430),(a*2.2,640),(a*2.4,900)],5,GOLD,.4) for a in(-120,-60,60,120)]; Q=cr([(-150,430),(-90,330),(0,390),(90,330),(150,430),(0,470)]); g.body(Q,'#7a4a20',GOLD,5); g.ln([(-140,440),(0,476),(140,440)],16,CINN,1,0,False); O=cr([(-150,640),(0,600),(150,640),(120,720),(0,742),(-120,720)]); g.f(O,'#0c0608'); g.leaf(O,1,4); l=.7*sin(t*1.8); eye(g,-62,668,92,1.35,(l,0),lid=9); eye(g,62,668,92,1.35,(l,0),lid=9); g.f(brush([(-112,628),(-62,606),(-14,640)],16,.5,.3),'#3a3236'); g.f(brush([(112,628),(62,606),(14,640)],16,.5,.3),'#3a3236'); g.body(cr([(-20,694),(0,684),(20,694),(16,726),(0,734),(-16,726)]),'#c99a72',INK,3,.3,.1,0); g.pop(); g.pop()
    else:
        u=t-5.2; g.lx,g.ly=1000,420; sky(g,'#3a6a9a','#a8c0b8','#e8c07a',h=880); hills(g,720,60,4,'#3a6a4a'); hills(g,900,24,8,DMAL); look(g,960,560,1.02); gulp(g,t,u)
        man(g,250,1000,1.5,1,CINN,'cloud',GOLD,hd=GES(mouth='laugh',op=.8),arm_=True,cape=LAPIS,R=(40,-150),Lh=(-50,-130),t=t); g.pop()
def h4(g,t):
    k=ss(6,8,t); g.lx,g.ly=1040,400; sky(g,'#14183a','#4a3a6a','#c87a5a',h=900); cloudband(g,180,5,1.1,'#34346a',seed=5,t=t); hills(g,700,90,4,'#2a2450'); P=cr([(-60,900),(500,830),(1100,880),(1980,820),(1980,960),(-60,980)]); g.f(P,'#3a2a5a'); g.leaf(P,.8,2.4); look(g,960,560,1.+.016*t); rock(g,1560,930,360,300,'#5a5068',4); [g.ln([(1560,620),(1470+i*60,700+10*sin(t+i)),(1420+i*80,790)],8,[LAPIS,CONCH,ORP,MALA][i],1,0,False) for i in range(4)]
    horse(g,760,1010,1.75,1,'bay',0,'stand',.22,.1,t=t,eye_='sad'); man(g,420,1010,1.65,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',mood=.9,look=(.7,-.3),mouth='open' if t>6 else 'calm',tear=.3*k),R=(100,-190),rh='open',cape=LAPIS,t=t); x,y=740,520; bird(g,x,y,1.35,-1,'hawk',t,None,0,True); g.f(cr([(x-88,y-14),(x-92,y),(x-88,y+8),(x-84,y)]),'#e8f6ff',1,None,0,.5)
    if k: g.layer(.62*k); g.halo(1080,520,420,'#9ac0ff',.7,.35); man(g,1090,850,1.75,-1,LAPIS,'cloud',CORAL,hd=TSAS(sk='#c8dcf4',mood=.5),arm_=True,cape=AZUR,R=(70,-180),rh='open',shawl=IVORY,t=t); g.pop()
    g.pop()
def h5(g,t):
    if t<6.2:
        g.lx,g.ly=960,360; sky(g,'#4a8aba','#b8d8c8','#e8d8a0',h=800); hills(g,620,90,4,'#4a8a7a'); hills(g,740,40,8,MALA); [ger(g,x,700,.4,c) for x,c in((1300,CONCH),(1500,ORP),(1700,'#2a2632'))]; P=cr([(1180,770),(1360,735),(1640,740),(1800,790),(1640,850),(1330,850)]); g.body(P,AZUR,GOLD,4); [g.leaf(circ(1490,790,30+((t*40+i*60)%160),(30+((t*40+i*60)%160))*.26),.6,2.4,SILV,1) for i in range(3)]; P=cr([(-100,1010),(400,880),(800,840),(1190,800),(1200,830),(860,920),(500,1010),(300,1200),(-100,1200)]); g.f(P,'#c8ac7a',.75); look(g,960,600,1.04)
        [man(g,x,870+y,1.65,-1,c,p,s,hd=dict(fc='folkf0' if c==ORP else 'folkf1',sk=FAIR,fem=True,hat='girl',hc=c,op=1.2,look=(.4,.6),mouth=m),R=(50,-180) if i else (60,-150),rh='open',t=t+i) for i,(x,y,c,p,s,m) in enumerate(((1330,-30,ORP,'lat',MALA,'smile'),(1110,10,'#3a3040','cloud',ORP,'open')))]
        g.push(430,880,0,1.15); face(g,0,-20,.62,1,-1.2,'#d8a474',fc='zhur',kid=True,op=0 if t<3.4 else 1.,mouth='smile',look=(.5,-.8),neck=False); headgear(g,0,-20,.62,'messy',1,-1.2); g.body(cr([(50,-30),(160,-64),(330,-50),(470,-20),(470,16),(200,26),(60,16)]),'#7a5a3a',GOLD,3); g.body(limb([(140,-44),(220,-70),(280,-40)],[20,17,13]),'#8a6a44',GOLD,2.6); g.body(cr([(460,-26),(520,-60),(540,-44),(520,14),(466,18)]),'#3a1c16',GOLD,2.4); g.pop(); grass(g,-40,900,985,40,60,MALA,3,t); g.pop()
    else: u=t-6.2; g.lx,g.ly=960+200*sin(t),380; sky(g,'#0a1030','#2a2a5a','#1a1426',stars=160,t=t); hills(g,800,40,4,'#141832'); [ger(g,x,900,k,c,CINN,True,t+x) for x,k,c in((250,1.0,CONCH),(1690,1.0,'#2a2632'),(560,1.35,ORP),(1370,1.35,'#3a3040'),(960,2.0,CONCH))]; a=-pi*.92+u*.32; x,y=960+720*cos(a),720+520*sin(a); L=[(960+720*cos(a-.1*i),720+520*sin(a-.1*i)) for i in range(9)]; g.ln(L[::-1],7,GOLD,.8); g.halo(x,y,420,'#ffd060',.75,.3); g.push(x,y,a+pi/2); spider(g,0,0,1.9,t); g.pop(); [g.ln([(x,y),(lerp(x,q,.5),lerp(y,620,.5)+40),(q,620)],2.4,GOLD,.5) for q in(560,960,1370)]
def h6(g,t):
    g.lx,g.ly=960,420; sky(g,'#5a2a3a','#c87a4a','#f0c880',h=860); [ger(g,x,740,.8,c) for x,c in((200,CONCH),(1720,ORP))]; crowd(g,-40,1960,800,.8,17,'awe',0,4); hills(g,900,18,8,'#8a6a34'); look(g,960,560,1.03)
    if t<5.6:
        b=ss(.5,3.8,t); brk=t>4.2; man(g,900,990,1.35,1,'#7a5a3a',None,CINN,hd=dict(fc='zhur',sk='#d8a474',kid=True,hat='messy',mouth='grim',mood=-.5),hk=1.3,R=(-14-20*b,-210),Lh=(70,-210),t=t); g.push(1010,705); q=60*b
        if not brk: g.body(limb([(-60-q*1.6,-330+q*.6),(-10-q*.3,-220),(26,-110),(0,0),(26,110),(-10-q*.3,220),(-60-q*1.6,330-q*.6)],[6,13,17,15,17,13,6]),'#c89a2a',GOLD,4); g.ln([(-60-q*1.6,-330+q*.6),(-90-130*b,4),(-60-q*1.6,330-q*.6)],4,IVORY,1,0,False)
        else:
            v=t-4.2; r=rn(3); [(g.push(r.uniform(-60,60)+r.uniform(-1,1)*600*v*.6,r.uniform(-300,300)+(-160*v+240*v*v),r.uniform(-3,3)*v*2),g.body(limb([(-50,0),(0,10),(50,0)],[6,13,6]),'#c89a2a',GOLD,3),g.pop()) for i in range(12)]
            rays(g,0,0,30,360,22,t,.9,IVORY)
        g.pop(); [man(g,x,1000,1.9,f,c,'lat',GOLD,hd=dict(fc='folk2' if x>900 else 'shuumar',sk=s,must=1.5,beard=.9,hat='fur' if x>900 else 'steel',hc=c,mouth='smirk' if not brk else 'open',op=1. if not brk else 1.4,mood=-.4 if not brk else .8),arm_=True,R=(30,-140),t=t) for x,f,c,s in((330,1,VIOL,BRONZE),(1560,-1,CINN,SKIN))]
    else:
        v=min(1,(t-5.6)/3); g.f(circ(1330,900,360,60),'#d8b888',.5*ss(.5,.8,v)*1.,None,20); man(g,720,1000,1.4,1,'#7a5a3a',None,CINN,hd=dict(fc='zhur',sk='#d8a474',kid=True,hat='messy',mouth='laugh',op=.9),hk=1.3,R=(96,-236),Lh=(-60,-230),rh='open',lh='open',bendR=-1,bendL=-1,t=t*3); a=lerp(-.6,-1.42,ss(0,.6,v)); X,Y=lerp(900,1330,ss(0,.6,v)),lerp(620,800,ss(0,.6,v))-240*sin(pi*ss(0,.6,v)); g.push(X,Y,a); man(g,0,250,1.8,1,VIOL,None,GOLD,hd=dict(fc='shuumar',sk=BRONZE,must=1.5,hat='kegul',mouth='shout',op=1.5,mood=1.),pose='run',R=(90,-250),Lh=(-90,-250),rh='open',lh='open',bendR=-1,bendL=-1,t=t); g.pop()
    g.pop()
def h7(g,t):
    if t<6:
        g.lx,g.ly=1400,300; g.f(rect(0,0,W,H),'#0a0a14'); g.rad(rect(0,0,W,H),'#c8d0e4','#1a2034',1350,420,1150); r=skia.Path(); [r.addPath(poly([(x,-20),(x+30*sin(x),1100)],False)) for x in range(80,1920,170)]; g.leaf(r,.35,3,SILV,1); k=ss(.5,4.8,t); look(g,960,560,1.03+.01*t); X=lerp(500,800,k); z=ss(1.6,4.6,t)
        def bed(q):       # two shadows on the tent wall
            q.f(cr([(1080,1140),(1090,930),(1200,884),(1420,868),(1700,850),(1980,900),(2000,1140)]),INK); q.push(1235,846,-1.18); face(q,0,0,1.05,1,0,fc='white',old=True,op=0,must=1.2,beard=1.5,neck=False); q.f(cr([(46,-22),(66,-2),(94,22),(70,30),(44,26)]),INK); q.pop()
        def boy(q): man(q,X,1150,3.0,1,INK,None,INK,hd=dict(fc='zhur',kid=True,hat='messy',mouth='calm'),hk=1.25,R=lerp2((80,-150),(58,-262),z),held=sword(lerp(.5,-.62,z),118),Lh=(66,-128),rh='fist',lean=.10,pose='run' if 0 else 'stand',t=t); q.f(cr([(X+118,498),(X+152,520),(X+124,538)]),INK)
        shade(g,bed); shade(g,boy); g.pop()
    else: u=t-6; g.lx,g.ly=960,430; tentin(g,'#a89a7a',t); g.halo(960,300,1000,'#ffd890',.6*ss(0,2,u)); rays(g,960,440,230,1500,60,t,.35); look(g,960,560,1.12-.015*u); throne(g,960,880,1.9,GOLD); man(g,960,880,2.6,1,CINN,'cloud',GOLD,pose='sit',hd=GES(mood=-.45,mouth='grim',glow=.2),arm_=True,cape=LAPIS,R=(70,-120),held=sword(-1.5,150),Lh=(-60,-110),t=t); [g.push(x,1000,.0) or 0 for x in()]; g.push(380,960,-1.35); headgear(g,0,0,1.,'khan',1,0,CONCH); g.pop(); g.pop()
def h8(g,t):
    if t<6: g.lx,g.ly=960,560; sky(g,'#120810','#7a1c14','#e8702a',h=900); hills(g,740,40,5,'#1c0a10'); look(g,960,560,1.+.015*t); [(ger(g,x,900,k,c,DCIN,False,t),flame(g,x-90*k,890,1.6*k,t,i),flame(g,x+80*k,880,1.9*k,t,i+4),flame(g,x,760,1.5*k,t,i+8)) for i,(x,k,c) in enumerate(((330,1.6,CONCH),(1590,1.6,'#2a2632'),(960,2.1,ORP)))]; sparks(g,960,960,t,180,2,1000,1000); g.pop(); [banner(g,x,1010,1.,c,t,300) for x,c in((640,'#4a2a1a'),(1290,'#4a2a1a'))]
    else: g.lx,g.ly=700,380; sky(g,'#2a3a6a','#8a90b0','#d8b890',h=880); hills(g,680,110,4,'#4a5a7a'); hills(g,800,40,8,'#3a4a4a'); hills(g,960,18,6,'#2a3432'); horse(g,1250,985,1.5,1,'bay',t*2.4,'walk',.06,.06,t=t,rider=rider(CINN,hd=GES(mood=-.3,mouth='grim',look=(.6,0)),cape=LAPIS,lean=.02,R=(60,-120),t=t)); horse(g,520,985,1.35,1,'white',t*2.4+1,'walk',.22,.1,t=t,eye_='sad',cloth=VIOL,rider=rider('#a8283a','flower',TURQ,hd=ROGMO(mood=1.,op=.4,look=(.2,.9),mouth='sad'),arm_=False,lean=.06,R=(60,-116),t=t))
def h9(g,t):
    k1,k2,k3=ss(1,2,t),ss(3.6,4.8,t),ss(6.8,8.4,t); g.lx,g.ly=960,460; sky(g,'#070a18','#18224a','#0a0a14',stars=150,t=t); hills(g,820,40,4,'#101426'); g.halo(960,300,800,'#8ad0ff',.25+.25*k3)
    for i,s in enumerate((.4,3.,6.2)): 
        v=(t-s)/1.1
        if 0<v<1: y=lerp(-60,760,v*v); P=cr([(960,y-60),(935,y),(960,y+24),(985,y)]); g.halo(960,y,190,'#bfe8ff',.9,.6); g.f(P,'#e8f8ff',1,None,0,.9); g.leaf(P,1,3)
        w=t-s-1.1
        if 0<w<2.4: [g.leaf(circ(960,780,(60+500*w)*(1-.2*j),(60+500*w)*(1-.2*j)*.2),max(0,1-w/2.4),4,SILV,1,glow=.4) for j in range(3)]
    H9=[(CINN,'steel',SKIN),(LAPIS,'steel',FAIR),(MALA,'fur',BRONZE),(VIOL,'steel',SKIN),(ORP,'kegul',BRONZE),(TURQ,'steel',FAIR),(ROSE,'fur',SKIN)]
    fl=ss(7.24,7.34,t)*(1-ss(7.4,8.6,t)); g.halo(960,800,1500,'#dff2ff',.9*fl,.12) if fl>0 else None; kb=ss(7.55,8.6,t); g.layer(kb) if kb>0 else None      # the third drop: light, and the heroes rise
    if kb>0: [man(g,120+i*140+(70 if i%2 else 0)*0,870+60*(1-kb),1.05,1 if i<6 else -1,H9[i%7][0],'cloud',CORAL,hd=dict(fc=['folk2','folk0','shuumar','folk1','nanchun','senlong','folk0'][i%7],sk=H9[i%7][2],must=1,hat=H9[i%7][1],hc=H9[i%7][0]),arm_=True,t=t,R=(40,-150)) for i in range(13)]; g.pop()
    for i,(c,h,s) in enumerate(H9):
        x=240+i*240; y=980
        up=ss(7.3+.07*abs(i-3),8.05+.07*abs(i-3),t); g.halo(x,y-160*1.45,230,'#ffe0a0',.5*sin(pi*up)+.1*up) if up>0 else None
        if up<1:
            g.layer(1-ss(.1,.7,up)) if up>0 else None
            g.push(x,y-130,0,1.35); a=.55+.45*k1; [g.body(limb([(-70+j*8,0),(-60+j*30,-22-6*(j%2)),(70-j*6,4+j*3)],[6,4,6]),mix('#8a8478','#fff4d8',k1),GOLD,2,a=a) for j in range(3)]; g.push(-70,-26); g.body(circ(0,0,24,26),mix('#8a8478','#fff4d8',k1),GOLD,2.4); [g.f(circ(q,-2,6,7),INK) for q in(-8,9)]; g.pop(); g.pop()
            if k2>0: g.halo(x,y-140,200,'#ffd890',.5*k2,.15); g.layer(.75*k2); g.push(x-80,y-120,1.5); man(g,0,120,.95,1,c,None,CORAL,hd=dict(fc='folk0',sk='#d8d0c8',must=1,hat='kegul',op=0)); g.pop(); g.pop()
            g.pop() if up>0 else None
        if up>0: g.layer(ss(0,.45,up)); g.push(x,y,1.35*(1-up)*(1 if i<4 else -1),1); man(g,0,0,1.5,1 if i<4 else -1,c,'cloud',CORAL,hd=dict(fc=['folk0','folk1','shuumar','nanchun','folk2','senlong','cave'][i%7],sk=s,must=1+.3*(i%2),beard=.5*(i%3),hat=h,hc=c,mouth='laugh' if i%3==0 else 'smile'),arm_=True,R=(60,-216) if i%2 else (44,-150),held=[sword(-1.2,110),spear(-1.4,130,90)][i%2],t=t+i); g.pop(); g.pop()
# ================================================================= IX
def i1(g,t):
    k=ss(6.4,8.2,t); g.lx,g.ly=960,400; sky(g,'#5a3a1a','#c88a3a','#f0c870',h=900); hills(g,680,80,4,'#8a5a2a'); hills(g,840,24,8,'#6a4220')
    if t<6.6: rays(g,960,430,150,1300,70,t,.45); g.halo(960,430,600,'#fff0b0',.8,.3); crowd(g,-60,700,900,1.1,7,'bow',1,3); crowd(g,1220,1980,900,1.1,7,'bow',-1,4); man(g,960,960,2.3,1,ORP,'lat',CINN,hd=LAMA(mouth='smile',op=.6,glow=.7,mood=.2),R=(92,-150),rh='open',Lh=(-60,-150),lh='open',held=lambda g,x,y:None,t=t); man(g,1290,985,1.5,-1,'#6a5a4a',None,UMB,hd=dict(fc='senlong',sk=SKIN,must=1,hat='kegul',op=1.5,mouth='open',look=(.4,-.5),mood=.6),pose='kneel',R=(66,-130),rh='open',t=t); spark(g,1245,610,30+10*sin(t*5))
    else:
        u=t-6.6; look(g,960,540,1.02+.014*u); man(g,960,2330,8.,1,ORP,'lat',CINN,hd=LAMA(mouth='smile'),t=t); [hand(g,s_,900,pi if s_>960 else 0,'#e8b85a','open',5.4) for s_ in(560,1360)]; P=cr([(560,560),(1360,560),(1330,800),(1160,960),(760,960),(590,800)]); g.body(P,'#1a161c',GOLD,6,.4,.3,40); E_=circ(960,560,400,170); g.f(E_,'#7a1410'); g.leaf(E_,1,8); g.clip(E_); g.halo(960,560,400,'#ff6a2a',.6,.2); g.push(0,14*sin(t*2)); wrath(g,960,590,1.35,'#4a7a3a',t,.6+.3*sin(t*3)); g.pop(); [g.leaf(circ(960,560,90+i*110+30*sin(t),(90+i*110+30*sin(t))*.42),.5,2.4) for i in range(3)]; g.pop(); g.pop()
def i2(g,t):
    g.lx,g.ly=960,440; tentin(g,'#5a2a4a',t); look(g,960,560,1.04); k=ss(5.8,7.,t)
    man(g,1330,1020,2.25,-1,ORP,'lat',CINN,hd=LAMA(mouth='smirk' if k<.5 else 'laugh',op=.7,mood=-.2-.5*k),R=(110,-216),rh='fist',front=lambda g,x,y:(g.push(x+8,y+6,.25*sin(t*6)),g.leaf(limb([(0,0),(0,-34)],[4,4],2)),g.leaf(cr([(-10,6),(10,6),(22,46),(30,54),(-30,54),(-22,46)])),g.leaf(circ(0,58,6)),g.pop()),t=t)
    if k<.55: man(g,760,1000,2.1,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=.1,mouth='calm'),pose='kneel',lean=.36+.1*ss(1,4,t),R=(60,-140),Lh=(50,-150),rh='open',lh='open',cape=LAPIS,t=t)
    if k>0: g.dark(760,800,900*k,.72*k,700*k,'#08040c'); [g.f(circ(760,760,120+i*170*k+40*(t%1),(120+i*170*k+40*(t%1))*.8),'#1a0a24',.0) or g.leaf(circ(760,760,(120+i*170)*k+60*(t%1),((120+i*170)*k+60*(t%1))*.8),.55*(1-i*.16),4,'#a87ad8') for i in range(5)]
    if k>=.55: donkey(g,720,1000,1.85,1,t,tear=0 if t<8.4 else (t-8.4)*.4); g.push(410,1000,-1.4); headgear(g,0,0,.55,'helm',1,0,CINN); g.pop(); g.body(cr([(420,1010),(560,975),(700,1000),(860,980),(1000,1012)]),CINN,GOLD,3)
    g.pop()
def i3(g,t):
    if t<5.6:
        g.lx,g.ly=960,300; sky(g,'#0a0a1c','#2a1a3a','#0a0810',stars=60,t=t); hills(g,880,30,4,'#14101c'); donkey(g,960,985,1.55,1,t,tear=t*.3); u=t/5.6
        for i in range(9):
            v=max(0,min(1,(t-.2-i*.35)/3.2)); a=-pi/2+(i-4)*.36; x,y=940+(120+720*v)*cos(a),640+(100+640*v)*sin(a); al=1-v*.75; g.ln([(940+110*cos(a),640+90*sin(a)),((940+x)/2+30*sin(i),(640+y)/2),(x,y)],5,GOLD,.5*al); g.layer(al); g.halo(x,y,130,[GOLD,AZUR,PINK][i%3],.8,.4); god(g,x,y+60,.42,i,1 if i%2 else -1); g.pop()
    else: u=t-5.6; g.lx,g.ly=1200,300; sky(g,'#3a1a1a','#a84a2a','#e8a050',h=900); sun(g,1500,300,100,t,CINN,24); look(g,960,540,1.02); P=[(-100,1300),(-100,1010),(400,880),(800,700),(1240,560),(1600,330),(2050,200),(2050,1300)]; g.body(poly(np.vstack([crp(P[1:-1]),[P[-1],P[0]]])),'#2a1a24',GOLD,5,.6,.2,50); r=rn(3); [g.ln([(x,y),(x+50,y+80),(x+20,y+170)],5,GOLD,.35) for x,y in((r.uniform(100,1900),r.uniform(800,1080)) for i in range(20))]; g.push(lerp(760,900,u/6),lerp(738,690,u/6),-.36); donkey(g,0,0,1.25,1,t,True,True,t*2.2,'walk',tear=t*.3); g.ln([(180,-330),(380,-300),(560,-260)],5,SILV,1,1); g.pop(); g.push(lerp(1430,1540,u/6),lerp(478,420,u/6)); man(g,0,0,1.15,1,ORP,'lat',CINN,hd=LAMA(sk='#4a7a3a',mouth='laugh',mood=-.6,look=(-1,0)),R=(60,-180),held=lambda g,x,y:g.ln([(x,y),(x+20,y-90),(x+110,y-120+20*sin(t*4))],5,UMB,1,0,False),t=t); g.pop(); g.pop()
def i4(g,t):
    if t<6.4:
        k=ss(1.5,5,t); g.lx,g.ly=960,440; sky(g,'#14081c','#4a1a5a','#1a0a1c'); rays(g,960,480,260,1400,60,t,.3); look(g,960,540,1.02+.008*t); X=lerp(1500,960,k); 
        g.push(960,520); L=rect(-1000,-700,X-960,900); g.clip(L); g.push(0,0); g.halo(0,0,600,TURQ,.4); man(g,-20,2830,10.6,1,TURQ,'wave',CORAL,hd=AJU(op=1.,look=(0,0)),arm_=True,t=t); g.pop(); g.pop(); R_=rect(X-960,-700,1000,900); g.clip(R_); wrath(g,0,10,2.7,'#8a9a4a',t,.35,hair='#8a8478',crown=False,horns=False,look=0); g.pop(); g.ln([(X-960,-560),(X-956,0),(X-960,560)],8,IVORY,1,.5); g.halo(X-960,0,200,'#ffe8b0',.5,.4); g.pop(); g.pop()
    else: u=t-6.4; g.lx,g.ly=900,360; sky(g,'#1a0a24','#5a1a3a','#0c0810',stars=80,t=t,h=900); [palace(g,x,1010,k,4,'#2a1428','#1a0c1c',.8) for x,k in((220,.8),(620,1.),(1330,1.05),(1740,.8))]; [wrath(g,x,y,.5,c,t+x,.9,crown=False) for x,y,c in((400,880,'#4a7a3a'),(980,930,VIOL),(1540,890,CINN))]; y=520-26*u+16*sin(t*2); g.halo(900,y,520,'#8af0e0',.5,.2); rays(g,900,y,100,700,40,t,.4); g.push(980,y+190,-.22); donkey(g,0,0,1.15,1,t*2,ph=t*5,gait='gallop'); g.pop(); g.push(760,y+230,-.1); man(g,0,0,1.55,1,TURQ,'wave',CORAL,hd=AJU(mouth='smile'),arm_=True,cape=CORAL,shawl=IVORY,R=(96,-160),rh='fist',t=t*2); g.pop(); cloud(g,820,y+290,1.2,'#3a4a8a')
def i5(g,t):
    NC=['#c8351f','#e8762a','#e8b830','#7ab84a','#1f8a68','#2fb0a8','#2f6fd0','#5b3fa0','#c05a9a']
    if t<5.6: g.lx,g.ly=960,300; sky(g,'#1a4a9a','#6aa0d8','#e8d8b0',stars=60,t=t); cloudband(g,880,7,1.5,'#7aa8d8',seed=3,t=t); look(g,960,560,1.03); g.halo(960,520,700,'#fff4c8',.6,.3); man(g,480,900,1.7,1,LAPIS,'cloud',GOLD,hd=KHOR(mouth='smile'),R=(110,-230),rh='open',shawl=CORAL,t=t); g.push(716,352,1.75+.05*sin(t)); [g.body(cr(q),c,GOLD,3,.5,.3,14) for q,c in(([(-34,66),(34,66),(46,96),(0,104),(-46,96)],'#b8781c'),([(-24,-112),(24,-112),(17,-84),(22,-50),(-22,-50),(-17,-84)],'#d89a2a'),([(-30,-58),(30,-58),(74,-20),(72,26),(36,74),(-36,74),(-72,26),(-74,-20)],'#d89a2a'),([(-34,-126),(34,-126),(38,-114),(0,-106),(-38,-114)],'#e8b840'))]; g.leaf(cr([(-72,-6),(0,8),(72,-6),(72,12),(0,26),(-72,12)]),.95); [g.f(circ(q,9+3*(1-abs(q)/52),8),c) for q,c in((-52,CINN),(-26,TURQ),(0,CINN),(26,TURQ),(52,CINN))]; g.f(brush([(-46,-26),(-54,10),(-34,48)],9,.4,.2),'#fff0b8',.5); g.pop(); W2=[limb([(832,384),(890,440+8*sin(t*7+i)),(930+i*24,560),(920+i*36,900)],[5,12,16,22],10) for i in range(4)]; [g.f(w,'#d8f2ff',.8,None,0,.4) for w in W2]; [g.leaf(w,.8,2,SILV,1) for w in W2]; k=ss(2.3,4.2,t); g.layer(1-ss(2.9,4.5,t)); donkey(g,960,960,1.5,1,t); g.pop(); g.halo(960,700,420,'#ffd070',.9*sin(pi*ss(2,5.2,t))+.1,.4); g.layer(k); man(g,960,960,1.8,1,CINN,'cloud',GOLD,hd=GES(hat='kegul',op=.3,mouth='smile',mood=.4),R=(20,-170),Lh=(8,-168),rh='open',lh='open',t=t) if k>0 else None; g.pop(); [spark(g,960+cos(i*2.4+t)*260,680+sin(i*1.7+t)*210,12+5*sin(t*4+i)) for i in range(9)]; cloudband(g,1010,6,1.3,'#5a8ac8',seed=5,t=t,sp=14); g.pop()
    else:
        u=t-5.6; g.lx,g.ly=900,360; sky(g,'#24509a','#8ab8d8','#f0d890',h=900); hills(g,800,70,4,'#2a7a6a'); k=ss(0,2.4,u); g.halo(700,200,900,'#fff0c0',.6,.2)
        for i in range(9): R=1290-i*36; P=skia.Path(); P.addArc(skia.Rect.MakeLTRB(1168-R,1700-R,1168+R,1700+R),-150,150*k*1.0); g.c.drawPath(P,g._p(NC[i],.92,37,cap=False)); g.m.drawPath(P,g._p((0,90,0),.92,37,cap=False)); g.leaf(P,.8,2.4,cap=False)
        hills(g,930,30,8,MALA); a=lerp(-2.25,-1.12,ss(.6,6,u)); R=1258; cx,cy=1168,1700; x,y=cx+R*cos(a),cy+R*sin(a); g.push(x,y,a+pi/2); horse(g,0,0,.82,1,'bay',t*7,'gallop',t=t,glow=.6,eye_='wild',rider=rider(CINN,hd=GES(mouth='laugh'),cape=LAPIS,held=sword(-1.1,140),R=(54,-138),t=t)); g.pop(); crowd(g,40,900,1000,1.,8,'awe',1,4,t)
def i6(g,t):
    g.lx,g.ly=960,460; sky(g,'#1a1430','#5a3a5a','#c87a4a',h=900); hills(g,820,40,4,'#2a1c2c'); look(g,960,540,1.02+.004*t+.006*sin(t*20)*(1 if int(t*2)%3==0 else 0)); n=5; CS=['#3a4a7a','#7a2a2a','#2a6a5a','#8a6a2a','#5a3a7a']; g.push(960,800+10*sin(t*3)); up=lerp(0,140,ss(7,8,t)); wrath(g,0,30+up,1.55,'#4a7a3a',t*2,1.,horns=True) if t<8.6 else None
    for s in(-1,1): P=limb([(s*150,160+up),(s*300,40+up),(s*(360+10*sin(t*4)),-130+up*1.6)],[66,56,44]); g.body(P,'#4a7a3a',GOLD,4); [g.body(limb([(s*360+(q-1.5)*34,-150+up*1.6),(s*360+(q-1.5)*52,-230+up*1.6),(s*360+(q-1.5)*40,-290+up*1.6)],[16,12,2]),'#4a7a3a',GOLD,3) for q in range(4)]
    g.pop(); X=[520,1400,760,1160,960]; Wd=[760,760,820,820,1000]; Hh=[520,520,620,620,760]
    for i in range(5):
        v=out(.8+i*1.35,1.7+i*1.35,t) if t>.8+i*1.35 else 0
        if v>0: y=lerp(-500,1030,v**1.0); peak(g,X[i],y,Wd[i],Hh[i],CS[i],seed=i+2); g.f(circ(X[i],1010,Wd[i]*.55,60),'#d8b890',.5*(1-ss(1.7+i*1.35,3+i*1.35,t)) if v>.97 else 0,None,24)
        if v>.97 and t>8: [g.leaf(mongol(w,74)[0].makeTransform(skia.Matrix.Translate(X[i]-0,y-Hh[i]*.42)) if 0 else circ(X[i],y-Hh[i]*.36,30),.0) for w in()]
    if t>7.4: man(g,960,322-420*(1-out(7.4,8.,t)),.76,1,CINN,'cloud',GOLD,hd=GES(),arm_=True,cape=LAPIS,R=(76,-196),held=sword(-1.0,96),t=t*2)
    [(lambda Pm,b,k:(g.push(960+(i-2.5)*205-(b.left()+b.right())/2,775-(b.top()+b.bottom())/2),g.halo((b.left()+b.right())/2,(b.top()+b.bottom())/2,120,'#ffd070',.7*k,.3),g.leaf(Pm,k,0,GOLD,glow=.5),g.pop()))(q[0],q[0].getBounds(),ss(7.6+i*.12,8.1+i*.12,t)) for i,q in enumerate([mongol(w,120,'NotoTib.ttf',0) for w in('ཨོཾ','མ','ཎི','པད','མེ','ཧཱུྃ')])] if t>7.6 else None
    hills(g,1010,20,7,'#1c1220'); g.pop()
# ================================================================= X
def j1(g,t):
    if t<5: g.lx,g.ly=960,620; g.f(rect(0,0,W,H),'#0a080c'); o=1-ss(2.6,3.4,t); g.layer(.25+.75*o); tentin(g,'#4a3424',t); g.pop(); look(g,960,560,1.+.02*t); g.halo(960,560,900,'#ffb050',.6*o); man(g,1430,1060,2.4,-1,CINN,'cloud',GOLD,hd=GES(hat='kegul',mood=1,op=.5,look=(.3,.7),mouth='sad'),pose='kneel',R=(60,-120),rh='open',t=t*.5); g.body(cr([(300,960),(320,820),(480,790),(700,800),(760,860),(760,960)]),MALA,GOLD,4); g.pat(cr([(300,960),(320,820),(480,790),(700,800),(760,860),(760,960)]),'dot',1.3,.8); face(g,380,770,.75,1,-1.2,'#c8b8a8',fc='momold',fem=True,old=True,op=0,hair='#c8c2b8',neck=False); headgear(g,380,770,.75,'scarf',1,-1.2,hair='#c8c2b8'); o2=1-ss(2.75,3.4,t); (g.leaf(cr([(900,664),(1018,664),(994,726),(972,768),(1002,810),(918,810),(948,768),(926,726)])),g.layer(1-o2),g.ln([(960,650),(975,560),(940,470),(980,360)],14,'#a8a4b4',.5,0,False),g.pop()) if o2<1 else None; (g.layer(o2) if o2<1 else None,lamp(g,960,700,4.2,t),g.pop() if o2<1 else None) if o2>0 else None; g.body(rect(820,810,1100,960,6),DCIN,GOLD,4); g.pat(rect(820,810,1100,960,6),'cloud',1.,.8); g.pop()
    else: u=t-5; g.lx,g.ly=960,300; sky(g,'#060a20','#1a2a64','#2a2050',stars=420,t=t); P=limb([(-100,500),(500,260),(1000,240),(1500,90),(2050,60)],[60,120,110,120,60],14); g.c.drawPath(P,g._p('#6a7ac8',.35,0,None,60)); peak(g,960,1020,1500,380,'#1a2448',seed=4); man(g,960,700,1.15,1,CINN,'cloud',GOLD,hd=GES(op=1.2,mood=.9,look=(0,-1),mouth='open'),R=(100,-216),Lh=(-100,-216),rh='open',lh='open',cape=LAPIS,t=t); [ (g.layer(.34*ss(.5+i*.8,1.6+i*.8,u)),god(g,x,y,k,i,f),g.pop()) for i,(x,y,k,f) in enumerate(((330,360,1.1,1),(1560,340,1.1,-1),(960,300,1.0,1)))]
def j2(g,t):
    if t<4.4: g.lx,g.ly=960,700; g.f(rect(0,0,W,H),'#0a0406'); g.halo(960,1050,1100,'#d8301a',.7); r=rn(4); [rock(g,x,1250,w,h,'#2a1216',i) for i,(x,w,h) in enumerate(((60,620,1200),(1860,620,1250),(400,420,760),(1520,420,820)))]; [flame(g,400+i*280,1130,1.4,t,i) for i in range(5)]; y=lerp(180,640,t/4.4); g.ln([(960,-40),(956,y-300),(960,y-170)],30,'#ffd070',.35,0,False); g.halo(960,y-60,420,'#ffd070',.7,.3); horse(g,960,y+120,1.25,1,'bay',t*5,'gallop',.05,.0,.42,t=t,rider=rider(CINN,hd=GES(mood=-.6),cape=LAPIS,held=sword(-1.,140),R=(54,-138),t=t),eye_='wild'); sparks(g,960,1080,t,140,3,900,1100)
    else:
        u=t-4.4; g.lx,g.ly=960,480; g.f(rect(0,0,W,H),'#120406'); g.halo(960,520,700,'#ffb050',.9,.4); rays(g,960,520,60,1300,56,t,.5); z=1+u*.16
        for i in range(9,-1,-1):
            s=(.14*1.42**i)*z; op=ss(3.6-i*.36,4.4-i*.36,u) if u>.2 else 0; w=760*s; h=620*s; 
            if s>3.4: continue
            Fm=skia.Op(rect(960-w*1.35,520-h*1.3,960+w*1.35,520+h*1.3),rect(960-w,520-h,960+w,520+h),skia.kDifference_PathOp); g.body(Fm,mix('#3a1418','#120406',.1*i),GOLD,max(2,4*s),.4,.2,20*s)
            for sd in(-1,1):
                g.push(960+sd*w,520,0,1,-sd); wd=w*(1-.86*op); D_=poly([(0,-h),(wd,-h*(1-.0*op)+h*.12*op),(wd,h-h*.12*op),(0,h)]); g.body(D_,'#5a5662',GOLD,max(1.6,4*s),.6,.25,20*s); [g.leaf(circ(wd*(.2+.6*a),-h*.8+b*h*.4,9*s)) for a in(0,1) for b in range(5)] if s>.2 else None
                if op<.5 and s>.18: wrath(g,wd*.52,0,s*1.15,[CINN,LAPIS,MALA,VIOL,'#a8782a'][i%5],t+i,.3)
                elif s>.3: g.leaf(circ(wd*.5,0,30*s),.9,8*s)
                g.pop()
        man(g,960,930,1.15,1,CINN,'cloud',GOLD,hd=GES(mood=-.7,mouth='shout'),arm_=True,cape=LAPIS,R=(74,-230),held=sword(-1.1,150),t=t*2,lean=.05)
def mouse(g,x,y,k=1.,flip=1,t=0.,c='#a8a4b0'): g.push(x,y,0,k,flip); g.ln([(-60,-14),(-110,-4+8*sin(t*8)),(-160,-26+10*sin(t*8+1))],6,PINK,1,0,False); [g.body(limb([(a,-10),(a+10*sin(t*20+a),6)],[6,4]),PINK,GOLD,1.4) for a in(-36,-10,24,40)]; g.body(cr([(-62,-14),(-40,-50),(10,-56),(50,-44),(92,-18),(70,-4),(0,0),(-46,-2)]),c,GOLD,2.4); g.body(circ(36,-56,17,18),c,GOLD,2.2); g.f(circ(36,-55,10,11),PINK); g.f(circ(60,-32,5),INK); g.f(circ(62,-34,1.8),'#ffffff'); g.f(circ(93,-18,5),PINK); [g.ln([(82,-16),(106,-22+q*9),(124,-26+q*13)],1.6,IVORY,.8,0,False) for q in range(3)]; g.pop()
def j3(g,t):
    if t<6.6:
        g.lx,g.ly=960,380; sky(g,'#1a0406','#6a120e','#0c0406',h=1000); rays(g,960,360,240,1500,64,t,.35,CINN); [flame(g,x,1060,1.9,t,i,n=7) for i,x in enumerate((90,360,1560,1830))]; look(g,960,560,1.08-.008*t); throne(g,960,1010,2.2,'#2a1018'); P=cr([(620,1060),(660,760),(780,640),(960,610),(1140,640),(1260,760),(1300,1060)]); g.body(P,'#7a1a14',GOLD,5); g.pat(P,'cloud',1.7,.8); [g.leaf(circ(820+i*40,700+60*sin(pi*i/7),15)) for i in range(8)]; [g.body(limb([(960+s*300,720),(960+s*430,860),(960+s*330,960)],[60,54,40]),'#7a1a14',GOLD,4) for s in(-1,1)]; g.push(1300,930,-1.3); g.leaf(rect(-8,-10,8,230,4)); g.f(circ(0,-40,42),CONCH); g.leaf(circ(0,-40,42),1,4); g.f(join(circ(-14,-44,9),circ(14,-44,9)),INK); g.pop(); wrath(g,960,420,1.85,'#2a4a8a',t,.5+.3*sin(t*2),horns=True); k=ss(2,6.4,t); mouse(g,lerp(960,1500,k),1000,1.0,1,t) if k>0 else None; g.pop()
    else:
        u=t-6.6; g.lx,g.ly=960,460; g.f(rect(0,0,W,H),'#0c0608'); g.rad(rect(0,0,W,H),'#5a1a14','#0a0406',960,560,1100); look(g,960,560,1.02+.01*u); g.halo(960,620,560,'#ffd070',.6,.2); mouse(g,940,700+6*sin(t*9),3.4,1,t); s=ss(0,3,u); L=circ(960,600,lerp(860,430,s),lerp(420,215,s)); M=circ(960,660,lerp(800,390,s),lerp(400,170,s)); g.leaf(M,1,17,SILV,1,glow=.25); g.leaf(L,1,17,GOLD,glow=.25); [g.c.drawPath(q,g._p('#3a2408',.5,3)) for q in(L,M)]; g.ln([(960-430*1.0,560),(420,300),(200,-40)],18,GOLD); g.ln([(1340,700),(1600,900),(1800,1200)],18,SILV,1,1); man(g,230,1010,1.15,1,CINN,'cloud',GOLD,hd=GES(mood=-.6,look=(.6,.2)),arm_=True,cape=LAPIS,R=(80,-240),rh='fist',t=t); g.pop()
def j4(g,t):
    k=ss(0,10,t); g.lx,g.ly=1100,300; c0=mix('#3a0608','#2a6ad0',ss(.3,.8,k)); c1=mix('#a82a14','#a8d8f0',ss(.3,.8,k)); sky(g,c0,c1,mix('#0c0406','#f0e0b0',ss(.3,.8,k))); [flame(g,100+i*250,1200+500*k,2.2,t,i,n=7) for i in range(8)] if k<.6 else None; g.halo(1500,180,900,'#fff4c8',.8*k+.1,.4); rays(g,1500,180,100,1700,70,t,.5*k); 
    for j in range(3): cloudband(g,(300+j*330+t*90)%1300-80,6,1.3,mix('#4a1418','#6a9ad0',k),seed=j+3,t=t)
    if k>.6: v=ss(.6,.95,k); g.layer(v); g.halo(1480,260,330,PINK,.7,.4); cloud(g,1480,400,1.1,'#7ab0e0'); man(g,1480,390,1.05,-1,PINK,'flower',GOLD,pose='sit',hd=DAG(sk='#e6b88c',jaw=.08,mouth='smile',op=.7,look=(.3,.4),glow=.4),R=(64,-170),rh='open',shawl=JADE,t=t); g.pop()
    look(g,960,560,1.03); g.push(lerp(560,760,k),lerp(960,860,k),-.42); horse(g,0,0,1.8,1,'bay',t*6,'gallop',0,-.25,t=t,glow=.4,eye_='wild'); g.pop(); a=(lerp(560,760,k)+390,lerp(960,860,k)-700); spark(g,a[0],a[1],32+8*sin(t*5),a=1-ss(.7,.95,k)) ; g.halo(a[0],a[1],200,'#ffe8b0',.8*(1-ss(.7,.95,k)),.5); g.pop()
def j5(g,t):
    k=ss(0,9,t); g.lx,g.ly=960,480; sky(g,'#24407a','#e89a7a','#f8dc9a',h=760); sun(g,960,lerp(620,470,k),130,t,ORP,36); rays(g,960,lerp(620,470,k),230,1500,80,t,.35); hills(g,660,90,4,'#5a5a8a'); look(g,960,560,1.1-.09*k); g.halo(960,640,700,'#ffe8a0',.6,.25); [palace(g,x,790,z,n,c,r,.7) for x,z,n,c,r in((560,.62,3,MALA,ORP),(1360,.62,3,LAPIS,ORP),(740,.8,3,CINN,TURQ),(1180,.8,3,CINN,TURQ),(960,1.05,4,GOLD,LAPIS))]; [ger(g,x,810,.5,t=t) for x in(180,320,1600,1740)]; hills(g,830,20,8,MALA); flock(g,t*.3,34,5,-80,W+80,850,890); [bird(g,x+30*t,y+14*sin(t+i),.8,1,'crane',t+i) for i,(x,y) in enumerate(((200,240),(360,170),(520,260),(1250,150)))]; hills(g,960,16,4,DMAL)
    for i,(x,c,cl,h,cp,z) in enumerate(((1130,'white',ORP,dict(fc='folk1',sk=BRONZE,must=1.2,hat='steel',hc=ORP,mouth='smile'),CINN,.9),(880,'grey',LAPIS,dict(fc='senlong',sk=SKIN,must=1,beard=.6,hat='fur',hc=LAPIS,mouth='smile'),None,.95),(620,'dun',TURQ,AJU(mouth='smile'),CORAL,.9),(380,'blue',MALA,ARLAN(mouth='smile',mood=.1),None,.88))): horse(g,x+24*t,1010,z,1,c,t*4+i,'walk',t=t,cloth=cl,rider=rider(cl,hd=h,cape=cp,arm_=i in(0,2),t=t))
    horse(g,1430+24*t,1015,1.12,1,'bay',t*4,'walk',t=t,glow=.4,rider=rider(CINN,hd=GES(mouth='smile'),cape=LAPIS,held=sword(-1.45,120),t=t)); g.pop(); lotus(g,120,1090,1.2,PINK); lotus(g,1800,1090,1.2,PINK)
# ================================================================= XI
def k1(g,t):      # king and dirty boy are one: the golden line passes over the face, first the king alone, then the boy, then both
    X=960-560*ss(1.1,2.3,t)*(1-ss(2.9,3.6,t))+600*ss(3.0,4.1,t)*(1-ss(4.5,5.7,t)); z=1.02+.008*t; B=960+(X-960)*z; bl=1-.95*max(0,1-abs(t-7.)/.11)-.95*max(0,1-abs(t-10.)/.11)
    g.lx,g.ly=960,430; g.f(rect(0,0,W,H),'#0a0910'); g.clip(rect(-10,-10,B,H+10)); g.f(rect(0,0,W,H),'#3a2a1a'); g.halo(700,480,700,'#a87a4a',.5); grass(g,-40,W+40,1100,260,115,'#6a5a34',3,t); g.pop(); g.clip(rect(B,-10,W+10,H+10)); g.f(rect(0,0,W,H),'#1a1f5a'); rays(g,960,450,200,1400,72,t,.6); g.pop(); look(g,960,520,z)
    g.clip(rect(X,-300,2400,1500)); man(g,900,3480,11.8,1,CINN,'cloud',GOLD,hd=GES(op=1.05*bl,look=(-.1,0),glow=.2),arm_=True,t=t); g.pop(); g.clip(rect(-500,-300,X,1500)); g.push(0,0); man(g,900,3480,11.8,1,'#6a4a34',None,UMB,hd=ZHUR(op=1.05*bl,look=(-.1,0),squint=False),t=t); g.pop(); g.pop(); g.ln([(X,-60),(X+3,500),(X,1140)],10,GOLD,1,0); g.halo(X,520,130,'#ffe8b0',.4,.3); g.pop()
def thread(g,x0,y0,x1,y1,s,t):      # k2: the golden thread of memory; s: 0 whole, then it snaps and both ends fall
    if s<=0: g.ln([(lerp(x0,x1,q),lerp(y0,y1,q)+70*sin(pi*q)+5*sin(t*3+q*9)) for q in np.linspace(0,1,9)],7,GOLD); return
    for d,x,y in((1,x0,y0),(-1,x1,y1)): L=abs(x1-x0)*.48; f=min(1,s*1.5); g.ln([(x+d*L*q*(1-.72*f)+14*sin(q*7+s*6)*f*q,y+70*sin(pi*q*.5)*(1-f)+L*.75*q*q**.3*f) for q in np.linspace(0,1,9)],7,GOLD)
    if s<.5: spark(g,(x0+x1)/2,(y0+y1)/2+66,90*(1-2*s))
def k2(g,t):
    if t<5.5:
        g.lx,g.ly=700,300; sky(g,'#0c1236','#2a3a86','#7a4a6a',stars=140,t=t); s=t-1.5; look(g,960+7*sin(t*22)*ss(1.6,2,t)*(1-ss(3,4.6,t)),540,1.03); g.halo(1500,420,700,'#ffd890',.35)
        for i,(x,z,c) in enumerate(((1250,.85,CINN),(1530,1.1,MALA),(1820,.9,VIOL))): u=max(0,s-.7-i*.35); g.push(x,640+80*u*u,(.10 if i%2 else -.12)*min(u,2.5)); palace(g,0,0,z,3,c,LAPIS,.6*(1-min(1,u))); g.pop()
        for i in range(8): u=max(0,s-.15-i*.22); wallseg(g,1070+i*140+30*u*(i%3-1),820+150*u*u,142,220-18*(i%3),'#a8803a',.22*u*(1 if i%2 else -1))
        for i in range(44):
            u=max(0,s-.3-i*.05); q=rn(i); X=1050+q.uniform(0,900)+q.uniform(-60,60)*u; Y=q.uniform(560,780)+190*u*u-60*u
            if u>0: g.push(X,Y,q.uniform(-3,3)*u); g.body(rect(-26,-15,26,15),'#a8803a',GOLD,2,.5); g.pop()
        if s>.2: [g.f(circ(960+i*130,860-24*(i%3)-14*s,90+34*min(s,3)),'#cbb58a',.16*ss(.2,1,s),None,30) for i in range(8)]
        cloudband(g,900,8,1.35,DLAP,seed=9,t=t,sp=16); thread(g,775,775,1130,700,s,t); g.halo(470,520,520,'#ffd890',.3)
        man(g,470,1420,3.6,-1,LAPIS,'cloud',GOLD,hd=KHOR(mouth='smile',mood=.4,op=.42),R=(66,-222),Lh=(-84,-176),held=bowl(GOLD,False),shawl=CORAL,t=t*.8); cloudband(g,1050,6,1.7,'#1a2458',seed=4,t=t,sp=22); g.pop()
    else:
        u=t-5.5; s=u-1.1; b=ss(.9,2.6,u); g.lx,g.ly=lerp(700,1500,b),lerp(300,640,b); sky(g,'#140c1e',mix('#3a3a5a','#8a2a1c',b),mix('#8a7a6a','#e8803a',b),h=900); look(g,960,540,1.03+.006*u); hills(g,800,50,4,mix('#2a3a34','#2a1418',b)); g.halo(1450,720,800,'#ff7a2a',.55*b)
        for i,(x,z) in enumerate(((1200,.95),(1490,1.25),(1790,1.))): v=ss(.9+.35*i,3.4+.35*i,u); flame(g,x,800,1.75*z*v,t,i) if v>.02 else None; g.push(x,850,(.05 if i%2 else -.06)*v); ger(g,0,0,z*(1-.10*v),mix('#efe6d0','#3a2420',v),mix(hx('#c0301c'),hx('#1a0c0a'),v),v<.05,t); g.pop(); flame(g,x+(120 if i!=1 else -150)*z,866,.62*z*v,t+2,i+4) if v>.02 else None
        hills(g,920,18,7,mix('#1c2a22','#1c0c10',b)); sparks(g,1450,900,t,90,3,900,900,'#ffb84a',b); thread(g,775,775,1150,770,s,t)
        man(g,470,1420,3.6,-1,CINN,'cloud',GOLD,hd=GES(hat='kegul',mouth='smile',mood=.3,op=.36),R=(66,-222),Lh=(-84,-176),held=bowl('#2a1a14'),cape=LAPIS,t=t*.8); g.pop()
def k3(g,t):
    g.lx,g.ly=960,460; g.f(rect(0,0,W,H),'#0c0a18'); g.halo(960,470,900,'#3a2a7a',.5); rays(g,960,450,200,1200,60,t,.25); R=[(470,3),(330,1.8)]; [g.leaf(circ(960,470,r),.8,w) for r,w in R]; man(g,960,860,2.2,1,CINN,'cloud',GOLD,hd=GES(op=.8,mouth='smile'),arm_=True,cape=LAPIS,t=t)
    def m(i,x,y,r,f): k=ss(.6+i*1.15,1.5+i*1.15,t); g.halo(x,y,r*2.1,'#ffcf6a',.6*k,.2); g.body(circ(x,y,r),'#1c1a3a' if i%2 else '#3a141c',GOLD,5,.3,.1,14); g.clip(circ(x,y,r-3)); g.layer(.22+.78*k); f(x,y); g.pop(); g.pop(); g.leaf(circ(x,y,r),1,5)
    m(0,360,250,165,lambda x,y:[man(g,x+q*78,y+250-abs(q)*0,1.15,1,c,'flower',GOLD,hd=DAG(hc=c,mouth='smile'),t=t+q) for q,c in((-1,JADE),(1,AZUR),(0,CORAL))])
    m(1,1560,250,165,lambda x,y:man(g,x-20,y+655,2.6,-1,MALA,'flower',ORP,hd=ARLAN(),t=t)); m(2,250,680,165,lambda x,y:man(g,x-10,y+610,2.7,1,JADE,'flower',CINN,hd=GUNE(),t=t)); m(3,1670,680,165,lambda x,y:man(g,x+10,y+640,2.6,-1,TURQ,'wave',CORAL,hd=AJU(),arm_=True,t=t)); m(4,1290,110,96,lambda x,y:horse(g,x-120,y+300,1.05,1,'bay',0,'stand',t=t)); m(5,630,110,96,lambda x,y:man(g,x,y+385,1.45,1,LAPIS,'cloud',CORAL,hd=TSAS(),arm_=True,t=t))
# ================================================================= XII
def l1(g,t):
    k=ss(1,10.5,t); g.lx,g.ly=lerp(500,1300,k),440; g.f(rect(0,0,W,H),'#0c0e1c'); g.pat(rect(0,0,W,H),'wave',1.4,.10); L=cr([(-80,200),(300,120),(760,80),(1300,60),(1980,110),(1980,900),(1500,930),(1200,820),(900,900),(500,880),(200,760),(-80,700)]); g.body(L,'#231d18',GOLD,4,.4,.12,40); g.leaf(rect(24,24,W-24,H-24),.8,4)
    r=rn(4); [peak(g,x+r.uniform(-20,20),y,150,r.uniform(80,130),'#3a4a7a',seed=i) for i,(x,y) in enumerate(((240,560),(340,640),(430,540),(520,650),(620,570),(300,740),(700,680),(560,760)))]; g.ln([(1390,470),(1440,400),(1530,350),(1600,270)],34,AZUR,1,0,False); g.ln([(1390,470),(1440,400),(1530,350),(1600,270)],4,IVORY,.8); [ger(g,x,y,.34) for x,y in((1090,470),(1190,520),(1000,420))]; [tree(g,x,y,.26,MALA,i) for i,(x,y) in enumerate(((1500,470),(1560,440),(1650,400),(880,260),(940,230)))]
    for i,(n,x,y,s) in enumerate((('Төвөд',330,410,0),('Бээжин',1560,700,.35),('Монгол',1120,600,.55),('Тува',870,340,.72),('Байгал',1500,250,.85),('Буриад',1690,470,.92))): a=ss(s*9,s*9+1.2,t); g.f(textpath(n,48,x,y)[0],'#fdf1d2',a)
    Q=crp([(470,520),(700,500),(1000,540),(1110,510),(1060,400),(870,390),(1040,330),(1330,420),(1640,410)],False,20); n=int(len(Q)*k); 
    q=(len(Q)-1)*k; n=min(int(q),len(Q)-2); x,y=lerp2(Q[n],Q[n+1],q-n)
    if t>1.3: g.layer(ss(1.3,2.1,t)); g.leaf(poly(list(Q[:n+1])+[(x,y)],False),1,7,GOLD,glow=.4) if n>1 else None; g.halo(x,y-40,200,'#ffd070',.8,.4); horse(g,x,y+8,.42,1,'bay',t*7,'gallop',t=t,rider=rider(CINN,hd=GES(),cape=LAPIS,t=t)); g.pop()
SCR=dict(z=140,x=(-283,-30,66,254,376,578),y=-300)
def scribe_words():
    if 'scribe' not in _C: P=[hand_word(i,SCR['z']) for i in range(6)]; L=[(p,x,SCR['y']-p.getBounds().top()) for p,x in zip(P,SCR['x'])]; _C['scribe']=([Written(i,*q,SCR['z']) for i,q in enumerate(L)],L)
    return _C['scribe']
def scribe_k(u): return 6*ss(-.6,5.6,u)*1.02      # which word he is at, and how far
def scribe_tip(k):            # where the pen is: 78 % of the time in the word, then on to the next
    w,L=scribe_words(); i=int(min(5,max(0,floor(k)))); x,y,l=w[i].tip(min(1,max(0,(k-i)/.78)))
    if k-i>.78 and i<5: v=ss(.78,1,k-i); a,b,_=w[i+1].tip(0); x,y,l=lerp(x,a,v),lerp(y,b,v),max(l,2*sin(pi*v))
    return x,y,l
def scribe(g,u,t):      # l2: the other chapters, written by hand in gold on black paper
    w,L=scribe_words(); g.lx,g.ly=1240,420; g.rad(rect(0,0,W,H),'#4a3220','#0c0808',1100,520,1300); look(g,960+14*u,540,1.03+.012*u); lamp(g,1800,560,3.4,t); g.halo(1500,520,900,'#ffb050',.35)
    for j in(3,2,1): g.push(900-22*j,560+20*j,-.012*j); g.body(rect(-720,-370,720,370,8),'#0e0c14',GOLD,3,.3,.1,16); g.pop()
    g.push(900,540); g.body(rect(-720,-370,720,370,8),'#100e18',GOLD,4,.3,.12,24); g.leaf(rect(-690,-340,690,340),1,5); g.leaf(rect(-674,-324,674,324),.8,2); g.push(-500,10,0,1.1); g.halo(0,0,200,'#6a4ab0',.4); g.leaf(circ(0,0,150),1,4); g.leaf(circ(0,0,162),.7,1.6); rays(g,0,0,152,182,48,t,.6); g.clip(circ(0,0,147)); horse(g,-22,112,.6,1,'bay',t*6,'gallop',t=t,rider=rider(CINN,hd=GES(),cape=LAPIS,t=t)); g.pop(); g.pop()
    k=scribe_k(u)
    for i,q in enumerate(w):  # stroke by stroke, as in the opening
        f=(k-i)/.78
        if f>=1: P=at(*L[i]); g.leaf(P,1,0,GOLD,glow=.12); g.leaf(P,1,2.)
        elif f>0: q.draw(g,f)
    x,y,l=scribe_tip(k); y-=22*l; hx_,hy=np.mean([scribe_tip(scribe_k(u+.022*j))[:2] for j in range(-4,5)],0); c=min(1,46/(hypot(hx_-x,hy-y)+1e-6)); hx_,hy=x+(hx_-x)*c,y+(hy-y)*c      # the pen follows every stroke, the arm goes more calmly, but never far behind
    g.halo(x,y,60,'#ffe0a0',.5*(1-.6*min(1,l)),.4); P=limb([(hx_+210,hy+10),(hx_+420,hy+240),(hx_+760,hy+640),(hx_+1100,hy+1060)],[54,84,120,150],12); g.body(P,LAPIS,GOLD,4,.45,.2,18); g.pat(P,'cloud',1.5,.6); g.body(limb([(hx_+160,hy-46),(hx_+226,hy+30)],[44,56],2),'#c89a3a',GOLD,3)
    p,n=np.array([x,y]),np.array([hx_+82-x,hy-112-y]); n/=np.hypot(*n); m=np.array([-n[1],n[0]]); g.body(limb([tuple(p+n*30),tuple(p+n*308)],[8,7],2),UMB,GOLD,2.4); g.f(poly([tuple(p),tuple(p+n*36-m*9),tuple(p+n*36+m*9)]),'#f0c860'); hand(g,hx_+132,hy-82,-2.62,SKIN,'fist',5.2)
    g.pop(); g.pop()
def l2(g,t):
    if t>=5.7: return scribe(g,t-5.7,t)
    k=ss(3.6,5.4,t); g.lx,g.ly=960,400; tentin(g,'#3a2a1a',t) if 0 else g.rad(rect(0,0,W,H),'#4a3220','#0c0808',960,480,1200); [lamp(g,x,840,3.2,t+x) for x in(130,1790)]; look(g,960,560,1.02)
    if 'leaf' not in _C: _C['leaf']=[at(p,x,-172-p.getBounds().top()) for p,x in zip((hand_word(i,74) for i in range(6)),(-374,-238,-180,-74,-6,94))]      # the title of the opening, cut broader for the block
    def pg(c,ink,wood):
        P=rect(-430,-240,430,240,8); g.body(P,c,GOLD,4,.35 if not wood else .55,.15,20); g.c.drawPath(rect(-406,-218,406,218),g._p(ink,1,5)); g.c.drawPath(rect(-394,-206,394,206),g._p(ink,1,2))
        for P in _C['leaf']: g.f(P,ink); g.c.drawPath(P,g._p(ink,1,3.4))
        g.push(272,136,0,.52); g.layer(1); horse(g,0,0,1,-1,(ink,ink),0,'rear',tack=False); g.pop(); g.pop(); g.f(rect(130,-190,380,190),c,.0)
    g.push(960,640,0,1,-1); pg('#5a3a20','#140a08',True); g.pop()
    if t<3.4: x=960+380*sin(t*2.4); g.push(x,520+20*cos(t*2.4),.2*sin(t)); g.body(cr([(-120,20),(-100,-30),(100,-30),(120,20),(0,44)]),'#1a1218',GOLD,3); g.body(limb([(0,-30),(0,-110)],[24,30],2),UMB,GOLD,3); g.pop(); hand(g,x-20,410,1.4,SKIN,'fist',5)
    else: y=lerp(620,330,k); g.push(960,y,-.05*k,1+.10*k); g.halo(0,0,600,'#ffe0a0',.4*k); pg('#efe2c2','#1a1014',False); g.pop()
    g.pop()
def l3(g,t):
    g.lx,g.ly=960,520; W2='#4a2e1c'; g.f(rect(0,0,W,H),W2); [ (g.body(rect(-20,y,W+20,y+92,20),mix(W2,'#000000',.1*(i%2)),GOLD,2.4,.5,.12,10),[g.ln([(x,y+30+q*14),(x+140,y+26+q*16),(x+300,y+34+q*13)],2.4,INK,.4,0,False) for x in range(-40+97*i%300,1900,420) for q in(0,1)]) for i,y in enumerate(range(-10,1080,92))]; P=rect(760,130,1160,470,6); g.grad(P,'#1a2a5a','#8aa0c8',0,130,0,470); g.clip(P); hills(g,430,60,4,'#c8d4e8',SILV); [tree(g,x,460,.35,'#a8bcd0',x) for x in(830,1090)]; snow(g,t,200,a=.9); g.pop(); g.leaf(P,1,9); g.leaf(join(poly([(960,130),(960,470)],False),poly([(760,300),(1160,300)],False)),1,7)
    look(g,960,560,1.02+.008*t); g.halo(960,700,900,'#ffb050',.6); g.body(cr([(520,880),(1400,880),(1440,920),(480,920)]),UMB,GOLD,4); [g.body(rect(x,915,x+36,1140),UMB,GOLD,3) for x in(560,1330)]; lamp(g,960,810,3.6,t); man(g,420,1130,2.7,1,'#3a5a8a','cloud',ORP,hd=dict(fc='cave',sk=BRONZE,must=1.2,beard=1.4,old=True,hat='fur',hc=LAPIS,hair='#e8e2d8',mouth='open' if sin(t*5)>-.2 else 'calm',op=.5,mood=.3),R=(76,-206),rh='open',t=t); man(g,1510,1130,2.6,-1,'#2a2a34',None,UMB,hd=dict(fc='nanchun',sk=FAIR,must=.8,hat='short',look=(.4,.7),op=.8),R=(96,-128),t=t); g.body(poly([(1130,880),(1300,850),(1330,872),(1160,902)]),IVORY,GOLD,2.4,.15,.1,0); g.ln([(1262,800),(1236,850),(1222,874)],8,INK,1,0,False); 
    for i in range(5): v=((t*.09)+i/5)%1; x=960+260*sin(v*5+i)*(.3+v); y=720-560*v; g.layer(.75*sin(pi*v)); g.f(circ(x,y,100*(.5+v)),'#a89a8a',.25,None,24); g.img(trooper('g' if i%2 else 'b',int(t*30+4*i)%20,i%2),x,y+50,.65*(.6+v*.7),0,1,1 if i%2 else -1); g.pop()
    g.pop()
def l4(g,t):
    g.lx,g.ly=960,340; sky(g,'#060a22','#16245a','#3a2450',stars=360,t=t); P=limb([(-100,620),(500,330),(1000,300),(1500,140),(2050,100)],[60,130,120,130,60],14); g.c.drawPath(P,g._p('#7a8ad8',.30,0,None,70)); k=ss(1.5,7,t)
    pts=[(500,470),(560,380),(700,360),(840,365),(960,330),(1040,220),(1090,170),(1180,215),(1230,265),(1160,270),(1060,330),(1010,430),(1090,560),(1190,600),(930,450),(700,450),(620,590),(520,640),(560,500)]; n=int(k*len(pts)); 
    if n>1: g.leaf(poly(pts[:n],False),.75,2.6,IVORY,.6,glow=.4)
    [spark(g,x,y,15+5*sin(t*3+i)) for i,(x,y) in enumerate(pts)]; R_=[(790,350),(800,240),(790,170),(860,190),(960,120),(1010,60)]; [spark(g,x,y,13+4*sin(t*3+i)) for i,(x,y) in enumerate(R_)]; m=ss(5,8,t); g.leaf(poly(R_[:max(2,int(m*6))],False),.75*min(1,m*3),2.6,IVORY,.6,glow=.4) if m>0 else None
    hills(g,830,50,4,'#101836'); look(g,960,600,1.02+.006*t); hearth(g,1230,960,1.2,t); crowd(g,1380,1900,985,1.05,4,'stand',-1,5); g.halo(1100,850,560,'#ff9a3a',.35); man(g,700,1000,1.9,1,LAPIS,'cloud',ORP,pose='sit',hd=dict(fc='folk1',sk=SKIN,must=1,beard=.6,hat='khan',hc=CINN,mouth='open',op=.4,mood=.4),R=(66,-196),Lh=(-10+16*sin(t*3),-104),t=t)
    g.push(700,1000,0,1.9); morin(g,46,-22); bx=-10+16*sin(t*3); g.ln([(bx-10,-46),(bx+60,-52),(bx+112,-58)],3.4,UMB,1,0,False); g.ln([(bx-6,-43),(bx+60,-48),(bx+110,-55)],1.6,IVORY,1,0,False); hand(g,bx-8,-46,0,SKIN,'fist'); hand(g,48,-150,-1.4,SKIN,'fist'); g.pop(); g.pop()
def z1(g,t):
    k=ss(9,13,t); g.lx=960+300*sin(t*.4); g.ly=440; g.f(rect(0,0,W,H),'#07060a'); look(g,960,480,1.06-.004*t); a=1-.86*k; P=rect(90,120,W-90,H-240); g.layer(a); g.grad(P,'#14131c','#08070c',0,100,0,900); g.leaf(P,1,5); g.leaf(rect(108,138,W-108,H-258),.8,1.8); g.pat(rect(108,138,W-108,178),'lat',1.2,.7); g.pat(rect(108,H-298,W-108,H-258),'lat',1.2,.7)
    sun(g,480,470,70,t,CINN,24); moon(g,1440,470,66,.7); [cloud(g,x,700,.6,DLAP) for x in(480,1440)]; g.pop()
    if 'z1' not in _C: P=hand_word(3,246); b=P.getBounds(); _C['z1']=at(P,960-(b.left()+b.right())/2,480-(b.top()+b.bottom())/2)
    g.halo(960,480,420,'#ffb040',.5+.2*sin(t),.2); g.leaf(_C['z1'],1,0,GOLD,glow=.3); g.leaf(_C['z1'],1,7.,glow=.3); g.pop(); sparks(g,960,860,t,50,2,500,700,'#ffd890',.7)
# ================================================================= chapter leaves
def card(g,i,t=2.):
    n,ti=CH[i]; g.lx,g.ly=700+130*t,400; g.f(rect(0,0,W,H),'#0a0910'); P=rect(70,70,W-70,H-70); g.grad(P,'#15131e','#08070c',0,70,0,1000); g.leaf(P,1,5); g.leaf(rect(90,90,W-90,H-90),.8,1.8); [g.pat(q,'lat',1.3,.75) for q in(rect(90,90,W-90,134),rect(90,H-134,W-90,H-90))]
    E=[None,lambda:buddha(g,0,120,.62,t),lambda:zhur_face(g,0,10,1.35,t,1.),lambda:(man(g,0,700,2.9,1,CINN,'flower',TURQ,hd=ROGMOG(),t=t)),lambda:(g.push(-250,215,0,.6),tiger(g,0,130,1.,1,t,.5,0),g.pop()),lambda:palace(g,0,170,.75,3,CINN),lambda:wrath(g,0,20,1.25,'#3a2a6a',t,1.),lambda:bird(g,40,60,1.7,-1,'raven',t,None,-.2),lambda:horse(g,-60,190,1.0,1,'bay',t*5,'gallop',t=t),lambda:donkey(g,-190,520,1.7,1,t,tear=.5),lambda:wrath(g,0,30,1.1,'#2a4a8a',t,.7,horns=True),lambda:(sun(g,-70,0,80,t),moon(g,90,0,72,.6)),lambda:(horse(g,-20,190,.95,1,'bay',t*5,'gallop',t=t,rider=rider(CINN,hd=GES(),cape=LAPIS,t=t)))][i]
    C_=(560,540); g.halo(*C_,420,'#6a4ab0',.4); rays(g,*C_,250,330,72,t,.8); g.body(circ(*C_,246),'#141028',GOLD,6,.3,.1,30); g.clip(circ(*C_,242)); g.push(*C_); E(); g.pop(); g.pop(); g.leaf(circ(*C_,246),1,6); g.leaf(circ(*C_,262),.8,2)
    Q,_=textpath(n,150,1270,480); g.leaf(Q); L=ti.split(' ') if textpath(ti,92)[1]>600 else [ti]; 
    if len(L)>1: m=(len(L)+1)//2; L=[' '.join(L[:m]),' '.join(L[m:])]
    [g.f(textpath(l,92,1270,620+j*104)[0],'#fdf1d2') for j,l in enumerate(L)]
