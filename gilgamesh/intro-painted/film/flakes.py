"""paint that has come loose: each chip lifts off, tumbles and goes with the wind"""
from paintlib import *
def lift_time(o,tab):
    """when a chip of order o lets go; tab = (times, how much is gone)"""
    return np.interp((o*.94+.08)/1.06,tab[1],tab[0])
class Chips:
    def __init__(s,k,mask,I,tab,every=1.,seed=0,wind=(1,-.16),speed=1.):
        fl=noises(k)[3]; r=np.random.default_rng(900+k+seed); x,y=fl[:,0].astype(int),fl[:,1].astype(int); L=I[y,x]; g=mask[y,x]&(L!=29)&(r.random(len(x))<every); fl=fl[g]; n=len(fl); s.n=n; X=int(round(px(k*PW-PW/2))); X-=X%2
        s.p=np.column_stack([fl[:,0]+X,fl[:,1]+R0]).astype(np.float64); s.r=fl[:,3]*r.uniform(.75,1.12,n); s.t0=lift_time(fl[:,2],tab)+r.uniform(-.03,.05,n); s.life=r.uniform(1.0,2.1,n); nv=noises(k)[2][y[g],x[g]]/255.-.5; s.c=PALA[L[g]]*(1+.34*nv)[:,None]
        s.v=np.column_stack([r.uniform(.30,1.0,n)*wind[0],r.normal(wind[1],.20,n)])*S*speed; s.up=r.uniform(50,300,n); s.sw=r.uniform(8,46,n); s.ph=r.uniform(0,6.28,(n,3)); s.om=np.column_stack([r.normal(0,7,n),r.normal(0,7,n),r.normal(0,4,n)]); s.k=r.integers(4,8,n); s.rad=r.uniform(.55,1.15,(n,7)); s.a0=r.uniform(0,6.28,n); s.ja=r.uniform(-.36,.36,(n,7)); s.el=r.uniform(.55,1.0,n); s.r=s.r*r.choice([1,.8,.5],n,p=[.45,.35,.2])
    def at(s,t,i):
        a=t-s.t0[i]; b=np.maximum(a,0); q=np.empty((len(i),3)); e=b**1.55/(1+.12*b); q[:,0]=s.p[i,0]+s.v[i,0]*e+s.sw[i]*np.sin(5.1*b+s.ph[i,0])*np.minimum(b*2,1)*.8-s.sw[i]*np.sin(s.ph[i,0])*np.minimum(b*2,1)*.8
        q[:,1]=s.p[i,1]+s.v[i,1]*e+s.sw[i]*(np.sin(4.3*b+s.ph[i,1])-np.sin(s.ph[i,1]))*np.minimum(b*2,1); q[:,2]=s.up[i]*(b**.85)*np.exp(-.18*b)+4; return q
    def draw(s,t,P,W,Hh,o,z,vel,base,sun,sc,amb,shadow=True,dt=.55/60,lens=None,part=0):
        """lens=(focus distance, blur per depth, most blur): from close by every chip gets its own soft focus and motion blur;
        part 1 lays only the shadows (before the focus blur), part 2 only the chips (after it)"""
        i=np.where((t>s.t0)&(t<s.t0+s.life))[0]
        if not len(i): return 0
        base=np.broadcast_to(np.asarray(base,float),(s.n,))[i]
        cam,tg=np.array(P[0:3],float),np.array(P[3:6],float); f=tg-cam; f/=np.linalg.norm(f); up=np.array([0,-1.,0]); rr=np.array([f[1]*up[2]-f[2]*up[1],f[2]*up[0]-f[0]*up[2],f[0]*up[1]-f[1]*up[0]]); rr/=np.linalg.norm(rr); rr*=-1 if rr[0]<0 else 1; u=np.array([rr[1]*f[2]-rr[2]*f[1],rr[2]*f[0]-rr[0]*f[2],rr[0]*f[1]-rr[1]*f[0]]); u*=-1 if u[1]>0 else 1; th=math.tan(P[6]/2)
        def proj(q): d=q-cam; zz=d@f; return np.stack([(d@rr/(zz*th*W/Hh)+1)*.5*W,(1-d@u/(zz*th))*.5*Hh],-1),zz
        a=t-s.t0[i]; k=np.clip(a/s.life[i],0,1); size=s.r[i]*(1-k**3); w=np.minimum(a*3,1)[:,None]; A=s.om[i]*a[:,None]*w; q=s.at(t,i); q2=s.at(t+dt,i); q[:,2]+=base; q2[:,2]+=base
        ca,sa,cb,sb=np.cos(A[:,0]),np.sin(A[:,0]),np.cos(A[:,1]),np.sin(A[:,1]); e1=np.column_stack([cb,0*cb,-sb]); e2=np.column_stack([sa*sb,ca,sa*cb]); nn=np.column_stack([ca*sb,-sa,ca*cb]); L=np.array(sun,float); L/=np.linalg.norm(L); lam=np.abs(nn@L); col=s.c[i]*(np.array(sc)*lam[:,None]*.95+np.array(amb)*1.3)
        c,zz=proj(q); c2,_=proj(q2); ds=np.linalg.norm(q-cam,axis=1); m=0; todo=[]; sh=np.zeros((Hh//2,W//2),np.uint8) if shadow else None
        for j in range(len(i)):
            if zz[j]<=1 or not(-40<c[j,0]<W+40 and -40<c[j,1]<Hh+40): continue
            cx,cy=min(max(int(c[j,0]),0),W-1),min(max(int(c[j,1]),0),Hh-1)
            if z[cy,cx]<ds[j]-6: continue
            n=s.k[i[j]]; an=s.a0[i[j]]+(np.arange(n)+s.ja[i[j],:n])*2*math.pi/n+A[j,2]; R_=size[j]*s.rad[i[j],:n]; v=q[j]+e1[j]*(R_*np.cos(an))[:,None]+e2[j]*(s.el[i[j]]*R_*np.sin(an))[:,None]; pp,_=proj(v); x0,y0=np.floor(pp.min(0)).astype(int)-2; x1,y1=np.ceil(pp.max(0)).astype(int)+3
            if sh is not None and L[2]>.05:                                  # its shadow on the wall behind
                w_=v-L*((v[:,2:]-base[j])/L[2]); sp,_=proj(w_); cv2.fillConvexPoly(sh,np.round(sp*4).astype(np.int32),int(215*min(1,w[j,0])),cv2.LINE_AA,3)
            if part==1: m+=1; continue
            if lens:
                dv=c2[j]-c[j]; dv=dv*min(1,46/(np.hypot(*dv)+1e-6)); co=min(abs(1-lens[0]/ds[j])*lens[1],lens[2]); pad=int(co*1.6+np.abs(dv).max()*.5)+3; x0,y0=x0-pad,y0-pad; x1,y1=x1+pad,y1+pad; nv=max(1,int(np.hypot(*dv)/3.5)+1); x0,y0,x1,y1=max(x0,-90),max(y0,-90),min(x1,W+90),min(y1,Hh+90)
                if x1-x0<2 or y1-y0<2 or x1-x0>420 or y1-y0>420: continue
                A_=np.zeros((y1-y0,x1-x0),np.float32)
                for q_ in range(nv): B_=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillConvexPoly(B_,np.round((pp+dv*((q_+.5)/nv-.5)-[x0,y0])*16).astype(np.int32),255,cv2.LINE_AA,4); A_+=B_
                A_/=nv
                if co>.7: A_=cv2.GaussianBlur(A_,(0,0),co*.52)
                a0,b0=max(-x0,0),max(-y0,0); A_=A_[b0:b0+min(y1,Hh)-max(y0,0),a0:a0+min(x1,W)-max(x0,0)]; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,Hh)
                if x1-x0<1 or y1-y0<1: continue
                todo.append((zz[j],x0,y0,x1,y1,A_,col[j],ds[j],dv)); m+=1; continue
            x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,Hh)
            if x1-x0<2 or y1-y0<2: continue
            M=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillConvexPoly(M,np.round((pp-[x0,y0])*16).astype(np.int32),255,cv2.LINE_AA,4); todo.append((zz[j],x0,y0,x1,y1,M,col[j],ds[j],c2[j]-c[j])); m+=1
        if sh is not None and m and part!=2:
            f_=1-cv2.GaussianBlur(sh,(0,0),1.6).astype(np.float32)/255*.80; f_=cv2.resize(f_,(W,Hh),interpolation=cv2.INTER_LINEAR); o*=f_[...,None]
        for _z,x0,y0,x1,y1,M,cl,d,dv in sorted(todo,key=lambda a:-a[0]):
            a=(M.astype(np.float32)/255)[...,None]; r=o[y0:y1,x0:x1]; r*=1-a; r+=a*cl.astype(np.float32)
            if lens: continue
            b=M>127; z[y0:y1,x0:x1][b]=d; vel[y0:y1,x0:x1][b]=dv
        return m
