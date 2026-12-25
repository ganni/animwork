# renders the film scene by scene: python3 make.py <worker> <workers> | python3 make.py only a1,a2
import sys,time,os,subprocess; from film import *
W=36; names=[n for n,_ in FILM]; C_=dict(FILM)
WN=(noise(200,900,3)[OY:OY+1080,OX:OX+1920]*200+noise(8,901)[OY:OY+1080,OX:OX+1920]*36+(YY[OY:OY+1080,OX:OX+1920]-540)*.22).astype(np.float32); XF=XX[OY:OY+1080,OX:OX+1920].astype(np.float32)+WN; DUST=np.float32([214,164,104])
def mix(a,b,u):   # wind blows the next scene over the last one
    e=XF-(-420+u*2760); w=np.clip(-e/150,0,1)[:,:,None]; d=(np.exp(-((e+60)/110)**2)*.5*min(1,4*u,4*(1-u)))[:,:,None]; o=a*(1-w)+b*w; return np.clip(o+(DUST-o)*d,0,255).astype(np.uint8)
def go(n):
    out=f'seg/{n}.mp4'
    if os.path.exists(out): return
    try: os.close(os.open(f'seg/{n}.lock',os.O_CREAT|os.O_EXCL))
    except FileExistsError: return
    a=time.time(); i=names.index(n); s=C_[n](); p=C_[names[i-1]]() if i else None; N=int(s.dur*60)
    q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -threads 1 -preset veryfast -crf 22 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 -g 120 -video_track_timescale 60000 -map_metadata -1 seg/{n}.part.mp4'.split(),stdin=subprocess.PIPE)
    for k in range(N):
        f_=s.frame(k/60)
        if p is not None and k<W: f_=mix(p.frame(p.dur+k/60).astype(np.float32),f_,(k+1)/(W+1)); 
        elif p is not None: p=None
        if i==0 and k<60: f_=(f_*(k/60)).astype(np.uint8)
        if i==len(names)-1 and k>N-120: f_=(f_*((N-1-k)/119)).astype(np.uint8)
        q.stdin.write(np.ascontiguousarray(f_).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(f'seg/{n}.part.mp4',out); print(n,round(time.time()-a),round(os.path.getsize(out)/1e6,1),flush=True)
if __name__=='__main__':
    todo=sys.argv[2].split(',') if sys.argv[1]=='only' else names
    for n in todo: 
        try: go(n)
        except Exception as e: print('FAIL',n,repr(e),flush=True)
