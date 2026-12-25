from figs import *
def mir(P): m=skia.Matrix(); m.setScale(-1,1); Q=skia.Path(P); Q.transform(m); return Q
def both(g,f):
    for s in(1,-1): g.push(0,0,0,1,s); f(s); g.pop()
def wrath(g,x,y,k=1.,c=LAPIS,t=0.,mouth=1.,rot=0.,flip=1,hair='#d8481c',crown=True,look=0.,neck=True,dead=False,horns=False,smell=0.):
    """the demon's face, seen from the front, 200 units high"""
    g.push(x,y,rot,k,flip); d=mix(c,'#050308',.6); l=mix(c,'#ffffff',.35); m=mouth
    if hair:
        S=[]
        for i in range(13): a=-pi+.05+i*(pi-.1)/12; r=150+42*(i%2)+12*sin(t*5+i*1.9); a2=a+.16*sin(t*3+i); S.append(limb([(70*cos(a),-20+66*sin(a)),(112*cos(a+.10),-26+112*sin(a+.10)),(r*cos(a2),-30+r*sin(a2))],[24,17,1]))
        P=union(*S); g.f(P,hair,1,skia.GradientShader.MakeRadial(skia.Point(0,-20),210,[C('#ffd060'),C('#e8541c'),C('#7a1410')],[.3,.6,1]),0,.45); g.leaf(P,1,2.6)
    if horns: both(g,lambda s:g.body(limb([(56,-70),(104,-110),(110,-172),(84,-212)],[19,16,10,1]),CONCH,GOLD,3,.5))
    E=cr([(84,-26),(116,-56),(126,-14),(104,16),(84,22)]); both(g,lambda s:(g.body(E,c,GOLD,3,.4),g.ln([(92,-14),(110,-34),(106,0)],4,d,1,0,False),g.leaf(circ(108,28,9),1,4)))
    F=cr([(0,-104),(56,-96),(88,-56),(92,-8),(88,40),(66,84+14*m),(26,106+24*m),(0,110+26*m),(-26,106+24*m),(-66,84+14*m),(-88,40),(-92,-8),(-88,-56),(-56,-96)]); g.body(F,c,GOLD,3.6,.55,.2,30)
    # flaming brows
    B=union(*[limb([(12+i*13,-34-2*i),(20+i*15,-52-3*i),(26+i*17+4*sin(t*5+i),-74-2*i)],[9,7,1]) for i in range(5)]); both(g,lambda s:(g.f(B,'#f0a030',1,None,0,.4),g.leaf(B,1,2)))
    def ey(s):
        if dead: g.ln([(24,-26),(56,-4)],7,INK,1,0,False); g.ln([(56,-26),(24,-4)],7,INK,1,0,False)
        else: g.f(circ(41,-15,25,21),INK); g.f(circ(41,-15,21,17),'#fff4d8',1,None,0,.12); g.f(circ(38+look*8*s,-13,9.5),'#d8301c'); g.f(circ(38+look*8*s,-13,5),'#080204'); g.f(circ(35+look*8*s,-17,2.6),'#ffffff'); g.leaf(circ(41,-15,25,21),1,2.6); g.ln([(14,-22),(40,-40),(70,-26)],8,d,1,0,False)
    both(g,ey)
    if not dead: g.push(0,-62,pi/2); g.f(circ(0,0,17,12),INK); g.f(circ(0,0,14,9.5),'#fff4d8',1,None,0,.12); g.f(circ(0,0,6.5),'#d8301c'); g.f(circ(0,0,3),'#080204'); g.leaf(circ(0,0,17,12),1,2.4); g.pop()
    # muzzle
    N=cr([(0,-20),(14,0),(30,14),(28,30),(10,30),(0,34),(-10,30),(-28,30),(-30,14),(-14,0)]); g.body(N,l,GOLD,2.6,.35,.2,8); both(g,lambda s:g.f(circ(15,22,6.5,5+2*smell),INK)); both(g,lambda s:[g.ln([(30+i*12,24+i*5),(44+i*12,18+i*4),(56+i*10,28+i*6)],3,GOLD,.8) for i in range(2)])
    h=22+34*m; M=cr([(-66,44),(-34,40),(0,46),(34,40),(66,44),(58,52+h*.6),(26,52+h),(0,54+h),(-26,52+h),(-58,52+h*.6)]); g.f(M,'#4a0a0c'); g.clip(M); g.f(cr([(-30,60+h*.6),(0,50+h*.55),(30,60+h*.6),(26,60+h),(0,70+h),(-26,60+h)]),'#d84838'); g.pop()
    T=skia.Path()
    for i in range(-4,5): T.addPath(poly([(i*12-6,42+abs(i)*.3),(i*12+6,42+abs(i)*.3),(i*12,56)])); T.addPath(poly([(i*11-5,52+h-abs(i)*2.6),(i*11+5,52+h-abs(i)*2.6),(i*11,42+h-abs(i)*2.6)]))
    g.f(T,'#fff4d8'); both(g,lambda s:(g.body(cr([(40,40),(58,42),(54,70),(44,88+8*m),(42,64)]),'#fff4d8',INK,2.2,.3),g.body(cr([(46,56+h*.7),(60,52+h*.6),(62,30+h*.4),(56,14+h*.3),(48,34+h*.4)]),'#fff4d8',INK,2.2,.3))); g.leaf(M,1,4)
    S=union(*[limb([(i*13,88+26*m-abs(i)*4),(i*17,110+26*m-abs(i)*4),(i*19+5*sin(t*4+i),128+26*m-abs(i)*8)],[8,6,1]) for i in range(-4,5)]); g.f(S,'#e8541c',1,None,0,.35); g.leaf(S,1,2)
    if crown:
        for i in range(-2,3): X=i*36; Y=-98+abs(i)*11; g.push(X,Y,i*.16); g.body(cr([(-13,0),(-15,-20),(0,-36),(15,-20),(13,0),(0,5)]),CONCH,GOLD,2.4,.35); [g.f(circ(a,-15,4.4,5),INK) for a in(-6,6)]; g.f(poly([(-2,-8),(2,-8),(0,-12)]),INK); g.pop()
    g.pop()
