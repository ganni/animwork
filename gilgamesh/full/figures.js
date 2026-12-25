// second pass on the figures: muscles that swell into each other, real profiles, a bull with weight
Object.assign(C,{gil:'#ad5a2b',enk:'#cd9a62',hair:'#27304a',brown:'#5c3018',gold:'#d39c2b',red:'#a8281c',fem:'#c07f4c'});
const TT=mk(1);
const crv=(q,close=1)=>{const p=new Path2D(),n=q.length,at=i=>close?q[(i+n)%n]:q[Math.min(n-1,Math.max(0,i))];p.moveTo(...q[0]);for(let i=0;i<(close?n:n-1);i++){const a=at(i-1),b=at(i),c=at(i+1),d=at(i+2);p.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}close&&p.closePath();return p};
const bb=q=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const[x,y]of q){a=Math.min(a,x);b=Math.min(b,y);c=Math.max(c,x);d=Math.max(d,y)}return[a-14,b-14,c+14,d+14]};
const shp=q=>({p:crv(q),b:bb(q)});
const cr1=(r,k)=>{const n=r.length-1,f=clamp(k)*n,i=Math.min(n-1,f|0),u=f-i,g=j=>r[clamp(j,0,n)],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))};
// a limb with a swelling outline; rs = radii along it, off = how far the flesh sits behind the bone
function mus(a,b,rs,off=[0,0]){const L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,ux=(b[0]-a[0])/L,uy=(b[1]-a[1])/L,l=[],r=[];for(let i=0;i<=8;i++){const k=i/8,R=cr1(rs,k),o=cr1(off,k),x=a[0]+ux*L*k,y=a[1]+uy*L*k;l.push([x-uy*(o+R),y+ux*(o+R)]);r.push([x-uy*(o-R),y+ux*(o-R)])}
  const cap=(c,R,s)=>[.6,0,-.6].map(t=>{const x=Math.cos(t)*R*s,y=Math.sin(t)*R*s;return[c[0]+ux*x-uy*y,c[1]+uy*x+ux*y]});
  return shp([...l,...cap(b,rs[rs.length-1],1),...r.reverse(),...cap(a,rs[0],-1)])}
// a tapering curve (horns, tails, locks)
function tube(q,rs){const n=14,c=[];for(let i=0;i<=n;i++)c.push([cr1(q.map(v=>v[0]),i/n),cr1(q.map(v=>v[1]),i/n)]);const l=[],r=[];c.forEach((p,i)=>{const a=c[Math.max(0,i-1)],b=c[Math.min(n,i+1)],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/L,ny=(b[0]-a[0])/L,R=cr1(rs,i/n);l.push([p[0]+nx*R,p[1]+ny*R]);r.push([p[0]-nx*R,p[1]-ny*R])});return shp([...l,...r.reverse()])}
function blob(ss,col,h0,dh,w=22,o={}){ // union of swellings: heights take the maximum, so joints melt together
  const n=o.n||9;if(o.edge!==0){const at0=o.base===false;A.save();if(at0)A.globalAlpha*=.38;A.strokeStyle=at0?'#4a2412':'#2a160b';A.lineWidth=(o.edge||6)*.75;for(const s of ss)A.stroke(s.p);A.restore()}
  A.fillStyle=TC(col);for(const s of ss)A.fill(s.p);
  if(o.base!==false){H.fillStyle=g(h0);for(const s of ss)H.fill(s.p)}
  const m=H.getTransform();for(const s of ss){const[x0,y0,x1,y1]=s.b;let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const[x,y]of[[x0,y0],[x1,y0],[x0,y1],[x1,y1]]){const X=m.a*x+m.c*y+m.e,Y=m.b*x+m.d*y+m.f;a=Math.min(a,X);b=Math.min(b,Y);c=Math.max(c,X);d=Math.max(d,Y)}
    a=Math.max(0,Math.floor(a));b=Math.max(0,Math.floor(b));c=Math.min(TW,Math.ceil(c));d=Math.min(TH,Math.ceil(d));if(c<=a||d<=b)continue;
    TT.save();TT.setTransform(1,0,0,1,0,0);TT.clearRect(a,b,c-a,d-b);TT.setTransform(m);TT.clip(s.p);TT.fillStyle=g(h0+dh);TT.fill(s.p);for(let i=0;i<n;i++){const k=1-i/n;TT.strokeStyle=g(h0+dh*Math.sqrt(Math.max(0,1-(1-(k-1/n))**2)));TT.lineWidth=2*(s.w||w)*k;TT.stroke(s.p)}TT.restore();
    H.save();H.setTransform(1,0,0,1,0,0);H.globalCompositeOperation='lighten';H.drawImage(TT.canvas,a,b,c-a,d-b,a,b,c-a,d-b);H.restore()}
}
const crease=(q,d=.045,w=5,col)=>{const p=crv(q,0);cut(p,null,d*.5,w*2.6);cut(p,null,d,w);if(col){A.save();A.globalAlpha*=.5;A.strokeStyle=TC(col);A.lineWidth=w*.8;A.stroke(p);A.restore()}};
const inside=(p,f)=>{both(c=>{c.save();c.clip(p)});f();both(c=>c.restore())};
// strands between two edges
function locks(e1,e2,n,col,lo,hi,seed=1){const R=rng(seed);for(let i=1;i<n;i++){const k=i/n+(R()-.5)*.05,q=e1.map((a,j)=>[lerp(a[0],e2[j][0],k)+(R()-.5)*3,lerp(a[1],e2[j][1],k)]);const p=crv(q,0);cut(p,null,.05,3.4);A.save();A.globalAlpha*=.55;A.lineWidth=2.6;A.strokeStyle=TC(i%2?lo:hi);A.stroke(p);A.restore()}}
function fur(a,b,r0,r1,side,seed){const n=26,R=rng(seed),dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L;for(let i=0;i<n;i++){const k=R()*.92,rr=lerp(r0,r1,k),s=side*(.1+R()*.72)*rr+(R()-.5)*rr*.5,x=lerp(a[0],b[0],k)+nx*s,y=lerp(a[1],b[1],k)+ny*s,l=11+R()*9;const q=crv([[x,y],[x+dx/L*l*.5+2,y+dy/L*l*.5],[x+dx/L*l-1,y+dy/L*l]],0);A.save();A.globalAlpha*=.8;A.strokeStyle=TC(i%3?'#71401f':'#4f2913');A.lineWidth=4;A.stroke(q);A.restore();cut(q,null,.035,3)}}
hand=function(w,a,col,h,open){at(w[0],w[1],1.2,1.2,-a*D,()=>{const f=[];for(let i=0;i<4;i++){const x=-9+i*5.9;f.push(open?mus([x,18],[x*1.35+1,44-Math.abs(i-1.3)*3.2],[4.4,3.9,3]):mus([x,18],[x*.95+3,33-Math.abs(i-1.3)*2],[4.6,4.6,4]))}
  blob([shp([[-10,-6],[-13,8],[-12,22],[0,26],[12,22],[13,8],[9,-6]])],col,h,.10,10,{base:false,edge:4});blob(f,col,h,.095,4.4,{n:4,base:false,edge:2.4});blob([mus([10,5],open?[22,21]:[13,22],[5.4,4.8,3.6])],col,h+.015,.095,5,{n:4,base:false,edge:2.4})})};
