import numpy as np, math
from sc import *
R=math.radians
def dirv(a): return np.array([math.sin(R(a)),-math.cos(R(a))])   # 0 = down, + = forward
def arc(cx,cy,r,a0,a1,n=16,ry=None): 
    t=np.linspace(R(a0),R(a1),n); return np.column_stack([cx+r*np.cos(t),cy+(ry or r)*np.sin(t)])
def curl(c,x,y,r,h,flip=1,clip=.001):
    t=np.linspace(0,2.6*math.pi,26); rr=r*(1-.72*t/t[-1]); c.ridge(np.column_stack([x+flip*rr*np.cos(t),y+rr*np.sin(t)]),r*.3,h,clip)
POSE=dict(hip=(0,.505),lean=0,tf=22,sf=6,tb=-16,sb=-30,af=(30,95),ab=(-25,20),head=0,zf=.052,zb=.052,fist_f=True,fist_b=True,footb=0,footf=0)
def limb(c,a,b,ra,rb,rm,m,off,z,kz=.55,kk=.012):
    """a tapering limb with a muscle belly off to one side"""
    a,b=np.array(a),np.array(b); d=b-a; n=np.array([-d[1],d[0]])/np.hypot(*d)
    c.sweep([a,a+d*m+n*off,b],[ra,rm,rb],z,kz,kk=kk,sp=16)
@part(3)
def wrap(c,p,n,r,z,kz,w,h=.004,bow=0,ax=None):
    u=np.linspace(-.97,.97,11); p=np.array(p,float); n=np.array(n,float)
    q=p+n*(u*r)[:,None]+((np.array(ax)*bow)*(1-u*u)[:,None] if ax is not None else 0)
    c.sweep(q,w,list(z+kz*r*np.sqrt(np.maximum(1-u*u,0))+h-w*.35),.7,kk=.002)
def soft(c,p,r,d,sp=12,clip=.001):
    q=spline(p,sp); s=np.linspace(0,1,len(q)); c.sweep(q,1.35*r*np.maximum(np.sin(s*math.pi),.02)**.7,0,-1,'carve',0,d*.62,clip)
def hand(c,p,ang,z,fist=True,s=1):
    d=dirv(ang); n=np.array([-d[1],d[0]]); p=np.array(p)
    if fist:
        q=p+d*.022*s; c.ell(*q,.027*s,.024*s,.02,z+.004)
        for i in range(4): c.groove([q+d*(.02-.0125*i)*s+n*.02*s,q+d*(.02-.0125*i)*s-n*.004*s],.0032*s,.005)
        c.sweep([q-d*.012+n*.0,q+d*.012-n*.012],.0085*s,z+.018,.5)
    else:
        # back of an open hand: a palm, four separate fingers of their own length that bend down to the clay, a thumb
        c.sweep([p-d*.012*s,p+d*.020*s,p+d*.047*s],[.0200*s,.0255*s,.0262*s],[z,z+.001,z],.50,kk=.006,sp=10)
        for i in range(4):
            o=(1.5-i)*.0133*s; L=(.050,.057,.053,.041)[i]*s; f=d+n*(.085*(1.5-i)); f=f/np.hypot(*f); k=p+d*(.046-.003*abs(i-1.3))*s+n*o
            zt=max(z-.022,-.002); c.sweep([k-d*.008*s,k,k+f*L*.45,k+f*L*.80,k+f*L],[.0060*s,.0080*s,.0074*s,.0068*s,.0052*s],[z+.002,z+.0045,z+.002,(z+zt)/2+.001,zt+.002],.85,kk=.0012)
            c.ell(*k,.0085*s,.0080*s,.0085,z+.0055,kk=.003)                                                     # knuckle
            if i<3: g=p+d*.040*s+n*(o-.0066*s); c.groove([g-d*.024*s,g-d*.010*s,g+d*.010*s],[.0012*s,.0028*s,.0034*s],.0019)               # tendons run back from between the fingers
        c.sweep([p+d*.006*s+n*.012*s,p+d*.026*s+n*.030*s,p+d*.046*s+n*.0375*s,p+d*.062*s+n*.039*s],[.0125*s,.0108*s,.0088*s,.0064*s],[z,z+.002,z-.002,max(z-.012,0)],.85,kk=.003,sp=12)
