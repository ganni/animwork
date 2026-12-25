# faces: every character has a skull, eyes, nose, mouth and beard of their own (hats still sit on the same brow line)
from g import *
# ck front cheek, jf front jaw, ch chin (x, y, half width), jb back jaw, sd side of the face at eye level
FC=dict(
 geser=dict(ck=(66,14),jf=(60,58),ch=(18,96,26),jb=(-58,62),eye=('almond',-14,42,41,27,-8),tilt=-.06,brow=('angled',13),nose=('straight',41,33),mouth=(23,62,5),must='curl',beard='chin',cleft=1,bone=1),
 tsas=dict(ck=(63,20),jf=(43,72),ch=(18,112,15),jb=(-40,66),eye=('almond',-13,41,36,24,-10),tilt=-.10,iris='#b87818',brow=('arch',6),nose=('hawk',50,42),mouth=(19,76,3),must='pencil',bone=2),
 shuumar=dict(ck=(75,24),jf=(75,70),ch=(12,104,40),jb=(-74,70),eye=('small',-10,40,27,19,-4),tilt=.0,brow=('uni',19),nose=('bulb',45,36),mouth=(20,64,6),must='walrus',beard='full',nk=1.35),
 nanchun=dict(ck=(62,18),jf=(50,58),ch=(19,86,14),jb=(-46,56),eye=('round',-15,41,40,27,-2),tilt=0,brow=('high',7),nose=('button',34,27),mouth=(19,58,6),freck=1,dimple=1,nk=.85),
 butach=dict(ck=(70,2),jf=(44,56),ch=(20,108,7),jb=(-42,54),eye=('round',-16,42,42,29,-6),tilt=-.16,iris='#ff9a1a',brow=('flame',17),nose=('broad',43,30),mouth=(24,64,6),beard='flame',bone=1),
 tsoton=dict(ck=(55,16),jf=(38,72),ch=(27,120,8),jb=(-28,72),eye=('slit',-12,40,37,24,-6),tilt=.10,iris='#5a5a18',brow=('thinangle',5),nose=('hook',59,47),mouth=(24,80,2),must='catfish',beard='wisp',hollow=1,wart=1,bags=1,nk=.75),
 senlong=dict(ck=(61,26),jf=(54,76),ch=(16,108,20),jb=(-50,74),eye=('droop',-14,41,36,24,-2),tilt=.16,brow=('droop',10),nose=('long',44,42),mouth=(17,78,3),must='walrus',beard='stubble',bags=1),
 mom=dict(ck=(75,30),jf=(62,66),ch=(12,88,28),jb=(-62,60),eye=('crescent',-14,42,38,26,0),tilt=.04,brow=('soft',7),nose=('flat',39,27),mouth=(21,60,5),lip='#b8443a',sunburn=1,crow=1),
 momold=dict(ck=(70,32),jf=(56,70),ch=(18,90,20),jb=(-54,62),eye=('droop',-14,42,33,22,2),tilt=.18,brow=('soft',6),nose=('flat',42,32),mouth=(18,63,2),lip='#a85a50',sunburn=1,crow=1,wrink=1,hollow=1,bags=1),
 rogmo=dict(ck=(63,10),jf=(46,52),ch=(20,84,9),jb=(-42,50),eye=('doe',-15,41,45,30,-3),tilt=-.05,brow=('arch',6),nose=('small',35,25),mouth=(14,56,8),lip='#d0202c'),
 arlan=dict(ck=(56,20),jf=(44,68),ch=(16,104,14),jb=(-42,64),eye=('sleepy',-13,40,40,26,-2),tilt=.12,brow=('highthin',4),nose=('longthin',40,40),mouth=(21,75,5),lip='#a83a3e'),
 aju=dict(ck=(70,16),jf=(52,60),ch=(20,92,18),jb=(-56,54),eye=('fox',-14,42,41,28,-6),tilt=-.20,iris='#1a5a50',brow=('straight',11),nose=('strong',45,30),mouth=(24,63,6),lip='#9a4030',paint=1,bone=2),
 gune=dict(ck=(69,24),jf=(56,60),ch=(14,85,22),jb=(-56,56),eye=('lotus',-14,41,38,26,0),tilt=-.10,brow=('soft',4.5),nose=('button',33,25),mouth=(11,56,7),lip='#d8141e',round_=1),
 dagina=dict(ck=(60,18),jf=(47,60),ch=(16,90,18),jb=(-46,58),eye=('lotus',-14,41,44,28,0),tilt=-.04,brow=('highthin',4),nose=('small',37,30),mouth=(15,62,6),lip='#d84a5a'),
 khurmast=dict(ck=(70,20),jf=(66,62),ch=(16,98,32),jb=(-64,64),eye=('lotus',-14,42,42,28,-4),tilt=-.03,brow=('arch',12),nose=('broad',42,32),mouth=(18,63,7),must='long',beard='great',earl=1),
 gonma=dict(ck=(68,30),jf=(74,68),ch=(16,102,38),jb=(-70,72),eye=('droop',-13,41,38,26,-2),tilt=.12,brow=('arch',9),nose=('long',42,38),mouth=(16,68,6),must='long',beard='thin',chin2=1,bags=1,nk=1.35),
 white=dict(ck=(78,32),jf=(84,72),ch=(14,104,48),jb=(-82,76),eye=('hooded',-11,41,32,23,-2),tilt=-.10,brow=('angled',13),nose=('broad',47,37),mouth=(19,66,5),must='curl',beard='chin',chin2=1,bags=1,nk=1.55),
 lama=dict(ck=(64,22),jf=(60,58),ch=(16,88,28),jb=(-58,60),eye=('crescentup',-14,42,38,26,2),tilt=0,brow=('none',0),nose=('flat',38,30),mouth=(30,58,5),earl=1,round_=1),
 cave=dict(ck=(64,24),jf=(56,70),ch=(18,104,20),jb=(-54,66),eye=('hooded',-13,41,36,25,-6),tilt=-.10,brow=('bushy',19),nose=('hawk',50,40),mouth=(17,70,4),must='walrus',beard='great',wrink=1),
 zhur=dict(ck=(76,32),jf=(64,66),ch=(10,86,34),jb=(-66,56),eye=('round',-16,42,46,31,4),tilt=0,brow=('high',7),nose=('snub',36,26),mouth=(17,58,6),freck=1,round_=1,earb=1,kid=1),
 folk0=dict(ck=(68,26),jf=(56,66),ch=(14,94,22),jb=(-56,62),eye=('slit',-13,41,36,25,-2),tilt=-.04,brow=('straight',9),nose=('flat',40,30),mouth=(19,64,5),must='pencil'),
 folk1=dict(ck=(58,20),jf=(42,66),ch=(18,102,14),jb=(-40,62),eye=('hooded',-13,41,37,25,-4),tilt=.08,brow=('angled',8),nose=('long',45,38),mouth=(19,72,4),must='long',beard='wisp'),
 folk2=dict(ck=(74,26),jf=(72,70),ch=(12,98,38),jb=(-70,68),eye=('small',-11,40,29,20,0),tilt=0,brow=('bushy',11),nose=('bulb',43,34),mouth=(20,64,5),must='walrus',beard='chin'),
 folkf0=dict(ck=(68,22),jf=(54,60),ch=(14,86,20),jb=(-54,56),eye=('almond',-14,41,37,25,-1),tilt=-.05,brow=('soft',6),nose=('flat',37,27),mouth=(16,58,6),lip='#c03a3a'),
 folkf1=dict(ck=(60,18),jf=(44,64),ch=(18,98,12),jb=(-42,58),eye=('fox',-14,41,38,26,-2),tilt=-.12,brow=('thinangle',5),nose=('longthin',40,34),mouth=(17,68,5),lip='#b8303a'),
)
def _eye(g,x,y,w,ty,o,look,tilt,iris,fem,near):
    """lens drawn from its own lid curve: height above and below, fold, lashes and bag differ by type"""
    up,lo,fold,cap,ir=dict(almond=(.27,.13,1,1.,.21),round=(.40,.24,1,.9,.22),doe=(.40,.20,1,1.15,.24),slit=(.13,.07,0,1.1,.17),small=(.26,.18,0,1.,.23),droop=(.24,.17,1,.9,.21),hooded=(.18,.13,2,1.5,.20),crescent=(.24,.02,0,1.1,.21),crescentup=(.30,-.08,0,1.1,.20),fox=(.25,.12,1,1.2,.21),sleepy=(.20,.17,2,1.3,.21),lotus=(.16,.18,2,1.1,.21))[ty]
    g.push(x,y,tilt if near else -tilt); lid=(6.4 if near else 5.2)*cap; hu=w*up*o; hl=w*lo*min(1.15,.45+.55*o)
    if o<.12: g.ln([(-w*.55,-1),(0,w*.12),(w*.55,-1)],lid,INK,1,0,False); g.pop(); return
    if ty=='crescentup' and o<1.25:                         # eyes that smile: one bow
        g.ln([(-w*.58,5),(-w*.2,-w*.16),(w*.15,-w*.17),(w*.58,4)],lid*1.25,INK,1,0,False); g.f(circ(look[0]*w*.15,-w*.05,w*.12),INK); g.ln([(-w*.4,9),(0,5),(w*.42,8)],2.2,'#7a3a20',.6,0,False)
        if fem: [g.ln([(w*.5*(1 if near is False else -1),2),(w*.72*(1 if near is False else -1),-6)],3.4,INK,1,0,False)]
        g.pop(); return
    a,b=(-.12,.10) if ty!='droop' else (-.25,-.05); inn=.06*w if ty=='fox' else 0
    s=1 if near else -1                                      # outer corner: left on the near eye, right on the far one
    P=cr([(-w*.52*s,2-(5 if ty in('fox','doe') else 0)+(4 if ty=='droop' else 0)),(-w*.24*s,-hu*.92),(w*.10*s,-hu),(w*.50*s,2+inn),(w*.16*s,hl),(-w*.24*s,hl)])
    g.f(P,'#fbf3e2'); g.clip(P); q=w*ir; X,Y=look[0]*w*.22,look[1]*hu*.5-hu*.18; g.f(circ(X,Y,q),iris); g.f(circ(X,Y,q*.55),'#050203'); g.f(circ(X-q*.35,Y-q*.35,q*.27),'#ffffff'); g.f(rect(-w,-hu*1.3,w,-hu*.62),'#3a1c10',.35); g.pop()
    out=(-w*(.70 if ty in('fox','lotus','doe') else .58)*s,2-(13 if ty=='fox' else 9 if ty in('doe','lotus') else 0)+(8 if ty in('droop','sleepy') else 0)); g.ln([(w*.54*s,3+inn),(w*.12*s,-hu*1.05),(-w*.24*s,-hu),out],lid,INK,1,0,False)
    if ty=='doe': [g.ln([(-w*(.42+.1*i)*s,-3+i*-1),(-w*(.62+.09*i)*s,-15+i*5)],3,INK,1,0,False) for i in range(3)]
    g.ln([(-w*.36*s,hl*.95),(0,hl*1.15),(w*.40*s,hl*.7)],2.2,'#6a3018',.8,0,False)
    if fold: g.ln([(-w*.52*s,-hu*.8-4),(-w*.05*s,-hu*1.2-(6 if fold==1 else 11)),(w*.42*s,-hu*.7-5)],2.6 if fold==1 else 3.2,'#6a3018',.85,0,False)
    if fold==2: g.f(cr([(-w*.5*s,-hu*.7),(0,-hu*1.2-10),(w*.42*s,-hu*.7),(0,-hu*1.05)]),'#6a3018',.22)
    g.pop()
