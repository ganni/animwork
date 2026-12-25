from lib import *
def ik(s,t,a,b,bend=1):
    dx,dy=t[0]-s[0],t[1]-s[1]; d=min(max(hypot(dx,dy),abs(a-b)+1),a+b-.5); q=atan2(dy,dx); c=(a*a+d*d-b*b)/(2*a*d); an=q+bend*np.arccos(max(-1,min(1,c))); return (s[0]+a*cos(an),s[1]+a*sin(an))
def hand(g,x,y,ang,sk=SKIN,kind='open',k=1.):
    g.push(x,y,ang,k)
    if kind=='fist': g.body(cr([(-3,-8),(8,-9),(14,-4),(14,5),(7,9),(-3,8)]),sk,INK,1.6,.22,.2,0); [g.ln([(9,q),(15,q+.5)],1.3,'#6a2c18',1,0,False) for q in(-4,0,4)]
    elif kind=='point': g.body(union(cr([(-3,-7),(8,-7),(11,0),(8,8),(-3,7)]),limb([(6,-4),(26,-5)],[3.2,2.2])),sk,INK,1.5,.22,.2,0)
    else: g.body(union(cr([(-3,-7),(9,-8),(12,0),(9,7),(-3,7)]),limb([(8,-5),(18,-8),(26,-8)],[3,2.7,1.8]),limb([(9,-1),(20,-2),(29,-1)],[3,2.7,1.8]),limb([(8,3),(18,4),(26,6)],[3,2.6,1.8]),limb([(1,-6),(7,-15),(11,-18)],[3,2.6,1.8])),sk,INK,1.4,.22,.2,0)
    g.pop()
def arm(g,S,T,c,pat=None,sk=SKIN,bend=1,w=(15,13.5,12,15),cuff=GOLD,h='fist',ang=None,armr=False,L=(50,46),bare=False):
    E=ik(S,T,*L,bend); a=atan2(T[1]-E[1],T[0]-E[0]); hand(g,T[0]+3*cos(a),T[1]+3*sin(a),a if ang is None else ang,sk,h); T2=(T[0]-2*cos(a),T[1]-2*sin(a)); P=limb([S,E,T2],w,10)
    g.body(P,c,GOLD,2.2,.5,.15,9)
    if pat: g.pat(P,pat,.42,.65)
    B=limb([(T[0]-13*cos(a),T[1]-13*sin(a)),T2],[w[3]*.96,w[3]*1.05],2,False)
    if armr: g.body(limb([((E[0]+T[0])/2,(E[1]+T[1])/2),T2],[13,14],2,False),'#8d8f96',GOLD,2,.5)
    else: g.body(B,cuff if cuff!=GOLD else DGOLD,GOLD,2,.4)
def scarf(g,pts,c,w=12,edge=GOLD): P=limb(pts,[w*.4,w,w*.9,w*.7,1],8); g.body(P,c,edge,1.8,.45,.2,7)
def scarves(g,x,y,k=1.,c=CORAL,t=0.,flip=1,wind=1.,L=1.):     # the heavenly shawl
    for s_,a in((-1,0),(1,2.)):
        q=lambda i:12*sin(t*2.2-i*.9+a); m=1. if s_<0 else .86; P=[(x+s_*16*k,y+6),(x+s_*40*k,y-20*k+q(0)*.4),(x+s_*66*L*m*k,y-14*k+q(0)*.6),(x+s_*76*L*m*k-10*wind*k,y+26*k+q(1)*.7),(x+s_*62*L*m*k-20*wind*k,y+72*k+q(2)*.8),(x+s_*80*L*k-44*wind*k,y+116*k+q(2)),(x+s_*128*L*m*k-60*wind*k,y+136*k+q(3)),(x+s_*150*L*m*k-92*wind*k,y+186*k+q(3)*1.3)]; scarf(g,P,c,8.5*k); g.ln(P,1.4,GOLD,.6)
HEADK=.235
# build of each person: height, shoulders, belly, arm thickness, stoop, head sunk into the shoulders
BUILD=dict(geser=(1.03,1.16,1.02,1.12,0,0),tsas=(1.08,.98,.90,.94,0,-3),shuumar=(1.02,1.40,1.55,1.32,0,9),nanchun=(.95,.88,.86,.86,0,-2),butach=(.97,1.05,.88,1.0,.03,0),tsoton=(1.02,.78,.84,.80,.13,0),
 senlong=(.98,.92,1.05,.95,.07,3),mom=(.92,1.04,1.22,1.05,0,2),momold=(.86,1.0,1.18,.98,.10,5),rogmo=(1.0,.94,.92,.92,0,-3),arlan=(1.05,.95,.94,.92,0,-5),aju=(1.04,1.16,.98,1.08,0,0),gune=(.94,.94,1.06,1.0,0,1),dagina=(1.0,.92,.90,.90,0,-4),
 khurmast=(1.06,1.18,1.15,1.12,0,2),gonma=(.96,1.10,1.55,1.16,.03,6),white=(.96,1.24,1.85,1.25,0,10),lama=(1.04,1.0,1.18,1.0,0,0),cave=(1.06,1.12,1.1,1.1,0,4),folk0=(1.0,1.0,1.0,1.0,0,0),folk1=(1.06,.88,.88,.88,.03,0),folk2=(.94,1.18,1.45,1.15,0,6),folkf0=(.95,1.0,1.14,1.0,0,1),folkf1=(1.03,.92,.90,.9,0,-3))
def pauldron(g,S,E,k=1.,c=CINN):       # lamellar shoulder guard: three laced rows down the upper arm
    a=atan2(E[1]-S[1],E[0]-S[0])-pi/2; g.push(S[0],S[1],a,k)
    for i in(3,2,1,0):
        y=-14+i*12; w=15.5+i*1.9+(2 if i else 0); P=cr([(-w+4,y+1),(0,y-(5 if i==0 else 0)),(w-4,y+1),(w,y+12),(0,y+17),(-w,y+12)]); g.body(P,mix('#3a3640',c,.0 if i else .55),GOLD,2,.5,.3,6)
        [g.ln([(x*.96,y+3),(x*1.04,y+12)],1.7,c if i%2 else '#d8c48a',.9) for x in((-12,-7,-2,3,8,13) if i else (-8,-3,2,7))]
    g.pop()
def head(g,x,y,k,d,flip=1,rot=0.,t=0.):
    d={a_:b_ for a_,b_ in dict(d).items() if a_ not in('cut','vest','fur','mail')}; hat=d.pop('hat',None); hc=d.pop('hc',CINN); face(g,x,y,k,flip,rot,t=t,**d); 
    if hat: headgear(g,x,y,k,hat,flip,rot,hc,t,d.get('hair',INK))
