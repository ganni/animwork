"""Gilgamesh: soundtrack. The lyre part is a reading of the string-pair notation of Hurrian hymn h.6 (Ugarit, c. 1400 BC).
Two lyres, one string of each pair apiece: the low one is Gilgamesh, the high one Enkidu."""
import numpy as np, ctypes as ct, math, sys
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, lfilter, resample_poly
from scipy.io import wavfile
SR=48000; DUR=60.7; N=int(SR*DUR); g=np.random.default_rng(7)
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
W=FM.words()
for t in W[0].t:
    if t>=0: press_(t+.05,.42*g.uniform(.8,1.1),-.3+.12*g.uniform(-1,1)+.1*t,g.uniform(120,165))
_n=FM.Words('Гүнийг үзсэн эр…',-.29,**FM.CAP,t0=2.2).n          # the first caption was reworded: spend the same random draws as before, so that nothing after it changes
for i in range(_n): press_(2.2,.115*g.uniform(.7,1.1)*0,0,g.uniform(190,260))
_g,g=g,np.random.default_rng(77); w=W[1]
for i in range(w.n): press_(w.t0+i*w.rate+.05,.115*g.uniform(.7,1.1),-.35+.7*i/(w.n-1),g.uniform(190,260))
g=_g
for w in W[2:9]:
    txtx=np.linspace(-.35,.35,w.n)
    for i in range(w.n): press_(w.t0+i*w.rate+.05,.115*g.uniform(.7,1.1),txtx[i],g.uniform(190,260))
ROLL=[(5.0,7.7),(10.7,12.8),(15.9,17.8),(21.0,22.9),(26.0,27.7),(31.9,34.1),(43.6,45.3),(52.6,54.7)]
for k,(a,b) in enumerate(ROLL):   # the stone rolling: weight, wet grain, small ticks as the cutting lets go
    sp=lambda u:(6*u*(1-u))/1.5; noise_env(a,b,lambda u:sp(u)**1.2,45,150,.85,.25,.25,20+k,9); noise_env(a,b,lambda u:sp(u)**1.5,240,1600,.13,.3,.2,40+k,26); noise_env(a,b,lambda u:sp(u)**2,2200,6500,.022,.3,.15,60+k,40)
    n=int((b-a)*26)
    for t in np.sort(g.uniform(a+.15,b-.1,n)): u=(t-a)/(b-a); m=int(.012*SR); put(bp(g.normal(0,1,m),1200,6000)*np.exp(-np.arange(m)/SR*500),t,.16*sp(u)*g.uniform(.2,1),.35,.2)
    x=drum(.5,46,0,.9); put(x,b-.05,.55,.3,.3)
# ================================================================ music
pr=lambda n:PAIR[n]
# 0-5 dawn: one voice, low
put(pipes(P[9]*.5,-.5,11.2,.030,2.5,2.0,(1,1.5),.7),0,1,0,.5)
for t,s,v in((.35,8,.55),(1.45,5,.5),(2.55,6,.48),(3.25,5,.5),(4.15,8,.6)): low(s,t,v)
# 5-11 Uruk: Gilgamesh alone. The low string of each pair, drum like a procession
B=.66; T0=5.28
L1=[('qab',3),('irb',1),('qab',3),('sha',1),('ish',2)]   # line 1 of the notation
t=T0; st=[]
for nme,k in L1:
    s=max(pr(nme))   # the lower-sounding string of the pair
    for i in range(k): low(s,t,.80 if i==0 else .62); st.append(t); t+=B*(.5 if k>=3 and i<2 else 1)
for i in range(9): 
    q=T0+B*i; put(drum(.95 if i%3==0 else .5,58 if i%3==0 else 74,0 if i%3==0 else .35),q,.80,0,.38)
    if i%3==2: put(drum(.42,96,.8,.7),q+B*.5,.6,.15,.35)