def _brow(g,ty,w,ey,m,c,t):
    if ty=='none' : return
    b=9*m; I=lambda P,Q,wt,a=.5,z=.2:(g.f(brush(P,wt,a,z),c),g.f(brush(Q,wt*.85,a,z+.1),c)); y=ey
    if ty=='angled': I([(-46,y-26+b*.5),(-26,y-36),(9,y-20-b*1.5)],[(62,y-26+b*.4),(48,y-34),(27,y-20-b*1.5)],w)
    elif ty=='thinangle': I([(-42,y-32+b*.5),(-20,y-30),(9,y-16-b*1.4)],[(58,y-34+b*.4),(44,y-29),(28,y-16-b*1.4)],w,.4)
    elif ty=='arch': I([(-46,y-20+b*.4),(-20,y-36),(6,y-26-b*1.5)],[(60,y-20+b*.4),(46,y-34),(30,y-26-b*1.5)],w)
    elif ty in('high','soft'): z=8 if ty=='high' else 1; I([(-40,y-25-z+b*.5),(-16,y-33-z),(6,y-27-z-b)],[(58,y-25-z+b*.4),(46,y-32-z),(32,y-27-z-b)],w,.7,.5)
    elif ty=='highthin': I([(-46,y-24+b*.4),(-22,y-41),(6,y-32-b*1.3)],[(60,y-25+b*.4),(46,y-40),(31,y-32-b*1.3)],w,.4,.4)
    elif ty=='straight': I([(-46,y-26+b*.4),(-20,y-27),(8,y-23-b*1.6)],[(61,y-27+b*.4),(46,y-27),(28,y-23-b*1.6)],w,.9,.6)
    elif ty=='droop': I([(-46,y-16),(-22,y-28),(6,y-32-b*.8)],[(61,y-16),(47,y-27),(30,y-32-b*.8)],w)
    elif ty=='dot': [g.f(circ(X,y-31-(b if b>0 else 0),R_,5.2),c,.85,None,1.2) for X,R_ in((-14,10),(44,7))]
    elif ty=='uni': g.f(brush([(-50,y-18+b*.3),(-24,y-32),(18,y-19-b),(46,y-30),(64,y-19+b*.3)],w,.6,.6),c)
    elif ty in('bushy','flame'):
        I([(-46,y-22+b*.5),(-22,y-31),(8,y-22-b*1.3)],[(61,y-22+b*.4),(47,y-30),(28,y-22-b*1.3)],w,.7,.5)
        for i in range(6): X=-44+i*10; L=(16 if ty=='flame' else 9); g.f(brush([(X+4,y-24-5*sin(i*.6)),(X-2,y-34-L*.4-5*sin(i*.6)),(X-7+(2*sin(t*6+i) if ty=='flame' else 0),y-34-L)],w*.85,.8,0,5),c)
        for i in range(3): X=36+i*10; g.f(brush([(X-4,y-25),(X+2,y-36),(X+7,y-42)],w*.42,.8,0,5),c)