def mangas(g,x,y,k=1.,n=12,c='#3a2a6a',t=0.,mouth=1.,arms=True,heads=None,cuts=0,look=0.,smell=0.,claw=0.,age=None):
    """the many-headed one: waist at (x,y); about 700 wide"""
    HC=[c,CINN,MALA,'#c98a2a','#5a6a8a',VIOL,'#8a2a3a',TURQ,'#6a4a2a',LAPIS,'#a84a1e',DMAL]; g.push(x,y,0,k); g.halo(0,-260,640,'#a81e14',.35)
    if arms:
        for s in(-1,1):
            g.push(0,0,0,1,s)
            for j,(ex,ey,hx_,hy) in enumerate(((290,-300,400,-470),(330,-160,470,-250),(300,-20,430,-10))):
                w=9*sin(t*1.4+j+s); P=limb([(120,-190+j*46),(ex,ey+w),(hx_,hy+w*2-60*claw)],[58,46,32]); g.body(P,mix(c,'#050308',.12*j),GOLD,3.4,.5); g.leaf(limb([(ex-24,ey+w-34),(ex+20,ey+w+34)],[8,8]))
                for q in range(4): a=atan2(hy-ey,hx_-ex)-.6+q*.4; X,Y=hx_,hy+w*2-60*claw; g.body(limb([(X+18*cos(a),Y+18*sin(a)),(X+52*cos(a),Y+52*sin(a)),(X+78*cos(a+.3),Y+78*sin(a+.3))],[17,13,9]),c,GOLD,2.4,.4); g.body(limb([(X+76*cos(a+.3),Y+76*sin(a+.3)),(X+98*cos(a+.5),Y+98*sin(a+.5)),(X+112*cos(a+.9),Y+112*sin(a+.9))],[9,6,1]),CONCH,GOLD,2,.4)
            g.pop()
    T=cr([(-150,60),(-190,-90),(-200,-210),(-110,-280),(0,-296),(110,-280),(200,-210),(190,-90),(150,60),(0,90)]); g.body(T,c,GOLD,4,.55,.2,50); 
    for s in(-1,1): g.leaf(curl(s*84,-150,56,s,-1 if s>0 else pi+1,1.5),.9,4); g.leaf(cr([(s*20,-190),(s*90,-214),(s*170,-170)],False),.7,3)
    for i in range(4): g.leaf(cr([(-100+i*8,-60+i*34),(0,-34+i*34),(100-i*8,-60+i*34)],False),.7,3)
    N=[(-140+i*28,-244+abs(i-5)*7) for i in range(11)]
    for i,(a,b) in enumerate(N): 
        g.push(a,b); g.body(circ(0,0,15,17),CONCH,GOLD,2,.35); [g.f(circ(s*5,-2,3.6,4.2),INK) for s in(-1,1)]; g.pop()
    L=[(-262,-420,.62,-.22),(262,-420,.62,.22),(-352,-300,.52,-.35),(352,-300,.52,.35),(-206,-560,.60,-.16),(206,-560,.60,.16),(-72,-634,.60,-.05),(72,-634,.60,.05),(-150,-388,.74,-.12),(150,-388,.74,.12),(0,-520,.76,0),(0,-360,1.12,0)][-n if n<12 else 0:]
    for i,(a,b,z,r) in enumerate(L):
        if i<cuts: g.body(limb([(a*.45,-250),(a*.8,b+30)],[30*z+8,28*z],4,False),c,GOLD,2.4,.5); g.f(circ(a*.8,b+30,28*z,10),'#b01c14'); g.leaf(circ(a*.8,b+30,28*z,10),1,2); continue
        g.body(limb([(a*.45,-240),(a*.9,b+50)],[44*z+8,46*z],4),mix(HC[i],'#050308',.3),GOLD,2.4,.5); wrath(g,a+5*sin(t*2+i),b+5*cos(t*1.7+i),z*.86,HC[(i+0)%12] if i<11 else c,t+i,mouth*(.55+.45*sin(t*2.3+i*2)**2) if i<11 else mouth,r+.04*sin(t*1.8+i),look=look,crown=i>7,smell=smell)
    for i,(a,b,z,r) in enumerate(L[:cuts] if age else []):      # a head that has just been cut off flies away
        q=age(i)
        if q<1.25: s=1 if a>0 else -1; g.layer(1-ss(.75,1.25,q)); wrath(g,a+s*620*q,b-520*q+900*q*q,z*.86,HC[i%12],t+i,1.,r+s*5.2*q,look=look,crown=i>7,smell=smell); g.pop()
    g.pop()
