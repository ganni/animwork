"""timeline, camera, light, captions; renders any moment of the film"""
import os,sys,time; from scenes import *
from sc import _p,_l
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
DUR=60.7
_r=ct.CDLL('/home/claude/g/r.so'); u8p=ct.POINTER(ct.c_uint8)
eio=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(u,0,1)); eo=lambda u:1-(1-np.clip(u,0,1))**3; seg=lambda t,a,b:float(np.clip((t-a)/(b-a),0,1))
def keys(K,t,ease=eio):
    if t<=K[0][0]: return np.array(K[0][1:],float)
    for a,b in zip(K,K[1:]):
        if t<=b[0]: u=ease((t-a[0])/(b[0]-a[0])); return np.array(a[1:],float)*(1-u)+np.array(b[1:],float)*u
    return np.array(K[-1][1:],float)
def smooth(K,t):
    """monotone-ish cubic through keys: the camera never stops dead"""
    T=[k[0] for k in K]; t=min(max(t,T[0]),T[-1]); i=min(max(np.searchsorted(T,t)-1,0),len(K)-2); P=np.array([k[1:] for k in K],float); h=np.diff(T); D=np.diff(P,axis=0)/h[:,None]
    M=np.zeros_like(P); 
    for j in range(1,len(K)-1):
        a,b=D[j-1],D[j]; M[j]=np.where(a*b>0,2*a*b/(a+b+1e-12*np.sign(a+b)+1e-15),0)
    u=(t-T[i])/h[i]; H=h[i]; return (2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*H*M[i]+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*H*M[i+1]
C=lambda k:k*PW
REST=.935
ROLL=[(0,REST),(5.0,REST),(7.7,C(1.5)+.05),(10.7,C(1.5)+.05),(12.8,C(2.5)+.05),(15.9,C(2.5)+.05),(17.8,C(3.5)+.05),(21.0,C(3.5)+.05),(22.9,C(4.5)+.05),(26.0,C(4.5)+.05),(27.7,C(5.5)+.05),(31.9,C(5.5)+.05),(34.1,C(6.5)+.05),(43.6,C(6.5)+.05),(45.3,C(7.5)+.05),(52.6,C(7.5)+.05),(54.7,C(8)+1.06),(70,C(8)+1.06)]
SW=lambda u:(lambda x:x*x*(3-2*x))(np.clip(u,0,1))
def contact(t): return float(keys(ROLL,t,SW)[0])
def engraved(t):
    """panel cut into the stone, the strip x where the present roll began, and whether printed parts move on to the next panel"""
    k=1; 
    for i in range(1,len(ROLL)-1,2):
        (ta,xa),(tb,_)=ROLL[i],ROLL[i+1]
        if t>=tb: k=min(k+1,8); continue
        if t>ta: return k,xa,1 if k<8 else 0
        break
    return k,0,0
#      t     cx            cy    height tilt yaw
CAM=[(0,   -.06,         -.02, 1.02,  37, -13),(3.0,-.02,-.085,1.17,34,-9),(5.2,.12,-.10,1.28,32,-4),(6.7,C(1)-.33,-.06,1.26,31,3),(8.2,C(1)+.02,-.095,1.34,29,5),(9.3,C(1)-.02,-.085,1.31,28,4),(10.8,C(1)-.16,.08,.80,25,-3),
     (12.6,C(2)+.02,-.02,1.10,27,-6),(13.6,C(2)+.14,.02,.90,27,-8),(15.0,C(2)+.02,-.09,1.31,28,-3),(16.0,C(2)+.08,-.09,1.31,28,2),(17.8,C(3)-.02,.03,1.06,26,6),(18.6,C(3),.12,.76,25,3),(19.7,C(3)+.0,.09,.86,25,-2),(20.6,C(3),-.09,1.29,28,-5),(21.2,C(3)+.08,-.09,1.30,28,-4),
     (23.0,C(4)-.12,-.085,1.30,29,5),(25.6,C(4)+.12,-.085,1.28,29,1),(27.4,C(5)-.12,-.08,1.28,31,-7),(29.4,C(5)+.02,-.08,1.27,29,0),(30.7,C(5)+.115,.04,.86,24,0),(31.7,C(5)+.115,.03,.90,24,2),(33.8,C(6)-.02,-.03,1.18,27,6),(35.2,C(6)+.0,.05,.94,26,3),(37.6,C(6)+.02,.05,.92,26,-1),(38.6,C(6)-.03,.02,.92,26,-2),(40.1,C(6)-.085,.0,.68,25,-4),(40.9,C(6)-.075,-.01,.69,25,-5),(42.0,C(6)+.0,-.09,1.29,28,-5),(43.6,C(6)+.03,-.09,1.33,28,-6),
     (45.3,C(7)-.12,-.085,1.28,30,-3),(46.9,C(7)+.0,-.09,1.25,29,2),(48.4,C(7)+.09,-.19,.76,26,5),(50.6,C(7)+.13,-.19,.72,26,4),(52.2,C(7)+.20,-.045,.95,27,5),(54.5,C(8)+.06,.0,1.12,28,-6),(56.1,C(8)+.13,-.01,1.20,28,-4),(60.7,C(8)+.16,-.05,1.60,31,-5)]
def camera(t): return smooth(CAM,t)
#      t   sun dir x,y,z          sun colour          sky              horizon         wet gobo expo
LIGHT=[(0,  -1,-.30,.26, 2.1,1.2,.66, .14,.20,.33, .55,.36,.30, .9,0,1.0),(2.6,-1,-.34,.30, 3.6,2.25,1.22, .17,.23,.36, .95,.60,.38, .9,0,1.0),(5.4,-1,-.42,.36, 3.9,2.7,1.6, .24,.30,.42, .95,.68,.46, .9,0,1.0),
       (8,-.45,-1,.40, 4.2,3.15,2.0, .30,.37,.48, .95,.78,.58, .85,0,1.0),(11,.45,-1,.34, 4.5,3.2,1.95, .31,.39,.49, .95,.8,.6, .85,0,1.0),(15.5,-.50,-.95,.44, 4.2,3.3,2.2, .32,.41,.48, .95,.82,.6, .8,0,1.0),
       (18,-.10,-1,.40, 4.0,2.95,1.75, .30,.34,.43, .95,.76,.5, .75,0,1.0),(21,.12,-1,.38, 4.2,2.9,1.6, .29,.33,.42, .95,.74,.48, .72,0,1.0),(23.2,.22,-1,.56, 5.6,4.9,3.0, .23,.35,.30, .6,.7,.45, .7,.80,1.0),(26,.30,-1,.52, 5.4,4.2,2.3, .19,.29,.28, .6,.6,.4, .7,.80,1.0),
       (28,1,-.50,.36, 5.2,2.7,1.2, .20,.22,.30, .60,.30,.18, .65,.35,1.0),(30.6,1,-.30,.27, 3.2,1.25,.48, .11,.12,.20, .5,.22,.13, .65,0,1.0),(31.8,.9,-.30,.26, .30,.22,.26, .07,.085,.15, .16,.14,.18, .6,0,1.0),
       (34,-.35,-1,.40, .90,1.46,2.65, .085,.125,.24, .20,.27,.43, .55,0,1.0),(37.8,.10,-1,.38, .90,1.46,2.65, .070,.12,.26, .26,.42,.72, .5,0,1.0),(40.2,.50,-.88,.40, 1.10,1.70,2.90, .070,.12,.26, .62,.96,1.50, .5,0,1.0),(43.8,.25,-1,.38, .90,1.46,2.65, .075,.125,.26, .25,.40,.68, .5,0,1.0),
       (45.7,-.30,-1,.48, 1.35,2.0,2.45, .085,.165,.25, .20,.34,.43, .8,-.62,1.0),(51.7,-.70,-.90,.46, 1.6,2.1,2.4, .10,.175,.26, .28,.37,.44, .8,-.62,1.0),(54.1,-1,-.42,.30, 3.0,1.9,1.15, .20,.25,.38, .85,.55,.42, .35,0,1.0),(56.7,-1,-.46,.36, 4.1,2.85,1.65, .27,.33,.46, .98,.72,.5, .25,0,1.0),(60,-1,-.50,.40, 4.2,3.05,1.85, .30,.37,.49, .98,.76,.55, .25,0,1.0)]
# ---------------------------------------------------------------- letters pressed into the clay
FD='/home/claude/g/fonts/node_modules/@fontsource/'
def fontset(name): 
    out=[]
    for sub in('cyrillic','cyrillic-ext','latin'):
        p=f'{FD}{name}/files/{name}-{sub}-400-normal.woff2'; q=f'/home/claude/g/work/{name}-{sub}.ttf'
        if not os.path.exists(q): f=TTFont(p); f.flavor=None; f.save(q)
        out.append((q,set(TTFont(q).getBestCmap())))
    return out
def line(txt,size,track=0,name='forum',pad=0):
    """one mask per letter and where it sits; size is in world units"""
    fs=[(ImageFont.truetype(q,int(size*S)),c) for q,c in fontset(name)]; x=pad; o=[]
    for ch in txt:
        f=next((f for f,c in fs if ord(ch) in c),None)
        if f is None: raise SystemExit(f'no letter {ch!r}')
        o.append((ch,f,x)); x+=f.getlength(ch)+track*S
    w=int(x-track*S)+8+pad; h=int(size*S*1.5); m=np.zeros((h,w),np.uint8); idx=np.zeros((h,w),np.uint8); n=0
    for ch,f,X in o:
        im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((X+4,int(size*S*.15)),ch,font=f,fill=255); a=np.array(im); 
        if ch!=' ': m=np.maximum(m,a); idx[cv2.dilate(a,np.ones((5+2*pad+(8 if pad else 0),)*2))>0]=n; n+=1
    return m,idx,n
def press(m,depth,edge=5.0,blur=1.0):
    d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); u=np.clip(d/edge,0,1); return cv2.GaussianBlur((1-(1-u)**1.7)*depth*S,(0,0),blur).astype(np.float32)