def _nose(g,ty,x,y,d,sk,red=0):
    c=mix(d,INK,.35); L=lambda P,w=4.2:g.ln(P,w,c,1,0,False)
    if red: g.f(circ(x-9,y-6,17,14),'#d83020',.5,None,6)
    if ty=='straight': L([(27,-14),(32,8),(x,y-7),(x-2,y+1),(x-10,y+3),(20,y+1)]); L([(12,y-10),(8,y-2),(15,y+2)],3)
    elif ty=='hawk': g.f(cr([(24,-16),(37,-4),(43,10),(x,y-3),(x-5,y+3),(28,y-1),(22,10)]),mix(sk,'#fff0d8',.12)); L([(25,-18),(37,-4),(43,10),(x,y-3),(x-5,y+3),(33,y-3),(21,y-1)],4.4); L([(14,y-14),(9,y-5),(16,y-1)],3)
    elif ty=='hook': g.f(cr([(24,-14),(41,-6),(51,14),(x,y-4),(x-5,y+5),(40,y-5),(24,y-7)]),mix(sk,'#fff0d8',.10)); L([(24,-16),(41,-6),(51,14),(x,y-4),(x-5,y+5),(42,y-6),(22,y-7)],4.8); L([(15,y-20),(9,y-10),(17,y-5)],3.2); g.f(cr([(26,-8),(40,-2),(48,14),(40,20),(30,6)]),mix(sk,'#fff0d8',.5),.35,None,4)
    elif ty=='bulb': g.f(cr([(x-24,y-19),(x-8,y-24),(x+3,y-11),(x-2,y+3),(x-15,y+7),(x-28,y)]),mix(sk,'#fff0d8',.2) if not red else '#e0785a',.75); L([(26,-6),(27,8),(x-9,y-23),(x+3,y-11),(x-2,y+4),(x-16,y+7),(x-29,y+1)],4.6); L([(9,y-13),(1,y-3),(11,y+4)],3.6); g.f(circ(x-7,y-13,4),'#fff4e0',.6,None,2)
    elif ty=='broad': L([(28,-10),(31,6),(x,y-9),(x+2,y),(x-8,y+5),(22,y+3)],4.4); L([(10,y-13),(0,y-3),(10,y+4)],3.6); g.f(circ(19,y+1,4,2.4),c)
    elif ty=='flat': L([(x-7,y-13),(x+1,y-4),(x-5,y+4),(22,y+4)],4); L([(7,y-9),(1,y),(10,y+4)],3.4); g.f(circ(18,y+2,3.6,2),c); g.f(circ(33,y+2,3,1.8),c)
    elif ty=='button': L([(x-4,y-9),(x+2,y-3),(x-5,y+3),(21,y+2)],3.4); L([(14,y-3),(12,y+1),(16,y+3)],2.4)
    elif ty=='snub': L([(x-9,y-12),(x+3,y-9),(x+2,y),(20,y+2)],4); g.f(circ(x-8,y+1,3.4,2.2),c); g.f(circ(18,y+1,3.4,2.2),c); L([(9,y-6),(6,y),(12,y+4)],3)
    elif ty=='small': L([(33,y-14),(x+1,y-3),(x-5,y+3),(23,y+1)],3.2); L([(15,y-4),(13,y),(17,y+2)],2.4)
    elif ty=='long': L([(27,-12),(32,12),(x+1,y-10),(x,y),(x-10,y+4),(18,y+1)],4.4); L([(9,y-12),(4,y-3),(13,y+3)],3.4)
    elif ty=='longthin': L([(27,-16),(31,10),(x,y-5),(x-4,y+2),(24,y)],3); L([(16,y-8),(12,y-1),(18,y+2)],2.4)
    elif ty=='strong': L([(26,-16),(34,-6),(37,8),(x,y-5),(x-3,y+2),(23,y+1)],3.8); L([(14,y-9),(9,y-2),(16,y+2)],3)