def tiger(g,x,y,k=1.,flip=1,t=0.,mouth=.4,breath=1.,eyeo=1.):
    """as big as a mountain: a crouching body with the head at the right"""
    g.push(x,y,0,k,flip); c='#d8862a'
    # tail of two edges
    q=lambda i:26*sin(t*1.2-i*.8); Tp=[(-560,-120),(-720,-170+q(1)),(-820,-320+q(2)),(-740,-470+q(3)),(-600,-520+q(4))]; T=limb(Tp,[46,42,36,28,2],12); g.body(T,c,GOLD,3,.5); g.ln(Tp,7,IVORY,.9,.8)
    for i in range(12): 
        P=crp(Tp,False,12)[4+i*4]; g.ln([(P[0]-24,P[1]-14),(P[0]+4,P[1]+4),(P[0]+26,P[1]+18)],15,INK,1,0,False)
    B=cr([(-600,0),(-640,-120),(-580,-260),(-440,-330),(-260,-320),(-90,-290),(80,-330),(240,-340),(330,-240),(320,-90),(300,20),(0,30),(-300,30)]); g.body(B,c,GOLD,4,.62,.2,60); g.clip(B); r=rn(8)
    for i in range(26):
        a=-600+i*36; h=r.uniform(120,230); y0=-335+30*abs(sin(i*.7)); g.ln([(a,y0),(a+26*sin(i),y0+h*.5),(a-12+20*cos(i*2.),y0+h)],r.uniform(20,36),INK,1,0,False); g.ln([(a+15,y0+6),(a+15+26*sin(i),y0+h*.45),(a+3+20*cos(i*2.),y0+h*.85)],3,GOLD,.6)
    g.pop()
    for a,b in((-470,0),(170,0)):      # paws
        P=cr([(a-90,-170),(a+40,-190),(a+100,-70),(a+190,-34),(a+212,16),(a+120,40),(a-60,40),(a-120,-40)]); g.body(P,c,GOLD,3.6,.5,.2,30); [g.ln([(a-70+i*30,-150+i*6),(a-30+i*30,-120+i*12),(a-56+i*34,-80+i*14)],16,INK,1,0,False) for i in range(4)]
        for i in range(4): X=a+100+i*30; g.body(limb([(X,12+i*2),(X+16,26),(X+10,48)],[8,6,1]),CONCH,GOLD,2,.3)
    g.push(420,-300,.02*sin(t)); m=mouth
    both(g,lambda s:g.body(cr([(88,-108),(150,-178),(182,-112),(148,-58)]),c,GOLD,3.4,.5)); both(g,lambda s:g.f(cr([(112,-108),(146,-152),(162,-112),(140,-80)]),DCIN))
    F=cr([(0,-168),(90,-150),(158,-90),(182,0),(160,84),(110,140+30*m),(0,176+50*m),(-110,140+30*m),(-160,84),(-182,0),(-158,-90),(-90,-150)]); g.body(F,c,GOLD,4,.45,.25,46); Rf=union(*[limb([(s*(150+6*(i%2)),-20+i*30),(s*(200+14*(i%2)),10+i*34),(s*(226),40+i*38)],[24,18,1]) for s in(-1,1) for i in range(4)]); g.body(Rf,IVORY,GOLD,2.4,.4)
    g.clip(F)
    both(g,lambda s:[g.ln(p,w,INK,1,0,False) for p,w in(([(20,-166),(30,-130),(16,-96)],20),([(60,-150),(80,-112),(56,-84)],20),([(120,-120),(118,-84),(86,-66)],18),([(176,-40),(140,-26),(110,-34)],20),([(184,10),(146,16),(118,6)],20),([(176,60),(140,56),(116,40)],18))]); g.ln([(0,-150),(0,-110),(0,-80)],16,INK,1,0,False); g.pop()
    both(g,lambda s:(g.f(circ(76,36,54,44),IVORY,.0),g.f(circ(70,-24,38,28*eyeo),INK),g.f(circ(70,-24,31,22*eyeo),'#ffcf3a',1,None,0,.65),g.f(circ(66,-22,8,19*eyeo),'#050203'),g.leaf(circ(70,-24,38,28*eyeo),1,3),g.f(cr([(20,-20),(30,-60),(120,-66),(112,-40),(66,-38)]),mix(c,'#000000',.25)) if eyeo>.3 else None,g.ln([(18,-14),(60,-38),(114,-46)],15,INK,1,0,False)))
    h=20+90*m; M=cr([(-92,86),(-40,72),(0,84),(40,72),(92,86),(76,100+h*.7),(0,106+h),(-76,100+h*.7)]); g.f(M,'#3a0608'); g.clip(M); g.f(cr([(-40,110+h*.5),(0,96+h*.5),(40,110+h*.5),(30,120+h),(-30,120+h)]),'#d84838'); g.pop(); g.leaf(M,1,4)
    both(g,lambda s:(g.body(cr([(44,78),(68,82),(60,112+30*m),(50,136+34*m)]),CONCH,GOLD,2.4,.3),g.body(cr([(40,92+h*.8),(62,88+h*.75),(56,64+h*.45),(48,50+h*.35)]),CONCH,GOLD,2.4,.3)))
    g.body(cr([(-96,84),(-70,40),(-24,30),(0,44),(24,30),(70,40),(96,84),(40,82),(0,92),(-40,82)]),IVORY,GOLD,3,.35); g.body(cr([(-30,4),(0,-4),(30,4),(16,30),(0,40),(-16,30)]),ROSE,GOLD,2.6,.4); both(g,lambda s:[g.ln([(40+i*4,56+i*10),(120,40+i*20),(200,30+i*34)],3,IVORY,.9,.6) for i in range(3)])
    g.pop()
    if breath: 
        g.push(462,-232,1.15); flame(g,0,0,.95*breath,t,3,n=5,w=.55); g.pop()
        for i in range(6): u=(t*.4+i/6)%1; g.f(circ(372-240*u,-236-30*sin(i)-260*u,26+90*u),'#8a8698',.42*(1-u),None,16)
    g.pop()