class Words:
    def __init__(s,txt,x,y,size,t0,rate=.05,depth=.0115,track=.004,ink=1,kind='line',bold=0):
        s.t0,s.rate,s.kind=t0,rate,kind; m,s.idx,s.n=line(txt,size,track,pad=bold)
        if bold: K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bold+1,)*2); m=cv2.dilate(m,K)
        s.bold=bold; s.d=press(m,depth,edge=.0052*S); s.ink=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.0).astype(np.float32)*ink; h,w=m.shape
        ys=np.where(m.max(1)>127)[0]; s.x=int(px(x)-w/2); s.y=int(py(y)-(ys.min()+ys.max())/2); s.w,s.h=w,h; s.m=m
    def amt(s,t): return np.array([eo((t-s.t0-i*s.rate)/.26) for i in range(s.n)],np.float32)
class Signs:
    """the poem's first words in cuneiform, one wedge after another"""
    kind="signs"
    def __init__(s,groups,x,y,size,t0,dt):
        q='/home/claude/g/work/cun.ttf'
        if not os.path.exists(q): f=TTFont(f'{FD}noto-sans-cuneiform/files/noto-sans-cuneiform-cuneiform-400-normal.woff2'); f.flavor=None; f.save(q)
        f=ImageFont.truetype(q,int(size*S)); gap=.075*S; W=sum(f.getlength(c) for g in groups for c in g)+gap*(len(groups)-1); w,h=int(W)+20,int(size*S*1.7); m=np.zeros((h,w),np.uint8); X=6; s.idx=np.zeros((h,w),np.uint8); s.t=[]; n=0; k=0
        for g in groups:
            for c in g:
                im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((X,int(size*S*.25)),c,font=f,fill=255); a=np.array(im); m=np.maximum(m,a); cn,lab,st,ce=cv2.connectedComponentsWithStats((a>90).astype(np.uint8)); od=sorted(range(1,cn),key=lambda i:st[i][0]+.4*st[i][1])
                for j,i in enumerate(od): s.idx[cv2.dilate((lab==i).astype(np.uint8),np.ones((5,5)))>0]=n; s.t.append(t0+k*dt+j*dt*.8/max(len(od),1)); n+=1
                X+=f.getlength(c); k+=1
            X+=gap
        s.n=n; s.d=press(m,.030,edge=.017*S,blur=1.2); s.ink=np.zeros((h,w),np.float32); ys=np.where(m.max(1)>127)[0]; s.x=int(px(x)-w/2); s.y=int(py(y)-(ys.min()+ys.max())/2); s.w,s.h=w,h; s.m=m
    def amt(s,t): return np.array([eo((t-a)/.16) for a in s.t],np.float32)