const bangle=(p,d,r,h)=>{for(const k of[-8,0,8])rope(crv([[p[0]+d[0]*k-d[1]*r,p[1]+d[1]*k+d[0]*r],[p[0]+d[0]*(k+3),p[1]+d[1]*(k+3)],[p[0]+d[0]*k+d[1]*r,p[1]+d[1]*k-d[0]*r]],0),k?C.gold:'#e8bd55',h,.075,7.5)};
arm=function(s,a1,a2,col,h,o={}){const e=pol(s,a1,88),w=pol(e,a2,78),u=[(e[0]-s[0])/88,(e[1]-s[1])/88],v=[(w[0]-e[0])/78,(w[1]-e[1])/78],bend=((a2-a1)%360)>0?1:-1;
  hand(w,a2,col,h+.02,o.open);
  blob([mus(e,[w[0]+v[0]*3,w[1]+v[1]*3],[23,27,21,13.5],[0,-3*bend,-1,0])],col,h,.155,22,{base:false});
  blob([mus(s,e,[31,35,31,23],[2,-2*bend,-4*bend,0])],col,h+.02,.17,27,{base:false});
  A.fillStyle=TC(col);A.fill(mus([s[0]+u[0]*60,s[1]+u[1]*60],[e[0]+v[0]*22,e[1]+v[1]*22],[18,18,18]).p);A.fill(mus(e,[e[0]+v[0]*24,e[1]+v[1]*24],[20,22]).p);
  const nx=-u[1],ny=u[0];crease([[s[0]+u[0]*34+nx*30,s[1]+u[1]*34+ny*30],[s[0]+u[0]*46,s[1]+u[1]*46],[s[0]+u[0]*36-nx*28,s[1]+u[1]*36-ny*28]],.028,5);
  crease([[e[0]+v[0]*8+v[1]*3,e[1]+v[1]*8-v[0]*3],[e[0]+v[0]*36,e[1]+v[1]*36],[e[0]+v[0]*62-v[1]*3,e[1]+v[1]*62+v[0]*3]],.022,4);
  if(o.hair){fur([lerp(s[0],e[0],.35),lerp(s[1],e[1],.35)],e,30,22,1,5);fur(e,w,24,13,1,9);fur(e,w,24,13,-.5,19)}
  if(o.sleeve){const q=mus(s,pol(s,a1,56),[34,37,34]);blob([q],o.sleeve,h+.03,.165,24,{base:false});const z=pol(s,a1,60);rope(crv([[z[0]+nx*33,z[1]+ny*33],[z[0]+u[0]*7,z[1]+u[1]*7],[z[0]-nx*33,z[1]-ny*33]],0),C.gold,h+.15,.06,9)}
  if(o.bangle!==0){bangle(pol(e,a2,60),v,16.5,h+.12);if(!o.sleeve)bangle(pol(s,a1,60),u,28,h+.15)}
  return w};
