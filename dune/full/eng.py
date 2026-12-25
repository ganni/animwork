import numpy as np, cv2, ctypes, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
K=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k.so'))
OX,OY=170,110; TW,TH=1920+2*OX,1080+2*OY; NPX=TW*TH
f=ctypes.c_float; fp=lambda a: None if a is None else a.ctypes.data_as(ctypes.c_void_p)
F=lambda *a:np.ascontiguousarray(np.array(a,np.float32))
def col(h):  # hex sRGB -> linear
    c=np.array([int(h[i:i+2],16)/255 for i in (1,3,5)]); return F(*(c**2.2))
def noise(cell,seed,oct=1,stretch=1):
    r=np.random.default_rng(seed); out=np.zeros((TH,TW),np.float32); amp=1
    for o in range(oct):
        c=cell/2**o; g=r.standard_normal((int(TH/c)+4,int(TW/c/stretch)+4)).astype(np.float32)
        out+=amp*cv2.resize(g,(TW,TH),interpolation=cv2.INTER_CUBIC); amp*=.5
    return out
YY,XX=np.mgrid[0:TH,0:TW].astype(np.float32); XX-=OX; YY-=OY
rng=np.random.default_rng(1)
GR=np.ascontiguousarray(rng.random((TH,TW),np.float32))
GH=np.ascontiguousarray(cv2.GaussianBlur(rng.standard_normal((TH,TW)).astype(np.float32),(0,0),.8)*1.0)
def ss0(x): x=np.clip(x,0,1); return x*x*(3-2*x)
_a=noise(46,5,4,9); _b=np.roll(noise(46,6,4,9),TW//2,1); _x=np.abs(np.arange(TW)/TW*2-1); _w=ss0((_x-.55)/.4); DU=_a*(1-_w)+_b*_w
DU=np.ascontiguousarray((ss0((DU-.75)/1.5)*.085).astype(np.float32))
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def ripples(seed,wl=26,amp=2.2,ang=.25,warp=26,dune=26):
    a=noise(260,seed,3)*warp+noise(70,seed+9,1)*4
    u=(XX*np.cos(ang)+YY*np.sin(ang)+a)*2*np.pi/wl
    s=np.sin(u); s=np.where(s>0,s**1.0,s*.6)
    patch=.55+.45*np.clip(noise(330,seed+3,2),-1,1)
    return (s*amp*patch+noise(420,seed+5,2)*dune*.5).astype(np.float32)
def basecol(h,seed=3,var=.10):
    c=col(h); v=1+var*noise(300,seed,3)*.6
    return np.ascontiguousarray((c[None,None,:]*np.clip(v,.6,1.4)[:,:,None]).astype(np.float32))
SH=4
def poly(pts,closed=True,th=None,img=None,val=255):
    m=np.zeros((TH,TW),np.uint8) if img is None else img
    p=np.round((np.array(pts,np.float64)+[OX,OY])*16).astype(np.int32)
    if th is None: cv2.fillPoly(m,[p],val,cv2.LINE_AA,SH)
    else: cv2.polylines(m,[p],closed,val,th,cv2.LINE_AA,SH)
    return m
def disc(x,y,r,img=None,val=255):
    m=np.zeros((TH,TW),np.uint8) if img is None else img
    cv2.circle(m,(int((x+OX)*16),int((y+OY)*16)),int(r*16),val,-1,cv2.LINE_AA,SH); return m
def bl(m,s): return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def bevel(m,h,r):  # rounded raised block
    d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)
    x=np.clip(d/r,0,1); return bl(h*np.sqrt(1-(1-x)**2),1.0)
def ellipse_d(x,y,cx,cy): return np.hypot(x-cx,y-cy)
def text(s,size,x,y,anchor='mm',track=0):
    im=Image.new('L',(TW*2,TH*2)); d=ImageDraw.Draw(im); ft=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','Forum.ttf'),size*2)
    if track:
        w=sum(d.textlength(c,ft)+track*2 for c in s)-track*2; X=(x+OX)*2-(w/2 if anchor[0]=='m' else 0)
        for c in s: d.text((X,(y+OY)*2),c,255,ft,anchor='l'+anchor[1]); X+=d.textlength(c,ft)+track*2
    else: d.text(((x+OX)*2,(y+OY)*2),s,255,ft,anchor=anchor)
    return np.array(im.resize((TW,TH),Image.BOX))
