import scenes as I
from scenes import *
_cap=I.caption
BLUE='#2a5fb4'; GREEN='#2f7d57'; ICE='#e4f1f0'; BONE='#f3dfb8'; ROCK='#6b4630'; GOLDP='#f2b544'; DARK='#241a1c'
MORN=((2.0,1.45,.95),(.25,.28,.42)); NOON=((1.85,1.68,1.36),(.30,.33,.42)); COOL=((1.35,1.42,1.5),(.22,.26,.36))
def cap2(a,b,ink=INK,t1=5.9,t2=6.6,size=64):
    out=[]
    for txt,t0,v in ((a,.8,t1),(b,t2,None)):
        lines=txt.split('\n')
        for i,ln in enumerate(lines):
            sz=size
            while True:
                m=text(ln,sz,960,(946 if len(lines)==1 else 900+i*88),'mm',1); xs=np.flatnonzero(m.any(0)); p,q=xs[0]-OX,xs[-1]-OX
                if q-p<1640: break
                sz-=2
            d=bl(m,1.2)/255; lip=np.clip(bl(m,5)/255-d,0,1); R=t0+i*.55+(XX-p)/(q-p)*.9+noise(30,8)*.05
            V=None if v is None else v+(XX-160)/1600*.55+noise(30,9)*.06
            out.append(L(-9*d+5*lip,np.clip(bl(m,.7)*1.4,0,255),ink,R,.28,V,.35))
    return out
def keep(s):
    w=ss(812,850,YY); s.H2=np.ascontiguousarray((s.H2*(1-w)+s.H0*w).astype(np.float32)); s.C2=np.ascontiguousarray((s.C2*(1-w[:,:,None])+s.C0*w[:,:,None]).astype(np.float32))
BAKE=True
class S2(Scene):
    dur=12; ca=cb=''; ink=INK; sand=GOLD; seed=0; rp={}; csize=64; z0=1.03; z1=1.06
    def build(s):
        s.ls=[]; q=dict(ang=.25,amp=2.0,dune=22); q.update(s.rp)
        s.calm=ss(870,810,YY); h=ripples(100+s.seed*7,**q); s.base(h*(.45+.55*s.calm),basecol(s.sand,101+s.seed)); s.pic(); s.caps=cap2(s.ca,s.cb,s.ink,size=s.csize) if s.ca else []
    def pic(s): pass
    def dyn(s,H,C,t): pass
    def draw(s,H,C,t):
        while s.ls:   # a settled first layer becomes part of the ground, so it is not drawn again
            _,b,c=s.ls[0].span()
            if t>c: s.ls.pop(0)
            elif BAKE and t>b and s.ls[0].V is None: l=s.ls.pop(0); l.put(s.H0,s.C0,t); l.put(H,C,t)
            else: break
        for l in s.ls: l.put(H,C,t)
        s.dyn(H,C,t)
        for l in s.caps: l.put(H,C,t)
    def cam(s,t): return dict(z=s.z0+(s.z1-s.z0)*ss(0,12,t))
class Lines:
    def __init__(s): s.m=Z8.copy(); s.R=np.full((TH//2,TW//2),99,np.float32); s.seg=[]
    def add(s,pts,t0,t1,w=6):
        p=np.array(pts,float); poly(p,False,w,s.m); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; d/=max(d[-1],1)
        for i in range(len(p)-1): s.seg.append((t0+(t1-t0)*(d[i]+d[i+1])/2,p[i],p[i+1],w))
    def layer(s,depth=-14,ink=RUST,al=1.,soft=.25,V=None,vs=.6):
        for t,a,b,w in sorted(s.seg,key=lambda q:-q[0]):
            cv2.line(s.R,(int((a[0]+OX)/2),int((a[1]+OY)/2)),(int((b[0]+OX)/2),int((b[1]+OY)/2)),float(t),int(w/2+14))
        g=bl(s.m,1.6)/255; lip=np.clip(bl(s.m,6)/255*2-g,0,1)
        return L(depth*g+(5 if depth<0 else -3)*lip,bl(s.m,1.2)*al,ink,cv2.resize(s.R,(TW,TH),interpolation=cv2.INTER_NEAREST),soft,V,vs)
def curve(p,n=60):
    p=np.array(p,float); u=np.linspace(0,len(p)-1,n); i=np.clip(u.astype(int),0,len(p)-2); w=(u-i)[:,None]; g=lambda k:p[np.clip(k,0,len(p)-1)]
    return .5*((2*g(i))+(-g(i-1)+g(i+1))*w+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*w**2+(-g(i-1)+3*g(i)-3*g(i+1)+g(i+2))*w**3)
def person(x,y,k,m=None):   # a robed figure, feet at (x,y)
    m=np.zeros((TH,TW),np.uint8) if m is None else m; q=Z8.copy(); disc(x,y-352*k,46*k,q); poly([(x+a*k,y+b*k) for a,b in ((-20,-318),(20,-318),(62,-290),(84,-215),(98,-90),(66,-84),(58,-60),(70,0),(-70,0),(-58,-60),(-66,-84),(-98,-90),(-84,-215),(-62,-290))],img=q); q=((bl(q,5*k+1)>120)*255).astype(np.uint8); return np.maximum(m,bl(q,1).astype(np.uint8))
def raise_(m,h,r,c,R=None,soft=.5,V=None,vs=.6,al=1.): return L(bevel(m,h,r)-5*np.clip(bl(m,9)/255-m/255.,0,1),m*al,c,R,soft,V,vs)
def rad(x,y,t0,sp,j=.06,seed=7): return t0+np.hypot(XX-x,YY-y)/sp+noise(40,seed,2)*j
def heap(x,y,r,h,c,t0,seed=3,sp=160,V=None):
    n=noise(50,seed,3); d=np.hypot(XX-x,YY-y)+n*r*.07; k=np.clip(1-d/r,0,1); return L(h*k**.85*(1+.10*np.sin(d/7+n*3)),ss(r*1.02,r*.9,d)*255,c,t0+d/sp,.6,V,.8)
def label(t_,x,y,size,t0,ink=INK,h=-8,du=.6,V=None):
    m=text(t_,size,x,y,'mm',1); xs=np.flatnonzero(m.any(0))-OX; d=bl(m,1.1)/255
    return L(h*d+4*np.clip(bl(m,5)/255-d,0,1),np.clip(bl(m,.7)*1.4,0,255),ink,t0+(XX-xs[0])/(xs[-1]-xs[0])*du,.3,V,.5)
def medal(x,y,r,t0,c=BONE,h=16,V=None): return raise_(disc(x,y,r),h,12,c,rad(x,y,t0,r*1.6),.4,V)
def waterify(H,C,mask,d,t,a,rings=(),cx=960,cy=430,deep=(168,40)):
    i=np.flatnonzero(mask.ravel()>.004); X=XX.ravel()[i]; Y=YY.ravel()[i]; dd=d.ravel()[i]; sl=0
    for t0 in rings:
        u=t-t0
        if u>0: v=dd-u*58; sl=sl+np.cos(v/6.5)*np.exp(-(v/30)**2)*np.exp(-u*.35)
    lt=((X-cx)*-.8+(Y-cy)*-.6)/np.maximum(np.hypot(X-cx,Y-cy),30); sl=sl*lt*.85+.38*np.sin(X/31-t*1.2+Y/70)*np.sin(Y/19+t*.8+X/90)
    w=mask.ravel()[i]*(a if np.isscalar(a) else a.ravel()[i]); h=H.reshape(-1); h[i]=h[i]*(1-w)+w*-12; cc=C.reshape(-1,3); v=cc[i]
    v+=(col('#1fa09c')-v)*(w*.92)[:,None]; v+=(col('#07394a')-v)*(ss(deep[0],deep[1],dd)*w*.8)[:,None]
    v+=(col('#d6f6ea')-v)*(np.clip(sl*.42,0,.75)*w)[:,None]; v*=1-(np.clip(-sl*.40,0,.6)*w)[:,None]; cc[i]=v
def stampm(H,C,m,h,r,c,al=1.,flat=.8):   # a shape redrawn every frame
    ys=np.flatnonzero(m.any(1)); 
    if not len(ys): return
    xs=np.flatnonzero(m.any(0)); a,b,p,q=max(ys[0]-14,0),min(ys[-1]+14,TH),max(xs[0]-14,0),min(xs[-1]+14,TW); mm=m[a:b,p:q]
    d=cv2.distanceTransform((mm>127).astype(np.uint8),cv2.DIST_L2,3); x=np.clip(d/r,0,1); e=cv2.GaussianBlur((h*np.sqrt(1-(1-x)**2)).astype(np.float32),(0,0),1.)
    k=(mm/255.)[:,:,None]*al; H[a:b,p:q]=H[a:b,p:q]*(1-k[:,:,0]*flat)+e; C[a:b,p:q]+=(col(c)-C[a:b,p:q])*k
def qfield(fn): # smooth fields worked out at quarter size
    return cv2.resize(fn(XX[::4,::4],YY[::4,::4]).astype(np.float32),(TW,TH),interpolation=cv2.INTER_CUBIC)
def reuse(cls,ca_,cb_,sp=.55,light_=None,off=0,ink_=INK):
    class R(cls):
        dur=12
        def build(s):
            I.caption=lambda *a,**k:L(); 
            try: cls.build(s)
            finally: I.caption=_cap
            s.caps=cap2(ca_,cb_,ink_)
        def draw(s,H,C,t):
            cls.draw(s,H,C,t*sp+off)
            for l in s.caps: l.put(H,C,t)
        def cam(s,t): q=dict(cls.cam(s,t*sp+off)); q['z']=min(q['z'],1.055); return q
        def kat(s,t): return cls.kat(s,t*sp+off)
    if light_: R.sun,R.amb=light_
    return R
def card(num,title,motif=0,lt=DAWN,sand=GOLD):
    class K_(Scene):
        dur=6; sun,amb=lt; wind=260
        def build(s):
            d=np.hypot((XX-960)/1.9,YY-520); n=noise(200,300+motif,2)*10; rk=np.sin((d+n)/13)*ss(230,300,d)*3.4
            s.base(ripples(301+motif*3,amp=.7,dune=10)*.6,basecol(sand,302+motif)); s.ls=[L(rk,None,INK,(d-200)/520*1.5-.7,.6)]
            m=text(num,190,960,372,'mm',6); q=bl(m,1.5)/255; s.ls.append(L(20*q,np.clip(bl(m,.8)*1.3,0,255),RUST,rad(960,372,.1,420),.4))
            sz=150
            while True:
                m=text(title,sz,960,590,'mm',4); xs=np.flatnonzero(m.any(0))-OX
                if xs[-1]-xs[0]<1560: break
                sz-=6
            q=bl(m,1.4)/255; s.ls.append(L(-15*q+6*np.clip(bl(m,7)/255-q,0,1),np.clip(bl(m,.7)*1.35,0,255),INK,.7+(XX-xs[0])/(xs[-1]-xs[0])*1.1,.35))
        def draw(s,H,C,t):
            for l in s.ls: l.put(H,C,t)
        def kat(s,t): return .42+.035*t
        def cam(s,t): return dict(z=1.02+.03*ss(0,6,t))
    return K_
# ---------------------------------------------------------------- opening
O1=reuse(Open,'Энэ бол Арракис.\nХүмүүс түүнийг Дюн гэж нэрлэдэг.','Хамгийн хоосон энэ гариг\nэзэнт гүрний хамгийн үнэтэй газар.',.6)
class O2(Title):
    dur=12
    def build(s):
        Title.build(s); s.ls[1]=L(); s.ls[-1]=label('Хоёр номын дэлгэрэнгүй тойм',1330,806,56,3.3)
# ---------------------------------------------------------------- I the planet
class A1(S2):
    ca='Гаригийн бараг бүх гадаргуу элс.'; cb='Салхи нь элсэн уулсыг зогсолтгүй нүүлгэдэг.'; seed=1; sun,amb=MORN; wind=420; k=.36; rp=dict(ang=.1,amp=2.4,dune=10)
    def pic(s):
        X2=np.tile(np.arange(-OX,TW*2-OX,dtype=np.float32),(TH,1)); r=np.random.default_rng(3); D=np.zeros((TH,TW*2),np.float32); wob=np.hstack([noise(260,400,2),noise(260,400,2)[:,::-1]])*26
        for i in range(17):
            x,y,w=r.uniform(-100,TW*2-300),r.uniform(20,760),r.uniform(130,300); u=(X2-x+wob*.5)/w; v=(YY[:,:1]-y+0*X2)/(w*.75); c=u+v*v*.9
            f_=np.where(c<0,np.exp(-(c/.75)**2),np.exp(-(c/.16)**2))*np.exp(-(v/.72)**4); D=np.maximum(D,f_*w*.36)
        s.D=(cv2.GaussianBlur(D,(0,0),2.5)*s.calm[:,:1]).astype(np.float32)
    def dyn(s,H,C,t):
        x=TW*.72-t*34; M=np.float32([[1,0,x],[0,1,0]]); H+=cv2.warpAffine(s.D,M,(TW,TH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
class A2(S2):
    ca='Элсэн шуурга нь төмрийг ч элээж чадна.'; cb='Түүнээс зөвхөн хад чулуу л хамгаална.'; seed=2; sun,amb=DUSK; wind=900; sand='#c98a4c'
    def pic(s):
        r=np.random.default_rng(8); m=Z8.copy()
        for i in range(15):
            a=i/15*2*pi+r.normal()*.06; 
            if 1.2<a<1.75: continue
            x,y=960+cos(a)*215*1.25,430+sin(a)*175; w=r.uniform(38,66); poly([(x+cos(b)*w*r.uniform(.75,1.1),y+sin(b)*w*r.uniform(.65,1.)) for b in np.linspace(0,2*pi,8)[:-1]],img=m)
        s.ls=[raise_(m,62,20,ROCK,rad(960,430,.0,900)-1)]; s.hut=[raise_(disc(960+dx,430+dy,q),16,14,BONE,rad(960,430,6.3+j*.2,300)) for j,(dx,dy,q) in enumerate(((-52,-18,30),(34,-40,24),(22,38,34)))]
        s.n=noise(200,410,2)[::4,::4]*.12
    def dyn(s,H,C,t):
        def fn(x,y):
            dx,dy=(x-960)/1.25,y-430; r=np.hypot(dx,dy)+1; th=np.arctan2(dy,dx); w=np.sin(5*(th+np.log(r/60)*1.7)-t*2.6+s.n*6)+.5*np.sin(11*(th+np.log(r/60)*1.5)-t*4.1+s.n*9)
            return w*13*ss(225,330,r)*ss(870,800,y)
        q=qfield(fn); H+=q; k=np.clip(q/16,0,1)[:,:,None]*.45; C+=(col('#efc48a')-C)*k
        for l in s.hut: l.put(H,C,t)
class A3(S2):
    ca='Ус зөвхөн туйлын бяцхан мөсөнд бий.'; cb='Тиймээс энд ус мөнгөнөөс ч үнэтэй.'; seed=3; sun,amb=MORN
    def pic(s):
        cx,cy,r=600,440,300; h,d,b,z=planet(cx,cy,r,14,7,80); A=np.clip(disc(cx,cy,r)*(.5+.38*b)*np.clip(z*4,0,1),0,255); n=noise(40,420,3)*14
        s.ls=[L(h,A,'#c5672a',d/300*.5-1.2,.5),L(ss(8,-8,YY-(cy-r*.80)+n+((XX-cx)/r)**2*30)*np.clip(z*3,0,1)*7,ss(8,-8,YY-(cy-r*.80)+n+((XX-cx)/r)**2*30)*np.clip(z*4,0,1)*255,ICE,1.4+np.abs(XX-cx)/200,.6)]
        # one great drop, weighed against coins of sand
        dy=(YY-300)/1.0; x,y=1360,470; th=np.linspace(0,2*pi,90); w=190; pts=[(x+w*.72*sin(a)*sin(a/2)**1.6*1.25,y-w*1.18*cos(a)) for a in th]; m=poly(pts); s.wm=(bl(m,3)/255*(m>0)).astype(np.float32); s.d=np.ascontiguousarray(np.maximum(0,190-cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)*1.6).astype(np.float32)); s.x,s.y=x,y
        s.ls.append(L(9*np.clip(bl(m,10)/255*1.7-m/255.*1.7,0,1),None,INK,np.full_like(Z,2.6),1.2))
        r=np.random.default_rng(5); co=Z8.copy()
        for i in range(26): a=i/26*2*pi; disc(x+cos(a)*300,y-5+sin(a)*285,19+r.random()*6,co)
        s.ls.append(raise_(co*(YY<800),15,9,GOLDP,6.4+((np.arctan2(YY-y,XX-x)+pi)/(2*pi))*2.2,.3))
    def dyn(s,H,C,t):
        fill=ss(-10,30,YY-(s.y+240-(ss(2.4,5.6,t))*500)); waterify(H,C,s.wm,s.d,t,fill,(4.8,7,9.5),s.x,s.y+30,(180,20))
class A4(S2):
    ca='Цөлийнхөн биеийн чийгээ буцааж цуглуулдаг\nтусгай хувцас өмсдөг.'; cb='Ингэснээр өдөрт ердөө\nхэдхэн дусал ус алддаг.'; seed=4; sun,amb=NOON; sand='#e0b478'
    def pic(s):
        th=np.linspace(0,2*pi,400); c=np.stack([960+560*cos(th)*(1+.10*cos(2*th)),420+250*sin(th)+46*sin(3*th)],1); s.c=c; l=Lines(); l.add(c,-.5,2.4,46); g=l.layer(-20,'#8a5a34',.55); s.ls=[g]
        for k in range(12):
            a=k/12*2*pi; x,y=np.array([np.interp(a,th,c[:,0]),np.interp(a,th,c[:,1])]); s.ls.append(raise_(disc(x,y,38),13,8,BONE,rad(x,y,.4+k*.15,200),.3)); s.ls.append(L(-14*bl(disc(x,y,25),2)/255,disc(x,y,25),'#8a5a34',rad(x,y,.5+k*.15,200),.3))
        s.th=th; fg=person(960,560,.72); fg=((bl(fg,5)>120)*255).astype(np.uint8); s.ls.append(raise_(bl(fg,1).astype(np.uint8),34,18,'#6e5a48',.9+(600-YY)/420*1.4,.4))
    def dyn(s,H,C,t):
        a=ss(1.6,2.8,t); m=Z8.copy()
        for k in range(26):
            b=(k/26*2*pi+t*.42)%(2*pi); x,y=np.interp(b,s.th,s.c[:,0]),np.interp(b,s.th,s.c[:,1]); r=(9+6*abs(sin(k*2.4)))*a
            if r>1: disc(x,y,r,m)
        stampm(H,C,m,13,9,'#138c93')
        m=Z8.copy()
        for k in range(3):
            u=(t-6.8-k*1.5)/1.8
            if 0<u<1: disc(1500+u*260,300-k*8-u*110,22*(1-u*.85),m)
        if m.any(): stampm(H,C,m,12,8,'#138c93')
class A5(S2):
    ca='Херберт цөлийг амьд систем болгон бүтээжээ.'; cb='Элс, салхи, ус, амьтан: бүгд нэг гинжинд.'; seed=5; sun,amb=DAY
    def pic(s):
        P=[(960,170),(1390,420),(960,670),(530,420)]; l=Lines()
        for i in range(4):
            a0=-pi/2+i*pi/2; q=np.linspace(a0+.34,a0+pi/2-.34,40); l.add(np.stack([960+430*cos(q),420+250*sin(q)],1),2.0+i*.8,2.9+i*.8,11)
        s.ls=[l.layer(-16,RUST)]; n=noise(30,430,2)
        for i,(x,y) in enumerate(P):
            t0=.2+i*.8; m=disc(x,y,112); s.ls.append(raise_(m,20,14,[ '#e9b566','#ddd0b8','#1c8f93','#9c6a46'][i],rad(x,y,t0,260),.4)); X,Y=XX-x,YY-y; ins=bl(disc(x,y,98),3)/255
            f_=[np.sin((Y+14*np.sin(X/24))/6.5)*5, 7*np.sin(3*(np.arctan2(Y,X)+np.log(np.hypot(X,Y)/20+1)*2.6)), 6*np.sin(np.hypot(X,Y)/6.2), 0*X][i]
            if i==3:
                th=np.linspace(.4,5.6,50); w=poly(np.stack([x+58*cos(th),y+50*sin(th)],1),False,36); f_=bevel(w,24,15)*(1-.35*(np.sin(np.arctan2(Y,X)*22)>.6))
            s.ls.append(L(f_*ins,None,INK,rad(x,y,t0+.4,260),.4))
        for i,(t_,dx,dy) in enumerate((('салхи',1165,420),('ус',960,520),('амьтан',765,420),('элс',960,325))): s.ls.append(label(t_,dx,dy,58,6.7+[.5,1.,1.5,0][i]))
        s.ls=[l if not isinstance(l,list) else l[0] for l in s.ls]
        s.g=[]
# ---------------------------------------------------------------- II the spice
class B1(Spice):
    dur=12
    def build(s):
        I.caption=lambda *a,**k:L(); Spice.build(s); I.caption=_cap; s.ls=s.ls[:3]; s.caps=cap2('Арракис ганц зүйлээрээ үнэтэй: амтлагч.','Түүнийг өөр хаанаас ч олж чадахгүй.')
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t*.62)
        for l in s.caps: l.put(H,C,t)
    def cam(s,t): return dict(z=1.05+.05*ss(0,12,t))
class B2(S2):
    ca='Амтлагч насыг уртасгаж, ухамсрыг тэлдэг.'; cb='Гэхдээ нэг дассан хүн\nтүүнгүйгээр амьдарч чадахгүй.'; seed=7; sun,amb=DAWN
    def pic(s):
        def half(y): # width of the glass at a height
            u=np.abs(y-420)/300; return np.where(u<1,14+196*np.sqrt(np.clip(1-((u-.55)/.46)**2,0,1))*ss(.02,.35,u)+0*u,0)
        w=half(YY); s.inn=((np.abs(XX-960)<w)&(np.abs(YY-420)<292)).astype(np.uint8)*255; out=cv2.dilate(s.inn,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37))); ring=cv2.subtract(out,s.inn)
        s.ls=[raise_(ring,26,10,'#d9d3c0',-1.2+np.abs(YY-420)/400,.4),L(-16*bl(s.inn,3)/255,s.inn*.5,'#7a5636',-1+0*YY,.4)]
        for y in (105,735): s.ls.append(raise_(poly([(720,y-26),(1200,y-26),(1200,y+26),(720,y+26)]),44,12,'#7d4a2a',-1+0*YY,.3))
        s.n=noise(40,440,3)*5; s.i=(s.inn>127)
        ch=Z8.copy()
        for i in range(18):
            a=(i+.5)/18*2*pi; x,y=960+cos(a)*440,420+sin(a)*125; e=cv2.ellipse(ch,(int(x+OX),int(y+OY)),(52,24),np.degrees(np.arctan2(125*cos(a),-440*sin(a))),0,360,255,13,cv2.LINE_AA)
        s.top=[]; s.top.append(raise_(ch,46,6,'#5d4a44',6.6+((np.arctan2(YY-420,XX-960)+pi)/(2*pi))*3.2,.3))
    def dyn(s,H,C,t):
        u=np.clip(t/11.5,0,1); top=200+150*u; bot=705-205*u**.8
        a=s.i&(((YY>top+np.abs(XX-960)*-.12*u+s.n)&(YY<424))|((YY>bot+np.abs(XX-960)*.42+s.n)&(YY>424))|((np.abs(XX-960+s.n*.5)<5)&(YY>400)&(YY<706)))
        k=a[:,:,None]*.95; C+=(col('#b04a1c')-C)*k; H+=a*(9+2*np.sin((YY-t*60)/6+s.n)); [l.put(H,C,t) for l in s.top]
