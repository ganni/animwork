from eng import *
GOLD='#d9a45f'; RUST='#a8431c'; TEAL='#1f7f84'; BLACK='#1d1a20'; INK='#2a1206'
DAY=((1.9,1.55,1.12),(.26,.29,.40)); DAWN=((2.1,1.35,.80),(.24,.27,.42)); NIGHT=((.62,.80,1.12),(.07,.10,.21)); DUSK=((2.0,1.15,.75),(.30,.25,.40))
cos,sin,pi=np.cos,np.sin,np.pi
def prints(steps,scale=1.0,depth=-12,ink='#5a3018',soft=.12,al=90):
    m=Z8.copy(); R=np.full((TH,TW),99,np.float32); 
    for x,y,a,t,s in steps:
        ox,oy=-sin(a)*s*11*scale,cos(a)*s*11*scale; deg=np.degrees(a)
        for dx,rx,ry in ((8,13.5,6.4),(-15,6.6,5.2)):
            c=(int((x+ox+cos(a)*dx*scale+OX)*16),int((y+oy+sin(a)*dx*scale+OY)*16))
            cv2.ellipse(m,c,(int(rx*scale*16),int(ry*scale*16)),deg,0,360,255,-1,cv2.LINE_AA,SH)
        X,Y,r=int(x+OX),int(y+OY),int(36*scale); y0,x0=max(Y-r,0),max(X-r,0)
        sub=R[y0:Y+r,x0:X+r]; np.minimum(sub,t,out=sub)
    d=bl(m,1.5)/255; rim=np.clip(bl(m,5)/255*1.2-d,0,1)
    return L(depth*1.25*d+7*rim,bl(m,1.5)*al/255*.8,ink,R,soft)
def walk(pts,t0,t1,step=46,seed=1,jit=.35,scale=1):
    p=np.array(pts,float); 
    # smooth curve through the points
    u=np.linspace(0,len(p)-1,600); i=np.clip(u.astype(int),0,len(p)-2); w=(u-i)[:,None]
    g=lambda k:p[np.clip(k,0,len(p)-1)]
    c=.5*((2*g(i))+(-g(i-1)+g(i+1))*w+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*w**2+(-g(i-1)+3*g(i)-3*g(i+1)+g(i+2))*w**3)
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; r=np.random.default_rng(seed); out=[]; q=step*.3; k=1
    while q<s[-1]-4:
        x,y=np.interp(q,s,c[:,0]),np.interp(q,s,c[:,1]); x2,y2=np.interp(q+4,s,c[:,0]),np.interp(q+4,s,c[:,1])
        out.append((x,y,np.arctan2(y2-y,x2-x),t0+(t1-t0)*q/s[-1],k)); k=-k; q+=step*(1+(r.random()-.5)*2*jit)
    return out
cv2.setNumThreads(1); HB=np.zeros((TH,TW),np.float32); CB=np.zeros((TH,TW,3),np.float32)
class Scene:
    dur=6; sun,amb=DAY; k=.55; m=.45; flip=0; wind=150; gain=.30
    def __init__(s): s.H0=None; s.build()
    def base(s,H,C): s.H0=np.ascontiguousarray((H+GH*.9).astype(np.float32)); s.C0=C
    def draw(s,H,C,t): pass
    def cam(s,t): return dict(z=1.02+.006*t)
    def frame(s,t):
        H,C=HB,CB; np.copyto(H,s.H0); np.copyto(C,s.C0); s.draw(H,C,t)
        return camera(light(H,C,t+7,s.sunat(t),s.amb,s.m,s.kat(t),s.wind,s.gain,s.flip),**s.cam(t))
    def sunat(s,t): return s.sun
    def kat(s,t): return s.k
