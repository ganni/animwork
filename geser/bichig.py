# the old Mongolian script written by hand: the film's title in Dashitseden's writing, and a brush that writes it stroke by stroke in the right order
from g import *
from functools import lru_cache
TTF='Dashitseden.ttf'
# This font has its own spelling. In a word with э, ө, ү (or with и alone) х is U+1888 and г is U+1889, not U+182C and U+182D, and the у or ү of a case ending needs U+180B after it. With the usual spelling it draws wrong letters.
TITLE=['ᠠᠷᠪᠠᠨ','ᠵᠦ\u1889\u202fᠦ\u180bᠨ','ᠡᠵᠡᠨ','\u1889ᠡᠰᠡᠷ','ᠬᠠᠭᠠᠨ\u202fᠤ\u180b','ᠲᠤᠭᠤᠵᠢ']      # Арван зүгийн эзэн Гэсэр хааны тууж
UP=[0,.62,0,0,.26,0]          # how far a case ending moves up towards its word, in letter heights
LAST=('uniE273','uniE353','uniE233')      # last letters that leave a hairline gap in the font: they are moved up by a hair
def hand_word(i,z):           # word i of the title as one outline, running down from (0,0); z: letter height
    import uharfbuzz as hb
    F=hb.Font(hb.Face(hb.Blob.from_file_path(D+'/'+TTF))); u=F.face.upem; B=hb.Buffer(); B.add_str(TITLE[i]); B.guess_segment_properties(); B.direction='ltr'; hb.shape(F,B); f=font(u,TTF); o=skia.OpBuilder(); X=dy=0
    for a,p in zip(B.glyph_infos,B.glyph_positions):
        n=F.glyph_to_string(a.codepoint)
        if n=='uni202F': dy-=UP[i]*u
        else:
            P=f.getPath(a.codepoint)
            if P is not None: q=skia.Path(); m=skia.Matrix(); m.setTranslate(X+p.x_offset+dy-(u/32 if n in LAST else 0),-p.y_offset); P.transform(m,q); o.add(q,skia.kUnion_PathOp)
        X+=p.x_advance
    R=o.resolve(); m=skia.Matrix(); m.setScale(z/u,z/u); m.postRotate(90); R.transform(m); return R