def _mouth(g,st,w0,my,th,lip,sk,fem,kid,mx=23):
    if st in('open','shout','laugh'):
        q={'open':(.75,12),'shout':(.95,20),'laugh':(1.25,14)}[st]; q=(max(11,w0*q[0]),q[1]); up=7 if st=='laugh' else -2; M=cr([(mx-q[0],my-up),(mx,my-4),(mx+q[0]*.8,my-up),(mx+q[0]*.55,my+q[1]*.8),(mx,my+q[1]*1.1),(mx-q[0]*.6,my+q[1]*.8)]); g.f(M,'#3a0a0c'); g.clip(M); g.f(rect(mx-40,my-20,mx+40,my+2.5),'#fbf3e2')
        if kid: g.f(rect(mx-3,my-20,mx+4,my+4),'#3a0a0c')
        g.f(circ(mx,my+q[1]*1.1,q[0]*.6,q[1]*.5),'#c2473a'); g.pop(); g.c.drawPath(M,g._p(lip,1,3+th*.25)); return
    s={'calm':0,'smile':6,'grim':-5,'sad':-7,'smirk':4}[st]; far=s*(.8 if st!='smirk' else 1.7)
    if fem or kid: g.f(cr([(mx-w0,my-s*.8),(mx-w0*.28,my-th*.9),(mx,my-th*.6),(mx+w0*.26,my-th*.9),(mx+w0*.8,my-far),(mx+w0*.3,my+th),(mx-w0*.35,my+th*1.05)]),lip)
    else: g.f(cr([(mx-w0*.55,my+2),(mx,my+1),(mx+w0*.45,my+2),(mx,my+3+th*1.3)]),mix(lip,sk,.35))
    g.ln([(mx-w0-2,my-s),(mx-w0*.3,my+1),(mx+w0*.25,my+1),(mx+w0*.8+2,my-far)],3.6 if fem else 4,'#4a100c',1,0,False)
