"""the nine panels of the strip. Panel space: x -W/2..W/2, y -.5...5, one unit = the seal's length"""
from things import *
S=1400; PW=1.75; N=9; X0=-1.72; X1=15.72; YT=.86; YB=-.96; RAW=.040; TABLE=-.17; CAPY=-.606
MW,MH=int(round((X1-X0)*S)),int(round((YT-YB)*S)); MW+=MW%2; MH+=MH%2
GY=-.392; FS=.80; _c={}
px=lambda x:(x-X0)*S
py=lambda y:(YT-y)*S
def panel(w=PW): return Canvas(round(w*S),S,S,w*S/2,S/2)
def fist_at(p,front=True):
    q=dict(POSE); q.update(p); hip=np.array(q['hip'],float); ln=R(q['lean']); ax=np.array([math.sin(ln),math.cos(ln)]); n=np.array([ax[1],-ax[0]])
    sh=hip+ax*.268+n*(.118 if front else -.118); a=q['af' if front else 'ab']; return sh+dirv(a[0])*.158+dirv(a[1])*(.142+.022)
def put(c,kind,x,p,s=FS,flip=False,y=GY,pre=None,post=None):
    c.push(x,y,s,0,flip); 
    if pre: pre(c)
    A=figure(c,kind,p); 
    if post: post(c,A)
    c.pop()
def ground(c,hills=False,x0=-PW/2,x1=PW/2):
    c.sweep([(x0,GY-.012),(x1,GY-.012)],.0065,.002,.8)
    if hills:
        for r in range(2):
            for i in range(int((x1-x0)/.05)+2): X=x0+(i+.5*(r%2))*.05; c.ell(X,GY-.018-.017*r-.004,.026,.024,.010,.002+.003*r,kk=.001); c.groove(arc(X,GY-.022-.017*r,.019,20,160,10),.0022,.003)
def rosette(c,x,y,r=.018):
    for k in range(8): a=k*math.pi/4; c.ell(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.42,r*.22,.010,.0,rot=a,kk=.001)
    c.ell(x,y,r*.3,r*.3,.014,0,kk=.001)
