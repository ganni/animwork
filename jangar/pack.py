# joins the scenes: seg/*.mp4 + mix.wav -> the full film; seg/w_*.mp4 -> the pieces the player page streams
import subprocess,json,os; from film import FILM,D_
run=lambda c:subprocess.run(c,shell=True,check=True)
names=[n for n,_ in FILM]; dur={n:c.dur for n,c in FILM}; st={}; u=0
for n in names: st[n]=u; u+=dur[n]
miss=[n for n in names if not os.path.exists(f'seg/{n}.mp4')]; assert not miss,miss
G=[]
for n in names:
    if not G or n[0]=='x' or n=='z1' or sum(dur[x] for x in G[-1])+dur[n]>36: G.append([])
    G[-1].append(n)
segs=[]
for i,g in enumerate(G):
    open('l.txt','w').write(''.join(f"file 'seg/w_{n}.mp4'\n" for n in g)); run(f'ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy -movflags +faststart page/v{i:02d}.mp4'); segs.append(dict(f=f'v{i:02d}.mp4',s=st[g[0]],d=sum(dur[n] for n in g)))
PIC=dict(o1=('o1',4),x1=('a4',9),x2=('b3',10),x3=('c2',9),x4=('d3',10),x5=('e2',9),x6=('f4',11),x7=('g2',9.4),x8=('h3',10.4),x9=('i3',10.6),x10=('j4',10.4),x11=('k2',10.4),x12=('l1',8.8),z1=('z1',13)); ch=[]
for i,(n,(a,k)) in enumerate(PIC.items()):
    run(f'ffmpeg -v error -y -ss {k} -i seg/{a}.mp4 -frames:v 1 -vf scale=480:-2 -q:v 4 page/c{i:02d}.jpg'); ch.append(dict(t={'o1':'Оршил','z1':'Төгсгөл'}.get(n) or D_[n].title,s=st[n],img=f'c{i:02d}.jpg'))
run('ffmpeg -v error -y -ss 9 -i seg/o2.mp4 -frames:v 1 -vf scale=1280:-2 -q:v 3 page/poster.jpg'); run('ffmpeg -v error -y -i mix.wav -b:a 160k page/sound.mp3')
open('page/film.js','w').write('const FILM='+json.dumps(dict(total=sum(dur.values()),segs=segs,chapters=ch),ensure_ascii=False,indent=0)+';\n')
open('l.txt','w').write(''.join(f"file 'seg/{n}.mp4'\n" for n in names)); run('ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart -metadata title="Жангар" jangar-full.mp4')
print(len(segs),'pieces, largest',max(os.path.getsize('page/'+s['f'])/1e6 for s in segs),'page MB',sum(os.path.getsize('page/'+f) for f in os.listdir('page'))/1e6)