CX,CY=960,440
def planet(cx,cy,r,seed,bands=7,amp=46):
    d=np.hypot(XX-cx,YY-cy); z=np.sqrt(np.clip(1-(d/r)**2,0,1)); lat=(YY-cy)/r+.16*(XX-cx)/r
    w=noise(120*r/330,seed,3)*.05; b=np.sin((lat+w)*bands*pi/(.45+.55*z)); inn=(d<r)
    h=np.where(inn,amp*z+3.2*b*np.clip(z*2,0,1),0); moat=-13*np.exp(-((d-r-13)/11)**2)+8*np.exp(-((d-r-36)/14)**2)
    return (h+moat).astype(np.float32),d,b,z
class Open(Scene):
    dur=6; sun,amb=DAWN
    def build(s):
        s.base(ripples(3),basecol(GOLD)); h,d,b,z=planet(CX,CY,320,4,7,84)
        th=np.arctan2(YY-CY,XX-CX); R=.0+((th+pi*.75)%(2*pi))/(2*pi)*1.9+d/320*.25+noise(40,6,2)*.05
        A=np.clip(disc(CX,CY,320)*(.50+.38*b)*np.clip(z*4,0,1),0,255)
        s.ls=[L(h,A,'#c5672a',R-.9,.5),caption('Арракис. Усгүй, элсэн гариг.',t0=1.7,size=80)]
        s.m1=[planet(0+960,440,34,8,3,18)[0],planet(960,440,24,9,3,14)[0]]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
        for i,(a0,rx,ry,r) in enumerate(((2.75+t*.13,560,255,34),(-.62+t*.17,470,300,24))):
            x,y=CX+rx*cos(a0),CY+ry*sin(a0); M=np.float32([[1,0,x-960],[0,1,y-440]]); q=int(r*3)
            Y,X=int(y+OY),int(x+OX); p=cv2.warpAffine(s.m1[i],M,(TW,TH)); 
            tr=np.exp(-((np.hypot((XX-CX)/rx,(YY-CY)/ry)-1)*rx/7)**2)
            H[Y-q:Y+q,X-q:X+q]+=p[Y-q:Y+q,X-q:X+q]
            k=cl=np.clip(p[Y-q:Y+q,X-q:X+q]/8,0,1)[:,:,None]*.7; C[Y-q:Y+q,X-q:X+q]+=(col('#f0dcb8')-C[Y-q:Y+q,X-q:X+q])*k
    def kat(s,t): return .40+.03*t
    def cam(s,t): return dict(z=1.09-.07*ss(0,5.5,t))
class Spice(Scene):
    sun,amb=DAY
    def build(s):
        s.base(ripples(13,ang=.6),basecol('#e0b06c',14)); d=np.hypot(XX-CX,YY-CY); th=np.arctan2(YY-CY,XX-CX)
        n=noise(70,15,4)
        sp=np.cos(3*(th-np.log(d/60+1)*1.55)+n*.5); arm=ss(-.15,.75,sp)*ss(560,250,d+n*30); core=ss(190,90,d+n*14)
        A=np.clip((arm*.95+core),0,1)*ss(860,760,YY); R=.15+d/560*2.5+n*.10
        str_=np.sin(d/9.5-th*3+n*2.2); s.ls=[L(bl(A*255,3)/255*(12+5*str_)+core*24,A*255,RUST,R-.6,.55),L(None,A*255*ss(.5,.95,str_)*.75,'#d9772f',R-.4,.5),L(None,core*255*ss(.55,.8,noise(9,18))*.9,'#f0a850',.4+n*.05,.6)]
        # star roads: a groove from the centre to each star
        r=np.random.default_rng(5); lin=Z8.copy(); RL=np.full((TH,TW),99,np.float32); st=Z8.copy(); RS=np.full((TH,TW),99,np.float32)
        stars=[(150,170),(330,640),(110,470),(480,120),(760,95),(1180,100),(1440,150),(1780,210),(1650,440),(1800,650),(1500,690),(620,740)]
        for i,(x,y) in enumerate(stars):
            a=np.array([CX,CY],float); b=np.array([x,y],float); u=(b-a)/np.hypot(*(b-a)); nrm=np.array([-u[1],u[0]]); q=np.linspace(0,1,60)[:,None]
            c=a+(b-a)*q+nrm*np.sin(q*pi)*60; Lm=np.hypot(*(b-a)); one=poly(c[int(60*150/Lm):56],False,5); np.maximum(lin,one,out=lin)
            t0=2.0+i*.12; e=cv2.dilate(one,np.ones((15,15)))>0; RL[e]=np.minimum(RL[e],(t0+(d-150)/900*1.5)[e])
            disc(x,y,13+r.random()*9,st); e=np.hypot(XX-x,YY-y)<60; RS[e]=t0+(Lm-150)/900*1.5
        g=bl(lin,2)/255
        s.ls+=[L(-14*g+6*np.clip(bl(lin,6)/255*2-g,0,1),bl(lin,1.5),RUST,RL,.3),L(bevel(st,17,13)-5*np.clip(bl(st,8)/255-st/255.,0,1),st,'#fff1cf',RS,.35),
              caption('Зөвхөн эндээс олдох амтлагч оддын замыг нээдэг.',t0=1.0,size=68)]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.08-.06*ss(0,5.5,t))
