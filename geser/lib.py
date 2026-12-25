from g import *
import faces
# ================================================================= nature
def sky(g,c0,c1,c2=None,h=H,seed=1,stars=0,t=0.,sil=.5):
    cs=[C(c0),C(c1)]+([C(c2)] if c2 else [])
    if g.al<1 or not g.sheet([c0,c1]+([c2] if c2 else []),h): g.f(rect(-400,-400,W+400,H+400),c0,1,skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,h)],cs))
    if stars:
        r=rn(seed); P=skia.Path(); Q=skia.Path()
        for i in range(stars):
            x,y=r.uniform(-100,W+100),r.uniform(-100,h*.8); z=r.uniform(.8,2.4)*(.75+.25*sin(t*1.7+i))
            if i%14==0: 
                for a in range(4): b=a*pi/2; Q.addPath(poly([(x+z*7*cos(b),y+z*7*sin(b)),(x+z*.9*cos(b+.78),y+z*.9*sin(b+.78)),(x,y),(x+z*.9*cos(b-.78),y+z*.9*sin(b-.78))]))
            P.addCircle(x,y,z)
        g.leaf(P,.8,0,IVORY,sil); g.leaf(Q,.9,0,IVORY,sil,glow=.4)
def curl(x,y,r,d=1,a0=0,turns=1.35): return cr(spir(x,y,r,turns,a0,d,16,.16),False)
def cloud(g,x,y,k=1.,c=LAPIS,edge=GOLD,flip=1,seed=0,a=1.,w=2.6,tail=1):      # the ruyi cloud of temple painting
    g.push(x,y,0,k,flip); r=rn(seed); L=[(-120,14,34),(-74,-14,46),(-16,-42,60),(48,-20,48),(98,8,36)]; Q=[circ(*q) for q in L]; T=[limb([(-150,34),(0,30),(150,34),(260*tail,22)],[10,24,18,1])]
    P=union(*Q,*T); g.body(P,c,None,0,.6,.35,20,a); g.leaf(P,a,w,edge); P=skia.Path()
    for i,(x0,y0,z) in enumerate(L): P.addPath(curl(x0+z*.05,y0+z*.08,z*.66,1 if i%2 else -1,-2.2 if i%2 else -.9))
    g.leaf(P,a*.95,w*.85,edge); g.leaf(cr([(-140,42),(0,44),(130,40),(210,30)],False),a*.7,w*.7,edge); g.pop()
def cloudband(g,y,n=7,k=1.,c=DLAP,edge=GOLD,seed=0,t=0.,sp=6,a=1.,w=2.6):
    r=rn(seed); W2=W+700
    for i in range(n): x=(i*W2/n+r.uniform(-60,60)+t*sp*(1 if seed%2 else -1))%W2-350; cloud(g,x,y+r.uniform(-26,26)*k,k*r.uniform(.8,1.25),mix(c,'#ffffff',r.uniform(0,.09)),edge,1 if r.random()<.5 else -1,i,a,w)
def ridge(y,amp,seed,n=9,sharp=.5,x0=-200,x1=W+200):
    r=rn(seed); X=np.linspace(x0,x1,n*2+1); p=[(x,y-(amp*r.uniform(.55,1.) if i%2 else amp*r.uniform(0,.35))) for i,x in enumerate(X)]; return p
def hills(g,y,amp,seed,c,edge=GOLD,lines=5,n=6,w=2.2,a=1.,rock=False,base=H+300):    # stacked mountain shoulders with echo lines
    p=ridge(y,amp,seed,n); top=crp(p,False,14); P=poly(np.vstack([top,[(W+260,base),(-260,base)]])); g.f(P,c,a,skia.GradientShader.MakeLinear([skia.Point(0,y-amp),skia.Point(0,y+260)],[C(mix(c,'#ffffff',.20)),C(c),C(mix(c,'#050308',.72))],[0,.3,1]))
    if edge: g.leaf(poly(top,False),a,w,edge)
    for j in range(1,lines): 
        q=top.copy(); q[:,1]+=j*15+j*j*2.2+6*np.sin(q[:,0]*.013+j+seed); g.leaf(poly(q,False),a*.62*(1-j/lines),w*.62,edge or GOLD)
def peak(g,x,y,w0,h,c,cap=CONCH,seed=0,edge=GOLD,a=1.):      # one great mountain, painted in facets
    r=rn(seed); L=[(-.5,0),(-.36,-.30),(-.24,-.52),(-.15,-.66),(-.07,-.86),(0,-1),(.08,-.88),(.14,-.70),(.25,-.54),(.35,-.27),(.5,0)]; L=[(x+q[0]*w0,y+q[1]*h+(r.uniform(-.02,.02)*h if 0<i<10 else 0)) for i,q in enumerate(L)]; P=poly(L); g.f(P,c,a,skia.GradientShader.MakeLinear([skia.Point(x-w0*.3,y-h),skia.Point(x+w0*.25,y)],[C(mix(c,'#fff2d8',.35)),C(c),C(mix(c,'#050308',.75))],[0,.4,1]))
    g.clip(P); S=poly([(x-.5*w0,y-1.2*h),(x+.5*w0,y-1.2*h),(x+.22*w0,y-.55*h),(x+.13*w0,y-.62*h),(x+.06*w0,y-.50*h),(x-.01*w0,y-.64*h),(x-.08*w0,y-.47*h),(x-.15*w0,y-.60*h),(x-.24*w0,y-.47*h)]); g.grad(S,cap,mix(cap,c,.55),x-w0*.1,y-h,x+w0*.12,y-h*.5,a); g.leaf(S,a,2,edge)
    for i in range(16): u=r.uniform(-.45,.45); v=r.uniform(.05,.8)*(1-abs(u)*1.8); x0=x+u*w0; y0=y-v*h; g.ln([(x0,y0-h*.10),(x0+w0*.012,y0),(x0+w0*(.02+.04*u),y0+h*.16)],3,edge,a*.55)
    g.pop(); g.leaf(poly(L,False),a,3,edge)