put(pipes(P[8]*.5,5.6,11.4,.030,1.2,1.4,(1,1.5,2),.45),5.6,1,0,.5)
put(drum(1.05,44,0,2.0),9.25,.75,-.1,.5); put(clap(.30),9.25,1,-.1,.4)   # the staff
# 11-16 Enkidu: the high strings, light and free, no drum
put(pipes(P[7]*.5,10.9,16.6,.026,1.4,1.4,(1,1.5),.75),10.9,1,0,.5)
L2=[('tit',2),('zir',1),('sha',2),('sas',2),('irb',2)]   # line 2
for (t,s,v) in((11.25,3,.42),(12.05,3,.38),(12.95,4,.44),(13.35,6,.36),(13.75,5,.48),(14.1,5,.4),(14.5,1,.55),(14.85,1,.42),(15.25,2,.5),(15.6,2,.40)): high(s,t,v)
for t in(13.2,14.0,14.8): high(9,t+.02,.30)
noise_env(12.85,15.25,lambda u:np.sin(np.pi*u)**1.5,180,900,.085,.15,.25,81,22)   # clay taking shape
# 16-21.4 the meeting: strain, then both strings of the pair together for the first time
put(pipes(P[9]*.5,16.2,22.0,.034,.8,1.6,(1,1.5,2),.45),16.2,1,0,.5)
for i,t in enumerate(np.arange(16.35,18.45,.35)): put(drum(.34+.07*i,60,0,1.0),t,.75,0,.3); (low if i%2==0 else high)(8 if i%2==0 else 2,t,.42+.05*i)
put(drum(1.0,50,0,2.2),19.72,1.05,0,.5); put(drum(.5,78,.5),19.72,.6,.1,.4)
def dyad(n,t,v=.7,sp=.018,oc=1): a,b=sorted(pr(n),reverse=True); low(a,t,v); high(b,t+sp,v*.92)
for n,t,v in(('ish',19.70,.95),('qab',20.36,.72),('qab',20.80,.6),('tit',21.10,.62)): dyad(n,t,v)
high(1,19.86,.5); high(5,19.98,.35)
# 21.6-26.6 the road: both lyres in step
b=1.571/4; t0=22.65-2*b; song=['qab','qab','irb','sha','ish','ish','tit','zir','sha','sas','irb','umb']   # the beat falls with Gilgamesh's steps
for i in range(12):
    t=t0+b*i; ac=i%4==2; dyad(song[i],t,.66 if ac else .50)
    if i%2==1: high(sorted(pr(song[i]))[0],t+b*.5,.30)
    put(drum(.80 if ac else .40,60 if ac else 80,0 if ac else .4,1.1),t,.66,0,.32); put(clap(.12),t+b*.5,1,.35,.3); put(sistrum(.05),t+b*(.5 if i%2 else 0),1,-.4,.3)
for t in(23.67,25.24): put(drum(.42,68,.15,.8),t,.6,.25,.3)   # Enkidu's steps
put(pipes(P[9]*.5,21.6,27.0,.030,.6,1.4,(1,1.5),.5),21.6,1,0,.5)
noise_env(21.4,27.4,lambda u:np.sin(np.pi*u)**.6,300,2200,.018,0,.4,90,3)          # wind in the cedars
# 26.6-31.7 Humbaba
put(pipes(P[8]*.25,26.4,31.75,.085,2.4,.06,(1,1.0595,1.5),.25),26.4,1,0,.35); noise_env(27.2,31.7,lambda u:u**2.2,42,120,.95,0,.3,95,7)
noise_env(27.3,29.7,lambda u:np.sin(np.pi*u)**.8,260,1200,.12,.1,.25,96,30)       # the line crawling
t=27.4; d=.52
while t<29.55: put(drum(.35+.5*(t-27.4)/2.2,48,0,1.0),t,.8,0,.3); t+=d; d=max(d*.84,.10)
put(drum(1.15,42,0,2.6),29.66,1.25,0,.5); low(8,29.66,1.0,.5); high(4,29.70,.55); low(7,29.68,.8)
n=int(1.9*SR); u=np.arange(n)/SR; gr=np.zeros(n)
for h in range(1,26): gr+=np.sin(2*np.pi*np.cumsum(47*h*(1+.02*np.sin(2*np.pi*5.1*u)))/SR+h)*np.exp(-((47*h-310)/260)**2)+.5*np.sin(2*np.pi*np.cumsum(47*h*(1+.02*np.sin(2*np.pi*5.1*u)))/SR)*np.exp(-((47*h-820)/200)**2)
gr=np.tanh(gr*.5*(1+.5*np.sin(2*np.pi*23*u)))*np.minimum(u/.35,1)*np.minimum((n/SR-u)/.12,1); put(gr,29.72,.115,0,.45)   # its breath
for i in range(9): m=int(.10*SR); q=np.arange(m)/SR; put((bp(g.normal(0,1,m),700,7000)*np.exp(-q*110)*1.4+np.sin(2*np.pi*210*q)*np.exp(-q*60)*.5),31.0+.62*(i/9)**1.2+.01*g.random(),.50*g.uniform(.5,1),g.uniform(-.4,.4),.4)
put(drum(1.2,40,0,3.0),31.66,1.25,0,.7); noise_env(31.6,33.2,lambda u:np.exp(-u*5),50,700,.55,0,.5,97)
# 32-41 the friend. Pairs again, slowly; then the high string stops answering
put(pipes(P[9]*.5,33.0,37.4,.022,1.6,2.4,(1,1.5),.9),33.0,1,0,.55)
for n,t,v in(('kit',33.55,.52),('qab',34.45,.52),('kit',35.35,.46)): dyad(n,t,v,.05)
high(2,36.15,.24); low(5,36.15,.42); low(6,37.0,.34)
noise_env(35.0,37.9,lambda u:np.sin(np.pi*u**.8)**1.3,500,3800,.060,.25,.35,101,34); noise_env(35.0,37.9,lambda u:np.sin(np.pi*u)**1.5,70,240,.16,.25,.35,102,8)   # clay slumping
noise_env(37.0,45.2,lambda u:np.sin(np.pi*u)**.7,240,1100,.030,0,.5,103,1.4)          # night wind, nothing else
put(drum(.55,46,0,1.4),39.92,.55,-.2,.45); noise_env(39.85,40.35,lambda u:np.exp(-u*7)*np.minimum(u/.02,1),160,1200,.14,-.2,.3,104)   # his knee comes down
low(5,41.35,.44); low(5,42.55,.36); low(8,43.45,.38)
# 44-53 the sea: one voice, water
def waves(a,b): 
    n=int((b-a)*SR); u=np.arange(n)/SR; x=np.random.default_rng(5).normal(0,1,(n,2)); e=np.column_stack([.5+.5*np.sin(2*np.pi*u/2.9+p)**2*np.sin(2*np.pi*u/4.7+p*1.7) for p in(0,1.1)]); y=bp(x,180,1100)*(.35+e)*1.0+bp(x,1500,5200)*np.maximum(e,0)**3*.35; k=np.minimum(np.minimum(u/1.6,1),np.minimum((n/SR-u)/1.8,1))[:,None]; put(y*k,a,.075,0,.3)