def bird(g,x,y,k=1.,flip=1,kind='raven',t=0.,flap=None,rot=0.,sit=False,scroll=False,eyec=None):
    c,c2,w={'raven':('#15121c','#0a080e',1),'crane':('#efe9dc','#1a1a22',1.25),'parrot':(MALA,CINN,.8),'hawk':('#a86a34','#4a2814',1),'garuda':('#c8501e',LAPIS,1.6),'peacock':(LAPIS,MALA,1)}[kind]; g.push(x,y,rot,k,flip); fl=sin(t*6) if flap is None else flap
    def wing(far):
        if sit: return g.body(cr([(-34,-20),(20,-26),(6,14),(-60,40),(-84,34)]),c,GOLD,2,.5)
        n=10; WP=[]
        for i in range(n): u=i/(n-1); a=-pi/2-.75*fl-.25-(u-.5)*1.05-(.25 if far else 0); L=(150-46*u)*w; b0=(8-46*u,-14); g.body(limb([b0,(b0[0]+L*.55*cos(a),b0[1]+L*.55*sin(a)),(b0[0]+L*.88*cos(a-.08),b0[1]+L*.88*sin(a-.08)),(b0[0]+L*cos(a-.12),b0[1]+L*sin(a-.12))],[9,13*w**.5,10*w**.5,2]),(c if u<.7 or kind!='crane' else c2) if not far else mix(c,'#050308',.45),GOLD,1.8,.55)
        wq=lerp(-.6,1,ss(-.75,.15,fl))
        if not far: g.body(cr([(18,-20),(-10,-22+-40*0),(-50,-16),(-30,-46*wq-10),(6,-52*wq-8)]),c,GOLD,1.8,.4)
    if not sit: wing(True)
    if kind=='crane': [g.ln([(-50,6),(-110,12+i*3),(-160,18+i*4)],3.4,c2,1,0,False) for i in(0,1)]; g.body(limb([(36,-10),(80,-26),(112,-46),(140,-46)],[11,7,6,6]),c,GOLD,2); g.f(circ(142,-49,7),CINN); g.leaf(poly([(146,-51),(186,-44),(146,-42)])); g.f(circ(145,-48,2),INK)
    T=[limb([(-46,2),(-90,8+i*8),(-132-20*(kind in('garuda','peacock')),4+i*16)],[9,9,4]) for i in range(-1,3)]; g.body(union(*T),c2 if kind!='raven' else c,GOLD,2,.5)
    g.body(cr([(-62,4),(-30,-22),(20,-26),(48,-10),(44,12),(10,26),(-34,20)]),c,GOLD,2.2,.5)
    if kind!='crane':
        g.body(circ(54,-22,19),c if kind!='parrot' else CINN,GOLD,2.2,.4); bc='#3a3844' if kind=='raven' else ORP; big=1.5 if kind=='raven' else 1.; g.body(cr([(66,-32),(84*big**.5,-28),(98*big**.5+(-6 if kind!='raven' else 0),-10),(78,-16),(66,-12)]),bc,GOLD,2,.4); g.f(circ(58,-26,4.4),eyec or ('#ff5a1a' if kind=='raven' else '#ffe27a'),1,None,0,.6 if kind=='raven' else 0); g.f(circ(59,-26,2),INK)
        if kind=='garuda': [g.leaf(limb([(48,-38),(40-6*i,-58),(30-12*i,-72+4*i)],[4,3,1])) for i in range(3)]; both(g,lambda s:None)
    if kind!='crane' : [g.ln([(a,18),(a+4,34),(a+14,38)],4,ORP,1,0,False) for a in(-6,8)]
    if not sit: wing(False)
    else: wing(False)
    if scroll: g.body(limb([(80,-6),(104,4)],[7,7],2),IVORY,GOLD,2,.2); g.leaf(limb([(90,-9),(94,8)],[3,3],2))
    g.pop()