def waves(g,y,n=4,c=DLAP,edge=GOLD,t=0.,k=1.,a=1.,h=H+200,foam=True,sil=0.,amp=1.,hi=AZUR):      # rows of curling sea
    for j in range(n):
        u=j/max(1,n-1); yy=y+j*46*k; s=150*k*(1+.12*j); off=(t*26*(1 if j%2 else -.7)+j*67)%s; top=[]; m=int((W+600)/s)+2; cs=mix(mix(c,hi,.35*(1-u)),'#03040a',.35*u)
        for i in range(m):
            x=-300+off+i*s; h0=30*k*amp*(1+.25*sin(t*1.3+i*1.7+j)); top+=[(x,yy),(x+s*.28,yy-h0*.55),(x+s*.5,yy-h0),(x+s*.74,yy-h0*.45)]
        T=crp(top,False,5); P=poly(np.vstack([T,[(W+500,h),(-500,h)]])); g.grad(P,mix(cs,'#ffffff',.16),mix(cs,'#02030a',.6),0,yy-30*k,0,yy+200*k,a); g.leaf(poly(T,False),a,2.6*k**.5,edge,sil); L=skia.Path()
        for i in range(m):
            x=-300+off+i*s; L.addPath(curl(x+s*.55,yy+8*k,20*k,1,-1.8,1.2))
            for q in(1,2): L.addPath(cr([(x+s*.05,yy+q*13*k),(x+s*.3,yy-10*k+q*14*k),(x+s*.42,yy+4*k+q*15*k)],False))
        if foam: g.leaf(L,a*.6,1.8*k**.5,edge,sil)
def flame(g,x,y,k=1.,t=0.,seed=0,c0='#ffd25a',c1='#e8541c',c2='#8c1410',n=7,w=1.,a=1.,glow=.9):
    r=rn(seed); g.push(x,y,0,k,w); g.halo(0,-90,260,c1,.42*a,.25); S=[]
    for i in range(n):
        u=(i-(n-1)/2)/max(1,(n-1)/2); h=(210-120*abs(u)**1.3)*(1+.16*sin(t*5.2+i*2.1+seed)); q=18*sin(t*4+i*1.7+seed); S.append((abs(u),limb([(u*64,8),(u*84+q*.2,-h*.35),(u*62+q*.6-10*u,-h*.7),(u*40+q+14*sin(i*3.),-h)],[26,30-8*abs(u),15,1])))
    for sc,cc,al in((1.,c2,.95),(.78,c1,.95),(.5,c0,1.)):
        g.push(0,0,0,1,sc,sc); P=union(*[p for u,p in S if u<sc+.15]); g.f(P,cc,al*a,None,0,glow*(.35 if sc==1. else .8)); 
        if sc==1.: g.leaf(P,a,2.2)
        g.pop()
    g.pop()
def sun(g,x,y,r=90,t=0.,c=CINN,rays=24,a=1.): 
    g.halo(x,y,r*3.4,'#ff9a3c',.5*a,.35); P=skia.Path()
    for i in range(rays): b=i*2*pi/rays+t*.05; q=r*(1.62 if i%2 else 1.38); P.addPath(cr([(x+r*1.1*cos(b-.075),y+r*1.1*sin(b-.075)),(x+r*1.3*cos(b-.06),y+r*1.3*sin(b-.06)),(x+q*cos(b+.05),y+q*sin(b+.05)),(x+r*1.3*cos(b+.05),y+r*1.3*sin(b+.05)),(x+r*1.1*cos(b+.075),y+r*1.1*sin(b+.075))]))
    g.leaf(P,a,0,GOLD,glow=.3); g.rad(circ(x,y,r),mix(c,'#ffb060',.45),c,x-r*.2,y-r*.3,r*1.2,a,.55); g.leaf(circ(x,y,r),a,4); g.leaf(circ(x,y,r*.86),a*.6,1.6)
def moon(g,x,y,r=80,ph=1.,a=1.,off=None):
    g.halo(x,y,r*3.4,'#9fc0ff',.42*a,.3); P=circ(x,y,r)
    if off is not None: P=skia.Op(P,circ(x+r*off,y-r*.1*abs(off)/2,r*(.94+.06*min(1,abs(off)))),skia.kDifference_PathOp) if abs(off)<2.05 else P
    elif ph<1: P=skia.Op(P,circ(x+r*(.3+1.4*ph),y-r*.1,r*.94),skia.kDifference_PathOp)
    g.rad(P,'#ffffff','#b9c8dc',x-r*.3,y-r*.3,r*1.6,a,.5); g.leaf(P,a,3,SILV,1.)
def rays(g,x,y,r0,r1,n=48,t=0.,a=.5,c=GOLD,w=.4):
    P=skia.Path()
    for i in range(n): b=i*2*pi/n+t*.03; q=r1*(1 if i%2 else .8); d=w*pi/n; P.addPath(poly([(x+r0*cos(b-d),y+r0*sin(b-d)),(x+q*cos(b),y+q*sin(b)),(x+r0*cos(b+d),y+r0*sin(b+d))]))
    g.leaf(P,a,0,c)
def lotus(g,x,y,k=1.,c=PINK,n=7,a=1.):
    g.push(x,y,0,k)
    for s in(1,0):
        for i in sorted(range(n+s),key=lambda i:-abs(i-(n+s-1)/2)):
            u=(i-(n+s-1)/2)/((n+s-1)/2); g.push(u*70,0,u*1.0,1-.12*abs(u)); P=cr([(0,6),(-24,-24),(-14,-62-14*s),(0,-84-14*s),(14,-62-14*s),(24,-24)]); g.body(P,mix(c,'#ffffff',.3 if s else 0),GOLD,2.4,.45,.35,10,a); g.pop()
    g.body(cr([(-104,0),(0,-12),(104,0),(70,20),(0,26),(-70,20)]),MALA,GOLD,2.4,.5,.2,8,a); g.pop()
def tree(g,x,y,k=1.,c=MALA,seed=0,bark=UMB,leaf=True,sway=0.):
    g.push(x,y,0,k); r=rn(seed); P=union(limb([(0,10),(-6,-70),(8,-140),(0,-210)],[24,15,12,7]),limb([(0,-110),(-46,-160),(-80,-200)],[9,7,3]),limb([(4,-130),(50,-180),(90,-206)],[9,7,3])); g.body(P,bark)
    if leaf:
        for i,(x0,y0,z) in enumerate(((-90,-216,56),(88,-226,54),(-34,-262,64),(42,-276,62),(0,-320,52))):
            x0+=sway*(1+i*.1); Q=union(*[circ(x0+z*.62*cos(b),y0+z*.45*sin(b),z*.5) for b in np.arange(7)*2*pi/7],circ(x0,y0,z*.6)); g.body(Q,mix(c,'#ffffff',.06*i),GOLD,2.2); L=skia.Path()
            for j in range(9): b=r.uniform(0,6.28); q=r.uniform(0,z*.7); L.addPath(cr([(x0+q*cos(b)-8,y0+q*.7*sin(b)),(x0+q*cos(b),y0+q*.7*sin(b)-6),(x0+q*cos(b)+8,y0+q*.7*sin(b))],False))
            g.leaf(L,.7,1.8)
    g.pop()