def leg(c,hip,at,as_,z,foot=0,hairy=False):
    hip=np.array(hip); knee=hip+dirv(at)*.232; ank=knee+dirv(as_)*.222
    c.ell(*(hip+dirv(at)*.02),.072,.07,.036,z)
    limb(c,hip,knee,.069,.043,.066,.45,.006,z)
    limb(c,knee,ank,.041,.0245,.0465,.32,-.012,z)
    c.ell(*(knee+np.array([.006,.0])),.031,.036,.0275,z+.006,rot=R(at),kk=.006)               # kneecap
    soft(c,[knee+dirv(at)*-.05+[.020,0],knee+[.030,.004],knee+dirv(as_)*.045+[.018,0]],.011,.005)
    soft(c,[knee+dirv(as_)*.045+[.012,0],knee+dirv(as_)*.13+[.008,0],knee+dirv(as_)*.19+[.004,0]],.012,.005); soft(c,[knee+dirv(as_)*.06+[-.022,0],knee+dirv(as_)*.13+[-.016,0]],.010,.004)
    c.sweep([knee+dirv(as_)*.04+[.004,0],knee+dirv(as_)*.17+[.002,0]],[.013,.009],z+.012,.5,kk=.012)
    soft(c,[hip+dirv(at)*.09+[.02,0],knee+dirv(at)*-.05+[.010,0]],.014,.006)
    f=R(foot); e=np.array([math.cos(f),math.sin(f)]); u=np.array([-e[1],e[0]])
    heel=ank-e*.022-u*.030; toe=ank+e*.098-u*.034
    c.sweep([ank,ank+e*.03-u*.018,toe-e*.02+u*.004,toe],[.0245,.0235,.0155,.0115],z,.6,kk=.008)
    c.sweep([ank-e*.004,heel],[.022,.0195],z,.6); c.sweep([heel+e*.004,(heel+toe)/2+u*.004,toe-e*.01],[.0175,.0145,.012],z,.6,kk=.01,sp=8)
    c.ell(*(ank-u*.002),.0125,.0125,.0205,z,kk=.004)
    for i in range(4): c.groove([toe+e*(-.028+.0)+u*(.012-.0065*i),toe+e*.01+u*(.009-.0065*i)],.0026,.004)
    return knee,ank
def arm(c,sh,a,z,fist=True,hs=1,band=True,zf=None,obj=None):
    sh=np.array(sh); el=sh+dirv(a[0])*.158; wr=el+dirv(a[1])*.142; zf=z if zf is None else zf
    s=1 if a[1]>a[0] else -1
    c.ell(*(sh+dirv(a[0])*.014),.050,.056,.031,z,rot=R(a[0]),kk=.02)
    zz=[z,(z+zf)/2,zf]
    d=el-sh; n=np.array([-d[1],d[0]])/np.hypot(*d)
    c.sweep([sh,sh+d*.48+n*.006*s,el],[.044,.043,.030],[z,z,(z+zf)/2],.72,sp=14)
    d2=wr-el; n2=np.array([-d2[1],d2[0]])/np.hypot(*d2)
    c.sweep([el,el+d2*.3-n2*.005*s,wr],[.031,.037,.0195],[(z+zf)/2,zf,zf],.72,sp=14)
    soft(c,[sh+dirv(a[0])*.045-n*.036,sh+dirv(a[0])*.078,sh+dirv(a[0])*.045+n*.036],.011,.006)
    soft(c,[sh+d*.42-n*.016*s,sh+d*.65-n*.012*s,el-d*.06-n*.004*s],.011,.006)
    soft(c,[el+d2*.10+n2*.010,el+d2*.4+n2*.006,el+d2*.74+n2*.002],.010,.005)
    hand(c,wr,a[1],zf,fist,hs)
    if band:
        for q in(.78,.90): wrap(c,el+d2*q,n2,.0245,zf,.72,.0068,.005)
        wrap(c,sh+d*.70,n,.0405,z,.72,.0085,.005)
    return el,wr
