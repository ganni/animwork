// Episode 1, scene 5, "The arrows", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js)
// and timed by its narration (window.CUES, seconds). It begins under the last second of the shore (iliad/test/film.sh).
//
// "He comes like the night": the vase is drawn twice, by day (black figures on clay) and by night (clay figures on black, with
// stars), and the night is brushed over the day like glaze, a stroke with each of his steps, and with each of his arrows.
// One turn of the vase holds three pictures:
//   u    0   the shoulder of the vase is Olympus: Apollo comes down it; the old man stands where the shore left him
//   u 1900   the camp, seen from where he sits: the mules, the dogs, the men
//   u 4100   the fires, and nine suns
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES;
const say = (i) => CUES[i].sentences[0][0] + 0.4;                      // (the voice is heard 0.4 s into its sentence)
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const CLAY = '#E3A73A', GLAZE = '#17110E';

// ---------------------------------------------------------------- when and where things happen
const B = 1900, C = 4100, SEAT = B - 520, MEN = B + 1160, OLD = 438;                 // (OLD: just where the man on the shore is on the screen)
const T = {
  clay: 1.6, hears: say(1), comes: 4.9, rattle: 9.32, like: say(3) - 0.42, turn: say(3) + 1.62, sits: say(3) + 3.0,
  reach: say(3) + 3.25, draw: say(3) + 4.55, close: say(3) + 5.55, note: say(3) + 6.45, camp: say(5) - 0.5,
  dogs: say(7) - 0.45, men: say(9) - 0.45, fire: say(9) + 2.75, lit: say(9) + 4.05, suns: say(9) + 5.85, end: CUES.at(-1).end,
};
const STEP = 0.66, U0 = -720, Y0 = 130, DU = 66, DOWN = 11, DY = (704 - Y0) / DOWN, ON = 54;     // eleven steps down the mountain, and on along the ground
const hold = (k) => (k <= DOWN ? [U0 + DU * k, Y0 + DY * k] : [U0 + DU * DOWN + ON * (k - DOWN), 704]);
function apollo(t) {                                                   // where he is, in what step (k), and how far through it (f)
  const q = clamp((t - T.comes) / STEP, 0, 16), k = Math.min(Math.floor(q), 15), f = q - k, a = hold(k), b = hold(k + 1);
  return { u: lerp(a[0], b[0], f), y: lerp(a[1], b[1], eio(seg(f, 0.3, 0.95))) - 5 * Math.sin(Math.PI * f) * (q > 0 && q < 16 ? 1 : 0), q };
}
// What each of his steps does to the arrows on his shoulder.
const shake = (t) => { const q = (t - T.comes) / STEP, k = Math.floor(q); if (k < 1 || k > 16) return 0; const s = (q - k) * STEP; return Math.exp(-s * 8) * Math.sin(s * 62); };
const HITS = { m0: T.camp + 0.98, m1: T.camp + 1.34, d0: T.dogs + 0.98, d1: T.dogs + 1.28 };
const CROWD = [[0, 'L', 'open', 0], [150, 'R', 'cap', 0.26], [480, 'L', 'star', 0.48], [600, 'R', 'open', 0.68], [950, 'L', 'dots', 0.90], [1080, 'R', 'cap', 1.10]];     // (room for each to lie)
CROWD.forEach((c, i) => { HITS['h' + i] = T.men + 1.0 + c[3]; });

// How far round the vase the night has come: strokes of [begin, end, to].
const STROKES = [[T.clay - 0.3, T.hears - 0.1, U0 + 250], ...Array.from({ length: 13 }, (_, k) => [T.comes + STEP * (k + 0.55), T.comes + STEP * (k + 1.25), hold(k + 1)[0] + 250]),
  [T.like, T.turn + 0.1, 1420], [T.turn + 0.1, T.turn + 1.2, B - 190],
  [HITS.m0 + 0.5, HITS.m1 + 0.95, B + 650], [HITS.d0 + 0.45, HITS.d1 + 0.8, B + 1100], ...CROWD.map(([u], i) => [HITS['h' + i] + 0.25, HITS['h' + i] + 0.95, MEN + u + 130 + 260 * (i === CROWD.length - 1)])];
function night(t) {
  if (t >= T.fire) return 1e6;
  let u = -1500;
  for (const [a, b, to] of STROKES) if (t > a && to > u) u = lerp(u, to, eio(seg(t, a, b)));
  return u;
}

// ---------------------------------------------------------------- drawing
const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" d="' + d + '"/>';
const fill = (d, c = 'glaze') => '<path class="' + c + '" d="' + d + '"/>';
const n1 = (v) => v.toFixed(1);
// A limb: thick at p, thin at q.
function taper(p, q, a, b, c = 'glaze') {
  const dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
  const r = (v, w, s) => n1(v[0] + s * w * nx) + ' ' + n1(v[1] + s * w * ny);
  return '<path class="' + c + '" d="M' + r(p, a, 1) + ' L' + r(q, b, 1) + ' A' + b + ' ' + b + ' 0 0 0 ' + r(q, b, -1) + ' L' + r(p, a, -1) + ' A' + a + ' ' + a + ' 0 0 0 ' + r(p, a, 1) + ' Z"/>';
}
const setT = (el, s) => el.setAttribute('transform', s);
const joint = (S, E, H) => 'M' + n1(S[0]) + ' ' + n1(S[1]) + ' L' + n1(E[0]) + ' ' + n1(E[1]) + ' L' + n1(H[0]) + ' ' + n1(H[1]);
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));
// An arm that passes before the body, parted from it by a thin edge of the other colour (as the red-figure painters did).
const armOver = (k) => '<path class="arm ' + k + 'u" style="stroke:var(--accent);stroke-width:16"/><path class="arm ' + k + '"/>';
const setArm = (el, k, d) => ['.' + k + 'u', '.' + k].forEach((c) => { const e = el.querySelector(c); if (e) e.setAttribute('d', d); });

