"""everything in the story that isn't a person"""
from figs import *
@part(44)
def star(c,x,y,r,z=.0,h=.016):
    """the sun god's disc: four points and four waved rays, as on real seals"""
    c.push(x,y,r); c.tint(0,0,.98,.98,47)
    c.sweep(arc(0,0,1,0,360,60),.075,z,.8,kk=.02)
    for k in range(4):
        a=math.pi/2*k; d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); c.plate(np.array([d*.90,n*.17+d*.12,-d*.05,-n*.17+d*.12]),h/r,.16,z,kk=.02)
        a+=math.pi/4; d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]])
        for o in(-.13,0,.13): t=np.linspace(.22,.86,16); c.sweep(d*t[:,None]+n*(o+.035*np.sin(t*19))[:,None],.042,z,.8,kk=.01)
    c.ell(0,0,.20,.20,h/r*1.2,z,kk=.02); c.pop()
@part(45)
def crescent(c,x,y,r,h=.016): c.sweep([(x-r,y+r*.35),(x-r*.62,y-r*.45),(x,y-r*.72),(x+r*.62,y-r*.45),(x+r,y+r*.35)],[r*.05,r*.24,r*.36,r*.24,r*.05],0,.55,sp=30)
def guilloche(c,x0,x1,y,h=.012,amp=.017,wl=.075):
    n=int((x1-x0)/wl*2)+1; x=np.linspace(x0,x1,n*10)
    for s in(0,1):
        c.L=40 if s==0 else 47; yy=y+amp*np.sin(np.pi*2*(x-x0)/wl/2+s*np.pi); zz=.004+.006*np.sin(np.pi*2*(x-x0)/wl/2*1+np.pi/2+s*np.pi)
        c.sweep(np.column_stack([x,yy]),.0085,zz,.8,kk=.001)
    c.L=44
    for i in range(n): c.ell(x0+(i+.5)*wl/2*2*.5,y,.0045,.0045,.006,0,kk=.001)
@part(41)
def border(c,x0,x1,y,s=1):
    c.stroke([(x0,y-s*.026),(x1,y-s*.026)],.026,72)
    c.sweep([(x0,y),(x1,y)],.0065,.002,.8); c.sweep([(x0,y-s*.052),(x1,y-s*.052)],.0065,.002,.8); guilloche(c,x0,x1,y-s*.026)
def bricks(c,poly_m,x0,x1,y0,y1,bw=.052,bh=.0235,d=.0028,seed=1):
    g=np.random.default_rng(seed); r=0; y=y0+bh
    while y<y1-.004:
        c.groove([(x0,y),(x1,y+g.normal(0,.0006))],.0022,d,.006); x=x0+(bw/2 if r%2 else bw)
        while x<x1-.005: c.groove([(x,y),(x+g.normal(0,.0008),y-bh)],.002,d*.9,.006); x+=bw
        y+=bh; r+=1