class B3(S2):
    ca='Удаан хэрэглэсэн хүний нүд\nбүхэлдээ цэнхэр болдог.'; cb='Энэ бол цөлийнхний таних тэмдэг.'; seed=8; sun,amb=NOON; sand='#d8a468'
    def pic(s):
        q=np.linspace(-1,1,60); up=[(960+560*x,430-235*(1-x*x)**.85-20*x) for x in q]; dn=[(960+560*x,430+190*(1-x*x)**.9-20*x) for x in q[::-1]]; e=poly(up+dn); d=np.hypot(XX-960,YY-415); n=noise(24,450,3); th=np.arctan2(YY-415,XX-960)
        dt=cv2.distanceTransform((e>127).astype(np.uint8),cv2.DIST_L2,5); dome=np.sqrt(np.clip(1-(1-np.clip(dt/190,0,1))**2,0,1))*42*(e>127)
        s.ls=[L(dome,e,'#efe4cf',np.abs(XX-960)/560*1.2-.9,.5)]
        for off,w,h in ((30,15,16),(70,8,9)):
            l=Lines(); l.add([(x,y-off) for x,y in up],-.4,1.3,w); s.ls.append(l.layer(h,'#8a5530'))
        l=Lines(); l.add([(x,y+26) for x,y in dn[::-1]],-.2,1.5,10); s.ls.append(l.layer(12,'#8a5530'))
        s.ls+=[L(3*np.sin(th*46+n)*ss(150,140,d),disc(960,415,150)*(e>0),BLUE,.6+d/300,.5),L(None,ss(118,150,d)*ss(154,146,d)*230*(e>0),'#123063',1+0*d,.5),
          L(None,(e*.9)*ss(140,160,d),'#3f7fd0',2.2+(d-150)/420*4.2+n*.12,1.1),L(-22*bl(disc(960,415,62),2)/255,disc(960,415,62),'#0b0f1c',.9+d/200,.4),raise_(disc(915,362,20),7,8,'#fff8e6',1.5+0*d,.4)]
class B4(S2):
    ca='Одод хооронд зөвхөн\nамтлагчийн хүчээр аялдаг.'; cb='Залуурч нар ирээдүйг харж,\nаюулгүй ганц замыг олдог.'; seed=9; sun,amb=NIGHT; sand='#9a96a0'; ink='#0b0a18'
    def pic(s):
        r=np.random.default_rng(17); st=Z8.copy(); 
        for i in range(70): disc(r.uniform(40,1880),r.uniform(40,790),r.uniform(4,11),st)
        s.ls=[raise_(st,9,5,'#f5efdc',XX*0-1+GR*0,.4)]; a=(210,640); b=(1700,170); bad=Lines()
        for i in range(17):
            e=(r.uniform(700,1750),r.uniform(60,790)); m=[(a[0]+(e[0]-a[0])*k+r.normal()*70,a[1]+(e[1]-a[1])*k+r.normal()*60) for k in (.35,.7)]; bad.add(curve([a]+m+[e]),.6+r.random()*1.2,3.2+r.random()*2,5)
        s.ls.append(bad.layer(-12,'#4c4a6e',.9)); g=Lines(); g.add(curve([a,(560,470),(900,560),(1290,300),b],120),6.8,9.8,13); s.ls.append(g.layer(13,GOLDP))
        s.ls+=[raise_(disc(*a,52),34,30,'#d28245',-1+0*XX,.3),raise_(disc(*b,64),38,36,'#5fa7a0',-1+0*XX,.3)]
class B5(S2):
    ca='Нэг тал дээр атга амтлагч.\nНөгөө тал дээр бүхэл бүтэн гүрэн.'; cb='Амтлагчийг эзэмшсэн нь\nэзэнт гүрнийг атгана.'; seed=10; sun,amb=DAY
    def pic(s):
        s.ls=[raise_(poly([(930,790),(948,250),(972,250),(990,790)]),34,12,'#7d4a2a',-1+0*XX,.3),raise_(poly([(800,800),(840,752),(1080,752),(1120,800)]),30,12,'#7d4a2a',-1+0*XX,.3)]
        h,A,ar=palace(960,540,.36); s.p=(h*.8,A,ar)
    def dyn(s,H,C,t):
        th=-.13+.26*ss(4.6,8.2,t)+.012*sin(t*2)*np.exp(-max(0,t-8.2)*.5)*(t>8.2); c,q=cos(-th),sin(-th); 
        m=poly([(960+x*c-y*q,240+x*q+y*c) for x,y in ((-590,-9),(0,-20),(590,-9),(590,9),(0,20),(-590,9))]); stampm(H,C,m,30,10,'#8f5a30')
        for sg in (-1,1):
            x,y=960+sg*580*c,240+sg*580*q; m=Z8.copy(); 
            for dx in (-150,150): poly([(x,y),(x+dx,y+250)],False,5,m)
            stampm(H,C,m,9,3,'#5a3a22'); u=np.linspace(0,pi,30); m=poly([(x+178*cos(a),y+250+54*sin(a)) for a in u]); stampm(H,C,m,28,14,'#8f5a30')
            a,b=int(y+OY)-20,int(y+OY)+256; p=int(x+OX)
            if sg<0:
                X,Y=XX[a:b,p-170:p+170]-x,YY[a:b,p-170:p+170]-(y+250); k=np.clip(1-np.abs(X)/118,0,1); g=(-Y<k*82)&(Y<4)&(k>0); C[a:b,p-170:p+170]+=(col('#b8481a')-C[a:b,p-170:p+170])*g[:,:,None]; H[a:b,p-170:p+170]+=g*(18+6*GR[a:b,p-170:p+170])
            else:
                M=np.float32([[1,0,x-960],[0,1,y+250-540]]); hh,A=[cv2.warpAffine(z,M,(TW,TH))[a:b,p-240:p+240] for z in (s.p[0],s.p[1])]; ar=cv2.warpAffine(s.p[2],M,(TW,TH))[a:b,p-240:p+240]
                H[a:b,p-240:p+240]+=hh; v=C[a:b,p-240:p+240]; v+=(col('#f1d59c')-v)*(A/255.)[:,:,None]; v+=(col('#4a2412')-v)*(ar/255.)[:,:,None]
        m=disc(960,240,30); stampm(H,C,m,40,20,GOLDP)
