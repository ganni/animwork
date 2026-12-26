from eng import *
GOLD='#e9b84c'; IV='#f7ead0'; INK='#1c1a22'; RED='#c4281f'; DRED='#7f1a1c'; BLUE='#1f6fb0'; NAVY='#16284d'; TURQ='#1ba39c'; GREEN='#3f8f4a'; PINK='#e58a94'; SKIN='#e9b183'; ORNG='#e2782a'; PURP='#6d3a7c'; GREY='#8f97a3'; WHITE='#fbf6ea'; BRWN='#6b3f26'; YEL='#f2c33c'
# ------------------------------------------------------------------ horses
COAT=dict(aranzal=('#c8402a','#8e2418','#f3c04e','#f7ead0'),grey=('#a9b6c6','#6e7f97','#eef2f4','#1c2c50'),bay=('#8a4a2a','#5c2d1b','#20191c','#e9b84c'),roan=('#b9907a','#7f5a4c','#3a2a30','#f7ead0'),gold=('#e8b34a','#b07b26','#fbf0d2','#7f1a1c'),black=('#33323f','#1e1d28','#5a5f78','#e9b84c'),white=('#f4ecdc','#c3b9a8','#d7a94c','#7f1a1c'),green=('#5a8f5c','#35603f','#20191c','#f2c33c'),dun=('#c79a5b','#8d683a','#3d2a22','#f7ead0'),shara=('#d8b878','#8a6a3a','#2a1c22','#f7ead0'))
def spots(c):                    # the khan's Shara Tsokhor: a pale yellow horse, white over the croup, and there it is spotted. (Big spots on the neck made a giraffe of it.)
    c.fill(cr([(-122,-32),(-99,-55),(-60,-50),(-57,-12),(-60,18),(-72,31),(-90,29),(-127,2)]),'#f6eedd',h=2,r=9)
    for x,y,rx,ry in SPB: c.fill(circ(x,y,rx*1.1,ry*1.1,x*.3),'#4a2c20',h=2,r=4)
SPB=((-104,-38,5.5,4.5),(-86,-42,5,4),(-70,-36,5,4.5),(-114,-20,5,5),(-96,-20,6,5),(-78,-18,5.5,5),(-116,0,4.5,5),(-100,0,5.5,5),(-82,2,5.5,5),(-68,-4,4.5,5),(-94,18,5,4.5),(-76,19,5,4.5),(66,-36,3.5,3),(84,-44,3.5,3),(80,24,3.5,3),(98,28,3,3))
def hleg(o,a,b,l1,l2,w):     # upper and lower angle, from straight down, forward positive
    k=(o[0]+l1*sin(a),o[1]+l1*cos(a)); f=(k[0]+l2*sin(b),k[1]+l2*cos(b)); return k,f
def leg_shapes(front,ph,stand=False):
    if front:
        o=(88,14); a=.12+.88*sin(ph); fl=.10+1.75*max(0,cos(ph+.25))**1.1
        if stand: a,fl=ph,.0
        k,f=hleg(o,a,a-fl,76,70,0); hoof=a-fl*1.15+.25; P=[limb([o,((o[0]+k[0])/2,(o[1]+k[1])/2),k],[31,20,13.5]),limb([k,((f[0]+k[0])/2,(f[1]+k[1])/2),f],[13.5,8,9.5])]
    else:
        o=(-92,-2); a=.28+.72*sin(ph); fl=max(0,cos(ph+.35))
        if stand: a,fl=ph+.30,.0
        k,f1=hleg(o,a,a-.78-.55*fl,64,66,0); b=a-.78-.55*fl; c=b+.50+.35*fl-.55*max(0,-sin(ph))*(not stand); f=(f1[0]+62*sin(c),f1[1]+62*cos(c)); hoof=c+.2
        P=[limb([o,k],[44,27]),limb([k,((f1[0]+k[0])/2,(f1[1]+k[1])/2),f1],[27,17,12.5]),limb([f1,((f[0]+f1[0])/2,(f[1]+f1[1])/2),f],[12.5,8,9])]
    h=rotp([(-10,-3),(9,-5),(17,13),(-11,13)],-hoof*.9,*f); return P,h,f
