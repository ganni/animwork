# joins the film. python3 pack.py enc   -> web/<scene>.mp4 (small) and full/<scene>.mp4 (large) for every finished scene
#                 python3 pack.py join  -> geser-film.mp4, and page/ (pieces of at most 36 s, sound, pictures, film.js)
import subprocess,json,os,sys; from concurrent.futures import ThreadPoolExecutor; from movie import ORDER,DUR,START,TOTAL,cut; from words import CH
run=lambda c:subprocess.run(c,shell=True,check=True)
KF='-force_key_frames 0 -bf 3 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an -movflags +faststart'
HEAVY='f7 c5 j5 j4 g3 g2 c3 g5 c7 f1 f5 a1 j2 f4 h8 b9 e1 i4 f6 c6 o2 g6 g4 b10 e3 b1 h1 b8 h9 e4 i5 h6'.split()      # much movement: a little more compression, or the film passes the 500 MB limit for one file
def enc(n):
    src=f'seg/{n}.mp4'
    for d,o in(('full','-crf 25 -maxrate 6.8M -bufsize 13M' if n in HEAVY else '-crf 23.7 -maxrate 9M -bufsize 14M'),('web','-crf 29.5 -maxrate 3.2M -bufsize 6M')):
        out=f'{d}/{n}.mp4'
        if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(src): continue
        run(f'nice -n 12 ffmpeg -v error -y -threads 1 -i {src} -c:v libx264 -preset faster {o} -x264-params aq-mode=3 {KF} {d}/{n}.tmp.mp4'); os.replace(f'{d}/{n}.tmp.mp4',out)
if sys.argv[1]=='enc':
    todo=[n for n in ORDER if os.path.exists(f'seg/{n}.mp4')] if len(sys.argv)<3 else sys.argv[2].split(',')
    list(ThreadPoolExecutor(3).map(enc,todo)); mb=lambda d:sum(os.path.getsize(f'{d}/{n}.mp4') for n in todo)/1e6; s=sum(DUR[n] for n in todo)
    print(len(todo),'scenes; full',round(mb('full')),'MB -> whole film about',round(mb('full')*TOTAL/s),'; web',round(mb('web')),'MB -> about',round(mb('web')*TOTAL/s)); sys.exit()
os.makedirs('page',exist_ok=True); G=[]
for n in ORDER:      # pieces of at most 36 s; a chapter always starts a new one
    if not G or n[0]=='x' or n=='z1' or sum(DUR[x] for x in G[-1])+DUR[n]>36: G.append([])
    G[-1].append(n)
segs=[]
def cat(names,d,out,extra=''):
    l=f'/tmp/l{abs(hash(out))}.txt'; open(l,'w').write(''.join(f"file '{os.getcwd()}/{d}/{n}.mp4'\n" for n in names)); run(f'ffmpeg -v error -y -f concat -safe 0 -i {l} {extra} -movflags +faststart {out}')
for i,g in enumerate(G): cat(g,'web',f'page/v{i:02d}.mp4','-c copy'); segs.append(dict(f=f'v{i:02d}.mp4',s=START[g[0]],d=sum(DUR[n] for n in g)))
PIC={'':('o2',8),'I':('a2',4),'II':('b8',4),'III':('c4',4),'IV':('d1',9),'V':('e4',3.5),'VI':('f7',3),'VII':('g3',3),'VIII':('h6',3),'IX':('i5',9),'X':('j2',8),'XI':('k3',8),'XII':('l3',4)}
ch=[]
for i,(num,t) in enumerate(CH):
    n='o1' if not num else [x for x in ORDER if x[0]=='x'][i-1]; a,k=PIC[num]
    run(f'ffmpeg -v error -y -ss {k} -i seg/{a}.mp4 -frames:v 1 -vf scale=640:-2 -q:v 3 page/c{i:02d}.jpg'); ch.append(dict(n=num,t=t,s=START[n],img=f'c{i:02d}.jpg'))
run('ffmpeg -v error -y -ss 9 -i seg/o2.mp4 -frames:v 1 -vf scale=1600:-2 -q:v 3 page/poster.jpg')
for a,b in(('mix','voice'),('music-only','music')): run(f'ffmpeg -v error -y -i snd/{a}.wav -af volume=-1.4dB -b:a {"160k" if b=="voice" else "112k"} page/{b}.mp3')
from narr import L; import re
P=json.load(open('snd/places.json')); T={n+h:re.sub(r'[{}]','',s) for n,a,b in L for h,s in(('a',a),('b',b)) if s}; lines=[[v[0],round(v[0]+v[1],2),T[k]] for k,v in sorted(P.items(),key=lambda x:x[1][0])]
open('page/film.js','w').write('const FILM='+json.dumps(dict(total=TOTAL,segs=segs,chapters=ch,lines=lines),ensure_ascii=False,indent=0)+';\n')
cat(ORDER,'full','geser-film.mp4','-i snd/mix.wav -map 0:v -map 1:a -c:v copy -af volume=-1.4dB -c:a aac -b:a 224k -metadata title="Гэсэр"')
sz=lambda p:os.path.getsize(p)/1e6
print(len(segs),'pieces, page',round(sum(sz('page/'+f) for f in os.listdir('page'))),'MB, film',round(sz('geser-film.mp4')),'MB')
