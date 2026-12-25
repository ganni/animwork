# the drawing hand: every stroke goes to a colour sheet and to a leaf sheet (R leaf, G light, B silver)
import skia, numpy as np, cv2, ctypes, os, random
from math import sin,cos,pi,hypot,atan2,exp,sqrt,floor
D=os.path.dirname(os.path.abspath(__file__)); K=ctypes.CDLL(D+'/post.so'); cf=ctypes.c_float; cv2.setNumThreads(1); W,H=1920,1080
vp=lambda a:a.ctypes.data_as(ctypes.c_void_p)
GOLD='#e6b650';DGOLD='#a87828';SILV='#cfd6de';IVORY='#f3e6c8';INK='#120c10';LAPIS='#1f4fa8';DLAP='#10275e';AZUR='#4f8fd0';MALA='#1f8a68';DMAL='#0e4a3c';JADE='#7fc4a0';CINN='#c8351f';DCIN='#70140f';CORAL='#e8664a';ORP='#e8a630';PINK='#e79aa0';VIOL='#5b3380';DVIO='#2a1648';CONCH='#efe9dc';SKIN='#d99a66';FAIR='#efc8a0';BRONZE='#a8683a';TURQ='#2fb0a8';SMOKE='#4a4654';UMB='#5a3420';ROSE='#b03a58'
def hx(h):
    if isinstance(h,str): return tuple(int(h[i:i+2],16) for i in(1,3,5))
    return tuple(h[:3])
def mix(a,b,u): a,b=hx(a),hx(b); return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def C(c,a=1.): r,g,b=hx(c); return skia.Color(int(max(0,min(255,r))),int(max(0,min(255,g))),int(max(0,min(255,b))),int(255*max(0,min(1,a))))
def ss(a,b,x): x=min(max((x-a)/(b-a),0),1); return x*x*(3-2*x)
def out(a,b,x): x=min(max((x-a)/(b-a),0),1); return 1-(1-x)**3
def back(a,b,x): x=min(max((x-a)/(b-a),0),1); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,u): return a+(b-a)*u
def rn(s): return np.random.default_rng(s)
def _tex():
    p=D+'/tex.npz'
    if os.path.exists(p): z=np.load(p); return z['f'],z['p']
    r=rn(3); n=1024; w=lambda s:cv2.GaussianBlur(np.pad(r.standard_normal((n,n)).astype(np.float32),128,'wrap'),(0,0),s)[128:-128,128:-128]
    nz=lambda a:a/a.std(); f=nz(w(1.0))*.45+nz(w(3.2))*.6+nz(w(14))*.6; cr=np.zeros((n,n),np.float32)
    for i in range(240):
        x,y=r.uniform(0,n,2); a=r.uniform(0,pi); l=r.uniform(20,120); cv2.line(cr,(int(x),int(y)),(int(x+cos(a)*l),int(y+sin(a)*l)),float(r.uniform(-2,1.5)),1,cv2.LINE_AA)
    f=np.clip((f+cr*.5)*38,-127,127).astype(np.int8); q=nz(w(.8))*.5+nz(w(30))*.8; fb=np.zeros((n,n),np.float32)
    for i in range(5200):
        x,y=r.uniform(0,n,2); a=r.normal()*.5+(pi/2 if r.random()<.25 else 0); l=r.uniform(12,60); v=float(r.uniform(-1,1.4))
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                if -70<x+ox<n+70 and -70<y+oy<n+70: cv2.line(fb,(int(x+ox),int(y+oy)),(int(x+ox+cos(a)*l),int(y+oy+sin(a)*l)),v,1,cv2.LINE_AA)
    q=np.clip((q+fb*.7)*34,-127,127).astype(np.int8); np.savez(p,f=f,p=q); return f,q
FOIL,PAP=_tex(); FOIL=np.ascontiguousarray(FOIL); PAP=np.ascontiguousarray(PAP)
_M={}
def memo(fn):
    def w(p,*a,**q):
        try: k=(fn,p.tobytes() if isinstance(p,np.ndarray) else tuple(map(tuple,p)),*[tuple(z) if isinstance(z,(list,tuple)) else z for z in a],*q.items()); v=_M.get(k)
        except (TypeError,AttributeError): return fn(p,*a,**q)
        if v is None:
            if len(_M)>6000: _M.clear()
            v=_M[k]=fn(p,*a,**q)
        return skia.Path(v)
    return w
