# The sound of Sanal's chapter (e1 to e8): what is heard on the spot, the music with the instruments of score.py, and the voice on top.
# e6 has its own (e6_sound.py) and is laid in whole.     python ch5_sound.py voicedir e6mix.wav out.wav
import sys,wave,numpy as np
src=open('score.py',encoding='utf-8').read().split('# ---- the tunes')[0]; assert 'T=846' in src; exec(src.replace('T=846','T=262'))      # T: a little longer than the chapter
import e1,e2,e3,e4,e5,e5b,e7,e7b,e8
from scipy.signal import resample_poly
from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d
DU=dict(e1=e1.Scene.DUR,e2=e2.Scene.DUR,e3=e3.Scene.DUR,e4=e4.Scene.DUR,e5=e5.Scene.DUR,e5b=e5b.Scene.DUR,e6=30.6,e7=e7.Scene.DUR,e7b=e7b.Scene.DUR,e8=e8.Scene.DUR); O={}; a=0.
for n_,d_ in DU.items(): O[n_]=a; a+=d_
DUR=a; sec=lambda d:int(d*SR); U=lambda n:np.arange(n)/SR; R=np.random.default_rng(11)
# ---- on the spot
def wind(a,b,v,lo,hi,seed):
    n=sec(b-a); q=np.random.default_rng(seed); t=U(n); g=.55+.30*np.sin(2*np.pi*t/5.3+seed)+.15*np.sin(2*np.pi*t/2.1+seed*2); add(np.stack([flt(q.normal(size=n),'band',(lo,hi))*g,flt(q.normal(size=n),'band',(lo,hi))*np.roll(g,sec(.5))])*env(n,.6,.8),a,v,0,.12)
def steel(t,v,f=900.,d=1.2,pan=0.):     # a blade: a few high partials that don't fit together
    n=sec(d+.3); u=U(n); x=sum(a*np.sin(2*np.pi*f*r*u+r)*np.exp(-u*k) for r,a,k in((1,.5,5),(1.52,.6,7),(2.41,.5,8),(3.77,.4,11),(5.2,.25,15)))+flt(R.normal(size=n),'high',3500)*np.exp(-u*70)*.8; add(x*env(n,.001,.3),t,v*.30,pan,.35)
def swish(t,v,d=.32,lo=700,hi=3800,pan=0.): n=sec(d); u=np.linspace(0,1,n); add(flt(R.normal(size=n),'band',(lo,hi))*np.sin(np.pi*u**.7)**2,t,v,pan,.2)
def rip(t,v,d=.42): n=sec(d); u=np.linspace(0,1,n); g=(R.uniform(size=n//240+1)>.35).repeat(240)[:n]; add(flt(R.normal(size=n)*(.4+.6*g),'band',(900,7000))*np.sin(np.pi*u**.5),t,v,.1,.25)
def fallen(t,v,pan=0.): hit('frame',t,v,pan,.25); hit('sand',t+.04,v*.9,pan,.25)
def step(t,v,pan=0.): hit('frame',t,v*.42,pan,.2); hit('sand',t+.01,v*.5,pan,.15)
def gallop_(a,b,v,pan=0.,ph=0.,far=False):   # three beats and a rest, twice a second as in the picture
    t=a+ph
    while t<b:
        g=min(1,(t-a)*2+.2)*min(1,(b-t)*2+.2)
        for dt,w in((0,.8),(.11,.65),(.21,1.)): hit('frame' if not far else 'tap',t+dt,v*w*g,pan+R.uniform(-.1,.1),.25); hit('sand',t+dt,v*.7*w*g,pan,.2)
        t+=.5
def walk_(a,b,v,pan=0.,ph=0.,T=1.15):
    t=a+ph
    while t<b: hit('frame',t,v,pan,.2); hit('sand',t,v*.6,pan,.2); t+=T/4
def rumble(a,b,v,lo=36,hi=190): n=sec(b-a); u=U(n); q=np.random.default_rng(3); add(np.stack([flt(q.normal(size=n),'band',(lo,hi))*(.7+.3*np.sin(2*np.pi*4*u+c)) for c in(0,2)])*env(n,.6,1.),a,v,0,.2)
def sob(t,v): n=sec(.5); u=U(n)/.5; add(flt(np.random.default_rng(int(t*10)).normal(size=n),'band',(380,1700))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*7*u*.5)),t,v,.05,.2)
def snort(t,v,d=.55): n=sec(d); u=U(n)/d; add(flt(R.normal(size=n),'band',(260,2100))*(.45+.55*np.sin(2*np.pi*24*d*u)**2)*np.minimum(1,u*14)*np.exp(-u*3.4),t,v,-.1,.25)
def drum(t,pat,v,st=.375):             # x: great drum, o: frame drum, .: rest
    for i,c in enumerate(pat): c=='x' and hit('boom',t+i*st,v,0,.35); c=='o' and hit('frame',t+i*st,v*.75,.1,.3); c=='s' and hit('tap',t+i*st,v*.6,-.2,.25)
