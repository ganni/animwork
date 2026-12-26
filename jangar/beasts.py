# the lion, the camel and the iron-beaked demon, redrawn; they take the places of the ones in props.py
from props import *
import props,figs
def hairs(c,P,col,w=2.4):
    for x,y,a,l in P: c.cord(cr([(x,y),(x+l*.5*cos(a)-3*sin(a),y+l*.5*sin(a)+3*cos(a)),(x+l*cos(a),y+l*sin(a))],False),w,col,tw=False)
def lion(k=1.,flip=1,roar=0):
    G1,G2,G3='#eaa73a','#c9822a','#f6cf7a'
    def fn(c):
        c.fill(limb([(-126,-34),(-186,-40),(-212,-96),(-190,-150),(-204,-186)],[11,9,8,8,8]),G1,INK,4,h=7,r=11)
        for a,l,q in((-2.6,58,ORNG),(-1.0,50,ORNG),(-1.8,72,RED)): c.fill(limb([(-203,-176),(-203+l*.55*cos(a)-8,-176+l*.55*sin(a)),(-203+l*cos(a+.3),-176+l*sin(a+.3))],[11,13,2]),q,GOLD,3,h=7,r=10)
        def leg(x,s,col,back):
            c.fill(limb([(x,0),(x+(-16 if back else 4)*1.,56),(x+(2 if back else 2),92),(x+4+s,118)],[36 if back else 28,20,16,17]),col,INK,4.5,h=12,r=20); c.fill(cr([(x-16+s,112),(x+4+s,100),(x+30+s,108),(x+34+s,126),(x-16+s,127)]),mixc(col,'#ffffff',.12),INK,3.6,h=8,r=10)
            [c.cord([(x+8+s+i*10,113),(x+9+s+i*10,125)],2.4,INK,tw=False) for i in(0,1)]
        leg(-78,8,G2,1); leg(74,-4,G2,0)
        c.fill([cr([(-152,-28),(-116,-74),(-40,-70),(30,-84),(96,-64),(116,-10),(92,36),(20,40),(-50,28),(-110,44),(-150,18)])],G1,INK,5,h=17,r=36)
        c.fill(cr([(-44,24),(20,34),(66,30),(20,46),(-30,40)]),G3,h=5,r=8); hairs(c,[(x,30+abs(x)*.05,1.5,16) for x in range(-40,70,14)],G2)
        leg(-118,0,G1,1); leg(98,8,G1,0); c.cord(spiral(-112,-14,24,1.4,2.2),4.4,RED); c.cord(cr([(-60,-62),(-24,-40),(-34,-8)],False),3.4,G2,tw=False)
        cx,cy=112,-74
        for n,r0,r1,w,q in((15,46,108,17,'#b3261c'),(13,40,88,16,ORNG)):      # two rows of flames, then curls
            for i in range(n):
                a=i*2*pi/n+(.2 if n==13 else 0); b=a+.26; c.fill(limb([(cx+r0*cos(a),cy+r0*sin(a)),(cx+(r0+r1)*.5*cos(a+.03),cy+(r0+r1)*.5*sin(a+.03)),(cx+r1*cos(b),cy+r1*sin(b))],[w,w*.86,1.6]),q,GOLD,3,h=9,r=13)
        for i in range(12): a=i*2*pi/12; c.fill(circ(cx+53*cos(a),cy+51*sin(a),16),'#d8412c',GOLD,2.6,h=8,r=11); c.cord(spiral(cx+53*cos(a),cy+51*sin(a),10,1.2,a),2.6,GOLD)
        for s in(-1,1): c.fill(cr([(cx+s*30,cy-34),(cx+s*48,cy-54),(cx+s*54,cy-30),(cx+s*42,cy-18)]),G1,INK,3.6,h=7,r=9); c.fill(circ(cx+s*45,cy-34,7),'#a8482c',h=2,r=4)
        c.fill(cr([(cx-42,cy-22),(cx-22,cy-44),(cx,cy-47),(cx+22,cy-44),(cx+42,cy-22),(cx+40,cy+10),(cx+22,cy+36),(cx,cy+42),(cx-22,cy+36),(cx-40,cy+10)]),G1,INK,4,h=15,r=28)
        if roar:
            c.fill(cr([(cx-20,cy+12),(cx,cy+8),(cx+20,cy+12),(cx+17,cy+36),(cx,cy+46),(cx-17,cy+36)]),'#5a0f14',INK,3,h=1,r=4); c.fill(cr([(cx-9,cy+34),(cx,cy+27),(cx+9,cy+34),(cx,cy+42)]),'#d9606a',h=4,r=5)
            for s in(-1,1): c.fill(cr([(cx+s*15,cy+12),(cx+s*8,cy+12),(cx+s*11,cy+27)]),IV,INK,1.8,h=3,r=3); c.fill(cr([(cx+s*13,cy+38),(cx+s*7,cy+39),(cx+s*10,cy+28)]),IV,INK,1.6,h=2,r=3)
        else: c.fill(cr([(cx-10,cy+27),(cx+10,cy+27),(cx+7,cy+40),(cx,cy+44),(cx-7,cy+40)]),G3,INK,2.6,h=6,r=8)
        for s in(-1,1): c.fill(circ(cx+s*11.5,cy+15,14,11.5),'#fbe3b0',INK,2.8,h=9,r=11); [c.fill(circ(cx+s*(9+j*5),cy+13+(j%2)*5,1.7),'#7a3b1c',h=1,r=1) for j in range(3)]; [c.cord([(cx+s*22,cy+13+j*4),(cx+s*46,cy+8+j*9)],1.7,IV,tw=False) for j in(0,1,2)]
        c.fill(cr([(cx-7,cy-20),(cx+7,cy-20),(cx+9,cy+2),(cx-9,cy+2)]),G3,h=5,r=8); c.fill(cr([(cx-12,cy-1),(cx,cy-4),(cx+12,cy-1),(cx+4,cy+9),(cx-4,cy+9)]),'#5a1f1a',INK,2,h=6,r=7,gloss=.8)
        for s in(-1,1):
            c.fill(cr([(cx+s*9,cy-11),(cx+s*17,cy-20),(cx+s*31,cy-19),(cx+s*24,cy-9)]),'#fffaf0',INK,2.6,h=3,r=5,tex='silk'); c.fill(circ(cx+s*20+2,cy-14,5.4),'#c9761a',INK,1.6,h=3,r=4,gloss=.9); c.fill(circ(cx+s*20+2.5,cy-14,2.6),INK,h=1,r=2); c.fill(circ(cx+s*20+.8,cy-16,1.3),'#ffffff',h=0,r=1)
            c.fill(limb([(cx+s*7,cy-19),(cx+s*20,cy-28),(cx+s*37,cy-28)],[4.6,5.6,2]),'#b3261c',GOLD,1.8,h=5,r=6)
        c.fill(cr([(cx-9,cy-40),(cx,cy-60),(cx+9,cy-40),(cx,cy-28)]),ORNG,GOLD,2.4,h=6,r=8)
    return props.mk(f'lion3{roar}',640,460,320,290,fn,k,flip)
