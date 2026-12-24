// Draws a finished vase scene unrolled (flat), in its own colours, without changing the scene: the 3D vase (vase.py) wraps the picture
// round the clay. Used by film.py.
//   node unroll.mjs ornament OUTDIR HANDLE_U                 the fixed ornament of the whole vase (material coded), 8 tiles
//   node unroll.mjs EXPORT_DIR SCENE OUTDIR WIDTH t,t,...    a picture for each time, what lies over it (o_*.png), and OUTDIR/cams.json
import { spawn } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

const TOOLS = '/Users/suren/codes/bookish', CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', HERE = import.meta.dirname;
const read = (f) => readFileSync(f, 'utf8');
const font = (n, f, w = '400') => `@font-face{font-family:'${n}';font-weight:${w};src:url(data:font/ttf;base64,${readFileSync(join(TOOLS, 'tools/fonts', f)).toString('base64')})}`;
const FONTS = font('Forum', 'Forum.ttf') + font('Alegreya Sans', 'AlegreyaSans.ttf') + font('Cormorant Garamond', 'CormorantGaramond.ttf', '300 700');

// What a scene needs beside its own picture. top: the picture reaches up to this y of the band (240: the frieze; less: figures on the
// shoulder, over the fixed ornament). now(t, scene): shift: the fixed ornament and the handles are turned by so much; front: the brushed
// edge of the night, [[u, u still wet], ...] for y from -1400 in steps of 5; blank: from u to u the shoulder has no ornament.
// lamp: a flame near the vase [how bright, x, y, z, how much there is of the room's own light]; veil: how much of the scene's own darkness on the screen is left.
const SCENES = {
  s1: {                                                                // out of the dark a flame comes close to the clay; it is drawn back, and the room gets light
    now: `(t) => {
      const { seg, eio, lerp } = kit, room = eio(seg(t, 3.6, 6.6)) ** 1.5, back = eio(seg(t, 2.8, 5.6)), out = 1 - eio(seg(t, 5.2, 7.2));
      const flame = 1 + 0.09 * Math.sin(t * 23) + 0.06 * Math.sin(t * 37 + 1) + 0.05 * Math.sin(t * 11), up = seg(t, 2.1, 2.35) * (0.55 + 0.45 * seg(t, 2.35, 3.2));      // (2.2: when the scene's own light, and its sound, begin)
      return { lamp: [0.42 * up * out * flame * lerp(1, 5.5, back), lerp(-560, -1500, back), lerp(-60, 260, back), lerp(1180, 2300, back), room], veil: eio(seg(t, 5.0, 7.0)) };
    }`,
  },
  s2: { now: '() => ({ shift: -4000 })' },                             // (scene 1 ends where it begins: the same clay and the same ornament)
  s5: {
    top: -330,
    now: `(t, s) => {
      const all = night(t) > 1e5, rot = s.worlds[1].rot, xs = (lead) => front(t, rot, lead).match(/Q[^Q]+/g).map((q) => +q.slice(1).split(' ')[0] - 960 + rot);
      const a = all ? null : xs(0), b = all ? null : xs(26);
      s.worlds.forEach((w) => { const e = w.el.chr; e.setAttribute('transform', (e.getAttribute('transform') ?? '').replace(/scale\\(([-\\d.]+)/, (_, x) => 'scale(' + x / Math.cos(438 / 880))); });      // (the scene widens him itself, against the curve, which here it cannot see)
      s.worlds[0].wet.setAttribute('clip-path', 'url(#frieze)');
      return { shift: all ? -4100 : 0, blank: all ? [1000, 7000] : [-1720, -240], front: all ? [[1e6, 1e6], [1e6, 1e6]] : a.map((u, i) => [Math.round(u * 10) / 10, Math.round(Math.max(u, t < 1.2 ? u : b[i]) * 10) / 10]) };
    }`,
  },
};