bow=lambda t,ms,ds,v,pan=.12,send=.55:add(khuur(tuple(ms),tuple(ds)),t,v,pan,send)
def bed(t,ms,d,v,ins='strings'): [note(ins,t,m,d,v,0,.55) for m in ms]
def pl(t,ms,st,v,pan=-.25): [add(tov(m,i%3),t+i*st,v,pan,.3) for i,m in enumerate(ms) if m]
# ---- e1: the host; one man sent; the lament
o=O['e1']; A,Z,B,C,P_=(o+q for q in e1.Scene.CUTS); rumble(o,A,.5); drum(o+.1,'x.ooxoooxo',.62); add(khoomii(38,(6,6,7,6),.9),o,.26,0,.5); bed(o,(38,45,51),3.2,.14,'low')
for i in range(12): steel(o+1.85+i*.045,.18,1500+90*(i%5),.4,-.5+i*.08)
hit('boom',o+2.05,.8)
bed(A,(43,50,58),2.4,.13); bed(A+2.4,(41,48,57),2.4,.13); pl(A+.35,(62,58,55,50,0,57,53),.55,.34); [step(A+2.2+i*.52+.45,.40,.2-.08*i) for i in range(4)]
bed(Z,(43,50,58),3.6,.12); pl(Z+.2,(55,0,62,0,58,0,55,0),.44,.28); bow(Z+.5,(62,60,62),(.8,.6,1.5),.26); drum(Z+3.95,'x..ox..o.',.50,.44); bed(Z+3.9,(38,45,51),3.9,.17,'low'); rumble(Z+5.6,B,.55); [hit('tap',Z+5.7+i*.105,.26,-.2+.4*(i%2),.25) for i in range(19)]; bow(Z+4.2,(62,63,62,57),(.7,.6,.7,1.5),.36)      # what he is to bring back
steel(B+1.22,.10,1600,.5,-.15); hit('frame',B+1.24,.20,-.15,.3)      # he puts his helmet down
bed(B,(38,50,57),3.6,.13); bow(B+.35,(62,65,62,60,57),(1.0,.7,.6,.6,1.6),.46); bed(B+3.7,(43,50,55,58),3.6,.16); bow(B+4.7,(58,62,60,57,55,57),(.6,.7,.5,.5,.6,1.2),.50); [sob(B+q,.13) for q in(5.1,6.3,7.1)]
bed(C,(46,53,58,62),2.6,.19); bed(C+2.5,(41,53,57,60),2.4,.18); bow(C+.5,(62,65,67,65,62),(.6,.6,.8,.6,1.7),.46); [note('felt',C+q,m,1.6,.30,.15,.6) for q,m in((.6,74),(1.5,72),(2.5,69),(3.4,65))]
bed(C+4.7,(43,50,58,62),1.9,.17); bow(C+4.9,(60,62),(.5,1.),.26); bed(P_,(46,53,58),3.2,.13); bed(P_+3.1,(43,50,55,58),3.2,.14); pl(P_+.2,(58,0,62,65,0,62,0,58,0,60,0,62),.5,.26); K_=o+e1.N4; bed(K_,(41,53,57,60),2.9,.18); bow(K_+.35,(65,69,67),(.6,.7,1.3),.34); hit('frame',K_+.98,.34,.1,.3); add(tov(53,0),K_+.1,.45,.1,.35)      # his khan's promise; old Tseej; Khongor's fist on his heart
# ---- e2: they stand up; three gifts
o=O['e2']; bed(o,(38,50,57),3.8,.12); [(hit('frame',o+t,.34,p,.3),add(tov(m,0),o+t,.55,p,.4),add(tov(m+7,1),o+t+.18,.34,p,.4)) for t,m,p in((.5,50,-.3),(1.4,53,.1),(2.25,57,.35))]
for i,(c,m,f) in enumerate(((e2.C1,(41,53,57,60),620),(e2.C2,(43,55,58,62),1250),(e2.C3,(46,53,58,65),980))): c+=o; bed(c,m,2.7,.15+.02*i); step(c+.45,.3,-.2); steel(c+1.05,.26,f,1.4,.1); hit('frame',c+2.1,.42,0,.3); add(tov(m[1],0),c+.05,.5,-.2,.35); add(tov(m[2],1),c+.42,.34,-.2,.35)
bow(o+e2.C1+.2,(57,60,62),(.8,.6,1.2),.34); bow(o+e2.C2+.2,(62,65,67),(.8,.6,1.2),.40); bow(o+e2.C3+.2,(67,69,70,69),(.6,.5,.6,1.),.46); bow(o+12.9,(69,72,74),(.45,.5,1.6),.50); bed(o+12.6,(38,50,57,62,65),2.6,.24)
# ---- e3: a sweet tune on the road; it breaks off; the beak, in three pushes; the chase
o=O['e3']; A,B,C,D=(o+q for q in(e3.C1,e3.C2,e3.C3,e3.C4)); H_=A+e3.CH; walk_(o,A+2.3,.16,-.2); walk_(A+2.3,o+e3.X1,.08,.25); gallop_(o+e3.X1,o+e3.X2,.32,.2); swish(o+e3.X1,.34,.4,500,2600,.2); wind(o,B,.04,200,1200,21); bed(o,(43,50,58),4.6,.10); bed(o+4.6,(41,48,57),2.6,.10); t=o+.3
for m,d in((74,.55),(77,.35),(79,.8),(77,.35),(74,.35),(72,.7),(74,1.2),(77,.55),(79,.35),(81,.8),(79,.35),(77,.35),(74,1.1),(72,.55),(74,.9)): add(flute(m,d*.95),t,.34,.25,.5); t+=d
pl(o+.3,(50,57,62,57,50,58,62,58,48,57,60,57,50,57,62,0),.55,.26)
hit('frame',A+2.87,.55,-.1,.35); hit('sand',A+2.89,.5,-.1,.35); steel(A+2.88,.10,1900,.5,-.1); bed(A+3.0,(50,51),3.0,.12,'low')      # the bowl falls, and the tune is gone
for i,(q,d) in enumerate(((e3.BK,.6),(e3.BK+1.,.65),(e3.BK+1.95,.6))):
    swish(A+q,.24+.08*i,d,180+60*i,1100+500*i,-.1); steel(A+q+d*.6,.13+.06*i,330+70*i,1.1,-.1); bow(A+q,(50+i,51+i),(.18,d),.24+.07*i,-.1); [note('stac',A+q+j*.09,74+i+j%2,.12,.16+.05*i,-.1) for j in range(6)]