def at(P,x,y): m=skia.Matrix(); m.setTranslate(x,y); q=skia.Path(); P.transform(m,q); return q
# The way of the brush through each word, in writing order: word -> strokes -> parts, points at letter height 330. 'gap': a case ending follows
_A=[(104,4),(140,28),(165,60),(158,78),(110,118),(60,160),(44,172)]
def _T(y): return [(102,y),(108,y+55),(138,y+115),(188,y+157),(250,y+167),(310,y+153),(355,y+110),(378,y+62),(378,y+35)]
_L=lambda y:[(95,y),(55,y+6),(20,y+38),(10,y+78),(30,y+118),(60,y+123),(95,y+103)]
WAY=[
 [[_A,[(44,172),(62,160),(92,155),(104,175),(104,205),(88,235),(46,262)],[(46,262),(66,252),(95,248),(104,265),(101,318),(90,345),(40,398),(-20,452)]],[[(-12,335),(15,338),(45,360),(72,378)]],
  [[(60,378),(85,366),(102,385),(101,480),(100,520),(82,555),(50,572),(22,545),(22,500),(45,462),(90,446),(130,445),(175,475),(193,515),(175,560),(120,612),(46,668)],[(46,668),(70,656),(98,656),(102,680)]+_T(740)[0:]]],
 [[[(95,5),(130,15),(158,40),(150,55),(110,90),(50,155),(-20,200)],[(50,140),(80,120),(100,130),(101,200),(101,215)],_L(212),[(101,212),(101,330),(85,365),(40,420),(-20,478)],[(50,410),(80,388),(100,395),(102,470),(88,505),(62,545),(38,565)],[(38,565),(70,535),(95,532),(118,560),(110,600),(60,680),(-20,785),(-110,875),(-160,905),(-178,885),(-180,820),(-175,775)]],
  'gap',[[(101,1040),(101,1050)],_L(1035),[(101,1040),(101,1180)]+_T(1215)[0:]]],
 [[_A,[(44,172),(62,160),(95,155),(105,180),(103,300),(100,330)]],[[(8,268),(20,275),(35,310),(60,324),(95,318)]],[[(100,330),(100,370),(88,410),(45,445)],[(45,445),(66,434),(95,430),(101,450)]+_T(518)]],
 [[[(40,58),(65,30),(100,2),(140,4),(180,30),(188,62),(165,95),(110,140),(60,180),(30,198)],[(30,198),(60,180),(90,172),(101,190),(101,225),(85,258),(50,295)],[(50,295),(80,270),(130,266),(170,250),(200,243)],[(200,243),(165,275),(110,330),(45,385)],[(45,385),(75,378),(98,380),(102,400),(101,430),(88,465),(45,498)],[(45,498),(70,485),(98,483),(102,505),(101,590),(80,620),(40,665),(-22,712)]],[[(-12,595),(15,598),(45,615),(70,635)]],[[(75,625),(110,618),(155,632),(188,670),(192,705),(170,745),(130,770),(75,792)]]],
 [[[(110,4),(140,12),(145,35),(130,65),(100,92),(70,95),(50,82),(52,70)]],[[(115,68),(150,80),(160,115),(130,150),(80,180),(50,195)],[(50,195),(85,195),(105,205),(102,240),(85,270),(45,312)],[(45,312),(70,300),(98,295),(105,310),(102,345),(85,380),(45,420)],[(45,420),(70,408),(98,402),(106,415),(102,440),(85,470),(45,510)],[(45,510),(70,500),(98,494),(106,505),(102,530),(85,560),(45,603)],[(45,603),(70,592),(98,588),(104,605)]+_T(668)],[[(-60,415),(-45,425),(-20,440),(5,438)]],[[(-65,490),(-45,505),(-20,515),(0,512)]],
  'gap',[[(98,1105),(98,1190),(98,1215),(80,1245),(45,1258),(20,1230),(22,1180),(50,1135),(95,1120),(140,1125),(178,1155),(190,1205),(175,1250),(140,1295),(100,1335)]]],
 [[[(120,135),(90,110),(75,60),(85,15),(110,2),(150,8),(172,40),(168,75),(140,120),(90,170),(45,208)],[(45,208),(75,195),(100,195),(110,215),(105,250),(101,262)],_L(262),[(101,262),(101,420),(85,450),(42,475)],[(42,475),(70,462),(98,460),(106,475),(102,500),(85,530),(42,567)],[(42,567),(70,556),(98,552),(108,565),(102,600),(101,612)],_L(612),[(101,612),(101,840)]],[[(5,800),(20,808),(35,840),(60,854),(95,850)]],[[(101,840),(101,930),(95,970),(70,1005),(25,1042)]],[[(75,1000),(110,975),(150,985),(165,1020),(160,1050),(130,1095),(90,1130),(50,1152)]],[[(-60,470),(-45,480),(-20,500),(5,497)]],[[(-65,545),(-45,560),(-20,570),(0,568)]]],
]
def _sm(p,n=12):              # a smooth line through points
    p=np.asarray(p,float); g=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]; u=np.arange(n)[:,None]/n
    if len(p)==2: return np.linspace(p[0],p[1],n+1)
    for i in range(1,len(g)-2): a,b,c,d=g[i-1:i+3]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.vstack(o+[p[-1:]])
def way(i):
    o=[]; dy=0
    for s in WAY[i]:
        if s=='gap': dy-=UP[i]*330
        else: o.append(np.vstack([_sm(q) for q in s])+[0,dy])
    return o
