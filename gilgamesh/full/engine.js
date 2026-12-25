// relief engine: A = paint, H = height (float16)
const TW=3000,TH=1080,P0=190,P1=800,GY=768;
const mk=(f)=>{const c=document.createElement('canvas');c.width=TW;c.height=TH;const x=c.getContext('2d',f?{colorType:'float16',willReadFrequently:false}:{});x.lineCap=x.lineJoin='round';return x};
let A=mk(0),H=mk(1);const dynA=A,dynH=H,bgA=mk(0),bgH=mk(1);
const g=(v)=>`color(srgb ${v} ${v} ${v})`;
const both=f=>{f(A);f(H)};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>clamp((t-a)/(b-a)),eio=x=>x*x*(3-2*x),eo=x=>1-(1-x)**3,ss=(t,a,b)=>eio(seg(t,a,b));
const rng=s=>()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296};
const at=(x,y,s,sy,rot,f)=>{both(c=>{c.save();c.translate(x,y);rot&&c.rotate(rot);c.scale(s,sy)});f();both(c=>c.restore())};
const alpha=(a,f)=>{both(c=>{c.save();c.globalAlpha*=a});f();both(c=>c.restore())};
// inflated part
function part(p,col,h0,dh,w=16,n=7,edge=.28){
  A.save();A.clip(p);A.fillStyle=TC(col);A.fill(p);
  A.strokeStyle='#1a0d05';const ga=A.globalAlpha;A.globalAlpha=ga*edge*.6;A.lineWidth=w*.7;A.stroke(p);A.globalAlpha=ga*edge;A.lineWidth=w*.28;A.stroke(p);A.restore();
  H.save();H.clip(p);H.fillStyle=g(h0+dh);H.fill(p);
  for(let i=0;i<n;i++){const d=1-i/n;const h=h0+dh*Math.sqrt(1-(1-d)*(1-d)*.999)*(i?1:1);H.strokeStyle=g(h0+dh*Math.sqrt(Math.max(0,1-(1-(d-1/n))**2)));H.lineWidth=2*w*d;H.stroke(p)}
  H.restore();
}
let tint=0;const HX=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16));const TC=c=>{if(!tint||!c||c[0]!='#')return c;const a=HX(c),b=[176,160,132];return`rgb(${a.map((v,i)=>v+(b[i]-v)*tint|0)})`};
const P=f=>{const p=new Path2D();f(p);return p};
const poly=(pts,close=1)=>P(p=>{pts.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));close&&p.closePath()});
const smooth=(pts,close=1)=>P(p=>{const n=pts.length;const m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];if(close){let s=m(pts[n-1],pts[0]);p.moveTo(...s);pts.forEach((q,i)=>{p.quadraticCurveTo(q[0],q[1],...m(q,pts[(i+1)%n]))});p.closePath()}else{p.moveTo(...pts[0]);for(let i=1;i<n-1;i++)p.quadraticCurveTo(pts[i][0],pts[i][1],...(i<n-2?m(pts[i],pts[i+1]):pts[n-1]))}});
const circ=(x,y,r,ry=r)=>P(p=>p.ellipse(x,y,r,ry,0,0,7));
const rect=(x,y,w,h,r=0)=>P(p=>p.roundRect(x,y,w,h,r));
const limb=(a,b,r1,r2)=>P(p=>{const t=Math.atan2(b[1]-a[1],b[0]-a[0]);p.arc(a[0],a[1],r1,t+Math.PI/2,t-Math.PI/2);p.arc(b[0],b[1],r2,t-Math.PI/2,t+Math.PI/2);p.closePath()});
// ridge / groove lines
const line=(p,col,h,w,op)=>{if(col){A.strokeStyle=TC(col);A.lineWidth=w;A.stroke(p)}H.lineWidth=w;H.strokeStyle=g(h);H.globalCompositeOperation=op||'source-over';H.stroke(p);H.globalCompositeOperation='source-over'};
const rope=(p,col,h,dh,w)=>{A.strokeStyle='#1a0d05';A.lineWidth=w;A.stroke(p);A.strokeStyle=TC(col);A.lineWidth=w*.86;A.stroke(p);for(let i=0;i<5;i++){const k=1-i/5;H.strokeStyle=g(h+dh*Math.sqrt(1-k*k*.98));H.lineWidth=w*k;H.stroke(p)}};
const cut=(p,col,d,w)=>{if(col){A.strokeStyle=TC(col);A.lineWidth=w;A.stroke(p)}H.save();H.strokeStyle=`color(srgb 0 0 0 / ${d})`;H.lineWidth=w;H.stroke(p);H.restore()};
const dot=(x,y,r,col,h,dh)=>part(circ(x,y,r),col,h,dh,r,4,.25);