// ---- Apollo: the short tunic of one who walks and shoots, long hair, laurel, the quiver on his back and the silver bow.
const QA = [-4, -150], QB = [-48, -252], QD = [(QB[0] - QA[0]) / 111, (QB[1] - QA[1]) / 111], QN = [-QD[1], QD[0]];
const arrowAt = (len) => line('M0 0 H' + (len - 12), 2.6) + fill('M' + (len - 16) + ' -5 L' + len + ' 0 L' + (len - 16) + ' 5 Z') + fill('M2 -6 L24 -1.2 V1.2 L2 6 L8 0 Z', 'red');
const quiver = () => {
  let s = '';
  for (let i = -2; i <= 2; i++) {
    const x = QB[0] + QN[0] * 4.2 * i, y = QB[1] + QN[1] * 4.2 * i, a = Math.atan2(QD[1], QD[0]) * 57.3;
    s += '<g transform="translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(a) + ')"><g class="qa">' + line('M-10 0 H' + (25 + 5 * (i & 1)), 2) +
      fill('M' + (12 + 5 * (i & 1)) + ' 0 l4 -4.4 h11 l-3 4.4 l3 4.4 h-11 Z', i & 1 ? 'white' : 'red') + '</g></g>';
  }
  const at = (d, n) => n1(QA[0] + QD[0] * d + QN[0] * n) + ' ' + n1(QA[1] + QD[1] * d + QN[1] * n);
  return '<g class="qv">' + s + fill('M' + at(0, -7) + ' L' + at(108, -13) + ' L' + at(108, 13) + ' L' + at(0, 7) + ' Z') + fill('M' + at(96, -12.4) + ' L' + at(108, -13) + ' L' + at(108, 13) + ' L' + at(96, 12.4) + ' Z', 'red') +
    line([20, 38, 56, 74].map((d) => 'M' + at(d, -7 - d * 0.03) + ' L' + at(d + 9, 0) + ' L' + at(d, 7 + d * 0.03)).join(' '), 1.8, 'clay-line') + '</g>';
};
const LEAVES = [[-13, -230, -84], [-12.5, -239, -26], [-5, -240.5, -58], [-1.5, -247, -4], [6, -243.5, -30], [11, -248, 24], [16.5, -242, -2], [23, -243, 50], [25, -234, 24]];
const youth = () => '<g class="hd" transform="translate(4 -22)">' +
  fill('M-13 -236 C-24 -216 -32 -196 -42 -172 C-34 -175 -29 -181 -26 -188 C-26 -178 -28 -168 -33 -158 C-22 -166 -14 -184 -9 -206 Z') +
  fill('M-12 -236 C-2 -250 20 -248 26 -230 L31.5 -220 L26 -217 C26 -207 22 -201 14 -199 L12 -188 L-10 -188 C-16 -210 -18 -226 -12 -236 Z') +
  line('M11 -226 C14 -230 21 -230 24 -226 C20 -222.5 14 -222.5 11 -226 Z M-4 -214 C-10 -200 -18 -184 -28 -172 M-8 -222 C-16 -206 -24 -190 -34 -176 M20 -208 Q23 -210.5 26.5 -208.5 M24.5 -216 Q22.5 -217 22.5 -219', 1.6, 'clay-line') + line('M8.5 -231.5 Q16 -233 25 -228', 2.6, 'clay-line') + '<circle class="clay" cx="19" cy="-226" r="1.8"/>' +
  line('M-14 -228 C-8 -240 14 -246 26 -233', 2.4, 'red-line') + LEAVES.map(([x, y, a]) => '<path class="white" d="M-6 0 Q-1 -3.6 6 0 Q-1 3.6 -6 0 Z" transform="translate(' + x + ' ' + y + ') rotate(' + a + ')"/>').join('') + '</g>';
const torso = () => fill('M-24 -146 C-28 -180 -30 -206 -22 -219 C-6 -228 14 -227 26 -216 C30 -200 26 -172 25 -146 Z') +
  line('M-14 -210 C-16 -186 -16 -166 -15 -150 M4 -216 C3 -190 4 -168 5 -150 M18 -210 C19 -190 17 -168 16 -150', 1.6, 'clay-line') + line('M-20 -216 C-4 -196 10 -176 24 -158', 5, 'red-line') + line('M-24 -150 H25', 5, 'red-line');
const bow = (g) => '<g class="bow">' + line('', 6.5, 'white-line b0') + line('', 1.7, 'white-line b1') + '</g>';
const skirt = () => fill('M-25 -152 L26 -152 C34 -128 40 -106 44 -88 Q4 -76 -40 -88 C-36 -108 -30 -130 -25 -152 Z') + fill('M42 -96 L44 -88 Q4 -76 -40 -88 L-38 -97 Q4 -86 42 -96 Z', 'red') +
  line('M-12 -148 L-20 -96 M2 -148 L0 -92 M14 -148 L22 -95', 1.6, 'clay-line');
const LEGS = V.warrior('', 'up', 'dots').match(/<g class="w-legs">.*(?=<\/g>)/)[0];                 // (without the end of the whole warrior)
const walker = () => '<path class="red cape"/><path class="clay-line capef" stroke-width="1.6"/>' + '<path class="arm a2"/><circle class="glaze f2" r="7"/>' + quiver() + LEGS + skirt() + torso() + youth() + bow() + armOver('a1') + '<circle class="glaze f1" r="7.5"/>';
const sitter = () => taper([-4, -84], [44, -64], 18, 12) + taper([44, -64], [18, -8], 11, 6) + fill('M10 -10 L24 -10 L46 -1 L44 2 L8 2 Z') +
  '<g class="up">' + '<path class="arm a2"/><circle class="glaze f2" r="7"/>' + quiver() + torso() + youth() + '</g>' +
  taper([-2, -90], [66, -88], 20, 13) + taper([66, -88], [60, -10], 12, 6.5) + fill('M53 -10 L67 -10 L90 -1 L88 2 L51 2 Z') + line('M62 -72 C70 -54 70 -34 66 -18', 1.8, 'clay-line') +
  fill('M-34 -99 L22 -106 L56 -103 Q62 -90 56 -73 L-26 -68 Z') + fill('M49 -103.5 L56 -103 Q62 -90 56 -73 L49 -72.5 Q54 -90 49 -103.5 Z', 'red') + line('M-14 -98 L-12 -72 M6 -101 Q12 -88 8 -71 M28 -103 Q34 -90 29 -72', 1.6, 'clay-line') +
  '<g class="up2">' + bow() + '<g class="nock">' + arrowAt(104) + '</g>' + armOver('a1') + '<circle class="glaze f1" r="7.5"/>' + armOver('a3') + '<circle class="glaze f3" r="7.5"/></g>';
