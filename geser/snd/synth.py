# The instruments of the score, all synthesised here: bowed khuur, plucked gut strings, zither, overtone singing, flute, choir, long temple horns, bells, cymbals, drums; and the sounds of the scenes: hooves, wind, rain, thunder, fire, water
import numpy as np, sys, wave
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
from functools import lru_cache
SR=48000; T=945; N=(T+6)*SR; BEAT=.75; rng=np.random.default_rng(7)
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
def tune(ins,t,BEAT,N,root,md,mel,v,pan=0,send=.5):
    m2=[]; b=0
    for d,l in mel:           # keep to the length of the scene
        if b>=N-.4: break
        m2.append((d,min(l,N-b))); b+=l
    mel=m2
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
# a scene is a list of bars: (start, beats); the beat BT is fixed for a whole chapter
def pads(bars,BT,root,ch,v,ins='strings',lo=50):
    for (t,n),c in zip(bars,ch):
        for m in near([root+x for x in CHD[c]],lo): note(ins,t,m,n*BT,v,0,.5)
def bass(bars,BT,root,ch,v,puls=0):
    for (t,n),c in zip(bars,ch):
        m=(root+CHD[c][0]-29)%12+29; note('sub',t,m,n*BT-.2,v,0,.05)
        if puls: [note('low',t+k*BT/2,m+12*(k%4==3),BT*.37,v*(.9 if k%2 else 1.1)*.8,0,.12) for k in range(n*2)]
STR={1:'x...x...x.x.x...',2:'x.xxx.xxx.xxx.xx',3:'x..x..x.x..x..x.',4:'x.x.x.x.x.x.x.x.'}
def strum(bars,BT,root,ch,v,p):
    for (t,n),c in zip(bars,ch):
        r=(root+CHD[c][0]-45)%12+45
        for k in range(n*4):
            if STR[p][k%16]=='x': g=v*(1.15 if k%4==0 else .72)*(1+rng.normal()*.07); u=t+k*BT/4+rng.normal()*.004; add(tov(r,k%3),u,g,-.28,.22); add(tov(r+(7 if (k//4)%2==0 else 12),k%3),u+.012,g*.8,-.18,.22)
def arp(ins,bars,BT,root,ch,v,pat,lo=62):
    for (t,n),c in zip(bars,ch):
        ns=near([root+x for x in CHD[c]],lo); ns+=[x+12 for x in ns]
        for k in range(n*2):
            p=pat[k%len(pat)]
            if p is not None: note(ins,t+k*BT/2,ns[p],BT,v*(1.1 if k%4==0 else .85),.3*np.sin(k*1.7),.4)
BT_={1:'b.......s...s...',2:'b..t..f.b...f.t.',3:'b.tfb.tfb.tfb.tf',4:'b.fbt.fbb.fbtfft',5:'f..tf.t.f..tf.tt',6:'t...s...t.t.s...',7:'b...f...b..bf...'}
def drums(bars,BT,p,v):
    for t,n in bars:
        for k in range(n*4):
            c=BT_[p][k%16]
            if c!='.': hit({'b':'boom','f':'frame','t':'tap','s':'sand'}[c],t+k*BT/4,v*{'b':.85,'f':.62,'t':.36,'s':.6}[c],{'t':.4,'f':-.25,'s':.5}.get(c,0))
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

# ---- more colours for this film
@lru_cache(None)
def horn(m,d):      # long temple horn: a slow, rough brass tone, two players a little apart
    n=int((d+1.2)*SR); t=np.arange(n)/SR; x=np.zeros((2,n)); q=np.random.default_rng(int(m)+3)
    for j in(0,1):
        f=hz(m)*(1+(j-.5)*.006)*(1-.05*np.exp(-t*3))*(1+.004*np.sin(2*np.pi*(3.1+j)*t+j)); ph=2*np.pi*np.cumsum(f)/SR+j; br=np.clip(t/(.35*d+.3),0,1)
        s=sum(np.sin(k*ph+q.random())/k**(1.9-1.0*br)*(hz(m)*k<2600) for k in range(1,26)); s=s*(1+.22*np.sin(2*np.pi*(hz(m)/3)*t)); x[j]+=s; x[1-j]+=s*.4
    return np.tanh(x*.55)*env(n,.5,1.1)*.34
def cymbal(t,v=.3,d=2.6):
    n=int(d*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t*10)); x=flt(q.normal(size=n),'high',3200)*np.exp(-u*2.1)*(1-np.exp(-u*90)); x+=.5*sum(np.sin(2*np.pi*f*u+q.random()*6)*np.exp(-u*g) for f,g in((412,3),(1130,2.6),(2310,2.4),(3470,2.1),(5210,2.8))); add(np.stack([x,np.roll(x,331)])*.22,t,v,0,.5)
def bell(t,m=74,v=.4):
    n=int(6*SR); u=np.arange(n)/SR; f=hz(m); x=sum(a*np.sin(2*np.pi*f*r*u*(1+.0004*j))*np.exp(-u*g) for j,(r,a,g) in enumerate(((.5,.5,.5),(1,1,.7),(1.183,.55,.9),(1.506,.4,1.2),(2,.45,1.4),(2.514,.3,2),(3.01,.2,2.6),(4.17,.12,3.4)))); add(x*(1-np.exp(-u*700))*.30,t,v,.05,.7)
def noiseband(a,b,seed): 
    n=int(b*SR); return np.random.default_rng(seed).normal(size=n),np.arange(n)/SR
def wind(t,a,b,v=.3):
    n=int((b-a)*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t)+21); w=flt(q.normal(size=n),'band',(260,900)); w2=flt(q.normal(size=n),'band',(700,1500)); g=.5+.5*np.sin(2*np.pi*u/4.3+1); add(np.stack([w*g+.35*w2*(1-g),w*(1-g*.6)+.35*w2*g])*env(n,1.2,1.4)*.5,t+a,v,0,.35)
def rain(t,a,b,v=.3):
    n=int((b-a)*SR); q=np.random.default_rng(int(t)+31); x=flt(q.normal(size=(n)),'high',2600)*.16+flt((q.random(n)<90/SR)*q.normal(size=n)*9,'band',(1200,7000)); add(np.stack([x,np.roll(x,1771)])*env(n,.8,1),t+a,v,0,.2)
def thunder(t,v=.8):
    n=int(4.2*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t*7)); e=np.exp(-u*1.1)*(1-np.exp(-u*60))*(.55+.45*np.abs(flt(q.normal(size=n),'low',7))/.02).clip(0,1.6); x=flt(q.normal(size=n),'low',170,3)*7*e+flt(q.normal(size=n),'band',(300,3200))*np.exp(-u*9)*.9; add(np.stack([x,np.roll(x,900)])*.55,t,v,0,.45)
def roar(t,v=.7,d=2.2):
    n=int(d*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t*3)); f=(62+34*np.sin(np.pi*u/d))*(1+.08*flt(q.normal(size=n),'low',30)/.03); ph=2*np.pi*np.cumsum(f)/SR; s=np.tanh(2.2*sum(np.sin(k*ph)/k**.8 for k in range(1,18)))*(.6+.4*np.sin(2*np.pi*27*u)); s=.8*flt(s,'band',(110,520))+.6*flt(s,'band',(700,1300))+.8*flt(q.normal(size=n),'band',(200,1800)); add(np.tanh(s*.9)*env(n,.16,.9)*.6,t,v,0,.45)
