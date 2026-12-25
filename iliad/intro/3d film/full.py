import sys,subprocess,threading,queue,render as r,numpy as np,os,time
r.stat=np.load('static.npy'); r.setup(); os.makedirs('seg',exist_ok=True); t=time.time()
def enc(out,crf): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf',str(crf),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',out],stdin=subprocess.PIPE)
for a in range(0,2820,300):
    f=f'seg/{a:05d}.mp4'
    if os.path.exists(f): continue
    p=enc('tmp.mp4',17); c=enc('tmpc.mp4',17) if a==2400 or a==2700 else None
    for n in range(a,min(a+300,2820)):
        p.stdin.write(r.draw(n).tobytes())
        if c: c.stdin.write(r.CLEAN[0].tobytes())
    p.stdin.close(); assert p.wait()==0
    if c: c.stdin.close(); assert c.wait()==0; os.rename('tmpc.mp4',f'seg/c{a:05d}.mp4')
    os.rename('tmp.mp4',f); print(a,round(time.time()-t),os.path.getsize(f)>>20,'MB',flush=True)
print('ALL DONE',flush=True)
