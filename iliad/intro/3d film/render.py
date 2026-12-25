import sys,ctypes,numpy as np,cv2,math,json
L=ctypes.CDLL('./r.so'); R=880.; C=2*math.pi*R; f4=ctypes.c_float
P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
cv2.setNumThreads(1)
prof=np.load('profile.npy'); L.set_profile(P(prof),len(prof))
HU=float(open('handle_u.txt').read()); AH=HU/R
def handles():
    from scipy.interpolate import CubicSpline
    pts=np.array([(215,850),(300,912),(372,962),(470,985),(575,955),(655,862),(705,720),(722,560),(708,400),(672,262),(610,150)],float) # radius, height
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; n=170; t=np.linspace(0,d[-1],n); cs=CubicSpline(d,pts); p=cs(t); tn=cs(t,1); tn/=np.linalg.norm(tn,axis=1)[:,None]
    m=40; V=[];I=[]
    for h in range(2):
        a=AH+h*math.pi; er=np.array([math.sin(a),0,math.cos(a)]); up=np.array([0,1,0]); sd=np.cross(up,er); base=len(V)
        for i in range(n):
            s=i/(n-1); w=60+34*max(0,1-s/.2)**2+70*max(0,(s-.70)/.30)**2.2; th=40+20*max(0,1-s/.10)**2+26*max(0,(s-.72)/.28)**2
            c=er*p[i,0]+up*p[i,1]; N=er*tn[i,1]-up*tn[i,0]          # in-plane normal
            for j in range(m):
                q=2*math.pi*j/m; cq,sq=math.cos(q),math.sin(q); e=2/2.6
                x=math.copysign(abs(cq)**e,cq)*th; y=math.copysign(abs(sq)**e,sq)*w
                nx=math.copysign(abs(cq)**(2-e),cq)/th; ny=math.copysign(abs(sq)**(2-e),sq)/w
                nn=N*nx+sd*ny; nn/=np.linalg.norm(nn); V.append([*(c+N*x+sd*y),*nn,s])
        for i in range(n-1):
            for j in range(m):
                a0=base+i*m+j;a1=base+i*m+(j+1)%m;b0=a0+m;b1=a1+m; I+=[[a0,a1,b0],[a1,b1,b0]]
    return np.array(V,np.float32),np.array(I,np.int32)
hv,hi=handles(); L.set_handles(P(hv),len(hv),P(hi),len(hi))
stat=np.load('static.npy') if __name__=='__main__' else None
def detail(n=2048):
    rng=np.random.default_rng(5); fy=np.fft.fftfreq(n)[:,None]*n; fx=np.fft.fftfreq(n)[None,:]*n
    def field(ax,ay,p,lo=1):
        k=np.sqrt((fx*ax)**2+(fy*ay)**2); H=1/np.maximum(k,lo)**p; H[0,0]=0
        z=np.fft.ifft2(np.fft.fft2(rng.normal(size=(n,n)))*H).real; z/=z.std(); return z
    norm=lambda z,s=.2: np.clip(.5+z*s,0,1)
    streak=norm(.75*field(6,1,1.05,8)+.45*field(1.6,1.6,.9,30)+.25*field(1,14,1.2,6),.17)
    blot=norm(field(1,1.6,1.9,3),.2); fine=norm(.8*field(1,1,.5,60)+.5*field(5,1,.9,20),.16)
    # sparse hairline crackle: borders of a jittered voronoi field
    from scipy.spatial import cKDTree
    pt=rng.uniform(0,n,(420,2)); al=np.vstack([pt+[i*n,j*n] for i in(-1,0,1) for j in(-1,0,1)])
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); wx=field(1,1,1.6,6)*7; wy=field(1,1,1.6,6)*7
    d,_=cKDTree(al).query(np.c_[(xx+wx).ravel(),(yy+wy).ravel()],k=2,workers=2); e=(d[:,1]-d[:,0]).reshape(n,n)
    crack=np.clip(1-e/1.7,0,1)*np.clip(field(1,1,1.8,3)*.8-.15,0,1); pits=(field(1,1,.2,200)>3.3)*1.0; pits=cv2.GaussianBlur(pits,(0,0),1.1)*2.2
    crack=np.clip(crack*.8+pits,0,1)
    return np.ascontiguousarray((np.dstack([streak,blot,crack,fine])*255).astype(np.uint8))
def eio(p): p=min(1,max(0,p)); return 4*p**3 if p<.5 else 1-(-2*p+2)**3/2
seg=lambda t,a,b:min(1,max(0,(t-a)/(b-a))); lerp=lambda a,b,p:a+(b-a)*p
K=[[0,-858],[2.2,-268],[4.2,0],[5.4,40],[7.0,1300],[10.4,1420],[11.9,2600],[15.6,2720],[17.2,3900],[20.6,4100],[22.4,5560],[26.6,5700],[28.2,6880],[33.0,7660],[34.4,8760],[38.6,8840],[47,9000]]
KJ=None
def keyed(T,k):
    if T<=k[0][0]: return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if T<=b: return x+(y-x)*eio((T-a)/(b-a))
    return k[-1][1]