def _must(g,ty,my,c,w0,t):
    y=my-11; B=lambda P,w,a=.7,z=0:g.f(brush(P,w,a,z),c)
    if ty=='curl': B([(20,y),(-2,y+2),(-20,y+10),(-34,y-2),(-31,y-11)],14); B([(30,y),(46,y+2),(58,y+8),(68,y-3),(64,y-11)],12)
    elif ty=='pencil': B([(18,y+3),(4,y+1),(-10,y+9)],5.4); B([(30,y+3),(42,y+1),(51,y+8)],5)
    elif ty=='walrus': g.f(cr([(23,y-7),(4,y-5),(-16,y+8),(-20,y+24),(-4,y+18),(12,y+15),(23,y+17),(34,y+15),(48,y+17),(60,y+22),(57,y+7),(42,y-5)]),c); [g.ln([(23+i*5.5,y-1+abs(i)*.8),(23+i*8,y+13+abs(i)*.8)],1.8,mix(c,'#c8a080',.45),.7,0,False) for i in range(-5,6)]
    elif ty=='catfish': q=3*sin(t*2); B([(17,y+2),(-6,y+5),(-17,y+34),(-14+q,y+74),(-20+q,y+92)],7.5,.8); B([(31,y+2),(48,y+5),(58,y+34),(55+q,y+70),(61+q,y+88)],7,.8)
    elif ty=='long': B([(19,y),(-3,y+3),(-20,y+22),(-24,y+50)],15); B([(31,y),(48,y+3),(60,y+20),(63,y+46)],14)
