# checks finished segments: jumps (frame differences far above their neighbours), black or frozen stretches; and a sheet of stills. python3 qc.py a1,a2 out.jpg
import sys,subprocess,numpy as np,cv2; from concurrent.futures import ThreadPoolExecutor; from movie import DUR,cut
W,H=320,180
def rd(n):
    p=subprocess.run(f'ffmpeg -v error -threads 1 -i seg/{n}.mp4 -vf scale={W}:{H}:flags=area -f rawvideo -pix_fmt rgb24 -',shell=True,capture_output=True).stdout; return n,np.frombuffer(p,np.uint8).reshape(-1,H,W,3)
rows=[]
for n,F in ThreadPoolExecutor(2).map(rd,sys.argv[1].split(',')):
    if not len(F): print(n,'not finished'); continue
    G=F[:,:,:,1].astype(np.int16); d=np.abs(np.diff(G,axis=0)).mean((1,2)); med=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]); sp=[(round((i+1)/60,2),round(float(d[i]),1),round(float(med[i]),2)) for i in range(len(d)) if d[i]>max(1.2,3.2*med[i]+.5)]
    fz=int((d<.004).sum()); print(n,len(F),'want',round(DUR[n]*60),'cut',cut(n),'| jumps',sp[:8],'| frozen',fz,'| dark',int((G.mean((1,2))<4).sum()),flush=True)
    k=[int(len(F)*f) for f in(.012,.12,.28,.44,.52,.60,.76,.95)]; rows.append(np.hstack([F[i] for i in k]))
cv2.imwrite(sys.argv[2],np.vstack(rows)[:,:,::-1],[1,88])
