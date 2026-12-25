let gl,pr1,pr2,tA,tH,tN,fb,ft,W,Hh;
const VS=`#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0,1);}`;
const FS1=`#version 300 es
precision highp float;out vec4 o;uniform sampler2D A,H,N;uniform vec2 res;uniform vec3 cam;uniform float zoom,roll,sx,wear,hs;uniform vec3 L,sunc,amb;uniform vec4 pl;uniform vec3 plc;uniform float fadeX,storm,T,ox;
const vec2 S=vec2(3000.,1080.);const float R=205.;
vec3 lin(vec3 c){return c*c*(c*.3+.7);}
vec2 mtt(vec2 p){if(p.y<56.)p.y=8.+mod(p.y-8.,48.);return p;}
float ht(vec2 p){return texture(H,p/S).r;}
float hf(vec2 q){return q.x<sx?texelFetch(H,clamp(ivec2(mtt(q)),ivec2(0),ivec2(2999,1079)),0).r:.3;}
float flake(vec2 p){p.x+=ox;float n=texture(N,p/820.).g*.40+texture(N,p/230.+.3).g*.60;return smoothstep(.69-wear*.14,.70-wear*.14,n);}
vec2 mt(vec2 p){if(p.y<56.)p.y=8.+mod(p.y-8.,48.);return p;}
float hh(vec2 p){p=mt(p);float pr=step(p.x,sx);float y=p.y;float h=mix(.30,ht(p),pr);return h;}
float env(vec3 r){return pow(max(0.,1.-abs(r.x+.42)*3.2),2.)*smoothstep(-.2,.5,r.z)*2.4+.10+.22*max(0.,-r.y);}
void main(){vec2 uv=(gl_FragCoord.xy-.5*res)/res.x*1920./zoom;uv.y=-uv.y;float c=cos(roll),s=sin(roll);uv=vec2(c*uv.x-s*uv.y,s*uv.x+c*uv.y);
 // camera below the strip looking up the plane
 float D=1650.;float tl=.43;vec3 F=normalize(vec3(.10,-sin(tl),-cos(tl)));vec3 X=normalize(cross(vec3(0,1,0),F));if(X.x<0.)X=-X;vec3 Y=cross(F,X);if(Y.y<0.)Y=-Y;
 vec3 ro=vec3(cam.xy,0.)-F*D;vec3 rd=normalize(F*D+X*uv.x+Y*uv.y);
 float tg=-ro.z/rd.z;vec3 p=ro+rd*tg;
 
 // cylinder
 vec2 o2=vec2(ro.x-sx,ro.z-R),d2=rd.xz;float ct=1e9;int part=0;float y0=90.,y1=880.;vec3 cn=vec3(0);
 for(int i=0;i<3;i++){float r=i==0?R:R+13.;float ya=i==0?y0:(i==1?y1-6.:y0-44.),yb=i==0?y1:(i==1?y1+44.:y0+6.);
  float a=dot(d2,d2),b=dot(o2,d2),cc=dot(o2,o2)-r*r,q=b*b-a*cc;if(q>0.){float t=(-b-sqrt(q))/a;float y=ro.y+rd.y*t;if(y>ya&&y<yb&&t<ct){ct=t;part=i+1;cn=vec3((ro.x+rd.x*t-sx)/r,0,(ro.z+rd.z*t-R)/r);}}
  if(i==1){float t=(yb-ro.y)/rd.y;vec2 q2=o2+d2*t;if(t>0.&&dot(q2,q2)<r*r&&t<ct){ct=t;part=4;cn=vec3(0,1,0);}}}
 vec3 col;float dist=tg;
 if(ct<tg&&part>0){vec3 q=ro+rd*ct;dist=ct;vec3 v=-rd;
  if(part==1){float th=atan(cn.x,-cn.z);float tx=sx+R*th;vec2 e=vec2(2.5,0);vec2 tp=vec2(tx,q.y);float am=smoothstep(3.14,2.5,abs(th));
   float hc=ht(tp),dx=(ht(tp+e)-ht(tp-e)),dy=(ht(tp+e.yx)-ht(tp-e.yx));
   vec3 tan=vec3(-cn.z,0,cn.x);vec3 n=normalize(cn+am*(tan*dx+vec3(0,dy,0))*6.5);
   vec4 nz=texture(N,vec2(tx+ox,q.y)/700.);vec4 n2=texture(N,vec2(tx+ox,q.y)/300.+.4);
   vec3 al=mix(vec3(.006,.012,.10),vec3(.022,.055,.36),smoothstep(.35,.7,nz.b));al=mix(al,vec3(.2,.27,.5),smoothstep(.70,.80,n2.r)*.3);al=mix(al,vec3(.75,.5,.15),step(.985,n2.a)*.7);
   al*=mix(1.,.45+.9*smoothstep(.2,.5,hc),am);
   float df=max(dot(n,L),0.);vec3 r=reflect(rd,n);float fr=.05+.6*pow(1.-max(dot(n,v),0.),4.);
   col=al*(sunc*df*.62+amb*.6)+env(r)*(sunc*.5+amb)*(.085+fr*.5);
  }else{float bead=0.;vec3 n=cn;if(part<4){float th=atan(cn.x,-cn.z);float yy=part==2?q.y-y1:y0-q.y;float k=th*(R+13.)/13.;float cy=(yy-12.)/7.;float cxx=(fract(k)-.5)*2.;float dd=cxx*cxx+cy*cy;if(dd<1.)n=normalize(cn+vec3(-cn.z,0,cn.x)*cxx*.8+vec3(0,cy*.8,0));else if(abs(yy-26.)<3.)n=normalize(cn+vec3(0,.7,0));}
   else{vec2 q2=q.xz-vec2(sx,R);float r=length(q2);if(abs(r-R*.92)<5.||abs(r-30.)<4.)n=normalize(vec3(q2/r*.6,1.).xzy);if(r<20.){col=vec3(.01);}}
   vec3 al=vec3(.78,.47,.10);float df=max(dot(n,L),0.);vec3 r=reflect(rd,n);col=al*(sunc*df*.75+amb*.9)+vec3(1.,.75,.35)*env(r)*(sunc*.7+amb)*.55;if(part==4){col*=.55;if(length(q.xz-vec2(sx,R))<20.)col*=.1;}}
 }else{
 vec2 vs=rd.xy/rd.z*hs;vec2 p0=p.xy;float h=.3;if(p0.x<sx+80.){float hc=.72,hb=.72;vec2 q;for(int i=0;i<13;i++){q=p0+vs*(hc-.3);if(hf(q)>=hc)break;hb=hc;hc-=.045;}for(int i=0;i<3;i++){float m=(hc+hb)*.5;if(hf(p0+vs*(m-.3))>=m)hc=m;else hb=m;}float a1=hh(p0+vs*(hc-.3))-hc,b1=hb-hh(p0+vs*(hb-.3));hc=mix(hc,hb,clamp(a1/(a1+b1+1e-5),0.,1.));p.xy=p0+vs*(hc-.3);}h=hh(p.xy);
  vec2 xy=p.xy;float pr=step(xy.x,sx);vec2 e=vec2(1.6,0);
  float inside=step(190.,xy.y)*step(xy.y,800.);float bra=step(140.,xy.y)*step(xy.y,852.);
  float fl=flake(xy)*pr*bra*(1.-.75*smoothstep(.38,.5,h))*smoothstep(.02,.06,dot(texture(A,xy/S).rgb,vec3(.33)));
  vec2 nx=xy+vec2(ox,0.);float n0=texture(N,nx/330.).r,n1=texture(N,nx/330.+vec2(.0032,0)).r,n2=texture(N,nx/330.+vec2(0,.0032)).r;float cl=1.-bra*pr*(1.-fl);
  float m0=texture(N,nx/90.).r,m1=texture(N,nx/90.+vec2(.011,0)).r,m2=texture(N,nx/90.+vec2(0,.011)).r;
  float dx=(hh(xy+e)-hh(xy-e))/3.2*hs,dy=(hh(xy+e.yx)-hh(xy-e.yx))/3.2*hs;
  float fe=dFdx(fl)*.5*zoom*pr*bra,fe2=-dFdy(fl)*.5*zoom*pr*bra;
  float k1=mix(1.6,5.,cl),k2=mix(.8,2.2,cl);
  vec3 n=normalize(vec3(-dx+fe+(n0-n1)*k1+(m0-m1)*k2,-dy+fe2+(n0-n2)*k1+(m0-m2)*k2,1.));
  vec3 al=lin(texture(A,mt(xy)/S).rgb);vec3 clay=lin(vec3(.80,.67,.49))*(.8+.45*n0);al=mix(clay,al*(.82+.36*n0),pr*(1.-fl*.92));
  float sh=1.;float lz=L.z/length(L.xy);vec2 ld=L.xy/length(L.xy);float jit=texture(N,gl_FragCoord.xy/256.).a;
  for(int i=0;i<11;i++){float d=3.+float(i)*float(i)*.62+jit*4.;float hd=(hf(xy+ld*d)-h)*hs-d*lz;sh=min(sh,1.-clamp(hd/(2.+d*.11),0.,1.));}
  float ao=1.-clamp((textureLod(H,xy/S,4.).r-h)*4.2,0.,.62)*pr;ao*=1.-clamp((textureLod(H,xy/S,2.5).r-h)*5.,0.,.4)*pr;
  // seal shadow
  vec2 lxz=normalize(vec2(L.x,L.z));vec2 to=vec2(sx-xy.x,R);float along=dot(to,lxz);float dd=abs(to.x*lxz.y-to.y*lxz.x);float cs=along>0.?smoothstep(R*.9,R*1.1,dd):1.;cs=mix(cs,1.,smoothstep(900.,960.,xy.y+(xy.x-sx)*.2));sh*=cs;
  float con=1.-.6*exp(-abs(xy.x-sx)/60.)*step(100.,xy.y)*step(xy.y,900.);
  float gb=texture(N,vec2(nx.x*.8+nx.y*.35,nx.y*.7)/2300.+vec2(T*.006,0.)).b;sh*=mix(.38,1.,smoothstep(.30,.62,gb));float df=max(dot(n,L),0.);vec3 v=-rd;vec3 hv=normalize(L+v);float sp=pow(max(dot(n,hv),0.),26.)*mix(.10,.02,cl);
  col=al*(sunc*df*sh+amb*ao*con*(.75+.25*n.z))+sunc*sp*sh;
  // soft fill from the lower right
  col+=al*amb*.35*max(dot(n,normalize(vec3(.6,.5,.4))),0.)*ao;
  vec3 pd=vec3(pl.xy-xy,pl.z-h*hs);float l2=length(pd);col+=al*plc*max(dot(n,pd/l2)*.8+.2,0.)*pow(max(0.,1.-l2/pl.w),2.)*ao;
 }
 float coc=clamp((abs(dist-D)-130.)/430.,0.,1.);
 o=vec4(col/(1.+col*.18),coc);o.rgb=sqrt(max(o.rgb,0.));}`;
