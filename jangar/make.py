# renders the film scene by scene: python3 make.py all | python3 make.py only a1,a2   (run several at once; each takes the next free scene)
# every scene also holds the change from the one before it: the new cloth is drawn over the old one, with a sewn cord edge
import sys,time,os,subprocess; from film import *
import importlib
for c_ in sorted(f[:-3] for f in os.listdir('.') if f.startswith('ch') and f.endswith('.py')): importlib.import_module(c_)   # the redrawn scenes
C_=dict(FILM)
W=36; names=[n for n,_ in FILM]; C_=dict(FILM); FX=1920; FY=1080
yy,xx=np.mgrid[0:FY,0:FX].astype(np.float32); HD=xx+.16*(yy-540)+24*np.sin(yy/64); r_=np.hypot(xx-960,yy-520); an=np.arctan2(yy-520,xx-960); RD=r_+16*np.sin(an*14); TW=.30*yy; TR=an*150*.62
GO=np.float32([222,166,62]); RE=np.float32([140,26,34])
def mix(a,b,u,kind):
    v=u*u*(3-2*u)
    if kind=='r': d=RD-(-90+v*1330); tw=TR+.12*r_
    elif kind=='x': d=HD-(-190+v*2360); tw=TW
    else: d=(FX-HD)-(-190+v*2360); tw=TW
    ys=np.where((d<90).any(1))[0]
    o=a.astype(np.float32)
    if not len(ys): return a
    sh=1-.55*np.exp(-np.clip(d,0,None)/26)*(d>0); o*=sh[:,:,None]
    m=np.clip(.5-(d+44),0,1)[:,:,None]; o=o*(1-m)+b.astype(np.float32)*m      # the new cloth, behind its border
    k=(np.clip(d+44.5,0,1)*np.clip(.5-(d+17),0,1))[:,:,None]; st=np.where((np.abs(d+31)<2.2)&(np.sin(tw*.42)>-.1),1.75,1.)*(.86+.14*np.cos((d+31)/14*1.4)); o=o*(1-k)+RE*st[:,:,None]*k
    q=np.clip(1-np.abs(d+9)/9.5,0,1); h=np.sqrt(np.clip(1-((d+9)/9.5)**2,0,1)); c=(np.abs(d+9)<9.5)[:,:,None]*np.clip(q*6,0,1)[:,:,None]; o=o*(1-c)+GO*(.38+.62*h*(.80+.34*np.sin(tw*.62+d*.34)))[:,:,None]*c
    return np.clip(o,0,255).astype(np.uint8)
def kind(i): return 'r' if C_[names[i]].kind=='card' or names[i] in('o2','z1') else ('x' if i%2 else '-x')
def frames(n):
    i=names.index(n); s=C_[n](); p=C_[names[i-1]]() if i else None; N=int(s.dur*60)
    for k in range(N):
        f_=s.frame(k/60)
        if p is not None:
            if k<W: f_=mix(p.frame(p.dur+k/60),f_,(k+1)/(W+1),kind(i))
            else: p=None
        if i==0 and k<60: f_=(f_*(k/60)).astype(np.uint8)
        if i==len(names)-1 and k>N-120: f_=(f_*((N-1-k)/119)).astype(np.uint8)
        yield f_
def go(n):
    out=f'seg/{n}.mp4'
    if os.path.exists(out): return
    try: os.close(os.open(f'seg/{n}.lock',os.O_CREAT|os.O_EXCL))
    except FileExistsError: return
    a=time.time(); V='-c:v libx264 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv -video_track_timescale 60000 -map_metadata -1'
    q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - {V} -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -g 120 seg/{n}.part.mp4 {V} -preset fast -crf 26 -maxrate 2300k -bufsize 7M -g 120 seg/w_{n}.part.mp4'.split(),stdin=subprocess.PIPE)
    for f_ in frames(n): q.stdin.write(np.ascontiguousarray(f_).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(f'seg/w_{n}.part.mp4',f'seg/w_{n}.mp4'); os.rename(f'seg/{n}.part.mp4',out); print(n,round(time.time()-a),round(os.path.getsize(out)/1e6,1),round(os.path.getsize(f'seg/w_{n}.mp4')/1e6,1),flush=True)
if __name__=='__main__':
    for n in (sys.argv[2].split(',') if sys.argv[1]=='only' else names):
        try: go(n)
        except Exception as e: print('FAIL',n,repr(e),flush=True)