def borders(c,w=PW): border(c,-w/2-.02,w/2+.02,.494); border(c,-w/2-.02,w/2+.02,-.442)
def halo(bg,fg,r=9,thr=0):
    """clear a little space round the front figures so they stand off"""
    m=(fg>thr).astype(np.uint8); f=4; q=cv2.resize(m,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA).astype(np.float32); q=cv2.dilate(q,np.ones((2*r//f+1,)*2)); q=cv2.GaussianBlur(q,(0,0),r/f*.6); q=np.clip(cv2.resize(q,(bg.shape[1],bg.shape[0])),0,1)
    return np.maximum(bg*(1-q),fg)
def walkpose(ph,**k):
    def lg(p):
        th=3+20*math.cos(p); sw=max(0,-math.sin(p)); return th,th-5-48*sw**1.4, (18*max(0,-math.cos(p))*max(0,-math.sin(p))**.5*-1)-22*max(0,math.sin(p+2.6))*(math.cos(p)<0)
    a,b,fa=lg(ph); c_,d,fb=lg(ph+math.pi)
    low=max(math.cos(R(a))*.232+math.cos(R(b))*.222,math.cos(R(c_))*.232+math.cos(R(d))*.222); y=.015+.044+low
    q=dict(tf=a,sf=b,tb=c_,sb=d,hip=(0,y),footf=fa,footb=fb,lean=3); q.update(k); return q
# ---------------------------------------------------------------- panels
def worker(c,x,y,s,ph,load=True,flip=False):
    p=walkpose(ph,af=(150,172),ab=(-165,-150)) if load else walkpose(ph,af=(20,50),ab=(-20,10)); p['kind']='worker'
    c.push(x,y,s,0,flip); figure(c,'worker',p)
    if load:
        c.plate(np.array([(-.13,1.03),(.15,1.03),(.19,1.17),(-.17,1.17)]),.05,.03,.03)
        for i in range(5): c.groove([(-.15,1.045+.026*i),(.17,1.045+.026*i)],.005,.012)
        for i in range(6): c.ell(-.12+.05*i,1.18+.012*(i%2),.034,.03,.05,.02)
    c.pop()
G1=dict(af=(38,118),ab=(-32,30),tf=20,sf=6,tb=-15,sb=-28)
WK=[-.655,-.43,-.205,.02,.245,.47,.695]; WV=.098; WR=4.2          # the workers' places, pace and step
def p1(t=0,lift=0):
    """t: seconds the workers have walked; lift: the king raising his staff"""
    if 'p1' not in _c:
        bg=panel(); borders(bg); ground(bg)
        ziggurat(bg,.40,GY+.17,.60,.50); wall(bg,-.90,.90,GY-.006,GY+.225,.014,.215); star(bg,.055,.335,.075)
        for i,(x,y) in enumerate([(-.80,.36),(-.10,.40),(.80,.37),(.72,.18),(.20,.23),(-.79,.16)]): rosette(bg,x,y,.019)
        _c['p1']=bg.b
    w=panel()
    for i,x in enumerate(WK): worker(w,x+WV*t,GY,.235,1.0+i*1.15+t*WR,True)
    g=dict(G1,af=(G1['af'][0]+9*lift,G1['af'][1]+9*lift),head=-3*lift); q=fist_at(g); q0=fist_at(G1); top=np.array([q0[0]-.008,q0[1]])
    f=panel(); put(f,'gilgamesh',-.33,g,pre=lambda c:staff(c,q+[-.030+.02*lift,-.655],q+[.014-.01*lift,.245],.0095,.034)); return halo(halo(_c['p1'],w.b,5),f.b)
E2=dict(af=(17,33),ab=(-22,16),tf=15,sf=4,tb=-13,sb=-24,fist_f=False,head=5,zf=.030)
def p2(form=1,t=0,reach=0):
    if 'p2' not in _c:
        bg=panel(); borders(bg); ground(bg,True); palm(bg,.775,GY,.78,.92); reeds(bg,-.80,GY,7,.40,.12,2); rosette(bg,-.62,.37,.02); rosette(bg,.08,.36,.02); rosette(bg,-.10,.24,.016); crescent(bg,-.10,.385,.042)
        a3=panel(); reeds(a3,.64,GY,6,.27,.09,5); _c['p2']=(bg.b,a3.b); f=panel(); put(f,'enkidu',.385,E2,flip=True); _c['e2']=f.b
    bg,a3=_c['p2']; tw=lambda a,b:math.sin(math.pi*np.clip((t-a)/(b-a),0,1))
    a=panel(); gazelle(a,-.655,GY,.57,look=.06-.42*eio_((t-1.2)/1.2)+.30*eio_((t-3.0)/1.0),ear=tw(.5,.75)+tw(2.2,2.45),tail=tw(.2,.45)-tw(.45,.7)+tw(1.8,2.05)-tw(2.05,2.3))
    a2=panel(); gazelle(a2,-.262,GY,.50,look=.12*(1-reach),reach=reach,ear=tw(1.0,1.25)+tw(1.3,1.55),tail=tw(2.6,2.85)-tw(2.85,3.1)+tw(3.1,3.35))
    b=halo(halo(bg,a.b),a2.b); b=halo(b,a3,6); return melt(b,_c['e2'],1-form)
eio_=lambda x:(lambda u:u*u*(3-2*u))(min(max(x,0),1))
def melt(bg,fig,k,sag=0):
    """k=0: carved figure standing in the clay, k=1: gone back to smooth clay"""
    if k<=0: return halo(bg,fig)
    if k>=1: return bg
    h,w=fig.shape; ys,xs=np.where(fig[::8,::8]>0); y0,y1,x0,x1=[int(v*8) for v in(ys.min(),ys.max()+1,xs.min(),xs.max()+1)]
    m=220; Y0,Y1,XA,XB=max(0,y0-m),min(h,y1+m),max(0,x0-m),min(w,x1+m); q=fig[Y0:Y1,XA:XB]
    if sag>0:
        yy=np.arange(q.shape[0],dtype=np.float32); base=(y1-Y0); mp=base-(base-yy)*(1+sag*k**1.3); q=cv2.remap(q,np.tile(np.arange(q.shape[1],dtype=np.float32),(q.shape[0],1)),np.tile(mp[:,None].astype(np.float32),(1,q.shape[1])),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    sg=2+95*k**1.5; f=max(1,int(sg/5)); s=cv2.resize(q,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA) if f>1 else q; s=cv2.GaussianBlur(s,(0,0),sg/f*(.9 if sag else 1),sigmaY=sg/f*(1.7 if sag else 1)); s=cv2.resize(s,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_CUBIC)
    a=np.clip(1-k*2.6,0,1); a=a*a*(3-2*a)                       # crisp carving gives way to a soft mound
    amp=1.25*(1-k)**.75 if sag==0 else 1.2*(1-k)**.9
    out=bg.copy(); r=out[Y0:Y1,XA:XB]; ha=halo(r,q); so=np.maximum(r,0)+0; g=np.clip(s/(.02*S),0,1); so=r*(1-g*np.clip(1.4-k,0,1))+s*amp; out[Y0:Y1,XA:XB]=ha*a+so*(1-a); return out
def meet(u):
    """0: arms locked, straining; 1: embrace"""
    L=lambda a,b:a+(b-a)*u
    d=L(.300,.150)
    g=dict(lean=L(14,3),tf=L(26,14),sf=L(14,3),tb=L(-30,-14),sb=L(-36,-24),af=(L(72,82),L(94,101)),ab=(L(36,30),L(80,58)),zf=L(.030,.076),zb=L(.026,.050),fist_f=False,fist_b=False,head=L(-6,7),skip_f=True); e=dict(g,lean=L(12,2),af=(L(50,56),L(84,92)),zf=L(.026,.058),ab=(L(40,34),L(66,66)),head=L(-5,8))
    for q in(g,e): q['hip']=(-.055*math.sin(R(q['lean']))*4,legs_ground(q))
    return d,g,e
def put_arm(kind,x,p,s=FS,flip=False,y=GY):
    c=panel(); c.push(x,y,s,0,flip); front_arm(c,kind,p); c.pop(); return c.b
def p3bg():
    if 'p3' not in _c:
        bg=panel(); borders(bg); ground(bg); wall(bg,-.92,-.575,GY-.006,GY+.50,.013,.23,seed=3); wall(bg,.575,.92,GY-.006,GY+.50,.013,.23,seed=4)
        ringpost(bg,-.60,GY,.83,-1); ringpost(bg,.60,GY,.83,1); star(bg,0,.385,.055); rosette(bg,-.20,.37,.018); rosette(bg,.20,.37,.018); rosette(bg,-.38,.34,.015); rosette(bg,.38,.34,.015); _c['p3']=bg.b
    return _c['p3']
def p3(u=0):
    d,g,e=meet(u); fe=panel(); put(fe,'enkidu',d,e,flip=True); fg=panel(); put(fg,'gilgamesh',-d,g); b=halo(halo(p3bg(),fe.b),fg.b,5)
    return halo(halo(b,put_arm('enkidu',d,e,flip=True),4),put_arm('gilgamesh',-d,g),4)          # each man's reaching arm lies over the other
def p4bg():
    if 'p4' not in _c:
        bg=panel(); borders(bg); ground(bg,True)
        for i,(x,h,s) in enumerate([(-.78,.80,1.0),(-.43,.70,.82),(-.02,.84,1.05),(.38,.72,.86),(.76,.82,1.02)]): cedar(bg,x,GY,h,s,0,i+2)
        _c['p4']=bg.b
    return _c['p4']
def p4(ph=0,dx=0):
    q=walkpose(ph,af=(34,104),ab=(-18-16*math.cos(ph),8-10*math.cos(ph)),head=2); q2=walkpose(ph+1.1,af=(32,102),ab=(-18-16*math.cos(ph+1.1),6-10*math.cos(ph+1.1)),head=2)
    def axe(p):
        f=fist_at(p); return lambda c:staff(c,f+[-.03,-.30],f+[.03,.27],.0098,.058,'axe',-1)
    fg=panel(); put(fg,'gilgamesh',-.40+dx,q,.76,pre=axe(q)); fe=panel(); put(fe,'enkidu',.20+dx,q2,.76,pre=axe(q2)); return halo(halo(p4bg(),fg.b),fe.b)
def coilpath():
    """Humbaba's face drawn by one unbroken line, as on the clay mask from Sippar"""
    half=[(0,.428),(.11,.424),(.205,.390),(.256,.350),(.232,.322),(.17,.360),(.09,.384),(.020,.386),(.020,.346),(.09,.344),(.18,.318),(.262,.276),(.308,.240),(.288,.212),(.22,.260),(.12,.298),(.020,.306),(.020,.266),(.10,.260),(.19,.236),(.27,.196),(.326,.150),
          (.304,.121),(.258,.163),(.200,.200),(.130,.203),(.078,.170),(.058,.112),(.084,.056),(.142,.030),(.208,.038),(.252,.078),(.296,.083),(.344,.100),(.368,.056),
          (.318,.034),(.240,.000),(.160,-.010),(.116,-.030),(.124,-.056),(.190,-.046),(.280,-.022),(.352,-.006),(.386,-.028),(.366,-.056),(.300,-.062),(.215,-.084),(.152,-.094),(.158,-.124),(.230,-.118),(.310,-.098),(.366,-.098),(.360,-.134),(.290,-.138),(.212,-.158),(.216,-.188),(.280,-.176),(.338,-.172),(.330,-.208),(.268,-.214),
          (.236,-.240),(.270,-.262),(.296,-.292),(.262,-.318),(.200,-.316),(.110,-.330),(.020,-.336),(.020,-.374),(.10,-.370),(.188,-.352),(.206,-.378),(.140,-.402),(.07,-.412),(0,-.414)]
    r=np.array(half); l=r[::-1]*[-1,1]; mouth=[(0,-.364)]
    p=np.vstack([l,r[1:]]); return spline(p,len(p)*14)
def nosepath(): 
    r=np.array([(0,-.292),(.095,-.284),(.165,-.248),(.176,-.212),(.120,-.186),(.058,-.172),(.080,-.140),(.066,-.104),(.030,-.076),(.022,-.010),(.020,.070),(.026,.150),(.0,.215)]); return spline(np.vstack([r[::-1]*[-1,1],r[1:]]),300)
def face_coil(c,u,eyes=1,x=0,y=0,s=1,look=0):
    c.push(x,y,s)
    g=np.clip(u*1.6,0,1); c.ell(0,.01,.365,.43,.044*g,-.003,kk=.0006,pw=1.6); nb=np.clip((u-.80)/.2,0,1); nb and c.ell(0,-.09,.10,.17,.030*nb,.02,kk=.03)
    if eyes>0:
        for sg in(-1,1): c.ell(sg*.158,.117,.074,.060,.054*eyes,.024,rot=sg*.10,kk=.004); c.ell(sg*.150-.030*look,.112-.012*look,.026,.028,0,0,mode='carve',depth=.024*eyes,clip=.001,pw=1)
        m=[(-.150,-.236),(-.07,-.262),(0,-.270),(.07,-.262),(.150,-.236),(.10,-.212),(0,-.204),(-.10,-.212)]; c.plate(spline(m,60,True),0,.012,0,'carve',depth=.030*eyes,clip=.001)
        for i in range(9): X=-.112+.028*i; yy=-.206-.012*(abs(i-4)/4)**2*-0; c.sweep([(X,yy-.004),(X,yy-.026)],[.0125,.0105],.026,.8*eyes,kk=.001); c.sweep([(X+.014,-.262+.018*(abs(i-3.5)/4)**2),(X+.014,-.243+.014*(abs(i-3.5)/4)**2)],[.0115,.0105],.024,.8*eyes,kk=.001)
    p=coilpath(); L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); L/=L[-1]
    for path,a,b in((p,0,.80),(nosepath(),.80,1)):
        k=np.clip((u-a)/(b-a),0,1)
        if k<=0: continue
        L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(path,axis=0).T))]); L/=L[-1]; q=path[L<=k+1e-6]
        if len(q)<2: continue
        e=1-((q[:,0]/.40)**2*.35+(q[:,1]/.46)**2*.25); z=.020+.030*np.clip(e,0,1); r=np.full(len(q),.0172); tip=np.minimum(1,(L[len(q)-1]-L[:len(q)])/.012+.35) if k<1 else 1; c.sweep(q,r*tip,z,.95,kk=.0015)
    c.pop()
