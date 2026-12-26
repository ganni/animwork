# Jangar, e7: Altan Tseej sees it, the crowded door, and Savar (Ovla, 1908: the 6,012 heroes, crowding in the jade and silver door, get out with
# difficulty; Jangar isn't named among them. Savar the Heavy-handed, who can hardly hold his mare Kureng Galzan, bows at Jangar's left stirrup and asks
# for a race to the white mountain. "Agreed!" says Jangar. The column of dust over Savar is red).
from stage import *; from e3 import Rider,gal
C1=5.75; C2=C1+6.5; VO=(('e7a',.5),('e7b',C1+.4),('e7c',C2+.45))
REDD='#c2553c'
N7=1.9                                 # a cut inside the first shot, from his face to what he sees
def mount(f,G,who,x,y,t,k,lean=.20,ph=0.,**kw):   # any hero on a baked galloping horse
    X,Y,r,a=gal(f,G,x,y,t,k,ph); return who.draw(f,X,Y,.92*k*.9,t,1,h=0,ride=True,lean=lean+.05*sin(a+3.3),feet=((40,108),(0,0)),frot=(-.1,0),**{**dict(hands=((44,38),(66,34))),**kw})
def column(f,x,y,t,k,h=8,seed=0,a=1.): reddust(f,x,y,t,k,h=h*60,back=h*34,seed=seed,a=a)      # seen from far away: the red dust stands high over her, and leans back
class Host:                             # the others on galloping horses, each with a cape of their own colour
    WHO=dict(jangar=('aranzal',RED,RED),khongor=('grey',BLUE,RED),gumbe=('black',GREEN,GREEN),mingyan=('gold',PURP,PURP))
    def __init__(s): s.r={n:(gallop(c,None,dead=True,sadc=sd,tag='h7'+n),P(n),cp) for n,(c,sd,cp) in s.WHO.items()}
    def draw(s,f,n,x,y,t,k,ph=0.,**kw): G,p,cp=s.r[n]; return mount(f,G,p,x,y,t,k,ph=ph,**{**dict(hands=((44,38),(62,-14)),hold=(None,(SPEAR,.28)),back=(cloak(t,cp,1.,ph=ph),),feel='grit',nod=-.04),**kw})
class Fade:                             # the same drawing, coming in from nothing, in the light of what he sees
    def __init__(s,f,a,mul): s.f,s.a,s.mul=f,a,mul
    def b(s,sp,x=0,y=0,k=1.,rot=0.,a=1.,mul=None,**kw): s.f.b(sp,x,y,k,rot,a=a*s.a,mul=s.mul,**kw)
