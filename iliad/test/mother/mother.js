// Episode 1, scene 10, "The mother": its middle, on the vase. In 3D a god is only mist; on the vase she has a body, and
// her son sees her. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js), the people of iliad/ep1 (people.js,
// people_fine.js, cast.js) and their moving bodies (bodies.js), and timed by the narration of the whole scene (iliad/ep1/voice.mjs 10): t is the
// scene's own clock, the film begins at window.FROM.
//
//   It begins with a picture of the 3D scene (window.PICS.in): the light goes out of it, he is a black shape, and turns round to her, who comes out of
//   the sea like a mist (Il. 1.359). She sits down in front of him and strokes him with her hand (1.360-361). What he tells and asks for is only
//   scratched: the king leads Briseis away; the Trojans run to the ships; the king among his dead. She weeps too (1.413). "Was it for this I brought
//   you up?": the child he was stands at her other side. "So little time": the thread of his life, which breaks in scene 12. Then she is mist
//   again; he looks after her, away from us, and the light comes back (window.PICS.out).
//   u 0 Achilles   TU his mother   to the right the sea, to the left the ships
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, FROM = window.FROM, PICS = window.PICS;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180, setT = (el, s) => el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), on = (t, a, b) => t >= a && t < b;
const mix = (a, b, p) => (Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], p)) : lerp(a, b, p));
// a movement from place to place: [where first], then [when it begins, where to, how long it takes]
const moves = (t, first, ...K) => K.reduce((v, [a, to, d = 0.7]) => mix(v, to, go(t, a, a + d)), first);

// ---------------------------------------------------------------- when things happen (the words: from the pauses in the voice)
const T = { drain: 25.33, mist: 25.5, rises: 26.0, turns: 26.25, kneels: 27.05, why: 28.18, hide: 31.14, tell: 33.37, talks: 38.95, debt: 48.9, knees: 51.62, troy: 54.97, die: 58.1, king: 61.6, still: 63.855,
  child: 66.085, raised: 68.405, tears: 71.715, pain: 73.745, little: 75.065, goes: 79.315, stay: 81.86, keep: 83.4, fight: 84.35, away: 85.105, dark: 85.525, light: 85.825, end: 86.425 };
// The times typed below were written before three of her and his lines got longer ("Mother, Zeus…", "what good their king does them", "Stay by your ships"): so much later they are now.
const LATE = (t) => t + (t < 50 ? 0 : t < 60 ? 0.3 : t < 62.5 ? 0.51 : t < 80.7 ? 0.725 : t < 99 ? 1.975 : 0);

// ---------------------------------------------------------------- who is where
const G = 704, Z = 1.12, TZ = 1.04, TU = 168, SHIPS = [-520, -905, -1290];
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
const at = (u, y, rot) => { const th = clamp((u - rot) / V.R, -1.5, 1.5); return n1(V.CX + V.R * Math.sin(th)) + ' ' + n1(V.cy(y, Math.cos(th))); };
const put = (u, y, sx, sy, rot, svg, r = 0, op = 1) => { const c = Math.cos(clamp((u - rot) / V.R, -1.5, 1.5)); return op < 0.01 ? '' : '<g transform="translate(' + at(u, y, rot) + ')' + (r ? ' rotate(' + n1(r) + ')' : '') + ' scale(' + (sx * c).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + svg + '</g>'; };
const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round';

// ---- what is only spoken of: the clay itself in the shape of a man, with a thin edge, and the lines in him dark
// (light parts, as a woman's face or blond hair, have dark lines on them: what a light shape closes up over; the others have clay ones on black)
const filter = (id, out, inn, fat) => '<filter id="s10-' + id + '" filterUnits="userSpaceOnUse" x="-300" y="-420" width="600" height="480" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="' + out + '" result="a"/><feMorphology in="SourceAlpha" operator="erode" radius="' + inn + '" result="b"/>' +
  '<feFlood style="flood-color:var(--accent)" result="clay"/><feComposite in="clay" in2="a" operator="in" result="body"/><feFlood flood-color="#17110E" result="dark"/><feComposite in="a" in2="b" operator="out" result="c"/><feComposite in="dark" in2="c" operator="in" result="edge"/>' +
  '<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0.09  0 0 0 0 0.067  0 0 0 0 0.055  6 0 -6 0 -3.1" result="l"/>' +
  '<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 20 0 0 -14.8" result="w"/><feMorphology in="w" operator="dilate" radius="2.4" result="w1"/><feMorphology in="w1" operator="erode" radius="2.4" result="w2"/><feComposite in="w2" in2="w" operator="out" result="w3"/><feComposite in="dark" in2="w3" operator="in" result="w4"/>' +
  '<feMerge result="l1"><feMergeNode in="l"/><feMergeNode in="w4"/></feMerge>' + (fat ? '<feMorphology in="l1" operator="dilate" radius="' + fat + '" result="l2"/>' : '<feOffset in="l1" result="l2"/>') + '<feComposite in="l2" in2="b" operator="in" result="lines"/><feMerge><feMergeNode in="body"/><feMergeNode in="lines"/><feMergeNode in="edge"/></feMerge></filter>';
