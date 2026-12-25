# redraws a stretch of a finished scene and leaves the rest as it is: python3 part.py f3 360 -1   (first frame, last frame; both a multiple of 120, -1 = to the end)
import sys; from make import *
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); N=int(round(DUR[n]*60)); b=N if b<0 else b; s=Scene(n); assert a>=120
q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -threads 1 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv -g 120 -video_track_timescale 60000 -map_metadata -1 seg/{n}.m.mp4'.split(),stdin=subprocess.PIPE)
for k in range(a,b): q.stdin.write(np.ascontiguousarray(s.frame(k/60)).tobytes())
q.stdin.close(); assert q.wait()==0
run=lambda c:subprocess.run(c,shell=True,check=True); P=[f'{n}.h',f'{n}.m']; cp='-c copy -video_track_timescale 60000'
run(f'ffmpeg -v error -y -i seg/{n}.mp4 -frames:v {a} {cp} seg/{n}.h.mp4')
if b<N: run(f'ffmpeg -v error -y -ss {b/60+.0001} -i seg/{n}.mp4 {cp} seg/{n}.t.mp4'); P.append(f'{n}.t')
open(f'/tmp/{n}.txt','w').write(''.join(f"file '{os.getcwd()}/seg/{p}.mp4'\n" for p in P)); run(f'ffmpeg -v error -y -f concat -safe 0 -i /tmp/{n}.txt {cp} seg/{n}.j.mp4')
c=int(subprocess.check_output(f'ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 seg/{n}.j.mp4',shell=True).decode().strip().strip(',')); print(n,'frames',c,'want',N); assert c==N
os.replace(f'seg/{n}.j.mp4',f'seg/{n}.mp4'); [os.remove(f'seg/{p}.mp4') for p in P]
