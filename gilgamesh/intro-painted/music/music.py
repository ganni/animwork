"""Gilgamesh: soundtrack. The lyre part is a reading of the string-pair notation of Hurrian hymn h.6 (Ugarit, c. 1400 BC).
Two lyres, one string of each pair apiece: the low one is Gilgamesh, the high one Enkidu."""
import numpy as np, ctypes as ct, math, sys
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, lfilter, resample_poly
from scipy.io import wavfile
import shots as ED
SR=48000; DUR=ED.DUR+.02; N=int(SR*DUR); g=np.random.default_rng(7)
lib=ct.CDLL('/home/claude/g/str.so'); F=ct.c_float
dry=np.zeros((N+SR*6,2)); wet=np.zeros((N+SR*6,2))
eio=lambda u:np.clip(u,0,1)**3*(np.clip(u,0,1)*(6*np.clip(u,0,1)-15)+10)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x,axis=0)
def lp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'low',output='sos'),x,axis=0)
def hp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'high',output='sos'),x,axis=0)
def put(x,t,vol=1,pan=0,send=.3):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    if x.ndim==1: a=(pan+1)*math.pi/4; x=np.column_stack([x*math.cos(a),x*math.sin(a)])*1.2
    n=min(len(x),len(dry)-i); dry[i:i+n]+=x[:n]*vol; wet[i:i+n]+=x[:n]*vol*send
# ---- strings tuned by pure fifths and fourths, as the Babylonian tuning tablets describe
A=110.0*2; P={5:A}; P[2]=A*4/3; P[6]=P[2]*2/3; P[3]=P[6]*4/3; P[7]=P[3]*2/3; P[4]=P[7]*(729/512) if 0 else A*9/8; P[1]=P[4]*4/3; P[8]=P[1]/2; P[9]=P[2]/2
# strings: 1 E, 2 D, 3 C, 4 B, 5 A, 6 G, 7 F, 8 low E, 9 low D (highest first)
PAIR=dict(qab=(5,2),irb=(2,7),sha=(7,5),ish=(2,6),tit=(3,5),zir=(4,6),sas=(1,6),umb=(3,7),nad=(4,1),tar=(2,4),kit=(6,3))
def body(x,kind):
    m=[(98,.9,9),(176,1.0,11),(262,.8,12),(410,.55,14),(655,.4,16),(1020,.28,18),(1650,.18,20)] if kind=='low' else [(150,.7,9),(235,1.0,11),(350,.8,12),(560,.6,14),(880,.45,16),(1400,.32,18),(2300,.2,20)]
    o=x*.62
    for f,a,q in m: b,a_=[f/(SR/2)*(1-1/(2*q)),f/(SR/2)*(1+1/(2*q))],a; o+=sosfilt(butter(1,b,'band',output='sos'),x)*a_*.55
    return o
def note(f,vel=.7,dur=4,kind='low'):
    n=int(dur*SR); o=np.zeros(n,np.float32); s=int(g.integers(1,1<<30))
    for det,v in((1,1),(1.0016,.55)): lib.pluck(o.ctypes.data_as(ct.POINTER(F)),n,F(SR),F(f*det),F(vel*v),F(.17 if kind=='low' else .13),F(.66 if kind=='low' else .90),F(6.0 if kind=='low' else 6.0),F(.55 if kind=='low' else .22),ct.c_uint(s))
    o=body(o.astype(float),kind); c=np.exp(-np.arange(n)/SR*260)*g.normal(0,1,n); o+=bp(c,900,4200)*.018*vel*(1.4 if kind=='high' else 1)      # fingertip
    f_=int(.25*SR); o[-f_:]*=np.linspace(1,0,f_); return o
def low(s,t,v=.6,oc=1,dur=4.5):
    d=g.normal(0,.006); put(note(P[s]*.5*oc,v,dur,'low'),t+d,.92,-.26,.34); put(note(P[s]*oc,v*.8,dur*.8,'low'),t+d+.011,.30,-.20,.4)   # each low string has its octave beside it
