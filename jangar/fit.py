# where each spoken line starts, inside its scene
import json
def places():
    R=json.load(open('nar/len.json')); P={}
    from narr import L
    for n,a,b in L:
        la=R[n+'a'][0]
        if n[0]=='x': P[n+'a']=1.0; continue
        if n=='o1': s0=1.6
        elif n=='o2': s0=2.0
        elif n=='z1': s0=1.2
        else: s0=.65
        P[n+'a']=s0; P[n+'b']=max(6.2,s0+la+.35) if n not in('z1','o2') else (6.9 if n=='z1' else 4.6)
    return P,R
if __name__=='__main__':
    P,R=places(); sl=[]
    for k,s in P.items():
        d=6 if k[0]=='x' else 18 if k[:2]=='z1' else 12
        if k[-1]=='b' or k[0]=='x':
            e=s+R[k][0]
            if e>d-.15: print(k,'ends',round(e,2),'A',R[k[:-1]+'a'],'B',R.get(k))