const FS2=`#version 300 es
precision highp float;out vec4 o;uniform sampler2D I,N;uniform vec2 res;uniform float fade,T;uniform vec3 grade;
float lm(vec3 c){return dot(c,vec3(.3,.59,.11));}
vec4 aa(vec2 u){vec2 e=1./res;vec4 m=texture(I,u);float M=lm(m.rgb),a=lm(texture(I,u+e*vec2(-1,-1)).rgb),b=lm(texture(I,u+e*vec2(1,-1)).rgb),c=lm(texture(I,u+e*vec2(-1,1)).rgb),d=lm(texture(I,u+e).rgb);
 float lo=min(M,min(min(a,b),min(c,d))),hi=max(M,max(max(a,b),max(c,d)));if(hi-lo<.07)return m;vec2 g=vec2(-((a+b)-(c+d)),(a+c)-(b+d));float r=max((a+b+c+d)*.03,.008),k=1./(min(abs(g.x),abs(g.y))+r);g=clamp(g*k,-8.,8.)*e;
 vec3 A=.5*(texture(I,u-g/6.).rgb+texture(I,u+g/6.).rgb),B=A*.5+.25*(texture(I,u-g*.5).rgb+texture(I,u+g*.5).rgb);float l=lm(B);return vec4(l<lo||l>hi?A:B,m.a);}
void main(){vec2 u=gl_FragCoord.xy/res;vec4 c=aa(u);float r=c.a*7.*res.x/1920.;vec3 s=c.rgb*c.rgb;float w=1.;if(r>.6){for(int i=0;i<10;i++){float a=float(i)*2.4;vec2 q=u+vec2(cos(a),sin(a))*sqrt((float(i)+.5)/10.)*r/res;vec4 k=texture(I,q);float ww=.15+k.a;s+=k.rgb*k.rgb*ww;w+=ww;}}
 s/=w;vec3 b=textureLod(I,u,4.).rgb;vec3 b2=textureLod(I,u,5.5).rgb;s+=max(b*b-.6,0.)*.25+max(b2*b2-.5,0.)*.2;
 s*=grade;vec2 v=u-.5;s*=1.-dot(v,v)*.95;s=s*.52;s=(s*(2.51*s+.03))/(s*(2.43*s+.59)+.14);s=pow(clamp(s,0.,1.),vec3(1./2.2));
 s+=(texture(N,gl_FragCoord.xy/512.+vec2(fract(T*7.31),fract(T*3.77))).a-.5)*.028;o=vec4(s*fade,1);}`;