const C={gil:'#b4602c',enk:'#cf9558',hair:'#22222e',brown:'#5a2a14',gold:'#dca42c',white:'#e9e2d0',red:'#b3261c',blue:'#1f3f9e',green:'#2c7a3e',teal:'#2f8f96',ochre:'#c8892f',clay:'#c9a97c',fem:'#c9834a'};
const BG=.30;
// wedge sign
const wedge=(x,y,l,r)=>{const p=new Path2D(),c=Math.cos(r),s=Math.sin(r),q=(a,b)=>[x+a*c-b*s,y+a*s+b*c];p.moveTo(...q(0,-l*.27));p.lineTo(...q(l*.3,0));p.lineTo(...q(l,0));p.lineTo(...q(l*.3,l*.05));p.lineTo(...q(0,l*.27));p.closePath();A.fillStyle='#d8b56a';A.fill(p);H.fillStyle=g(BG-.10);H.fill(p)};
function ground(seed,o={}){ // panel, braids, clay
  A.fillStyle=C.clay;A.fillRect(0,0,TW,TH);H.fillStyle=g(BG);H.fillRect(0,0,TW,TH);
  // mat
  for(let y=-14;y<104;y+=24)for(let x=(y/24&1)*15;x<TW;x+=30){part(rect(x,y,28,22,10),'#5a3f24',.10,.09,11,5,.5)}
  const r=rng(seed);let e=[[0,92]];for(let x=0;x<=TW;x+=60)e.push([x,96+r()*16]);e.push([TW,300],[0,300]);
  const q=smooth(e,0);A.fillStyle=C.clay;A.fill(q);H.fillStyle=g(BG);H.fill(q);
  A.fillStyle=o.bg||'#2146ac';A.fillRect(0,P0,TW,P1-P0);H.fillStyle=g(BG-.035);H.fillRect(0,P0-52,TW,P1-P0+104);
  for(let y=P0+58;y<P1-60;y+=62)cut(poly([[0,y],[TW,y]],0),'#b58c3e',.05,2.4);
  for(let y=P0+20;y<P1-90;y+=62)for(let x=20;x<TW;x+=74){if(r()<(o.signs??.55)){const n=2+(r()*4|0);for(let i=0;i<n;i++)wedge(x+r()*40,y+r()*30,18+r()*16,[0,Math.PI/2,.8,0][r()*4|0])}}
  // stars
  for(let i=0;i<(o.stars??34);i++){const x=r()*TW,y=P0+20+r()*260;for(let k=0;k<8;k++)dot(x+7*Math.cos(k*.785),y+7*Math.sin(k*.785),3.2,C.white,BG-.02,.06);dot(x,y,4,C.gold,BG,.07)}
  // braids
  for(const y of[P0-26,P1+26]){A.fillStyle='#3a2212';A.fillRect(0,y-20,TW,40);H.fillStyle=g(BG-.09);H.fillRect(0,y-20,TW,40);
    for(let x=-60;x<TW;x+=60){rope(P(p=>{p.moveTo(x,y+12);p.bezierCurveTo(x+28,y+12,x+32,y-12,x+60,y-12)}),x/60&1?C.red:C.white,BG-.08,.12,13);rope(P(p=>{p.moveTo(x,y-12);p.bezierCurveTo(x+20,y-12,x+24,y-4,x+28,y-1)}),x/60&1?C.white:C.red,BG-.09,.09,12);rope(P(p=>{p.moveTo(x+34,y+3);p.bezierCurveTo(x+40,y+10,x+48,y+12,x+60,y+12)}),x/60&1?C.white:C.red,BG-.09,.09,12)}
    for(const d of[-24,24])rope(poly([[0,y+d],[TW,y+d]],0),C.gold,BG-.03,.08,7)}
  if(o.scales!==0)for(let j=0;j<2;j++)for(let x=-10+j*21,i=0;x<TW;x+=42,i++)part(circ(x,GY+14+j*16,22),(i+j)%2?C.green:C.ochre,BG+.01+j*.02,.07,14,4)
}
function star8(x,y,r,h=.42,rot=0){part(circ(x,y,r),C.red,h,.06,10,5);rope(circ(x,y,r-4),C.gold,h+.02,.07,r*.13);at(x,y,1,1,rot,()=>{for(let k=0;k<8;k++){const a=k*Math.PI/4,l=r*(k%2?.66:.82);part(poly([[Math.cos(a)*l,Math.sin(a)*l],[Math.cos(a+.36)*r*.3,Math.sin(a+.36)*r*.3],[0,0],[Math.cos(a-.36)*r*.3,Math.sin(a-.36)*r*.3]]),C.gold,h+.05,.08,8,4)}});dot(x,y,r*.16,C.white,h+.12,.06)}
// ---------- figure
const D=Math.PI/180,pol=(o,a,l)=>[o[0]+Math.sin(a*D)*l,o[1]+Math.cos(a*D)*l];
function hand(w,a,col,h,open){at(w[0],w[1],1.22,1.22,-a*D,()=>{part(rect(-11,-4,22,27,9),col,h,.09,9,4);for(let i=0;i<4;i++)part(limb([-8+i*5.4,20],[-9+i*6*(open?1.25:.9),open?40:30],3.4,2.9),col,h,.09,3.4,3);part(limb([9,6],[open?21:14,open?20:19],4.2,3.4),col,h+.01,.09,4,3)})}
function arm(s,a1,a2,col,h,o={}){const e=pol(s,a1,86),w=pol(e,a2,78);hand(w,a2,col,h,o.open);part(limb(e,w,22,14),col,h,.14,18);part(limb(s,e,31,22),col,h+.02,.15,24);
  if(o.hair){hairs(s,e,20,h+.15);hairs(e,w,13,h+.12)}
  if(o.sleeve)part(limb(s,pol(s,a1,60),30,30),o.sleeve,h+.03,.14,18);
  if(o.bangle!==0){const b=pol(e,a2,62),t=(a2)*D;for(const d of[-5,5]){const q=pol(e,a2,62+d);line(poly([[q[0]-14*Math.cos(t),q[1]+14*Math.sin(t)],[q[0]+14*Math.cos(t),q[1]-14*Math.sin(t)]],0),C.gold,h+.17,7)}}
  return w}