# how each person stands when the hands have nothing to do: near hand, far hand (belt, hip, clasped, hanging, on the belly)
POSES=dict(belt=((13,-117),(-45,-103)),hip=((44,-101),(-31,-124)),akimbo=((25,-122),(-31,-122)),clasp=((3,-121),(11,-119)),hang=((43,-101),(-43,-103)),rub=((30,-142),(37,-137)),belly=((8,-128),(-46,-104)),chest=((4,-158),(-44,-104)))
STAND=dict(geser='belt',tsas='hip',shuumar='akimbo',nanchun='hip',butach='akimbo',tsoton='rub',senlong='clasp',mom='clasp',momold='clasp',rogmo='clasp',arlan='clasp',aju='hip',gune='clasp',dagina='clasp',khurmast='belt',gonma='belly',white='belly',lama='clasp',cave='belly',zhur='hang',folk0='belt',folk1='hang',folk2='belly',folkf0='clasp',folkf1='hang')
def reach(S,T,bend,L=(50,46)):       # an arm held close to the body is seen foreshortened, so the elbow does not cross the chest
    d=hypot(T[0]-S[0],T[1]-S[1]); q=min(1.,max(.70,d/80)) if bend>0 else 1.; return (L[0]*q,L[1]*q)
def man(g,x,y,k=1.,flip=1,c=LAPIS,pat='cloud',sash=CORAL,lining=IVORY,hd={},R=None,Lh=None,rh='fist',lh='fist',lean=0.,pose='stand',cape=None,arm_=False,t=0.,hrot=0.,held=None,heldl=None,bendR=1,bendL=1,shawl=None,sway=0.,hk=1.,fat=1.,front=None,rang=None,lang=None,a=1.):
    """ground at (x,y), 300 tall. R is the near hand (toward the viewer, drawn on top); L the far one."""
    g.push(x,y,0,k,flip); hd=dict(hd); cut=hd.pop('cut',None) or {'boqta':'court','cnlady':'cross','mian':'cross'}.get(hd.get('hat'),'deel'); tall,shw,ft_,aw_,stoop,sunk=BUILD.get(hd.get('fc'),(1,1,1,1,0,0)); fat=fat*ft_; lean=lean+(stoop if pose!='run' else 0); vest=hd.pop('vest',None); arm_=hd.pop('mail',False) or arm_; furc=hd.pop('fur',None); aw={'court':(15,16,21,17),'cross':(15,18,27,22)}.get(cut,(15,13.5,12,15)); fem=hd.get('fem',False); g.push(0,0,0,tall); aw=tuple(q*aw_ for q in aw); sw=8*sin(t*1.5)+sway; sk=hd.get('sk',SKIN); hip=-140 if pose!='sit' else -92; dy=0 if pose!='sit' else 58; 
    if pose=='kneel': dy=66; hip=-84
    PR,PL=POSES[STAND.get(hd.get('fc'),'belt')]
    if R is None: R=PR if Lh is None or PR[0]>12 else POSES['belt'][0]
    if Lh is None: Lh=PL if R==PR else (-45,-103)
    R=(R[0]*max(1,(1+shw)/2) if R[0]>12 else R[0],R[1]); Lh=(Lh[0]-20*(shw-1)-(fat-1)*16 if Lh[0]<0 else Lh[0],Lh[1])
    if fat>1.4 and not held and -135<R[1]: R=(R[0]+14,R[1])
    R=(R[0]*(.5+.5*max(shw,fat*.9)) if R[0]>12 else R[0],R[1]); Lh=(Lh[0]*max(shw,1+(fat-1)*.7) if Lh[0]<0 else Lh[0],Lh[1])
    R=(R[0],R[1]+dy); Lh=(Lh[0],Lh[1]+dy); sh=-222+dy; rot=lean
    def up(p): q=(p[0],p[1]-hip); return (q[0]*cos(rot)-q[1]*sin(rot),hip+q[0]*sin(rot)+q[1]*cos(rot))
    if shawl: scarves(g,up((0,sh))[0],up((0,sh))[1]+10,1.,shawl,t)
    if cape: 
        u=up((-10,sh)); q=lambda i:10*sin(t*2.4-i)*1.; P=cr([(u[0]-24,u[1]-4),(u[0]+18,u[1]-2),(10,hip+40),(-20+sw,-20),(-70+sw+q(1),-8),(-104+sw+q(2),-30),(-70+q(0),hip+10)]); g.body(P,cape,GOLD,2.6,.6,.12,18); g.pat(P,'lat',.7,.35); [g.ln([(u[0]-10+i*8,u[1]+20),(-30-i*8,hip+20),(-34-i*20+sw,-24)],2,GOLD,.5) for i in range(3)]
    # far arm
    SL=up(((-20 if not fem else -17)*shw,sh+12)); SR=up(((22 if not fem else 18)*shw,sh+13)); hl=up(Lh) if rot else Lh; hr=up(R) if rot else R
    if heldl: heldl(g,*hl)
    bl=1 if (hl[0]<SL[0] and hl[1]>SL[1]+30) else bendL*-1 if hl[0]<SL[0] else bendL; Ll=(50,46) if hl[0]<SL[0] else reach(SL,hl,1); arm(g,SL,hl,mix(c,'#050308',.22),pat,sk,bl,L=Ll,w=aw,h=lh,armr=arm_,ang=lang)
    if arm_: pauldron(g,SL,ik(SL,hl,*Ll,bl),.98*aw_,mix(CINN,'#050308',.3))
    boot=lambda bx,by,s=1:g.body(cr([(bx-13,by-38),(bx+11,by-38),(bx+13,by-14),(bx+32*s,by-9),(bx+39*s,by-15),(bx+36*s,by),(bx-13,by+1)]),'#3a1c16',GOLD,2.2,.5)
    if pose=='stand':
        boot(-20,0); boot(16,4)
        S=cr([(-27,hip-6),(27,hip-6),(38,hip+40),(47+sw*.5,-50),(54+sw,-16),(20+sw,-9),(-14+sw,-12),(-52+sw,-15),(-46+sw*.4,-56),(-36,hip+40)]) if not fem else cr([(-22,hip-4),(22,hip-4),(38,hip+44),(54+sw*.6,-46),(66+sw,-4),(20+sw,4),(-22+sw,3),(-64+sw,-3),(-52+sw*.4,-50),(-36,hip+42)])
        folds=[[(-14+i*13,hip+6),(-18+i*17,hip+60),(-22+i*20+sw*.8,-22)] for i in range(4)]
    elif pose=='run':
        for a_,b_,s in((-.75,-.2,.0),(.85,.5,1)): kx,ky=60*sin(a_)*1.,hip+10+62*cos(a_); fx,fy=kx+62*sin(a_*.2-.6*(1-s)),ky+62*cos(a_*.2-.6*(1-s)); g.body(limb([(0,hip+6),(kx,ky),(fx,fy)],[20,16,12]),mix(c,'#050308',.4),GOLD,2); boot(fx,fy+16)
        S=cr([(-26,hip-6),(27,hip-6),(56,hip+36),(74+sw,-62),(30,-44),(-10,-56),(-66+sw,-40),(-84+sw,-66),(-44,hip+30)]); folds=[[(-14+i*13,hip+6),(-30+i*24,hip+40),(-50+i*36+sw*.8,-58)] for i in range(4)]
    elif pose=='kneel':
        S=cr([(-26,hip-6),(27,hip-6),(56,hip+22),(92,-26),(96,-4),(40,2),(-40,2),(-92,0),(-96,-22),(-52,hip+34)]); folds=[[(-10+i*12,hip+6),(-10+i*22,hip+40),(-40+i*36,-10)] for i in range(4)]; boot(-84,2,-1)
    else:
        S=cr([(-26,hip-6),(27,hip-6),(56,hip+30),(100,-34),(116,-12),(88,3),(0,6),(-88,3),(-116,-12),(-100,-34),(-56,hip+30)]); folds=[[(0,hip+34),(s*40,-20),(s*92,-16)] for s in(-1,1)]+[[(s*12,hip+4),(s*32,hip+34),(s*70,-30)] for s in(-1,1)]
    wx=1+(fat-1)*.62; mS=skia.Matrix(); mS.setScale(wx,1); S.transform(mS); folds=[[(a_*wx,b_) for a_,b_ in q] for q in folds]
    g.body(S,c,GOLD,2.6,.55,.12,18); 
    if pat: g.pat(S,pat,.62,.75)
    for q in folds: g.ln(q,2.4,GOLD,.55); g.ln([(a_+3,b_) for a_,b_ in q],5,mix(c,'#000000',.7),.5,0,False)
    if pose=='stand':
        g.clip(S); hemP=[(-60+sw,-24 if not fem else -12),(20+sw,-17 if not fem else -5),(70+sw,-24 if not fem else -12)]; g.f(brush([(a_,b_-15) for a_,b_ in hemP],15,1,1),mix(c,sash,.6)) if cut in('court','cross') else None; g.leaf(brush(hemP,7,1,1),.9); (g.ln([(14,hip),(22,hip+60),(26+sw*.8,-20)],10,mix(c,sash,.8),1,0,False),g.ln([(9,hip),(17,hip+60),(20+sw*.8,-20)],2.4)) if cut!='court' else None; g.pop()
        if vest:
            for s_ in(-1,1): V=cr([(s_*7,hip-10),(s_*(23 if fem else 28),hip-8),(s_*39+sw*.2,hip+46),(s_*55+sw*.7,-44),(s_*24+sw*.8,-36),(s_*13,hip+50)]); g.body(V,vest,GOLD,2.8,.55); g.pat(V,'lat',.55,.6)
    if arm_ and pose!='sit':
        for s,q in((-1,-14),(1,16)): P=cr([(q-19,hip-2),(q+19,hip-2),(q+25+s*5,hip+62),(q+s*8,hip+72),(q-24+s*5,hip+62)]); g.body(P,'#2a2a34',GOLD,2.4,.5,.2,10); g.pat(P,'scale',.62,.9,'#d8c48a',.3)
    T=cr([up(p) for p in((-23*fat,hip+2),(-28*fat,hip-18),(-32*max(shw,1+(fat-1)*.8),sh+52),(-34*max(shw,1+(fat-1)*.42),sh+28),(-26*shw,sh+4),(-8,sh-5),(10,sh-5),(28*shw,sh+4),(35*max(shw,1+(fat-1)*.42),sh+29),(34*max(shw,1+(fat-1)*.9),sh+53),(30*fat,hip-18),(25*fat,hip+2))]) if not fem else cr([up(p) for p in((-19*fat,hip+2),(-20*fat,hip-26),(-28*max(shw,fat*.94),sh+30),(-22*shw,sh+6),(-6,sh-5),(9,sh-5),(24*shw,sh+6),(30*max(shw,fat*.94),sh+31),(22*fat,hip-26),(20*fat,hip+2))])
    # neck shadow and coat
    g.body(T,c if not arm_ else '#2a2a34',GOLD,2.6,.45,.14,14); g.pat(T,pat if not arm_ else 'scale',.55 if not arm_ else .62,.8 if not arm_ else .95,GOLD if not arm_ else '#d8c48a',0 if not arm_ else .3) if pat or arm_ else None
    if not arm_ and cut!='cross': g.f(poly([up(p) for p in((-9,sh-6),(12,sh-6),(8,sh+22))]),lining); m_=-1 if flip>0 else 1; g.ln([up((-9*m_+1,sh-5)),up((2*m_,sh+18)),up((25*m_,sh+44)),up((27*m_,hip-6))],6,mix(lining,GOLD,.3),1,0,False); g.ln([up((-9*m_+1,sh-5)),up((2*m_,sh+20)),up((23*m_,sh+46)),up((24*m_,hip-6))],2.4)   # the flap closes on the wearer's right
    if not arm_ and cut=='cross': g.f(poly([up(p) for p in((-14,sh-6),(17,sh-6),(4,sh+40))]),lining); [g.ln([up(p) for p in q],8,sash,1,0,False) or g.ln([up(p) for p in q],2,GOLD) for q in([(17,sh-6),(4,sh+34),(-16,sh+62)],[(-12,sh-6),(4,sh+34),(22,sh+62)])]
    if vest and not arm_: [(lambda V:(g.body(V,vest,GOLD,2.6,.5),g.pat(V,'lat',.5,.6)))(cr([up(p) for p in((s_*9+2,sh-4),(s_*25+2,sh+4),(s_*28+2,sh+26),(s_*21,hip-24),(s_*20,hip+2),(s_*5,hip+2),(s_*5+1,sh+40))])) for s_ in(-1,1)]
    if furc: FC=limb([up((-17,sh+1)),up((-2,sh+15)),up((8,sh+18)),up((25,sh+3))],[7,9,9,7],6); g.body(FC,furc,INK,2,.35,.3,6); [g.ln([up((-14+i*5.5,sh+1+9*sin(i*.45))),up((-15+i*5.5,sh+10+9*sin(i*.45)))],1.8,mix(furc,'#000000',.45),.8,0,False) for i in range(8)]
    if arm_: m=up((2,sh+46)); g.leaf(circ(*m,13)); g.rad(circ(*m,9.5),'#ffffff','#8d98a8',m[0]-3,m[1]-4,12); 
    q0,q1=up((-26*fat,hip)),up((26*fat,hip)); B=limb([q0,((q0[0]+q1[0])/2,(q0[1]+q1[1])/2+5),q1],[8,9,8],6,False); (g.body(B,sash,GOLD,2.2,.4),g.leaf(circ(q1[0]-12,q1[1]+2,6))) if cut!='court' else None
    if pose in('stand','run') and cut!='court' and not fem: g.ln([(q0[0]+10,hip+8),(q0[0]+6,hip+36),(q0[0]+12+sw*.4,hip+64)],9,sash,1,0,False)
    ELB=lambda S0,T0,b:ik(S0,T0,50,46,b)
    hp=up((5,sh-27-(4 if fem else 0)+sunk)); head(g,hp[0],hp[1],HEADK*hk/tall**.6,hd,1,rot*.6+hrot,t)
    if held: held(g,*hr)
    br=bendR if hr[0]>SR[0] else -bendR; Lr=reach(SR,hr,br); arm(g,SR,hr,c,pat,sk,br,L=Lr,w=aw,h=rh,armr=arm_,ang=rang)
    if arm_: pauldron(g,SR,ik(SR,hr,*Lr,br),1.06*aw_)
    if front: front(g,*hr)
    g.pop(); g.pop()
