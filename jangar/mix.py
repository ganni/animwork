# narration (nar/*.wav) + score.wav -> mix.wav (music steps back under the voice), narration.srt times printed for the page
import numpy as np,wave,json; from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve; from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d
from fit import places; from film import FILM; from narr import L
SR=48000; T=846; S={}; u=0
for n,c in FILM: S[n]=u; u+=c.dur
rd=lambda p:(lambda w:np.frombuffer(w.readframes(-1),'<i2').reshape(-1,w.getnchannels()).T/32768.)(wave.open(p))
P,R=places(); V=np.zeros(T*SR); fl=lambda x,k,f,o=2:sosfiltfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x)
for k,s in P.items():
    x=resample_poly(rd(f'nar/{k}.wav')[0],2,1); x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13; f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f*3:]*=np.linspace(1,0,f*3); i=int((S[k[:-1]]+s)*SR); V[i:i+len(x)]+=x[:len(V)-i]
V=fl(V,'high',75); V+=.18*fl(V,'low',240)-.10*fl(V,'band',(300,520))+.22*fl(V,'high',5200)      # warmth, less box, a little air
e=np.sqrt(gf((V[::48]**2),6)); g=np.minimum(1,(.16/np.maximum(e,1e-4))**.45); V*=np.interp(np.arange(len(V)),np.arange(len(g))*48,gf(g,12)); V*=1.25
rng=np.random.default_rng(4); n=int(.9*SR); t=np.arange(n)/SR; rm=[fl(rng.normal(size=n)*np.exp(-t*7),'band',(250,5000)) for _ in(0,1)]; rm=[r/np.sqrt((r**2).sum()) for r in rm]; vs=np.stack([V+.075*fftconvolve(V,r)[:len(V)] for r in rm])
on=maximum_filter1d((e>.012).astype(float),int(.5*1000)); d=gf(on,170); duck=10**(-(10*d)/20)      # 1 kHz envelope
M=rd('score.wav'); D=np.interp(np.arange(T*SR),np.arange(len(duck))*48,duck); mid=np.stack([fl(m,'band',(900,3800)) for m in M]); dd=np.interp(np.arange(T*SR),np.arange(len(d))*48,d)
low=np.stack([fl(m,'low',80) for m in M]); M=(M-.35*low-.35*mid*dd)*D*.60
o=vs+M; o=np.where(np.abs(o)>.72,np.sign(o)*(.72+.2*np.tanh((np.abs(o)-.72)/.2)),o)
def wr(p,x):
    with wave.open(p,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.T*32767).astype('<i2').tobytes())
o*=.84; wr("mix.wav",o); wr('music-only.wav',np.clip(rd('score.wav')*.62,-1,1))
q=dd>.95; r=lambda x:20*np.log10(np.sqrt((x**2).mean())); print('voice',r(vs[:,q]),'music under it',r(M[:,q]),'music alone',r(M[:,dd<.05]),'peak',np.abs(o).max(),'voice share',q.mean())
