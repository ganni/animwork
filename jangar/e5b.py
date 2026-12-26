# Jangar, e5b: he drives the herd home through the dry land (Ovla, 1908: a heat, no water, no grass; his horse can hardly go on, and the khan's men are
# still behind them). At first he rides; then he goes on foot, to spare his horse; it stumbles. The white mountain is in sight, and evening comes.
from stage import *; from e3 import Rider; from e7b import hooves; from e6 import spearsp,plainsun
VO=(('e5ba',.35),('e5bb',3.75)); N=3.5  # N: noon is over; he goes on foot
G=792; STEP=.575; TP=2*STEP             # one step of the man is half a stride of the horse; TP: the horse stumbles, and they wait
class Scene(Film_):
    DUR=8.0; CUTS=(N,)
    CAPS=(('Санал хар адууг\nнутаг руугаа туув.',.35,N),('Замд нь ус ч үгүй,\nөвс ч үгүй.',3.75,7.7))
    def make(s):
        s.B=bg('#dda868','#fbf0cc',key='e5ba',y0=0,y1=690); s.B2=bg('#6a4468','#f2a868',key='e5bb',y0=0,y1=730); s.sun=plainsun('#fff6d8','#f6d070',64,1.2); s.low=plainsun('#e8743a','#f6c060',105,1.5); s.far=mountain(900,300,'#e2bd86','#c08a54','#eed3a0',seed=3); s.mt=mountain(1250,820,'#e6dcea','#a08ab4',IV)
        s.g1=ground('#e4c48c','#c49a5c','#9a6a3a',3); s.g2=ground('#c4825a','#8a4c3c','#6a3634',3); s.h1=hills('#ecd09a','#cfa566',46,9); s.h2=hills('#a86a5a','#d99a6a',46,9)
        def wk(neck,i):                  # a black horse at a walk, its head low
            a=lambda q:.23*sin(2*pi*(i/16+q)); return mk(f'e5bh{neck}{i}',640,470,330,250,lambda c:horse(c,'black',0,(a(0),a(.75),a(.5),a(.25)),neck,i/16*2*pi,saddle=False,wild=True),.62)
        s.wk=[[wk(n_,i) for i in range(16)] for n_ in(.42,.70)]
        s.R=Rider(); s.S=P('sanal',q=2.4); s.sp=spearsp(); s.rein=mk('e5brein',220,20,10,10,lambda c:c.cord([(0,0),(200,0)],5,GOLD,tw=False),1.4); s.gr=cine.near('rock','#7a5434'); s.gr2=cine.near('rock','#3a2030'); s.peb=mk('e6peb',30,30,15,15,lambda c:c.fill(cr([(-8,-3),(-2,-8),(7,-5),(9,3),(1,8),(-8,5)]),'#9a8fba',INK,2,h=5,r=6))
    def shimmer(s,f,t,y0,y1,a=2.4):      # the hot air over the ground: every line of the picture swings a little
        z=1.; Y=np.arange(y0,y1); w=np.sin(pi*(Y-y0)/(y1-y0)); d=np.rint(a*w*np.sin(Y*.16-t*7)+a*.5*w*np.sin(Y*.37-t*11)).astype(int)
        for y,q in zip(Y,d):
            if q: f.im[y]=np.roll(f.im[y],q,axis=0)
    def herd(s,f,t,x0,y0,k,v,n,seed,mul,wd=1300):
        r=rn(seed); L=sorted((r.uniform(0,1),r.uniform(0,1),r.uniform(0,16),int(r.uniform(0,3)>2)) for _ in range(n))
        for d,x,p,l in L:
            q=k*lerp(.72,1.12,d); f.b(s.wk[l][int(t*16/1.15+p)%16],x0+wd*x+v*t*lerp(.85,1.1,d),y0+lerp(-26,34,d)-166*q,q,sh=.35,mul=mul)
            if int(p*7)%3==0: dust(f,x0+wd*x+v*t-60*q,y0+lerp(-26,34,d),t*.6+p,q*.9,'#ecd6a6',a=.6)
    def plod(s,f,x,y,k,v,tau,t,neck,eye='half',dip=0.):      # his horse at a walk, tired; dip: it goes down on its forelegs
        hk=k*HS; X,H4=hooves(x,y,k,tau,v=v); b=2.4*sin(4*pi*(tau/1.15+.97)); a=.012*sin(2*pi*tau/1.15)+.20*dip
        return s.R.F.horse(f,X+16*dip*hk,y-(163+b-30*dip)*hk,hk,a,H4,neck+.05*sin(4*pi*tau/1.15+1)+.20*dip,'shut' if dip>.35 else eye,.32+.10*dip,.05*sin(t*1.6))
    def noon(s,f,t):
        f.cam=cams(t,(0,1010,425,1.0),(N,940,440,1.09)); f.b(s.B,0,0); f.b(s.sun,1330,150,1.,t*.05,d=.2,sh=.1); f.b(s.far,420,722,1.1,d=.45); strip(f,s.h1,0,722,.6); m=(.74,.68,.66)
        s.herd(f,t,900,700,.30,17,26,5,(.84,.76,.70),1250); s.shimmer(f,t,560,740); strip(f,s.g1,0,700); s.herd(f,t,1010,752,.52,30,13,8,m,1000)
        s.R.F.gear=load(TORN); O,Hd=s.plod(f,430,G+14,1.22,56.,t,t,.52); s.R.sit(f,O,1.22,t,Hd,lean=.20,nod=.16+.03*sin(2*pi*t/1.15),feel='worn',back=(s.R.back[0],),wear=s.R.wear+BACK)
        s.edge(f,s.gr,(60,960,.9,1),(1900,975,.8,-1)); return (980,300,1100,1.12,.74,(1.05,1.,.90))
    def foot(s,f,t):                     # on foot, before his horse, his weapons hung on the saddle as in e6; the white mountain is far away still
        u=t-N; tau=u if u<TP else TP+max(0.,u-TP-1.30); w=u-TP; dip=float(ss(-.10,.22,w)*(1-ss(.55,1.20,w))); f.cam=cams(u,(0,930,440,1.10),(4.5,1010,428,1.03)); f.b(s.B2,0,0); f.b(s.low,360,560+5*u,1.,t*.04,d=.2,sh=.1); f.b(s.mt,1560,742,.46,d=.45); f.b(s.sp,-330+6*u,716,.55,d=.6,sh=0); strip(f,s.h2,0,722,.6); m=(.62,.50,.54)
        s.herd(f,t,1060,702,.24,14,22,5,(.72,.58,.60),900); s.shimmer(f,t,600,735,1.2); strip(f,s.g2,0,700)
        k=1.26; v=60.; x=600; s.R.F.gear=load(TORN)+hung(); O,Hd=s.plod(f,x,G+16,k,v,tau,t,.62,dip=dip); L=v*STEP/k; a=tau+6*STEP; back_=float(ss(.05,.35,w)*(1-ss(1.20,1.5,w))); F=1 if back_<.5 else -1
        mw,ft,fr,ri=walk(a,0.,20,L,STEP); X=x+585+(mw-6*L)*k-46*back_; r_=Hd.at(128,-52); tw=turnw(back_,.5,d=.42) if 0<back_<1 else 1.
        if F>0: hands=((-58,34+3*sin(2*pi*tau/STEP)),(lerp(30,38,.5+.5*sin(2*pi*tau/1.15)),88)); lean=.13; nod=.13
        else: hands=(('w',2*X-Hd.at(66,-104)[0],Hd.at(66,-104)[1]),(62,30)); lean=.10; nod=.12; ft=((-34,0),(30,0)); fr=(0,0); hands=((54,-6),('w',*Hd.at(118,-92)))
        o=s.S.draw(f,X,G+18,k,t,F,h=147+ri*.7-5*back_,lean=lean,nod=nod,feet=ft,frot=fr,hands=hands,grip=(1,0 if F>0 else 0),side=(-1,1),feel='worn' if back_<.5 else 'tender',wear=s.R.wear+BACK,tw=tw)
        h_=o['hands'][-1 if F>0 else 0]; q=(r_[0],r_[1]); L_=hypot(h_[0]-q[0],h_[1]-q[1]); f.b(s.rein,q[0],q[1],1.,atan2(h_[1]-q[1],h_[0]-q[0]),sx=L_/200.,sh=.2)
        dip>0 and burst(f,x+TP*v+120*k,G+12,(w-.12)/.9,.5,7,'#e0b088'); s.edge(f,s.gr2,(40,965,.9,1),(1890,980,.8,-1)); return (900,430,950,1.16,.58,(1.06,.96,.90))
    def pic(s,f,t): return (s.noon if t<N else s.foot)(f,t)
if __name__=='__main__': main(Scene)
