# The score of the Гэсэр film: one steady beat per chapter, one cue per scene. Writes score.wav (music) and fx.wav (sounds of the scenes)
from synth import *; import synth, json, sys
_=None
GT=[(0,1),(2,.5),(3,.5),(5,2),(4,1),(3,.5),(2,.5),(3,2),(5,1),(6,.5),(5,.5),(7,3),(5,1),(4,1),(3,1)]; GA=[(7,1.5),(6,.5),(5,2),(6,1),(5,.5),(3,.5),(4,2),(3,1),(4,.5),(3,.5),(2,1),(1,1),(0,5)]      # Гэсэр
JR=[(0,.5),(0,.25),(0,.25),(3,.5),(2,.5),(4,.5),(3,.5),(2,.5),(0,.5),(1,.5),(1,.25),(1,.25),(4,.5),(3,.5),(5,1),(_,1),(5,.5),(4,.5),(3,.5),(4,.5),(2,.5),(3,.5),(1,1),(2,.5),(1,.5),(0,1),(_,1),(0,.5),(0,1.5)]      # Жур
HV=[(4,3),(3,1),(5,4),(6,2),(5,2),(3,5)]; RG=[(2,1.5),(3,.5),(5,1),(4,1),(3,3),(2,1),(1,1.5),(2,.5),(4,1),(3,1),(2,5)]                       # heaven; Рогмо
DM=[(0,2),(1,1),(0,1),(3,2),(2,1),(1,1),(0,2),(1,1),(2,1),(1,1),(0,4)]; MR=[(5,2),(4,1),(3,1),(4,3),(2,1),(3,1.5),(2,.5),(1,2),(0,5)]        # demons; grief
RD=[(0,.5),(2,.5),(3,1),(5,.5),(3,.5),(2,1),(3,.5),(5,.5),(6,1),(7,.5),(6,.5),(5,1),(7,1),(6,.5),(5,.5),(6,1),(3,1),(5,.5),(3,.5),(2,.5),(1,.5),(0,3)]      # riding
CN=[(4,1),(5,.5),(4,.5),(2,1),(4,1),(1,1),(2,.5),(1,.5),(0,2),(2,1),(4,.5),(5,.5),(7,1),(5,1),(4,.5),(2,.5),(1,.5),(2,.5),(0,3)]             # the Chinese court
AR=[(3,2),(4,.5),(3,.5),(1,1),(2,3),(_,1),(4,2),(5,.5),(4,.5),(2,1),(1,1),(0,4)]                                                             # Арлан
D,E,F,G,A,B,C=62,64,53,55,57,59,60; O=(0,2,1,3,2,4,3,1); Q=(0,None,2,None,4,None,3,None)
TM=json.load(open('times.json')); S={n:s for n,s,d,c in TM}; DU={n:d for n,s,d,c in TM}; CU={n:c for n,s,d,c in TM}; BEAT={}; GRID={}
groups=[]; 
for n,s,d,c in TM:
    if n[0]=='x' or n in('o1','z1'): groups.append([])
    groups[-1].append(n)
for g in groups:
    t0=S[g[0]]; L=sum(DU[n] for n in g); tempo={'x4':.72,'x7':.70,'x11':.82,'x12':.80,'z1':.875,'o1':.75}.get(g[0],.76); NN=round(L/tempo); bt=L/NN; k=[round((S[n]-t0)/bt) for n in g]+[NN]
    for n,a,b in zip(g,k,k[1:]):
        BEAT[n]=bt; m=4 if n[0]!='x' else 2; q,r=divmod(b-a,m); u=a; GRID[n]=[]
        for i in range(m): w=q+(1 if i<r else 0); GRID[n].append((t0+u*bt,w)); u+=w
NB=lambda n:sum(w for _t,w in GRID[n])
def sc(n,key,md,ch,I,mel=None,ins='khuur',o=0,mv=.55,st=0,dr=0,pad='strings',ar=None,pat=O,puls=0,lo=50,two=None):
    b,BT=GRID[n],BEAT[n]; ch=ch.split(); pads(b,BT,key,ch,.34*I+.14,pad,lo); bass(b,BT,key,ch,.34*I+.12,puls)
    if st: strum(b,BT,key,ch,.30*I+.26,st)
    if dr: drums(b,BT,dr,.30+.6*I)
    if ar: arp(ar,b,BT,key,ch,(.28*I+.15)*(1.25 if ar=='pluck' else 1),pat,69 if ar=='glass' else 60)
    if mel: tune(ins,b[0][0],BT,NB(n),key+o,md,mel,mv,.12)
    if two: tune(two[0],b[0][0],BT,NB(n),key+two[1],md,two[2] if len(two)>3 else mel,two[-1],-.15)
def card(n,key,md='m',dark=0):
    b,BT=GRID[n],BEAT[n]; t=S[n]; pads(b,BT,key,['i' if md!='M' else 'I']*2,.24,'choir' if dark else 'strings',50); add(horn((key-26)%12+26,3.4),t+.5,.50 if dark else .34,0,.5); bell(t+.75,74 if md!='M' else 79,.42); boom(t+.75,.5)
    for k,d in enumerate((0,2,3,5,7)): add(tov(deg((key-50)%12+50,md,d),k%3),t+1.5+k*BT/4,.5,-.24+.12*k,.5)
from concurrent.futures import ThreadPoolExecutor
def finish(name):
    N=synth.N; n=int(3.4*SR); tt=np.arange(n)/SR; d,w=synth.dry,synth.wet
    def hall(c):
        ir=np.random.default_rng(50+c).normal(size=n)*np.exp(-tt*2.)*(1-np.exp(-tt*60)); ir=flt(flt(ir,'low',4600),'high',170); ir/=np.sqrt((ir**2).sum()); return flt(d[c]+fftconvolve(w[c],ir)[:N]*.58,'high',30)[:T*SR].astype(np.float32)
    with ThreadPoolExecutor(2) as p: x=np.stack(list(p.map(hall,(0,1))))
    np.save(name+'.npy',x); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    print(name,'peak',np.abs(x).max(),' '.join(f'{n}:{db(x[:,int(s*SR):int((s+d)*SR)]):.0f}' for n,s,d,c in TM))
