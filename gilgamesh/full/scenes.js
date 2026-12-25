const SC={};
const roll=(t,a,b,t0=0,t1=1.7)=>lerp(a,b,eio(seg(t,t0,t1)))+t*6;
SC.ishtar={dur:7,bg(){ground(11);star8(1450,285,68,.40);},draw(t){
  const off=ss(t,1.5,2.4),no=ss(t,3.4,4.1),ang=ss(t,4.6,5.6);
  fig(1190,GY,.98,1,GIL({a1:[-16,8],a2:[lerp(12,62,no),lerp(-6,150,no)],open2:1,lean:-5*no,look:no>.5?-1:1,legs:[-16-4*no,-10-6*no,18,3]}));
  fig(1800,GY,1.03,-1,{skin:C.fem,fem:1,cap:'horn',dress:'robe',robe:C.red,robe2:'#e2b13c',top:C.red,wing:lerp(.8,1.25,ang),a1:[lerp(-12,-34,ang),lerp(10,-20,ang)],a2:[lerp(16,lerp(74,128,ang),off),lerp(0,lerp(84,150,ang),off)],open2:1,sway:Math.sin(t*1.3)*4,
   after:()=>{}});
  if(off>.05){const a=lerp(16,74,off),k=1-ang;alpha(clamp(k*1.6)*off,()=>{const q=[1800-1.03*(56+Math.sin(a*D)*86+Math.sin(lerp(0,84,off)*D)*112),GY-1.03*(424-Math.cos(a*D)*86-Math.cos(lerp(0,84,off)*D)*112)];rope(circ(q[0]-6,q[1],24),C.gold,.55,.12,13)})}
  caption('Иштарын гуйлтыг Гилгамеш няцаав',1450,t-1.7);
  return{cx:lerp(1330,1490,eio(seg(t,0,7))),zoom:lerp(1,1.1,eio(seg(t,1.5,7))),sx:roll(t,1150,2350),pl:[1450,285,170,lerp(400,1000,ang)],plc:[2.6*ang+.4,.5*ang+.25,.1],sun:[2.7-ang*.9,2.1-ang*1.1,1.45-ang*.8],roll:.045}}};
SC.bull={dur:7.5,bg(){ground(23,{signs:.35})},draw(t){
  const k=seg(t,.9,2.6),e=k*k*(1.6-.6*k),hit=t>2.6?Math.exp(-(t-2.6)*2.2):0,star=ss(t,4.7,6.3);
  const bx=lerp(2500,1935,e),by=lerp(330,GY,e);if(star<1){bull(bx,by,1.16,-1,{t,gait:t<2.6?Math.sin(t*9):.12*Math.sin(t*3),rot:lerp(-16,0,e),nod:lerp(10,26,ss(t,3,4))});if(star>0){const b=cache.get('bull');A.save();H.save();A.globalAlpha=H.globalAlpha=star;A.drawImage(b.a.canvas,0,0);H.drawImage(b.h.canvas,0,0);A.restore();H.restore()}}
  const cr=eo(seg(t,2.6,3.5));if(cr>0){const R=rng(5);for(const[x0,d]of[[1760,-1],[1850,-1],[2040,1],[2150,1]]){let x=x0,y=GY-4;const pts=[[x,y]];for(let i=0;i<9;i++){x+=d*(20+R()*46);y+=(R()-.42)*38;pts.push([x,Math.min(y,850)])}const n=Math.max(2,Math.ceil(pts.length*cr));const p=poly(pts.slice(0,n),0);cut(p,'#1c0f07',.22,13)}}
  const step=Math.max(0,1-Math.abs(t-3)/.5)*4;
  fig(960-step*4,GY,.93,1,GIL({a1:[-24,-6],a2:[34+10*star,lerp(58,28,star)],open2:1,lean:-4*ss(t,2.4,2.9)*(1-star),legs:[-22,-14,24,2]}));
  fig(1230-step*5,GY,.95,1,ENK({a1:[-26,-8],a2:[40+8*star,lerp(66,30,star)],open2:1,lean:-5*ss(t,2.4,2.9)*(1-star),legs:[-24,-16,24,0]}));
  if(star>0)alpha(star,()=>{line(poly(BST.map(q=>[1900-q[0]*1.16,GY+q[1]*1.16]),1),'#d9b45a',BG+.05,4)
    BST.forEach((q,i)=>{const x=1900-q[0]*1.16,y=GY+q[1]*1.16;for(let j=0;j<8;j++)dot(x+15*Math.cos(j*.785),y+15*Math.sin(j*.785),6.5,C.white,BG+.03,.1);dot(x,y,9,C.gold,BG+.08,.1)})});
  caption('Тэнгэрийн бухыг хоёр анд дарав',1500,t-2.9);
  return{cx:lerp(1420,1560,eio(seg(t,0,7)))+Math.sin(t*47)*7*hit,cy:535+Math.sin(t*39)*6*hit,zoom:lerp(1,1.07,eio(seg(t,2,7.5))),sx:roll(t,1240,2460,0,1.5),sun:[lerp(2.8,1.0,star),lerp(1.9,1.15,star),lerp(1.1,1.6,star)],amb:[.4,.42,.55],pl:[1900,480,220,700],plc:[1.1*star,1.0*star,.7*star],roll:.04}}};