function hairs(a,b,r,h){const n=16,R=rng(7);for(let i=0;i<n;i++){const k=R(),q=[lerp(a[0],b[0],k)+(R()-.5)*r*1.3,lerp(a[1],b[1],k)+(R()-.5)*r];cut(poly([q,[q[0]+3,q[1]+10]],0),'#7a431f',.02,2.6)}}
function leg(hp,a1,a2,col,h,o){const k=pol(hp,a1,124),f=pol(k,a2,122);
  const fx=f[0],fy=f[1];part(smooth([[fx-20,fy-12],[fx-22,fy+14],[fx+10,fy+17],[fx+60,fy+17],[fx+64,fy+7],[fx+38,fy-4],[fx+12,fy-18]]),col,h,.12,12,5);for(let i=0;i<3;i++)cut(poly([[fx+48+i*4-4*i,fy+4+i*4],[fx+60,fy+5+i*4]],0),null,.03,1.6);
  part(limb(k,f,30,16),col,h,.14,22);part(limb(hp,k,44,30),col,h+.01,.15,30);part(circ(k[0]+7,k[1],17,20),col,h+.125,.03,15,4,.12);if(o.hair){hairs(k,f,20,h+.13);hairs(hp,k,30,h+.14)}}
function curls(x,y,w,rows,col,h,taper=.5){for(let j=0;j<rows;j++){const ww=w*(1-taper*j/rows),n=Math.max(2,Math.round(ww/10));for(let i=0;i<n;i++)dot(x-ww/2+(i+.5)*ww/n,y+j*9,5.6,col,h+.01*j,.06)}}
function head(x,y,s,o,h){at(x,y,s*(o.look||1),s,(o.nod||0)*D,()=>{
  const hc=o.hairc||C.hair,sk=o.skin;
  if(o.long)part(smooth([[-10,-42],[-44,-30],[-54,20],[-58,78],[-34,96],[-14,70],[-4,10]]),hc,h-.06,.13,18);
  else if(o.fem)part(smooth([[-10,-42],[-44,-26],[-48,20],[-54,86],[-30,98],[-12,60],[-4,10]]),hc,h-.06,.13,16);
  else {part(smooth([[-8,-40],[-42,-26],[-40,14],[-52,26],[-46,46],[-14,42],[-4,0]]),hc,h-.06,.13,14)}
  part(smooth([[-22,-34],[10,-42],[31,-28],[32,-12],[47,6],[33,13],[35,20],[31,27],[32,38],[14,47],[-10,40],[-26,16],[-30,-14]]),sk,h,.15,18);
  // ear, eye, brow, mouth
  part(smooth([[-14,-8],[-22,0],[-17,15],[-8,11],[-7,-5]]),sk,h+.12,.05,5,3);o.ring!==0&&dot(-13,20,5,C.gold,h+.14,.05);
  if(o.sleep>.5)part(smooth([[3,-8],[16,-14],[30,-8],[17,0]]),sk,h+.13,.04,5,3);else{part(smooth([[4,-8],[16,-15],[29,-8],[17,-1]]),'#f3ecdc',h+.13,.03,4,3,.5);dot(18,-8,5,'#17100c',h+.15,.02);}line(smooth(o.sleep>.5?[[2,-7],[16,1],[30,-7]]:[[2,-7],[15,-16],[30,-8]],0),'#17100c',h+.175,2.8);
  line(smooth([[0,-20],[16,-27],[32,-20]],0),o.fem?'#2a1710':hc,h+.18,5);
  if(!o.fem&&o.beard!==0){part(smooth([[-22,10],[-6,22],[14,20],[33,24],[36,38],[30,o.long?84:92],[4,o.long?92:96],[-18,64]]),o.beardc||hc,h+.05,.13,12);curls(8,34,48,o.long?6:7,o.beardc||hc,h+.13,.35);line(smooth([[14,18],[26,15],[37,20]],0),hc,h+.2,6)}
  line(poly([[22,26],[34,25]],0),'#7a2a1c',h+.17,3.4);
  if(o.fem)curls(-34,36,24,6,hc,h+.04,.1);else if(!o.long)curls(-34,18,30,3,hc,h+.04,.1);
  if(o.long)for(let i=0;i<6;i++)cut(smooth([[-14-i*6,-34],[-26-i*5,20],[-24-i*6,82]],0),'#36170a',.05,3);
  if(o.cap==='band'){part(smooth([[-36,-14],[-34,-42],[0,-54],[30,-40],[33,-24],[0,-30]]),C.gold,h+.1,.1,12);line(smooth([[-36,-16],[0,-31],[34,-24]],0),'#f0c65a',h+.23,6)}
  if(o.cap==='horn'){part(smooth([[-34,-18],[-30,-60],[-4,-92],[22,-60],[32,-24],[0,-32]]),C.gold,h+.06,.12,16);for(let i=0;i<3;i++){const yy=-30-i*17,ww=40-i*8;for(const d of[-1,1])rope(smooth([[-1,yy],[d*ww*.7,yy+3],[d*ww,yy-8],[d*(ww-8),yy-20]],0),C.white,h+.14,.08,8)}dot(-4,-92,8,C.red,h+.12,.07)}
  if(o.cap==='veil')part(smooth([[30,-34],[4,-56],[-36,-44],[-54,10],[-66,100],[-30,112],[-20,30],[-18,-20],[10,-32]]),o.veilc||C.teal,h+.12,.12,16);
  if(o.cap==='wrap'){part(smooth([[-38,-12],[-40,-46],[0,-62],[32,-44],[34,-22],[0,-28]]),'#b9a37c',h+.1,.12,14);for(let i=0;i<3;i++)cut(smooth([[-36,-18-i*10],[0,-34-i*9],[32,-26-i*8]],0),null,.05,3)}
})}
function kilt(o,h,sway){const w=o.sit?0:sway||0;if(o.dress==='fleece'){part(smooth([[-46,-292],[46,-292],[62,-240],[66+w,-172],[30+w,-164],[0+w,-168],[-34+w,-162],[-68+w,-172],[-62,-240]]),'#d3a22e',h,.13,16);for(let j=0;j<5;j++)for(let i=0;i<13;i++){const x=(-54+i*9)*(1+j*.03);part(limb([x,-280+j*23],[x+w*j/6,-258+j*23],5,2.5),i%2?'#dcae3b':'#c4911f',h+.1+j*.005,.05,4,3,.4)}}
  else if(o.dress==='robe'){const c=o.robe||C.red,n=6;for(let j=n-1;j>=0;j--){const y=-300+j*48,w1=44+j*7,w2=54+j*7;part(poly([[-w1,y],[w1,y],[w2+w*j/n,y+60],[-w2+w*j/n,y+60]]),j%2?(o.robe2||C.white):c,h+.06-.006*j,.09,12,5);for(let i=-7;i<=7;i++)cut(poly([[i*w1/7.5,y+14],[i*w2/7.5+w*j/n,y+58]],0),null,.035,3);line(poly([[-w2+w*j/n,y+57],[w2+w*j/n,y+57]],0),C.gold,h+.16,5)}}
  else if(o.dress==='none'){}
  else if(o.dress==='seat'){const c=o.robe||C.red;part(smooth([[-52,-300],[48,-300],[70,-282],[128,-268],[140,-230],[132,-120],[140,-14],[40,-14],[36,-150],[20,-196],[-60,-196],[-62,-250]]),c,h+.05,.14,24);for(let j=0;j<5;j++)line(poly([[38,-160+j*34],[136,-160+j*34]],0),j%2?C.gold:C.white,h+.19,7);for(let i=0;i<6;i++)cut(poly([[48+i*16,-250],[46+i*17,-20]],0),null,.035,3);part(smooth([[40,-14],[42,2],[150,2],[152,-6],[120,-20]]),o.skin,h,.1,9,4)}
  else if(o.dress==='sit'){part(smooth([[-56,-300],[44,-300],[70,-292],[118,-330],[132,-306],[96,-240],[50,-214],[-40,-210],[-66,-232]]),C.white,h+.06,.14,20);for(let i=0;i<8;i++)cut(poly([[-44+i*12,-290],[-40+i*20,-222]],0),'#b9ae98',.04,3);line(smooth([[126,-318],[112,-262],[60,-218]],0),C.red,h+.2,8);rope(poly([[-48,-298],[44,-298]],0),C.gold,h+.14,.08,18)}
  else {part(poly([[-50,-296],[50,-296],[94+w,-168],[-90+w,-164]]),C.white,h,.13,16);for(let i=-8;i<=8;i++)cut(poly([[i*5,-280],[i*10.6+w,-168]],0),'#b9ae98',.045,3);line(poly([[-85+w,-184],[89+w,-188]],0),C.red,h+.15,8);for(let i=-9;i<=9;i++)part(limb([i*9.7+w,-170],[i*9.9+w,-154],5,3.6),'#d8d0bc',h+.05,.07,4,3);line(poly([[14,-286],[2+w*.6,-196]],0),C.red,h+.15,7)}
  if(!['robe','none','seat','sit'].includes(o.dress)){rope(poly([[-44,-292],[44,-292]],0),C.gold,h+.12,.08,20);for(let i=-4;i<=4;i++)dot(i*10,-292,4.5,'#f0c65a',h+.18,.04);if(o.dress!=='fleece')part(rect(16,-286,18,56,4),C.gold,h+.14,.06,6,3)}}
