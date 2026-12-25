# after a scene was redone: only the first two seconds of the next scene (they hold the change) are drawn again and joined to the rest. python3 head.py b10 | python3 head.py d2 360 (more frames, always a multiple of 120)
import sys; from make import *
n=sys.argv[1]; F=int(sys.argv[2]) if len(sys.argv)>2 else 120; it=frames(n); q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -threads 1 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv -g 120 -video_track_timescale 60000 -map_metadata -1 seg/{n}.h.mp4'.split(),stdin=subprocess.PIPE)
for k in range(F): q.stdin.write(np.ascontiguousarray(next(it)).tobytes())
q.stdin.close(); assert q.wait()==0
run=lambda c:subprocess.run(c,shell=True,check=True); run(f'ffmpeg -v error -y -ss {F/60+.0001} -i seg/{n}.mp4 -c copy -video_track_timescale 60000 seg/{n}.t.mp4'); open(f'/tmp/{n}.txt','w').write(f"file '{os.getcwd()}/seg/{n}.h.mp4'\nfile '{os.getcwd()}/seg/{n}.t.mp4'\n"); run(f'ffmpeg -v error -y -f concat -safe 0 -i /tmp/{n}.txt -c copy -video_track_timescale 60000 seg/{n}.j.mp4')
c=int(subprocess.check_output(f'ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 seg/{n}.j.mp4',shell=True).decode().strip().strip(',')); print(n,'frames',c,'want',round(DUR[n]*60)); assert c==round(DUR[n]*60)
os.replace(f'seg/{n}.j.mp4',f'seg/{n}.mp4'); os.remove(f'seg/{n}.h.mp4'); os.remove(f'seg/{n}.t.mp4')