SC.decree={dur:7,bg(){ground(37,{signs:.6,stars:60,scales:1});for(const x of[900,1200,1500]){part(rect(x-112,GY-206,150,206,8),'#a86a2c',BG+.04,.1,12);for(let j=0;j<3;j++)for(let i=0;i<3;i++)part(rect(x-98+i*42,GY-190+j*62,34,50,5),(i+j)%2?C.teal:C.gold,BG+.12,.06,7,4);rope(smooth([[x-108,GY-200],[x-132,GY-330],[x-120,GY-440]],0),C.gold,BG+.06,.1,16)}},draw(t){
  const o=[{robe:C.red,hairc:C.hair},{robe:'#c8892f',hairc:'#d8d2c4'},{robe:'#2f8f96',hairc:C.hair}];
  [900,1200,1500].forEach((x,i)=>{const u=ss(t,1.7+i*.55,2.4+i*.55);fig(x,GY,.92,1,{skin:C.gil,cap:'horn',dress:'seat',top:o[i].robe,...o[i],a1:[lerp(10,14,u),70],a2:[lerp(22,60,u),lerp(78,146,u)],open2:u>.4,noLegs:1})});
  tint=ss(t,3.6,6)*.88;const w=ss(t,3.2,4.4);
  fig(1990,GY,.95,-1,ENK({a1:[-8,lerp(4,16,w)],a2:[lerp(12,34,w),lerp(-4,122,w)],open2:1,nod:20*w,lean:5*w,legs:[-14,-8,14,2]}));tint=0;
  caption('Бурхад шийдлээ: Энкиду үхнэ',1480,t-2.6);
  return{cx:lerp(1290,1560,eio(seg(t,.4,6.6))),zoom:lerp(1,1.08,eio(seg(t,1,7))),sx:roll(t,1150,2470),sun:[lerp(2.3,1.15,w),lerp(1.8,1.3,w),lerp(1.35,1.9,w)],amb:[.34,.38,.55],pl:[1200,360,200,620],plc:[1.0,.75,.35],grade:[lerp(1.04,.95,w),1,lerp(.94,1.08,w)],roll:.045}}};