function fig(x,y,s,dir,o){const h=o.h??.40;at(x,y+(o.dy||0),s*dir,s,(o.lean||0)*D,()=>{
  const col=o.skin,hp=[0,-262],sh=[[-68,-420],[68,-420]],lo={hair:o.hair};
  if(o.skinback)part(smooth([[-30,-440],[-84,-410],[-104,-280],[-112,-170],[-90,-120],[-66,-150],[-50,-300]]),'#d8a744',h-.06,.13,18);
  if(o.wing)wing(-20,-400,o.wing,h-.08);
  if(o.farArmBehind)arm(sh[1],o.a2[0],o.a2[1],col,h-.03,{...lo,open:o.open2,bangle:o.bangle,sleeve:o.sleeve});
  if(!o.noLegs&&o.dress!=='robe'&&o.dress!=='seat'){const l=o.legs||[-16,-10,20,4];leg([14,-262],l[2],l[3],col,h-.03,lo);leg([-14,-262],l[0],l[1],col,h,lo)}
  else if(!o.noLegs&&o.dress!=='seat')for(const d of[-22,24])part(smooth([[d-22,-14],[d-20,0],[d+34,0],[d+38,-8],[d+12,-22]]),col,h,.09,9,4);
  o.body&&o.body(h);
  // torso
  const tor=smooth([[-24,-452],[-76,-448],[-94,-408],[-72,-352],[-50,-288],[0,-280],[50,-288],[72,-352],[94,-408],[76,-448],[24,-452]]);
  part(limb([4,-470],[2,-430],26,32),col,h+.02,.12,14);
  part(tor,o.top||col,h+.03,.14,26);
  if(!o.top){for(const d of[-1,1])part(smooth([[d*4,-424],[d*50,-428],[d*56,-394],[d*28,-376],[d*4,-386]]),col,h+.13,.06,16,5,.2);for(let j=0;j<3;j++)for(const d of[-1,1])part(rect(d*13-11,-370+j*24,22,20,8),col,h+.12,.04,8,4,.2);if(o.hair)for(let i=0;i<46;i++){const r=((i*37)%46)/46,q=((i*17)%46)/46;const X=(r-.5)*96,Y=-420+q*120;cut(smooth([[X,Y],[X+3,Y+8],[X-1,Y+17]],0),C.brown,.03,4)}}
  else if(o.top){for(let i=-4;i<=4;i++)cut(poly([[i*13,-430],[i*9,-296]],0),null,.03,3);line(poly([[-40,-440],[0,-392],[40,-440]],0),C.gold,h+.19,8)}
  kilt(o,h+.05,o.sway);
  if(o.neck!==0){for(let r=0;r<2;r++)for(let i=-6;i<=6;i++){const a=i/6*1.25;dot(Math.sin(a)*(42-r*12),-444+Math.cos(a)*(44-r*13),5.4,C.gold,h+.17,.06)}}
  head(6,-496,1.24,o,h+.08);
  arm(sh[0],o.a1[0],o.a1[1],col,h+.09,{...lo,open:o.open1,bangle:o.bangle,sleeve:o.sleeve});
  if(!o.farArmBehind)arm(sh[1],o.a2[0],o.a2[1],col,h+.08,{...lo,open:o.open2,bangle:o.bangle,sleeve:o.sleeve});
  o.after&&o.after(sh,h);
})}
function wing(x,y,k,h){const cs=[C.blue,C.white,C.red];for(let j=0;j<3;j++)for(let i=0;i<9;i++){const a=(200+i*11*k-j*4)*D,l=230-j*62-i*4;const b=[x+Math.cos(a)*26,y-Math.sin(-a)*26],e=[x+Math.cos(a)*l,y+Math.sin(a)*l*-1*-1];part(limb(b,e,8,13),j==0?(i%2?'#2f8f96':'#2b57c4'):cs[j],h+j*.025,.08,10,4)}}
const GIL=o=>({skin:C.gil,cap:'band',dress:'kilt',a1:[-14,6],a2:[14,-4],...o});
const ENK=o=>({skin:C.enk,hair:1,hairc:C.brown,long:1,dress:'fleece',bangle:0,neck:0,ring:0,a1:[-14,6],a2:[14,-4],...o});
function caption(str,cx,t,px=82){const f=px+'px Forum';A.font=H.font=f;const w=A.measureText(str).width;let x=cx-w/2;[...str].forEach((ch,i)=>{const k=ss(t,i*.035,i*.035+.35);if(k>0){A.save();A.globalAlpha=k*.96;A.fillStyle='#2e190b';A.fillText(ch,x,948);A.restore();H.save();H.font=f;H.fillStyle=`color(srgb 0 0 0 / ${.55*k})`;H.fillText(ch,x,948);H.restore()}x+=A.measureText(ch).width})}