# ---------------------------------------------------------------- III the empire
def gear(x,y,r,n,a,m):
    p=[]
    for i in range(n):
        for da,rr in ((-.30,r),(-.18,r*1.17),(.18,r*1.17),(.30,r)): b=a+(i+da)*2*pi/n; p.append((x+cos(b)*rr,y+sin(b)*rr))
    poly(p,img=m); disc(x,y,r*.30,m,0)
    for i in range(5): b=a+i*2*pi/5; disc(x+cos(b)*r*.62,y+sin(b)*r*.62,r*.17,m,0)
class C1(S2):
    ca='Энэ ирээдүйд сэтгэдэг машин байхгүй.'; cb='Хүмүүс тэднийг эрт цагт устгаж,\nдахин бүтээхийг хориглосон.'; seed=11; sun,amb=COOL; sand='#c9a071'; wind=500
    def pic(s): s.H2=np.ascontiguousarray((ripples(480,amp=2.0,dune=22)*.8+GH*.9).astype(np.float32)); s.C2=basecol(s.sand,112); s.w=prints(walk([(-40,520),(500,430),(1000,470),(1500,400),(1990,440)],8.4,12.5,50,3),1.,-14,al=140); s.R=np.ascontiguousarray((6.0+(XX+170)/2300*2.6+noise(70,482,4)*.2).astype(np.float32)); keep(s)
    def dyn(s,H,C,t):
        a=.9*(t if t<4 else 4+(1-np.exp(-(t-4)*1.2))/1.2); m=Z8.copy(); gear(620,430,215,20,a*.5,m); gear(1067,345,150,14,-a*.5*20/14+.14,m); gear(1395,500,172,16,a*.5*20/16+.12,m); stampm(H,C,m,40,12,'#5f6468')
        K.wipe(NPX,fp(H),fp(C),fp(s.H2),fp(s.C2),fp(s.R),fp(GR2),f(t),f(.9)); s.w.put(H,C,t)
class C2(S2):
    ca='Тооцооллыг ментат хэмээх\nонцгой сургагдсан хүмүүс хийдэг.'; cb='Энд хүний оюун ухаан\nөөрөө хамгийн нарийн багаж.'; seed=12; sun,amb=COOL; sand='#d6ac74'
    def pic(s):
        r=np.random.default_rng(23); P=[]
        while len(P)<46:
            a,q=r.random()*2*pi,np.sqrt(r.random()); p=(960+cos(a)*q*640,420+sin(a)*q*320)
            if all(np.hypot(p[0]-x,p[1]-y)>84 for x,y in P): P.append(p)
        P=np.array(P); s0=np.argmin(np.hypot(P[:,0]-960,P[:,1]-420)); D=np.hypot(P[:,None,0]-P[None,:,0],P[:,None,1]-P[None,:,1]); T=np.full(len(P),99.); T[s0]=.3; E=[(i,j) for i in range(len(P)) for j in np.argsort(D[i])[1:4]]
        for _ in range(60):
            for i,j in E:
                T[j]=min(T[j],T[i]+D[i,j]/210+.1); T[i]=min(T[i],T[j]+D[i,j]/210+.1)
        l=Lines(); g=Lines(); m=Z8.copy(); mg=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        for i,j in E:
            a,b=(i,j) if T[i]<T[j] else (j,i); l.add([P[a]+(P[b]-P[a])*k for k in np.linspace(0,1,9)],T[a],T[b],5); g.add([P[a]+(P[b]-P[a])*k for k in np.linspace(0,1,9)],T[a]+6.4,T[b]+6.4,5)
        for i,p in enumerate(P): disc(*p,17+7*(i==s0),m); e=np.hypot(XX-p[0],YY-p[1])<32; R[e]=T[i]
        s.ls=[l.layer(-12,'#6b4a34'),raise_(m,20,12,BONE,R,.3),g.layer(9,GOLDP),raise_(m,8,12,GOLDP,R+6.4,.3)]
class C3(S2):
    ca='Засаглал гурван тулгуур дээр тогтоно:\nэзэн хаан, их угсаанууд, тээврийн гильд.'; cb='Нэг нь ганхвал бүгд ганхана.'; seed=13; sun,amb=DAY
    def pic(s):
        s.P=[(960,170),(520,600),(1400,600)]; T_=poly([(960,250),(610,580),(1310,580)]); s.T=T_; s.ls=[]
        for (x,y),nm,(a,b) in zip(s.P,('Эзэн хаан','Их угсаанууд','Гильд'),((1230,170),(235,600),(1610,600))): s.ls.append(label(nm,a,b,58,1.2+.7*(nm!='Эзэн хаан')+.7*(nm=='Гильд')))
    def dyn(s,H,C,t):
        sh=0 if t<6.8 else np.sin((t-6.8)*3.1)*np.exp(-(t-6.8)*.22)*min(1,(t-6.8)); dr=ss(6.8,8.2,t)
        q=[(960+18*sh,250),(610-6*sh,580+44*dr+16*sh),(1310,580-22*dr-14*sh)]; g=ss(0,1.2,t+.6); c=(960,470); m=poly([(c[0]+(x-c[0])*g,c[1]+(y-c[1])*g) for x,y in q]); stampm(H,C,m,34,22,'#e8c78f')
        for i,(x,y) in enumerate(s.P):
            k=ss(.2+i*.5,1.1+i*.5,t); y+= [0,44*dr+16*sh,-22*dr-14*sh][i]; x+=[18*sh,0,0][i]
            if k<=0: continue
            stampm(H,C,disc(x,y,98*k),40*(1-(i==1)*dr*.65),18,[GOLDP,'#1f7f84','#7a4d8c'][i]); 
            if i==0: 
                p=[]; 
                for j in range(5): u=-1+j*.5; p+= [(x+u*60,y-52+12*abs(u)),(x+(u+.25)*60,y+2)] 
                stampm(H,C,poly([(x-48,y+44)]+p[:-1]+[(x+48,y+44)]),16,6,'#fff0c4',flat=0.)
            if i==1: 
                m=Z8.copy(); [poly([(x+dx-19,y+40),(x+dx-19,y-h),(x+dx,y-h-22),(x+dx+19,y-h),(x+dx+19,y+40)],img=m) for dx,h in ((-44,6),(0,28),(44,6))]; stampm(H,C,m,16,6,'#dff0ea',flat=0.)
            if i==2: 
                m=Z8.copy(); cv2.ellipse(m,(int(x+OX),int(y+OY)),(66,22),-24,0,360,255,9,cv2.LINE_AA); disc(x,y,26,m); stampm(H,C,m,16,6,'#f1dcf5',flat=0.)
class C4(S2):
    ca='Дөрөв дэх хүч нуугдмал:\nБене Гессерит эгч нар.'; cb='Тэд олон үеийн турш\nугсаа удмыг нууцаар холбосоор ирсэн.'; seed=14; sun,amb=DUSK; sand='#d2a06a'
    def pic(s):
        r=np.random.default_rng(31); n=16; l=Lines(); xs=np.linspace(170,1750,n); node=Z8.copy(); R=np.full((TH,TW),99,np.float32); y=70; row=0; T0=.2
        cols=list(xs)
        while len(cols)>1:
            nxt=[]; y2=y+150-row*4
            for i in range(0,len(cols),2):
                a,b=cols[i],cols[i+1]; m=(a+b)/2+(r.normal()*14 if len(cols)>2 else 0); nxt.append(m)
                for q in (a,b): l.add(curve([(q,y),(q+(m-q)*.18,y+(y2-y)*.45),(m-(m-q)*.12,y+(y2-y)*.75),(m,y2)],24),T0+row*1.55,T0+row*1.55+1.5,9)
            for q in cols: disc(q,y,15,node); e=np.hypot(XX-q,YY-y)<30; R[e]=T0+row*1.55-.1
            cols=nxt; y=y2; row+=1
        s.ls=[l.layer(-14,'#5b2d4d'),raise_(node,18,11,BONE,R,.3),raise_(disc(cols[0],y+20,60),40,26,GOLDP,rad(cols[0],y+20,T0+row*1.55,120),.5)]
        d=np.hypot((XX-cols[0]),(YY-y-20)); s.ls.append(L(5*np.sin(d/8)*ss(170,150,d)*ss(68,80,d),None,INK,7+d/100,.5))
# ---------------------------------------------------------------- IV two houses
D1=reuse(Houses,'Атрейдес ба Харконнен бол\nолон үеийн дайсан.','Нэг нь далайн, нөгөө нь\nүйлдвэрийн гаригаас гаралтай.',.6)
class D2(S2):
    ca='Эзэн хаан Арракисыг\nХарконненоос Атрейдест шилжүүлэв.'; cb='Бэлэг мэт санагдсан ч\nүнэндээ урхи байлаа.'; seed=16; sun,amb=DAY
    def pic(s):
        low=ss(800,775,YY+noise(60,490,2)*8); n=noise(90,491,3)*16; ph=(YY+30*np.sin(XX/92)+12*np.sin(XX/41))/58; wv=(ph-np.floor(ph))**2
        A=ss(520,490,XX+n)*low; B=ss(1400,1430,XX+n)*low; g=np.maximum(np.abs(np.modf((XX+YY*.6)/104)[0]-.5),np.abs(np.modf((YY-XX*.6+4000)/80)[0]-.5)); bk=ss(.49,.44,g)
        s.ls=[L(A*(6+16*wv),A*255,TEAL,-1+0*XX,.3),L(None,A*ss(.7,.95,wv)*255,'#e9efe0',-1+0*XX,.3),L(B*(8+16*bk),B*255,BLACK,-1+0*XX,.3)]
        s.pl=planet(960,420,126,21,5,46); s.pa=np.clip(disc(960,420,126)*(.5+.38*s.pl[2])*np.clip(s.pl[3]*4,0,1),0,255).astype(np.uint8)
    def dyn(s,H,C,t):
        x=1310-560*ss(1.2,4.6,t); M=np.float32([[1,0,x-960],[0,1,0]]); a,b=int(OY+420-190),int(OY+420+190); p,q=int(x+OX-190),int(x+OX+190)
        H[a:b,p:q]+=cv2.warpAffine(s.pl[0],M,(TW,TH))[a:b,p:q]; k=(cv2.warpAffine(s.pa,M,(TW,TH))[a:b,p:q]/255.)[:,:,None]; C[a:b,p:q]+=(col('#c5672a')-C[a:b,p:q])*k
        u=ss(6.5,8.4,t)
        if u>0:
            m=Z8.copy(); ro=330-20*u; ri=290-135*u
            for i in range(14):
                th=i/14*2*pi+.2; w=.17; pts=[(x+cos(th+e)*r_*1.0,420+sin(th+e)*r_) for e,r_ in ((-w,ro),(0,ri),(w,ro))]; poly(pts,img=m)
            cv2.circle(m,(int(x+OX),int(420+OY)),int(ro),255,22,cv2.LINE_AA); m[YY>805]=0; stampm(H,C,m,34*u,9,'#2a2430',al=min(1,u*2))
class D3(S2):
    ca='Гол баатар Пол бол\nгүн Летогийн арван таван настай хүү.'; cb='Ээж нь Бене Гессеритэд сургагдсан,\nнууц мэдлэгтэй эмэгтэй.'; seed=17; sun,amb=COOL; sand='#d9bd8f'
    def pic(s):
        s.edge=(330+34*np.sin(XX/210)+noise(120,495,3)*14).astype(np.float32); a=walk([(-60,620),(420,560),(900,600),(1400,540),(1990,590)],-.5,9.5,44,4,.12); b=walk([(-60,700),(420,650),(900,690),(1400,630),(1990,680)],-.7,9.3,56,5,.12)
        s.ls=[prints(a,.86,-13,al=130),prints(b,1.12,-15,al=130)]; s.nn=noise(60,496,3)
    def dyn(s,H,C,t):
        e=s.edge+20*sin(t*.9)+10*np.sin(XX/160+t*.6); w=ss(6,-10,YY-e); d=np.clip(YY-e+230,0,400); waterify(H,C,w,d,t,1.,(),960,-300,(150,0))
        for k in range(4):
            y=e-14-k*62-((t*.35+k*.37)%1)*26; fo=np.exp(-((YY-y+s.nn*7)/(7-k))**2)*(1-k*.2); C+=(col('#f4fbf2')-C)*(fo*.85)[:,:,None]; H+=fo*7
class D4(S2):
    ca='Гүн Лето хүмүүсийг амтлагчаас\nилүүд үздэг удирдагч байв.'; cb='Иймээс олон хүн түүнийг\nчин сэтгэлээсээ дагасан.'; seed=18; sun,amb=MORN
    def pic(s):
        h,A,ar=palace(960,640,.86); s.p=[L(h,A*.72,TEAL,-.6+(640-YY)/600*3,.9),L(None,ar,'#0f2f36',-.3+(640-YY)/600*3,.9)]; r=np.random.default_rng(6); st=[]
        for i in range(13):
            x=-60+i*170+r.normal()*30
            if 760<x<1160: continue
            st+=walk([(x,1000),(x+(960-x)*.35,800),(960+(x-960)*.12,690)],4.6+r.random(),9.6+r.random(),40,i)
        s.ls=s.p+[prints([p for p in st if p[1]<835],.72,-11,al=140)]
# ---------------------------------------------------------------- V betrayal
E1=reuse(Fall,'Гэвч дотны хүн нь урваж,\nхаалгыг дайсанд нээж өгөв.','Атрейдесийн өргөө\nнэг шөнийн дотор нурав.',.62)
E2=reuse(Desert,'Лето амиа алдаж, Пол ээжтэйгээ\nцөл рүү зугтав.','Дайснууд нь тэднийг\nүхсэн гэж бодсон.',.5,ink_='#0b0a18')
class E3(S2):
    ca='Цөлд алхаа бүр чухал:\nжигд хэмнэл элсний аваргыг дуудна.'; cb='Тиймээс тэд салхи шиг\nхэмнэлгүй алхаж сурсан.'; seed=21; sun,amb=NIGHT; sand='#a3a0a4'; ink='#0b0a18'; k=.42
    def pic(s):
        s.st=[(330+i*92,250,0,.6+i*.75,1 if i%2 else -1) for i in range(8)]; s.ls=[prints(s.st,1.15,-15,'#26253f',al=150,soft=.15)]
        r=np.random.default_rng(9); x=150; b=[]; t=6.6; 
        while x<1800: b.append((x,620+r.normal()*34+30*sin(x/260),r.normal()*.35,t,1 if len(b)%2 else -1)); g=r.choice([34,48,96,130,64]); x+=g; t+=g/420
        s.ls.append(prints(b,1.05,-14,'#26253f',al=150)); s.fade=ss(420,360,YY)
    def dyn(s,H,C,t):
        def fn(x,y):
            o=0*x
            for X,Y,_,t0,_ in s.st:
                u=t-t0
                if 0<u<3.2: d=np.hypot(x-X,y-Y); v=d-u*170; o=o+np.sin(v/9)*np.exp(-(v/30)**2)*6*np.exp(-u*1.0)
            hx=2150-ss(1.5,6.5,t)*1050; hd=np.hypot((x-hx)/1.7,y-250); o=o+58*np.exp(-(hd/80)**2)*ss(1.5,3,t)*(1-ss(7,9,t)) ; return o*ss(530,440,y)
        H+=qfield(fn)