CAP=dict(y=CAPY,size=.108)
def words():
    W=[Signs(['𒃻','𒅘𒁀','𒄿𒈬𒊒'],-.315,.045,.258,-1.7,.60),
       Words('Далдын далдыг үзсэн эр…',-.215,**CAP,t0=2.2,rate=.052),
       Words('Гилгамеш. Тэнцэх хүнгүй хаан.',C(1),**CAP,t0=7.1),
       Words('Шавраас төрсөн Энкиду.',C(2),**CAP,t0=13.9),
       Words('Тэд анд бололцов.',C(3),**CAP,t0=19.6),
       Words('Хуш модны ойд хамтдаа…',C(4)+.02,**CAP,t0=22.9),
       Words('Ойн сахиул Хумбаба.',C(5),**CAP,t0=27.9),
       Words('Анд минь шавар болжээ.',C(6),**CAP,t0=41.2,rate=.06),
       Words('Мөнх амийг эрэн…',C(7)-.05,**CAP,t0=45.2)]
    T=Words('ГИЛГАМЕШ',C(8)+.205,.175,.186,55.0,.13,.016,.018,bold=8); T.kind='title'; T2=Words('Номын тойм',C(8)+.205,.012,.092,56.6,.06,.010,.014,bold=3); T2.kind='title'; return W+[T,T2]
