# Original score for the film, made from nothing but arithmetic. 80 bpm, one bar = 3 s, so every shot is 4 bars.
import numpy as np, sys, wave
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
from functools import lru_cache
SR=48000; T=912; N=(T+6)*SR; BEAT=.75; rng=np.random.default_rng(7)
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
MIN=[0,2,3,5,7,8,10]; DOR=[0,2,3,5,7,9,10]; PHR=[0,1,3,5,7,8,10]; MAJ=[0,2,4,5,7,9,11]; LYD=[0,2,4,6,7,9,11]
def deg(root,mode,d): return root+12*(d//7)+mode[d%7]
# the desert theme (eight bars) and its mirror image, which carries the second book
A=[(0,2),(4,1),(3,1),(2,1.5),(3,.5),(0,2),(5,2),(4,1),(2,1),(1,3),(None,1),(0,2),(4,1),(5,1),(7,2),(6,1),(4,1),(5,1),(4,1),(2,1),(1,1),(0,4)]; AC=[0,3,5,4,0,2,3,0]
B=[(None if d is None else 4-d,b) for d,b in A]; BC=[0,2,2,3,0,5,3,0]
F_=[(0,.5),(0,.5),(2,1),(3,.5),(2,.5),(0,1),(4,1),(3,.5),(2,.5),(3,2),(4,.5),(4,.5),(6,1),(5,.5),(4,.5),(3,1),(2,1),(1,1),(0,2)]; FC=[0,3,2,0]
def tune(ins,t,root,mode,mel,v,pan=0,stretch=1.,send=.45,bars=None):
    b=0
    for d,l in mel:
        if bars and b>=bars*4: break
        if d is not None: note(ins,t+b*BEAT*stretch,deg(root,mode,d),l*BEAT*stretch*.97,v,pan,send)
        b+=l
def chord(root,mode,c): return [deg(root,mode,c+k) for k in(0,2,4)]
def near(ms,lo): return sorted((m-lo)%12+lo for m in ms)
def pads(t,root,mode,ch,v,ins='strings',lo=50):
    for i,c in enumerate(ch):
        for m in near(chord(root,mode,c),lo): note(ins,t+i*3,m,3.0,v,0,.45)
def bass(t,root,mode,ch,v,puls=False):
    for i,c in enumerate(ch):
        m=(deg(root,mode,c)-29)%12+29
        if puls: [note('low',t+i*3+k*.375,m+12*(k%4==3),.28,v*(.9 if k%2 else 1.1)*.8,0,.12) for k in range(8)]
        note('sub',t+i*3,m,2.8,v,0,.05)
def arp(ins,t,root,mode,ch,v,pat,lo=57,step=.375,pan=.25):
    for i,c in enumerate(ch):
        ns=near(chord(root,mode,c),lo); ns=ns+[x+12 for x in ns]
        for k in range(int(round(3/step))):
            p=pat[k%len(pat)]
            if p is not None: note(ins,t+i*3+k*step,ns[p],step*2,v*(1.12 if k%4==0 else .86),pan*np.sin(k*1.7),.35)
BEATS={0:'',1:'b.......s...s...',2:'b..t..f.b...f.t.',3:'b.tfb.t.b.tf.tft',4:'b.fbt.fbb.fbtfft',5:'f..tf.t.f..tf.tt',6:'t...s...t.t.s...'}
def drums(t,bars,p,v):
    for i in range(bars):
        for k,c in enumerate(BEATS[p]):
            if c!='.': hit({'b':'boom','f':'frame','t':'tap','s':'sand'}[c],t+i*3+k*.1875,v*{'b':.85,'f':.62,'t':.42,'s':.8}[c],{'t':.4,'f':-.25,'s':.5}.get(c,0))
            elif p and k%2==1: hit('sand',t+i*3+k*.1875,v*.22,-.5)
def whoosh(t,v=1.):
    n=int(2.4*SR); u=np.arange(n)/SR; e=np.exp(-((u-1.15)/.42)**2); a=flt(rng.normal(size=n),'band',(350,2400))*e; w=np.clip(u/2.3,0,1); add(np.stack([a*np.cos(w*np.pi/2),a*np.sin(w*np.pi/2)]),t-.9,.30*v,0,.4)
def shot(t,root,mode,ch,I,lead=None,pad='strings',arpi=None,pat=(0,1,2,3,4,3,2,1),dr=0,puls=False,lo=50,alo=57,step=.375,lv=1.,bas=True):
    pads(t,root,mode,ch,.42*I+.12,pad,lo)
    if bas: bass(t,root,mode,ch,.36*I+.10,puls)
    if arpi: arp(arpi,t,root,mode,ch,(.34*I+.16),pat,alo,step)
    if dr: drums(t,len(ch),dr,.35+.6*I)
    if lead: lead(lv)
R=dict(D=62,E=64,C=60,G=55,A=57,F=65,B=59)
S={}; 
from film import FILM
u=0
for n,c in FILM: S[n]=u; u+=c.dur; whoosh(S[n]+.3,.8 if c.dur>6 else 1.1) if S[n] else None
def two(names,fn):  # a phrase over two shots (eight bars)
    fn(S[names[0]])
X=lambda ins,root,mode,mel,v,pan=0,o=0,stretch=1.,bars=None:(lambda t0:(lambda k:tune(ins,t0,root+o,mode,mel,v*k,pan,stretch,bars=bars)))
half=lambda ch,k:ch[4*k:4*k+4]
def card(n,root,mode,ins='felt',v=.5,low=True):
    t=S[n]; pads(t,root,mode,[0,0],.30,'strings',50); note('sub',t,(root-29)%12+29,5.6,.34,0,.05); hit('boom',t+.75,.55 if low else .3)
    for k,d in enumerate((0,4,7,8 if mode is not PHR else 7)): note(ins,t+1.2+k*.42,deg(root,mode,d),2,v*(1-.1*k),-.3+.2*k,.55)
# ---------- prologue
t=0; [note('strings',0,m,11,.40,0,.6) for m in(38,50,57)]; tune('reed',3,62,MIN,A,.42,-.1,bars=3)
shot(S['o2'],62,MIN,half(AC,0),.62,X('strings',62,MIN,A,.62,0,12,bars=4)(S['o2']),arpi='felt',dr=1)
# ---------- I
card('c1',62,MIN)
D=62; q=S
shot(q['a1'],D,MIN,half(AC,0),.45,arpi='pluck'); shot(q['a2'],D,MIN,half(AC,1),.72,arpi='pluck',dr=3,puls=True); X('reed',D,MIN,A,.40,-.2)(q['a1'])(1)
shot(q['a3'],D,DOR,[0,3,0,4],.36,arpi='glass',pat=(0,2,4,2),alo=69,step=.75); shot(q['a4'],D,DOR,[0,2,3,4],.45,arpi='felt',dr=6); shot(q['a5'],D,DOR,[5,2,3,0],.55,X('strings',D,DOR,[(4,2),(5,2),(7,3),(6,1),(5,2),(4,2),(0,4)],.5,0,12)(q['a5']),arpi='pluck',dr=1)
# ---------- II
E=64; card('c2',E,DOR,'glass',.55)
shot(q['b1'],E,DOR,half(AC,0),.52,X('choir',E,DOR,A,.46)(q['b1']),arpi='glass',pat=(0,3,2,5),alo=71,dr=1); shot(q['b2'],E,DOR,half(AC,1),.45,arpi='felt',pat=(0,1,2,1),step=.75,dr=6)
shot(q['b3'],E,DOR,[0,1,0,4],.42,pad='choir',arpi='glass',pat=(4,None,2,None,3,None,5,None),alo=71); shot(q['b4'],E,DOR,[0,3,5,6],.55,X('reed',E,DOR,[(4,3),(5,1),(4,2),(2,2),(3,3),(4,1),(6,4)],.42)(q['b4']),arpi='pluck',dr=2); shot(q['b5'],E,DOR,[0,5,3,4],.75,X('strings',E,DOR,[(0,2),(2,2),(5,2),(4,2),(3,1),(4,1),(5,2),(4,4)],.6,0,12)(q['b5']),arpi='stac',dr=3,puls=True)
# ---------- III
Cc=60; card('c3',Cc,MIN,'felt')
OST=(0,2,1,2,3,2,1,2)
shot(q['d1'],Cc,MIN,[0,0,5,4],.55,arpi='stac',pat=OST,dr=5); shot(q['d2'],Cc,MIN,[0,3,5,2],.42,X('felt',Cc,MIN,A,.6,.1,12)(q['d2']),arpi='felt',pat=OST); shot(q['d3'],Cc,MIN,half(AC,1),.62,X('strings',Cc,MIN,[(4,3),(5,1),(2,3),(1,1),(3,2),(5,2),(4,4)],.55,0,12)(q['d3']),arpi='stac',pat=OST,dr=2); shot(q['d4'],Cc,PHR,[0,1,0,1],.40,X('choir',Cc,PHR,[(0,4),(1,4),(4,3),(3,1),(1,2),(0,2)],.5)(q['d4']),arpi='pluck',pat=(0,None,2,None,1,None,2,None))
# ---------- IV
card('c4',D,MIN)
shot(q['e1'],D,MIN,half(AC,0),.68,arpi='stac',dr=2,puls=True); shot(q['e2'],D,PHR,[0,1,5,4],.62,arpi='stac',dr=5,puls=True); X('strings',D,MIN,A,.62,0,12,bars=4)(q['e1'])(1)
shot(q['e3'],65,MAJ,[0,4,5,3],.40,X('felt',65,MAJ,[(4,2),(2,1),(1,1),(1,3),(0,1),(2,2),(4,2),(3,4)],.62,0,12)(q['e3']),arpi='pluck'); shot(q['e4'],65,MAJ,[0,3,5,4],.66,X('strings',65,MAJ,[(0,2),(4,2),(5,2),(3,2),(2,1),(4,1),(7,2),(4,4)],.62,0,12)(q['e4']),arpi='felt',dr=2)
# ---------- V
card('c5',D,PHR,'felt',.4)
shot(q['f1'],D,PHR,[0,1,0,1],.95,X('strings',D,PHR,[(0,1),(1,1),(4,2),(3,1),(1,1),(0,2),(5,1),(4,1),(3,2),(1,2),(0,2)],.62,0,12)(q['f1']),arpi='stac',pat=(0,0,1,0,2,0,1,0),dr=4,puls=True)
shot(q['f2'],D,MIN,[0,5,3,4],.26,X('reed',D,MIN,A,.44,-.15,bars=4)(q['f2']),bas=False)
pads(q['f3'],D,MIN,[0,0,5,0],.22); [hit('boom',q['f3']+.6+i*.75,.55+.05*i) for i in range(8)]; [hit(rng.choice(['tap','frame','sand']),q['f3']+x,.5,rng.uniform(-.6,.6)) for x in(6.7,6.95,7.5,7.62,8.4,9.05,9.2,9.9,10.8,11.0,11.55)]; note('low',q['f3']+2.6,26,4.5,.9)
# ---------- VI
G=55; card('c6',G+12,DOR,'pluck',.7)
def frem(n,I,dr,ins='pluck',v=.7,extra=None): t=q[n]; shot(t,G+12,DOR,FC,I,arpi='pluck',pat=(0,2,1,2),lo=48,alo=55,dr=dr); tune(ins,t,G+12,DOR,F_,v,.15); extra and extra(1)
frem('g1',.45,5); frem('g2',.5,5,'reed',.40); shot(q['g3'],G+12,MAJ,[0,3,5,4],.52,X('strings',G+12,MAJ,[(0,3),(2,1),(4,4),(5,2),(4,2),(7,4)],.5,0,12)(q['g3']),arpi='pluck',dr=1)
shot(q['g4'],G+12,DOR,[0,0,3,0],.20,pad='choir',bas=False); [note('glass',q['g4']+x,deg(79,DOR,d),3,.6,p,.8) for x,d,p in((3,0,-.2),(5.4,2,.2),(7.8,4,-.1),(10.2,1,.1))]
frem('g5',.66,5,'strings',.5); tune('reed',q['g5']+6,G+12,DOR,[(4,4),(3,2),(0,2)],.34,-.3)
# ---------- VII
C=60; card('c7',C,PHR,'pluck',.6)
shot(q['h1'],C,PHR,[0,0,1,0],.85,arpi='stac',pat=(0,None,0,1,None,0,2,1),alo=48,dr=3,puls=True); [note('low',q['h1']+x,m,3.5,1.0) for x,m in((1.5,24),(4.5,25),(7.5,24))]
shot(q['h2'],C,DOR,[0,3,5,0],.40,X('felt',C,DOR,F_,.55,0,12)(q['h2']),arpi='glass',pat=(0,None,2,None),alo=72); shot(q['h3'],C,DOR,[0,4,3,5],.5,X('reed',C,DOR,[(4,3),(3,1),(2,2),(3,2),(5,3),(4,1),(1,4)],.42)(q['h3']),arpi='pluck',dr=2)
shot(q['h4'],C,DOR,half(AC,0),1.,X('strings',C,DOR,A,.8,0,12,bars=4)(q['h4']),arpi='stac',dr=4,puls=True); tune('low',q['h4'],C-12,DOR,A,.5,bars=4)
# ---------- VIII
card('c8',E,MIN,'glass',.55)
shot(q['i1'],E,MIN,[0,2,5,4],.45,X('choir',E,MIN,[(4,4),(6,4),(7,3),(5,1),(4,4)],.5)(q['i1']),arpi='glass',pat=(0,1,2,3,4,5,4,3),alo=69); shot(q['i2'],E,MIN,[0,5,1,4],.62,X('reed',E,MIN,B,.42,bars=4)(q['i2']),arpi='felt',pat=OST,dr=1)
shot(q['i3'],E,MIN,half(AC,0),1.,X('strings',E,MIN,A,.8,0,12)(q['i3']),arpi='stac',dr=4,puls=True); tune('choir',q['i3'],E,MIN,A,.42,bars=4); shot(q['i4'],E,MIN,half(AC,1),.62,dr=1,puls=False,arpi='felt')
# ---------- IX
Am=57; card('c9',Am+12,MIN,'felt',.55)
shot(q['j1'],Am+12,MIN,[0,5,2,4],.36,X('felt',Am,MIN,A,.62,0,12,bars=4)(q['j1']),lo=48); shot(q['j2'],Am+12,DOR,[0,3,0,4],.44,X('reed',Am+12,DOR,[(0,4),(2,2),(3,2),(4,3),(3,1),(1,4)],.36)(q['j2']),arpi='pluck'); shot(q['j3'],Am+12,MIN,[0,5,3,4],.60,arpi='stac',pat=OST,dr=5); shot(q['j4'],Am+12,PHR,[0,1,0,1],.50,X('choir',Am+12,PHR,[(0,3),(1,1),(3,2),(1,2),(4,4),(3,2),(0,2)],.5)(q['j4']),arpi='pluck',pat=(0,2,1,2),dr=1); shot(q['j5'],Am+12,DOR,FC,.68,X('strings',Am+12,DOR,F_,.55)(q['j5']),arpi='pluck',dr=5)
# ---------- X
Fm=65; card('c10',Fm,MAJ,'felt',.55,False)
shot(q['k1'],Fm,MAJ,[0,5,3,4],.38,X('felt',Fm,MAJ,[(4,1.5),(5,.5),(4,1),(2,1),(5,2),(4,2),(3,1.5),(4,.5),(2,2),(1,4)],.6,0,12)(q['k1']),arpi='pluck'); shot(q['k2'],Fm,MAJ,[5,3,0,4],.46,arpi='felt',pat=OST,dr=6); shot(q['k3'],Fm,MAJ,[0,3,5,4],.66,X('strings',Fm,MAJ,[(0,1),(2,1),(4,2),(5,2),(4,2),(7,3),(6,1),(4,4)],.6,0,12)(q['k3']),arpi='pluck',dr=2); shot(q['k4'],Fm,LYD,[0,1,0,1],.42,pad='choir',arpi='glass',pat=(0,2,4,5),alo=72)
# ========== part two: the theme upside down
[note('low',q['t2']+x,26,5.5,.8) for x in(0,6)]; shot(q['t2'],D,MIN,half(BC,0),.48,X('choir',D,MIN,B,.62,0,bars=4)(q['t2']),dr=1)
card('m1',D,MIN)
shot(q['l1'],D,MIN,half(BC,0),.74,X('strings',D,MIN,B,.66,0,12)(q['l1']),arpi='stac',dr=2,puls=True); shot(q['l2'],D,MIN,half(BC,1),.66,arpi='felt',pat=OST,dr=1); [hit('boom',q['l2']+x,.7) for x in(1.5,3,4.5,6,7.5)]; shot(q['l3'],D,PHR,[0,1,0,1],.60,X('choir',D,PHR,[(0,2),(1,2),(0,4),(4,2),(3,2),(1,2),(0,2)],.58)(q['l3']),arpi='pluck',pat=(0,None,0,1),dr=5)
card('m2',Cc,PHR,'pluck',.5)
TICK=(0,None,None,1,None,2,None,None); shot(q['n1'],Cc,PHR,[0,1,3,1],.40,arpi='pluck',pat=TICK,dr=6); tune('stac',q['n1'],Cc,PHR,B,.5,.3,bars=4); shot(q['n2'],Cc,PHR,[0,5,1,0],.44,pad='choir',arpi='glass',pat=(0,None,3,None),alo=72); shot(q['n3'],Cc,PHR,[0,1,4,1],.48,X('reed',Cc,PHR,[(4,1),(5,1),(4,2),(3,1),(4,1),(1,2),(0,3),(1,1),(0,4)],.42)(q['n3']),arpi='stac',pat=TICK,dr=6)
card('m3',E,MIN,'glass',.5)
shot(q['p1'],E,MIN,[0,5,3,4],.36,X('felt',E,MIN,B,.6,0,12,bars=4)(q['p1']),arpi='glass',pat=(0,None,None,None),alo=71); shot(q['p2'],E,PHR,[0,1,0,1],.40,pad='choir',arpi='stac',pat=(0,None,None,0,None,None,1,None)); shot(q['p3'],E,DOR,[0,3,5,4],.48,X('strings',E,DOR,[(4,4),(2,2),(3,2),(5,4),(4,4)],.55,0,12)(q['p3']),arpi='felt',pat=(0,2,1,2))
card('m4',Am+12,MIN,'felt',.5)
for n,I,dr in(('q1',.42,1),('q2',.40,0)): shot(q[n],Am+12,MIN,[0,0,5,5] if n=='q1' else [0,2,3,4],I,arpi='felt',pat=(0,1,2,1,0,1,3,1),dr=dr)
X('reed',Am+12,MIN,B,.38)(q['q1'])(1); shot(q['q3'],Am+12,MIN,[0,1,5,0],.72,dr=1); X('choir',Am+12,MIN,[(0,4),(2,4),(4,4),(7,4)],.6)(q['q3'])(1); hit('boom',q['q3']+2.6,1.); arp('glass',q['q3']+6,Am+12,MIN,[5,0],.5,(0,1,2,3,4,5,4,3),69)
card('m5',D,MIN,'felt',.42,False)
shot(q['r1'],D,MIN,[0,5,3,0],.24,X('reed',D,MIN,[(4,3),(3,1),(2,4),(3,2),(1,2),(0,4)],.46,-.1)(q['r1']),bas=False); [note('glass',q['r1']+x,m,3,.6,p,.8) for x,m,p in((2.7,86,-.3),(3.4,89,.3))]; shot(q['r2'],D,MIN,[5,2,3,4],.36,X('felt',D,MIN,[(7,2),(6,1),(4,1),(5,4),(4,2),(2,2),(1,4)],.6,0,12)(q['r2'])); shot(q['r3'],D,MIN,half(AC,0),.86,X('strings',D,MIN,A,.72,0,12)(q['r3']),arpi='stac',dr=4,puls=True); shot(q['r4'],D,MIN,half(AC,1),.30,X('reed',D,MIN,A[11:],.44,-.15)(q['r4']),bas=False)
card('m6',Am+12,DOR,'felt',.55)
shot(q['s1'],Am+12,MIN,half(AC,0),.66,X('strings',Am+12,MIN,A,.55,.2,0)(q['s1']),arpi='stac',pat=OST,dr=2); tune('felt',q['s1'],Am+24,MIN,B,.6,-.3); shot(q['s2'],Am+12,MIN,half(AC,1),.44,arpi='pluck',dr=6); shot(q['s3'],Am+12,PHR,[0,1,0,1],.62,arpi='stac',pat=(0,0,1,0,2,0,1,0),dr=1,puls=True); X('low',Am,PHR,[(0,4),(1,4),(0,4),(-2,4)],.8)(q['s3'])(1); shot(q['s4'],72,MAJ,[0,3,5,4],.58,X('strings',72,MAJ,[(0,2),(2,1),(4,1),(5,2),(3,2),(7,3),(4,1),(4,4)],.5,0,0)(q['s4']),arpi='pluck',lo=48,dr=1)
# ---------- close
shot(q['z1'],D,MIN,half(AC,0),.58,X('strings',D,MIN,A,.62,0,12)(q['z1']),arpi='felt',dr=1); tune('choir',q['z1'],D,MIN,A,.36)
shot(q['z2'],D,MIN,[0,2,3],.72,arpi='pluck'); 
for k,m in enumerate((38,50,57,62,66,69,74)): note('strings' if k<6 else 'choir',q['z2']+9,m,4.2,.40,0,.7); 
[note('felt',q['z2']+9+k*.3,m,4,.55,-.3+.15*k,.7) for k,m in enumerate((62,66,69,74,78))]
# ---------- wind bed, louder in the storm and on the cards
w=rng.normal(size=N); wl=np.interp(np.arange(N)/SR,[0,6,40,44,52,56,264,270,282,306,600,612,820,834,890,905,912],[1,.55,.35,1.2,1.2,.35,.35,.7,.8,.3,.6,.35,.8,.3,.5,.4,0]); lf=lambda s:np.interp(np.arange(N)/SR,np.arange(0,T+8,1.7),np.random.default_rng(s).uniform(.45,1,int((T+8)/1.7)+1)[:len(np.arange(0,T+8,1.7))])
for c in(0,1): dry[c]+=(flt(w,'band',(220,900))*lf(c)*wl*.030+flt(rng.normal(size=N),'band',(1200,3800))*lf(c+5)*wl*.010).astype(np.float32)
# ---------- hall
n=int(3.6*SR); t=np.arange(n)/SR; out=np.zeros((2,N))
for c in(0,1):
    ir=np.random.default_rng(50+c).normal(size=n)*np.exp(-t*1.9)*(1-np.exp(-t*60)); ir=flt(flt(ir,'low',4300),'high',160); ir/=np.sqrt((ir**2).sum()); out[c]=dry[c]+fftconvolve(wet[c],ir)[:N]*.62
out=out[:,:T*SR]; out=np.stack([flt(o,'high',28) for o in out])
g=np.interp(np.arange(0,T,.1),np.arange(0,T,.1),[np.sqrt((out[:,int(x*SR):int(x*SR)+SR]**2).mean()) for x in np.arange(0,T,.1)]); 
from scipy.ndimage import gaussian_filter1d as gf
lvl=gf(g,25); mk=(np.median(lvl)/np.maximum(lvl,1e-4))**.18; out*=np.interp(np.arange(T*SR)/SR,np.arange(0,T,.1),mk)   # gentle levelling, quiet stays quieter
out/=np.percentile(np.abs(out),99.9)/.72; out=np.where(np.abs(out)>.6,np.sign(out)*(.6+.37*np.tanh((np.abs(out)-.6)/.37)),out)
f_=np.ones(T*SR); f_[-3*SR:]=np.cos(np.linspace(0,np.pi/2,3*SR))**1.3; f_[:SR]*=np.linspace(0,1,SR); out*=f_
with wave.open('score.wav','wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((out.T*32767).astype('<i2').tobytes())
L=[20*np.log10(np.sqrt((out[:,int(S[n])*SR:int(S[n]+c.dur)*SR]**2).mean())+1e-9) for n,c in FILM]; print(' '.join(f'{n}:{l:.0f}' for (n,_),l in zip(FILM,L)))
sp=lambda a,b:(lambda x:10*np.log10((x[a:b]).sum()/x.sum()))((np.abs(np.fft.rfft(out[0][:SR*T:1][:2**25]))**2)); fr=SR/2**25; bands=[(20,80),(80,250),(250,1000),(1000,4000),(4000,12000)]; print([(a,round(sp(int(a/fr),int(b/fr)),1)) for a,b in bands],'peak',np.abs(out).max())