def crackpaths(seed=5):
    if 'cr' not in _c:
        g=np.random.default_rng(seed); out=[]
        def run(p,a,n,w):
            pts=[p]
            for i in range(n):
                a+=g.normal(0,.30)*(1 if i%2 else -.6); pts.append(pts[-1]+np.array([math.cos(a),math.sin(a)])*.026)
                if g.random()<.13 and n-i>5 and w>.4: run(pts[-1],a+g.choice([-1,1])*g.uniform(.6,1.1),int((n-i)*.6),w*.6)
            out.append((np.array(pts),w))
        run(np.array([-.10,.45]),-1.35,36,1.15); run(np.array([-.02,.12]),-.35,17,.9); run(np.array([-.03,.02]),-2.75,16,.85); run(np.array([.05,-.16]),-.75,12,.7)
        _c['cr']=out
    return _c['cr']
def cracks(c,k,x=0,y=0,d=.034,w=.0062):
    if k<=0: return
    for p,q in crackpaths():
        n=int(len(p)*np.clip(k*1.15,0,1)); 
        if n>1: c.sweep(p[:n]+[x,y],np.linspace(w*q,w*q*.35,n),0,1,'carve',0,d*q,.004)
def p5bg():
    if 'p5' not in _c:
        bg=panel(); borders(bg); ground(bg,True)
        for i,(x,h,s) in enumerate([(-.80,.84,1.0),(-.50,.72,.8),(.62,.80,.95),(.83,.72,.85)]): cedar(bg,x,GY,h,s,0,i+20)
        f=panel(); q=dict(af=(34,122),ab=(-20,26),tf=18,sf=8,tb=-16,sb=-26,head=-12)
        for k,x in(('gilgamesh',-.70),('enkidu',-.475)):
            a=fist_at(q); g=panel(); put(g,k,x,q,.47,pre=lambda c:staff(c,a+[-.05,-.34],a+[.05,.26],.012,.058,'axe',-1)); f.b=halo(f.b,g.b,5)
        _c['p5']=halo(bg.b,f.b)
    return _c['p5']