waves(43.9,54.2); put(pipes(P[8]*.5,44.5,53.4,.024,1.6,1.6,(1,1.5),.8),44.5,1,0,.5)
for i,(n,k) in enumerate((('umb',1),('sas',2),('irb',1),('nad',1),('tar',1),('tit',2))): low(max(pr(n)),45.05+.78*i,.60 if i%2==0 else .48)
for t in np.arange(45.3,52.6,1.56): put(drum(.36,54,0,1.2),t,.6,0,.4)
noise_env(46.6,53.2,lambda u:np.interp(u,[0,.34,.46,.50,.62,1],[0,.45,.55,1,.55,0]),3200,9000,.030,.3,.3,111,11)   # the snake
for t in np.arange(47.6,52.4,.155): put(sistrum(.030+.035*(49.0<t<50.1)),t,1,.3,.3)
for k in range(4): put(drum(.22+.06*k,88,.5,.5),49.0+.19*k,.5,.25,.3)                 # the pull
put(drum(.85,64,.4,1.2),49.80,.8,.25,.45); low(7,49.80,.70); low(4,49.83,.55)       # and the plant is gone
for t,q,v in((50.55,6,.5),(51.25,7,.46),(51.95,8,.5)): low(q,t,v)
# 47-55 the walls again; eight letters; and at the very end the second string answers
put(pipes(P[9]*.5,52.6,61.2,.040,1.4,2.2,(1,1.5,2),.45),52.6,1,0,.5)
for i in range(6): put(drum(.95 if i%3==0 else .5,58 if i%3==0 else 74,0 if i%3==0 else .35),53.02+.66*i,.80,0,.4)
for n,t in(('qab',53.02),('qab',53.35),('irb',53.68),('sha',54.34)): low(max(pr(n)),t,.72)
rise=[9,8,7,6,5,4,3,2]
def stone(t,p,v=1): m=int(.5*SR); q=np.arange(m)/SR; put(sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,a,d in((2310,.5,26),(3730,.35,34),(5480,.2,46),(980,.3,30)))*np.minimum(q/.0008,1),t,.055*v,p,.5)
for i,s in enumerate(rise): t=55.0+.13*i; low(s,t+.03,.50+.05*i,1 if i<5 else 1); press_(t+.03,.34,-.2+.09*i,150); stone(t+.36,-.2+.09*i)
put(drum(1.1,48,0,2.8),56.32,1.15,0,.6); dyad('ish',56.32,.95,.02); low(9,56.32,.9,.5); low(2,56.36,.6)
for i in range(9): stone(56.65+.06*i,-.1+.04*i,.35)
low(5,57.45,.55); low(5,58.05,.45)
high(2,58.75,.50,1,5,.9); low(9,58.75,.55,1,5); high(5,58.82,.30,1,5,.9)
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