const GHOST = filter('ghost', 1.5, 1.1) + filter('kid', 2, 1.2, 0.35), ghost = (s, id = 'ghost') => '<g filter="url(#s10-' + id + ')">' + s + '</g>';      // (kid: for one who is drawn small)

// ================================================================ Achilles on the wet sand, as he sits in scene 11; his near arm comes before her
const NA = [[24, -206], [56, -176], [88, -196], 12], FA = [[-14, -207], [18, -186], [52, -176], 11.5];
const TEAR = '<g class="tear" style="opacity:0"><path class="white" d="M0 -4 C-2.4 0 -3 3.4 0 4.4 C3 3.4 2.4 0 0 -4 Z" style="stroke:var(--ground);stroke-width:.9"/></g>';
const crying = (svg, n = 2) => svg.replace(/(<g[^>]*class="hd"[^>]*>)([\s\S]*)$/, (_, a, b) => { let deep = 1, k = 0; while (deep) { const i = b.indexOf('<g', k), j = b.indexOf('</g>', k); if (i >= 0 && i < j) { deep++; k = i + 2; } else { deep--; k = j + 4; } } return a + b.slice(0, k - 4) + TEAR.repeat(n) + b.slice(k - 4); });      // (the tears are in his head, over everything else in it)
// her veil hangs from her head over the one on her back; as she bows so low here, its end is seen, and gets a hem like the other's
const hemmed = (svg) => svg.replace(/<path[^>]*d="M23 -53 C8 -52[^>]*\/>/, (m) => fill('M-39 23 L-36.5 35 L-31 26 L-26.5 37 L-21.5 27 L-17 36 L-12.8 18 L-24 8 Z', 'white') + line('M-39 23 L-36.5 35 L-31 26 L-26.5 37 L-21.5 27 L-17 36 L-13 20', 1.9) + line('M-37.6 19 L-35.4 27 L-30.6 19 L-26.3 29 L-21.6 20 L-17.6 28', 1.6, 'red-line') + m);
const sitting = () =>fill('M-74 0 C-70 -16 -58 -30 -44 -34 C-20 -40 24 -36 44 -26 C54 -18 60 -8 62 0 Z', 'red', INK) + line('M-58 -4 C-52 -18 -42 -26 -32 -30 M-34 -3 C-30 -16 -22 -24 -12 -28 M28 -4 C28 -14 24 -22 16 -28', 1.4) + CAST.sitLeg([6, -30], [58, -92], [90, -12]) +
  '<g class="tr">' + CAST.arm('fa', ...FA, 'open') + crying(CAST.achilles({ plain: true, kneel: false, hang: true, frown: true, no: ['na', 'fa', 'w-legs', 'skirt'] })) + '</g>' + CAST.sitLeg([-4, -26], [64, -45], [134, -13]) + fill('M-26 -46 C-10 -54 14 -56 30 -54 C42 -50 46 -38 44 -24 C22 -13 -10 -10 -28 -14 C-34 -24 -32 -38 -26 -46 Z', 'red', INK) +
  line('M-16 -48 C-18 -36 -18 -26 -14 -15 M-2 -52 C-2 -40 0 -26 4 -14 M12 -54 C16 -42 20 -28 22 -18 M25 -53 C31 -44 34 -34 34 -22', 1.3);
const nearArm = () => '<g class="tr">' + ['open', 'fist'].map((h) => CAST.arm('na-' + h, ...NA, h)).join('') + '</g>';

// ================================================================ the sea at his feet, the mist, the ships on the sand
const HULL = (() => { const s = BODY.ship({ rail: [] }); return s.slice(s.lastIndexOf('<path', s.indexOf('M-206 -22')), s.lastIndexOf('<path', s.indexOf('M196 -46'))); })();
const ashore = () => [-132, -36, 60, 148].map((x) => fill('M' + (x - 6) + ' 22 H' + (x + 6) + ' L' + (x + 8) + ' 67 H' + (x - 8) + ' Z', 'glaze', RIM) + line('M' + (x - 6) + ' 34 L' + (x - 24) + ' 67', 4.6)).join('') + line('M150 -8 V-62 M141 -74 L150 -61 L159 -74', 5) + line('M-172 -34 L196 -71', 7) +
  fill('M-128 -48 C-60 -62 40 -72 126 -76 C134 -72 134 -64 126 -60 C40 -54 -60 -44 -128 -34 C-134 -38 -134 -44 -128 -48 Z', 'white', INK) + line('M-100 -51 l3 14 M-60 -56 l3 15 M-20 -60 l3 15 M20 -64 l3 15 M60 -67 l3 15 M100 -71 l3 14', 2.6, 'red-line') + HULL;
const EDGE = 118;                                                        // where the water begins
const LINES = [[672, 5, 116, 15, 2.4], [688, 7, 84, -12, 3.2], [699, 6, 98, 18, 3.8]];      // [y, height, length of the waves, their speed, width]: the first behind her, the others before her
function waves(t, rot, half, which, wet) {
  let s = ''; const a = Math.max(EDGE, rot - half - 40), b = Math.min(1500, rot + half + 40); if (b <= a || wet < 0.01) return '';
  which.forEach((k) => {
    const [y0, h, len, v, w] = LINES[k], from = EDGE + [46, 14, 0][k], y = (u) => { const p = eio(seg(u, from, from + 90)), q = ((u - v * t) / len % 1 + 1) % 1; return lerp(703, y0, p) - h * p * (q < 0.7 ? Math.sin(Math.PI * q / 0.7) ** 1.3 : -0.25 * Math.sin(Math.PI * (q - 0.7) / 0.3)); };
    if (b <= from) return; let d = ''; for (let u = Math.max(a, from); u <= b; u += 4) d += (d ? ' L' : 'M') + at(u, y(u), rot);
    if (k) { let g = ''; for (let u = b; u > Math.max(a, from); u -= 12) g += ' L' + at(u, 705, rot); s += fill(d + g + ' L' + at(Math.max(a, from), 705, rot) + ' Z', 'clay'); }
    s += line(d, n1(w));
  });
  if (which.length > 1) { let d = ''; for (let u = Math.max(a, EDGE + 6); u <= b; u += 8) d += (d ? ' L' : 'M') + at(u, 705.2, rot); s += line(d, 3); }      // (the ground again, over what the water hides of her)
  return wet < 1 ? '<g opacity="' + wet.toFixed(3) + '">' + s + '</g>' : s;
}
// k: how much of it there is; c: its middle; high: how far it has gone up
function mist(t, rot, k, c, high) {
  if (k < 0.01) return ''; let s = '';
  for (let i = 0; i < 9; i++) {
    const y = 694 - (24 + 7 * high) * i, kk = clamp(k * 1.7 - 0.09 * i); if (kk < 0.02) continue;
    const half = (92 - 5.5 * i + 16 * hash(i, 3)) * (0.35 + 0.65 * kk), m = c + 26 * (hash(i, 5) - 0.5) + 13 * Math.sin(t * 0.9 + i * 1.9), dir = i % 2 ? 1 : -1; let d = '';
    for (let j = 0; j <= 30; j++) { const p = j / 30 * 2 - 1; d += (d ? ' L' : 'M') + at(m + p * half, y + (4 + 0.7 * i) * Math.sin(p * 5.2 + t * 2.1 * dir + i * 1.3), rot); }
    const e = m + dir * half, ey = y + (4 + 0.7 * i) * Math.sin(dir * 5.2 + t * 2.1 * dir + i * 1.3); let q = '';      // (its end rolls itself up)
    for (let j = 0; j <= 26; j++) { const a = Math.PI / 2 - dir * 0 - j / 26 * 2.3 * Math.PI, r = (13 - i * 0.6) * (1 - 0.8 * j / 26); q += (q ? ' L' : 'M') + at(e + dir * Math.cos(a) * r, ey - 13 + i * 0.6 + Math.sin(a) * r, rot); }
    s += '<g opacity="' + (kk * (0.95 - 0.05 * i)).toFixed(3) + '">' + line(d, n1(4.4 - 0.2 * i), 'white-line') + line(q, n1(3.6 - 0.2 * i), 'white-line') + '</g>';
  }
  return s;
}

// ================================================================ what he asks for: the Trojans run past the two of them to the ships, and strike
const RUN = 285, FIGHT = [{ who: 'hector', to: -385, hit: LATE(58.58), man: 0 }, { who: 'trojan', i: 1, to: -640, hit: LATE(59.13), man: 3 }, { who: 'trojan', i: 4, to: -900, hit: LATE(59.58), man: 6 }];
function battle(t, rot) {
  if (!on(t, T.troy - 0.4, T.still + 0.8)) return ''; let s = '';
  const dead = 1 - go(t, T.still, T.still + 0.6), here = go(t, T.die - 0.6, T.die - 0.1), left = 1 - go(t, T.king - 0.75, T.king - 0.25);
  FIGHT.forEach((f, k) => { s += put(f.to - 148, G, 1.06, 1.06, rot, ghost(BODY.slain(f.man, t - f.hit, { t: t + k })), 0, here * dead); });
  FIGHT.forEach((f, k) => {
    const come = f.hit - 0.32, r = Math.max(0, come - t), run = clamp(r / 0.3), p = eio(seg(t, f.hit - 0.2, f.hit)), o = { d: 9000 - RUN * r, m: run, t: t + k, ...BODY.stab(p * (1 - 0.6 * go(t, f.hit + 0.25, f.hit + 0.8)), 1 - p) };
    s += put(f.to + RUN * r, G, -1.06, 1.06, rot, ghost(f.who === 'hector' ? BODY.hector(o) : BODY.trojan(f.i, o)), 0, left * go(t, T.troy - 0.4, T.troy));
  });
  return s;
}
// ---- what he tells her: the king leads her away, against her will (1.348): she looks back, and her hand stays behind
const LEADS = () => CAST.agamemnon({ no: ['kst', 'na'], add: CAST.arm('na', [-20, -192], [-52, -164], [-88, -152], 14, 'fist') }), LED = () => CAST.briseis() + CAST.arm('na', [-13, -176], [-40, -152], [-74, -166], 9.4, 'open', true);
function told(t, F, E) {
  const k = go(t, T.talks + 0.45, T.talks + 1.1) * (1 - go(t, 47.1, 47.9)), way = 44 * Math.max(0, t - T.talks - 0.9), bob = (f) => 2.4 * Math.abs(Math.sin(t * 3.6 + f));
  F.leads.op = F.led.op = k; if (k < 0.01) return; F.leads.u = -290 - way; F.led.u = -180 - way; F.leads.y = G - bob(0); F.led.y = G - bob(1.4);
  CAST.nod(E.led, moves(t, 2, [40.55, -5, 0.6], [45.4, 9, 0.9]), moves(t, 1, [40.35, -1, 0.5])); CAST.reach(E.led, 'na', moves(t, [-52, -128], [40.45, [-80, -182], 0.7], [45.4, [-74, -158], 0.9]), { side: -1 });
}
// ---- and what the Achaeans have of their king: he stands alone among them, and looks from one to the other
function alone(t, F, E) {
  F.king.op = go(t, T.king - 0.35, T.king + 0.35) * (1 - go(t, T.still, T.still + 0.6)); CAST.nod(E.king, moves(t, 0, [T.king + 0.25, 15, 0.5], [T.king + 0.95, 11, 0.5]), moves(t, 1, [T.king + 0.85, -1, 0.45]));
}

const SPINDLE = line('M0 -34 V30', 4.4) + fill('M-15 8 C-15 2 15 2 15 8 C12 17 -12 17 -15 8 Z', 'red', INK) + fill('M-9 -30 C-12 -16 -9 -4 0 2 C9 -4 12 -16 9 -30 C5 -34 -5 -34 -9 -30 Z', 'white', INK) + line('M-9 -26 L9 -21 M-10 -19 L10 -14 M-10 -12 L9 -8 M-7 -5 L6 -2', 1.2);      // (scene 12's)
const word = (k, u, y, w) => ({ k, u, y, s: 1.1, svg: V.inscr(w), name: true }), RAW = (k, svg = '') => ({ k, u: 0, raw: true, svg });
const PANEL = {
  cap: '',
  figs: () => [
    RAW('defs', '<defs>' + GHOST + '<clipPath id="s10-sea"><rect x="-300" y="-500" width="600" height="500"/></clipPath><clipPath id="s10-floor"><rect x="-300" y="-500" width="700" height="501"/></clipPath></defs>'),
    ...SHIPS.map((u, i) => ({ k: 'sh' + i, u, y: G - 67 * 1.1, s: 1.1, svg: ashore() })), { k: 'leads', u: -290, flip: true, s: 1.08, svg: ghost(LEADS()) }, { k: 'led', u: -180, flip: true, s: 1.02, svg: ghost(LED()) }, RAW('fight'), { k: 'king', u: -672, s: 1.1, svg: ghost(CAST.agamemnon({ plain: true })) }, RAW('far'), RAW('thread'),
    { k: 'kid', u: TU + 122, flip: true, s: 0.58, svg: ghost(CAST.achilles({ kneel: false, hang: true, no: ['na'], add: CAST.arm('na', [24, -206], [58, -214], [92, -246], 12, 'open') }), 'kid') },
    { k: 'ach', u: 0, s: Z, svg: '<g clip-path="url(#s10-floor)">' + sitting() + '</g>' }, { k: 'the', u: TU, flip: true, s: TZ, svg: '<g clip-path="url(#s10-sea)">' + crying(hemmed(CAST.thetis())) + '</g>' }, { k: 'arm', u: 0, s: Z, svg: nearArm() }, RAW('near'), RAW('mist'),
    word('iach', -112, 470, 'АХИЛЛЭС'), word('ithe', TU + 112, 470, 'ТЭТИС'),
  ],
};

// ---------------------------------------------------------------- the camera: [from, to, from what, to what] each [turn of the vase, scale, u in the middle, y in the middle]
const cam = (r, s, y, u = r) => [r, s, u, y], PIC = cam(104, 2.62, 547);    // (PIC: he is as large as in the 3D picture, and in the same place)
const VIEWS = [[0, 26.75, PIC, PIC], [26.75, 28.3, 0, cam(78, 2.42, 553)], [28.3, 30.75, 0, cam(82, 2.55, 552)], [30.75, 32.0, 0, cam(88, 4.3, 528)], [32.0, 35.25, 0, cam(88, 4.6, 526)],
  [35.25, 38.7, 0, cam(86, 4.8, 527)], [38.7, 40.05, 0, cam(-92, 1.72, 543)], [40.05, 43.0, 0, cam(-128, 1.8, 543)], [43.0, 47.23, 0, cam(-190, 1.95, 543)], [47.23, 48.43, 0, cam(34, 3.3, 545)], [48.43, 50.93, 0, cam(40, 3.5, 543)], [50.93, 52.03, 0, cam(86, 2.95, 585)], [52.03, 54.03, 0, cam(90, 3.05, 585)],
  [54.03, 55.33, 0, cam(150, 1.5, 541)], [55.33, 58.03, 0, cam(-560, 1.5, 541)], [58.03, 60.53, 0, cam(-700, 1.56, 543)], [60.53, 61.73, 0, cam(-704, 2.16, 562)], [61.73, 62.83, 0, cam(-700, 2.26, 562)], [62.83, 64.13, 0, cam(80, 2.5, 552)], [64.13, 65.13, 0, cam(82, 2.56, 552)],
  [65.13, 66.13, 0, cam(116, 4.2, 505)], [66.13, 67.33, 0, cam(116, 4.35, 505)], [67.33, 68.53, 0, cam(140, 2.3, 552)], [68.53, 70.53, 0, cam(144, 2.38, 552)], [70.53, 71.63, 0, cam(84, 4.5, 530)], [71.63, 74.13, 0, cam(82, 4.3, 540)], [74.13, 76.23, 0, cam(66, 1.62, 512)], [76.23, 78.03, 0, cam(66, 1.5, 512)],
  [78.03, 79.43, 0, cam(94, 2.3, 545)], [79.43, 80.93, 0, cam(96, 2.36, 543)], [80.93, 83.13, 0, PIC], [83.13, 99, 0, PIC]].map(([a, b, ...v]) => [LATE(a), LATE(b), ...v]);
VIEWS.forEach((v, i) => { if (!v[2]) v[2] = VIEWS[i - 1][3]; });
const camera = (t) => { const [a, b, P, Q] = VIEWS.findLast((v) => t >= v[0]), p = eio(seg(t, a, b)), z = mix(P, Q, p); z[1] = Math.exp(lerp(Math.log(P[1]), Math.log(Q[1]), p)); return z; };

// ---------------------------------------------------------------- how they move
function name(el, lit) {
  const s = el.querySelector('text').style;
  s.paintOrder = 'stroke'; s.stroke = lit > 0.02 ? 'var(--lit,#F1E6D2)' : 'var(--accent)'; s.strokeWidth = (lit > 0.02 ? 3.4 * lit + 0.6 : 5).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
// where a point of a head is on the vase (g: the figure's place)
const inHead = (el, g, x, y) => { const h = el.querySelector('.hd').getCTM(), o = el.getCTM(), p = new DOMPoint(x, y).matrixTransform(o.inverse().multiply(h)); return [g.u + g.sx * p.x, g.y + g.sy * p.y]; };
// CAST.reach, but nothing in it jumps: k: the elbow's side, 1 to -1, between them it swings through; w: how far the hand keeps its own angle (to), instead of the forearm's
const bend = (el, c, b, to, w = 1, k = 1) => {
  const g = el.querySelector('.' + c), num = (s) => s.split(' ').map(Number), a = num(g.dataset.a), [l1, l2] = num(g.dataset.l), dx = b[0] - a[0], dy = b[1] - a[1], r = Math.hypot(dx, dy) || 1, d = clamp(r, Math.abs(l1 - l2) + 1, l1 + l2 - 0.4);
  const q = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el2 = [-1, 1].map((s) => [a[0] + l1 * Math.cos(Math.atan2(dy, dx) + s * q), a[1] + l1 * Math.sin(Math.atan2(dy, dx) + s * q)]);
  const e = mix(el2[0], el2[1], (k + 1) / 2), h = [a[0] + dx * d / r, a[1] + dy * d / r], own = Math.atan2(h[1] - e[1], h[0] - e[0]) / RAD, off = ((to - own) % 360 + 540) % 360 - 180;
  CAST.lay(el, c, a, e, h, own + off * w);
};
const hangs = (el, c, x = 0) => { const g = el.querySelector('.' + c), [ax, ay] = g.dataset.a.split(' ').map(Number), [l1, l2] = g.dataset.l.split(' ').map(Number); return [ax + x, ay + l1 + l2 - 1]; };      // (where a hand is when the arm hangs down: through there it goes to the other side)
// tears: [when, how long], each runs from the eye down the cheek
const weeps = (el, t, list) => el.querySelectorAll('.tear').forEach((e, k) => { const w = list.filter((_, i) => i % 2 === k).findLast(([a]) => t >= a), p = w ? seg(t, w[0], w[0] + w[1]) : 0; e.style.opacity = p > 0 && p < 1 ? Math.min(1, p * 8, (1 - p) * 6).toFixed(3) : 0; setT(e, 'translate(' + n1(15.5 - 3.6 * p + 1.2 * Math.sin(p * 5)) + ' ' + n1(-24 + 20 * p * p) + ') scale(' + n1(0.75 + 0.35 * Math.min(1, p * 4)) + ')'); });

function anim(t, F, w, rot, half, set) {
  const E = w.el, br = Math.sin(t * 2.1), show = (ks, v) => ks.forEach((k) => { F[k].op = v ? 1 : 0; }), sea = go(t, T.drain, T.drain + 0.5);
  show(['sh0', 'sh1', 'sh2'], on(t, 34, LATE(66.23)));     // (they come and go while only the faces are seen)
  told(t, F, E); alone(t, F, E); set('fight', battle(t, rot)); set('far', waves(t, rot, half, [0], sea)); set('near', waves(t, rot, half, [1, 2], sea));

  // ---- Achilles. He turns to her out of the 3D picture, and at the end after her, away from us
  const A = F.ach, a = E.ach, round = 1 - 0.14 * (1 - go(t, T.turns, T.turns + 0.6)) - 0.14 * go(t, T.away, T.away + 0.5); A.sx *= round; F.arm.sx = A.sx;
  A.op = F.arm.op = go(t, T.drain + 0.64, T.drain + 0.8) * (1 - go(t, T.dark + 0.24, T.dark + 0.4));                  // (under the black shape, which has the same outline)
  const lean = moves(t, 19, [T.turns, 9], [29.6, 15, 0.9], [T.hide, 8, 0.8], [37.35, 14, 1.0], [T.talks, 5], [42.6, 8, 0.8], [43.8, 4, 0.8], [45.4, 15, 0.9], [T.debt - 0.5, 1, 0.6], [T.knees - 0.45, 23, 0.7], [T.troy - 0.35, 3, 0.6], [T.still - 0.2, 12], [T.child, 15, 1], [T.tears - 0.2, 9, 0.8], [T.little, 14, 1.2], [T.goes - 0.1, 5, 0.9], [T.fight + 0.1, 9, 0.7], [T.away, 21, 0.6]) + 0.7 * br;
  const head = moves(t, 16, [T.turns + 0.25, -15], [29.5, 15, 0.9], [T.hide + 0.05, -15, 0.8], [35.95, -9, 0.5], [37.35, 13, 1.0], [T.talks + 0.1, -9], [40.05, -4], [42.6, -11, 0.6], [43.7, -2, 0.6], [44.5, -9, 0.6], [45.4, 15, 0.9], [T.debt - 0.5, -12, 0.6], [T.knees - 0.3, -20, 0.6], [T.troy - 0.3, -6, 0.5], [T.still - 0.3, 7], [T.child, 15, 1.1], [T.tears - 0.2, -13, 0.8], [T.little, 9, 1.4], [T.goes - 0.1, -21, 0.9], [T.keep, -18], [T.away - 0.2, 20, 0.7]) + 0.8 * br;
  a.querySelectorAll('.tr').forEach((g) => setT(g, 'translate(2 100) rotate(' + n1(lean) + ' 0 -128)')); E.arm.querySelectorAll('.tr').forEach((g) => setT(g, 'translate(2 100) rotate(' + n1(lean) + ' 0 -128)')); CAST.nod(a, head);
  const s = Math.sin(lean * RAD), c = Math.cos(lean * RAD), K = (x, y) => { const p = x - 2, q = y - 100 + 128; return [p * c + q * s, -p * s + q * c - 128]; };       // (a point beside him, in the measure of his body)
  const LAP = K(76, -68), KNEE = K(84, -100), HERS = K((TU - 34) / Z, -50 / Z), HERS2 = K((TU - 26) / Z, -62 / Z);
  const na = moves(t, LAP, [T.talks + 0.2, [92, -196]], [40.55, [84, -166]], [42.5, [96, -206], 0.6], [43.6, [84, -158], 0.6], [44.4, [98, -188], 0.6], [45.3, LAP, 0.9], [T.debt - 0.35, [70, -252], 0.5], [LATE(50.23), [88, -214], 0.6], [T.knees - 0.35, HERS, 0.55], [T.troy - 0.35, [100, -212], 0.45], [T.still - 0.3, LAP], [T.goes, HERS2, 0.8], [T.goes + 2.3, [96, -190], 0.8], [T.fight + 0.2, [100, -198], 0.5], [T.away, LAP, 0.5]);
  const DOWN = hangs(a, 'fa', 6), fa = moves(t, KNEE, [T.talks + 0.55, DOWN, 0.4], [T.talks + 0.88, [-92, -212], 0.6], [45.0, DOWN, 0.5], [45.42, KNEE, 0.55], [T.knees - 0.25, HERS2, 0.55], [T.troy - 0.2, KNEE, 0.6]);
  const fist = on(t, 45.7, T.debt - 0.2) || on(t, LATE(55.63), T.still), rests = eio(clamp(1 - Math.hypot(na[0] - LAP[0], na[1] - LAP[1]) / 60)), aims = go(t, T.debt - 0.3, T.debt + 0.2) * (1 - go(t, LATE(50.18), LATE(50.78)));      // (rests: his hand hangs over his shin; aims: it points to Zeus)
  CAST.use(E.arm, 'na', fist ? 'fist' : 'open', na); bend(E.arm, 'na-' + (fist ? 'fist' : 'open'), na, aims > rests ? -58 : 74, Math.max(aims, rests));
  bend(a, 'fa', fa, 62, 1 - go(t, T.talks + 0.55, T.talks + 0.9) + go(t, 45.4, 45.85));
  weeps(a, t, [[29.3, 1.8], [30.4, 1.6], [33.0, 1.9], [34.2, 1.6], [37.2, 1.9], [45.6, 1.8], [46.7, 1.6], [63.83, 1.8], [66.03, 1.8], [69.73, 1.7]].map(([a, d]) => [LATE(a), d]));      // ("Child, why are you crying?"; the last one is wiped away at "without tears")

  // ---- his mother: she rises out of the sea; sits down in front of him; is there; and goes again
  const M = F.the, e = E.the, up = go(t, T.rises, T.rises + 1.0), off = go(t, T.fight + 0.15, T.away + 0.45), kn = go(t, T.kneels, T.kneels + 0.85) * (1 - go(t, T.goes - 0.15, T.goes + 0.75)), here = up * (1 - off);
  M.op = clamp(here * 1.5); M.u = TU + 34 * (1 - go(t, T.rises + 0.5, T.kneels + 0.7)) - 34 * go(t, T.goes - 0.1, T.goes + 0.8) + 104 * go(t, T.fight + 0.1, T.away + 0.4); M.y = G + 120 * (1 - up) + 130 * off * off; this.clip.setAttribute('height', n1(500 + (G - M.y) / TZ));
  const k = CAST.kneel(e, kn, moves(t, 9, [T.hide - 0.2, 14], [T.talks, 9], [T.child - 0.2, 15], [T.raised - 0.2, 5], [T.tears - 0.3, 14], [T.little, 9]) + 0.5 * br), her = (U, y) => k.at((M.u - U) / TZ, (y - M.y) / TZ);
  const kid = go(t, T.raised - 0.2, T.raised + 0.5) * (1 - go(t, T.tears - 0.75, T.tears - 0.15)), look = moves(t, 1, [T.raised + 0.15, -1, 0.45], [T.tears - 0.8, 1, 0.45]);
  CAST.nod(e, moves(t, 4, [T.kneels, 9], [T.hide, 5], [37.5, 11, 1.0], [40.25, -4], [43.2, 3, 0.8], [45.8, 12], [T.debt - 0.3, 0], [T.knees, 12], [T.troy, -3], [T.still, 15, 0.9], [T.child, 10], [T.raised, 14], [T.tears, 7], [T.little + 0.3, 14, 1.2], [T.goes, 17], [T.fight, 10]) + 0.7 * br, look);
  const CH = inHead(a, A, 6, -12), CHIN = inHead(a, A, 14, -2), HAIR = inHead(a, A, -8, -50), own = inHead(e, M, 12, -2);
  const cheek = [CH[0] + 19, CH[1] + 15], chin = [CHIN[0] + 12, CHIN[1] + 15], hair = [HAIR[0] + 24, HAIR[1] + 2], shoulder = [A.u + Z * 44, G - Z * 104], hand = [A.u + Z * 74, G - Z * 78], lap = [M.u - 38, G - 62], breast = [A.u + Z * 40, G - Z * 82];
  const stroke = 7 * Math.sin((t - T.why) * 2.4) * between(t, T.why, 30.9), comb = 9 * Math.sin((t - T.child) * 2.2) * between(t, T.child - 0.2, T.raised);
  const wipe = go(t, T.tears + 0.5, T.tears + 1.1), W = [cheek[0] + 2 + 3 * wipe, cheek[1] - 5 + 8 * wipe];
  const right = moves(t, her(M.u - 46, 560), [T.kneels + 0.45, her(cheek[0], cheek[1] + stroke), 0.7], [T.hide - 0.15, her(...chin), 0.6], [T.talks, her(...hand), 0.8], [T.child - 0.45, her(hair[0] - 3, hair[1] + comb), 0.8], [T.raised + 0.1, her(...shoulder), 0.8], [T.tears - 0.2, her(...W), 0.7], [T.pain - 0.1, her(...breast), 0.7], [T.little + 0.5, her(...cheek), 0.9], [T.stay - 0.35, her(...shoulder), 0.6], [T.keep - 0.5, her(...hair), 0.8], [T.fight + 0.05, her(M.u - 78, 520), 0.8]);
  const LOW = hangs(e, 'fa', 4), left = moves(t, her(M.u - 40, 610), [T.kneels + 0.6, her(...shoulder), 0.8], [T.talks + 2.6, her(own[0] - 3, own[1] + 15), 0.9], [T.debt - 0.4, her(...lap), 0.8], [T.still, her(own[0] - 3, own[1] + 15), 0.9], [T.child - 0.3, her(...shoulder), 0.9], [T.raised - 0.1, LOW, 0.45], [T.raised + 0.28, her(M.u + 58, 574), 0.55], [T.tears - 0.7, LOW, 0.45], [T.tears - 0.32, her(...lap), 0.55], [T.goes, her(...shoulder), 0.8], [T.fight, her(M.u - 60, 560), 0.8]);
  const tn = moves(t, 10, [T.kneels + 0.45, 2], [T.hide - 0.15, -38, 0.6], [T.talks, 20], [T.child - 0.45, -6], [T.raised + 0.1, 24], [T.tears - 0.2, -16], [T.pain - 0.1, 6], [T.little + 0.5, 0], [T.stay - 0.35, 24, 0.6], [T.keep - 0.5, 10], [T.fight, -14]), tl = moves(t, 30, [T.talks + 2.6, -62, 0.9], [T.debt - 0.4, 24, 0.8], [T.still, -62, 0.9], [T.child - 0.3, 24, 0.9], [T.raised, 150, 0.7], [T.tears - 0.6, 24, 0.7]);
  CAST.reach(e, 'na', right, { turn: tn - k.r }); bend(e, 'fa', left, tl - k.r, 1, 1 - 2 * go(t, T.raised + 0.2, T.raised + 0.44) * (1 - go(t, T.tears - 0.4, T.tears - 0.16)));
  weeps(e, t, [[63.73, 2.0], [64.83, 1.9], [66.13, 1.9], [66.83, 1.8], [75.23, 1.9], [76.83, 1.9]].map(([a, d]) => [LATE(a), d]));
  F.kid.op = kid; F.kid.y = G - 2;

  // ---- the thread of his life
  const th = go(t, T.little - 0.1, T.little + 0.7) * (1 - go(t, T.goes - 0.5, T.goes)), Y = lerp(384, 446, seg(t, T.little, T.goes)); set('thread', th > 0.01 ? put(4, 0, 1, 1, rot, line('M0 250 V' + n1(Y - 34), 2.8), 0, th) + put(4, Y, 1.1 * (0.92 + 0.08 * Math.cos(t * 30)), 1.1, rot, SPINDLE, 4 * Math.sin(t * 3), th) : '');

  // ---- the mist out of which she comes, and into which she goes
  const m0 = go(t, T.mist, T.mist + 0.6) * (1 - go(t, T.rises + 0.55, T.kneels + 0.6)), m1 = go(t, T.fight - 0.1, T.away + 0.1) * (1 - go(t, T.dark + 0.1, T.light + 0.4)); set('mist', mist(t, rot, m0, TU + 46,seg(t, T.mist, T.kneels)) + mist(t, rot, m1, TU + 30, seg(t, T.fight, T.light)));

  // ---- the names
  const lit = (q, x, y, from, to) => { F[q].op = on(t, from, to) ? go(t, from, from + 0.35) * (1 - go(t, to - 0.35, to)) : 0; name(E[q], between(t, x, y, 0.18)); };
  lit('ithe', T.kneels, T.kneels + 1.3, T.kneels - 0.1, 30.9); lit('iach', T.why, T.why + 1.2, T.kneels + 0.4, 30.9);
}

kit.scene('s10', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's10', PANEL);
    w.label.textContent = w.line.textContent = ''; w.ornU = [-9000, -9000]; this.clip = kit.stage.querySelector('#s10-sea rect');
    // the two pictures of the 3D scene, and he by himself, cut out of each
    this.pics = ['in', 'out'].map((k) => { const e = kit.h('<div style="position:absolute;inset:0;display:none">' + ['all', 'him'].map((c) => '<img class="' + c + '" src="' + PICS[k][c] + '" style="position:absolute;inset:0;width:100%;height:100%">').join('') + '</div>'); kit.stage.append(e); return e; });
  },
  render(now) {
    const t = now + FROM, w = this.w, [rot, s, u0, y0] = camera(t), half = Math.min(1380, 1180 / s + 260), F = {}; w.rot = rot;
    const set = (k, svg) => { const e = w.el[k]; if (e.last !== svg) { e.innerHTML = svg; e.last = svg; } };
    w.figs.forEach((f) => { const z = f.s ?? 1; F[f.k] = { u: f.u, y: f.y ?? G, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, F, w, rot, half, set);
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
    w.orn.forEach((el) => V.place(el, 0, G, 1, 1, 0)); V.turn(w, rot);
    // the light goes out of the first picture, round him and then of himself; and comes back into the last one the other way round
    const lay = (el, all, him, dark) => { el.style.display = him > 0.004 || all > 0.004 ? '' : 'none'; el.querySelector('.all').style.opacity = all.toFixed(3); const h = el.querySelector('.him').style; h.opacity = him.toFixed(3); h.filter = 'brightness(' + lerp(1, 0.13, dark).toFixed(3) + ') saturate(' + lerp(1, 0.4, dark).toFixed(3) + ')'; };
    lay(this.pics[0], 1 - go(t, T.drain, T.drain + 0.62), 1 - go(t, T.drain + 0.72, T.drain + 1.12), go(t, T.drain, T.drain + 0.6));
    lay(this.pics[1], go(t, T.light, T.end - 0.03), go(t, T.dark, T.dark + 0.32), 1 - go(t, T.light, T.end - 0.05));
    if (w.gradeEl) w.gradeEl.style.opacity = (0.2 * between(t, T.little, T.goes, 0.9) + 0.16 * between(t, T.king - 0.4, T.still + 0.4, 0.6)).toFixed(3);
    const st = w.band.style; st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * X(u0, rot)).toFixed(2) + 'px,' + (540 - s * y0).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