def elephant(g,x,y,k=1.,flip=1,c=ORP,t=0.):
    g.push(x,y,0,k,flip); s=.16*sin(t*2); d=mix(c,'#050308',.4)
    for a,b in((-60,-s),(50,s)): g.body(limb([(a+14,-90),(a+14+b*90,-4)],[24,19]),d,GOLD,2)
    B=cr([(-112,-120),(-70,-172),(0,-184),(66,-170),(96,-120),(80,-66),(0,-52),(-86,-60)]); L=[limb([(a,-90),(a+b*90,-2)],[27,21]) for a,b in((-74,s),(58,-s))]; H_=cr([(60,-150),(96,-192),(142,-176),(154,-126),(128,-90),(84,-96)]); Tr=limb([(140,-120),(172,-80),(170,-30),(196,-14+8*sin(t*2))],[22,15,10,6]); g.body(union(B,H_,Tr,*L),c,GOLD,2.8,.5,.25,20); g.body(cr([(76,-160),(46,-176),(24,-140),(44,-92),(82,-104)]),mix(c,PINK,.25),GOLD,2.4,.45); g.body(limb([(138,-104),(166,-92),(188,-104)],[7,6,1]),CONCH,GOLD,2); g.f(circ(118,-142,4.5),INK); g.ln([(-110,-120),(-128,-90),(-122,-60)],5,d,1,0,False)
    P=cr([(-52,-184),(40,-186),(50,-110),(0,-92),(-60,-106)]); g.body(P,CINN,GOLD,2.8,.4); g.pat(P,'flower',.6,.9); [g.leaf(circ(a,-98+abs(a)*.1,4)) for a in(-44,-22,0,22,40)]; lotus(g,-6,-190,.5,PINK,7); g.pop()
