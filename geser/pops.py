# finds things that appear or vanish in one frame: python3 pops.py out.jpg a1,a2 -> list, and a sheet with the picture before and after
import sys,subprocess,numpy as np,cv2; rows=[]
for n in sys.argv[2].split(','):
    b=subprocess.run(f'ffmpeg -v error -threads 1 -i seg/{n}.mp4 -vf scale=640:360:flags=area,format=gray -f rawvideo -'.split(),capture_output=True).stdout; F=np.frombuffer(b,np.uint8).reshape(-1,360,640)
    d=np.stack([cv2.absdiff(F[i+1],F[i]).reshape(18,20,32,20).mean((1,3)) for i in range(len(F)-1)]); e=np.pad(d,((2,2),(0,0),(0,0)),mode='edge'); nb=np.maximum(np.maximum(e[:-4],e[1:-3]),np.maximum(e[3:-1],e[4:])); s=(d-1.6*nb)*(d>14); last=-9
    for i in np.argsort(-s.reshape(len(s),-1).max(1))[:6]:
        v=s[i].max()
        if v<12 or i<38: continue
        y,x=np.unravel_index(np.argmax(s[i]),s[i].shape); k=int((s[i]>8).sum()); print(f'{n} {(i+1)/60:.2f}s at {x*60+30},{y*60+30} size {k} strength {v:.0f}',flush=True)
        h=[cv2.putText(cv2.resize(F[j],(320,180)),f'{n} {(i+1)/60:.2f}',(6,20),0,.55,255,2) for j in(i,i+1)]; [cv2.circle(q,(x*10+5,y*10+5),16,255,2) for q in h]; rows.append(np.hstack(h))
if rows:
    if len(rows)%3: rows+=[rows[0]*0]*(3-len(rows)%3)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(rows[i:i+3]) for i in range(0,len(rows),3)]))
