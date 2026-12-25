# finds stepping motion: frames whose change alternates strongly between large and small. python3 judder.py a1,a2
import sys,subprocess,numpy as np
for n in sys.argv[1].split(','):
    b=subprocess.run(f'ffmpeg -v error -threads 1 -i seg/{n}.mp4 -vf scale=480:270:flags=area,format=gray -f rawvideo -'.split(),capture_output=True).stdout; F=np.frombuffer(b,np.uint8).reshape(-1,270,480).astype(np.int16)
    D=np.abs(np.diff(F,axis=0)); d=D.reshape(len(D),9,30,16,30).mean((2,4)); out=[]      # change per block of 30 px
    for s in range(40,len(d)-60,60):
        w=d[s:s+60]; m=w.mean(0)+.05; hf=np.abs(w[1:-1]*2-w[:-2]-w[2:]).mean(0)/m/2; big=(m>.8); 
        if big.any(): k=np.unravel_index(np.argmax(np.where(big,hf,0)),hf.shape); out.append((round(float(hf[k]),2),round(s/60,1),(k[1]*120,k[0]*120),round(float(m[k]),1)))
    out.sort(reverse=True); print(n,out[:2],flush=True)
