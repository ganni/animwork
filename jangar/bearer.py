# Sanal carrying his horse: a man and a horse sewn from pieces that hinge, so that feet stay where they stand.
# The figures of figs.py stand, sit or ride. This one bends its knees, grips, and bears a weight.
from props import *
Q=1.5                                   # the pieces are drawn at this size
HS=1.2                                  # the horse, against the man (as in e5: 1.5 to 1.35)
LIE=1.5                                 # how far forward its thigh lies when it is down: any less, and the hock comes out under the ground
N_='sanal'; COATC='#333c58'; TH,SH=80.,72.; FT=20.      # thigh, shin, height of the ankle over the sole
M_,DK,MANE,CD=COAT['roan']
FU,FL,RU,RM,RL=76.,70.,64.,66.,62.      # the horse's front leg (upper, lower) and hind leg (upper, middle, lower)
def pc(key,w,h,ox,oy,fn): return mk('br6'+key,w,h,ox,oy,fn,Q,seed=6)
def arm_col(): return mixc(COATC,'#ffffff',.10)
def boot(c): c.fill(cr([(-15,-16),(14,-16),(17,2),(40,4),(52,-8),(53,8),(44,21),(-16,21)]),DRED,GOLD,3,h=7,r=9); c.cord([(-12,-12),(12,-12)],3,GOLD)
def shin(c): c.fill(limb([(0,-4),(1,30),(0,SH-4)],[17,14.5,12.5]),DRED,GOLD,3.6,h=9,r=13); c.cord([(-14,8),(15,8)],3,GOLD); c.cord(spiral(0,30,7,1.2),2.4,GOLD,tw=False)
def thigh(col): return lambda c:c.fill(limb([(0,0),(3,36),(0,TH)],[27,23,17]),col,GOLD,3.8,h=10,r=16)
def skirt(c):
    c.fill(cr([(-38,-14),(38,-14),(50,40),(54,86),(0,96),(-54,86),(-50,40)]),COATC,GOLD,4.4,h=11,r=22); c.fill(limb([(-50,82),(0,91),(50,82)],[6,6,6]),TURQ,h=3,r=5,tex='silk')
    for y in(14,30,46,62):
        for x in np.arange(-34-y*.12,36+y*.12,13): c.cord(circ(x+(y//16%2)*6,y,6.8,9,.25,pi-.25,8),2.6,TURQ,tw=False)
def body(c): torso(c,N_,1,'ride')
SAD=dict(brow='sad',bw=5.,by=-57); WORN=dict(brow='flat',bw=4.6,by=-56,eye='droop',es=.92,mouth='set')
FACES=dict(set=(0,False),shut=(0,True),grit=(1,False),grief=(-1,False,1,SAD),weep=(-1,True,1,SAD),        # what his face can do: mood, eyes shut, which way he looks, features
    worn=(-.25,False,1,WORN),strain=(1,True,1,dict(brow='angry',bw=4.8,by=-54,mouth='set')),back=(-.25,False,-1,WORN),sees=(0,False,-1),front=(-.25,False,0,WORN),tender=(-.35,False,1,{**WORN,'brow':'sad'}))
def hd(mood,sleep,look=1,feat=None):
    def go(c):
        o=H_[N_]; H_[N_]={**o,'f':{**o['f'],**(feat or {})}}
        try: head(c,N_,look,0.,mood,sleep)
        finally: H_[N_]=o
    return go
def uarm(c): c.fill(limb([(0,0),(0,56)],[21,16]),arm_col(),GOLD,4,h=10,r=16)
def farm(c):
    c.fill(limb([(0,0),(0,50)],[16,13]),arm_col(),GOLD,4,h=10,r=15); c.fill(limb([(0,43),(0,53)],[14.5,15.5]),TURQ,INK,2.4,h=5,r=7,tex='silk')
def hand(c): c.fill([limb([(-11,y),(11,y-1)],[5.4,5.4]) for y in(-9,-1,7)]+[circ(-2,0,11,13)],'#a8704a',INK,2.6,h=6,r=7); [c.cord([(-6,y),(11,y-1)],1.7,'#5a3520',tw=False) for y in(-5,3)]
def hbody(c):
    B=cr([(-126,-34),(-100,-60),(-46,-52),(20,-50),(78,-64),(122,-38),(130,6),(100,42),(36,50),(-34,40),(-88,34),(-132,2)]); c.fill(B,M_,CD,5.5,h=12,r=26); c.cord(spiral(-92,-14,24,1.35,.4,1),4,CD); c.cord(spiral(88,-8,20,1.3,2.4,-1),4,CD); M_==COAT['shara'][0] and spots(c)
    c.fill(cr([(-52,-56),(0,-52),(44,-56),(50,-10),(44,22),(0,28),(-50,20),(-56,-14)]),NAVY,GOLD,5,h=4,r=8,tex='silk'); c.cord(cr([(-42,-46),(34,-46),(38,8),(0,16),(-42,8)]),2.6,IV,True); [c.cord(spiral(x,-12,9,1.2,x*.1),2.6,GOLD,tw=False) for x in(-26,0,24)]
    c.fill(cr([(-46,-52),(-40,-74),(-22,-62),(16,-62),(32,-78),(40,-52),(0,-48)]),BRWN,GOLD,4,h=8,r=9)
def seg(w,l,col,hoof=False):            # one piece of a horse's leg, hanging straight down
    def go(c):
        c.fill(limb([(0,0),(0,l*.5),(0,l)],w),col,CD,4.4,h=9,r=14)
        if w[0]>40 and col==COAT['shara'][0]: c.fill(cr([(-36,-26),(0,-37),(33,-20),(31,8),(16,28),(-14,29),(-33,8)]),'#f6eedd',h=2,r=9); [c.fill(circ(x,y,5.8,5.2),'#4a2c20',h=2,r=4) for x,y in((-22,-18),(-4,-26),(15,-19),(-26,2),(-9,-6),(8,-3),(23,-3),(-14,15),(3,14),(17,11))]      # the spotted croup goes over the top of the thigh
        if hoof: c.fill(np.array([(-11,l-3),(10,l-3),(16,l+14),(-13,l+14)],float),INK,CD,3.2,h=4,r=5)
    return go
def hhead(hang,eye):                    # neck and head, hinged at 0,0. hang: how far it is turned down, so that the mane falls
    g=np.array([sin(hang),cos(hang)])*1.25
    def go(c):
        N=cr([(-34,-24),(0,-74),(34,-116),(60,-136),(84,-134),(104,-112),(136,-80),(152,-62),(152,-46),(138,-40),(120,-46),(96,-62),(78,-60),(66,-34),(56,6),(34,50),(-10,40),(-40,6)]); e1=cr([(62,-128),(50,-158),(78,-136)]); e2=cr([(74,-130),(70,-160),(90,-128)])
        c.fill(e2,DK,CD,4,h=4,r=5); c.fill([N,e1],M_,CD,5.5,h=10,r=22); L=[]
        for i,(x,y) in enumerate(((-30,-26),(-18,-46),(-6,-64),(6,-82),(19,-98),(33,-113),(47,-127))):
            p=np.array([x+9,y+5.]); o=np.array([-.62,-.78])*(1-.45*(hang>.5)); z=1. if i<5 else (.62,.34)[i-5]; L.append(limb([p,p+o*15+g*8*z,p+o*17+g*30*z,p+o*12+g*(52+6*(i%3))*z],[10,11*(.6+.4*z),7.5*(.5+.5*z),1.6]))
        L.append(limb([(58,-134),np.array([70,-141])+g*2,np.array([76,-136])+g*9],[8,8,2])); c.fill(L,MANE,CD,4,h=6,r=9)
        if eye=='open': c.fill(circ(94,-104,6.4,5),'#ffffff',INK,2.4,h=3,r=4,tex='silk'); c.fill(circ(95.5,-103.5,3.6),INK,h=2,r=3)
        elif eye=='half': c.fill(circ(94,-104,6.4,5),'#ffffff',INK,2.4,h=3,r=4,tex='silk'); c.fill(circ(95,-102.4,3.5),INK,h=2,r=3); c.fill(cr([(85,-105),(90,-112),(99,-111),(103,-104),(94,-103.4)]),DK,INK,2,h=4,r=4)
        else: c.cord(cr([(86,-105),(93,-100),(102,-102)],False),3,INK,tw=False); [c.cord([(x,y),(x-1,y+5)],1.8,INK,tw=False) for x,y in((90,-101),(96,-100))]
        c.fill(circ(141,-60,3,4),INK,h=0,r=2); c.cord([(147,-50),(132,-54)],2.4,INK,tw=False)
        for P in([(74,-128),(86,-104),(92,-66)],[(88,-90),(112,-96),(126,-86)],[(126,-88),(120,-66),(116,-48)]): c.cord(cr(P,False),4,GOLD)
        c.fill(circ(90,-88,5.5),GOLD,h=4,r=5,gloss=.8)
    return go
def htail(c):
    z=.5 if M_==COAT['shara'][0] else 1.; T=[limb([(0,0),(-24-i*5,(22+i*4)*z),(-32-i*7,(72+i*3)*z),(-24-i*8,l*z)],[9,14,12,2]) for i,l in enumerate((150,166,140))]; c.fill(T,MANE,CD,4.5,h=6,r=9)
class T_:                               # a place, a turn and a size
    def __init__(s,x,y,r=0.,k=1.): s.x,s.y,s.r,s.k=x,y,r,k
    def at(s,px,py): c,n=cos(s.r),sin(s.r); return (s.x+(px*c-py*n)*s.k,s.y+(px*n+py*c)*s.k)
    def to(s,px,py,r=0.,k=1.): x,y=s.at(px,py); return T_(x,y,s.r+r,s.k*k)
def ik(a,b,l1,l2,side):                 # the joint between a and b; side 1: it points to the right of the way down
    dx,dy=b[0]-a[0],b[1]-a[1]; d=min(max(hypot(dx,dy),abs(l1-l2)+.5),(l1+l2)*.9995); u=atan2(dy,dx); c=(l1*l1+d*d-l2*l2)/(2*l1*d); g=np.arccos(np.clip(c,-1,1)); v=u-side*g; j=(a[0]+l1*cos(v),a[1]+l1*sin(v)); return j,(a[0]+d*cos(u),a[1]+d*sin(u))
def turn(a,b): return -atan2(b[0]-a[0],b[1]-a[1])
class Figs:
    gear=()                              # (sprite, x, y, turn, 'man' or 'horse', 'back' or 'front', turned further when the sprite is on the back): his friends' weapons
    def hang(s,f,T,k,who,part): [f.b(sp,*T.at(x,y),k,T.r*r_+r,sh=.3) for sp,x,y,r,w,p,r_ in s.gear if w==who and p==part]
    def __init__(s):
        s.p=dict(boot=pc('boot',130,90,45,50,boot),shin=pc('shin',80,130,40,30,shin),th=pc('th',110,170,55,40,thigh(COATC)),thf=pc('thf',110,170,55,40,thigh(mixc(COATC,'#000000',.32))),sk=pc('sk',170,170,85,45,skirt),body=pc('body',330,260,165,200,body),ua=pc('ua',90,120,45,35,uarm),fa=pc('fa',90,120,45,30,farm),hand=pc('hand',60,60,30,30,hand))
        for n,a in FACES.items(): s.p['h_'+n]=pc('h_'+n,200,300,100,190,hd(*a))
        s.p.update(hb=pc('hb',330,210,165,110,hbody),tail=pc('tail',130,220,95,20,htail))
        for f,c in((0,M_),(1,mixc(DK,M_,.25))): s.p.update({f'fu{f}':pc(f'fu{f}',90,150,45,38,seg([29,20,13.5],FU,c)),f'fl{f}':pc(f'fl{f}',70,130,35,24,seg([13.5,8,9.5],FL,c,True)),f'ru{f}':pc(f'ru{f}',120,150,60,52,seg([42,36,25],RU,c)),f'rm{f}':pc(f'rm{f}',80,130,40,36,seg([25,16,12.5],RM,c)),f'rl{f}':pc(f'rl{f}',70,120,35,22,seg([12.5,8,9],RL,c,True))})
        for g in(0,1):
            for e in('open','half','shut'): s.p[f'hh{g}{e}']=pc(f'hh{g}{e}',330,330,110,220,hhead(1.25 if g else .25,e))
    def put(s,f,n,x,y,k,r=0.,**kw): f.b(s.p[n],x,y,k,r,**kw)
    def bone(s,f,n,p,q,k,**kw): s.put(f,n,*p,k,turn(p,q),**kw)
    # ---- the man
    def leg(s,f,hip,foot,k,far=0,frot=0.,side=1):       # foot: where the sole stands
        an=(foot[0]+sin(frot)*FT*k,foot[1]-cos(frot)*FT*k); kn,an2=ik(hip,an,TH*k,SH*k,side); sh=.25
        s.bone(f,'shin',kn,an2,k,sh=sh); s.put(f,'boot',*an2,k,frot,sh=sh); s.bone(f,'thf' if far else 'th',hip,kn,k,sh=sh); return kn
    def armto(s,f,sh,to,k,side): el,w=ik(sh,to,56*k,56*k,side); s.bone(f,'ua',sh,el,k,sh=.3); s.bone(f,'fa',el,w,k,sh=.3); s.put(f,'hand',*w,k,turn(el,w),sh=.2)
    # ---- the horse's legs
    def piece(s,f,n,p,q,k,a,at):                       # a: how much of the leg is there, from the hip down (at: where this piece begins)
        if a>=1: s.bone(f,n,p,q,k,sh=.25); return
        if a<=0: return
        v=n+'~'
        if v not in s.p:
            o=s.p[n]; h,w=o.im.shape[:2]; z=Spr.__new__(Spr); z.im,z.ox,z.oy,z.k,z.half,z.sh=o.im,o.ox,o.oy,o.k,None,None
            z.R=np.ascontiguousarray(np.repeat(((at+(np.arange(h)-o.oy)/o.k)/200.)[:,None],w,1).astype(np.float32)); s.p[v]=z
        s.bone(f,v,p,q,k,t=lerp(-.28,1.14,a),soft=.04)
    def fleg(s,f,o,to,k,far=0,side=1,a=1.):
        j,e=ik(o,to,FU*k,FL*k,side); s.piece(f,f'fl{far}',j,e,k,a,FU); s.piece(f,f'fu{far}',o,j,k,a,0.); return j,e
    def rleg(s,f,o,to,k,up,far=0,side=-1,a=1.):
        q=(o[0]+sin(up)*RU*k,o[1]+cos(up)*RU*k); j,e=ik(q,to,RM*k,RL*k,side); s.piece(f,f'rl{far}',j,e,k,a,RU+RM); s.piece(f,f'rm{far}',q,j,k,a,RU); s.piece(f,f'ru{far}',o,q,k,a,0.); return j,e
    # ---- together
    def carry(s,f,x,y,k,lean,feet,frot=(0.,0.),hrot=0.,lag=0.,neck=1.25,eye='shut',face='grit',nod=.18,hx=-4.,hy=-46.,tail=0.,skew=0.,knee=(1,1),sq=1.,lie=None,grab=(1.,1.),pat=0.,breath=0.,needle=None):
        """x,y: the hips. feet: (near, far) soles. hrot: how the horse lies; lag: how far it hangs behind the step.
        lie: the horse isn't on his back yet, or no longer: (its x on the ground, the ground, how far it is up, how far its front legs are over his shoulder, and its hind legs).
        grab: how far each hand has gone from its neck and its saddle to its legs."""
        B=T_(x,y,lean,k); n=B.at(0,-124); hk=k*HS; o=(n[0]+(hx+lag)*k,n[1]+hy*k); lx,gy,w,wf,wh=lie or (0,0,1.,1.,1.); o=(lerp(lx,o[0],w),lerp(gy-60*hk,o[1],w)); O=T_(*o,hrot,hk)
        s.put(f,'tail',*O.at(-122,-34),hk,hrot*.3+tail,sh=.3)
        if not lie: s.leg(f,B.at(12,-2),feet[1],k,1,frot[1],knee[1])
        s.put(f,'hb',*O.at(0,-40*breath),hk,hrot,sh=.45,lift=1.4,sy=1+breath); s.hang(f,O,k,'horse','front')
        s.put(f,f'hh1{eye}',*O.at(94,-30),hk,hrot+neck,sh=.35)
        H4=[B.at(*q) for q in((8,12),(24,6),(-14,10),(-30,2))]                 # where the hooves hang: over his shoulders and down his chest
        if lie: H4=[(lerp(lx+a*hk,p[0],q),lerp(gy-b*hk,p[1],q)-hk*46*sin(pi*q)) for (a,b),p,q in zip(((84,9),(106,11),(-20,8),(10,9)),H4,(wf,wf,wh,wh))]
        h1,h2,h3,h4=H4; af,ah=float(ss(.2,.5,wf)),float(ss(.2,.5,wh))          # its legs are behind him until he has pulled them over his shoulders
        def legs(p,q): s.fleg(f,O.at(104,8),h2,hk,1,a=p); s.rleg(f,O.at(-104,-4),h4,hk,lerp(LIE,1.08-hrot*.4,wh),1,a=q); return s.fleg(f,O.at(86,14),h1,hk,0,a=p)+s.rleg(f,O.at(-90,-2),h3,hk,lerp(LIE,.98-hrot*.4,wh),0,a=q)
        if lie: legs(float(af<1),float(ah<1)); s.leg(f,B.at(12,-2),feet[1],k,1,frot[1],knee[1])
        s.leg(f,B.at(-10,0),feet[0],k,0,frot[0],knee[0])
        s.hang(f,B,k,'man','back'); s.put(f,'sk',*B.at(0,0),k,lean*.35+skew,sh=.35,sy=sq,sx=1+(1-sq)*.35); s.put(f,'body',*B.at(0,0),k,lean,sh=.4); s.hang(f,B,k,'man','front')
        a,b,c,d=legs(af,ah); s.hang(f,O,k,'horse','roll'); s.hang(f,O,k,'horse','over')      # the banner hangs over its croup, as when it stands
        r1,r2=O.to(94,-30,neck).at(30+pat,-30-pat),O.at(-6,-58); g1,g2=((lerp(r[0],lerp(p[0],q[0],u),v),lerp(r[1],lerp(p[1],q[1],u),v)) for r,p,q,u,v in((r1,a,b,.42,grab[0]),(r2,c,d,.40,grab[1])))
        if needle: q=O.at(*needle[:2]); g1=(lerp(g1[0],q[0],needle[2]),lerp(g1[1],q[1],needle[2]))        # his hand is at a seam, and not at its neck
        s.armto(f,B.at(34,-98),g1,k,1); s.armto(f,B.at(-34,-98),g2,k,-1)
        s.put(f,'h_'+face,*B.at(4,-118),k,lean*.55+nod,sh=.4)
        return O
    def horse(s,f,x,y,k,rot,hooves,neck,eye,up=.30,tail=0.,part='all'):
        """The horse on its own legs. hooves: near front, near hind, far front, far hind (where the leg ends)."""
        O=T_(x,y,rot,k)
        if tail is not None: s.put(f,'tail',*O.at(-122,-34),k,rot*.4+tail,sh=.3)      # None: somebody holds it, and it is drawn there
        s.fleg(f,O.at(104,8),hooves[2],k,1); s.rleg(f,O.at(-78,-4),hooves[3],k,up,1)
        s.put(f,'hb',*O.at(0,0),k,rot,sh=.45); s.hang(f,O,k/HS,'horse','front'); s.rleg(f,O.at(-90,-2),hooves[1],k,up,0); s.fleg(f,O.at(86,14),hooves[0],k,0); s.hang(f,O,k/HS,'horse','roll'); s.hang(f,O,k/HS,'horse','over')
        s.put(f,f'hh1{eye}',*O.at(94,-30),k,rot+neck,sh=.4); return O,O.to(94,-30,neck)
    def upper(s,f,x,y,k,lean,nod,face,part,hands=None,sides=(1,-1),feet=None,sq=1.):       # the man from the hips up; the hands come later, over what they touch
        B=T_(x,y,lean,k)
        if part=='body':
            if feet: s.leg(f,B.at(12,-2),feet[1],k,1); s.leg(f,B.at(-10,0),feet[0],k,0)
            s.hang(f,B,k,'man','back'); s.put(f,'sk',*B.at(0,0),k,lean*.3,sy=sq); s.put(f,'body',*B.at(0,0),k,lean,sh=.4); s.hang(f,B,k,'man','front'); s.put(f,'h_'+face,*B.at(4,-118),k,lean*.7+nod,sh=.4)
        else: s.armto(f,B.at(34,-98),hands[0],k,sides[0]); s.armto(f,B.at(-34,-98),hands[1],k,sides[1])
        return B
if __name__=='__main__':
    import sys,time; t0=time.time();         # python bearer.py out.jpg: the figure alone, standing and crouching
    F=Figs(); print('pieces',round(time.time()-t0,1)); im=[]
    for lean,h,hr,fx in((.24,158,-.10,(-52,46)),(.95,66,-.34,(-56,52))):
        f=Fr(PH); f.im[:]=(226,196,160); k=1.45; G=760; f.im[G:]=(120,90,80); F.carry(f,900,G-h*k,k,lean,((900+fx[0]*k,G),(900+fx[1]*k,G)),hrot=hr); im.append(f.im.copy())
    cv2.imwrite(sys.argv[1],cv2.resize(np.hstack(im),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[:,:,::-1],[1,90]); print(round(time.time()-t0,1))
