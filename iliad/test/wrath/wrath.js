// Episode 1, scene 2, "The wrath", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js), the people
// of iliad/ep1 (people.js, people_fine.js, cast.js) and their moving bodies (bodies.js), and timed by its narration (window.CUES, from
// iliad/ep1/voice.mjs 2).
//
//   It begins with the last picture of scene 1: bare clay. The men walk in and fall as they arrive; Greeks come from the left, Trojans from the right.
//   Their souls, white and small, go down through the ground and the meander (1.3). The dogs, the birds; over all of it the eagle of Zeus.
//   The title is painted on a black field of the vase, and the vase turns past it.
//   What is only spoken of is scratched: the wives at home. Paris walks out of Troy to the right, to the house of Menelaus, and takes Helen back to the left.
//   The kings' ships pass; the last one is that of Achilles. At the end he walks in where the first man walked in.
//   u 0 the dead   TI the title   BE the beach   GATE the gate of Troy   MH the house of Menelaus   AG Agamemnon   FL(i) the ships   AC Achilles
const { seg, eo, eio, lerp } = kit;
// The line about Helen is 2.475 s longer than the one it replaced (2026-12-24). The picture of Troy is timed by the real clock (`now`); from Paris on
// all times below are still written as they were before, and later() takes the real clock back to them. In wrath_sound.py it is the same MORE.
// When another reading is heard (iliad/ep1/when.js) there is one clock, the real one: AT(t) is where a time written here is on it, NOW(t) where a time of the film is.
const V = window.VASE, CUES = window.CUES, OTHER = !!window.WHEN, MORE = 2.475, END = OTHER ? NOW(CUES.at(-1).end) : CUES.at(-1).end - MORE, OFF = 50.3, later = (now) => (OTHER ? now : now < OFF + MORE ? Math.min(now, OFF) : now - MORE);
const AT = (t) => (OTHER ? NOW(t < OFF ? t : t + MORE) : t);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), on = (t, a, b) => t >= a && t < b;

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  wrath: 5.62, pain: 9.35, souls: 11.45, hades: 13.9, left: 15.05, dogs: 17.1, birds: 17.85, zeus: 19.72, hush: 22.3, title: 24.05, beach: 27.2,
  nine: 31.48, home: 37.03, children: 40.15, waiting: 41.19, plain: 42.15, troy: 45.55, woman: 49.72, ships: 51.02, came: 51.48,      // (these four by the real clock, the next ones before MORE)
  paris: 51.0, guest: 52.9, left2: 56.31, took: 57.16, helen: 58.44,
  brother: 60.83, king: 62.73, power: 64.17, all: 65.75, best: 69.9, achilles: 71.25, mother: 73.27, father: 76.24, cut: 78.5, die: 79.02,
};
const OWN = { ...T }; for (const k in T) T[k] = ['troy', 'woman', 'ships', 'came'].includes(k) ? NOW(T[k]) : AT(T[k]);       // (OWN: as they are written, for the camera, whose times go through the reading all together)
T.end = END;
const SPEAR = AT(7.5);                                                 // the Trojan's spear hits the second man

