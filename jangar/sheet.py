import sys,traceback,time; from film import *
def go(a):
    n,ts,w=a; c=D_[n]; t0=time.time()
    try: s=c(); t1=time.time(); fr=[s.frame(t) for t in ts]; m=f'{n} init {t1-t0:.1f} frame {(time.time()-t1)/len(ts):.3f}'
    except Exception: m='FAIL '+n+traceback.format_exc(limit=-3); fr=[np.zeros((H,W,3),np.uint8)]*len(ts)
    r=np.hstack([cv2.resize(x,(w,w*9//16),interpolation=cv2.INTER_AREA) for x in fr]); cv2.putText(r,n,(6,20),0,.6,(255,255,255),2); return m,r
if __name__=='__main__':
    from multiprocessing import Pool; ts=[float(x) for x in sys.argv[2].split(',')]; w=int(sys.argv[4]); names=sys.argv[1].split(',')
    if '-' in names[0]: a,b=names[0].split('-'); names=NAMES[NAMES.index(a):NAMES.index(b)+1]
    with Pool(4) as p: R=p.map(go,[(n,ts,w) for n in names],chunksize=1)
    print('\n'.join(m for m,_ in R if 'FAIL' in m) or 'all ok'); h=int(sys.argv[5]) if len(sys.argv)>5 else 1; rows=[r for _,r in R]
    while len(rows)%h: rows.append(np.zeros_like(rows[0]))
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(rows[i:i+h]) for i in range(0,len(rows),h)])[:,:,::-1],[1,88])