# ---------------------------------------------------------------- VI fremen
F1=reuse(Fremen,'Цөлд фримен хэмээх\nэрх чөлөөт ард түмэн амьдардаг.','Гаднынхан тэднийг хэдэн зуугаар нь биш,\nхэдэн саяар нь тоолох ёстойг мэдсэнгүй.',.6)
class F2(S2):
    ca='Тэд хадан дотор нуугдсан\nсууринд амьдардаг.'; cb='Гүнд нь үеийн үед хуримтлуулсан\nасар их ус хадгалагдана.'; seed=23; sun,amb=DUSK; sand='#cf9558'
    def pic(s):
        n=noise(170,500,4); top=180+n*46+((XX-960)/760)**4*420; m=(ss(-6,6,YY-top)*ss(806,798,YY+n*6)*255).astype(np.uint8); m=cv2.GaussianBlur(m,(0,0),2); fac=np.abs(noise(110,501,3)); s.ls=[L(bevel(m,54,40)+m/255.*fac*16,m,'#7a4c30',-1+0*XX,.3)]
        r=np.random.default_rng(12); ar=Z8.copy(); lit=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        for j,(y,k) in enumerate(((330,7),(430,10),(530,11))):
            for i in range(k):
                x=960+(i-(k-1)/2)*112+r.normal()*13; w=r.uniform(20,30); hh=r.uniform(38,54); p=[(x-w,y+hh*.6),(x-w,y-hh*.2)]+[(x-w*cos(a),y-hh*.2-w*sin(a)*1.25) for a in np.linspace(0,pi,9)]+[(x+w,y+hh*.6)]; poly(p,img=ar)
                if r.random()<.72: poly(p,img=lit); e=(np.abs(XX-x)<w+8)&(np.abs(YY-y)<90); R[e]=.8+r.random()*4
        s.ls+=[L(-24*bl(ar,1.5)/255,ar,'#1d1012',-1+0*XX,.3),L(None,lit*.95,'#ffb94a',R,.5),L(None,bl(lit,16)*.5,'#e88a35',R*0+2.5+GR*0,2.5)]
        w=poly([(470,655),(1450,655),(1390,770),(530,770)]); w=((bl(w,26)>120)*255).astype(np.uint8); s.w=(bl(w,2)/255).astype(np.float32); s.ls.append(L(-20*bl(w,3)/255,w,'#20140f',5.6+np.abs(XX-960)/600,.6)); s.d=np.hypot((XX-960)/3,YY-712)
    def dyn(s,H,C,t):
        a=ss(6.6,8.6,t)
        if a>0: waterify(H,C,s.w*ss(520*a,520*a-60,np.abs(XX-960)),s.d,t,a,(8.6,10.2),960,712,(150,10))
class F3(S2):
    ca='Тэдний агуу мөрөөдөл бол\nцөлийг ногоон болгох.'; cb='Үр дүнг нь зөвхөн ач гуч нь\nүзнэ гэдгийг тэд мэднэ.'; seed=24; sun,amb=MORN
    def pic(s):
        r=np.random.default_rng(14); m=Z8.copy(); m2=Z8.copy(); R=np.full((TH,TW),99,np.float32); P=[]
        for _ in range(4000):
            p=(r.uniform(20,1900),r.uniform(50,775))
            if all((p[0]-x)**2+(p[1]-y)**2>62**2 for x,y in P): P.append(p)
        for x,y in P:
            d=np.hypot((x-960)/1.5,y-420); t0=.7+d/640*9.2; sz=r.uniform(17,29); k=r.integers(6,10); a0=r.random()*6
            for i in range(k):
                a=a0+i/k*2*pi; q=[(x+cos(a+e)*sz*v,y+sin(a+e)*sz*v) for e,v in ((0,.1),(.30,.6),(0,1.25),(-.30,.6))]; poly(q,img=m if i%2 else m2)
            Y,X=int(y+OY),int(x+OX); np.minimum(R[Y-31:Y+31,X-31:X+31],t0,out=R[Y-31:Y+31,X-31:X+31])
        d=np.hypot((XX-960)/1.5,YY-420)+noise(80,510,3)*24; s.ls=[L(None,ss(830,790,YY)*165,'#8b7a3c',1.4+d/640*9.4,1.2),raise_(m,15,5,'#2f7d57',R,.6),raise_(m2,19,5,'#58a050',R+.15,.6)]
class F4(S2):
    ca='Нас барагсдад нулимс унагах нь\nтэдний хувьд хамгийн үнэтэй бэлэг.'; cb='Ус бол энд хүндлэл,\nгэрээ, амь нас юм.'; seed=25; sun,amb=NIGHT; sand='#8f94a8'; ink='#0b0a18'
    def pic(s): s.d=np.hypot(XX-960,(YY-430)*1.35); s.n=noise(120,515,2)*8
    def dyn(s,H,C,t):
        def fn(x,y):
            o=0*x
            for t0 in (3.0,5.4,7.8,10.2):
                u=t-t0
                if u>0: d=np.hypot(x-960,(y-430)*1.35); v=d-u*150; o=o+np.cos(v/15)*np.exp(-(v/75)**2)*17*np.exp(-u*.30)
            return o*ss(850,790,y)
        H+=qfield(fn); r=60+165*(1-np.exp(-max(0,t-3)*.28)) if t>3 else 0
        if r: waterify(H,C,ss(r+5,r-7,s.d+s.n),s.d,t,1.,(3,5.4,7.8,10.2),960,430,(r,0))
        for t0 in (3.0,5.4,7.8,10.2):
            u=(t-(t0-1.5))/1.5
            if 0<u<1:
                y=60+370*u*u; z=1+.5*(1-u); a=np.linspace(0,2*pi,40); stampm(H,C,poly([(960+26*z*sin(b)*sin(b/2)**1.5*1.3,y-40*z*cos(b)) for b in a]),36,16,'#2fb4bd')
class F5(S2):
    ca='Пол тэдний дунд шинэ нэр,\nшинэ гэр, шинэ хайр олов.'; cb='Гэвч тэд түүнд аврагчаа ч\nбас олж харж эхэлсэн.'; seed=26; sun,amb=DAWN
    def pic(s):
        a=walk([(-70,160),(350,230),(720,400),(1050,420),(1420,400),(1990,430)],-.4,8.5,46,6); b=walk([(-70,720),(350,640),(720,480),(1050,476),(1420,456),(1990,486)],-.4,8.5,44,7); st=[]; r=np.random.default_rng(41)
        for i in range(12):
            y=80+i*60; y=y if abs(y-440)>90 else y+(170 if i%2 else -170)
            st+=walk([(-70,y),(600,y+(440-y)*.12),(1250,y+(440-y)*.45),(1990,y+(440-y)*.62)],6.2+r.random()*.8,11.6,46,50+i)
        s.ls=[prints(a,1.05,-14,al=140),prints(b,.9,-13,al=140),prints([p for p in st if p[1]<800],.72,-10,al=110)]
# ---------------------------------------------------------------- VII the worm
def wpath(s,c):
    c=np.array(c,float); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=np.arange(0,s_[-1],7); c=np.stack([np.interp(q,s_,c[:,0]),np.interp(q,s_,c[:,1])],1); s.total=s_[-1]
    P=np.ascontiguousarray(c.astype(np.float32)); Q=np.ascontiguousarray(q.astype(np.float32)); s.S=np.zeros((TH,TW),np.float32); s.D=np.zeros((TH,TW),np.float32); K.nearest(TW,TH,OX,OY,len(c),fp(P),fp(Q),fp(s.S),fp(s.D))
def wdraw(s,H,C,head,ln,w,amp,c='#9c6a46',wake=1.): K.worm(NPX,fp(H),fp(C),fp(s.S),fp(s.D),fp(GR2),f(head),f(ln),f(w),f(amp),fp(col(c)),f(wake))
class G1(S2):
    ca='Элсний доор аварга хорхойнууд ноёрхдог.'; cb='Хамгийн том нь хэдэн зуун метр урт.'; seed=27; sun,amb=DAY; k=.40; rp=dict(ang=.3,amp=2.4)
    def pic(s): wpath(s,curve([(-900,240),(-300,220),(250,330),(800,560),(1300,520),(1700,270),(2300,200),(2900,260)],300)); st=walk([(1080,150),(1200,215),(1290,270)],-1,0,44,3); s.ls=[prints(st,.62,-9,al=130)]
    def dyn(s,H,C,t): wdraw(s,H,C,520+t*215,1700,124,92)
class G2(S2):
    ca='Амтлагч бол тэдний\nамьдралын мөчлөгийн нэг хэсэг.'; cb='Хорхой уствал\nамтлагч ч үүрд алга болно.'; seed=28; sun,amb=MORN
    def pic(s):
        s.P=[(960,190),(1370,580),(550,580)]; l=Lines(); V=8.6+noise(60,520,2)*.2
        for i in range(3):
            a0=-pi/2+i*2*pi/3; q=np.linspace(a0+.42,a0+2*pi/3-.42,40); c=np.stack([960+440*cos(q),440+260*sin(q)],1); l.add(c,1.2+i*1.1,2.2+i*1.1,12); e=c[-1]; u=c[-1]-c[-5]; u/=np.hypot(*u); n=np.array([-u[1],u[0]]); l.add([e-u*34+n*24,e+u*6,e-u*34-n*24],2.2+i*1.1,2.4+i*1.1,12)
        x,y=s.P[0]; r=np.random.default_rng(3); g=Z8.copy(); 
        for i in range(34): a,q=r.random()*6.3,np.sqrt(r.random())*100; cv2.ellipse(g,(int(x+OX+cos(a)*q*1.3),int(y+OY+sin(a)*q)),(13,8),r.random()*180,0,360,255,-1,cv2.LINE_AA)
        s.ls=[raise_(g,13,7,'#a77a58',rad(x,y,.2,240),.4,9.6+0*XX,.9)]; x,y=s.P[1]; th=np.linspace(.3,6.0,70); w=poly(np.stack([x+92*cos(th)*(1-.05*th),y+76*sin(th)*(1-.05*th)],1),False,52); ph=np.arctan2(YY-y,XX-x); s.ls.append(L(bevel(w,44,25)*(1-.3*(np.sin(ph*26)>.62)),w,'#9c6a46',1.3+(ph+pi)/6.28,.4,6.9+(ph+pi)/6.28*1.2,.6))
        x,y=s.P[2]; s.ls+=[heap(x,y,128,58,RUST,2.6,V=9.0+(XX-x+128)/256*1.6+noise(40,521,2)*.1),l.layer(-15,'#6b4a34',V=V)]
class G3(S2):
    ca='Гэвч ус энэ аваргыг хөнөөдөг.'; cb='Ногоон Арракис гэдэг нь\nамтлагчгүй Арракис гэсэн үг.'; seed=29; sun,amb=DAY
    def pic(s):
        n=noise(110,530,4); s.n=n; low=ss(815,785,YY+n*8); s.low=low; A=ss(-.35,.25,np.sin(XX/70+n*2.4)+n*.6)*low; s.ls=[L(A*8,A*235,RUST,-1+0*XX,.3)]
        r=np.random.default_rng(5); m=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        for i in range(230):
            x,y=r.uniform(-20,1250),r.uniform(60,770); sz=r.uniform(13,24); a0=r.random()*6
            for k in range(7): a=a0+k/7*2*pi; poly([(x+cos(a+e)*sz*v,y+sin(a+e)*sz*v) for e,v in ((0,.1),(.3,.6),(0,1.2),(-.3,.6))],img=m)
            Y,X=int(y+OY),int(x+OX); R[Y-28:Y+28,X-28:X+28]=np.minimum(R[Y-28:Y+28,X-28:X+28],4.2+x/1250*5.4+r.random()*.6)
        s.g=[raise_(m,15,5,'#4f9a52',R,.6)]; wpath(s,curve([(500,430),(900,470),(1300,400),(1750,440),(2300,420),(3400,420)],200))
    def dyn(s,H,C,t):
        wdraw(s,H,C,760+1900*(ss(2,11,t)),900,74,56,wake=.7); front=-260+t*128; e=XX+s.n*60-front; w=ss(20,-10,e)*ss(-330,-250,e)*s.low; g=ss(-250,-330,e)*s.low; C+=(col('#77803f')-C)*(g*.8)[:,:,None]; waterify(H,C,w,np.abs(e+140),t,1.,(),front-600,430,(150,0))
        for l in s.g: l.put(H,C,t-1.0)
G4=reuse(Worm,'Фрименүүд аваргыг унаж,\nцөлийг хөндлөн гулд туулдаг.','Пол ч энэ сорилтыг давж,\nтэдний нэг болов.',.5)
# ---------------------------------------------------------------- VIII the future
def tree(seed,x,y,a,depth,t0,dt,l0=190,spread=.46):
    r=np.random.default_rng(seed); seg=[]; tips=[]
    def go(x,y,a,g,t,path):
        l=l0*(.80**g)*r.uniform(.85,1.15); x2,y2=x+cos(a)*l*1.55,y+sin(a)*l*.74; mx,my=(x+x2)/2+r.normal()*8,(y+y2)/2+r.normal()*8; seg.append((curve([(x,y),(mx,my),(x2,y2)],10),t,t+dt,g))
        if g<depth:
            for sg in (-1,1): go(x2,y2,np.clip(a+sg*spread*r.uniform(.6,1.2),-3.05,-.09),g+1,t+dt*.92,None)
        else: tips.append((x2,y2,t+dt))
    go(x,y,a,0,t0,None); return seg,tips
class H1(S2):
    ca='Амтлагч Полын далд авьяасыг сэрээв.'; cb='Тэр олон боломжит ирээдүйг\nнэгэн зэрэг харах болсон.'; seed=31; sun,amb=NIGHT; sand='#9a9cb4'; ink='#0b0a18'
    def pic(s):
        l=Lines(); g=Lines()
        for sd,a in ((61,-pi/2),(62,-2.3),(63,-.84),(64,-2.88),(65,-.26)):
            seg,tips=tree(sd,960,760,a,5,1.0,1.35)
            for c,t0,t1,k in seg: l.add(c,t0,t1,max(3,13-2*k)); g.add(c,t0+5.4,t1+5.4,max(2,7-k))
        m=Z8.copy(); s.ls=[l.layer(-15,'#e8ecff',.95),raise_(disc(960,760,34),30,20,GOLDP,-1+0*XX,.3)]