FX5,FY5=.115,-.004
def p5(u=1,eyes=1,cr=0,look=0):
    f=panel(); 
    if u>0: face_coil(f,u,eyes,FX5,FY5,.985,look)
    b=halo(p5bg(),f.b,10,.012*S) if u>0 else p5bg().copy()
    if cr>0: c=panel(); c.b=b; cracks(c,cr,FX5,FY5); b=c.b
    return b
def p6bg():
    if 'p6' not in _c:
        bg=panel(); borders(bg); ground(bg); g=np.random.default_rng(8); crescent(bg,0,.385,.060)
        for i,(x,y) in enumerate([(-.78,.33),(-.60,.41),(-.16,.40),(.16,.40),(.58,.41),(.78,.33),(-.82,.12),(.82,.12)]): rosette(bg,x,y,.016+.004*(i%2))
        _c['p6']=bg.b
    return _c['p6']
def p6(m=0,b=0):
    """m: Enkidu going back to clay; b: Gilgamesh sinking to one knee"""
    k1=eio_(b/.45); k2=eio_((b-.25)/.75); L=lambda x,y,k:x+(y-x)*k
    g=dict(af=(L(58,40,k1) if b<.45 else L(40,34,k2),L(86,60,k1) if b<.45 else L(60,64,k2)),ab=(L(-24,-8,k2),L(18,6,k2)),tf=L(16,84,k2),sf=L(4,-4,k2),tb=L(-14,-6,k2),sb=L(-26,-92,k2),head=L(2,-31,eio_((b-.15)/.8)),lid=L(0,.85,eio_((b-.20)/.7)),lean=L(2,9,k2),footb=L(0,-168,eio_((b-.35)/.6)),zf=.030,zb=.036,fist_f=False,fist_b=False)
    e=dict(af=(38,99),ab=(-20,12),tf=14,sf=3,tb=-12,sb=-24,fist_f=False,zf=.026); g['hip']=(-.05*k2,legs_ground(g))
    f=panel(); put(f,'gilgamesh',-.31,g); r=p6bg()
    if m<1:
        if 'e6' not in _c: q=panel(); put(q,'enkidu',.412,e,flip=True); _c['e6']=q.b
        r=melt(r,_c['e6'],m,.55)
    return halo(r,f.b)
