// flat, material-coded drawing: R = black glaze, G = added red, B = added white, black = bare clay
const V = window.VASE, RR = 880, CIRC = 2 * Math.PI * RR;
V.SHIPS = [1230, 1890]; V.DOLPHINS = [1690, 2350]; V.ORNAMENTS = [420, 3400];
V.band = (id, c) => '<svg class="art" id="flat">' + c + '</svg>';
V.turn = () => {};
V.HALF = 1440;
V.place = function (el, u, y, sx, sy, op, rot) {
  const x = this.wrap(u);
  if (Math.abs(x) > V.HALF + 420 || op === 0) { el.style.opacity = 0; return 0; }
  el.style.opacity = op == null ? 1 : op;
  el.setAttribute('transform', 'translate(' + x.toFixed(2) + ' ' + y.toFixed(2) + ')' + (rot ? ' rotate(' + rot.toFixed(3) + ')' : '') + ' scale(' + sx.toFixed(4) + ' ' + sy.toFixed(4) + ')');
  return 1;
};
V.waves = function (phase, y, rot) {
  const p = [];
  for (let u = 520; u <= 2320; u += 10) { const x = this.wrap(u - rot); if (Math.abs(x) > 1440) continue; p.push(x.toFixed(1) + ' ' + (y - 11 * Math.sin(2 * Math.PI * (u - phase) / 80)).toFixed(1)); }
  return p.length > 1 ? 'M' + p.join(' L') : 'M0 0';
};
const clamp = x => Math.max(0, Math.min(1, x));
const kit = { stage: document.getElementById('stage'), clamp01: clamp, seg: (t, a, b) => clamp((t - a) / (b - a)), lerp: (a, b, p) => a + (b - a) * p, eo: p => 1 - (1 - p) ** 3, ei: p => p ** 3,
  eio: p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2, eob: (p, s = 1.4) => 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2,
  h: s => { const d = document.createElement('div'); d.innerHTML = s; return d.firstElementChild; } };
const CAPS = [[0, 'Дуул, охин тэнгэр минь, Ахиллэсийн уур хилэнг…', 3.6, 5.45], [6, 'Мянган хөлөг Трой руу хөвөв', .9, 4.7], [11.5, 'Арван жилийн бүслэлт', .9, 4.6], [17, 'Алдар нэр мөнхөд үлдэнэ', .6, 4.2],
  [22, 'Хоёр баатар. Нэг хувь тавилан.', .6, 5.0], [28, 'Ахиллэсийн өшөө авалт', .8, 5.0], [34, 'Эцгийн гуйлт', .9, 4.1]];

let svg, FR, capEls;
const CSS3 = '.g{fill:#f00;stroke:#000;stroke-width:2.5;paint-order:stroke;stroke-linejoin:round}.gn{fill:#f00}.r{fill:#0f0;stroke:#000;stroke-width:2.5;paint-order:stroke;stroke-linejoin:round}.rn{fill:#0f0}.w{fill:#00f;stroke:#f00;stroke-width:1.3;paint-order:stroke;stroke-linejoin:round}.wn{fill:#00f}.i{fill:none;stroke:#000;stroke-linecap:round;stroke-linejoin:round}.ic{fill:#000}.gl{fill:none;stroke:#f00;stroke-linecap:round;stroke-linejoin:round}.gd{fill:#f00}.rl{fill:none;stroke:#0f0;stroke-linejoin:round}.rd{fill:#0f0}.wl{fill:none;stroke:#00f;stroke-linecap:round;stroke-linejoin:round}.wd{fill:#00f}.cs{fill:none;stroke:#000}';
document.head.insertAdjacentHTML('beforeend', '<style>' + CSS3 + '</style>');
const GND = 703.4, SEG = kit.seg, EIO = kit.eio, EO = kit.eo, LP = kit.lerp;
// Troy: ashlar courses, gate, two towers
const STONES = (() => { const o = []; let sd = 11; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const row = (k, x0, x1) => { const y = 700 - (k + 1) * 40 + 2; let x = x0 - rnd() * 50; while (x < x1) { const w = 58 + rnd() * 62, a = Math.max(x + 1.5, x0), b = Math.min(x + w - 1.5, x1); if (b - a > 10) o.push([(a + b) / 2 - 1000, y, b - a, 37, 12 + k * .28 + (a - 560) / 880 * .15]); x += w; } };
  for (let k = 0; k < 5; k++) row(k, 560, 1440); for (let k = 5; k < 8; k++) { row(k, 560, 730); row(k, 1270, 1440); }
  for (let x = 750; x < 1260; x += 60) o.push([x + 15 - 1000, 478, 32, 25, 13.4 + (x - 560) / 880 * .15]);
  for (const x0 of [560, 1270]) for (let x = x0 + 4; x < x0 + 168; x += 44) o.push([x + 14 - 1000, 360, 28, 22, 14.24 + (x - 560) / 880 * .15]); return o; })();
