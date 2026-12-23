# The amphora's shape, and how much light reaches each part of it. Writes profile.npy and prof.json where it is run (build.sh).
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
R=880.0; C=2*np.pi*R
def smooth(p,n,kind='c'):
    p=np.array(p,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    t=np.linspace(0,d[-1],n); I=CubicSpline if kind=='c' else PchipInterpolator
    return np.c_[I(d,p[:,0])(t),I(d,p[:,1])(t)]
# (y down, radius)
segs=[
 smooth([(-640,5),(-640,150),(-640,262)],8,'p'),
 smooth([(-640,262),(-900,268),(-1040,290),(-1112,352)],40),
 smooth([(-1112,352),(-1124,372),(-1126,392),(-1117,410),(-1098,418)],24),
 smooth([(-1098,418),(-1060,414),(-1005,388),(-960,348),(-944,328)],40),
 smooth([(-944,328),(-930,318),(-840,300),(-700,296),(-570,308),(-498,336)],60),
 smooth([(-498,336),(-496,346),(-486,352),(-476,350),(-470,352)],16),
 smooth([(-470,352),(-445,428),(-380,540),(-270,656),(-110,762),(90,838),(300,874),(480,880),(700,862),(900,802),(1100,694),(1300,540),(1440,412),(1540,318),(1590,276)],300),
 smooth([(1590,276),(1596,286),(1606,292),(1618,292),(1628,284),(1634,274)],20),
 smooth([(1634,274),(1650,272),(1672,292),(1692,350),(1702,410)],30),
 smooth([(1702,410),(1712,440),(1735,456),(1762,456),(1782,444),(1790,428)],30),
 smooth([(1790,428),(1790,200),(1790,5)],6,'p')]
P=np.vstack([segs[0]]+[s[1:] for s in segs[1:]])
y,r=P.T
v=np.r_[0,np.cumsum(np.hypot(np.diff(y),np.diff(r)))]
i0=np.argmin(abs(y-480)+1e4*(r<870)); v=v-v[i0]+480
T=np.gradient(P,v,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
nr,ny=T[:,0],-T[:,1]            # outward normal in (r, y-down): going down with r outside -> (dy,-dr)
if __name__=='__main__':
    out=(np.arange(len(y))>80)
    for q in [-1098,-944,-920,-498,-470,-420,-330,-100,0,220,254,302,704,776,790,876,1000,1150,1200,1500,1590,1634]:
        k=np.argmin(np.where(out,abs(y-q),1e9)); print(q,'v',round(v[k]),'r',round(r[k]),'n',nr[k].round(2),ny[k].round(2))
    # ambient occlusion by ray casting against the profile and floor
    rng=np.random.default_rng(1); ro=np.interp
    outer=slice(np.argmin(abs(y+1112)+1e4*(r<340)),len(y)-6)
    yo,rr=y[outer],r[outer]; o=np.argsort(yo,kind='stable'); 
    prof=lambda yy: np.where((yy<yo.min())|(yy>yo.max()),0,np.interp(yy,yo[o],rr[o]))
    ao=np.ones(len(y)); z=rng.normal(size=(500,3)); z/=np.linalg.norm(z,axis=1)[:,None]
    ts=np.geomspace(4,2500,90)
    for k in range(len(y)):
        n=np.array([nr[k],ny[k],0]); d=z+n; d/=np.linalg.norm(d,axis=1)[:,None]
        p=np.array([r[k],y[k],0])+n*3
        q=p+d[:,None,:]*ts[None,:,None]
        rad=np.hypot(q[...,0],q[...,2]); hit=(rad<prof(q[...,1])-1).any(1)
        fl=(q[...,1]>1791).any(1); ao[k]=1-np.mean(hit)-0.7*np.mean(fl&~hit)
        if k<60: ao[k]=min(ao[k],0.04+0.9*max(0,(-y[k]-900)/220)*1.0)
    from scipy.ndimage import gaussian_filter1d
    ao=gaussian_filter1d(np.clip(ao,0,1),2)
    np.save('profile.npy',np.c_[y,r,v,nr,ny,ao].astype(np.float32)); print(len(y),'V',v.min(),v.max(), ao[80:].min())
    import json; m=out; json.dump({'y':y[m].round(2).tolist(),'v':v[m].round(2).tolist(),'r':r[m].round(2).tolist()},open('prof.json','w'))
