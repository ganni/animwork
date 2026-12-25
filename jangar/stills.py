import sys; from board import *
names=[n for n in NAMES if n[0]!='x']
if __name__=='__main__':
    figs.BLINK[0]=0
    with Pool(4) as p:
        for n in p.imap_unordered(g,names,chunksize=1): print(n,end=' ',flush=True)