def split(): return 960+70*np.sin(YY/150)+noise(90,22,3)*22
class Houses(Scene):
    def build(s):
        s.base(ripples(23,ang=-.2),basecol(GOLD,24)); q=XX-split(); low=ss(800,775,YY+noise(60,25,2)*8)
        # west: waves of an ocean world
        rows=np.zeros((TH,TW),np.float32); 
        ph=(YY+34*np.sin(XX/92+YY/210)+14*np.sin(XX/41))/58; f_=ph-np.floor(ph); wv=np.where(f_<.75,f_/.75,(1-f_)/.25)**1.6
        A=ss(-14,-34,q)*low; R=.0+(-q)/960*1.7+noise(60,26,3)*.12
        s.ls=[L(A*(7+20*wv),A*255,TEAL,R-.4,.5),L(None,A*255*ss(.72,.98,wv),'#e9efe0',R-.1,.5)]
        # east: stepped slabs of an industrial world
        u=(XX*.8+YY*.6); v=(YY*.8-XX*.6); w1=np.floor(u/118); w2=np.floor((v+w1*37)/84); hs=np.modf(np.abs(np.sin(w1*12.99+w2*78.2)*43758.5))[0]
        fu=np.minimum(u/118-w1,1-(u/118-w1))*118; v_=(v+w1*37)/84; fv=np.minimum(v_-np.floor(v_),1-(v_-np.floor(v_)))*84
        edge=ss(3,9,np.minimum(fu,fv)); B=ss(14,34,q)*low; Rb=.35+q/960*1.7+hs*.35
        s.ls+=[L(B*(6+edge*(8+34*hs)),B*255,BLACK,Rb-.4,.45),L(None,B*255*(hs>.80)*edge*.8,'#7d2f1c',Rb-.1,.45)]
        for t_,x,ink in (('Атрейдес',470,'#fff3d8'),('Харконнен',1450,'#f0c9a0')):
            m=text(t_,112,x,425); pad=ss(0,1,np.clip(bl(cv2.dilate(m,np.ones((61,61))),16)/255*1.5,0,1))
            a=TEAL if x<900 else BLACK
            for l in s.ls: 
                if (x<900)==(l is s.ls[0] or l is s.ls[1]): 
                    l.dh=np.ascontiguousarray((l.dh*(1-pad)+(9*pad if l.A.max()and l.dh.any() else 0)).astype(np.float32))
                    if not l.dh.any(): l.A=np.ascontiguousarray((l.A*(1-pad)).astype(np.uint8))
            xs=np.flatnonzero(m.any(0))-OX; s.ls.append(L(15*bl(m,1.2)/255,np.clip(bl(m,.7)*1.35,0,255),ink,(1.5 if x<900 else 2.1)+(XX-xs[0])/(xs[-1]-xs[0])*.8,.3))
        s.ls.append(caption('Хоёр их угсаа түүний төлөө өрсөлдөнө.',t0=.9,size=76))
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.02+.03*ss(0,6,t))
def palace(cx=960,by=790,s_=1.0,seed=31):
    """stepped desert halls: blocks, arches, a stair"""
    r=np.random.default_rng(seed); h=np.zeros((TH,TW),np.float32); A=Z8.copy(); arch=Z8.copy(); T=np.zeros((TH,TW),np.float32)
    tiers=[(620,150,16),(450,130,22),(290,120,28),(150,130,34)]; y=by
    for i,(w,hh,z) in enumerate(tiers):
        w*=s_; hh*=s_; m=poly([(cx-w,y),(cx-w+14,y-hh),(cx+w-14,y-hh),(cx+w,y)]); b=bevel(m,z,9); h=np.maximum(h,b); np.maximum(A,m,out=A)
        cor=poly([(cx-w-4,y-hh+16*s_),(cx-w-4,y-hh-8*s_),(cx+w+4,y-hh-8*s_),(cx+w+4,y-hh+16*s_)]); h=np.maximum(h,bevel(cor,z+8,6)); np.maximum(A,cor,out=A)
        n=int(w/50)*2+1; 
        for k in range(n):
            x=cx+(k-(n-1)/2)*(2*w-60*s_)/n
            if i==0 and abs(x-cx)<70*s_: continue
            aw=15*s_; ah=hh*.52; poly([(x-aw,y-8),(x-aw,y-ah),(x-aw*.7,y-ah-aw*.8),(x,y-ah-aw*1.25),(x+aw*.7,y-ah-aw*.8),(x+aw,y-ah),(x+aw,y-8)],img=arch)
        y-=hh
    # great door and stair
    poly([(cx-44*s_,by),(cx-44*s_,by-80*s_),(cx-26*s_,by-106*s_),(cx,by-118*s_),(cx+26*s_,by-106*s_),(cx+44*s_,by-80*s_),(cx+44*s_,by)],img=arch)
    h=h-bl(arch,1.2)/255*26
    return h.astype(np.float32),A,arch