Z8=np.zeros((TH,TW),np.uint8); Z=np.zeros((TH,TW),np.float32)
class L:  # one layer of relief + pigment
    def __init__(s,dh=None,A=None,c='#000000',R=None,soft=.35,V=None,vs=.5):
        g=lambda a:None if a is None else np.ascontiguousarray(a.astype(np.float32))
        s.dh=g(Z if dh is None else dh); s.A=np.ascontiguousarray(Z8 if A is None else np.clip(A,0,255).astype(np.uint8))
        s.c=col(c); s.R=g(R); s.V=g(V); s.soft=soft; s.vs=vs
        a=np.flatnonzero(((s.dh!=0)|(s.A>0)).any(1)); s.y0,s.y1=(int(a[0]),int(a[-1])+1) if len(a) else (0,0)
    def span(s):   # when the first grain lands, when everything has settled, when the last grain is gone
        if not hasattr(s,'t0'):
            m=((s.dh!=0)|(s.A>0))[::3,::3]; g=lambda q:q[::3,::3][m] if m.any() else np.zeros(1); s.t0=-1e9 if s.R is None else float(g(s.R).min())-.25; s.t1=-1e9 if s.R is None else float(g(s.R).max())+s.soft+.25; s.t2=1e9 if s.V is None else float(g(s.V).max())+s.vs+.25
        return s.t0,s.t1,s.t2
    def live(s,t): a,b,c=s.span(); return a<t<c
    def put(s,H,C,t,hk=1):
        a,b=s.y0,s.y1
        if a==b or not s.live(t): return
        sl=lambda q:None if q is None else fp(q[a:b])
        K.layer((b-a)*TW,fp(H[a:b]),fp(C[a:b]),sl(s.dh),sl(s.A),fp(s.c),sl(s.R),sl(s.V),fp(GR2[a:b]),f(t),f(s.soft),f(s.vs),f(hk))
GR2=np.ascontiguousarray(np.clip(GR*.75+.25*np.clip(noise(3,77)*.3+.5,0,1),0,1).astype(np.float32))
def caption(s,ink='#2a1206',t0=.9,size=74,y=946,x=960,raised=False,dur=1.2,track=1):
    m=text(s,size,x,y,'mm',track); xs=np.flatnonzero(m.any(0)); a,b=xs[0]-OX,xs[-1]-OX
    assert a>80 and b<1840,(s,a,b)
    d=bl(m,1.3)/255; lip=np.clip(bl(m,5)/255-d,0,1)
    R=t0+(XX-a)/(b-a)*dur+noise(30,8)*.05
    return L((9 if raised else -9)*d+5*lip,np.clip(bl(m,.7)*1.35,0,255),ink,R,.28)
S_=np.zeros((TH,TW),np.float32); OUT=np.zeros((TH,TW,3),np.uint8)
def light(H,C,t,sun,amb,m=.45,k=.55,wind=160,gain=.30,flip=0):
    K.shade(TW,TH,fp(H),fp(C),fp(GR),fp(DU),f(t),f(wind),f(m),f(k),fp(F(*sun)),fp(F(*amb)),f(gain),flip,fp(OUT),fp(S_)); return OUT
yy=np.linspace(0,1,1080)[:,None]; xx=np.linspace(0,1,1920)[None,:]
VIG=np.clip(1.03-.42*((xx-.5)**2*1.5+(yy-.47)**2*1.5)**1.1*2.4,0,1)
VIG8=np.repeat((VIG*255).astype(np.uint8)[:,:,None],3,2)
DOF=np.repeat((np.clip((.20-yy)/.20,0,1)**1.2*np.ones((1,1920))*255).astype(np.uint8)[:,:,None],3,2)
def camera(img,cx=960,cy=540,z=1.0,p=.10):
    # look slightly along the table: far (top) edge a little smaller
    q=np.float32([[-960*(1+p)/z,-540*(1+p*.5)/z],[960*(1+p)/z,-540*(1+p*.5)/z],[960/z,540/z],[-960/z,540/z]])+np.float32([cx+OX,cy+OY])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[1920,0],[1920,1080],[0,1080]]),q)
    o=cv2.warpPerspective(img,M,(1920,1080),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    top=o[:220]; b=cv2.resize(cv2.GaussianBlur(cv2.resize(top,(960,110),interpolation=cv2.INTER_AREA),(0,0),2.2),(1920,220))
    a=DOF[:220].astype(np.uint16); o[:220]=((b*a+top*(255-a))//255).astype(np.uint8)
    return cv2.multiply(o,VIG8,scale=1/255)
