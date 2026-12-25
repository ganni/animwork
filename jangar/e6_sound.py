# The sound of e6: wind, steps, thuds, the horse's breath and a quiet khuur, with the instruments of score.py, under the voice.
#   python e6_sound.py voice.wav out.wav      (voice.wav: the three phrases, at the times in SRC)
import sys,wave,numpy as np
src=open('score.py',encoding='utf-8').read().split('# ---- the tunes')[0]; assert 'T=846' in src; exec(src.replace('T=846','T=31'))
from e6 import C1,C2,C3,DUR,Scene
from scipy.signal import resample_poly
from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d
SRC=((.40,3.6,.45),(4.30,9.2,5.30),(9.95,14.,C2+.85))      # where each phrase is in the recording (from, to), and when it is spoken in the scene
sec=lambda d:int(d*SR); U=lambda n:np.arange(n)/SR
# ---- what is heard on the spot
def wind(a,b,v,lo,hi,seed):
    n=sec(b-a); q=np.random.default_rng(seed); t=U(n); g=.55+.30*np.sin(2*np.pi*t/5.3+seed)+.15*np.sin(2*np.pi*t/2.1+seed*2); L=flt(q.normal(size=n),'band',(lo,hi))*g; R=flt(q.normal(size=n),'band',(lo,hi))*np.roll(g,sec(.5)); add(np.stack([L,R])*env(n,1.,1.2),a,v,0,.12)
def crunch(t,v,pan=0.,seed=0):              # a boot in the snow: many small grains, then the weight
    q=np.random.default_rng(seed+5); n=sec(.34); u=U(n); g=np.zeros(n)
    for _ in range(26): i=int(q.beta(1.6,3)*n*.8); m=min(n-i,sec(.016)); g[i:i+m]+=np.exp(-U(m)*260)*q.uniform(.3,1)
    add(flt(q.normal(size=n)*g,'band',(900,6200))*1.1+flt(q.normal(size=n),'low',170)*np.exp(-u*16)*1.2,t,v,pan,.10)
def breath(t,v,d=.9,seed=0,pan=.25):         # out through the nostrils
    n=sec(d); u=U(n)/d; q=np.random.default_rng(seed+60); x=flt(q.normal(size=n),'band',(260,1500))+.35*flt(q.normal(size=n),'band',(1500,3800)); add(x*np.sin(np.pi*u**.55)**2,t,v,pan,.15)
def fall(t,v): hit('boom',t,v,0,.3); hit('frame',t+.02,v*.6,-.1,.3); hit('sand',t+.05,v*.9,.1,.3); hit('sand',t+.16,v*.6,.3,.3)
wind(0,C1+.3,.10,160,900,1); wind(C1-.3,C2+.3,.08,160,900,2); wind(C2-.4,C3+.3,.20,220,1300,3); wind(C3-.3,DUR,.13,200,1100,4); wind(C2,DUR,.035,1800,4200,5)
for i in range(3): breath(.15+i*.62,.26,.42,i)                # the horse, spent
fall(1.76,.75); breath(2.35,.24,1.1,4)
for t,v in((C1+1.35,.30),(C1+1.8,.34),(C1+3.95,.42)): hit('frame',t,v,-.1,.25)       # its legs over his shoulders; he sinks back
S=C1+1.9; breath(S+.75,.17,.7,7,-.1); breath(S+2.55,.19,1.0,8,-.1); fall(S+4.72,.50); breath(S+4.95,.17,.6,9,-.1)
for i,a in enumerate(Scene.ST):
    if C2+a+.7<C3: crunch(C2+a+.66,.46,-.15+.05*i,i); hit('frame',C2+a+.68,.20,0,.3)
