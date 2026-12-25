// The parts of the black-figure kit (bookish/the-iliad/motion) that the rough boards use, for a machine that hasn't got it: so that boards can be
// drawn and looked at with nothing but this repository. Laid over vase3d/ornament_kit.js, which has the vase, the ships and the horses.
// Close to the real kit, not equal to it. Finished scenes take the real one, as in Episode 1.
window.kit = (() => {
  const clamp01 = (x) => Math.max(0, Math.min(1, x)), scenes = {};
  const K = {
    scenes, clamp01, seg: (t, a, b) => clamp01((t - a) / (b - a)), lerp: (a, b, p) => a + (b - a) * p, eo: (p) => 1 - (1 - p) ** 3, ei: (p) => p ** 3,
    eio: (p) => (p < 0.5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2), h: (s) => { const d = document.createElement('div'); d.innerHTML = s; return d.firstElementChild; },
    scene(id, o) { scenes[id] = o; }, get stage() { return document.getElementById('stage'); },
    open(id) { K.now = scenes[id]; K.now.init(K); }, seek(t) { K.now.render(t); },
  };
  return K;
})();
{
  const V = window.VASE, setT = (el, s) => el && el.setAttribute('transform', s);
  V.inscrW = (word, middle) => '<text class="inscr" text-anchor="' + (middle ? 'middle' : 'start') + '" style="font-size:34px">' + word + '</text>';
  V.sea = (phase, y, rot, u0, u1) => {
    const p = [];
    for (let u = u0; u <= u1; u += 12) { const th = (u - rot) / V.R; if (Math.abs(th) > 1.5) continue; p.push((V.CX + V.R * Math.sin(th)).toFixed(1) + ' ' + V.cy(y - 9 * Math.sin(2 * Math.PI * (u - phase) / 80), Math.cos(th)).toFixed(1)); }
    return p.length > 1 ? 'M' + p.join(' L') : 'M0 0';
  };
  V.flame = (c) => '<g class="' + c + '"><path class="red" d="' + V.FLAME + '"/></g>';
  V.cloud = () => '<path class="white" d="M-120 0 C-150 -4 -150 -40 -116 -42 C-112 -74 -60 -82 -44 -58 C-26 -88 34 -84 40 -54 C70 -74 112 -56 104 -28 C132 -26 134 -2 110 0 Z"/>';
  V.seated = () => '<path class="glaze" d="M-30 -96 H34 V-84 H30 L34 0 H22 L18 -84 H-18 L-22 0 H-34 L-28 -84 H-30 Z M-34 -96 L-46 -196 H-36 L-24 -96 Z"/><path class="glaze" d="M-30 -190"/>';
  V.bareable = (k, em, o) => V.warrior('', 'up', em, false, o);
  V.stride = () => 0;                                                  // (cast.js lays its own over it)
  // a book's world: the vase, its figures (each { k, u, svg }), the palmettes between the pictures, two lines of a card and a dark veil for the night
  V.bookWorld = (K, id, { figs }) => {
    const list = figs(), orn = [0, 1].map((i) => '<g class="' + id + '-o' + i + '" style="opacity:0">' + V.ornament() + '</g>').join('');
    K.stage.append(K.h('<div class="ground">' + V.band(id, orn + list.map((f) => '<g data-k="' + f.k + '"' + (f.raw ? '' : ' style="opacity:0"') + '>' + f.svg + '</g>').join(''), true) + '</div>'));
    const gradeEl = K.h('<div style="position:absolute;inset:0;background:#0d1220;mix-blend-mode:multiply;opacity:0"></div>'); K.stage.append(gradeEl);
    const cap = (top, cls) => { const e = V.caption(K, cls, '', top); e.style.cssText = 'color:#17110E;-webkit-text-stroke:9px #E9D2A0;paint-order:stroke fill;opacity:0'; return e; }, qa = (s) => [...K.stage.querySelectorAll(s)], el = Object.fromEntries(qa('[data-k]').map((e) => [e.dataset.k, e]));
    return { band: K.stage.querySelector('.' + id + '-band'), figs: list.filter((f) => !f.raw), el, orn: [0, 1].map((i) => K.stage.querySelector('.' + id + '-o' + i)), gradeEl, label: cap(862, 'cap'), line: cap(944, 'cap-small'),
      b: qa('.' + id + '-rowb > g'), g: qa('.' + id + '-rowg > g'), grains: qa('pattern'), rot: 0 };
  };
  V.capRender = (K, el, t, a, b) => { el.style.opacity = K.seg(t, a, a + 0.5) * (1 - K.seg(t, b, b + 0.4)); };
  window.walkLegs = (W, el, go, f) => { const l = [el.querySelector('.wl-a'), el.querySelector('.wl-b')]; return l[0] ? W.stride(l, 1 + go * (Math.cos(f) - 1)) : -4 * go * Math.abs(Math.sin(f / 2)); };
  window.kneelTo = (el, p) => {
    const up = el.querySelector('.w-up'), l = el.querySelector('.w-legs'), k = el.querySelector('.w-kneel'); if (!k) return;
    setT(up, 'translate(0 ' + (44 * p).toFixed(2) + ')'); l.style.opacity = p < 0.35 ? 1 : 0; k.style.opacity = p < 0.35 ? 0 : 1;
  };
}
