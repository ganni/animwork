# music.npy + fx.npy + ../nar/*.wav -> mix.wav (whole film), music-only.wav (no voice), places.json (when each line is spoken)
import numpy as np,wave,json; from scipy.signal import butter,sosfiltfilt,resample_poly,fftconvolve; from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d as mx; from concurrent.futures import ThreadPoolExecutor
import soundfile as sf
SR=48000; T=945; n=T*SR; TM=json.load(open('times.json')); LEN=json.load(open('../nar/len.json')); BLK=48
fl=lambda x,k,f,o=2:sosfiltfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x).astype(np.float32)
up=lambda e:np.interp(np.arange(n),np.arange(len(e))*BLK+BLK/2,e).astype(np.float32)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
par=lambda f,xs:list(ThreadPoolExecutor(4).map(f,xs))
# ---- where each line goes
P={}
for k,s,d,c in TM:
    a,b=k+'a',k+'b'; t=.95 if k[0]=='x' else .6
    if a in LEN: P[a]=s+t; e=t+LEN[a][0]
    else: e=0
    if b in LEN:
        u=max(c+.15,e+.3); u=min(u,max(e+.22,d-.45-LEN[b][0])); P[b]=s+u
        if u+LEN[b][0]>d-.05: print('late',b,round(u+LEN[b][0]-d,2))
json.dump({k:[round(v,3),LEN[k][0]] for k,v in P.items()},open('places.json','w'))
V=np.zeros(n,np.float32)
for k,s in P.items():
    x,sr=sf.read(f'../nar/{k}.wav'); x=resample_poly(x,2,1); x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13; f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f*3:]*=np.linspace(1,0,f*3); i=int(s*SR); V[i:i+len(x)]+=x[:n-i]
V=fl(V,'high',75); lo,box,air=par(lambda a:fl(V,*a),[('low',240),('band',(300,520)),('high',5200)]); V=V+.18*lo-.10*box+.22*air
e=np.sqrt(gf(V[::BLK]**2,6)); g=np.minimum(1,(.16/np.maximum(e,1e-4))**.45); V*=up(gf(g,12))*1.25
rng=np.random.default_rng(4); m=int(1.1*SR); t=np.arange(m)/SR
def room(j): r=fl(np.random.default_rng(4+j).normal(size=m)*np.exp(-t*6),'band',(250,5000)); r/=np.sqrt((r**2).sum()); return (V+.075*fftconvolve(V,r)[:n]).astype(np.float32)
vs=np.stack(par(room,(0,1)))
on=mx((e>.012).astype(float),int(.5*1000)); d=gf(on,170); D=up(d)
# ---- music: loud and quiet scenes a little closer together, the loud peaks rounded, a clear middle for the voice
M=np.load('music.npy'); F=np.load('fx.npy')
g=np.zeros(T*1000)
for k,s,dd,c in TM: L=db(M[:,int(s*SR):int((s+dd)*SR)]); g[int(s*1000):int((s+dd)*1000)]=np.clip((-15.5-L)*.42,-4,4)
M*=up(10**(gf(g,500)/20))
def level(x,th,r,att=8,rel=160):      # smooth compressor on the loudest of both sides
    e=np.sqrt(gf((x[:, ::BLK]**2).max(0),att)); e=np.maximum(mx(e,30),1e-5); g=np.minimum(1,(th/e)**(1-1/r)); return x*up(gf(g,rel/3))
F=level(F*1.6,.17,2.4,6,120); F=np.sign(F)*np.where(np.abs(F)>.5,.5+.35*np.tanh((np.abs(F)-.5)/.35),np.abs(F))
mid=np.stack(par(lambda x:fl(x,'band',(900,3800)),M)); low=np.stack(par(lambda x:fl(x,'low',80),M))
M=level(M-.42*low,.22,2.2)
def out(voice):
    duck=10**(-(9.5*D)/20) if voice else 1.; df=10**(-(6.0*D)/20) if voice else 1.
    o=(M-(.35*mid*D if voice else 0))*duck*.74+F*df*.74+(vs if voice else 0); th=.70; a=np.abs(o); return np.where(a>th,np.sign(o)*(th+.22*np.tanh((a-th)/.22)),o)
def wr(p,x): sf.write(p,x.T,SR,subtype='PCM_16')
o=out(True); q=D>.95
print('voice',db(vs[:,q]).round(1),'music under it',db((M*10**(-9.5/20)*.74)[:,q]).round(1),'fx under it',db((F*10**(-6.0/20)*.74)[:,q]).round(1),'music alone',db(M[:,D<.05]*.74).round(1),'fx alone',db(F[:,D<.05]*.74).round(1),'share',q.mean().round(2),'peak',np.abs(o).max())
print(' '.join(f"{k}:{db(M[:,int(s*SR):int((s+dd)*SR)]*.74):.0f}/{db(F[:,int(s*SR):int((s+dd)*SR)]*.74):.0f}" for k,s,dd,c in TM))
par(lambda a:wr(*a),[('mix.wav',o),('music-only.wav',out(False)*.95)])