# ================================================================= arms and tools
def sword(ang=-1.,L=120,c='#dfe3ea'):
    def f(g,x,y): g.push(x,y,ang); P=cr([(16,-4),(L*.6,-7),(L,-16),(L*.62,4),(16,5)]); g.leaf(P,1,0,SILV,1); g.ln([(18,1),(L*.6,-1),(L-4,-14)],1.6,'#5a6070',1,0,False); g.body(limb([(-12,0),(14,0)],[4,4]),CINN,GOLD,2,.4); g.leaf(limb([(14,-10),(14,10)],[3.4,3.4])); g.leaf(circ(-15,0,5)); g.pop()
    return f
def spear(ang=-1.3,L=190,back_=90,c=CINN):
    def f(g,x,y): g.push(x,y,ang); g.body(limb([(-back_,0),(L,0)],[3.4,3.4],2),UMB,GOLD,1.6,.4); g.leaf(poly([(L,-8),(L+34,0),(L,8),(L-6,0)]),1,0,SILV,1); g.f(cr([(L-4,-4),(L-20,-13),(L-30,2),(L-18,14),(L-4,4)]),c); g.leaf(cr([(L-4,-4),(L-20,-13),(L-30,2),(L-18,14),(L-4,4)]),1,1.6); g.pop()
    return f