leg=function(hp,a1,a2,col,h,o){const k=pol(hp,a1,124),f=pol(k,a2,120),fx=f[0],fy=f[1];
  blob([shp([[fx-15,fy-26],[fx-22,fy-2],[fx-22,fy+13],[fx-4,fy+18],[fx+30,fy+18],[fx+62,fy+18],[fx+67,fy+10],[fx+52,fy+1],[fx+30,fy-8],[fx+15,fy-26]])],col,h,.13,13);
  for(let i=0;i<4;i++)crease([[fx+44+i*5.5,fy+3+i*2.6],[fx+53+i*4.4,fy+9+i*2.2]],.04,2.2);
  blob([mus(k,f,[29,35,27,16],[0,8,5,0]),mus(hp,k,[46,49,41,31],[0,-3,-2,0])],col,h+.01,.165,30);
  blob([shp([[k[0]-6,k[1]-20],[k[0]+18,k[1]-16],[k[0]+22,k[1]+6],[k[0]+8,k[1]+22],[k[0]-8,k[1]+8]])],col,h+.115,.075,15,{edge:0,base:false});
  crease([[k[0]-4,k[1]+26],[lerp(k[0],f[0],.5)+6,lerp(k[1],f[1],.5)],[lerp(k[0],f[0],.86)+3,lerp(k[1],f[1],.86)]],.028,5);
  blob([shp([[fx-8,fy-12],[fx+3,fy-14],[fx+5,fy-3],[fx-5,fy-1]])],col,h+.10,.04,6,{edge:0,base:false,n:4});
  if(o.hair){fur(k,f,30,16,1,3);fur(k,f,30,16,-.6,13);fur(hp,k,40,30,.7,23)}};