def grass(g,x0,x1,y,h=40,n=60,c=MALA,seed=0,t=0.,a=1.):
    r=rn(seed)
    for i in range(n): x=lerp(x0,x1,(i+r.uniform(-.4,.4))/n); q=h*r.uniform(.5,1.2); s=r.uniform(-.5,.5)*q+.12*q*sin(t*1.6+x*.01); P=brush([(x,y+4),(x+s*.35,y-q*.6),(x+s,y-q)],h*.12,1,.02,5); g.f(P,mix(c,'#050308',r.uniform(.1,.6)),a) if i%3 else g.leaf(P,a*.75)
def ger(g,x,y,k=1.,c=CONCH,door=CINN,smoke=True,t=0.,trim=LAPIS,a=1.):
    g.push(x,y,0,k); W0=cr([(-120,0),(-124,-40),(-116,-78),(0,-86),(116,-78),(124,-40),(120,0),(0,8)]); R=cr([(-122,-74),(-70,-116),(-22,-142),(0,-146),(22,-142),(70,-116),(122,-74),(0,-60)]); g.body(W0,c,GOLD,2.6,.55,.1,18,a); g.body(R,mix(c,'#ffffff',.2),GOLD,2.6,.4,.2,16,a); 
    g.clip(W0); g.f(rect(-130,-70,130,-54),trim,a); g.pat(rect(-130,-70,130,-54),'ring',.5,.9); g.pop()
    for u in(-.8,-.45,.45,.8): g.ln([(u*120,-76),(u*66,-114),(u*20,-140)],2.4,GOLD,a*.7)
    g.body(rect(-26,-66,26,4,3),door,GOLD,2.6,.4); g.leaf(join(circ(-10,-32,4),circ(10,-32,4)),a); g.body(circ(0,-144,22,8),UMB,GOLD,2)
    if smoke: g.ln([(0,-150),(14*sin(t),-190),(-16*sin(t+1),-236),(24*sin(t+2),-290)],9,'#8b8794',.35,0,False)
    g.pop()
def rock(g,x,y,w0,h,c=SMOKE,seed=0,edge=GOLD,a=1.):
    r=rn(seed); p=[(x-w0*.5,y+20),(x-w0*.46,y-h*.4),(x-w0*.3,y-h*.72),(x-w0*.1,y-h*.9),(x+w0*.06,y-h),(x+w0*.24,y-h*.8),(x+w0*.4,y-h*.45),(x+w0*.5,y+20)]; p=[(a0+r.uniform(-.04,.04)*w0,b0+r.uniform(-.04,.04)*h) for a0,b0 in p]; P=poly(p); g.body(P,c,edge,2.6,.75,.3,24,a); g.clip(P)
    for i in range(9): u=r.uniform(-.4,.4); v=r.uniform(.1,.85); q=(x+u*w0,y-v*h); g.ln([q,(q[0]+w0*.05,q[1]+h*.12),(q[0]+w0*.02,q[1]+h*.28),(q[0]+w0*.07,q[1]+h*.4)],3,edge,.5*a)
    g.pop()
# ================================================================= faces  (three-quarter view looking right; 200 units from crown to chin)
def eye(g,x,y,w,o=1.,look=(0,0),c=INK,lid=6,tilt=-.10,iris='#2a1408',white='#fbf3e2',glint=True,wide=0,under=True):
    g.push(x,y,tilt); h=w*.21*o
    if o<.12: g.ln([(-w*.55,-1),(0,w*.10),(w*.55,-1)],lid,INK,1,0,False)
    else:
        P=cr([(-w*.52,2),(-w*.2,-h*1.05),(w*.12,-h*1.12),(w*.52,0),(w*.2,h*.62),(-w*.2,h*.62)]); g.f(P,white); g.clip(P); q=w*(.235+.02*wide); g.f(circ(look[0]*w*.22,look[1]*h*.5-h*.12,q),iris); g.f(circ(look[0]*w*.22,look[1]*h*.5-h*.12,q*.55),'#050203'); g.f(rect(-w,-h*1.5,w,-h*.72),'#3a1c10',.35)
        if glint: g.f(circ(look[0]*w*.22-q*.35,look[1]*h*.5-h*.3,q*.26),'#ffffff')
        g.pop(); g.ln([(-w*.62,4),(-w*.2,-h*1.1),(w*.12,-h*1.18),(w*.6,-2),(w*.72,-5)],lid,INK,1,0,False)
        if under: g.ln([(-w*.4,h*.5),(0,h*.78),(w*.46,h*.25)],lid*.34,'#6a3018',.9,0,False)
        g.ln([(-w*.5,-h*1.1-5),(-w*.05,-h*1.35-8),(w*.45,-h*.7-6)],lid*.38,'#6a3018',.8,0,False)
    g.pop()
