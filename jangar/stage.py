# What the scenes of Sanal's chapter share: captions, light, banners, tears, and the way to look at them.
#   python e1.py sheet out.jpg 1,2,3 640 3     stills      python e1.py part i n out.mp4     frames i of n, half size
from film import *
import sys,subprocess; from math import log,exp
from joints import *; from bearer import Figs,HS
DUSK=(930,430,860,1.16,.54,(1.06,.97,.94)); HALLL=(900,400,900,1.18,.52,(1.06,1.,.90)); DAYL=(960,360,1000,1.08,.72,(1.03,1.,.95)); NIGHTL=(960,420,860,1.16,.50,(.93,.98,1.14))
def mixL(a,b,u): u=round(float(u)*30)/30; return a if u<=0 else b if u>=1 else tuple(lerp(p,q,u) for p,q in zip(a[:5],b[:5]))+(tuple(lerp(p,q,u) for p,q in zip(a[5],b[5])),)
MOTLEY=('#17151d','dots')
def flags(cols,n=16,l=420,w=230,h=140,tag=''):   # a banner on its pole, n pictures of the cloth in the wind; the foot of the pole at 0,0
    def one(i):
        def go(c): c.cord([(0,0),(0,-l)],9,BRWN,tw=False); c.fill(circ(0,-l-10,11),GOLD,INK,2.6,h=7,r=9,tex='silk',gloss=1.); banner(c,-l+10,cols,2*pi*i/n,w,h)
        return mk(f'flag{cols}{l}{w}{h}{tag}{i}/{n}',w+90,l+60,w+50,l+40,go)
    F=[one(i) for i in range(n)]; return lambda t:F[int(t*n*.8)%n]
def yellow(l=170):
    return lambda c:(c.fill(cr([(-6,-10),(-9,-l*.5),(4,-l),(13,-l+4),(7,-l*.5),(6,-10)]),'#f0c23c',INK,3,h=7,r=7,tex='silk',gloss=1.),c.cord([(-1,-20),(-1,-l*.55),(6,-l+22)],2.2,'#fff0b0',tw=False),c.fill(limb([(-16,-9),(16,-9)],[5,5]),RED,GOLD,2.4,h=5,r=5,tex='silk'),c.cord([(0,-6),(0,22)],8,DRED))
YSWORD=held('ysw',80,250,40,200,yellow()); HELM=held('helm',190,200,110,150,lambda c:(c.push(0,84),hat(c,'dark',NAVY),c.pop()))
SCAB=held('scab',60,200,30,20,lambda c:(c.fill(limb([(0,0),(-4,80),(-16,158)],[8,8,6]),DRED,GOLD,3,h=6,r=8,tex='silk'),c.fill(limb([(-14,-2),(14,-2)],[5,5]),RED,GOLD,2.4,h=5,r=5,tex='silk'),c.cord([(0,-4),(2,-28)],8,DRED)))        # Khongor's yellow sword, in its sheath
SDAG=held('sdag',50,120,25,34,lambda c:(c.fill(limb([(0,0),(0,56)],[8,4]),INK,GOLD,3,h=6,r=7,tex='silk'),c.fill(limb([(-11,-2),(11,-2)],[4.5,4.5]),GOLD,INK,2.2,h=4,r=4,tex='silk'),c.cord([(0,-4),(0,-24)],8,'#4a5266')))   # Gumbe's dagger
TORN=held('torn',70,56,35,28,lambda c:(c.fill(cr([(-22,1),(-9,-10),(8,-9),(23,0),(8,10),(-10,9)]),'#f6ecd4','#2a1c24',3.4,h=7,r=7),c.cord([(-24,1),(-31,-5)],2.2,'#2a1c24',tw=False),c.cord([(23,0),(31,5)],2.2,'#2a1c24',tw=False)))      # where a spear was: the felt is torn, and the wool shows
SEWN=held('sewn',70,56,35,28,lambda c:(c.cord([(-26,0),(26,0)],3,'#5a3a34',tw=False),[c.cord([(x-5,-10),(x+5,10)],4.2,'#f2c33c') for x in(-19,-6.5,6,18.5)]))       # and sewn with gold
ROLL=held('roll',110,130,55,30,lambda c:(c.fill(cr([(-34,-6),(34,-6),(38,40),(30,82),(10,74),(-8,84),(-28,76),(-38,38)]),'#17151d',GOLD,3.4,h=7,r=12),[c.fill(circ(x,y,6.5),GOLD,h=4,r=5,tex='silk') for x,y in((-16,22),(14,34),(-8,54),(20,60))],c.fill(limb([(-36,-8),(36,-8)],[13,13]),'#17151d',GOLD,3.4,h=11,r=12),[c.cord([(x,-21),(x,5)],4,RED) for x in(-18,18)]))      # the khan's banner, tied behind the saddle
HURT=((108,-2,.5),(80,20,-.4),(104,34,.2)); BACK=((TORN,-30,-72,.7),(TORN,-20,-40,-.5))      # where the spears were: on the horse's chest, and on his back
def load(*marks): return ((ROLL(1),-78,-48,.05,'horse','roll',1.),)+tuple((m(1),x,y,r,'horse','over',1.) for m in marks for x,y,r in HURT)
def loaded(f,X,Y,r,k,m=None):          # the same on a baked galloping horse; X,Y: where its rider sits
    T=T_(X,Y,r,k*1.02); f.b(ROLL(1),*T.at(-66,16),k*.92,r+.05,sh=.3); m and [f.b(m(1),*T.at(x-2,y+46),k*.8,r+q,sh=.2) for x,y,q in HURT]