const tree=(x,y,s,kind,t)=>at(x,y,s,s,0,()=>{part(poly([[-13,0],[-8,-330],[8,-330],[14,0]]),'#7a4a22',BG+.03,.1,12);for(let j=0;j<12;j++)cut(poly([[-12,-20-j*24],[0,-28-j*24],[12,-20-j*24]],0),null,.04,3);
 const cols=[C.red,C.blue,C.gold,C.teal,C.white];for(let j=0;j<5;j++)for(const d of[-1,1]){const l=130-j*20,yy=-150-j*48,sw=Math.sin(t*1.4+j+x)*3;rope(smooth([[0,yy],[d*l*.5,yy-34],[d*l,yy-6+sw]],0),'#2c7a3e',BG+.06,.08,10);for(let i=1;i<=3;i++){const gx=d*l*i/3,gy=yy-22+(i==3?18:0)+sw*i/3;part(smooth([[gx,gy-12],[gx+10,gy],[gx,gy+20],[gx-10,gy]]),cols[(i+j+(kind||0))%5],BG+.14,.13,9,5)}}
 part(smooth([[0,-400],[13,-376],[0,-346],[-13,-376]]),C.gold,BG+.14,.13,10)});
function bull(x,y,s,dir,o){at(x,y,s*dir,s,(o.rot||0)*D,()=>{const c='#c07f2a',h=.40,g2=o.gait||0;
 const lg=(px,py,a,b,hh,f)=>{const k=pol([px,py],a,96),e=pol(k,b,92);part(poly([[e[0]-17,e[1]-6],[e[0]+15,e[1]-6],[e[0]+24,e[1]+20],[e[0]-20,e[1]+20]]),'#2a1a12',hh,.11,8,4);part(limb(k,e,20,13),c,hh,.13,16);part(limb([px,py],k,42,22),c,hh+.01,.14,26)};
 lg(-165,-210,-16-g2*20,10+g2*22,h-.05);lg(120,-200,18+g2*30,-6-g2*30,h-.05);
 rope(smooth([[-232,-300],[-290,-290],[-296,-200],[-276,-130]],0),c,h-.02,.1,15);part(smooth([[-286,-150],[-300,-90],[-276,-60],[-258,-96]]),'#22306e',h,.12,12);
 part(smooth([[-240,-300],[-200,-344],[-60,-326],[60,-352],[150,-356],[210,-300],[206,-210],[150,-150],[20,-150],[-90,-176],[-190,-150],[-246,-210]]),c,h,.18,46,26);
 lg(-190,-216,-8+g2*18,6-g2*12,h+.03);lg(150,-206,8-g2*34,8+g2*44,h+.03);
 for(let j=0;j<5;j++)for(let i=0;i<5;i++)dot(110+i*20+(j%2)*10,-322+j*24,10,'#9a5c1a',h+.16,.06);
 at(214,-318,1,1,(o.nod||0)*D,()=>{part(smooth([[-40,-60],[20,-72],[60,-46],[104,16],[96,46],[62,50],[20,28],[-40,40]]),c,h+.08,.17,24,14);
  part(smooth([[56,40],[92,44],[84,96],[60,120],[34,86],[30,44]]),'#22306e',h+.1,.13,14);curls(62,54,50,6,'#22306e',h+.2,.4);
  rope(smooth([[-4,-40],[-6,-104],[34,-150],[84,-138]],0),C.white,h+.14,.12,17);rope(smooth([[22,-46],[30,-100],[78,-122],[112,-92]],0),C.white,h+.2,.12,16);
  part(smooth([[-6,-52],[-52,-66],[-40,-34],[-6,-30]]),c,h+.18,.07,8,4);part(circ(44,-22,14,11),'#f3ecdc',h+.24,.03,5,3);dot(47,-21,7,'#17100c',h+.27,.02);dot(92,22,5,'#2a1208',h+.2,.02)});
})}
const BST=[[-232,-300],[-60,-326],[60,-352],[150,-356],[214,-330],[300,-300],[290,-430],[330,-404],[206,-210],[150,-20],[20,-150],[-190,-150],[-190,-20]];
function waves(t,y0,amp,sp,h0=0){for(let j=0;j*sp+y0<P1-2;j++){const y=y0+j*sp;const p=new Path2D();const f=x=>y+Math.sin(x/46+t*2.2*(j%2?1:-1)*.6+j*1.9)*9+Math.sin(x/310+t*1.1+j*.5)*amp*(1-j*sp/360);p.moveTo(-20,P1);for(let x=-20;x<=TW+20;x+=14)p.lineTo(x,f(x));p.lineTo(TW+20,P1);p.closePath();A.fillStyle=j%2?'#1b6f80':'#21839a';A.fill(p);H.fillStyle=g(BG+.02+h0+j*.004);H.fill(p);const q=new Path2D();for(let x=-20;x<=TW+20;x+=14)x<0?q.moveTo(x,f(x)):q.lineTo(x,f(x));rope(q,j?'#46b9c4':'#d8e6dc',BG+.03+h0,.09,j?11:16)}}
const waveY=(x,t,y0,amp)=>y0+Math.sin(x/310+t*1.1)*amp;
function dove(x,y,s,t,dir=1){at(x,y,s*dir,s,-.12,()=>{const f=Math.sin(t*9);part(smooth([[-20,-4],[-70,-40-f*46],[-96,-20-f*60],[-60,10-f*10],[-10,10]]),'#cfc8b6',.45,.08,8,4);part(smooth([[-86,8],[-50,-6],[10,-20],[34,-34],[56,-26],[70,-18],[52,-10],[30,14],[-20,22],[-60,18],[-104,24]]),C.white,.48,.14,14);part(smooth([[14,-8],[0,-60-f*56],[-34,-84-f*70],[-44,-30-f*20],[-24,6]]),C.white,.56,.09,9,5);dot(48,-24,3.6,'#17100c',.63,.02);part(poly([[68,-24],[86,-16],[68,-14]]),C.gold,.56,.08,5,3)})}
