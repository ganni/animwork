
import cv2,numpy as np,os
from playwright.sync_api import sync_playwright
src=open('art.html').read(); st=src[src.index('<style>')+7:src.index('html,body{')]
H="""<!doctype html><meta charset=utf-8><style>%s html,body{margin:0;background:transparent}#b{position:absolute;left:960px;top:270px;width:860px;height:540px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;transform-origin:50%% 50%%}
#n{font:400 236px/1 Forum;letter-spacing:.05em;padding-left:.05em;color:#F4E8D0;white-space:nowrap}#n span{display:inline-block}#r{height:3px;width:420px;background:#E0A040}#y{font:400 66px/1 Forum;letter-spacing:.2em;padding-left:.2em;color:#E3CFA6}#g{font:400 38px/1 'Alegreya Sans';letter-spacing:.24em;padding-left:.24em;color:#B8A07C}</style>
<div id=b><div id=n></div><div id=r></div><div id=y>Хомэр</div><div id=g>Номын тойм</div></div><script>
n.innerHTML=[...'Илиад'].map(c=>'<span>'+c+'</span>').join('');const cl=x=>Math.max(0,Math.min(1,x)),S=(t,a,b)=>cl((t-a)/(b-a)),eo=p=>1-(1-p)**3,eio=p=>p<.5?4*p**3:1-(-2*p+2)**3/2;
function R(t){[...n.children].forEach((e,i)=>{const p=eo(S(t,1.9+i*.11,2.8+i*.11));e.style.opacity=p;e.style.transform='translateY('+(1-p)*26+'px)'});r.style.transform='scaleX('+eio(S(t,2.6,3.4))+')';
let q=eo(S(t,2.9,3.6));y.style.opacity=q;y.style.transform='translateY('+(1-q)*20+'px)';q=eo(S(t,3.3,4));g.style.opacity=q;g.style.transform='translateY('+(1-q)*20+'px)';b.style.transform='scale('+(1+.022*S(t,2,7))+')'}</script>"""%st
open('title.html','w').write(H); os.makedirs('ttl',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); pg=b.new_page(viewport={'width':1920,'height':1080}); pg.goto('file:///home/claude/h/v3/title.html'); pg.evaluate("Promise.all([document.fonts.load('40px Forum','Илиад'),document.fonts.load('40px Alegreya Sans','Номын')])")
    for k in range(2510,2820):
        pg.evaluate('t=>R(t)',k/60-40); pg.screenshot(path=f'ttl/{k:05d}.png',omit_background=True,clip={'x':900,'y':240,'width':1000,'height':600})
    b.close()