def bow(ang=0.,k=1.,draw=0.,arrow=True):
    def f(g,x,y):
        g.push(x,y,ang,k); q=22*draw; P=[(-26-q,-78+8*draw),(-6-q*.4,-62),(8,-34),(0,0),(8,34),(-6-q*.4,62),(-26-q,78-8*draw)]; g.body(limb(P,[2.5,5,6.5,6,6.5,5,2.5]),'#5a2418',GOLD,2.2,.4); g.ln([P[0],(-26-q-46*draw,0),P[-1]],1.8,IVORY,1,0,False) if draw else g.ln([P[0],P[-1]],1.8,IVORY,1,0,False)
        if arrow: arrowg(g,-26-q-46*draw,0,0,96+30*draw)
        g.pop()
    f.bow=True
    return f
def arrowg(g,x,y,ang,L=110,k=1.,glow=0.): g.push(x,y,ang,k); g.leaf(limb([(0,0),(L,0)],[1.8,1.8],2),1,0,IVORY,.6); g.leaf(poly([(L-2,-6),(L+17,0),(L-2,6)]),1,0,SILV,1); [g.f(cr([(4,0),(-4,s*8),(18,s*8),(30,0)]),CONCH if s<0 else CINN) for s in(-1,1)]; g.leaf(cr([(4,0),(-4,-8),(18,-8),(30,0)]),1,1.4); g.f(circ(1,0,3),TURQ); g.pop()
def staff(ang=-1.5,L=130): return lambda g,x,y:(g.push(x,y,ang),g.body(limb([(-150,0),(L,0)],[4,4],2),UMB,GOLD,1.8,.4),g.pop())
def bowl(c=GOLD,black=True):
    def f(g,x,y): 
        g.push(x+6,y-10); P=cr([(-24,-8),(24,-8),(16,12),(0,17),(-16,12)]); g.leaf(P); g.f(circ(0,-8,24,6),'#140a08' if black else IVORY); g.leaf(circ(0,-8,24,6),1,2.4); g.pop()
    return f
def banner(g,x,y,k=1.,c=CINN,t=0.,h=330,pat='cloud',a=1.,spirit=False):
    g.push(x,y,0,k); g.body(limb([(0,0),(0,-h)],[4.5,3.5],2),UMB,GOLD,1.8,.4)
    if spirit: 
        for i in range(17): u=(i-8)/8; g.ln([(0,-h+6),(u*24,-h+30),(u*40+7*sin(t*2+i),-h+88-10*abs(u))],5,c,1,0,False)
        g.leaf(limb([(-22,-h+6),(22,-h+6)],[5,5])); g.leaf(poly([(-7,-h),(0,-h-46),(7,-h)]),1,0,SILV,1)
    else:
        q=lambda i:12*sin(t*3-i*1.1); P=cr([(0,-h+6),(50,-h+4+q(0)),(100,-h+14+q(1)),(160,-h+2+q(2)),(126,-h+44+q(2)),(156,-h+92+q(2)),(96,-h+82+q(1)),(46,-h+88+q(0)),(0,-h+84)]); g.body(P,c,GOLD,2.4,.5); g.pat(P,pat,.7,.7); g.leaf(poly([(-6,-h),(0,-h-36),(6,-h)]),1,0,SILV,1)
    g.pop()
