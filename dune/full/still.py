import sys,time; from scenes import *
which=sys.argv[1].split(',') if sys.argv[1]!='all' else [a for a,_ in ALL]; ts=[float(x) for x in sys.argv[2].split(',')]; rows=[]
for n,c in ALL:
    if n not in which: continue
    a=time.time(); s=c(); b=time.time(); r=[]
    for t in ts: r.append(s.frame(min(t*s.dur,s.dur-.02)))
    print(n,round(b-a,1),round((time.time()-b)/len(ts),3))
    if len(sys.argv)>4: cv2.imwrite(f'full_{n}.jpg',r[-1][:,:,::-1])
    rows.append(np.hstack([cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in r]))
cv2.imwrite(sys.argv[3],np.vstack(rows)[:,:,::-1],[1,88])
