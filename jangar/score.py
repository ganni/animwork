# Original score for the Jangar film, all sounds synthesised here: bowed khuur, two-string tovshuur, overtone singing, flute, choir, drums, hooves.
# 80 bpm, one bar = 3 s, so a scene is 4 bars and a chapter card 2.
import numpy as np, sys, wave
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
from functools import lru_cache
SR=48000; T=846; N=(T+6)*SR; BEAT=.75; rng=np.random.default_rng(7)
dry=np.zeros((2,N),np.float32); wet=np.zeros((2,N),np.float32)
hz=lambda m:440*2**((m-69)/12)
def flt(x,kind,f,o=2): return sosfilt(butter(o,np.array(f)/(SR/2) if not np.isscalar(f) else f/(SR/2),kind,output='sos'),x)
def env(n,a,r,hold=None):
    e=np.ones(n); a=min(int(a*SR),n//2); r=min(int(r*SR),n-a); e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2; e[n-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2; return e
@lru_cache(None)
def voice(ins,m,d):
    f=hz(m); q=np.random.default_rng(int(m*10)+len(ins))
    if ins=='felt':
        n=int((min(d,3)+2.2)*SR); t=np.arange(n)/SR; x=0
        for k,a in enumerate((1,.42,.20,.09,.05,.03,.015),1): x=x+a*np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*t+q.random()*.3)*np.exp(-t*(1.0+.55*k)*(f/260)**.35)
        th=flt(q.normal(size=n),'low',420)*np.exp(-t*60)*.9; x=x*(1-np.exp(-t*260))+th; return x*env(n,.001,.6)*.42
    if ins=='pluck':
        n=int(3.0*SR); p=int(SR/f); b=flt(q.uniform(-1,1,p*3),'low',min(5200,f*9))[p:2*p]; b-=b.mean(); K=n//p+1; rows=np.empty((K,p)); g=.9965**(f/150)
        for i in range(K): rows[i]=b; b=g*(.5*b+.25*np.roll(b,1)+.25*np.roll(b,-1)) if i%2 else g*b
        x=rows.ravel()[:n]; t=np.arange(n)/SR; return flt(x,'high',90)*env(n,.0015,.8)*(np.exp(-t*.8))*.75
    if ins in('strings','low'):
        n=int((d+1.6)*SR); t=np.arange(n)/SR; x=np.zeros((2,n)); 
        for v in range(5):
            vb=.0032*np.sin(2*np.pi*(4.6+q.random()*.9)*t+q.random()*6)*np.clip(t-.4,0,1); ph=2*np.pi*np.cumsum(f*(1+(v-2)*.0021+vb))/SR+q.random()*6; s=0
            for k in range(1,min(16,int(9000/f))+1): s=s+np.sin(k*ph)/k**(1.45 if ins=='strings' else 1.25)
            p=.15+.175*v; x[0]+=s*np.cos(p*np.pi/2); x[1]+=s*np.sin(p*np.pi/2)
        return x*env(n,.55 if ins=='strings' else .12,1.5)*.11
    if ins=='stac':
        n=int(.55*SR); t=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*k*(1+j*.003)*t+q.random()*6)/k**1.2 for k in range(1,12) if f*k<9000 for j in(-1,1)); return s*np.exp(-t*8)*(1-np.exp(-t*170))*.26
    if ins=='reed':
        n=int((d+.35)*SR); t=np.arange(n)/SR; vb=.0065*np.sin(2*np.pi*5.1*t)*np.clip((t-.35)*1.6,0,1)-.018*np.exp(-t*14); ph=2*np.pi*np.cumsum(f*(1+vb))/SR; x=sum(a*np.sin(k*ph) for k,a in enumerate((1,.28,.42,.12,.17,.05,.06),1)); br=flt(q.normal(size=n),'band',(f*1.2,min(f*6,9000)))*.10; return (x*.5+br)*env(n,.09,.32)*(.86+.14*np.sin(2*np.pi*5.1*t+1))*.42
    if ins=='choir':
        n=int((d+2)*SR); t=np.arange(n)/SR; x=np.zeros((2,n))
        for v in range(4):
            ph=2*np.pi*np.cumsum(f*(1+(v-1.5)*.003+.004*np.sin(2*np.pi*(4.2+q.random())*t+v)))/SR+q.random()*6
            s=sum(np.sin(k*ph)*(np.exp(-((f*k-620)/190)**2)+.55*np.exp(-((f*k-1050)/210)**2)+.16*np.exp(-((f*k-2700)/400)**2)+.10/k) for k in range(1,int(3400/f)+1)); x[v%2]+=s; x[1-v%2]+=s*.45
        return x*env(n,.9,1.9)*.16
    if ins=='glass':
        n=int(4.5*SR); t=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*dc) for r,a,dc in((1,1,1.1),(2.76,.30,2.2),(5.4,.12,4),(1.003,.6,1.0)))*(1-np.exp(-t*500))*.26
    if ins=='sub':
        n=int((d+.5)*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.38*np.sin(4*np.pi*f*t)+.16*np.sin(6*np.pi*f*t))*env(n,.12,.5)*.40