function scorp(x,dir,t){const sway=Math.sin(t*1.7+x)*5;fig(x,GY-8,.88,dir,{skin:'#a8642f',cap:'horn',dress:'none',noLegs:1,a1:[lerp(-10,6,0),30],a2:[44,112+sway],open2:1,body(h){
  for(let i=0;i<4;i++){const bx=-20-i*34;rope(smooth([[bx,-210],[bx+44,-150],[bx+30,-60],[bx+52,-4]],0),'#8a4a1d',h-.02,.12,15)}
  const pts=[[0,-262,52],[-46,-232,50],[-96,-214,46],[-146,-220,40],[-188,-256,34],[-212,-306,30],[-222,-360,27],[-216,-414,25],[-196,-462,22],[-166,-500+sway,20]];
  for(let i=pts.length-1;i>=0;i--){const q=pts[i];part(circ(q[0],q[1],q[2]),i%2?'#7d4019':'#99541f',h+.02-.004*i,.14,q[2]*.8,6)}
  part(smooth([[-180,-520+sway],[-140,-540+sway],[-104,-506+sway],[-96,-470+sway],[-120,-492+sway],[-152,-486+sway]]),C.red,h+.04,.13,11);
  rope(poly([[-48,-288],[48,-288]],0),C.gold,h+.18,.08,18)}})}
SC.gate={dur:7.5,bg(){ground(41,{signs:.45,stars:20});
  const pk=smooth([[1010,GY+6],[1060,560],[1190,330],[1290,232],[1390,330],[1500,420],[1610,330],[1710,232],[1810,330],[1940,560],[1990,GY+6]]);part(pk,'#8f6a3c',BG+.02,.14,40);
  both(c=>{c.save();c.clip(pk)});for(let j=0;j<18;j++)for(let i=0;i<26;i++)part(circ(1000+i*40+(j%2)*20,240+j*32,23),['#b98a4a','#9c6f38','#5f8a4a'][(i*3+j*5)%3],BG+.1,.07,14,4);both(c=>c.restore());
  part(P(p=>{p.moveTo(1392,GY+6);p.lineTo(1392,560);p.arc(1500,560,108,Math.PI,0);p.lineTo(1608,GY+6);p.closePath()}),'#d8b060',BG+.14,.1,14);},draw(t){
  const door=P(p=>{p.moveTo(1418,GY+8);p.lineTo(1418,564);p.arc(1500,564,82,Math.PI,0);p.lineTo(1582,GY+8);p.closePath()});
  A.fillStyle='#0b0a12';A.fill(door);H.fillStyle=g(BG-.12);H.fill(door);
  const w=seg(t,.6,4.3),x=lerp(1130,1505,w),ph=t*4.6,inn=ss(x,1452,1500),s=.60;
  const Lg=(p)=>{const a=Math.sin(p)*26,b=Math.max(0,Math.cos(p))*34;return[a,a-b]};const l=Lg(ph),m=Lg(ph+Math.PI);
  tint=0;const go=()=>fig(x,GY-2-Math.abs(Math.cos(ph))*4,s,1,GIL({cap:0,long:1,skinback:1,h:.44,a1:[-m[0]*.7,-m[0]*.7+16],a2:[-l[0]*.7,-l[0]*.7+16],legs:[l[0],l[1],m[0],m[1]]}));
  if(inn<1){go();if(inn>0){A.save();H.save();A.globalAlpha=H.globalAlpha=inn;A.fillStyle='#0b0a12';A.fill(door);H.fillStyle=g(BG-.12);H.fill(door);A.restore();H.restore()}}
  scorp(1000,1,t);scorp(2000,-1,t+1);
  const sun=ss(t,4.9,6.6);if(sun>0){const yy=lerp(470,330,sun);both(c=>{c.save();c.beginPath();c.moveTo(1290,190);c.lineTo(1290,232);c.lineTo(1390,330);c.lineTo(1500,418);c.lineTo(1610,330);c.lineTo(1710,232);c.lineTo(1710,190);c.clip()});star8(1500,yy,62,.33,t*.2);both(c=>c.restore())}
  caption('Нарны замаар, түнэр харанхуйгаар…',1500,t-1.7);
  const dk=ss(t,3.4,4.8);
  return{cx:lerp(1360,1500,eio(seg(t,0,4))),zoom:lerp(1,1.13,eio(seg(t,1,7.2))),sx:roll(t,1150,2470),sun:[lerp(2.7,.55,dk),lerp(1.8,.5,dk),lerp(1.05,.8,dk)],amb:[lerp(.4,.24,dk),lerp(.38,.26,dk),lerp(.46,.42,dk)],pl:[1500,350,150,760],plc:[4.2*sun,2.9*sun,1.1*sun],roll:.035}}};