swish(H_-.5,.30,.7,300,2600,-.2); hit('boom',H_+.05,.85); bed(H_+.05,(38,50,51,56),2.6,.30); steel(H_+.1,.42,410,1.8); add(khoomii(38,(11,10,11,10),.8),H_+.2,.26,0,.6)
drum(H_+2.0,'x...x...x..x.x',.34); bed(H_+2.6,(38,44,50),3.4,.17,'low'); [note('stac',H_+2.1+i*.25,(74,75)[i//2%2],.2,.12+.008*i,.2) for i in range(14)]; swish(A+e3.LP,.42,.8,300,2800); note('reed',A+e3.LP+.1,81,.55,.16,-.2)
gallop_(B,D+2.0,.34,.2); wind(B,D+2.,.10,300,1800,22); drum(B,'x.oox.oox.oox.oox.oox.oox.o',.42,.25)
for i in range(27): add(tov(((38,45,50,45),(36,43,48,43),(34,41,46,41),(38,45,50,45))[i//7%4][i%4],i%3),B+i*.25,.50,-.3,.25); note('stac',B+i*.25+.125,((62,63),(60,62),(62,65),(66,67))[i//7][i//4%2],.2,.22+.012*i)
bow(B+.2,(62,65,63,62,60),(.9,.5,.5,.5,1.0),.34); bow(B+3.8,(62,63,65,66,67),(.55,.55,.5,.5,.8),.42); swish(C+1.22,.55,.26,900,5200); steel(C+1.42,.95,760,1.8,-.1); hit('boom',C+1.42,1.); steel(C+1.47,.5,1180,1.2,-.2); [note('reed',C+1.5+i*.13,86-i*2,.2,.16*(1-i*.12),-.4) for i in range(6)]
fallen(D+.50,.75,-.5); bed(C+1.6,(38,50,57,62),3.6,.24); bow(C+2.1,(62,65,67,69,74),(.35,.35,.35,.45,1.5),.52)
# ---- e4: alone to the khan's door; peace, or war? three blows, the door, the banner, the herd
o=O['e4']; q0=o+e4.A0; o0=o+e4.A1; Z4=o+DU['e4']; wind(o,q0+.3,.06,150,600,29); walk_(o,q0,.22,.05); wind(q0,o0,.03,150,600,31); bed(q0,(45,52,57),2.7,.10,'low'); bow(q0+1.95,(62,64),(.3,.9),.24); [hit('boom',q0+q,v,0,.4) for q,v in((.12,.24),(1.2,.20),(2.25,.26))]      # a question, and nobody answers it
bed(o,(38,45),3.3,.15,'low'); add(khoomii(38,(6,7,6),.8),o+.2,.16,0,.5); [hit('boom',o+.15+i*1.15,.5-.05*i) for i in range(3)]; [hit('tap',o+q,.16,p,.3) for q,p in((.9,-.5),(1.5,.4),(2.3,-.2),(2.8,.5))]
bed(o0,(38,44,50),2.8,.16,'low'); wind(o0,o0+3,.04,150,600,28); hit('tap',o0+.60,.35,-.1); step(o0+1.45,.5,-.3); hit('boom',o0+1.75,.8); hit('frame',o0+1.75,.6,-.3); [steel(o0+1.95+i*.07,.22,1300+130*i,.6,.3) for i in range(3)]; drum(o0+2.05,'o.o',.45,.33); note('reed',o0+.55,50,1.2,.20,-.2)
o=o0+e4.C0; A,B=o+e4.C1,o+e4.C2; drum(o+.05,'o.o.o.oox.ooxooxoo',.50,.3); bed(o,(38,45,50),5.4,.17,'low'); rumble(o,A,.35)
for h,f in((1.35,1050),(2.55,820),(4.05,560)): swish(o+h-.2,.5,.26,800,4600); steel(o+h,.80,f,1.4,.1); hit('boom',o+h+.01,.85); fallen(o+h+.85,.30,.3)
hit('boom',o+4.12,1.); hit('frame',o+4.16,.9); bow(o+4.5,(57,62,65),(.3,.3,.9),.46); [step(o+q,.3) for q in(1.95,3.05,3.65,4.65,5.25)]
gallop_(A,B,.42,0); drum(A,'x.ox.ox.ox.ox.',.5,.25); bed(A,(43,50,55,58),1.8,.19); rip(A+1.70,.62); bed(A+1.8,(46,53,58,62),1.6,.26); bow(A+1.85,(62,65,69),(.3,.3,1.1),.52); [note('stac',A+i*.25,(50,50,53,55)[i%4]+12,.2,.30) for i in range(7)]
rumble(B-.2,Z4,1.25,34,220); [gallop_(B,Z4,.26,p,ph) for p,ph in((-.4,0),(.0,.13),(.4,.27),(.6,.38))]
for i,(m,d) in enumerate((((38,50,57,62),1.9),((46,53,58,62),1.9),((43,55,58,62),1.8))): bed(B+i*1.85,m,d,.26); add(tov(m[0],0),B+i*1.85,.6,-.3); hit('boom',B+i*1.85,.6)
bow(B+.15,(69,74,72,69,67,69,74),(.55,.8,.35,.35,.45,.6,1.7),.60)
# ---- e5: the khan comes after him, has the tail, shouts, lets go; the ring; the spears
o=O['e5']; Z5=o+DU['e5']; G_,L_=o+e5.GR+.05,o+e5.LG; A,B,C,D=o+e5.H2,o+e5.SH,o+e5.H3,o+e5.A0; gallop_(o,A,.40,.3); gallop_(o+.9,A,.46,-.45,.13); rumble(o,A+.3,1.0,34,200); drum(o+.05,'x.ox.oxxx.ox.oxxx.ox.o',.48,.24); bed(o,(38,45,50),2.2,.18,'low'); bed(o+1.8,(39,46,51),3.4,.20,'low'); note('reed',o+1.6,51,1.9,.22,-.3)
swish(G_-.22,.40,.26,700,3600); hit('frame',G_,.85,-.1); rip(G_+.02,.22,.30); snort(G_+.12,.8); bow(G_+.05,(74,73),(.18,.75),.42); hit('boom',A+.02,.95); fallen(A+.05,.75); snort(A+.35,.7,.7); [step(A+.45+i*.38,.42,.1) for i in range(7)]; bed(A,(38,44,50),3.0,.20)      # the horse on its hind legs: no drum
hit('boom',B,.65); [step(B+.35+i*.085,.13+.008*i,(-.7,.7)[i%2]) for i in range(32)]; rumble(B+.3,D,1.0,34,200); drum(B+.35,'o.o.o.oxo.oxoxoxoxx',.42,.17); swish(L_,.45,.30,900,5200); fallen(L_+.42,.7,.1); hit('boom',L_+.42,.6)
[(swish(C+q,.22,.22,1500,5200,p),steel(C+q+.30,.13,1150+140*i,.5,p)) for i,(q,p) in enumerate(((0,-.6),(.05,.6),(.12,-.5),(.18,.5),(.27,-.4),(.36,.4)))]; bed(C,(39,45,51),1.2,.20,'low')
o=D; S5=e5.Scene(); wind(O['e5'],Z5,.09,180,1000,23); bed(o,(38,45,51),5.0,.18,'low'); bed(o+4.7,(39,46,52),2.7,.20,'low'); drum(o+.05,'x..ox..ox..ox..oxoxo',.42,.36); Y_=o+e5.CRY; hit('boom',Y_+.02,1.); add(khoomii(38,(9,11,12,11),1.5),Y_,.42,0,.55); note('reed',Y_+.02,62,1.3,.30,0); note('reed',Y_+.05,69,1.2,.24,.1); bow(Y_+.05,(62,69),(.25,1.2),.50); bed(Y_,(38,50,57,62),1.9,.26); drum(Y_+.9,'ooox',.42,.22)      # and he cries out his khan's name in battle
for i,(w,bx,by,an,ti) in enumerate(S5.J): p=-.35 if w==0 else .35; swish(o+ti-.26,.17,.27,1400,5200,p); hit('frame',o+ti,.34,p,.2); hit('tap',o+ti+.005,.42,p,.2)
for i in range(30): swish(o+.4+R.uniform(0,5.0),.06,.5,1600,5200,R.uniform(-.8,.8))
add(khoomii(38,(6,7,6,8,7),1.0),o+.3,.20,0,.5); U5=o+e5.C1; bed(U5,(38,50,57),1.4,.22); bow(U5+.3,(50,57,62,65,69),(.35,.35,.4,.4,1.5),.60); hit('boom',U5+.35,.6); snort(U5+.55,.7,.7); [hit('tap',U5+2.15+i*.095,.22,0,.2) for i in range(24)]
for i,q in enumerate(S5.off):
    if i==0: swish(o+e5.CAPE-.10,.22,.55,900,6500,-.3); swish(o+e5.CAPE+.15,.8,.22,200,1500,-.45)       # his cape is torn off, and sails away
    l=o+q+(.55 if i!=15 else .42); hit('tap',l,.55 if i!=15 else .9,R.uniform(-.4,.4),.3); hit('tap',l+.10,.30 if i!=15 else .5,R.uniform(-.4,.4),.3); hit('frame',l,.16 if i!=15 else .4,0,.3)
fallen(U5+4.65,.9); hit('boom',U5+4.65,.9); bed(U5+1.4,(43,50,55),1.6,.18); bed(U5+2.9,(46,53,58),1.8,.20); bed(U5+4.7,(38,50,57),2.0,.13); bow(U5+5.95,(57,62),(.3,.45),.40)
Q=o+e5.C2; Y5=o+e5.C3; gallop_(Q,Y5+.1,.50,0); drum(Q,'x.oox.oo',.62,.3); swish(Q+.18,.45,.3,700,3800); [(hit('boom',Q+q,.62),steel(Q+q,.4,800+90*i,.8,.1*i),fallen(Q+q+.8,.42,.2+.1*i)) for i,q in enumerate((.53,.88,1.27,1.66))]; bed(Q,(43,50,55,58),1.3,.22); bed(Q+1.25,(46,53,58,62),1.3,.22); bow(Q+.05,(62,65,69,67,65,62),(.3,.3,.45,.3,.35,.8),.54)      # out
gallop_(Y5,Y5+3.4,.20,.35,.1,True); gallop_(Y5+3.0,Z5,.09,.45,.1,True); [step(Y5+q,.34,p) for q,p in((1.5,-.35),(2.1,-.1))]; bed(Y5+.1,(38,45,50),3.2,.13); bed(Y5+3.2,(38,50,57),2.8,.14); bow(Y5+.35,(62,60,57),(.7,.6,1.4),.30,.3); bow(Y5+4.9,(62,65),(.4,.9),.26,.3); snort(Y5+4.0,.16)     # they put their spears down and look after him; his gallop goes away
# ---- e5b: the dry land: a heat, no water, no grass; he gets off; his horse stumbles
o=O['e5b']; N_=o+e5b.N; T_s=N_+e5b.TP; Zb=o+DU['e5b']; wind(o,N_+.2,.05,900,4200,41); wind(o,Zb,.06,160,800,42); note('strings',o,86,3.4,.045,.3,.6); note('strings',o+.1,81,3.3,.05,-.3,.6); bed(o,(38,45),3.5,.12,'low')
[walk_(o,Zb,v,p,ph) for v,p,ph in((.10,.35,.05),(.07,.5,.17))]; walk_(o,N_,.17,-.3,.1); walk_(N_,T_s,.19,-.1); walk_(T_s+1.45,Zb,.19,0.); [step(N_+q*e5b.STEP,.30,.1) for q in(.5,1.5)]; [step(T_s+1.45+q*e5b.STEP,.30,.15) for q in(.5,1.5,2.5,3.5)]
bow(o+.5,(57,55,53,50),(.9,.6,.6,1.1),.26,-.1); snort(o+2.6,.10,.8); fallen(T_s+.10,.46,-.1); snort(T_s+.35,.24,.8); bed(N_,(38,45,50),1.5,.12,'low'); bed(T_s+.3,(43,50,58),2.0,.14); [note('felt',T_s+.55+q,m,1.5,.26,.1,.6) for q,m in((0,70),(.4,69),(.8,65))]; bed(T_s+2.2,(41,48,57),1.4,.13); bow(T_s+1.75,(57,60,57),(.45,.45,.9),.28); [hit('boom',N_+q,.13,-.7,.9) for q in(.5,1.1,3.2,3.8)]      # far behind, the enemy's drum
# ---- e7: he sees; they all want to go; the race
o=O['e7']; A,B=o+e7.C1,o+e7.C2; W7=o+e7.N7; [note('glass',W7+.05+i*.16,m,1.2,.20,-.4+i*.2,.7) for i,m in enumerate((74,77,81,86))]; bed(o,(50,53,57),2.1,.10); bed(W7,(46,53,58),2.1,.11); note('choir',W7+.1,62,3.2,.14,0,.6); wind(W7,A,.05,300,1300,43); bed(o+3.75,(44,50,53,59),1.9,.14); bow(o+3.7,(62,65,68),(.35,.35,1.1),.38)
for i in range(13): add(tov((50,50,57,53,50,55,57,53)[i%8],i%3),A+.05+i*.25,.62,-.2,.25); hit('tap' if i%2 else 'frame',A+.05+i*.25,.30,.2,.2)
[note('reed',A+.55+i*.5,m,.28,.16,.2) for i,m in enumerate((74,75,74,77,75,79))]; [hit('frame',A+.6+i*.31,.34,R.uniform(-.3,.3),.2) for i in range(9)]
P7=A+3.35; hit('boom',P7,.95); swish(P7-.05,.4,.4,300,2600); [fallen(P7+.35+i*.17,.55-.07*i,-.3+.2*i) for i in range(3)]; [step(P7+.10+i*.20,.50,.2+.08*i) for i in range(3)]; steel(P7+.75,.22,1400,.7,-.4)
[step(P7+q,.34,-.1) for q in(.82,1.22)]; swish(P7+1.0,.12,.35,300,2000,.3); hit('frame',P7+1.32,.30,.35,.25); bed(P7+.9,(43,50,57),1.5,.12); pl(P7+1.05,(57,0,62),.17,.45); swish(P7+1.92,.14,.35,400,2600,-.1); bow(P7+1.95,(65,69),(.22,.75),.42); [step(P7+2.47+i*.25,.55,.35+.15*i) for i in range(3)]; [hit('frame',P7+2.45+i*.125,.30+.04*i,.2,.2) for i in range(6)]      # Savar bows and asks; his khan's sign
gallop_(B,o+DU['e7'],.42,.15); gallop_(B,B+2.4,.20,-.5,.2); rumble(B,o+DU['e7'],.45); drum(B,'x.oox.oox.oox.oo',.45,.25)
for i,(m,d) in enumerate((((43,50,55,58),1.5),((46,53,58,62),1.5),((41,53,57,60),1.4))): bed(B+i*1.45,m,d,.21)
bow(B+.1,(67,70,69,67,65,67,70,74),(.3,.3,.3,.3,.35,.4,.5,1.5),.56)
# ---- e7b: the red dust at dawn; what he will have to listen to; the horse gets up
o=O['e7b']; A,B=o+e7b.C1,o+e7b.C2; wind(o,A,.05,200,1000,26); swish(o+.15,.10,.5,1800,6000,-.1); swish(o+1.12,.10,.5,1800,6000,-.1); note('glass',o+.72,81,1.4,.16,-.1,.7); note('glass',o+1.65,86,1.8,.24,-.1,.7); snort(o+2.3,.16); bed(o+4.2,(46,53,58),1.2,.12); wind(B,o+DU['e7b'],.05,200,1000,27); bed(o,(43,50,55),2.2,.10); bed(o+2.1,(46,53,58,62),2.2,.13); [sob(o+q,.07) for q in(.4,3.2,4.6)]; [note('felt',o+2.75+i*.32,m,1.4,.24,-.4,.6) for i,m in enumerate((70,74,77))]; gallop_(o+2.7,A+.2,.07,-.6,0.,True)
pl(A+.05,(46,0,53,58,0,53,46,0,51,0,58,63,0,58,51,0,48,0,57,60,0),.25,.36); [note('stac',A+.55+i*.5,m,.16,.22,.2) for i,m in enumerate((70,74,70,75,72,69,70))]; [note('reed',A+2.9+i*.16,m,.13,.15,-.4) for i,m in enumerate((74,77,74,79,77,81))]; note('reed',A+4.0,70,.34,.17,.25); note('reed',A+4.38,65,.75,.19,.25); hit('frame',A+4.4,.35,.2,.3)
bed(B,(41,48,53),1.3,.12); bed(B+1.2,(43,50,58,62),1.3,.18); bed(B+2.4,(46,53,58,65),2.6,.23); bow(B+.35,(53,55,58,62,65,70),(.35,.35,.35,.4,.5,1.7),.46); step(B+.62,.45,-.1); step(B+.86,.5,-.1); step(B+1.72,.6,.2); step(B+1.80,.5,.2); snort(B+2.22,.42); steel(B+e7b.N9+.85,.42,1180,1.5,-.2); walk_(B+e7b.N9,o+DU['e7b'],.14,.1); [step(B+e7b.N9+.30+i*.60,.26,-.2) for i in range(3)]
C=o+e7b.C3; Z7=o+DU['e7b']; [(step(C+.15+i*.60,.42,.1-.1*i),hit('sand',C+.17+i*.60,.35,.1-.1*i,.2)) for i in range(5)]; steel(C+.12,.45,1180,1.5,.1); rumble(C,Z7,.45); drum(C+.05,'o.o.oxo.oxox',.42,.24); bed(C,(38,45,50,57),1.5,.22); bed(C+1.4,(41,48,53,60),1.6,.25); bow(C+.25,(57,60,62,65,69),(.4,.35,.4,.4,1.2),.50); [hit('tap',C+1.2+i*.09,.18+.01*i,-.6,.3) for i in range(17)]      # down to them
# ---- e8: he can hardly go on; they hold each other; the others; the banner; home
o=O['e8']; A,B,H8,C,CA,K,D,E=(o+q for q in e8.Scene.CUTS); wind(o,C,.07,200,1100,25); drum(o,'o..o..o..',.35,.33); bed(o,(38,45,50),2.2,.14,'low'); swish(o+.22,.4); steel(o+.42,.55,900,.9,-.1); hit('boom',o+.42,.5); fallen(o+1.25,.4,-.4); swish(o+1.02,.4); steel(o+1.22,.5,820,.9,-.1); hit('boom',o+1.22,.5); fallen(o+2.05,.4,-.4)
gallop_(o+1.5,o+4.4,.46,-.1); [(fallen(o+2.2+.2*i,.6,-.3),steel(o+2.2+.2*i,.22,700+200*i,.6,-.3)) for i in range(3)]; hit('boom',o+2.62,.8); fallen(o+3.52,.75,-.2); steel(o+5.42,.34,820,1.2,.2); hit('frame',o+5.45,.2,.2); steel(o+5.62,.22,540,1.,.25); hit('frame',o+5.6,.34,.25); steel(o+5.66,.26,420,1.1,.3); hit('frame',o+5.65,.36,.3)
bed(o+3.7,(43,50,55),2.8,.12)
bed(A,(46,53,58,62),1.6,.20); bed(A+1.5,(41,53,57,60),1.4,.20); bow(A+.15,(62,65,67,69,67,65),(.55,.5,.55,.9,.4,.7),.52); [sob(A+q,.14) for q in(1.3,2.0,2.6)]        # the lament of e1, going up
bed(B,(43,50,58,62),1.9,.18); bed(B+1.9,(46,53,58,65),2.0,.18); pl(B+.15,(50,0,57,0,62,58,0,57,50,0,55,0,58,0),.27,.28); note('felt',B+3.2,77,1.4,.26,.2,.6); bow(B+.3,(65,62,65,69),(.6,.5,.8,1.4),.30)
wind(K,D,.05,200,1000,44); [(hit('frame',K+q+.55,.34,.1,.4),hit('boom',K+q+.56,.42-.04*i,.1,.5),swish(K+q+.05,.08,.5,300,2000,.1),bed(K+q-(.9 if i==0 else 0),((38,45,50),(36,43,48,55),(38,50,57,62))[i],2.1 if i==0 else 1.3 if i==1 else 1.7,.14+.03*i)) for i,q in enumerate(e8.BW)]; bow(K+.3,(57,55,53,50),(.75,.75,.6,.9),.28); [note('felt',K+3.95+i*.28,m,1.3,.26,.1,.6) for i,m in enumerate((69,74))]      # the khan bows three times; Jangar opens his hand
swish(H8+.2,.12,.5,300,2200,-.1); steel(H8+.96,.14,1150,.7,.05); hit('frame',H8+.96,.20,.05); steel(H8+2.0,.12,1500,.8,.1); [gallop_(H8,C+.2,.10+.05*i,p,ph,True) for i,(p,ph) in enumerate(((-.6,0),(-.4,.2)))]; bed(H8,(43,55,58,62),2.6,.20); drum(H8+1.35,'o..o.o',.42,.225); bow(H8+.15,(62,65,67,69),(.55,.5,.55,1.),.42)      # his helmet, set on his head; behind them the others come
for i,b in enumerate(e8.BLOWS): swish(C+b-.18,.35); steel(C+b,.5,860-60*i,.9,.2); hit('boom',C+b,.45); fallen(C+b+.95,.4,.5)
rumble(C,CA+.4,.8); [gallop_(C,CA+.3,.32,p,ph) for p,ph in((-.4,0),(0,.14),(.3,.3))]; drum(C,'x.oox.oox.oox.oo',.6,.25);
wind(CA,K,.06,200,1000,45); [step(CA+.02+.165*i,.55-.07*i,-.1+.05*i) for i in range(5)]; hit('boom',CA+.98,.55); snort(CA+1.02,.18); steel(CA+.95,.16,1300,.9,.4); [walk_(CA+.9,K,.09,p,ph) for p,ph in((-.6,0),(-.4,.13))]; hit('frame',CA+2.14,.34,.05,.4); hit('boom',CA+2.16,.5,.05,.5); bed(CA+.95,(38,45,50),2.0,.18,'low'); bed(CA+1.95,(38,50,57,62),1.6,.17)      # the khan runs, stops, goes down on his knees
[hit('tap',C+1.5+i*.07,.5,R.uniform(-.1,.6),.3) for i in range(12)]
for i,(m,d) in enumerate((((38,50,57,62),1.5),((43,55,58,62),1.5),((45,52,57,64),1.4))): bed(C+i*1.47,m,d,.27); note('choir',C+i*1.47,m[2],1.3,.22,0,.5)
bow(C+.1,(62,65,69,74,72,69,74),(.35,.35,.45,.9,.35,.4,1.3),.60)
F5=D+e8.N5; wind(D,E,.04,200,1100,30); [gallop_(D,E+.2,.07,p,ph,True) for p,ph in((-.5,0),(.5,.2))]; bed(D,(43,50,58),2.7,.13); bed(D+2.6,(41,48,57),2.7,.14); bow(D+.25,(62,65,62,60,57),(.8,.6,.5,.5,1.7),.26); swish(D+.3,.10,.5,300,2200,.1); swish(D+1.45,.13,.45,300,2200,0); swish(D+2.5,.11,.5,300,2200,-.3); step(D+4.45,.24,-.1)      # the banner goes from hand to hand
hit('frame',F5+.05,.16,0,.3); step(F5+1.15,.26,.1); bed(F5,(46,53,58,62),2.4,.19); bed(F5+2.3,(41,53,57,60),2.3,.18); bow(F5+.5,(62,65,67,70,69),(.6,.55,.75,.6,1.4),.46); [note('felt',F5+q,m,1.6,.28,.15,.6) for q,m in((1.9,74),(2.8,77),(3.6,81))]; sob(F5+2.4,.11)      # and he strokes his hair: the tune of e1, going up
[walk_(E,o+DU['e8'],.10,p,ph) for p,ph in((-.3,0),(.2,.13),(.4,.2))]; bed(E,(38,50,57,62),2.0,.25); bed(E+1.95,(46,53,58,62),1.9,.24); bed(E+3.8,(38,50,57,62,66),2.2,.26)
bow(E+.3,(69,72,74,72,69,67,69,74),(.5,.4,.8,.4,.4,.5,.7,1.9),.56); pl(E+.1,(50,57,62,57,46,53,58,53,50,57,62,66),.46,.32); [note('felt',E+4.1+i*.35,m,1.5,.26,.2,.6) for i,m in enumerate((74,78,81))]
# ---- the hall of score.py; e6 as it is; the voice
n=sec(3.2); tt=U(n); L=sec(DUR)
def hall(c): ir=np.random.default_rng(50+c).normal(size=n)*np.exp(-tt*2.1)*(1-np.exp(-tt*60)); ir=flt(flt(ir,'low',4600),'high',170); ir/=np.sqrt((ir**2).sum()); return flt((dry[c]+fftconvolve(wet[c],ir)[:N]*.58)[:L],'high',34)
M=np.stack([hall(0),hall(1)]); M/=np.percentile(np.abs(M),99.7)/.42
p=np.sqrt(gf((M**2).mean(0)[::480],60))+1e-4; G=np.clip((.085/p)**.38,.6,1.7); M*=np.interp(np.arange(L),np.arange(len(G))*480,G)      # the quiet scenes a little nearer, the battles a little further off
V=np.zeros(L+SR); VT=[]
for S,m in(('e1',e1),('e2',e2),('e3',e3),('e4',e4),('e5',e5),('e5b',e5b),('e7',e7),('e7b',e7b),('e8',e8)):
    for id_,t in m.VO:
        w=wave.open(f'{sys.argv[1]}/{id_}.wav'); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,w.getnchannels())[:,0]/32768.; y=resample_poly(x,SR,w.getframerate()); f=sec(.012); y[:f]*=np.linspace(0,1,f); y[-3*f:]*=np.linspace(1,0,3*f); i=sec(O[S]+t); V[i:i+len(y)]+=y; VT.append((id_,round(O[S]+t,2),round(O[S]+t+len(y)/SR,2)))
bad=[(a[0],b[0]) for a,b in zip(VT,VT[1:]) if a[2]>b[1]-.10]; print('phrases too close:',bad or 'none')
V=V[:L]; V=V/np.sqrt((V[np.abs(V)>.02]**2).mean())*.13; e=np.sqrt(gf(V[::48]**2,6)); d=gf(maximum_filter1d((e>.012).astype(float),420),150); Dk=np.interp(np.arange(L),np.arange(len(d))*48,d)
rm=[flt(np.random.default_rng(4+c).normal(size=sec(.9))*np.exp(-U(sec(.9))*7),'band',(250,5000)) for c in(0,1)]; rm=[q/np.sqrt((q**2).sum()) for q in rm]
o6=sec(O['e6']); g=np.ones(L); k=sec(.25); n6=sec(DU['e6']); g[o6-k:o6]=np.linspace(1,0,k); g[o6:o6+n6]=0; g[o6+n6:o6+n6+k]=np.linspace(0,1,k)
o_=np.stack([V+.075*fftconvolve(V,q)[:L] for q in rm])*1.2+M*g*10**(-9*Dk/20); o_=np.where(np.abs(o_)>.72,np.sign(o_)*(.72+.2*np.tanh((np.abs(o_)-.72)/.2)),o_)
w=wave.open(sys.argv[2]); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,w.getnchannels()).T/32768.; assert w.getframerate()==SR; m=min(x.shape[1],n6); o_[:,o6:o6+m]+=x[:,:m]
z=np.ones(L); z[-sec(1.):]=np.cos(np.linspace(0,np.pi/2,sec(1.))); z[:sec(.05)]=np.linspace(0,1,sec(.05)); o_*=z
db=lambda z:round(float(20*np.log10(np.sqrt((z**2).mean())+1e-9)),1); on=Dk>.9; print('voice',db(o_[:,on]),'the rest under it',db((M*10**(-9*Dk/20))[:,on]),'the rest alone',db((M*g)[:,(Dk<.05)&(g>.9)]),'peak',round(float(np.abs(o_).max()),2))
for S in DU: a,b=sec(O[S]),sec(O[S]+DU[S]); print(S,round(O[S],1),[db(o_[:,q:q+sec(2)]) for q in range(a,b-sec(1),sec(2))])
with wave.open(sys.argv[3],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(o_,-1,1).T*32767).astype('<i2').tobytes())