class H2(S2):
    ca='Олон замын үзүүрт ижил зүйл харагдана:\nтүүний нэрээр дэгдэх дайн.'; cb='Пол үүнээс зайлсхийх\nгарцыг хайсаар л байв.'; seed=31; sun,amb=DUSK; sand='#c79568'
    def pic(s):
        l=Lines(); d=Z8.copy(); R=np.full((TH,TW),99,np.float32); r=np.random.default_rng(3)
        for sd,a in ((61,-pi/2),(62,-2.3),(63,-.84),(64,-2.88),(65,-.26)):
            seg,tips=tree(sd,960,760,a,5,-9,1.35)
            for c,t0,t1,k in seg: l.add(c,t0,t1,max(3,13-2*k))
            for x,y,_ in tips:
                q=r.uniform(20,42); disc(x,y,q,d); e=np.hypot(XX-x,YY-y)<q+24; R[e]=np.minimum(R[e],.8+r.random()*3.4)
        n=noise(26,540,3); dd=np.clip(bl(d,5)/255*1.5-.2+n*.12,0,1)*(YY<815); s.ls=[l.layer(-15,'#5b3524',.95),L(dd*9,dd*255,'#5a1f12',R,1.),raise_(disc(960,760,34),30,20,GOLDP,-1+0*XX,.3)]
        g=Lines(); g.add(curve([(960,760),(1010,640),(930,560),(1040,470),(960,380),(1090,300),(1050,235)],140),6.8,11.2,9); s.ls.append(g.layer(11,'#ffe2a0'))
H3=reuse(Throne,'Фрименүүдтэй хамт\nтэр Арракисыг эргүүлэн авав.','Амтлагчийг устгана гэж сүрдүүлж,\nхаан ширээнд залрав.',.6)
H4=reuse(Cost,'Пол ялсан.\nГэвч дайныг зогсоож чадсангүй.','Номын төгсгөл бол\nялалт бас анхааруулга.',.58)
# ---------------------------------------------------------------- IX what it is about
class J1(S2):
    ca='Херберт баатрыг сохроор дагахаас\nсэрэмжлүүлж бичсэн.'; cb='Удирдагч хэдий чинээ том байна,\nалдаа нь төдий чинээ том сүүдэртэй.'; seed=33; sun,amb=DAWN; m=.10; rp=dict(ang=1.4,amp=1.1,dune=4)
    def pic(s):
        x,y=430,430; m=disc(x,y,62); s.ls=[raise_(disc(x,y,112),16,14,'#c08a54',-1+0*XX,.3),raise_(m,150,16,GOLDP,-1+0*XX,.3)]; r=np.random.default_rng(4); c=Z8.copy(); P=[]
        for _ in range(2500):
            p=(r.uniform(690,1850),r.uniform(130,760))
            if all((p[0]-a)**2+(p[1]-b)**2>54**2 for a,b in P): P.append(p); disc(*p,r.uniform(11,16),c)
        s.ls.append(raise_(c,13,9,'#f0dcb0',.2+(XX-690)/1200*2.4,.4))
    def kat(s,t): return .95*(1-ss(4.2,9.6,t))+.105
    def sunat(s,t): u=ss(4.2,9.6,t); return (2.0+.2*u,1.55-.35*u,1.05-.42*u)
class J2(S2):
    ca='Байгаль энд чимэглэл биш,\nхүн бүрийн хувь заяаг шийддэг хүч.'; cb='Нэг чулууг хөдөлгөхөд\nбүх хээ өөрчлөгдөнө.'; seed=34; sun,amb=MORN; rp=dict(amp=.3,dune=8)
    def pic(s):
        r=np.random.default_rng(6); s.sh=[[(cos(a)*q*r.uniform(.86,1.1),sin(a)*q*.86*r.uniform(.86,1.1)) for a in np.linspace(0,2*pi,12)[:-1]] for q in (92,64,74,46)]; s.nz=noise(300,550,2)[::4,::4]*8
    def dyn(s,H,C,t):
        u=ss(6.6,10.2,t); P=[(480,300),(1420+0*u,250),(1130-330*u,560-60*u),(1640,640)]
        def fn(x,y):
            ds=[np.hypot(x-a,(y-b)*1.1)-q for (a,b),q in zip(P,(92,64,74,46))]; k=.018; d=-np.log(sum(np.exp(-np.clip(e,-50,2000)*k) for e in ds)+1e-9)/k; g=np.sin((d+s.nz)/9.5); return g*5.2*ss(0,16,d)*ss(850,800,y)*ss(-.8,1.4,t-d/420+.6)
        H+=qfield(fn)
        for (a,b),p in zip(P,s.sh): stampm(H,C,poly([(a+x,b+y) for x,y in p]),58,34,'#6d5a50')