Q=2                           # written letters are kept at twice the size
class Written:                # a word being written: every point of its letters knows when the brush passes
    def __init__(s,i,P,x,y,z):
        s.X,s.Y=x,y; b=P.getBounds(); s.ox,s.oy=b.left()-6,b.top()-6; w,h=int((b.width()+12)*Q),int((b.height()+12)*Q); su=skia.Surface(w,h); c=su.getCanvas(); c.clear(0); c.scale(Q,Q); c.translate(-s.ox,-s.oy)
        c.drawPath(P,skia.Paint(Color=0xffffffff,AntiAlias=True)); c.drawPath(P,skia.Paint(Color=0xffffffff,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.,StrokeJoin=skia.Paint.kRound_Join)); s.m=su.makeImageSnapshot().toarray()[:,:,3].astype(np.float32)/255
        p,tm,up,u,last=[],[],[],0.,None
        for q in (a*z/330 for a in way(i)):
            if last is not None: d=hypot(*(q[0]-last)); v=np.linspace(0,1,8)[1:-1]; p+=[last+(q[0]-last)*k for k in v]; tm+=list(u+d*.7*v); up+=[1]*6; u+=d*.7      # in the air, from stroke to stroke
            l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; p+=list(q); tm+=list(u+l); up+=[0]*len(q); u+=l[-1]; last=q[-1]
        s.p,s.t,s.up,s.len=np.array(p),np.array(tm)/u,np.array(up),u
        I=np.full((h,w),255,np.uint8); k=s.up==0; g_=((s.p[k]-[s.ox,s.oy])*Q).round().astype(int).clip(0,[w-1,h-1]); first={}
        for a,v in zip(map(tuple,g_),s.t[k]): first.setdefault(a,v); I[a[1],a[0]]=0
        lab=cv2.distanceTransformWithLabels(I,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)[1]; T=np.zeros(lab.max()+1,np.float32)
        for a,v in first.items(): T[lab[a[1],a[0]]]=v
        s.T=cv2.GaussianBlur(T[lab],(0,0),2.2)
    def tip(s,f): return s.X+np.interp(f,s.t,s.p[:,0]),s.Y+np.interp(f,s.t,s.p[:,1]),np.interp(f,s.t,s.up)      # where the brush is, and whether it is in the air
    def draw(s,g,f):          # written as far as f; fresh gold is brighter
        a=s.m*np.clip((f*1.02-s.T)/.012,0,1); hot=np.exp(-np.clip(f-s.T,0,1)/.10); A=np.stack([np.clip(a*(c+(v_-c)*.6*hot),0,255) for c,v_ in zip(hx(GOLD),(255,238,176))]+[a*255],2).astype(np.uint8); B=np.stack([a*255,a*255*(.25+.55*hot),a*0,a*255],2).astype(np.uint8)
        for cv,v in((g.c,A),(g.m,B)): cv.save(); cv.translate(s.X+s.ox,s.Y+s.oy); cv.scale(1/Q,1/Q); cv.drawImage(skia.Image.fromarray(np.ascontiguousarray(v),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kNone)); cv.restore()