head=function(x,y,s,o,h){s*=1.06;at(x,y,s*(o.look||1),s,(o.nod||0)*D,()=>{
  const hc=o.hairc||C.hair,sk=o.skin,dk=o.hairc&&o.hairc[1]>'9'?'#a39c8a':'#121622',lt=o.hairc===C.brown?'#8a5530':o.hairc?'#fff8e6':'#4b5a86';const lo=o.hairc===C.brown?'#33170a':dk;
  if(o.long){const L=[[8,-50],[-34,-48],[-58,-8],[-66,50],[-58,104]],I=[[20,-38],[-2,-24],[-14,6],[-16,50],[-8,96]];blob([shp([[18,-46],[-14,-56],[-46,-38],[-60,4],[-68,54],[-64,96],[-54,90],[-46,112],[-36,96],[-26,114],[-16,96],[-6,104],[-6,60],[-4,10]])],hc,h-.05,.16,20);locks(L,I,9,hc,lo,lt,4)}
  else if(o.fem){blob([shp([[14,-44],[-18,-50],[-46,-30],[-54,16],[-62,70],[-54,112],[-34,118],[-14,100],[-10,50],[-4,8]])],hc,h-.05,.16,18);locks([[4,-46],[-40,-34],[-54,20],[-58,70],[-46,112]],[[14,-34],[-10,-16],[-12,20],[-14,60],[-18,104]],7,hc,lo,lt,8);for(let j=0;j<3;j++)rope(crv([[-58+j*2,58+j*18],[-36,64+j*18],[-13,58+j*17]],0),C.gold,h+.09,.05,5)}
  else{blob([shp([[0,-42],[-32,-40],[-48,-14],[-54,16],[-58,40],[-44,52],[-22,48],[-8,30],[-6,0]])],hc,h-.04,.15,17);locks([[-10,-40],[-42,-22],[-52,14],[-54,42]],[[4,-30],[-10,-14],[-12,16],[-14,44]],7,hc,lo,lt,6)}
  blob([shp(o.fem?[[-28,-32],[0,-43],[21,-39],[30,-28],[31,-17],[30,-10],[35,-2],[42,6],[40,11],[34,13],[34,17],[39,21],[36,25],[38,29],[34,34],[35,41],[27,49],[8,46],[-14,34],[-29,10],[-32,-14]]:[[-28,-32],[0,-43],[22,-39],[31,-28],[32,-17],[31,-11],[38,-2],[46,8],[44,14],[36,16],[36,20],[40,24],[36,28],[38,33],[35,42],[24,50],[4,48],[-16,36],[-30,10],[-32,-14]])],sk,h,.17,20,{edge:5});
  blob([shp([[2,4],[18,2],[26,12],[14,22],[2,16]])],sk,h+.13,.045,11,{edge:0,base:false,n:5});
  crease([[30,12],[25,17],[27,24]],.04,3);crease([[-22,-6],[-26,8],[-14,20]],.02,4);
  blob([shp([[-13,-9],[-23,-5],[-24,8],[-16,17],[-9,11],[-8,-2]])],sk,h+.13,.06,6,{edge:3,base:false,n:5});crease([[-13,-3],[-19,0],[-17,9]],.05,2.6);if(o.ring!==0){rope(circ(-14,22,6),C.gold,h+.15,.06,4)}
  // eye: carved lid, inlaid white, dark iris
  if(o.sleep>.5){blob([shp([[2,-9],[15,-16],[30,-9],[16,1]])],sk,h+.13,.055,6,{edge:0,base:false,n:5});line(crv([[1,-7],[15,1],[30,-8]],0),'#17100c',h+.17,3.2)}
  else{part(crv([[1,-7],[14,-17],[31,-10],[17,0]]),'#f1e8d4',h+.12,.05,6,4,.3);dot(20,-9,6.4,'#120c0a',h+.155,.03);dot(22,-11,1.9,'#f6efe0',h+.18,.01);rope(crv([[-1,-6],[13,-19],[32,-11]],0),'#17100c',h+.15,.045,4);rope(crv([[0,-6],[16,2],[31,-9]],0),'#17100c',h+.145,.035,2.6)}
  rope(crv([[-3,-19],[14,-29],[34,-21]],0),o.fem?'#2a1710':hc,h+.15,.06,o.fem?5:7);
  if(!o.fem&&o.beard!==0){const lg=o.long&&!o.short?1:0;const bh=o.beardc||hc;
    blob([shp(lg?[[-20,6],[-8,20],[12,19],[28,16],[40,19],[44,36],[46,62],[40,86],[34,80],[27,100],[17,86],[7,102],[-2,84],[-12,88],[-20,52]]:[[-22,2],[-8,18],[12,19],[28,16],[41,19],[45,34],[48,54],[42,72],[28,82],[8,78],[-10,60],[-20,34]])],bh,h+.05,.155,17,{base:false,edge:5});
    locks(lg?[[-18,10],[-16,44],[-10,82]]:[[-18,10],[-14,40],[2,70]],lg?[[38,24],[44,50],[38,82]]:[[38,24],[46,46],[38,72]],8,bh,lo,lt,3);
    if(!lg)for(let j=0;j<4;j++)crease([[-14+j*4,34+j*11],[14,42+j*11],[44-j*2,36+j*11]],.05,3.2);
    blob([shp([[36,26],[24,30],[27,34],[38,31]])],'#8c3a26',h+.17,.05,4,{base:false,edge:0,n:4})
    rope(crv([[10,25],[24,17],[40,20]],0),bh,h+.16,.06,8)}
  else blob([shp([[40,20],[28,23],[31,29],[38,29]])],'#9a2f22',h+.13,.05,4,{base:false,edge:0,n:4});
  if(o.cap==='band'){blob([shp([[-39,-14],[-42,-36],[-26,-56],[2,-63],[26,-53],[37,-33],[36,-22],[18,-31],[-6,-33],[-26,-24]])],C.gold,h+.07,.15,17);rope(crv([[-39,-14],[-24,-25],[-4,-33],[18,-31],[37,-22]],0),'#e3b549',h+.17,.075,9);crease([[-38,-32],[-10,-48],[34,-36]],.04,3.4)}
  if(o.cap==='horn'){blob([shp([[-38,-16],[-40,-48],[-26,-84],[-4,-104],[16,-84],[32,-50],[36,-22],[14,-32],[-10,-32]])],C.gold,h+.06,.15,19);for(let i=0;i<3;i++){const yy=-34-i*19,ww=44-i*8;for(const d of[-1,1])blob([tube([[-2,yy],[-2+d*ww*.6,yy+5],[-2+d*ww,yy-6],[-2+d*(ww-6),yy-24]],[7,7,5.5,2.4])],C.white,h+.16,.09,7,{base:false,edge:3,n:5})}dot(-4,-103,9,C.red,h+.14,.08)}
  if(o.cap==='veil'){blob([shp([[34,-32],[16,-55],[-18,-60],[-48,-36],[-60,14],[-74,86],[-78,124],[-40,132],[-20,96],[-20,40],[-20,-6],[4,-30]])],o.veilc||C.teal,h+.1,.14,18);locks([[10,-54],[-42,-40],[-58,14],[-74,110]],[[16,-38],[-14,-20],[-22,30],[-24,120]],6,0,'#17555b','#7fc6c4',5);rope(crv([[34,-32],[4,-30],[-20,-6],[-20,40]],0),C.gold,h+.2,.06,6)}
  if(o.cap==='wrap'){blob([shp([[-40,-10],[-46,-34],[-28,-60],[4,-68],[30,-54],[38,-32],[36,-20],[8,-30],[-20,-24]])],'#b39a70',h+.08,.15,17);for(let i=0;i<4;i++)crease([[-42+i*3,-20-i*10],[-2,-38-i*8],[36-i*3,-28-i*8]],.05,3.4)}
})};
const arcq=(y,w,d,n=9)=>Array.from({length:n},(_,i)=>{const k=i/(n-1)*2-1;return[k*w,y+d*(1-k*k)]});
const skirt=(y0,w0,y1,w1,d,sh=0)=>shp([[-w0,y0],[-w0*.3,y0-2],[w0*.3,y0-2],[w0,y0],[lerp(w0,w1,.55)+4+sh*.5,lerp(y0,y1,.5)],...arcq(y1,w1,d).map(([x,y])=>[x+sh,y]).reverse(),[-lerp(w0,w1,.55)-4+sh*.5,lerp(y0,y1,.5)]]);
function pleats(y0,w0,y1,w1,d,n,sh,col,dp=.05,w=3.6){for(let i=1;i<n;i++){const k=i/n*2-1,x1=k*w1+sh,ye=y1+d*(1-k*k)-3;cut(crv([[k*w0,y0+8],[lerp(k*w0,x1,.6)+k*2,lerp(y0,ye,.55)],[x1,ye]],0),null,dp,w);if(col){A.save();A.globalAlpha*=.55;A.strokeStyle=TC(col);A.lineWidth=w*.7;A.stroke(crv([[k*w0,y0+8],[lerp(k*w0,x1,.6)+k*2,lerp(y0,ye,.55)],[x1,ye]],0));A.restore()}}}
function belt(h,c=C.gold,y=-292){blob([shp([[-54,y-12],[0,y-7],[54,y-12],[56,y+10],[0,y+16],[-56,y+10]])],c,h+.10,.10,11);for(const d of[-11,11])rope(crv([[-54,y+d-1],[0,y+d+4],[54,y+d-1]],0),c==='#8a3d20'?'#a5522c':'#e6bb52',h+.17,.055,6);if(c===C.gold)for(let i=-5;i<=5;i++)dot(i*9.4,y+3-Math.abs(i)*.7,3.6,'#f0cd6e',h+.2,.04)}
const v1kilt=kilt;
kilt=function(o,h,sway){const w=o.sit?0:sway||0;
  if(o.dress==='none')return;
  if(o.dress==='fleece'){const n=5;for(let j=n-1;j>=0;j--){const y0=-290+j*25,w0=48+j*5.6,y1=y0+(j===n-1?34:31),w1=w0+8,sh=w*(j+1)/n;
      const q=j===n-1?(()=>{const e=[];for(let i=0;i<=22;i++){const k=1-i/11;e.push([k*w1+sh,y1+5*(1-k*k)+(i%2?16+((i*7)%5)*2:0)])}return shp([[-w0,y0],[0,y0-1],[w0,y0],...e])})():skirt(y0,w0,y1,w1,5,sh);
      blob([q],j%2?'#c9982f':'#d3a43a',h+.055+(n-j)*.008,.085,9,{edge:4});pleats(y0,w0,y1,w1,5,24,sh,'#8f6416',.035,2.6);rope(crv(arcq(y0+3,w0,3).map(([x,y])=>[x+sh*.8,y]),0),'#e0b34a',h+.11+(n-j)*.008,.04,5)}
    belt(h,'#8a3d20')}
  else if(o.dress==='robe'){const c=o.robe||C.red,c2=o.robe2||C.white,n=6;for(let j=n-1;j>=0;j--){const y0=-300+j*47,w0=46+j*7.5,y1=y0+56,w1=w0+12,sh=w*(j+1)/n,cc=j%2?c2:c;blob([skirt(y0,w0,y1,w1,7,sh)],cc,h+.045+(n-j)*.007,.105,13,{edge:4});pleats(y0,w0,y1,w1,7,15,sh,'#3a1a10',.045,3.6);rope(crv(arcq(y1-4,w1-1,7).map(([x,y])=>[x+sh,y]),0),C.gold,h+.10+(n-j)*.007,.05,6)}belt(h)}
  else if(o.dress==='seat'){const c=o.robe||C.red;blob([shp([[-54,-304],[0,-300],[50,-302],[96,-290],[136,-268],[146,-232],[140,-170],[146,-90],[152,-16],[100,-10],[44,-16],[42,-90],[36,-160],[18,-198],[-30,-196],[-62,-206],[-66,-256]])],c,h+.03,.17,30);
    for(let i=0;i<7;i++)crease([[62+i*12,-262+i*4],[52+i*14,-150],[48+i*16,-24]],.045,4);for(let i=0;i<4;i++)crease([[-50+i*6,-280+i*22],[20,-268+i*20],[70+i*6,-258+i*16]],.035,4);
    for(let j=0;j<4;j++)rope(crv([[42+j,-150+j*40],[92,-143+j*40],[144,-152+j*41]],0),j%2?C.gold:C.white,h+.17,.055,8);for(let i=0;i<9;i++)blob([mus([50+i*12,-20],[50+i*12.6,-2],[6,4.6])],'#d9cfb8',h+.08,.08,5,{n:4,edge:2});
    blob([shp([[58,-6],[56,6],[120,8],[172,8],[174,0],[150,-8],[120,-14]])],o.skin,h,.12,10);belt(h,C.gold,-298)}
  else if(o.dress==='sit'){v1kilt(o,h,sway)}
  else{const W=92;blob([skirt(-296,50,-184,W,13,w)],'#e4dcc8',h,.155,24);pleats(-296,50,-184,W,13,19,w,'#8f8670',.05,4.4);
    const hem=arcq(-186,W-1,13).map(([x,y])=>[x+w,y]);for(let i=0;i<=24;i++){const k=i/12-1,x=k*(W-3)+w,y=-184+13*(1-k*k);blob([mus([x,y],[x+k*2+w*.1,y+19],[5.4,5.2,3.6])],i%2?'#cfc6b0':'#ddd4bf',h+.05,.085,5,{n:4,edge:2.6})}
    rope(crv(hem,0),C.red,h+.13,.06,10);for(let i=1;i<12;i++){const k=i/6-1;dot(k*(W-4)+w,-186+13*(1-k*k),3.2,C.gold,h+.18,.03)}
    rope(crv([[16,-284],[10+w*.3,-240],[-6+w*.8,-176]],0),C.red,h+.13,.06,8);belt(h);blob([shp([[18,-292],[40,-292],[42,-262],[41,-226],[20,-226],[19,-262]])],C.gold,h+.15,.075,8);for(let i=0;i<4;i++)crease([[20,-276+i*13],[40,-276+i*13]],.05,2.6);for(let i=0;i<4;i++)blob([mus([23+i*5.4,-227],[23+i*5.6,-212],[3,2.6])],'#e6bb52',h+.13,.06,3,{n:3,edge:1.6})}
};
wing=function(x,y,k,h){const rows=[[250,13,10,['#2f7f8c','#2a52b4']],[178,13,9,[C.white,'#d6ccb4']],[116,12,8,[C.red,'#c6402c']],[66,12,6,[C.gold,'#e0b34a']]];
  rows.forEach(([len,r,n,c],j)=>{for(let i=0;i<n;i++){const u=i/(n-1),a=(196+(u*86-j*3)*k)*D,l=len*(1-.24*u),b=[x+Math.cos(a)*18,y+Math.sin(a)*18],m=[x+Math.cos(a-.05)*l*.6,y+Math.sin(a-.05)*l*.6],e=[x+Math.cos(a+.06)*l,y+Math.sin(a+.06)*l];const t=tube([b,m,e],[6,r,r*.72]);blob([t],c[i%2],h+j*.022,.095,10,{edge:4,n:5});cut(crv([b,m,e],0),null,.04,2.6)}})};