def _beard(g,ty,F,cx,cy,cw,jb,jf,my,c,t):
    hl=mix(c,'#d8b080',.5); S=lambda P,w=1.8:g.ln(P,w,hl,.7,0,False)
    if ty=='chin': g.f(cr([(cx-14,cy-16),(cx+6,cy-20),(cx+24,cy-16),(cx+20,cy+8),(cx+6,cy+26),(cx-9,cy+8)]),c); [S([(cx-6+i*7,cy-8),(cx-1+i*4,cy+14)]) for i in range(4)]
    elif ty=='wisp': [g.f(brush([(cx-7+i*4,cy-14+3*(i%2)),(cx-5+i*4,cy+22),(cx-3+i*4.5+3*sin(t*2+i),cy+44+10*(i%3))],5.4,.15,0),c) for i in range(5)]
    elif ty=='thin': g.f(brush([(cx+4,cy-17),(cx+5,cy+20),(cx+1+3*sin(t*2),cy+84)],24,.1,0),c); S([(cx+4,cy-6),(cx+4,cy+50)])
    elif ty=='stubble': r=rn(3); [g.f(circ(r.uniform(-30,52),r.uniform(cy-34,cy-3),1.5),c,.6) for _ in range(70)]
    elif ty=='flame': [g.f(brush([(cx-20+i*8,cy-30-abs(i-2.5)*5),(cx-22+i*9,cy+2),(cx-26+i*12+5*sin(t*6+i),cy+46-9*abs(i-2.5))],20,.2,0),mix(c,'#ffb020',.35*(i%2))) for i in range(6)]
    elif ty in('full','great'):
        dn=26 if ty=='full' else 92; P=cr([(-64,14),(-50,34),(-30,my-6),(-8,my-3),(2,my+13),(23,my+17),(42,my+12),(52,my-4),(jf[0]-6,38),(jf[0]+2,48),(jf[0]+4,jf[1]+8),(cx+cw+12,cy+dn*.35),(cx+8,cy+dn),(cx-cw*.6,cy+dn*.55),(jb[0]-3,jb[1]+12)])
        if ty=='great': P=cr([(-63,16),(-50,44),(-26,my-2),(-4,my+3),(4,my+14),(23,my+18),(42,my+13),(jf[0]-10,my-2),(jf[0]+1,jf[1]),(cx+cw+6,cy+18),(cx+cw*.6,cy+54),(cx+8+4*sin(t*2),cy+dn),(cx-cw*.6,cy+48),(jb[0]+6,cy-2),(jb[0]-3,jb[1]-14)])
        g.f(P,c); g.c.drawPath(P,g._p(INK,1,2.4)); g.clip(P)
        for i in range(9): X=-52+i*14; g.ln([(X,my-4+6*(i%2)),(X*.85+3,my+38),(cx+(X-cx)*.45,cy+dn*.8)],2.2,hl,.55,0,False)
        g.pop()