# ================================================================= horses: head to the right, ground 205 below the centre
COAT=dict(bay=('#8c3a1e','#1a0f10'),blue=('#5f7f9c','#1c2636'),white=('#e9e2d2','#c9a45a'),black=('#26222e','#0c0a10'),dun=('#c08a48','#3a2218'),grey=('#8f97a6','#e6e4dc'),sick=('#6a5a48','#3a3028'),red=('#a8321c','#e8b34a'))
def hoofleg(g,o,a1,a2,a3,l,w,c,hoofc='#1a1210'):
    p=[o]; 
    for a,L in zip((a1,a2,a3),l): p.append((p[-1][0]+L*sin(a),p[-1][1]+L*cos(a)))
    h=p[-1]; g.push(h[0],h[1],-a3*.9); g.body(cr([(-10,-4),(9,-5),(17,14),(-11,14)]),hoofc,GOLD,1.8,.3); g.pop(); return limb(p,w,8)
def legs(ph,gait):
    """angles of near fore, far fore, near hind, far hind"""
    F=[];Hn=[]
    if gait=='gallop':
        for d in(0,.7): s=ph+d; a=.15+.95*sin(s); fl=max(0,cos(s+.3))**1.2; F.append((a,a-1.75*fl,a-2.0*fl+.1))
        for d in(pi*.9,pi*.9+.6): s=ph+d; a=.18+.75*sin(s); fl=max(0,cos(s+.4)); Hn.append((a+.30,a-.62-.75*fl,a-.10-.35*fl-.35*max(0,-sin(s))))
    elif gait=='rear': F=[(1.25,-.35,-.6),(1.65,.2,-.2)]; Hn=[(.75,-.55,.10),(.5,-.75,-.05)]
    elif gait=='walk':
        for d in(0,pi): s=ph+d; a=.34*sin(s); fl=max(0,cos(s)); F.append((a,a-.7*fl,a-.8*fl))
        for d in(pi/2,3*pi/2): s=ph+d; a=.30*sin(s); fl=max(0,cos(s)); Hn.append((a+.28,a-.42-.3*fl,a+.02-.25*fl))
    elif gait=='down': F=[(1.35,-1.2,-1.5),(1.2,-1.35,-1.6)]; Hn=[(1.2,-1.1,1.4),(1.0,-1.25,1.45)]
    else: F=[(.05,0,.03),(-.10,-.04,0)]; Hn=[(.30,-.42,.03),(.16,-.50,-.06)]
    return F,Hn