@memo
def cr(p,closed=True):
    """smooth curve through points as a path"""
    p=[(float(a[0]),float(a[1])) for a in p]; n=len(p); P=skia.Path(); P.moveTo(*p[0]); g=(lambda i:p[i%n]) if closed else (lambda i:p[min(max(i,0),n-1)])
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); P.cubicTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])
    if closed: P.close()
    return P
def crp(p,closed=False,n=10):
    p=np.asarray(p,float); N=len(p); i=np.repeat(np.arange(N if closed else N-1),n); u=np.tile(np.arange(n)/n,N if closed else N-1)
    if not closed: i=np.r_[i,N-2]; u=np.r_[u,1.]
    g=(lambda k:p[k%N]) if closed else (lambda k:p[np.clip(k,0,N-1)]); u=u[:,None]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def poly(p,closed=True):
    P=skia.Path(); P.addPoly([skia.Point(float(a),float(b)) for a,b in p],closed); return P
@memo
def limb(pts,ws,n=8,cap=True):
    c=crp(pts,False,n) if len(pts)>2 else np.linspace(pts[0],pts[1],n+1); s=np.linspace(0,1,len(c)); w=np.interp(s,np.linspace(0,1,len(ws)),ws); d=np.gradient(c,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; m=np.stack([-d[:,1],d[:,0]],1)
    e=[c[-1]+w[-1]*(cos(a)*m[-1]+sin(a)*d[-1]) for a in np.linspace(.4,pi-.4,5)] if cap else []; b=[c[0]+w[0]*(-cos(a)*m[0]-sin(a)*d[0]) for a in np.linspace(.4,pi-.4,5)] if cap else []
    return poly(np.vstack([c+m*w[:,None]]+([e] if cap else [])+[(c-m*w[:,None])[::-1]]+([b] if cap else [])))
@memo
def brush(pts,w,a=.12,b=.05,n=10):      # one stroke of a pointed brush
    c=crp(pts,False,n) if len(pts)>2 else np.linspace(pts[0],pts[1],n+1); k=len(c); s=np.linspace(0,1,k); ww=w*(np.minimum(1,(s/.35+a))*np.minimum(1,((1-s)/.6+b)))**.8; d=np.gradient(c,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; m=np.stack([-d[:,1],d[:,0]],1); return poly(np.vstack([c+m*ww[:,None]/2,(c-m*ww[:,None]/2)[::-1]]))
def circ(x,y,r,ry=None): P=skia.Path(); ry=ry or r; P.addOval(skia.Rect.MakeLTRB(x-r,y-ry,x+r,y+ry)); return P
def rect(x0,y0,x1,y1,r=0): P=skia.Path(); P.addRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),r,r); return P
def join(*ps):
    P=skia.Path()
    for p in ps: P.addPath(p)
    return P
def union(*ps):
    b=skia.OpBuilder()
    for p in ps: b.add(p,skia.kUnion_PathOp)
    return b.resolve()