def kick(kind):
    if kind=='boom': n=int(1.9*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*16))/16*1.6))*np.exp(-t*2.8)+flt(rng.normal(size=n),'low',900)*np.exp(-t*34)*.9; return np.tanh(x*1.5)*.8
    if kind=='frame': n=int(.8*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*(98*t+26*(1-np.exp(-t*30))/30))*np.exp(-t*8)+flt(rng.normal(size=n),'band',(300,2600))*np.exp(-t*40)*.8)*.62
    if kind=='tap': n=int(.25*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*310*t)*np.exp(-t*42)*.5+flt(rng.normal(size=n),'band',(1500,6500))*np.exp(-t*60))*.42
    if kind=='sand': n=int(.22*SR); t=np.arange(n)/SR; return flt(rng.normal(size=n),'high',4200)*np.sin(np.pi*np.clip(t/.2,0,1))**2*.20
DR={k:[kick(k) for _ in range(4)] for k in('boom','frame','tap','sand')}
def add(x,t,g=1.,pan=0.,send=.3):
    i=int(t*SR)
    if i<0 or i>=N: return
    if x.ndim==1: a=(pan+1)*np.pi/4; x=np.stack([x*np.cos(a),x*np.sin(a)])*1.2
    n=min(x.shape[1],N-i); dry[:,i:i+n]+=(x[:,:n]*g).astype(np.float32); wet[:,i:i+n]+=(x[:,:n]*g*send).astype(np.float32)
def note(ins,t,m,d,v,pan=0,send=.35): add(voice(ins,round(m,2),round(d,3)),t+rng.normal()*.004,v*(1+rng.normal()*.05),pan,send)
def hit(k,t,v,pan=0,send=.25): add(DR[k][rng.integers(4)],t+rng.normal()*.003,v*(1+rng.normal()*.07),pan,send)

