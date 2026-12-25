import ctypes as ct, numpy as np, cv2, math
_l=ct.CDLL('/home/claude/g/sculpt.so'); F=ct.c_float; fp=ct.POINTER(ct.c_float); u8p=ct.POINTER(ct.c_uint8); _u=lambda a:a.ctypes.data_as(u8p); u16p=ct.POINTER(ct.c_uint16); _w=lambda a:a.ctypes.data_as(u16p); import zlib,os
_p=lambda a:a.ctypes.data_as(fp)
MODE=dict(max=0,smax=1,carve=2,add=3,tint=4)
class Rel(np.ndarray):
    """a relief that remembers what each spot is made of (.ids)"""
def rel(b,ids): b=np.asarray(b).view(Rel); b.ids=ids; return b
def raw(b): q=getattr(b,'ids',None); return q if q is not None else np.zeros(b.shape,np.uint16)
def ids(b): return (raw(b)&255).astype(np.uint8)
_tx=[None]; KS=[1.]                                                       # how much closer than the wide shots
def closeness(k): KS[0]=k; _l.texscale(F(k))
def wear_texture(a): _tx[0]=np.ascontiguousarray(a,np.uint8); _l.texset(_u(_tx[0]))
if os.path.exists('/home/claude/g/work/wn.npy'): wear_texture(np.load('/home/claude/g/work/wn.npy'))
def part(n,base=None):
    """everything carved inside the wrapped function belongs to part n (n>=40: a thing, below: part of the present person)"""
    def deco(f):
        def g(c,*a,**k):
            o=(c.L,c.K,c.N); c.L=n if n>=40 else c.base+n; j=c.cnt.get(f.__name__,0); c.cnt[f.__name__]=j+1; c.K=zlib.crc32(f'{c.base}{f.__name__}{j}'.encode()); c.N=0
            try: return f(c,*a,**k)
            finally: c.L,c.K,c.N=o
        g.__doc__=f.__doc__; g.__wrapped__=f; return g
    return deco
def spline(p,n=40,closed=False):
    p=np.asarray(p,float)
    q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
    m=len(p) if closed else len(p)-1; out=[]
    k=max(2,n//m)
    for i in range(m):
        a,b,c,d=q[i:i+4]; t=np.linspace(0,1,k,endpoint=False)[:,None]
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    r=np.vstack(out)
    return r if closed else np.vstack([r,p[-1:]])
class Canvas:
    """relief buffer; local units -> px through a stack of similarity transforms"""
    def __init__(s,w,h,S,ox=0,oy=None):
        s.w,s.h=int(w),int(h); s.b=rel(np.zeros((s.h,s.w),np.float32),np.zeros((s.h,s.w),np.uint16)); s.L=0; s.base=10; s.K=0; s.N=0; s.cnt={}; oy=h if oy is None else oy
        s.M=np.array([[S,0,ox],[0,-S,oy]],float); s.stack=[]
    def push(s,x=0,y=0,sc=1,rot=0,flip=False):
        s.stack.append(s.M.copy()); c,d=math.cos(rot),math.sin(rot); f=-1 if flip else 1
        A=np.array([[sc*c*f,-sc*d*f if 0 else -sc*d,x],[sc*d*f,sc*c,y],[0,0,1]]) if not flip else np.array([[-sc*c,sc*d,x],[sc*d,sc*c,y],[0,0,1]])
        s.M=s.M@A
    def pop(s): s.M=s.stack.pop()
    @property
    def k(s): return math.sqrt(abs(np.linalg.det(s.M[:,:2])))
    def P(s,p): p=np.asarray(p,float).reshape(-1,2); return p@s.M[:,:2].T+s.M[:,2]
    def _seed(s): s.N+=1; h=(s.K*2654435761+s.N*40503*7919)&0xffffffff; _l.seed(h&2047,(h>>13)&2047)
    def _arr(s,p,r,z):
        q=s.P(p); n=len(q); k=s.k
        def ex(v): 
            v=np.atleast_1d(np.asarray(v,float))
            return v if len(v)==n else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(v)),v)
        return np.ascontiguousarray(np.column_stack([q,ex(r)*k,ex(z)*k]).astype(np.float32))
    def sweep(s,p,r,z=0,kz=.5,mode='smax',kk=.012,depth=0,clip=-1,sp=0,lab=None,only=-1):
        if sp: p=spline(p,sp)
        s._seed(); a=s._arr(p,r,z); _l.sweep(_p(s.b),s.w,s.h,_p(a),len(a),F(kz),MODE[mode],F(max(kk*s.k,.01)),F(depth*s.k),F(clip*s.k if clip>0 else clip),_w(s.b.ids),s.L if lab is None else lab,only)
    def ell(s,x,y,rx,ry,h,z=0,rot=0,mode='smax',kk=.012,depth=0,clip=-1,pw=.5,lab=None,only=-1):
        c=s.P([(x,y)])[0]; k=s.k; m=s.M[:,:2]/k; e=m@np.array([math.cos(rot),math.sin(rot)]); ro=math.atan2(e[1],e[0])
        s._seed(); _l.ell(_p(s.b),s.w,s.h,F(c[0]),F(c[1]),F(rx*k),F(ry*k),F(ro),F(z*k),F(h*k),MODE[mode],F(max(kk*k,.01)),F(depth*k),F(clip*k if clip>0 else clip),F(pw),_w(s.b.ids),s.L if lab is None else lab,only)
    def tint(s,x,y,rx,ry,lab,rot=0,only=-1): s.ell(x,y,rx,ry,0,0,rot,'tint',lab=lab if lab>=40 else s.base+lab,only=only)
    def stroke(s,p,r,lab,sp=0,only=-1): s.sweep(p,r,0,.5,'tint',0,sp=sp,lab=lab if lab>=40 else s.base+lab,only=only)
    def groove(s,p,r,depth,clip=.001,sp=0,soft=True): s.sweep(p,r,0,-1 if soft else 1,'carve',0,depth,clip,sp)
    def ridge(s,p,r,h,clip=.001,sp=0,soft=False): s.sweep(p,r,0,-1 if soft else 1,'add',0,h,clip,sp)
    def mask(s,poly,holes=()):
        m=np.zeros((s.h,s.w),np.uint8); 
        polys=poly if isinstance(poly,list) and np.ndim(poly[0])==2 else [poly]
        cv2.fillPoly(m,[np.round(s.P(q)*16).astype(np.int32) for q in polys],255,cv2.LINE_AA,4)
        for q in holes: cv2.fillPoly(m,[np.round(s.P(q)*16).astype(np.int32)],0,cv2.LINE_AA,4)
        return m
    def plate(s,poly,h,edge,z=0,mode='smax',kk=.01,depth=0,clip=-1,m=None,blur=1.0,pw=.5,lab=None,only=-1):
        if m is None: m=s.mask(poly)
        ys,xs=np.where(m>127); 
        if len(ys)==0: return
        y0,y1,x0,x1=max(ys.min()-3,0),ys.max()+4,max(xs.min()-3,0),xs.max()+4
        mm=(m[y0:y1,x0:x1]>127).astype(np.uint8); d=cv2.distanceTransform(mm,cv2.DIST_L2,5)
        u=np.clip(d/(edge*s.k),0,1); g=(1-(1-u)**2)**pw
        if blur: g=cv2.GaussianBlur(g,(0,0),blur)
        f=np.where(mm>0,(z+h*g)*s.k if mode in('max','smax') else g,-1e9).astype(np.float32)
        sub=np.ascontiguousarray(np.asarray(s.b)[y0:y1,x0:x1]); si=np.ascontiguousarray(s.b.ids[y0:y1,x0:x1]); s._seed(); o_=s.P(np.asarray(poly)[:1])[0] if poly is not None else (x0,y0); _l.field(_p(sub),_p(np.ascontiguousarray(f)),f.shape[1],f.shape[0],F(o_[0]-x0),F(o_[1]-y0),MODE[mode],F(max(kk*s.k,.01)),F(depth*s.k),F(clip*s.k if clip>0 else clip),_w(si),s.L if lab is None else lab,only); s.b[y0:y1,x0:x1]=sub; s.b.ids[y0:y1,x0:x1]=si