def camel(k=1.,flip=1,fierce=0):
    A,D,S='#c0672f','#6e3216','#8f4620'
    def leg(c,x,col,b): c.fill(limb([(x,34),(x+(-8 if b else 6),100),(x+(6 if b else 0),150),(x+2,208)],[40 if b else 32,20,13,12]),col,GOLD if col==A else INK,5,h=12,r=20); c.fill(circ(x+(2 if b else 2),150,14,13),mixc(col,'#ffffff',.1),h=5,r=8); c.fill(cr([(x-16,204),(x+4,196),(x+28,206),(x+30,224),(x-16,224)]),D,INK,3.6,h=7,r=9)
    def fn(c):
        leg(c,-128,S,1); leg(c,112,S,0)
        c.fill(limb([(-196,-6),(-222,40),(-218,92)],[9,6,5]),A,GOLD,4,h=6,r=9); c.fill(cr([(-230,86),(-206,86),(-204,130),(-218,146),(-234,126)]),D,INK,3,h=6,r=8)
        c.fill([cr([(-200,-6),(-182,-60),(-120,-82),(0,-74),(120,-80),(176,-44),(186,20),(120,72),(0,84),(-120,74),(-196,40)]),cr([(-166,-60),(-138,-122),(-112,-158),(-84,-128),(-52,-66)]),cr([(0,-66),(30,-122),(54,-158),(82,-126),(108,-64)]),limb([(150,-14),(222,36),(258,-20),(270,-86),(288,-130)],[48,36,29,25,24]),cr([(258,-136),(276,-164),(306,-172),(338,-154),(366,-132),(370,-112),(346,-100),(312,-100),(272,-108)])],A,GOLD,6,h=19,r=40)
        for x0 in(-112,54): c.fill(cr([(x0-30,-116),(x0-18,-150),(x0-8,-178),(x0+2,-156),(x0+14,-176),(x0+18,-146),(x0+32,-114),(x0+12,-124),(x0,-110),(x0-14,-126)]),D,INK,3.4,h=8,r=11); c.cord(spiral(x0+2,-76,19,1.4),4.5,GOLD)
        for i in range(9): u=i/8; x=lerp(188,262,u); y=62-u*u*150+20*sin(u*3); c.fill(limb([(x-4,y-18),(x+4,y+18),(x-8,y+62-26*u)],[16,13,2]),D,INK,2.4,h=6,r=8)      # the shaggy beard of the neck
        hairs(c,[(-170+i*36,66+4*sin(i),1.4+.2*sin(i*2.),24) for i in range(9)],S,3.2); hairs(c,[(-150+i*30,-20+22*sin(i*2.3),.5+.3*sin(i),24) for i in range(10)],S,2.8)
        leg(c,-164,A,1); leg(c,142,A,0)
        for x in(-172,136): c.fill(cr([(x-24,46),(x+30,42),(x+24,78),(x+10,68),(x+2,92),(x-8,70),(x-20,82)]),D,INK,3,h=7,r=10)
        c.fill(cr([(268,-162),(258,-192),(278,-186),(288,-164)]),A,GOLD,3.4,h=6,r=8); c.fill(cr([(268,-158),(276,-186),(290,-190),(302,-172),(312,-186),(318,-164),(296,-154)]),D,INK,3,h=7,r=9)
        c.fill(cr([(336,-150),(368,-132),(372,-114),(352,-104),(334,-112)]),'#e0a070',INK,3,h=8,r=11); c.cord([(358,-134),(364,-128)],3.4,INK,tw=False)
        if fierce: c.fill(cr([(326,-116),(374,-118),(366,-94),(336,-92)]),'#5a0f14',INK,3,h=1,r=3); [c.fill(np.array([(340+i*10,-117),(347+i*10,-117),(343.5+i*10,-106)],float),IV,h=2,r=2) for i in range(3)]
        else: c.cord(cr([(326,-110),(346,-106),(370,-112)],False),3.4,INK,tw=False)
        c.fill(cr([(296,-146),(308,-156),(324,-146),(310,-138)]),YEL if fierce else '#fffaf0',INK,3,h=4,r=5,tex='silk'); c.fill(circ(312,-147,4.6),RED if fierce else INK,INK,1.4,h=2,r=3,gloss=1.)
        c.fill(limb([(290,-160),(308,-162),(328,-150)] if fierce else [(290,-152),(308,-160),(328,-150)],[5,6,3]),D,h=5,r=6)
        if not fierce: [c.cord([(300+i*8,-152),(297+i*9,-160)],2,INK,tw=False) for i in range(3)]
    return props.mk(f'camel4{fierce}',820,620,410,340,fn,k,flip)
