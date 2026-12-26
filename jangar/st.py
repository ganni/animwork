import sys,importlib,os,time
from redo import *; import figs
for c in [f[:-3] for f in sorted(os.listdir('.')) if f.startswith('ch') and f.endswith('.py')]: importlib.import_module(c)
from multiprocessing import Pool
figs.BLINK[0]=0
T=eval(sys.argv[2]) if len(sys.argv)>2 else (1.5,3.6,5.2,6.8,8.6,10.8)
def g(n):
    t0=time.time(); s=film.D_[n](); r=[]
    for t in T: im=cv2.resize(s.frame(t),(800,450),interpolation=cv2.INTER_AREA)[:,:,::-1].copy(); cv2.putText(im,f'{n} {t}',(6,22),0,.7,(255,255,255),2); r.append(im)
    print(n,round(time.time()-t0,1),flush=True); return n,r
if __name__=='__main__':
    N=sys.argv[1].split(',')
    with Pool(4) as p: R=dict(p.map(g,N,chunksize=1))
    rows=[]
    for n in N:
        r=R[n]
        while len(r)%3: r.append(r[0]*0)
        rows+=[np.hstack(r[i:i+3]) for i in range(0,len(r),3)]
    cv2.imwrite(sys.argv[3] if len(sys.argv)>3 else 'stills.jpg',np.vstack(rows),[1,82])
