import json,re
import os; os.makedirs("db2",exist_ok=True)
src=open('mkdb.py').read();ns={}
exec(src[:src.index("def w(n,o)")],ns);R=ns['R'];OS={s[0]:s for s in ns['S']}
new2=json.load(open('new_ids2.json')) if __import__('os').path.exists('new_ids2.json') else {}
NEW=['shamhat','ninsun','ishtar','bull','decree','statue','gate','siduri','flood','sleep','dive']
R={k:v for k,v in R.items() if k not in NEW};R.update({k:new2.get(k,'0'*32) for k in NEW+['seaslow']})
# story text: (from, to, words)
TX=dict(
line=[(.3,5.3,'Дөрвөн мянган жилийн өмнө энэ түүхийг шавар дээр бичжээ.')],
uruk=[(.3,5.5,'Урукийн хаан Гилгамешийн гуравны хоёр нь бурхан байв. Тэр ард түмнээ дарлана.')],
enkidu=[(.3,5.1,'Ард түмэн залбирахад бурхад түүнтэй тэнцэх зэрлэг хүнийг бүтээв.')],
shamhat=[(.6,4.7,'Энкиду гөрөөстэй хамт өвс идэж, ус уудаг байлаа.'),(4.9,8.9,'Шамхат түүнд талх өгч, хүний амьдралд хөтлөв.')],
meet=[(.4,5.1,'Урукийн хаалган дээр барилдсан ч хэн нь ч дийлсэнгүй.')],
ninsun=[(.6,4.5,'Гилгамеш нэрээ мөнхлөхөөр Хуш модны ойг зорив.'),(4.7,8.9,'Эх Нинсун нь наран бурханд залбирч, Энкидуг хүү болгон өргөв.')],
road=[(.4,4.9,'Тэд сар хагасын замыг гуравхан хоногт туулав.')],
humbaba=[(.3,5.5,'Наран бурхны салхины тусаар тэд түүнийг ялж, ариун хушийг огтлов.')],
ishtar=[(.6,4.4,'Иштар бурхан баатрыг нөхрөө болооч гэж гуйв.'),(4.6,8.9,'Татгалзсанд нь уурлаж, тэр Тэнгэрийн бухыг газарт буулгав.')],
bull=[(.6,4.5,'Бухын амьсгалаар газар цуурч, олон зуун хүн ангалд унав.'),(4.7,8.9,'Энкиду сүүлнээс нь барьж, Гилгамеш бухыг дарав.')],
decree=[(.6,4.7,'«Хумбаба, бух хоёрыг алсны төлөө нэг нь үхэх ёстой.»'),(4.9,8.9,'Энкиду арван хоёр хоног өвдөөд нас барав.')],
loss=[(.7,6.2,'Гилгамеш зургаан өдөр, долоон шөнө андаа гашуудан уйлав.'),(6.6,12.6,'«Би ч бас ингэж үхэх үү?» гэж тэр айн асуув.')],
statue=[(.6,4.5,'Тэр андынхаа хөшөөг алт, номинаар бүтээлгэв.'),(4.7,8.9,'Дараа нь арслангийн арьс нөмөрч, мөнх амийг эрэхээр гарав.')],
gate=[(.6,4.5,'Машу уулын хаалгыг хилэнцэт хүмүүс сахина.'),(4.7,8.9,'Тэр арван хоёр бээр газрыг тас харанхуйд туулав.')],
siduri=[(.6,4.4,'Далайн эрэгт Сидури түүнийг буцахыг ятгав.'),(4.6,8.9,'«Хоолло, бүжиглэ, үр хүүхдээ хайрла. Хүний хувь энэ» гэв.')],
sea=[(.4,4.45,'Завьчин Уршанаби түүнийг Үхлийн усаар гаргав.')],
flood=[(.6,4.7,'Утнапишти бурхны сэрэмжлүүлгээр хөлөг барьж, амьтдыг аварчээ.'),(4.9,8.9,'Үер намжихад бурхад түүнд мөнх амь хайрлав.')],
sleep=[(.6,4.7,'«Зургаан өдөр, долоон шөнө бүү унт» гэж тэр сорив.'),(4.9,9.4,'Гилгамеш шууд нойрсож, долоон талх түүнийг гэрчлэв.')],
dive=[(.6,4.5,'Салахдаа Утнапишти нэгэн нууцыг дэлгэв.'),(4.7,8.9,'Гилгамеш хөлдөө чулуу уяж, далайн ёроолоос ургамлыг олов.')],
snake=[(.3,5.0,'Түүнийг усанд орох зуур могой ургамлыг хулгайлж, хальсаа гуужив.')],
title=[(.5,4.3,'Гилгамеш гэртээ ирж, Урукийн агуу хэрмийг харав.'),(4.6,8.2,'Хүн мөнх бус ч бүтээсэн нь, түүх нь үлддэг.')])
HD=['shamhat','ninsun','ishtar','statue','flood'];SK=.5
for k in HD: TX[k]=[(round(max(.35,a-SK),2),round(b-SK,2),x) for a,b,x in TX[k]]
for k,v in TX.items():
  for a,b,s in v:
    n=len(s.split());assert b-a>=1+.3*n-.45,(k,n,b-a)