function noise(){const n=512,d=new Uint8Array(n*n*4);const R=rng(99);const vn=(per)=>{const g=new Float32Array(per*per).map(()=>R());return(x,y)=>{x=x/n*per;y=y/n*per;const i=x|0,j=y|0,f=eio(x-i),k=eio(y-j),a=(p,q)=>g[(p%per)+(q%per)*per];return lerp(lerp(a(i,j),a(i+1,j),f),lerp(a(i,j+1),a(i+1,j+1),f),k)}};
 const fb=(p,o)=>{const l=[];for(let i=0;i<o;i++)l.push(vn(p<<i));const tot=2-2**(1-o);return(x,y)=>{let s=0;for(let i=0;i<o;i++)s+=l[i](x,y)*2**-i;return s/tot}};const a=fb(16,5),b=fb(10,6),c=fb(4,6);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const k=(y*n+x)*4;d[k]=255*a(x,y);d[k+1]=255*b(x,y);d[k+2]=255*clamp((c(x,y)-.5)*1.7+.5);d[k+3]=R()*256}return d}
function initGL(cv){W=cv.width;Hh=cv.height;gl=cv.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false});gl.getExtension('EXT_color_buffer_float');gl.getExtension('OES_texture_float_linear');
 const pg=f=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));return p};
 pr1=pg(FS1);pr2=pg(FS2);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 const tx=(wr,mip)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,v]of[[gl.TEXTURE_WRAP_S,wr],[gl.TEXTURE_WRAP_T,wr],[gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t};
 tN=tx(gl.REPEAT,0);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,512,512,0,gl.RGBA,gl.UNSIGNED_BYTE,noise());
 tA=tx(gl.CLAMP_TO_EDGE,0);tH=tx(gl.CLAMP_TO_EDGE,1);ft=tx(gl.CLAMP_TO_EDGE,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,W,Hh,0,gl.RGBA,gl.UNSIGNED_BYTE,null);fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,ft,0)}
