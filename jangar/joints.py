# People with joints, for every hero of figs.py: they kneel, walk, reach, hold and turn their heads. (bearer.py: the same for Sanal under his horse.)
#   python joints.py out.jpg     a sheet of poses
from props import *
from bearer import T_,ik,turn,Figs,TH,SH,FT,HS
Q=1.5; CR=lambda P,closed=True:cr(P,closed)
def key(t,*ks):                         # (time, value) with soft ways between
    if t<=ks[0][0]: return ks[0][1]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<b: return lerp(u,v,float(ss(a,b,t)))
    return ks[-1][1]
SAD=dict(brow='sad',by=-57)
import figs
_beard=figs.beard
def _low(c,h,f,S,G,d,line,*m):          # a khan's moustache with its tips down, for when he isn't smiling
    if h.get('bk') not in('low','level'): return _beard(c,h,f,S,G,d,line,*m)
    col=h['beard']; ch=S[-1][0]; y=f['my']; e=4 if h['bk']=='low' else -3
    for q in(-1,1): c.fill(limb([(d+q*2,y-7),(d+q*11,y-5),(d+q*19,y+e)],[3,4,1]),col,h=4,r=5)
    c.fill(cr([(d-7,y+5),(d+7,y+5),(d+3,ch+16),(d,ch+22)]),col,h=4,r=4)