breath(C2+5.8,.18,.6,11,-.1); hit('frame',C2+6.42,.30,0,.3)
for i,a in enumerate(Scene.S4): crunch(C3+a+.66,.50,-.25+.09*i,20+i)
hit('frame',C3+5.72,.36,.05,.3); hit('sand',C3+5.76,.6,.1,.3)
for i in range(2): breath(C3+6.72+2.51*i,.23,1.2,30+i,.3)
for t in(28.95,29.55,30.15): hit('boom',t,.17,-.6,.9)         # far away, the enemy's drum
# ---- the music: one khuur, low while he weeps, climbing as he climbs, alone at the top
def bow(t,ms,ds,v,pan=.12,send=.55): add(khuur(tuple(ms),tuple(ds)),t,v,pan,send)
def bed(t,ms,d,v,ins='strings'): [note(ins,t,m,d,v,0,.55) for m in ms]
bed(0,(38,50,57),3.4,.17); bow(.25,(57,60,57,55,50),(.75,.45,.7,.6,1.9),.44)
bed(C1,(38,50,53),2.6,.15); bed(C1+2.6,(41,53,57),1.5,.17); bow(C1+3.0,(50,53,52),(.5,.6,.9),.34)      # the first try fails
bed(S+2.6,(43,50,55,58),1.6,.21); bow(S+2.45,(50,53,55,57,62),(.45,.4,.45,.5,1.5),.50); bed(S+4.3,(38,50,57,62),1.2,.26)
for i,(ms,d) in enumerate((((38,50,57,62),2.4),((46,53,58,62),2.3),((43,50,55,62),2.3),((45,52,57,61),2.2))): bed(C2+.1+i*2.3,ms,d,.25)
bow(C2+.55,(62,67,69,74),(1.05,.55,.55,1.55),.56); bow(C2+4.35,(72,69,67),(.75,.5,1.0),.50); bow(C2+6.85,(69,72,74,69),(.55,.5,1.0,.5),.58)
for i,a in enumerate(Scene.ST[:7]): add(tov(50 if i%2==0 else 45,i%3),C2+a+.02,.50,-.28,.3); add(tov(57,i%3),C2+a+.40,.30,-.18,.3)
add(khoomii(38,(6,6,8,9,8,7,6,6),1.1),C2+.2,.17,0,.6)
bed(C3,(46,53,58,62),3.2,.16); bed(C3+3.2,(41,53,57,60),2.7,.16); bed(C3+5.9,(38,50,57),4.4,.17)
for t,m in((.5,74),(1.6,69),(2.7,70),(3.8,65),(5.9,62),(7.1,69)): note('felt',C3+t,m,1.6,.30,.15,.6)
bow(C3+6.15,(69,67,65,62),(.7,.5,.75,2.2),.36)
# ---- the hall of score.py, and the voice on top
n=sec(3.2); tt=U(n); L=sec(DUR)
def hall(c):
    ir=np.random.default_rng(50+c).normal(size=n)*np.exp(-tt*2.1)*(1-np.exp(-tt*60)); ir=flt(flt(ir,'low',4600),'high',170); ir/=np.sqrt((ir**2).sum()); return flt((dry[c]+fftconvolve(wet[c],ir)[:N]*.58)[:L],'high',34)
M=np.stack([hall(0),hall(1)]); M/=np.percentile(np.abs(M),99.9)/.42
w=wave.open(sys.argv[1]); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,w.getnchannels())[:,0]/32768.; r=w.getframerate(); V=np.zeros(L+SR)
for a,b,t in SRC:
    y=resample_poly(x[int(a*r):int(b*r)],SR,r); on=np.nonzero(np.abs(y)>.012)[0]; y=y[max(0,on[0]-sec(.03)):on[-1]+sec(.12)].copy(); f=sec(.012); y[:f]*=np.linspace(0,1,f); y[-3*f:]*=np.linspace(1,0,3*f); i=sec(t); V[i:i+len(y)]+=y; print('voice',round(t,2),'to',round(t+len(y)/SR,2))
V=V[:L]; V=V/np.sqrt((V[np.abs(V)>.02]**2).mean())*.13; e=np.sqrt(gf(V[::48]**2,6)); d=gf(maximum_filter1d((e>.012).astype(float),420),150); D=np.interp(np.arange(L),np.arange(len(d))*48,d)
rm=[flt(np.random.default_rng(4+c).normal(size=sec(.9))*np.exp(-U(sec(.9))*7),'band',(250,5000)) for c in(0,1)]; rm=[q/np.sqrt((q**2).sum()) for q in rm]
o=np.stack([V+.075*fftconvolve(V,q)[:L] for q in rm])*1.2+M*10**(-8*D/20); g=np.ones(L); g[-sec(.5):]=np.cos(np.linspace(0,np.pi/2,sec(.5))); g[:sec(.05)]=np.linspace(0,1,sec(.05)); o*=g; o=np.where(np.abs(o)>.72,np.sign(o)*(.72+.2*np.tanh((np.abs(o)-.72)/.2)),o)
db=lambda z:round(float(20*np.log10(np.sqrt((z**2).mean())+1e-9)),1); print('voice',db(o[:,D>.9]),'the rest under it',db((M*10**(-8*D/20))[:,D>.9]),'the rest alone',db(M[:,D<.05]),'peak',round(float(np.abs(o).max()),2))
print('every 2 s:',[db(o[:,sec(a):sec(a+2)]) for a in range(0,30,2)])
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o.T*32767).astype('<i2').tobytes())
