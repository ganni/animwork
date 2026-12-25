// jewel trees with full crowns
globalThis.jewel=1;
const treeOld=tree;
const leaf=(x,y,a,l,c,h)=>{const ex=x+Math.cos(a)*l,ey=y+Math.sin(a)*l;nest(k=>{const c1=Math.cos(a),s1=Math.sin(a),m=(1-k)*.5*l,p=new Path2D(),q=(u,v)=>[x+c1*u-s1*v,y+s1*u+c1*v],w=l*.4*k;p.moveTo(...q(m,0));p.quadraticCurveTo(...q(l*.45,w),...q(l-m,0));p.quadraticCurveTo(...q(l*.45,-w),...q(m,0));p.closePath();return p},c,h,.08,2.6)};
Object.defineProperty(window,'TREE',{value:(x,y,s,kind,t)=>at(x,y,s,s,0,()=>{
  blob([tube([[-4,4],[-10,-120],[6,-240],[0,-360]],[20,14,11,7])],'#6f4222',BG+.02,.13,14);for(let j=0;j<13;j++)crease([[-16,-8-j*25],[0,-18-j*25],[16,-8-j*25]],.045,3.4);
  const cols=[C.red,'#2c55bb',C.gold,'#2f98a0','#efe6d2'];
  for(let j=0;j<6;j++)for(const d of[-1,1]){const l=150-j*20,yy=-118-j*44,sw=Math.sin(t*1.4+j+x)*3.5;blob([tube([[0,yy],[d*l*.5,yy-32],[d*l,yy-4+sw]],[7,6,3])],'#5b4a22',BG+.05,.08,6,{n:4,edge:3});
    for(let i=0;i<6;i++){const k=.22+i*.155,gx=d*l*k,gy=yy-32*4*k*(1-k)*.95-4*k+sw*k;leaf(gx,gy,(d>0?-.9:-2.24)+Math.sin(t*1.8+i+j)*.06,30,i%2?'#2b6f3b':'#3a8549',BG+.06);leaf(gx,gy,(d>0?.75:2.39)+Math.sin(t*1.6+i+j)*.06,26,i%2?'#347d44':'#256333',BG+.055)}
    for(let i=1;i<=3;i++){const k=i/3,gx=d*l*k,gy=yy-32*4*k*(1-k)*.95+(i===3?16:14)+sw*k,c=cols[(i+j+(kind||0))%5];part(crv([[gx,gy-13],[gx+12,gy+1],[gx,gy+17],[gx-12,gy+1]]),c,BG+.13,.15,10,5);dot(gx-3,gy-3,2.6,'#fff4dc',BG+.27,.02)}}
  part(crv([[0,-408],[15,-380],[0,-350],[-15,-380]]),C.gold,BG+.13,.15,11)})});