def horse(g,x,y,k=1.,flip=1,coat='bay',ph=0.,gait='stand',neck=0.,hd=0.,rot=0.,tack=True,cloth=CINN,wind=0.,t=0.,wings=0.,tear=0.,mouth=0.,tail=True,rider=None,glow=0.,eye_='calm',scab=False,back=None):
    """(x,y) is the ground under the horse"""
    c,mn=COAT[coat] if isinstance(coat,str) else coat; g.push(x,y,0,k,flip); bob=-9*abs(sin(ph)) if gait=='gallop' else 0; g.push(0,-205+bob+(90 if gait=='down' else 0),rot+(.05*sin(ph+1) if gait=='gallop' else 0)); dk=mix(c,'#050308',.48); F,Hn=legs(ph,gait); gal=gait in('gallop','rear')
    if glow: g.halo(0,-20,330,GOLD,glow,.15)
    LF=((62,60,34),(23,15,10,8.5,9)); LH=((66,64,48),(36,20,12,9,9))
    g.body(hoofleg(g,(74,22),*F[1],LF[0],LF[1],c),dk,GOLD,1.8,.5,0,8); g.body(hoofleg(g,(-84,10),*Hn[1],LH[0],LH[1],c),dk,GOLD,1.8,.5,0,8)
    if tail:
        for i in range(9): w=lambda j:13*sin(t*4+wind-j*.9+i*.5)*j/3; l=(150+16*(i%3))*(1 if gal else .95); q=[(-118,-38),(-118-l*.35,-52+i*4+w(1)),(-118-l*.72,-36+i*9+w(2)),(-118-l,-20+i*13+w(3))] if gal else [(-116,-38),(-142-i*1.5,-18+w(1)*.3),(-150-i*2+w(1)*.4,50),(-140-i*3+w(2)*.5,118-i*5)]; g.f(brush(q,20,.4,0),mix(mn,'#000000',.0)); g.ln(q,3,GOLD if i%2 else mix(mn,'#ffffff',.3),.75 if i%2 else .5,0,bool(i%2))
    if wings:
        for i in range(8): a=-2.0-.13*i-.25*wings*sin(t*5); L=(120+16*i)*1.; g.body(cr([(6,-44),(6+L*.5*cos(a-.12),-44+L*.5*sin(a-.12)),(6+L*cos(a),-44+L*sin(a)),(6+L*.6*cos(a+.10),-44+L*.6*sin(a+.10))]),mix(c,'#ffffff',.45),GOLD,1.8,.4)
    nl=hoofleg(g,(80,20),*F[0],LF[0],LF[1],c); hl=hoofleg(g,(-90,6),*Hn[0],LH[0],LH[1],c)
    B=cr([(-122,-30),(-104,-58),(-62,-62),(-14,-50),(34,-52),(76,-68),(108,-40),(116,4),(92,44),(44,52),(-14,46),(-64,34),(-104,38),(-128,6)])
    g.push(84,-34,neck); N=cr([(-34,-28),(-8,-62),(18,-100),(44,-128),(66,-134),(76,-112),(66,-84),(56,-50),(48,-10),(26,42),(-14,40),(-40,6)]); g.push(56,-122,hd+.62); Hd=cr([(-14,-14),(10,-22),(38,-17),(64,-11),(88,-9),(100,-1),(101,11),(92,20),(74,20),(56,25),(34,34),(8,32),(-12,14)]); m=g.c.getTotalMatrix(); g.pop(); hm=skia.Matrix(); hm.setRotate((hd+.62)*180/pi); hm.postTranslate(56,-122); Hd.transform(hm); nm=skia.Matrix(); nm.setRotate(neck*180/pi); nm.postTranslate(84,-34); NH=union(N,Hd); NH2=skia.Path(NH); NH2.transform(nm); g.pop()
    # ears behind
    g.push(84,-34,neck); g.push(56,-122,hd+.62); g.body(cr([(-6,-12),(-20,-40),(2,-20)]),dk,GOLD,2); g.pop(); g.pop()
    U=union(B,NH2,nl,hl); g.body(U,c,GOLD,2.6,.55,.22,20,box=skia.Rect.MakeLTRB(-130,-190,200,130)); L=skia.Path()
    for q in([(-108,-10),(-96,-34),(-70,-40),(-52,-24)],[(-60,30),(-52,0),(-70,-22)],[(66,34),(58,0),(70,-34)],[(96,30),(104,4),(96,-20)],[(-20,38),(10,42),(40,38)]): L.addPath(brush(q,3))
    g.leaf(L,.6); L=join(curl(-86,-8,17,1,.4,1.2),curl(86,2,15,-1,2.4,1.2)); g.leaf(L,.75,2)
    if scab: [g.f(circ(a,b,r_,r_*.7),'#c0a080',.65) for a,b,r_ in((-60,-20,10),(-20,10,8),(30,-20,9),(70,10,7),(-96,16,8),(110,-70,7))]
    g.push(84,-34,neck)
    for i in range(10):       # mane
        u=i/9; a,b=lerp(-26,60,u),lerp(-40,-136,u**.9); w=7*sin(t*5+wind+i*.7); q=[(a+4,b+4),(a-20,b-14+w*.3),(a-52,b-6+w),(a-86,b+14+w*1.5)] if gal else [(a+5,b+2),(a-14,b+6),(a-20+w*.3,b+36),(a-14+w*.5,b+66)]; g.f(brush(q,21,.5,0),mn); g.ln(q,2.6,GOLD,.6 if i%2 else .25)
    g.push(56,-122,hd+.62); g.f(brush([(0,-14),(22,-20),(36,-4+4*sin(t*5))],13,.7,0),mn); g.body(cr([(2,-14),(-6,-46),(16,-18)]),c,GOLD,2.2)
    o={'calm':1,'wild':1.5,'sad':.7}[eye_]; g.f(circ(33,-1,6.8,5.4*o),'#0c0508'); 
    if eye_=='wild': g.leaf(circ(33,-1,7.4,6.6),1,1.6,IVORY,.5)
    g.f(circ(35,-3,1.8),'#ffffff'); g.ln([(24,-1),(33,-8*o),(42,-2)],2.6,INK,1,0,False); g.f(circ(91,1,3.6,2.6),'#120608'); g.ln([(98,12),(84,12),(74,14)],2.4,INK,1,0,False); g.ln([(18,20),(34,26),(50,18)],2.4,GOLD,.6)
    if tear: v=tear%1; g.ln([(34,6),(38,18),(40,30)],3,'#e8f6ff',.9,0,False); g.f(cr([(41,26+40*v),(36,36+40*v),(41,43+40*v),(46,36+40*v)]),'#e8f6ff',ss(0,.15,v)*(1-ss(.78,1,v)),None,0,.4)
    if tack:
        for q in([(2,-20),(12,6),(10,31)],[(66,-11),(64,6),(68,21)],[(10,2),(38,8),(65,4)]): g.leaf(brush(q,4.6,1,1))
        g.f(circ(12,3,6),CORAL); g.leaf(circ(12,3,6),1,2.4); g.f(circ(65,5,4.6),TURQ); g.leaf(circ(65,5,4.6),1,2)
    g.pop(); g.pop()
    if tack:
        g.leaf(brush([(98,-30),(112,8),(92,38)],7,1,1)); [g.f(circ(a,b+13,5),CORAL) for a,b in((107,-8),(110,8),(103,24))]; g.leaf(brush([(-52,-52),(-104,-26),(-124,-8)],5,1,1))
        S=cr([(-52,-60),(-4,-52),(40,-58),(50,-10),(44,34),(0,40),(-46,34),(-58,-12)]); g.body(S,cloth,GOLD,3,.45,.15,10); g.pat(S,'flower',.6,.8); g.leaf(cr([(-46,-52),(-4,-45),(34,-50),(42,-10),(37,27),(0,32),(-40,27),(-50,-12)]),.8,1.8); g.body(cr([(-46,-56),(-42,-84),(-24,-66),(12,-64),(30,-88),(40,-58),(0,-48)]),UMB,GOLD,2.6,.4)
    if rider and tack and getattr(rider,'rein',None):      # the rein runs from the bit to the hand
        w=lambda p,a,o:(o[0]+p[0]*cos(a)-p[1]*sin(a),o[1]+p[0]*sin(a)+p[1]*cos(a)); bit=w(w((67,20),hd+.62,(56,-122)),neck,(84,-34)); hnd=rider.rein; g.ln([bit,((bit[0]+hnd[0])/2-4,(bit[1]+hnd[1])/2+20),hnd],4.4,'#3a1c16',1,0,False); g.ln([bit,((bit[0]+hnd[0])/2-4,(bit[1]+hnd[1])/2+18),hnd],2,GOLD)
    if rider: rider(g)
    g.pop(); g.pop()