class Fall(Scene):
    sun,amb=DUSK
    def build(s):
        s.base(ripples(33,ang=.1),basecol('#cf9a5c',34)); h,A,ar=palace()
        n=noise(80,36,4); q=(1500-XX)+ (YY-400)*.35; V=2.0+q/1900*2.3+n*.13
        s.p=[L(h,A*.62,TEAL,V=V,vs=.9),L(None,ar,'#0f2f36',V=V,vs=.7)]
        low=ss(850,815,YY+n*8); reach=ss(-300,-160,XX+n*50)
        B=low*reach; gust=noise(120,37,3,3)
        s.b=L(B*(9+7*np.sin((XX+YY*.5+n*40)/17)+gust*4),B*255,BLACK,V-.25,.5)
        r=np.random.default_rng(4); rub=Z8.copy()
        for i in range(120):
            x=960+r.normal()*330; y=770-abs(r.normal())*90; a=r.random()*6; w=6+r.random()**2*30; hh=w*(.4+r.random()*.5)
            c=[(x+cos(a+e)*np.hypot(w,hh),y+sin(a+e)*np.hypot(w,hh)*.7) for e in (.6,2.5,3.7,5.7)]; poly(c,img=rub)
        rub=(rub*low).astype(np.uint8); s.r=L(bevel(rub,17,6),rub*.75,'#2f6e74',V+.25,.4); s.cp=caption('Урвалт. Атрейдесийн өргөө нурав.',t0=1.0)
    def draw(s,H,C,t):
        for l in s.p+[s.b,s.r,s.cp]: l.put(H,C,t)
    def cam(s,t): j=np.exp(-((t-3.1)/.8)**2)*2.2; return dict(z=1.05,cx=960+j*sin(t*31),cy=540+j*sin(t*37+1))