def torso(c,hip,ch,ne,lean,hairy=False):
    hip,ch,ne=map(np.array,(hip,ch,ne)); ax=(ch-hip)/np.hypot(*(ch-hip)); n=np.array([ax[1],-ax[0]])   # n: forward
    A=lambda u,v: hip+ax*u+n*v
    c.sweep([A(.0,0),A(.085,0),A(.17,0),A(.235,0)],[.088,.076,.094,.102],.004,.42,sp=14)
    c.sweep([A(.268,-.095),A(.285,0),A(.268,.095)],[.052,.06,.052],.010,.45,sp=10)                      # shoulder girdle
    for s in(-1,1): c.sweep([A(.15,s*.062),A(.225,s*.088)],[.034,.046],.012,.42,kk=.015)                      # lats
    for s in(-1,1):
        c.ell(*A(.222,s*.050),.060,.044,.027,.032,rot=math.atan2(ax[1],ax[0])-math.pi/2+s*.18,kk=.007)                    # pecs
        for i in range(3): c.ell(*A(.150-.034*i,s*.0195),.019,.0165,.013,.034,kk=.004)                       # belly
        for i in range(3): soft(c,[A(.168-.024*i,s*.050),A(.156-.024*i,s*.072),A(.150-.024*i,s*.092)],.010,.006)
        c.ell(*A(.212,s*.062),.0065,.0065,.007,0,mode='add',depth=.005,clip=.001)
        soft(c,[A(.05,s*.070),A(.02,s*.056),A(.0,s*.030)],.012,.006)
    soft(c,[A(.275,0),A(.23,0),A(.18,0)],.013,.009); soft(c,[A(.19,0),A(.1,0),A(.01,0)],.010,.007); [soft(c,[A(.180+.004,s*.012),A(.176,s*.055),A(.205,s*.098)],.012,.007) for s in(-1,1)]
    c.ell(*A(.040,0),.0065,.008,.0,0,mode='carve',depth=.010,clip=.001)
    c.sweep([ne-ax*.05,ne+ax*.03],[.047,.040],.018,.5,kk=.015)
    for s in(-1,1):
        c.sweep([ne+ax*.01+n*s*.012,A(.300,s*.052),A(.292,s*.100)],[.036,.030,.026],.010,.5,kk=.02,sp=10)      # trapezius
        c.sweep([A(.284,s*.014),A(.290,s*.05),A(.294,s*.092)],[.008,.0085,.004],.0,-1,'add',0,.006,.001,10)      # collarbone
        soft(c,[ne+ax*.03+n*(s*.02+.004),ne-ax*.045+n*(s*.006)],.010,.005,8)
    return A
from newhead import head
def tufts(c,pts,l=.03,r=.0075,h=.007,ang=0,seed=1,clip=.004,spread=22):
    g=np.random.default_rng(seed)
    for (x,y) in pts:
        a=R(ang+g.uniform(-spread,spread)); d=np.array([math.sin(a),-math.cos(a)]); p=np.array([x,y]); q=spline([p,p+d*l*.5+[.004,0],p+d*l],7)
        c.stroke(q+[r*.15,0],[r*.55,r*.80,r*.12],4,only=c.base); c.sweep(q,[r*.7,r*1.05,r*.12],0,-1,'add',0,h*1.15,clip); c.sweep(q+[r*.95,-r*.3],[r*.3,r*.5,r*.1],0,-1,'carve',0,h*.5,clip)