fig=function(x,y,s,dir,o){const h=o.h??.40;at(x,y+(o.dy||0),s*dir,s,(o.lean||0)*D,()=>{
  const col=o.skin,sh=[[-74,-414],[74,-414]],lo={hair:o.hair};
  if(o.skinback){blob([shp([[-24,-452],[-70,-440],[-104,-390],[-114,-280],[-122,-190],[-112,-130],[-98,-110],[-88,-140],[-70,-170],[-50,-300]])],'#c9963d',h-.06,.15,24);locks([[-60,-436],[-108,-330],[-116,-180]],[[-30,-430],[-60,-320],[-78,-170]],6,0,'#8a6220','#e6bf68',2)}
  if(o.wing)wing(-20,-404,o.wing,h-.09);
  if(o.farArmBehind)arm(sh[1],o.a2[0],o.a2[1],col,h-.04,{...lo,open:o.open2,bangle:o.bangle,sleeve:o.sleeve});
  if(!o.noLegs&&o.dress!=='robe'&&o.dress!=='seat'){const l=o.legs||[-16,-10,20,4];leg([16,-262],l[2],l[3],col,h-.035,lo);leg([-16,-262],l[0],l[1],col,h,lo)}
  else if(!o.noLegs&&o.dress!=='seat')for(const d of[-24,28])blob([shp([[d-20,-18],[d-22,2],[d+10,6],[d+42,5],[d+44,-3],[d+20,-14]])],col,h,.11,10);
  o.body&&o.body(h);
  const T0=o.top||col,tor=shp([[-24,-478],[-30,-456],[-60,-446],[-92,-434],[-101,-404],[-88,-360],[-66,-320],[-52,-284],[0,-278],[52,-284],[66,-320],[88,-360],[101,-404],[92,-434],[60,-446],[34,-456],[28,-478]]);
  blob([tor],T0,h+.02,.165,38,{n:18});
  if(!o.top){crease([[-2,-432],[1,-392],[0,-352],[1,-300]],.045,6);for(const d of[-1,1]){crease([[d*4,-384],[d*36,-371],[d*66,-388]],.05,7);crease([[d*10,-440],[d*36,-436],[d*68,-440]],.03,5);crease([[d*60,-372],[d*42,-330],[d*38,-296]],.035,6);for(let j=0;j<3;j++)crease([[d*4,-353+j*21],[d*20,-350+j*21],[d*34,-356+j*21]],.035,4.5)}
    if(o.hair){const pt=crv([[-58,-430],[0,-442],[58,-430],[66,-396],[44,-366],[24,-340],[16,-296],[-16,-296],[-24,-340],[-44,-366],[-66,-396]]);A.save();A.globalAlpha*=.62;A.fillStyle=TC('#6b3b1d');A.fill(pt);A.restore();inside(pt,()=>{const R=rng(31);for(let i=0;i<110;i++){const X=(R()-.5)*136,Y=-446+R()*150,l=12+R()*9;const q=crv([[X,Y],[X+3-X*.05,Y+l*.5],[X-X*.09,Y+l]],0);A.strokeStyle=TC(i%3?'#4b2610':'#8a5229');A.lineWidth=4;A.stroke(q);cut(q,null,.04,3)}})}}
  else{for(let i=-5;i<=5;i++)crease([[i*15,-438],[i*11,-360],[i*9,-296]],.035,4);rope(crv([[-46,-446],[-20,-412],[0,-396],[24,-412],[48,-446]],0),C.gold,h+.17,.06,10)}
  kilt(o,h+.05,o.sway);
  if(o.neck!==0){rope(crv([[-46,-448],[-30,-420],[4,-406],[38,-420],[52,-448]],0),C.gold,h+.15,.075,11);rope(crv([[-36,-452],[-22,-433],[4,-424],[28,-433],[40,-452]],0),'#e3b549',h+.16,.075,9);for(let i=-6;i<=6;i++){const a=i/6*1.22;dot(3+Math.sin(a)*46,-446+Math.cos(a)*31,4.2,'#f0cd6e',h+.2,.05)}if(!o.top){dot(4,-396,8,C.red,h+.15,.08);dot(4,-396,4,'#e3b549',h+.21,.04)}}
  head(8,-502,1.26,o,h+.08);
  arm(sh[0],o.a1[0],o.a1[1],col,h+.07,{...lo,open:o.open1,bangle:o.bangle,sleeve:o.sleeve});
  if(!o.farArmBehind)arm(sh[1],o.a2[0],o.a2[1],col,h+.06,{...lo,open:o.open2,bangle:o.bangle,sleeve:o.sleeve});
  o.after&&o.after(sh,h);
})};
const REACH={u:88,f:78}; // hand position in scene space, for props
const handAt=(x,y,s,dir,a1,a2,side=1,ext=34)=>[x+dir*s*(side*74+Math.sin(a1*D)*88+Math.sin(a2*D)*(78+ext)),y+s*(-414+Math.cos(a1*D)*88+Math.cos(a2*D)*(78+ext))];
bull=function(x,y,s,dir,o){at(x,y,s*dir,s,(o.rot||0)*D,()=>{const c='#b8741f',d2='#8d5215',h=.40,G=o.gait||0;
  const lg=(px,py,a,b,rs,l1,l2,hh,cl)=>{const k=pol([px,py],a,l1),e=pol(k,b,l2);blob([shp([[e[0]-22,e[1]-10],[e[0]+18,e[1]-10],[e[0]+34,e[1]+18],[e[0]+30,e[1]+24],[e[0]-24,e[1]+24]])],'#22140d',hh,.13,11);crease([[e[0]+6,e[1]-2],[e[0]+10,e[1]+22]],.06,4);blob([mus(k,e,[30,24,20,24],[0,2,1,0]),mus([px,py],k,rs,[0,6,4,0])],cl,hh+.01,.18,34,{n:15});crease([[k[0]-14,k[1]+24],[lerp(k[0],e[0],.6)-6,lerp(k[1],e[1],.6)]],.035,5);for(let i=0;i<5;i++)dot(e[0]-20+i*9,e[1]-12,6,d2,hh+.1,.06)};
  lg(-150,-226,-6-G*20,14+G*22,[66,60,38,28],112,96,h-.06,d2);lg(168,-206,22+G*26,-8-G*30,[56,50,38,29],100,92,h-.06,d2);
  // tail lashes up
  const tw=Math.sin((o.t||0)*3)*14;blob([tube([[-228,-300],[-286,-330],[-318,-264+tw*.3],[-300,-190],[-330,-140+tw]],[15,12,9,8,7])],c,h-.03,.12,12);blob([shp([[-336,-150+tw],[-318,-150+tw],[-306,-108+tw],[-322,-70+tw],[-348,-58+tw],[-352,-104+tw]])],'#27304a',h,.14,14);
  if(o.wing!==0)at(96,-300,1,1,0,()=>wing(0,0,1.0+.12*Math.sin((o.t||0)*4),h+.12));
  const body=shp([[-250,-262],[-236,-312],[-180,-334],[-90,-318],[-10,-324],[60,-368],[126,-414],[190,-404],[240,-356],[284,-300],[286,-236],[250,-176],[200,-128],[150,-112],[92,-134],[-40,-158],[-130,-172],[-214,-186]]);
  if(o.wing!==0){} blob([body],c,h,.22,74,{n:30,edge:8,base:o.wing===0});
  for(let i=0;i<5;i++)crease([[-70+i*26,-296-i*4],[-84+i*26,-240],[-70+i*26,-186]],.03,8);crease([[-120,-300],[-96,-240],[-128,-190]],.04,8);
  // curled mane over hump, neck and chest
  const mane=crv([[56,-360],[126,-412],[190,-402],[240,-354],[286,-298],[286,-236],[250,-176],[204,-130],[156,-124],[138,-190],[110,-250],[84,-310]]);A.save();A.globalAlpha*=.8;A.fillStyle=TC(d2);A.fill(mane);A.restore();
  inside(mane,()=>{for(let j=0;j<14;j++)for(let i=0;i<13;i++){const X=60+i*21+(j%2)*10,Y=-412+j*21;nest(k=>circ(X,Y,11.5*k),(i+j)%3?'#7a4413':'#94591c',h+.205,.075,3);rope(P(p=>p.arc(X,Y,5,.4,5)),'#c98a35',h+.26,.03,2.8)}});
  lg(-196,-232,2+G*16,8-G*14,[78,72,42,30],116,92,h+.03,c);lg(196,-204,-4-G*30,6+G*40,[62,54,40,30],102,90,h+.04,c);
  crease([[-250,-250],[-216,-300],[-150,-290],[-118,-236]],.04,8);
  at(262,-306,1.08,1.08,(o.nod||0)*D,()=>{
    const hn=(q,hh,cc)=>{const t=tube(q,[21,19,14,4]);blob([t],cc,hh,.15,17,{edge:6});inside(t.p,()=>{for(let i=1;i<6;i++){const k=i/9;const X=cr1(q.map(v=>v[0]),k),Y=cr1(q.map(v=>v[1]),k);const X2=cr1(q.map(v=>v[0]),k+.02),Y2=cr1(q.map(v=>v[1]),k+.02),L=Math.hypot(X2-X,Y2-Y),nx=-(Y2-Y)/L*24,ny=(X2-X)/L*24;cut(poly([[X-nx,Y-ny],[X+nx,Y+ny]],0),'#8a7a58',.05,3.4)}})};
    hn([[30,-54],[60,-112],[118,-132],[172,-96]],h+.09,'#c9bd9f');
    blob([shp([[-56,-62],[-10,-82],[34,-72],[58,-40],[86,4],[116,40],[124,70],[108,92],[78,92],[46,70],[14,54],[-40,62]])],c,h+.09,.21,36,{n:20,edge:7});
    blob([shp([[88,38],[118,42],[126,68],[108,92],[80,88],[76,62]])],'#6e3c12',h+.2,.09,14,{edge:0,base:false});dot(110,60,6.5,'#1a0b05',h+.27,.01);crease([[84,80],[104,78],[122,74]],.06,4);rope(P(p=>p.ellipse(119,80,11,14,0,-.9,3.9)),C.gold,h+.26,.07,6);
    const bd=shp([[62,72],[92,92],[106,122],[92,160],[66,186],[40,168],[26,126],[28,76]]);blob([bd],'#27304a',h+.1,.17,18);locks([[36,80],[32,120],[52,166]],[[90,98],[98,126],[78,170]],7,0,'#10131f','#4b5a86',5);for(let j=0;j<4;j++)crease([[30,96+j*20],[62,106+j*20],[98,98+j*20]],.045,4);
    for(let i=0;i<9;i++){const X=-34+(i%5)*17+(i>4?8:0),Y=-66+(i>4?17:0);dot(X+4,Y,10,'#7a4413',h+.24,.07)}
    hn([[4,-58],[2,-126],[58,-172],[126,-158]],h+.2,'#e6dcc4');blob([shp([[-14,-54],[-62,-74],[-78,-52],[-54,-34],[-14,-34]])],c,h+.22,.09,11);
    part(crv([[24,-26],[42,-40],[62,-24],[44,-12]]),'#f1e8d4',h+.27,.04,6,4,.4);dot(46,-25,8.4,'#a3200f',h+.3,.03);dot(47,-25,4.4,'#120806',h+.32,.02);rope(crv([[14,-36],[40,-50],[70,-26]],0),d2,h+.27,.09,13);rope(crv([[20,-24],[42,-8],[62,-20]],0),'#17100c',h+.26,.04,4);
    crease([[60,-6],[80,30],[72,62]],.04,7);crease([[18,20],[44,34],[60,58]],.03,6)});
})};
// larger, readable signs in ruled rows
function sign(x,y,s,k){const V=Math.PI/2,W=(a,b,l,r)=>wedge(x+a*s,y+b*s,l*s,r);[
 ()=>{W(.1,.05,.85,V);W(.36,.05,.85,V);W(.62,.05,.85,V)},()=>{W(0,.12,.95,0);W(.22,.3,.65,V);W(.6,.3,.65,V)},()=>{W(.38,.5,.5,-2.3);W(.38,.5,.5,2.3);W(.55,.08,.85,V)},
 ()=>{W(0,.3,.8,0);W(0,.68,.8,0);W(.8,.05,.85,V)},()=>{W(.05,.1,1,.75);W(.05,.85,1,-.75)},()=>{W(.3,.05,.85,V);W(0,.45,.9,0);W(.66,.2,.4,0);W(.66,.72,.4,0)},()=>{W(.1,.15,.6,.5);W(.1,.8,.6,-.5);W(.7,.05,.85,V)}][k%7]()}