def finish(b,s=5.0,sig=1.15,keep=11,I=None):
    """soften a carved panel the way wet clay does: outer walls slope, fine lines (up to `keep` px deep) stay crisp"""
    b=np.array(b,np.float32,order='C'); q=b-keep*KS[0]
    if I is None: _l.drape(_p(q),b.shape[1],b.shape[0],F(s))
    else: J=np.array(I,np.uint16,order='C'); _l.drapeid(_p(q),_w(J),b.shape[1],b.shape[0],F(s)); np.copyto(I,J,where=(q>b+.8*KS[0])&((J&255)>=10))
    b0=b; b=np.maximum(b,q); Kk=KS[0]; k=np.ones((2*int(4*Kk)+1,)*2,np.uint8)
    w=np.clip((cv2.dilate(b,k)-cv2.erode(b,k)-24*Kk)/(14*Kk),0,1); w=cv2.blur(w,(2*int(3*Kk)+1,)*2); r=cv2.GaussianBlur(b,(0,0),sig*Kk**.75)*(1-w)+cv2.GaussianBlur(b,(0,0),2.7*Kk**.85)*w      # tall edges get an extra smoothing
    if I is not None and Kk>1.5:      # seen from close by, a low flank keeps its own colour right down to the ground
        q=b0-2*Kk; J=np.array(I,np.uint16,order='C'); _l.drapeid(_p(q),_w(J),b.shape[1],b.shape[0],F(s)); np.copyto(I,J,where=(q>b0+.8*Kk)&((J&255)>=10)&(r>b0+Kk))
    return r
def ao(b,rad=(4,12,36,90),st=(.9,1,.9,.7)):
    """cavity darkening from how far each point lies under its surroundings"""
    o=np.ones_like(b)
    for r,k in zip(rad,st):
        f=max(1,int(r/4)); q=cv2.resize(b,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA) if f>1 else b
        q=cv2.GaussianBlur(q,(0,0),r/f); q=cv2.resize(q,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_LINEAR) if f>1 else q
        o*=1/(1+k*np.maximum(q-b,0)/r*1.6)
    return o.astype(np.float32)
def preview(b,sun=(-1,-.75,.62),step=1,tint=(196,168,132)):
    a=ao(b); b=np.ascontiguousarray(b); h,w=b.shape; ow,oh=w//step,h//step; out=np.empty((oh,ow),np.float32)
    _l.preview(_p(b),_p(a),w,h,F(sun[0]),F(sun[1]),F(sun[2]),_p(out),step,ow,oh)
    v=np.clip(out,0,1.25)[...,None]*np.array(tint[::-1])*.92
    return np.clip(v,0,255).astype(np.uint8)
