import sys,time,threading,http.server,functools; from playwright.sync_api import sync_playwright
d,port=sys.argv[1],8123
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d)); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); 
    for w,h in((1280,860),(400,820)):
        pg=b.new_page(viewport=dict(width=w,height=h)); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append(m.text)); pg.goto(f'http://127.0.0.1:{port}/',wait_until='load'); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/p{w}a.png',full_page=True); print(w,'overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'),'missing chars / errors',er)
        if w==1280 or len(sys.argv)>2:
            st=lambda:pg.evaluate("()=>({t:document.getElementById('time').textContent,line:document.getElementById('line').textContent,msg:document.getElementById('msg').textContent,play:document.getElementById('play').textContent,v:[...document.querySelectorAll('video')].map(v=>[v.className,v.dataset.f,+v.currentTime.toFixed(2),v.error?.code,v.readyState])})")
            pg.click('#big'); pg.wait_for_timeout(6000); print(st()); pg.screenshot(path='/tmp/pplay.png')
            pg.evaluate("()=>{const s=document.getElementById('seek');s.value=22.5;s.dispatchEvent(new Event('input'));s.dispatchEvent(new Event('change'))}"); pg.wait_for_timeout(6500); print('across a join',st())
            pg.click('#voice'); pg.wait_for_timeout(2500); print('music only',st()); pg.click('#c2 button'); pg.wait_for_timeout(3000); print('chapter II',st()); pg.click('#play'); pg.wait_for_timeout(300); print('paused',st())
    b.close()