def lionskin(c,hip,ax,n):
    A=lambda u,v:hip+ax*u+n*v
    p=[A(.30,-.06),A(.27,-.16),A(.12,-.185),A(-.10,-.20),A(-.30,-.215),A(-.36,-.17),A(-.30,-.12),A(-.05,-.08),A(.2,-.03)]; c.plate(spline(p,60,True),.030,.04,.0)
    g=np.random.default_rng(2)
    for i in range(46): u=g.random(); v=g.random(); q=A(.24-.50*u,-.08-.10*v-.02*u); a=g.uniform(-.2,.2); c.sweep([q,q+[a*.02,-.022],q+[a*.04,-.042]],[.007,.0085,.001],.024,.7,sp=6,kk=.002)
    c.sweep([A(-.30,-.17),A(-.40,-.20),A(-.47,-.17)],[.010,.008,.007],.006,.8,sp=12); c.ell(*A(-.485,-.155),.017,.022,.018,.004)
PLX=.27
def p7(t=0,bx=-.40,bite=0,sn=0,tug=0,see=0):
    """t: time for the waves; bx: boat; sn 0..1 the snake's way to the plant and off"""
    bg=panel(); borders(bg); crescent(bg,.33,.375,.055)
    for i,(x,y) in enumerate([(.10,.40),(.56,.40),(.76,.33),(.60,.24),(-.80,.40),(-.08,.33),(.18,.25),(.83,.14)]): rosette(bg,x,y,.015+.004*(i%2))
    wl=-.075; water(bg,-.90,.90,-.440,wl,11,t,.002,.0062,.115,.0062)
    f=panel(); fish(f,-.62+.05*t,-.335,.15,False,.004,t); fish(f,-.30+.06*t,-.24,.11,False,.004,t+1); fish(f,.74-.03*t,-.17,.12,True,.004,t+2); b=halo(bg.b,f.b,5)
    rock=.030*math.sin(t*1.5); by=wl-.018+.010*math.sin(t*1.5+1)
    m=panel(); m.push(bx,by,1,rock); a=.5+.5*math.sin(t*1.25); q=dict(kind='loose',af=(58+10*a,104+8*a),ab=(24+10*a,96+6*a),tf=14,sf=2,tb=-16,sb=-22,lean=6-5*a+5*see,head=-22*see,cape=lionskin,zf=.06,zb=.056); h=fist_at(q); h2=fist_at(q,False)
    d=(h-h2)/np.hypot(*(h-h2)); up=np.array([.10,1]); up/=np.hypot(*up)
    put(m,'gilgamesh',0.0,q,.52,y=.018,pre=lambda c:staff(c,h-up*1.0,h+up*.27,.0105,.056,None)); bo=panel(); bo.push(bx,by,1,rock); boat(bo,0,0,.74,.016); b=halo(b,m.b,6); b=halo(b,bo.b,4)
    # the boat sits in the first two waves
    w=panel(); water(w,-.90,.90,-.440,wl,11,t,.002,.0062,.115,.0062); r0,r1=int((.5-wl)*S)+6,int((.5-wl)*S)+int(.034*S); xx=(np.arange(b.shape[1])/S-PW/2-bx)/.40; b[r0:r1]=np.maximum(b[r0:r1],w.b[r0:r1]+np.where(w.b[r0:r1]>0,.036*S*np.exp(-xx**8)[None],0))
    p=panel()
    if bite<=0: plant(p,PLX,-.425,.255,.004,.012*math.sin(t*1.7)+.010*tug*math.sin(t*19),0)
    if 0<sn<.985:
        L=.62; path=spline([(1.00,-.40),(.72,-.32),(.60,-.37),(.50,-.30),(.43,-.175),(.355,-.165),(.300,-.215),(.262,-.300),(.30,-.375),(.42,-.415),(.60,-.36),(.80,-.40),(1.05,-.36),(1.6,-.38)],300); l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(path,axis=0).T))]); hd=sn*(l[-1]-.02); z=np.linspace(hd-L,hd,110); pp=np.column_stack([np.interp(z,l,path[:,j]) for j in(0,1)]); pp[z<0]=path[0]+(np.array([1,-.3])*(-z[z<0])[:,None])
        dd=np.gradient(pp,axis=0); dd/=np.hypot(*dd.T)[:,None]+1e-9; pp+=np.column_stack([-dd[:,1],dd[:,0]])*(.012*np.sin(z*30-t*3)*np.linspace(1,.1,110))[:,None]
        sk=panel(); hp_=pp[-1]; dv=pp[-1]-pp[-4]; dv/=np.hypot(*dv)
        if bite>0:                                                       # flower ahead, root trailing: turned out of the ground by the pull
            m0=hp_+dv*.052; an=math.pi/2+(math.atan2(dv[1],dv[0])-math.pi/2+(2*math.pi if dv[0]<0 and dv[1]<0 else 0))*0; ang=bite*(np.clip(math.atan2(dv[1],dv[0]),-.6,.6)-.80); sk.push(*m0,1,ang); plant(sk,0,-.140,.235,.024); sk.pop()
        s_=panel(); snake(s_,pp,.0225,.016,1 if bite<=0 else 0); sk.b=halo(sk.b,s_.b,2); p.b=halo(p.b,sk.b,4)
    return halo(b,p.b,5)