SC.siduri.draw=eval('('+SC.siduri.draw.toString().replace(/^draw/,'function').replace(/tree\(/g,'TREE(')+')');
const palm=(x,y,s,t)=>at(x,y,s,s,0,()=>{blob([tube([[0,6],[-8,-140],[6,-280],[0,-390]],[21,16,13,12])],'#8a5328',BG+.03,.14,15);for(let j=0;j<15;j++)crease([[-18,-6-j*25],[0,-16-j*25],[18,-6-j*25]],.05,3.6);
  for(let i=0;i<9;i++){const a=-Math.PI*(.02+i*.12)+Math.sin(t*1.1+i)*.03,l=128+((i*5)%3)*10,e=[Math.cos(a)*l,-392+Math.sin(a)*l*.72+Math.abs(Math.cos(a))*46],m=[Math.cos(a)*l*.55,-400+Math.sin(a)*l*.8];blob([tube([[0,-392],m,e],[5,4.5,2])],'#2a6b38',BG+.10,.09,5,{n:3,edge:3});for(let k=1;k<9;k++){const u=k/9,px=2*u*(1-u)*m[0]+u*u*e[0],py=(1-u)**2*-392+2*u*(1-u)*m[1]+u*u*e[1],dir=Math.atan2(e[1]-m[1],e[0]-m[0]);for(const d of[-1,1])leaf(px,py,dir+d*.95,30-k*1.4,(k+i)%2?'#2f7a40':'#3b8b4b',BG+.09)}}
  for(let i=0;i<8;i++)dot(-18+i*5.2,-372+(i%3)*11,7,'#a8481f',BG+.18,.1)});
const reeds=(x,y,s,t)=>at(x,y,s,s,0,()=>{for(let i=0;i<9;i++){const a=(-24+i*6)+Math.sin(t*1.5+i)*1.6,l=120+((i*37)%50),e=pol([(-4+i)*7,0],180-a,l);blob([tube([[(-4+i)*7,4],[(-4+i)*7+(e[0]-(-4+i)*7)*.35,-l*.55],e],[5,4.4,2])],i%2?'#2f7a40':'#256333',BG+.05,.09,5,{n:4,edge:3});if(i%2===0)blob([mus(e,pol(e,180-a,30),[5,8,5])],'#c08a45',BG+.08,.11,7,{n:4,edge:3})}});
function gaz(x,y,s,dir,o={}){at(x,y,s*dir,s,(o.rot||0)*D,()=>{const c=o.c||'#c98d4b',h=.39,G=o.gait||0,lg=(px,a,b,hh,cl)=>{const k=pol([px,-104],a,54),e=pol(k,b,52);blob([mus(k,e,[9,8,6,6]),mus([px,-104],k,[20,16,10])],cl,hh,.13,12,{n:6,edge:4});blob([mus([e[0]-3,e[1]],[e[0]+7,e[1]+3],[6,5])],'#22140d',hh,.1,5,{n:4,edge:2})};
  lg(-58,-14+G*24,12-G*10,h-.05,'#9c6832');lg(54,8-G*26,-4+G*18,h-.05,'#9c6832');
  blob([shp([[-88,-128],[-72,-152],[-20,-150],[40,-154],[72,-150],[84,-120],[66,-92],[10,-88],[-50,-92],[-84,-104]])],c,h,.17,28);inside(crv([[-80,-108],[0,-102],[80,-112],[70,-84],[-60,-84]]),()=>{A.save();A.globalAlpha*=.75;A.fillStyle=TC('#ead9b8');A.fillRect(-100,-112,220,40);A.restore()});
  lg(-66,8-G*22,2+G*18,h+.02,c);lg(62,-8+G*26,6-G*20,h+.02,c);blob([tube([[-86,-136],[-104,-120],[-102,-98]],[7,6,3])],'#5a3a1c',h,.1,5,{n:4,edge:3});
  const nk=o.graze||0,hx=lerp(116,132,nk),hy=lerp(-226,-60,nk);blob([mus([66,-134],[hx-8,hy+10],[25,18,14])],c,h+.02,.15,16);
  at(hx,hy,1,1,lerp(0,.95,nk),()=>{for(const d of[0,9])blob([tube([[-6+d,-14],[-16+d,-58],[4+d,-92],[-4+d,-118]],[7,6,4.4,1.6])],d?'#3a2414':'#4c301b',h+.1+d*.004,.09,6,{n:4,edge:3});blob([shp([[-20,-12],[0,-22],[18,-12],[46,10],[48,20],[38,26],[10,22],[-16,18]])],c,h+.06,.15,14);blob([shp([[-14,-14],[-44,-26],[-40,-10],[-14,-4]])],c,h+.12,.08,7,{edge:3});dot(12,-3,4.6,'#17100c',h+.2,.03);dot(45,14,4,'#22140d',h+.17,.04)})})}
const fish=(x,y,s,dir,t)=>at(x,y+Math.sin(t*2+x)*5,s*dir,s,Math.sin(t*2.4+x)*.05,()=>{const f=Math.sin(t*7+x)*7;part(crv([[-34,0],[-66,-20+f],[-58,f*.4],[-66,20+f]]),C.red,.44,.09,7,4);blob([shp([[-40,0],[-10,-20],[30,-15],[50,2],[28,16],[-10,18]])],'#ddd4c0',.45,.14,13);for(let i=0;i<4;i++)crease([[-18+i*11,-12],[-12+i*11,0],[-18+i*11,12]],.05,3);dot(34,-3,4,'#17100c',.57,.03);part(crv([[-6,-17],[8,-32],[16,-15]]),C.red,.46,.09,6,4)});
function axe(p,a,h=.62,s=1){at(p[0],p[1],s,s,a*D,()=>{blob([mus([0,70],[0,-150],[8,8,9])],'#7a4522',h-.08,.12,8,{edge:4});blob([shp([[-10,-150],[16,-152],[66,-170],[76,-128],[60,-92],[14,-112],[-10,-112]])],'#c9963d',h,.12,14,{edge:4});crease([[56,-164],[64,-130],[50,-98]],.05,4);for(let i=0;i<3;i++)rope(poly([[-10,-104+i*10],[10,-104+i*10]],0),C.gold,h+.06,.05,6)})}
const roof=(x0,x1,y)=>{part(rect(x0,y,x1-x0,P1-y,3),'#b9743b',.33,.07,8);for(let j=0;j*26+y<P1;j++)for(let x=x0+(j%2)*28;x<x1;x+=56)part(rect(x+2,y+2+j*26,52,22,3),(x*7+j*3)%5<2?'#b06a34':'#c17e43',.36,.07,6,4)};
SC.shamhat={dur:9,bg(){ground(83,{signs:.35,stars:14});palm(2190,GY+4,1.12,0);},draw(t){
  const lv=ss(t,4.4,6.6),near=ss(t,4.6,5.8),of=ss(t,3.6,4.6),wk=Math.sin(Math.PI*near),ph=near*9;
  both(c=>{c.save();c.beginPath();c.rect(560,GY-70,560,110);c.clip()});part(crv([[560,GY+10],[620,GY-16],[760,GY-26],[900,GY-20],[990,GY+6],[900,GY+40],[640,GY+40]]),'#1f7186',.36,.04,20,5);for(let j=0;j<4;j++)rope(crv(Array.from({length:10},(_,i)=>[610+i*38+j*8,GY-6+j*11+Math.sin(i*1.3+t*2+j)*3.4]),0),'#4db4bf',.39,.05,5);both(c=>c.restore());
  reeds(1010,GY+6,.9,t);
  gaz(860-lv*250,GY-4,1.12,lv>.02&&lv<1||t>4.4?-1:-1,{graze:1-ss(t,3.7,4.4),gait:Math.sin(t*8)*Math.sin(Math.PI*lv)});
  gaz(1060-lv*330,GY,1.0,-1,{c:'#b97a3a',graze:ss(t,1.2,2)*(1-ss(t,3.9,4.5)),gait:Math.sin(t*8+1.5)*Math.sin(Math.PI*lv)});
  const x=lerp(1310,1440,near),a=Math.sin(ph)*20*wk,tk=ss(t,5.8,6.8);
  fig(x,GY,1.0,1,ENK({look:t<4.1?-1:1,a1:[-16-a*.5,lerp(4,10,tk)],a2:[lerp(20,58,tk)+a*.4,lerp(6,96,tk)],open2:1,legs:[-14+a,-8+a-10*wk,18-a,4-a],lean:-2*wk}));
  const A1=[lerp(18,62,of),lerp(30,92,of)];
  fig(1880,GY,.98,-1,{skin:C.fem,fem:1,long:0,hairc:'#2a1a12',cap:'veil',veilc:'#b5402c',dress:'robe',robe:'#b5402c',robe2:'#e2c58a',top:'#b5402c',a1:[-12,16],a2:A1,open2:1,sway:Math.sin(t*1.2)*3});
  const q=handAt(1880,GY,.98,-1,...A1),g2=handAt(x,GY,1,1,58,96),bx=lerp(q[0],lerp(q[0],g2[0],.4),tk),by=lerp(q[1]-18,lerp(q[1],g2[1],.4)-24,tk);
  blob([shp([[bx-44,by+8],[bx-34,by-18],[bx,by-28],[bx+34,by-18],[bx+44,by+8],[bx,by+16]])],'#c98d3e',.62,.13,16);for(const d of[-18,0,18])crease([[bx+d-6,by-18],[bx+d+5,by+2]],.05,4);
  jar(2050,GY+8,.86,'#b9763a');
  caption('Шамхат түүнийг хүн болгов',1500,t-2.2);
  return{cx:lerp(1400,1530,eio(seg(t,0,8))),zoom:lerp(1,1.06,eio(seg(t,1,8))),sx:2450+t*6,sun:[2.8,2.2,1.4],amb:[.42,.42,.48],pl:[1650,430,180,620],plc:[.9*of,.65*of,.3*of],roll:.05}}};
const smoke=(x,y,t,a)=>{for(let j=0;j<3;j++){const q=[];for(let i=0;i<9;i++){const k=i/8;q.push([x+(j-1)*10*k+Math.sin(k*7-t*1.7+j*1.3)*34*k,y-k*230-j*18])}alpha(a*.8,()=>{const p=tube(q,[7,8,6,2]);blob([p],'#cfd3da',.36,.07,6,{n:4,edge:2})})}};
SC.ninsun={dur:9,bg(){ground(97,{signs:.4,stars:22,scales:0,clear:(x,y)=>Math.hypot(x-1540,y-300)<130});roof(0,TW,GY-6);for(let x=20;x<TW;x+=112)part(poly([[x,GY-6],[x,GY-26],[x+14,GY-26],[x+14,GY-44],[x+42,GY-44],[x+42,GY-26],[x+56,GY-26],[x+56,GY-6]]),'#d8c7a0',.36,.08,7,4)},draw(t){
  const up=ss(t,1.5,2.6),giv=ss(t,4.6,5.7),sun=ss(t,1.2,3.4),G=GY+2;
  star8(1540,lerp(360,292,sun),74,.38,t*.12);
  at(1490,G,1,1,0,()=>{blob([mus([0,0],[0,-150],[30,13,13,24])],'#c9963d',.40,.16,16);blob([shp([[-48,-176],[0,-184],[48,-176],[34,-146],[0,-138],[-34,-146]])],'#d9aa45',.44,.14,14);for(let i=0;i<3;i++)rope(crv([[-20,-40-i*36],[0,-34-i*36],[20,-40-i*36]],0),'#8a5a22',.55,.04,5);const f=Math.sin(t*11)*5;blob([shp([[-20,-176],[-14,-206+f],[-2,-236-f],[8,-206],[20,-178]])],'#e2622a',.50,.1,10);blob([shp([[-10,-176],[-3,-206-f],[8,-178]])],'#f2c34e',.56,.08,7)});
  smoke(1490,G-226,t,up);
  const a1=[lerp(-14,lerp(40,-12,giv),up),lerp(10,lerp(146,10,giv),up)],a2=[lerp(16,lerp(66,72,giv),up),lerp(10,lerp(140,92,giv),up)];
  fig(1250,G,.98,1,{skin:C.fem,fem:1,hairc:'#2a1a12',cap:'horn',dress:'robe',robe:'#2f7f8c',robe2:'#e6dcc4',top:'#2f7f8c',a1,a2,open1:1,open2:1,sway:Math.sin(t*1.2)*3});
  if(giv>.02){const q=handAt(1250,G,.98,1,...a2);alpha(giv,()=>{const w=Math.sin(t*2)*3;rope(crv([[q[0]-16,q[1]-6],[q[0]-20+w,q[1]+44],[q[0]+w,q[1]+74],[q[0]+20+w,q[1]+44],[q[0]+16,q[1]-6]],0),C.gold,.6,.08,8);star8(q[0]+w,q[1]+84,22,.6)})}
  const bow=ss(t,5.4,6.4);
  fig(1770,G,.98,-1,ENK({a1:[-14,8],a2:[lerp(16,46,bow),lerp(2,96,bow)],open2:1,nod:16*bow,lean:4*bow,legs:[-14,-9,18,4]}));
  const ga=[26,150];fig(2010,G,.98,-1,GIL({a1:[-14,8],a2:ga,legs:[-16,-10,18,4]}));axe(handAt(2010,G,.98,-1,...ga,1,14),-8,.62,1);
  caption('Нинсун эхийн ерөөл',1500,t-2);
  return{cx:lerp(1430,1560,eio(seg(t,.5,7))),zoom:lerp(1,1.05,eio(seg(t,1,8))),sx:2470+t*6,sun:[2.75,1.95,1.15],amb:[.42,.38,.46],pl:[1500,420,210,760],plc:[1.7*sun,1.0*sun,.35*sun],roll:.045}}};
const mixc=(a,b,k)=>{const x=HX(a),y=HX(b);return'#'+x.map((v,i)=>Math.round(lerp(v,y[i],k)).toString(16).padStart(2,'0')).join('')};
SC.statue={dur:9,bg(){ground(109,{signs:.5,stars:30});part(rect(1130,GY-92,330,92,4),'#a86a2c',.35,.10,12);for(let i=0;i<7;i++)part(rect(1146+i*43,GY-76,34,60,5),i%2?C.teal:'#d9aa45',.44,.07,7,4);rope(poly([[1122,GY-94],[1468,GY-94]],0),C.gold,.42,.12,17)},draw(t){
  const au=ss(t,1.3,3.6),tr=ss(t,4.7,5.6),w=eio(seg(t,5.5,8.8)),ph=w*9,mv=Math.sin(Math.PI*clamp(w*1.0));const G=GY-100;
  fig(1290,G,.82,1,ENK({skin:mixc('#a89a7c','#c98f25',au),hairc:mixc('#8f836a','#27409c',au),hair:0,neck:0,a1:[-14,6],a2:[26,64],open2:1,legs:[-12,-8,16,4]}));
  for(let i=0;i<9;i++){const p=(t*.5+i*.137)%1,a=i*2.4;const k=au*Math.sin(Math.PI*p);if(k>.05)dot(1290+Math.cos(a)*(150+i*6),G-250+Math.sin(a)*210,6*k,'#f3cf6a',.36,.12)}
  const tch=ss(t,2,3)*(1-ss(t,4.2,4.9)),st=Math.sin(ph)*24*mv,l2=Math.sin(ph+Math.PI)*24*mv,kn=p=>Math.max(0,Math.cos(p))*28*mv,x=lerp(1700,2020,w);
  const pose={a1:[-14+l2*.5,8],a2:[lerp(16,72,tch)+st*.5,lerp(4,112,tch)],open2:tch>.4,legs:[-16*(1-mv)+st,-10*(1-mv)+st-kn(ph),18*(1-mv)+l2,4*(1-mv)+l2-kn(ph+Math.PI)]};
  const tu=ss(t,4.7,5.45),fc=-Math.cos(Math.PI*tu),fd=Math.sign(fc||1)*Math.max(.06,Math.abs(fc));
  fig(x,GY,.98,fd,GIL(fc<0?{...pose,nod:14*(1-tu)}:{...pose,cap:0,long:1,skinback:1}));
  caption('Андынхаа дурсгалд',1500,t-2.1);
  return{cx:lerp(1420,1600,eio(seg(t,3.5,8.8))),zoom:lerp(1.02,1.07,eio(seg(t,1,8))),sx:2460+t*6,sun:[lerp(1.3,2.6,au),lerp(1.4,2.0,au),lerp(1.8,1.3,au)],amb:[.38,.40,.52],pl:[1290,380,230,640],plc:[2.1*au,1.4*au,.5*au],roll:.045}}};
SC.dive={dur:9,bg(){ground(127,{signs:.3,stars:10,scales:0,bg:'#1f418f'})},draw(t){
  const Y=330,dn=eio(seg(t,.9,5.0)),rc=ss(t,5.0,6.2),gl=ss(t,5.8,7);
  waves(t*.7,Y,8,29);
  // sea floor and weed
  part(crv([[-40,P1+20],[-40,748],[400,736],[800,752],[1200,738],[1600,752],[2000,736],[2500,750],[3040,738],[3040,P1+20]]),'#a98750',.34,.09,16,5);
  for(const[wx,ws]of[[1010,1],[1130,.8],[2050,1.05],[2160,.8]])for(let k=-1;k<2;k++){const q=[];for(let i=0;i<7;i++){q.push([wx+k*26+Math.sin(i*.8+t*1.6+k+wx)*4*i*ws*.7,752-i*32*ws-(k?0:14)])}blob([tube(q,[9,10,8,2])],k?'#2f7a40':'#256333',.37,.1,8,{n:4,edge:3})}
  // reed boat on the surface, waiting
  const by=Y+4+Math.sin(t*1.3)*5;at(1330,by,.72,.72,Math.sin(t*1.1)*.02,()=>{blob([shp([[-300,-120],[-262,-86],[-200,-30],[0,-14],[200,-30],[262,-86],[300,-120],[270,-10],[180,44],[0,56],[-180,44],[-270,-10]])],'#c0924a',.44,.17,28);for(let j=0;j<3;j++)crease([[-240,-40+j*24],[0,0+j*20],[240,-40+j*24]],.05,5);for(let i=-4;i<=4;i++)rope(crv([[i*44,-20+Math.abs(i)*-3],[i*42,20]],0),C.red,.58,.05,8)});
  // the plant of youth
  const px=1800,py=748,sw=Math.sin(t*1.7)*7;
  blob([tube([[px,py],[px+8,py-80],[px+sw,py-168]],[6,5,5])],'#2f7a40',.40,.11,6,{n:4,edge:3});for(let i=0;i<4;i++)for(const d of[-1,1])leaf(px+4+sw*i*.2,py-28-i*32,d>0?-.5:-2.64,38-i*3,i%2?'#3f9350':'#2f7a40',.44);
  for(let i=0;i<8;i++){const a=i*Math.PI/4+t*.1;blob([mus([px+sw+Math.cos(a)*8,py-178+Math.sin(a)*8],[px+sw+Math.cos(a)*30,py-178+Math.sin(a)*30],[5,10,5])],i%2?'#b3301f':'#cf4a2e',.46,.13,8,{n:4,edge:3})}dot(px+sw,py-178,11,'#f0c65a',.56,.1);
  // stones pull him down
  const x=lerp(1430,1620,dn)+rc*10,y=lerp(560,742,dn),kick=Math.sin(t*3)*6*(1-rc);
  if(dn<1){rope(crv([[1400,by+20],[lerp(1400,x,.5)-20,lerp(by,y-330,.5)],[x-20,y-240]],0),'#b99a62',.40,.05,6)}
  for(const d of[-34,30]){const sx2=x+d*.9,sy=y-6;blob([shp([[sx2-26,sy+4],[sx2-20,sy-18],[sx2+4,sy-24],[sx2+26,sy-12],[sx2+28,sy+10],[sx2,sy+20]])],'#77736a',.46,.14,15);rope(crv([[sx2-14,sy-18],[sx2,sy-34],[sx2+14,sy-18]],0),'#b99a62',.52,.05,5)}
  fig(x,y-14,.64,1,GIL({cap:0,long:1,h:.43,lean:lerp(-4,9,rc),nod:lerp(6,12,rc),a1:[lerp(-60,-26,dn)+kick,lerp(-120,-10,dn)],a2:[lerp(70,42,rc)+kick,lerp(128,56,rc)],open1:1,open2:1,legs:[-10+kick*.6,-4,10-kick*.6,2],sway:Math.sin(t*2)*6}));
  for(let i=0;i<16;i++){const k=((t*.34+i*.0625)%1),yy=lerp(y-350,Y+22,k);if(yy<y-340&&t>.8)rope(circ(x+30+Math.sin(k*9+i)*16+(i%3)*10,yy,5+i%4*2),'#cfe6e6',.42,.07,3.4)}
  fish(lerp(2260,1960,t/9),470,.9,-1,t);fish(lerp(980,1160,t/9),600,.8,1,t+2);fish(lerp(2140,2060,t/9),640,.62,-1,t+4);
  caption('Залуужуулах ургамал',1500,t-2.2);
  return{cx:lerp(1430,1590,eio(seg(t,1,6))),zoom:lerp(1,1.05,eio(seg(t,1,8))),sx:2470+t*6,sun:[lerp(1.9,1.45,dn),lerp(2.0,1.7,dn),lerp(1.8,1.75,dn)],amb:[.34,.44,.56],pl:[1800,570,190,620],plc:[2.6*gl,1.5*gl,.6*gl],grade:[.95,1,1.06],roll:.045+Math.sin(t*1.1)*.006}}};
SC.blank={dur:1,bg(){ground(150,{signs:.5})},draw(t){return{cx:1500,sx:2380+t*6,sun:[2.5,2,1.4],roll:.045}}};
// ---- one long strip: each episode rolls on from the one before
const OLD={ishtar:7,bull:7.5,decree:7,gate:7.5,siduri:7,flood:7.5,sleep:8};
const DUR={shamhat:9,ninsun:9,ishtar:9,bull:9,decree:9,statue:9,gate:9,siduri:9,flood:9,sleep:9.5,dive:9};
const PREV={bull:'ishtar',decree:'bull',gate:'statue',siduri:'gate',sleep:'flood',dive:'sleep'},IDX={ishtar:1,bull:2,decree:3,statue:1,gate:2,siduri:3,flood:1,sleep:2,dive:3,shamhat:1,ninsun:1,blank:0};
const HEAD={ishtar:{sun:[.5,.45,.5],amb:[.2,.22,.32]},statue:{sun:[1.2,1.35,1.8],amb:[.34,.38,.55]},flood:{sun:[1.3,1.5,1.7],amb:[.36,.42,.56]}};
// late push-ins on the moment that matters: [from, to, x, y, zoom]
const PUSH={shamhat:[5.4,7.6,1640,470,1.30],ninsun:[4.9,7,1560,470,1.24],ishtar:[5.6,7.6,1640,455,1.34],bull:[3.0,4.4,1600,512,1.04],decree:[5.4,7.8,1880,470,1.36],statue:[1.6,3.6,1470,512,1.05],gate:[5.2,8,1500,440,1.30],siduri:[5.2,7.6,1500,470,1.28],flood:[5.4,8,1700,470,1.18],sleep:[7.2,8.6,1560,520,1.14],dive:[4.6,6.8,1740,560,1.34]};
const DEL=1680,SEAM=560,PAN=1.7,uL=(a,b,k)=>Array.isArray(a)?a.map((v,i)=>lerp(v,b[i],k)):lerp(a,b,k);
const DEF={zoom:1,cy:535,roll:.05,sun:[2.6,2.1,1.5],amb:[.42,.42,.5],plc:[0,0,0],pl:[1500,400,100,1],grade:[1.04,1,.94]};
const cache=new Map();
function bgOf(id){let b=cache.get(id);if(!b){b=cache.size>=3?(()=>{const k=cache.keys().next().value,v=cache.get(k);cache.delete(k);return v})():{a:mk(0),h:mk(1)};A=b.a;H=b.h;A.globalAlpha=H.globalAlpha=1;SC[id].bg();cache.set(id,b)}return b}
let capT=0,capA=1;
function run(id,t){const pz=PUSH[id];capT=t-1.55;capA=pz&&pz[4]>1.1?1-ss(t,pz[0]-.1,pz[0]+.7):1;const d=DUR[id]||SC[id].dur,o=OLD[id]||d,u={...DEF,...SC[id].draw(t*o/d)};u.cy-=20;u.sun=u.sun.map(x=>x*1.18);u.cx=1500+(u.cx-1500)*.4-(id==='shamhat'?85:0);u.sx=(id==='bull'?2450:2378)+t*3;const p=PUSH[id];if(p){const k=ss(t,p[0],p[1]);u.cx=lerp(u.cx,p[2],k);u.cy=lerp(u.cy,p[3],k);u.zoom=lerp(u.zoom,p[4],k)}return u}
frame=function(id,t){const pv=PREV[id]||'blank',B=bgOf(id),q=eio(seg(t,PREV[id]?0:-.12,PAN)),pan=t<PAN,bp=bgOf(pv),dp=DUR[pv]||1;let u,v;
  const side=(b,shift,clip,f)=>{A=dynA;H=dynH;A.globalAlpha=H.globalAlpha=1;both(c=>{c.save();c.beginPath();c.rect(...clip);c.clip();c.translate(shift,0)});A.drawImage(b.a.canvas,0,0);H.drawImage(b.h.canvas,0,0);const r=f();both(c=>c.restore());return r};
  const sc=DEL*(1-q),sm=(PREV[id]?lerp(655,SEAM,q):SEAM)+sc;
  // the episode before stays on the strip, to the left of a gold rule
  v=side(bp,sc-DEL,[0,0,sm,TH],()=>run(pv,dp+t));u=side(B,sc,[sm,0,TW-sm,TH],()=>run(id,t));
  rope(poly([[sm,P0-2],[sm,P1+2]],0),C.gold,.30,.12,11);
  if(HEAD[id])Object.assign(v,HEAD[id]);
  if(pan){const m={};for(const k of['cx','cy','zoom','roll','sun','amb','grade','sx'])m[k]=uL(v[k],u[k],q);if(q<.5){m.pl=[v.pl[0]-DEL*q,...v.pl.slice(1)];m.plc=v.plc.map(x=>x*(1-2*q))}else{m.pl=[u.pl[0]+sc,...u.pl.slice(1)];m.plc=u.plc.map(x=>x*(2*q-1))}m.L=u.L;u=m}
  u.ox=DEL*(IDX[id]+q-1);light(u,t)};
