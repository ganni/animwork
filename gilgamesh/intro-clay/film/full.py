import sys,subprocess; from film import *
a,b=float(sys.argv[1]),float(sys.argv[2]); os.makedirs('seg3',exist_ok=True); FPS=60; N=150; f=None
for k in range(int(round(a*FPS)),int(round(b*FPS)),N):
    p=f'seg3/{k:05d}.mp4'
    if os.path.exists(p): continue
    if f is None: f=Film()
    f.warm(k/FPS); t0=time.time()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','15','-g','60','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','seg3/tmp%d.mp4'%k],stdin=subprocess.PIPE)
    for i in range(k,min(k+N,int(round(b*FPS)))): q.stdin.write(f.frame(i/FPS).tobytes())
    q.stdin.close()
    if q.wait()==0: os.rename('seg3/tmp%d.mp4'%k,p); print(p,round(time.time()-t0,1),flush=True)