def horse(c,coat='aranzal',ph=0.,stand=None,neck=0.,wave=0.,saddle=True,sadc=RED,head=True,wild=False,tail=True,body=True):
    m,dk,mane,cd=COAT[coat]; g=stand is None
    if body:
        for fr,dp,sh in((1,.55,0),(0,.5,1)):      # far legs
            P,h,_=leg_shapes(fr,ph+dp+(0 if fr else pi*.92) if g else stand[2+sh],not g); c.fill(P,dk,cd,4.5,h=5,r=9); c.fill(h,INK,cd,3.5,h=4,r=5)
    if tail:
        w=lambda i,j:14*sin(wave-j*.9+i*.6)*(j/3); T=[]
        for i,(l,dy) in enumerate(((150,8),(172,26),(150,44),(118,60))): 
            s=1. if g else .45; l*=.42 if coat=='shara' else 1.; T.append(limb([(-120,-30),(-120-l*.35*s,-38+dy*.3+w(i,1)),(-120-l*.7*s,-22+dy*(1 if g else 2.0)+w(i,2)),(-120-l*s,(-20+dy*1.3 if g else 60+dy*1.2)+w(i,3))],[9,15,12,2]))
        c.fill(T,mane,cd,4.5,h=6,r=9)
        for q in T[:3]: c.cord((q[2:len(q)//2-6:1]+q[::-1][8:len(q)//2]*1)[:1] if 0 else cr([q[4],q[len(q)//4],q[len(q)//2-8]],False),2.4,cd,tw=False)
    P1,h1,_=leg_shapes(1,ph if g else stand[0],not g); P2,h2,_=leg_shapes(0,ph+pi*.92 if g else stand[1],not g)
    B=cr([(-126,-34),(-100,-60),(-46,-52),(20,-50),(78,-64),(122,-38),(130,6),(100,42),(36,50),(-34,40),(-88,34),(-132,2)])
    if body:
        for h in(h1,h2): c.fill(h,INK,cd,3.5,h=4,r=5)
    if head:
        c.push(90,-34,neck); N=cr([(-34,-24),(0,-74),(34,-116),(60,-136),(84,-134),(104,-112),(136,-80),(152,-62),(152,-46),(138,-40),(120,-46),(96,-62),(78,-60),(66,-34),(56,6),(34,50),(-10,40),(-40,6)]); e1=cr([(62,-128),(64,-160),(80,-132)]); e2=cr([(76,-128),(84,-156),(92,-124)])
        L=[]; 
        for i,(x,y) in enumerate(((-32,-26),(-20,-46),(-8,-64),(4,-82),(17,-98),(31,-113),(46,-127))):
            q=9*sin(wave+i*.8); L.append(limb([(x+10,y+4),(x-22,y-16+q*.3),(x-(62 if g else 34),y-(8 if g else -16)+q),(x-(92 if g else 40),y+(14 if g else 52)+q*1.6)],[10,11.5,7,1.5]))
        L.append(limb([(64,-134),(84,-146+3*sin(wave)),(104,-128+5*sin(wave+1))],[8,9,2])); c.pop()
    if body and head:
        c.push(90,-34,neck); qs=[c.px(p) for p in(N,e1)]; Mi=np.linalg.inv(c.M)[:2]; O=c.M; c.pop(); tr=lambda p:np.asarray(p)@O[:2,:2].T+O[:2,2]; inv=np.eye(3) if c.M is None else np.linalg.inv(c.M); tr2=lambda p:tr(p)@inv[:2,:2].T+inv[:2,2]
        c.fill([tr2(e2)],dk,cd,4,h=4,r=5); c.fill([B,tr2(N),tr2(e1)]+P1+P2,m,cd,5.5,h=10,r=22); c.fill([tr2(l) for l in L],mane,cd,4.5,h=6,r=9)
    elif body: c.fill([B]+P1+P2,m,cd,5.5,h=10,r=22)
    elif head: c.push(90,-34,neck); c.fill([e2],dk,cd,4,h=4,r=5); c.fill([N,e1],m,cd,5.5,h=10,r=22); c.fill(L,mane,cd,4.5,h=6,r=9); c.pop()
    if body: c.cord(spiral(-88,-10,27,1.35,.4,1),4,cd); c.cord(spiral(82,-2,22,1.3,2.4,-1),4,cd)
    if coat=='shara' and body: spots(c)
    if head:
        c.push(90,-34,neck); c.fill(circ(94,-104,6.4,5),'#ffffff',INK,2.4,h=3,r=4,tex='silk'); c.fill(circ(95.5,-104,3.6),INK,h=2,r=3); c.fill(circ(141,-60,3,4),INK,h=0,r=2); c.cord([(147,-50),(132,-54)],2.4,INK,tw=False)
        if not wild: c.cord(cr([(74,-128),(86,-104),(92,-66)],False),4,GOLD); c.cord(cr([(88,-90),(112,-96),(126,-86)],False),4,GOLD); c.cord(cr([(126,-88),(120,-66),(116,-48)],False),4,GOLD); c.fill(circ(90,-88,5.5),GOLD,h=4,r=5,gloss=.8)
        c.pop()
    if body and saddle:
        c.fill(cr([(-52,-56),(0,-52),(44,-56),(50,-10),(44,22),(0,28),(-50,20),(-56,-14)]),sadc,GOLD,5,h=4,r=8,tex='silk'); c.cord(cr([(-42,-46),(34,-46),(38,8),(0,16),(-42,8)]),2.6,IV,True)
        for x in(-26,0,24): c.cord(spiral(x,-12,9,1.2,x*.1),2.6,GOLD,tw=False)
        c.fill(cr([(-46,-52),(-40,-74),(-22,-62),(16,-62),(32,-78),(40,-52),(0,-48)]),BRWN,GOLD,4,h=8,r=9)
# ------------------------------------------------------------------ people
RES=[1.]; BLINK=[1]
# Skull outlines as (height, half width) from the crown down to the chin.
SK_=dict(
    round=[(-80,16),(-66,32),(-44,39),(-24,34),(-10,19),(-4,6)],
    long=[(-84,15),(-70,28),(-44,30),(-20,25),(-3,14),(3,5)],
    square=[(-80,22),(-66,34),(-44,36),(-20,35),(-5,24),(-1,8)],
    heart=[(-82,20),(-66,35),(-46,34),(-26,24),(-10,11),(-2,3)],
    egg=[(-82,16),(-66,31),(-44,34),(-22,28),(-8,14),(-3,5)],
    pear=[(-78,15),(-62,30),(-40,41),(-20,46),(-4,33),(3,10)],
    gaunt=[(-82,18),(-66,32),(-47,34),(-32,25),(-13,20),(-1,13),(3,4)],
    diamond=[(-82,13),(-66,27),(-46,38),(-26,27),(-8,12),(-1,4)],
    block=[(-78,24),(-62,37),(-40,40),(-18,42),(-1,31),(5,10)],
    tall=[(-86,17),(-70,31),(-44,32),(-20,31),(-2,20),(4,7)],
    kround=[(-80,14),(-68,29),(-46,38),(-26,36),(-11,21),(-6,7)],
    kegg=[(-84,15),(-68,30),(-44,34),(-24,30),(-9,15),(-5,5)],
    kwide=[(-76,18),(-64,34),(-44,41),(-26,38),(-12,24),(-7,8)],
    kheart=[(-82,20),(-66,36),(-44,36),(-26,27),(-11,12),(-5,4)])
# Eyes: half width, height above and below the middle, lift of the outer corner, lid thickness.
EY=dict(narrow=(11,2.4,1.7,1.5,3.8),round=(8.6,6.2,5.,0,2.8),hood=(10.5,1.6,3.8,-1,6.),sharp=(12,3.8,2.4,5,3.4),
    droop=(10,3.8,2.6,-4.5,3.),small=(6,2.9,2.3,0,3.4),big=(11.5,6.,4.6,1.5,3.2),kind=(11,4.4,3.,1.2,3.2),glare=(10.5,2.,4.,4,5.))
FACE0=dict(sk='egg',eye='sharp',ex=14,ey=-46,nose='straight',mouth='thin',my=-16,brow='plain',bw=4,by=-59,iris=INK)
def face(c,h,look=1,mood=0,sleep=False):      # every character has a skull, eyes, nose, mouth and brows of their own
    f={**FACE0,**h.get('f',{})}; sk=h.get('sk',SKIN); L=look or 1; laugh,shock,glad,shout=mood==2,mood==3,mood==4,mood==6; sad,ang,grave=mood==-1,mood==1 or shout,mood==5; mood=1 if shout else .3 if grave else .6 if laugh else -.7 if shock else 0 if glad else mood
    d=7*look; S=SK_[f['sk']]; dk=mixc(sk,'#5a2412',.45); G=lambda y:float(np.interp(y,[q[0] for q in S],[q[1] for q in S]))
    line=lambda p,w,col=dk:c.cord(cr(p,False),w,col,tw=False)
    e=f.get('ear',1.); c.fill(circ(-L*(G(-42)-1),-42,8*e,11*e),sk,INK,3,h=4,r=5)
    c.fill(cr([(-w,y) for y,w in S]+[(w,y) for y,w in S[::-1]]),sk,INK,3.6,h=12,r=22,tex='silk',gloss=.12)
    if f.get('blush',.42):
        for q in(-1,1): c.tint(circ(d+q*G(-30)*.55,-30,9,6.5),'#d9483f',f.get('blush',.42),3)
    if f.get('chk'):
        for q in(-1,1): line([(d+q*G(-34)*.86,-37),(d+q*G(-28)*.62,-29),(d+q*G(-20)*.55,-19)],2.2)
    if f.get('age'):
        for y in(-67,-72)[:f['age']]: line([(d-13,y+1),(d,y-1),(d+13,y+1)],1.8)
        for q in(-1,1):
            line([(d+q*(f['ex']-6),f['ey']+8),(d+q*f['ex'],f['ey']+10.5),(d+q*(f['ex']+7),f['ey']+8)],1.8)
            line([(d+q*8,-30),(d+q*13,-23),(d+q*13,-15)],2.)
    if f.get('freck'):
        for x,y in((-19,-33),(-14,-30),(-20,-28),(14,-31),(19,-33),(20,-28)): c.fill(circ(d+x,y,1.5),dk,h=1,r=2)
    if f.get('mole'): c.fill(circ(d+f['mole'][0]*L,f['mole'][1],2.3),INK,h=2,r=2)
    if f.get('scar'): line([(x*L,y) for x,y in f['scar']],3.,'#a33f34')
    for q in(-1,1): eye(c,h,f,d+q*f['ex'],q,L,mood,laugh,shock,sleep,dk,line,sad,ang); brow(c,f,h.get('brow',INK),d+q*f['ex'],q,mood,'sad' if sad else 'angry' if ang else 'shock' if shock else '')
    nose(c,f,d,L,sk,dk,line)
    if ang and not sleep: [line([(d+q*3.2,-55),(d+q*2.4,-49)],2.,dk) for q in(-1,1)]      # the frown between the brows
    if h.get('beard'): beard(c,h,f,S,G,d,line,1 if sad or shock else .5 if ang or grave else 0)
    mouth(c,f,d,L,mood,laugh,shock,dk,line,glad,sleep,sad,ang,grave,shout)
def eye(c,h,f,x,q,L,mood,laugh,shock,sleep,dk,line,sad=False,ang=False):
    w,hu,hl,ti,lw=EY[f['eye']]; z=f.get('es',1.); w*=z; hu*=z; hl*=z; y=f['ey']; o=q*w
    if sleep: line([(x-w,y),(x,y+4),(x+w,y)],3,INK); return
    if laugh: line([(x-w,y+3),(x-w*.4,y-3),(x+w*.4,y-3),(x+w,y+3)],3.6,INK); return
    if shock: hu,hl,ti=max(hu*1.5+1.5,6.8),max(hl,4.6),ti*.4
    elif sad: hu,hl,ti,lw=max(hu*.8,2.8),max(hl,3.2),-5.2,min(lw,3.6)      # the outer corners sink
    elif ang: hu,ti=max(hu*.72,1.9),max(ti,4.6)
    c.fill(cr([(x-o,y+1),(x-o*.45,y-hu),(x+o*.4,y-hu-ti*.4),(x+o,y-ti),(x+o*.4,y+hl-ti*.3),(x-o*.4,y+hl)]),'#fffaf0',h=1,r=2,tex='silk')
    r=min(max((hu+hl)*.52,2.7),5.2)*(.75 if shock else 1); X,Y=x+L*w*.16,y+(hl-hu)*.42-ti*.15+(1.2 if sad else 0)
    if f['iris']==INK: c.fill(circ(X,Y,r),INK,h=1.6,r=3,gloss=.9)
    else: c.fill(circ(X,Y,r),f['iris'],INK,1.3,h=1.6,r=3,gloss=.9); c.fill(circ(X,Y,r*.42),INK,h=1,r=2)
    c.fill(circ(X-1.2,Y-r*.4,1.1),'#ffffff',h=0,r=1)
    line([(x-o*1.08,y+1.5),(x-o*.45,y-hu-.6),(x+o*.4,y-hu-ti*.4-.6),(x+o*1.12,y-ti)],lw,INK)
    if sad: c.fill(circ(X+1.6,Y+r*.35,1.3),'#ffffff',h=0,r=1)
    if f['eye'] in('hood','droop') or sad: line([(x-o*.8,y+hl+3),(x,y+hl+5),(x+o*.8,y+hl+2)],1.8)
    if h.get('fem') and not f.get('age'): c.cord([(x+o,y-ti),(x+o*1.45,y-ti-4)],2.2,INK,tw=False)
def brow(c,f,col,x,q,mood,e=''):
    y,w,k=f['by'],f['bw'],f['brow']; i,o=x-q*10,x+q*11
    if e:      # a clear mood bends every brow the same way; its thickness stays the character's own
        P={'sad':[(i-q*1.5,y-6),(x-q*3,y-2.5),(o,y+7)],'angry':[(i-q*1.5,y+8),(x,y+1),(o+q*2,y-6)],'shock':[(i,y-4),(x,y-9),(o,y-3)]}[e]; w=max(w,3.2)
        c.fill(limb(P,[w*.62,w*.56,w*.3] if e!='sad' else [w*.6,w*.58,w*.34]),col,h=4,r=5)
        if k=='bushy': [c.cord([(P[j][0]+u,P[j][1]-1),(P[j][0]+u+q*3,P[j][1]-6)],1.8,col,tw=False) for j,u in((0,q*3),(1,0),(1,q*5))]
        return
    m=mood*(2.5 if mood>0 else 4.5); a,b=y+m,y-m      # inner and outer end; anger lowers the inner one
    if k=='bushy':
        c.fill(limb([(i,a+2),(x,y-3),(o,b)],[w*.8,w,w*.4]),col,h=5,r=5)
        for t in(-6,0,6): c.cord([(x+t,y-2),(x+t+q*3,y-7)],1.8,col,tw=False)
    elif k=='angry': c.fill(limb([(i+q,a+4),(x,y-1),(o+q*2,b-4)],[w,w*.9,w*.3]),col,h=4,r=5)
    elif k=='short': c.fill(limb([(i+q*4,a),(o-q*4,b-1)],[w,w]),col,h=4,r=5)
    elif k=='flat': c.cord([(i,a),(o,b)],w,col,tw=False)
    else: i=x-q*8.5 if k=='arch' else i; p={'arch':(-.5,-5,3.5),'sad':(-4,-3,3)}.get(k,(2,-2.5,2)); c.cord(cr([(i,a+p[0]),(x,y+p[1]),(o,b+p[2])],False),w,col,tw=False)
def nose(c,f,d,L,sk,dk,line):
    n=f['nose']; y=f.get('ny',0)
    if n=='hook': c.fill(cr([(d-1,-50),(d+5*L,-46),(d+13*L,-33+y),(d+7*L,-25+y),(d-4*L,-27+y)]),mixc(sk,'#ffffff',.08),dk,2.4,h=7,r=7)
    elif n=='flat': line([(d-11,-29+y),(d-7,-25+y),(d,-28+y),(d+7,-25+y),(d+11,-29+y)],2.8)
    elif n=='long': line([(d+1,-50),(d+5*L,-32+y),(d+6*L,-25+y),(d-3*L,-23+y)],2.8)
    elif n=='button': c.fill(circ(d+1.5*L,-29+y,5.4,4.6),mixc(sk,'#e0705a',.28),dk,1.6,h=5,r=5)
    elif n=='broken': line([(d,-51),(d+6*L,-43),(d-L,-37),(d+8*L,-27+y),(d-4*L,-24+y)],3.2)
    elif n=='bulb': c.fill(circ(d+2*L,-30+y,10,8.5),mixc(sk,'#d9604a',.30),dk,2.2,h=8,r=8)
    elif n=='small': line([(d-3,-28+y),(d+L,-25.5+y),(d+4,-28.5+y)],2.2)
    else: line([(d+1,-48),(d+5*L,-31+y),(d-2*L,-27+y)],2.4)
def mouth(c,f,d,L,mood,laugh,shock,dk,line,glad=False,sleep=False,sad=False,ang=False,grave=False,shout=False):
    k=f['mouth']; y=f['my']+f.get('under',0); lip=f.get('lip','#b32a2c'); lips=k in('full','bud'); w=11 if k in('wide','full') else 8.5
    if shout: c.fill(cr([(d-10,y-4),(d,y-6),(d+10,y-4),(d+11,y+5),(d+6,y+12),(d,y+13),(d-6,y+12),(d-11,y+5)]),'#6a1418',INK,2.4,h=2,r=4); c.fill(cr([(d-8,y-3),(d,y-4.6),(d+8,y-3),(d+7,y),(d,y+.6),(d-7,y)]),'#fffaf0',h=1,r=2); return      # an angry man calls out
    if grave and k in('smile','smirk','grin','gap','wide'): k='set'
    if glad and k!='gap': k='gladlips' if lips else 'smile'
    elif sleep and k!='thin' and not lips: k='thin'
    elif mood<=-.4 and not(laugh or shock): k='sadlips' if lips else 'sad'
    elif mood>=.9 and k in('smile','gap','wide'): k='set'
    if sad and not sleep:      # corners far down, a trembling lower lip
        if lips: c.fill(cr([(d-11,y+6),(d-4,y-3.6),(d,y-2.2),(d+4,y-3.6),(d+11,y+6),(d+4,y+3.6),(d-4,y+3.6)]),lip,h=4,r=4,tex='silk')
        else: c.fill(cr([(d-13,y+7),(d-6,y-1.4),(d,y-3),(d+6,y-1.4),(d+13,y+7),(d+6,y+3.2),(d,y+1.8),(d-6,y+3.2)]),'#8f2f28',INK,1.5,h=2,r=3)
        line([(d-5,y+8.5),(d,y+7),(d+5,y+8.5)],1.8,dk); return
    if ang and k!='grin' and not sleep:      # pressed lips, or bared teeth for the hot-headed
        if k in('wide','down','set','sad'): c.fill(cr([(d-13,y+4),(d-9,y-3),(d,y-4.4),(d+9,y-3),(d+13,y+4),(d+7,y+4.6),(d,y+3.6),(d-7,y+4.6)]),'#fffaf0',INK,2.3,h=1,r=3); [c.cord([(d+x,y-3.4+abs(x)*.1),(d+x,y+3.4+abs(x)*.1)],1.3,INK,tw=False) for x in(-7,-2.4,2.4,7)]; line([(d-9,y),(d,y-.8),(d+9,y)],1.2,INK)
        elif lips: c.fill(cr([(d-9.5,y+3),(d-3,y-3),(d,y-2),(d+3,y-3),(d+9.5,y+3),(d,y+3)]),lip,h=3,r=3,tex='silk')
        else: line([(d-11,y+4.5),(d-4,y),(d+4,y),(d+11,y+4.5)],3.8,'#7d2420')
        return
    if laugh: g=.74 if lips else 1.; c.fill(cr([(d-13*g,y-5),(d,y-3),(d+13*g,y-5),(d+9*g,y+6*g),(d,y+10*g),(d-9*g,y+6*g)]),lip if lips else '#6a1418',INK,2.4,h=2,r=4); c.fill(cr([(d-10*g,y-4),(d,y-2.4),(d+10*g,y-4),(d+8*g,y+.4),(d,y+1.4),(d-8*g,y+.4)]),'#fffaf0',h=1,r=2)
    elif shock: c.fill(circ(d,y+1,5.5,7),'#6a1418',INK,2.4,h=2,r=4)
    elif k=='full':
        c.fill(cr([(d-9,y+.4),(d,y+1),(d+9,y+.4),(d,y+7)]),lip,h=4,r=4,tex='silk'); c.fill(cr([(d-10.5,y),(d-4,y-4.5),(d,y-2.6),(d+4,y-4.5),(d+10.5,y),(d,y+1)]),mixc(lip,'#4a0c12',.25),h=3,r=3,tex='silk')
    elif k=='bud': c.fill(cr([(d-6,y),(d-2.5,y-4),(d,y-2.4),(d+2.5,y-4),(d+6,y),(d,y+4.6)]),lip,h=3,r=3,tex='silk')
    elif k=='sadlips': c.fill(cr([(d-w,y+3.5),(d-3,y-3.5),(d,y-2.4),(d+3,y-3.5),(d+w,y+3.5),(d,y+4)]),lip,h=4,r=4,tex='silk')
    elif k=='gladlips': c.fill(cr([(d-w-1,y-3),(d-3.5,y-3),(d,y-1.6),(d+3.5,y-3),(d+w+1,y-3),(d+4,y+4),(d-4,y+4)]),lip,h=4,r=4,tex='silk'); line([(d-w,y-2.4),(d,y+1),(d+w,y-2.4)],1.4,mixc(lip,'#3a0a10',.5))
    elif k=='sad': line([(d-w,y+3.5),(d,y-2),(d+w,y+3.5)],3.2,'#7d2420')
    elif k=='set': line([(d-w,y+2),(d-w*.4,y),(d+w*.4,y),(d+w,y+2)],3.4,'#7d2420')
    elif k=='wide': line([(d-15,y-2-mood),(d-7,y+1),(d+7,y+1),(d+15,y-2-mood)],3.2,'#7d2420')
    elif k=='down': line([(d-11,y+4),(d,y-1.5),(d+11,y+4)],3.4,'#7d2420'); line([(d-6,y+7),(d,y+6),(d+6,y+7)],1.8)
    elif k=='smirk': line([(d-9,y+1),(d,y+1.5),(d+12*L,y-5)],3.,'#7d2420')
    elif k=='grin':
        c.fill(cr([(d-15,y-4),(d,y-1),(d+15,y-4),(d+9,y+6),(d,y+8),(d-9,y+6)]),'#fffaf0',INK,2.4,h=2,r=4)
        for x in(-8,-3,3,8): c.cord([(d+x,y-1.5),(d+x,y+6-abs(x)*.2)],1.4,INK,tw=False)
    elif k=='gap': c.fill(cr([(d-9,y-3),(d,y-1),(d+9,y-3),(d,y+6)]),'#6a1418',INK,2,h=2,r=3); c.fill(np.array([(d-5,y-1.8),(d-.8,y-1),(d-.8,y+2),(d-5,y+1)],float),'#fffaf0',h=1,r=1)
    elif k=='smile': line([(d-9,y-3),(d,y+2.5),(d+9,y-3)],3,lip)
    else: line([(d-9,y-mood*1.5),(d,y+mood),(d+9,y-mood*1.5)],2.8,'#8f2a22')
def beard(c,h,f,S,G,d,line,low=False):
    k=h.get('bk','khan'); col=h['beard']; ch=S[-1][0]; y=f['my']; white=col=='#f5efe2'; hi='#b7ab98' if white else mixc(col,'#ffffff',.25)
    def must(p,w,rim=None):
        for q in(-1,1): c.fill(limb([(d+q*a,y+b) for a,b in p],w),col,rim,1.6,h=4,r=5)
    if k=='khan': must([(2,-7),(13,-4),(20,7)] if low==1 else [(2,-6),(13,-6),(23,-2)] if low else [(2,-7),(12,-6),(21,-13)],[3,4,1]); c.fill(cr([(d-7,y+5),(d+7,y+5),(d+3,ch+16),(d,ch+22)]),col,h=4,r=4)
    elif k=='droop': must([(2,-6),(13,-5),(17,8),(15,24)],[2.6,3.2,2.6,1])
    elif k=='big': must([(1,-7),(14,-3),(24,12)] if low==1 else [(1,-6),(14,-4),(27,-2)] if low else [(1,-6),(13,-3),(27,-13)],[4.5,7.5,1.5],INK)
    elif k=='full':
        c.fill(cr([(1-G(-38),-40),(-G(-26)*.72,-27),(d-11,y-8),(d,y-10),(d+11,y-8),(G(-26)*.72,-27),(G(-38)-1,-40),(G(-14)+3,-10),(18,ch+14),(0,ch+20),(-18,ch+14),(-G(-14)-3,-10)]),col,INK,2.6,h=8,r=10)
        for x in(-20,-10,0,10,20): line([(x,y+9),(x*.95,y+16),(x*.75,ch+13)],1.9,hi)
    elif k=='strap': c.fill(cr([(-G(-30),-32),(-G(-18)*.72,-16),(d-9,y+7),(d+9,y+7),(G(-18)*.72,-16),(G(-30),-32),(G(-12)+2,-6),(12,ch+9),(-12,ch+9),(-G(-12)-2,-6)]),col,INK,2.2,h=6,r=8); must([(2,-6),(11,-5),(15,1)],[2.6,3.4,1.4])
    elif k=='long':
        c.fill(cr([(d-15,y+4),(d,y+7),(d+15,y+4),(d+12,ch+30),(d+4,ch+56),(d,ch+62),(d-6,ch+54),(d-11,ch+28)]),col,INK,2.6,h=6,r=8); must([(2,-7),(13,-5),(20,6)],[2.8,4.4,1])
        for x in(-6,2,8): line([(d+x,y+12),(d+x*.9,ch+24),(d+x*.3,ch+46)],2,hi)
    elif k=='wide': c.fill(cr([(-G(-24)-1,-28),(-G(-14)*.75,y+3),(d-8,y+7),(d+8,y+7),(G(-14)*.75,y+3),(G(-24)+1,-28),(G(-12)+4,ch+4),(15,ch+20),(0,ch+15),(-15,ch+20),(-G(-12)-4,ch+4)]),col,INK,2.4,h=7,r=9); must([(1,-7),(12,-5),(24,2)],[4,6,1.5],INK)
    elif k=='tuft': c.fill(cr([(d-10,y+7),(d+10,y+7),(d+7,ch+14),(d,ch+10),(d-7,ch+14)]),col,INK,1.8,h=5,r=6)
    elif k=='pencil': must([(3,-6),(10,-6.5),(17,-3)],[1.6,2.2,.8]); c.fill(limb([(d,y+7),(d,y+13)],[3,1]),col,h=3,r=3)
    elif k=='braids':
        must([(2,-6),(14,-4),(19,10),(17,30),(18,40)],[3,4,4,3.4,1.6],INK)
        for q in(-1,1): c.fill(circ(d+q*17,y+31,3.4),GOLD,h=3,r=3)
def hat(c,kind,col=RED,look=1,wave=0.):
    if kind=='lionhelm':      # Khongor, the red lion: gold helmet inside a mane
        for a in np.arange(-.2,3.4,.36): c.fill(cr([(34*cos(a)-9*sin(a),-62-36*sin(a)-9*cos(a)),(60*cos(a),-62-60*sin(a)+3*sin(wave+a*3)),(34*cos(a)+9*sin(a),-62-36*sin(a)+9*cos(a))]),ORNG,'#7a2a10',2.4,h=6,r=8)
        for s in(-1,1): c.fill(cr([(s*26,-70),(s*39,-62),(s*42,-30),(s*31,-14),(s*25,-36)]),ORNG,'#7a2a10',2.6,h=5,r=8)
        c.fill(cr([(-37,-60),(-34,-90),(-14,-110),(0,-128),(14,-110),(34,-90),(37,-60),(0,-68)]),GOLD,INK,4,h=14,r=22,tex='silk',gloss=1.); c.fill(cr([(-38,-59),(0,-69),(38,-59),(37,-71),(0,-81),(-37,-71)]),RED,GOLD,2.6,h=5,r=5,tex='silk'); c.fill(limb([(0,-126),(-10,-150+4*sin(wave)),(-32,-158+7*sin(wave+1)),(-54,-144+9*sin(wave+2))],[4,11,11,2]),RED,GOLD,3,h=5,r=8)
    elif kind=='bear':        # Savar: a bear-skin hat with ears
        for s in(-1,1): c.fill(circ(s*30,-108,12),'#3a2a20',INK,3,h=8,r=9); c.fill(circ(s*30,-107,5.5),'#8a5a3c',h=3,r=4)
        c.fill(cr([(-42,-58),(-44,-88),(-24,-112),(0,-117),(24,-112),(44,-88),(42,-58),(24,-68),(0,-71),(-24,-68)]),'#4a3527',INK,4,h=13,r=18)
        for x,y in((-28,-88),(-12,-100),(6,-102),(24,-92),(-18,-80),(14,-84),(33,-78),(-35,-74),(0,-86)): c.cord([(x,y),(x*1.1,y+9)],2.2,'#7a5a44',tw=False)
        for s in(-1,1): c.fill(cr([(s*30,-66),(s*42,-60),(s*41,-34),(s*32,-26)]),'#4a3527',INK,3,h=6,r=8)
    elif kind=='dark':        # Sanal the dark: black steel, a long black horse-tail
        c.fill(limb([(0,-136),(-22,-150+4*sin(wave)),(-46,-128+7*sin(wave+1)),(-58,-84+10*sin(wave+2))],[4,12,11,2]),'#17151d',TURQ,3,h=6,r=9)
        for s in(-1,1): c.fill(cr([(s*24,-66),(s*37,-62),(s*39,-26),(s*28,-10),(s*24,-40)]),'#2a2f45',TURQ,3,h=4,r=6)
        c.fill(cr([(-36,-62),(-30,-94),(-9,-120),(0,-144),(9,-120),(30,-94),(36,-62),(0,-68)]),'#39415a',TURQ,4.5,h=14,r=22,tex='silk',gloss=1.); c.fill(cr([(-37,-60),(0,-70),(37,-60),(36,-72),(0,-82),(-36,-72)]),TURQ,INK,2.6,h=5,r=5,tex='silk')
    elif kind=='wide':        # Gumbe: a broad low hat with a fur brim
        c.fill(cr([(-34,-76),(-30,-104),(0,-112),(30,-104),(34,-76)]),col,GOLD,4.5,h=11,r=18,tex='silk'); c.fill(limb([(-54,-70),(-22,-81),(0,-83),(22,-81),(54,-70)],[11,14,14,14,11]),'#c98a3c',INK,3.4,h=10,r=12); c.fill(circ(0,-114,9),RED,GOLD,2.6,h=7,r=8,tex='silk'); [c.fill(limb([(0,-112),(s*18,-104),(s*(28+3*sin(wave)),-90)],[4,4,5]),RED,h=3,r=4) for s in(-1,1)]
    elif kind=='feather':     # Mingyan: white fur and a peacock feather
        c.fill(limb([(-6,-112),(-26,-146),(-52,-166+5*sin(wave))],[3,5,6]),'#2f8a6a',GOLD,2.4,h=4,r=5); c.fill(circ(-54,-168+5*sin(wave),15,17),'#2f9a6a',GOLD,3,h=6,r=9,tex='silk'); c.fill(circ(-54,-168+5*sin(wave),7.5,9),'#2c50a8',TURQ,2.6,h=4,r=5,tex='silk',gloss=.9)
        c.fill(cr([(-30,-74),(-28,-104),(0,-120),(28,-104),(30,-74)]),col,GOLD,4.5,h=12,r=20,tex='silk'); c.fill(limb([(-34,-70),(0,-79),(34,-70)],[11,12,11]),'#f7f1e4',INK,3,h=9,r=10); c.fill(circ(0,-96,6),PINK,GOLD,2.6,h=5,r=6,tex='silk',gloss=1.)
    elif kind=='horn':        # the enemy: a tall iron cone, a curtain of rings, a black tassel
        for q in(-1,1): c.fill(cr([(q*22,-66),(q*39,-62),(q*43,-18),(q*30,-2),(q*25,-36)]),'#4a4a58',DRED,3,h=4,r=6); [c.cord(circ(q*(28+4*(m%2)),-54+m*9,4,4,.2,pi-.2,6),2,GREY,tw=False) for m in range(5)]
        c.fill(limb([(0,-150),(8,-140),(16,-118+3*sin(wave)),(20,-98+4*sin(wave))],[3,6,8,3]),'#17151d',DRED,2.2,h=5,r=6)
        c.fill(cr([(-37,-58),(-32,-88),(-12,-118),(0,-156),(12,-118),(32,-88),(37,-58),(0,-66)]),'#4a4a58',INK,4,h=14,r=20,tex='silk',gloss=.8); c.fill(cr([(-38,-57),(0,-67),(38,-57),(37,-70),(0,-80),(-37,-70)]),DRED,INK,2.6,h=5,r=5,tex='silk'); c.fill(limb([(0,-70),(0,-40)],[5,4]),'#4a4a58',INK,2.2,h=4,r=4,tex='silk')
    elif kind=='darkcrown':   # Khar Kinnis: a black crown of spikes
        c.fill([cr([(-36,-64),(-36,-84),(0,-90),(36,-84),(36,-64),(0,-72)])]+[cr([(x-8,-82),(x*1.25,-134+abs(x)*.7),(x+8,-82)]) for x in(-28,-14,0,14,28)],'#23222e',RED,3.4,h=8,r=9,tex='silk',gloss=.9); [c.fill(circ(x,-78,5),RED,h=4,r=4,tex='silk',gloss=1.) for x in(-20,0,20)]
    elif kind=='bald':        # the giant Badmin Ulaan: shaved, one knot of hair, an iron ring
        c.fill(limb([(0,-78),(4,-100),(-12,-118),(-34,-112+5*sin(wave))],[8,9,8,2]),INK,h=6,r=8); c.fill(limb([(-8,-84),(8,-84)],[6,6]),GOLD,INK,2.4,h=5,r=5,tex='silk')
        for s in(-1,1): c.cord(circ(s*36,-28,8),3.6,GOLD,True)
    elif kind=='khalvng':     # a khan's wife: white headdress, silk ribbons at the cheeks, red tassel
        c.fill(cr([(-29,-84),(-36,-116),(0,-124),(36,-116),(29,-84)]),'#f7f1e4',GOLD,4.5,h=11,r=18,tex='silk'); c.fill(cr([(-37,-60),(-37,-86),(0,-96),(37,-86),(37,-60),(0,-72)]),'#f7f1e4',GOLD,4,h=9,r=13,tex='silk'); [c.cord(spiral(x,-79-6*(x==0),7,1.2,1),2.6,RED,tw=False) for x in(-22,0,22)]
        c.fill(circ(0,-124,7),RED,GOLD,2.4,h=6,r=7,tex='silk'); c.fill(limb([(2,-124),(26,-126+2*sin(wave)),(42,-104+3*sin(wave)),(43,-84+4*sin(wave))],[3,5,7,8]),RED,h=5,r=6,tex='silk')
        for s in(-1,1): c.fill(limb([(s*34,-62),(s*37,-40),(s*34+2*sin(wave),-20)],[3.4,3.4,3]),PINK,GOLD,1.8,h=3,r=4,tex='silk')
    elif kind=='toortsg':     # a married woman's embroidered cap with a red tassel
        c.fill(cr([(-32,-78),(-28,-100),(0,-108),(28,-100),(32,-78)]),col,GOLD,4,h=9,r=15,tex='silk'); c.fill(cr([(-37,-58),(-37,-80),(0,-91),(37,-80),(37,-58),(0,-70)]),'#1d1a24',GOLD,3.4,h=7,r=10,tex='silk'); [c.cord(spiral(x,-74-6*(x==0),6.5,1.2,1),2.6,GOLD,tw=False) for x in(-24,0,24)]; c.fill(limb([(0,-106),(-22,-108+2*sin(wave)),(-38,-90),(-40,-70+3*sin(wave))],[3,5,6,7]),RED,h=4,r=5,tex='silk')
    elif kind=='girlcap':     # a girl's small round cap
        c.fill(cr([(-33,-62),(-32,-86),(0,-101),(32,-86),(33,-62),(0,-75)]),col,GOLD,4,h=9,r=15,tex='silk'); c.fill(circ(0,-101,6.5),RED,GOLD,2.4,h=5,r=6,tex='silk'); [c.fill(circ(x,-67+abs(x)*.12-8*(1-abs(x)/28.),3.),WHITE,h=3,r=3,tex='silk',gloss=.9) for x in range(-27,28,9)]; c.fill(circ(0,-86,4.6),TURQ,GOLD,2.2,h=4,r=5,tex='silk',gloss=1.)
        for s in(-1,1): c.fill(circ(s*35,-24,3.6),RED,h=3,r=3,tex='silk'); c.fill(circ(s*35,-16,3.),GOLD,h=3,r=3,tex='silk')
    elif kind=='helm':
        for s in(-1,1): c.fill(cr([(s*24,-66),(s*37,-62),(s*38,-30),(s*27,-20),(s*24,-40)]),col,GOLD,3.5,h=4,r=6)
        c.fill(limb([(0,-128),(-14,-158+4*sin(wave)),(-40,-168+7*sin(wave+1)),(-66,-150+10*sin(wave+2))],[4,13,14,2]),RED,GOLD,3,h=5,r=8); c.fill(cr([(-37,-62),(-33,-92),(-12,-114),(0,-134),(12,-114),(33,-92),(37,-62),(0,-68)]),GREY if col!=GREY else '#c9ced6',GOLD,5,h=14,r=22,tex='silk',gloss=1.); c.fill(cr([(-38,-60),(0,-70),(38,-60),(37,-72),(0,-82),(-37,-72)]),GOLD,INK,2.6,h=5,r=5,tex='silk',gloss=.9); c.fill(circ(9*look*.6,-78,6),col,h=5,r=5,tex='silk',gloss=1.)
    elif kind in('khan','fur'):
        c.fill(cr([(-30,-74),(-26,-108),(0,-132),(26,-108),(30,-74)]),col,GOLD,4.5,h=12,r=20,tex='silk'); 
        for x in(-14,14): c.cord(cr([(x,-80),(x*.8,-104),(0,-128)],False),3,GOLD)
        c.fill(limb([(-34,-70),(0,-79),(34,-70)],[13,14,13]),'#5b3a26' if kind=='khan' else '#e9dcc0',INK,3.4,h=10,r=11); c.fill(circ(0,-136,8),GOLD if kind=='khan' else RED,INK,2.6,h=7,r=8,tex='silk',gloss=1.); 
        if kind=='khan': c.fill(circ(0,-92,8.5),TURQ,GOLD,3,h=6,r=8,tex='silk',gloss=1.)
        for s in(-1,1): c.fill(limb([(s*2,-130),(s*22,-112+3*sin(wave)),(s*(33+4*sin(wave)),-84)],[3,4,5]),RED,h=3,r=4)
    elif kind=='lady':
        c.fill(cr([(-34,-60),(-36,-88),(0,-104),(36,-88),(34,-60),(0,-73)]),col,GOLD,4.5,h=9,r=16,tex='silk'); c.fill(cr([(-20,-94),(0,-120),(20,-94)]),GOLD,INK,2.6,h=6,r=9,tex='silk',gloss=.8); c.fill(circ(0,-82,6.5),TURQ,GOLD,3,h=5,r=6,tex='silk',gloss=1.)
        for x in range(-24,25,8): c.fill(circ(x,-65+abs(x)*.16,3.3),WHITE,h=3,r=3,tex='silk',gloss=.9)
        for s in(-1,1):
            for j in range(4): c.fill(circ(s*37+2*sin(wave+j*.5),-46+j*9,3.6),RED if j%2 else GOLD,h=3,r=3,tex='silk',gloss=.8)
    elif kind=='scarf': c.fill(cr([(-36,-28),(-40,-68),(-20,-90),(18,-90),(38,-68),(35,-28),(28,-58),(0,-72),(-28,-58)]),col,INK,3.2,h=7,r=12)
    elif kind=='tuft2':
        for q in(-1,1): c.fill(circ(q*30,-82,12,11),INK,h=7,r=9); c.cord(cr([(q*30-6,-86),(q*30,-79),(q*30+6,-85)],False),2,'#4a4552',tw=False); c.cord(cr([(q*20,-77),(q*25,-71),(q*33,-70)],False),4,RED)
    elif kind=='tuft3': c.fill(cr([(-22,-68),(-24,-82),(0,-91),(24,-82),(22,-68),(11,-63),(0,-67),(-11,-63)]),INK,h=5,r=8)
    elif kind=='tuft4': c.fill(limb([(2,-78),(-8,-96),(-24,-100),(-34,-88)],[9,8,6,2]),INK,h=5,r=6); c.fill(limb([(-7,-88),(3,-86)],[4,4]),RED,h=3,r=3)
    elif kind=='tuft': c.fill(limb([(0,-78),(3,-92),(-3,-104)],[10,7,2]),INK,h=4,r=5); c.fill(circ(0,-86,4),RED,h=3,r=3)
    elif kind=='crown':
        c.fill([cr([(-34,-66),(-32,-84),(0,-90),(32,-84),(34,-66),(0,-74)])]+[cr([(x-9,-80),(x,-116+abs(x)*.5),(x+9,-80)]) for x in(-25,-9,9,25)],GOLD,INK,3,h=8,r=9,tex='silk',gloss=.9)
        for x in(-20,0,20): c.fill(circ(x,-79,4.6),RED if x else TURQ,h=4,r=4,tex='silk',gloss=1.)
H_={}
def hero(n,**k): H_[n]=k
hero('jangar',coat='#d9a02e',trim=RED,sash=RED,hat='khan',hatc=RED,beard=INK,pat='cloud',fw=1.08,sk='#e3ac7c')
hero('khongor',coat=RED,trim=INK,sash=GOLD,hat='lionhelm',hatc=RED,beard=None,brow='#5c1a12',sk='#df8060',arm=1,fw=1.08,jaw=1.12,bw=5.6,lion=1)
hero('tseej',coat='#e9dfc8',trim=BLUE,sash=BLUE,hat='fur',hatc=BLUE,beard='#f5efe2',old=1,brow='#e8e0d0',fw=.94)
hero('savar',coat='#5a4636',trim=ORNG,sash=ORNG,hat='bear',hatc=ORNG,beard='#2b211c',bk='full',arm=1,fat=1.16,fw=1.1,jaw=1.1,bw=6.5,scar=1,sk='#d79a6c')
hero('sanal',coat='#333c58',trim=TURQ,sash=TURQ,hat='dark',hatc=NAVY,beard=INK,bk='droop',arm=1,sk='#a8704a',fw=.9,jaw=.92)
hero('mingyan',coat='#2f9a95',trim=IV,sash=PINK,hat='feather',hatc=PURP,beard=None,pat='cloud',sk='#fbe0c4',fw=.93,jaw=.9,bw=2.8)
hero('gumbe',coat=GREEN,trim=GOLD,sash=DRED,hat='wide',hatc=GREEN,beard=INK,bk='big',fat=1.42,fw=1.18,jaw=1.24,pat='cloud',sk='#e8b080')
hero('shavdal',coat='#d1495b',trim=GOLD,sash=TURQ,hat='khalvng',hatc=RED,fem=1,pat='flower',married=1,noble=1,vest='#f2d9a0',sk='#fbdcc0')
hero('gerenzel',coat=WHITE,trim=TURQ,sash=PINK,hat='girlcap',hatc=TURQ,fem=1,pat='flower')
hero('girl',coat=YEL,trim=DRED,sash=DRED,hat='girlcap',hatc=ORNG,fem=1,pat='flower')
hero('girl2',coat='#7fb8d8',trim=DRED,sash=RED,hat='girlcap',hatc=PINK,fem=1,pat='flower')
hero('mother',coat=PURP,trim=GOLD,sash=GOLD,hat='toortsg',hatc=RED,fem=1,married=1,vest='#2c2140')
hero('wife2',coat='#e58a5a',trim=GOLD,sash=GOLD,hat='toortsg',hatc=TURQ,fem=1,pat='flower',married=1,vest='#1f6a72')
hero('khurmen',coat='#4a2f63',trim=TURQ,sash=TURQ,hat='crown',beard='#5b5560',bk='big',mood=1,pat='cloud',sk='#c9a07a',fat=1.3,fw=1.14,jaw=1.15)
hero('badmin',coat='#9a2a1c',trim=INK,sash=GOLD,hat='bald',beard=INK,bk='droop',mood=1,sk='#c8543a',fat=1.35,fw=1.14,jaw=1.2,bw=7)
hero('kinnis',coat='#22212c',trim=RED,sash=DRED,hat='darkcrown',beard=INK,bk='full',mood=1,pat='cloud',sk='#a58a78',fat=1.12,bw=6)
hero('boyj',coat='#d9a02e',trim=RED,sash=RED,hat='tuft',kid=1)
hero('boyk',coat=RED,trim=IV,sash=GOLD,hat='tuft',kid=1,sk='#df8f6a')
hero('boy',coat='#a8815a',trim=BRWN,sash=BRWN,hat='tuft',kid=1)
hero('boy2',coat=BLUE,trim=IV,sash=GOLD,hat='tuft',kid=1)
hero('boy3',coat=GREEN,trim=IV,sash=RED,hat='tuft',kid=1)
hero('shigshirge',coat='#59463c',trim=GREY,sash=GREY,hat='fur',hatc='#59463c',beard='#8d867c',bk='full',brow='#8d867c',fat=1.34,fw=1.1,jaw=1.14,bw=6,sk='#d9a070')
hero('foe',coat='#2b2a38',trim=DRED,sash=DRED,hat='horn',hatc=INK,beard=INK,bk='droop',arm=1,mood=1,sk='#b98a6a')
hero('foekhan',coat='#352b45',trim=ORNG,sash=ORNG,hat='crown',beard=INK,mood=1,pat='cloud',sk='#b98a6a',fat=1.15)
hero('shar',coat='#8a7a18',trim=INK,sash=INK,hat='crown',beard='#5a2010',mood=1,pat='cloud',sk='#dcb760',fat=1.2)
hero('elder',coat='#7a8b6d',trim=IV,sash=ORNG,hat='fur',hatc=BRWN,beard='#f5efe2',old=1,brow='#e8e0d0')
hero('crone',coat='#7b6a78',trim=GREY,sash=GREY,hat='scarf',hatc='#d9cfc0',fem=1,sk='#d3a27c')
hero('singer',coat=BLUE,trim=GOLD,sash=ORNG,hat='fur',hatc=RED,beard='#6e6a68',bk='full',brow='#6e6a68',pat='cloud')
hero('folk',coat='#8f5b3a',trim=IV,sash=TURQ,hat='fur',hatc=BLUE,beard=INK)
hero('folkw',coat='#3f7fa8',trim=GOLD,sash=ORNG,hat='toortsg',hatc=RED,fem=1,married=1,vest='#7a2430')
# Whose face is whose.
def fc(n,**k): H_[n]['f']=k
def st(n,**k): H_[n].update(k)
fc('jangar',sk='round',eye='kind',mouth='thin',brow='plain',bw=4,blush=.3)      # sharp eyes under arched brows looked sly when he smiled
fc('khongor',sk='square',eye='glare',nose='broken',mouth='wide',brow='bushy',bw=5.5,by=-58,blush=.6,iris='#8a4a14')
fc('tseej',sk='long',eye='hood',ey=-47,nose='long',my=-13,brow='sad',bw=5,by=-60,age=2,blush=.15); st('tseej',bk='long')
fc('savar',sk='block',eye='small',ex=13,nose='flat',mouth='down',my=-14,brow='flat',bw=7,by=-55,scar=[(-19,-64),(-12,-46),(-17,-26)],blush=.2)
fc('sanal',sk='gaunt',eye='narrow',ey=-47,nose='hook',my=-11,brow='angry',bw=4.5,by=-58,chk=1,blush=0); st('sanal',bk='braids')
fc('mingyan',sk='egg',eye='sharp',es=1.12,mouth='full',my=-13,brow='plain',bw=2.8,by=-60,blush=.55,lip='#c4605a',iris='#2f7a64')
fc('gumbe',sk='pear',eye='round',es=.8,ex=12,nose='bulb',mouth='smile',my=-12,under=6,brow='short',bw=4,by=-58,blush=.75)
fc('shigshirge',sk='tall',eye='droop',nose='broken',mouth='down',my=-11,brow='bushy',bw=6,by=-58,age=1,blush=.1)
fc('shavdal',sk='heart',eye='big',nose='small',mouth='full',my=-15,brow='arch',bw=2.4,by=-61,blush=.7,lip='#d0222e')
fc('gerenzel',sk='diamond',eye='sharp',mouth='bud',my=-14,brow='plain',bw=2.6,by=-58,blush=.4,mole=(12,-22),iris='#2c6f86')
fc('mother',sk='square',eye='droop',nose='long',mouth='smile',my=-13,brow='sad',bw=2.6,by=-59,age=2,blush=.3); st('mother',hatc=PURP)
fc('wife2',sk='long',eye='hood',mouth='full',my=-11,brow='arch',bw=3.4,by=-60,blush=.3,lip='#a83a30')
fc('folkw',sk='round',eye='small',nose='flat',mouth='smile',my=-14,brow='plain',bw=3.4,by=-57,blush=.9,freck=1)
fc('girl',sk='kround',eye='round',nose='button',mouth='bud',my=-17,brow='arch',bw=2.4,blush=.7)
fc('girl2',sk='egg',eye='narrow',nose='small',mouth='smile',my=-15,brow='short',bw=2.8,by=-57,blush=.6,freck=1)
fc('crone',sk='long',eye='small',nose='long',mouth='down',my=-12,brow='angry',bw=3,age=2,blush=0,mole=(-14,-24))
fc('singer',sk='egg',eye='narrow',nose='long',mouth='smile',my=-12,brow='bushy',bw=4.5,by=-58,age=1,blush=.4); st('singer',bk='strap')
fc('elder',sk='round',eye='droop',nose='bulb',mouth='smile',my=-14,under=6,brow='sad',bw=5,by=-59,age=2,blush=.6); st('elder',bk='wide')
fc('folk',sk='diamond',eye='round',es=.85,nose='flat',mouth='smile',my=-14,brow='flat',bw=4.5,by=-58,blush=.6); st('folk',bk='pencil')
fc('foe',sk='gaunt',eye='glare',nose='flat',mouth='down',my=-11,brow='angry',bw=5,chk=1,blush=0,iris='#a02018')
fc('foekhan',sk='diamond',eye='hood',mouth='smirk',my=-13,brow='angry',bw=4,blush=.1)
fc('shar',sk='tall',eye='round',es=.95,nose='broken',mouth='grin',my=-13,brow='angry',bw=5,by=-61,blush=.2,iris='#b01c12',ear=1.35); st('shar',bk='tuft')
fc('kinnis',sk='long',eye='sharp',mouth='down',my=-13,brow='angry',bw=5.5,by=-59,blush=0,chk=1,iris='#c23a1a')
fc('khurmen',sk='pear',eye='hood',nose='bulb',mouth='smirk',my=-11,under=6,brow='arch',bw=3.4,by=-60,age=1,blush=.3)
fc('badmin',sk='block',eye='glare',ex=16,nose='flat',mouth='grin',my=-13,brow='bushy',bw=6.5,by=-59,blush=.3,iris='#d9a020',ear=1.3)
fc('boyj',sk='kegg',eye='big',nose='button',mouth='thin',my=-17,brow='arch',bw=3.4,blush=.5)
fc('boyk',sk='kwide',eye='round',nose='flat',ny=-1,mouth='gap',my=-17,brow='bushy',bw=4,by=-60,blush=.8,iris='#8a4a14'); st('boyk',hat='tuft2')
fc('boy',sk='kheart',eye='droop',nose='small',mouth='smile',my=-17,brow='sad',bw=3,blush=.5,freck=1); st('boy',hat='tuft3')
fc('boy2',sk='kround',eye='sharp',mouth='smirk',my=-17,brow='flat',bw=4,by=-58,blush=.5); st('boy2',hat='tuft4')
fc('boy3',sk='kwide',eye='small',es=1.2,nose='button',mouth='smile',my=-18,brow='short',bw=3.4,by=-58,blush=.8,freck=1)
def head(c,n,look=1,wave=0.,mood=None,sleep=False,hatless=False):
    h=H_[n]; 
    if n=='crone': pass
    elif h.get('married'):      # an Oirat wife: two braids in black velvet covers, silver pendants (tassels for a khan's wife)
        for s in(-1,1):
            q=3*sin(wave); c.fill(limb([(s*26,-54),(s*37,-14),(s*36,34),(s*32,76+q)],[8,9.5,10,10]),'#17151d',GOLD,3,h=6,r=9)
            if h.get('noble'): c.fill(limb([(s*32,84+q),(s*32,96+q),(s*33,110+q)],[5,8,6]),RED,GOLD,2,h=4,r=5,tex='silk')
            else: c.cord([(s*32,86+q),(s*32,94+q)],2.6,GREY,tw=False); c.fill(cr([(s*32-8,94+q),(s*32+8,94+q),(s*32,113+q)]),'#dfe5ea',INK,2,h=5,r=5,tex='silk',gloss=1.)
    elif h.get('fem'):          # a girl: one braid, loose hair at the temples
        for s in(-1,1): c.fill(limb([(s*27,-56),(s*35,-38),(s*33,-14+2*sin(wave))],[8,6,2]),INK,h=4,r=5)
        B_=[(-31*look,-32),(-41*look,0),(-39*look,40),(-35*look,82+4*sin(wave))]; c.fill(limb(B_,[10,9.5,8.5,6]),INK,'#4a4552',2,h=7,r=8); [c.cord([(x*look-7,y-5),(x*look,y+3),(x*look+7,y-5)],2.2,'#5a5564',tw=False) for x,y in((-36,-14),(-40,2),(-40.5,18),(-39.5,34),(-38,50),(-36.5,65))]; c.fill(limb([(-35*look,82+4*sin(wave)),(-34*look,100+6*sin(wave))],[7,4]),h.get('hatc',RED),GOLD,2,h=4,r=5,tex='silk')
    elif not h.get('kid') and not h.get('old') and not h.get('crop'): c.fill(limb([(-28*look,-50),(-40*look,-14),(-38*look,30+3*sin(wave))],[10,8,3]),INK,GOLD,2.4,h=5,r=6)
    c.fill(cr([(-34,-40),(-32,-76),(0,-86),(32,-76),(34,-40),(0,-24)]),INK if not(h.get('old') or n=='crone') else '#cfc8bb',INK,3,h=5,r=8) if not h.get('kid') else None
    face(c,h,look,h.get('mood',0) if mood is None else mood,sleep)
    if not hatless: hat(c,h['hat'],h.get('hatc',RED),look,wave)
def pattern(c,k,x0,x1,y0,y1,col):
    if k=='cloud':
        i=0
        for y in np.arange(y0,y1,30):
            for x in np.arange(x0+(i%2)*17,x1,34): c.cord(spiral(x,y,8,1.15,i*1.7),2.2,col,tw=False)
            i+=1
    if k=='flower':
        i=0
        for y in np.arange(y0,y1,32):
            for x in np.arange(x0+(i%2)*18,x1,36):
                for a in range(5): c.fill(circ(x+5*cos(a*1.257),y+5*sin(a*1.257),3.2),col,h=2,r=3,tex='silk')
            i+=1
def torso(c,n,look=1,skirt='ride'):     # hips at 0,0; neck at 0,-122
    h=H_[n]; f=h.get('fat',1.); co,tr=h['coat'],h['trim']; kid=h.get('kid'); w=(44 if not h.get('fem') else 36)*f; b=(36 if not h.get('fem') else 27)*f
    T=cr([(-w,-108),(-14,-126),(14,-126),(w,-108),(w-3,-60),(b,-10),(b+2,8),(-b-2,8),(-b,-10),(-w+3,-60)]); S=[]
    if skirt=='stand': S=[cr([(-b,-14),(b,-14),(b+16,60),(b+30,150),(0,162),(-b-30,150),(-b-16,60)])]
    if skirt=='sit': S=[cr([(-b,-16),(b,-16),(b+42,8),(b+70,40),(b+40,62),(0,56),(-b-40,62),(-b-70,40),(-b-42,8)])]
    if skirt=='stand':
        for s in(-1,1): c.fill(cr([(s*18-12,140),(s*18+12,140),(s*18+13,182),(s*18+look*30,184),(s*18+look*36,172),(s*18+look*30,196),(s*18-13,197)]),DRED if co!=RED else INK,GOLD,3,h=6,r=8)
    c.fill([T]+S,co,GOLD if co!=GOLD else INK,4.6,h=12,r=24,tex='silk' if h.get('pat') else 'felt')
    if h.get('pat'): 
        pattern(c,h['pat'],-w+16,w-10,-88,-30,GOLD if h['pat']=='cloud' and co!='#d9a02e' else '#a8641a' if co=='#d9a02e' else tr)
        if skirt=='stand': pattern(c,h['pat'],-b-2,b+14,34,130,GOLD if co!='#d9a02e' else '#a8641a')
        if skirt=='sit': pattern(c,h['pat'],-b-26,b+36,22,50,GOLD if co!='#d9a02e' else '#a8641a')
    if skirt=='sit': c.cord(cr([(-b-58,46),(-10,30),(b+30,56)],False),3.4,tr); c.cord(cr([(b+58,46),(16,28),(-6,30)],False),3.4,tr)
    if skirt=='stand': c.fill(limb([(-b-29,150),(0,161),(b+29,150)],[6,6,6]),tr,h=3,r=5,tex='silk'); c.cord([(-10*c.flip,-4),(-16*c.flip,152)],4,tr)
    if h.get('arm'):
        for j,y in enumerate(np.arange(-98,-16,13)):
            ww=np.interp(y,[-108,-10],[w-6,b-2]); 
            for x in np.arange(-ww+6,ww-3,12): c.cord(circ(x+(j%2)*5,y,6.4,8.5,.25,pi-.25,8),2.7,h['trim'] if h['trim']!=INK else GOLD,tw=False)
        for s in(-1,1): c.fill(circ(s*(w-4),-98,17,19),GREY,GOLD,3,h=9,r=14,tex='silk',gloss=.9)
    elif h.get('married'):
        ve=h['vest']; yb=152 if skirt=='stand' else 6
        c.cord([(0,-118),(0,yb)],3,GOLD)
        for s in(-1,1): P=[(s*13,-123),(s*(w+5),-116),(s*(w-1),-62),(s*(b+3),-12)]+([(s*(b+19),60),(s*(b+32),148),(s*15,157),(s*13,60)] if yb>9 else [(s*(b+4),yb+2),(s*12,yb+3)]); c.fill(np.array(P,float),ve,GOLD if ve!=GOLD else INK,4,h=8,r=14,tex='silk')
        if yb>9: [c.cord(spiral(s*(b+4),126,10,1.3,1,s),3,GOLD) for s in(-1,1)]
    else: R=-c.flip; c.fill(limb([(0,-122),(16*R,-104),(30*R*min(f,1.1),-84),(32*R,-20)],[7,7,6,5]),tr,GOLD if tr!=GOLD else INK,2.4,h=4,r=5,tex='silk')
    c.fill(limb([(-13,-123),(0,-117),(13,-123)],[7,7.5,7]),tr,INK,2.4,h=5,r=6,tex='silk')
    if h.get('married'): return
    if h.get('lion'):
        for a in np.linspace(-1.25,1.25,9): c.fill(cr([(a*30-7,-116+abs(a)*8),(a*46,-88+abs(a)*4),(a*30+7,-116+abs(a)*8)]),ORNG,'#7a2a10',2.4,h=6,r=8)
    c.fill(limb([(-b-1,-12),(0,-7),(b+1,-12)],[9,9.5,9]),h['sash'],INK,2.6,h=6,r=8,tex='silk'); 
    if skirt!='sit': c.fill(limb([(-14*look,-6),(-19*look,18),(-15*look,40)],[6,6,5]),h['sash'],INK,2.4,h=4,r=5,tex='silk')
def arm(c,n,x,y,a1,a2,l1=56,l2=50,hold=None):      # angles from straight down, forward (right) positive
    h=H_[n]; f=min(h.get('fat',1.),1.15); k=(x+l1*sin(a1),y+l1*cos(a1)); w=(k[0]+l2*sin(a2),k[1]+l2*cos(a2)); q=(w[0]+13*sin(a2),w[1]+13*cos(a2))
    if hold: c.push(*q); hold(c); c.pop()
    c.fill(circ(*q,9.5),h.get('sk',SKIN),INK,2.8,h=6,r=8); co=h['coat']; c.fill([limb([(x,y),k],[21*f,16*f]),limb([k,w],[16*f,13])],co if not h.get('arm') else mixc(co,'#ffffff',.10),GOLD,4,h=10,r=16,tex='silk' if h.get('pat') else 'felt')
    m=(w[0]-7*sin(a2),w[1]-7*cos(a2)); c.fill(limb([m,(w[0]+3*sin(a2),w[1]+3*cos(a2))],[14.5,15.5]),h['trim'],INK,2.4,h=5,r=7,tex='silk'); return q
# things to hold (hand at the origin)
def spear(l=330,back=120,rot=0.,flag=None,wave=0.,tip=GREY):
    def g(c):
        c.push(0,0,rot); c.cord([(0,back),(0,-l)],7,BRWN,tw=False); c.fill(cr([(-3,-l),(-13,-l-22),(0,-l-66),(13,-l-22),(3,-l)]),tip,INK,3,h=7,r=8,tex='silk',gloss=1.); c.fill(limb([(0,-l+8),(-13,-l+24),(-9,-l+44+3*sin(wave))],[4,7,2]),RED,h=4,r=5)
        if flag: banner(c,-l+60,flag,wave)
        c.pop()
    return g
def banner(c,y,cols,wave=0.,w=190,h=112):
    a,b=cols[0],(cols[1] if cols[1]!='dots' else GOLD); u=np.linspace(0,1,10); top=[(-w*q,y+13*q*sin(wave+q*4.6)) for q in u]; bot=[(-w*q*(1 if i%2 else .9),y+h*(1-.12*q)+13*q*sin(wave+.4+q*4.6)) for i,q in enumerate(u)]; P=np.array(top+bot[::-1]); c.fill(P,a,GOLD,4.5,h=5,r=12,tex='silk'); m=lambda p,q:(-w*p,y+h*q*(1-.12*p)+13*p*sin(wave+.2+p*4.6))
    if b=='sun': c.fill(circ(*m(.45,.5),24),GOLD,INK,3,h=8,r=16,tex='silk',gloss=.8); [c.fill(limb([np.array(m(.45,.5))+[31*cos(t),31*sin(t)],np.array(m(.45,.5))+[42*cos(t),42*sin(t)]],[4,1.5]),GOLD,h=3,r=3) for t in np.arange(0,6.2,.785)]
    else: [c.fill(circ(*m(p,q),r),b,h=3,r=6) for p,q,r in((.2,.3,13),(.4,.65,15),(.55,.25,11),(.75,.55,13),(.2,.78,9))]
def sword(l=150,rot=0.):
    def g(c): c.push(0,0,rot); c.fill(cr([(-6,-10),(-8,-l*.5),(4,-l),(12,-l+4),(6,-l*.5),(6,-10)]),'#cfd6de',INK,3,h=6,r=7,tex='silk',gloss=1.); c.fill(limb([(-16,-9),(16,-9)],[5,5]),GOLD,INK,2.4,h=5,r=5,tex='silk'); c.cord([(0,-6),(0,22)],8,DRED); c.pop()
    return g
def axe(l=190,rot=0.,back=70):
    def g(c): c.push(0,0,rot); c.cord([(0,back),(0,-l)],8,BRWN,tw=False); c.fill(cr([(4,-l+4),(40,-l-28),(66,-l+10),(62,-l+48),(40,-l+74),(4,-l+42)]),'#cfd6de',INK,3.4,h=9,r=14,tex='silk',gloss=1.); c.cord(spiral(26,-l+22,11,1.2),3,GOLD); c.fill(limb([(0,-l-8),(0,-l+54)],[7,7]),GOLD,INK,2.4,h=6,r=7,tex='silk'); c.pop()
    return g
def bow(r=88,pull=0.,rot=0.,arrow=True):
    def g(c):
        c.push(0,0,rot); q=cr([(-24,-r),(-2,-r*.72),(12,-r*.36),(2,0),(12,r*.36),(-2,r*.72),(-24,r)],False); c.cord([(-24,-r),(-24-pull,0),(-24,r)],2.4,IV,tw=False)
        if arrow: arr(c,-24-pull,0,120)
        c.cord(q,10,DRED,gloss=.8); c.fill(limb([(5,-13),(5,13)],[7,7]),GOLD,INK,2.4,h=5,r=6,tex='silk'); c.pop()
    return g
def arr(c,x,y,l=150,rot=0,col=BRWN,fe=BLUE):
    c.push(x,y,rot); c.cord([(0,0),(l,0)],5,col,tw=False); c.fill(cr([(l-2,-3),(l+4,-9),(l+28,0),(l+4,9),(l-2,3)]),'#cfd6de',INK,2.6,h=5,r=5,tex='silk',gloss=1.); [c.fill(np.array([(2,s*2),(12,s*12),(38,s*12),(30,s*2)],float),fe,INK,2,h=3,r=4,tex='silk') for s in(-1,1)]; c.pop()
def cup(c): c.fill(cr([(-22,-24),(22,-24),(14,-4),(0,2),(-14,-4)]),GOLD,INK,3,h=9,r=12,tex='silk',gloss=.9); c.fill(circ(0,-24,21,5),WHITE,INK,2,h=3,r=5,tex='silk')
def tovsh(c,rot=-1.0):
    c.push(0,0,rot); c.fill(limb([(0,-10),(0,-190)],[6,5]),BRWN,GOLD,3,h=6,r=6); c.fill(cr([(-9,-188),(0,-224),(20,-226),(12,-206),(9,-186)]),RED,GOLD,3,h=6,r=7); c.fill(cr([(-14,-22),(14,-22),(40,34),(30,66),(-30,66),(-40,34)]),ORNG,GOLD,4.5,h=13,r=20); c.cord(spiral(0,34,15,1.3),3,INK); [c.cord([(x,56),(x*.5,-186)],1.8,IV,tw=False) for x in(-5,5)]; c.pop()
# ------------------------------------------------------------------ baked figures
def gallop(coat,n=None,hold=None,back=None,k=.9,flip=1,lean=.16,aim=None,N=30,sadc=None,tag='',child=False,passenger=None,dead=False,w=760,h=760,oy=470,ox=400,seed=3,tail=True):      # tail=False: give it a tag of its own
    key=f'g15|{coat}|{n}|{tag}|{k}|{flip}|{lean}|{aim}|{N}|{child}|{dead}'
    def one(i):
        ph=i/N*2*pi; c=Cv(w,h,ox if flip>0 else w-ox,oy,k,flip,seed=seed); bob=9*sin(ph+2.1); pit=.055*sin(ph+.6); c.push(0,bob,pit); wv=ph
        def rider(back_arm):
            if not n: return
            q=.72 if child else .92; c.push(-4,-58,lean+.05*sin(ph+3.3)-pit,q)
            if back_arm: arm(c,n,20,-98,1.2,1.75) if hold is None or aim is None else arm(c,n,20,-98,*aim[2:4],hold=back)
            else:
                torso(c,n,1,'ride'); c.push(5,-122,-lean*.75+.03*sin(ph)); head(c,n,1,wv); c.pop(); a=aim or(.75,1.5); arm(c,n,-24,-98,a[0]+.06*sin(ph+3),a[1]+.06*sin(ph+3.4),hold=hold)
            c.pop()
        rider(True); horse(c,coat,ph,None,.36+.07*sin(ph+.9),wv,sadc=sadc or RED,saddle=bool(n) or dead,wild=not(n or dead),tail=tail)
        if n:
            q=.72 if child else .92; c.push(-4,-58,0,q); h_=H_[n]; c.fill([limb([(-6,0),(34,34),(26,84)],[24,20,14])],h_['coat'],GOLD,4,h=9,r=15,tex='silk' if h_.get('pat') else 'felt'); c.fill(cr([(12,76),(40,76),(38,104),(66,110),(70,98),(66,122),(14,120)]),DRED if h_['coat']!=RED else INK,GOLD,3,h=6,r=8); c.cord([(24,26),(26,-2)],3,GOLD) ; c.pop()
        rider(False); return c.done()
    return cached(key,lambda:[one(i) for i in range(N)])
class Man:                      # a figure sewn from pieces that move on their own
    def __init__(s,n,pose='stand',k=1.,flip=1,front=(.35,.9),rear=(.3,.8),hold=None,rhold=None,look=1,mood=None,sleep=False,tag='',wide=0,hatless=False):
        k=round(k*RES[0],2); s.n,s.k,s.flip,s.pose=n,k,flip,pose; key=f'm12|{n}|{pose}|{k}|{flip}|{front}|{rear}|{look}|{mood}|{sleep}|{tag}|{hatless}'
        def mk():
            hh=H_[n]; o={}
            c=Cv(330,420,165,180,k,flip,seed=5); torso(c,n,look,{'stand':'stand','sit':'sit','ride':'ride'}[pose]); o['body']=c.done()
            c=Cv(200,300,100,190,k,flip,seed=6); head(c,n,look,0.,mood,sleep,hatless); o['head']=c.done()
            if not sleep and mood!=2: c=Cv(200,300,100,190,k,flip,seed=6); head(c,n,look,0.,mood,True,hatless); o['blink']=c.done()
            R=430+wide
            if front: c=Cv(2*R,2*R,R,R,k,flip,seed=7); arm(c,n,0,0,*front,hold=hold); o['arm']=c.done()
            if rear: c=Cv(2*R,2*R,R,R,k,flip,seed=8); arm(c,n,0,0,*rear,hold=rhold); o['rear']=c.done()
            return o
        s.o=cached(key,mk); f=min(H_[n].get('fat',1.),1.2); s.w=(34 if not H_[n].get('fem') else 27)*f; s.kid=H_[n].get('kid')
    def draw(s,f,x,y,k=1.,t=0.,lean=0.,nod=0.,a=0.,r=0.,al=1.,d=1.,br=1.,sh=.40,mul=None,turn=1,lift=1.):
        q=k/1.; F=s.flip; b=1+.007*sin(t*2.1)*br; c_,s_=cos(lean),sin(lean)
        P=lambda px,py:(x+(px*F*c_-py*b*s_)*q,y+(px*F*s_+py*b*c_)*q); kw=dict(a=al,d=d,mul=mul); hk=1.32 if s.kid else 1.
        if 'rear' in s.o: X,Y=P(s.w*.62,-98); f.b(s.o['rear'],X,Y,q,lean+(r+.02*sin(t*1.7+1)*br)*F,sh=sh*.7,lift=lift,**kw)
        f.b(s.o['body'],x,y,q,lean,sy=b,sh=sh,lift=lift,**kw)
        X,Y=P(0,-119); f.b(s.o['blink'] if BLINK[0] and s.o.get('blink') is not None and (t+len(s.n)*.37)%3.7<.13 else s.o['head'],X,Y,q*hk,lean+(nod+.018*sin(t*1.3)*br)*F,sh=sh*.8,lift=lift*.7,**kw)
        if 'arm' in s.o: X,Y=P(-s.w*.72,-98); f.b(s.o['arm'],X,Y,q,lean+(a+.02*sin(t*1.9)*br)*F,sh=sh,lift=lift*.8,**kw)
def steed(coat,k=1.,flip=1,saddle=True,sadc=RED,neck=-.05,tag='',legs=(.03,.02,-.06,.12)):
    k=round(k*RES[0],2)
    def mk():
        o={}; c=Cv(480,460,260,200,k,flip,seed=9); horse(c,coat,0,legs,saddle=saddle,sadc=sadc,head=False,tail=False); o['b']=c.done(); c=Cv(*((760,700,260,240) if neck>.3 else (480,460,260,240)),k,flip,seed=9); horse(c,coat,0,(0,0,0,0),neck,head=True,body=False,tail=False,wild=not saddle); o['h']=c.done(); c=Cv(480,460,260,200,k,flip,seed=9); horse(c,coat,0,(0,0,0,0),head=False,body=False); o['t']=c.done(); return o
    return cached(f's6|{coat}|{k}|{flip}|{saddle}|{sadc}|{neck}|{legs}'+('|w' if neck>.3 else ''),mk)
def dsteed(f,o,x,y,k=1.,t=0.,flip=1,nod=0.,rot=0.,**kw):
    c_,s_=cos(rot),sin(rot); P=lambda px,py:(x+(px*flip*c_-py*s_)*k,y+(px*flip*s_+py*c_)*k)
    def part(sp,px,py,r): # rotate about the joint (px,py)
        a=rot+r*flip; X,Y=P(px,py); f.b(sp,X-(px*flip*cos(a)-py*sin(a))*k,Y-(px*flip*sin(a)+py*cos(a))*k,k,a,**kw)
    part(o['t'],-120,-30,.07*sin(t*1.7)); f.b(o['b'],x,y,k,rot,**kw); part(o['h'],78,-20,nod+.035*sin(t*1.1))