def spir(x,y,r,turns=1.5,a0=0,d=1,n=30,e=.1): u=np.linspace(0,1,n); a=a0+d*u*turns*2*pi; q=r*(1-u*(1-e)); return np.stack([x+q*np.cos(a),y+q*np.sin(a)],1)
class G:
    fast=True
    def __init__(s,w=W,h=H,bg=None):
        s.w,s.h=w,h; s.A=np.zeros((h,w,4),np.uint8); s.B=np.zeros((h,w,4),np.uint8); inf=lambda:skia.ImageInfo.Make(w,h,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); s.s1=skia.Surface.MakeRasterDirect(inf(),s.A,w*4); s.s2=skia.Surface.MakeRasterDirect(inf(),s.B,w*4); s.c=s.s1.getCanvas(); s.m=s.s2.getCanvas(); s.al=1.; s.st=[]; s.nl=0
        if bg is not None: s.c.clear(C(bg)); s.m.clear(skia.ColorBLACK)
        s.lx,s.ly,s.amp,s.vig,s.tint,s.fade=960,360,1.,.62,(1,1,1),1.
    # --- state
    def push(s,x=0,y=0,rot=0.,k=1.,sx=1.,sy=1.):
        for q in(s.c,s.m): q.save(); q.translate(x,y); q.rotate(rot*180/pi); q.scale(k*sx,k*sy)
        s.st.append(0); return s
    def pop(s):
        s.nl-=s.st.pop()
        for q in(s.c,s.m): q.restore()
    def clip(s,p):
        s.st.append(0)
        for q in(s.c,s.m): q.save(); q.clipPath(p,skia.ClipOp.kIntersect,True)
    def layer(s,a=1.,blur=0):
        s.st.append(1); s.nl+=1
        P=skia.Paint(Alphaf=a)
        if blur: P.setImageFilter(skia.ImageFilters.Blur(blur,blur))
        for q in(s.c,s.m): q.saveLayer(None,P)
    # --- marks
    def _p(s,c,a,w=0,sh=None,blur=0,cap=True,mode=None):
        p=skia.Paint(AntiAlias=True); p.setColor(C(c,a*s.al)); 
        if sh is not None: p.setShader(sh); p.setAlphaf(a*s.al)
        if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
        if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
        if mode: p.setBlendMode(mode)
        return p
    def f(s,P,c,a=1.,sh=None,blur=0,glow=0.): s.c.drawPath(P,s._p(c,a,0,sh,blur)); s.m.drawPath(P,s._p((0,255*glow,0),a,0,None,blur)); return s      # flat pigment
    def sheet(s,cs,h):          # sky: straight colour ramp over everything, from y=0 to y=h
        m=s.c.getTotalMatrix()
        if s.nl or not s.fast or abs(m.getSkewX())>1e-6 or not s.c.isClipRect(): return False
        b=s.c.getDeviceClipBounds(); y0=m.getTranslateY(); y1=y0+m.getScaleY()*h; p=np.linspace(0,1,len(cs)).astype(np.float32); q=np.array([hx(c) for c in cs],np.float32).ravel(); K.sheet(vp(s.A),s.w,s.h,b.left(),b.top(),b.right(),b.bottom(),cf(0),cf(y0),cf(0),cf(y1),vp(p),vp(q),len(cs),cf(1.)); s.B[b.top():b.bottom(),b.left():b.right()]=(0,0,0,255); return True
    def grad(s,P,c0,c1,x0,y0,x1,y1,a=1.,glow=0.): return s.f(P,c0,a,skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[C(c0),C(c1)]),0,glow)
    def rad(s,P,c0,c1,x,y,r,a=1.,glow=0.,a1=1.): return s.f(P,c0,a,skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C(c0),C(c1,a1)]),0,glow)
    def _soft(s,cv,buf,x,y,r,ry,col,a,pos,al,over):      # the same round gradient, written straight into the picture when nothing but a plain clip and scale is active
        if s.nl: return False
        m=cv.getTotalMatrix()
        if abs(m.getSkewX())>1e-6 or abs(m.getSkewY())>1e-6 or not cv.isClipRect(): return False
        b=cv.getDeviceClipBounds(); p=np.array(pos,np.float32); q=np.array(al,np.float32); a=max(0,min(1,a*s.al)); c=[int(max(0,min(255,v))) for v in hx(col)]
        K.glow(vp(buf),s.w,s.h,b.left(),b.top(),b.right(),b.bottom(),cf(m.getScaleX()*x+m.getTranslateX()),cf(m.getScaleY()*y+m.getTranslateY()),cf(abs(m.getScaleX())*r),cf(abs(m.getScaleY())*(ry or r)),*c,cf(a),vp(p),vp(q),len(pos),int(over)); return True
    def halo(s,x,y,r,c,a=1.,glow=.0,ry=None):       # soft light that only adds colour
        if r<=.5 or a<=0 or (ry is not None and ry<=.5): return s
        if s.fast and r>40 and a>0:
            if s._soft(s.c,s.A,x,y,r,ry,c,a,(0,.33,.66,1),(1,.42,.12,0),0):
                if glow: s._soft(s.m,s.B,x,y,r,ry,(0,255,0),glow,(0,.4,1),(1,.3,0),0)
                return s
        s.push(x,y,sy=(ry or r)/r); sh=skia.GradientShader.MakeRadial(skia.Point(0,0),r,[C(c,1),C(c,.42),C(c,.12),C(c,0)],[0,.33,.66,1]); s.c.drawCircle(0,0,r,s._p(c,a,0,sh,mode=skia.BlendMode.kScreen))
        if glow: g=(0,255,0); s.m.drawCircle(0,0,r,s._p(g,glow,0,skia.GradientShader.MakeRadial(skia.Point(0,0),r,[C(g,1),C(g,.3),C(g,0)],[0,.4,1]),mode=skia.BlendMode.kScreen))
        s.pop(); return s
    def dark(s,x,y,r,a=1.,ry=None,c='#000000'):
        if r<=.5 or a<=0 or (ry is not None and ry<=.5): return s
        if s.fast and r>40 and a>0 and s._soft(s.c,s.A,x,y,r,ry,c,a,(0,.5,1),(1,.6,0),1): s._soft(s.m,s.B,x,y,r,ry,'#000000',a,(0,.5,1),(1,.6,0),1); return s
        s.push(x,y,sy=(ry or r)/r); s.c.drawCircle(0,0,r,s._p(c,a,0,skia.GradientShader.MakeRadial(skia.Point(0,0),r,[C(c,1),C(c,.6),C(c,0)],[0,.5,1]))); s.m.drawCircle(0,0,r,s._p('#000000',a,0,skia.GradientShader.MakeRadial(skia.Point(0,0),r,[C('#000000',1),C('#000000',.6),C('#000000',0)],[0,.5,1]))); s.pop(); return s
    def leaf(s,P,a=1.,w=0,c=GOLD,sil=0.,cap=True,glow=0.): s.c.drawPath(P,s._p(c,a,w,None,0,cap)); s.m.drawPath(P,s._p((255,255*glow,255*sil),a,w,None,0,cap)); return s     # gold leaf: filled, or a line of width w
    def ln(s,pts,w=2.4,c=GOLD,a=1.,sil=0.,gold=True):          # tapered brush line
        P=brush(pts,w) if not isinstance(pts,skia.Path) else pts
        return s.leaf(P,a,0,c,sil) if gold else s.f(P,c,a)
    def body(s,P,c,edge=GOLD,w=2.4,dark=.55,lite=.18,rim=16,a=1.,ew=1.,box=None):   # thangka shading: colour, darker toward the lower edge, lighter at the top, gold outline
        b=box or P.getBounds(); x0,y0,x1,y1=b.left(),b.top(),b.right(),b.bottom(); d=mix(c,'#050308',dark); l=mix(c,'#fff2d8',lite)
        s.f(P,c,a,skia.GradientShader.MakeLinear([skia.Point(x0+(x1-x0)*.3,y0),skia.Point(x0+(x1-x0)*.6,y1)],[C(l),C(c),C(d)],[0,.38,1]))
        if rim: s.c.save(); s.c.clipPath(P,skia.ClipOp.kIntersect,True); s.c.drawPath(P,s._p(mix(c,'#000000',.75),.75*a,rim*1.5,None,rim*.42)); s.c.restore()
        if edge is not None and w: s.leaf(P,a*ew,w,edge) if edge not in(INK,) else s.c.drawPath(P,s._p(INK,a,w))
        return s
    def pat(s,P,tile,k=1.,a=.8,c=GOLD,sil=0.,ang=0.,ox=0,oy=0):    # gold brocade
        if tile=='tiger' and c==GOLD: c,k=INK,k*1.25
        T=TILES[tile]; m=skia.Matrix(); m.setScale(k,k); m.postRotate(ang); m.postTranslate(ox,oy); r=skia.Rect.MakeWH(*T[1])
        for q,col in((s.c,c),(s.m,(255,0,255*sil))):
            R=skia.PictureRecorder(); cc=R.beginRecording(r); cc.drawPath(T[0],s._p(col,1,T[2])); pic=R.finishRecordingAsPicture(); p=skia.Paint(AntiAlias=True,Alphaf=a*s.al); p.setShader(pic.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.FilterMode.kLinear,m,r)); q.drawPath(P,p)
        return s
    def img(s,sp,x=0,y=0,k=1.,rot=0.,a=1.,sx=1.,sy=1.):     # stamp a sheet drawn earlier
        s.push(x,y,rot,k,sx,sy); p=skia.Paint(AntiAlias=True,Alphaf=a*s.al); so=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
        for q,i in((s.c,sp[0]),(s.m,sp[1])): q.drawImage(i,-sp[2],-sp[3],so,p)
        s.pop(); return s
    def stamp(s,ox,oy): s.s1.flushAndSubmit(); a,b=skia.Image.fromarray(s.A.copy(),skia.kRGBA_8888_ColorType),skia.Image.fromarray(s.B.copy(),skia.kRGBA_8888_ColorType); return (a.withDefaultMipmaps(),b.withDefaultMipmaps(),ox,oy)
    # --- into light
    def develop(s):
        A,B=s.A,s.B; z=(s.w//4,s.h//4); hg=cv2.GaussianBlur(cv2.extractChannel(B,0),(0,0),1.1); q=cv2.cvtColor(cv2.resize(A,z,interpolation=cv2.INTER_AREA),cv2.COLOR_RGBA2RGB).astype(np.float32); m=cv2.resize(B,z,interpolation=cv2.INTER_AREA).astype(np.float32)/255
        yy,xx=np.arange(z[1],dtype=np.float32)[:,None],np.arange(z[0],dtype=np.float32)[None]; L=np.exp(-((xx*4-s.lx)/(s.w*.4))**2)*np.exp(-((yy*4-s.ly)/(s.w*.3))**2); e=q*(m[:,:,1]*.95+m[:,:,0]*L*.34)[:,:,None]; bl=cv2.GaussianBlur(e,(0,0),3)*.55+cv2.GaussianBlur(e,(0,0),15)*.75; bl=np.ascontiguousarray(bl.astype(np.float32)); o=np.empty((s.h,s.w,3),np.uint8); t=np.array(s.tint,np.float32)
        K.post(vp(A),vp(B),vp(hg),vp(FOIL),vp(PAP),vp(bl),s.w,s.h,cf(s.lx),cf(s.ly),cf(s.amp),cf(s.vig),vp(t),cf(s.fade),vp(o)); return o
def _tiles():
    T={}; P=skia.Path()
    def add(*q): 
        P=skia.Path()
        for x in q: P.addPath(x)
        return P
    T['dot']=(add(circ(8,8,2),circ(24,24,2)),(32,32),0)
    T['ring']=(add(circ(16,16,9),circ(16,16,3),circ(0,0,3),circ(32,0,3),circ(0,32,3),circ(32,32,3)),(32,32),1.8)
    T['scale']=(add(*[cr([(x-12,y),(x-9,y+9),(x,y+14),(x+9,y+9),(x+12,y)],False) for x,y in((12,0),(0,12),(24,12),(12,24),(0,-12),(24,-12))]),(24,24),1.8)
    T['cloud']=(add(cr(spir(20,20,12,1.3,0),False),cr(spir(50,50,12,1.3,2),False),cr([(30,26),(40,30),(42,40)],False),cr([(8,54),(16,50),(20,58)],False)),(64,64),2)
    T['lat']=(add(poly([(0,16),(16,0),(32,16),(16,32)]),circ(16,16,2.4)),(32,32),1.6)
    fl=[circ(20+7*cos(a),20+7*sin(a),4) for a in np.arange(5)*2*pi/5]; T['flower']=(add(*fl,circ(20,20,2),circ(46,46,3),circ(52,40,2),circ(40,52,2)),(60,60),1.6)
    T['tiger']=(add(brush([(2,10),(22,16),(44,8)],9),brush([(40,34),(58,28),(78,36)],10),brush([(4,58),(22,52),(40,60)],9),brush([(48,68),(62,74),(78,68)],8)),(80,80),0)
    T['wave']=(add(*[circ(x,y,r) for x,y in((0,24),(48,24)) for r in(6,13,20)]),(48,24),1.6)
    return T
TILES=_tiles()
_F={}
def font(z,name='Forum.ttf'):
    if (z,name) not in _F: _F[(z,name)]=skia.Font(skia.Typeface.MakeFromFile(D+'/'+name),z); _F[(z,name)].setEdging(skia.Font.Edging.kAntiAlias); _F[(z,name)].setSubpixel(True)
    return _F[(z,name)]
def textpath(t,z,x=0,y=0,track=0,mid=True):
    f=font(z); g=f.textToGlyphs(t); w=f.getWidths(g); X=0; P=skia.Path()
    for a,b in zip(g,w):
        q=f.getPath(a)
        if q is not None: P.addPath(q,X,0)
        X+=b+track
    X-=track; P.offset(x-(X/2 if mid else 0),y); return P,X
def mongol(t,z,ttf='NotoMn.ttf',turn=90):                   # classical script, shaped, turned to run downward from (0,0)
    import uharfbuzz as hb
    b=hb.Blob.from_file_path(D+'/'+ttf); F=hb.Font(hb.Face(b)); u=F.face.upem; B=hb.Buffer(); B.add_str(t); B.guess_segment_properties(); hb.shape(F,B); f=font(z,ttf); X=0; P=skia.Path(); O=[]
    for i,p in zip(B.glyph_infos,B.glyph_positions):
        q=f.getPath(i.codepoint)
        if q is not None: P.addPath(q,(X+p.x_offset)*z/u,-p.y_offset*z/u)
        X+=p.x_advance
    m=skia.Matrix(); m.setRotate(turn); P.transform(m); return P,X*z/u