@part(42)
def wall(c,x0,x1,y0,y1,h=.018,tw=.20,z=0,seed=1,gate=None):
    """burnt-brick rampart with towers, niches and stepped battlements"""
    def merlon(x,y,w,s): 
        k=w/6; return np.array([(x-w/2,y),(x-w/2,y+k*1.4),(x-w/2+k,y+k*1.4),(x-w/2+k,y+k*2.8),(x-w/2+2*k,y+k*2.8),(x-w/2+2*k,y+k*4.2),(x+w/2-2*k,y+k*4.2),(x+w/2-2*k,y+k*2.8),(x+w/2-k,y+k*2.8),(x+w/2-k,y+k*1.4),(x+w/2,y+k*1.4),(x+w/2,y)])
    c.plate(np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),h,.006,z,kk=.001); bricks(c,None,x0,x1,y0,y1,seed=seed)
    n=int((x1-x0)/.068); 
    for i in range(n+1): c.plate(merlon(x0+(i+.5)*(x1-x0)/(n+1),y1-.004,.050,1),h*.8,.005,z,kk=.001,lab=65)
    c.sweep([(x0,y1),(x1,y1)],.006,z+h*.8,.8,kk=.001,lab=41)
    m=int(round((x1-x0)/(tw*2))); 
    for i in range(m+1):
        cx=x0+(i+.5)*(x1-x0)/(m+1) if m else (x0+x1)/2; w=tw*.62; ty=y1+.075
        c.plate(np.array([(cx-w/2,y0),(cx+w/2,y0),(cx+w/2,ty),(cx-w/2,ty)]),h*1.75,.007,z,kk=.001); bricks(c,None,cx-w/2,cx+w/2,y0,ty,seed=seed+i+9,d=.003)
        for s in(-1,0,1): c.plate(merlon(cx+s*w*.34,ty-.003,w*.31,1),h*1.75,.005,z,kk=.001,lab=65)
        for q in(.0,.012): c.sweep([(cx-w/2-.004,ty-q),(cx+w/2+.004,ty-q)],.0052,z+h*1.7,.8,kk=.001,lab=66 if q else 41)
        for s in(-1,1): 
            c.plate(np.array([(cx+s*w*.2-.009,ty-.095),(cx+s*w*.2+.009,ty-.095),(cx+s*w*.2+.009,ty-.045),(cx+s*w*.2-.009,ty-.045)]),0,.004,0,'tint',lab=57)
            c.plate(np.array([(cx+s*w*.2-.009,ty-.095),(cx+s*w*.2+.009,ty-.095),(cx+s*w*.2+.009,ty-.045),(cx+s*w*.2-.009,ty-.045)]),0,.004,0,'carve',depth=.012,clip=.01,blur=.8)
def ziggurat(c,x,y0,w,h,z=.0,hh=.012):
    for i,(a,b,t) in enumerate([(0,.36,1),(.36,.62,.70),(.62,.84,.44),(.84,1.02,.22)]):
        W=w*t; c.L=(76,47,66,44)[i]; c.plate(np.array([(x-W/2,y0+h*a),(x+W/2,y0+h*a),(x+W/2-.012,y0+h*b),(x-W/2+.012,y0+h*b)]),hh*(1-.1*i),.006,z,kk=.001)
        n=int(W/.034); 
        for k in range(n): X=x-W/2+(k+.8)*W/(n+.6); c.groove([(X,y0+h*a+.01),(X,y0+h*b-.012)],.0038,.005,.003)
        c.sweep([(x-W/2+.008,y0+h*b),(x+W/2-.008,y0+h*b)],.0055,hh*.8,.8,kk=.001,lab=41)
    c.L=42; c.plate(np.array([(x-w*.07,y0),(x+w*.07,y0),(x+w*.035,y0+h*.84),(x-w*.035,y0+h*.84)]),hh*1.5,.006,z,kk=.001)
    for i in range(int(h*.84/.014)): y=y0+.007+.014*i; ww=w*(.066-.033*(y-y0)/(h*.84)); c.groove([(x-ww,y),(x+ww,y)],.0022,.004,.004)