def tear(s,f,o,t,t0,px=20,py=-40,k=1.,run=30,fall=1.):      # a tear: along the cheek, then down
    u=t-t0
    if not 0<u<1.6: return
    d=lambda:drop('#7cc6e8'); s.tr=getattr(s,'tr',None) or d(); X,Y=on(o,'head',px,py); K=o['head'].k; a=float(ss(0,1.0,u)); v=max(0.,u-1.0); f.b(s.tr,X,Y+(run*a+420*v*v*fall)*K,.42*K*k*min(1,.3+u*2),a=min(1,u*6)*float(1-ss(.35,.6,v)),sh=.2)
def burst(f,x,y,u,k=1.,n=9,col='#c79a78'):
    if not 0<u<1: return
    Q_=puff(col)
    for i in range(n): s_=(i/(n-1)-.5)*2; f.b(Q_,x+s_*(150+230*(1-(1-u)**2))*k,y-(26+34*(i%3))*u*k,k*(.35+.65*u),u*2+i,.9*(1-u)**1.3,sh=.1)
def cams(t,*ks):                        # (time, x, y, zoom), soft between; two keys at one time are a cut
    if t<=ks[0][0]: return ks[0][1:]
    for a,b in zip(ks,ks[1:]):
        if t<b[0]: u=float(ss(a[0],b[0],t)); return (lerp(a[1],b[1],u),lerp(a[2],b[2],u),exp(lerp(log(a[3]),log(b[3]),u)))
    return ks[-1][1:]
class Film_:
    DUR=10.; CAPS=(); CUTS=()
    def __init__(s): s.band=bandp('#2a3a50',GOLD); s.caps=[(capt(a),t0,t1) for a,t0,t1 in s.CAPS]; s.make()
    def edge(s,f,sp,*L):                # soft cloth close to the camera, moving a little more than the picture
        c=f.cam; z=1+(c[2]-1)*.5; ox=(960-c[0])*.55; f.cam=(960,425,1.)
        for x,y,k,m in L: f.b(sp,x+ox,y,k*z,sh=0,sx=m)
        f.cam=c
    def frame(s,t):
        f=Fr(PH); L=s.pic(f,t); f.cam=(960,425,1.); f.im[:PH]=cv2.multiply(f.im[:PH],cine.lightmap(L),scale=1/128.); f.h=H; f.im[PH:]=s.band
        for C,t0,t1 in s.caps:
            al=float(1-ss(t1-.25,t1,t))
            if al>0 and t>t0:
                for r,y,dl,_ in C:
                    u=t-t0-dl
                    if u>0: (f.b(r,960,y,t=u*1.25,a=al,soft=.3) if u*1.25<float(r.R.max())+.4 else f.b(r.full,960,y,a=al,sh=0))
        return f.im
def main(C):
    if sys.argv[1]=='sheet':
        S=C(); ts=[float(x) for x in sys.argv[3].split(',')]; w=int(sys.argv[4]) if len(sys.argv)>4 else 640; c=int(sys.argv[5]) if len(sys.argv)>5 else 3; I=[]
        for t in ts: x=cv2.resize(S.frame(t),(w,w*9//16),interpolation=cv2.INTER_AREA); x=np.ascontiguousarray(x); cv2.putText(x,f'{t:.2f}',(6,18),0,.5,(255,255,255),1); I.append(x)
        while len(I)%c: I.append(np.zeros_like(I[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)])[:,:,::-1],[1,90])
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]); N=int(round(C.DUR*60)); a,b=N*i//n,N*(i+1)//n; S=C(); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','60','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for j in range(a,b): p.stdin.write(cv2.resize(S.frame(j/60),(960,540),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