function jar(x,y,s,c){at(x,y,s,s,0,()=>{part(smooth([[-40,-200],[40,-200],[36,-176],[88,-120],[72,-30],[30,0],[-30,0],[-72,-30],[-88,-120],[-36,-176]]),c,.40,.17,40,8);rope(poly([[-42,-198],[42,-198]],0),'#8f4f22',.52,.08,16);line(smooth([[-84,-116],[0,-100],[84,-116]],0),C.red,.585,8);line(smooth([[-84,-92],[0,-76],[84,-92]],0),C.blue,.585,8)})}
SC.siduri={dur:7,bg(){ground(53,{signs:.4,stars:14})},draw(t){
  tree(700,GY,1.12,0,t);tree(1455,GY,.95,2,t+2);tree(2170,GY,1.15,1,t+4);
  const w=eio(seg(t,.3,2.3)),x=lerp(860,1110,w),ph=w*8.4,mv=Math.sin(Math.PI*w);const a=Math.sin(ph)*24*mv,b=Math.max(0,Math.cos(ph))*26*mv,c2=Math.sin(ph+3.14)*24*mv,d=Math.max(0,Math.cos(ph+3.14))*26*mv;
  const of=ss(t,2.4,3.4),li=ss(t,3.6,4.8);
  fig(x,GY,.94,1,GIL({cap:0,long:1,skinback:1,nod:lerp(16,-2,li),lean:lerp(5,0,li),a1:[-12+c2*.4,8],a2:[lerp(12,40,li)+a*.3,lerp(0,96,li)],open2:1,legs:[a-8,a-b-4,c2+10,c2-d+2]}));
  fig(1800,GY,.95,-1,{skin:C.fem,fem:1,cap:'veil',veilc:'#2f8f96',dress:'robe',robe:'#2f8f96',robe2:C.white,top:'#2f8f96',a1:[-10,14],a2:[lerp(18,66,of),lerp(20,92,of)],open2:1,
   });
  const q=[1800-.95*(68+Math.sin(lerp(18,66,of)*D)*86+Math.sin(lerp(20,92,of)*D)*108),GY-.95*(420-Math.cos(lerp(18,66,of)*D)*86-Math.cos(lerp(20,92,of)*D)*108)];
  at(q[0],q[1]-8,1,1,0,()=>{part(smooth([[-26,-34],[26,-34],[22,6],[10,22],[-10,22],[-22,6]]),C.gold,.58,.12,12);line(poly([[-24,-28],[24,-28]],0),'#f0c65a',.72,6)});
  jar(1985,GY+6,.92,'#b9763a');jar(2110,GY+10,.74,'#a5602c');
  rope(smooth([[1985,GY-180],[1978,GY-300],[1950,GY-330]],0),'#d8b56a',.5,.08,8);rope(smooth([[1998,GY-180],[2010,GY-290],[2036,GY-320]],0),'#d8b56a',.5,.08,8);
  caption('Сидури: «Өдөр бүрдээ баярла»',1450,t-2.7);
  return{cx:lerp(1300,1490,eio(seg(t,0,6.5))),zoom:lerp(1,1.09,eio(seg(t,1,7))),sx:roll(t,1150,2440),sun:[2.9,2.25,1.35],amb:[.44,.42,.46],roll:.05}}};