class Scene(Film_):
    DUR=C2+5.; CUTS=(N7,C1,C2)
    CAPS=(('Алсаас мэргэн Алтан Цээж Саналыг\nдайсны дунд ганцаараа байхыг харав.',.5,C1),('Баатрууд үүдээр зэрэг\nгарах гэж чихцэлдэнэ.',C1+.4,C1+4.6),('Савар бүгдийнх нь өмнө,\nулаан тоос манарган давхина.',C2+.45,C2+4.7))
    def make(s):
        s.H=palacehall(); s.TC=P('tseej',q=4.); s.host=Host(); s.T,s.S,s.V,s.K,s.G,s.M,s.J=(P(n) for n in('tseej','sanal','savar','khongor','gumbe','mingyan','jangar')); s.foe=Foes(); s.R=Rider(); s.R.F.gear=load(TORN); s.dr=cine.near('drape','#3a0f1c'); s.ge=cine.near('grass','#1c2a38'); s.gg=cine.near('grass','#4a3a14')
        def vis(c):                      # what he sees: a round of night, the white mountain, spears all around
            c.fill(circ(0,0,236),'#23305e',GOLD,12,h=14,r=26,tex='silk'); c.fill(cr([(-198,110),(-150,-30),(-104,-104),(-48,-160),(12,-206),(70,-156),(124,-98),(160,-24),(202,104),(150,180),(0,222),(-150,180)]),'#dcd8ec','#8f82b4',5,h=10,r=22); c.fill(cr([(-40,-160),(12,-206),(62,-158),(34,-146),(12,-160),(-14,-144)]),'#ffffff','#8f82b4',3,h=6,r=9)
            c.fill(cr([(-108,-26),(-102,-74),(-62,-116),(4,-132),(74,-118),(112,-74),(116,-26),(4,-18)]),'#120d20','#5d5488',5,h=3,r=12)        # the cave they lie in
            for q,y in((-150,-120),(160,-120),(-96,-176),(112,-172)): c.fill(circ(q,y,4),IV,h=2,r=3)
        s.vis=mk('e7vis3',560,560,280,280,vis,1.3); s.halo=mk('e7halo',640,640,320,320,lambda c:[c.cord(circ(0,0,262),5,GOLD,True)]+[c.cord(spiral(280*cos(q),280*sin(q),16,1.3,q),4,GOLD) for q in np.arange(0,6.2,pi/8)],1.2)
        s.B=bg('#141a44','#5c4c88',key='e7night',y0=0,y1=780)      # it is the night between e6 and e7b, here too
        def wall(c):                     # the palace front: yellow and motley, with the jade and silver door
            c.fill(np.array([(-900,0),(-900,-640),(900,-640),(900,0)],float),'#d9a02e',RED,8,h=10,r=30)
            for x in(-760,-420,420,760): c.fill(np.array([(x-34,0),(x-34,-640),(x+34,-640),(x+34,0)],float),'#b8322a',GOLD,6,h=14,r=28,tex='silk'); [c.cord(spiral(x,y,20,1.4,0,1),5,GOLD) for y in range(-590,-20,90)]
            for x in(-590,590): c.fill(np.array([(x-100,-150),(x-100,-440),(x+100,-440),(x+100,-150)],float),TURQ,GOLD,6,h=9,r=18,tex='silk'); [c.cord([(x+q,-150),(x+q,-440)],5,GOLD) for q in(-50,0,50)]; [c.cord([(x-100,q),(x+100,q)],5,GOLD) for q in(-220,-295,-370)]
            meander(c,-880,860,-600,30,RED,6); c.fill(np.array([(-300,0),(-300,-560),(300,-560),(300,0)],float),'#1c1420',GREY,8,h=3,r=10)
        s.wall=mk('e7wall',1840,700,920,670,wall)
        def jamb(c):                     # jade posts and a silver lintel, in front of those who are stuck
            for q in(-1,1):
                c.fill(np.array([(q*250,0),(q*250,-600),(q*330,-600),(q*330,0)],float),'#4fae8a','#dfe5ea',7,h=16,r=26,tex='silk',gloss=1.); [c.cord(spiral(q*290,y,22,1.4,0,q),5,'#dfe5ea') for y in range(-520,-30,86)]
            c.fill(cr([(-370,-560),(-370,-640),(-180,-676),(0,-716),(180,-676),(370,-640),(370,-560),(0,-584)]),'#cfd6de','#2f8a6a',7,h=16,r=26,tex='silk',gloss=1.); c.fill(circ(0,-640,26),'#4fae8a',GOLD,5,h=11,r=16,tex='silk',gloss=1.); [c.cord(spiral(x,-624,18,1.4,0,1 if x>0 else -1),4.5,'#2f8a6a') for x in(-230,-120,120,230)]
        s.jamb=mk('e7jamb',800,760,400,730,jamb); s.hd=[P(n) for n in('folk','elder','singer','shigshirge')]
        s.bay=gallop('bay',None,dead=True,sadc=DRED,tag='e7'); s.oth=[('jangar',1210,.86,3),('khongor',1060,.80,11),('gumbe',900,.76,20),('mingyan',760,.72,7)]; s.mt=mountain(900,560,'#dcd8ec','#8f82b4','#ffffff',seed=4); s.B2=bg('#1e2856','#d8907c',key='e7n',y0=0,y1=790); s.g1=hills('#46507a','#9a90b0',60,9); s.g2=hills('#2c3458','#6a6a94',34,5,n=2); s.moon=moonp(56); s.gn=cine.near('grass','#141a34')      # they have ridden all night: the first light of the morning he waits for
    def sees(s,f,t):
        near=t<N7; f.cam=cams(t,(0,700,336,2.1),(N7,706,330,2.25),(N7,930,440,1.12),(C1,960,430,1.24)); f.b(s.H,0,0); a=0. if near else float(ss(N7+.05,N7+.75,t)); X,Y=1270,362
        if a>0:
            z=.33+.60*a; f.b(s.halo,X,Y,z,t*.08,a=a,sh=.3); f.b(s.vis,X,Y,z,0,a=a,sh=.45)
            if a>.6:                     # Sanal by his horse, small and alone, and the spears below
                q=float(ss(.6,1.,a)); k=.44; Fq=Fade(f,q,(.86,.90,1.06)); hx_,hy_=X+22,Y-34; s.R.F.carry(Fq,hx_-62*k-34*k,hy_-92*k,k,.44+.03*sin(t*1.8),((hx_-108*k,hy_),(hx_-20*k,hy_)),(0,0),hrot=0.,neck=.90+.012*sin(t*2.5),eye='shut',face='worn',nod=.20,tail=.5,sq=.82,lie=(hx_,hy_-8*k,0.,0.,0.),grab=(0.,0.),pat=8*sin(t*2.1))
                for i in range(8): F=1 if i<4 else -1; s.foe.v(i).draw(f,X+(-168+i*38 if i<4 else 54+(i-4)*38),Y+150+(i%3)*9-(8 if i in(0,7) else 0),.36,t+i,F,h=146,lean=.06+.04*sin(t*5+i),hands=((-30,30),(58,-34)),hold=(None,(SPEAR,.30+.05*sin(t*4+i))),feel='grit',a=q,mul=(.8,.84,1.05))
        up=float(ss(.35,.95,t)); pt=float(ss(3.7,4.15,t)); w=s.TC if near else s.T; w.draw(f,640,806,1.62,t,1,h=150,lean=.04-.08*up*(1-pt)+.05*pt,nod=-.12*up*(1-pt),hands=((lerp(-47,-10,up),lerp(101,30,up)),(lerp(58,108,pt),lerp(-80+3*(1-up),-30,pt))),arms=(1,0),grip=(1,0),side=(-1,-1),feel='calm' if t<.9 else 'tender' if t<3.7 else 'shock',palm=(None,lerp(1.68,-1.5,pt))); w.arm_(1)      # this arm over his face: he shades his eyes
        s.edge(f,s.dr,(-70,470,1.,1),(1990,470,1.,-1)); return HALLL
    def crowd(s,f,t):
        u=t-C1; P0=3.35; v=u-P0; pop_=float(ss(P0,P0+.12,u)); st=(1-pop_)*float(ss(.35,.6,u)); jo=st*(sin(u*17)*4+sin(u*11+1)*5); f.cam=cams(u,(0,960,470,1.20),(P0,960,480,1.36),(P0+.55,1085,455,1.12),(P0+1.3,1165,440,1.20),(P0+3.2,1175,436,1.26)); c=f.cam; f.cam=(c[0]+shake(u,P0,14,.5),c[1],c[2]); G=796
        f.b(s.B,0,0); stars(f,t,9,34,330,.9); f.b(s.wall,960,G-10,1.,sh=.3,mul=(.74,.72,.92)); way=float(ss(.25,.95,v))       # way: those behind make way for their khan
        for i in (0,2,4,6,1,3,5): b_=float(ss(P0,P0+.8,u)); s.hd[i%4].draw(f,770+i*64+5*sin(u*7+i*2)*(1-b_)+(-46 if i<3 else 58 if i>3 else 96)*way,G+(4 if i%2 else -10)-abs(sin(u*6+i*1.7))*20*(1-b_),1.08 if i%2 else 1.02,t+i,1 if i<4 else -1,h=150,lean=.07*sin(u*8+i)*(1-b_)+.10*way,nod=.12*way,hands=((-40,lerp(-40,40,b_)),(50,lerp(-46,44,b_))),grip=(0,0),feel='calm' if way>.7 else 'shock' if b_>.3 else 'grit',mul=(.55,.52,.60),sh=.25)          # those behind them
        come=float(ss(0,.45,u)); L=[(s.M,-150,1.10,-1,.6),(s.G,142,1.16,-1,2.2),(s.K,52,1.20,1,.2),(s.V,-46,1.22,1,3.)]
        if v>0:                          # and Jangar comes out as a khan does: upright, when the door is free
            f.b(s.jamb,960,G-4,1.,0,sh=.45); a=float(ss(.30,1.25,v)); m,ft,fr,ri=walk(v,.42,2,30,.40); go=float(ss(1.95,2.25,v)); k=lerp(1.12,1.24,a); f_=float(ss(.18,.42,v)); q=lerp(.55,1.,a)
            s.J.draw(f,908+m*k*.9,lerp(G-8,G+10,a),k,t,1,h=150+ri,lean=.02+.05*go,nod=.04-.05*go,feet=ft,frot=fr,hands=((lerp(-47,-40,go),lerp(101,60,go)),(lerp(45,112,go),lerp(99,-26,go))),grip=(1,0),palm=(None,None if go<=0 else lerp(0,-1.5,go)),feel='calm',mul=(q,q*.98,min(1.,q*1.06)),a=f_)
        for j,(w,dx,k,F,p) in enumerate(L):  # four of them, in one door
            v_=max(0.,v); q=sin(u*(9+j)+p)*st; sq=st*(.5+.5*sin(u*13+p)); X=960+dx+jo+q*7; Y=G+6*(j>0)
            if v_<=0: a1=u*7+p; w.draw(f,X,Y-(1-come)*30,lerp(.9,1.,come)*k,t+p,F,h=146-7*sq,lean=.13*q+(-.0006*dx)*F*st*2,nod=.10*sin(u*8+p),feet=((-26,-7*max(0,sin(a1))),(24,-7*max(0,-sin(a1)))),hands=((-40+20*sin(a1),-60-34*sin(a1*.9)),(64+10*sin(a1*1.1),-52+34*cos(a1))),grip=(0,0),feel='pain' if (int(u*2.4+p)%2 and j!=1) else 'grit' if j!=1 else 'shock',blink=False); continue
            if w is s.V: continue
            d0=float(ss(0,.62,v_)); ge=float(ss(1.05+.14*j,1.75+.14*j,v_)); d=d0*(1-ge); dirx=(-350,40,-330)[j]; F=(-1,1,1)[j]; F=1 if j==0 and v_>1.4 else F; Yg=lerp(G+(18,30,50)[j],G+(2,2,16)[j],ge)     # they fall over one another, look round, and are on their feet again
            w.draw(f,X+dirx*d0,Yg-150*sin(pi*min(1,v_/.5))*.35,k,t+p,F,h=lerp(146+4*ge,46,d),lean=1.33*d,nod=lerp(0,-.35,d)-.25*float(ss(.9,1.3,v_))*(1-ge),feet=((lerp(-26,-74,d),0),(lerp(24,-40,d),0)),frot=(.9*d,.9*d),hands=((lerp(lerp(-40,30,d),-47,ge),lerp(lerp(-50,-30,d),101,ge)),(lerp(lerp(64,60,d),45,ge),lerp(lerp(-40,-60,d),99,ge))),grip=(0,0),feel='shock' if v_<.5 else 'warm' if ge>.6 else 'worn' if j!=1 else 'glad',blink=v_>.7,tw=max(.6,turnw(v_,1.4)) if j==0 else 1.)
        if v<=0: f.b(s.jamb,960+jo*.4,G-4,1.,.004*jo*.4,sh=.45)
        if v>0:                          # Savar is out; but first he turns round, bows and asks; and at his khan's sign he is gone
            r1=float(ss(.0,.62,v)); g=max(0.,v-2.42); gone=780*g*min(1.,g*2.6); x=lerp(934,1476,r1)+gone; run=(1-float(ss(.50,.66,v))) if v<1 else float(ss(2.42,2.55,v)); a1=v*11.7; F=1 if v<.86 or v>=2.36 else -1; bow=float(ss(1.0,1.35,v)*(1-ss(1.95,2.25,v)))
            s.V.draw(f,x,G+52-16*abs(sin(a1))*run,1.34,t,F,h=lerp(150,142,run)-12*bow,lean=lerp(.02,.30,run)+.50*bow,nod=.22*bow,feet=((lerp(-28,-46*sin(a1),run),-26*max(0,cos(a1))*run),(lerp(28,46*sin(a1),run),-26*max(0,-cos(a1))*run)),frot=(.3*sin(a1)*run,-.3*sin(a1)*run),hands=((lerp(lerp(-47,10,bow),-46-44*sin(a1),run),lerp(lerp(99,16,bow),26,run)),(lerp(lerp(45,22,bow),56+44*sin(a1),run),lerp(lerp(99,40,bow),14,run))),feel='grit' if run>.5 else 'calm',tw=max(.62,turnw(v,.86,2.36)),blink=False)
            burst(f,960,G,v/.8,1.1,9,'#e8d8a8'); burst(f,1484,G+50,(v-2.45)/.7,.6,7,'#e8d8a8')
        s.edge(f,s.ge,(70,940,1.,1),(1860,940,.95,-1)); return (960,470,800,1.20,.44,(1.,.96,1.04))
    def race(s,f,t):
        u=t-C2; f.cam=cams(u,(0,900,440,1.0),(4.3,1060,420,1.18)); f.b(s.B2,0,0); stars(f,t,5,26,330,.8); f.b(s.moon,470,150,1.,d=.2); f.b(s.mt,1560,790,1.,d=.35,mul=(.80,.78,.98)); strip(f,s.g1,t*260,742,.6); strip(f,s.g2,t*840,800); fr=float(ss(0,2.9,u))
        for n_,x,k,p in s.oth[::-1]: X=x-900*fr; y=640-20*(1-k); dust(f,X-50,y+146*k,t+p,k*.8,'#8a88a8'); s.host.draw(f,n_,X,y,t,k,p)
        x=lerp(960,1190,float(ss(0,3.2,u))); reddust(f,x-140,808,t,1.5,h=330,back=620,n=36); mount(f,s.bay,s.V,x,650,t,1.24,hands=((50,34),(82,14)),lean=.32,nod=-.10,feel='grit'); s.edge(f,s.gn,(1920-(t*2500)%2900,945,1.1,1)); return (1000,470,950,1.18,.62,(1.02,.97,1.06))
    def pic(s,f,t): return (s.sees if t<C1 else s.crowd if t<C2 else s.race)(f,t)
if __name__=='__main__': main(Scene)
