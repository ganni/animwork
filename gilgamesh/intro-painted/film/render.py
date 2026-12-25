"""python3 render.py shot part/of   renders one shot in pieces of 120 frames -> seg4/"""
import sys,os,subprocess,time; name=sys.argv[1]; os.environ['SHOT']=name
from shots import *
i=[s[0] for s in SHOTS].index(name); sh=SHOTS[i]; a0,n=AT[i]; os.makedirs('seg4',exist_ok=True); N=120; f=None
part,of=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')]
for j,k in enumerate(range(0,n,N)):
    p=f'seg4/{a0+k:05d}.mp4'
    if j%of!=part or os.path.exists(p): continue
    if f is None:
        if sh[1]=='wide': import film as fm; f=fm.Film(); f.cam=lambda r:fm.smooth(sh[5],r)
        else: sys.argv=['close.py',name]; import close as cl; f=cl.Shot(name)
    if sh[1]=='wide': f.warm(sh[2]+k/60*sh[4])
    t0=time.time(); tmp=f'seg4/tmp{a0+k}.mp4'
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','15','-g','60','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
    for m in range(k,min(k+N,n)): q.stdin.write(f.frame(sh[2]+m/60*sh[4]).tobytes())
    q.stdin.close()
    if q.wait()==0: os.rename(tmp,p); print(p,name,round(time.time()-t0,1),flush=True)