class Desert(Scene):
    sun,amb=NIGHT; k=.42; wind=110
    def build(s):
        H=ripples(43,wl=30,amp=2.6,ang=.9,dune=30); u=YY+90*np.sin(XX/300+.6)+noise(200,44,2)*24
        for c,a in ((150,44),(420,60),(700,46)):
            q=u-c; H+=a*np.where(q<0,np.exp(-(q/95)**2),np.exp(-(q/26)**2))
        s.base(H*(1-.75*ss(850,900,YY)),basecol('#a3a0a4',45))
        w1=walk([(-90,690),(240,600),(560,640),(860,500),(1160,520),(1420,360),(1700,330),(2030,190)],-.6,5.3,50,2)
        w2=walk([(-120,752),(220,664),(545,704),(850,566),(1160,580),(1430,424),(1700,392),(2030,255)],-.75,5.0,40,3,scale=1)
        s.ls=[prints(w1,1.05,-14,'#2c2b4c',al=120),prints(w2,.88,-12,'#2c2b4c',al=120),caption('Залуу Пол ээжийнхээ хамт цөл рүү зугтав.',ink='#0b0a18',t0=.9,size=70)]
        s.hush=np.ascontiguousarray((-1*Z).astype(np.float32))
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.07,cx=930+60*ss(0,6,t),cy=540)
class Fremen(Scene):
    sun,amb=DAWN; wind=60
    def build(s):
        n=noise(150,54,2); d=np.hypot((XX-CX)/1.45,YY-430)+n*11; s.d=d
        H=ripples(53,ang=1.2)*ss(190,300,d); H=H-34*ss(196,140,d)+13*np.exp(-((d-215)/26)**2); C=basecol('#d79a5c',55); 
        s.base(H*1.0,C); s.w=ss(168,160,d); s.wi=np.flatnonzero(s.w.ravel()>0); A=s.w*255; s.water=L(None,A,'#0f7f8a',d/170*1.4-.5+n*.05,.4)
        r=np.random.default_rng(6); ls=[]; st=[]
        for i in range(17):
            a=i/17*2*pi+r.normal()*.09
            if sin(a)>.35 and abs(cos(a))<.8: continue
            q=np.array([cos(a),sin(a)]); e=np.array([CX,430])+q*[330,245]; o=np.array([CX,430])+q*[1240,900]; mid=(e+o)/2+np.array([-q[1],q[0]])*r.normal()*70
            t0=-.6+r.random()*1.2; st+=walk([o,mid,e],t0,t0+3.9,46,i,scale=.9)
        st=[p for p in st if p[1]<840]
        s.ls=[prints(st,.92,-12,al=110),caption('Цөлийн ард түмэн фримен тэднийг хүлээж авав.',t0=1.1,size=68)]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
        s.water.put(H,C,t); a=ss(.6,1.8,t); i=s.wi; d=s.d.ravel()[i]; h=H.ravel(); g=GH.ravel()[i]
        X=XX.ravel()[i]; Y=YY.ravel()[i]; sl=0
        for t0 in (.9,2.4,3.9):
            u=t-t0
            if u>0: v=d-u*58; sl=sl+np.cos(v/6.5)*np.exp(-(v/30)**2)*np.exp(-u*.35)
        lt=((X-CX)*-.8+(Y-430)*-.6)/np.maximum(np.hypot(X-CX,Y-430),30); sl=sl*lt*.85+.35*np.sin(d/15-t*1.2+X/70)*np.sin(Y/23+t*.8+X/90)
        w=s.w.ravel()[i]*a; h[i]=h[i]*(1-w)+w*-14
        cc=C.reshape(-1,3); cc[i]+=(col('#1fa09c')-cc[i])*(w*.8)[:,None]; cc[i]+=(col('#07394a')-cc[i])*(ss(168,40,d)*w*.85)[:,None]
        cc[i]+=(col('#d6f6ea')-cc[i])*(np.clip(sl*.42,0,.75)*w)[:,None]; cc[i]*=1-(np.clip(-sl*.40,0,.6)*w)[:,None]
    def cam(s,t): return dict(z=1.02+.07*ss(0,6,t),cy=540-20*ss(0,6,t))