// The silver bow: its grip at G, the string held at H; p is how far it is drawn.
function setBow(g, G, H, p, tilt = 0) {
  const c = Math.cos(tilt), s = Math.sin(tilt), at = (x, y) => n1(G[0] + x * c - y * s) + ' ' + n1(G[1] + x * s + y * c), tx = -17 - 17 * p, ty = 88 - 11 * p;
  const jx = 3 - 5 * p, kx = jx - 0.5 * (6 + 5 * p);                    // (the two curves meet in one line at 40 above and below the grip)
  g.querySelector('.b0').setAttribute('d', 'M' + at(tx - 7, -ty - 3) + ' C' + at(tx + 4, -ty) + ' ' + at(kx, -60) + ' ' + at(jx, -40) + ' Q' + at(9, 0) + ' ' + at(jx, 40) + ' C' + at(kx, 60) + ' ' + at(tx + 4, ty) + ' ' + at(tx - 7, ty + 3));
  g.querySelector('.b1').setAttribute('d', 'M' + at(tx, -ty) + ' L' + (H ? n1(H[0]) + ' ' + n1(H[1]) : at(tx, 0)) + ' L' + at(tx, ty));
}
const seatRock = () => fill('M-86 0 L-80 -30 L-62 -44 L-58 -66 L-30 -72 L12 -70 L30 -60 L28 -38 L44 -22 L50 0 Z', 'clay') + line('M-86 0 L-80 -30 L-62 -44 L-58 -66 L-30 -72 L12 -70 L30 -60 L28 -38 L44 -22 L50 0', 4.5) + line('M-44 -58 L-34 -36 L-48 -14 M0 -56 L8 -30 L-6 -10', 2.2);

// ---- the old man, as the shore left him: his staff stands in the sand beside him, and his arms hang
const oldMan = () => {
  const body = V.priam('x').replace(/^<path class="glaze-line"[^>]*\/>/, '').replace(/<path class="arm"[^>]*\/><circle class="glaze" cx="102"[^>]*\/>/, '');
  const foot = (x) => '<path class="glaze" transform="translate(' + x + ' 0)" d="M-8 1 C-4 -9 8 -11 18 -5 C24 -2 30 -1 31 1 Z"/>';
  const staff = '<g transform="translate(100 -6) rotate(3.4) scale(.91)">' + line('M0 0 L0 -300', 6) + line('M0 -8 L0 -262', 1, 'clay-line') + '<circle class="glaze" cx="0" cy="-304" r="6"/>' +
    line('M4 -268 C10 -250 9 -230 7 -206', 3.4, 'red-line') + line('M-4 -268 C-10 -252 -9 -234 -7 -214', 3.4, 'red-line') + [-292, -282, -272].map((y) => '<circle class="white" cx="0" cy="' + y + '" r="5"/>').join('') + '</g>';
  return foot(-10) + foot(14) + staff + body + '<path class="arm" d="M14 -202 L36 -160 L40 -112"/><circle class="glaze" cx="40" cy="-108" r="7"/>';
};

// ---- the camp
const mule = (k) => '<g transform="scale(.72 .68)">' + V.mourner(k).replace('<path class="glaze" d="M166 -260 L170 -286 L180 -262 Z"/>',
  fill('M158 -256 C146 -286 146 -304 154 -316 C164 -302 170 -282 172 -260 Z') + fill('M170 -260 C164 -288 168 -306 178 -314 C184 -300 184 -280 182 -260 Z')) + '<g class="stk"/></g>';
