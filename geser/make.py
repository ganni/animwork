# renders the film scene by scene into seg/: python3 make.py mark (once), then python3 make.py all (start several; each takes the next free scene) | python3 make.py only a1,a2
# a scene also holds the change from the one before it, so after changing a scene render the next one again too
import sys,time,os,subprocess; from movie import *
SW=36
def frames(n):
    i=ORDER.index(n); s=Scene(n); p=Scene(ORDER[i-1]) if i else None; N=int(round(DUR[n]*60)); kd=kind(n) if i else ''
    for k in range(N):
        f=s.frame(k/60)
        if i and k<SW: f=change(p.frame(DUR[p.n]+k/60),f,(k+1)/(SW+1),kd)
        if i==0 and k<60: f=(f*(k/60)).astype(np.uint8)
        if i==len(ORDER)-1 and k>N-120: f=(f*((N-1-k)/119)).astype(np.uint8)
        yield f
def go(n):
    o=f'seg/{n}.mp4'
    if os.path.exists(o): return
    try: os.remove(f'seg/{n}.run')          # a scene is free as long as this marker exists
    except FileNotFoundError: return
    a=time.time(); q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -threads 1 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv -g 120 -video_track_timescale 60000 -map_metadata -1 seg/{n}.part.mp4'.split(),stdin=subprocess.PIPE)
    for f in frames(n): q.stdin.write(np.ascontiguousarray(f).tobytes())
    q.stdin.close(); assert q.wait()==0; os.rename(f'seg/{n}.part.mp4',o); print(n,round(time.time()-a),'s',round(os.path.getsize(o)/1e6,1),'MB',time.strftime('%H:%M'),flush=True)
if __name__=='__main__':
    os.makedirs('seg',exist_ok=True)
    if sys.argv[1] in('only','mark'): [open(f'seg/{n}.run','w').close() for n in (sys.argv[2].split(',') if sys.argv[1]=='only' else ORDER) if not os.path.exists(f'seg/{n}.mp4')]
    if sys.argv[1]=='mark': sys.exit()
    for n in (sys.argv[2].split(',') if sys.argv[1]=='only' else ORDER):
        try: go(n)
        except Exception as e: print('FAIL',n,repr(e),flush=True)