def bull(g,x,y,k=1.,flip=1,c='#1c1822',t=0.,charge=1.,star=True,horn=1.,eyec='#ff4a1a'):
    g.push(x,y,0,k,flip); g.push(0,-52); s=.3*sin(t*5)*charge; d=mix(c,'#050308',.5); 
    for a,b in((-104,-s),(66,s)): g.body(limb([(a+20,-100),(a+20+b*60,-40),(a+20+b*110,44)],[30,16,12]),d,GOLD,2)
    B=cr([(-168,-130),(-120,-186),(-30,-190),(40,-236),(104,-240),(140,-190),(130,-110),(60,-66),(-80,-74),(-160,-80)]); L=[limb([(a,-100),(a+b*60,-40),(a+b*120,48)],[36,18,13]) for a,b in((-122,s),(78,-s))]; H_=cr([(104,-206),(150,-210),(186,-176),(212,-126),(204,-98),(176,-94),(140,-116),(106,-140)]); g.body(union(B,H_,*L),c,GOLD,3,.5,.3,24)
    q=lambda i:14*sin(t*3-i); g.ln([(-164,-130),(-196,-90+q(1)),(-190,-30+q(2))],9,c,1,0,False); g.f(cr([(-196,-40+q(2)),(-178,-30+q(2)),(-186,6+q(2)),(-204,-6+q(2))]),INK); [g.leaf(curl(a,b,r,dd,a0,1.4),.8,2.4) for a,b,r,dd,a0 in((-110,-134,30,1,0),(70,-170,34,-1,2),(-20,-150,20,1,1))]
    for i,(a,b) in enumerate(((140,-204),(158,-200))): g.body(limb([(a,b),(a+(14 if i else -4)*1.,b-50*horn),(a+60*horn,b-110*horn),(a+34*horn,b-170*horn)],[14,12,8,1]),CONCH if i else '#a8a294',GOLD,2.4,.4)
    g.f(circ(168,-162,7),eyec,1,None,0,.8); g.f(circ(169,-162,3),INK); g.f(circ(200,-112,4.5),INK); g.leaf(circ(202,-100,9),1,3)
    if star: g.leaf(poly([(178+15*cos(a)*(1 if i%2 else .45),-186+15*sin(a)*(1 if i%2 else .45)) for i,a in enumerate(np.arange(10)*pi/5)]),1,0,IVORY,1,glow=.5)
    g.pop(); g.pop()