@part(1)
def kilt(c,A,hem,z=.036,king=True,sway=0,seed=2):
    """wrapped kilt from the belt to the hem; hem=(backx,backy,frontx,fronty)"""
    bx,by,fx,fy=hem
    wl,wr=A(.055,-.082),A(.055,.082); mid=((bx+fx)/2,min(by,fy)-.012)
    poly=np.vstack([wl,wr,spline([wr,(wr[0]*.45+fx*.55+.012,(wr[1]+fy)/2),(fx,fy)],10),spline([(fx,fy),mid,(bx,by)],14),spline([(bx,by),(wl[0]*.45+bx*.55-.014,(wl[1]+by)/2),wl],10)])
    c.plate(poly,.030,.05,z,kk=.03)
    top=np.array([wl+(wr-wl)*u for u in np.linspace(0,1,40)]); bot=np.vstack([spline([(bx,by),mid,(fx,fy)],39)])[:40]; bot=np.array([[np.interp(u,np.linspace(0,1,len(bot)),bot[:,j]) for j in(0,1)] for u in np.linspace(0,1,40)])
    G=lambda u,v:np.array([np.interp(u,np.linspace(0,1,40),top[:,j])*(1-v)+np.interp(u,np.linspace(0,1,40),bot[:,j])*v for j in(0,1)])
    if king:
        n=17
        for i in range(n):                                                                           # falling folds
            u=(i+.5)/n; p=[G(u,.1),G(u+.01*math.sin(i),.5),G(u,.80)]; c.ridge(p,[.007,.0095,.0095],.0055,.004,sp=12); c.groove(np.array(p)+[.0075,0],.0035,.006,.004,sp=12)
        c.L=c.base+8
        for v in(.80,.875): c.sweep([G(u,v) for u in np.linspace(.01,.99,24)],.0072,z+.026,.8,kk=.002)
        for i in range(14): c.ell(*G((i+.5)/14,.838),.0068,.0068,.010,z+.026,kk=.002)
        c.L=c.base+1; m=30
        for i in range(m):                                                                           # fringe
            u=(i+.5)/m; p=[G(u,.885),G(u,.99)+[.003*math.sin(i*2.1),-.006*(i%2)]]; c.sweep(p,[.0068,.0088],z+.016,.8,kk=.002); c.groove(p,.002,.005,.004)
        # wrapped edge with its own fringe, falling diagonally
        e=[G(.60,.0),G(.52,.35),G(.40,.88)]; c.sweep(e,.0085,z+.032,.8,kk=.002,sp=16,lab=c.base+8)
        E=spline(e,22)
        for q in E[2:]: c.sweep([q+[-.004,0],q+[-.030,-.010]],[.0055,.0065],z+.024,.8,kk=.002)
    else:
        g=np.random.default_rng(seed)
        for r in range(6):
            for i in range(13):
                u=(i-.35+.5*(r%2))/12.2; p0=(lambda q0,q1,q:q0+(q1-q0)*q)(G(0,.04+.155*r),G(1,.04+.155*r),u); l=.050+.018*g.random()+.01*(r==5); a=g.uniform(-.15,.15)
                l*=1.18; q=spline([p0,p0+[a*l*.4+.004,-l*.55],p0+[a*l,-l]],9); c.sweep(q,[.013,.0165,.003],z+.022+.0014*r,.75,kk=.003); c.groove(q,.0028,.008,.004); c.groove(q+[.006,0],.002,.006,.004)
    # belt
    axb=A(1,0)-A(0,0); nb=A(0,1)-A(0,0)
    for o,r in((.054,.0115),(.086,.0115)): wrap(c,A(o,0),nb,.090,z-.012,.42,r,.010,-.007,axb)
    wrap(c,A(.070,0),nb,.088,z-.012,.42,.012,.004,-.007,axb)
    if king:
        c.L=c.base+3
        for i in range(9): c.ell(*A(.070-.007*(1-((i-4)/4.4)**2),(i-4)*.0195),.0072,.0072,.012,z-.004+.42*.088*math.sqrt(1-((i-4)/4.6)**2),kk=.002)
        p=A(.05,.045); 
        for o in(-.010,.0,.010): c.sweep([p+[o,0],p+[o*1.3+.006,-.10]],[.0058,.0072],z+.034,.8,kk=.002,sp=8)
        c.ell(*(p+[.006,-.108]),.018,.012,.018,z+.032,kk=.003)
@part(3)
def necklace(c,A,y=.262,n=15,w=.082,dip=.045,z=.066,r=.0082):
    for i in range(n): u=i/(n-1)*2-1; c.ell(*A(y-dip*(1-u*u),u*w),r,r*1.1,.012,z,kk=.002)
def _who(f):
    def g(c,kind,pose=None,*a,**k):
        o=(c.L,c.base,c.K,c.N,c.cnt); c.cnt={}; c.K=0; c.N=0; kd=(pose or {}).get('kind',kind); c.base=20 if kind=='enkidu' else 30 if kd=='worker' else 10; c.L=c.base
        try: return f(c,kind,pose,*a,**k)
        finally: c.L,c.base,c.K,c.N,c.cnt=o
    return g
