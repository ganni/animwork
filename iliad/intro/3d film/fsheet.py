# sketch sheet: figures on bare clay, close to final colours
import sys
from playwright.sync_api import sync_playwright
import base64
css="""body{margin:0;background:#dc9a34}svg{display:block}
.g{fill:#15100e;stroke:#dc9a34;stroke-width:2.6;paint-order:stroke;stroke-linejoin:round}.r{fill:#7d2018;stroke:#dc9a34;stroke-width:2.6;paint-order:stroke;stroke-linejoin:round}.rn{fill:#7d2018}.gn{fill:#15100e}.wn{fill:#ece0c8}.w{fill:#ece0c8;stroke:#15100e;stroke-width:1.2;paint-order:stroke;stroke-linejoin:round}
.i{fill:none;stroke:#dc9a34;stroke-linecap:round;stroke-linejoin:round}.ic{fill:#dc9a34}.gl{fill:none;stroke:#15100e;stroke-linecap:round;stroke-linejoin:round}.gd{fill:#15100e}.rl{fill:none;stroke:#7d2018;stroke-linecap:butt;stroke-linejoin:round}.rd{fill:#7d2018}.wl{fill:none;stroke:#ece0c8;stroke-linecap:round;stroke-linejoin:round}.wd{fill:#ece0c8}.cs{fill:none;stroke:#dc9a34}"""
def sheet(js,out,w,h,vb):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); pg=b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:print('ERR',e))
        import os
        fs=open('figs.js').read()+(open('scenes3.js').read() if os.path.exists('scenes3.js') else '')
        pg.set_content(f"<style>{css}</style><svg id=s width={w} height={h} viewBox='{vb}'></svg><script>{fs}\ndocument.getElementById('s').innerHTML=(()=>{{{js}}})()</script>")
        pg.screenshot(path=out,type='jpeg',quality=90); b.close()