TX=C(8)-.30
class Film:
    def __init__(s):
        L=lambda n,m='r':np.load(f'work/{n}.npy',mmap_mode=m)
        s.raw,s.hp,s.tex,s.aor,s.aop,s.alb,s.wet=[L(n) for n in('raw','hp','tex','aor','aop','alb','wet')]; s.tiles={n:np.load(f'work/{n}.npy') for n in('grain','mat','matc','lapis','leaves','caust')}
        s.H=np.array(s.raw); s.AO=np.array(s.aor); s.INK=np.zeros((MH,MW),np.uint8); s.GLD=np.zeros((MH,MW),np.uint8); s.r0=int(round(py(.5))); s.r1=s.r0+S; s.words=words(); s.last={}
        hp2='work/hp2.npy'
        if not os.path.exists(hp2): np.save(hp2,cv2.resize(cv2.GaussianBlur(np.array(s.hp),(0,0),2.3),(MW//2,MH//2),interpolation=cv2.INTER_AREA))
        s.hp2=np.load(hp2)
        # rolled band: how far each row lies inside it, and the ridge squeezed up along its edge
        y=np.arange(MH); d=np.minimum(y-s.r0,s.r1-1-y).astype(np.float32); s.bw=np.clip((d+7)/14,0,1); s.bw=s.bw**2*(3-2*s.bw); s.berm=7.0*np.exp(-((d+12)/13)**2); s.a0,s.a1=s.r0-40,s.r1+40; s.x=None; s.state=None
        s.SR=PW*S/(2*math.pi)
    def cols(s,xa,xb):
        """lay down the print between two columns"""
        if xb<=xa: return
        a,b=s.a0,s.a1; w=s.bw[a:b,None]; t=np.zeros((b-a,xb-xa),np.float32); q0=int(py(.56)); t[:]=s.tex[a-q0:b-q0,xa:xb]; s.H[a:b,xa:xb]=s.raw[a:b,xa:xb]*(1-w)+(s.hp[a:b,xa:xb]+t)*w+s.berm[a:b,None]
        A,B=a//2,b//2; X,Y=xa//2,(xb+1)//2; ww=w[::2][:B-A]; s.AO[A:B,X:Y]=(s.aor[A:B,X:Y]*(1-ww)+s.aop[A:B,X:Y]*ww).astype(np.uint8)
    def setx(s,xc):
        c=int(round(px(xc))); c=min(max(c,0),MW-1); a,b=s.a0,s.a1; start=int(px(REST))
        if s.x is None or c<s.x: s.H[a:b]=s.raw[a:b]; s.AO[a//2:b//2]=s.aor[a//2:b//2]; s.x=start; s.state=None; s.last={}
        # restore what the seal bent last time, then print up to the line of contact
        e=min(s.x+int(.30*S),MW); s.H[a:b,s.x:e]=s.raw[a:b,s.x:e]; s.cols(max(s.x-2,start),c); 
        n=min(int(.30*S),MW-c); dx=np.arange(n,dtype=np.float32); R_=s.SR; cyl=np.where(dx<R_*.98,R_-np.sqrt(np.maximum(R_*R_-dx*dx,1)),1e6); bulge=.0065*S*np.exp(-((dx-.155*S)/(.045*S))**2); w=s.bw[a:b,None]; q=s.raw[a:b,c:c+n]
        s.H[a:b,c:c+n]=np.minimum(q+bulge[None]*w,cyl[None]*w+1e6*(1-w)); s.x=c
    def put(s,k,b,tag):
        """an animated panel replaces its first print (left of the seal)"""
        if s.state==(k,tag) : return
        w=round(PW*S); X=int(round(px(k*PW-PW/2))); e=min(X+w,s.x)-X
        if e<=0: return
        b=finish(b); a0,a1=s.r0,s.r1; ww=s.bw[a0:a1,None]; q0=int(py(.56)); s.H[a0:a1,X:X+e]=s.raw[a0:a1,X:X+e]*(1-ww)+(b[:,:e]+s.tex[a0-q0:a1-q0,X:X+e])*ww+s.berm[a0:a1,None]
        h=cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)*.5; A=np.clip(ao(h,(2,6,18,45))*255,0,255); e2=e//2; w2=ww[::2]; s.AO[a0//2:a0//2+S//2,X//2:X//2+e2]=(A*w2+s.aor[a0//2:a0//2+S//2,X//2:X//2+A.shape[1]]*(1-w2))[:,:e2].astype(np.uint8); s.state=(k,tag)
        if k==8: [s.last.pop(i,None) for i,w in enumerate(s.words) if w.kind=='title']
    def letters(s,t):
        for i,w in enumerate(s.words):
            a=w.amt(t); key=a.tobytes(); fill=0
            if w.kind=='title': f=np.array([eo((t-w.t0-.30-j*w.rate)/.5) for j in range(w.n)],np.float32); key+=f.tobytes()
            if a.max()<=0 and i not in s.last: continue
            if s.last.get(i)==key and w.kind!='title': continue
            y0,y1,x0,x1=w.y,w.y+w.h,w.x,w.x+w.w
            if w.kind=='title': base=s.hpb(y0,y1,x0,x1)
            else: base=s.raw[y0:y1,x0:x1]
            A=a[w.idx]
            if w.kind=='title':
                if s.last.get(i)==key: continue
                Fm=f[w.idx]; g=np.clip(w.d/w.d.max()*1.6,0,1); s.H[y0:y1,x0:x1]=base-w.d*A*(1-Fm)+Fm*np.sqrt(g)*.0052*S*(w.m>40); s.INK[y0:y1,x0:x1]=np.clip(w.ink*Fm,0,255)
                m=w.m; o=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),1).astype(np.float32)-cv2.GaussianBlur(m,(0,0),1),0,255) if w.h>.2*S else np.zeros_like(w.ink); s.GLD[y0:y1,x0:x1]=np.clip(o*Fm,0,255); s.H[y0:y1,x0:x1]+=o/255*Fm*.006*S
            else: s.H[y0:y1,x0:x1]=base-w.d*A; s.INK[y0:y1,x0:x1]=np.clip(w.ink*A,0,255)
            s.last[i]=key
    def hpb(s,y0,y1,x0,x1): q0=int(py(.56)); w=s.bw[y0:y1,None]; return s.raw[y0:y1,x0:x1]*(1-w)+(s.hp[y0:y1,x0:x1]+s.tex[y0-q0:y1-q0,x0:x1])*w+s.berm[y0:y1,None]
    def pose(s,t):
        st=lambda v,n=60:round(float(v)*n)/n
        s.setx(contact(t)); soft=lambda d,k:d-k*(1-math.exp(-d/k)) if d>0 else 0
        if 5.6<t<12.4:                                                   # Uruk: the workers walk, the king strikes his staff on the ground
            w=soft(t-6.3,.3); li=eio(seg(t,8.55,9.02))*(1-eio(seg(t,9.10,9.25))**.7); s.put(1,p1(w,li),(round(w,3),round(li,3)))
        if 12.0<t<18.2: f=eio(seg(t,12.9,15.2)); s.put(2,p2(f,max(t-12.4,0),eio(seg(t,14.75,15.75))),('f',round(t,3)))
        if 17<t<26: u=eio(seg(t,18.5,19.9)); s.put(3,p3(u),('m',round(u,4)))
        if 21.4<t<30: d=soft(min(max(t-22.3,0),4.2),.35); s.put(4,p4(d*2.0,-.26+.150*d),('w',round(d,4)))
        if 26.6<t<33.5:
            u=seg(t,27.3,29.7); u=.5*u+.5*eio(u); e=eo(seg(t,29.6,30.1)); c=eo(seg(t,31.0,31.7)); k=eio(seg(t,30.15,30.45)); s.put(5,p5(u,e,c,k),(round(u,4),round(e,3),round(c,3),round(k,3)))
        if 33.0<t<45.4: m=seg(t,35.0,37.7)**1.15; b=seg(t,38.1,40.2); s.put(6,p6(m,b),(round(m,4),round(b,4)))
        if 44.3<t<54.7:                                                  # the snake comes, waits, pulls the plant out and leaves with it
            tt=max(t-44.3,0); sn=.405*eio(seg(t,46.6,49.0))**.9+.012*math.sin((t-49)*5)*(49<t<49.8)+.62*seg(t,49.75,53.4)**1.35; bite=eo(seg(t,49.78,50.5)); s.put(7,p7(tt,-.47+.045*min(tt,7),bite,sn,seg(t,49.0,49.2)*(t<49.78),eio(seg(t,50.2,51.2))),('s',round(t,3)))
        if 53.2<t<57: u=eio(seg(t,54.8,56.1)); s.put(8,p8(u),('t',round(u,4)))
        s.letters(t)
    def warm(s,t):
        for q in(12.3,18.1,25.9,29.9,33.4,45.3,54.6,56.9):
            if q<t: s.pose(q)
    def params(s,t,w,h):
        cx,cy,fh,tl,yw=camera(t); L=keys(LIGHT,t,lambda u:np.clip(u,0,1)*0+SW(u)); sun=L[0:3]; fov=R(26); D=fh/2/math.tan(fov/2); a,b=R(tl),R(yw)
        brt=1; lam=(0,0,0); lp=(0,0,1)
        dv=np.array([math.sin(b)*math.cos(a)*1.0,-math.sin(a),math.cos(a)*math.cos(b)]); dv/=np.linalg.norm(dv)
        if t>29.4 and t<32.5: k=eo(seg(t,29.5,30.3))*(1-eio(seg(t,31.15,31.75))); fl=1+.10*math.sin(t*23)+.07*math.sin(t*37+1); lam=np.array([3.2,1.15,.28])*k*fl*.75; lp=(px(C(5)+FX5),py(-.36),.30*S)
        tgt=(px(cx),py(cy),0); cam=(tgt[0]+dv[0]*D*S,tgt[1]-dv[1]*D*S,dv[2]*D*S); k,xa,sw=engraved(t); g=L[13]
        P=[*cam,*tgt,fov,*sun,*L[3:6],*L[6:9],.055,.112*S,px(contact(t)),s.SR,.5*S,px(k*PW-PW/2),PW*S,py(0),1,L[12],g,t,*L[9:12],1,.058*S,*lp,*lam,.75,px(TX),px(xa),sw]
        return np.array(P,np.float32),D*S
    def frame(s,t,w=1920,h=1080,ss=1.0,pose=True):
        if pose: s.pose(t)
        P,D=s.params(t,w,h); W,Hh=int(w*ss),int(h*ss); T=s.tiles
        class M(ct.Structure): _fields_=[('H',fp),('AO',u8p),('INK',u8p),('WET',u8p),('ALB',u8p),('W',ct.c_int),('h',ct.c_int),('HP',fp),('MAT',fp),('MATC',u8p),('mw',ct.c_int),('table',F),('LAP',u8p),('lw',ct.c_int),('GR',fp),('gw',ct.c_int),('G1',u8p),('G2',u8p),('g1w',ct.c_int),('GLD',u8p)]
        b=lambda a:a.ctypes.data_as(u8p); m=M(_p(s.H),b(s.AO),b(s.INK),b(s.wet),b(s.alb),MW,MH,_p(s.hp2),_p(T['mat']),b(T['matc']),1024,TABLE*S,b(T['lapis']),1536,_p(T['grain']),1024,b(T['leaves']),b(T['caust']),1024,b(s.GLD))
        P2,_=s.params(t+.55/60,w,h); vel=np.empty((Hh,W,2),np.float32); o=np.empty((Hh,W,3),np.float32); z=np.empty((Hh,W),np.float32); _r.render(ct.byref(m),_p(P),W,Hh,_p(o),_p(z),0,Hh,_p(P2),_p(vel))
        q=np.empty_like(o); _r.dof(_p(o),_p(z),W,Hh,F(D),F(19*ss*w/1920),F(12*ss*w/1920),_p(q))
        q2=np.empty_like(q); _r.mblur(_p(q),_p(vel),W,Hh,_p(q2)); q=q2
        if ss!=1: q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)
        sm=cv2.resize(np.minimum(q,6),(w//4,h//4),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(np.maximum(sm-.55,0)*1.0+sm*.35,(0,0),w/4/26); bl=cv2.resize(bl,(w,h),interpolation=cv2.INTER_LINEAR); out=np.empty((h,w,3),np.uint8)
        fade=eio(seg(t,-.6,.5))*.0+1; fade*=1-eio(seg(t,59.8,60.7)); lift=(np.array([.012,.012,.020])*fade).astype(np.float32)
        _r.finish(_p(np.ascontiguousarray(q)),_p(np.ascontiguousarray(bl)),w,h,F(.80*fade),F(.13),F(.62),F(.020),ct.c_uint32(int(t*60)+7),_p(lift),out.ctypes.data_as(u8p)); return out
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[1].split(',')]; sc=float(sys.argv[2]) if len(sys.argv)>2 else 1; ss=float(sys.argv[3]) if len(sys.argv)>3 else 1; f=Film(); f.warm(ts[0]); o=[]
    for t in ts:
        a=time.time(); f.pose(t); b=time.time(); im=f.frame(t,int(1920*sc),int(1080*sc),ss,False); print(t,'pose %.2f render %.2f'%(b-a,time.time()-b),flush=True); cv2.imwrite(f'work/f{t}.png',im[...,::-1]); o.append(im)
    if len(o)>1:
        while len(o)%2: o.append(o[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)])[...,::-1],[1,91])