def face(g,x,y,k=1.,flip=1,rot=0.,sk=SKIN,mood=0.,op=1.,look=(.25,0),mouth='calm',must=0,beard=0,fem=False,kid=False,old=False,hair=INK,brow=None,tear=0.,bind=False,cheek=.0,neck=True,snot=0.,squint=False,glow=0.,third=False,war=False,dirt=False,jaw=0.,long=0.,es=1.,nz=1.,bw_=1.,mole=False,huad=False,scar=False,ear=None,rouge=0.,lipc=None,fc=None,t=0.):
    if fc: return faces.draw(g,fc,x,y,k,flip,rot,sk,mood,op,look,mouth,hair,old,tear,cheek+rouge,neck,snot,squint,glow,third,dirt,mole,huad,scar,ear,fem,must,beard,t)
    g.push(x,y,rot,k,flip); shp=lambda P:cr([(a*(1+jaw*max(0,b+20)/110),b*(1+long*(b>0))) for a,b in P]); cheek=cheek+rouge; d=mix(sk,'#5a1c10',.5); bw=brow or hair
    if neck: g.body(cr([(-34,60),(28,70),(30,130),(44,150),(-50,150),(-38,110)]),mix(sk,'#3a1408',.12),INK,3.4,.34,0,8)
    if kid: F=shp([(-6,-96),(40,-82),(62,-40),(61,-6),(70,26),(60,62),(32,84),(-8,86),(-50,66),(-70,22),(-67,-36),(-46,-80)])
    elif fem: F=shp([(-4,-98),(40,-82),(58,-38),(56,-12),(63,14),(54,50),(33,79),(14,88),(-12,82),(-48,54),(-64,14),(-64,-40),(-44,-82)])
    else: F=shp([(-4,-98),(42,-82),(61,-36),(57,-12),(67,14),(58,48),(44,76),(18,94),(-12,90),(-52,64),(-67,18),(-66,-40),(-46,-82)])
    E=cr([(-58,-14),(-74,-24),(-82,-4),(-76,22),(-62,32),(-54,14)]); g.body(E,sk,INK,3.2,.3,.1,6); g.ln([(-62,-8),(-74,-10),(-72,10)],3,d,.8,0,False)
    if glow: g.halo(10,0,190,GOLD,glow,.2)
    g.f(F,sk,1,skia.GradientShader.MakeRadial(skia.Point(24,-18),150,[C(mix(sk,'#fff0d8',.30)),C(sk),C(mix(sk,'#4a140c',.55))],[0,.5,1])); g.clip(F); g.f(circ(34,38,24,16),'#d8402a',(.13+cheek),None,11); g.f(circ(-26,36,28,18),'#d8402a',(.15+cheek),None,13); g.f(cr([(-66,40),(-30,72),(10,100),(-40,120),(-90,90)]),d,.35,None,12)
    g.f(cr([(14,-26),(26,-30),(30,-6),(24,2),(16,-6)]),d,.24,None,6)
    if dirt: [g.f(circ(a,b,c),'#4a2a18',.3,None,5) for a,b,c in((-30,54,14),(46,56,10),(-40,-4,10),(8,-64,16))]
    g.pop(); g.f(F,INK,0); g.c.drawPath(F,g._p(INK,1,3.6))
    # nose and lines
    if kid: g.ln([(27,6),(36,24),(38,33),(28,39),(17,36)],4,d,1,0,False)
    else: nq=(lambda P:[(27+(a-27)*nz,b*(.6+.4*nz) if b>0 else b) for a,b in P]); g.ln(nq([(27,-8),(30,8),(39,25),(39,33),(30,37),(20,35)] if not fem else [(29,6),(37,24),(36,31),(28,35),(20,33)]),4. if not fem else 3.2,mix(d,INK,.3),1,0,False); g.ln([(12,24),(7,33),(14,38)],2.8,d,.9,0,False)
    sq=-1 if squint else 0; ey=-6 if not kid else 0; sc=1.22 if kid else 1.
    sc*=es; eye(g,-14,ey,40*sc,op*(.28 if squint else 1),look,lid=6.4 if not fem else 6,tilt=-.10+.12*mood); eye(g,42,ey-1,26*sc,op,look,lid=5.4,tilt=.10-.12*mood)
    if fem: g.ln([(6,ey-7),(14,ey-14)],3,INK,1,0,False); g.ln([(-34,ey-2),(-44,ey-9)],3.6,INK,1,0,False)
    b=9*mood; wt=(5 if fem else 11 if not kid else 6)*(1.3 if war else 1)*bw_      # mood<0 anger, >0 grief
    g.f(brush([(-42,ey-24+b*.5),(-18,ey-33),(8,ey-24-b*1.5)],wt,.5,.2),bw); g.f(brush([(58,ey-22+b*.4),(44,ey-31),(28,ey-24-b*1.5)],wt*.85,.5,.3),bw)
    if mood<-.4: g.ln([(16,-34),(20,-24)],3.4,d,1,0,False); g.ln([(25,-34),(23,-24)],3.4,d,1,0,False)
    if old: [g.ln(p,2.8,d,.8,0,False) for p in(((-40,-58),(0,-64),(44,-56)),((-34,-68),(0,-75),(36,-66)),((-44,12),(-34,18),(-22,16)),((0,34),(-8,48),(-6,58)))]
    if third: g.push(19,-52); eye(g,0,0,26,1,(0,0),lid=4.5,tilt=1.5); g.pop()
    if mole: g.f(circ(50,40,3.4),'#3a1408')
    if scar: g.ln([(-40,8),(-30,30),(-34,50)],3.4,mix(sk,'#fff0e0',.5),.9,0,False); g.ln([(-37,8),(-27,30),(-31,50)],2,d,.8,0,False)
    if huad: [g.f(circ(19+9*cos(a*1.571+.785),-54+9*sin(a*1.571+.785),4.2),'#d8202a') for a in range(4)]; g.leaf(circ(19,-54,3))
    # mouth
    mx,my=24,(60 if not fem else 57) if not kid else 58; my+=long*my; lip=lipc or ('#a8281e' if not fem else '#c81e2a')
    if mouth in('open','shout','laugh'):
        q={'open':(15,12),'shout':(20,20),'laugh':(25,14)}[mouth]; up=7 if mouth=='laugh' else -2; M=cr([(mx-q[0],my-up),(mx,my-4),(mx+q[0]*.8,my-up),(mx+q[0]*.55,my+q[1]*.8),(mx,my+q[1]*1.1),(mx-q[0]*.6,my+q[1]*.8)]); g.f(M,'#3a0a0c'); g.clip(M); g.f(rect(mx-30,my-20,mx+30,my+2.5),'#fbf3e2'); g.f(circ(mx,my+q[1]*1.1,q[0]*.6,q[1]*.5),'#c2473a'); g.pop(); g.c.drawPath(M,g._p(lip,1,4.2))
    else:
        s={'calm':0,'smile':6,'grim':-5,'sad':-7,'smirk':4}[mouth]; w0=19 if fem or kid else 22
        if fem or kid: g.f(cr([(mx-w0,my-s*.8),(mx-5,my-6),(mx,my-4),(mx+5,my-6),(mx+w0*.8,my-s*(.8 if mouth!='smirk' else 1.6)),(mx,my+8)]),lip)
        else: g.f(cr([(mx-w0*.55,my+4),(mx,my+3),(mx+w0*.45,my+4),(mx,my+11)]),mix(lip,sk,.35))
        g.ln([(mx-w0-2,my-s),(mx-6,my+1),(mx+5,my+1),(mx+w0*.8+2,my-s*(1 if mouth!='smirk' else 1.9))],4,'#4a100c',1,0,False)
    if must or beard: g.push(0,60*long*(1 if long>0 else 1.2))
    if must: 
        for a in((-1,(18,48),(-4,51),(-20,68+6*must)),(1,(30,48),(46,51),(56,68+6*must))): g.f(brush(a[1:],10+3*must,.7,.0),hair)
    if beard:
        L=beard; g.f(cr([(8,80),(40,80),(38,100),(28,100+42*L),(20,100+62*L),(8,100+38*L)]),hair); 
        for i in range(4): g.ln([(14+i*6,88),(16+i*4,100+20*L),(19+i*1.5,100+(44-3*i)*L)],1.8,GOLD if hair==INK else '#8b8490',.6,0,hair==INK)
    if must or beard: g.pop()
    if ear: g.leaf(circ(-68,38,6)); g.body(limb([(-68,44),(-68,66)],[5,8]),ear,GOLD,2,.3)
    if snot: g.f(limb([(28,44),(29,50),(28,54+8*snot)],[2.5,4,5]),'#a9c46a')
    if tear: 
        for a,b in((-16,18),(46,16)): v=(tear*1.3)%1; g.ln([(a,ey+10),(a-3,ey+10+30*min(1,tear))],3.4,'#dff0ff',.8,0,False); g.f(cr([(a-3,ey+8+44*v),(a-9,ey+22+44*v),(a-3,ey+29+44*v),(a+3,ey+22+44*v)]),'#e8f6ff',1,None,0,.35)
    g.pop()
