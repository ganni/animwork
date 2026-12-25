import sherpa_onnx as s,soundfile as sf,sys,glob,re
from multiprocessing import Pool
D='models/sherpa-onnx-whisper-small.en/small.en-'; R=None
def go(k):
    global R
    if R is None: R=s.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
    x,sr=sf.read(f'nar/{k}.wav',dtype='float32'); t=R.create_stream(); t.accept_waveform(sr,x); R.decode_stream(t); return k,t.result.text.strip()
if __name__=='__main__':
    from narr import L; T={n+h:q for n,a,b in L for h,q in(('a',a),('b',b)) if q}; ks=sys.argv[1].split(',') if len(sys.argv)>1 else list(T)
    N=lambda q:re.sub(r'[^a-z0-9 ]','',q.lower().replace('-',' ')).split()
    with Pool(4) as p:
        for k,t in p.imap(go,ks):
            bare=set(N(re.sub(r'\{.*?\}','',T[k])))-set(N(t))
            if bare or '{' in T[k]: print(k,'|',t,'| MISSING',sorted(bare) if bare else '')