def rider(c=CINN,pat='cloud',sash=GOLD,hd={},R=(60,-130),Lh=(74,-112),rh='fist',held=None,heldl=None,lean=.12,cape=None,arm_=True,t=0.,wind=0.,hrot=0.,front=None,hk=1.,bendR=1,rang=None,small=1.):
    def f(g):
        fc_=hd.get('fc'); tall,shw,ft_,aw_,stoop,sunk=BUILD.get(fc_,(1,1,1,1,0,0)); hdr={**hd}; mail=hdr.pop('mail',False) or arm_; two=getattr(held,'bow',False) or getattr(heldl,'bow',False); fur_=hdr.pop('fur',None)
        R_=R if held or two else (60,-40); L_=Lh if two or heldl else (66,-44); aw=tuple(z*aw_ for z in(15,13.5,12,15))
        g.push(-6,-66,0,small); hp=(0,0); sk=hd.get('sk',SKIN)
        def up(p): return (p[0]*cos(lean)-p[1]*sin(lean),p[0]*sin(lean)+p[1]*cos(lean))
        if cape: 
            q=lambda i:14*sin(t*5+wind-i); u=up((-14,-86)); P=cr([(u[0]-10,u[1]-6),(u[0]+18,u[1]+4),(-6,-22),(-58,-2+q(1)*.6),(-118,-8+q(2)),(-176,18+q(3)),(-214,8+q(3)),(-196,-18+q(3)),(-236,-40+q(3)),(-206,-62+q(3)),(-140,-66+q(2)),(-76,-88+q(1))]); g.body(P,cape,GOLD,2.4,.55,.15,14); g.pat(P,'lat',.6,.35); [g.ln([(u[0]-14,u[1]+10+i*14),(-80,-62+i*16+q(1)),(-160,-58+i*12+q(3))],2,GOLD,.5) for i in range(3)]
        if heldl: heldl(g,*up(L_))
        SL,SR=up((-10*shw,-74)),up((14*shw,-74)); arm(g,SL,up(L_),mix(c,'#050308',.25),pat,sk,1,w=aw,armr=mail)
        g.body(cr([(-24,-8),(24,-8),(44,14),(52,52),(56,84),(30,88),(22,54),(-10,34),(-34,20)]),c,GOLD,2.4,.5); g.pat(cr([(-24,-8),(24,-8),(44,14),(52,52),(56,84),(30,88),(22,54),(-10,34),(-34,20)]),pat,.5,.7) if pat else None
        g.body(cr([(30,78),(56,76),(56,104),(80,110),(84,104),(82,118),(34,116)]),'#3a1c16',GOLD,2,.5); g.leaf(cr([(28,118),(70,118),(74,124),(26,124)]))
        T=cr([up(p) for p in((-23*ft_,4),(-28*ft_,-26),(-32*max(shw,ft_*.9),-62),(-22*shw,-86),(-4,-93),(12,-93),(27*shw,-86),(34*max(shw,ft_*.92),-62),(29*ft_,-26),(24*ft_,4))]); g.body(T,'#2a2a34' if mail else c,GOLD,2.4,.5,.2,12); g.pat(T,'scale' if mail else (pat or 'dot'),.6,.95,'#d8c48a' if mail else GOLD,.3 if mail else 0)
        if mail: m=up((6,-48)); g.leaf(circ(*m,11)); g.rad(circ(*m,8),'#ffffff','#8d98a8',m[0]-3,m[1]-4,10); P=cr([(-26,-4),(26,-4),(40,26),(10,40),(-22,24)]); g.body(P,'#2a2a34',GOLD,2.2,.5); g.pat(P,'scale',.6,.95,'#d8c48a',.3)
        g.body(limb([up((-26*ft_,-2)),up((26*ft_,-2))],[7,7],2,False),sash,GOLD,2,.4); h=up((8,-117+sunk)); head(g,h[0],h[1],HEADK*hk,hd,1,lean*.5+hrot,t)
        r=up(R_)
        if held: held(g,*r)
        arm(g,SR,r,c,pat,sk,bendR if r[0]>SR[0] else -bendR,h=rh,w=aw,armr=mail,ang=rang)
        if mail: pauldron(g,SR,ik(SR,r,50,46,bendR if r[0]>SR[0] else -bendR),aw_)
        if front: front(g,*r)
        g.pop()
    f.rein=None if getattr(held,'bow',False) or getattr(heldl,'bow',False) else (lambda p:(p[0]*cos(lean)-p[1]*sin(lean)-6,p[0]*sin(lean)+p[1]*cos(lean)-66))((66,-44))
    return f
