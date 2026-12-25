# joins the shots: seg/*.mp4 + score-master.wav -> the full film, plus the pieces and pictures the player page needs
import subprocess,json,os,sys; from film import FILM
run=lambda c:subprocess.run(c,shell=True,check=True)
names=[n for n,_ in FILM]; dur={n:c.dur for n,c in FILM}; st={}; u=0
for n in names: st[n]=u; u+=dur[n]
miss=[n for n in names if not os.path.exists(f'seg/{n}.mp4')]; assert not miss or '--part' in sys.argv,miss
names=[n for n in names if n not in miss]
G=[]; 
for n in names:   # pieces of at most 36 s; a chapter always starts a new one
    if not G or dur[n]==6 or n=='t2' or n=='z1' or sum(dur[x] for x in G[-1])+dur[n]>36: G.append([])
    G[-1].append(n)
segs=[]
for i,g in enumerate(G):
    open('l.txt','w').write(''.join(f"file 'seg/{n}.mp4'\n" for n in g)); run(f'ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy -movflags +faststart page/v{i:02d}.mp4'); segs.append(dict(f=f'v{i:02d}.mp4',s=st[g[0]],d=sum(dur[n] for n in g)))
CH=[('o1','Оршил',0,'o2',7),('c1','Элсэн гариг',0,'a3',10),('c2','Амтлагч',0,'b3',10),('c3','Эзэнт гүрэн',0,'d1',4),('c4','Хоёр угсаа',0,'e1',7),('c5','Урвалт',0,'f2',10),('c6','Цөлийн ард түмэн',0,'g2',11),('c7','Элсний аварга',0,'h1',8),('c8','Ирээдүйг харсан хүн',0,'i1',11),('c9','Юуны тухай ном бэ?',0,'j4',11.5),('c10','Номын түүх',0,'k3',11.5),
 ('t2','Оршил',1,'t2',11),('m1','Арван хоёр жилийн дараа',1,'l3',11),('m2','Хуйвалдаан',1,'n1',11.5),('m3','Бэлэг',1,'p1',11.5),('m4','Ирээдүйн тор',1,'q3',11.5),('m5','Сонголт',1,'r3',11.5),('m6','Мессиа юу хэлэв?',1,'s3',9),('z1','Төгсгөл',1,'r4',7)]
ch=[]
for i,(n,t,p,a,k) in enumerate(CH):
    if n not in names or a not in names: continue
    run(f'ffmpeg -v error -y -ss {k} -i seg/{a}.mp4 -frames:v 1 -vf scale=480:-2 -q:v 4 page/c{i:02d}.jpg'); ch.append(dict(t=t,p=p,s=st[n],img=f'c{i:02d}.jpg'))
run('ffmpeg -v error -y -ss 11 -i seg/o2.mp4 -frames:v 1 -vf scale=1280:-2 -q:v 3 page/poster.jpg'); run('ffmpeg -v error -y -i score-master.wav -af volume=-2.5dB -b:a 160k page/score.mp3')
open('page/film.js','w').write('const FILM='+json.dumps(dict(total=912,segs=segs,chapters=ch),ensure_ascii=False,indent=0)+';\n')
if not miss:
    open('l.txt','w').write(''.join(f"file 'seg/{n}.mp4'\n" for n in names)); run('ffmpeg -v error -y -f concat -safe 0 -i l.txt -i score-master.wav -map 0:v -map 1:a -c:v copy -af volume=-2.5dB -c:a aac -b:a 192k -movflags +faststart -metadata title="Dune + Dune Messiah" dune-full.mp4')
print(len(segs),'pieces, largest',max(os.path.getsize('page/'+s['f'])/1e6 for s in segs),'MB')