FL=4600.
# front scale (px per unit at the picture band)
ZK=[(6,1.58),(11.5,1.62),(12.2,1.52),(16.5,1.60),(17.4,1.56),(21.8,1.63),(22.6,1.60),(24.5,1.62),(24.72,1.79),(26.4,1.74),(27.2,1.66),(28.2,1.47),(33.2,1.51),(34.6,1.58),(37.7,1.63),(39.75,2.12),(40.1,2.13)]
CK=[(24.5,-566),(24.72,-560),(27.2,-566),(37.7,-566),(39.75,-502)]
def cam(T):
    e=eio(seg(T,1.9,4.7))*(1-eio(seg(T,40.05,43.0)))
    wide_in=T<20
    sw=lerp(.300,.316,seg(T,0,4)) if wide_in else lerp(.306,.314,seg(T,42,47))
    sc=keyed(max(T,6),ZK); sc=lerp(1.60,sc,seg(T,4.7,6))
    s=math.exp(lerp(math.log(sw),math.log(sc),e))
    cy=lerp(-318,keyed(max(T,24.5),CK),e**.8); d=FL/s+880*e; pitch=math.radians(lerp(5.2,.6,e)); ox=0 if wide_in else lerp(-400,0,e)
    sx=0
    if 24.65<=T<25.2:
        q=T-24.65; k=math.exp(-q*9)*4/s; cy+=k*math.sin(q*75); sx=k*s*math.cos(q*61)
    return cy,d,pitch,ox+sx,ox/1080,s
def rot_js(T):
    k=K
    for i in range(len(k)-1):
        (a,x),(b,y)=k[i],k[i+1]
        if T<=b:
            p=(T-a)/(b-a); e=p if i==0 else p*(2-p) if i==1 else eio(p)
            return x+(y-x)*e
    return k[-1][1]
def uniforms(T):
    rot=rot_js(T); r2=rot_js(min(47,T+1/60)); r1=rot_js(max(0,T-1/60)); blur=abs(r2-r1)/2*.55
    key=keyed(T,[(0,.86),(3.5,1.0),(27.5,1.0),(28.5,1.04),(33.4,1.0),(35,.74),(39.8,.74),(41.6,1.0),(47,1.0)])*lerp(.55,1,eio(seg(T,-.4,1.6)))
    warm=keyed(T,[(0,1.0),(33.6,1.0),(35,1.10),(39.8,1.10),(41.6,1.0)])
    fl=seg(T,14.5,15.2)*(1-seg(T,16.6,17.2))*(.16+.07*math.sin(T*23)+.05*math.sin(T*37+1)+.04*math.sin(T*11))
    db=0. if 27.5<T<33.6 and 6881<=rot<=7659 else 1. # the chariot travels with the camera, so only the vase streaks
    sp=lerp(1,.6,eio(seg(T,1.9,4.7))*(1-eio(seg(T,40.05,43.0))))
    from_half=1440 if (T<4.9 or T>40.0) else 840
    return np.array([-(0-rot/R)*1.0,rot,blur,from_half,296,880,.455,key,warm,fl,.3,db,sp],np.float32)
def setup():
    global det; det=detail(); L.set_static(P(stat),stat.shape[1],stat.shape[0]); L.set_detail(P(det),2048,2048)
CLEAN=[None]
def draw(n,W=1920,H=1080):
    T=n/60; d=cv2.imread(f'dyn/{n:05d}.png'); L.set_dyn(P(d),d.shape[1],d.shape[0]); cy,dist,pt,ox,bx,s=cam(T); u=uniforms(T); o=np.empty((H,W,3),np.uint8)
    k=H/1080
    L.frame(P(o),W,H,f4(cy),f4(dist),f4(pt),f4(FL*k),f4(ox*k),f4(bx),P(u),n)
    # bloom at quarter size
    q=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(222,222,222,0)); q=cv2.GaussianBlur(q,(0,0),9*k); o=cv2.add(o,cv2.resize(q,(W,H)))
    CLEAN[0]=o if n<2510 else o.copy() # same frame without the title, for the page's clip
    if n>=2510 and H==1080:
        t=cv2.cvtColor(cv2.imread(f'ttl/{n:05d}.png',-1),cv2.COLOR_BGRA2RGBA); a=t[:,:,3]; z=o[240:840,900:1900]
        a3=cv2.merge([a,a,a]); o[240:840,900:1900]=cv2.add(cv2.multiply(t[:,:,:3],a3,scale=1/255),cv2.multiply(z,cv2.bitwise_not(a3),scale=1/255))
    return o
if __name__=='__main__':
    import time; setup(); ims=[]
    for t in sys.argv[2:]:
        n=round(float(t)*60); a=time.time(); im=draw(n); print(t,round(time.time()-a,2),'s'); cv2.imwrite(f'r{n:05d}.png',im[:,:,::-1],[1,1]); ims.append(cv2.resize(im[:,:,::-1],(960,540),interpolation=cv2.INTER_AREA))
    if len(ims)%2: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]),[1,90])