class Worm(Scene):
    sun,amb=DAY; k=.42; wind=220
    def build(s):
        s.base(ripples(63,wl=30,ang=.35,dune=20),basecol('#dca766',64))
        c=[]; 
        for u in np.linspace(0,1,60): c.append((-620+u*1130,760-u*70-60*np.sin(u*pi)))
        # comes in low, then circles the still footprints
        cx,cy=985,430; a0=np.arctan2(690-cy,510-cx)
        x0,y0=c[-1]; r0=np.hypot((x0-cx)/1.55,y0-cy); a0=np.arctan2(y0-cy,(x0-cx)/1.55)
        for u in np.linspace(0,1,260)[1:]: a=a0-u*2*pi*1.0; rr=r0+(262-r0)*ss(0,.35,np.float64(u)); c.append((cx+1.55*rr*cos(a),cy+rr*sin(a)))
        c=np.array(c); ker=np.hanning(31); ker/=ker.sum(); pc=np.pad(c,((15,15),(0,0)),'edge'); c=np.stack([np.convolve(pc[:,i],ker,'valid') for i in (0,1)],1)
        s_=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=np.arange(0,s_[-1],6); c=np.stack([np.interp(q,s_,c[:,0]),np.interp(q,s_,c[:,1])],1); s.total=s_[-1]; e=q<=s.total-225; c=c[e]; q=q[e]
        # nearest path point for every grain at quarter size
        P=np.ascontiguousarray(c.astype(np.float32)); Q=np.ascontiguousarray(q.astype(np.float32)); s.S=np.zeros((TH,TW),np.float32); s.D=np.zeros((TH,TW),np.float32)
        K.nearest(TW,TH,OX,OY,len(c),fp(P),fp(Q),fp(s.S),fp(s.D))
        st=walk([(1960,250),(1600,330),(1330,400),(1010,430)],-1.6,1.9,46,8); s.ls=[prints(st,1.0,-13,al=110),caption('Пол аварга элсэн хорхойг номхруулж сурав.',t0=1.0,size=70)]
    def draw(s,H,C,t):
        s.ls[0].put(H,C,t); head=250+(s.total-230-250)*(1-(1-np.clip(t/5.2,0,1))**1.75)
        K.worm(NPX,fp(H),fp(C),fp(s.S),fp(s.D),fp(GR2),f(head),f(1500),f(78),f(62),fp(col('#9c6a46')),f(1.0)); s.ls[1].put(H,C,t)
    def cam(s,t): return dict(z=1.05)