figs.beard=_low
FEEL=dict(tender=(-.4,False,dict(brow='sad',by=-57,eye='droop')),calm=(None,False,{}),shut=(None,True,{}),grit=(1,False,{}),strain=(1,True,dict(mouth='set')),grief=(-1,False,SAD),weep=(-1,True,SAD),worn=(-.25,False,dict(brow='flat',by=-56,eye='droop',es=.92,mouth='set')),glad=(4,False,{}),warm=(4,False,dict(brow='plain',eye='kind')),laugh=(2,False,{}),shock=(3,False,{}),shout=(6,False,{}),teeth=(1,False,dict(mouth='set')),pain=(1,True,dict(mouth='set')))
LONG={'jangar','tseej','gumbe','foekhan','girl','elder','shigshirge','mingyan'}
class P:
    """One person. draw(): x,y the ground between the feet, k the size; everything else in the person's own measure (hips 152 over the ground when standing)."""
    def __init__(s,n,long=None,q=None):  # q: how finely the pieces are sewn; about 3.5 for a close-up
        s.n=n; s.q=q or Q; h=s.h=H_[n]; s.f=h.get('fat',1.); s.co=h['coat']; s.tr=h['trim']; s.tex='silk' if h.get('pat') else 'felt'; s.long=n in LONG if long is None else long; s.sk=h.get('sk',SKIN); s.c={}; s.fem=h.get('fem'); s.b=(36 if not s.fem else 27)*s.f; s.w=(34 if not s.fem else 27)*min(s.f,1.2); s.edge=GOLD if s.co!=GOLD else INK; s.arm=mixc(s.co,'#ffffff',.10) if h.get('arm') else s.co; s.bo=DRED if s.co!=RED else INK
    def pc(s,key_,w,h,ox,oy,fn,flip):
        q=(key_,flip)
        if q not in s.c: s.c[q]=mk(f'jt5{s.n}{"2" if s.n=="jangar" else ""}{key_}',w,h,ox if flip>0 else w-ox,oy,fn,s.q,flip,seed=6)
        return s.c[q]
    def piece(s,n,flip):
        f=s.f; af=min(f,1.15); b=s.b
        if n=='boot': return s.pc(n,130,90,45,50,lambda c:(c.fill(cr([(-15,-16),(14,-16),(17,2),(40,4),(52,-8),(53,8),(44,21),(-16,21)]),s.bo,GOLD,3,h=7,r=9),c.cord([(-12,-12),(12,-12)],3,GOLD)),flip)
        if n=='shin': return s.pc(n,80,130,40,30,lambda c:(c.fill(limb([(0,-4),(1,30),(0,SH-4)],[17,14.5,12.5]),s.bo,GOLD,3.6,h=9,r=13),c.cord([(-14,8),(15,8)],3,GOLD),c.cord(spiral(0,30,7,1.2),2.4,GOLD,tw=False)),flip)
        if n in('th','thf'): col=mixc(s.co,'#000000',.32) if n=='thf' else s.co; return s.pc(n,110,170,55,40,lambda c:c.fill(limb([(0,0),(3,36),(0,TH)],[27*min(f,1.2),23*min(f,1.2),17]),col,s.edge,3.8,h=10,r=16,tex=s.tex),flip)
        if n=='skirt':
            def go(c):
                if s.long: c.fill(cr([(-b,-14),(b,-14),(b+15,50),(b+24,118),(0,128),(-b-24,118),(-b-15,50)]),s.co,s.edge,4.4,h=12,r=24,tex=s.tex); c.fill(limb([(-b-22,116),(0,126),(b+22,116)],[6,6,6]),s.tr,h=3,r=5,tex='silk')
                else: c.fill(cr([(-b-2,-14),(b+2,-14),(b+14,40),(b+18,86),(0,96),(-b-18,86),(-b-14,40)]),s.co,s.edge,4.4,h=11,r=22,tex=s.tex); c.fill(limb([(-b-14,82),(0,91),(b+14,82)],[6,6,6]),s.tr,h=3,r=5,tex='silk')
                if s.h.get('pat'): pattern(c,s.h['pat'],-b+2,b+8,26,104 if s.long else 76,GOLD if s.co!='#d9a02e' else '#a8641a')
                elif s.h.get('arm'):
                    for y in(14,30,46,62):
                        for x in np.arange(-b+2-y*.12,b+y*.12,13): c.cord(circ(x+(y//16%2)*6,y,6.8,9,.25,pi-.25,8),2.6,s.tr if s.tr!=INK else GOLD,tw=False)
            return s.pc('skirt'+('L' if s.long else ''),250,190,125,45,go,flip)
        if n=='sit': return s.pc(n,330,150,165,60,lambda c:(c.fill(cr([(-b,-16),(b,-16),(b+42,8),(b+70,40),(b+40,62),(0,56),(-b-40,62),(-b-70,40),(-b-42,8)]),s.co,s.edge,4.6,h=12,r=24,tex=s.tex),s.h.get('pat') and pattern(c,s.h['pat'],-b-26,b+36,22,50,GOLD if s.co!='#d9a02e' else '#a8641a'),c.cord(cr([(-b-58,46),(-10,30),(b+30,56)],False),3.4,s.tr),c.cord(cr([(b+58,46),(16,28),(-6,30)],False),3.4,s.tr)),flip)
        if n=='body': return s.pc(n,330,260,165,200,lambda c:torso(c,s.n,1,'ride'),flip)
        if n=='ua': return s.pc(n,90,120,45,35,lambda c:c.fill(limb([(0,0),(0,56)],[21*af,16*af]),s.arm,s.edge,4,h=10,r=16,tex=s.tex),flip)
        if n=='fa': return s.pc(n,90,120,45,30,lambda c:(c.fill(limb([(0,0),(0,50)],[16*af,13]),s.arm,s.edge,4,h=10,r=15,tex=s.tex),c.fill(limb([(0,43),(0,53)],[14.5,15.5]),s.tr,INK,2.4,h=5,r=7,tex='silk')),flip)
        dk=mixc(s.sk,'#5a2412',.6)
        if n=='hand': return s.pc(n,60,60,30,30,lambda c:(c.fill([limb([(-11,y),(11,y-1)],[5.4,5.4]) for y in(-9,-1,7)]+[circ(-2,0,11,13)],s.sk,INK,2.6,h=6,r=7),[c.cord([(-6,y),(11,y-1)],1.7,dk,tw=False) for y in(-5,3)]),flip)
        if n=='open': return s.pc(n,70,80,35,30,lambda c:(c.fill([limb([(x*.7,2),(x,17),(x*1.12,l)],[5.4,4.8,3.8]) for x,l in((-9,27),(-3,32),(4,32),(10,26))]+[limb([(9,-2),(19,6),(21,14)],[5.2,4.6,3.6]),circ(0,1,12.5,12)],s.sk,INK,2.6,h=6,r=7),[c.cord([(x*.8,9),(x,17)],1.6,dk,tw=False) for x in(-6,.5,7)]),flip)      # fingers down
    def face(s,feel,look,flip,wave=0,bare=False):
        m,z,ft=FEEL[feel]
        def go(c):
            o=H_[s.n]; H_[s.n]={**o,**(dict(bk='low') if o.get('beard') and o.get('bk','khan')=='khan' and feel in('tender','worn','grief','weep','strain') else dict(bk='level') if s.n=='jangar' and feel in('calm','shut','warm','glad') else {}),'f':{**o.get('f',{}),**ft}}
            try: head(c,s.n,look,wave,m,z,bare)
            finally: H_[s.n]=o
            if bare: c.fill(cr([(-35,-40),(-38,-74),(-20,-96),(4,-100),(26,-93),(38,-72),(35,-40),(28,-58),(14,-69),(-6,-66),(-26,-58)]),INK,'#5a5564',2.6,h=9,r=13); [c.cord(spiral(X,Y,q,1.3,u,z_),2.4,'#6a6478',tw=False) for X,Y,q,u,z_ in((-20,-78,9,.3,1),(0,-84,10,1.6,-1),(20,-79,9,2.8,1),(-31,-60,6,.9,1),(32,-59,6,2.,-1))]
        return s.pc(f'h{feel}{"2" if feel=="warm" else ""}{look}{wave}'+('b2' if bare else ''),220,330,110,205,go,flip)
    def draw(s,f,x,y,k,t=0.,flip=1,h=150.,dx=0.,lean=0.,feet=((-26,0),(24,0)),frot=(0.,0.),hands=((-52,6),(56,4)),grip=(1,1),side=(-1,1),feel='calm',look=1,nod=0.,sit=False,ride=False,hold=(None,None),wear=(),back=(),a=1.,mul=None,sq=None,skew=0.,farb=False,knee=(1,1),blink=True,bare=False,sh=.4,legs=True,palm=(None,None),arms=(1,1),tw=1.):
        """hands: near and far hand, from the shoulders' middle (0,-98), in the body's own directions unless given as ('w',x,y) on the picture.
        hold: (sprite function(flip), turn) for each hand; wear, back: (sprite function, x, y, turn) on the body, in front and behind."""
        F=flip; kw=dict(a=a,mul=mul); st=t+len(s.n)*.61; br=1+.006*sin(st*2.1)
        def put(sp,px,py,r=0.,sh_=.35,**q): f.b(sp,x+F*(px-x)*tw if F<0 or tw<1 else px,py,k,r*F,sh=sh_*sh/.4,**({**kw,**q} if tw==1 else {**kw,**q,'sx':q.get('sx',1.)*tw}))
        bone=lambda n,p,q_,sh_=.28:put(s.piece(n,F),*p,turn(p,q_),sh_)
        hx_,hy_=x+dx*k,y-h*k; B=T_(hx_,hy_,lean,k); foot=lambda j:(x+feet[j][0]*k,y+feet[j][1]*k)
        def leg(j):
            fo=foot(j); r=frot[j]; an=(fo[0]+sin(r)*FT*k,fo[1]-cos(r)*FT*k); hip=B.at(-10 if j==0 else 12,-2); kn,an2=ik(hip,an,TH*k,SH*k,knee[j]); bone('shin',kn,an2); put(s.piece('boot',F),*an2,r,.28); bone('thf' if j else 'th',hip,kn)
        def world(q): return (x+F*(q[1]-x) if F<0 else q[1],q[2]) if q[0]=='w' else B.at(q[0],q[1]-98)
        def arm(j):
            sx=-s.w if j==0 else s.w; S=B.at(sx,-98); to=world(hands[j]); el,w=ik(S,to,56*k,56*k,side[j]); bone('ua',S,el,.3); r=turn(el,w); o=hold[j]
            if o: put(o[0](F),*w,o[1],.35)
            bone('fa',el,w,.3); put(s.piece('hand' if grip[j] else 'open',F),*w,r if palm[j] is None else palm[j],.2); return w
        s.arm_=arm
        for o in back: X,Y=B.at(o[1],o[2]); put(o[0](F),X,Y,lean+o[3],.4)
        if legs and not sit and not ride: leg(1)
        W=[None,None]
        if farb: W[1]=arm(1)
        if legs and not sit:
            if not ride: leg(0)
        if sit: put(s.piece('sit',F),hx_,hy_,0,.4)
        elif not ride: q=sq if sq is not None else min(1.,max(.42,(h-(24 if s.long else 40))/(126. if s.long else 100.))); put(s.piece('skirt',F),hx_,hy_,lean*.35+skew,.38,sy=q,sx=1+(1-q)*.30)
        put(s.piece('body',F),hx_,hy_,lean,.4,sy=br)
        for o in wear: X,Y=B.at(o[1],o[2]); put(o[0](F),X,Y,lean+o[3],.3)
        if ride and legs: leg(0)
        if not farb and arms[1]: W[1]=arm(1)
        fl='shut' if blink and feel in('calm','worn') and (st%3.9)<.13 else feel; X,Y=B.at(3,-119); hd=lambda:put(s.face(fl,look,F,0,bare),X,Y,lean*.55+nod+.012*sin(st*1.3),.38)
        hd(); W[0]=arm(0) if arms[0] else None; s.out=dict(x=x,F=F,B=B,head=B.to(3,-119,-lean*.45+nod),hands=[(x+F*(w[0]-x) if F<0 else w[0],w[1]) for w in W if w]); return s.out
H_['foe2']={**H_['foe'],'sk':'#c79878','bk':'big','fat':1.14,'fw':1.08,'f':{**H_['foe']['f'],'sk':'pear','eye':'small','nose':'bulb','brow':'bushy','bw':5.5,'chk':0}}
H_['foe3']={**H_['foe'],'sk':'#a87a5c','bk':'tuft','f':{**H_['foe']['f'],'sk':'diamond','eye':'hood','nose':'long','brow':'flat','mouth':'thin','chk':0}}
class Foes:                             # the khan's men: three faces, so that a row of them isn't one man
    def __init__(s): s.L=[P('foe'),P('foe2'),P('foe3')]
    def v(s,i): return s.L[int(i*7+i//3)%3]
def turnw(t,*ts,d=.075): return min([1.]+[max(.14,min(1.,abs(t-q)/d)) for q in ts])      # how wide he is while he turns round: a cut-out turns on its edge
def on(o,part,px,py):                    # a place on the body ('B') or the head, as it is on the picture
    X,Y=o[part].at(px,py); return (o['x']+o['F']*(X-o['x']),Y)
def walk(t,t0,n,L=60.,dt=.44):           # n steps from a standing place: how far on, the two feet, their tilt, and how much he rises
    p=[-26.,24.]; up=[0.,0.]
    for i in range(n): e=float(ss(0,.94*dt,t-t0-i*dt)); p[i%2]+=(L if i in(0,n-1) else 2*L)*e; up[i%2]=max(up[i%2],sin(pi*e) if e<1 else 0)
    m=(p[0]+p[1])/2+1; return m,((p[0]-m,-15*up[0]),(p[1]-m,-15*up[1])),(-.28*up[0],-.28*up[1]),5*max(up)
def held(n,w,h,ox,oy,fn): return lambda F:mk('hle'+n,w,h,ox if F>0 else w-ox,oy,fn,Q,F,seed=7)
def axe2(c):                            # Savar's axe: a bearded blade of dark steel with a bright edge, and a spike behind (a round pale one looked like a fan)
    c.cord([(0,70),(0,-206)],9,BRWN,tw=False); c.fill(np.array([(-4,-192),(-40,-176),(-4,-164)],float),'#6f7a8a',INK,2.6,h=6,r=6,tex='silk',gloss=1.)
    E=[(74,-246),(88,-214),(91,-180),(84,-146),(66,-112)]; c.fill(cr([(4,-194),(34,-204)]+E+[(56,-138),(34,-156),(4,-158)]),'#6f7a8a',INK,3.4,h=9,r=12,tex='silk',gloss=1.)
    c.fill(cr(E+[(72,-146),(78,-180),(76,-212)]),'#e6ecf1',h=3,r=4,tex='silk',gloss=1.); c.cord(spiral(38,-180,10,1.2),3,GOLD); c.fill(limb([(0,-204),(0,-148)],[8,8]),GOLD,INK,2.4,h=6,r=7,tex='silk'); [c.cord([(-8,y),(8,y)],2.4,DRED,tw=False) for y in(-192,-160)]
AXE=held('axe2',220,380,90,270,axe2); SWORD=held('sword',80,250,40,200,sword(170))
DAGGER=held('dagger2',70,190,35,145,lambda c:(c.fill(cr([(-9,-10),(-11,-56),(-6,-94),(0,-122),(6,-94),(11,-56),(9,-10)]),'#566078','#eef2f6',3,h=6,r=7,tex='silk',gloss=1.),c.cord([(0,-18),(0,-100)],2,'#c9d2dc',tw=False),c.fill(limb([(-17,-9),(17,-9)],[5.5,5.5]),GOLD,INK,2.4,h=5,r=5,tex='silk'),c.cord([(0,-6),(0,22)],9,INK)))      # Gumbe's black steel dagger, long enough to be seen
SPEAR=held('spear',90,560,45,410,spear(300,120)); CUP=held('cup',70,60,35,40,cup)
if __name__=='__main__':
    import sys; f=Fr(PH); f.im[:]=(214,186,150); G=800; f.im[G-30:]=(120,90,80); k=1.05
    P('sanal').draw(f,130,G,k,hands=((-40,40),(44,40)),grip=(0,0)); P('sanal').draw(f,350,G,k,h=86,lean=.5,feel='grief',nod=.2,hands=((30,20),(60,26)))
    P('savar').draw(f,600,G,k,hands=((40,-40),(80,-60)),hold=((AXE,.3),None)); P('khongor').draw(f,840,G,k,flip=-1,hands=((40,10),(70,20)),hold=((SWORD,.6),None)); P('gumbe').draw(f,1070,G,k,flip=-1,feel='glad',hands=((30,-70),(70,-80)),grip=(0,0))
    P('tseej').draw(f,1300,G,k,flip=1,hands=((20,30),(80,-30)),grip=(1,0)); P('jangar').draw(f,1520,G-60,k,sit=True,h=60,hands=((-30,70),(76,20)),grip=(1,0)); P('girl').draw(f,1760,G,k,flip=1,hands=((40,10),(60,8)),hold=((CUP,0),None),feel='glad')
    cv2.imwrite(sys.argv[1],f.im[:,:,::-1],[1,92])