def deer(g,x,y,k=1.,flip=1,c=ORP,t=0.,horns=True,run=0.): 
    g.push(x,y,0,k,flip); d=mix(c,'#050308',.45); s=.5*run*sin(t*6)
    for a,b in((-52,-s),(44,s)): g.body(limb([(a+8,-96),(a+8+b*30,-50),(a+8+b*80,-2)],[13,6,4.5]),d,GOLD,1.6)
    B=cr([(-72,-104),(-40,-126),(10,-120),(50,-134),(64,-108),(48,-80),(0,-76),(-56,-74)]); N=limb([(46,-116),(66,-158),(78,-188)],[19,12,10]); H_=cr([(66,-196),(88,-204),(116,-184),(116,-174),(90,-172),(70,-178)]); L=[limb([(a,-94),(a+b*30,-48),(a+b*80,0)],[16,7,5]) for a,b in((-58,s),(42,-s))]; g.body(union(B,N,H_,*L),c,GOLD,2.4,.5,.25,14); g.body(cr([(68,-196),(48,-212),(62,-184)]),c,GOLD,1.8); g.f(circ(90,-190,3),INK); [g.f(circ(a,b,3.4),IVORY) for a,b in((-50,-110),(-30,-116),(-12,-106),(-36,-98),(10,-108),(26,-114),(-56,-96))]
    if horns: 
        for o in(0,10): [g.leaf(brush(p,5,1,.1)) for p in([(74+o,-200),(64+o,-244),(92+o,-286)],[(67+o,-236),(44+o,-256),(38+o,-282)],[(74+o,-256),(100+o,-262),(112+o,-284)],[(82+o,-270),(70+o,-290),(74+o,-308)])]
    g.pop()
def snake(g,pts,c=MALA,w=15,t=0.,tongue=True):
    p=[(a+4*sin(t*2+i),b+5*sin(t*1.6+i*1.3)) for i,(a,b) in enumerate(pts)]; P=limb(p,[2,w*.8,w,w,w*.8,w*.75],12); g.body(P,c,GOLD,2.2,.5,.2,8); g.pat(P,'scale',.42,.8); a=atan2(p[-1][1]-p[-2][1],p[-1][0]-p[-2][0]); g.push(p[-1][0],p[-1][1],a); g.body(cr([(-w,-w*.8),(w*.6,-w*1.05),(w*2,-w*.3),(w*2,w*.3),(w*.6,w*1.05),(-w,w*.8)]),c,GOLD,2.2,.4); [g.f(circ(w*.7,s*w*.55,w*.22),'#ffd23a',1,None,0,.4) for s in(-1,1)]
    if tongue: g.ln([(w*2,0),(w*2.8,3*sin(t*9)),(w*3.6,6)],3,CINN,1,0,False); g.ln([(w*2.7,2),(w*3.6,-6)],2.6,CINN,1,0,False)
    g.pop()