const dog = () => {
  const leg = (x, k) => '<g class="lg" data-x="' + x + '" data-k="' + k + '">' + taper([0, -4], [k % 2 ? -6 : 3, 24], 8.5, 4.5) + taper([k % 2 ? -6 : 3, 24], [0, 52], 4.5, 3.4) + fill('M-4 50 L4 50 L13 55 L-4 55 Z') + '</g>';
  return leg(-38, 1) + leg(40, 0) + '<g class="tail"><path class="glaze-line" stroke-width="6" stroke-linecap="round" d="M-52 -66 C-74 -70 -90 -88 -84 -112"/></g>' +
    fill('M-58 -68 C-54 -84 -34 -84 -14 -78 C10 -80 30 -88 50 -86 C62 -80 60 -56 48 -46 C34 -40 20 -46 4 -54 C-14 -58 -26 -50 -40 -46 C-54 -46 -62 -56 -58 -68 Z') + leg(-48, 3) + leg(48, 2) +
    line('M14 -74 C18 -66 18 -58 14 -52 M24 -78 C29 -68 29 -58 25 -50 M34 -80 C40 -70 40 -58 36 -50 M-46 -76 C-34 -72 -28 -62 -30 -52', 1.6, 'clay-line') +
    '<g class="dh">' + fill('M34 -84 C42 -98 50 -112 60 -120 C70 -126 82 -124 88 -118 L110 -111 C114 -108 112 -103 106 -102 L88 -100 C82 -92 74 -80 62 -66 Z') + fill('M62 -119 C54 -125 48 -132 46 -139 C56 -139 68 -132 74 -122 Z') +
    fill('M86 -101 L105 -98 C107 -95 104 -92 100 -92 L84 -94 Z') + '<circle class="clay" cx="83" cy="-114" r="2.4"/>' + line('M44 -84 L62 -72', 5, 'red-line') + '</g><g class="stk"/>';
};
const man = (kind) => {
  const armed = kind === 'star' || kind === 'dots';
  const cap = kind === 'cap' ? fill('M-16 -258 C-14 -284 6 -292 16 -286 C28 -280 30 -268 31 -258 Z', 'red') + line('M-18 -257 H33', 4) : '<path class="red-line" stroke-width="4" d="M-12 -264 C0 -272 16 -272 26 -264"/>';
  const s = armed ? V.warrior('', 'up', kind) : V.bareable('x', 'star', { noShield: true, noSpear: true, noHelm: true, cap }).replace(/<path class="arm" d="M-6 -214[^"]*"\/>/, '<path class="arm a2"/>');
  return s + (armed ? '' : armOver('a1').replace('width:16', 'width:15')) + '<g class="stk"/>';
};
const flying = () => line('M-330 0 H-70', 2.2, 'white-line') + '<g transform="translate(-104 0)">' + arrowAt(104) + '</g>';
const stuck = (x, y, a, s) => '<g transform="translate(' + x + ' ' + y + ') rotate(' + a + ') scale(' + s + ') translate(-86 0)">' + arrowAt(104).replace(/<path class="glaze" d="M88[^>]*\/>/, '') + '</g>';

// ---- a pyre: logs, one of the men who fell laid on them, his arrow still in him, and flames that never stand still
// (he is there to be seen before it is lit: the arrows are the plague, and the fires are for the dead)
const TONGUES = [[-54, 1.5, 0], [54, 1.45, 1], [-28, 2.2, 2], [30, 2.1, 3], [0, 2.9, 4], [-42, 1.1, 5], [16, 1.6, 6]];
const pyre = (i) => {
  const ends = (y, xs) => xs.map((x) => '<circle class="glaze" cx="' + x + '" cy="' + y + '" r="10.5"/><circle class="clay-line" stroke-width="1.6" cx="' + x + '" cy="' + y + '" r="5.5"/>').join('');
  const log = (y) => fill('M-78 ' + (y - 7) + ' H78 Q82 ' + y + ' 78 ' + (y + 7) + ' H-78 Q-82 ' + y + ' -78 ' + (y - 7) + ' Z') + line('M-66 ' + (y - 1) + ' H-20 M-6 ' + (y + 2) + ' H40 M50 ' + (y - 2) + ' H68', 1.6, 'clay-line');
  return ends(-10, [-64, -38, -12, 14, 40, 66]) + log(-28) + ends(-46, [-56, -28, 0, 28, 56]) +
    '<g class="dead" transform="translate(80 -71) rotate(-90) scale(.56)">' + man(i % 2 ? 'open' : 'cap').replace('<g class="stk"/>', stuck(14, -186, 172, 0.95))
      .replace('M14 -251 C17 -255 23 -255 27 -251 C23 -247 17 -247 14 -251 Z', 'M14 -252 C17 -248 23 -248 27 -252').replace('<circle class="clay" cx="21" cy="-251" r="1.8"/>', '') + '</g>' +      // (his eye closed)
    TONGUES.map(() => '<g class="fl"><path class="red" d="' + V.FLAME + '"/><path style="fill:#E07B2C" transform="translate(1 -1) scale(.72)" d="' + V.FLAME + '"/><path class="white" transform="translate(1 -1) scale(.40)" d="' + V.FLAME + '"/></g>').join('');
};
const PYRES = [[0, T.lit], [1, T.lit + 0.85], [-1, T.lit + 1.1], ...Array.from({ length: 14 }, (_, i) => { const k = (i >> 1) + 2; return [i & 1 ? -k : k, T.lit + 1.6 + 0.17 * (k - 2) + 0.06 * (i & 1)]; })];
const GAP = 158, SUNS = 9, SUN_GAP = 0.42, SUN_LONG = 3.15;

const STARS = Array.from({ length: 210 }, (_, i) => [-1450 + hash(i) * 5000, -270 + hash(i, 1) * 930, 1.3 + 2.4 * hash(i, 2) ** 3, hash(i, 3)]);
const star = (r) => (r > 2.5 ? '<path class="white" d="M0 -9 L1.7 -1.7 L9 0 L1.7 1.7 L0 9 L-1.7 1.7 L-9 0 L-1.7 -1.7 Z"/>' : '<circle class="white" r="' + r.toFixed(2) + '"/>');
const halo = (id, c) => '<defs><filter id="' + id + '" filterUnits="userSpaceOnUse" x="-460" y="-430" width="920" height="470" color-interpolation-filters="sRGB">' +
  '<feMorphology in="SourceAlpha" operator="dilate" radius="2.4" result="a"/><feFlood flood-color="' + c + '"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';

const panel = (id, dark) => ({
  cap: '', turns: [[0, 1]],
  figs: () => [
    { k: 'defs', u: 0, svg: halo(id + '-halo', dark ? GLAZE : CLAY) },
    ...(dark ? STARS.map(([u, y, r], i) => ({ k: 'z' + i, u, y, s: 1, svg: star(r) })) : []),
    { k: 'oly', raw: true, u: 0, svg: '<path class="clay o0"/>' + line('', 4.5, 'glaze-line o1') + line('', 2.2, 'glaze-line o2') },
    { k: 'ship0', u: MEN + 1250, y: 636, s: 1, svg: V.beached(id + 'x') }, { k: 'ship1', u: MEN + 1660, y: 636, s: 1, svg: V.beached(id + 'y') },
    { k: 'chr', u: OLD, svg: oldMan() }, { k: 'ic', u: OLD - 136, y: 470, s: 1, svg: V.inscr('ХРИСЭС') },
    { k: 'apo', u: U0, s: 1.25, svg: walker() }, { k: 'ia', u: 0, y: 0, s: 1.1, svg: V.inscr('АПОЛЛО') },
    { k: 'rock', u: SEAT, s: 1.25, svg: seatRock() }, { k: 'sit', u: SEAT, s: 1.25, svg: sitter() }, { k: 'is', u: SEAT - 170, y: 540, s: 1.1, svg: V.inscr('АПОЛЛО') },
    { k: 'm1', u: B + 410, flip: true, s: 1.05, svg: mule(id + '-m1k') }, { k: 'm0', u: B, s: 1.05, svg: mule(id + '-m0k') },
    { k: 'd1', u: B + 985, flip: true, s: 1.08, svg: dog() }, { k: 'd0', u: B + 775, flip: true, s: 1.08, svg: dog() },
    ...CROWD.map(([u, , kind], i) => ({ k: 'h' + i, u: MEN + u, s: 1.1, svg: man(kind) })),
    ...Object.keys(HITS).map((k) => ({ k: 'a_' + k, u: 0, s: 1.25, svg: flying() })),
    ...(dark ? Array.from({ length: SUNS }, (_, i) => ({ k: 's' + i, u: 0, y: 0, s: 1.6, svg: V.sun() })) : []),
    ...(dark ? PYRES.map(([i]) => ({ k: 'p' + i, u: C + i * GAP, s: 1.12, svg: pyre(i) })) : []),
    ...(dark ? Array.from({ length: 90 }, (_, i) => ({ k: 'e' + i, u: 0, y: 0, s: 1, svg: '<circle style="fill:' + (i % 3 ? '#E07B2C' : '#F1E6D2') + '" r="' + (1.6 + 1.6 * hash(i, 9)).toFixed(1) + '"/>' })) : []),
  ],
});
const HALOED = /^(apo|chr|sit|m\d|d\d|h\d)$/;

// ---------------------------------------------------------------- how they move
const legsOf = (el) => [el.querySelector('.wl-a'), el.querySelector('.wl-b')];
const fist = (el, c, p) => { const f = el.querySelector(c); f.setAttribute('cx', n1(p[0])); f.setAttribute('cy', n1(p[1])); };
function rattle(el, t, amp) {
  const j = shake(t) * amp;
  setT(el.querySelector('.qv'), 'rotate(' + (2.6 * j).toFixed(2) + ' -10 -160)');
  el.querySelectorAll('.qa').forEach((a, i) => setT(a, 'translate(' + (Math.abs(shake(t - 0.012 * i)) * (3.5 + 4 * hash(i, 5)) * amp).toFixed(2) + ' ' + (1.8 * shake(t - 0.03 * i) * (i - 2) * 0.5).toFixed(2) + ') rotate(' + (5 * shake(t - 0.02 * i) * (hash(i, 6) - 0.5) * 2).toFixed(2) + ')'));
}

function walk(el, F, t, dark) {
  const { u, y, q } = apollo(t), go = q > 0 && q < 16 ? 1 : 0, turned = eio(seg(t, T.hears + 0.55, T.hears + 0.95));
  F.u = u; F.y = y + 0.9 * V.stride(legsOf(el), 1 + go * (0.62 + 0.2 * seg(q, 10, 12)) * (Math.cos(Math.PI * q) - 1) );
  F.sx = 1.25 * (turned < 0.5 ? -1 : 1) * Math.max(0.12, Math.abs(2 * turned - 1));      // he hears him, and turns
  F.r = 3.5 * seg(q, 0, 0.6) * go; F.op = dark && t < T.sits ? 1 : 0;
  const sw = Math.cos(Math.PI * q) * go, G = [64 + 5 * sw, -158 + 2 * sw], H = [-38 + 13 * sw, -142 + 5 * Math.abs(sw)];
  setArm(el, 'a1', joint([12, -204], [36, -164], G)); fist(el, '.f1', G);
  el.querySelector('.a2').setAttribute('d', joint([-10, -204], [-36 + 4 * sw, -176], H)); fist(el, '.f2', H);
  setBow(el.querySelector('.bow'), G, null, 0, 0.16 + 0.05 * sw);
  rattle(el, t, 1);
  const w = 0.35 + 0.65 * seg(q, 0, 1) * go, f = (s, k) => (5 + 9 * w) * s * Math.sin(t * 6.2 - 4 * s + k);        // his cloak, behind him
  const P = (s, k) => n1(-18 - (30 + 62 * w) * s + f(s, k) * 0.35) + ' ' + n1(-216 + (128 - 44 * w) * s + f(s, k)), Q = (s) => n1(-6 - (24 + 40 * w) * s) + ' ' + n1(-208 + (138 - 16 * w) * s + f(s, 1.1));
  el.querySelector('.cape').setAttribute('d', 'M18 -218 L' + [0, 0.25, 0.5, 0.75, 1].map((s) => P(s, 0)).join(' L') + ' L' + [1, 0.75, 0.5, 0.25, 0].map(Q).join(' L') + ' Z');
  el.querySelector('.capef').setAttribute('d', [0.35, 0.7].map((m) => 'M' + [0.15, 0.4, 0.65, 0.92].map((s) => { const a = P(s, 0).split(' ').map(Number), b = Q(s).split(' ').map(Number); return n1(lerp(a[0], b[0], m)) + ' ' + n1(lerp(a[1], b[1], m)); }).join(' L')).join(' '));
}

const LOOSED = [T.note, HITS.m0 - 0.42, HITS.m1 - 0.42];
function sit(el, F, t) {
  // his hand goes over his shoulder, comes back with an arrow, lays it on the string, and draws
  const G = [104, -206], REST = [87, -206], FULL = [18, -208], MOUTH = [-54, -266];
  let H, E, p = 0, arrow = 1, ang = 0;
  const up = eio(seg(t, T.reach, T.reach + 0.5)), over = eio(seg(t, T.reach + 0.62, T.reach + 1.25));
  p = eio(seg(t, T.draw, T.draw + 1.15));
  if (t < T.reach + 0.62) { H = mix([40, -150], MOUTH, up); E = mix([10, -164], [-44, -226], up); arrow = 0; }
  else { H = mix(MOUTH, REST, over); H[1] -= 26 * Math.sin(Math.PI * over); E = mix([-44, -226], [40, -186], over); ang = lerp(-114, 0, eio(clamp(over * 1.15))); }
  if (p > 0) { H = mix(REST, FULL, p); E = mix([40, -186], [-42, -216], p); }
  let string = H, still = 0, off = 0;
  const shot = LOOSED.filter((s) => t >= s).at(-1);
  if (t < T.reach + 1.25) string = null;
  if (shot !== undefined) {                                            // loosed: the string sings
    const s = t - shot; arrow = 0; p = 0; still = Math.exp(-s * 2.6) * Math.sin(s * 150);
    string = [87 + 7 * still, -206]; H = [FULL[0] - 10 * eo(seg(s, 0, 0.12)), FULL[1] - 3]; E = [-50, -214]; off = 2.2 * Math.exp(-s * 6) * Math.sin(s * 40);
  }
  const lean = lerp(5, -3, p) + (shot !== undefined ? -2 : 0);
  [el.querySelector('.up'), el.querySelector('.up2')].forEach((g) => setT(g, 'translate(-4 58) rotate(' + lean.toFixed(2) + ' 0 -150)'));
  const low = t < T.reach + 0.4 ? 1 - eio(seg(t, T.reach - 0.1, T.reach + 0.4)) : 0, g2 = mix(G, [86, -166], low);
  setArm(el, 'a1', joint([14, -204], mix([60, -198], [46, -166], low), g2)); fist(el, '.f1', g2);
  el.querySelector('.a2').setAttribute('d', ''); fist(el, '.f2', [-300, 900]);
  setArm(el, 'a3', joint([-8, -204], E, H)); fist(el, '.f3', H);
  setBow(el.querySelector('.up2 .bow'), g2, string, p, 0.10 * low + off * 0.01);
  const nk = el.querySelector('.nock'); nk.style.opacity = arrow; setT(nk, 'translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + (ang + (p > 0 ? 1.1 : 0)).toFixed(1) + ')');
  setT(el.querySelector('.hd'), 'translate(4 -22) rotate(' + (3 * p).toFixed(2) + ' 6 -196)');
  el.querySelectorAll('.qa').forEach((a, i) => { a.style.opacity = i === 3 && t > T.reach + 0.62 ? 0 : 1; });
  F.y = 704; F.r = 0;
}

// A mule: it crops the ground; struck, its head goes up, its knees go, and it lies down on them.
function fallMule(w, k, F, t, i) {
  const h = HITS[k], hit = eo(seg(t, h, h + 0.12)), down = seg(t, h + 0.18, h + 0.85) ** 1.8, el = w.el[k];
  const crop = 47 + 6 * Math.sin(t * 2.1 + i * 2);
  const head = lerp(lerp(crop, -14, hit), 62, eio(seg(t, h + 0.32, h + 1.05)));
  setT(w.find(k + 'k-head'), 'rotate(' + head.toFixed(2) + ' 104 -148)');
  setT(w.find(k + 'k-tail'), 'rotate(' + (6 * Math.sin(t * 3.1 + i) * (1 - down) - 16 * down).toFixed(2) + ' -120 -134)');
  el.querySelectorAll('.lg').forEach((g) => { const n = +g.dataset.k; setT(g, 'translate(' + g.dataset.x + ' -112) rotate(' + ([74, -78, 80, -72][n] * down).toFixed(1) + ')'); });
  const s = seg(t, h + 0.85, h + 1.05);
  F.y = 704 + 60 * down - 3 * Math.sin(Math.PI * s); F.r = (F.sx > 0 ? 1 : -1) * (-5 * hit * (1 - down) + 3 * down); F.u += 14 * hit;
  el.querySelector('.stk').innerHTML = t >= h ? stuck(F.sx > 0 ? -34 : 78, -146, F.sx > 0 ? 12 : 168, 1.35) : '';
}
function fallDog(w, k, F, t, i) {
  const h = HITS[k], hit = eo(seg(t, h, h + 0.1)), down = seg(t, h + 0.12, h + 0.6) ** 1.7, el = w.el[k];
  const bark = Math.max(0, Math.sin(t * 15 + i * 2.4)) * (Math.sin(t * 2.9 + i * 1.7) > -0.35 ? 1 : 0) * (1 - hit);          // they have seen what the men have not
  setT(el.querySelector('.dh'), 'rotate(' + (-7 * bark + 46 * down - 16 * hit * (1 - down)).toFixed(2) + ' 46 -74)');
  setT(el.querySelector('.tail'), 'rotate(' + (7 * Math.sin(t * 9 + i) * (1 - hit) - 64 * down).toFixed(2) + ' -52 -66)');
  el.querySelectorAll('.lg').forEach((g) => { const n = +g.dataset.k; setT(g, 'translate(' + g.dataset.x + ' -56) rotate(' + ([-70, 62, -80, 74][n] * down).toFixed(1) + ')'); });
  F.u += 26 * hit + 5 * bark; F.y = 704 + 36 * down - 16 * bump(t, h, h + 0.32); F.r = 7 * hit * (1 - down) - 4 * down;
  el.querySelector('.stk').innerHTML = t >= h ? stuck(16, -66, 164, 0.8) : '';
}
function fallMan(w, i, F, t) {
  const [, face, kind] = CROWD[i], k = 'h' + i, h = HITS[k], el = w.el[k], away = face === 'R';
  const run = away ? clamp((Math.min(t, h) - T.men - 0.35) / 0.3) : 0, far = away ? 95 * Math.max(0, Math.min(t, h) - T.men - 0.45) : 0;
  const hit = eo(seg(t, h, h + 0.1)), q = seg(t, h + 0.16, h + 0.72), down = q * q * (1.5 - 0.5 * q);
  F.sx = away ? 1.1 : -1.1; F.u += far + 20 * hit + 16 * down;
  const st = away ? Math.cos((far) * 0.075) : 1;
  const bob = V.stride(legsOf(el), lerp(1 + run * (st - 1), 0.35, down));
  F.r = 7 * hit * (1 - q) + 87 * down + 2.4 * bump(t, h + 0.72, h + 0.92) * -1 + 3 * run * (1 - hit) + 0.7 * Math.sin(t * 1.4 + i * 2) * (1 - hit);
  F.y = 704 + bob - (kind === 'star' || kind === 'dots' ? 30 : 27) * down;
  if (el.querySelector('.a1')) {
    const up = away ? 0.5 + 0.5 * run : (i ? eio(seg(t, T.men + 0.2, T.men + 0.7)) : 0.6 + 0.4 * eio(seg(t, T.men, T.men + 0.5))), fl = down;           // an arm before the face, or both flung wide
    setArm(el, 'a1', joint([16, -208], mix(mix([34, -170], [46, -214], up), [44, -240], fl), mix(mix([44, -132], [58, -262], up), [66, -286], fl)));
    el.querySelector('.a2').setAttribute('d', joint([-14, -208], mix([-32, -172], [-46, -226], fl), mix([-30, -134], [-60, -274], fl)));
  }
  el.querySelector('.stk').innerHTML = t >= h ? stuck(away ? -16 : 14, -186, away ? 8 : 172, 0.95) : '';
}

function anim(t, F, w, dark) {
  const E = w.el, on = (keys, a, b) => { const v = t >= a && t < b ? 1 : 0; keys.forEach((k) => { F[k].op = v; }); return v; };
  if (dark) STARS.forEach(([, , , p], i) => { F['z' + i].op = t < T.fire ? 0.55 + 0.45 * Math.sin(t * (1.2 + 2 * p) + p * 40) : 0.35; if (t >= T.fire) F['z' + i].u += C + 1200; });
  // Olympus, and the god who comes down it
  if (on(['chr', 'ic', 'apo', 'ia'], 0, T.sits)) {
    walk(E.apo, F.apo, t, dark);
    F.chr.sx = 1.1 / Math.cos(OLD / V.R); F.chr.op = seg(t, 1.05, 1.45); F.ic.op = 0.8 * seg(t, T.hears, T.hears + 0.9); F.ic.sx = 1.12;
    F.ic.op *= 1 - seg(t, T.like - 0.6, T.like - 0.1);
    F.ia.u = F.apo.u + 158; F.ia.y = F.apo.y - 180; F.ia.op = dark ? seg(t, T.comes + 0.4, T.comes + 1.1) * (1 - seg(t, T.like + 0.6, T.like + 1.2)) : 0;
  }
  mountain(E.oly, w.rot, dark && t < T.sits);
  // where he sits, apart from the ships
  if (on(['rock', 'sit', 'is'], T.turn, T.fire)) { sit(E.sit, F.sit, t); F.is.op = t < T.close ? seg(t, T.sits + 0.2, T.sits + 0.9) : 0; }
  on(['ship0', 'ship1'], T.camp, T.fire);                              // (not before: they are behind Olympus, round the vase)
  if (on(Object.keys(HITS), T.turn, T.fire)) {
    fallMule(w, 'm0', F.m0, t, 0); fallMule(w, 'm1', F.m1, t, 1); fallDog(w, 'd0', F.d0, t, 0); fallDog(w, 'd1', F.d1, t, 1);
    CROWD.forEach((_, i) => fallMan(w, i, F['h' + i], t));
  }
  // the arrows on their way
  const TO = { m0: [B - 8, 604], m1: [B + 368, 600], d0: [B + 761, 632], d1: [B + 971, 632] };
  Object.entries(HITS).forEach(([k, h]) => {
    const f = F['a_' + k], p = (t - h + 0.34) / 0.34, [u, y] = TO[k] ?? [F[k].u - 14, 498];
    f.op = p > 0 && p < 1 ? 1 : 0; f.u = u - 1050 * (1 - p); f.y = y - 74 * (1 - p) - 26 * Math.sin(Math.PI * p); f.r = 4 + 5 * p;
  });
  if (!dark) return;
  // the fires, and the days
  PYRES.forEach(([i, a]) => {
    const f = F['p' + i], g = eo(seg(t, a, a + 0.8)), el = E['p' + i];
    f.op = t >= T.fire && (!i || t > a - 0.3) ? 1 : 0; if (!f.op) return;
    V.stride(legsOf(el), 0.12); setArm(el, 'a1', joint([14, -206], [30, -172], [14, -142])); el.querySelector('.a2').setAttribute('d', joint([-14, -208], [-24, -170], [-14, -132]));
    f.sx *= 0.87; f.sy *= i ? eio(seg(t, a - 0.3, a + 0.1)) : 1;                     // (the first is there when we come to it)
    el.querySelectorAll('.fl').forEach((e, j) => {
      const [x, s, n] = TONGUES[j], v = t * (7 + 1.3 * (n % 3)) + n * 2.3 + i * 1.9, from = a + 0.006 * (54 - x), late = i ? clamp(g * 1.6 - 0.12 * j) : eo(seg(t, from, from + 0.9));      // (the first catches at his feet)
      setT(e, 'translate(' + n1(x + 3 * Math.sin(v * 0.6)) + ' ' + (j > 4 ? -44 : -52) + ') rotate(' + n1(7 * Math.sin(v * 0.7 + 1)) + ') scale(' + (s * late * (1.02 - 0.12 * Math.sin(v + 1)) * (Math.sin(v * 0.31) > 0 ? 1 : -1)).toFixed(3) + ' ' + (s * late * (1.12 + 0.2 * Math.sin(v) + 0.12 * Math.sin(2.3 * v))).toFixed(3) + ')');
    });
  });
  for (let i = 0; i < 90; i++) {
    const f = F['e' + i], long = 1.6 + 1.4 * hash(i, 1), at = (t - T.lit - 0.85 - 3 * hash(i, 2)) / long, p = at - Math.floor(at), n = Math.floor(at);
    const k = Math.floor((hash(i + n * 7, 3) - 0.5) * 16.9);
    f.op = t > T.lit + 1.25 + Math.abs(k) * 0.2 && at > 0 ? 0.95 * Math.min(1, p * 8) * (1 - p) : 0;
    f.u = C + k * GAP + (hash(i, 4) - 0.5) * 90 + 26 * Math.sin(p * 5 + i) * p; f.y = 560 - 300 * p;
  }
  for (let i = 0; i < SUNS; i++) {
    const f = F['s' + i], p = (t - T.suns - i * SUN_GAP) / SUN_LONG;
    f.op = p > 0 && p < 1 ? 1 : 0; f.u = w.rot + 1370 * (2 * p - 1); f.y = 190 - 330 * Math.sin(Math.PI * p); f.r = 60 * p;
  }
}

// The mountain, its ledges under his steps; laid on the curve of the vase point by point.
const RIDGE = (() => {
  const p = [[-1420, 704], [-1240, 470], [-1130, 372], [-1050, 214], [-960, 150], [-905, 36], [-850, 26], [-806, 72], [U0 - 46, 70], [U0 - 36, Y0]];
  for (let k = 0; k <= DOWN; k++) { const [u, y] = hold(k); p.push([u + 24 + 5 * hash(k, 3), y]); if (k < DOWN) p.push([u + 33 + 9 * hash(k), y + 15 + 12 * hash(k, 5)], [u + 27 + 9 * hash(k, 1), y + 34], [u + 36, y + DY - 3]); }
  return p;
})();
const CRAGS = [...Array.from({ length: DOWN }, (_, k) => { const [u, y] = hold(k); return [[u - 14, y + 20], [u - 32 - 14 * hash(k, 2), y + 66], [u - 20, y + 104 + 40 * hash(k, 4)]]; }),
  [[-868, 60], [-884, 150], [-850, 236], [-880, 330]], [[-990, 210], [-1010, 330], [-970, 430], [-1000, 560]], [[-800, 130], [-780, 230], [-812, 330], [-786, 460]], [[-640, 330], [-664, 430], [-630, 540], [-650, 640]], [[-480, 480], [-500, 570], [-474, 650]], [[-1130, 460], [-1150, 560], [-1120, 640]]];
function mountain(el, rot, show) {
  el.style.opacity = show ? 1 : 0;
  if (!show) return;
  const at = ([u, y]) => { const th = clamp((u - rot) / V.R, -1.55, 1.55); return n1(V.CX + V.R * Math.sin(th)) + ' ' + n1(V.cy(y, Math.cos(th))); };
  const d = 'M' + RIDGE.map(at).join(' L');
  el.querySelector('.o0').setAttribute('d', d + ' Z'); el.querySelector('.o1').setAttribute('d', d);
  el.querySelector('.o2').setAttribute('d', CRAGS.filter((c) => c.every(([u]) => Math.abs(u - rot) < 1330)).map((c) => 'M' + c.map(at).join(' L')).join(' '));
}

// The front of the night: a wide brush, every hair of it a little ahead of or behind the next.
function front(t, rot, lead) {
  const pts = [], soft = (v, k) => { const i = Math.floor(v), f = v - i; return lerp(hash(i, k), hash(i + 1, k), f * f * (3 - 2 * f)); };
  for (let y = -1400, j = 0; y <= 1800; y += 5, j++) {                 // (a hair ends in a point, and some have run on)
    const slow = 0.6 * soft(y / 74, 7) + 0.4 * soft(y / 23, 8), hair = j & 1 ? 9 + 22 * hash(j, 9) + 52 * hash(j, 2) ** 7 : 0;
    const u = night(t - 0.24 * slow) - 58 * slow + hair + lead * (0.35 + soft(y / 11, 3));
    const th = (u - rot) / V.R, x = th >= 1.52 ? 2400 : th <= -1.52 ? -400 : V.CX + (V.R + 4) * Math.sin(th);
    pts.push([x, y]);
  }
  let d = 'M-400 -1400 L' + n1(pts[0][0]) + ' -1400';
  for (let i = 0; i < pts.length - 1; i++) d += ' Q' + n1(pts[i][0]) + ' ' + pts[i][1] + ' ' + n1((pts[i][0] + pts[i + 1][0]) / 2) + ' ' + (pts[i][1] + 2.5);
  return d + ' L-400 1800 Z';
}

// ---------------------------------------------------------------- the vase turning, and the shots
function rotation(t) {
  if (t < T.sits) return (SEAT + 90) * eio(seg(t, T.turn, T.sits + 0.35));
  if (t < T.camp) return SEAT + 90;
  if (t < T.dogs) return B + 190 + 30 * eio(seg(t, T.camp, T.dogs));
  if (t < T.men) return B + 830 + 30 * seg(t, T.dogs, T.men);
  if (t < T.fire) return MEN + 190 + 430 * eio(seg(t, T.men + 0.9, T.fire));
  return C + 150 * eio(seg(t, T.lit + 0.6, T.end + 3));
}
// [scale, u at the middle, y at the middle]
const SHOTS = [
  [0, T.rattle, null],
  [T.rattle, T.like, 'rattle'],
  [T.like, T.sits, [0.86, 0, 352], [0.80, 0, 352], 'rot'],
  [T.sits, T.close, [2.05, SEAT + 90, 520], [2.25, SEAT + 75, 512]],
  [T.close, T.camp, [4.5, SEAT + 48, 511], [4.9, SEAT + 54, 509]],
  [T.camp, T.dogs, [1.74, B + 210, 545], [1.84, B + 225, 550]],
  [T.dogs, T.men, [2.6, B + 850, 596], [2.75, B + 870, 600]],
  [T.men, T.fire, [1.72, 0, 548], [1.62, 0, 545], 'rot'],
];
const X = (u, rot) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
function shot(t, rot) {
  if (t < T.rattle) { const p = eio(seg(t, 1.55, 3.7)), s = lerp(0.95, 0.84, p); return [s, 960, lerp(704 - 268 / 0.95, 704 - 318 / 0.84, p)]; }
  if (t < T.like) {                                                    // with him down the mountain, near his shoulder
    const q = clamp((t - T.comes) / STEP, 0, 16), k = Math.min(q, DOWN), u = U0 + DU * k + ON * Math.max(0, q - DOWN), s = lerp(3.0, 3.25, seg(t, T.rattle, T.like));
    return [s, X(u + 2, rot), Y0 + DY * Math.min(k, DOWN) - 34 - 238];
  }
  if (t >= T.fire) {
    const p = eio(seg(t, T.lit + 0.1, T.lit + 3.9)), near = lerp(3.7, 3.85, seg(t, T.fire, T.lit + 0.6)), s = near * (0.735 / near) ** p;      // first the dead man, then all the fires
    return [s, X(C, rot) + (960 - X(C, rot)) * p, lerp(612, 704 - 262 / 0.735, 1 - (1 - p) ** 1.6)];
  }
  const [a, b, A, Z, how] = SHOTS.find(([, e]) => t < e), p = seg(t, a, b), q = p * p * (3 - 2 * p), v = A.map((x, i) => lerp(x, Z[i], q));
  return [v[0], how ? 960 : X(v[1], rot), v[2]];
}

kit.scene('s5', {
  init(kit) {
    this.worlds = [['s5', false], ['n5', true]].map(([id, dark]) => {
      const w = V.bookWorld(kit, id, panel(id, dark)), root = w.band.parentElement;
      w.label.parentElement.remove(); w.dark = dark; w.ornU = [SEAT - 345];
      w.figs.forEach((f) => { if (HALOED.test(f.k)) w.el[f.k].setAttribute('filter', 'url(#' + id + '-halo)'); });
      w.band.querySelector('.' + id + '-frieze').parentElement.removeAttribute('clip-path');     // he comes down over the whole shoulder of the vase
      if (dark) {                                                      // the same vase with its two colours changed about
        root.style.background = 'none';
        root.style.setProperty('--ground', CLAY); root.style.setProperty('--accent', GLAZE); root.style.setProperty('--main', '#B23C29');
        root.querySelectorAll('#' + id + '-shade stop').forEach((s) => { s.style.stopColor = s.style.stopColor.includes('second') ? '#F1E6D2' : '#000'; });
        root.querySelectorAll('.vbody-line').forEach((e) => { e.style.stroke = GLAZE; });
      } else {
        const e = document.createElementNS('http://www.w3.org/2000/svg', 'path');                 // the glaze is thin, and brown, where it is still wet
        e.setAttribute('style', 'fill:#5A2C14;opacity:.6'); e.setAttribute('clip-path', 'url(#' + id + '-amc)');
        w.band.firstElementChild.append(e); w.wet = e;
      }
      return w;
    });
    this.glow = kit.h('<div style="position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:0;background:radial-gradient(58% 42% at 50% 66%, rgba(214,96,28,.62), rgba(150,52,16,.26) 55%, transparent 100%)"></div>');
    kit.stage.append(this.glow);
  },
  render(t) {
    const rot = rotation(t), [s, fx, fy] = shot(t, rot), dark = night(t) > 1e5;
    for (const w of this.worlds) {
      const root = w.band.parentElement, off = w.dark ? t < 1.2 : false;
      w.rot = rot;
      root.style.visibility = off ? 'hidden' : 'visible';
      if (off) continue;
      const F = {};
      w.figs.forEach((f) => { const k = f.s ?? 1.1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -k : k, sy: k, op: 1, r: 0 }; });
      if (!(dark && !w.dark)) {
        anim(t, F, w, w.dark);
        if (window.NO_CHR) F.chr.op = 0;
        w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, g.op, g.r); });
      } else w.figs.forEach((f) => { w.el[f.k].style.opacity = 0; });
      w.orn.forEach((el, i) => V.place(el, (w.ornU[i] ?? 0) - rot, 704, 1.25, 1.25, t < T.fire && i < w.ornU.length ? 1 : 0));
      V.turn(w, rot);
      const st = w.band.style;
      st.transformOrigin = '0 0';
      st.transform = 'translate(' + (960 - s * fx).toFixed(2) + 'px,' + (540 - s * fy).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
      if (w.dark) st.clipPath = dark ? 'none' : 'path("' + front(t, rot, 0) + '")';
      else w.wet.setAttribute('d', dark || t < 1.2 ? 'M0 0' : front(t, rot, 26));
    }
    this.glow.style.opacity = t < T.lit ? 0 : (eio(seg(t, T.lit + 0.1, T.lit + 3.2)) * (0.80 + 0.06 * Math.sin(t * 9.1) + 0.05 * Math.sin(t * 14.7 + 1))).toFixed(3);
  },
});