SCALE={'m':[0,3,5,7,10],'M':[0,2,4,7,9],'d':[0,1,5,7,8]}
deg=lambda root,md,d:root+12*(d//5)+SCALE[md][d%5]
# chords, in semitones above the key note
CHD={'i':(0,3,7),'I':(0,4,7),'o':(0,7,12),'iv':(5,8,12),'IV':(5,9,12),'v':(7,10,14),'V':(7,11,14),'III':(3,7,10),'VI':(8,12,15),'VII':(10,14,17),'vi':(9,12,16),'ii':(2,5,9),'bII':(1,5,8)}
@lru_cache(None)
def khuur(ms,ds,gl=.09):      # one bowed phrase: notes joined by slides, two strings an octave apart, wooden body
    D=sum(ds); n=int((D+.7)*SR); t=np.arange(n)/SR; q=np.random.default_rng(len(ms)*7+int(ms[0]*3)); e=np.concatenate([[0],np.cumsum(ds)]); pit=np.full(n,float(ms[0])); am=np.zeros(n)
    for m,a,b in zip(ms,e[:-1],e[1:]):
        w=1/(1+np.exp(-np.clip((t-a)/(gl/5),-40,40))); pit=pit*(1-w)+m*w; am=np.maximum(am,np.clip((t-a+.03)/.10,0,1)*np.clip((b+.10-t)/.16,0,1)*(.80+.20*np.exp(-(t-a).clip(0)*3)))
    vb=.22*np.sin(2*np.pi*5.3*t+.6*np.sin(t*1.7))*np.clip(np.interp(t,np.sort(np.concatenate([e,e[:-1]+.35])),[0,1]*len(ds)+[0]),0,1)
    f=440*2**((pit+vb-69)/12); ph=2*np.pi*np.cumsum(f)/SR; x=np.zeros(n)
    for k in range(1,22): x+=np.sin(k*ph+q.random()*6)/k**1.02*(f*k<7500)
    x+=.30*sum(np.sin(k*ph*.5+q.random()*6)/k for k in range(1,12))
    y=.55*flt(x,'low',900)+1.0*flt(x,'band',(280,520))+.75*flt(x,'band',(950,1500))+.30*flt(x,'band',(2300,3300)); y+=flt(q.normal(size=n),'band',(1500,5200))*.05
    return y*am*env(n,.03,.4)*.20
@lru_cache(None)
def khoomii(m,seq,step):     # a low sung drone with a whistled overtone that picks out a tune
    n=int((len(seq)*step+1.4)*SR); t=np.arange(n)/SR; f=hz(m)*(1+.003*np.sin(2*np.pi*4.7*t)); ph=2*np.pi*np.cumsum(f)/SR; cen=np.interp(t,[i*step+j for i in range(len(seq)) for j in(.06,step-.02)],[s for s in seq for _ in(0,1)]); x=np.zeros(n)
    for k in range(1,26):
        a=.55/k**.9*(np.exp(-((k*hz(m)-420)/260)**2)+.25)+.62*np.exp(-((k-cen)/.42)**2); x+=np.sin(k*ph)*a
    return np.tanh(x*.9)*env(n,.5,1.2)*(.92+.08*np.sin(2*np.pi*4.7*t))*.34
@lru_cache(None)
def flute(m,d):
    n=int((d+.4)*SR); t=np.arange(n)/SR; q=np.random.default_rng(int(m)); f=hz(m)*(1+.006*np.sin(2*np.pi*4.9*t)*np.clip((t-.3)*2,0,1)-.02*np.exp(-t*20)); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+.22*np.sin(2*ph)+.10*np.sin(3*ph)+flt(q.normal(size=n),'band',(hz(m)*.9,min(hz(m)*4,9000)))*.22)*env(n,.09,.35)*(.9+.1*np.sin(2*np.pi*4.9*t))*.34
@lru_cache(None)
def tov(m,s):      # a plucked gut string on a wooden box
    n=int(1.5*SR); f=hz(m); p=int(round(SR/f)); q=np.random.default_rng(int(m*9)+s); b=flt(q.uniform(-1,1,p*3),'low',min(4200,f*11))[p:2*p]; b-=b.mean(); K=n//p+1; R_=np.empty((K,p)); g=.989**(f/150)
    for i in range(K): R_[i]=b; b=g*(.5*b+.25*np.roll(b,1)+.25*np.roll(b,-1)) if i%2 else g*b
    t=np.arange(n)/SR; x=R_.ravel()[:n]; x=x+.8*flt(x,'band',(210,420)); return flt(x,'high',85)*env(n,.0012,.3)*np.exp(-t*2.0)*.62
def whoosh(t,v=1.):
    n=int(2.4*SR); u=np.arange(n)/SR; e=np.exp(-((u-1.15)/.42)**2); a=flt(rng.normal(size=n),'band',(350,2400))*e; w=np.clip(u/2.3,0,1); add(np.stack([a*np.cos(w*np.pi/2),a*np.sin(w*np.pi/2)]),t-.9,.30*v,0,.4)
def tune(ins,t,root,md,mel,v,pan=0,send=.5):
    if ins=='khuur':
        ph=[]; b=0
        def out(p):
            if p: add(khuur(tuple(deg(root,md,d) for _,d,_ in p),tuple(l*BEAT for *_,l in p)),t+p[0][0]*BEAT,v,pan,send)
        for d,l in mel:
            if d is None: out(ph); ph=[]
            else: ph.append((b,d,l))
            b+=l
        out(ph); return
    b=0
    for d,l in mel:
        if d is not None:
            m=deg(root,md,d); add(flute(m,l*BEAT*.95),t+b*BEAT,v,pan,send) if ins=='flute' else note(ins,t+b*BEAT,m,l*BEAT*.97,v,pan,send)
        b+=l