def plait(g,P,w,c,t=0.):
    n=len(P); q=limb(P,[w*.56]*(n-1)+[w*.4],8); g.f(q,c); g.c.drawPath(q,g._p(GOLD,.8,max(1.3,w*.1)))
    for i in range(n-1):
        (a,b),(u,v)=P[i],P[i+1]; m=max(1,int(hypot(u-a,v-b)/(w*.95)))
        for j in range(m): q=(j+.5)/m; X=a+(u-a)*q; Y=b+(v-b)*q; g.ln([(X-w*.42,Y-w*.25),(X,Y+w*.2),(X+w*.42,Y-w*.25)],max(1.4,w*.13),GOLD,.75)
def headgear(g,x,y,k,kind,flip=1,rot=0.,c=CINN,t=0.,hair=INK):       # laid over a face of the same size and place
    g.push(x,y,rot,k,flip)
    if kind=='helm':
        g.ln([(4,-190),(-20,-240),(-70,-250+8*sin(t*3)),(-120,-216+14*sin(t*3+1))],34,CINN,1,0,False); g.ln([(4,-190),(-16,-232),(-64,-240+8*sin(t*3)),(-110,-212+14*sin(t*3+1))],5)
        g.body(cr([(-74,-40),(-86,0),(-84,60),(-66,104),(-40,92),(-46,40),(-50,-20)]),c,GOLD,4,.5); g.pat(cr([(-74,-40),(-86,0),(-84,60),(-66,104),(-40,92),(-46,40),(-50,-20)]),'scale',.9,.9); P=cr([(-80,-46),(-76,-104),(-40,-150),(-4,-172),(4,-196),(12,-172),(46,-146),(70,-100),(72,-46),(0,-60)]); g.body(P,'#cfc9ba',GOLD,5,.55,.4,26); g.clip(P); [g.ln([(4,-190),(a*.8,-120),(a,-50)],5,GOLD,.9) for a in(-50,-22,8,36,60)]; g.pop()
        g.body(limb([(-84,-50),(0,-66),(76,-50)],[13,15,12]),c,GOLD,4,.4); g.leaf(join(*[circ(a,-62+abs(a)*.12,4) for a in(-60,-36,36,56)])); sun(g,10,-92,17,t,CINN,12); g.leaf(skia.Op(circ(10,-122,15),circ(10,-129,14),skia.kDifference_PathOp),1,0,SILV,1)
    elif kind=='khan':
        P=cr([(-70,-70),(-64,-120),(-30,-160),(2,-184),(34,-160),(64,-120),(66,-68),(0,-80)]); g.body(P,c,GOLD,4.5,.5); g.pat(P,'cloud',.7,.9); g.body(limb([(-84,-58),(-40,-78),(4,-84),(44,-78),(78,-56)],[20,25,27,24,18]),'#4a2a1c',GOLD,3.4,.5,.2); [g.ln([(a,-92+abs(a)*.25),(a+3,-74+abs(a)*.2)],3,'#9a6a48',.8,0,False) for a in range(-70,72,12)]; g.leaf(circ(2,-190,10)); g.body(circ(4,-80,13),TURQ,GOLD,3.4,.3,.5,4)
    elif kind=='crown':
        g.body(limb([(-76,-56),(0,-74),(70,-54)],[11,13,11]),DCIN,GOLD,4,.4)
        for a,b,h in((-62,-62,50),(-32,-72,66),(4,-76,86),(38,-70,66),(62,-60,48)): Q=cr([(a-15,b),(a-19,b-h*.4),(a,b-h),(a+19,b-h*.4),(a+15,b)]); g.leaf(Q,1); g.f(circ(a,b-h*.36,7),(CINN if a%4 else TURQ)); g.leaf(circ(a,b-h*.36,7),1,2)
        [g.leaf(circ(a,-58+abs(a)*.05,3.5)) for a in range(-60,64,12)]
    elif kind=='queen':       # tall hat, pearl strings, plaits
        for s,a in((-1,-66),(1,60)): P=limb([(a,-30),(a+s*16,20),(a+s*8,96),(a+s*4,150)],[13,14,10,8]); g.body(P,hair,GOLD,2.6,.2,.05); [g.leaf(circ(a+s*(13-abs(j-1)*4),4+j*36,8 if j%2 else 6)) for j in range(4)]; [g.f(circ(a+s*(13-abs(j-1)*4),4+j*36,3.6),CORAL) for j in range(4)]
        P=cr([(-52,-74),(-44,-126),(-20,-160),(6,-178),(28,-158),(48,-124),(52,-72),(0,-86)]); g.body(P,c,GOLD,4.5,.5); g.pat(P,'flower',.6,.9); g.body(limb([(-72,-54),(0,-80),(64,-52)],[14,17,13]),'#2a1a14',GOLD,3.6,.3); g.leaf(circ(6,-186,9)); g.f(circ(6,-186,5),CORAL); P=skia.Path()
        for a in(-48,-30,-12,8,28,46): P.addPath(cr([(a,-60),(a,-48),(a,-40+4*sin(t*2+a))],False))
        g.leaf(P,.9,3); [g.f(circ(a,-39+4*sin(t*2+a),4.4),CONCH) for a in(-48,-30,-12,8,28,46)]
    elif kind in('hair','short'):        # loose or knotted hair, for the boy and for people at home
        g.f(cr([(-68,20),(-74,-40),(-56,-92),(-8,-110),(44,-92),(62,-44),(40,-66),(6,-74),(-34,-62),(-50,-26),(-54,10)]),hair); [g.ln([(-60+i*14,-70-abs(3-i)*-4),(-54+i*12,-96),(-20+i*8,-104)],2,GOLD,.45) for i in range(7)]
    elif kind=='knot':
        g.f(cr([(-66,10),(-72,-44),(-54,-92),(-8,-108),(44,-90),(60,-52),(30,-74),(-10,-76),(-44,-52),(-54,-10)]),hair); g.f(cr([(-14,-100),(-26,-132),(-6,-150),(16,-138),(12,-104)]),hair); g.body(limb([(-16,-106),(12,-108)],[6,6]),CINN,GOLD,2.4,.3); g.ln([(-8,-112),(-14,-134),(0,-144)],2,GOLD,.6); g.f(brush([(-60,0),(-72,30),(-66,64)],9,.6,0),hair)
    elif kind=='tuft':
        g.f(cr([(-52,-58),(-30,-90),(6,-99),(40,-84),(30,-80),(0,-88),(-34,-70)]),hair,.35); [g.f(brush([(4+i*5,-92),(2+i*9,-116),(12+i*13+4*sin(t*3+i),-132+abs(i)*7)],11,.8,0,6),hair) for i in range(-2,3)]; g.body(limb([(-6,-97),(16,-97)],[5,5]),CINN,GOLD,2,.3)
    elif kind=='flame':
        r=rn(5); P=[cr([(-66,8),(-74,-44),(-54,-92),(-8,-108),(44,-90),(62,-48),(34,-62),(-6,-58),(-44,-44),(-52,-8)])]
        for i in range(17): a=-2.9+i*.17; P.append(brush([(62*cos(a),-34+62*sin(a)),(84*cos(a)+4,-36+84*sin(a)),(100*cos(a+.12)+r.uniform(-8,8),-34+(100+r.uniform(-4,16))*sin(a+.12))],20,.8,0,6))
        g.f(union(*P),hair); [g.f(brush([(-46+i*20,-66),(-40+i*19,-46),(-46+i*20,-30-3*(i%2))],10,.7,0,6),hair) for i in range(5)]
    elif kind=='fur':
        P=cr([(-62,-76),(-52,-126),(4,-152),(56,-122),(62,-74),(0,-86)]); g.body(P,c,GOLD,4,.5); g.body(limb([(-80,-50),(-40,-74),(4,-80),(44,-74),(74,-48)],[20,24,25,23,17]),'#c9b28c',INK,3,.5,.3); [g.ln([(a,-92+abs(a)*.28),(a+4,-66+abs(a)*.22)],3,'#7a5c3c',.8,0,False) for a in range(-72,72,9)]; g.f(circ(4,-156,10),CINN); g.leaf(circ(4,-156,10),1,3)
    elif kind=='lama':
        P=cr([(-70,-56),(-76,-100),(-50,-160),(0,-216),(30,-190),(58,-130),(66,-60),(0,-76)]); g.body(P,ORP,GOLD,4.5,.5); [g.ln([(-60+i*20,-66),(-46+i*17,-130),(0,-206)],4,GOLD,.8) for i in range(7)]; g.body(limb([(-76,-48),(0,-68),(70,-50)],[11,12,10]),CINN,GOLD,3.4,.4)
    elif kind=='messy':       # a boy: head shaved, unkempt forelock, two side tufts
        g.f(cr([(-66,0),(-70,-44),(-50,-88),(-6,-103),(42,-86),(60,-44),(30,-66),(-10,-68),(-46,-46)]),mix(hair,'#8a6a5a',.45),.55,None,3)
        P=[brush([(-18+i*9,-92),(-14+i*12+(i%3-1)*8,-74),(-22+i*14,-44-6*(i%2))],17,.8,0,6) for i in range(6)]+[brush([(-8+i*7,-96),(-14+i*12+3*sin(t*3+i),-120-6*(i%2)),(-26+i*18,-130+8*abs(i-2))],15,.8,0,6) for i in range(5)]
        for s_,a in((-1,-62),(1,56)): P+=[brush([(a,-46+j*8),(a+s_*(22+j*4),-52+j*17),(a+s_*(36-j*3),-40+j*28)],15,.8,0,6) for j in range(4)]
        U=union(*P); g.f(U,hair); g.c.drawPath(U,g._p(GOLD,.55,1.8)); [g.ln([(-10+i*12,-90),(-6+i*13,-70)],2,GOLD,.4) for i in range(4)]; [g.body(limb([(a-4,-44),(a+4,-24)],[5,5]),CINN,GOLD,2,.3) for a in(-68,62)]
    elif kind=='kegul':       # men of the empire: shaved crown, forelock, looped plaits behind the ears
        g.f(cr([(-66,0),(-70,-44),(-50,-88),(-6,-103),(42,-86),(60,-44),(30,-70),(-10,-72),(-46,-50)]),mix(hair,'#8a6a5a',.4),.45,None,3)
        g.f(cr([(-12,-90),(10,-99),(36,-88),(34,-62),(28,-50),(22,-60),(14,-46),(8,-60),(-2,-52),(-4,-66)]),hair); [g.ln([(-2+i*9,-90),(0+i*9,-62)],2,GOLD,.45) for i in range(4)]
        g.f(cr([(-52,-72),(-74,-40),(-72,8),(-58,-8),(-50,-38)]),hair)
        L=[(-66,4),(-92,18),(-104,52),(-92,86),(-70,82),(-62,52),(-66,24)]; plait(g,L,17,hair,t); g.body(limb([(-72,2),(-58,8)],[6,6]),c,GOLD,2,.3)
    elif kind=='boqta':       # married noblewoman: a tall silk-covered column that widens at the top, feathers, pearls
        for s_,a in((-1,-64),(1,58)):
            q=[(a+s_*(6+2*sin(t*2+j)),-30+j*21) for j in range(7)]; g.ln(q,2.4,GOLD); [g.f(circ(*p,6.4 if j%3 else 8),CONCH if j%3 else CORAL) for j,p in enumerate(q)]; g.leaf(circ(q[-1][0],q[-1][1]+13,8))
        K=cr([(-72,-20),(-74,-60),(-44,-98),(4,-106),(48,-92),(66,-56),(62,-30),(40,-58),(4,-68),(-34,-58),(-56,-26)]); g.body(K,mix(c,'#1a0a0a',.45),GOLD,3.6,.4)
        for i in range(5): z=-26+i*13; g.ln([(4+z*.35,-268),(4+z*.9+4*sin(t*2+i),-306),(z*1.7+8*sin(t*2+i),-338-10*(2-abs(i-2)))],4,JADE,1,0,False); g.leaf(circ(z*1.7+8*sin(t*2+i),-340-10*(2-abs(i-2)),8)); g.f(circ(z*1.7+8*sin(t*2+i),-340-10*(2-abs(i-2)),4.4),LAPIS)
        P=poly([(-22,-92),(-20,-190),(-46,-262),(-40,-274),(48,-274),(54,-262),(30,-190),(32,-92)]); g.body(P,c,GOLD,4.5,.5); g.pat(P,'flower',.6,.95)
        g.body(limb([(-46,-266),(54,-266)],[9,9]),c,GOLD,3,.3); [g.f(circ(-40+i*15,-266,4.4),CONCH) for i in range(7)]; g.body(limb([(-24,-188),(34,-188)],[7,7]),LAPIS,GOLD,2.6,.3)
        g.leaf(circ(5,-226,17)); g.body(circ(5,-226,11),CORAL,GOLD,2.4,.4); [g.f(circ(5+21*cos(j*.785),-226+21*sin(j*.785),3.6),CONCH) for j in range(8)]
        g.body(limb([(-70,-52),(0,-78),(62,-50)],[9,11,9]),c,GOLD,3,.4); [g.f(circ(a,-76+abs(a)*.38,4.6),CONCH) for a in range(-56,60,14)]
    elif kind=='braids':      # married woman at home: middle parting, two plaits, silver band with cheek strings
        for s_,a in((-1,-60),(1,54)): plait(g,[(a,-34),(a+s_*17,16),(a+s_*13,84),(a-s_*2,146),(a-s_*6,196)],17,hair,t); g.body(limb([(a-s_*4,176),(a-s_*8,232)],[10,8]),c,GOLD,2.4,.4)
        g.f(cr([(-68,10),(-76,-42),(-56,-92),(-8,-108),(44,-92),(64,-44),(58,-8),(48,-44),(22,-84),(-12,-52),(-50,-24)]),hair); g.ln([(20,-100),(20,-84)],3,'#caa07a',.9,0,False); [g.ln([(-60+i*12,-60+i*-6),(-30+i*9,-88)],2,GOLD,.4) for i in range(5)]
        g.body(limb([(-70,-44),(0,-84),(62,-46)],[8,9,8]),SILV,GOLD,2.6,.3); g.body(circ(18,-80,11),TURQ,GOLD,2.6,.3); [g.f(circ(a,-83+abs(a+2)*.55,4.6),CORAL) for a in(-50,-32,-14,42)]
        for s_,a in((-1,-68),(1,60)):
            for j in range(3): x0=a+s_*j*7; g.ln([(x0,-34),(x0,12+j*6)],2,SILV); [g.f(circ(x0,-28+i*12,3.8),CORAL if (i+j)%2 else CONCH) for i in range(4)]
    elif kind=='girl':        # unmarried: many thin plaits, forelock, small round cap with a red tassel
        for s_,a in((-1,-62),(1,54)):
            for j in range(4): plait(g,[(a-s_*j*4,-34),(a+s_*(20-j*9),20),(a+s_*(22-j*11),84),(a+s_*(16-j*10)+4*sin(t*2+j),146+j*7)],8,hair,t); g.f(circ(a+s_*(16-j*10)+4*sin(t*2+j),152+j*7,6),[CORAL,TURQ,CONCH,CORAL][j])
        g.f(cr([(-66,8),(-74,-42),(-56,-90),(-8,-106),(44,-90),(62,-44),(56,-10),(46,-46),(-46,-46),(-54,-10)]),hair); [g.f(brush([(-34+i*13,-72),(-33+i*13,-52),(-36+i*13,-37-3*(i%2))],14,.8,0,5),hair) for i in range(7)]
        P=cr([(-62,-66),(-54,-114),(-22,-138),(8,-143),(38,-134),(58,-108),(60,-64),(0,-80)]); g.body(P,c,GOLD,4,.5); g.pat(P,'flower',.55,.9); g.body(limb([(-70,-58),(0,-79),(66,-56)],[11,13,11]),'#1a1420',GOLD,3,.3); [g.f(circ(a,-77+abs(a)*.3,4.4),CONCH if a%28 else CORAL) for a in range(-56,60,14)]
        g.leaf(circ(6,-148,8)); [g.ln([(6,-150),(-20+i*2,-156+i*3),(-52+i*5,-122+i*4+3*sin(t*3+i))],3.4,CINN,1,0,False) for i in range(6)]
    elif kind=='scarf':       # old herdswoman: cloth tied round the head, two plain plaits
        for s_,a in((-1,-58),(1,52)): plait(g,[(a,-20),(a+s_*14,30),(a+s_*8,92),(a+s_*2,150)],13,hair,t); g.ln([(a+s_*2,146),(a-s_*2,166)],6,'#8a3a2a',1,0,False)
        g.f(cr([(-66,8),(-72,-40),(0,-80),(60,-42),(54,-10),(44,-42),(20,-60),(-14,-46),(-52,-16)]),hair)
        P=cr([(-74,-34),(-72,-84),(-34,-118),(10,-120),(50,-100),(66,-46),(24,-66),(-20,-64)]); g.body(P,c,GOLD,3.4,.5); [g.ln(q,2.2,GOLD,.6) for q in([(-66,-48),(-20,-84),(56,-70)],[(-64,-66),(-10,-102),(44,-94)])]; g.body(cr([(-70,-46),(-104,-30),(-112,4),(-92,-6),(-84,18),(-72,-20)]),c,GOLD,2.6,.5)
    elif kind=='dagina':      # heavenly woman: high looped knot, leaf diadem, long loose locks
        for s_,a in((-1,-62),(1,54)): g.f(brush([(a,-40),(a+s_*26,30),(a+s_*14,100),(a+s_*38+6*sin(t*2),180)],24,.8,0),hair); g.ln([(a,-30),(a+s_*24,40),(a+s_*14,104),(a+s_*34+6*sin(t*2),170)],2.2,GOLD,.6)
        g.f(cr([(-68,4),(-74,-44),(-54,-92),(-8,-108),(44,-92),(62,-44),(54,-12),(40,-60),(16,-78),(-30,-62),(-52,-18)]),hair); K=cr([(-22,-96),(-44,-136),(-22,-178),(6,-160),(34,-180),(52,-138),(28,-98)]); g.body(K,hair,GOLD,3.4,.2,.05); g.leaf(circ(5,-140,11)); g.f(circ(5,-140,6.5),TURQ)
        for a,h in((-46,26),(-22,36),(4,50),(30,38),(52,26)): b=-78+abs(a-4)*.35; g.leaf(cr([(a-11,b),(a-13,b-h*.45),(a,b-h),(a+13,b-h*.45),(a+11,b)])); g.f(circ(a,b-h*.35,5),c)
        g.body(limb([(-68,-50),(0,-78),(62,-50)],[6,7,6]),c,GOLD,2.6,.3)
    elif kind=='cnlady':      # Chinese princess: smooth hair, two high loops, gold pins and flowers, hanging beads
        g.f(cr([(-66,12),(-76,-42),(-56,-94),(-8,-110),(44,-94),(64,-44),(56,-6),(46,-50),(20,-80),(-20,-62),(-52,-20)]),hair)
        for a,b,r_ in((-34,-142,.0),(42,-140,.0)): g.ln([(a*.35,-100),(a-24,-134),(a-12,-182),(a+18,-180),(a+22,-136),(a*.6,-102)],3,hair,1,0,False); LP=limb([(a*.35,-98),(a-24,-134),(a-12,-182),(a+18,-180),(a+22,-136),(a*.6,-100)],[10,10,11,11,10,10],8); g.f(LP,hair); g.c.drawPath(LP,g._p(GOLD,.9,2.4))
        for a,b,c_ in((-44,-90,PINK),(4,-112,CINN),(46,-88,PINK)): [g.f(circ(a+9*cos(j*1.257),b+9*sin(j*1.257),7),c_) for j in range(5)]; g.leaf(circ(a,b,5))
        for s_,a in((-1,-60),(1,58)): g.leaf(limb([(a,-84),(a+s_*34,-96)],[3,5])); [g.f(circ(a+s_*34+2*sin(t*3+j),-84+j*13,4.6),JADE if j%2 else CONCH) for j in range(5)]
    elif kind=='mian':        # Chinese emperor: flat board with bead strings
        g.f(cr([(-66,8),(-72,-44),(0,-80),(60,-44),(54,-56),(-52,-20)]),hair); P=cr([(-66,-52),(-60,-112),(4,-128),(56,-110),(62,-50),(0,-70)]); g.body(P,'#1a1622',GOLD,4,.4); g.pat(P,'lat',.6,.7); g.leaf(limb([(-74,-88),(70,-86)],[4,4]))
        B=poly([(-92,-146),(88,-158),(104,-138),(-108,-126)]); g.body(B,c,GOLD,4,.5)
        for x0,x1,y0 in((56,102,-138),(-106,-70,-128)):
            for i in range(5): a=x0+(x1-x0)*i/4; g.ln([(a,y0),(a+3*sin(t*2+i),y0+78)],1.8,GOLD); [g.f(circ(a+3*sin(t*2+i)*j/5,y0+8+j*15,5),[CINN,CONCH,JADE][(i+j)%3]) for j in range(5)]
    elif kind=='sea':         # daughter of the water spirits: silver diadem with fins and coral, hair in one high tail
        g.ln([(-16,-120),(-60,-150),(-104,-110),(-118,-20),(-104,70+6*sin(t*2)),(-124,140+10*sin(t*2))],30,hair,1,0,False); PT=limb([(-16,-112),(-58,-146),(-98,-106),(-110,-20),(-100,70+6*sin(t*2)),(-122,150+10*sin(t*2))],[10,17,18,17,13,2],8); g.body(PT,hair,GOLD,3,.2,.05); [g.ln([(-20,-126+i*6),(-60,-156+i*8),(-100+i*4,-106),(-112+i*5,-16),(-102+i*4,70)],2.2,GOLD,.5) for i in range(3)]
        g.f(cr([(-66,8),(-74,-44),(-54,-92),(-8,-110),(44,-92),(62,-44),(56,-14),(44,-56),(12,-74),(-34,-60),(-52,-18)]),hair); g.body(limb([(-30,-112),(4,-122)],[11,11]),SILV,GOLD,2.6,.4)
        for s_ in(-1,1): [g.body(cr([(s_*(56-j*3)+2,-46-j*8),(s_*(80-j*10)+2,-60-j*20),(s_*(122-j*18)+2,-92-j*30),(s_*(96-j*14)+2,-52-j*20),(s_*(66-j*6)+2,-34-j*8)]),TURQ,SILV,2.6,.4) for j in range(3)]
        g.body(limb([(-70,-46),(0,-74),(64,-46)],[8,12,8]),SILV,GOLD,3,.5); g.ln([(4,-74),(4,-110),(-8,-134)],7,CORAL,1,0,False); g.ln([(4,-96),(20,-116),(20,-132)],6,CORAL,1,0,False); g.ln([(4,-86),(-14,-104)],5,CORAL,1,0,False); g.body(circ(4,-76,12),CONCH,GOLD,2.6,.2)
    elif kind=='hawk':        # blue steel helmet with a hawk's wings
        P=cr([(-74,-40),(-86,0),(-84,60),(-66,104),(-40,92),(-46,40),(-50,-20)]); g.body(P,c,GOLD,4,.5); g.pat(P,'scale',.9,.9)
        for s_ in(-1,1):
            for j in range(5): g.body(cr([(s_*58,-62-j*4),(s_*(108-j*9),-104-j*22),(s_*(112-j*13),-136-j*22),(s_*(80-j*8),-96-j*15)]),'#ffffff' if j%2 else '#d8b880',GOLD,2.4,.12,.3)
        P=cr([(-78,-46),(-74,-100),(-38,-138),(4,-152),(46,-136),(70,-98),(72,-46),(0,-62)]); g.body(P,'#5a7aa8',GOLD,5,.5,.4,22); g.pat(P,'lat',.6,.5); g.body(cr([(-10,-148),(4,-190),(18,-148)]),SILV,GOLD,3,.3); g.body(limb([(-84,-50),(0,-66),(76,-50)],[13,15,12]),SILV,GOLD,4,.4); g.leaf(cr([(-14,-86),(4,-112),(22,-86),(6,-60)])); g.f(circ(4,-86,7),LAPIS)
    elif kind=='steel':       # plain soldier's helmet, short horsehair tuft
        P=cr([(-74,-40),(-84,0),(-80,56),(-62,92),(-42,80),(-46,36),(-50,-20)]); g.body(P,'#4a3428',GOLD,4,.4); g.pat(P,'lat',.8,.6)
        P=cr([(-76,-46),(-70,-98),(-30,-140),(4,-164),(38,-138),(66,-96),(70,-46),(0,-60)]); g.body(P,'#8a8478',GOLD,4.5,.45,.4,22); g.ln([(4,-164),(4,-60)],4,GOLD,.8); g.body(limb([(-80,-50),(0,-64),(74,-50)],[11,13,10]),c,GOLD,3.6,.4); [g.ln([(4,-166),(-8+i*6,-192),(-22+i*11+4*sin(t*3+i),-172)],5,c,1,0,False) for i in range(5)]
    elif kind=='fox':         # Цотон: sharp crooked hat, fox fur brim, ear flaps
        P=cr([(-58,-72),(-54,-120),(-34,-176),(-52,-228),(-14,-206),(26,-150),(56,-108),(60,-72),(0,-86)]); g.body(P,c,GOLD,4,.5); g.pat(P,'lat',.6,.8); g.f(circ(-54,-230,11),CORAL)
        for q in(cr([(-84,-52),(-98,4),(-84,56),(-62,34),(-58,-30)]),cr([(66,-52),(78,-20),(68,12),(56,-14)])): g.body(q,'#c8642a',INK,3,.5,.3)
        g.body(limb([(-84,-54),(-40,-80),(4,-86),(44,-80),(76,-52)],[21,25,26,23,17]),'#c8642a',INK,3,.5,.3); [g.ln([(a,-98+abs(a)*.28),(a+5,-68+abs(a)*.22)],3,'#5a2410',.8,0,False) for a in range(-74,72,9)]
    elif kind=='bald': g.f(cr([(-60,-40),(-40,-84),(0,-99),(38,-84),(20,-90),(-20,-86)]),'#ffffff',.14)
    g.pop()