D=lambda i:OS[i][5]
S=[]
def old(i,**k):
  s=list(OS[i]);s[2]=k.get('fr',s[2]);s[3]=k.get('dur',s[3]);s[1]=k.get('clip',s[1]);S.append(s)
def add(i,d,n,ds,e=None): S.append([i,i,0,d,n,ds,e])
old('line');old('uruk');old('enkidu')
add('shamhat',9,'Shamhat','Enkidu stands with two gazelles that drink at a pool. Shamhat holds out bread, the gazelles walk away, and Enkidu steps toward her and takes it. The caption reads: Шамхат түүнийг хүн болгов.','fade')
old('meet');S[-1].append('fade')
add('ninsun',9,"Ninsun's blessing",'On the palace roof the goddess Ninsun raises her hands to the rising sun over a smoking incense stand, then holds out a sun pendant to Enkidu while Gilgamesh waits with his axe. The caption reads: Нинсун эхийн ерөөл.','fade')
old('road');S[-1].append('fade');old('humbaba')
add('ishtar',9,'Ishtar',D('ishtar'),'fade');add('bull',9,'The Bull of Heaven','A huge winged bull with a lapis beard and a curled mane comes down from the sky and the ground cracks under it. The two friends stand firm, and the bull fades into a figure of stars. The caption reads: Тэнгэрийн бухыг хоёр анд дарав.');add('decree',9,'The verdict of the gods',D('decree'))
old('loss');S[-1].append('fade')
add('statue',9,"Enkidu's statue",'A clay statue of Enkidu turns to gold and lapis on its pedestal as Gilgamesh reaches out to it. He turns, now long-haired and wearing a lion skin, and walks away. The caption reads: Андынхаа дурсгалд.','fade')
add('gate',9,'The scorpion gate',D('gate'));add('siduri',9,'Siduri',D('siduri'))
old('sea',clip='seaslow',fr=0,dur=4.5);S[-1].append('fade')
add('flood',9,'The flood',D('flood'),'fade');add('sleep',9.5,'The sleep test',D('sleep'))
add('dive',9,'The dive','Stones tied to his feet pull Gilgamesh down from a reed boat to the sea floor, where he reaches the red plant of youth and it begins to glow. The caption reads: Залуужуулах ургамал.')
old('snake');S[-1].append('fade');old('title')
for x in S:
  if x[0] in HD: x[2]=SK;x[3]=round(x[3]-SK,2)
