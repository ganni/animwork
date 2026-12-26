# Jangar, e2: his friends stand up and give him their weapons (Ovla, 1908: Savar his axe, Khongor his yellow sword, Gumbe his black dagger:
# "You will need it in a strange land").
from stage import *
VO=(('e2a',.45),('e2b',4.5),('e2c',7.4),('e2d',10.25)); C1,C2,C3=3.95,6.85,9.75
N3=13.5                                 # a cut inside the last shot, to their three faces
AX=(-14,-66,-.42); SW=(-36,-20,3.58); DG=(15,-4,-.55)              # where he carries them: over his shoulder, at his side, in his sash
class Scene(Film_):
    DUR=15.6; CUTS=(C1,C2,C3)
    CAPS=(('Тэгэхэд нөхөд нь\nар араасаа босов.',.45,C1),('Савар сүхээ,',4.5,C2),('Хонгор сэлмээ,',7.4,C3),('Гүмбэ чинжаалаа өглөө.',10.25,14.6))
    def make(s):
        s.H=palacehall(); s.th=throne(1.); s.near=tuple(P(n,q=3.) for n in('sanal','khongor','gumbe','savar')); s.J,s.S,s.T,s.K,s.V,s.G,s.M=(P(n) for n in('jangar','sanal','tseej','khongor','savar','gumbe','mingyan')); s.dr=cine.near('drape','#3a0f1c'); s.st=seat(DRED)
    def rise(s,f,t):                    # one after another
        f.cam=cams(t,(0,1000,470,1.12),(C1,1000,470,1.20)); f.b(s.H,0,0); f.b(s.th,340,690,1.12); s.J.draw(f,340,690,1.12,t,1,h=22,sit=True,hands=((-44,66),(60,62)),feel='tender')
        for w,x,F,t0,tx in((s.T,640,1,99,0),(s.V,800,1,.45,815),(s.K,1210,-1,1.35,1195),(s.G,1400,-1,2.2,1385),(s.M,1590,-1,2.75,1572)):
            f.b(s.st,x,716,.46); u=t-t0; up=float(ss(0,.7,u)); lk=float(ss(.2,.6,t-.2))
            if up<.02: w.draw(f,x,712,.88,t,F,h=20,sit=True,nod=.14*(1-lk),hands=((-34,62),(38,64)),feel='calm' if lk>.5 or w is s.T else 'worn'); continue
            d=abs(tx-x); k=lerp(.96,1.06,float(ss(.5,1.6,u))); m,ft,fr,ri=walk(u,.55,2,d/2/k,.42); y=lerp(738,770,float(ss(.5,1.6,u))); w.draw(f,x+F*m*k,y,k,t,F,h=lerp(40,150,up)+ri,lean=.40*sin(pi*up)*(1-up*.6),feet=ft,frot=fr,hands=REST,grip=(0,0),feel='calm')
        lo=1-float(ss(2.55,3.35,t)); hv=float(ss(1.05,1.6,t)); h_,ln,nd=lerp(150,88,lo),.03+(.20-.08*hv)*lo,lerp(.24,-.02,hv)       # he is still on his knee; he hears them, lifts his face, takes up his helmet, and gets up
        z=float(ss(2.5,3.6,t)); gr=float(ss(2.1,2.5,t)); hp=ontop(1005,812,1.3,h_,ln,nd,-1); hx=lerp(1005-128*1.3,hp[0],z)-60*sin(pi*z); hy=lerp(815,hp[1],z); z<=0 and f.b(HELM(-1),hx,hy,1.2,-.06,sh=.4)
        r0,r1=(1005-lerp(2,8,lo)*1.3,812-(h_+98-lerp(66,62,lo))*1.3),(1005-lerp(14,62,lo)*1.3,812-(h_+98-lerp(70,66,lo))*1.3)
        s.S.draw(f,1005,812,1.3,t,-1,h=h_,lean=ln,feet=((lerp(-26,-86,lo),-4*lo-14*sin(pi*lo)),(lerp(24,40,lo),0)),frot=(1.15*lo,0),nod=nd,bare=z<1,feel='weep' if t<.9 else 'grief' if t<1.75 else 'tender',hands=((lerp(2,8,lo),lerp(66,62,lo)),(lerp(14,62,lo),lerp(70,66,lo))) if gr<=0 else (('w',lerp(r0[0],hx+34,gr),lerp(r0[1],hy-10,gr)),('w',lerp(r1[0],hx-44,gr),lerp(r1[1],hy-10,gr))),grip=(1,1),look=-1 if 1.5<t<2.1 else 1)
        if 0<z<1: f.b(HELM(-1),hx,hy,lerp(1.2,1.3,z),-.06*(1-z),sh=.4)
        s.edge(f,s.dr,(-60,470,1.,1),(1990,470,1.,-1))
    # a friend holds his weapon out, Sanal takes it and puts it away
    def give(s,f,t,u,who,F,W,ho,rest,extra=()):
        """u: time in the shot. ho: how the weapon lies while it is given (its turn). rest: where it ends on him."""
        k=1.5; X=960; Y=806; fx=X-F*lerp(440,352,float(ss(0,.55,u))); g=float(ss(.95,1.35,u)); p=float(ss(1.55,2.15,u)); step=sin(pi*float(ss(0,.55,u)))
        SF=-F; look=1 if u<2.05 else 1; cx=X-F*176; cy=Y-(150+40)*k; back,wear=extra
        # the weapon's own way: from between their hands to where he carries it
        B=T_(X,Y-150*k,0.,k); rx,ry=B.at(rest[0],rest[1]); rx=X+SF*(rx-X); wx=lerp(cx-F*22*(1-g),rx,p); wy=lerp(cy-10*sin(u*2),ry,p)-60*sin(pi*p); wr=lerp(ho*F,rest[2]*SF,p)
        fh=float(ss(1.35,1.75,u)); hand2=lambda X_,Y_:('w',X_,Y_)
        behind=rest is AX or rest is SW
        o=lambda **kw:s.S.draw(f,X,Y,k,t,SF,h=150,lean=.03,nod=.10*(1-g)-.03,feel='worn' if u<1.0 else 'calm',back=back,wear=wear,**kw)
        if behind and p>.55: f.b(W(-SF if rest is AX else SF),wx,wy,k,wr,sh=.35)
        reach=float(ss(.55,.95,u)); hx,hy=lerp(X-F*40,wx+F*14,reach),lerp(Y-120*k,wy+8,reach); dn=float(ss(2.18,2.6,u)); o(hands=(REST[0],('w',hx,hy) if p<.98 else (lerp(rest[0]*.3+30,45,dn),lerp(40,99,dn))),grip=(0,1 if g>.5 else 0),side=(-1,1))
        if rest is DG and p>.62: W=SDAG
        if not(behind and p>.55): f.b(W(-SF if rest is AX else SF),wx,wy,k,wr,sh=.35)
        w=(lerp(wx-F*16,fx+F*60,fh),lerp(wy+14,Y-150*k-30,fh)); who.draw(f,fx,Y,k,t,F,h=150-3*step,lean=.07*(1-fh)+.02,feet=((-26-20*step,0),(24+10*step,-8*step)),hands=(('w',w[0]-F*26*(1-fh)-F*0*fh,w[1]+30*(1-fh)),('w',w[0]+F*8,w[1])) if fh<.02 else ((lerp(30,-47,fh),lerp(24,101,fh)),(lerp(74,45,fh),lerp(-4,99,fh))),grip=(1,1 if fh<.4 else 0),feel='calm' if who is not s.G or u<1.6 else 'warm',nod=.05)
        # the weapon's grip, over the friend's palm
    def behind(s,f,t,u,who):            # Savar goes round behind them, and stands closest of all at Sanal's back
        m,ft,fr,ri=walk(u,1.15,6,61,.34); q=min(1.,m/305.); c_=who is not s.V; who.draw(f,400+m*1.4-16*c_,lerp(790,738,q)-4*c_,1.4+.16*c_,t,1,h=150+ri,lean=.02+.03*sin(pi*q)+.03*float(ss(3.2,3.7,u)),feet=ft,frot=fr,hands=REST,grip=(0,0),nod=.03+.05*float(ss(3.2,3.7,u))+.05*sin(pi*float(ss(4.5,5.1,u))),feel='calm' if u<2.6 else 'tender')
    def gift(s,f,t):
        i=0 if t<C2 else 1 if t<C3 else 2; u=t-(C1,C2,C3)[i]; f.cam=cams(u,(0,960,(470,470,470)[i],1.42),(3.,960,474,1.50)) if i<2 else cams(u,(0,960,470,1.42),(2.6,960,474,1.48),(4.4,960,450,1.20)); f.b(s.H,0,0)
        A=(lambda F:AXE(-F),*AX); W=(YSWORD,*SW)
        if i==0: s.give(f,t,u,s.V,1,AXE,-.16,AX,((),()))
        elif i==1: s.V.draw(f,470,790,1.4,t,1,hands=REST,grip=(0,0),nod=.03); s.give(f,t,u,s.K,-1,YSWORD,-.12,SW,((A,),()))
        elif u<2.75: s.behind(f,t,u,s.V); s.K.draw(f,1345,790,1.4,t,-1,hands=REST,grip=(0,0),nod=.03,feel='calm'); s.give(f,t,u,s.G,1,DAGGER,.05,DG,((A,W),()))
        else:                           # their hands on his shoulders
            v=u-2.75; r=float(ss(.1,.7,v)); S_,K_,G_,V_=s.near if t>=N3 else (s.S,s.K,s.G,s.V); s.behind(f,t,u,V_); w=v-(N3-C3-2.75)      # w: since the cut to their faces
            if w>=0: f.cam=cams(w,(0,958,346,2.18),(2.1,962,342,2.42))
            Y=806; k=1.5; o=S_.draw(f,960,Y,k,t,-1,h=150,lean=.03-.03*r,nod=-.03+.05*r+(.06*sin(pi*min(1,max(0,w-1.05)/.7)) if w>0 else 0),feel='calm' if v<.62 else 'shut' if v<.76 or .62<w<.74 or 1.22<w<1.34 else 'tender' if w<.70 else 'warm',look=1 if w<.68 or w>1.28 else -1,back=(A,W),wear=((SDAG,*DG),),hands=REST,grip=(0,0),blink=False)
            hx,hy=on(o,'B',-34,-108); K_.draw(f,lerp(1345,1236,r),790,1.4,t,-1,h=150,feet=((-26,-6*sin(pi*r)),(24,-8*sin(pi*r))),lean=.06*r,nod=.03,hands=(REST[0],REST[1] if r<=0 else ('w',lerp(1345-45*1.4,hx+60,r),lerp(790-(150-1)*1.4,hy+12,r))),grip=(1,0),feel='warm',palm=(None,lerp(-.9,-1.3,r) if r>.12 else None))
            gx,gy=on(o,'B',36,-106); G_.draw(f,lerp(608,672,r),Y,k,t,1,h=150,lean=.02+.03*r,nod=.05,feet=((-26,-6*sin(pi*r)),(24,-8*sin(pi*r))),hands=(REST[0],REST[1] if r<=0 else ('w',lerp(608+45*k,gx-56,r),lerp(Y-(150-1)*k,gy+12,r))),grip=(1,0),feel='warm',palm=(None,lerp(-.9,-1.3,r) if r>.12 else None))
    def pic(s,f,t): (s.rise if t<C1 else s.gift)(f,t); return HALLL
if __name__=='__main__': main(Scene)