@part(48)
def gazelle(c,x,y,s=.4,flip=False,graze=0,step=0,z=.004,look=0,reach=0,ear=0,tail=0):
    """slender, ring-horned"""
    c.push(x,y,s,0,flip)
    def lg(a,b,cx,cy,r,zz,back):
        k=(a+(.045 if back else .012)+cx,.33); q=(a+(.075 if back else -.004)+cx*1.4,.17); 
        c.sweep([(a,b),k,(q[0]-(.05 if back else 0),q[1]),(a+cy,.03)],[r,r*.62,r*.36,r*.30],zz,.62,sp=20); c.sweep([(a+cy,.035),(a+cy+.028,.010)],[.017,.021],zz,.65,lab=57)
    lg(-.30,.50,-.02+step,.03+step*2,.075,z,True); lg(.27,.48,.02-step,-.01-step*1.5,.050,z,False)
    c.sweep([(-.36,.60),(-.20,.625),(.05,.600),(.26,.60)],[.105,.118,.122,.118],z+.01,.46,sp=20)
    lg(-.36,.54,.0-step,-.02-step*2,.088,z+.03,True); lg(.32,.50,.0+step,.02+step*2,.055,z+.03,False)
    c.ell(-.335,.565,.105,.125,.062,z+.03,rot=.3); c.ell(.29,.575,.092,.125,.060,z+.03,rot=-.2)
    c.stroke([(-.24,.500),(-.10,.492),(.08,.490),(.21,.500)],[.004,.036,.036,.004],58,12,only=48); c.stroke([(-.25,.548),(-.08,.541),(.08,.538),(.22,.552)],[.002,.012,.012,.002],57,12,only=48)
    if graze: nk=[(.33,.64),(.47,.52),(.555,.30),(.60,.165)]; hd,ha=(.615,.135),-1.0
    else: nk=[(.31,.62),(.40,.76),(.455,.90),(.475,.985)]; hd,ha=(.505,1.02),-.22+look
    if reach and not graze:
        L=lambda p,q:[tuple(np.array(i)+(np.array(j)-np.array(i))*reach) for i,j in zip(p,q)]
        nk=L(nk,[(.31,.62),(.435,.70),(.550,.765),(.645,.795)]); hd=tuple(np.array(hd)+(np.array((.690,.805))-np.array(hd))*reach); ha=ha+(-.12-ha)*reach
    c.sweep(nk,[.092,.068,.052,.050],z+.02,.62,sp=16)
    c.sweep([(-.45,.66),(-.50-.03*abs(tail),.60+.03*abs(tail)),(-.505-.05*tail,.52+.05*abs(tail))],[.022,.026,.008],z+.02,.7,sp=8); c.stroke([(-.500-.03*tail,.57+.05*abs(tail)),(-.505-.05*tail,.52+.05*abs(tail))],[.03,.03],57,only=48)
    c.push(*hd,1,ha)
    c.ell(0,0,.072,.058,.045,z+.03); c.sweep([(.02,-.004),(.105,-.022),(.165,-.034)],[.050,.034,.024],z+.03,.7,sp=8)
    c.tint(.13,-.050,.075,.024,58,-.2,only=48); c.stroke([(.05,.004),(.12,-.018)],.008,57,only=48); c.tint(.028,.014,.024,.017,57); c.ell(.028,.014,.018,.013,.058,z+.03,kk=.003); c.groove(arc(.028,.012,.022,20,170),.004,.010); c.groove([(.185,-.036),(.140,-.044)],.004,.010); c.ell(.172,-.026,.006,.005,0,0,mode='carve',depth=.012,clip=.001)
    c.sweep([(-.045,.035),(-.105,.062+.035*ear),(-.150+.02*ear,.058+.085*ear)],[.016,.026,.006],z+.05,.7,sp=8,kk=.004)
    for o,zz in((.012,.02),(-.012,.05)):
        h=spline([(-.005+o,.045),(-.045+o,.16),(-.085+o,.26),(-.050+o,.36)],24); c.sweep(h,np.linspace(.021,.006,len(h)),z+zz,.8,kk=.003,lab=56)
        for i in range(2,18): d=h[i+1]-h[i]; nn=np.array([-d[1],d[0]])/np.hypot(*d); c.groove([h[i]-nn*.02,h[i]+nn*.02],.0032,.010)
    c.pop()
    soft(c,[(-.24,.68),(-.22,.60),(-.27,.50)],.018,.012); soft(c,[(.20,.68),(.19,.58),(.23,.49)],.018,.012)
    for i in range(4): soft(c,[(-.10+.07*i,.66),(-.12+.07*i,.60),(-.10+.07*i,.535)],.012,.006)
    c.pop()