def p8(u=0):
    """u: the king opening his hand towards the empty place where the title will stand"""
    if 'p8' not in _c:
        bg=panel(); borders(bg); ground(bg); wall(bg,-.24,.95,GY-.006,GY+.115,.014,.20,seed=7); wall(bg,-.95,-.215,GY-.006,GY+.205,.020,.245,seed=8); star(bg,-.79,.36,.062); _c['p8']=bg.b
    L=lambda a,b:a+(b-a)*u
    q=dict(af=(L(10,40),L(22,62)),ab=(-26,14),tf=10,sf=3,tb=-10,sb=-19,head=L(-12,0),fist_f=False,zf=.030); q['hip']=(0,legs_ground(q)); f=panel(); put(f,'gilgamesh',-.60,q,.62,y=GY+.205+.012); return halo(_c['p8'],f.b)
if __name__=='__main__':
    import sys,time
    fn=dict(p1=p1,p1b=lambda:p1(2.2,1),p2=lambda:p2(1,3.2,1),p2z=lambda:p2(1,0,0),p2a=lambda:p2(.35),p2b=lambda:p2(.65),p3=lambda:p3(0),p3b=lambda:p3(1),p4=lambda:p4(.6),p4b=lambda:p4(2.4,.2),p5=lambda:p5(1),p5a=lambda:p5(.5,0),p5c=lambda:p5(1,1,1,1),p6=lambda:p6(0,0),p6a=lambda:p6(.4,.3),p6b=lambda:p6(1,1),p6c=lambda:p6(1,.5),p7=lambda:p7(1),p7a=lambda:p7(3,-.25,0,.40,1,1),p7b=lambda:p7(3,-.25,1,.50,0,1),p7c=lambda:p7(3,-.25,1,.64,0,1),p8=lambda:p8(1),p8a=p8)
    ks=sys.argv[1].split(','); o=[]
    for k in ks: t=time.time(); b=fn[k](); print(k,round(time.time()-t,2),round(float(b.max())/S,3)); o.append(preview(finish(b),step=2))
    while len(o)%2: o.append(o[0]*0)
    cv2.imwrite('pan.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]),[1,90])
