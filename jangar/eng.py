import numpy as np, cv2, ctypes, os, pickle, hashlib
from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,pi,hypot,atan2,exp,sqrt
K=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k.so')); cf=ctypes.c_float; cv2.setNumThreads(1)
W,H,PH=1920,1080,850; SS=2
vp=lambda a:None if a is None else a.ctypes.data_as(ctypes.c_void_p)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255 if isinstance(h,str) else np.array(h,np.float32)
def mixc(a,b,u): return hx(a)*(1-u)+hx(b)*u
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def out(a,b,x): x=min(max((x-a)/(b-a),0),1); return 1-(1-x)**3
def back(a,b,x): x=min(max((x-a)/(b-a),0),1); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,u): return a+(b-a)*u
# ---- cloth: tiles of wool fibre and of silk weave
def _tiles():
    r=np.random.default_rng(4); n=1024; h=np.zeros((n,n),np.float32)
    for i in range(15000):
        x,y=r.uniform(-20,n+20,2); a=r.uniform(0,pi); l=r.uniform(10,46); c=r.normal()*.05; v=r.uniform(-1,1); p=[]
        for j in range(5): p.append((x,y)); x+=cos(a)*l/4; y+=sin(a)*l/4; a+=c*l/4
        q=np.round(np.array(p)*8).astype(np.int32); m=float(v*.55); cv2.polylines(h,[q],False,m,1,cv2.LINE_AA,3)
    b=cv2.resize(r.standard_normal((66,66)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); h=cv2.GaussianBlur(h,(0,0),.8)*1.7+b*.35
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); s=np.sin((xx+yy*2)*2*pi/8)*.5+.35*np.sin((xx-yy)*2*pi/4)+cv2.GaussianBlur(r.standard_normal((n,n)).astype(np.float32),(0,0),.7)*.6
    return h,s.astype(np.float32),b
