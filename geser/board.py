import sys,os; from cam import *; from multiprocessing import Pool
T2=dict(o1=(4.2,8.5),o2=(3.2,7),a4=(3.2,9.5),b1=(3,9),b3=(2.8,9.5),c7=(3.,9.5))
def shot(n,i,cap=True,sz=None):
    s=S[n]; t=T2.get(n,(s['d']*.30,s['d']*.80))[i]; g=G(bg='#08070c'); play(n,g,t)
    if cap and n!='o2': caption(g,s,1-i,i)
    return g.develop()
def job(a):
    n,i=a
    try: o=shot(n,i); cv2.imwrite(f'st/{n}{"ab"[i]}.jpg',o[:,:,::-1],[1,90]); return n,None
    except Exception as e:
        import traceback; return n,traceback.format_exc()[-600:]
if __name__=='__main__':
    os.makedirs('st',exist_ok=True); ids=[n for n in S if n in globals()]; 
    if len(sys.argv)>1: ids=[n for n in ids if any(n==a or (a.endswith('*') and n.rstrip('0123456789')==a[:-1]) for a in sys.argv[1].split(','))]
    with Pool(4) as p:
        for n,e in p.imap(job,[(n,i) for n in ids for i in(0,1)]):
            if e: print(n,e)
    k=0
    for q in range(0,len(ids),8):
        L=ids[q:q+8]; R=(len(L)+1)//2; Z=np.zeros((R*300,4*534,3),np.uint8)
        for j,n in enumerate(L):
            for i in(0,1):
                f=f'st/{n}{"ab"[i]}.jpg'
                if os.path.exists(f): Z[j//2*300:j//2*300+300,(j%2*2+i)*534:(j%2*2+i)*534+534]=cv2.resize(cv2.imread(f),(534,300),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'/tmp/s{k}.jpg',Z,[1,88]); k+=1
    print(k,'sheets',ids)