SC.flood={dur:7.5,bg(){ground(67,{signs:.3,stars:0,scales:0,bg:'#1f418f'})},draw(t){
  const calm=ss(t,4.1,6.2),amp=lerp(46,14,calm),Y=545;
  const R=rng(3),rain=1-calm;if(rain>.02)for(let i=0;i<330;i++){const x=R()*TW,sp=560+R()*240,y=P0+((R()*640+t*sp)%640);const l=34+R()*30;A.globalAlpha=rain;H.globalAlpha=rain;line(poly([[x+y*-.16,y],[x+(y+l)*-.16,Math.min(P1,y+l)]],0),'#a9c4dc',BG+.07,4.5);A.globalAlpha=H.globalAlpha=1}
  if(calm>0){alpha(calm,()=>{for(const[rr,sz,cs]of[[560,15,['#3d62d8',C.gold]],[520,10,[C.red,'#3d62d8',C.white]]]){const n=Math.round(rr*2.9/(sz*2.1));for(let i=0;i<n;i++){const a=Math.PI*(1.03+.94*i/n);dot(1580+rr*1.25*Math.cos(a),770+rr*Math.sin(a),sz,cs[i%cs.length],BG+.02,.13)}}})}
  const ax=1480+t*10,ay=waveY(ax,t,Y,amp),sl=Math.atan((waveY(ax+150,t,Y,amp)-waveY(ax-150,t,Y,amp))/300);
  waves(t,Y-14,amp,400,-.02);
  at(ax,ay+42,1.08,1.08,sl,()=>{
   part(rect(-190,-226,380,160,10),'#b9763a',.38,.12,16);for(let i=0;i<9;i++)cut(poly([[-170+i*42,-220],[-170+i*42,-70]],0),null,.04,4);
   part(poly([[-226,-222],[-180,-272],[180,-272],[226,-222]]),'#d3a22e',.42,.12,14);for(let i=0;i<20;i++)cut(poly([[-200+i*21,-226],[-172+i*18,-268]],0),null,.04,3);
   [[-120,'#d8a744'],[-10,C.white],[100,'#7a4a22']].forEach(([x,c],i)=>{part(rect(x-34,-196,68,64,6),'#120c0a',.40,.02,5,3);const b=Math.sin(t*3+i*2)*4;part(smooth([[x-20,-132],[x-22,-168+b],[x-4,-184+b],[x+18,-172+b],[x+36,-158+b],[x+30,-146+b],[x+12,-146+b],[x+10,-132]]),c,.44,.12,10,5);dot(x+10,-166+b,3.4,'#17100c',.56,.02);if(i==0||i==2)for(const d of[-1,1])part(limb([x-8,-180+b],[x-16+d*7,-200+b],5,3),c,.44,.1,4,3)});
   part(smooth([[-350,-150],[-318,-120],[-270,-62],[-150,-44],[150,-44],[270,-62],[318,-120],[350,-150],[330,-40],[250,44],[100,70],[-100,70],[-250,44],[-330,-40]]),'#c89a4c',.46,.17,34,8);
   for(let j=0;j<4;j++)cut(smooth([[-300+j*16,-60+j*26],[-150,-20+j*24],[150,-20+j*24],[300-j*16,-60+j*26]],0),null,.05,4);for(let i=-6;i<=6;i++)rope(poly([[i*42,-42],[i*39,-4]],0),C.red,.6,.05,8)});
  at(ax-262,ay+42-66+Math.sin(sl)*-262,.0001,.0001,0,()=>{});
  // Utnapishti at the prow
  const px=ax+266*Math.cos(sl),py=ay+42+266*Math.sin(sl)-52;const rel=ss(t,4.2,5);
  fig(px,py+20,.52,1,{skin:C.gil,hairc:'#ddd6c6',cap:'wrap',dress:'robe',robe:C.red,robe2:C.white,h:.43,a1:[-10,10],a2:[lerp(30,96,rel),lerp(80,136,rel)],open2:1,top:C.red});
  waves(t+.4,Y+64,amp*.9,30,.13);
  const f=seg(t,4.6,7.6);if(t>4.4)dove(lerp(px+80,2120,eo(f)*.9),lerp(py-300,330,eo(f)),.95,t);
  caption('Үерийг давж гарсан Утнапишти',1510,t-1.8);
  return{cx:lerp(1390,1590,eio(seg(t,0,7.5))),cy:535+Math.sin(t*1.1)*8*(1-calm),zoom:lerp(1,1.06,eio(seg(t,1,7))),sx:roll(t,1150,2500),sun:[lerp(1.05,2.8,calm),lerp(1.2,2.2,calm),lerp(1.6,1.4,calm)],amb:[lerp(.34,.44,calm),lerp(.4,.43,calm),lerp(.58,.46,calm)],grade:[lerp(.95,1.04,calm),1,lerp(1.08,.95,calm)],roll:.045+Math.sin(t*1.1)*.012*(1-calm)}}};