def w(n,o): json.dump(o,open(f'db2/{n}','w'),ensure_ascii=False)
ops=[]
def put(path,o): f=path.replace('/','__')+'.doc';w(f,o);ops.append((path,f))
for k,v in R.items(): put(f'assets/clay-{k}.mp4' if k not in NEW else f'assets/v2-{k}.mp4',{"ref":f"/_blob/{v}","mime":"video/mp4","w":1920,"h":1080})
for s in S:
  i,c,fr=s[:3];fn=('v2-' if i in NEW else 'clay-')+c
  put(f'modules/scene-{i}.js',{"kind":"js","text":f"const FROM = {fr:g};\nconst WORDS = {json.dumps([list(x) for x in TX[i]],ensure_ascii=False)};\nkit.scene('{i}', {{\n  init(kit) {{\n    this.v = kit.video('{fn}.mp4', {{ from: FROM, class: 'film-v' }});\n    kit.stage.append(this.v);\n    this.say = W.story(kit, WORDS{', true' if i=='title' else ''});\n  }},\n  render(t) {{ this.say(t); }},\n}});\n"})
put('modules/shared.js',{"kind":"js","text":"window.W ||= {};\n"})
put('modules/shared-1-story.js',{"kind":"js","text":"""window.W ||= {};
const { seg, eo } = kit;
// The story told in words, over the dark reed mat at the top of the frame.
W.story = (kit, words, clear) => {
  const box = kit.el('div', { class: 'story' });
  const lines = words.map(([a, b, text]) => { const p = kit.el('p', { class: 'story-line', text }); box.append(p); return { a, b, p }; });
  kit.stage.append(box);
  const last = words[words.length - 1][1];
  return (t) => {
    if (clear) box.style.opacity = 1 - seg(t, last - .3, last + .7);
    lines.forEach(({ a, b, p }) => {
    const on = eo(seg(t, a, a + .4)), off = seg(t, b - .3, b);
    p.style.opacity = on * (1 - off);
    p.style.transform = 'translateY(' + (1 - on) * 12 + 'px)';
    });
  };
};
"""})
put('modules/base.css',{"kind":"css","text":"#stage { --ground:#17110B; --main:#C9A97C; --second:#F7EBD3; --accent:#1F3F9E; color:var(--second); font-family:var(--display, Georgia, serif); background:var(--ground) }\n.film-v { position:absolute; inset:0; width:100%; height:100%; object-fit:cover }\n.story { position:absolute; left:0; top:0; width:100%; height:270px; background:linear-gradient(rgba(15,9,4,.93) 0, rgba(15,9,4,.86) 45%, rgba(15,9,4,.5) 72%, rgba(15,9,4,0) 100%) }\n.story-line { position:absolute; left:130px; right:130px; top:0; height:172px; margin:0; display:flex; align-items:center; justify-content:center; text-align:center; font-size:58px; line-height:1.16; font-weight:400; letter-spacing:.01em; color:var(--second); text-wrap:balance }\n@layer film-reset { #stage * { box-sizing:border-box } }\n"})
put('modules/scenes.json',{"kind":"json","text":json.dumps({"v":1,"stage":"final","prompt":"2","lang":"mn","look":"A lapis cylinder seal rolls the whole epic into river clay: painted relief in blue, ochre, red and green with cuneiform cut through the paint, the story told in words above it","palettes":[["#C9A97C","#1F3F9E","#F3E3C6","#E0A63A"]],"theirs":0,"brand":"none","width":1920,"height":1080,"fps":60,"background":"#17110B","fonts":{"display":{"family":"Forum","or":"fraunces-display","weights":[400]}},"scenes":[{"id":s[0],"name":s[4],"dur":s[3],"desc":s[5]+' Story text: '+' '.join(x[2] for x in TX[s[0]]),**({"enter":{"kind":"fade","dur":.45}} if len(s)>6 and s[6] else {})} for s in S]},ensure_ascii=False,indent=1)})
# score
a=src.index("# score:");b=src.index("order=[s[0]");exec(src[a:b],ns);N=ns['new'];P,L,HH,DD=ns['P'],ns['L'],ns['HH'],ns['D']
for k,o in dict(ishtar=7,bull=7.5,decree=7,gate=7.5,siduri=7,flood=7.5,sleep=8).items():
  f=(9.5 if k=='sleep' else 9)/o;N[k]=[[x[0],round(x[1]*f,2),x[2],round(x[3]*f,2) if x[0]=='p' else x[3]] for x in N[k]]
