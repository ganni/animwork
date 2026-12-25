"""the painter: writing cut through the colour, worn edges, paint that can flake away and blow off"""
from scenes import *
from scenes import _c
from sc import _l,_p,_u,_w,wear_texture
from pal import PAL
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
import os
W9=round(PW*S); R0=int(round(py(.5))); PALA=np.zeros((256,3),np.float32)
for _k,_v in PAL.items(): PALA[_k]=_v
LIT=np.ones(256,np.float32); WEAR=np.full(256,.62,np.float32); WEAR[10:40]=.22; WEAR[[20,22,24]]=.12; WEAR[12]=.12; WEAR[[15,16,17,19,25,26,27,35,36,37,80,81,82,57]]=.03; WEAR[0]=.80; WEAR[[42,76,47,66,65,40,72,41]]=.85; WEAR[10:40]*=-1; WEAR[[46,48,50,51,52,53,54,55,56,57,58,60,61,62,63,71,77,78,80,81,82]]*=-1     # minus: this wear belongs to the thing and moves with it
ALL=np.ones(256,np.float32)
def uni(a):
    """spread values evenly over 0..1, so a threshold is a share of the surface"""
    s=np.sort(a[::7,::7].ravel()); return np.interp(a,s[::50],np.linspace(0,1,len(s[::50]))).astype(np.float32)
def fbm(h,w,cell,sd,o=4,fall=.55):
    r=np.random.default_rng(sd); out=np.zeros((h,w),np.float32); a=1
    for i in range(o): c=max(cell/2**i,1.5); out+=a*cv2.resize(r.normal(size=(int(h/c)+3,int(w/c)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); a*=fall
    return out
def cells(h,w,d,sd):
    r=np.random.default_rng(sd); n=int(h*w/(d*d)); z=np.ones((h,w),np.uint8); z[r.integers(0,h,n),r.integers(0,w,n)]=0
    _,l=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); return l
_N={}
def noises(k):
    """wear, flake order, tone; and the flakes themselves (centre, order, size)"""
    if k not in _N:
        f=f'work/n{k}.npz'
        if not os.path.exists(f):
            h,w=S,W9; l=cells(h,w,15,300+k); m=l.max()+1; cr=np.random.default_rng(400+k).random(m).astype(np.float32)
            nw=uni(fbm(h,w,150,500+k,3,.8)*.55+fbm(h,w,20,520+k,3,.7)*.55+(cr[l]-.5)*1.1); sm=uni(fbm(h,w,420,540+k,3,.6)); nf=uni(sm*.95+cr[l]*.55+fbm(h,w,6,560+k,2)*.03)
            if k==6:                                                     # his colour leaves from the far side inwards; the hand his friend holds is last
                M=(ids(p6(0,0))>=20)&(ids(p6(0,0))<30); ys,xs=np.where(M); j=xs.argmin(); hx_,hy_=xs[j]+10,ys[j]; Y_,X_=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(X_-hx_,Y_-hy_); d/=d[M].max(); q=-1.15*d**.8+.62*cr[l]+.45*sm; a_,b_=np.percentile(q[M],[.2,99.8]); nf=np.where(M,np.clip((q-a_)/(b_-a_),0,1),nf).astype(np.float32)
            if k>=7: xx_=((np.arange(w)-w/2)/S+k*PW-(7*PW-.35))/(PW+1.45); nf=np.clip((xx_[None]*.55+.27*cr[l]+.33*sm-.05)/1.02,0,1).astype(np.float32)      # the wind comes from the left
            v=fbm(h,w,230,580+k,3)*.10+fbm(h,w,26,600+k,2)*.05+fbm(h,w,3,620+k,1)*.045; nv=np.clip(.5+v,0,1)
            yy,xx=np.mgrid[0:h,0:w]; n=np.bincount(l.ravel(),minlength=m); g=n>20; cx=np.bincount(l.ravel(),xx.ravel(),m)[g]/n[g]; cy=np.bincount(l.ravel(),yy.ravel(),m)[g]/n[g]; o=np.bincount(l.ravel(),nf.ravel(),m)[g]/n[g]
            q=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8); np.savez(f,nw=q(nw),nf=q(nf),nv=q(nv),fl=np.column_stack([cx,cy,o,np.sqrt(n[g]/math.pi)]).astype(np.float32))
        z=np.load(f); _N[k]=tuple(z[q] for q in('nw','nf','nv','fl'))
    return _N[k]
