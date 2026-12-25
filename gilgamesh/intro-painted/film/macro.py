"""close-ups: one window of one panel, carved again at a finer scale, with its own camera and a shallow focus.
   CLAY_K must be set before this is imported (macro shots run in their own process)"""
import os,time; os.environ.setdefault('CLAY_K','3')
from scenes import *
from scenes import _c
import sc; sc.closeness(K)
import paintlib as pl; from paintlib import *
from paintlib import _T,_N
from sc import _p,_l,_u,_w
import film as FM; REST_=FM.REST
from film import eio,eo,seg,SW,smooth,keys,C,light,GOUT,T_IN,T_OUT,T_END,g_enk,M_,_r,params_common
B0=1400; W0=round(PW*B0)
def up(a,w,interp=cv2.INTER_CUBIC):
    """a piece of one of the wide maps (panel pixels), enlarged to the window w=(x0,y0,x1,y1 in fine pixels)"""
    h_,w_=int(round(w[3]-w[1])),int(round(w[2]-w[0])); M=np.array([[1/K,0,w[0]/K+(.5/K-.5)],[0,1/K,w[1]/K+(.5/K-.5)]],np.float32); return cv2.warpAffine(a,M,(w_,h_),flags=interp|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
class Close:
    def __init__(s,k,x0,y0,x1,y1):
        window(x0,y0,x1,y1); s.k=k; s.w=list(WIN); w=s.w; s.W,s.h=w[2]-w[0],w[3]-w[1]; s.W-=s.W%2; s.h-=s.h%2; WIN[2],WIN[3]=w[0]+s.W,w[1]+s.h; w[2:]=WIN[2:]
        L=lambda n:np.load(f'work/{n}.npy',mmap_mode='r'); X=int(round((k*PW-PW/2-X0)*B0)); X-=X%2; r0=int(round((YT-.5)*B0)); s.X,s.r0=X,r0
        pad=3; bx0,bx1=max(int(w[0]/K)-pad,0),min(int(w[2]/K)+pad+1,W0); by0,by1=max(int(w[1]/K)-pad,0),min(int(w[3]/K)+pad+1,B0); s.b0=(bx0,by0,bx1,by1); ww=[w[0]-bx0*K,w[1]-by0*K,w[2]-bx0*K,w[3]-by0*K]; s.ww=ww
        cut=lambda a,y=0,x=0:np.array(a[y+by0:y+by1,x+bx0:x+bx1]); u=lambda a,i=cv2.INTER_CUBIC:up(a,ww_int(ww),i)
        def ww_int(q): return [q[0],q[1],q[0]+s.W,q[1]+s.h]
        s.u=u; s.cut=cut
        tex=cut(L('tex'),r0-int((YT-.56)*B0),X); g=np.random.default_rng(3); fine=fbm(s.h,s.W,9*K,31,3,.6)*.22*K+fbm(s.h,s.W,3.2,32,2,.6)*.16*K**.5
        s.tex=u(tex)*K+fine; h2=L('alb'); a=h2[(r0+by0)//2:(r0+by1)//2+1,(X+bx0)//2:(X+bx1)//2+1]; a=np.repeat(np.repeat(a,2,0),2,1)[:by1-by0,:bx1-bx0]; s.clay=np.ascontiguousarray(np.clip(u(np.ascontiguousarray(a))*(1+.05*fbm(s.h,s.W,5*K,33,3,.7)[...,None]*.5),0,255).astype(np.uint8)[::2,::2])
        we=L('wet')[(r0+by0)//2:(r0+by1)//2+1,(X+bx0)//2:(X+bx1)//2+1]; s.wet=cv2.resize(np.array(we),(s.W//2,s.h//2),interpolation=cv2.INTER_LINEAR)
        s.bw=np.ones(s.h,np.float32); y=np.arange(s.h)+w[1]; d=np.minimum(y,S-1-y)/K; q=np.clip((d+7)/14,0,1); s.bw=np.ascontiguousarray((q*q*(3-2*q)).astype(np.float32))
        # wear, flakes and tone, sharpened to the new scale
        nw,nf,nv,fl=noises(k); l,cx,cy=s.cells(k); H=lambda n:cut(n).astype(np.float32); at=lambda n:n[np.clip(cy,0,B0-1),np.clip(cx,0,W0-1)].astype(np.float32)[l]
        lo_=cv2.GaussianBlur(nw,(0,0),7); f=fbm(s.h,s.W,14*K,41,4,.62); s.nw=np.clip(u(cut(lo_).astype(np.float32))+(at(nw)-at(lo_))+f*9,0,255).astype(np.uint8); s.nf=np.clip(at(nf)+fbm(s.h,s.W,6*K,42,2)*2,0,255).astype(np.uint8); s.nv=np.clip(u(H(nv))+fbm(s.h,s.W,3*K,43,3,.7)*8,0,255).astype(np.uint8)
        s.fl=fl; s.T=s.signs(k); s.tiles=FM_tiles(); s.memo=None; s.chips=None; s.AO=np.empty((s.h//2,s.W//2),np.uint8); s.alb=np.empty((s.h,s.W,3),np.uint8); s.ink=np.zeros((s.h,s.W),np.uint8); s.H=None; s.tag=None
    def cells(s,k):
        """the same flakes as in the wide shots, with crisp edges"""
        h,w,d=B0,W0,15; r=np.random.default_rng(300+k); n=int(h*w/(d*d)); yy=r.integers(0,h,n); xx=r.integers(0,w,n); z=np.ones((h,w),np.uint8); z[yy,xx]=0; _,l0=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
        x=((xx+.5)*K-s.w[0]).astype(int); y=((yy+.5)*K-s.w[1]).astype(int); m=int(60*K); g=(x>-m)&(x<s.W+m)&(y>-m)&(y<s.h+m); x,y,xx,yy=x[g],y[g],xx[g],yy[g]; Z=np.ones((s.h+2*m,s.W+2*m),np.uint8); Z[y+m,x+m]=0; _,l=cv2.distanceTransformWithLabels(Z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros(l.max()+1,int); t[l[y+m,x+m]]=np.arange(len(x)); return t[l[m:m+s.h,m:m+s.W]],xx,yy
    def signs(s,k):
        """the writing drawn again at this scale, sign for sign where it stands in the wide shots"""
        P=int(PITCH*B0); q='/home/claude/g/work/cun.ttf'; fo=ImageFont.truetype(q,int(FS_*B0)); fh=ImageFont.truetype(q,int(FS_*B0)*K); r=np.random.default_rng(70+k); im=Image.new('L',(s.W,s.h),0); d=ImageDraw.Draw(im); y=int(.066*B0); seq=(AX if k==6 else A1+A7); i=(k*3)%len(seq); ru=np.zeros((s.h,s.W),np.uint8)
        while y+P<int(.905*B0):
            x=-int(r.integers(0,90))
            while x<W0:
                w=seq[i%len(seq)]; i+=1
                for ch in w:
                    X_,Y_=x*K-s.w[0],(y+int(P*.50))*K-s.w[1]
                    if -400*K<X_<s.W+100*K and -200*K<Y_<s.h+200*K: d.text((X_,Y_),ch,font=fh,fill=255,anchor='lm')
                    x+=int(fo.getlength(ch)*1.02)
                x+=int(.030*B0)
            y+=P; cv2.line(ru,(0,int((y+.5)*K-s.w[1])),(s.W,int((y+.5)*K-s.w[1])),255,int(round(3*K)),cv2.LINE_AA)
        a=np.array(im); D=cv2.distanceTransform((a>110).astype(np.uint8),cv2.DIST_L2,5)/(5.5*K); D=np.clip(D,0,1); D=1-(1-D)**1.6; D=cv2.GaussianBlur(D.astype(np.float32),(0,0),1.1); st=still(k); g=s.u(cv2.dilate((s.cut(st)>45).astype(np.uint8)*255,np.ones((5,5),np.uint8)),cv2.INTER_LINEAR)>40; gr=s.u(s.cut(st),cv2.INTER_LINEAR)>12
        return np.maximum(np.where(g,D*255,0),np.where(gr,cv2.GaussianBlur(ru,(0,0),1.2)*.5,0)).astype(np.uint8)
    def set(s,b,gone=None,wear=1.,tag=None):
        if tag is not None and tag==s.tag: return
        gone=ALL*0 if gone is None else gone; I=np.array(raw(b),np.uint16,order='C'); b=finish(b,I=I); n9=2*int(4*K)+1; near=cv2.blur(cv2.dilate(((I&255)>0).astype(np.uint8)*255,np.ones((n9,n9),np.uint8)),(2*int(3*K)+1,)*2); T=np.ascontiguousarray(cv2.multiply(s.T,255-near,scale=1/255.)); b=(b-T.astype(np.float32)/255*6.5*K).astype(np.float32)
        lo=(cv2.GaussianBlur(b,(0,0),4.2*K)-cv2.GaussianBlur(b,(0,0),.8*K))/K; lo=lo.astype(np.float32); th=np.zeros(b.shape,np.float32); p8=lambda a:ct.cast(a.ctypes.data,u8p_)
        _l.paint(_p(b),_p(lo),_w(I),_u(T),_u(s.nw),_u(s.nf),_u(s.nv),s.W,s.h,0,s.W,_p(PALA),_p(gone),F(wear),_p(s.bw),p8(s.clay),ct.c_long(s.clay.shape[1]*3),p8(s.alb),ct.c_long(s.W*3),_p(th),_p(LIT),_p(WEAR))
        s.H=np.ascontiguousarray(RAW*S+b+s.tex+cv2.GaussianBlur(th,(0,0),1.1)*1.15*K).astype(np.float32); h=cv2.resize(b,(s.W//2,s.h//2),interpolation=cv2.INTER_AREA)*.5; s.AO=np.ascontiguousarray((np.clip(ao(h,tuple(int(q*K) for q in(2,6,18,45))),0,1)*255).astype(np.uint8)); s.memo=(b,I); s.tag=tag
    def frame(s,t,cam,L,w=1920,h=1080,cam2=None,lamp=None,fly=None,blur=(62,22),expo=None,ex=None,seed=None,stylus=None,seal=None,fade=1.):
        """cam = x,y (panel units), height of the view, tilt, yaw; cam2 the same one frame's shutter later"""
        P,D=params_common(s,cam,L,t,lamp,stylus=stylus and stylus[0],seal=seal); P2,_=params_common(s,cam if cam2 is None else cam2,L,t,lamp,stylus=stylus and stylus[1],seal=seal); T=s.tiles; b=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_uint8)); Z=np.zeros((s.h,s.W),np.uint8) if not hasattr(s,'Z') else s.Z; s.Z=Z
        hp2=T['hp2']; m=M_(_p(s.H),b(s.AO),b(s.ink),b(s.wet),b(s.alb),s.W,s.h,_p(hp2),_p(T['mat']),b(T['matc']),1024,F(TABLE*S),b(T['lapis']),1536,_p(T['grain']),1024,b(T['leaves']),b(T['caust']),1024,b(Z),hp2.shape[1],hp2.shape[0],F(s.X+s.w[0]/K),F(s.r0+s.w[1]/K),F(K))
        vel=np.empty((h,w,2),np.float32); o=np.empty((h,w,3),np.float32); z=np.empty((h,w),np.float32); _r.render(ct.byref(m),_p(P),w,h,_p(o),_p(z),0,h,_p(P2),_p(vel))
        k=w/1920; lens=(D*(ex or 1),blur[0]*k,blur[1]*k)
        if fly is not None: fly(s,t,P,w,h,o,z,vel,lens,1)
        q=np.empty_like(o); _r.dof(_p(o),_p(z),w,h,F(D*(ex or 1)),F(blur[0]*k),F(blur[1]*k),_p(q)); q2=np.empty_like(q); (_r.mblur2(_p(q),_p(vel),_p(z),w,h,_p(q2)) if stylus is not None else _r.mblur(_p(q),_p(vel),w,h,_p(q2))); q=q2
        if fly is not None: fly(s,t,P,w,h,q,z,vel,lens,2)
        return FM.tone(q,w,h,(L[14] if expo is None else expo),fade,int(t*60)+7 if seed is None else seed)
class Raw(Close):
    """the untouched clay where the reed writes; xk: centre of the window's panel on the strip"""
    def __init__(s,xk,x0,y0,x1,y1):
        window(x0,y0,x1,y1); s.k=xk/PW; s.xk=xk; s.w=list(WIN); w=s.w; s.W,s.h=(w[2]-w[0])//2*2,(w[3]-w[1])//2*2; s.X=int(round((xk-PW/2-X0)*B0)); s.r0=int(round((YT-.5)*B0)); L=lambda n:np.load(f'work/{n}.npy',mmap_mode='r'); pad=3
        bx0,bx1,by0,by1=int(w[0]/K)-pad,int(w[2]/K)+pad+1,int(w[1]/K)-pad,int(w[3]/K)+pad+1; ww=[w[0]-bx0*K,w[1]-by0*K,w[0]-bx0*K+s.W,w[1]-by0*K+s.h]; cut=lambda a:np.array(a[s.r0+by0:s.r0+by1,s.X+bx0:s.X+bx1])
        s.raw=up(cut(L('raw')),ww)*K+fbm(s.h,s.W,9*K,31,3,.6)*.22*K+fbm(s.h,s.W,3.2,32,2,.6)*.16*K**.5; s.raw=s.raw.astype(np.float32); a=L('alb')[(s.r0+by0)//2:(s.r0+by1)//2+1,(s.X+bx0)//2:(s.X+bx1)//2+1]; a=np.repeat(np.repeat(np.array(a),2,0),2,1)[:by1-by0,:bx1-bx0]; s.alb=np.ascontiguousarray(np.clip(up(np.ascontiguousarray(a),ww)*(1+.025*fbm(s.h,s.W,5*K,33,3,.7)[...,None]),0,255).astype(np.uint8))
        we=L('wet')[(s.r0+by0)//2:(s.r0+by1)//2+1,(s.X+bx0)//2:(s.X+bx1)//2+1]; s.wet=cv2.resize(np.array(we),(s.W//2,s.h//2)); s.tiles=FM_tiles(); s.ink=np.zeros((s.h,s.W),np.uint8); s.H=s.raw.copy(); s.AO=np.full((s.h//2,s.W//2),255,np.uint8); s.last=None
        g=FM.words()[0] if False else FM.opening(); s.sg=g; ox=(xk-PW/2-X0)*S+w[0]; oy=(YT-.5)*S+w[1]; s.at=(int(round(g.x-ox)),int(round(g.y-oy)))
    def write(s,t):
        g=s.sg; a=g.amt(t); key=a.tobytes()
        if key==s.last: return
        X,Y=s.at; x0,x1,y0,y1=max(X,0),min(X+g.w,s.W),max(Y,0),min(Y+g.h,s.h); q=np.s_[y0-Y:y1-Y,x0-X:x1-X]; A=a[g.idx[q]]; D=g.d[q]*A; rim=cv2.GaussianBlur(D,(0,0),.0062*S)-D; s.H=s.raw.copy(); s.H[y0:y1,x0:x1]+=np.maximum(rim,0)*.30-D          # the clay swells a little round each wedge
        h=cv2.resize(s.H,(s.W//2,s.h//2),interpolation=cv2.INTER_AREA)*.5; s.AO=np.ascontiguousarray((np.clip(ao(h,tuple(int(v*K) for v in(2,6,18))),0,1)*255).astype(np.uint8)); s.last=key
u8p_=ct.POINTER(ct.c_uint8); _ti={}
def FM_tiles():
    if not _ti: _ti.update({n:np.load(f'work/{n}.npy') for n in('grain','mat','matc','lapis','leaves','caust')}); _ti['hp2']=np.array(np.load('work/hp2.npy',mmap_mode='r'))
    return _ti