N['sea']=[[x[0],round(x[1]*1.75,2),x[2],round(x[3]*1.75,2) if x[0]=='p' else x[3]] for x in N['sea']]
step=.75
def mel(t0,ns_,v=.44,st=step): return [HH(round(t0+i*st,2),n,v+(.1 if i%4==0 else 0)) for i,n in enumerate(ns_) if n]
N['shamhat']=[P(0,45,4.6),P(4.6,41,4.5)]+mel(.4,[57,60,64,60,62,60,57,0,65,64,60,62])+[L(.4+i*1.5,a,.5) for i,a in enumerate([45,41,43,45,41,45])]
N['ninsun']=[P(0,41,4.6),P(4.6,45,4.5)]+mel(.4,[60,64,65,69,67,65,64,0,69,67,64,64])+[L(.4+i*1.5,a,.55) for i,a in enumerate([41,45,43,41,43,45])]+[DD(4.9,.5),DD(6.4,.4,1)]
N['statue']=[P(0,45,4.6),P(4.6,38,4.5)]+mel(.4,[57,0,60,0,64,0,62],.42)+[L(.4+i*1.5,a,.55) for i,a in enumerate([45,43,41])]+[DD(5.5+i*.75,.45,i%2) for i in range(5)]+[L(5.5,38,.6),L(7.0,40,.6),L(8.5,45,.6)]+mel(5.5,[62,64,65,64],.4)
N['dive']=[P(0,45,5.0),P(5.0,41,4.1)]+[HH(round(.4+i*.375,2),n,.34) for i,n in enumerate([69,67,64,62,64,62,60,57,60,57,55,52])]+[L(.4,45,.5),L(1.9,43,.5),L(3.4,40,.55)]+mel(5.15,[60,64,69,72,69],.46)+[L(5.15,41,.6),L(6.65,45,.6),DD(5.15,.6)]
for k in HD: N[k]=[[x[0],round(max(0,x[1]-SK),2),x[2],x[3]] for x in N[k]]
order=[s[0] for s in S]
t=src[src.index('js="kit.score'):src.index("open('score.js'")]
t=t.replace("'uruk', 'enkidu', 'meet', 'road',","'uruk', 'enkidu', 'shamhat', 'meet', 'ninsun', 'road',").replace("'loss', 'gate',","'loss', 'statue', 'gate',").replace("'sleep', 'title'","'sleep', 'dive', 'title'")
t=t.replace("at(2.6), 1, null, .7, 'boom'","at(3.12), 1, null, .7, 'boom'").replace("at(3.6), 4, null, .14, 'wind'","at(4.3), 5, null, .14, 'wind'").replace("fx('siduri', (n, at) => n('air', at(0), 8,","fx('shamhat', (n, at) => n('air', at(0), 10, null, .08, 'birds'));\n  fx('dive', (n, at) => n('air', at(0), 11, null, .2, 'sea'));\n  fx('ninsun', (n, at) => n('air', at(1.2), 8, null, .08, 'fire'));\n  fx('siduri', (n, at) => n('air', at(0), 10,").replace("at(0), 3.2, null, .22, 'sea'","at(0), 5.6, null, .22, 'sea'").replace("at(0), 6.2, null, .26, 'rain'","at(0), 7.4, null, .26, 'rain'").replace("at(0), 9, null, .22, 'sea'","at(0), 11, null, .22, 'sea'")
ns.update(new=N,order=order);exec(t,ns);js=ns['js'];open('score2.js','w').write(js)
put('modules/score.js',{"kind":"js","text":js})
json.dump(ops,open('ops2.json','w'));print(len(S),sum(s[3] for s in S),len(ops))