# baby and crowd use the same table
def draw(g,fc,x,y,k,flip,rot,sk,mood,op,look,mouth,hair,old,tear,cheek,neck,snot,squint,glow,third,dirt,mole,huad,scar,ear,fem,must,beard,t=0.):
    f=FC[fc]; kid=f.get('kid',0); g.push(x,y,rot,k,flip); d=mix(sk,'#5a1c10',.5); cx,cy,cw=f['ch']; nk=f.get('nk',1); jb,jf=f['jb'],f['jf']
    if neck: g.body(cr([(-34*nk+4*(nk>1),58),(28*nk,66),(30*nk,130),(44*nk,150),(-50*nk,150),(-38*nk,110)]),mix(sk,'#3a1408',.12),INK,3.4,.34,0,8)
    F=cr([(-4,-98),(42,-82),(61,-38),(57,-14),f['ck'],jf,(cx+cw,cy-5),(cx,cy),(cx-cw,cy-5),jb,(-67,12),(-66,-40),(-46,-82)])
    eb=1.35 if f.get('earb') else 1; ez=1.55 if f.get('earl') else 1; E=cr([(-58,-14),(-62-13*eb,-22*eb),(-62-22*eb,-4),(-62-15*eb,22*ez),(-62,34*ez),(-54,14)]); g.body(E,sk,INK,3.2,.3,.1,6); g.ln([(-64,-8),(-62-13*eb,-10),(-72,12*ez)],3,d,.8,0,False)
    if glow: g.halo(10,0,190,GOLD,glow,.2)
    g.f(F,sk,1,skia.GradientShader.MakeRadial(skia.Point(24,-18),150,[C(mix(sk,'#fff0d8',.30)),C(sk),C(mix(sk,'#4a140c',.55))],[0,.5,1])); g.clip(F); hot=.3 if f.get('sunburn') else 0
    g.f(circ(f['ck'][0]-26,34,24,17),'#d8402a',.12+cheek+hot,None,9); g.f(circ(-28,34,29,19),'#d8402a',.14+cheek+hot,None,11); g.f(cr([(jb[0]-10,20),(-34,jb[1]+4),(10,cy+8),(-40,cy+24),(-100,90)]),d,.38,None,12)
    if f.get('hollow'): g.f(cr([(-42,30),(-14,44),(-10,70),(-34,62)]),d,.6,None,6); g.f(cr([(52,34),(44,48),(42,66),(54,56)]),d,.5,None,4)
    if f.get('bone'): q=f['bone']; g.f(cr([(-50,26),(-20,30),(-12,38),(-34,52)]),d,.28*q,None,5); g.ln([(-46,24),(-28,31),(-16,30)],2.6,d,.35*q,0,False)
    if dirt: [g.f(circ(a,b,c),'#4a2a18',.3,None,5) for a,b,c in((-34,58,12),(50,58,9),(-44,0,9),(8,-64,14))]
    g.pop(); g.c.drawPath(F,g._p(INK,1,3.8))
    ty,x0,x1,w0,w1,ey=f['eye']; ti=f['tilt']; ir=f.get('iris','#2a1408')
    if f.get('bags'): [g.ln([(X-w*.42,ey+13),(X,ey+20),(X+w*.38,ey+14)],2.8,d,.85,0,False) for X,w in((x0,w0),(x1,w1))]
    if f.get('crow'): [g.ln([(-37,ey+i*6-3),(-50,ey+i*9-7)],2.4,d,.7,0,False) for i in range(3)]
    _eye(g,x0,ey,w0,ty,op*(.2 if squint else 1),look,ti+.10*mood,ir,fem,True); _eye(g,x1,ey-1,w1,ty,op,look,ti+.10*mood,ir,fem,False)
    b,bw=f['brow']; _brow(g,b,bw,ey,mood,hair if b!='flame' else '#d8341a',t)
    if mood<-.4: g.ln([(16,-36),(20,-25)],3.4,d,1,0,False); g.ln([(25,-36),(23,-25)],3.4,d,1,0,False)
    n,nx,ny=f['nose']; _nose(g,n,nx,ny,d,sk,f.get('rednose',0))
    if f.get('wart'): g.body(circ(4,56,4.4),mix(d,sk,.4),INK,1.4,.2)
    w_,my,th=f['mouth']; lip=f.get('lip','#a8281e')
    if fc in('tsoton','senlong') or f.get('wrink') or f.get('chin2'): g.ln([(2,ny-6),(-10,(ny+my)/2),(-9,my+2)],2.8,d,.85,0,False); g.ln([(47,ny+2),(53,(ny+my)/2+4),(50,my+4)],2.4,d,.7,0,False)
    if f.get('wrink') or old: [g.ln(p,2.6,d,.75,0,False) for p in(((-38,-58),(0,-63),(44,-56)),((-32,-68),(0,-74),(36,-66)))]
    if f.get('wrink') and fem: [g.ln([(12+i*7,my-12),(13+i*6.5,my-6)],1.8,d,.7,0,False) for i in range(4)]; g.ln([(-40,30),(-26,42),(-24,58)],2.2,d,.6,0,False)
    if f.get('freck'): [g.f(circ(a,b,1.9),mix(d,sk,.2),.85) for a,b in((-34,24),(-25,28),(-18,23),(-28,33),(-14,30),(46,24),(52,29),(44,31))]
    if f.get('paint'): [g.f(brush([(-46,20+i*9),(-28,22+i*9),(-10,20+i*8)],5.4,1,.6),TURQ if i else '#f0e6d0') for i in(0,1)]; g.f(brush([(56,20),(50,22),(44,21)],5,1,.6),'#f0e6d0')
    if f.get('dimple'): g.ln([(-5,my-9),(-9,my-1),(-4,my+5)],2.4,d,.7,0,False)
    if f.get('round_') and not kid: [g.f(circ(X,36,R_,R_*.8),'#e8503a',.25,None,5) for X,R_ in((-30,15),(54,10))]
    if f.get('chin2'): g.ln([(cx-cw*.8,cy-9),(cx,cy-2),(cx+cw*.7,cy-10)],3,d,.0,0,False); g.ln([(cx-26,cy-17),(cx+3,cy-10),(cx+30,cy-18)],3,d,.9,0,False)
    if f.get('cleft'): g.ln([(22,cy-14),(23,cy-7)],3,d,.8,0,False)
    if mole: g.f(circ(-8,40,3.2),'#2a0c08')
    if scar: g.ln([(-42,-34),(-33,-4),(-36,36)],4,mix(sk,'#fff0e0',.6),.95,0,False); g.ln([(-39,-34),(-30,-4),(-33,36)],2,d,.9,0,False)
    if huad: [g.f(circ(19+9*cos(a*1.571+.785),-52+9*sin(a*1.571+.785),4.2),'#d8202a') for a in range(4)]; g.leaf(circ(19,-52,3))
    if third: g.leaf(circ(20,-48,5))
    bt=f.get('beard') if beard is not False else None
    if bt in('full','great'): _beard(g,bt,F,cx,cy,cw,jb,jf,my,hair,t)
    _mouth(g,mouth,w_,my,th,lip,sk,fem,kid)
    if bt and bt not in('full','great'): _beard(g,bt,F,cx,cy,cw,jb,jf,my,hair if bt!='flame' else '#d8341a',t)
    if f.get('must'): _must(g,f['must'],my,hair,w_,t)
    if ear: g.leaf(circ(-70,38*ez,6)); g.body(limb([(-70,44*ez),(-70,44*ez+22)],[5,8]),ear,GOLD,2,.3)
    if snot: g.f(limb([(28,34),(29,42),(28,48+8*snot)],[2.5,4,5]),'#a9c46a')
    if tear:
        for a in(x0-2,x1+4): v=(tear*1.3)%1; g.ln([(a,ey+10),(a-3,ey+10+30*min(1,tear))],3.4,'#dff0ff',.8,0,False); g.f(cr([(a-3,ey+8+44*v),(a-9,ey+22+44*v),(a-3,ey+29+44*v),(a+3,ey+22+44*v)]),'#e8f6ff',ss(0,.12,v)*(1-ss(.8,1,v)),None,0,.35)
    g.pop()
