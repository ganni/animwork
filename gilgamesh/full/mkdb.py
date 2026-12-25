import json,sys
R=dict(line='00e535248345fa732b0b8178af9152e7',uruk='b0b5d7706818b108fe72b88f9605fab6',enkidu='dccca02706bb8af677654efda206b464',meet='ba1ef5fb7c83058a3d3601ac3fa63bd1',road='b5bd917de4bca492814bf5660458ae66',humbaba='6d1c10134c1eb9f144a3529bab0b3be2',loss='0f79e1833da60d2e926ec9bcd234c63f',sea='1177da25e8d401777ef4134f022b6ac1',title='bb95f160646ad0c13f8b206ca954d76f')
R.update(json.load(open('new_ids.json')))
S=[('line','line',0,5.4,'The first line','Wedge-shaped signs press one by one into bare wet clay at dawn, beside a blue stone seal with gold caps. The caption reads: Далдын далдыг үзсэн эр…'),
('uruk','uruk',.5,5.6,'Uruk','The seal rolls across the clay and leaves a painted wall behind it, with King Gilgamesh towering over the walls of Uruk. The caption reads: Гилгамеш. Тэнцэх хүнгүй хаан.'),
('enkidu','enkidu',.5,5.2,'Enkidu','A bare shape in the paint swells into the wild man Enkidu while a gazelle stretches out to his hand. The caption reads: Шавраас төрсөн Энкиду.'),
('meet','meet',.5,5.2,'The meeting','Gilgamesh and Enkidu strain against each other between the city gates, and the grip becomes an embrace. The caption reads: Тэд анд бололцов.'),
('road','road',.5,5.0,'The cedar road','The two friends walk side by side through green cedars. The caption reads: Хуш модны ойд хамтдаа…'),
('humbaba','humbaba',.5,5.6,'Humbaba','One coiling line draws the huge face of Humbaba; firelight fills it, then it cracks and goes dark. The caption reads: Ойн сахиул Хумбаба.'),
('ishtar','ishtar',0,7,'Ishtar','The seal rolls out the goddess Ishtar, who holds out a gold ring. Gilgamesh turns his head away and raises his hand, and her star glows red. The caption reads: Иштарын гуйлтыг Гилгамеш няцаав.'),
('bull','bull',0,7.5,'The Bull of Heaven','A golden bull with a blue beard comes down from the sky and the ground cracks under it. The two friends stand firm, and the bull fades into stars. The caption reads: Тэнгэрийн бухыг хоёр анд дарав.'),
('decree','decree',0,7,'The verdict of the gods','Three gods on thrones raise their hands one by one, and the color drains out of Enkidu. The caption reads: Бурхад шийдлээ: Энкиду үхнэ.'),
('loss','loss',2,13,'The loss','By moonlight Enkidu\'s colour flakes off and blows away until only his empty shape is left. Gilgamesh goes down on one knee before it. The caption reads: Анд минь шавар болжээ.'),
('gate','gate',0,7.5,'The scorpion gate','Two scorpion-men guard a twin-peaked mountain. Gilgamesh walks into its dark gate, the light goes, and the sun comes up between the peaks. The caption reads: Нарны замаар, түнэр харанхуйгаар…'),
('siduri','siduri',0,7,'Siduri','Among trees that bear jewels, the innkeeper Siduri holds out a cup to the weary Gilgamesh. The caption reads: Сидури: «Өдөр бүрдээ баярла»'),
('sea','sea',1.85,2.6,'The sea','Gilgamesh poles a reed boat over a turquoise sea. The caption reads: Мөнх амийг эрэн…'),
('flood','flood',0,7.5,'The flood','An ark with animals at its windows rides high waves in driving rain. The rain stops, a string of blue and gold beads arches over the sky, and Utnapishti lets a white bird go. The caption reads: Үерийг давж гарсан Утнапишти.'),
('sleep','sleep',0,8,'The sleep test','Gilgamesh sleeps against a post while sun and moon take turns and seven loaves appear one by one. He wakes as Utnapishti points at them. The caption reads: Мөнх амь хүссэн ч нойрондоо дийлдэв.'),
('snake','sea',4.45,5.05,'The plant of youth','Below the boat a snake pulls the plant of youth out of the ground and swims away with it.'),
('title','title',.5,12.7,'Home to Uruk','Gilgamesh stands on the walls of Uruk. Days and nights race past and the wind strips the paint until only the carving and the writing are left. The title reads: Гилгамеш, Номын тойм.')]
def w(n,o): json.dump(o,open(f'db/{n}','w'),ensure_ascii=False)
ops=[]
def add(path,o): f=path.replace('/','__')+'.doc';w(f,o);ops.append((path,f))
add('film/meta',{"v":1,"title":"Gilgamesh — The full story","updatedAt":"2026-12-25T02:30:00Z"})
for k,v in R.items(): add(f'assets/clay-{k}.mp4',{"ref":f"/_blob/{v}","mime":"video/mp4","w":1920,"h":1080})
for i,c,fr,d,n,ds in S: add(f'modules/scene-{i}.js',{"kind":"js","text":f"const FROM = {fr:g};\nkit.scene('{i}', {{\n  init(kit) {{\n    this.v = kit.video('clay-{c}.mp4', {{ from: FROM, class: 'film-v' }});\n    kit.stage.append(this.v);\n  }},\n  render(t) {{}},\n}});\n"})
add('modules/base.css',{"kind":"css","text":"#stage { --ground:#17110B; --main:#C9A97C; --second:#F3E3C6; --accent:#1F3F9E; color:var(--second); font-family:var(--display, Georgia, serif); background:var(--ground) }\n.film-v { position:absolute; inset:0; width:100%; height:100%; object-fit:cover }\n@layer film-reset { #stage * { box-sizing:border-box } }\n"})
add('modules/scenes.json',{"kind":"json","text":json.dumps({"v":1,"stage":"final","prompt":"2","lang":"mn","look":"A lapis cylinder seal rolls the whole epic into river clay: painted relief in blue, ochre, red and green with cuneiform cut through the paint","palettes":[["#C9A97C","#1F3F9E","#F3E3C6","#E0A63A"]],"theirs":0,"brand":"none","width":1920,"height":1080,"fps":60,"background":"#17110B","fonts":{"display":{"family":"Forum","or":"fraunces-display","weights":[400]}},"scenes":[{"id":i,"name":n,"dur":d,"desc":ds} for i,c,fr,d,n,ds in S]},ensure_ascii=False,indent=1)})
# score: the intro's parts, re-timed, plus new parts on the same two lyres and drum
old=json.loads(open('old_score.json').read())
sh=lambda l,o,end:[[k,round(max(0,t-o),2),a,b] for k,t,a,b in l if t-o>=-.6 and t-o<end]
new={k:old[k] for k in['line','uruk','enkidu','meet','road','humbaba','title']}
new['loss']=sh(old['loss'],1.5,13);new['sea']=sh(old['sea'],1.35,2.5);new['snake']=sh(old['sea'],3.95,5.05)
P=lambda t,a,d:["p",t,a,d];L=lambda t,a,v:["l",t,a,v];HH=lambda t,a,v:["h",t,a,v];D=lambda t,v,b=0:["d",t,v,b]
r=[P(0,45,7.1)];ph=[57,60,62,60,64,62,60,57,59,60]
for i,a in enumerate(ph): r+=[HH(.4+i*.6,a,.44+(i%3==0)*.12)]
for i,a in enumerate([45,41,45,43,41,40]): r+=[L(.4+i*1.2 if i<5 else 6.2,a,.55)]
new['ishtar']=r+[D(1.6,.4,1),D(3.7,.6),D(5.0,.7),D(5.6,.5),D(6.2,.8)]
r=[P(0,33,7.6)]+[D(.9+.21*i,.28+.07*i) for i in range(8)]+[D(2.6,1.5),L(2.6,28,1),L(2.62,40,.8)]
r+=[D(3.4+i*.4,.5,i%2) for i in range(4)]+[L(3.4,45,.6),L(4.2,43,.55)]+[HH(4.9+i*.36,a,.42) for i,a in enumerate([57,60,64,69,64,60,57])]
new['bull']=r
new['decree']=[P(0,38,7.1),D(2.0,.9),L(2.0,38,.7),D(2.55,1.0),L(2.55,40,.75),D(3.1,1.2),L(3.1,41,.85),HH(3.9,62,.4),HH(4.5,60,.36),HH(5.1,59,.32),HH(5.8,57,.26),L(4.5,45,.4),L(5.8,40,.4)]
r=[P(0,40,4.4),P(4.4,28,1.2),P(5.2,45,2.4)]+[D(.6+i*.455,.36,i%2) for i in range(8)]+[L(.6+i*.91,a,.55) for i,a in enumerate([40,41,43,41])]+[D(4.5,.9)]
new['gate']=r+[HH(5.2+i*.3,a,.32+.05*i) for i,a in enumerate([57,59,60,64,67,69])]+[L(6.7,45,.8)]
r=[P(0,45,3.5),P(3.5,41,3.6)];mel=[64,62,60,62,57,60,59,57,60,62,64,60]
for i,a in enumerate(mel): r.append(HH(.35+i*.52,a,.42 if i%2 else .5))
new['siduri']=r+[L(.35+i*1.04,a,.5) for i,a in enumerate([45,41,43,45,41,45])]
r=[P(0,33,4.3),P(4.3,45,3.3)]+[D(.3+i*.8,.8 if i%2==0 else .5) for i in range(5)]+[L(.3+i*.8,a,.7) for i,a in enumerate([40,41,40,43,41])]
new['flood']=r+[HH(4.6+i*.42,a,.44) for i,a in enumerate([60,64,62,67,64,69])]+[L(4.6,45,.55),L(5.9,41,.5),L(7.0,45,.5)]
r=[P(0,41,6.4),L(.4,45,.4)]
for i in range(7): r+=[HH(round(1.57+i*.68,2),[57,59,60,59,57,60,62][i],.4),L(round(1.57+i*.68,2),[45,41,43,45,41,43,40][i],.42),D(round(1.91+i*.68,2),.2,1)]
new['sleep']=r+[D(6.6,.9),L(6.6,40,.7),P(6.6,40,1.6)]
order=[s[0] for s in S]
js="kit.score(function (S, T) {\n  // Two lyres and a frame drum over a soft drone, carried on from the intro.\n  S.tempo(75);\n  const lyre = {\n"+"".join(f"    {i}: {json.dumps(new[i],separators=(',',':'))},\n" for i in order)+"""  };
  Object.keys(lyre).forEach((id) => S.scene(T[id], (n, at) => lyre[id].forEach(([k, t, a, b]) => {
    if (k === 'l') { n('keys', at(t), 4, a, Math.min(1, b * .8), 'harp'); n('keys', at(t), 3, a + 12, b * .25, 'harp'); }
    if (k === 'h') n('lead', at(t), 3, a, b * .7, 'harp');
    if (k === 'p') n('pad', at(t), at(t + b) - at(t), [a, a + 7], .16, 'strings');
    if (k === 'd') n('drums', at(t), .5, null, Math.min(1, a) * .8, b ? 'tom' : 'big');
  })));
  const fx = (id, f) => S.scene(T[id], f);
  ['uruk', 'enkidu', 'meet', 'road', 'humbaba', 'ishtar', 'bull', 'decree', 'loss', 'gate', 'siduri', 'flood', 'sleep', 'title'].forEach((id) => fx(id, (n, at) => n('fx', at(0), 2, null, .16, 'swell')));
  fx('road', (n, at) => n('air', at(0), 6, null, .10, 'wind'));
  fx('humbaba', (n, at) => { n('fx', at(3.26), 1, null, .7, 'boom'); n('fx', at(4.6), 1, null, .5, 'impact'); });
  fx('bull', (n, at) => { n('fx', at(2.6), 1, null, .7, 'boom'); });
  fx('loss', (n, at) => n('air', at(1.6), 11, null, .13, 'wind'));
  fx('gate', (n, at) => n('air', at(3.6), 4, null, .14, 'wind'));
  fx('siduri', (n, at) => n('air', at(0), 8, null, .08, 'birds'));
  fx('sea', (n, at) => n('air', at(0), 3.2, null, .22, 'sea'));
  fx('flood', (n, at) => { n('air', at(0), 6.2, null, .26, 'rain'); n('air', at(0), 9, null, .22, 'sea'); });
  fx('snake', (n, at) => n('air', at(0), 6, null, .22, 'sea'));
  fx('title', (n, at) => n('air', at(2.4), 5, null, .24, 'wind'));
  S.master({ fadeOut: 1.2, loudness: -15 });
});
"""
open('score.js','w').write(js)
add('modules/score.js',{"kind":"js","text":js})
add('film/script',{"code":"window.CUT = kit.scenes();"})
print(sum(s[3] for s in S),len(ops))
json.dump([{"op":"set","path":p,"file_path":"db/"+f} for p,f in ops],open('ops.json','w'))