const HB=mk(1);
function light(u,t){HB.filter='blur(1.1px)';HB.drawImage(dynH.canvas,0,0);
 gl.bindTexture(gl.TEXTURE_2D,tA);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,dynA.canvas);
 gl.bindTexture(gl.TEXTURE_2D,tH);gl.texImage2D(gl.TEXTURE_2D,0,gl.R16F,gl.RED,gl.HALF_FLOAT,HB.canvas);gl.generateMipmap(gl.TEXTURE_2D);
 const set=(p,o)=>{gl.useProgram(p);for(const k in o){const l=gl.getUniformLocation(p,k),v=o[k];if(!l)continue;Array.isArray(v)?gl['uniform'+v.length+'f'](l,...v):gl.uniform1f(l,v)}};
 const smp=(p,m)=>m.forEach(([n,t],i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(gl.getUniformLocation(p,n),i)});
 const L=u.L||[-.5,-.52,.62],ln=Math.hypot(...L);
 set(pr1,{res:[W,Hh],cam:[u.cx,(u.cy??535)+34,0],zoom:(u.zoom||1)*1.1,roll:u.roll??.05,sx:u.sx,wear:u.wear??-.02,ox:u.ox||0,hs:u.hs||120,sunc:u.sun||[2.6,2.1,1.5],amb:u.amb||[.42,.42,.5],pl:u.pl||[0,0,100,1],plc:u.plc||[0,0,0],T:t,L:L.map(x=>x/ln)});
 smp(pr1,[['A',tA],['H',tH],['N',tN]]);gl.viewport(0,0,W,Hh);gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.drawArrays(gl.TRIANGLES,0,3);
 gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,ft);gl.generateMipmap(gl.TEXTURE_2D);
 set(pr2,{res:[W,Hh],fade:u.fade??1,T:t,grade:u.grade||[1.04,1,.94]});smp(pr2,[['I',ft],['N',tN]]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.drawArrays(gl.TRIANGLES,0,3);gl.activeTexture(gl.TEXTURE0)}
let cur=null;
function frame(id,t){const s=SC[id];if(cur!==id){cur=id;A=bgA;H=bgH;s.bg();}
 A=dynA;H=dynH;A.globalAlpha=H.globalAlpha=1;A.drawImage(bgA.canvas,0,0);H.drawImage(bgH.canvas,0,0);const u=s.draw(t);light(u,t)}