near=lambda ms,lo:sorted((m-lo)%12+lo for m in ms)
def pads(t,root,ch,v,ins='strings',lo=50):
    for i,c in enumerate(ch):
        for m in near([root+x for x in CHD[c]],lo): note(ins,t+i*3,m,3.,v,0,.5)
def bass(t,root,ch,v,puls=0):
    for i,c in enumerate(ch):
        m=(root+CHD[c][0]-29)%12+29; note('sub',t+i*3,m,2.8,v,0,.05)
        if puls: [note('low',t+i*3+k*.375,m+12*(k%4==3),.28,v*(.9 if k%2 else 1.1)*.8,0,.12) for k in range(8)]
STR={1:'x...x...x.x.x...',2:'x.xxx.xxx.xxx.xx',3:'x..x..x.x..x..x.',4:'x.x.x.x.x.x.x.x.'}
def strum(t,root,ch,v,p):    # tovshuur: two strings a fourth apart, played with the hand's gallop
    for i,c in enumerate(ch):
        r=(root+CHD[c][0]-45)%12+45
        for k,h in enumerate(STR[p]):
            if h=='x': g=v*(1.15 if k%4==0 else .72)*(1+rng.normal()*.07); u=t+i*3+k*.1875+rng.normal()*.004; add(tov(r,k%3),u,g,-.28,.22); add(tov(r+(7 if (k//4)%2==0 else 12),k%3),u+.012,g*.8,-.18,.22)
def arp(ins,t,root,ch,v,pat,lo=62,step=.375):
    for i,c in enumerate(ch):
        ns=near([root+x for x in CHD[c]],lo); ns+= [x+12 for x in ns]
        for k in range(round(3/step)):
            p=pat[k%len(pat)]
            if p is not None: note(ins,t+i*3+k*step,ns[p],step*2,v*(1.1 if k%4==0 else .85),.3*np.sin(k*1.7),.4)
BT_={1:'b.......s...s...',2:'b..t..f.b...f.t.',3:'b.tfb.tfb.tfb.tf',4:'b.fbt.fbb.fbtfft',5:'f..tf.t.f..tf.tt',6:'t...s...t.t.s...'}
def drums(t,bars,p,v):
    for i in range(bars):
        for k,c in enumerate(BT_[p]):
            if c!='.': hit({'b':'boom','f':'frame','t':'tap','s':'sand'}[c],t+i*3+k*.1875,v*{'b':.85,'f':.62,'t':.36,'s':.6}[c],{'t':.4,'f':-.25,'s':.5}.get(c,0))
def hoof(seed):
    n=int(.12*SR); t=np.arange(n)/SR; q=np.random.default_rng(seed); return (np.sin(2*np.pi*(150+20*seed)*t*(1-t*1.5))*np.exp(-t*48)+flt(q.normal(size=n),'band',(300,1500))*np.exp(-t*75)*.7)*.6
HF=[hoof(i) for i in range(4)]
def hooves(t,a,b,v=.3,n=1):
    for r in range(n):
        u=a+r*.11
        while u<b:
            e=min(1,(u-a)/.9+.2,(b-u)/.9); [add(HF[(j+r)%4],t+u+o,v*e*g*(.7 if r else 1),.35*np.sin(u*.7+r*2),.18) for j,(o,g) in enumerate(((0,.7),(.10,.85),(.19,1.)))]; u+=.46+.012*np.sin(u*3+r)
def crackle(t,a,b,v=.2):
    n=int((b-a)*SR); q=np.random.default_rng(int(t)+3); x=flt(q.normal(size=n),'band',(180,700))*.10+flt((q.random(n)<22/SR)*q.normal(size=n)*18,'band',(900,6000)); add(x*env(n,.8,.8),t+a,v,.1,.1)
def water(t,a,b,v=.2):
    n=int((b-a)*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t)+9); add(flt(q.normal(size=n),'band',(250,1900))*(.45+.55*np.sin(2*np.pi*u/3.1)**2)*env(n,1,1),t+a,v*.5,0,.2)
def boom(t,v=.8): hit('boom',t,v,0,.4)
def clang(t,v=.3): [add(voice('glass',m,1),t,v*g,p,.5) for m,g,p in((87,.5,-.2),(92.4,.4,.2),(75.3,.5,0))]
# ---- the tunes (degree of a five-note scale, beats)
_=None
JT=[(0,1.5),(1,.5),(2,1),(3,1),(5,2),(4,1),(3,1),(4,1.5),(3,.5),(2,1),(1,1),(0,3),(_,1),(3,1.5),(4,.5),(5,1),(7,1),(6,2),(5,1),(4,1),(3,1),(4,1),(2,1),(1,1),(0,4)]; J1,J2=JT[:12],JT[12:]
BU=[(4,1),(3,.5),(4,.5),(5,2),(4,1),(3,1),(2,2),(3,1),(2,.5),(3,.5),(4,1),(2,1),(1,3),(_,1)]; BV=[(5,1),(6,.5),(5,.5),(7,2),(6,1),(5,1),(4,2),(3,1),(4,.5),(5,.5),(4,1),(2,1),(0,4)]
GR=[(5,3),(4,1),(3,2),(2,2),(3,3),(1,1),(0,4)]; GS=[(2,2),(3,1),(2,1),(1,4),(_,1),(0,1),(1,1),(2,1),(0,4)]
RI=[(0,.5),(0,.5),(2,.5),(3,.5),(2,1),(0,1),(3,.5),(3,.5),(4,.5),(5,.5),(4,1),(2,1),(5,1),(4,.5),(3,.5),(4,1),(2,1),(1,1),(2,.5),(1,.5),(0,2)]
DK=[(0,3),(1,1),(0,4),(2,2),(1,2),(0,4)]; LV=[(2,1.5),(3,.5),(4,2),(3,1),(2,1),(1,2),(2,1.5),(4,.5),(5,2),(4,1),(2,1),(0,2)]
PL=[(0,.5),(2,.5),(3,.5),(2,.5),(4,1),(3,1),(2,.5),(3,.5),(2,.5),(1,.5),(0,2),(3,.5),(4,.5),(5,.5),(4,.5),(3,1),(2,1),(1,.5),(2,.5),(1,.5),(0,.5),(0,2)]
from film import FILM
S={}; u=0
for n,c in FILM: S[n]=u; u+=c.dur
for n in S:
    if S[n]: whoosh(S[n]+.35,.62 if n[0]!='x' else .8)
O=(0,2,1,3,2,4,3,1); Q=(0,None,2,None,4,None,3,None)
def sc(n,key,md,ch,I,mel=None,ins='khuur',o=0,mv=.55,st=0,dr=0,pad='strings',ar=None,pat=O,puls=0,hv=None,lo=50):
    t=S[n]; ch=ch.split(); pads(t,key,ch,.34*I+.14,pad,lo); bass(t,key,ch,.34*I+.12,puls)
    if st: strum(t,key,ch,.30*I+.26,st)
    if dr: drums(t,len(ch),dr,.30+.6*I)
    if ar: arp(ar,t,key,ch,.28*I+.15,pat,69 if ar=='glass' else 60)
    if mel: tune(ins,t,key+o,md,mel,mv,.12)
    if hv: hooves(t,hv[0],hv[1],.32,hv[2] if len(hv)>2 else 1)
def card(n,key,md='m',v=.6):
    t=S[n]; pads(t,key,['i' if md!='M' else 'I']*2,.26,'strings',50); note('sub',t,(key-29)%12+29,5.6,.34,0,.05); boom(t+.8,.6); add(khoomii((key-38)%12+38,(6,8,9,8,10,9,8,8),.62),t+.5,.30,0,.5)
    for k,d in enumerate((0,2,3,5)): add(tov(deg((key-50)%12+50,md,d),k%3),t+.9+k*.1875,.55,-.2+.13*k,.5)
D,E,G,A,C,F,B=62,64,55,57,60,65,59
# ---- opening
t=0; [note('strings',0,m,11,.34,0,.6) for m in(38,50,57)]; crackle(0,0,12,.55); add(khoomii(38,(6,6,8,9,8,7,6,6),1.4),.4,.42,0,.6); strum(S['o1']+6,D,['i','i'],.5,1); strum(S['o1']+1.5,D,['i'],.34,1)
sc('o2',D,'m','i VII VI i',.85,J1,o=-12,mv=.85,st=2,dr=3,puls=1,hv=(5,11.5,2)); tune('strings',S['o2'],D+12,'m',J1,.42); boom(S['o2']+.6,1.)
card('x1',D)
sc('a1',D,'d','i bII i bII',.72,DK,'low',-24,.7,dr=4,pad='choir'); crackle(S['a1'],0,12,.5); tune('khuur',S['a1']+6,D-12,'m',GS[:4],.5)
sc('a2',D,'m','i VII VI VII',.70,RI,o=-12,mv=.75,st=2,dr=3,hv=(.4,11.5)); [boom(S['a2']+x,.9) for x in(6.6,7.8,9)]
sc('a3',D,'m','i VI iv V',.74,RI,'strings',12,.5,st=3,dr=4,puls=1)
sc('a4',D,'m','i iv VI V',.45,GR,o=-12,mv=.62,dr=6)
sc('a5',D,'m','i VII iv v',.62,J1,o=-12,mv=.6,st=2,dr=2,hv=(.3,6.4,2)); clang(S['a5']+9.,.2)
sc('a6',D,'m','VI III iv i',.36,GR,'flute',12,.42,ar='felt',pat=Q); hooves(S['a6'],.3,3.6,.18)
sc('a7',D,'m','VI VII i i',.70,J2,o=-12,mv=.8,st=1,dr=2); tune('choir',S['a7'],D,'m',J2,.34); boom(S['a7']+9,.9)
card('x2',G+12,'M')
sc('b1',G+12,'M','I IV I V',.55,BU,'flute',12,.44,st=2,dr=5)
sc('b2',G+12,'M','I vi IV I',.45,BV,o=-12,mv=.62,ar='glass'); water(S['b2'],0,12,.5)
sc('b3',G+12,'M','I V vi IV',.58,PL,'strings',0,.5,st=1,dr=5); [clang(S['b3']+.9+i*.75,.10) for i in range(6)]
sc('b4',G+12,'M','vi IV I V',.36,LV,o=-12,mv=.6,ar='glass',pat=Q,pad='choir')
sc('b5',G+12,'M','I IV V I',.62,PL,'khuur',0,.5,st=2,dr=5)
card('x3',C)
sc('c1',C,'m','i VI III VII',.42,GR,'flute',12,.40,ar='glass',pad='choir')
sc('c2',C,'m','i VII VI VII',.74,J1,o=-12,mv=.8,st=2,dr=3,hv=(.3,11.4))
sc('c3',C,'m','i i VII i',.62,PL,'low',-12,.7,st=3,dr=2); boom(S['c3']+2.4,1.); boom(S['c3']+7.9,1.); clang(S['c3']+7.9,.3)
sc('c4',C,'m','i VI III VII',.52,LV,o=-12,mv=.7,st=1,hv=(.3,5.8))
sc('c5',C,'m','i VII III i',.72,J2,o=-12,mv=.75,st=2,dr=3,hv=(.2,6.2))
card('x4',E)
sc('d1',E,'m','i III VII iv',.46,LV,o=-12,mv=.6,st=1)
sc('d2',E,'m','i VI iv V',.74,RI,'strings',0,.5,st=3,dr=4,puls=1)
sc('d3',E,'m','i iv VI III',.32,GR,o=-12,mv=.7,ar='felt',pat=Q)
sc('d4',E,'d','i bII i bII',.62,DK,'low',-12,.8,dr=2,pad='choir'); water(S['d4'],0,12,.7)
sc('d5',G+12,'M','I IV I V',.42,PL,'flute',12,.40,st=2,dr=6)
sc('d6',E,'m','VI III VII i',.38,LV,o=0,mv=.55,ar='glass',pat=Q)
sc('d7',G+12,'M','I V IV I',.70,BU,'khuur',0,.55,st=2,dr=5,hv=(6.5,11.5,2))
card('x5',D)
sc('e1',D,'m','i iv VII i',.44,J1,o=-12,mv=.6,st=1,dr=6)
sc('e2',D,'d','i i bII i',.40,DK,'flute',12,.36,pad='choir',ar='glass',pat=Q,hv=(.2,4)); boom(S['e2']+6.1,.9)
sc('e3',D,'m','i VII VI VII',.78,RI,o=-12,mv=.75,st=2,dr=3,puls=1,hv=(.2,11.5,3))
sc('e4',D,'m','i iv VI VII',.80,J2,'strings',12,.55,st=3,dr=4,puls=1,hv=(6.4,11.6,2))
card('x6',A)
sc('f1',A,'d','i bII i i',.46,DK,'low',-12,.8,st=1,dr=6)
sc('f2',A,'m','i iv VI V',.44,GS,o=0,mv=.6,hv=(6.3,11,1))
sc('f3',A,'m','VI III iv i',.32,GR,'khuur',0,.55,ar='felt',pat=Q); [hit('frame',S['f3']+x,.7) for x in(1.3,1.7,2.8,3.2)]
sc('f4',A,'m','i VII VI III',.72,J1,'khuur',0,.7,st=2,dr=3); water(S['f4'],6.2,11.8,.5)
card('x7',D)
sc('g1',D,'m','VI III iv V',.42,GR,o=-12,mv=.6,ar='glass',pat=Q); hooves(S['g1'],6.1,11.4,.26,3)
sc('g2',D,'d','i bII i bII',.46,GS,'flute',12,.38,ar='felt',pad='choir',dr=6); clang(S['g2']+1.2,.22)
sc('g3',D,'m','i VII VI VII',.82,RI,o=-12,mv=.72,st=2,dr=3,puls=1,hv=(.9,6.2,3)); boom(S['g3']+.8,1.)
sc('g4',D,'d','i bII VII i',.66,DK,'low',-12,.8,st=3,dr=4,puls=1); crackle(S['g4'],0,6,.8)
sc('g5',D,'m','i iv VI i',.34,GS,'flute',12,.36,ar='glass',pat=Q,dr=6)
card('x8',G+12,'M')
sc('h1',G+12,'M','I vi IV V',.44,PL,'flute',12,.42,st=1,dr=6); boom(S['h1']+.8,.9); boom(S['h1']+2.3,.8)
sc('h2',G+12,'M','I IV vi V',.60,BU,'khuur',-12,.7,st=2,dr=5,hv=(.2,6,2))
sc('h3',G+12,'M','vi vi IV I',.52,PL,'strings',0,.45,st=3,dr=2)
card('x9',D)
sc('i1',D,'m','i VI iv i',.28,GR,o=-12,mv=.75); hooves(S['i1'],1.2,7,.18)
sc('i2',D,'d','i i bII bII',.58,DK,'low',-24,.9,dr=1,pad='choir'); [boom(S['i2']+x,.5+.06*i) for i,x in enumerate((5,6.5,8,9.5,10.25,11))]
sc('i3',D,'m','i VI iv VII',.88,J2,'strings',12,.6,st=3,dr=4,puls=1); tune('khuur',S['i3'],D-12,'m',J2,.6)
sc('i4',D,'d','i bII i i',.46,GR,o=-12,mv=.75,pad='choir'); crackle(S['i4'],6,12,.8); [clang(S['i4']+x,.12) for x in(.9,2.1,3.3,4.5)]
sc('i5',G+12,'M','I vi IV V',.38,BU,'flute',12,.40,st=1); clang(S['i5']+7.4,.14)
sc('i6',D,'m','VI III iv i',.36,GS,o=-12,mv=.75,ar='felt',pat=Q,hv=(5.6,8.5))
sc('i7',D,'m','i iv i VI',.32,GR,'flute',12,.34,pad='choir',ar='glass',pat=Q)
sc('i8',D,'m','VI VII i III',.84,J2,o=-12,mv=.8,st=2,dr=3,puls=1); tune('choir',S['i8'],D,'m',J2,.40)
card('x10',E)
sc('j1',E,'d','i bII i VII',.66,DK,'low',-12,.8,st=3,dr=4,hv=(.2,6.2))
sc('j2',E,'m','i VII VI VII',.92,J1,o=-12,mv=.8,st=2,dr=3,puls=1,hv=(.2,11.6,3)); tune('strings',S['j2'],E+12,'m',J1,.5)
sc('j3',E,'m','i VI iv V',.44,GS,o=-12,mv=.62,st=1); boom(S['j3']+2.3,1.); clang(S['j3']+2.3,.3); [clang(S['j3']+6.3+i*.588,.2) for i in range(9)]
sc('j4',E,'m','i iv VI i',.42,LV,'flute',12,.38,ar='felt',dr=6); water(S['j4'],6,12,.6)
sc('j5',G+12,'M','vi IV V I',.56,BV,o=-12,mv=.72,st=1,ar='glass',pad='choir'); water(S['j5'],0,6,.4); boom(S['j5']+7.2,.8)
card('x11',A)
sc('k1',A,'m','i VI III VII',.32,GR,'khuur',0,.6,ar='felt',pat=Q)
sc('k2',A,'m','i VII III VII',.60,J1,'khuur',0,.7,st=2,dr=2,hv=(5,9,2))
sc('k3',A,'m','VI III iv i',.40,LV,'flute',12,.38,st=1)
sc('k4',A,'m','i iv VI V',.42,GS,'khuur',0,.68,pad='choir')
card('x12',D)
sc('l1',D,'m','i III VII i',.48,J1,o=-12,mv=.68,st=1,dr=2,hv=(5,11,1))
sc('l2',D,'m','VI III VII i',.40,LV,'flute',12,.38,st=1)
sc('l3',D,'m','i iv VI III',.36,GR,o=-12,mv=.78,ar='felt',pat=Q); [hit('frame',S['l3']+.4+i*.375*2+j*.16,.32) for i in range(7) for j in(0,1)]
sc('l4',D,'m','i VII VI i',.62,J2,o=-12,mv=.72,st=2,dr=2); tune('choir',S['l4'],D,'m',J2,.32)
t=S['z1']; crackle(t,0,5,.5); pads(t,D,['i','i'],.24); strum(t+.8,D,['i'],.32,1); add(khoomii(38,(6,8,9,8),1.3),t+.4,.36,0,.6)
pads(t+6,D,['VI','VII'],.55); bass(t+6,D,['VI','VII'],.4,1); strum(t+6,D,['VI','VII'],.5,2); drums(t+6,2,3,.7); tune('khuur',t+6,D-12,'m',J2[:7],.85); tune('strings',t+6,D+12,'m',J2[:7],.45); hooves(t,6.2,12.5,.3,3)
[note('strings' if k<5 else 'choir',t+12,m,4.6,.40,0,.7) for k,m in enumerate((38,50,57,62,66,69,74))]; boom(t+12,.9); [add(tov(m,k%3),t+12+k*.1875,.6,-.2+.1*k,.6) for k,m in enumerate((50,57,62,66,69))]
# ---- hall, gentle levelling, soft limit
n=int(3.2*SR); tt=np.arange(n)/SR; out=np.zeros((2,N))
def hall(c):
    ir=np.random.default_rng(50+c).normal(size=n)*np.exp(-tt*2.1)*(1-np.exp(-tt*60)); ir=flt(flt(ir,'low',4600),'high',170); ir/=np.sqrt((ir**2).sum()); return dry[c]+fftconvolve(wet[c],ir)[:N]*.58
out=np.stack([hall(0),hall(1)])[:,:T*SR]; out=np.stack([flt(o,'high',30) for o in out])
from scipy.ndimage import gaussian_filter1d as gf
xs=np.arange(0,T,.1); g=np.array([np.sqrt((out[:,int(x*SR):int(x*SR)+SR]**2).mean()) for x in xs]); lvl=gf(g,25); out*=np.interp(np.arange(T*SR)/SR,xs,(np.median(lvl)/np.maximum(lvl,1e-4))**.28)
low=np.stack([flt(o,'low',90) for o in out]); hi=np.stack([flt(o,'high',2400) for o in out]); out=out-.45*low+.45*hi
out/=np.percentile(np.abs(out),99.9)/.70; out=np.where(np.abs(out)>.6,np.sign(out)*(.6+.33*np.tanh((np.abs(out)-.6)/.33)),out)
f_=np.ones(T*SR); f_[-2*SR:]=np.cos(np.linspace(0,np.pi/2,2*SR))**1.3; f_[:SR//2]=np.linspace(0,1,SR//2); out*=f_
with wave.open('score.wav','wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((out.T*32767).astype('<i2').tobytes())
print(' '.join(f'{n}:{20*np.log10(np.sqrt((out[:,int(S[n])*SR:int(S[n]+c.dur)*SR]**2).mean())+1e-9):.0f}' for n,c in FILM))
X=np.abs(np.fft.rfft(out[0][:2**25]))**2; fr=SR/2**25; print([(a,round(10*np.log10(X[int(a/fr):int(b/fr)].sum()/X.sum()),1)) for a,b in((20,80),(80,250),(250,1000),(1000,4000),(4000,12000))],'peak',np.abs(out).max())