@_who
def figure(c,kind,pose=None,tufty=None):
    p=dict(POSE); p.update(pose or {})
    hip=np.array(p['hip'],float); ln=R(p['lean']); ax=np.array([math.sin(ln),math.cos(ln)]); n=np.array([ax[1],-ax[0]])
    ch=hip+ax*.27; ne=hip+ax*.335+n*.004
    k=p.get('kind',kind); hairy=kind=='enkidu'; c.gz=p.get('gaze',(0,0))
    if p.get('cape'): p['cape'](c,hip,ax,n)
    if p.get('ab_behind'): arm(c,hip+ax*.268-n*.118,p['ab'],.004,p['fist_b'],band=not hairy)
    kb,_=leg(c,hip+[-.034,-.015],p['tb'],p['sb'],.002,p['footb'])
    kf,_=leg(c,hip+[.034,-.015],p['tf'],p['sf'],.014,p['footf'])
    if hairy:
        g=np.random.default_rng(4)
        for (h,a,s) in((hip+[-.034,-.015],p['tb'],p['sb']),(hip+[.034,-.015],p['tf'],p['sf'])):
            K=h+dirv(a)*.232
            tufts(c,[K+dirv(s)*(.02+.026*i)+[(j-1.0)*.022+.008*(i%2)-.004,0] for i in range(7) for j in range(3)],.030,.0068,.0062,0,3)
            tufts(c,[h+dirv(a)*(.12+.026*i)+[(j-1.5)*.026+.01*(i%2),0] for i in range(4) for j in range(4)],.030,.0072,.0062,0,7)
    A=torso(c,hip,ch,ne,p['lean'],hairy)
    if hairy: tufts(c,[A(.250-.030*i,(j-3.5)*.024*(1-.05*i)+.011*(i%2)) for i in range(8) for j in range(8)],.034,.0088,.0052,0,9)
    hem=p.get('hem') or (min(kb[0]-.052,hip[0]-.10),min(hip[1]-.175,kb[1]+.045+max(0,-p['tb'])*.0004),max(kf[0]+.050,hip[0]+.10),kf[1]+.055)
    kilt(c,A,hem,king=not hairy)
    if not hairy: necklace(c,A); necklace(c,A,.250,19,.090,.062,.064,.0062)
    hd=lambda: head(c,ne,{'gilgamesh':'king','enkidu':'wild'}.get(k,k),p['head'],lid=p.get('lid',0))
    front=lambda: None if p.get('skip_f') else arm(c,hip+ax*.268+n*.118,p['af'],.030,p['fist_f'],band=not hairy,zf=p['zf'])
    back=lambda: arm(c,hip+ax*.268-n*.118,p['ab'],.030,p['fist_b'],band=not hairy,zf=p['zb'])
    if p.get('head_last'): 
        if not p.get('ab_behind'): back()
        front(); hd()
    else:
        if not p.get('ab_behind'): back()
        hd(); front()
    if hairy:
        for sh,a,v in((hip+ax*.268+n*.118,p['af'],1),(hip+ax*.268-n*.118,p['ab'],0)):
            if (v and not p.get('skip_f')) or (not v and not p.get('ab_behind')):
                e=sh+dirv(a[0])*.158; w=dirv(a[1])
                tufts(c,[e+w*(.02+.022*i)+np.array([-w[1],w[0]])*((j-.5)*.024+.006*(i%2)) for i in range(5) for j in range(2)],.034,.0060,.0034,a[1],5,spread=9)
    return A
@_who
def front_arm(c,kind,pose):
    p=dict(POSE); p.update(pose); hip=np.array(p['hip'],float); ln=R(p['lean']); ax=np.array([math.sin(ln),math.cos(ln)]); n=np.array([ax[1],-ax[0]]); hairy=kind=='enkidu'
    sh=hip+ax*.268+n*.118; arm(c,sh,p['af'],.030,p['fist_f'],band=not hairy,zf=p['zf'])
    if hairy:
        a=p['af']; e=sh+dirv(a[0])*.158; w=dirv(a[1]); tufts(c,[e+w*(.02+.022*i)+np.array([-w[1],w[0]])*((j-.5)*.024+.006*(i%2)) for i in range(5) for j in range(2)],.034,.0060,.0034,a[1],5,spread=9)
def legs_ground(p):
    """hip height that puts the lowest foot or knee on the ground"""
    lo=0
    for th,sh in((p['tf'],p['sf']),(p['tb'],p['sb'])): k=math.cos(R(th))*.232; lo=max(lo,k+.034,k+math.cos(R(sh))*.222+.044)
    return .015+lo
if __name__=='__main__':
    import time
    S=1250; t=time.time(); c=Canvas(1900,1360,S,0,1310); 
    c.push(.40,0,1); figure(c,'gilgamesh',dict(af=(35,120),ab=(-30,12))); c.pop()
    c.push(1.10,0,1,0,True); figure(c,'enkidu',dict(af=(30,95),ab=(-28,10))); c.pop()
    print('t',time.time()-t, 'max',c.b.max()/S)
    b=c.b; g=np.random.default_rng(1); b=cv2.GaussianBlur(b,(0,0),1.1)
    cv2.imwrite('fig.jpg',preview(b),[1,93])