class Cdp {
  constructor(url) {
    this.ws = new WebSocket(url); this.n = 0; this.w = new Map();
    this.ws.onmessage = (ev) => { const m = JSON.parse(ev.data), w = m.id && this.w.get(m.id); if (!w) return; this.w.delete(m.id); if (m.error) w[1](new Error(m.error.message)); else w[0](m.result); };
  }
  open() { return new Promise((ok, no) => { this.ws.onopen = ok; this.ws.onerror = () => no(new Error('no connection to Chrome')); }); }
  send(method, params = {}) { const id = ++this.n; return new Promise((a, b) => { this.w.set(id, [a, b]); this.ws.send(JSON.stringify({ id, method, params })); }); }
  async eval(expression) { const r = await this.send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? r.exceptionDetails.text); return r.result.value; }
  size(width, height) { return this.send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false }); }
  // (first wait until Chrome has drawn it twice: right after a change it can leave out whole figures that it hasn't painted yet)
  async shot(f) { await this.eval('new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r(1))))'); const { data } = await this.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true }); writeFileSync(f, Buffer.from(data, 'base64')); }
}
async function withPage(html, work) {
  const dir = mkdtempSync(join(tmpdir(), 'unroll-')), file = join(dir, 'p.html'); writeFileSync(file, html);
  const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${dir}`, '--hide-scrollbars', '--mute-audio', '--force-color-profile=srgb', '--no-first-run', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  try {
    const url = await new Promise((ok, no) => { let e = ''; ch.stderr.on('data', (d) => { e += d; const m = e.match(/DevTools listening on (ws:\/\/\S+)/); if (m) ok(m[1]); }); ch.on('exit', () => no(new Error('Chrome: ' + e.slice(-300)))); });
    const page = (await (await fetch(`http://${new URL(url).host}/json/list`)).json()).find((p) => p.type === 'page'), cdp = new Cdp(page.webSocketDebuggerUrl);
    await cdp.open(); await cdp.size(1920, 1080); await cdp.send('Page.navigate', { url: 'file://' + file });
    while (!(await cdp.eval("document.readyState==='complete' && location.protocol==='file:'"))) await new Promise((r) => setTimeout(r, 50));
    await cdp.eval('Promise.allSettled([...document.fonts].map(f=>f.load())).then(()=>1)');
    await work(cdp);
  } finally { const gone = new Promise((ok) => ch.once('exit', ok)); ch.kill('SIGKILL'); await gone; rmSync(dir, { recursive: true, force: true, maxRetries: 5 }); }
}

async function ornament(out, handle) {
  mkdirSync(out, { recursive: true });
  const code = 'html #stage{--ground:#f00!important;--main:#0f0!important;--second:#00f!important;--accent:#000!important;--display:Forum} .ground{background:#000!important}', C = 2 * Math.PI * 880;
  const html = `<!doctype html><meta charset=utf-8><style>${FONTS} html,body{margin:0;background:#000}#stage{position:absolute;inset:0;overflow:hidden}\n${read(join(HERE, 'ornament.css'))}\n${code}</style><div id=stage></div><script>window.HANDLE_U=${handle}</script><script>${read(join(HERE, 'ornament_kit.js'))}</script><script>${read(join(HERE, 'ornament.js'))}</script>`;
  await withPage(html, async (cdp) => {
    await cdp.size(2765, 3460); await cdp.eval(`setupStatic(${read(join(out, '..', 'prof.json'))}).then(()=>1)`);
    for (let j = 0; j < 2; j++) for (let i = 0; i < 4; i++) { await cdp.eval(`stat(${i * C / 4},${-1400 + j * 1730},${C / 4},1730)`); await cdp.shot(join(out, `s${j}${i}.png`)); }
  });
}