// ---------------------------------------------------------------- who is where
const N0 = 1150, N1 = 2450, TI = 1800, BE = 3500, S = 1.25, TB0 = 5350, GATE = 6050, TB1 = 6750, MH = 7600, AG = 8650, AC = 12040, FL = (i) => AC - 2430 + 440 * i;
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
const put = (u, y, sx, sy, rot, svg, r = 0, op = 1) => { const c = Math.cos(clamp((u - rot) / V.R, -1.5, 1.5)); return '<g transform="translate(' + n1(X(u, rot)) + ' ' + n1(V.cy(y, c)) + ')' + (r ? ' rotate(' + n1(r) + ')' : '') + ' scale(' + (sx * c).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + svg + '</g>'; };

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round', GOLD = '#EBC27A';
// ---- scratched: thin lines that draw themselves
const scratch = (list, w = 2.4) => '<g fill="none" style="stroke:var(--ground)" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round">' + list.map((d) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" d="' + d + '"/>').join('') + '</g>';
const etch = (el, t, a, each = 0.12, dur = 0.5) => el.querySelectorAll('.dr').forEach((e, j) => { const p = go(t, a + each * j, a + each * j + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.004 ? 1 : 0; });
const ghost = (s, small) => '<g filter="url(#s2-' + (small ? 'small' : 'ghost') + ')">' + s + '</g>';        // only the outline of a figure (in a small render a line under one pixel is no line at all: hence two widths)
const GHOST = (id, r) => '<filter id="' + id + '" filterUnits="userSpaceOnUse" x="-220" y="-440" width="440" height="480" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="' + r + '" result="a"/><feMorphology in="SourceAlpha" operator="erode" radius="' + r + '" result="b"/>' +
  '<feComposite in="a" in2="b" operator="out" result="c"/><feFlood flood-color="#17110E"/><feComposite in2="c" operator="in"/></filter>';
const hand2 = (c, a, e, b, w, list, white) => list.map((h) => CAST.arm(c + '-' + h, a, e, b, w, h, white)).join('');
const inHand = (svg, thing) => svg.replace(/(<g class="hand"[^>]*>)/, '$1' + thing);

// ================================================================ the men who fall
// A pose: legs [thigh, knee, foot] of the front and the back one, the lean of the body, the head, the arm of the spear, the arm of the shield, how far he lies (0, 1), how far his hips have moved
const pose = (legs, lean, head, arm, armN, lie = 0, x = 0) => ({ legs, lean, head, arm, armN, lie, x });
const blend = (a, b, p) => ({ legs: a.legs.map((l, i) => mix(l, b.legs[i], p)), lean: lerp(a.lean, b.lean, p), head: lerp(a.head, b.head, p), arm: mix(a.arm, b.arm, p), armN: mix(a.armN, b.armN, p), lie: lerp(a.lie, b.lie, p), x: lerp(a.x, b.x, p) });
const STANDS = pose([[13, 4, 0], [-13, 5, 6]], 1, 0, [32, 95], [22, 78]);
const FALLS = {                                                        // B: thrown on his back; F: down on his face. Struck, on his knee, on the ground (two ways to lie)
  B: [pose([[30, 40, 0], [-24, 54, 30]], -15, -21, [76, 30], [-26, 46], 0, -10), pose([[72, 86, 0], [-14, 78, 52]], -21, -25, [88, 24], [-42, 30], 0, -4), [pose([[116, 63, 0], [90, 4, 0]], -88, -14, [-106, -26], [-94, -4], 1, -34), pose([[93, 5, 0], [117, 66, 0]], -87, 10, [-122, 26], [86, 12], 1, -34)]],
  F: [pose([[34, 52, 0], [-18, 44, 22]], 20, 16, [62, 50], [30, 60], 0, 8), pose([[60, 100, 0], [-30, 80, 52]], 45, 28, [46, 30], [30, 30], 0, 18), [pose([[-85, 8, 56], [-97, 22, 70]], 86, 8, [118, 30], [62, 30], 1, 58), pose([[-96, 34, 70], [-84, 6, 56]], 87, -8, [152, 10], [28, 84], 1, 58)]],
};
const SHUT = line('M10.4 -30 Q17.4 -24.4 25.2 -30.2', 1.7, 'clay-line');
const dead = (svg) => svg.replace('<g class="open">', SHUT + '<g class="open" style="display:none">');
// t: when he is hit; x0: where he is when the scene begins (those who go furthest walk ahead); u: where he is hit; row: 0 in front; dir: the way he walks; by: arrow, spear, or nothing to be seen; shield and spear: flat on the ground, or upright (lean, stick)
const MEN = [
  { who: 'soldier', i: 0, t: OWN.wrath, x0: -1000, u: -86, row: 0, dir: 1, how: 'B', way: 0, slow: 1, stop: 5.05, sh: ['flat', 96], sp: ['flat', 60] },
  { who: 'soldier', i: 1, t: 7.5, x0: -1690, u: -372, row: 0, dir: 1, how: 'B', way: 1, by: 'spear', sh: ['lean', -92], sp: ['stick', 0] },
  { who: 'trojan', i: 1, t: 8.15, x0: 1010, u: 128, row: 0, dir: -1, how: 'B', way: 1, by: 'arrow', slow: 1, stop: 4.9, sh: ['lean', 60], sp: null },
  { who: 'soldier', i: 3, t: 8.95, x0: -1570, u: -214, row: 1, dir: 1, how: 'F', way: 0, by: 'arrow', sh: ['flat', 20], sp: ['flat', 90] },
  { who: 'trojan', i: 3, t: 9.5, x0: 1900, u: 452, row: 0, dir: -1, how: 'F', way: 0, sh: ['flat', 70], sp: ['stick', 0], by: 'arrow' },
  { who: 'soldier', i: 5, t: 9.95, x0: -1430, u: 40, row: 1, dir: 1, how: 'B', way: 0, by: 'arrow', sh: ['lean', 84], sp: ['stick', 0] },
  { who: 'soldier', i: 7, t: 10.45, x0: -2010, u: -470, row: 1, dir: 1, how: 'F', way: 1, sh: ['flat', -40], sp: ['stick', 0], by: 'arrow' },
  { who: 'soldier', i: 6, t: 10.85, x0: -1300, u: 292, row: 1, dir: 1, how: 'B', way: 1, by: 'arrow', sh: ['flat', 80], sp: ['flat', 40] },
  { who: 'trojan', i: 0, t: 11.5, x0: 2230, u: 566, row: 1, dir: -1, how: 'B', way: 0, by: 'arrow', sh: ['lean', 40], sp: ['stick', 0] },
  { who: 'soldier', i: 2, t: 12.1, x0: -1880, u: -96, row: 2, dir: 1, how: 'F', way: 1, by: 'arrow', sh: ['lean', -60], sp: ['stick', 0] },
  { who: 'soldier', i: 4, t: 12.75, x0: -2230, u: -330, row: 2, dir: 1, how: 'B', way: 0, by: 'arrow', sh: ['flat', 90], sp: ['stick', 0] },
  { who: 'trojan', i: 5, t: 13.4, x0: 2420, u: 330, row: 2, dir: -1, how: 'F', way: 1, by: 'arrow', sh: ['flat', 60], sp: ['stick', 0] },
  { who: 'soldier', i: 9, t: 14.5, x0: -2120, u: 118, row: 2, dir: 1, how: 'B', way: 1, by: 'arrow', slow: 1, sh: ['lean', 70], sp: ['stick', 0] },
].map((m) => ({ ...m, z: CAST.tall(m.i) * (1 - 0.03 * m.row), y: 704 - 25 * m.row, v: Math.abs(m.u - m.x0) / (m.stop ? m.stop - 0.35 : m.t) }))
  .map((m) => ({ ...m, t: AT(m.t), ...(m.stop ? { stop: AT(m.stop) } : {}) }));       // (he walks as fast as he did, also when he is hit later)
const SPEED = 152, disc = (m) => (m.who === 'trojan' ? window.PEOPLE.trojanDisc(m.i) : BODY.disc(m.i));
const LANCE = (back = 168, fore = 128) => BODY.kit(FG.spear(0, 0, 0, back, fore));
const ARROW = line('M0 0 H66', 2.6) + fill('M50 0 L58 -7 H72 L66 0 L72 7 H58 Z', 'white', INK), SHAFT = line('M-34 0 H66', 2.6) + ARROW.slice(ARROW.indexOf('<path', 5)) + fill('M-50 0 L-33 -5.4 L-36 0 L-33 5.4 Z');
const hipOf = (p) => lerp(FG.hipY(p.legs[0], p.legs[1]), -22, p.lie);
const onBody = (p, x, y) => { const h = hipOf(p), a = p.lean * RAD; return [x * Math.cos(a) + y * Math.sin(a), h + x * Math.sin(a) - y * Math.cos(a)]; };
const READY = { arm: [-108, -84], spear: [2, 128, 104] };
function rem(m, t) {                                                   // how far he still has to walk, and how much of a walk it is
  if (!m.stop) return [m.v * Math.max(0, m.t - t), 1];
  const r = 0.7, a = m.stop - r; return t < a ? [m.v * (a - t + r / 2), 1] : [m.v * r / 2 * (1 - seg(t, a, m.stop)) ** 2, 1 - go(t, a, m.stop)];
}
function man(m, t, rot, half) {                                       // gives [what lies behind him, he, what lies before him]
  const z = m.z, D = m.dir, tau = t - m.t, at = (x, y, sx, sy, svg, r = 0) => put(m.u + D * x * z, m.y + y * z, sx * D * z, sy * z, rot, svg, r * D);
  if (tau < 0) {
    const [left, w] = rem(m, t), u = m.u - D * left; if (Math.abs(u - rot) > half + 160) return ['', '', ''];
    const o = { d: 9000 - left / z, m: w, t: t + m.i };
    if (m.stop) {                                                       // the two who fight: spears down, and the Trojan is the quicker one
      const p = go(t, m.stop - 0.1, m.stop + 0.45), foe = m.who === 'trojan', wind = foe ? go(t, T.wrath - 0.42, T.wrath - 0.12) - go(t, T.wrath - 0.1, T.wrath + 0.02) : 0, hit = foe ? eo(seg(t, T.wrath - 0.1, T.wrath + 0.03)) : 0, back = foe ? go(t, SPEAR - 1.15, SPEAR - 0.55) : 0, w2 = foe ? go(t, SPEAR - 0.55, SPEAR - 0.26) : 0, thr = foe ? eo(seg(t, SPEAR - 0.25, SPEAR - 0.12)) : 0;
      let a = mix([32, 95], READY.arm, p), sp = mix([-83, 168, 128], READY.spear, p), lean = 1, legs = STANDS.legs;
      a = mix(a, [-128, -62], wind); sp[0] -= 10 * wind; a = mix(a, [-166, -64], hit * (1 - back)); sp[0] += 28 * hit * (1 - back); lean += -9 * wind + 17 * hit * (1 - back); legs = legs.map((l, i) => mix(mix(l, [[26, 34, 0], [-24, 10, 12]][i], wind), [[46, 48, 0], [-34, 5, 26]][i], hit * (1 - back)));
      a = mix(mix(a, [-136, -50], w2), [-196, -46], thr); lean += -11 * w2 + 26 * thr; legs = legs.map((l, i) => mix(l, [[40, 42, 0], [-30, 6, 24]][i], thr));
      Object.assign(o, { arm: a, spear: sp, bare: thr > 0, lean: w > 0.02 ? 1 : lean, legs: w > 0.02 ? undefined : legs });
      if (foe && on(t, T.wrath, SPEAR - 1)) o.lean = lean;
    }
    return ['', put(u, m.y, D * z, z, rot, BODY[m.who](m.i, o)), ''];
  }
  // struck
  const [A, B, C] = FALLS[m.how], end = C[m.way], ph = BODY.phase(9000), from = m.stop ? { ...STANDS, arm: m.who === 'trojan' ? [-196, -46] : READY.arm, lean: m.who === 'trojan' ? 16 : 1, armN: [22, 78] } : pose(FG.walk(ph, 1), 4, 0, [32, 95], [22, 78]);
  const [a, b, c, d] = m.slow ? [0.16, 0.66, 1.0, 1.42] : [0.12, 0.38, 0.38, 0.8];
  let p = blend(from, A, eo(seg(tau, 0, a))); p = blend(p, B, go(tau, a * 0.8, b)); if (tau > b && tau < c) p = { ...p, lean: p.lean + (m.how === 'B' ? -5 : 5) * seg(tau, b, c), head: p.head + 4 * Math.sin((tau - b) * 7) };
  const fall = seg(tau, c, d) ** 1.9; if (tau > c) p = blend(m.slow ? { ...B, lean: B.lean + (m.how === 'B' ? -5 : 5) } : p, end, fall);
  const thud = tau > d ? 5 * Math.exp(-(tau - d) * 7) * Math.abs(Math.sin((tau - d) * 15)) : 0, own = (svg) => put(m.u + D * p.x * z, m.y - thud * z, D * z, z, rot, svg);
  let fig = BODY[m.who](m.i, { m: 0, t: m.t + Math.min(tau, 1.6) * (1 - seg(tau, 1, 1.6)) + m.i, legs: p.legs, hy: hipOf(p), lean: p.lean, head: p.head, arm: p.arm, armN: p.armN, shield: false, bare: true });
  if (tau > d) fig = dead(fig);
  const [bx, by] = onBody(p, 2, 56), front = m.how === 'B', stuck = m.by ? '<g transform="translate(' + n1(bx) + ' ' + n1(by) + ') rotate(' + n1(p.lean + (front ? -14 : -166) + 2.4 * Math.exp(-tau * 6) * Math.sin(tau * 60)) + ')">' + (m.by === 'arrow' ? ARROW : line('M0 0 H190', 5.4)) + '</g>' : '';
  // what he lets go: the shield turns over once and lies down or stands on its rim; the spear falls, or stays with its foot in the ground
  let before = '', behind = '';
  const q = seg(tau, 0.06, 0.6), g = q * q, bo = tau > 0.6 ? Math.exp(-(tau - 0.6) * 6) * Math.abs(Math.sin((tau - 0.6) * 13)) : 0, [kind, sx] = m.sh, flat = kind === 'flat';
  before += at(lerp(32, sx, eo(q)), lerp(-176, flat ? -9 : -51, g) - 12 * bo, lerp(1, flat ? 1 : 0.94, q), lerp(1, flat ? 0.23 : 0.94, g), disc(m), (flat ? 0 : 34) * eo(q));
  if (!flat) { behind += before; before = ''; }
  if (m.sp) { const [k, dx] = m.sp, h = FG.arm([18, FG.hipY(...STANDS.legs) - 75], 32, 95).H, f = seg(tau, 0.02, 0.66) ** 2; behind += k === 'flat' ? at(lerp(h[0], h[0] + dx, f), lerp(h[1], -6, f), 1, 1, LANCE(), lerp(m.stop ? -8 : -83, -2, f)) : at(h[0] + 8 * f, -168 * Math.sin(lerp(83, 68, f) * RAD) + 4, 1, 1, LANCE(), -lerp(83, 68, f) + 3 * Math.exp(-tau * 3) * Math.sin(tau * 22)); }
  return [behind, own(fig + stuck), before];
}
const flights = (t, rot) => {                                          // the arrows in the air, and the spear that the Trojan throws
  let s = ''; for (const m of MEN) if (m.by) { const side = (m.how === 'B' ? 1 : -1) * m.dir, spear = m.by === 'spear', a = spear ? 0.25 : 0.26, p = seg(t, m.t - a, m.t); if (spear && p > 0 && p < 1) s += put(lerp(MEN[2].u - 14, m.u + side * 150, p), lerp(704 - 272, m.y - 166 * m.z, p ** 1.4), -side, 1, rot, LANCE(), -side * lerp(3, 15, p)); else if (p > 0 && p < 1) s += put(lerp(      // (the spear: from his hand on)
m.u + side * 900, m.u + side * 40, p), m.y - 166 * m.z - 40 * (1 - p), -side, 1, rot, SHAFT, side * 5 * (1 - p)); }
  return s;
};

// ---------------------------------------------------------------- the souls: small, white, winged, in their armour still (as on the vases), running in the air
const pale = (svg) => { const to = { glaze: 'white', clay: 'glaze', 'clay-line': 'glaze-line', 'glaze-line': 'white-line', 'white-line': 'glaze-line' }; return svg.replace(/class="([a-z-]+)"/g, (a, k) => 'class="' + (to[k] ?? k) + '"').replace(/stroke:var\(--accent\);stroke-width:2.5/g, 'stroke:var(--ground);stroke-width:4.4').replace(/#C58B36/g, 'var(--second)'); };
const WING = fill('M0 0 C-14 -26 -44 -46 -92 -52 C-80 -42 -78 -36 -80 -30 C-66 -29 -62 -24 -65 -18 C-52 -16 -48 -11 -50 -5 C-34 2 -14 8 0 0 Z', 'white', 'stroke:var(--ground);stroke-width:4;paint-order:stroke;stroke-linejoin:round') + line('M-74 -44 L-14 -6 M-62 -27 L-14 -3 M-47 -11 L-14 0', 2.2);
const SOULS = [[0, 0], [1, 0.42], [3, 0.8], [2, 1.1], [5, 1.35], [6, 1.62], [7, 1.9]].map(([k, a]) => ({ m: MEN[k], a: T.souls + a, svg: pale(BODY.soldier([0, 3, 2, 5, 6, 0, 3][[0, 1, 3, 2, 5, 6, 7].indexOf(k)], { m: 0, t: 0, legs: [[78, 96, 0], [-22, 88, 40]], hy: -92, lean: 12, arm: [64, 60], armN: [22, 78], bare: true })) }));
function soul(o, t, rot) {
  const a = t - o.a; if (a < 0 || a > 2.2) return '';
  const m = o.m, u0 = m.u - m.dir * 40, up = eo(seg(a, 0, 0.75)), dive = seg(a, 0.95, 1.75), y = m.y - 62 - 120 * up - 8 * Math.sin(a * 6) + (dive ** 1.7) * 330, u = u0 + m.dir * (34 * up + 66 * Math.sin(dive * 1.5)), r = m.dir * lerp(0, 146, go(a, 0.85, 1.4)), f = Math.sin(a * 17), z = 0.36 * go(a, 0, 0.35);
  return put(u, y, m.dir * z, z, rot, '<g transform="translate(-6 -160) scale(1 ' + (0.75 + 0.45 * f).toFixed(3) + ')">' + WING + '</g><g transform="translate(0 92)">' + '<g transform="translate(0 -92)">' + o.svg + '</g></g><g transform="translate(-2 -156) rotate(8) scale(1 ' + (0.75 + 0.45 * f).toFixed(3) + ')">' + WING + '</g>', r);
}

// ---------------------------------------------------------------- the dogs and the birds (1.4)
const BROWN = 'fill:#A8652A;' + INK, WHITE = 'fill:var(--second);' + INK;
function hound({ ph = 0, m = 1, dip = 0, tail = 0, sniff = 0, coat = BROWN } = {}) {       // a lean dog, trotting; dip: how low his head is. Brown or white, or he could not be told from the dead
  const fill = (d) => '<path style="' + coat + '" d="' + d + '"/>', limb = (Q) => fill(FG.limb(Q).d), leg = (x, hind, q) => { const s = Math.sin(ph * 2 * Math.PI + q) * m, c = Math.max(0, Math.cos(ph * 2 * Math.PI + q)) * m, k = [x + (hind ? -7 : 2) + 13 * s, -26 - 5 * c], f = [x + (hind ? 1 : 0) + 25 * s, -2 - 11 * c]; return limb([[x, -58, 8, 8], [(x + k[0]) / 2 + (hind ? 3 : 0), -42, 6, 6], [...k, 4, 4], [...f, 3, 3]]) + fill('M' + n1(f[0] - 4) + ' ' + n1(f[1] - 1) + ' h7 l8 4 h-15 Z'); };
  const h = [46, -76];
  const tl = 'M-52 -68 C-72 -' + n1(74 + 5 * tail) + ' -86 -' + n1(90 + 9 * tail) + ' -' + n1(82 + 4 * tail) + ' -' + n1(112 + 4 * tail);
  return leg(-40, 1, Math.PI) + leg(44, 0, 0) + line(tl, 8) + '<path style="fill:none;' + coat.split(';')[0].replace('fill', 'stroke') + ';stroke-width:4.6;stroke-linecap:round" d="' + tl + '"/>' +
    fill('M-58 -66 C-54 -82 -34 -82 -14 -76 C10 -78 30 -86 50 -84 C62 -78 60 -54 48 -44 C34 -38 20 -44 4 -52 C-14 -56 -26 -48 -40 -44 C-54 -44 -62 -54 -58 -66 Z') + leg(-46, 1, 0) + leg(50, 0, Math.PI) + line('M14 -72 C18 -64 18 -56 14 -50 M24 -76 C29 -66 29 -56 25 -48 M34 -78 C40 -68 40 -56 36 -48 M-46 -74 C-34 -70 -28 -60 -30 -50', 1.4) +
    '<g transform="rotate(' + n1(dip + 3 * sniff) + ' ' + h + ')">' + fill('M34 -80 C42 -94 50 -108 60 -116 C70 -122 82 -120 88 -114 L110 -107 C114 -104 112 -99 106 -98 L86 -96 C80 -88 74 -76 62 -60 Z') + fill('M62 -115 C54 -121 48 -128 46 -135 C56 -135 68 -128 74 -118 Z') + '<circle class="glaze" cx="83" cy="-110" r="2.4"/><circle class="glaze" cx="110" cy="-104" r="2.6"/>' + line('M88 -100 L104 -100', 1.2) + line('M46 -78 L64 -66', 4.4, 'red-line') + '</g>';
}
// two kinds of birds: ravens, and vultures, brown with a white head
const PERCH = [['glaze', RIM, 'glaze', RIM, 'clay-line', 'clay'], ['', BROWN, 'white', INK, 'glaze-line', 'glaze']].map(([c, s, hc, hs, l, e], k) => ({
  body: line('M-3 -16 V0 M5 -16 V0 M-8 0 H3 M0 0 H11', 2.6) + fill('M22 -40 C8 -46 -8 -40 -20 -28 C-30 -18 -44 -8 -58 0 C-50 4 -42 3 -34 -2 C-20 -4 4 -8 14 -18 C22 -24 26 -32 22 -40 Z', c, s) + line('M8 -34 C-8 -30 -24 -18 -40 -4 M12 -28 C-2 -22 -16 -14 -28 -5', 1.5, l) + (k ? fill('M10 -42 C16 -46 26 -42 28 -34 C24 -28 14 -28 8 -34 Z', 'white', INK) : ''),
  head: fill(k ? 'M14 -36 C12 -48 18 -58 28 -58 C35 -58 38 -54 39 -50 C48 -50 52 -46 50 -39 C46 -43 42 -44 38 -44 C32 -42 28 -38 25 -32 Z' : 'M10 -34 C10 -48 18 -58 28 -58 C35 -58 38 -54 39 -50 L55 -46 L39 -44 C35 -38 30 -34 26 -28 Z', hc, hs) + '<circle class="' + e + '" cx="31" cy="-51" r="1.8"/>' }));
const perched = (peck, k) => PERCH[k].body + '<g transform="rotate(' + n1(peck) + ' 16 -36)">' + PERCH[k].head + '</g>';
// Zeus' own: seen from the front, wings spread from one side of the picture to the other, the thunderbolt in his feet
const eagle = (t) => {
  const f = Math.sin(t * 2.6), wing = '<g transform="translate(10 -16) rotate(' + n1(-5 * f) + ') scale(1 ' + n1(1 + 0.16 * f) + ') translate(-10 16)">' + fill('M8 -26 C40 -54 92 -74 150 -72 C184 -70 210 -58 226 -36 L204 -34 L214 -6 L190 -17 L193 13 L170 -4 L167 28 L146 6 L139 38 L120 14 L109 44 L92 18 L77 46 L62 19 L45 40 L34 15 L10 24 Z', 'glaze', RIM) +
    fill('M10 -22 C42 -48 92 -66 148 -64 C172 -62 192 -54 204 -43 C172 -46 132 -39 101 -23 C72 -9 42 2 12 9 Z', '', BROWN) + line('M30 -34 C32 -22 30 -8 27 4 M58 -46 C62 -32 60 -18 56 -8 M88 -56 C94 -42 92 -28 88 -18 M118 -61 C124 -50 123 -40 120 -31 M148 -62 C154 -54 154 -46 152 -40', 1.3) + line('M36 6 L44 32 M63 -4 L75 38 M94 -14 L107 36 M122 -26 L137 30 M148 -34 L165 21 M170 -39 L191 6 M190 -41 L211 -12', 1.5, 'clay-line') + '</g>';
  return wing + '<g transform="scale(-1 1)">' + wing + '</g>' + fill('M-9 38 L-34 92 L-22 87 L-15 99 L-5 90 L4 100 L13 90 L23 97 L33 89 L9 38 Z', 'glaze', RIM) + line('M-5 48 L-22 84 M-2 48 L-6 88 M2 48 L10 88 M5 48 L24 86', 1.4, 'clay-line') +
    line('M-9 40 L-15 60 M9 40 L15 60', 5) + '<g transform="translate(0 64) scale(.82)">' + window.PEOPLE.bolt + '</g>' + [-15, 15].map((x) => line('M' + (x - 6) + ' 58 q-1 8 3 10 M' + x + ' 57 v12 M' + (x + 6) + ' 58 q1 8 -3 10', 3)).join('') +
    fill('M-17 -26 C-24 0 -19 32 -8 48 L8 48 C19 32 24 0 17 -26 C11 -37 -11 -37 -17 -26 Z', 'glaze', RIM) + line('M-13 -14 q6.5 7 13 0 q6.5 7 13 0 M-15 0 q7.5 7 15 0 q7.5 7 15 0 M-14 14 q7 7 14 0 q7 7 14 0 M-10 28 q5 6 10 0 q5 6 10 0', 1.5, 'clay-line') +
    fill('M-13 -27 C-14 -46 -20 -56 -30 -60 C-22 -74 0 -75 7 -61 C13 -50 14 -38 13 -26 Z', 'glaze', RIM) + fill('M-27 -62 C-39 -63 -46 -57 -45 -46 C-41 -52 -34 -53 -26 -52 Z', '', 'fill:' + GOLD + ';' + INK) + '<circle class="clay" cx="-17" cy="-60" r="2.6"/><circle class="glaze" cx="-17.6" cy="-60" r="1.1"/>' + line('M-6 -62 C-2 -52 -2 -40 -5 -30 M3 -58 C7 -48 7 -38 5 -30', 1.3, 'clay-line');
};
const flying = (f) => { const w = (a, d) => '<g transform="translate(0 -4) rotate(' + a + ') scale(1 ' + f.toFixed(3) + ') translate(0 4)">' + d + '</g>'; return fill('M-34 2 C-20 -9 -2 -12 14 -8 C20 -14 28 -15 34 -11 L48 -8 L34 -5 C28 4 8 9 -10 6 L-38 11 L-34 4 Z', 'glaze', RIM) + '<circle class="clay" cx="29" cy="-10" r="1.7"/>' + w(0, fill('M-12 -6 C-22 -30 -44 -48 -76 -54 C-64 -46 -62 -42 -64 -38 C-52 -36 -50 -32 -52 -28 C-42 -26 -40 -22 -40 -18 C-28 -10 -14 0 6 -2 Z', 'glaze', RIM) + line('M-58 -46 L-14 -12 M-48 -33 L-12 -9', 1.4, 'clay-line')) + w(0, fill('M10 -8 C12 -34 0 -58 -18 -74 C-15 -62 -17 -58 -21 -56 C-14 -46 -14 -42 -18 -40 C-12 -30 -10 -20 -8 -6 Z', 'glaze', RIM)); };
const BIRDS = [{ u: -150, y: 566, a: 16.5, from: -1, dir: 1, i: 0, k: 0 }, { u: 230, y: 650, a: 16.95, from: 1, dir: -1, i: 1, k: 1 }, { u: -290, y: 652, a: 17.25, from: -1, dir: 1, i: 2, k: 1 }, { u: 172, y: 562, a: 17.5, from: 1, dir: -1, i: 3, k: 0 }, { u: 504, y: 584, a: 17.7, from: 1, dir: -1, i: 4, k: 0 }, { u: 40, y: 636, a: 17.85, from: -1, dir: 1, i: 5, k: 1 }].map((b) => ({ ...b, a: AT(b.a) }));
function fowl(b, t, rot, up) {                                         // up: they look up, all at once
  const p = seg(t, b.a, b.a + 1.15); if (p <= 0) return '';
  if (p < 1) { const e = 1 - (1 - p) ** 1.7; return put(b.u + b.from * 520 * (1 - e), b.y - 20 - 330 * (1 - e) ** 1.4, -b.from * 0.9, 0.9, rot, flying(0.25 + 0.85 * Math.cos(t * lerp(12, 19, p) + b.i)), b.from * lerp(16, -14, p)); }
  const k = t * 1.9 + b.i * 1.7, peck = (62 + 14 * Math.sin(t * 13 + b.i)) * clamp(1.7 * Math.sin(k) - 0.2) * (1 - up) - 26 * up;
  return put(b.u, b.y, b.dir, 1, rot, perched(peck * (b.k ? 1 : 0.7), b.k));
}
const DOGS = [{ a: 15.4, u: -500, x0: -1080, dir: 1, i: 0, coat: BROWN }, { a: 15.9, u: 590, x0: 1160, dir: -1, i: 1, coat: WHITE }].map((d) => ({ ...d, a: AT(d.a) }));
function dog(d, t, rot, up) {
  const p = clamp((t - d.a) / 2.1), e = p < 0.8 ? p / 0.9 : 1 - (1 - p) ** 2 / 0.36, u = lerp(d.x0, d.u, e); if (t < d.a || (t >= T.cut && !d.i)) return '';                     // (at the end the brown one has gone: there Achilles walks in)
  return put(u, 708, d.dir * 1.12, 1.12, rot, hound({ coat: d.coat, ph: Math.abs(u) / 105, m: 1 - go(p, 0.82, 1), dip: lerp(6, 58, go(p, 0.75, 1)) * (1 - up) - 14 * up, tail: Math.sin(t * 9 + d.i), sniff: p >= 1 ? Math.sin(t * 10 + d.i) * (1 - up) : 0 }));
}
const BACK = [...MEN].sort((a, b) => b.row - a.row);                    // (those further back are drawn first)
function heap(t, rot, half) {
  const up = go(t, T.zeus + 0.1, T.zeus + 0.5) * (1 - go(t, T.hush - 0.4, T.hush + 0.3)) + go(t, T.die + 0.1, T.die + 0.5);
  return BACK.map((m) => man(m, t, rot, half).join('')).join('') + flights(t, rot) + BIRDS.map((b) => fowl(b, t, rot, up)).join('') + DOGS.map((d) => dog(d, t, rot, up)).join('');
}

// ================================================================ the beach: a ship hauled up and propped, the mast laid down (1.434), a plank gone, the grass along the keel
const HULL = (() => { const s = BODY.ship({ rail: [] }); return s.slice(s.lastIndexOf('<path', s.indexOf('M-206 -22')), s.lastIndexOf('<path', s.indexOf('M196 -46'))); })();
const ashore = (hole) => [-132, -36, 60, 148].map((x) => fill('M' + (x - 6) + ' 22 H' + (x + 6) + ' L' + (x + 8) + ' 67 H' + (x - 8) + ' Z', 'glaze', RIM) + line('M' + (x - 6) + ' 34 L' + (x - 24) + ' 67', 4.6)).join('') +
  line('M150 -8 V-62 M141 -74 L150 -61 L159 -74', 5) + line('M-172 -34 L196 -71', 7) + fill('M-128 -48 C-60 -62 40 -72 126 -76 C134 -72 134 -64 126 -60 C40 -54 -60 -44 -128 -34 C-134 -38 -134 -44 -128 -48 Z', 'white', INK) + line('M-100 -51 l3 14 M-60 -56 l3 15 M-20 -60 l3 15 M20 -64 l3 15 M60 -67 l3 15 M100 -71 l3 14', 2.6, 'red-line') + HULL +
  line('M206 -84 C236 -40 214 -6 238 30 C246 44 252 56 262 66', 2.4) + fill('M248 68 C250 56 262 52 274 56 C284 60 286 68 284 68 Z', 'glaze', RIM) + (hole ? fill('M44 -4 L60 -2 L74 -5 L104 -3 L99 6 L106 14 L84 17 L66 15 L46 18 L50 8 Z', 'clay', 'stroke:var(--ground);stroke-width:1.2') + line('M58 -3 L56 16 M74 -4 L73 16 M90 -4 L91 16', 3) + '<g transform="translate(48 21) rotate(17)">' + fill('M0 -5 H62 L68 0 L62 5 H0 Z', 'glaze', RIM) + line('M8 0 H54', 1.2, 'clay-line') + '</g>' : '');
const TUFTS = [-176, -118, -84, -62, -12, 14, 34, 88, 112, 128, 172, 206].map((x, i) => ({ x, h: 30 + 30 * hash(i, 3), i }));
const grass = (g, t) => TUFTS.map(({ x, h, i }) => { const q = clamp(g * 1.5 - 0.5 * hash(i, 5)); if (q <= 0) return ''; return line([-2, -1, 0, 1, 2].map((k) => { const l = h * q * (1 - 0.13 * Math.abs(k)), w = k * 6 * q + 2.4 * Math.sin(t * 1.5 + i + k * 0.4); return 'M' + n1(x + k * 2.6) + ' 67 Q' + n1(x + k * 3.4) + ' ' + n1(67 - l * 0.6) + ' ' + n1(x + k * 3 + w) + ' ' + n1(67 - l); }).join(' '), 2.5) + (i % 4 === 1 && q > 0.7 ? '<circle class="red" cx="' + n1(x + 2.4 * Math.sin(t * 1.5 + i)) + '" cy="' + n1(67 - h * q - 2) + '" r="4.4" style="' + INK + '"/>' : ''); }).join('');
const MARK = (i) => T.nine + 0.05 + 0.3 * i, MX = (i) => BE + S * (-66 + 10 * i + (i > 4 ? 6 : 0));                   // nine strokes, one for every year
const marks = (t) => Array.from({ length: 9 }, (_, i) => { const p = seg(t, MARK(i), MARK(i) + 0.14); return p > 0 ? line('M' + (-66 + 10 * i + (i > 4 ? 6 : 0)) + ' -19 l' + n1(1.6 * p) + ' ' + n1(15 * p), 2.6, 'clay-line') : ''; }).join('');
function carver(t, rot) {                                              // he counts: on one knee beside the ship, a knife in his hand
  const k = clamp((t - T.nine) / 0.3, 0, 8.6), i = Math.floor(k), cutting = on(t, T.nine - 0.1, MARK(8) + 0.3), y = cutting ? 6 * Math.sin(Math.PI * clamp((t - MARK(i)) / 0.16)) : 0, u = MX(Math.min(8, k)) - 108, done = go(t, MARK(8) + 0.35, MARK(8) + 1.0);
  const knife = '<g transform="rotate(-20)">' + fill('M6 -3 L34 -2 L40 1 L34 3 L6 3 Z', 'white', INK) + '</g>', a = mix([48 - y, 24 + y], [26, 20], done), svg = BODY.soldier(5, { m: 0, t, legs: [[72, 86, 0], [-14, 78, 52]], lean: lerp(10, 4, done), head: lerp(8, -14, done), arm: a, armN: [8, 72], bare: true, shield: false }), H = FG.arm([15 + 75 * Math.sin(lerp(10, 4, done) * RAD), FG.hipY([72, 86, 0], [-14, 78, 52]) - 75], ...a).H;
  return put(u, 704, 0.94, 0.94, rot, '<g transform="translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + n1(90 - a[0] - a[1]) + ')">' + knife + '</g>' + svg);
}
// ---- what they left at home: "our wives and little children sit in the halls and wait" (2.136). An open hall, as vase painters draw a house: two columns and a beam, no walls and no gable (a gable looks modern at this size).
// In it a wife who spins, and what shows the time: on a loom nine rows of cloth, one for every year, or the husband's chair, which stays empty; and a child that grows. All of it is scratched: thin lines, no glaze
const YEARS = [T.children - 0.2, T.waiting + 0.05];                    // nine years go by, and all of it stops at "waiting"
const HAIR = (d, w = 1.7, body = 'none') => '<path style="fill:' + body + ';stroke:var(--ground);stroke-width:calc(' + w + 'px*var(--k,1));stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>', SKIN = (d, w) => HAIR(d, w, 'var(--accent)');       // (--k: a child is drawn small, its lines are not)
const ring = (x, y, r) => 'M' + n1(x - r) + ' ' + n1(y) + ' a' + r + ' ' + r + ' 0 1 0 ' + 2 * r + ' 0 a' + r + ' ' + r + ' 0 1 0 ' + -2 * r + ' 0', row = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join(' ');
const post = (x, top, w = 7.4) => 'M' + (x - w) + ' ' + (top + 11) + ' L' + (x - w + 2.4) + ' 0 M' + (x + w) + ' ' + (top + 11) + ' L' + (x + w - 2.4) + ' 0 M' + (x - w) + ' ' + (top + 11) + ' C' + (x - w - 6) + ' ' + (top + 8) + ' ' + (x - w - 6) + ' ' + (top + 3) + ' ' + (x - w - 5) + ' ' + top + ' H' + (x + w + 5) + ' C' + (x + w + 6) + ' ' + (top + 3) + ' ' + (x + w + 6) + ' ' + (top + 8) + ' ' + (x + w) + ' ' + (top + 11) + ' Z';
const HALL_ = ['M-122 0 H122', post(-110, -166), post(110, -166), 'M-126 -167 H126 V-175 H-126 Z', row(14, (i) => ring(-117 + 18 * i, -182, 4.6)), 'M-132 -189 H132 V-196 H-132 Z'];       // (over the beam the ends of the round logs that carry the roof)
const LOOM = ['M-90 -146 V0 M-22 -146 V0', 'M-96 -143 H-16 V-137 H-96 Z', row(7, (i) => 'M' + (-83 + 9 * i) + ' -137 V-19'), row(7, (i) => ring(-83 + 9 * i, -15, 3.7))];
const CLOTH = '<g class="cloth"><path class="web" style="fill:var(--accent);stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round" d=""/>' + Array.from({ length: 9 }, (_, j) => {      // (the shuttle goes to and fro: every second row begins on the other side)
  const y = -127 + 10.4 * j, to = j % 2 ? -1 : 1, x = -56 - 30 * to, d = ['M' + x + ' ' + y + row(6, () => 'l' + 5 * to + ' -6.4 l' + 5 * to + ' 6.4'), 'M' + x + ' ' + (y - 3) + ' h' + 60 * to, 'M' + x + ' ' + y + row(5, () => 'v-6 h' + 6 * to + ' v6 h' + 6 * to)][j % 3];
  return '<path class="wr" pathLength="1" stroke-dasharray="1 2" style="fill:none;stroke:var(--ground);stroke-width:' + (j % 3 === 1 ? 3.4 : 1.5) + ';stroke-linejoin:round" d="' + d + '"/>';
}).join('') + '</g>';
const CHAIR = ['M52 -47 L49 0 M88 -47 L92 0 M51 -20 H90', 'M45 -47 H93 V-54 H45 Z', 'M47 -54 C54 -62 78 -62 86 -54', 'M86 -54 L92 -108 C92 -118 104 -118 103 -109 C102 -104 96.6 -105 97.4 -109 M93 -54 L98 -100', 'M50 -54 V-75 M46 -76 C58 -79 74 -78 88.6 -76'];      // his chair, with a cushion: nobody sits in it
// Their heads, looking to the right; 0 0 is where the neck begins
const FACE = SKIN('M-6 6 C-6 -4 -7 -9 -9.6 -15 C-12.6 -22 -12 -31 -6 -35.6 C0 -39.6 8 -38.4 11.4 -33 C13 -30 13.6 -28.4 14 -26.4 L18.8 -19.8 C18.2 -18.4 16.4 -18 14.8 -17.8 L16.2 -15.8 L14.4 -14.6 L15.6 -13 C14.8 -12.2 14.6 -11.6 15 -10.6 C15.2 -8.2 12.4 -7.2 9.4 -7.8 L6.4 -8.2 C5.8 -5 6 1 6.6 6 Z') +
  HAIR('M5.4 -23.4 q3.6 -3.4 7 -0.6 q-3.4 2.6 -7 0.6 M5 -28 q4.2 -2.8 8 -0.4 M14.4 -14.6 h-3', 1.3) + '<circle class="glaze" cx="9.2" cy="-23.6" r="1.3"/>';
const VEIL = SKIN('M13 -33 C9 -42.6 -6 -44 -13 -36 C-19 -28 -17 -16 -19 -6 C-21 8 -25 22 -28 38 L-10 34 C-8 16 -4 4 -4 -6 C-4 -16 -1 -23 4 -28 C7 -31 10 -32.4 13 -33 Z') + HAIR('M-8 -36 C-14 -26 -12 -8 -16 10 C-18 20 -20 28 -21 35 M-1 -34 C-10 -26 -8 -8 -12 8 C-14 18 -15 26 -16 34', 1.2) + HAIR('M12.8 -30.6 C7 -30.4 2.4 -26 0.6 -16', 1.3);
const BUN = SKIN(ring(-14.4, -27, 6.6)) + HAIR('M-17 -27 a2.7 2.7 0 1 1 2.8 2.6', 1.2) + SKIN('M12.6 -31.4 C9 -41 -4 -42 -9.6 -33.4 C-13 -27 -12 -20 -9.4 -15 C-5 -15 0 -17 1.8 -21 C4 -26.4 7.6 -29.6 12.6 -31.4 Z') + HAIR('M10.4 -36 C3 -35 -5 -29 -9.8 -19 M7 -38.4 C0 -37 -8 -32 -11.4 -24', 1.3) + HAIR(ring(0.6, -17, 1.7), 1.2);
const LOCKS = SKIN('M12.6 -31.4 C9 -41.4 -5 -42 -11 -34 C-16 -26 -14 -16 -16.6 -6 C-19 6 -23 18 -25 30 L-9 32 C-8 18 -5 4 -4 -8 C-3.4 -15 0 -17 1.8 -21 C4 -26.4 7.6 -29.6 12.6 -31.4 Z') + HAIR('M-9 -33 C-13 -22 -11 -10 -14 4 C-16 14 -18.6 22 -20 30 M-2 -34 C-9 -24 -7 -8 -10 6 C-12 16 -13.6 24 -14.4 31', 1.2) + HAIR('M11.4 -34.4 C2 -34 -6 -30 -12.6 -21', 2.6);
const CURLS = [[11, -32], [7.4, -36.4], [1.6, -38.6], [-4.4, -37], [-9, -32.6], [-11.4, -26.4], [-11, -20], [-7.6, -15], [5, -31], [-1, -31.6], [-5.6, -26.4], [-3.4, -20.4]].map(([x, y]) => SKIN(ring(x, y, 3.7), 1.2)).join('');
const head_ = (x, y, k, hair) => '<g transform="translate(' + x + ' ' + y + ') scale(' + k + ')"><g class="hd">' + FACE + hair + '</g></g>';
// She sits on a stool, her feet on a footstool; in one hand the distaff with the wool, from the other the spindle hangs
const WIFE = [VEIL, BUN, LOCKS], wife = (i) => HAIR('M-22 -45 L-24 0 M9 -45 L11 0 M-22 -16 H10') + SKIN('M-29 -45 H15 V-51 H-29 Z') + SKIN('M21 -8 H60 V-3.6 H21 Z M25 -3.6 V0 M56 -3.6 V0') + SKIN('M29 -15 H43 C46 -11.4 55 -11 55.6 -8 H29 Z') +
  HAIR('M31 -107 L39 -146') + SKIN('M36 -124 C29 -128 30.6 -143 38.4 -146 C46 -143 46 -129 40 -124 Z') + HAIR('M33 -130 C37 -133 41 -133 44 -130 M33 -137 C37 -140 41 -140 44.4 -137', 1.2) + SKIN('M8 -104 C14 -101 21 -98 24.6 -97 C27.6 -101 29.6 -107 30.4 -112 L36.4 -111 C36.4 -104 33.6 -93 27.6 -89 C21 -89 12 -92 7 -94 Z') + SKIN(ring(33.6, -114.6, 4.2)) +
  head_(-1, -104, 1, WIFE[i]) +
  SKIN('M-17 -68 C-24 -64 -28 -58 -27.6 -51 L17 -51 C21 -48 22 -44 22 -38 L19.6 -14 H43.6 C46 -28 48 -42 46.6 -54 C45.4 -63 39 -68 29 -69 C18 -70 10 -71 5 -72 Z') + HAIR('M30 -64 C40 -58 40 -38 37 -18 M22 -62 C33 -56 33 -36 30.6 -18 M-15 -62 C-2 -65 12 -65 22 -62 M-21 -56 C-6 -59 8 -59 19 -56 C25 -52 27 -44 25 -18', 1.2) + HAIR('M20 -18.4 L44.2 -18.4', 1.3) +
  SKIN('M-17 -68 C-19 -80 -20 -92 -15 -101 C-12 -105 -8 -106 -6 -106 C-2 -102 3 -102 6 -106 C10 -105 13 -102 14 -96 C15.6 -88 12 -80 5 -71 Z') + HAIR('M-6 -101 C-8 -92 -9 -84 -8 -74 M5 -101 C6 -92 5 -84 0 -73', 1.2) + HAIR('M-17 -69 C-9 -73 -2 -74 5.4 -73', 3.2) +
  '<g transform="translate(54 -88)"><g class="spin">' + HAIR('M0 -4 V44', 1.4) + fill('M-2.6 40 H2.6 L1.4 60 H-1.4 Z') + '<ellipse class="glaze" cx="0" cy="54" rx="6.4" ry="2.5"/></g></g>' + HAIR('M39 -124 C44 -112 51 -100 54 -90', 1.2) +
  SKIN('M-11.4 -99 C-10.6 -88 1 -74 12 -71 C22 -70.6 38 -79 49 -84 L46.6 -90 C36 -86 22 -81.4 16 -82 C10 -85 4 -94 1.4 -101 C-2 -106 -10.6 -106 -11.4 -99 Z') + HAIR('M1.6 -77.6 L8.4 -88', 1.2) + SKIN(ring(52, -88, 4.6)) + HAIR('M50 -84.6 l5 -1.4 M49.6 -87.4 l6 -1.4', 1);
const boy = () => SKIN('M-10 -36 C-11.6 -24 -9 -14 -10 -4 L-11 0 H-1 C0 -2 -3 -3 -4 -5 C-4 -16 -2 -24 -1 -36 Z M0 -36 C1 -24 4 -14 4 -4 L3 0 H14.4 C15 -2.4 11 -3 9 -5 C9 -16 10 -24 9 -36 Z') + head_(0, -67, 0.76, CURLS) +
  SKIN('M-9 -63 C-11 -55 -13 -44 -13 -33 H12 C12 -44 10 -55 9 -63 C8 -68 4 -69 0 -69 C-4 -69 -8 -68 -9 -63 Z') + HAIR('M-6 -46 L-7.4 -34 M0 -46 V-34 M5.4 -46 L6.6 -34', 1.1) + HAIR('M-10.6 -49.4 H10', 2.6) + SKIN('M-4.4 -63 C-4 -56 1 -50 7 -48.4 C13 -49 18 -53 22.6 -57 L20 -60.6 C15 -57 11 -54.6 8 -54.6 C5 -56.6 3.4 -60 2.4 -64 C0 -67 -4 -67 -4.4 -63 Z') + SKIN(ring(23, -60, 2.9), 1.4);
const girl = () => SKIN('M-4 -4 L-5 0 H6 C7 -3 3 -4 2 -5 Z M4 -4 L3 0 H14 C15 -3 11 -4 10 -5 Z') + head_(0, -67, 0.76, LOCKS) +
  SKIN('M-8.6 -63 C-10 -52 -12.6 -20 -13 -4 H12 C11.6 -20 9.6 -52 8.6 -63 C8 -68 4 -69 0 -69 C-4 -69 -8 -68 -8.6 -63 Z') + HAIR('M-6.4 -44 L-8.4 -9 M-1.4 -44 L-2.4 -9 M3.6 -44 L4.6 -9', 1.1) + HAIR('M-12.6 -8.4 H11.8', 1.3) + HAIR('M-9.8 -47.6 H9.8', 2.6) + SKIN('M-4.4 -63 C-4 -56 1 -50 7 -48.4 C13 -49 18 -53 22.6 -57 L20 -60.6 C15 -57 11 -54.6 8 -54.6 C5 -56.6 3.4 -60 2.4 -64 C0 -67 -4 -67 -4.4 -63 Z') + SKIN(ring(23, -60, 2.9), 1.4);
const HY = 508, HM = 68, HOMES = [[-276, 1, 'loom', 4, 85, 0.92], [78, 1, 'chair', -60, 21, 0.94], [412, -1, 'loom', 4, 85, 0.96]].map(([x, m, has, wx, cx, grown], i) => ({ u: BE + x, i, m, has, wx: x + m * wx + BE, cx: x + m * cx + BE, grown, at: T.home + 0.05 + 0.3 * [1, 0, 2][i] }));       // (m -1: the mirror image; HM: the middle of the three)

// ================================================================ Troy; the house of Menelaus; the king
const pillar = (x) => '<g transform="translate(' + x + ' 0)">' + fill('M-12 -10 L-9.4 -318 H9.4 L12 -10 Z', 'white', INK) + line('M-5.4 -12 L-4.4 -314 M0 -12 V-314 M5.4 -12 L4.4 -314', 1.1) + fill('M-17 -10 H17 V0 H-17 Z') + fill('M-10 -318 H10 L20 -332 H-20 Z', 'red', INK) + fill('M-22 -342 H22 V-332 H-22 Z') + '</g>';
const TRIG = Array.from({ length: 15 }, (_, i) => fill('M' + (-347 + i * 48) + ' -372 h22 v24 h-22 Z', i % 2 ? 'glaze' : 'red') + line('M' + (-340 + i * 48) + ' -370 v20 M' + (-332 + i * 48) + ' -370 v20', 1.3, 'clay-line')).join('');
const HALL = line('M-362 -345 H362', 5) + line('M-362 -375 H362', 4) + TRIG + pillar(-322) + pillar(322);
const TABLE = fill('M-46 -76 H46 V-68 H-46 Z', 'glaze', RIM) + line('M-38 -68 C-34 -40 -44 -24 -38 0 M38 -68 C34 -40 44 -24 38 0 M0 -68 V0', 5) + '<g transform="translate(-4 -76)">' + fill('M-26 -50 H26 L22 -44 C24 -22 12 -10 6 -8 L10 0 H-10 L-6 -8 C-12 -10 -24 -22 -22 -44 Z', '', 'fill:' + GOLD + ';' + INK) + line('M-20 -34 H20 M-18 -28 H18', 1.3) + line('M-22 -36 C-36 -40 -34 -18 -18 -20 M22 -36 C36 -40 34 -18 18 -20', 2.6) + '</g>' + fill('M26 -84 C26 -90 40 -90 40 -84 L42 -76 H24 Z', '', 'fill:#A8652A;' + INK);
const CUP = '<g transform="translate(12 -4) scale(.92)">' + window.PEOPLE.cup + '</g>';
const NA_P = [[31, -205], [54, -176], [82, -188], 11], NA_M = [[32, -204], [51, -170], [38, -140], 13.2], FA_H = [[20, -188], [44, -160], [70, -150], 9.4], NA_A = [[24, -206], [43, -178], [66, -160], 12];
const HIP = [[-24, -205], [-42, -170], [-16, -150]], guest = () => CAST.paris({ no: ['bow', 'fa', 'na'], add: hand2('fa', ...NA_P, ['open', 'fist']) + inHand(CAST.arm('fa-cup', ...NA_P, 'fist'), CUP) + hand2('na', ...HIP, 11.4, ['fist']) });
const host = () => CAST.menelaus({ no: ['na'], add: hand2('na', ...NA_M, ['open', 'fist']) + inHand(CAST.arm('na-cup', ...NA_M, 'fist'), CUP) });
const led = () => CAST.helen({ no: ['held', 'fa'], add: hand2('fa', ...FA_H, ['open', 'fist'], true) });
const ASH = BODY.kit(FG.spear(0, 0, -90, 158, 150));
const hero = () => CAST.achilles({ no: ['na'], add: hand2('na', ...NA_A, ['open', 'fist']) + inHand(CAST.arm('na-spear', ...NA_A, 'fist'), ASH) });
// ---- the kings' ships
const SUN = BODY.kit(FG.blazon('sun')), FLEET = [['НЭСТОР', 2, CAST.nestor()], ['ОДИССЭЙ', 4, CAST.odysseus()], ['ИХ АЯКС', 6, CAST.ajax()], ['ДИОМЭД', 0, CAST.diomedes()]];
const SAIL = 62, THERE = AT(69.6), sails = (i, t) => FL(i) + SAIL * (Math.min(t, THERE) - THERE + 1.6 + 0.7 * eo(seg(t, THERE, THERE + 1.4)));       // (behind the last ship they come to rest)

const over = (k, u, y, w) => ({ k, u, y, s: 1.2, svg: V.inscrW(w, true), name: true }), word = (k, u, y, w) => ({ k, u, y, s: 1.1, svg: V.inscr(w), name: true }), RAW = (k, svg = '') => ({ k, u: 0, raw: true, svg });
const TITLE = '<text text-anchor="middle" style="font-family:var(--display,serif);font-size:236px;letter-spacing:.07em;fill:var(--ground)" x="8" y="0">ИЛИАД</text>', BY = '<text text-anchor="middle" style="font-family:var(--sans,sans-serif);font-size:46px;letter-spacing:.24em;fill:var(--second)" x="6" y="0">I · THE QUARREL</text>';
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, raw: true, svg: '<defs>' + GHOST('s2-ghost', 2) + GHOST('s2-small', 2.8) + '<clipPath id="s2-water"><rect x="-9000" y="-500" width="20000" height="1194"/></clipPath></defs>' },
    ...[N0, N1, TB0, TB1].map((u, i) => ({ k: 'b' + i, u, s: 1, svg: CAST.border() })),
    RAW('heap'),
    { k: 'tl', u: TI, y: 566, s: 1, svg: TITLE }, { k: 'tb', u: TI, y: 648, s: 1, svg: BY }, ...[-1, 1].map((k, i) => ({ k: 'tp' + i, u: TI + 545 * k, s: 0.98, svg: V.ornament() })),
    ...HOMES.flatMap(({ u, i, m, has, wx, cx }) => [{ k: 'hh' + i, u, y: HY, flip: m < 0, s: 1, svg: scratch([...HALL_, ...(has === 'loom' ? LOOM : CHAIR)], 1.9) + (has === 'loom' ? CLOTH : '') }, { k: 'hw' + i, u: wx, y: HY, flip: m < 0, s: 1, svg: wife(i) }, { k: 'hc' + i, u: cx, y: HY, s: 1, svg: i === 1 ? girl() : boy() }]),
    ...[-1, 0, 1].map((k) => ({ k: 'sh' + (k + 1), u: BE + 640 * k, y: 704 - 67 * S, s: S, svg: ashore(k !== 1) + '<g class="mk"></g><g class="gr"></g>' })), RAW('carve'),
    RAW('plain'), RAW('wall'), { k: 'pri', u: GATE + 66, y: 482, s: 0.5, flip: true, svg: CAST.priam() }, { k: 'hel', u: GATE - 40, y: 482, s: 0.5, flip: true, svg: CAST.helen() },
    ...CAST.troy('tw', GATE - 452, GATE + 452, { h: 160, tower: [GATE - 170, GATE + 170, 282] }), { k: 'gate', u: GATE, s: 1, svg: CAST.gate() },
    { k: 'hall', u: MH, s: 1, svg: HALL }, { k: 'tab', u: MH - 100, s: 1, svg: TABLE }, { k: 'men', u: MH + 20, flip: true, s: 1, svg: host() }, { k: 'hl2', u: MH + 200, flip: true, s: 1, svg: led() }, { k: 'par', u: MH - 160, s: 1, svg: guest() }, RAW('cup'),
    { k: 'mn2', u: AG - 190, s: 1, svg: CAST.menelaus({ no: ['na'], add: hand2('na', ...NA_M, ['open', 'fist']) }) }, { k: 'aga', u: AG, flip: true, s: 1, svg: CAST.speaker() },
    { k: 'kn0', u: AG + 290, flip: true, s: 1, svg: CAST.nestor() }, { k: 'kn1', u: AG + 396, flip: true, s: 1, svg: CAST.odysseus() }, { k: 'kn2', u: AG + 530, flip: true, s: 0.96, svg: CAST.ajax() },
    RAW('fleet'), RAW('mother', '<g clip-path="url(#s2-water)"><g class="s2-the">' + CAST.thetis() + '</g></g>'), RAW('sea'),
    { k: 'pel', u: AC + 250, flip: true, s: 1, svg: CAST.peleus() }, { k: 'ach', u: AC, s: 1.06, svg: hero() }, { k: 'ac2', u: -700, s: 1.06, svg: hero() }, RAW('eagle'),
    ...[['ipar', 'ПАРИС'], ['imen', 'МЭНЭЛАЙ'], ['ihel', 'ХЭЛЭН']].map(([k, nm]) => ({ ...over(k, MH, 384, nm), s: 0.96 })), word('iaga', AG + 172, 470, 'АГАМЭМНОН'), word('iach', AC - 116, 470, 'АХИЛЛЭС'), ...FLEET.map(([nm], i) => over('nm' + i, FL(i), 372, nm)),
  ],
};

// ---------------------------------------------------------------- the camera: [from, to, what it does (p: how far, eased)] gives [turn of the vase, scale, u in the middle, y in the middle]
const K = [], A0 = [-150, 1.8375, -150, 540], cam = (r, s, y, u = r) => [r, s, u, y];
const VIEWS = [[0, 4.4, A0, cam(-70, 1.46, 548)], [4.4, 7.2, 0, cam(-50, 1.52, 552)], [7.2, 10.9, 0, cam(20, 1.3, 552)], [10.9, 12.3, 0, cam(10, 1.44, 590)], [12.3, 15.0, 0, cam(20, 1.5, 600)], [15.0, 16.4, 0, cam(10, 1.36, 568)], [16.4, 18.9, 0, cam(0, 1.44, 576)], [18.9, 20.3, 0, cam(10, 1.24, 536)], [20.3, OWN.hush, 0, cam(-10, 1.2, 530)],
  [OWN.hush, 24.15, 0, cam(TI, 1.4, 536)], [24.15, OWN.beach, 0, cam(TI + 20, 1.47, 536)], [OWN.beach, 28.9, 0, cam(BE - 30, 1.34, 546)], [28.9, 30.7, 0, cam(BE - 20, 1.4, 552)], [30.7, 31.7, 0, cam(BE - 44, 2.5, 626)], [31.7, 35.0, 0, cam(BE - 34, 2.66, 628)], [35.0, 37.0, 0, cam(BE + HM - 6, 1.72, 498)], [37.0, OWN.plain, 0, cam(BE + HM, 1.86, 484)],
  [OWN.plain, OWN.troy, 0, cam(GATE, 1.36, 540)], [OWN.troy, 48.0, 0, cam(GATE, 1.4, 536)], [48.0, 49.5, 0, cam(GATE, 2.7, 428, GATE - 4)], [49.5, OFF + MORE, 0, cam(GATE, 2.95, 420, GATE - 14)], ...[[OFF, 51.95, 0, cam(MH - 380, 1.6, 542)], [51.95, 53.5, 0, cam(MH - 60, 1.5, 540)], [53.5, 56.9, 0, cam(MH - 10, 1.54, 540)], [56.9, 60.1, 0, cam(MH - 130, 1.5, 540)],
  [60.1, 61.5, 0, cam(AG - 120, 1.56, 528)], [61.5, 63.9, 0, cam(AG - 60, 1.62, 524)], [63.9, 65.15, 0, cam(AG + 170, 1.5, 530)], [65.15, 70.5, 0, cam(AC - 40, 1.4, 540), 0, 1], [70.5, 71.3, 0, cam(AC + 6, 2.2, 470)], [71.3, 72.6, 0, cam(AC + 6, 2.3, 464)], [72.6, 73.9, 0, cam(AC - 104, 1.74, 520)], [73.9, 75.5, 0, cam(AC - 100, 1.8, 516)], [75.5, 76.7, 0, cam(AC + 10, 1.56, 534)], [76.7, OWN.cut, 0, cam(AC + 16, 1.62, 530)],
  [OWN.cut, 99, cam(-420, 1.52, 556), cam(-400, 1.72, 566), END - T.cut]].map(([a, b, ...v]) => [a + MORE, b + MORE, ...v])].map(([a, b, ...v]) => [NOW(a), NOW(b), ...v]);
VIEWS.forEach((v, i) => { if (!v[2]) v[2] = VIEWS[i - 1][3]; });
const even = (x, r = 0.15) => (x < r ? x * x / (2 * r * (1 - r)) : x > 1 - r ? 1 - (1 - x) ** 2 / (2 * r * (1 - r)) : (x - r / 2) / (1 - r));       // (past the ships at one speed, so that each of them can be seen)
const camera = (t) => { const [a, b, P, Q, d, level] = VIEWS.findLast((v) => t >= v[0]), p = (level ? even : eio)(seg(t, a, d ? a + d : b)), z = mix(P, Q, p); z[1] = Math.exp(lerp(Math.log(P[1]), Math.log(Q[1]), p)); return z; };

// ---------------------------------------------------------------- how they move
function name(el, lit) {
  const s = el.querySelector('text').style;
  s.paintOrder = 'stroke'; s.stroke = lit > 0.02 ? 'var(--lit,#F1E6D2)' : 'var(--accent)'; s.strokeWidth = (lit > 0.02 ? 3.4 * lit + 0.6 : 5).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const face = (g, p) => { g.sx *= CAST.round(Math.cos(Math.PI * clamp(p))); };       // p from 0 to 1: he turns round
const walks = (el, g, d, z) => { g.y += CAST.gait(el, d / z, 74, 8) * z; };

function anim(t, now, F, w, rot, half, set) {
  const E_ = w.el, br = Math.sin(t * 2.1), last = t >= T.cut;

  // ---- the dead, and what comes to them
  const here = t < AT(24.2) || last; set('heap', here ? heap(t, rot, half) : ''); this.low(here && t < AT(15) ? SOULS.map((o) => soul(o, t, rot)).join('') : '');
  { const p = seg(t, T.zeus - 0.7, T.hush + 1.2), x = 2 * p - 1; set('eagle', p > 0 && p < 1 ? put(-1150 * (0.3 * x + 0.7 * x ** 3), 422 - 22 * x * x + 6 * Math.sin((t - T.zeus + OWN.zeus) * 2.6 - 1), 1.2, 1.2, rot, eagle(t - T.zeus + OWN.zeus), -5 * x) : ''); }       // (his wings are heard, so they beat as they did)
  // Achilles walks in, as the first of them did
  F.ac2.op = last ? 1 : 0; if (last) { const d = Math.max(0, T.cut + 2.15 - t), r = d > 0.35 ? SPEED * (d - 0.175) : SPEED * d * d / 0.7; F.ac2.u = -650 - r; walks(E_.ac2, F.ac2, F.ac2.u, 1.06); CAST.nod(E_.ac2, lerp(-2, 9, go(t, T.die + 0.6, T.die + 1.5))); CAST.use(E_.ac2, 'na', 'spear', [58, -172], { turn: 4 }); }

  // ---- the beach
  const beach = on(t, AT(21.8), AT(45));['sh0', 'sh1', 'sh2'].forEach((k, i) => { F[k].op = beach ? 1 : 0; if (beach) E_[k].querySelector('.gr').innerHTML = grass(0.35 + 0.75 * go(t, T.nine - 0.4, AT(36.4)), t + i * 2); }); if (beach) E_.sh1.querySelector('.mk').innerHTML = marks(t); set('carve', beach ? carver(t, rot) : '');
  HOMES.forEach(({ i, at, m, has, grown }) => {
    const off = 1 - go(t, T.plain - 0.1, T.plain + 0.5), show = on(t, T.home - 0.2, T.plain + 0.6), a = go(t, at + 0.45, at + 0.95) * off, kid = go(t, T.children - 0.75 + 0.1 * i, T.children - 0.3 + 0.1 * i), woven = 9 * seg(t, ...YEARS), years = Math.floor(woven) / 9, H = E_['hh' + i], W = E_['hw' + i], C = E_['hc' + i];
    F['hh' + i].op = show ? off : 0; if (show) etch(H, t, at, 0.06, 0.5); F['hw' + i].op = show ? a : 0; const c = F['hc' + i]; c.op = show ? kid * off : 0; c.sy = lerp(0.5, grown, years); c.sx = -m * c.sy;        // (nine years: the child grows, year by year)
    if (!show) return;
    const still = go(t, T.waiting - 0.1, T.waiting + 0.3), d = 7 * Math.abs(Math.sin(t * 2.2 + i)) * (1 - still); W.querySelector('.spin').setAttribute('transform', 'translate(0 ' + n1(d) + ') scale(' + (0.55 + 0.45 * Math.cos(t * 19 * (1 - still) + i)).toFixed(3) + ' 1)'); CAST.nod(W, lerp(6, -5, still)); CAST.nod(C, lerp(-9, -13, still)); C.style.setProperty('--k', (1 / c.sy).toFixed(3));
    if (has === 'loom') { H.querySelectorAll('.wr').forEach((e, j) => { const p = seg(woven, j, j + 1); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.01 ? 1 : 0; }); const y = n1(-137 + 10.4 * Math.min(9, Math.ceil(woven)) + 1.4); H.querySelector('.web').setAttribute('d', woven > 0 ? 'M-88.4 -137 V' + y + ' H-23.6 V-137' : ''); }
    else face(c, go(t, T.waiting + 0.12, T.waiting + 0.6));          // at "waiting" the girl turns round to her father's chair
  });

  // ---- over the plain to Troy
  let q = ''; if (on(t, T.plain, AT(47.4))) { q = [[4620, 1.0], [4760, 0.8], [5160, 0.92]].map(([u, z], i) => put(u, 704, z, z, rot, TREE(i, t))).join('') + river(t, rot); } set('plain', q);
  // Helen comes up on the tower and opens her veil at "woman", and every man on the wall turns his head to her; at "ships" she looks out to where they lie, at "came for" she draws the veil in again
  const troy = on(now, T.plain, NOW(52.4 + MORE)), up = go(now, T.woman - 1.5, T.woman - 0.4), out = go(now, T.ships - 0.15, T.ships + 0.3), sorry = go(now, T.came - 0.05, T.came + 0.75), open = go(now, T.woman - 0.1, T.woman + 0.55), veil = open * (1 - 0.62 * sorry), bt = Math.sin(now * 2.1); w.figs.forEach((f) => { if (f.k.startsWith('tw') || f.k === 'gate') F[f.k].op = troy ? 1 : 0; });
  q = ''; if (troy) [[-400, 0], [-330, 2], [-250, 4], [-196, 1], [196, 5], [262, 3], [342, 1], [402, 0]].forEach(([x, i], j) => { q += put(GATE + x, 592 + 1.6 * Math.sin(now * 1.7 + j), (x < 0 ? -1 : 1) * 0.5, 0.5, rot, BODY.trojan(i, { m: 0, t: now + j, face: Math.cos(Math.PI * go(now, T.woman + 0.1 + 0.09 * ((j * 3) % 8), T.woman + 0.5 + 0.09 * ((j * 3) % 8))) })); }); set('wall', q);
  F.pri.op = F.hel.op = troy ? 1 : 0; F.hel.y += 190 * (1 - up); F.hel.u += 26 * (1 - up);
  if (troy) { CAST.nod(E_.pri, 3 + 2 * bt + 5 * open - 4 * sorry); const h = E_.hel.querySelector('.held'); h.setAttribute('transform', 'translate(-6 -274) rotate(' + n1(lerp(64, 0, veil)) + ') scale(' + lerp(0.62, 1, veil).toFixed(3) + ' ' + lerp(0.8, 1, veil).toFixed(3) + ') translate(6 274)'); CAST.reach(E_.hel, 'fa', mix([34, -196], [68, -240], veil), { side: 1 }); CAST.nod(E_.hel, lerp(12, -3, open) - 5 * out * (1 - sorry) + 17 * sorry); }

  // ---- a guest in the house of Menelaus
  const hall = on(t, AT(49.9), AT(67.5)); ['hall', 'tab', 'par', 'men', 'hl2'].forEach((k) => { F[k].op = hall ? 1 : 0; }); F.hall.sy = 1.036;
  q = ''; if (hall) {
    const P = F.par, M = F.men, H = F.hl2, zp = 1.04, zm = 1.03, zh = 1.07;
    // Paris: in from the left, takes the cup, puts it down, takes her by the wrist and leads her away
    const inn = Math.max(0, AT(53.35) - t), rest = inn > 0.5 ? 168 * (inn - 0.25) : 168 * inn * inn, to = go(t, T.left2 - 0.05, T.took - 0.1), away = Math.max(0, t - T.helen + 0.3), run = away < 0.6 ? 158 * away * away / 1.2 : 158 * (away - 0.3), back = go(t, T.took + 0.5, T.took + 0.95);
    const TWO = 2 * 74 * zp;                                             // (to her in two whole steps: he stops with both feet on the ground, and goes on from there)
    P.u = MH - 160 - rest + TWO * to - run; P.sx = Math.abs(P.sx); face(P, back); walks(E_.par, P, rest > 0 ? -rest : TWO * to + run, zp);
    M.sx = -Math.abs(M.sx); const out = go(t, AT(54.95), AT(55.4)), gone = Math.max(0, t - AT(55.3)); face(M, out); const md = gone < 0.6 ? 150 * gone * gone / 1.2 : 150 * (gone - 0.3); M.u = MH + 20 + md; walks(E_.men, M, md, zm); M.op = t < AT(60.2) ? 1 - go(t, AT(59.2), AT(59.8)) : 0;
    const come = go(t, AT(55.9), T.took - 0.1); H.u = MH + 200 - 88 * come - run; H.sx = -Math.abs(H.sx); H.y += -1.6 * Math.abs(Math.sin(t * 8)) * (seg(come, 0, 0.1) * (1 - seg(come, 0.9, 1)) + (away > 0 ? 1 : 0)); H.r = away > 0.2 ? 2 : 0;
    // the cup goes from one to the other
    const give = go(t, AT(52.75), AT(53.45)), given = t > AT(53.75), drink = between(t, AT(54.1), AT(55.7), 0.5), DOWN = AT(55.95), down = t > DOWN, meetU = MH - 66, meetY = 704 - 172;
    const pt = (g, z, u, y) => [(u - g.u) / (z * g.sx), (y - g.y) / z];
    if (!given) { CAST.use(E_.men, 'na', 'cup', mix([44, -150], pt(M, zm, meetU, meetY), give), { turn: 0, side: 1 }); CAST.use(E_.par, 'fa', 'open', mix([62, -146], pt(P, zp, meetU - 6, meetY + 6), go(t, AT(53.0), AT(53.7))), { side: 1 }); }
    else {
      CAST.use(E_.men, 'na', 'open', mix(mix(pt(M, zm, meetU, meetY), [52, -132], go(t, AT(53.9), AT(54.5))), [50, -134], out), { side: 1 });
      if (!down) CAST.use(E_.par, 'fa', 'cup', mix(pt(P, zp, meetU, meetY), [50, -214], drink), { turn: -26 * drink, side: 1 });
    }
    // her hand in his; behind him, as he goes
    const hx = (P.u + H.u) / 2 - 6, hy = 704 - 150, turned = back > 0.5, wrist = [(hx - P.u) / zp * (turned ? -1 : 1), (hy - P.y) / zp];
    if (down) CAST.use(E_.par, 'fa', t > T.took && !turned ? 'fist' : 'open', turned ? [64, -152 + 3 * br] : mix([58, -138], wrist, go(t, T.left2 + 0.3, T.took)), { side: 1 });
    if (turned) CAST.reach(E_.par, 'na-fist', wrist, { side: -1 }); else CAST.lay(E_.par, 'na-fist', ...HIP);        // (when he has turned round, the other arm has her)
    const hold = go(t, T.took - 0.55, T.took), lookB = go(t, T.helen + 0.35, T.helen + 0.8); CAST.use(E_.hl2, 'fa', 'open', mix([34, -140], [-(hx - H.u) / zh, (hy - H.y) / zh], hold), { side: -1 }); CAST.nod(E_.hl2, lerp(5, -2, hold) + 4 * lookB, Math.cos(Math.PI * lookB)); CAST.nod(E_.par, lerp(0, -6, drink) + 2 * br);
    if (down) { const f = seg(t, DOWN, DOWN + 0.35), since = t - DOWN - 0.35, roll = go(since, 0, 1.1), b = since > 0 ? Math.abs(Math.sin(since * 14)) * Math.exp(-since * 5) : 0; q = put(MH - 96 + 40 * f + 46 * roll, 704 - 210 * (1 - f * f) - 4 - 16 * b, 0.95, 0.95, rot, window.PEOPLE.cup, 95 * f + 210 * roll); }
  } set('cup', q);

  // ---- his brother, the most powerful king of all
  const court = on(t, AT(59.7), AT(68.4)); ['mn2', 'aga', 'kn0', 'kn1', 'kn2'].forEach((k) => { F[k].op = court ? 1 : 0; });
  if (court) {
    const r = Math.max(0, AT(61.75) - t), rs = r > 0.5 ? 150 * (r - 0.25) : 150 * r * r; F.mn2.u -= rs; walks(E_.mn2, F.mn2, -rs, 1.03);
    const turn = go(t, T.power + 0.05, T.power + 0.5), point = go(t, T.power + 0.6, T.power + 1.0), clasp = go(t, T.king - 0.95, T.king - 0.4) * (1 - go(t, T.power - 0.1, T.power + 0.3)); face(F.aga, turn);
    CAST.use(E_.mn2, 'na', 'open', mix([48, -138], [92, -176], clasp), { side: 1 }); CAST.nod(E_.mn2, -6 * clasp + 2 * br);
    CAST.use(E_.aga, 'na', point > 0.4 ? 'point' : 'open', mix(mix([78, -140], [112, -206], clasp), [128, -222], point), { side: 1 }); CAST.nod(E_.aga, lerp(4, -7, turn) + 1.5 * br);
    [0, 1, 2].forEach((i) => { const b = go(t, T.power + 0.75 + 0.14 * i, T.power + 1.15 + 0.14 * i); CAST.nod(E_['kn' + i], [12, 14, 13][i] * b + 1.5 * Math.sin(t * 1.8 + i)); });
  }

  // ---- the ships of the kings, and the last one
  const sea = on(t, AT(64.6), T.cut); let far = ''; q = '';
  if (sea) {
    for (let i = 3; i >= 0; i--) { const u = sails(i, t); if (Math.abs(u - rot) < half + 420) q += put(u, 644 + 4 * Math.sin(t * 1.9 + i), -0.96, 0.96, rot, BODY.ship({ t, i, emblem: BODY.emblem(FLEET[i][1]), captain: FLEET[i][2], rail: Array.from({ length: 10 }, (_, k) => k + i) }), -1.2 * Math.sin(t * 1.6 + i)); }
    const land = go(t, AT(65), AT(70.2)); q = put(lerp(AC - 900, AC - 520, land), 646 + 3 * Math.sin(t * 1.7), -1.06, 1.06, rot, BODY.ship({ t, i: 5, emblem: SUN, rail: Array.from({ length: 10 }, (_, k) => k + 3), pull: 1 - go(t, AT(69.4), AT(70.4)) }), -Math.sin(t * 1.5)) + q;
    for (const [y, o, wd] of [[684, 0, 4.6], [698, 27, 3.6]]) { const d = V.sea(30 * t + o, y, rot, Math.max(AG + 610, rot - half - 80), Math.min(AC - 150 + o, rot + half + 80)); far += '<path class="clay-line" stroke-width="' + (wd + 4.4) + '" d="' + d + '"/><path class="sea" style="stroke-width:' + wd + '" d="' + d + '"/>'; }
  }
  set('fleet', q); set('sea', far); FLEET.forEach((_, i) => { const g = F['nm' + i]; g.u = sails(i, t) + 4; g.op = sea ? go(t, AT(64.9), AT(65.6)) * (1 - go(t, AT(70.2), AT(70.8))) : 0; name(E_['nm' + i], clamp(1 - Math.abs(g.u - rot) / 420)); });
  const A = F.ach; A.op = sea ? 1 : 0; F.pel.op = sea ? 1 : 0;
  if (sea) {
    const r = Math.max(0, AT(70.6) - t), rs = r > 0.5 ? 140 * (r - 0.25) : 140 * r * r; A.u -= rs; walks(E_.ach, A, -rs, 1.06);
    const toHer = between(t, T.mother - 0.35, T.father - 0.25, 0.45), toHim = go(t, T.father + 0.1, T.father + 0.5), bye = go(t, AT(77.9), AT(78.45));
    CAST.nod(E_.ach, 1.5 * br + 7 * toHer * 0.6 + 6 * toHim, Math.cos(Math.PI * toHer)); CAST.use(E_.ach, 'na', 'spear', [60, -170 + br], { turn: 0 });
    // she comes up out of the sea; he comes from his house, on his stick
    const rise = go(t, T.mother - 0.75, T.mother + 0.55), the = this.the, z = 1; V.place(the, AC - 238 - rot, 712 + 330 * (1 - rise) + 60 * bye, z, z, rise > 0.01 ? 1 : 0, 0); CAST.nod(the, lerp(-10, -4, rise) + 1.6 * br); CAST.reach(the, 'na', mix([40, -150], [112, -196 + 2 * br], go(t, T.mother + 0.4, T.mother + 1.1)), { side: 1 }); CAST.reach(the, 'fa', mix([50, -150], [104, -168 + 2 * br], go(t, T.mother + 0.5, T.mother + 1.2)), { side: 1 });
    const c = Math.max(0, T.father + 0.9 - t), cs = 118 * c; F.pel.u = AC + 262 + cs; F.pel.y += CAST.gait(E_.pel, -cs / 0.95, 44, 5) * 0.95; CAST.nod(E_.pel, lerp(6, -16, go(t, T.father + 0.2, T.father + 0.8)) + 1.2 * br);
  } else V.place(this.the, 0, 0, 1, 1, 0, 0);

  // ---- the names
  const lit = (k, ...at) => { const [a, b, from, to] = at.map(AT); F[k].op = on(t, from, to) ? go(t, from, from + 0.35) * (1 - go(t, to - 0.35, to)) : 0; name(E_[k], between(t, a, b, 0.18)); };
  F.ipar.u = F.par.u + 4; F.imen.u = F.men.u; F.ihel.u = F.hl2.u + 6;        // (at home a name goes with its owner)
  lit('ipar', OWN.paris, 52.4, 51.2, 56.9); lit('imen', 54.9, 55.8, 52.6, 56.0); lit('ihel', OWN.helen, 59.7, 57.7, 60.6); lit('iaga', OWN.king, 63.6, 61.2, 66.6); lit('iach', OWN.achilles, 72.5, 70.6, 73.0);
  F.tl.op = F.tb.op = F.tp0.op = F.tp1.op = on(t, AT(21.8), AT(29.6)) ? 1 : 0;
}
// ---- trees and the river on the plain
const TREE = (i, t) => { let s = fill('M-9 0 C-5 -50 -12 -90 -4 -130 L4 -130 C2 -90 11 -50 11 0 Z', 'glaze', RIM) + line('M-2 -96 C-20 -120 -40 -130 -52 -150 M1 -110 C18 -134 34 -146 50 -160 M0 -126 C-4 -160 2 -180 0 -206', 5); [[-60, -156], [-38, -176], [-14, -206], [14, -214], [38, -186], [58, -166], [-26, -148], [26, -152], [0, -178], [-48, -132], [48, -140]].forEach(([x, y], k) => { s += '<g transform="translate(' + x + ' ' + y + ') rotate(' + n1(k * 53 + 5 * Math.sin(t * 2 + k)) + ')">' + fill('M0 0 C-10 -8 -12 -20 0 -30 C12 -20 10 -8 0 0 Z M0 0 C8 -10 20 -12 30 0 C20 12 8 10 0 0 Z M0 0 C-8 10 -20 12 -30 0 C-20 -12 -8 -10 0 0 Z', k % 4 === 2 ? 'red' : 'glaze', RIM) + '</g>'; }); return s; };
const river = (t, rot) => { let s = ''; for (let k = 0; k < 6; k++) { let d = ''; for (let y = 306; y <= 706; y += 10) d += (d ? 'L' : 'M') + n1(X(4900 + k * 17 + 60 * ((y - 306) / 400) ** 2 + 6 * Math.sin(y * 0.055 + t * 4 + k * 0.5), rot)) + ' ' + y; s += line(d, k === 0 || k === 5 ? 4.4 : 2.4, k === 2 || k === 3 ? 'white-line' : 'glaze-line'); } return s; };

kit.scene('s2', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's2', PANEL);
    w.label.textContent = w.line.textContent = ''; w.ornU = [-9000, -9000];
    const NS = 'http://www.w3.org/2000/svg', low = document.createElementNS(NS, 'g'); w.band.querySelector('.s2-bot').after(low);       // (the pictures end at the ground line; the souls go further down than that)
    low.innerHTML = '<clipPath id="s2-low"><rect x="-9000" y="-500" width="20000" height="1277"/></clipPath><g clip-path="url(#s2-low)"><g></g></g>'; const into = low.lastChild.firstChild; let was = '';
    this.low = (s) => { if (s !== was) { into.innerHTML = s; was = s; } };
    this.the = kit.stage.querySelector('.s2-the'); w.el.men.querySelector('.shd').style.display = 'none';       // (at home he has put his shield away)
    this.places = CAST.grounds(w.band, 's2', [[N0, N1, 'night'], [TB0, TB1, 'troy']]);
  },
  render(now) {
    const t = later(now), w = this.w, [rot, s, u0, y0] = camera(now), half = Math.min(1380, 1180 / s + 260), F = {}; w.rot = rot;
    const set = (k, svg) => { const e = w.el[k]; if (e.last !== svg) { e.innerHTML = svg; e.last = svg; } };
    w.figs.forEach((f) => { const z = f.s ?? 1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, now, F, w, rot, half, set);
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0)); V.turn(w, rot); this.places(rot);
    // every man who comes down shakes the ground a little, the first ones more
    let q = 0; MEN.forEach((m, i) => { const a = t - m.t - (m.slow ? 1.4 : 0.78); if (a > 0 && a < 1) q += (m.slow ? 1 : 0.5) * Math.exp(-a * 8); });
    const sh = Math.min(1.4, q) * 3 / s ** 0.5, u = u0 + sh * Math.sin(t * 71), y = y0 + sh * 0.8 * Math.sin(t * 83 + 1), st = w.band.style;
    if (w.gradeEl) w.gradeEl.style.opacity = (0.42 * go(t, T.zeus - 0.6, T.zeus + 0.8) * (1 - go(t, T.hush + 0.5, AT(24))) + 0.5 * go(t, T.cut, T.end)).toFixed(3);
    st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});