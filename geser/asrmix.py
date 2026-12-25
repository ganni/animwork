# is every word still understood over the music? recognition on the finished mix
import sherpa_onnx as s,soundfile as sf,sys,re,json; from narr import L
D='models/sherpa-onnx-whisper-small.en/small.en-'; R=s.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
P=json.load(open('snd/places.json')); T={n+h:q for n,a,b in L for h,q in(('a',a),('b',b)) if q}; N=lambda q:re.sub(r'[^a-z0-9 ]','',q.lower().replace('-',' ')).split()
for k in sys.argv[1].split(','):
    a,l=P[k]; x,sr=sf.read('snd/mix.wav',start=int((a-.15)*48000),frames=int((l+.4)*48000),dtype='float32'); t=R.create_stream(); t.accept_waveform(sr,x.mean(1)); R.decode_stream(t); q=t.result.text.strip(); m=set(N(re.sub(r'\{.*?\}','',T[k])))-set(N(q)); print(k,'|',q,'| MISSING '+' '.join(m) if m else '',flush=True)