C.blue='#1e3f98';ground=(g0=>function(seed,o={}){const r=rng(seed+100);g0(seed,{bg:'#1b3c93',...o,signs:0});const dens=(o.signs??.55);for(let y=P0+10;y<P1-80;y+=62)for(let x=18;x<TW-60;x+=70){const z=Math.sin(x/260+seed)+Math.sin(y/90+seed*2);if(r()<dens*(z>-.2?1.25:.35)&&!(o.clear&&o.clear(x+25,y+25)))sign(x+r()*6,y+6,44,r()*7|0)}})(ground);
caption=function(str,cx,t,px=66){const f=px+'px Forum',sp=4;A.font=f;const w=A.measureText(str).width+sp*(str.length-1);let x=cx-w/2;[...str].forEach((ch,i)=>{const k=capA*ss(capT,i*.036,i*.036+.4);if(k>0){A.save();A.globalAlpha=k*.8;A.fillStyle='#4a2c16';A.fillText(ch,x,944);A.restore();H.save();H.font=f;H.fillStyle=`color(srgb 0 0 0 / ${.42*k})`;H.fillText(ch,x,944);H.restore()}x+=A.measureText(ch).width+sp})};

// cheap swellings for leaves and curls: nested fills, highest wins
const nest=(sh,col,h0,dh,edge,n=4)=>{A.save();A.globalAlpha*=.5;A.strokeStyle='#1d1208';A.lineWidth=edge;A.stroke(sh(1));A.restore();A.fillStyle=TC(col);A.fill(sh(1));H.save();H.fillStyle=g(h0);H.fill(sh(1));H.globalCompositeOperation='lighten';for(let i=1;i<=n;i++){const k=1-i/(n+1);H.fillStyle=g(h0+dh*Math.sqrt(1-k*k));H.fill(sh(k))}H.restore()};