SK2='#9aa27c'
def _claw(c,x,y,a,n=4,s=1.):
    c.fill(circ(x,y,13*s,12*s),SK2,INK,3,h=7,r=9)
    for i in range(n):
        b=a+(i-(n-1)/2)*.38; m=(x+26*s*cos(b),y+26*s*sin(b)); e=(x+(48)*s*cos(b+.25),y+48*s*sin(b+.25)); c.fill(limb([(x+7*s*cos(b),y+7*s*sin(b)),m,e],[6*s,5.4*s,4*s]),SK2,INK,2.6,h=5,r=6); c.fill(cr([(e[0]-5*s*sin(b),e[1]+5*s*cos(b)),(e[0]+5*s*sin(b),e[1]-5*s*cos(b)),(e[0]+30*s*cos(b+.55),e[1]+30*s*sin(b+.55))]),'#c9ced6',INK,2.4,h=4,r=5,tex='silk',gloss=1.)
def beakend(k=2.,flip=1): return props.mk('dm_end',200,140,40,90,lambda c:c.fill(np.array([(100,-64),(124,-52),(158,-32),(186,-8),(176,8),(150,-14),(96,-32),(106,-44),(92,-52)],float)-np.array([96,-46]),'#3a3648','#a9afc4',3.4,h=11,r=14,tex='silk',gloss=1.),k,flip)      # what the sword cuts off: 0,0 is the cut
def _dparts(k,flip,steel=False,cut=False,parts=False):      # steel: her beak is black, as in Ovla's song, and her dress still the girl's; cut: only the stump is left; parts: her head in pieces, for the change
    Y,Y2=('#f2c33c','#b5791c') if steel else ('#d99a1e','#9a5a18'); bl,bu,br_=('#2a2736','#3a3648','#a9afc4') if steel else ('#8d95a4','#c3cad6',INK)
    def body(c):
        for i,(a,l) in enumerate(((-2.75,210),(-2.45,240),(-2.2,220),(-3.0,190),(2.95,170))): c.fill(limb([(-20,-80),(-20+l*.5*cos(a),-80+l*.5*sin(a)+18),(-20+l*cos(a+.12),-80+l*sin(a+.12))],[24,22,2]),'#1d1a28',PURP,3.2,h=8,r=13)      # a ragged black cloak
        for x in(-24,26): c.fill(limb([(x,170),(x+16,214),(x-2,262)],[11,7,6]),'#c9812e',INK,3.4,h=6,r=8); [c.fill(limb([(x-2,262),(x-2+dx,276)],[6,2.4]),'#c9812e',INK,2.6,h=4,r=5) for dx in(-26,8,34)]
        c.fill(cr([(-46,-62),(0,-82),(44,-62),(50,-10),(62,60),(86,128),(98,200),(70,172),(54,214),(30,178),(8,222),(-14,180),(-40,216),(-58,174),(-92,200),(-76,110),(-54,40),(-50,-10)]),Y,RED,5,h=16,r=34)
        for p in([(-22,60),(-30,120),(-24,170)],[(12,50),(14,110),(8,176)],[(40,60),(52,110),(56,164)]): c.cord(cr(p,False),3,Y2,tw=False)
        for x,y in((-22,-26),(24,96),(-46,120),(60,140)): [c.fill(circ(x+6*cos(a*1.257),y+6*sin(a*1.257),3.8),DRED,h=2,r=3) for a in range(5)]
        c.fill(limb([(-52,2),(0,10),(52,2)],[9,10,9]),DRED,GOLD,3.4,h=8,r=11); c.fill(limb([(-20,8),(-30,48),(-22,84)],[8,8,2]),DRED,GOLD,3,h=6,r=8)
        for x,q in((-20,RED),(-8,TURQ),(4,RED),(16,TURQ),(28,RED)): c.fill(circ(x+4,-66+8*(1-((x-4)/26)**2),6.5),q,GOLD,2,h=5,r=6,tex='silk')
    def hair(c):      # the head and its pieces turn about the neck at 0,0
        for i,(a,l) in enumerate(((-2.0,120),(-2.35,170),(-2.65,190),(-2.95,180),(3.0,160),(2.7,130),(-1.65,80))): c.fill(limb([(-8,-48),(-8+l*.45*cos(a)-10,-48+l*.45*sin(a)-12),(-8+l*.8*cos(a+.15),-48+l*.8*sin(a+.15)),(-8+l*cos(a-.1),-48+l*sin(a-.1))],[15,13,9,1.6]),INK,'#4a4560',2.6,h=8,r=10)
    def skull(c): c.fill(cr([(-34,-14),(-40,-52),(-24,-84),(8,-92),(36,-76),(42,-46),(30,-14),(4,4),(-18,2)]),SK2,INK,4.4,h=14,r=26)
    def beak(c):
        c.fill(np.array([(16,-30),(52,-34),(80,-26),(74,-16),(86,-6),(40,-6),(16,-14)],float) if cut else cr([(18,-34),(52,-34),(110,-14),(150,8),(96,2),(40,-6),(16,-14)]),bl,br_,4 if not steel else 3,h=8,r=11,tex='silk',gloss=1.)      # lower half of the beak
        c.fill(cr([(14,-34),(54,-32),(72,-26),(66,-18),(40,-16)] if cut else [(14,-34),(60,-32),(104,-18),(96,-12),(40,-16)]),'#6a1418',h=0,r=3)
        c.fill(np.array([(6,-60),(14,-70),(28,-76),(64,-74),(100,-64),(92,-52),(106,-44),(96,-32),(44,-36),(12,-36)],float) if cut else cr([(6,-62),(26,-76),(64,-74),(124,-52),(186,-8),(176,8),(150,-14),(96,-32),(44,-36),(12,-36)]),bu,br_,4.6 if not steel else 3.4,h=13,r=17,tex='silk',gloss=1.); c.cord(cr([(34,-66),(60,-65),(84,-60)] if cut else [(34,-66),(84,-62),(140,-34)],False),2.6,'#ffffff' if not steel else '#8a90a8',tw=False); c.cord([(48,-54),(60,-50)],3.6,INK,tw=False)
    def eye(c):
        [c.fill(circ(x,y,3.6),'#5b6472',INK,1.6,h=3,r=3,tex='silk') for x,y in((20,-46),(22,-62))]
        c.fill(cr([(-14,-58),(2,-68),(16,-56),(0,-46)]),YEL,INK,3,h=4,r=5,tex='silk'); c.fill(circ(3,-57,5),RED,INK,1.6,h=3,r=4,gloss=1.); c.fill(limb([(-22,-76),(-2,-74),(18,-62)],[4,7,5]),INK,h=5,r=6); [c.cord(cr([(-22,-40+j*7),(-12,-36+j*7),(-2,-38+j*7)],False),2.2,'#5f6647',tw=False) for j in range(3)]
        c.fill(cr([(-32,-78),(-30,-96),(0,-110),(28,-98),(34,-80),(0,-92)]),ORNG,GOLD,3.6,h=8,r=11,tex='silk'); [c.fill(circ(x,-86+abs(x)*.16-4,3.4),WHITE,h=3,r=3,tex='silk') for x in range(-26,30,9)]      # still the girl's cap
    def head(c): hair(c); skull(c); beak(c); eye(c)
    if parts: return [props.mk('dm_p'+n,620,480,340,360,fn,k,flip) for n,fn in(('hair',hair),('beak',beak))]
    def arm(c):       # hangs from the shoulder at 0,0, points right
        c.fill(limb([(30,8),(92,20),(140,0)],[12,10,9]),SK2,INK,3.6,h=8,r=11); _claw(c,150,-6,-.1)
        c.fill(cr([(-20,-16),(10,-22),(52,-10),(78,-2),(70,14),(82,34),(58,28),(50,48),(34,28),(0,24),(-22,8)]),Y,RED,4.4,h=10,r=16); c.cord(cr([(0,-4),(30,4),(52,14)],False),2.8,Y2,tw=False)
    return props.mk('dm_b2'+'s'*steel,640,660,340,340,body,k,flip),props.mk('dm_h2'+'s'*steel+'c'*cut,620,480,340,360,head,k,flip),props.mk('dm_a'+'s'*steel,300,200,50,100,arm,k,flip)
def demon(f,x,y,k=1.,t=0.,rot=0.,flip=1,res=2.,al=1.,reach=0.,mul=None,nod=0.,steel=False,cut=False):      # the iron-beaked shulmas; reach 0..1 throws the claws forward; nod turns her head. Returns the place where the beak is cut, and its turn
    b,h,a=_dparts(res,flip,steel,cut); c_,s_=cos(rot),sin(rot); P=lambda px,py:(x+(px*flip*c_-py*s_)*k,y+(px*flip*s_+py*c_)*k); w=sin(t*7)
    f.b(a,*P(34,-46),k*.94,rot+flip*(-.25-.45*reach+.16*w),a=al,mul=mul); f.b(b,*P(0,0),k,rot,a=al,mul=mul); hr=rot+flip*(.10+.07*sin(t*5.)+nod); f.b(h,*P(8,-66),k,hr,a=al,mul=mul); f.b(a,*P(-30,-44),k,rot+flip*(.35-.75*reach+.2*sin(t*7+1.6)),a=al,mul=mul); X,Y=P(8,-66); return X+(96*flip*cos(hr)+46*sin(hr))*k,Y+(96*flip*sin(hr)-46*cos(hr))*k,hr
props.lion,props.camel=lion,camel
