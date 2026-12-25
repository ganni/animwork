import sys,json,base64,time,numpy as np,cv2,os,math
from playwright.sync_api import sync_playwright
os.makedirs('dyn',exist_ok=True)
F='node_modules/@fontsource/'
def face(n,p,s,w=400): return ''.join("@font-face{font-family:'%s';font-weight:%d;src:url('fonts/%s%s/files/%s-%s-%d-normal.woff2');unicode-range:%s}"%(n,w,F,p,p,k,w,r) for k,r in (('latin','U+0-FF,U+2000-206F'),('cyrillic','U+400-45F'),('cyrillic-ext','U+460-52F')))
css=open('../base.css').read()
code="#stage{--ground:#f00!important;--main:#0f0!important;--second:#00f!important;--accent:#000!important;--display:Forum;--sans:Alegreya Sans} .ground{background:#000!important}"
html="<!doctype html><meta charset=utf-8><style>%s html,body{margin:0;background:#000}#stage{position:absolute;inset:0;overflow:hidden}\n%s\n%s</style><div id=stage></div><script>window.HANDLE_U=%f</script><script>%s</script><script>%s</script>"%(face('Forum','forum',400)+face('Alegreya Sans','alegreya-sans',400),css,code.replace('#stage{','html #stage{'),float(open('handle_u.txt').read()),open('shared3.js').read(),open('figs.js').read()+open('scenes3.js').read()+open('art3.js').read())
open('art.html','w').write(html)
C=2*math.pi*880
def shot(cdp,fn=None):
    b=base64.b64decode(cdp.send('Page.captureScreenshot',{'format':'png','optimizeForSpeed':True})['data'])
    im=cv2.imdecode(np.frombuffer(b,np.uint8),1)
    return im
def half_for(T): return 1440 if (T<4.9 or T>40.0) else 840
def run(mode,times):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--force-color-profile=srgb'])
        w,h=(2765,3460) if mode=='static' else (2880,1168)
        pg=b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:print('ERR',e))
        pg.goto('file:///home/claude/h/v3/art.html'); pg.evaluate("Promise.all([document.fonts.load('40px Forum','Илиад өү A'),document.fonts.load('40px \"Alegreya Sans\"','Илиад өү A')])")
        cdp=pg.context.new_cdp_session(pg)
        if mode=='static':
            pg.evaluate('p=>setupStatic(p)',json.load(open('prof.json')))
            full=np.zeros((6920,11060,3),np.uint8)
            for j in range(2):
                for i in range(4):
                    pg.evaluate('([x,y,w,h])=>stat(x,y,w,h)',[i*C/4,-1400+j*1730,C/4,1730]); full[j*3460:(j+1)*3460,i*2765:(i+1)*2765]=shot(cdp)
            cv2.imwrite('static.png',full,[cv2.IMWRITE_PNG_COMPRESSION,2]); np.save('static.npy',full)
        else:
            pg.evaluate('setupDyn()'); t0=time.time()
            for k,(n,T) in enumerate(times):
                hf=half_for(T); fn=f'dyn/{n:05d}.png'
                vp=(4200,1460) if hf==840 else (5760,1168) if (3.2<T<4.9 or 40.0<T<41.6) else (2880,584)
                if (pg.viewport_size['width'],pg.viewport_size['height'])!=vp: pg.set_viewport_size({'width':vp[0],'height':vp[1]})
                pg.evaluate('([T,h])=>dyn(T,h)',[T,hf]); im=shot(cdp); cv2.imwrite(fn,im,[cv2.IMWRITE_PNG_COMPRESSION,1])
                if k%300==299: print(k+1,round(time.time()-t0),'s',flush=True)
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='static': run('static',[])
    elif sys.argv[1]=='all': run('dyn',[(n,n/60) for n in range(int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 2820)])
    else: run('dyn',[(int(round(float(t)*60)),float(t)) for t in sys.argv[2:]])
