# Jangar, e2: his friends stand up and give him their weapons (Ovla, 1908: Savar his axe, Khongor his yellow sword, Gumbe his black dagger:
# "You will need it in a strange land").
from stage import *
VO=(('e2a',.45),('e2b',4.5),('e2c',7.4),('e2d',10.25)); C1,C2,C3=3.95,6.85,9.75
AX=(-14,-66,-.42); SW=(-34,-14,2.72); DG=(15,-4,-.55)              # where he carries them: over his shoulder, at his side, in his sash
class Scene(Film_):
    DUR=15.6; CUTS=(C1,C2,C3)
    CAPS=(('Тэгэхэд нөхөд нь\nар араасаа босов.',.45,C1),('Савар сүхээ,',4.5,C2),('Хонгор сэлмээ,',7.4,C3),('Гүмбэ чинжаалаа өглөө.',10.25,14.6))
    def make(s):
        s.H=hall('e1n','#7a2a34','#c8954a'); s.th=throne(1.); s.J,s.S,s.T,s.K,s.V,s.G,s.M=(P(n) for n in('jangar','sanal','tseej','khongor','savar','gumbe','mingyan')); s.dr=cine.near('drape','#3a0f1c'); s.st=seat(DRED)
    def rise(s,f,t):                    # one after another
        f.cam=cams(t,(0,1000,470,1.12),(C1,1000,470,1.20)); f.b(s.H,0,0); f.b(s.th,340,690,1.12); s.J.draw(f,340,690,1.12,t,1,h=22,sit=True,hands=((-44,66),(60,62)),feel='tender')
        for w,x,F,t0,tx in((s.T,640,1,99,0),(s.V,800,1,.45,815),(s.K,1210,-1,1.35,1195),(s.G,1400,-1,2.2,1385),(s.M,1590,-1,99,0)):
            f.b(s.st,x,716,.46); u=t-t0; up=float(ss(0,.7,u)); lk=float(ss(.2,.6,t-.2))
            if up<.02: w.draw(f,x,712,.88,t,F,h=20,sit=True,nod=.14*(1-lk),hands=((-34,62),(38,64)),feel='calm' if lk>.5 or w is s.T else 'worn'); continue
            d=abs(tx-x); k=lerp(.96,1.06,float(ss(.5,1.6,u))); m,ft,fr,ri=walk(u,.55,2,d/2/k,.42); y=lerp(738,770,float(ss(.5,1.6,u))); w.draw(f,x+F*m*k,y,k,t,F,h=lerp(40,150,up)+ri,lean=.40*sin(pi*up)*(1-up*.6),feet=ft,frot=fr,hands=((-46,50),(48,48)),grip=(1,1),feel='calm')
        s.S.draw(f,1005,812,1.3,t,-1,h=150,nod=lerp(.24,.02,float(ss(1.2,1.8,t))),feel='grief' if t<1.9 else 'worn',hands=((-46,58),(46,58)),grip=(0,0),look=-1 if 1.5<t<2.6 else 1); s.edge(f,s.dr,(-60,470,1.,1),(1990,470,1.,-1))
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
        reach=float(ss(.55,.95,u)); hx,hy=lerp(X-F*40,wx+F*14,reach),lerp(Y-120*k,wy+8,reach); o(hands=((-46,56),('w',hx,hy) if p<.98 else (44,56)),grip=(1,1 if g>.5 else 0),side=(-1,1))
        if rest is DG and p>.62: W=SDAG
        if not(behind and p>.55): f.b(W(-SF if rest is AX else SF),wx,wy,k,wr,sh=.35)
        w=(lerp(wx-F*16,fx+F*60,fh),lerp(wy+14,Y-150*k-30,fh)); who.draw(f,fx,Y,k,t,F,h=150-3*step,lean=.07*(1-fh)+.02,feet=((-26-20*step,0),(24+10*step,-8*step)),hands=(('w',w[0]-F*26*(1-fh)-F*0*fh,w[1]+30*(1-fh)),('w',w[0]+F*8,w[1])) if fh<.02 else ((lerp(30,-44,fh),lerp(24,50,fh)),(lerp(74,58,fh),lerp(-4,40,fh))),grip=(1,1 if fh<.4 else 0),feel='calm' if who is not s.G or u<1.6 else 'warm',nod=.05)
        # the weapon's grip, over the friend's palm
    def gift(s,f,t):
        i=0 if t<C2 else 1 if t<C3 else 2; u=t-(C1,C2,C3)[i]; f.cam=cams(u,(0,960,(470,470,470)[i],1.42),(3.,960,474,1.50)) if i<2 else cams(u,(0,960,470,1.42),(2.6,960,474,1.48),(4.4,960,450,1.20)); f.b(s.H,0,0)
        A=(lambda F:AXE(-F),*AX); W=(YSWORD,*SW)
        if i==0: s.give(f,t,u,s.V,1,AXE,-.16,AX,((),()))
        elif i==1: s.V.draw(f,470,790,1.4,t,1,hands=((-46,56),(46,54)),nod=.03); s.give(f,t,u,s.K,-1,YSWORD,-.12,SW,((A,),()))
        elif u<2.75: s.V.draw(f,400,790,1.4,t,1,hands=((-46,56),(46,54)),nod=.03); s.K.draw(f,1345,790,1.4,t,-1,hands=((-46,56),(46,54)),nod=.03,feel='calm'); s.give(f,t,u,s.G,1,DAGGER,.05,DG,((A,W),()))
        else:                           # their hands on his shoulders
            v=u-2.75; r=float(ss(.1,.7,v)); s.V.draw(f,400,790,1.4,t,1,hands=((-46,56),(46,54)),nod=.03)
            Y=806; k=1.5; o=s.S.draw(f,960,Y,k,t,-1,h=150,lean=.03-.03*r,nod=-.03+.05*r,feel='calm' if v<.62 else 'shut' if v<.76 else 'tender',back=(A,W),wear=((SDAG,*DG),),hands=((-46,56),(44,56)))
            hx,hy=on(o,'B',-34,-108); s.K.draw(f,lerp(1345,1236,r),790,1.4,t,-1,h=150,feet=((-26,-6*sin(pi*r)),(24,-8*sin(pi*r))),lean=.06*r,nod=.03,hands=((-46,56),(46,54) if r<=0 else ('w',lerp(1345-46*1.4,hx+60,r),lerp(790-(150+44)*1.4,hy+12,r))),grip=(1,0),feel='warm',palm=(None,lerp(-.9,-1.3,r) if r>.12 else None))
            gx,gy=on(o,'B',36,-106); s.G.draw(f,lerp(608,700,r),Y,k,t,1,h=150,lean=.02+.03*r,nod=.05,feet=((-26,-6*sin(pi*r)),(24,-8*sin(pi*r))),hands=((-44,50),(58,40) if r<=0 else ('w',lerp(608+58*k,gx-56,r),lerp(Y-(150+98-40)*k,gy+12,r))),grip=(1,0),feel='warm',palm=(None,lerp(-.9,-1.3,r) if r>.12 else None))
    def pic(s,f,t): (s.rise if t<C1 else s.gift)(f,t); return HALLL
if __name__=='__main__': main(Scene)
