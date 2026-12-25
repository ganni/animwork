# final balance of score.wav -> score-master.wav: less sub, a little more air, sensible loudness
import numpy as np, wave
from scipy.signal import butter,sosfiltfilt
w=wave.open('score.wav'); SR=w.getframerate(); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,2).T/32768.
f=lambda o,k,c:np.stack([sosfiltfilt(butter(1,c/(SR/2),k,output='sos'),z) for z in o]).astype(np.float32)
x=x-.50*f(x,'low',85)+.55*f(x,'high',2200); x*=.62/np.percentile(np.abs(x),99.95); x=np.where(np.abs(x)>.7,np.sign(x)*(.7+.2*np.tanh((np.abs(x)-.7)/.2)),x)
o=wave.open('score-master.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x.T*32767).astype('<i2').tobytes()); o.close()
X=np.abs(np.fft.rfft(x[0]))**2; fr=SR/2/len(X); print([(a,round(10*np.log10(X[int(a/fr):int(b/fr)].sum()/X.sum()),1)) for a,b in((20,80),(80,250),(250,1000),(1000,4000),(4000,12000))])