# ---------------------------------------------------------------- the writing: lines of the epic itself
A1=['𒃻','𒅘𒁀','𒄿𒈬𒊒','𒅖𒁲','𒈠𒀀𒋾']                   # he who saw the Deep, the foundation of the land
A7=['𒉌𒈲𒋫','𒄿𒄯𒈠','𒅗𒁴𒋫','𒅁𒋼']                    # he saw the secret and uncovered the hidden
AX=['𒀭𒂗𒆠𒆕','𒅁𒊑','𒃻','𒀀𒉘𒈬','𒄿𒋼𒈪','𒁲𒀉𒁲𒅖']         # Enkidu, my friend whom I love, has turned to clay
PITCH,FS_=.0925,.092
_T={}
def writing(k):
    """height to cut (0..1) for panel k, and the rulings"""
    if k not in _T:
        f=f'work/t{k}.npy'
        if not os.path.exists(f):
            q='/home/claude/g/work/cun.ttf'; fo=ImageFont.truetype(q,int(FS_*S)); r=np.random.default_rng(70+k); im=Image.new('L',(W9,S),0); d=ImageDraw.Draw(im); P=int(PITCH*S); y=int(.066*S); seq=(AX if k==6 else A1+A7); i=(k*3)%len(seq); ru=np.zeros((S,W9),np.uint8)
            while y+P<int(.905*S):
                x=-int(r.integers(0,90)); 
                while x<W9:
                    w=seq[i%len(seq)]; i+=1
                    for ch in w: d.text((x,y+int(P*.50)),ch,font=fo,fill=255,anchor='lm'); x+=int(fo.getlength(ch)*1.02)
                    x+=int(.030*S)
                y+=P; cv2.line(ru,(0,y),(W9,y),255,3,cv2.LINE_AA)
            a=np.array(im); D=cv2.distanceTransform((a>110).astype(np.uint8),cv2.DIST_L2,5); D=np.clip(D/5.5,0,1); D=1-(1-D)**1.6; D=cv2.GaussianBlur(D.astype(np.float32),(0,0),.75); np.save(f,np.stack([np.clip(D*255,0,255).astype(np.uint8),(cv2.GaussianBlur(ru,(0,0),.8)*.50).astype(np.uint8)]))
        _T[k]=np.load(f)
    return _T[k]
TITLE=(.205,.10)   # where the name will stand in the last panel: no writing there
_S={}
def still(k):
    """where the writing may stand: clear of everything that never moves"""
    if k not in _S:
        f=f'work/s{k}.npy'
        if not os.path.exists(f):
            z=np.zeros((S,W9),np.uint8); st={1:lambda:(p1(0,0),ids(_c['p1']))[1],2:lambda:ids(p2(0)),3:lambda:ids(p3bg()),4:lambda:ids(p4bg()),5:lambda:np.maximum(ids(p5bg()),(np.asarray(p5(1,1))>14).astype(np.uint8)),6:lambda:ids(p6(1,0)),7:lambda:ids(p7(0,-.47)),8:lambda:(p8(0),ids(_c['p8']))[1],9:lambda:ids(p9())}[k]()
            m=(np.asarray(st)>0).astype(np.uint8)
            if k==6: q=ids(p6(1,0)).copy(); q[(q<40)]=0; m=((q>0)).astype(np.uint8)
            if k==8: m[int((.5-.315)*S):int((.5+.085)*S),int((PW/2-.33)*S):int((PW/2+.74)*S)]=1
            m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); G,Rl=writing(k)
            T=cv2.morphologyEx((G>50).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,13),np.uint8)); n,lab=cv2.connectedComponents(T); h=np.unique(lab[(m>0)&(lab>0)]); ok=np.ones(n,bool); ok[h]=False; ok[0]=False      # a sign stands whole or not at all
            np.save(f,np.maximum(np.where(cv2.dilate(ok[lab].astype(np.uint8),np.ones((3,3),np.uint8))>0,G,0),np.where(m>0,0,Rl)).astype(np.uint8))
        _S[k]=np.load(f)
    return _S[k]
def compose(k,b,gone=None,wear=1.,x1=None,clay=None,bw=None,X=0,fin=True,text=True):
    """finished height, colour and how much paint is on each spot"""
    I=np.array(raw(b),np.uint16,order='C'); b=finish(b,I=I) if fin else np.asarray(b); near=cv2.blur(cv2.dilate(((I&255)>0).astype(np.uint8)*255,np.ones((9,9),np.uint8)),(7,7)); T=cv2.multiply(still(k),255-near,scale=1/255.)
    Tf=T.astype(np.float32)/255; return (b-Tf*(6.5 if text else 0)).astype(np.float32),I,T
def low(b): return (cv2.GaussianBlur(b,(0,0),4.2)-cv2.GaussianBlur(b,(0,0),.8)).astype(np.float32)
def paint(k,b,I,T,lo,gone,wear,bw,clay,cst,out,ost,x0,x1):
    nw,nf,nv,_=noises(k); th=np.zeros(b.shape,np.float32); _l.paint(_p(b),_p(lo),_w(I),_u(np.ascontiguousarray(T)),_u(nw),_u(nf),_u(nv),b.shape[1],b.shape[0],x0,x1,_p(PALA),_p(gone),F(wear),_p(bw),clay,ct.c_long(cst),out,ct.c_long(ost),_p(th),_p(LIT),_p(WEAR)); return th