def spider(g,x,y,k=1.,t=0.,c=GOLD):
    g.push(x,y,0,k)
    for s in(-1,1):
        for i in range(4): a=-.9+i*.55; w=6*sin(t*6+i*1.7+s); g.leaf(limb([(s*18,-4),(s*(70*cos(a)+16),70*sin(a)-34+w),(s*(116*cos(a*.8)+18),116*sin(a)*.8+20+w*.4)],[6,5,1.5]))
    g.leaf(circ(0,22,36,40)); g.leaf(circ(0,-20,20,18)); g.ln([(-26,14),(0,24),(26,14)],5,DGOLD,1,0,False); g.ln([(-28,30),(0,42),(28,30)],5,DGOLD,1,0,False); g.f(circ(0,22,9),CINN); g.leaf(circ(0,22,9),1,3); [g.f(circ(a,-26,4),CINN,1,None,0,.6) for a in(-8,8)]; g.pop()
def donkey(g,x,y,k=1.,flip=1,t=0.,load=False,chain=False,ph=0.,gait='stand',tear=0.):
    horse(g,x,y,k,flip,('#2c2833','#121018'),ph,gait,.42,.18,0,False,t=t,tear=tear,eye_='sad'); g.push(x,y,0,k,flip); g.push(84,-239,.42); g.push(56,-122,.8)
    for a in(0,1): g.body(cr([(-8+a*12,-10),(-34+a*14,-54),(-26+a*16,-92),(-6+a*12,-58),(8+a*8,-14)]),'#2c2833' if a else '#1a1720',GOLD,2.2,.4)
    g.f(circ(96,3,13,12),'#b8b0a8',.85); g.pop(); g.pop()
    if load:
        for i,(a,b,w,h,c) in enumerate(((-74,-300,64,52,UMB),(-14,-316,74,64,'#7a5a34'),(44,-296,52,46,DCIN),(-40,-352,60,44,SMOKE),(14,-364,50,40,'#8a6a3a'))): P=cr([(a-w*.5,b+h*.5),(a-w*.45,b-h*.3),(a,b-h*.6),(a+w*.45,b-h*.3),(a+w*.5,b+h*.5)]); g.body(P,c,GOLD,2.2,.5); g.ln([(a-w*.4,b),(a,b+4),(a+w*.4,b)],4,'#1a1014',1,0,False)
    if chain: 
        for j in range(3): 
            Q=crp([(-60+j*50,-270),(-30+j*50,-190),(-54+j*50,-140)],False,7)
            for i in range(0,len(Q)-1,2): a=atan2(Q[i+1][1]-Q[i][1],Q[i+1][0]-Q[i][0]); g.push(Q[i][0],Q[i][1],a); g.leaf(circ(0,0,11,6 if i%4 else 3),1,3.6,SILV,1); g.pop()
    g.pop()
def palace(g,x,y,k=1.,n=3,c=CINN,roof=LAPIS,glow=.5,a=1.):
    g.push(x,y,0,k); 
    for i in range(n):
        w=230-i*56; yb=-i*130; g.body(rect(-w*.8,yb-96,w*.8,yb),c,GOLD,2.6,.5); m=7-i*2
        for j in range(m): X=(j-(m-1)/2)*w*1.5/m; g.f(rect(X-w*.07,yb-70,X+w*.07,yb-8,4),'#ffc45a',.95,None,0,glow); g.leaf(rect(X-w*.07,yb-70,X+w*.07,yb-8,4),1,2)
        R=cr([(-w*1.22,yb-104),(-w*1.0,yb-108),(-w*.72,yb-132),(-w*.55,yb-158),(w*.55,yb-158),(w*.72,yb-132),(w*1.0,yb-108),(w*1.22,yb-104),(w*1.02,yb-86),(0,yb-90),(-w*1.02,yb-86)]); g.body(R,roof,GOLD,2.8,.45); g.pat(R,'scale',.7,.8); [g.leaf(circ(s*w*1.22,yb-112,7)) for s in(-1,1)]
    y0=-n*130; g.leaf(cr([(-26,y0-26),(0,y0-70),(26,y0-26),(0,y0-18)])); g.leaf(limb([(0,y0-60),(0,y0-104)],[4,1])); g.pop()