class J3(S2):
    ca='Амтлагч олон уншигчид\nгазрын тосыг санагдуулдаг.'; cb='Ганц баялагт тулгуурласан ертөнц\nхэзээ ч бат зогсохгүй.'; seed=35; sun,amb=DAY
    def dyn(s,H,C,t):
        lean=ss(6.4,11.5,t)*.085+.006*sin(t*5)*ss(6.4,8,t); px,py=960,770; R_=lambda x,y:(px+(x-px)*cos(lean)-(y-py)*sin(lean),py+(x-px)*sin(lean)+(y-py)*cos(lean))
        B=[(960,700,58,140,'#b8481a'),(960,585,190,84,'#e4c08a'),(960,492,300,84,'#d3a76c'),(960,399,420,84,'#e4c08a'),(960,306,540,84,'#d3a76c'),(960,213,660,84,'#e4c08a')]
        for i,(x,y,w,h,c) in enumerate(B):
            g=ss(-.4+i*.55,.4+i*.55,t)
            if g<=0: continue
            n=max(1,w//110) if i else 1
            for j in range(n):
                x0=x-w+j*2*w/n+3; x1=x-w+(j+1)*2*w/n-3; dy=-(1-g)*120; stampm(H,C,poly([R_(x0,y-h/2+dy),R_(x1,y-h/2+dy),R_(x1,y+h/2+dy),R_(x0,y+h/2+dy)]),34 if i else 40,8,c,al=g)
        u=ss(6.6,9.5,t)
        if u>0:
            for q in ([(935,632),(952,668),(938,700),(966,742),(950,768)],[(985,634),(972,672),(990,712)]):
                n=max(2,int(len(q)*u+.99)); m=poly([R_(*p) for p in q[:n]],False,6); g=bl(m[700:930,900:1300],1.2)/255; H[700:930,900:1300]-=26*g; C[700:930,900:1300]*=(1-g*.85)[:,:,None]
class J4(S2):
    ca='Итгэл хүмүүсийг нэгтгэдэг.\nМөн жолооддог.'; cb='Бене Гессерит аврагчийн домгийг\nолон зуун жилийн өмнө тарьсан байв.'; seed=36; sun,amb=MORN
    def pic(s):
        r=np.random.default_rng(8); pit=Z8.copy(); sd=Z8.copy(); R=np.full((TH,TW),99,np.float32); l=Lines()
        for j in range(5):
            for i in range(13):
                x,y=150+i*135+(j%2)*60+r.normal()*7,330+j*105+r.normal()*7
                if y>775: continue
                disc(x,y,25,pit); disc(x,y,12,sd); e=np.hypot(XX-x,YY-y)<44; R[e]=.2+(i*.16+j*.3); q=np.array([960-x,150-y]); c=curve([(x,y),(x+q[0]*.12+r.normal()*16,y+q[1]*.45),(x+q[0]*.65,y+q[1]*.78),(960+(x-960)*.07,175)],50); l.add(c,6.4+r.random()*1.2,10.4+r.random()*.8,5)
        s.ls=[L(-17*bl(pit,3)/255+6*np.clip(bl(pit,9)/255*1.6-pit/255.,0,1),pit*.5,'#7a4a28',R,.4),raise_(sd,14,8,'#f3e2b8',R+.3,.3),l.layer(10,'#5c8f45',soft=.35)]
        d=np.hypot(XX-960,YY-140); s.ls+=[raise_(disc(960,140,72),46,30,GOLDP,9.6+d/120,.6),L(5*np.sin(d/8)*ss(180,160,d)*ss(80,92,d),None,INK,10+d/160,.5)]
class J5(S2):
    ca='Хүчирхэг гүрнүүд Арракист\nзөвхөн баялгийг харсан.'; cb='Элсэн доор нуугдсан ард түмнийг\nтэд анзаараагүй.'; seed=37; sun,amb=DAY; wind=520; sand='#b45a26'
    def pic(s):
        n=noise(60,560,3); C2=basecol('#dfae6c',561); s.H0=np.ascontiguousarray(s.H0+(5*np.sin((XX*.5+YY)/21+n*2)*s.calm).astype(np.float32)); lo=ss(812,790,YY+n*9)[:,:,None]; s.C0=np.ascontiguousarray((s.C0*lo+C2*(1-lo)).astype(np.float32)); r=np.random.default_rng(77); st=[]
        for i in range(40):
            y=r.uniform(40,800); x=r.uniform(-200,1500); a=r.uniform(-.6,.6); st+=walk([(x,y),(x+330*cos(a),y+330*sin(a)),(x+700*cos(a+.2),y+700*sin(a+.2))],-9,-8,46,i)
        st=[(x,y,a,t,z) for x,y,a,t,z in st if y<800]; p=prints(st,.85,-13,al=170); H2=(ripples(562)*.8+GH*.9).astype(np.float32); C2=C2.copy(); p.put(H2,C2,5.); s.H2,s.C2=np.ascontiguousarray(H2),np.ascontiguousarray(C2); s.R=np.ascontiguousarray((5.7+(XX+170+YY*.3)/2300*3.6+noise(80,563,4)*.22*1).astype(np.float32)); keep(s)
    def dyn(s,H,C,t): K.wipe(NPX,fp(H),fp(C),fp(s.H2),fp(s.C2),fp(s.R),fp(GR2),f(t),f(1.))
# ---------------------------------------------------------------- X the book
class K1(S2):
    ca='Санаа нь 1957 онд Орегон мужийн\nэлсэн манханаас төрсөн.'; cb='Тэнд өвс тарьж,\nэлсний нүүлтийг зогсоож байжээ.'; seed=38; sun,amb=COOL; sand='#dcc196'
    def pic(s):
        s.n=noise(130,570,3); s.low=ss(850,800,YY); r=np.random.default_rng(15); m=Z8.copy(); m2=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        for j in range(4):
            for i in range(9):
                x,y=1010+j*92+(i%2)*40+r.normal()*8,90+i*80+r.normal()*8
                for k in range(11): a=-pi/2+(k-5)*.27+r.normal()*.06; ln=r.uniform(38,62); q=[(x+(k-5)*2-3,y+16),(x+cos(a)*ln*.6-3,y+sin(a)*ln*.55),(x+cos(a)*ln,y+sin(a)*ln*.8),(x+cos(a)*ln*.6+3,y+sin(a)*ln*.55+2),(x+(k-5)*2+3,y+16)]; poly(q,img=m if k%2 else m2)
                Y,X=int(y+OY),int(x+OX); a,b=max(0,Y-60),Y+24; R[a:b,X-60:X+60]=np.minimum(R[a:b,X-60:X+60],6.4+j*.45+i*.13)
        m[YY>800]=0; m2[YY>800]=0; s.g=[raise_(m2,12,4,'#4e7d3c',R,.5),raise_(m,17,4,'#8aa854',R+.1,.5)]; h=(np.where(XX<0,0,0)).astype(np.float32); s.dn=None
    def dyn(s,H,C,t):
        x0=640+260*(1-np.exp(-max(0,min(t,7.6))*.22))
        def fn(x,y):
            n=s.n[::4,::4]*46; o=0
            for k,(off,a) in enumerate(((0,84),(-250,60))): q=x-(x0+off+n+50*np.sin(y/150+k)); o=np.maximum(o,a*np.where(q<0,np.exp(-(q/150)**2),np.exp(-(q/34)**2)))
            return o*ss(850,790,y)
        H+=qfield(fn); e=250+s.n*22+16*np.sin(YY/90+t*.7)+14*sin(t*.8); w=ss(8,-8,XX-e)*s.low; waterify(H,C,w,np.clip(XX-e+230,0,400),t,1.,(),-300,430,(150,0))
        for k in range(3): x=e-16-k*66-((t*.3+k*.4)%1)*26; fo=np.exp(-((XX-x)/7)**2)*(1-k*.25)*s.low; C+=(col('#f4fbf2')-C)*(fo*.85)[:,:,None]; H+=fo*6
        for l in s.g: l.put(H,C,t)
def book(x,y,w,h,m,sp): poly([(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)],img=m); poly([(x-w,y-h),(x-w+w*.28,y-h),(x-w+w*.28,y+h),(x-w,y+h)],img=sp)
class K2(S2):
    ca='Хорь орчим хэвлэлийн газар\nгар бичмэлээс нь татгалзсан.'; cb='1965 онд нэг нь зоригложээ.\nТүүнээс хойш ном хэвлэгдсээр байна.'; seed=39; sun,amb=NOON
    def pic(s):
        m=Z8.copy(); sp=Z8.copy(); R=np.full((TH,TW),99,np.float32); g=Z8.copy(); gs=Z8.copy(); x_=Lines(); 
        for i in range(21):
            x,y=300+(i%7)*220,175+(i//7)*250; one=i==10; book(x,y,72,100,g if one else m,gs if one else sp); e=(np.abs(XX-x)<100)&(np.abs(YY-y)<120); R[e]=-.6+i*.13
            if not one:
                k=1.8+(i%10)*.36+(i//10)*.2; x_.add([(x-34,y-44),(x+42,y+44)],k,k+.2,11); x_.add([(x+42,y-44),(x-34,y+44)],k+.2,k+.4,11)
        s.ls=[raise_(m,28,9,'#b98a5a',R,.3),L(-7*bl(sp,1)/255,sp*.7,'#7d5230',R,.3),raise_(g,28,9,'#b98a5a',R,.3),L(-7*bl(gs,1)/255,gs*.7,'#7d5230',R,.3),x_.layer(-16,'#5a2416')]
        x,y=960,425; big=Z8.copy(); bs=Z8.copy(); book(x,y,112,152,big,bs); s.ls+=[raise_(big,54,10,GOLDP,rad(x,y,6.5,240),.4),L(-8*bl(bs,1)/255,bs*.7,'#a8641c',rad(x,y,6.6,240),.4)]; s.ls.append(label('Дюн',x+28,y-46,66,7.6))
class K3(S2):
    ca='Дюн Хюго шагнал болон\nанхны Небула шагналыг хүртсэн.'; cb='Херберт дараа нь\nтаван үргэлжлэл бичжээ.'; seed=40; sun,amb=DAWN
    def pic(s):
        cs=[GOLDP,'#1f7f84','#a8431c','#7a4d8c','#2f7d57','#2a5fb4']; s.ls=[]
        for i in range(6):
            x=335+i*250; m=Z8.copy(); sp=Z8.copy(); book(x,560,88,170,m,sp); t0=-.6 if i==0 else 6.4+i*.5; R=t0+(730-YY)/340*.6
            s.ls+=[raise_(m,40,10,cs[i],R,.3),L(-8*bl(sp,1)/255,sp*.55,'#2a1a14',R,.3),label(str(i+1) if i else 'Дюн',x+22,520,96 if i else 54,t0+.7,'#fff1d0',9)]
        for x,t0 in ((760,1.3),(1160,2.4)):
            p=[(x+cos(-pi/2+k*pi/5)*(105 if k%2==0 else 46),205+sin(-pi/2+k*pi/5)*(105 if k%2==0 else 46)) for k in range(10)]; s.ls.append(raise_(poly(p),40,22,GOLDP,rad(x,205,t0,200),.4))
class K4(S2):
    ca='Санчир гаригийн Титан дагуулын талуудыг\nДюний гаригуудын нэрээр нэрлэсэн.'; cb='Титан дээр ч бас\nөөрийн гэсэн элсэн манхан бий.'; seed=41; sun,amb=NIGHT; sand='#a49a98'; ink='#0b0a18'
    def pic(s):
        x,y,r=560,400,205; h,d,b,z=planet(x,y,r,33,9,70); th=-.32; X,Y=(XX-x)*cos(th)+(YY-y)*sin(th),-(XX-x)*sin(th)+(YY-y)*cos(th); e=np.hypot(X/1.0,Y/.27); ring=ss(270,276,e)*ss(425,418,e)*(1-ss(335,339,e)*ss(350,346,e)); ring=ring*np.where((Y<0)&(d<r+4),0,1)
        s.ls=[L(h,disc(x,y,r)*(.62+.28*b),'#d9b06a',d/200-1.4,.5),L(ring*(15+5*np.sin(e/4)),ring*235,'#efe0b8',.6+e/430*1.4,.6)]
        x,y,r=1370,430,250; h,d,b,z=planet(x,y,r,35,3,72); n=noise(90,580,3); A=disc(x,y,r); s.ls+=[L(h,A,'#d08a3c',2.6+d/160,.5)]; du=np.sin(((YY-y)+10*np.sin(XX/50)+n*16)/6.5/(.5+.5*z)); w=ss(120,60,np.abs(YY-y+n*24))*np.clip(z*3-.5,0,1); s.ls.append(L(6*du*w,np.clip(du,0,1)*w*230,'#5a2f18',6.5+(XX-x+r)/500*2.6,.6)); s.ls.append(label('Титан',x,735,58,3.6,ink='#0b0a18'))
        st=Z8.copy(); q=np.random.default_rng(4); [disc(q.uniform(30,1890),q.uniform(40,780),q.uniform(3,7),st) for _ in range(40)]; s.ls.insert(0,raise_(st,7,4,'#fff6dc',-1+0*XX,.3))
# ================================================================ PART TWO: Dune Messiah
class T2(Scene):
    dur=12; sun,amb=DUSK; k=.5
    def build(s):
        s.base(ripples(693,ang=.25,amp=1.7,dune=16),basecol('#cf9558',694)); cx,cy=560,470; h,d,b,z=planet(cx,cy,300,4,7,80); A=np.clip(disc(cx,cy,300)*(.5+.38*b)*np.clip(z*4,0,1),0,255); e=np.hypot(XX-cx-150,YY-cy-70)+noise(80,695,4)*30
        s.ls=[L(h,A,'#c5672a',d/300*.6-1.4,.6),L(None,ss(330,200,e)*np.clip(z*4,0,1)*250,'#2a1216',2.6+(cx+300-XX)/600*4,.9)]
        def w(t_,sz,y,t0,dp,tr=0,ink=INK): 
            m=text(t_,sz,1360,y,'mm',tr); xs=np.flatnonzero(m.any(0))-OX; q=bl(m,1.3)/255; return L(-dp*q+6*np.clip(bl(m,7)/255-q,0,1),np.clip(bl(m,.7)*1.35,0,255),ink,t0+(XX-xs[0])/(xs[-1]-xs[0])*1.2+noise(30,8)*.05,.35)
        rule=poly([(1130,600),(1590,600)],False,5); s.ls+=[w('Дюн:',150,300,.8,16,6),w('Мессиа',210,470,1.5,19,4),L(-8*bl(rule,1.3)/255,bl(rule,1),'#5a1f12',2.8+(XX-1130)/460*.7,.3),w('Фрэнк Херберт, 1969',66,680,3.2,10,2),w('Хоёрдугаар хэсэг',60,785,4.0,10,4,'#5a1f12')]
    def draw(s,H,C,t):
        for l in s.ls: l.put(H,C,t)
    def kat(s,t): return .42+.02*t
    def cam(s,t): return dict(z=1.01+.03*ss(0,12,t))
class L1(S2):
    ca='Арван хоёр жил өнгөрчээ.\nПол одоо эзэн хаан болсон.'; cb='Түүний ордны дэргэд\nхүн шоргоолж мэт харагдана.'; seed=51; sun,amb=MORN; z0=1.05; z1=1.02
    def pic(s):
        h,A,ar=palace(960,770,1.06); s.ls=[L(h*1.05,A*.72,'#f1d59c',-.8+(770-YY)/760*4,.9),L(None,ar,'#4a2412',-.5+(770-YY)/760*4,.9)]; r=np.random.default_rng(6); m=Z8.copy(); R=np.full((TH,TW),99,np.float32)
        for i in range(70):
            x=r.uniform(20,1900); y=r.uniform(700,800)
            if 250<x<1700: y=r.uniform(812,838)
            m=person(x,y,.085,m); R[int(y+OY)-40:int(y+OY)+4,int(x+OX)-14:int(x+OX)+14]=5.6+abs(x-960)/420+r.random()*.5
        s.ls.append(raise_(m,12,4,'#3b2320',R,.3))
class L2(S2):
    ca='Түүний нэрээр дэгдсэн дайн\nолон ертөнцийг эзэлжээ.'; cb='Жаран нэгэн тэрбум хүн\nамиа алдсан.'; seed=52; sun,amb=NIGHT; sand='#8d8792'; ink='#0b0a18'
    def pic(s):
        r=np.random.default_rng(27); P=[]
        while len(P)<74:
            p=(r.uniform(50,1870),r.uniform(50,770)); q=r.uniform(16,44)
            if np.hypot(p[0]-960,p[1]-410)>120 and all(np.hypot(p[0]-a,p[1]-b)>q+c+16 for a,b,c in P): P.append((*p,q))
        s.ls=[raise_(disc(960,410,66),40,34,'#d28245',-1+0*XX,.3)]; cs=['#5fa7a0','#d9c49a','#8fb06a','#b7a5cf','#e0b45c']; g=Lines()
        for c in range(5):
            m=Z8.copy(); d=Z8.copy(); V=np.full((TH,TW),99,np.float32)
            for i,(x,y,q) in enumerate(P):
                if i%5!=c: continue
                disc(x,y,q,m); t0=1.6+np.hypot(x-960,y-410)/1000*7.2; e=np.hypot(XX-x,YY-y)<q+7; V[e]=t0
            s.ls.append(raise_(m,24,14,cs[c],-1+0*XX,.3,V,.5)); w=np.clip(bl(m,3)/255,0,1); s.ls.append(L(-20*w,bl(m,1),'#3a1414',V+.05,.5))
        d=np.hypot(XX-960,YY-410)+noise(90,620,4)*50; s.ls.insert(0,L(None,ss(840,800,YY)*170,'#7a2f22',1.3+d/1000*7.4,1.3))
class L3(S2):
    ca='Түүнийг бурхан мэт тахиж,\nитгэл нь төрийн хүч болов.'; cb='Гэвч тахил шүтээн болсон хүн\nөөрөө түүнийхээ олзлогдогч байлаа.'; seed=53; sun,amb=DAWN; rp=dict(dune=8,amp=1.4)
    def pic(s): s.ls=[raise_(person(960,520,.62),60,14,GOLDP,-1+0*XX,.3)]; s.k0=[(q,n,v) for q,n,v in ((190,18,.10),(262,26,-.075),(334,34,.06))]
    def dyn(s,H,C,t):
        m=Z8.copy(); u=ss(6.4,10.5,t)
        for j,(q,n,v) in enumerate(s.k0):
            for i in range(n):
                g=ss(.2+j*.7+i/n*.8,.8+j*.7+i/n*.8,t)
                if g<=0: continue
                a=i/n*2*pi+t*v; q2=q-u*(q-150-j*17)*.0; disc(960+cos(a)*q2*1.62,410+sin(a)*q2,17*g,m)
        stampm(H,C,m,16,12,'#6b4030')
        if u>0:
            m=Z8.copy(); 
            for i in range(24):
                a=i/24*2*pi; g=ss(i/24*.55,i/24*.55+.45,u); 
                if g>0: x,y=960+cos(a)*205,400+sin(a)*138; poly([(x-9,y+34*g),(x-9,y-34*g),(x+9,y-34*g),(x+9,y+34*g)],img=m)
            stampm(H,C,m,60*u,8,'#2a1a1c')
class M1(S2):
    ca='Полын эсрэг дөрвөн хүч\nнууцаар нэгдэв.'; cb='Тэдний нэг нь түүний өөрийнх нь\nалбан ёсны хатан, Ирулан гүнж.'; seed=54; sun,amb=DUSK
    def pic(s):
        P=[(330,200,'#5b2d4d','Бене Гессерит'),(1590,200,'#7a4d8c','Гильд'),(330,640,'#3f6a52','Тлейлаксу'),(1590,640,'#2a5fb4','Ирулан')]; s.ls=[]
        for i,(x,y,c,n) in enumerate(P):
            t0=.2+i*.5 if i<3 else 6.3; l=Lines(); x0,y0=x+(66 if x<960 else -66),y+(12 if y<420 else -12); q=curve([(x0,y0),(x+(960-x)*.35,y+(420-y)*.05-60*(1 if y>420 else -1)),(x+(960-x)*.7,y+(420-y)*.75),(960,420)],80); l.add(q,t0+.3,t0+2.6,22); s.ls+=[l.layer(20,c),raise_(disc(x,y,74),40,22,c,rad(x,y,t0,200),.4),label(n,x,y+(112 if y<420 else -112),54,t0+.5)]
        th=np.linspace(0,2*pi,220); s.ls.insert(0,L()); 
        for j,c in enumerate(('#5b2d4d','#3f6a52','#7a4d8c')):
            l=Lines(); a=th+j*2*pi/3; l.add(np.stack([960+(70+34*np.cos(1.5*a*2))*np.cos(a),420+(70+34*np.cos(1.5*a*2))*np.sin(a)],1),2.6,5.0,16); s.ls.append(l.layer(26,c))
        s.ls.append(raise_(disc(960,420,40),50,24,'#2a5fb4',rad(960,420,8.7,90),.5))
class M2(S2):
    ca='Пол ирээдүйг харж чаддаг.\nТүүнээс юу ч нуух боломжгүй мэт.'; cb='Гэвч Гильдийн залуурч ч ирээдүйг хардаг\nтул хуйвалдааныг халхалж чадна.'; seed=55; sun,amb=NIGHT; sand='#8f8ea6'; ink='#0b0a18'
    def pic(s):
        r=np.random.default_rng(3); s.B=[(x,y,q) for x,y,q in ((700,200,30),(860,520,36),(1080,170,34),(1120,640,38),(1660,180,34),(1700,560,38),(1560,730,28),(620,660,28))]; m=Z8.copy(); [disc(x,y,q,m) for x,y,q in s.B]; s.ls=[raise_(m,28,18,'#cfc7b4',-1+0*XX,.3),raise_(disc(300,420,70),46,34,GOLDP,-1+0*XX,.3)]
        m=Z8.copy(); [disc(1360+cos(a)*62,390+sin(a)*62,24,m) for a in np.linspace(0,2*pi,5)[:-1]]; s.ls.append(raise_(m,26,16,'#5b2d4d',rad(1360,390,4.6,120),.3)); s.ls.append(raise_(disc(1360,390,30),40,18,'#7a4d8c',4.5+0*XX,.3)); th=np.arctan2(YY-420,XX-300); s.th=th.astype(np.float32); s.dd=np.hypot(XX-300,YY-420).astype(np.float32); s.hid=(ss(150,120,np.hypot(XX-1360,YY-390)+noise(40,630,2)*8)).astype(np.float32); s.sh=(ss(.135,.115,np.abs(th-(-.028)))*ss(1000,1080,s.dd)).astype(np.float32); s.low=ss(840,800,YY)
        th=np.linspace(0,2*pi,120); l=Lines(); l.add(np.stack([1360+138*np.cos(th),390+138*np.sin(th)],1),6.0,8.4,12); s.ls.append(l.layer(18,'#7a4d8c'))
    def dyn(s,H,C,t):
        a=-.75+.62*(1-cos(t*.62)); hd=s.hid*ss(5.6,7.4,t); sh=s.sh*ss(5.6,7.4,t); w=np.exp(-((s.th-a)/.16)**2)*ss(70,110,s.dd)*ss(1900,300,s.dd)*s.low*(1-hd)*(1-sh); C*=1+(w*np.float32(1.9))[:,:,None]*np.float32([1.25,.95,.45]); C*=(1-.62*np.maximum(hd*.6,sh))[:,:,None]
def face(k):
    X,Y=XX-960,YY-410; o=((X/(205+[0,18,-22][k]))**2+(Y/(310+[0,-22,14][k]))**2); base=52*np.sqrt(np.clip(1-o,0,1)); g=lambda x,y,sx,sy,a:a*np.exp(-((X-x)/sx)**2-((Y-y)/sy)**2)
    ey=[(82,-60,46,20),(92,-44,40,24),(74,-70,48,15)][k]; h=base+g(0,20,[26,36,20][k],[95,70,110][k],19)
    for sg in (-1,1): h+=g(sg*ey[0],ey[1],ey[2],ey[3],-17)+g(sg*ey[0],ey[1]-[44,40,36][k],66,13,[9,13,5][k])+g(sg*[100,120,86][k],70,50,60,[10,22,16][k])
    h+=g(0,152,[72,58,84][k],9,-17)+g(0,132,[56,48,60][k],14,12)+g(0,178,[54,46,52][k],16,15)+g(0,248,52,30,[10,20,14][k]); p=sum(ss(1.05,.8,((X-sg*ey[0])/(ey[2]*.86))**2+((Y-ey[1])/(ey[3]*.5))**2) for sg in (-1,1)); br=sum(ss(1.05,.7,((X-sg*(ey[0]+4))/60)**2+((Y-ey[1]+[44,40,36][k]+(X*sg-ey[0])*[.12,-.1,.25][k])/[9,12,6][k])**2) for sg in (-1,1)); li=ss(1.05,.7,(X/[62,50,72][k])**2+((Y-152)/[13,16,9][k])**2); pig=np.clip(np.maximum(np.maximum(p,br*.8),li*.6),0,1).astype(np.float32); return (h*(o<1)).astype(np.float32),(ss(1.01,.99,o)*255).astype(np.float32),pig
class M3(S2):
    ca='Тлейлаксугийн хувирагч\nямар ч хүний дүрд хувирна.'; cb='Ордонд хэнд ч\nбүрэн итгэх аргагүй болов.'; seed=56; sun,amb=DAY; rp=dict(dune=8)
    def pic(s): s.F=[face(k) for k in range(3)]; cs=['#e9c48f','#c98a5c','#f2dcb6']; dk=[col(q) for q in ('#3a2018','#2a1512','#6b3d2a')]; s.G=[(col(c)*(1-f_[2][:,:,None])+d*f_[2][:,:,None]).astype(np.float32) for c,d,f_ in zip(cs,dk,s.F)]; s.n=noise(60,640,3)*.22
    def dyn(s,H,C,t):
        g=ss(0,1.2,t+.5); T=[-9,3.2,6.6,9.6]; cs=['#e9c48f','#c98a5c','#f2dcb6']; h=0; A=0; c=0; K_=[0,1,2,0]; w_=[]
        for i in range(4):
            a=ss(T[i],T[i]+1.5,t+s.n-(YY-100)/620*.9) if i else 1.; w_.append(a)
        h=s.F[0][0]; A=s.F[0][1]; c=s.G[0]
        for i in (1,2,3):
            if t<T[i]-.6: break
            a=w_[i].astype(np.float32); h=h*(1-a)+s.F[K_[i]][0]*a; A=A*(1-a)+s.F[K_[i]][1]*a; c=c+(s.G[K_[i]]-c)*a[:,:,None]
        k=(A/255*g)[:,:,None]; H*=1-k[:,:,0]*.7; H+=h*g; C+=(c-C)*k
# ---- the gift
class N1(S2):
    ca='Дункан Айдахо Полыг аварч,\nанхны номд амиа өгсөн юм.'; cb='Түүнийг үхлээс нь дахин бүтээж,\nХайт нэртэйгээр бэлэглэв.'; seed=57; sun,amb=MORN
    def pic(s):
        s.p=person(960,775,1.75); r=np.random.default_rng(4); pts=np.stack([r.uniform(780,1140,34),r.uniform(80,790,34)],1); D=np.stack([np.hypot(XX-x,YY-y)+noise(40,650+i%5,2)*0 for i,(x,y) in enumerate(pts)]); o=D.argmin(0); dd=np.sort(np.partition(D,1,0)[:2],0); edge=ss(1.2,4,dd[1]-dd[0]); s.q=[]; 
        for i in range(34):
            m=((o==i)*s.p*edge).astype(np.uint8)
            if m.max()<128: continue
            ys,xs=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0)); b=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; s.q.append((b,ys[0],xs[0],r.uniform(-1,1)*pi,(-1 if xs[0]+OX*0<960+OX else 1)*r.uniform(260,620),r.uniform(-140,140),r.uniform(0,1)))
        s.sl=L(-8*bl(s.p,3)/255+7*np.clip(bl(s.p,12)/255*1.8-s.p/255.*1.8,0,1),None,INK,-1+0*XX,.3)
    def dyn(s,H,C,t):
        s.sl.put(H,C,t); m=Z8.copy()
        for b,y,x,a,dx,dy,o in s.q:
            u=ss(1.9+o*.5,3.9+o*.5,t)*(1-ss(6.0+o*1.8,8.2+o*1.8,t)); fl=1.
            if fl<=0: continue
            h,w=b.shape; M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(a*u),1.); M[0,2]+=x+dx*u; M[1,2]+=np.clip(y+dy*u,OY+20,OY+780-h); q=cv2.warpAffine(b,M,(TW,TH),flags=cv2.INTER_LINEAR); np.maximum(m,q if fl>=1 else (q*fl).astype(np.uint8),out=m)
        v=ss(2.2,5.2,t); stampm(H,C,m,34,9,'#%02x%02x%02x'%tuple(int(a+(b-a)*v) for a,b in zip((168,96,58),(185,180,172))))