FELT,SILK,CLOUD=_tiles()
def tile(T,h,w,ox=0,oy=0): return np.tile(np.roll(T,(-oy,-ox),(0,1)),(h//1024+1,w//1024+1))[:h,:w]
def cr(p,closed=True,n=10):     # a smooth curve through points
    p=np.asarray(p,np.float64); N=len(p); 
    if closed: i=np.repeat(np.arange(N),n); u=np.tile(np.arange(n)/n,N)
    else: i=np.repeat(np.arange(N-1),n); u=np.tile(np.arange(n)/n,N-1); i=np.r_[i,N-2]; u=np.r_[u,1.]
    g=(lambda k:p[k%N]) if closed else (lambda k:p[np.clip(k,0,N-1)]); u=u[:,None]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
    return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def limb(pts,ws,n=8):          # tapering limb with round ends
    c=cr(pts,False,n); w=np.interp(np.linspace(0,1,len(c)),np.linspace(0,1,len(ws)),ws); d=np.gradient(c,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; m=np.stack([-d[:,1],d[:,0]],1)
    e=[c[-1]+w[-1]*(cos(a)*m[-1]+sin(a)*d[-1]) for a in np.linspace(.4,pi-.4,5)]; s=[c[0]+w[0]*(-cos(a)*m[0]-sin(a)*d[0]) for a in np.linspace(.4,pi-.4,5)]
    return np.vstack([c+m*w[:,None],e,(c-m*w[:,None])[::-1],s])
def circ(x,y,r,ry=None,a0=0,a1=2*pi,n=48):
    a=np.linspace(a0,a1,n,endpoint=abs(a1-a0)<6.28); return np.stack([x+r*np.cos(a),y+(ry or r)*np.sin(a)],1)
def spiral(x,y,r,turns=1.4,a0=0,d=1,n=44):
    u=np.linspace(0,1,n); a=a0+d*u*turns*2*pi; q=r*(1-u*.86); return np.stack([x+q*np.cos(a),y+q*np.sin(a)],1)
def rotp(p,a,x=0,y=0,k=1,sx=1):
    p=np.asarray(p,float); c,s=cos(a),sin(a); return np.stack([x+k*(p[:,0]*sx*c-p[:,1]*s),y+k*(p[:,0]*sx*s+p[:,1]*c)],1)
class Cv:                       # one piece of needlework, drawn at twice its size and lit once
    def __init__(s,w,h,ox,oy,k=1.,flip=1,bg=None,seed=0):
        s.w,s.h=int(w*k),int(h*k); s.k=k; s.ox,s.oy=ox*k,oy*k; s.flip=flip; n=(s.h*SS,s.w*SS); s.H=np.zeros(n,np.float32); s.C=np.zeros(n+(3,),np.float32); s.A=np.zeros(n,np.uint8); s.G=np.zeros(n,np.float32); s.seed=seed; s.bgd=bg is not None
        if bg is not None: s.A[:]=255; s.C[:]=hx(bg); s.H[:]=tile(FELT,*n,seed*37,seed*91)*1.5; s.C*=(1+.055*tile(FELT,*n,seed*37,seed*91)+.05*cv2.resize(tile(CLOUD,n[0]//4+1,n[1]//4+1,seed*13),n[::-1]))[:,:,None]
    M=None
    def push(s,x=0,y=0,rot=0.,k=1.,sx=1.):
        o=s.M; s.st=getattr(s,'st',[]); s.st.append(o); a,b=cos(rot),sin(rot); m=np.array([[k*sx*a,-k*b,x],[k*sx*b,k*a,y],[0,0,1.]]); s.M=m if o is None else o@m; return s
    def pop(s): s.M=s.st.pop()
    def px(s,p):
        p=np.asarray(p,float)
        if s.M is not None: p=p@s.M[:2,:2].T+s.M[:2,2]
        return np.stack([(p[:,0]*s.flip*s.k+s.ox)*SS,(p[:,1]*s.k+s.oy)*SS],1)
    def roi(s,q,pad):
        a=np.floor(q.min(0)-pad).astype(int); b=np.ceil(q.max(0)+pad).astype(int); return max(a[0],0),max(a[1],0),min(b[0],s.w*SS),min(b[1],s.h*SS)
    def mask(s,ps,pad=8):
        qs=[s.px(p) for p in ps]; x0,y0,x1,y1=s.roi(np.vstack(qs),pad)
        if x1<=x0 or y1<=y0: return None
        m=np.zeros((y1-y0,x1-x0),np.uint8)
        for q in qs: cv2.fillPoly(m,[np.round((q-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4)
        return m,x0,y0,x1,y1
    def paint(s,m,x0,y0,x1,y1,c,h,r,tex,gloss,base=None,al=1.):
        sl=np.s_[y0:y1,x0:x1]; a=(m/255.*al).astype(np.float32); r*=s.k*SS; h*=s.k*SS; d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,3); u=np.clip(d/max(r,1),0,1); dome=h*np.sqrt(1-(1-u)**2)
        T=tile(FELT if tex!='silk' else SILK,y1-y0,x1-x0,x0+s.seed*31,y0); hh=dome+T*(1.35 if tex!='silk' else .34); col=hx(c)*np.ones(3,np.float32); C=col[None,None]*(1+T*(.05 if tex!='silk' else .035))[:,:,None]
        b=s.H[sl]*(.22 if base is None else 0)+(0 if base is None else base*s.k*SS); s.H[sl]=s.H[sl]*(1-a)+(b+hh)*a; s.C[sl]=s.C[sl]*(1-a[:,:,None])+C*a[:,:,None]; s.G[sl]=s.G[sl]*(1-a)+gloss*a; np.maximum(s.A[sl],(m*al).astype(np.uint8),out=s.A[sl])
    def cord(s,p,w=6,c='#e8b64a',closed=False,gloss=.5,tw=True,h=1.):
        q=s.px(p); 
        if closed: q=np.vstack([q,q[:1]])
        ww=w*s.k*SS; x0,y0,x1,y1=s.roi(q,ww+4)
        if x1<=x0 or y1<=y0: return
        m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(m,[np.round((q-[x0,y0])*16).astype(np.int32)],False,255,max(1,int(round(ww))),cv2.LINE_AA,4)
        sl=np.s_[y0:y1,x0:x1]; a=(m/255.).astype(np.float32); d=cv2.distanceTransform((m>110).astype(np.uint8),cv2.DIST_L2,3); u=np.clip(d/(ww*.5),0,1); hh=ww*.62*h*np.sqrt(1-(1-u)**2)
        s.H[sl]=s.H[sl]*(1-a)+(s.H[sl]*.5+hh)*a; s.C[sl]=s.C[sl]*(1-a[:,:,None])+hx(c)[None,None]*a[:,:,None]; s.G[sl]=s.G[sl]*(1-a)+gloss*a; np.maximum(s.A[sl],m,out=s.A[sl])
        if tw and ww>5:       # the twist of the thread
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; st=max(ww*.62,3.2); z=np.arange(st/2,L[-1],st); X,Y=np.interp(z,L,q[:,0]),np.interp(z,L,q[:,1]); X2,Y2=np.interp(z+1.5,L,q[:,0]),np.interp(z+1.5,L,q[:,1]); X1,Y1=np.interp(z-1.5,L,q[:,0]),np.interp(z-1.5,L,q[:,1])
            dx,dy=X2-X1,Y2-Y1; n=np.hypot(dx,dy)+1e-6; dx/=n; dy/=n; r=ww*.5; e=r*.55; t=np.zeros_like(m); A=np.stack([X-dy*r-dx*e-x0,Y+dx*r-dy*e-y0],1); B=np.stack([X+dy*r+dx*e-x0,Y-dx*r+dy*e-y0],1)
            cv2.polylines(t,list(np.round(np.stack([A,B],1)*16).astype(np.int32)),False,255,max(1,int(ww*.16)),cv2.LINE_AA,4); k=t/255.*a; s.C[sl]*=(1-.42*k)[:,:,None]; s.H[sl]-=k*ww*.20
    def fill(s,ps,c,cord=None,w=6,h=9,r=14,tex='felt',gloss=None,base=None,closed=True,al=1.):    # a group: cords first, cloth on top, so joints melt together
        if isinstance(ps,np.ndarray): ps=[ps]
        ps=[np.asarray(p,float) for p in ps]
        if cord is not None:
            for p in ps: s.cord(p,w,cord,closed)
        g=s.mask(ps); 
        if g: s.paint(*g,c,h,r,tex,(.35 if tex=='silk' else .05) if gloss is None else gloss,base,al)
    def tint(s,ps,c,al=.5,blur=0):     # dye, no relief
        g=s.mask(ps if isinstance(ps,list) else [ps],8+3*blur*s.k*SS); 
        if not g: return
        m,x0,y0,x1,y1=g; m=(m/255.).astype(np.float32)
        if blur: m=cv2.GaussianBlur(m,(0,0),blur*s.k*SS)
        a=(m*al*(s.A[y0:y1,x0:x1]>0))[:,:,None]; s.C[y0:y1,x0:x1]=s.C[y0:y1,x0:x1]*(1-a)+hx(c)*a
    def grad(s,c0,c1,y0,y1):
        yy=(np.arange(s.h*SS)/SS-s.oy)/s.k; u=ss(y0,y1,yy)[:,None,None].astype(np.float32); s.C*=1; l=s.C.mean(2,keepdims=True); f=l/max(float(l.mean()),1e-3); s.C=((hx(c0)*(1-u)+hx(c1)*u)*f).astype(np.float32)
    def text(s,t,size,x,y,c='#fff3da',anchor='mm',track=0,h=3.4,r=3.2,edge='#00000000',gloss=.35,rim=None,bold=0.):
        ft=font(size*s.k*SS); bw=int(round(bold*s.k*SS)); im=Image.new('L',(s.w*SS,s.h*SS)); d=ImageDraw.Draw(im); X,Y=(x*s.k+s.ox)*SS,(y*s.k+s.oy)*SS; tr=track*s.k*SS
        if track:
            w=sum(d.textlength(ch,ft)+tr for ch in t)-tr; X-=w/2 if anchor[0]=='m' else 0
            for ch in t: d.text((X,Y),ch,255,ft,anchor='l'+anchor[1],stroke_width=bw,stroke_fill=255); X+=d.textlength(ch,ft)+tr
        else: d.text((X,Y),t,255,ft,anchor=anchor,stroke_width=bw,stroke_fill=255)
        m=np.array(im); ys,xs=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0)); x0,x1,y0,y1=max(xs[0]-20,0),min(xs[-1]+20,m.shape[1]),max(ys[0]-20,0),min(ys[-1]+20,m.shape[0]); m=m[y0:y1,x0:x1].copy()
        if rim: q=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(rim[1]*s.k*SS)*2+1,)*2)); s.paint(q,x0,y0,x1,y1,rim[0],2.2,3,'felt',.05)
        s.paint(m,x0,y0,x1,y1,c,h,r,'silk',gloss); yy,xx=np.mgrid[y0:y1,x0:x1]; st=np.sin((xx*.35+yy)*2*pi/(3.4*max(s.k,.7)*1.3)); s.C[y0:y1,x0:x1]*=(1+.05*st*(m/255.))[:,:,None].astype(np.float32); return (x0/SS-s.ox)/s.k,(x1/SS-s.ox)/s.k
    def lit(s,amb=.60,key=.52):
        Hh=s.H; gx=np.zeros_like(Hh); gy=np.zeros_like(Hh); gx[:,1:-1]=(Hh[:,2:]-Hh[:,:-2])*.5; gy[1:-1]=(Hh[2:]-Hh[:-2])*.5; iv=1/np.sqrt(1+gx*gx+gy*gy); lx,ly,lz=-.50,-.62,.60; d=np.clip((-gx*lx-gy*ly+lz)*iv,0,1.6)
        q=cv2.resize(Hh,(Hh.shape[1]//4,Hh.shape[0]//4),interpolation=cv2.INTER_AREA); u=4*s.k if 0 else 4; b=cv2.GaussianBlur(q,(0,0),2.4); M=np.float32([[1,0,2.2],[0,1,2.8]]); b2=cv2.warpAffine(b,M,(q.shape[1],q.shape[0]),borderMode=cv2.BORDER_REPLICATE); b2=cv2.resize(b2,Hh.shape[::-1]); sh=np.clip((b2-Hh-1)/14,0,1)*.42
        hz=lz+1; hn=sqrt(lx*lx+ly*ly+hz*hz); sp=np.clip((-gx*lx-gy*ly+hz)*iv/hn,0,1)**18*s.G
        o=s.C*((amb+key*d*1.28)*(1-sh))[:,:,None]+(sp*.42*(1-sh))[:,:,None]; return np.clip(o,0,1)
    def done(s,R=None,shadow=True):
        o=s.lit(); a=s.A.astype(np.float32)/255; o=(o*a[:,:,None]*255); o=np.dstack([o,s.A.astype(np.float32)]); o=cv2.resize(o,(s.w,s.h),interpolation=cv2.INTER_AREA); return Spr(np.ascontiguousarray(np.clip(o+.5,0,255).astype(np.uint8)),s.ox,s.oy,s.k,R,shadow and not s.bgd)
    def flat(s): return cv2.resize((s.lit()*255).astype(np.uint8),(s.w,s.h),interpolation=cv2.INTER_AREA)
_F={}
def font(z): z=int(round(z)); _F.setdefault(z,ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'Forum.ttf'),z)); return _F[z]
class Spr:
    def __init__(s,im,ox,oy,k=1.,R=None,shadow=True):
        # trim
        if R is None and shadow:
            a=im[:,:,3]; ys,xs=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0))
            if len(ys): y0,y1,x0,x1=max(ys[0]-2,0),ys[-1]+3,max(xs[0]-2,0),xs[-1]+3; im=np.ascontiguousarray(im[y0:y1,x0:x1]); ox-=x0; oy-=y0
        s.im=im; s.ox,s.oy,s.k=ox,oy,k; s.R=None if R is None else np.ascontiguousarray(R.astype(np.float32)); s.half=None; s.sh=None
        if shadow:
            a=im[:,:,3]; p=24; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); a=cv2.resize(a,(a.shape[1]//4+1,a.shape[0]//4+1),interpolation=cv2.INTER_AREA); s.sh=np.ascontiguousarray(cv2.GaussianBlur(a,(0,0),1.9)); s.shf=(a.shape[1]/(im.shape[1]+2*p),p)
    def mip(s):
        if s.half is None: h,w=s.im.shape[:2]; s.half=Spr.__new__(Spr); q=s.half; q.im=np.ascontiguousarray(cv2.resize(s.im,(max(w//2,2),max(h//2,2)),interpolation=cv2.INTER_AREA)); q.ox,q.oy,q.k=s.ox/2,s.oy/2,s.k/2; q.R=None if s.R is None else np.ascontiguousarray(cv2.resize(s.R,(max(w//2,2),max(h//2,2)))); q.half=None; q.sh=s.sh; q.shf=(s.shf[0]*2,s.shf[1]/2) if s.sh is not None else None
        return s.half
class Fr:                       # the picture while it is being laid together
    def __init__(s,h=PH): s.im=np.zeros((H,W,3),np.uint8); s.h=h; s.cam=(960,425,1.); s.mul=np.ones(3,np.float32); s.y0=0
    def b(s,sp,x=0,y=0,k=1.,rot=0.,a=1.,d=1.,t=0.,soft=.25,sx=1.,sy=1.,sh=.40,lift=1.,mul=None,skew=0.):
        if sp is None or a<=.003 or k<=0: return
        cx,cy,z=s.cam; zz=1+(z-1)*d; X=960+(x-960-(cx-960)*d)*zz; Y=425+(y-425-(cy-425)*d)*zz; q=k*zz
        while sp.k>1.9*q and min(sp.im.shape[:2])>16: sp=sp.mip()
        g=q/sp.k; c,n=cos(rot),sin(rot); M=np.array([[g*sx*c,-g*sy*n+skew*g*c,0],[g*sx*n,g*sy*c+skew*g*n,0]]); M[0,2]=X-M[0,0]*sp.ox-M[0,1]*sp.oy; M[1,2]=Y-M[1,0]*sp.ox-M[1,1]*sp.oy
        hh,ww=sp.im.shape[:2]; s._go(sp,M,ww,hh,a,t,soft,sh,lift*zz,mul)
    def _go(s,sp,M,ww,hh,a,t,soft,sh,lift,mul):
        P=M@np.array([[0,ww,0,ww],[0,0,hh,hh],[1,1,1,1.]]); x0,x1,y0,y1=P[0].min(),P[0].max(),P[1].min(),P[1].max(); I=np.linalg.inv(np.vstack([M,[0,0,1]]))[:2]
        if x1<-30 or x0>W+30 or y1<-30 or y0>s.h+30: return
        if sp.sh is not None and sh>0:
            f,p=sp.shf; J=I.copy(); ox,oy=6*lift,9*lift; J[:,2]-=J[:,0]*ox+J[:,1]*oy; J=J*f; J[:,2]+=p*f-.5; pp=34*lift+10
            K.shad(vp(s.im),W,max(int(x0-pp),0),max(int(y0-pp),0),min(int(x1+pp)+2,W),min(int(y1+pp)+2,s.h),vp(sp.sh),sp.sh.shape[1],sp.sh.shape[0],vp(J.astype(np.float32).ravel()),cf(sh*a))
        mu=np.ones(3,np.float32) if mul is None else hx(mul).astype(np.float32)
        K.blit(vp(s.im),W,max(int(x0)-1,0),max(int(y0)-1,0),min(int(x1)+2,W),min(int(y1)+2,s.h),vp(sp.im),ww,hh,vp(I.astype(np.float32).ravel()),cf(a),vp(sp.R),cf(t),cf(soft),vp(mu))
def cached(key,fn):
    p=f'{os.path.dirname(os.path.abspath(__file__))}/cache/{hashlib.md5(key.encode()).hexdigest()[:14]}.pkl'
    if os.path.exists(p):
        try: return pickle.load(open(p,'rb'))
        except Exception: pass
    v=fn(); q=p+str(os.getpid()); pickle.dump(v,open(q,'wb'),4); os.replace(q,p); return v