// In the page. The vase is laid flat before the scene is made (its radius a thousand kilometres), so the scene's own code draws it unrolled.
const FLAT = (top) => `
{ const V = window.VASE; V.E = 0; V.R = 1e6; V.overlay = () => '';
  V.amphora = () => '<rect class="vbody" x="-9000" y="${top < 240 ? 240 : -3000}" width="20000" height="7000"/><clipPath id="frieze"><rect x="-9000" y="240" width="20000" height="7000"/></clipPath>';
  if (window.CAST) { const g = CAST.grounds; window.PLACES = []; CAST.grounds = (band, id, list) => { const f = g(band, id, list); PLACES = list; return (rot, now) => { PLACES = now ? list.map((l, i) => [...now[i], l[2]]) : list; return f(rot, now); }; }; }
}`;
function page(id, top) {                                               // (runs in the page, as a string)
  const stage = document.getElementById('stage'), shown = (e) => { const c = getComputedStyle(e); return c.visibility !== 'hidden' && c.display !== 'none' && +c.opacity > 0.004; };
  const scene = () => kit.scenes[id], bands = () => (scene().worlds ?? [scene().w]).map((w) => w.band);
  window.look = (t) => {
    document.body.className = 'is-over'; kit.seek(t);                   // (is-: a scene's own .over would also be found under this one)
    const s = scene(), W = s.worlds ?? [s.w], m = W[0].band.style.transform.match(/translate\(([-\d.]+)px, *([-\d.]+)px\) scale\(([\d.]+)\)/).slice(1).map(Number);
    const over = [...stage.children].filter((e) => !W.some((w) => e.contains(w.band)) && shown(e) && e !== s.sea && (e.classList.contains('words') ? [...e.children].some((p) => p.textContent && shown(p)) : getComputedStyle(e).backgroundImage !== 'none' || getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)' || e.children.length));
    const sea = s.sea && +s.sea.style.opacity > 0.5 ? +s.sea.querySelector('img').style.opacity : null;
    return { t, s: m[2], u: (960 - m[0]) / m[2] - 960, y: (540 - m[1]) / m[2], rot: W[0].rot, places: PLACES.filter(([a, b]) => b > a), over: over.length ? (over.some((e) => getComputedStyle(e).mixBlendMode === 'screen') ? 'screen' : 'normal') : null, grade: +(W[0].gradeEl?.style.opacity || 0), sea };
  };
  window.lay = (k, l, w, h, v0) => {
    document.body.className = 'is-band'; stage.style.width = w + 'px'; stage.style.height = h + 'px';
    bands().forEach((b) => { const st = b.style; st.inset = '0 auto auto 0'; st.width = '1920px'; st.height = '1080px'; st.transform = 'translate(' + (-k * (960 + l)) + 'px,' + (-k * v0) + 'px) scale(' + k + ')'; });
  };
  window.over = (how) => {                                             // what lies on the screen, not on the vase: 'over'; the painted sea: 'sea'; what comes after it: 'next'
    document.body.className = 'is-' + how; stage.style.width = '1920px'; stage.style.height = '1080px';
    const s = scene(); if (s.sea) { s.sea.querySelector('img').style.opacity = how === 'next' ? 1 : 0; s.sea.querySelectorAll('svg > rect[fill^=url]').forEach((e) => { e.style.display = 'none'; }); s.sea.style.visibility = how === 'over' ? 'hidden' : 'visible'; }
  };
}

async function scene(dir, id, out, W, times) {
  const spec = JSON.parse(read(join(dir, 'scenes.json'))), own = SCENES[id] ?? {}, top = own.top ?? 240, V1 = 800; mkdirSync(out, { recursive: true });
  const html = `<!doctype html><meta charset=utf-8><style>${FONTS} html,body{margin:0;overflow:hidden}#stage{position:relative;overflow:hidden;width:1920px;height:1080px;--display:Forum;--sans:'Alegreya Sans';--caption:'Cormorant Garamond'}\n${read(join(dir, 'base.css'))}
.ground{background:none!important}.grade{display:none!important}.is-band #stage>:not(.ground){display:none!important}body:not(.is-band) .ground{visibility:hidden!important}body:not(.is-band) .ground *{visibility:hidden!important}.is-sea #stage>:last-child~*{display:none}
.is-gld{--gld:#2040FF}.is-slv{--slv:#2040FF}.is-brz{--brz:#2040FF}g[filter*="pale"]{--gld:initial;--slv:initial;--brz:initial}.is-gld [style*="--worn"]{--gld:color-mix(in srgb,var(--straw,#EBC27A) calc(var(--worn)*100%),#2040FF)}</style>
<div id=stage></div><script>${read(join(TOOLS, 'tools-js/lib/motion_kit.js'))}</script><script>${read(join(dir, 'shared.js'))}${FLAT(top)}</script><script>{\n${read(join(dir, spec.scenes.find((s) => s.id === id).file))}\n}</script><script>(${page})(${JSON.stringify(id)},${top})</script>`;
  await withPage(html, async (cdp) => {
    await cdp.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
    await cdp.eval(`kit.setup(document.getElementById('stage'),${JSON.stringify(spec.scenes)}); 1`);
    const cams = []; let next = false;
    for (const t of times.split(',')) {
      await cdp.size(1920, 1080); await cdp.eval("over('over')");
      const q = await cdp.eval(`look(${Number(t)})`), c = { ...q, id: t, file: `${t}.png`, open: top < 240, v0: 240, v1: V1, ...(own.now ? await cdp.eval(`(${own.now})(${Number(t)}, kit.scenes['${id}'])`) : {}) };
      if (q.over) { await cdp.eval("over('over')"); await cdp.shot(join(out, `o_${t}.png`)); }
      if (q.sea != null) {
        await cdp.eval("over('sea')"); await cdp.shot(join(out, c.file));
        if (q.sea > 0 && !next) { await cdp.eval("over('next')"); await cdp.shot(join(out, 'next.png')); next = true; }
      } else {
        c.k = Math.min(9, Math.max(1, 1.25 * q.s * W / 1920)); c.half = Math.min(1400, Math.max(320, 1500 / q.s + 200));
        if (top < 240) c.v0 = Math.min(240, Math.max(top, Math.floor(q.y - 640 / q.s - 40)));
        const px = (x, how) => Math[how](x * c.k) / c.k; c.v0 = px(c.v0, 'ceil');      // (a page has whole pixels, and Chrome puts things on them: what it really shows, or slow moves tremble)
        const w = Math.round(2 * c.half * c.k / 16) * 16, h = Math.round((c.v1 - c.v0) * c.k / 16) * 16; c.half = w / 2 / c.k; c.v1 = c.v0 + h / c.k;      // (16: the renderer halves the picture, and an odd column would shift it)
        const left = px(960 + q.u - c.half, 'round') - 960; c.off = left + c.half - q.u;
        await cdp.size(w, h); await cdp.eval(`lay(${c.k},${left},${w},${h},${c.v0})`); await cdp.shot(join(out, c.file));
        for (const m of ['gld', 'slv', 'brz']) {                       // the metal of the gods: the same picture with its gold (or silver, or bronze) in blue; where the two differ, there it is
          if (!await cdp.eval(`[...document.querySelectorAll('#stage .${m}, #stage .${m}-line')].some((e) => { const r = e.getBoundingClientRect(); return r.right > 0 && r.left < ${w} && r.bottom > 0 && r.top < ${h} && e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }); })`)) continue;
          await cdp.eval(`document.body.classList.add('is-${m}')`); await cdp.shot(join(out, `${m}_${t}.png`)); await cdp.eval(`document.body.classList.remove('is-${m}')`); c[m] = true;
        }
      }
      cams.push(c);
    }
    writeFileSync(join(out, 'cams.json'), JSON.stringify(cams));
  });
}

const [a, b, c, d, e] = process.argv.slice(2);
if (a === 'ornament') await ornament(b, c); else await scene(resolve(a), b, resolve(c), Number(d), e);
process.exit(0);