class Throne(Scene):
    sun,amb=DAWN; wind=420
    def build(s):
        n=noise(80,72,4); low=ss(850,815,YY+n*8)
        H=ripples(73,wl=24,amp=3,dune=24); C=basecol(GOLD,74); K_=low*ss(0,1,(low>0)*1.)
        dark=basecol(BLACK,75); C0=C+(dark-C)*low[:,:,None]; s.base(H+low*9,np.ascontiguousarray(C0.astype(np.float32)))
        h,A,ar=palace(); s.H2=np.ascontiguousarray((ripples(76,ang=.1)*.8+h+GH*.9).astype(np.float32))
        C2=basecol(GOLD,74); a=(A/255.)[:,:,None]*.8; C2=C2+(col('#f3d193')-C2)*a; a=(ar/255.)[:,:,None]; C2=C2+(col('#5b2a12')-C2)*a; s.C2=np.ascontiguousarray(C2.astype(np.float32))
        s.R=np.ascontiguousarray((.7+(XX+170+YY*.3)/2300*2.3+n*.12).astype(np.float32))
        st=walk([(300,1010),(560,905),(820,872),(945,820),(960,775)],2.6,4.7,36,9)
        s.ls=[prints([p for p in walk([(-60,850),(330,858),(700,850),(900,832),(958,778)],2.7,5.0,40,9)],.8,-11,al=130),caption('Пол гаригийг эргүүлэн авч, эзэн хаан болов.',t0=1.0,size=70,y=962)]
    def draw(s,H,C,t):
        K.wipe(NPX,fp(H),fp(C),fp(s.H2),fp(s.C2),fp(s.R),fp(GR2),f(t),f(.75))
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.02+.04*ss(0,6,t))
class Cost(Scene):
    sun,amb=DAY; wind=170
    def build(s):
        s.base(ripples(83,ang=.8),basecol('#d8a263',84)); r=np.random.default_rng(12); st=[]; n=noise(70,85,3)
        cx,cy=960,760; T=np.full((TH//4,TW//4),0,np.float32); m=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        def grow(x,y,a,t,g):
            l=130+r.random()*70; x2,y2=x+cos(a)*l*1.25,y+sin(a)*l; dt=.62
            w=walk([(x,y),((x+x2)/2+r.normal()*9,(y+y2)/2+r.normal()*9),(x2,y2)],t,t+dt,34,int(r.integers(9999)),.2); st.extend(w)
            if g<6 and -80<x2<2000 and y2>-60:
                k=(2 if g<5 else 1); 
                for i in range(k): grow(x2,y2,np.clip(a+(i-(k-1)/2)*.62+r.normal()*.10,-3.35,.2),t+dt*.9,g+1)
        grow(cx,cy,-pi/2,.0,0); grow(cx,cy,-pi/2-.75,.45,1); grow(cx,cy,-pi/2+.75,.45,1); grow(cx,cy,-pi+.12,.7,2); grow(cx,cy,-.12,.7,2)
        st=[p for p in st if p[1]<835]
        d=np.hypot((XX-cx)/1.25,YY-cy); A=ss(850,800,YY+n*10)*(.80+.16*n); s.st=L(None,np.clip(A,0,1)*255,'#8f4d24',.5+d/900*4.0+n*.18,1.0)
        s.ls=[s.st,prints(st,.74,-12,'#3a1a0a',al=200),caption('Гэвч түүнийг шүтсэн сохор итгэл дайн дэгдээнэ.',t0=1.2,size=68)]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.09-.07*ss(0,5.6,t),cy=540+20*(1-ss(0,5.6,t)))
class Title(Scene):
    dur=9; sun,amb=DAWN; k=.5
    def build(s):
        s.base(ripples(93,ang=.25,amp=1.7,dune=16),basecol('#e2b373',94)); cx,cy=560,520; h,d,b,z=planet(cx,cy,330,4,7,84)
        A=np.clip(disc(cx,cy,330)*(.50+.38*b)*np.clip(z*4,0,1),0,255); n=noise(80,95,4); R=d/330*.6-1.4+n*.05
        dg=np.hypot(XX-cx+90,YY-cy+110)+n*46; G=ss(150,120,dg)*np.clip(z*2,0,1)
        s.ls=[L(h,A,'#c5672a',R,.6),L(G*7*(1+.5*np.sin(n*9)),G*255,'#2f7d57',3.2+dg/150*2.4,.6)]
        def word(t_,sz,y,t0,dp,tr=0,du=1.0,ink=INK):
            m=text(t_,sz,1330,y,'mm',tr); xs=np.flatnonzero(m.any(0))-OX; q=bl(m,1.6 if sz>150 else 1.1)/255
            return L(-dp*q+6*np.clip(bl(m,7)/255-q,0,1),np.clip(bl(m,.7)*1.35,0,255),ink,t0+(XX-xs[0])/(xs[-1]-xs[0])*du+noise(30,8)*.05,.35)
        rule=poly([(1120,628),(1540,628)],False,5); s.ls+=[word('Дюн',330,440,1.0,20,8,1.4),L(-8*bl(rule,1.3)/255,bl(rule,1),RUST,2.3+(XX-1120)/420*.7,.3),word('Фрэнк Херберт',78,712,2.7,10,3),word('Номын тойм',54,806,3.3,9,4)]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def cam(s,t): return dict(z=1.01+.025*ss(0,9,t))
ALL=[('open',Open),('spice',Spice),('houses',Houses),('fall',Fall),('desert',Desert),('fremen',Fremen),('worm',Worm),('throne',Throne),('cost',Cost),('title',Title)]