def bir(g,x,y,lift=0.,v=(0.,0.),t=0.,k=1.):      # бийр, the writing brush. (x,y): its tip; lift: 0 on the paper, 1 in the air; v: how fast it goes, px a second. Hair loaded with gold, horn collar, lacquered handle, silk tassel
    th=.47+.035*sin(t*1.3)+.10*max(-1,min(1,v[0]/900)); ax=np.array([sin(th),-cos(th)]); on=1-min(1,lift); s=hypot(*v); d=np.array(v)/(s+1e-6)*min(1,s/700)*on; tip=np.array([x,y]); L=74*k
    F=tip+ax*L*(1-.08*on)+d*13*k      # the hand goes ahead, the hair follows
    c=[F,F-ax*.38*L,F-ax*.70*L-d*2*k,tip]; hair=limb([tuple(p) for p in c],[9.6*k,13.6*k+1.2*k*on,10.6*k,5.4*k,1.1*k],12,False); T_=F+ax*318*k
    g.f(limb([tuple(tip+[10*k,14*k]),tuple(F+[20*k,30*k]),tuple(T_+[30*k,46*k])],[3*k,12*k,9*k],6),'#000000',.55,None,9*k)
    g.body(hair,'#ead9b4',None,0,.5,.3,7*k); n=np.array([-ax[1],ax[0]]); r=rn(4)
    for i in range(13): o=(i-6)/6; g.ln([tuple(F+n*o*8.6*k),tuple(c[1]+n*o*12*k),tuple(c[2]+n*o*8.4*k),tuple(tip+n*o*1.2*k)],1.5*k,UMB if i%2 else '#fff6de',.55,0,False)
    g.clip(hair); m=lambda q,o:c[1]*(1-q)+c[2]*q+n*o      # the gold has climbed into the hair, higher on some than on others
    E=[tuple(m(.42+.55*r.uniform(-1,1),o*16*k)) for o in np.linspace(-1,1,15)]; g.leaf(poly(E+[tuple(tip+n*20*k-ax*8*k),tuple(tip-n*20*k-ax*8*k)]),1,0,'#f2c766',glow=.55*on+.2)
    for i in range(9): o=(i-4)/4; g.ln([tuple(m(.5,o*9*k)),tuple(c[2]+n*o*7*k),tuple(tip+n*o*k)],1.3*k,'#8a5a1c',.55,0,False)
    g.pop(); g.leaf(hair,.9,1.3*k)
    g.push(F[0],F[1],th,k); B=lambda y0,y1,w0,w1,b=0.:cr([(-w0,-y0),(-(w0+w1)/2-b,-(y0+y1)/2),(-w1,-y1),(0,-y1-1.5),(w1,-y1),((w0+w1)/2+b,-(y0+y1)/2),(w0,-y0),(0,-y0+2.5)])
    def ring(y,w,h=3.4): g.body(rect(-w,-y-h,w,-y,1.6),'#d9a440',GOLD,1.2,.3,.4,4)
    P=B(26,96,8.4,9.2,.6); g.body(P,LAPIS,GOLD,1.5,.5,.25,7); [(g.leaf(join(*[circ(3.1*cos(a),-36-i*12.6+3.1*sin(a),1.55) for a in np.arange(5)*2*pi/5-pi/2])),g.f(circ(0,-36-i*12.6,1.2),CORAL)) for i in range(5)]; [g.leaf(circ(o,-42.3-i*12.6,1.)) for i in range(4) for o in(-5.6,5.6)]; P=B(100,292,9.2,7.2,1.1); g.body(P,CINN,GOLD,1.5,.5,.22,7); g.leaf(poly([(3.6*sin((y-124)*pi/19),-y) for y in range(124,282,2)],False),1,1.3)
    for i in range(8): o=1 if i%2 else -1; g.leaf(poly(spir(-o*1.6,-133.5-i*19,3.9,1.25,pi/2*o,o,14,.15),False),1,1.2); g.leaf(circ(o*4.9,-138-i*19,1.1))      # a running vine of clouds
    g.body(B(-1,22,10.4,8.6,.9),'#1b1418',GOLD,1.6,.4,.35,6); ring(2,10.6); ring(17,9.4); ring(23,9.2,4); ring(95.5,10.,4.6); ring(120,9.9,2.4); ring(284,8.2,2.4); ring(291,8.,4)
    g.body(B(296,312,6.4,5.,1.8),JADE,GOLD,1.4,.4,.45,4); g.leaf(circ(0,-316,4.2)); g.f(limb([(-3.6,-34),(-4.2,-190),(-3,-282)],[1.5,1.7,1.1],8),'#fff0d0',.42,None,1.1); g.pop()
    sw=12*sin(t*2.1+.6)+7*sin(t*3.3)-.030*v[0]; a=T_+[1.5*k,0]; b=a+[(9+.22*sw)*k,(26-.006*abs(v[0]))*k]; e=a+[(10+.62*sw)*k,56*k]; g.ln([tuple(a),tuple((a+b)/2+[5*k,-5*k]),tuple(b),tuple(e)],3.2*k,'#e8b84a'); u=np.array([.42*sw/60,1.]); u/=np.hypot(*u); w=np.array([u[1],-u[0]])
    g.body(circ(b[0],b[1],5.2*k),JADE,GOLD,1.3*k,.4,.4,3); q=e+u*10*k
    for i in range(15): o=(i-7)/7; z=e+u*(66+5*cos(i*2.3))*k+w*(o*12+.16*sw+2.2*sin(t*2.6+i*.5))*k; g.f(brush([tuple(q+w*o*4.4*k),tuple((q+z)/2+w*(o*3.4)*k),tuple(z)],3.6*k,.7,.25),mix(CINN,CORAL,.5+.5*sin(i*1.9)),1)
    g.body(cr([tuple(e+w*-4.6*k),tuple(e-u*4*k),tuple(e+w*4.6*k),tuple(q+w*5.4*k),tuple(q-w*5.4*k)]),CORAL,GOLD,1.4*k,.4,.3,3); g.leaf(limb([tuple(q-w*5.4*k),tuple(q+w*5.4*k)],[1.5*k,1.5*k],2),1)
