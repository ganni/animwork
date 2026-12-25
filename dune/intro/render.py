import sys,time; from scenes import *
for n,c in ALL:
    if n not in sys.argv[1:]: continue
    s=c(); a=time.time(); N=int(s.dur*60)+6; mr=15 if s.dur>6 else 22
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -preset veryfast -crf 18 -maxrate {mr}M -bufsize {mr}M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 -g 60 -movflags +faststart -map_metadata -1 out/sand-{n}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(s.frame(i/60).tobytes())
    p.stdin.close(); assert p.wait()==0; print(n,round(time.time()-a),os.path.getsize(f'out/sand-{n}.mp4')/1e6,flush=True)