# ================================================================= the cast
def hdd(**k): return k
def C_(**b): return lambda **k:{**b,**k}
# the cast: each has a face, hair, hat and cut of their own
GES=C_(fc='geser',sk='#cf8a56',must=1,beard=.5,hat='helm',mood=-.25,mouth='calm',jaw=.10,bw_=1.25)
ZHUR=C_(fc='zhur',sk='#d09a68',kid=True,hat='messy',snot=1,squint=True,mouth='smile',dirt=True,mood=.1)
TSAS=C_(fc='tsas',sk='#e6bd96',must=.45,hat='hawk',hc=LAPIS,mood=-.1,jaw=-.10,long=.10,nz=1.15,scar=True,bw_=.85)
TSOTON=C_(fc='tsoton',sk='#c9a072',must=2.1,beard=1.5,hat='fox',hc=DVIO,mood=-.5,mouth='smirk',op=.72,hair='#6a5a56',jaw=-.24,long=.20,nz=1.5,es=.86,bw_=.8,old=True)
ROGMO=C_(fc='rogmo',sk='#f6d6b4',fem=True,hat='boqta',hc=CINN,mouth='calm',mood=.1,es=1.10,mole=True,cheek=.16,ear=CORAL)
ROGMOG=C_(fc='rogmo',sk='#f6d6b4',fem=True,hat='girl',hc=CINN,mouth='calm',mood=.1,es=1.10,mole=True,cheek=.16,ear=CORAL)
ARLAN=C_(fc='arlan',sk='#ecc09a',fem=True,hat='braids',hc=MALA,mouth='calm',mood=.35,jaw=-.10,long=.13,es=.96,bw_=.8,ear=TURQ,vest='#12382e',cut='deel')
AJU=C_(fc='aju',mail=True,sk='#c98f62',fem=True,hat='sea',hc=TURQ,mouth='calm',mood=-.4,jaw=.13,bw_=1.7,es=.95,lipc='#a8382e')
GUNE=C_(fc='gune',sk='#fbe9d6',fem=True,hat='cnlady',hc=JADE,mouth='smile',mood=.2,jaw=.05,long=-.08,es=.92,bw_=.7,huad=True,cheek=.24,lipc='#d8141e')
MOM=C_(fc='mom',sk='#d8a070',fem=True,hat='scarf',hc='#7a4a5a',mouth='calm',mood=.6,jaw=.08,bw_=.9,es=.95)
DAG=C_(fc='dagina',sk='#f6dcc0',fem=True,hat='dagina',hc=TURQ,mouth='smile',op=.75,glow=.15)
GONMA=C_(fc='gonma',sk='#e2bd92',must=1.3,beard=1.9,hat='mian',hc=ORP,mood=1,mouth='sad',op=.6,jaw=.18,es=.85)
SHUUM=C_(fc='shuumar',sk='#a8683a',must=1.8,beard=1.9,hat='fur',hc=MALA,mood=-.5,mouth='grim',jaw=.24,nz=1.3,bw_=1.7,fur='#6a4a2c')
NANCH=C_(fc='nanchun',sk='#e8b88a',must=0,hat='steel',hc=VIOL,mood=0.,mouth='smile',jaw=-.06,es=1.12,bw_=.9)
WHITE=C_(fc='white',sk='#c08a64',must=1.5,beard=1.6,hat='khan',hc=CONCH,mood=-.6,mouth='smirk',jaw=.28,hair='#d8d2c6',es=.85,fur='#f0ece2')
YELL=C_(sk='#c8883e',must=2.2,beard=0,hat='khan',hc=ORP,mood=-.5,mouth='grim',jaw=.05,nz=1.4,fur='#b87a3a')
BLACK=C_(sk='#7a4a30',must=.8,beard=1.2,hat='steel',hc='#2a2430',mood=-.8,mouth='grim',jaw=-.05,long=.10,bw_=1.7,fur='#1c1820')
LAMA=C_(fc='lama',sk='#e8b85a',hat='lama',mouth='smile',op=.6,mood=.2,jaw=.12,long=.04)
BUTA=C_(fc='butach',sk='#e87a3a',hat='flame',mood=-.5,mouth='shout',hair='#d8341a')
SENL=C_(fc='senlong',sk='#c48a5c',hat='fur',hc='#5a4634',mood=.6)
MOMO=C_(fc='momold',sk='#c89468',fem=True,hat='scarf',hc='#7a4a5a',mood=.8,hair='#c8c2b8',old=True)
CAVE=C_(fc='cave',sk='#d8a04a',hat='fur',hc='#e0902a',glow=.4,hair='#e8f0f8')
KHOR=C_(fc='khurmast',sk='#e6b86a',must=1.4,beard=.9,hat='crown',mouth='calm',glow=.25,jaw=.1)
def buddha(g,x,y,k=1.,t=0.,a=1.):
    g.push(x,y,0,k,-1); rays(g,0,-150,150,560,72,t,.45*a); g.halo(0,-160,620,'#ffb84a',.55*a,.25)
    for r,c in((196,DLAP),(178,'#7a1a14'),(158,DMAL)): g.body(circ(0,-120,r),c,GOLD,3,.2,.1,10,a)
    for r,c in((92,DMAL),(80,DLAP)): g.body(circ(0,-306,r),c,GOLD,3,.2,.1,8,a)
    S='#e8b448'; g.body(cr([(-40,-40),(40,-40),(120,-14),(178,20),(150,46),(0,56),(-150,46),(-178,20),(-120,-14)]),CINN,GOLD,3,.5); g.pat(cr([(-40,-40),(40,-40),(120,-14),(178,20),(150,46),(0,56),(-150,46),(-178,20),(-120,-14)]),'lat',.9,.7); g.body(limb([(-126,30),(-10,44),(70,26)],[20,18,13]),S,INK,2.4,.4); 
    T=cr([(-52,20),(-60,-80),(-88,-170),(-52,-206),(0,-214),(52,-206),(88,-170),(60,-80),(52,20)]); g.body(T,S,INK,3,.45,.25,24); g.body(cr([(-92,-176),(-50,-208),(-20,-206),(30,-120),(64,-40),(54,24),(-54,24),(-66,-70)]),CINN,GOLD,3,.45); g.pat(cr([(-92,-176),(-50,-208),(-20,-206),(30,-120),(64,-40),(54,24),(-54,24),(-66,-70)]),'lat',.9,.7)
    g.body(limb([(76,-172),(104,-100),(98,-20),(86,26)],[24,19,15,11]),S,INK,2.6,.4); g.body(limb([(86,26),(90,52)],[10,5]),S,INK,2.2,.4); g.body(limb([(-78,-168),(-108,-90),(-56,-28),(0,-20)],[24,20,15,11]),CINN,GOLD,2.6,.45); g.body(cr([(-14,-30),(14,-34),(30,-24),(20,-10),(-12,-10)]),S,INK,2.2,.3); g.leaf(cr([(-22,-52),(22,-52),(14,-32),(-14,-32)])); g.f(circ(0,-52,22,5),'#1a1210')
    g.body(limb([(0,-220),(0,-250)],[22,20],2,False),S,INK,2.6,.3); F=cr([(0,-372),(40,-356),(52,-316),(46,-278),(24,-246),(0,-238),(-24,-246),(-46,-278),(-52,-316),(-40,-356)]); g.body(limb([(-54,-318),(-60,-286),(-56,-262)],[7,8,6]),S,INK,2,.3); g.body(limb([(54,-318),(60,-286),(56,-262)],[7,8,6]),S,INK,2,.3); g.body(F,S,INK,3,.35,.35,16); Hr=cr([(-54,-318),(-52,-354),(-30,-382),(-18,-390),(-16,-406),(0,-416),(16,-406),(18,-390),(30,-382),(52,-354),(54,-318),(30,-350),(0,-358),(-30,-350)]); g.body(Hr,'#16264e',GOLD,2.4,.3); g.pat(Hr,'dot',.34,.7); g.leaf(circ(0,-418,7)); g.leaf(circ(0,-322,4.4))
    for s in(-1,1): g.ln([(s*9,-306),(s*22,-302),(s*38,-308)],3.4,INK,1,0,False); g.ln([(s*8,-322),(s*24,-330),(s*42,-320)],3,INK,1,0,False)
    g.ln([(-2,-312),(-7,-286),(0,-282),(7,-286)],2.4,'#7a3a14',1,0,False); g.f(cr([(-13,-268),(-4,-272),(4,-272),(13,-268),(0,-261)]),'#b8281e'); lotus(g,0,86,1.9,PINK,9); g.pop()

def ladle(ang=-.5,L=120):
    def f(g,x,y): g.push(x,y,ang); g.leaf(limb([(-24,0),(L,0)],[4,5],2)); g.body(cr([(L-6,-14),(L+66,-14),(L+58,18),(L+30,32),(L+2,18)]),'#c89a2a',GOLD,2.6); g.halo(L+30,-16,90,'#ff9a3a',.9,.6); g.f(cr([(L,-14),(L+14,-34),(L+30,-24),(L+44,-40),(L+60,-14)]),'#ffb03a',1,None,0,.6); g.pop()
    return f
def morin(g,x,y,t=0.):      # морин хуур between the knees: horse head, two strings, trapezoid box
    g.push(x,y); g.body(limb([(0,-196),(0,-40)],[5,5.5],2),UMB,GOLD,2); g.body(poly([(-24,-66),(24,-66),(36,10),(-36,10)]),MALA,GOLD,2.6); g.pat(poly([(-24,-66),(24,-66),(36,10),(-36,10)]),'cloud',.5,.6); [g.f(cr([(s*9,-48),(s*13,-30),(s*8,-14),(s*11,-30)]),INK) for s in(-1,1)]
    g.push(0,-190,0,.72); g.push(0,190); g.body(cr([(-7,-192),(-10,-216),(-4,-238),(4,-246),(6,-256),(11,-244),(26,-230),(38,-214),(34,-206),(22,-210),(12,-216),(8,-204),(7,-192)]),'#8a4a22',GOLD,2.2,.4); g.f(circ(14,-231,2.6),INK); g.ln([(2,-250),(-8,-236),(-13,-214),(-9,-196)],5,INK,1,.3); g.pop(); g.pop(); [g.body(limb([(s*4,-184),(s*22,-184)],[3.4,4.6]),UMB,GOLD,1.6) for s in(-1,1)]
    [g.ln([(s*3.5,-186),(s*3.5,2)],1.6,IVORY,1,0,False) for s in(-1,1)]; g.leaf(limb([(-11,-22),(11,-22)],[3,3],2)); g.pop()
