// The fixed ornament of the 3D vase: neck, shoulder, the bands under the pictures, foot. From the user's own intro film (Iliad intro source: art.js).
// Drawn flat and coded by material: red = black glaze, green = added red, blue = added white, black = bare clay.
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
  for (let u = 540; u <= 2300; u += 10) { const x = this.wrap(u - rot); if (Math.abs(x) > 1440) continue; p.push(x.toFixed(1) + ' ' + (y - 11 * Math.sin(2 * Math.PI * (u - phase) / 80)).toFixed(1)); }
  return p.length > 1 ? 'M' + p.join(' L') : 'M0 0';
};
const clamp = x => Math.max(0, Math.min(1, x));
const kit = { stage: document.getElementById('stage'), clamp01: clamp, seg: (t, a, b) => clamp((t - a) / (b - a)), lerp: (a, b, p) => a + (b - a) * p, eo: p => 1 - (1 - p) ** 3, ei: p => p ** 3,
  eio: p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2, eob: (p, s = 1.4) => 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2,
  h: s => { const d = document.createElement('div'); d.innerHTML = s; return d.firstElementChild; } };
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
      const rider = '<g transform="translate(-20 -90) scale(.8)">' + V.warrior('', 'up', d > 0 ? 'star' : 'dots', false, { crest: 'tail', cloak: true, tunic: 'dots' }) + '</g>' + V.horse('');
      at(c + d * 590, 196, 1.4, rider, -d);
      at(c + d * 300, -300, 1.2, ros()); at(c + d * 880, -330, 1.2, ros()); at(c + d * 850, -160, 1, ros()); at(c + d * 540, 120, 1, ros()); at(c + d * 1130, -330, 1.2, ros());
    }
  }
  band(204, 208, 'glaze'); band(214, 222, 'red'); band(228, 231, 'glaze');
  // tongue band, ground line and meander of the picture frieze
  // lotus-bud chain with interlaced arcs
  const b0 = 906, b1 = 1010; band(b0 - 14, b0 - 11, 'glaze'); band(b0 - 6, b0 - 2, 'glaze'); band(b1 + 4, b1 + 8, 'glaze'); band(b1 + 14, b1 + 17, 'glaze');
  rep(84, (i, w) => '<path class="glaze-line" stroke-width="3" d="M' + (-w) + ' ' + (b0 + 50) + ' C' + (-w) + ' ' + (b0 + 4) + ' ' + w + ' ' + (b0 + 4) + ' ' + w + ' ' + (b0 + 50) + '"/><path class="glaze" d="M0 ' + (b0 + 40) + ' C13 ' + (b0 + 58) + ' 15 ' + (b0 + 84) + ' 0 ' + (b1 - 3) + ' C-15 ' + (b0 + 84) + ' -13 ' + (b0 + 58) + ' 0 ' + (b0 + 40) + ' Z"/><path class="clay-line" stroke-width="2" d="M0 ' + (b0 + 54) + ' V' + (b1 - 16) + '"/><circle class="red" cx="' + w / 2 + '" cy="' + (b1 - 16) + '" r="6.5"/>');
  // dolphins over a running wave
  const dv = 1112; rep(22, (i, w) => '<g transform="translate(0 ' + (dv + (i % 2 ? 9 : -7)) + ') scale(' + (-1.42 * 880 / rv(dv)) + ' 1.42) rotate(' + (i % 2 ? 9 : -9) + ')">' + V.dolphin() + '</g>');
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