class N2(S2):
    ca='Хайтын нүд металл.\nӨнгөрсөн амьдралаа тэр санадаггүй.'; cb='Өөрийг нь Полыг устгахаар илгээснийг\nтэр нуулгүй хэлдэг.'; seed=58; sun,amb=COOL; sand='#c79a68'
    def pic(s):
        q=np.linspace(-1,1,60); up=[(960+560*x,430-235*(1-x*x)**.85-20*x) for x in q]; dn=[(960+560*x,430+190*(1-x*x)**.9-20*x) for x in q[::-1]]; e=poly(up+dn); d=np.hypot(XX-960,YY-415); th=np.arctan2(YY-415,XX-960); dt=cv2.distanceTransform((e>127).astype(np.uint8),cv2.DIST_L2,5); dome=np.sqrt(np.clip(1-(1-np.clip(dt/190,0,1))**2,0,1))*40*(e>127)
        s.ls=[L(dome,e,'#aab1b5',np.abs(XX-960)/560*1.2-.9,.5)]
        for off,w,h in ((30,15,16),(70,8,9)): l=Lines(); l.add([(x,y-off) for x,y in up],-.4,1.3,w); s.ls.append(l.layer(h,'#5d4a40'))
        l=Lines(); l.add([(x,y+26) for x,y in dn[::-1]],-.2,1.5,10); s.ls.append(l.layer(12,'#5d4a40')); s.e=e; s.d=d.astype(np.float32); s.a=th.astype(np.float32); s.ls.append(L(None,(e>0)*ss(6,2,np.abs(np.modf(np.hypot((XX-960)*.55,YY-415)/46)[0]*46-23))*150*(d>160),'#5c6468',1.2+d/500,.6))
        s.ls+=[raise_(((d<158)&(e>0)).astype(np.uint8)*255,14,8,'#5c6468',.6+d/300,.5)]
    def dyn(s,H,C,t):
        n=7; u=.35+.30*ss(6.6,9,t)+.05*sin(t*.9); rot=t*.12+1.1*ss(6.6,9,t); m=Z8.copy(); R=140
        for i in range(n):
            a=rot+i*2*pi/n; b=a+2*pi/n; p=(cos(a)*R*(1-u),sin(a)*R*(1-u)); q=(cos(b)*R*(1-u),sin(b)*R*(1-u)); o=[(cos(v)*R,sin(v)*R) for v in np.linspace(a+.35,b+.35,8)]; c=(cos(a+.5)*4,sin(a+.5)*4); poly([(960+x+c[0],415+y+c[1]) for x,y in [p]+o+[q]],img=m) if 0 else poly([(960+x+c[0],415+y+c[1]) for x,y in [p]+o],img=m)
        k=ss(1,2,t); stampm(H,C,m,16,5,'#d5dadc',al=k); stampm(H,C,disc(960,415,R*(1-u)*.52),4,6,'#0f1216',al=k)
class N3(S2):
    ca='Хүнийг хүн болгодог нь\nбие нь үү, дурсамж нь үү?'; cb='Энэ бол номын\nхамгийн гүн асуулт.'; seed=59; sun,amb=DAWN
    def pic(s):
        a=person(560,730,1.55); b=person(1360,730,1.55); o=np.clip(cv2.dilate(b,np.ones((3,3)))-cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(int),0,255).astype(np.uint8); s.b=b; s.a=a; s.ls=[raise_(a,38,16,'#a8693f',-.8+(730-YY)/650*1.2,.5),L(-13*bl(o,1.5)/255,o,'#5d4a40',.8+(730-YY)/650*2,.5)]; r=np.random.default_rng(9); s.P=[]
        while len(s.P)<130:
            x,y=r.uniform(380,740),r.uniform(100,730)
            if a[int(y+OY),int(x+OX)]>200: s.P.append((x,y,r.uniform(6,13),r.uniform(0,1),r.uniform(-90,90)))
    def dyn(s,H,C,t):
        m=Z8.copy()
        for x,y,q,o,z in s.P:
            u=ss(3.0+o*6.2,5.2+o*6.2,t); g=ss(1.2,2.4,t); disc(x+800*u,y+z*sin(pi*u)-60*sin(pi*u),q*g*(1+.3*sin(pi*u)),m)
        stampm(H,C,m,13,7,GOLDP)
# ---- the net of the future
class P1(S2):
    ca='Ирээдүйг харах чадвар\nэрх чөлөө биш, тор болжээ.'; cb='Пол аль хэдийн харсан замынхаа\nмөрөөр л алхана.'; seed=60; sun,amb=DUSK; sand='#cf9d66'
    def pic(s):
        w=walk([(-60,700),(300,690),(420,520),(260,330),(480,160),(800,220),(760,470),(900,680),(1180,650),(1180,380),(1100,190),(1400,110),(1650,260),(1500,480),(1640,680),(1990,640)],0,1,46,7,.05); n=len(w); g=[(x,y,a,-2+i/n*4.5,z) for i,(x,y,a,_,z) in enumerate(w)]; m=Lines(); m.add([(x,y) for x,y,a,_,z in w],-1.2,2.6,70); s.ls=[m.layer(-15,'#9a6438',.45,soft=.6),prints(g,1.05,-6,'#e8c793',al=150),prints([(x,y,a,3.2+i/n*8.2,z) for i,(x,y,a,_,z) in enumerate(w)],1.05,-16,'#2a1517',al=215)]
class P2(S2):
    ca='Пол, Чани хоёр\nхүүхэд хүсэн хүлээдэг байв.'; cb='Ирулан үүнд нь\nнууцаар саад хийсээр ирэв.'; seed=61; sun,amb=MORN
    def pic(s):
        s.ls=[heap(960,690,140,30,'#a8693f',-1.2)]; l=Lines(); l.add(curve([(960,690),(950,630),(975,520),(955,400),(965,300)],80),.4,4.2,17); s.ls.append(l.layer(20,'#4f8a45'))
        for i,(x,y,a,z) in enumerate(((956,575,-.45,1.),(970,520,pi+.45,1.05),(960,440,-.55,.95),(958,375,pi+.6,.8),(965,300,-1.3,.7),(965,300,-1.9,.7))):
            m=poly([(x+(cos(a)*u-sin(a)*v)*z,y+(sin(a)*u+cos(a)*v)*z) for u,v in [(170*k,52*sin(pi*k**.8)) for k in np.linspace(0,1,24)]+[(170*k,-52*sin(pi*k**.8)) for k in np.linspace(1,0,24)]]); s.ls.append(raise_(m,20,12,'#5fa64f' if i%2 else '#4f9247',1.5+i*.55+np.hypot(XX-x,YY-y)/170*.8,.4))
        s.f=noise(50,660,3)
    def dyn(s,H,C,t):
        for sg in (-1,1):
            u=ss(6.3,10.8,t)
            if u>0:
                l=curve([(960+sg*900,240+sg*120),(960+sg*520,560-sg*40),(960+sg*180,650),(960+sg*70,540),(960-sg*70,430),(960+sg*60,330)],90); k=max(2,int(90*u)); stampm(H,C,poly(l[:k],False,20),42,10,'#3a2140')
class P3(S2):
    ca='Халдлагын үеэр\nПол хараагаа алдав.'; cb='Гэвч тэр зөнгөөрөө\nхорвоог урьдын адил харсаар байлаа.'; seed=62; sun,amb=DUSK; sand='#c08a58'
    def pic(s):
        q=np.linspace(-1,1,60); up=[(960+500*x,420-205*(1-x*x)**.85) for x in q]; dn=[(960+500*x,420+165*(1-x*x)**.9) for x in q[::-1]]; e=poly(up+dn); d=np.hypot(XX-960,YY-410); n=noise(50,670,4); th=np.arctan2(YY-410,XX-960); V=2.6+(XX-460)/1000*1.6+n*.35
        dt=cv2.distanceTransform((e>127).astype(np.uint8),cv2.DIST_L2,5); dome=np.sqrt(np.clip(1-(1-np.clip(dt/170,0,1))**2,0,1))*36*(e>127)
        s.ls=[L(dome,e,'#3f7fd0',-1+0*XX,.4,V,.8),L(3*np.sin(th*46)*ss(130,120,d),disc(960,410,130),'#123f8a',-1+0*XX,.4,V,.8),L(-18*bl(disc(960,410,54),2)/255,disc(960,410,54),'#0b0f1c',-1+0*XX,.4,V,.8)]
        l=Lines(); l.add(up,-1,-.5,14); l.add(dn,-1,-.5,12); s.ls.append(l.layer(15,'#5a2f20')); s.ls.append(L(-12*bl(e,8)/255,e*.55,'#4a2a22',V+.1,.8))
        g=Lines(); r=np.random.default_rng(2)
        for i in range(44):
            a=i/44*2*pi+r.normal()*.03; q0,q1=62,r.uniform(420,900); p=[(960+cos(a+.10*sin(k*5+i))*(q0+(q1-q0)*k),410+sin(a+.10*sin(k*5+i))*(q0+(q1-q0)*k)*.72) for k in np.linspace(0,1,26)]; p=[(x,y) for x,y in p if 15<y<795]; 
            if len(p)>3: g.add(p,6.3+r.random()*.5,9.5+r.random()*1.4,7)
        s.ls+=[g.layer(12,GOLDP),raise_(disc(960,410,46),34,26,GOLDP,rad(960,410,6.0,90),.5)]
# ---- the choice
class Q1(S2):
    ca='Чани хоёр ихэр төрүүлээд\nөөд болов.'; cb='Пол үүнийг урьдаас харсан ч\nөөрчилж чадаагүй.'; seed=63; sun,amb=NIGHT; sand='#9695ab'; ink='#0b0a18'
    def pic(s):
        s.d=np.hypot(XX-960,YY-250).astype(np.float32); s.n=noise(70,680,3); s.e=[np.hypot(XX-x,YY-590).astype(np.float32) for x in (790,1130)]; V=4.0+s.n*.5+(XX-800)/320*1.4; s.ls=[raise_(disc(960,250,120),56,50,'#f6d79a',-1+0*XX,.3,V,.9),L(-14*bl(disc(960,250,120),5)/255,disc(960,250,120)*.4,'#4c4a6e',V+.1,.9)]
        for i,x in enumerate((790,1130)): s.ls.append(raise_(disc(x,590,58),40,30,GOLDP,rad(x,590,2.6+i*.7,110),.5))
    def dyn(s,H,C,t):
        a=1-ss(3.8,6.0,t); C*=1+((np.exp(-(s.d/330)**2)*a*1.9)[:,:,None]*np.float32([1.3,.95,.5]))
        for i,e in enumerate(s.e): b=ss(2.8+i*.7,5.2+i*.7,t)*(1+.05*sin(t*2+i*2)); C*=1+((np.exp(-(e/210)**2)*b*1.7)[:,:,None]*np.float32([1.35,.95,.45]))