SC.sleep={dur:8,bg(){ground(71,{signs:.4,stars:26});
  part(rect(930,GY-470,44,470,8),'#c9a04a',BG+.04,.13,16);for(let j=0;j<11;j++)rope(poly([[930,GY-450+j*42],[974,GY-450+j*42]],0),'#8a5a22',BG+.14,.06,9);
  part(rect(1480,GY-92,560,26,8),'#8a5426',.42,.12,10);for(const x of[1510,1745,1980])part(rect(x,GY-70,28,70,5),'#74431d',.38,.12,9);},draw(t){
  const T0=1.5,PER=.68,k=clamp((t-T0)/PER,0,7),n=Math.floor(k),fr=k-n,wake=ss(t,6.5,7.1);
  const br=Math.sin(t*2.2)*1.5*(1-wake);const day=k>0&&k<7?.5+.5*Math.cos(fr*Math.PI*2):1;
  if(k>0&&k<7){const a=Math.PI*(1.08-fr*1.16);const x=1500+Math.cos(a)*560,y=560-Math.sin(a)*300;const nt=fr>.25&&fr<.75;}
  // sun by day, moon by night, both in the sky
  alpha(day,()=>star8(1330,290,50,.36));alpha(1-day,()=>part(P(p=>{p.arc(1330,276,46,.15,Math.PI-.15);p.quadraticCurveTo(1330,316,1374,283);p.closePath()}),C.white,.36,.13,14));
  fig(1090,GY-6,.98,1,GIL({sleep:1-wake,cap:0,long:1,dress:'sit',dy:196,legs:[128,14,118,8],a1:[28+br,62],a2:[lerp(40,52,wake),lerp(76,120,wake)],open2:wake>.5,nod:lerp(34,-4,wake)+br,lean:lerp(-3,3,wake)}));
  const lc=['#6d6a3e','#7f7145','#8d6a3a','#9c7038','#b07a36','#c98d3e','#e0ab55'];
  for(let i=0;i<7;i++){const a=ss(k,i+.1,i+.5);if(a>0){const x=1534+i*76,y=GY-92-lerp(60,0,eo(a));alpha(a,()=>{part(smooth([[x-36,y],[x-34,y-26],[x,y-44],[x+34,y-26],[x+36,y],[x,y+3]]),lc[i],.46,.15,20,6);for(const d of[-12,0,12])cut(poly([[x+d-4,y-34],[x+d+4,y-18]],0),null,.05,4)})}}
  const pt=ss(t,6.6,7.2);
  fig(2130,GY,.95,-1,{skin:C.gil,hairc:'#ddd6c6',cap:'wrap',dress:'robe',robe:C.red,robe2:C.white,top:C.red,a1:[-8,12],a2:[lerp(20,70,pt),lerp(40,88,pt)],open2:1});
  caption('Мөнх амь хүссэн ч нойрондоо дийлдэв',1560,t-2,74);
  return{cx:lerp(1430,1610,eio(seg(t,.3,6.5))),zoom:lerp(1,1.05,eio(seg(t,1,8))),sx:roll(t,1150,2530),sun:[lerp(.95,2.8,day),lerp(1.15,2.2,day),lerp(1.7,1.4,day)],amb:[.40,.42,.52],roll:.045}}};
