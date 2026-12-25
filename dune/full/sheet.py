import sys,time,traceback; from film import *
names=sys.argv[1].split(','); ts=[float(x) for x in sys.argv[2].split(',')]; W=int(sys.argv[4]) if len(sys.argv)>4 else 480; rows=[]
for n,c in FILM:
    if n not in names: continue
    try:
        a=time.time(); s=c(); b=time.time(); fr=[s.frame(t*s.dur) for t in ts]; print(n,'init %.1f frame %.3f'%(b-a,(time.time()-b)/len(ts)),flush=True)
    except Exception: traceback.print_exc(limit=-2); print('FAIL',n); fr=[np.zeros((1080,1920,3),np.uint8)]*len(ts)
    r=np.hstack([cv2.resize(x,(W,W*9//16),interpolation=cv2.INTER_AREA) for x in fr]).copy(); cv2.putText(r,n,(8,24),0,.7,(255,255,255),2); rows.append(r)
cv2.imwrite(sys.argv[3],np.vstack(rows)[:,:,::-1],[1,88])