@part(46)
def reeds(c,x,y,n=6,h=.3,w=.10,seed=1):
    g=np.random.default_rng(seed)
    for i in range(n):
        a=(i-(n-1)/2)/n*2; L=h*(1-.25*abs(a))*g.uniform(.85,1.1); p=spline([(x+a*w*.25,y),(x+a*w*.5,y+L*.5),(x+a*w*1.1,y+L)],16)
        c.sweep(p,[.0055,.005,.0035],.002,.8,kk=.001); c.ell(p[-1][0],p[-1][1]-.010,.0095,.026,.014,.002,rot=-a*.25,kk=.001,lab=63)
        for s in(-1,1):
            q=p[5+(i%3)]; c.sweep([q,q+[s*.022,.05],q+[s*.050,.055]],[.0055,.0065,.001],.002,.7,sp=8,kk=.001)
@part(62)
def palm(c,x,y,h=.6,s=1,z=0,seed=1):
    t=spline([(x,y),(x+.012*s,y+h*.35),(x-.004*s,y+h*.72)],30); c.sweep(t,[.030*s,.022*s,.020*s],z,.7)
    for i in range(1,29): 
        q=t[i]; 
        for sg in(-1,1): c.sweep([q+[sg*.018*s,.006],q+[0,-.006]],[.0045,.006],z+.008,.8,kk=.001)
    top=t[-1]; c.L=46
    for k,a in enumerate([8,38,68,96,122,150,176,-14,194]):
        L=.24*s*(1 if abs(a-90)<70 else .84); d=np.array([math.cos(R(a)),math.sin(R(a))]); e=top+d*L+np.array([0,-.09*s*abs(math.cos(R(a)))-.02]); p=spline([top,top+d*L*.55+[0,.02],e],18)
        c.sweep(p,[.0065*s,.005*s,.003*s],z+.008,.8,kk=.001)
        for i in range(2,len(p)-1):
            dd=p[i]-p[i-1]; dd/=np.hypot(*dd); nn=np.array([-dd[1],dd[0]]); l=.052*s*math.sin(min(1,i/len(p)+.22)*math.pi*.9)
            for sg in(-1,1): c.sweep([p[i],p[i]+dd*l*.6+nn*sg*l*.75],[.0045*s,.0015*s],z+.004,.8,kk=.001)
    for sg in(-1,1):
        q=top+[sg*.035*s,-.035*s]
        for i in range(7): c.ell(q[0]+.010*s*((i%3)-1),q[1]-.011*s*(i//2),.0078*s,.0095*s,.013,z+.006,kk=.001,lab=61)
@part(62)
def cedar(c,x,y,h=.8,s=1,z=0,seed=1,tiers=7):
    """a tall cedar in flat layered boughs"""
    g=np.random.default_rng(seed)
    c.sweep([(x,y-.0),(x+.004,y+h*.4),(x,y+h*.97)],[.036*s,.024*s,.007*s],z,.72,sp=24)
    for i in range(26):
        yy=y+h*.36*i/26; w=.030*s*(1-.3*i/26)
        for k in(-1,0,1): X=x+k*w*.62+.004*(i%2); c.groove([(X-w*.3,yy+.010),(X,yy),(X+w*.3,yy+.010)],.0028,.006,.004)
    for sg in(-1,1): c.sweep([(x,y+.03),(x+sg*.05*s,y+.006),(x+sg*.075*s,y+.0)],[.020*s,.012*s,.004],z,.7,sp=8)
    c.L=46
    for t in range(tiers):
        u=t/(tiers-1); yy=y+h*(.30+.62*u); W=(.215*(1-u)**.8+.045)*s
        for sg in(-1,1):
            w=W*g.uniform(.86,1.1); p=spline([(x,yy),(x+sg*w*.5,yy+.030*s),(x+sg*w,yy+.004*s)],14); c.sweep(p,[.010*s,.0075*s,.003],z+.010,.8,kk=.002)
            n=int(w/.0125/s**.5)
            for i in range(1,n+1):
                q=np.array([np.interp(i/n,np.linspace(0,1,len(p)),p[:,j]) for j in(0,1)]); l=.050*s*(1-.45*(i/n))
                for b in(-1,0,1): c.sweep([q,q+np.array([sg*l*.35+b*l*.36,l*(.9-.18*abs(b))])],[.0062*s,.0022*s],z+.006+.002*(b==0),.8,kk=.001)
                c.sweep([q,q+[sg*l*.25,-l*.42]],[.0052*s,.002*s],z+.004,.8,kk=.001)
            if g.random()<.8: 
                q=p[len(p)//2+int(g.integers(-3,4))]; c.ell(q[0],q[1]+.024*s,.0095*s,.0165*s,.016,z+.012,kk=.001,lab=63); [c.groove([(q[0]-.01*s,q[1]+.016*s+.007*k*s),(q[0]+.01*s,q[1]+.016*s+.007*k*s)],.0016,.004,.01) for k in range(3)]
@part(47)
def ringpost(c,x,y,h=.8,flip=1):
    """the reed-bundle gatepost of Uruk's goddess"""
    p=[(x,y),(x,y+h*.72),(x+flip*.004,y+h*.88)]
    for o in(-.018,-.006,.006,.018): c.sweep([(x+o,y),(x+o,y+h*.80)],.0082,.012,.8,kk=.001)
    L=arc(x+flip*.050,y+h*.86,.052,180 if flip>0 else 0,(-95 if flip>0 else 275),40); 
    for o in(-.010,.002,.013): c.sweep(np.column_stack([x+flip*.050+(L[:,0]-x-flip*.050)*(1+o/.052),y+h*.86+(L[:,1]-y-h*.86)*(1+o/.052)]),.0078,.012,.8,kk=.001)
    c.sweep([(x+flip*.0,y+h*.80),(x-flip*.028,y+h*.62),(x-flip*.040,y+h*.44)],[.016,.022,.030],.004,.45,sp=12,lab=65)
    for i in range(6): c.groove([(x-flip*(.016+.004*i),y+h*.70),(x-flip*(.020+.0072*i),y+h*.45)],.002,.004,.003)
    for i in range(9): yy=y+h*(.06+.085*i); c.sweep([(x-.026,yy),(x+.026,yy)],.0052,.020,.8,kk=.001,lab=44)
@part(49)
def water(c,x0,x1,y0,y1,n=7,t=0,z=0,amp=.007,wl=.105,r=.0062,holes=()):
    for i in range(n):
        y=y1-(y1-y0)*(i+.5)/n; x=np.linspace(x0,x1,int((x1-x0)/.006)); ph=t*(2.2 if i%2 else -1.7)+i*1.3
        yy=y+amp*(1+.3*math.sin(i))*np.sin(2*np.pi*x/wl+ph)+amp*.45*np.sin(2*np.pi*x/(wl*2.7)-ph*.6)
        rr=r*(.72+.28*np.sin(2*np.pi*x/wl+ph+.8)); c.sweep(np.column_stack([x,yy]),rr,z,.95,kk=.003)
@part(51)
def fish(c,x,y,s=.1,flip=False,z=.004,t=0):
    c.push(x,y,s,.06*math.sin(t*3),flip)
    c.plate(spline([(.5,0),(.30,.15),(0,.20),(-.30,.10),(-.42,.03),(-.42,-.03),(-.30,-.09),(0,-.17),(.30,-.13)],50,True),.13,.16,z/s)
    w=.10*math.sin(t*7); c.plate(spline([(-.40,0),(-.60,.20+w),(-.66,.17+w),(-.56,0),(-.66,-.17+w),(-.60,-.20+w)],30,True),.09,.05,z/s,lab=47); c.plate(np.array([(.12,.17),(-.10,.30),(-.16,.17)]),.08,.05,z/s,lab=47)
    c.ell(.33,.045,.036,.036,.17,z/s,kk=.01,lab=57); c.groove(arc(.18,.0,.15,-62,62),.014,.04)
    for r in range(4): 
        for k in range(5): c.groove(arc(.06-.095*k,.09-.062*r,.042,-80,80,8),.010,.028)
    c.pop()
@part(50)
def boat(c,x,y,w=.8,z=.012,rock=0):
    """a bundled-reed boat with high curling ends"""
    c.push(x,y,w,rock)
    for i,o in enumerate((-.048,-.018,.012,.040)): 
        p=spline([(-.56-.02*i,.36-.01*i),(-.52,.22+o*.4),(-.36,.05+o),(0,-.005+o),(.36,.05+o),(.52,.22+o*.4),(.56+.02*i,.36-.01*i)],60); c.sweep(p,[.010,.021,.023,.021,.010],z/w+.004*i,.8,kk=.002)
    for s in(-1,1): 
        curl_p=arc(s*.545,.375,.040,180 if s<0 else 0,(-120 if s<0 else 300),20); c.sweep(curl_p,np.linspace(.017,.010,20),z/w,.8,kk=.002)
    for u in np.linspace(-.36,.36,11): yb=.0+.05*(abs(u)/.36)**2.2; m=u*.055/.36; c.sweep([(u+m*.6,yb-.060),(u,yb),(u-m*.6,yb+.052)],.0066,z/w+.024,.8,kk=.001,lab=47)
    c.pop()
@part(52)
def snake(c,p,r=.022,z=.004,open_=0,u0=0,scale=True,hd=True):
    """p: spine from tail to head"""
    p=np.asarray(p,float); n=len(p); t=np.linspace(0,1,n); rr=r*np.interp(t,[0,.25,.7,.93,1],[.10,.75,1,.85,.72]); c.sweep(p,rr,z,.85,kk=.004)
    d=np.gradient(p,axis=0); L=np.hypot(*d.T); d/=L[:,None]+1e-9; nn=np.column_stack([-d[:,1],d[:,0]]); s=np.concatenate([[0],np.cumsum(L[1:])])
    if scale:
        for q0 in np.arange(.03,s[-1]*.93,.062):
            j=(s>q0)&(s<q0+.020); j.sum()>1 and c.stroke(p[j],rr[j]*.95,44,only=52)
        k=u0%.017
        while k<s[-1]*.985:
            i=np.array([np.interp(k,s,p[:,j]) for j in(0,1)]); m=np.array([np.interp(k,s,nn[:,j]) for j in(0,1)]); dd=np.array([m[1],-m[0]]); q=np.interp(k,s,rr)
            c.groove([i+m*q*.95+dd*q*.35,i+dd*q*-.25,i-m*q*.95+dd*q*.35],r*.10,r*.24,.002); k+=.0165
    if hd:
        h=p[-1]; a=math.atan2(d[-1][1],d[-1][0]); c.push(*h,r,a); c.ell(.7,0,1.55,1.12,1.25,z/r,kk=.2); c.ell(1.55,0,.95,.72,.95,z/r,kk=.2)
        for sg in(-1,1): c.ell(.80,sg*.56,.36,.27,1.5,z/r,rot=-sg*.35,kk=.03,lab=44); c.tint(.84,sg*.56,.30,.075,57,-sg*.35,only=44); c.sweep([(.20,sg*.92),(.70,sg*.93),(1.35,sg*.50)],[.10,.17,.08],1.40,.8,kk=.02,sp=8)      # slit eyes under a hard brow
        c.groove([(2.45,0),(1.6,-.52)],.10,.25)
        if open_>.04: e=float(open_); c.sweep([(2.4,0),(2.4+.9*e,.05),(2.4+1.4*e,.32*e)],[.13,.10,.03],z/r,.8,sp=8,lab=47); c.sweep([(2.4+.8*e,.04),(2.4+1.4*e,-.22*e)],[.09,.03],z/r,.8,lab=47)
        c.pop()
@part(60)
def plant(c,x,y,h=.24,z=.004,wave=0,gone=0):
    """the thorny plant that makes the old young"""
    k=1-gone
    if k<=.02: return
    p=spline([(x,y),(x+.012+wave*.3,y+h*.5*k),(x+wave,y+h*k)],16); c.sweep(p,[.0085,.007,.005],z,.8)
    for i in range(3,15,2):
        q=p[i]; sg=1 if (i//2)%2 else -1; l=.062*(1-.35*i/15)*k
        leaf=np.array([q,q+[sg*l*.35,l*.42],q+[sg*l,l*.52],q+[sg*l*.55,l*.05]]); c.plate(spline(leaf,24,True),.012,.012,z); c.groove([q,q+[sg*l*.85,l*.44]],.0018,.004,.003)
    q=p[-1]
    for a in range(8): d=np.array([math.cos(a*math.pi/4),math.sin(a*math.pi/4)])*k; c.ell(*(q+d*.021),.0125*k,.0075*k,.013,z+.004,rot=a*math.pi/4,kk=.001,lab=47)
    c.ell(*q,.0115*k,.0115*k,.018,z+.006,kk=.001,lab=44)
@part(62)
def staff(c,p0,p1,r=.0085,z=.05,top='mace',side=1):
    p0,p1=np.array(p0),np.array(p1); c.sweep([p0,p1],r,z,.8,kk=.002); d=(p1-p0)/np.hypot(*(p1-p0)); n=np.array([-d[1],d[0]])*side
    if top=='mace':
        q=p1; c.L=44; c.ell(*q,.030,.036,.030,z,rot=math.atan2(d[1],d[0]),kk=.004)
        for s in(-.6,-.2,.2,.6): c.groove([q-d*.034+n*s*.026,q+n*s*.034,q+d*.034+n*s*.022],.0032,.006,.01,sp=10)
        for o in(-.040,.040): c.sweep([q+d*o-n*.012,q+d*o+n*.012],.006,z+.006,.8,kk=.001)
    if top=='axe':
        q=p1-d*.03; b=np.array([q+d*.022,q+d*.050+n*.075,q+d*.012+n*.098,q-d*.045+n*.080,q-d*.018]); c.plate(spline(b,40,True),.020,.020,z,kk=.002,lab=77); c.groove([q+d*.030+n*.070,q-d*.028+n*.066],.003,.006,.01); c.sweep([q-d*.026,q+d*.030],r*1.55,z+.006,.8,kk=.001,lab=44); c.ell(*(p1+d*.006),r*1.5,r*1.6,.018,z,kk=.001)
if __name__=='__main__':
    import time; t=time.time(); S=900
    c=Canvas(3000,1900,S,0,1880)
    figs=1
    c.push(.40,1.05,.95); figure(c,'enkidu',dict(af=(30,95),ab=(-28,10))); c.pop()
    gazelle(c,.95,1.08,.5); gazelle(c,1.5,1.08,.5,True,1); cedar(c,2.0,1.08,.9); palm(c,2.45,1.08,.85); reeds(c,2.75,1.08,7,.4); star(c,2.95,1.8,.1); ringpost(c,3.1,1.08,.85)
    wall(c,.05,1.05,.06,.42); ziggurat(c,1.4,.06,.62,.55); boat(c,2.2,.18,.75); water(c,1.75,2.75,.02,.2); fish(c,2.95,.1,.2)
    t2=np.linspace(0,1,80); snake(c,np.column_stack([1.85+.9*t2,.72+.07*np.sin(t2*14)]),.03,open_=1); plant(c,2.95,.55,.3); crescent(c,2.8,.95,.05); staff(c,(3.2,.1),(3.2,.9)); staff(c,(3.1,.1),(3.1,.7),top='axe'); border(c,0,3.3,.52)
    print('t',time.time()-t); cv2.imwrite('things.jpg',preview(cv2.GaussianBlur(c.b,(0,0),.9)),[1,92])