def flower(x,y,z,m,seed=1,n=9):
    r=np.random.default_rng(seed)
    for i in range(n):
        a=i/n*2*pi; p=[(170*k*z,46*z*sin(pi*k**.75)) for k in np.linspace(.2,1,20)]; q=p+[(u,-v) for u,v in p[::-1]]; w=Z8.copy(); poly([(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v) for u,v in q],img=w); m.append((w,a))
class Q2(S2):
    ca='Түүнд Чаниг дахин бүтээж өгье гэв.\nҮнэ нь: эрх мэдэл бүхэн нь.'; cb='Пол татгалзав.\nХуулбар бол тэр өөрөө биш.'; seed=64; sun,amb=DAWN
    def pic(s):
        s.ls=[]; A=[]; flower(560,410,1.35,A); r=np.random.default_rng(3)
        for i,(w,a) in enumerate(A): s.ls.append(raise_(w,20,14,'#c4553a' if i%2 else '#d96f4a',-1+0*XX,.3,1.6+i*.34+(XX-400)/900+noise(40,690,3)*.2,.8)); s.ls.append(L(-9*bl(w,2)/255+4*np.clip(bl(w,8)/255-w/255.,0,1),w*.35,'#7a4a30',1.7+i*.34+(XX-400)/900,.8))
        s.ls.append(L(-9*bl(disc(560,410,40),2)/255,disc(560,410,40)*.5,'#7a4a30',-1+0*XX,.3)); B=[]; flower(1360,410,1.35,B); V=7.0+(XX-1100)/520*2.2+noise(50,691,4)*.4
        for i,(w,a) in enumerate(B): s.ls.append(raise_(w,24,6,'#aab1b5' if i%2 else '#c6ccce',2.6+i*.22+0*XX,.4,V,.9))
        s.ls.append(raise_(disc(1360,410,42),34,8,'#5c6468',2.4+0*XX,.4,V,.9))
class Q3(S2):
    ca='Хайтад Полыг алах\nдалд тушаал суулгасан байв.'; cb='Тэр түүнийг даван туулахад\nДунканы дурсамж бүхлээрээ сэргэв.'; seed=65; sun,amb=DAY
    def pic(s): s.fg=person(960,740,1.5); s.ls=[raise_(s.fg,36,14,'#a9a6a0',-1+0*XX,.3,6.9+np.hypot(XX-960,YY-400)/330*1.5+noise(30,700,3)*.2,.7),raise_(s.fg,36,14,GOLDP,7.0+np.hypot(XX-960,YY-400)/330*1.5+noise(30,700,3)*.2,.7)]
    def dyn(s,H,C,t):
        b=ss(5.6,8.6,t); m=Z8.copy(); r=np.random.default_rng(5)
        for j,(cy,rx,ry) in enumerate(((330,250,90),(560,270,96))):
            for i in range(14):
                a=(i+.5)/14*2*pi+.05*sin(t*1.3+j); fx=r.uniform(1.3,2.7); fr=r.uniform(-1.4,1.4); g=ss(.2+j*.6+i*.1,.9+j*.6+i*.1,t)
                if g<=0: continue
                x,y=960+cos(a)*rx*(1+b*(fx-1)),cy+sin(a)*ry*(1+b*(fx-1)*1.4); y=min(y,765); an=np.degrees(np.arctan2(ry*cos(a),-rx*sin(a)))+fr*60*b; cv2.ellipse(m,(int(x+OX),int(y+OY)),(int(46*g)+1,int(22*g)+1),an,0,360,255,13,cv2.LINE_AA)
        stampm(H,C,m,56-30*b,6,'#4a3a3a')
class Q4(S2):
    ca='Хараагаа бүрэн алдсан Пол\nфримен ёсоор цөл рүү ганцаар алхав.'; cb='Тэр шүтээн биш,\nхүн хэвээрээ үлдэхийг сонгожээ.'; seed=66; sun,amb=DAWN; wind=420; k=.34; rp=dict(ang=.1,amp=2.2,dune=10); z0=1.05; z1=1.02
    def pic(s):
        r=np.random.default_rng(12); D=np.zeros((TH,TW),np.float32); wob=noise(260,710,2)*26
        for x,y,w in ((330,170,300),(820,90,240),(1500,200,330),(1790,480,260),(200,560,230),(1240,610,250)):
            u=(XX-x+wob*.5)/w; v=(YY-y)/(w*.62); c=u+v*v*.9; f_=np.where(c<0,np.exp(-(c/.75)**2),np.exp(-(c/.16)**2))*np.exp(-(v/.72)**4); D=np.maximum(D,f_*w*.34)
        s.H0=np.ascontiguousarray(s.H0+bl(D,2.5)*s.calm); w=walk([(520,800),(640,640),(840,520),(900,380),(1090,300),(1190,170),(1290,60),(1330,-60)],-.4,9.5,34,5,.1); w=[(x,y,a,t,z) for x,y,a,t,z in w]; s.ls=[]; n=len(w)
        for j in range(4):
            q=w[j*n//4:(j+1)*n//4]; k=1.-.17*j; p=prints(q,k,-13+2*j,al=175); p.V=np.ascontiguousarray((8.2+j*.55+noise(50,711,3)*.4).astype(np.float32)); p.vs=1.4; s.ls.append(p)
# ---- what Messiah says
class S1(S2):
    ca='Анхны номыг олон хүн\nбаатрын ялалт гэж уншсан.'; cb='Херберт энэ номоор\nтэр баатрыг зориуд задалжээ.'; seed=67; sun,amb=NOON; wind=500
    def pic(s):
        g=person(960,640,1.45); b=poly([(760,640),(1160,640),(1200,790),(720,790)]); s.ls=[raise_(b,44,14,'#c9a071',-1+0*XX,.3)]; H=s.H0.copy(); C=s.C0.copy(); s.ls[0].put(H,C,5.); s.H2=H.copy(); s.C2=C.copy(); r=np.random.default_rng(8); m=Z8.copy()
        for i in range(60): x,y,q=960+r.normal()*170,700+r.normal()*50,r.uniform(8,30); y=min(y,775); a0=r.random()*6; poly([(x+cos(a0+k)*q*r.uniform(.6,1.1),y+sin(a0+k)*q*r.uniform(.6,1.1)) for k in (0,1.2,2.4,3.6,4.9)],img=m)
        raise_(m,24,8,GOLDP,-1+0*XX,.3).put(s.H2,s.C2,5.); raise_(g,58,20,GOLDP,-1+0*XX,.3).put(H,C,5.); s.H0,s.C0=np.ascontiguousarray(H),np.ascontiguousarray(C); s.ls=[]; s.H2,s.C2=np.ascontiguousarray(s.H2),np.ascontiguousarray(s.C2); s.R=np.ascontiguousarray((6.1+(YY-50)/760*3.0+noise(60,720,4)*.35).astype(np.float32)); keep(s)
    def dyn(s,H,C,t): K.wipe(NPX,fp(H),fp(C),fp(s.H2),fp(s.C2),fp(s.R),fp(GR2),f(t),f(1.))
class S2_(S2):
    ca='Энэ номын зарим хэсгийг\n«Дюн» дуусахаас өмнө бичсэн байжээ.'; cb='Анхны номыг хэвлэсэн редактор\nүүнийг хэвлэхээс татгалзсан.'; seed=68; sun,amb=COOL
    def pic(s): pass
    def dyn(s,H,C,t):
        u=ss(.2,3.4,t); m=Z8.copy(); sp=Z8.copy(); book(960-260*u-0,400,170,235,m,sp); stampm(H,C,m,40,10,GOLDP); stampm(H,C,sp,-2,6,'#a8641c',al=.6); m=Z8.copy(); sp=Z8.copy(); book(960+260*u,400,170,235,m,sp)
        if u>0: stampm(H,C,m,40,10,'#8a3a24'); stampm(H,C,sp,-2,6,'#4a1c14',al=.6)
        for l in s.lb: l.put(H,C,t)
    def build(s):
        S2.build(s); s.lb=[label('Дюн',745,360,92,3.4,h=-10),label('Мессиа',1266,360,60,4.0,'#ffe9c4',h=8)]; x=Lines(); x.add([(1130,520),(1400,250)],7.4,8.0,20); x.add([(1130,250),(1400,520)],8.0,8.6,20); s.lb.append(x.layer(26,'#2a1517'))
class S3(S2):
    ca='Хүч хүнийг чөлөөлдөггүй.\nХарин хүлдэг.'; cb='Титэм томрох тусам\nтүүнийг өмссөн хүн доошоо живнэ.'; seed=69; sun,amb=DUSK; sand='#cf9a5e'
    def pic(s): s.fg=person(960,780,1.05); s.pt=ripples(730,ang=0,warp=8,amp=1)
    def dyn(s,H,C,t):
        u=ss(2.0,11.2,t); y0=780+250*u; g=ss(0,1,t+.6); M=np.float32([[1,0,0],[0,1,250*u]]); p=cv2.warpAffine(s.fg,M,(TW,TH)); p[YY>742]=0; stampm(H,C,p,34,14,'#6e4a36',al=g); d=np.hypot((XX-960)/1.5,YY-742); H+=7*np.sin(d/8-t*1.6)*np.exp(-(d/115)**2)*ss(20,60,d)*ss(815,780,YY)*g; H-=14*np.exp(-(d/34)**2)*g
        z=.55+1.6*u; cy=y0-410*1.05-14*z+10*z; pts=[(-90,40)]; 
        for i in range(5): q=-90+i*45; pts+=[(q,-52-14*(i==2)-6*(i in(1,3)))]+([(q+22,-6)] if i<4 else [])
        pts+=[(90,40)]; m=poly([(960+x*z,cy+y*z) for x,y in pts]); stampm(H,C,m,44+18*u,12,GOLDP,al=g); q=Z8.copy(); [disc(960+x*z,cy+20*z,9*z,q) for x in (-56,0,56)]; stampm(H,C,q,12,7,'#a8261c',al=g)
class S4(S2):
    ca='Ихрүүд Лето, Ганима хоёр\nАрракист үлдэв.'; cb='Тэдний түүх гурав дахь ном\n«Дюний хүүхдүүд»-эд үргэлжилнэ.'; seed=70; sun,amb=MORN; k=.40; rp=dict(ang=.9,dune=22)
    def pic(s):
        a=walk([(-60,660),(420,640),(860,540),(1240,470),(1560,330),(1700,250)],-.2,10,36,5); b=walk([(-60,740),(420,715),(880,612),(1270,540),(1600,395),(1760,300)],-.2,10,34,6); s.ls=[prints(a,.72,-12,al=150),prints(b,.66,-12,al=150)]
    def dyn(s,H,C,t):
        u=ss(5.2,11.5,t); x,y=1730,205; d=np.hypot(XX-x,YY-y); C*=1+((np.exp(-(d/520)**2)*u*1.0)[:,:,None]*np.float32([1.2,.85,.4])); 
        if u>0: stampm(H,C,disc(x,y,30+72*u),40*u,40,GOLDP,al=min(1,u*3))
# ---------------------------------------------------------------- ending
class Z1(S2):
    ca='Дюн бол элсний тухай ном биш.'; cb='Хүч, итгэл, байгаль ба\nбидний сонголтын тухай ном.'; seed=42; sun,amb=DAWN; wind=420; k=.40; rp=dict(ang=.9,dune=30)
    def pic(s):
        w=walk([(180,800),(520,690),(860,600),(1130,470),(1330,330),(1480,190),(1600,40),(1680,-90)],-.5,7.5,48,5,.15); s.ls=[prints(w,1.05,-15,al=150,soft=.15)]; s.ls[0].V=np.ascontiguousarray((8.0+(np.hypot(XX-180,YY-800))/1500*3.4+noise(80,590,3)*.3).astype(np.float32)); s.ls[0].vs=1.2
class Z2(Title):
    dur=12
    def cam(s,t): return dict(z=1.01+.03*ss(0,12,t))
R1=lambda *a:card(*a)
FILM=[('o1',O1),('o2',O2),
 ('c1',card('I','Элсэн гариг',1)),('a1',A1),('a2',A2),('a3',A3),('a4',A4),('a5',A5),
 ('c2',card('II','Амтлагч',2,DUSK)),('b1',B1),('b2',B2),('b3',B3),('b4',B4),('b5',B5),
 ('c3',card('III','Эзэнт гүрэн',3,MORN)),('d1',C1),('d2',C2),('d3',C3),('d4',C4),
 ('c4',card('IV','Хоёр угсаа',4,DAY)),('e1',D1),('e2',D2),('e3',D3),('e4',D4),
 ('c5',card('V','Урвалт',5,DUSK,'#c98f55')),('f1',E1),('f2',E2),('f3',E3),
 ('c6',card('VI','Цөлийн ард түмэн',6,DAWN)),('g1',F1),('g2',F2),('g3',F3),('g4',F4),('g5',F5),
 ('c7',card('VII','Элсний аварга',7,DAY)),('h1',G1),('h2',G2),('h3',G3),('h4',G4),
 ('c8',card('VIII','Ирээдүйг харсан хүн',8,COOL)),('i1',H1),('i2',H2),('i3',H3),('i4',H4),
 ('c9',card('IX','Юуны тухай ном бэ?',9,MORN)),('j1',J1),('j2',J2),('j3',J3),('j4',J4),('j5',J5),
 ('c10',card('X','Номын түүх',10,COOL)),('k1',K1),('k2',K2),('k3',K3),('k4',K4),
 ('t2',T2),
 ('m1',card('I','Арван хоёр жилийн дараа',21,MORN)),('l1',L1),('l2',L2),('l3',L3),
 ('m2',card('II','Хуйвалдаан',22,DUSK)),('n1',M1),('n2',M2),('n3',M3),
 ('m3',card('III','Бэлэг',23,COOL)),('p1',N1),('p2',N2),('p3',N3),
 ('m4',card('IV','Ирээдүйн тор',24,DUSK,'#cf9d66')),('q1',P1),('q2',P2),('q3',P3),
 ('m5',card('V','Сонголт',25,DAWN)),('r1',Q1),('r2',Q2),('r3',Q3),('r4',Q4),
 ('m6',card('VI','Мессиа юу хэлэв?',26,DAY)),('s1',S1),('s2',S2_),('s3',S3),('s4',S4),
 ('z1',Z1),('z2',Z2)]
if __name__=='__main__': print(len(FILM),sum(c.dur for _,c in FILM))