window.setupDyn = function () {
  document.getElementById('stage').innerHTML = '<svg class="art" id="flat"><defs><clipPath id="wallc"><rect x="-600" y="290" width="1200" height="212"/></clipPath><clipPath id="seac"><rect x="-3000" y="290" width="6000" height="408"/></clipPath></defs><g id="fr"></g><g id="caps"></g></svg>';
  svg = document.getElementById('flat'); FR = document.getElementById('fr');
  document.getElementById('caps').innerHTML = CAPS.map((c, i) => '<g class="cp" style="opacity:0"><defs><linearGradient id="cg' + i + '" gradientUnits="userSpaceOnUse" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="cm' + i + '" maskUnits="userSpaceOnUse" x="-700" y="780" width="1400" height="120"><rect x="-700" y="780" width="1400" height="120" fill="url(#cg' + i + ')"/></mask></defs><text mask="url(#cm' + i + ')" x="0" y="849" text-anchor="middle" style="font-family:Forum;font-size:46px;letter-spacing:.045em;fill:#f00;stroke:#f00;stroke-width:.7">' + c[1] + '</text></g>').join('');
  capEls = [...document.querySelectorAll('.cp')].map(g => ({ g, gr: g.querySelector('linearGradient'), w: g.querySelector('text').getBBox().width / 2 + 10 }));
};
const label = (t, v = 1, size = 27) => '<text class="gd" transform="rotate(' + (v ? 90 : 0) + ')" text-anchor="middle" dy="9" style="font-family:Forum;font-size:' + (size + 3) + 'px;letter-spacing:.14em;stroke:#f00;stroke-width:1.15">' + t + '</text>';
window.compose = function (T, half) { // everything on the picture frieze at time T
  const rot = V.rot(T); let s = '';
  const put = (u, y, sx, sy, op, fn, w = 330, flip = 0) => { if (op <= 0) return; const x = V.wrap(u - rot); if (Math.abs(x) > half + w) return; s += '<g transform="translate(' + x.toFixed(2) + ' ' + y.toFixed(2) + ') scale(' + (sx * (flip ? -1 : 1)).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + fn() + '</g>'; };
  const op1 = 1 - SEG(T, 6.4, 6.8), men = T < 7 ? op1 : SEG(T, 15.9, 16.3) * (1 - SEG(T, 21.4, 21.9)), sea = 1 - SEG(T, 11.15, 11.65), wall = 1 - SEG(T, 16.0, 16.5);
  // the Muse sings before Achilles
  put(-205, GND, 1.1, 1.1, op1, () => SC.muse(T)); put(48, GND, 1.1, 1.1, op1, () => SC.achStand(T)); put(212, 470, 1, 1, op1, () => label('АХИЛЛЭС'));
  put(418, GND, 1.25, 1.25, op1, () => V.ornament(), 140); put(-470, GND, 1.25, 1.25, op1, () => V.ornament(), 140);
  [-700, -904, -1108].forEach((u, i) => put(u, GND, 1.06, 1.06, op1, () => SC.soldier(i + 2, T, 0, 0)));
  // ships at sea
  if (sea > 0) {
    const at = (u, y, k, fn, w, f) => put(u, y, k, k, sea, fn, w, f);
    s += '<g clip-path="url(#seac)">'; [[870, 0, .85], [1565, 1.15, .92], [2290, .5, .85]].forEach(([u, o, k]) => { const p = ((T + o) % 2.6) / 2.6, a = Math.atan2(130 * Math.PI * Math.cos(Math.PI * p), 170) / Math.PI * 180; if (Math.sin(Math.PI * p) > .06) at(u - 20 * T + 85 - 170 * p, 712 - Math.sin(Math.PI * p) * 122, k, () => '<g transform="rotate(' + a.toFixed(1) + ')">' + SC.dolphin() + '</g>'); }); 
    [1215, 1905].forEach((u, i) => { const a = T * Math.PI * 2 / 2.4 + i * 1.7; at(u - 20 * T, 640 + Math.sin(a) * 5, 1.17, () => '<g transform="rotate(' + (Math.sin(a + .9) * 1.4).toFixed(2) + ')">' + SC.ship(T, i) + '</g>', 420); }); s += '</g>';
    const wv = V.waves; for (const [y, o, w] of [[672, 0, 5], [690, 27, 4], [706, 55, 3]]) { const d = V.waves(-34 * T + o, y, rot); s += '<path d="' + d + '" style="fill:none;stroke:#000;stroke-width:' + (w + 5) + ';opacity:' + sea + '"/><path d="' + d + '" style="fill:none;stroke:#f00;stroke-width:' + w + ';stroke-linecap:round;opacity:' + sea + '"/>'; }
    [[1560, 352, .8, 0], [1640, 392, .66, 1.3], [1476, 404, .6, 2.5], [2310, 360, .74, .6], [760, 380, .7, 3.2]].forEach(([u, y, k, o]) => at(u - 34 * T + 60, y + Math.sin(T * 1.7 + o) * 7, k, () => SC.bird(T * 7.5 + o * 2), 90, 1));
  }
  // Troy
  if (wall > 0 && T > 11) {
    const X = V.wrap(V.WC - rot); if (Math.abs(X) < half + 520) {
      s += '<g transform="translate(' + X.toFixed(2) + ' 0)" opacity="' + wall + '">';
      const rise = i => EO(SEG(T, 14.15 + i * .14, 14.75 + i * .14));
      s += '<g clip-path="url(#wallc)">' + (T < 14.1 ? [] : [-196, -92, 14, 120, 224]).map((x, i) => '<g transform="translate(' + x + ' ' + (612 - 138 * rise(i)).toFixed(1) + ') scale(.64)">' + SC.defender(i, T) + '</g>').join('') + '</g>';
      for (const [c, y, w, h, t] of STONES) { const p = SEG(T, t, t + .35); if (p > 0) s += '<rect class="gn" x="' + (c - w / 2).toFixed(1) + '" y="' + (y + LP(-16, 0, kit.eob(p, 1.7))).toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h + '" rx="2" opacity="' + Math.min(1, p * 4).toFixed(2) + '"/>'; }
      const gt = EO(SEG(T, 12.7, 13.2)); if (gt > 0) s += '<g opacity="' + gt + '">' + '<path d="M-62 704 V612 Q0 548 62 612 V704 Z" style="fill:#000"/><path class="rn" d="M-54 703 V615 Q0 558 54 615 V703 Z"/>' + FG.inc('M0 588 V702 M-54 632 H54 M-54 668 H54', 2.4) + [-42, -28, -14, 14, 28, 42].map(x => FG.dot(x, 624, 2.6, 'wd') + FG.dot(x, 660, 2.6, 'wd') + FG.dot(x, 694, 2.6, 'wd')).join('') + '</g>';
      [-355, 355].forEach((x, i) => { const k = kit.eob(SEG(T, 14.5 + i * .15, 15 + i * .15), 1.6), a = T * 7 + i * 1.3; if (k > 0) s += '<g transform="translate(' + x + ' 361) scale(' + (k * .92 * (1 - .06 * Math.sin(a + .5))).toFixed(3) + ' ' + (k * .82 * (1 + .14 * Math.sin(a))).toFixed(3) + ')"><path class="rn" d="' + V.FLAME + '"/><path d="M-7 -4 Q-10 -18 0 -30 Q8 -18 7 -4 Z" style="fill:#000"/></g>'; });
      const e = SEG(T, 12.2, 17); if (e < 1) s += '<g transform="translate(' + LP(640, -760, e).toFixed(1) + ' ' + (398 - 26 * Math.sin(e * 5)).toFixed(1) + ') scale(-1.12 1.12) rotate(-6)" opacity="' + (1 - EO(SEG(T, 14.05, 14.4))).toFixed(2) + '">' + SC.bird(T * 6.2, 1, 1) + '</g>';
      s += '</g>';
    }
  }
  // the army marches
  { const m = SEG(T, 17.3, 17.7) * (1 - SEG(T, 21.6, 21.9)), mv = 148 * Math.max(0, Math.min(T, 21.9) - 17.45); [-772, -554, -336, -118, 100, 318].forEach((d, i) => put(3900 + d + mv, GND, 1.07, 1.07, men, () => SC.soldier(i, T, m, (T - .25) % 1 + (i % 2 ? .02 : 0)))); }
  // Achilles and Hector between Athena and Apollo
  const dv = SEG(T, 21.7, 21.95) * (1 - SEG(T, 28.0, 28.4)), DC = V.DC; if (dv > 0) {
    const D = SC.duel(T), out = 560 * (1 - D.wk), k = D.t < 2.65 ? 0 : 1 - EO(SEG(D.t, 2.65, 3)), io = SEG(D.t, 2.15, 2.6) * dv;
    put(DC - 462, GND, 1.08, 1.08, dv, () => SC.athena(T)); put(DC + 478, GND, 1.08, 1.08, dv, () => SC.apollo(T));
    put(DC + 118 + out + 14 * k + 10 * D.kn, GND, 1.12, 1.12, dv, () => D.H, 330, 1); put(DC - 118 - out + 12 * D.hit, GND, 1.12, 1.12, dv, () => D.A);
    put(DC - 278, 404, 1, 1, io, () => label('АХИЛЛЭС', 1, 25)); put(DC + 330, 420, 1, 1, io, () => label('ХЭКТОР', 1, 25));
    const b = SEG(D.t, 2.65, 3.05); if (D.t > 2.65 && b < 1) put(DC + 42, 478, 1, 1, (1 - b) * dv, () => { let q = ''; for (let i = 0; i < 9; i++) { const a = (i * 24 - 186) * Math.PI / 180, r = 40 + 40 * EO(b) + (i % 2) * 9; q += 'M' + (Math.cos(a) * r).toFixed(1) + ' ' + (Math.sin(a) * r).toFixed(1) + 'L' + (Math.cos(a) * (r + 17 * (1 - b))).toFixed(1) + ' ' + (Math.sin(a) * (r + 17 * (1 - b))).toFixed(1); } return FG.inc(q, 3, 'gl'); });
  }
  // the chariot, dragging Hector
  const co = SEG(T, 27.1, 27.5); if (co > 0) { const cu = 6850 + Math.max(0, Math.min(780, rot - 6880)), m = SEG(T, 27.4, 28) * (1 - SEG(T, 32.8, 33.4)); put(cu, GND, 1.06, 1.06, co, () => SC.chariot(T, m, (cu - 6850) / 53 * 57.3), 640); put(cu - 420, 552, 1, 1, co, () => label('ХЭКТОР', 0, 25), 640); put(cu - 290, 346, 1, 1, co, () => label('АХИЛЛЭС', 0, 25), 640); const bx = SEG(T, 28, 33.4); put(cu + 120 + 150 * bx, 366 + 12 * Math.sin(T * 1.6), 1.02, 1.02, co, () => SC.bird(T * 6.4, 1), 640); }
  // Priam and Achilles
  const ca = SEG(T, 33.4, 33.8); if (ca > 0) { const PC = V.PC, pw = EIO(SEG(T, 34.6, 37.4)), ii = SEG(T, 35, 35.6) * ca;
    put(PC + 112, GND, 1.02, 1.02, ca, () => SC.couch(T), 300); put(PC - 470 + 260 * pw, GND, 1.1, 1.1, ca, () => SC.priamF(T)); put(PC - 672, GND, 1.04, 1.04, ca, () => SC.servant(T));
    put(PC - 470 + 260 * pw - 92, 520, 1, 1, ii, () => label('ПРИАМ', 1, 25)); put(PC + 372, 480, 1, 1, ii, () => label('АХИЛЛЭС', 1, 25));
    put(PC + 560, GND, 1.25, 1.25, ca, () => V.ornament(), 140); [790, 1020, 1250].forEach((d, i) => put(PC + d, GND, 1.06, 1.06, ca, () => SC.soldier(i, T, 0, 0), 330, 1)); }
  return s;
};
window.dyn = function (T, half) {
  svg.setAttribute('viewBox', (-half) + ' 296 ' + 2 * half + ' 584'); svg.setAttribute('preserveAspectRatio', 'none');
  FR.innerHTML = window.compose(T, half);
  capEls.forEach((c, i) => { const t = T - CAPS[i][0], a = CAPS[i][2], b = CAPS[i][3], p = clamp((t - a) / 1.0), q = kit.eio(clamp((t - b) / .5)); c.g.style.opacity = t < a ? 0 : 1 - q; const x = -c.w - 120 + (2 * c.w + 120) * p; c.gr.setAttribute('x1', x); c.gr.setAttribute('x2', x + 120); });
  return V.rot(T);
};
// ---------------- fixed decoration -----------------
window.setupStatic = async function (prof, H0) {
  const yv = y => { let k = 0; while (prof.y[k] < y || prof.v[k] < -1330) k++; return prof.v[k]; };
  const rv = v => { let k = 0; while (k < prof.v.length - 1 && prof.v[k] < v) k++; return prof.r[k]; };
  let s = '';
  const band = (a, b, c) => s += '<rect class="' + c + '" x="-10" y="' + a + '" width="' + (CIRC + 20) + '" height="' + (b - a) + '"/>';
  const rep = (n, f) => { for (let i = 0; i < n; i++) s += '<g transform="translate(' + ((i + .5) * CIRC / n).toFixed(2) + ' 0)">' + f(i, CIRC / n) + '</g>'; };
  // lip, neck ring, foot
  band(-1420, yv(-944), 'glaze'); band(yv(-944) + 2, yv(-944) + 9, 'red');
  // neck: double palmette and lotus chain
  const n0 = yv(-930) + 16, n1 = yv(-498) - 26, nm = (n0 + n1) / 2, kN = 880 / 302;
  band(n0 - 6, n0 - 3, 'glaze'); band(n1 + 3, n1 + 6, 'glaze'); band(n1 + 12, n1 + 18, 'red');
  const petal = (len, w) => 'M0 0 C' + (-w) + ' ' + (-len * .45) + ' ' + (-w * .9) + ' ' + (-len) + ' 0 ' + (-len) + ' C' + (w * .9) + ' ' + (-len) + ' ' + w + ' ' + (-len * .45) + ' 0 0 Z';
  const hh = (n1 - n0) / 2;
  rep(14, (i, w) => {
    let g = '';
    const one = flip => {
      let q = '<g transform="translate(0 ' + nm + ') scale(' + kN + ' ' + flip + ')">';
      for (let j = -4; j <= 4; j++) { const L = 116 - Math.abs(j) * 17; q += '<g transform="translate(0 -34) rotate(' + j * 17 + ')"><path class="glaze" transform="translate(0 -14)" d="' + petal(L, 8.4) + '"/></g>'; }
      q += '<path class="red" d="M-17 -34 A17 17 0 0 1 17 -34 L10 -26 H-10 Z"/>';
      q += '<path class="glaze-line" stroke-width="3.4" d="M-58 ' + (-hh + 12) + ' C-60 -110 -52 -46 -20 -18 M58 ' + (-hh + 12) + ' C60 -110 52 -46 20 -18"/>';
      return q + '</g>';
    };
    g = one(1) + one(-1);
    // lotus between
    const lot = f => '<g transform="translate(' + w / 2 + ' ' + nm + ') scale(' + kN + ' ' + f + ')"><path class="glaze" d="M0 -30 C-9 -70 -9 -120 0 -' + (hh - 20) + ' C9 -120 9 -70 0 -30 Z M-6 -34 C-22 -80 -24 -130 -21 -' + (hh - 14) + ' C-13 -130 -9 -90 -4 -50 Z M6 -34 C22 -80 24 -130 21 -' + (hh - 14) + ' C13 -130 9 -90 4 -50 Z"/><path class="red" d="M-9 -30 Q0 -44 9 -30 Z"/></g>';
    return g + lot(1) + lot(-1);
  });
  // chain of links through the middle
  rep(28, (i, w) => '<g transform="translate(0 ' + nm + ') scale(' + kN + ' 1)"><ellipse class="glaze-line" stroke-width="3.6" rx="' + (w / kN * .56) + '" ry="13"/><circle class="red" r="6.5"/></g>');
  // ring at the base of the neck
  band(yv(-498) - 2, yv(-470) + 4, 'glaze');
  // tongues on the shoulder
  const t0 = yv(-470) + 14, t1 = t0 + 74; rep(64, (i, w) => '<path class="' + (i % 2 ? 'red' : 'glaze') + '" d="M' + (-w * .36) + ' ' + t0 + ' H' + w * .36 + ' V' + (t1 - 22) + ' Q' + w * .36 + ' ' + t1 + ' 0 ' + t1 + ' Q' + (-w * .36) + ' ' + t1 + ' ' + (-w * .36) + ' ' + (t1 - 22) + ' Z"/>');
  band(t0 - 5, t0 - 1, 'glaze'); band(t1 + 6, t1 + 10, 'glaze');
  // shoulder: two panels between the handles, and spirals beneath each handle
  const A = window.HANDLE_U, half = CIRC / 2;
  const at = (u, v, k, inner, f) => { for (const o of [-CIRC, 0, CIRC]) s += '<g transform="translate(' + (((u % CIRC) + CIRC) % CIRC + o).toFixed(1) + ' ' + v + ') scale(' + (k * 880 / rv(v) * (f || 1)).toFixed(4) + ' ' + k + ')">' + inner + '</g>'; };
  const spiral = (R0, turns, dir) => { let d = ''; for (let i = 0; i <= turns * 40; i++) { const a = i / 40 * 2 * Math.PI, r = 8 + (R0 - 8) * i / (turns * 40); d += (i ? 'L' : 'M') + (Math.cos(a) * r * dir).toFixed(1) + ' ' + (Math.sin(a) * r).toFixed(1); } return '<path class="glaze-line" stroke-width="9" stroke-linecap="round" d="' + d + '"/><circle class="glaze" r="11"/>'; };
  const ros = () => { let q = '<circle class="red" r="6"/>'; for (let i = 0; i < 8; i++) q += '<circle class="glaze" cx="' + (Math.cos(i * Math.PI / 4) * 17).toFixed(1) + '" cy="' + (Math.sin(i * Math.PI / 4) * 17).toFixed(1) + '" r="5.5"/>'; return q; };
  for (const h of [0, 1]) {
    const hu = A + h * half, c = hu + half / 2;
    for (const d of [-1, 1]) at(hu + d * 262, 10, 1, spiral(178, 5, -d));
    at(c, 196, 2.35, V.ornament(), .74);
    for (const d of [-1, 1]) {
      const rider = SC.rider(d > 0 ? 'star' : 'bull');
      at(c + d * 590, 196, 1.4, rider, -d);
      at(c + d * 300, -300, 1.2, ros()); at(c + d * 880, -330, 1.2, ros()); at(c + d * 850, -160, 1, ros()); at(c + d * 540, 120, 1, ros()); at(c + d * 1130, -330, 1.2, ros());
    }
  }
  band(204, 208, 'glaze'); band(214, 222, 'red'); band(228, 231, 'glaze');
  // tongue band, ground line and meander of the picture frieze
  band(252, 256, 'glaze'); rep(138, (i, w) => '<path class="' + (i % 2 ? 'red' : 'glaze') + '" d="M-14 260 H14 V280 Q14 296 0 296 Q-14 296 -14 280 Z"/>'); band(302, 306, 'glaze');
  band(704, 707, 'glaze'); band(714, 720, 'glaze');
  rep(138, () => '<g transform="translate(0 744)">' + V.TILE.replace('stroke-width="5"', 'stroke-width="5.2"') + '</g>'); band(768, 773, 'glaze'); band(779, 781, 'glaze');
  // lotus-bud chain with interlaced arcs
  const b0 = 906, b1 = 1010; band(b0 - 14, b0 - 11, 'glaze'); band(b0 - 6, b0 - 2, 'glaze'); band(b1 + 4, b1 + 8, 'glaze'); band(b1 + 14, b1 + 17, 'glaze');
  rep(84, (i, w) => '<path class="glaze-line" stroke-width="3" d="M' + (-w) + ' ' + (b0 + 50) + ' C' + (-w) + ' ' + (b0 + 4) + ' ' + w + ' ' + (b0 + 4) + ' ' + w + ' ' + (b0 + 50) + '"/><path class="glaze" d="M0 ' + (b0 + 40) + ' C13 ' + (b0 + 58) + ' 15 ' + (b0 + 84) + ' 0 ' + (b1 - 3) + ' C-15 ' + (b0 + 84) + ' -13 ' + (b0 + 58) + ' 0 ' + (b0 + 40) + ' Z"/><path class="clay-line" stroke-width="2" d="M0 ' + (b0 + 54) + ' V' + (b1 - 16) + '"/><circle class="red" cx="' + w / 2 + '" cy="' + (b1 - 16) + '" r="6.5"/>');
  // dolphins over a running wave
  const dv = 1112; rep(22, (i, w) => '<g transform="translate(0 ' + (dv + (i % 2 ? 9 : -7)) + ') scale(' + (-1.18 * 880 / rv(dv)) + ' 1.18) rotate(' + (i % 2 ? 9 : -9) + ')">' + SC.dolphin() + '</g>');
  let wv = ''; const nw = 60; for (let i = 0; i < nw; i++) { const x = i * CIRC / nw, w = CIRC / nw; wv += '<path class="glaze" d="M' + x + ' 1206 C' + (x + w * .25) + ' 1206 ' + (x + w * .3) + ' 1168 ' + (x + w * .66) + ' 1168 C' + (x + w * .98) + ' 1168 ' + (x + w * .98) + ' 1192 ' + (x + w * .72) + ' 1190 C' + (x + w * .82) + ' 1184 ' + (x + w * .72) + ' 1178 ' + (x + w * .62) + ' 1183 C' + (x + w * .5) + ' 1192 ' + (x + w * .72) + ' 1206 ' + (x + w) + ' 1206 Z"/>'; }
  s += wv; band(1204, 1212, 'glaze'); band(1220, 1228, 'red'); band(1236, 1240, 'glaze');
  // meander, small
  rep(110, (i, w) => '<g transform="translate(0 1270) scale(' + w / 40 + ' 1.05)">' + V.TILE + '</g>'); band(1297, 1301, 'glaze'); band(1307, 1309, 'glaze');
  // rays
  const r1 = yv(1590) - 6; rep(34, (i, w) => '<path class="glaze" d="M' + (-w * .43) + ' ' + r1 + ' C' + (-w * .32) + ' ' + (r1 - 180) + ' -9 1420 0 1330 C9 1420 ' + w * .32 + ' ' + (r1 - 180) + ' ' + w * .43 + ' ' + r1 + ' Z"/>');
  band(r1 - 4, yv(1590) + 2, 'glaze'); band(yv(1590) + 2, yv(1634) - 6, 'red'); band(yv(1634) - 6, 2100, 'glaze');
  document.getElementById('stage').innerHTML = '<svg class="art" id="flat">' + s + '</svg>';
};
window.stat = function (x, y, w, h) { const g = document.getElementById('flat'); g.setAttribute('viewBox', x + ' ' + y + ' ' + w + ' ' + h); g.setAttribute('preserveAspectRatio', 'none'); };