def twang(t,v=.5,pan=0):
    n=int(.9*SR); u=np.arange(n)/SR; x=sum(np.sin(2*np.pi*98*k*u*(1+.03*np.exp(-u*20)))*np.exp(-u*(7+3*k))/k for k in range(1,9)); q=np.random.default_rng(int(t*11)); m=int(.7*SR); w=np.zeros(n); uu=np.arange(m)/SR; w[int(.03*SR):int(.03*SR)+m]=flt(q.normal(size=m),'band',(1400,5200))*np.exp(-((uu-.16)/.13)**2)*.8; add(x*.6+w,t,v,pan,.35)
def sword(t,v=.35,pan=0):
    n=int(1.6*SR); u=np.arange(n)/SR; q=np.random.default_rng(int(t*13)); x=sum(a*np.sin(2*np.pi*f*u*(1+.002*np.sin(40*u)))*np.exp(-u*g) for f,a,g in((2140,.6,5),(3390,.8,4),(4730,.5,6),(6120,.4,8),(7900,.25,9)))+flt(q.normal(size=n),'high',2500)*np.exp(-u*26)*1.2; add(x*.24,t,v,pan,.4)
def beatheart(t,a,b,v=.5,p=1.1):
    u=a
    while u<b: hit('boom',t+u,v*.7,0,.1); hit('boom',t+u+.24,v*.45,0,.1); u+=p
def rubble(t,a,b,v=.5):
    q=np.random.default_rng(int(t)+77); n=int((b-a)*SR); add(flt(q.normal(size=n),'low',240)*1.5*env(n,.5,1.2),t+a,v,0,.3); [hit(['boom','frame','tap'][q.integers(3)],t+u,v*q.uniform(.3,.9),q.uniform(-.7,.7),.35) for u in np.sort(q.uniform(a,b-.5,int((b-a)*4.5)))]
def wings(t,a,b,v=.3,p=.30):
    u=a; n=int(.2*SR); e=np.sin(np.pi*np.arange(n)/n)**2; j=0
    while u<b: add(flt(rng.normal(size=n),'band',(220,1300))*e*.7,t+u,v*(1+.3*np.sin(j)),.4*np.sin(u),.2); u+=p*(1+.12*np.sin(j*1.3)); j+=1
def shimmer(t,v=.2,root=74,k=7,step=.09): [note('glass',t+i*step,root+m,1,v*(1-.06*i),-.4+.12*i,.7) for i,m in enumerate((0,4,7,12,16,19,24,28,31)[:k])]
def slam(t,v=.9): hit('boom',t,v,0,.45); hit('boom',t+.02,v*.8,0,.5); cymbal(t,.16*v)