def high(s,t,v=.55,oc=1,dur=4,send=.42): put(note(P[s]*oc,v,dur,'high'),t+g.normal(0,.006),.62,.28,send)
# ---- frame drum
def drum(v=.8,f=62,edge=0,dur=1.6):
    n=int(dur*SR); t=np.arange(n)/SR; o=np.zeros(n)
    for r,a,d in((1,1,5.0),(1.594,.55,8),(2.136,.38,10),(2.296,.25,12),(2.653,.2,14),(3.156,.12,18)): fr=f*r*(1+.05*v*np.exp(-t*28)); o+=a*(1-edge*.8*(r==1))*np.sin(2*np.pi*np.cumsum(fr)/SR+g.uniform(0,.4))*np.exp(-t*d*(1+edge*1.6))
    s=g.normal(0,1,n)*np.exp(-t*(120 if not edge else 70)); o+=bp(s,200 if not edge else 700,1800 if not edge else 5200)*(.30+.8*edge); a=np.minimum(t/.0015,1); return o*a*v
def clap(v=.5): n=int(.12*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*930*t)*np.exp(-t*75)+.6*np.sin(2*np.pi*1420*t)*np.exp(-t*95)+bp(g.normal(0,1,n),1500,6000)*np.exp(-t*120)*.5)*v
def sistrum(v=.3,dur=.22): n=int(dur*SR); t=np.arange(n)/SR; return hp(g.normal(0,1,n),5200)*np.exp(-t*20)*(1+.8*np.sin(2*np.pi*37*t))*v*np.minimum(t/.004,1)
# ---- the silver double pipes, very soft, as a drone
def pipes(f,t0,t1,v,rise=1.2,fall=1.5,ratio=(1,1.5),dark=.5):
    n=int((t1-t0)*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for k,r in enumerate(ratio):
        ph=0
        for ch in(0,1):
            w=1+.0014*np.sin(2*np.pi*(4.3+.4*k)*t+ch+k)+.0011*np.cumsum(g.normal(0,1,n))/np.sqrt(n)*0+.0009*np.sin(2*np.pi*.23*t+k*2+ch*1.1); p=2*np.pi*np.cumsum(f*r*w*(1+.0011*(ch-.5)*(k+1)))/SR
            for h in range(1,12): 
                if f*r*h>3800: break
                o[:,ch]+=np.sin(p*h+h*.7*k)*(1/h**(1.1+dark))*(1.0 if h%2 else .42)*(1/(1+k*.6))
    b=lp(hp(g.normal(0,1,(n,2)),500),2600)*.05; o=o+b; e=np.minimum(np.minimum(t/rise,1),np.minimum((n/SR-t)/fall,1)); e=np.maximum(e,0)**1.4*(1+.10*np.sin(2*np.pi*.31*t)); return o*e[:,None]*v
def noise_env(t0,t1,env,lo,hi,v,pan=0,send=.2,seed=1,wob=0):
    n=int((t1-t0)*SR); r=np.random.default_rng(seed); x=bp(r.normal(0,1,(n,2)),lo,hi); u=np.linspace(0,1,n); e=env(u); 
    if wob: k=int(SR/wob); q=np.interp(np.arange(n),np.arange(0,n+k,k),r.uniform(.35,1,len(np.arange(0,n+k,k)))); e=e*q
    put(x*e[:,None],t0,v,pan,send)
# ================================================================ the clay
def press_(t,v=.5,pan=0,f=140):   # a wedge going into wet clay
    n=int(.22*SR); u=np.arange(n)/SR; x=np.sin(2*np.pi*(f+60*np.exp(-u*40))*u)*np.exp(-u*32)*.8+bp(g.normal(0,1,n),260,1500)*np.exp(-u*45)*.55+bp(g.normal(0,1,n),1800,5200)*np.exp(-((u-.05)/.022)**2)*.10; put(x*np.minimum(u/.003,1),t,v,pan,.22)
import film as FM
def M(t,shot=None):
    """film time of story time t (or of its moment in the shot called so)"""
    r_=FM.Q(t)
    if shot is None: shot=next((q[0] for q in ED.SHOTS if q[2]<=r_<q[3]),'title')
    return ED.out(shot,r_)
def story(T):
    """story time shown at film time T"""
    for q,(a,n) in zip(ED.SHOTS,ED.AT):
        if T<(a+n)/60: return FM.IQ(q[2]+(T-a/60)*q[4])
    return 99
CUT=lambda n:ED.out(n,[q[2] for q in ED.SHOTS if q[0]==n][0])
W=FM.words(); g0=g; g=np.random.default_rng(70)
def reed_(t,v,pan):   # the reed: its corner sinks in with a soft click of wet clay, and lets go again
    press_(t,.62*v,pan,g.uniform(118,150)); n=int(.05*SR); u=np.arange(n)/SR; x=np.sin(2*np.pi*g.uniform(780,980)*u)*np.exp(-u*150)*.5+bp(g.normal(0,1,n),2200,7000)*np.exp(-u*170)*.55; put(x*np.minimum(u/.0006,1),t-.004,.20*v,pan,.25)
    n=int(.09*SR); u=np.arange(n)/SR; put(bp(g.normal(0,1,n),900,4200)*np.sin(np.pi*u/u[-1])**2,t+.085,.055*v,pan,.2)
for i,t in enumerate(W[0].t): close=t<0; reed_(M(t,'open' if close else 'write'),(1.0 if close else .55)*g.uniform(.82,1.08)*(1.25 if i==0 else 1),-.15+.3*(i%18)/18 if close else -.35+.5*(i-22)/18)
for w in W[1:9]:
    for i in range(w.n): press_(M(w.t0)+i*w.rate+.05,.115*g.uniform(.7,1.1),-.35+.7*i/max(w.n-1,1),g.uniform(190,260))
ROLL=[(M(a),M(b)) for (a,_),(b,_) in zip(FM.ROLL[1::2],FM.ROLL[2::2])]
for k,(a,b) in enumerate(ROLL):   # the stone rolling: weight, wet grain, small ticks as the cutting lets go
    sp=lambda u:(6*u*(1-u))/1.5; noise_env(a,b,lambda u:sp(u)**1.2,45,150,.85,.25,.25,20+k,9); noise_env(a,b,lambda u:sp(u)**1.5,240,1600,.13,.3,.2,40+k,26); noise_env(a,b,lambda u:sp(u)**2,2200,6500,.022,.3,.15,60+k,40)
    n=int((b-a)*26)
    for t in np.sort(g.uniform(a+.15,b-.1,n)): u=(t-a)/(b-a); m=int(.012*SR); put(bp(g.normal(0,1,m),1200,6000)*np.exp(-np.arange(m)/SR*500),t,.16*sp(u)*g.uniform(.2,1),.35,.2)
    x=drum(.5,46,0,.9); put(x,b-.05,.55,.3,.3)
def hush(n,v=.10): t=CUT(n); noise_env(max(t-.35,0),t+.30,lambda u:np.minimum(u/.52,1)**2*np.maximum(1-(u-.52)/.48,0)**1.5,300,2600,v,0,.35,150+len(n))      # a breath into every close-up
g=g0
# ================================================================ music
pr=lambda n:PAIR[n]
# dawn: one voice, low; the reed keeps the time
put(pipes(P[9]*.5,-.5,M(11.2,'birth'),.030,2.5,2.0,(1,1.5),.7),0,1,0,.5)
for t,s,v in((M(T,'open'),s,v) for T,s,v in((-5.55,8,.58),(-3.62,5,.50),(-2.12,6,.46),(-.90,5,.50))): low(s,t,v)
put(drum(.55,46,0,1.8),CUT('write'),.8,0,.5); low(8,CUT('write'),.72); low(6,CUT('write')+1.05,.42); low(5,CUT('write')+2.12,.48); low(8,M(4.15),.60)
# Uruk: Gilgamesh alone. The low string of each pair, drum like a procession; it goes on under his look
B=.66; T0=M(5.28)
L1=[('qab',3),('irb',1),('qab',3),('sha',1),('ish',2),('tit',1),('qab',1)]   # line 1 of the notation, and its first pair again
t=T0
for nme,k in L1:
    s=max(pr(nme))   # the lower-sounding string of the pair
    for i in range(k): low(s,t,.80 if i==0 else .62); t+=B*(.5 if k>=3 and i<2 else 1)
for i in range(10):
    q=T0+B*i; put(drum(.95 if i%3==0 else .5,58 if i%3==0 else 74,0 if i%3==0 else .35),q,.80 if q<CUT('king') else .55,0,.38)
    if i%3==2: put(drum(.42,96,.8,.7),q+B*.5,.6,.15,.35)
put(pipes(P[8]*.5,M(5.6),CUT('birth')+.7,.030,1.2,1.4,(1,1.5,2),.45),M(5.6),1,0,.5)
put(drum(1.05,44,0,2.0),M(9.25),.75,-.1,.5); put(clap(.30),M(9.25),1,-.1,.4)   # the staff
hush('king'); low(9,CUT('king')+.02,.62); put(drum(.6,40,0,2.4),CUT('king')+.02,.8,0,.6); high(4,M(10.12,'king'),.16)
# Enkidu: the high strings, light and free, no drum
put(pipes(P[7]*.5,CUT('birth')+.2,M(16.6),.026,1.4,1.4,(1,1.5),.75),CUT('birth')+.2,1,0,.5)
for(t,s,v) in((11.25,3,.42),(12.05,3,.38),(12.95,4,.44),(13.35,6,.36),(13.75,5,.48),(14.1,5,.4),(14.5,1,.55)): high(s,M(t,'birth'),v)
for t in(13.2,14.0): high(9,M(t,'birth')+.02,.30)
noise_env(M(12.85,'birth'),M(15.25,'touch'),lambda u:np.sin(np.pi*u)**1.5,180,900,.085,.15,.25,81,22)   # clay taking shape
hush('touch',.06); T=CUT('touch')
for d,s,v in((.05,9,.34),(.10,1,.44),(.62,2,.42),(1.02,3,.36),(1.42,2,.44)): high(s,T+d,v)
high(1,M(15.75,'touch'),.50); high(5,M(15.75,'touch')+.03,.34); high(8,M(15.75,'touch')+.02,.40); high(2,CUT('hold')+.55,.36); high(3,CUT('hold')+.95,.30)          # nose and hand
# the meeting: strain, then both strings of the pair together for the first time
put(pipes(P[9]*.5,M(16.2),M(22.0),.034,.8,1.6,(1,1.5,2),.45),M(16.2),1,0,.5)
T=M(16.45); i=0
while T<CUT('faces')-.12: put(drum(.34+.06*i,60,0,1.0),T,.75,0,.3); (low if i%2==0 else high)(8 if i%2==0 else 2,T,.42+.045*i); T+=.35; i+=1
hush('faces'); T=CUT('faces'); put(drum(.8,44,0,2.2),T,.95,0,.55); put(pipes(P[6]*.5,T-.05,CUT('embrace')+1.0,.030,.5,.5,(1,1.4142),.35),T-.05,1,0,.4)
for i in range(11): t=T+.16*i; (low if i%2==0 else high)(8 if i%2==0 else 2,t+.02,.20+.030*i,1); put(drum(.18+.04*i,64,.2,.6),t,.6,0,.3)      # the locked arms tremble
E_=M(19.72); put(drum(1.0,50,0,2.2),E_,1.05,0,.5); put(drum(.5,78,.5),E_,.6,.1,.4)
def dyad(n,t,v=.7,sp=.018,oc=1): a,b=sorted(pr(n),reverse=True); low(a,t,v); high(b,t+sp,v*.92)
for n,t,v in(('ish',-.02,.95),('qab',.64,.72),('qab',1.08,.6),('tit',1.38,.62)): dyad(n,E_+t,v)
high(1,E_+.14,.5); high(5,E_+.26,.35)
# the road: both lyres in step
b=1.571/4; t0=M(22.65)-2*b; song=['qab','qab','irb','sha','ish','ish','tit','zir','sha','sas','irb','umb','ish']   # the beat falls with Gilgamesh's steps
for i in range(13):
    t=t0+b*i; ac=i%4==2
    if t>CUT('coil')-.05: break
    dyad(song[i],t,.66 if ac else .50)
    if i%2==1: high(sorted(pr(song[i]))[0],t+b*.5,.30)
    put(drum(.80 if ac else .40,60 if ac else 80,0 if ac else .4,1.1),t,.66,0,.32); put(clap(.12),t+b*.5,1,.35,.3); put(sistrum(.05),t+b*(.5 if i%2 else 0),1,-.4,.3)
for t in(23.67,25.24): put(drum(.42,68,.15,.8),t0+2*b+t-22.65,.6,.25,.3)   # Enkidu's steps
put(pipes(P[9]*.5,M(21.6),CUT('coil')+.5,.030,.6,1.4,(1,1.5),.5),M(21.6),1,0,.5)
noise_env(M(21.4),CUT('coil')+.8,lambda u:np.sin(np.pi*u)**.6,300,2200,.018,0,.4,90,3)          # wind in the cedars
noise_env(CUT('cedar'),CUT('coil')+.1,lambda u:np.sin(np.pi*u)**.7,500,3800,.030,-.2,.4,91,5); hush('cedar',.05)
# Humbaba
H0=CUT('wrath'); HB=H0+.03; HC=M(31.0,'crack')
put(pipes(P[8]*.25,M(26.4),M(31.75),.085,2.4,.06,(1,1.0595,1.5),.25),M(26.4),1,0,.35); noise_env(M(27.2),M(31.7),lambda u:u**2.2,42,120,.95,0,.3,95,7)
noise_env(M(27.3),M(29.7,'coil'),lambda u:np.sin(np.pi*u)**.8,260,1200,.12,.1,.25,96,30)       # the line crawling
t=M(27.4); d=.52
while t<H0-.12: put(drum(.35+.5*(t-M(27.4))/2.3,48,0,1.0),t,.8,0,.3); t+=d; d=max(d*.84,.10)
put(drum(1.15,42,0,2.6),HB,1.25,0,.5); low(8,HB,1.0,.5); high(4,HB+.04,.55); low(7,HB+.02,.8)
G1_=M(30.22,'wrath'); put(drum(1.0,46,0,2.2),G1_,1.05,0,.5); low(9,G1_,.9,.5); low(8,G1_+.01,.7,.5); high(4,G1_+.02,.40); high(7,G1_+.05,.35)      # and now he looks at you
n=int((HC+.10-HB)*SR); u=np.arange(n)/SR; k=u/u[-1]; f0=47*(1+.32*np.clip((u-1.0)/.9,0,1)); gr=np.zeros(n)
for h in range(1,26): ph=2*np.pi*np.cumsum(f0*h*(1+.02*np.sin(2*np.pi*5.1*u)))/SR; gr+=np.sin(ph+h)*np.exp(-((47*h-310)/260)**2)+(.5+.6*k)*np.sin(ph)*np.exp(-((47*h-820)/200)**2)
gr=np.tanh(gr*(.45+.55*k)*(1+.5*np.sin(2*np.pi*23*u)))*np.minimum(u/.35,1)*np.minimum((u[-1]-u)/.12,1)*(.7+.75*k); put(gr,HB+.06,.115,0,.45)   # its breath, rising to a roar as the jaw drops
for i in range(9): m=int(.10*SR); q=np.arange(m)/SR; put((bp(g.normal(0,1,m),700,7000)*np.exp(-q*110)*1.4+np.sin(2*np.pi*210*q)*np.exp(-q*60)*.5),HC+.62*(i/9)**1.2+.01*g.random(),.50*g.uniform(.5,1),g.uniform(-.4,.4),.4)
put(drum(1.2,40,0,3.0),M(31.66),1.25,0,.7); noise_env(M(31.6),M(33.2),lambda u:np.exp(-u*5),50,700,.55,0,.5,97)
# the friend. Pairs again, slowly; the high string thins out with his colour, then no longer answers
def chips(t0,t1,cum,n,v,seed,pan=(0,.5),near=None):   # paint letting go: tiny dry ticks, as many as leave at each moment
    r=np.random.default_rng(seed); q=np.linspace(t0,t1,600); c=np.array([cum(x) for x in q]); c=np.maximum.accumulate(c)-c[0]; T=np.interp(r.random(n),c/c[-1],q)
    for t in T: m=int(r.uniform(.006,.022)*SR); u=np.arange(m)/SR; f=r.uniform(1700,5200); x=r.normal(0,1,m)*np.exp(-u*r.uniform(260,620)); x=bp(x,f*.7,min(f*1.5,11000),1)+.35*np.sin(2*np.pi*f*u)*np.exp(-u*420); put(x*np.minimum(u/.0004,1),t,v*(near[2] if near and near[0]<t<near[1] else 1)*r.uniform(.15,1)**1.6,r.uniform(*pan),.35)
D0,D1=CUT('hands'),CUT('empty')
put(pipes(P[9]*.5,M(33.0),D1+1.2,.022,1.6,3.0,(1,1.5),.9),M(33.0),1,0,.55)
for n,t,v in(('kit',33.55,.52),('qab',34.45,.52),('kit',35.35,.46)): dyad(n,M(t),v,.05)
low(5,M(36.0),.42); high(2,M(36.0)+.02,.32)
hush('hands',.06); high(3,D0+.12,.27); low(6,D0+.10,.38); high(5,D0+1.02,.19); low(5,D0+1.0,.32); high(3,D0+1.92,.10)
chips(M(FM.T_OUT[0]),D1+.05,lambda T:FM.GOUT(story(T),FM.T_OUT),560,.19,501,(.0,.6),(D0,D1,1.9)); noise_env(M(35.1),D1+1.2,lambda u:np.sin(np.pi*u**.75)**1.4,1400,6000,.020,.35,.4,121,7); noise_env(M(35.0),D1+1.6,lambda u:np.sin(np.pi*u**.8)**1.2,260,1300,.050,.2,.45,122,2)   # and the wind that takes it
noise_env(D1-.1,M(40.9),lambda u:np.sin(np.pi*u**.8)**1.3,500,3800,.060,.25,.35,101,34); noise_env(D1-.1,M(40.9),lambda u:np.sin(np.pi*u)**1.5,70,240,.16,.25,.35,102,8)   # clay slumping
noise_env(D1+1.4,M(48.2),lambda u:np.sin(np.pi*u)**.5,240,1100,.060,0,.5,103,1.4)          # night wind, nothing else
low(5,CUT('grief')+.25,.34)
KN=M(42.82,'grief'); put(drum(.55,46,0,1.4),KN,.55,-.2,.45); noise_env(KN-.07,KN+.43,lambda u:np.exp(-u*7)*np.minimum(u/.02,1),160,1200,.14,-.2,.3,104)   # his knee comes down
low(5,M(44.15),.44); low(5,M(45.35),.36); low(8,M(46.25),.38)
# the sea: one voice, water
def waves(a,b): 
    n=int((b-a)*SR); u=np.arange(n)/SR; x=np.random.default_rng(5).normal(0,1,(n,2)); e=np.column_stack([.5+.5*np.sin(2*np.pi*u/2.9+p)**2*np.sin(2*np.pi*u/4.7+p*1.7) for p in(0,1.1)]); y=bp(x,180,1100)*(.35+e)*1.0+bp(x,1500,5200)*np.maximum(e,0)**3*.35; k=np.minimum(np.minimum(u/1.6,1),np.minimum((n/SR-u)/1.8,1))[:,None]; put(y*k,a,.075,0,.3)
RO=M(55.4); BI=M(52.60,'bite')
waves(M(46.7),RO+1.6); put(pipes(P[8]*.5,M(47.3),BI+.5,.024,1.6,.7,(1,1.5),.8),M(47.3),1,0,.5)
for i,(n,k) in enumerate((('umb',1),('sas',2),('irb',1),('nad',1),('tar',1),('tit',2))): low(max(pr(n)),M(47.85)+.78*i,.60 if i%2==0 else .48)
for t in np.arange(M(48.1),BI-.3,1.56): put(drum(.36,54,0,1.2),t,.6,0,.4)
noise_env(M(49.4),M(54.0),lambda u:np.interp(u,[0,.34,.50,.58,.70,1],[0,.45,.55,1,.55,0]),3200,9000,.030,.3,.3,111,11)   # the snake
for t in np.arange(M(50.4),CUT('sees')-.1,.155): put(sistrum(.030+.035*(BI-.8<t<BI+.4)),t,1,.3,.3)
hush('bite',.07)
for k in range(5): put(drum(.22+.06*k,88,.5,.5),BI-.86+.17*k,.5,.25,.3)                 # the pull
put(drum(.85,64,.4,1.2),BI,.8,.25,.45); low(7,BI,.70); low(4,BI+.03,.55)       # and the plant is gone
S0=CUT('sees'); hush('sees'); put(drum(.7,42,0,2.6),S0+.03,.9,0,.6); low(9,S0+.03,.62); put(pipes(P[8]*.5,S0,RO,.020,.8,2.6,(1,1.0595),.9),S0,1,0,.55)      # he sees it
R0_=CUT('reach')
for t,q,v in((R0_+.15,6,.52),(R0_+1.20,7,.46),(R0_+2.25,8,.44),(R0_+3.10,9,.34)): low(q,t,v)
# the walls again
put(pipes(P[9]*.5,RO,M(58.6)+.8,.040,1.4,2.2,(1,1.5,2),.45),RO,1,0,.5); T0=M(55.82)
for i in range(4): put(drum(.95 if i%3==0 else .5,58 if i%3==0 else 74,0 if i%3==0 else .35),T0+.66*i,.80,0,.4)
for n,t in(('qab',0),('qab',.33),('irb',.66),('sha',1.32)): low(max(pr(n)),T0+t,.72)
low(8,T0+1.98,.66)
# the centuries: day and night, day and night; the wind takes the colour and the song
_g,g=g,np.random.default_rng(78); Y0,Y1=M(58.3),M(62.3); YC,YD=CUT('years'),CUT('title')
put(pipes(P[9]*.25,Y0-.7,Y1+.7,.060,1.6,1.4,(1,1.5,2),.55),Y0-.7,1,0,.6)
noise_env(Y0-.4,Y1+.6,lambda u:np.sin(np.pi*u**1.15)**1.1,220,1500,.150,0,.5,131,2.2); noise_env(Y0-.1,Y1+.3,lambda u:np.sin(np.pi*u**1.1)**1.5,1500,6500,.040,.1,.4,132,6); noise_env(Y0-.3,Y1+.5,lambda u:np.sin(np.pi*u)**1.2,55,170,.22,0,.4,133,3)
noise_env(YC-.1,YD+.15,lambda u:np.sin(np.pi*u)**.6,500,5200,.085,0,.3,134,9)      # right in the storm
_q=np.linspace(58.3,62.3,2000); _u=(_q-58.3)/4; _a=2*np.pi*4*(_u*_u*(3-2*_u)*.55+_u*.45)          # the sun's way, as in the picture
for k in range(4): t=M(float(np.interp(2*np.pi*k+np.pi/2,_a,_q))); noise_env(t-.42,t+.42,lambda u:np.sin(np.pi*u)**2,300,2600,.105,0,.4,140+k); low((5,6,7,8)[k],t,.50-.06*k)
chips(M(58.8),M(61.9),lambda T:FM.GOUT(story(T),FM.T_END),1000,.15,502,(-.6,.6),(YC,YD,1.7)); g=_g
# eight letters; and at the very end the second string answers
TT=M(62.5); put(pipes(P[9]*.5,TT-.5,TT+6.2,.040,.8,2.2,(1,1.5,2),.45),TT-.5,1,0,.5)
rise=[9,8,7,6,5,4,3,2]
def stone(t,p,v=1): m=int(.5*SR); q=np.arange(m)/SR; put(sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,a,d in((2310,.5,26),(3730,.35,34),(5480,.2,46),(980,.3,30)))*np.minimum(q/.0008,1),t,.055*v,p,.5)
for i,s_ in enumerate(rise): t=TT+.13*i; low(s_,t+.03,.50+.05*i,1); press_(t+.03,.34,-.2+.09*i,150); stone(t+.36,-.2+.09*i)
F_=TT+1.32; put(drum(1.1,48,0,2.8),F_,1.15,0,.6); dyad('ish',F_,.95,.02); low(9,F_,.9,.5); low(2,F_+.04,.6)
for i in range(9): stone(TT+1.65+.06*i,-.1+.04*i,.35)
low(5,TT+2.45,.55); low(5,TT+3.05,.45)
high(2,TT+3.75,.50,1,5,.9); low(9,TT+3.75,.55,1,5); high(5,TT+3.82,.30,1,5,.9)
# ================================================================ room and master
n=int(3.6*SR); u=np.arange(n)/SR; ir=np.random.default_rng(3).normal(0,1,(n,2)); a=lp(ir,1500)*np.exp(-u*2.3)[:,None]; b_=bp(ir,1500,6500)*np.exp(-u*4.6)[:,None]*.55; ir=(a+b_)*np.minimum(u/.012,1)[:,None]
for d_,v in((.017,.6),(.029,.45),(.041,.4),(.063,.3)): ir[int(d_*SR),0]+=v*9; ir[int(d_*1.13*SR),1]+=v*9
ir/=np.sqrt((ir**2).sum(0)); rv=np.column_stack([fftconvolve(hp(wet[:,c],110),ir[:,c])[:len(dry)] for c in(0,1)]); mix=dry+rv*1.05; mix=mix[:N]; mix=hp(mix,33); lo=lp(mix,75); mix=mix-.30*lo; hi=hp(mix,1500,1); mix=mix+.45*hi
fade=np.ones(N); k=int(1.0*SR); fade[-k:]=np.linspace(1,0,k)**1.3; mix*=fade[:,None]
def lufs(x):
    y=x.copy(); b=[1.53512485958697,-2.69169618940638,1.19839281085285]; a=[1,-1.69065929318241,.73248077421585]; y=lfilter(b,a,y,axis=0); y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0); w=int(.4*SR); h=int(.1*SR); p=np.array([(y[i:i+w]**2).mean(0).sum() for i in range(0,len(y)-w,h)]); L=-.691+10*np.log10(p+1e-12); q=p[L>-70]; r=-.691+10*np.log10(q.mean())-10; return -.691+10*np.log10(p[L>r].mean()),L
L,_=lufs(mix); mix*=10**((-15.5-L)/20)
# gentle peak limiting with look-ahead
pk=np.abs(mix).max(1); w=int(.006*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d
gn=np.minimum(1,.84/np.maximum(maximum_filter1d(pk,2*w+1),1e-9)); gn=uniform_filter1d(gn,w); mix*=gn[:,None]
L,cur=lufs(mix); print('loudness',round(L,2),'peak',round(float(np.abs(mix).max()),3),'most limiting dB',round(20*np.log10(gn.min()),1))
print('loudness by second',[int(x) for x in cur[::20]])
wavfile.write('/home/claude/g/score.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16)); np.save('mix.npy',mix.astype(np.float32))
print({s:round(f,1) for s,f in P.items()})
