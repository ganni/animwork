// Episode 1, scene 12, "The nod", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js) and the
// people of iliad/ep1 (people.js, people_fine.js, cast.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 12).
//
//   The picture that comes back in Episodes 3, 4, 8 and 9 is BEG: he sits on the left, she kneels on the right, her left hand is on his knees and
//   her right hand under his chin (1.500). From her kneeling to his nod she doesn't let go. Frame the others like it: HOLD below.
//   "You will see it again": the two of them stand there again and again, in pale brown, all round the vase, like an ornament.
//   What is only said is painted in one pale brown (the hundred arms that once saved Zeus, 1.396; the gods who count for more; Hera's voice),
//   or it is far round the vase. Hera is behind the cloud before anyone speaks of her.
//   u 0 the ridge    3300 the edge of the world    6000 Achilles    8000 the ships   -3200 the hall of Zeus    -4750 the dark beach
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, LINES = CUES.filter((c) => c.say), END = NOW(CUES.at(-1).end);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const setT = (el, s) => el && el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), on = (t, a, b) => t >= a && t < b;

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  away: 2.11, feast: 3.3, twelve: 6.35, home: 7.75, there: 8.7, comes: 10.35, kneel: 11.35, knee: 12.45, chin: 13.35,
  beg: 15.67, hand1: 18.2, hand2: 19.88, both: 21.35, again: 22.6,
  father: 25.45, ever: 26.75, honour: 28.62, short: 31.05, snap: 32.75, shame: 34.15, took: 37.75, keeps: 39.0, win: 40.97, until: 42.83, owed: 44.3, still: 45.85, grip: 49.5,
  promise: 51.6, no: 54.35, gods: 55.8, least: 58.15, bad: 60.3, wife: 64.4, allday: 67.1, look: 69.6, hera: 71.5, nod: 73.95, never: 76.55, take: 78.3,
  down: 80.0, low: 81.7, seen: 83.75, quarrel: 86.0, heph: 88.5, cup: 90.55, puff: 92.0, laugh: 93.3, dark: 96.3, end: CUES.at(-1).end,
};
NOW.all(T, LINES);                                                     // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who is where
const S = 1, TOP = 654, STEP = 641, ZU = -48, ZK = 1.22, TK = 1.04, TU = 125;      // the ridge, and the rock on which she kneels; how large the two are drawn
const EDG = 3300, AC = 6000, BT = 8000, HL = -3200, BE = -4750;
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:#17110E;stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round', GOLD = '#EBC27A';
const scratch = (list, w = 2.4) => '<g fill="none" stroke="#17110E" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round">' + list.map((d) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" d="' + d + '"/>').join('') + '</g>';
const etch = (el, t, a, each = 0.12, dur = 0.5) => el.querySelectorAll('.dr').forEach((e, j) => { const p = go(t, a + each * j, a + each * j + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.004 ? 1 : 0; });
const ghost = (s) => '<g filter="url(#s12-pale)">' + s + '</g>', BROWN = '#6E583A';      // a figure in one colour: its dark is brown, its light is the ground

// ---- the mountain: its ridge, the peaks behind it, the clouds
const ridge = () => fill('M-352 0 L-322 -24 L-284 -30 L-262 -52 L-214 -62 L86 -62 L92 -78 L292 -78 L312 -56 L344 -44 L366 -18 L404 0 Z', 'glaze', RIM) +
  fill('M-262 -52 L-214 -62 L-150 -62 L-168 -54 L-186 -58 L-204 -48 L-226 -52 L-240 -42 Z', 'white') + fill('M206 -78 L292 -78 L312 -56 L300 -58 L290 -66 L276 -60 L262 -70 L246 -64 L230 -72 Z', 'white') +
  line('M-300 -18 L-250 -34 L-226 -20 M-190 -36 L-150 -48 L-120 -30 L-96 -36 M-60 -44 L-20 -30 L20 -40 M58 -48 L84 -34 L112 -56 M150 -60 L176 -40 L214 -50 M250 -46 L276 -30 L322 -36 M-140 -14 L-100 -18 M30 -16 L74 -12 M180 -18 L226 -24', 1.8, 'clay-line');
const peak = (i, far) => { const h = (far ? 250 : 150) + (far ? 90 : 70) * hash(i, 5), w = 0.62 * h, k = 30 * (hash(i, 6) - 0.5), p = (x, y) => n1(x) + ' ' + n1(y);
  return fill('M' + p(-w, 0) + ' L' + p(-w * 0.62, -h * 0.34) + ' L' + p(-w * 0.5, -h * 0.32) + ' L' + p(k, -h) + ' L' + p(w * 0.36, -h * 0.5) + ' L' + p(w * 0.5, -h * 0.52) + ' L' + p(w, 0) + ' Z', far ? '' : 'glaze', far ? 'fill:#CDBF9F' : RIM) +
    fill('M' + p(k, -h) + ' L' + p(k - w * 0.15, -h * 0.80) + ' L' + p(k - w * 0.05, -h * 0.84) + ' L' + p(k + w * 0.03, -h * 0.76) + ' L' + p(k + w * 0.13, -h * 0.83) + ' Z', 'white') + (far ? '' : line('M' + p(k * 0.6, -h * 0.7) + ' L' + p(-w * 0.12, -h * 0.4) + ' L' + p(w * 0.05, -h * 0.12) + ' M' + p(w * 0.3, -h * 0.4) + ' L' + p(w * 0.42, -h * 0.1), 1.8, 'clay-line')); };
const curl = (x, y, r, a0, sg = 1, turns = 1.25) => { let d = ''; for (let i = 0; i <= 44; i++) { const a = a0 + sg * i / 44 * turns * 2 * Math.PI, q = r * (1 - 0.86 * i / 44); d += (i ? 'L' : 'M') + (x + Math.cos(a) * q).toFixed(1) + ' ' + (y + Math.sin(a) * q).toFixed(1); } return d; };
const cloud = (i, n = 6) => {                                          // billows that roll themselves up, white on white, with a line round them
  const B = Array.from({ length: n }, (_, j) => { const p = (j + 0.5) / n, r = 24 + 22 * Math.sin(Math.PI * p) + 8 * hash(i, j); return [(p - 0.5) * n * 44, -r * 0.55 - 12 * hash(i, j + 20) * Math.sin(Math.PI * p), r]; });
  const C = (f) => B.map(([x, y, r]) => '<circle cx="' + n1(x) + '" cy="' + n1(y) + '" r="' + n1(r) + '" style="' + f + '"/>').join('');
  return C('fill:#17110E;stroke:#17110E;stroke-width:4.6') + '<path d="M' + -n * 22 + ' 26 C' + (-n * 22 - 36) + ' 26 ' + (-n * 22 - 36) + ' -22 ' + -n * 22 + ' -22 H' + n * 22 + ' C' + (n * 22 + 36) + ' -22 ' + (n * 22 + 36) + ' 26 ' + n * 22 + ' 26 Z" style="fill:#FFFFFF;stroke:#17110E;stroke-width:4.6;paint-order:stroke;stroke-linejoin:round"/>' + C('fill:#FFFFFF') + line(B.map(([x, y, r], j) => curl(x, y - 1, r * 0.7, j % 2 ? 2.6 : 0.4, j % 2 ? 1 : -1)).join(' '), 1.7) + line('M' + (-n * 20) + ' 12 H' + (-n * 7) + ' M' + (-n * 3) + ' 17 H' + n * 9 + ' M' + n * 13 + ' 11 H' + n * 20, 1.5);
};

// ---- his eagle, sitting; and one that flies
const EAGLE = fill('M-6 0 L-10 -10 C-26 -8 -38 8 -46 24 C-50 26 -52 22 -50 16 C-44 -10 -30 -34 -10 -46 C-6 -58 4 -66 14 -62 C22 -60 26 -54 30 -46 C24 -48 20 -48 17 -46 C20 -34 14 -14 4 -8 L8 0 Z', 'glaze', RIM) + fill('M22 -56 C27 -56 31 -51 30 -45 C27 -49 23 -49 19 -49 Z', '', 'fill:' + GOLD + ';stroke:#17110E;stroke-width:1.1') + '<circle class="clay" cx="16" cy="-55" r="2"/>' +
  line('M-8 -42 C-20 -30 -32 -12 -42 10 M-2 -40 C-12 -28 -24 -10 -34 8 M4 -40 C-2 -28 -12 -14 -22 -4 M-26 -20 l5 5 M-18 -28 l5 5 M10 -42 l-2 4 M12 -34 l-3 4 M9 -26 l-3 4', 1.25, 'clay-line');
const flier = () => fill('M-34 2 C-20 -9 -2 -12 14 -8 C20 -14 28 -15 34 -11 L46 -5 L34 -5 C28 4 8 9 -10 6 L-38 12 L-34 5 L-42 4 Z', 'glaze', RIM) + '<circle class="clay" cx="29" cy="-10" r="1.8"/>' + line('M-26 4 L-10 1 M14 -6 Q18 -2 16 3', 1.4, 'clay-line') +
  '<g class="wg">' + fill('M-12 -6 C-22 -30 -44 -48 -76 -54 C-64 -46 -62 -42 -64 -38 C-52 -36 -50 -32 -52 -28 C-42 -26 -40 -22 -40 -18 C-28 -10 -14 0 6 -2 Z', 'glaze', RIM) + line('M-58 -46 L-14 -12 M-48 -33 L-12 -9', 1.4, 'clay-line') + '</g>' +
  '<g class="wg">' + fill('M10 -8 C12 -34 0 -58 -18 -74 C-15 -62 -17 -58 -21 -56 C-14 -46 -14 -42 -18 -40 C-12 -30 -10 -20 -8 -6 Z', 'glaze', RIM) + '</g>';

// ---- the edge of the world: Ocean's stream, the sun in it, palms, a table
const ocean = (n = 9, k = 30) => { let a = '', b = ''; for (let i = 0; i < n; i++) { const x = (i - n / 2) * k; a += 'M' + n1(x) + ' 0 c' + n1(k * 0.24) + ' ' + n1(-k * 0.7) + ' ' + n1(k * 0.9) + ' ' + n1(-k * 0.7) + ' ' + n1(k * 0.82) + ' ' + n1(-k * 0.18) + ' c0 ' + n1(k * 0.18) + ' ' + n1(-k * 0.28) + ' ' + n1(k * 0.14) + ' ' + n1(-k * 0.2) + ' ' + n1(-k * 0.08) + ' '; b += 'M' + n1(x) + ' 0 q' + k / 2 + ' ' + n1(k * 0.2) + ' ' + k + ' 0 '; } return line(a, 7) + line(a, 3.6, 'white-line') + line(b, 4); };
const sun = (r, half) => { let s = ''; for (let i = 0; i < 20; i++) { const a = i * 18; if (half && Math.sin(a * RAD) > 0.05) continue; s += '<path class="' + (i % 2 ? 'red' : 'glaze') + '" transform="rotate(' + (a + 90) + ')" d="M' + -r * 0.11 + ' ' + -r * 1.12 + ' L0 ' + -r * (i % 2 ? 1.42 : 1.62) + ' L' + r * 0.11 + ' ' + -r * 1.12 + ' Z"/>'; }
  return s + (half ? '<path class="red" d="M' + -r + ' 0 A' + r + ' ' + r + ' 0 0 1 ' + r + ' 0 Z" style="' + INK + '"/><path d="M' + -r * 0.72 + ' 0 A' + r * 0.72 + ' ' + r * 0.72 + ' 0 0 1 ' + r * 0.72 + ' 0 Z" style="fill:' + GOLD + ';' + INK + '"/>' : '<circle class="red" r="' + r + '" style="' + INK + '"/><circle r="' + r * 0.7 + '" style="fill:' + GOLD + ';' + INK + '"/>'); };
const palm = (i) => { let s = line('M0 0 C-4 -90 10 -190 4 -286', 17), r = ''; for (let y = -10; y > -280; y -= 17) r += 'M' + n1(-10 + 9 * Math.sin(-y / 110)) + ' ' + y + ' q9 8 17 0 '; s += line(r, 1.6, 'clay-line');
  [[-128, 66], [-150, 88], [-172, 96], [-14, 92], [-34, 86], [-60, 74], [-96, 70], [12, 74], [196, 70]].forEach(([a, l], j) => { const w = 9; s += '<g transform="translate(4 -288) rotate(' + (a + 5 * hash(i, j)) + ')">' + fill('M0 0 C' + l * 0.3 + ' -20 ' + l * 0.75 + ' -14 ' + l + ' 12 C' + l * 0.7 + ' ' + w + ' ' + l * 0.3 + ' ' + w * 0.8 + ' 0 0 Z', 'glaze', RIM) + line('M6 -1 C' + l * 0.4 + ' -10 ' + l * 0.7 + ' -4 ' + l * 0.92 + ' 9', 1.3, 'clay-line') + '</g>'; });
  return s + [[-8, -276], [14, -274], [3, -268]].map(([x, y]) => '<circle cx="' + x + '" cy="' + y + '" r="7" class="red" style="' + INK + '"/>').join(''); };
const table = () => fill('M-74 -84 H74 V-73 H-74 Z', 'glaze', RIM) + [-58, 0, 58].map((x) => fill('M' + (x - 6) + ' -74 H' + (x + 6) + ' L' + (x + 4) + ' -8 L' + (x + 11) + ' 0 H' + (x - 7) + ' L' + (x - 4) + ' -10 Z', 'glaze', RIM)).join('') + line('M-70 -78.6 H70', 2.6, 'red-line') +
  [[-46, 19], [-14, 16], [48, 18]].map(([x, r]) => '<path d="M' + (x - r) + ' -85 A' + r + ' ' + r * 0.8 + ' 0 0 1 ' + (x + r) + ' -85 Z" style="fill:' + GOLD + ';' + INK + '"/>' + line('M' + (x - r * 0.4) + ' -92 l6 5 M' + (x + r * 0.1) + ' -94 l6 6', 1.2)).join('') + '<path class="red" d="M4 -86 C6 -102 28 -102 32 -86 Z" style="' + INK + '"/>' + line('M10 -90 q8 -7 16 0', 1.4, 'white-line') + line('M-62 -72 q-6 16 0 30 M20 -72 q6 18 -2 32', 6, 'red-line');
const footstool = () => fill('M-28 -17 H28 V-9 H-28 Z', 'glaze', RIM) + fill('M-25 -10 H-17 L-18 0 H-26 Z M17 -10 H25 L26 0 H18 Z');

// ---- Achilles by his ship; the thread of his life
const seated = () => line('M-36 -66 L30 -3 M26 -66 L-34 -3', 6.5) + line('M-42 -1 H-28 M24 -1 H38', 5) + CAST.sitLeg([0, -90], [38, -78], [20, -12]) + '<g class="bod"><g transform="translate(0 47)">' + CAST.achilles({ plain: true, kneel: false, hang: true, no: ['na', 'fa', 'w-legs', 'skirt'] }) + '</g></g>' +
  fill('M-44 -76 L36 -76 L36 -66 L-44 -66 Z') + fill('M-42 -73.5 H34 V-69 H-42 Z', 'red') + CAST.sitLeg([-8, -91], [66, -91], [60, -12]) + CAST.lap('red') + CAST.arm('fa', [-20, -158], [-31, -122], [2, -112], 11.5, 'fist') + CAST.arm('na', [17, -157], [56, -112], [38, -160], 12, 'fist');
const SPINDLE = line('M0 -34 V30', 4.4) + fill('M-15 8 C-15 2 15 2 15 8 C12 17 -12 17 -15 8 Z', 'red', INK) + fill('M-9 -30 C-12 -16 -9 -4 0 2 C9 -4 12 -16 9 -30 C5 -34 -5 -34 -9 -30 Z', 'white', INK) + line('M-9 -26 L9 -21 M-10 -19 L10 -14 M-10 -12 L9 -8 M-7 -5 L6 -2', 1.2);
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, '<path class="glaze-line" stroke-width="2" d="M0 -194 L-186 0 M0 -194 L200 -34"/>');
const tripod = () => line('M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0', 4.4) + fill('M-32 -66 H32 C32 -40 18 -28 0 -28 C-18 -28 -32 -40 -32 -66 Z', '', 'fill:' + GOLD + ';' + INK) + fill('M-32 -62 H32 V-55 H-32 Z', 'red', 'stroke:#17110E;stroke-width:1.2') + '<circle cx="-22" cy="-76" r="9" style="fill:none;stroke:#17110E;stroke-width:6"/><circle cx="22" cy="-76" r="9" style="fill:none;stroke:#17110E;stroke-width:6"/><circle cx="-22" cy="-76" r="9" style="fill:none;stroke:' + GOLD + ';stroke-width:2.8"/><circle cx="22" cy="-76" r="9" style="fill:none;stroke:' + GOLD + ';stroke-width:2.8"/>';

// ---- the hundred arms: Thetis fetched them when the other gods wanted to put Zeus in chains
const ARMS = 34, HUNDRED = Array.from({ length: ARMS }, (_, i) => {
  const c = Math.cos, s = Math.sin, a = (-206 + 232 * (i + 0.5) / ARMS) * RAD, r = Math.min([148, 206, 176][i % 3] + 12 * hash(i, 1), s(a) < -0.2 ? 158 / -s(a) : 999), k = 0.17 * r * (i % 2 ? 1 : -1), p = (x, y) => n1(x) + ' ' + n1(y), ex = c(a) * r * 0.58 - s(a) * k, ey = s(a) * r * 0.58 + c(a) * k, hx = c(a) * r, hy = s(a) * r, w = Math.atan2(hy - ey, hx - ex);
  const f = (q, l) => 'M' + p(hx + c(w) * 2, hy + s(w) * 2) + ' L' + p(hx + c(w + q) * l, hy + s(w + q) * l), dr = (d, wd) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" stroke-width="' + wd + '" d="' + d + '"/>';
  return '<g class="hm" fill="none" stroke="' + BROWN + '" stroke-linecap="round" stroke-linejoin="round">' + dr('M' + p(c(a) * 40, s(a) * 40) + ' L' + p(ex, ey), 9) + dr('M' + p(ex, ey) + ' L' + p(hx, hy), 7.4) + dr(f(-0.95, 12) + ' ' + f(-0.34, 19) + ' ' + f(-0.06, 20.5) + ' ' + f(0.22, 19.5) + ' ' + f(0.5, 17), 3.1) + '</g>';
}).join('');
// ---- three strokes at her mouth
const TALK = ['M0 -8 q8 -5 15 -14', 'M3 0 h20', 'M0 8 q8 5 15 14'];

// ---------------------------------------------------------------- the gods: who is drawn how
const hand2 = (c, a, e, b, w, list, white) => list.map((h) => CAST.arm(c + '-' + h, a, e, b, w, h, white)).join('');
const inHand = (svg, thing) => svg.replace(/(<g class="hand"[^>]*>)/, '$1' + thing);
const ZARM = [[33, -174], [54, -141], [84, -128], 14.6];
const zeus = (more = {}) => CAST.zeus({ no: ['na', ...(more.no ?? [])], add: hand2('na', ...ZARM, ['fist', 'open']) + (more.add ?? '') });
const MOUTHS = { dark: '<path class="red" d="M17 -15 C20 -18 28 -18.4 31 -15.4 C30 -8 26 -4.4 21.6 -5 C18.4 -7 16.8 -11 17 -15 Z" style="stroke:var(--accent);stroke-width:1.3"/><path class="white" d="M19 -15.4 C22 -17 27 -17.2 29.6 -15.4 L28.6 -12.6 C26 -13.8 22 -13.6 19.6 -12.4 Z"/>', white: '<path class="glaze" d="M19.4 -15.4 C21 -17.6 27.4 -17.8 28.6 -15 C28.2 -9 25 -6 21.6 -6.8 C19.8 -9 19 -12 19.4 -15.4 Z"/><path class="red" d="M21 -9.6 C22.6 -11.4 25.4 -11.4 26.8 -10 C25.4 -7.4 23 -6.8 21.4 -7.8 Z"/>' };
const SIT = { ath: ['athena', -585, false, true], apo: ['apollo', -415, false, false], her: ['hera', -225, false, true], pos: ['poseidon', 392, true, false], aph: ['aphrodite', 560, true, true] };        // from the middle of the hall; turned; white
const sitting = ([name, , , white]) => CAST.sitter(name).replace(/<\/g><\/g>$/, (white ? hand2('fa', [22, -174], [44, -146], [66, -138], 9.4, ['open'], true) + hand2('na', [-14, -174], [-8, -136], [22, -122], 10, ['open', 'fist'], true) : hand2('fa', [-12, -176], [20, -142], [58, -132], 11, ['open']) + hand2('na', [28, -178], [48, -144], [76, -126], 13, ['open', 'fist'])) + '</g></g>');
const HERA = { frown: true, no: ['na', 'fa', 'kst'], add: hand2('fa', [22, -190], [46, -172], [68, -204], 10, ['point', 'open'], true) + hand2('na', [-14, -190], [-46, -166], [-18, -144], 10.6, ['fist'], true) };
const pillar = () => fill('M-15 -372 H15 L18 -8 H-18 Z', 'glaze', RIM) + line('M-8 -364 L-10 -12 M0 -364 V-12 M8 -364 L10 -12', 1.4, 'clay-line') + fill('M-30 -392 H30 V-381 L17 -370 H-17 L-30 -381 Z', 'red', INK) + fill('M-26 -9 H26 V0 H-26 Z', 'glaze', RIM);
const smith = () => CAST.hephaestus({ no: ['na', 'fa'], add: hand2('na', [36, -202], [54, -164], [88, -172], 15, ['fist']) + inHand(CAST.arm('na-jug', [36, -202], [54, -164], [88, -172], 15, 'fist'), '<g transform="translate(2 4) scale(1.1)">' + CAST.gilt(CAST.jug) + '</g>') }).replace('<g class="w-up">', '<g class="w-up">' + inHand(CAST.arm('fa-cup', [-14, -204], [12, -168], [52, -178], 13.6, 'fist'), '<g class="kn" transform="translate(4 -4) scale(1.05)">' + CAST.gilt(CAST.cup) + '</g>') + hand2('fa', [-14, -204], [12, -168], [52, -178], 13.6, ['open']));

const SUNS = Array.from({ length: 12 }, (_, i) => 2500 - 178 * i), ECHO = [-455, 455, -905, 905];
const OUTS = [['athena', 322, 1.12], ['hera', 442, 1.1], ['poseidon', 566, 1.1], ['apollo', 694, 1.12]];
const NAGS = [[-216, 398, false, 0.66], [66, 352, true, 0.56], [172, 384, true, 0.62], [-206, 508, false, 0.62]], EYE = 250;      // where Hera's head comes up, and to which side it speaks (EYE: so high above her feet)
const CLOUDS = [[-560, 716, 1.35], [-392, 722, 1.1], [430, 722, 1.15], [600, 716, 1.4], [-760, 712, 1.2], [790, 714, 1.2]];
const RISE = [[-150, 520, 1.5], [130, 566, 1.7], [-60, 640, 1.6], [230, 480, 1.3], [-300, 600, 1.4], [40, 706, 1.7]];         // the clouds through which we go up
const RUN = [[-150, 4], [-40, 1], [76, 0]], FOE = [[330, 0], [452, 3], [570, 2]];
const SLEEP = [[-190, 2], [170, 5]];

const word = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscr(w), name: true }), over = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscrW(w, true), name: 'flat' });
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: '<defs><filter id="s12-pale" filterUnits="userSpaceOnUse" x="-260" y="-420" width="520" height="460" color-interpolation-filters="sRGB">' +
      '<feColorMatrix type="matrix" values="' + [[0.43, 0.94], [0.345, 0.905], [0.227, 0.83]].map(([a, b]) => { const k = ((b - a) / 3 * 1.08).toFixed(3); return k + ' ' + k + ' ' + k + ' 0 ' + (a - 0.03); }).join(' ') + ' 0 0 0 1 0"/></filter></defs>' },
    // the ridge
    ...[-640, -500, -350, -190, 210, 360, 520, 660].map((d, i) => ({ k: 'pf' + i, u: d, s: 1, svg: peak(i + 3, true) })), ...[-700, -540, 590, 745].map((d, i) => ({ k: 'pn' + i, u: d, s: 1, svg: peak(i + 21, false) })),
    { k: 'hun', u: ZU - 16, y: 490, s: 1, svg: HUNDRED }, ...ECHO.flatMap((d, i) => [{ k: 'ez' + i, u: d + ZU, y: TOP, s: 1, svg: ghost(zeus()) }, { k: 'et' + i, u: d + TU, y: STEP, s: 1, flip: true, svg: ghost(CAST.thetis()) }]),
    ...OUTS.map(([n, u, s], i) => ({ k: 'gd' + i, u, y: TOP + 24, s, svg: ghost(n === 'poseidon' ? CAST.agamemnon({ no: ['kst'] }) : CAST[n]({ no: ['bow', 'na'] })) })),
    { k: 'pek', u: -330, y: 700, s: 1.12, svg: CAST.head('hera') }, { k: 'rdg', u: 0, s: 1, svg: '<g transform="scale(1 .806)">' + ridge() + '</g>' }, { k: 'fly', u: 0, y: 330, s: 0.72, flip: true, svg: flier() }, { k: 'thr', u: ZU, y: TOP, s: 1, svg: '<g transform="scale(1.22)">' + CAST.zeus().match(/<g class="throne">[\s\S]*?<g class="w-up">/)[0].replace('<g class="w-up">', '') + '</g>' },
    { k: 'zeu', u: ZU, y: TOP, s: 1, svg: zeus({ no: ['throne'] }) }, { k: 'eag', u: ZU - 83, y: 383, s: 0.66, svg: EAGLE }, { k: 'the', u: TU, y: STEP, s: 1, flip: true, svg: CAST.thetis() }, { k: 'div', u: 160, y: STEP, s: 1, svg: CAST.thetis() },
    { k: 'hes', u: -262, y: 704, s: 1, svg: CAST.hera(HERA) }, ...NAGS.flatMap(([u, y, flip, s], i) => [{ k: 'n' + i, u, y: y + EYE * s, s, flip, svg: ghost(CAST.head('hera', { frown: true })) }, { k: 'x' + i, u: u + (flip ? -30 : 30), y: y + 9, s: 0.62, flip, svg: scratch(TALK, 3.6).replace('#17110E', BROWN) }]),
    ...CLOUDS.map(([u, y, s], i) => ({ k: 'cl' + i, u, y, s, svg: cloud(i, 6) })), ...RISE.map(([u, y, s], i) => ({ k: 'ri' + i, u, y, s, svg: cloud(i + 10, 5) })),
    word('izeu', -186, 470, 'ЗЕВС'), word('ithe', 240, 474, 'ТЭТИС'), word('ihes', -352, 480, 'ХЭРА'),
    // twelve days
    ...SUNS.map((u, i) => ({ k: 's' + i, u, y: 452, s: 1, svg: sun(30) })), { k: 'b0', u: 1500, s: 1, svg: CAST.border() },
    // the edge of the world
    { k: 'hal', u: EDG + 470, y: 700, s: 1, svg: sun(92, true) }, ...[-720, -455, 455, 720, 985].map((d, i) => ({ k: 'oc' + i, u: EDG + d, y: 698, s: 1, svg: ocean() })), { k: 'pa0', u: EDG - 285, s: 1.12, svg: palm(1) }, { k: 'pa1', u: EDG + 318, s: 1.02, svg: palm(2) },
    { k: 'szt', u: EDG - 140, s: 1.22, svg: CAST.stool() }, { k: 'fst', u: EDG - 42, s: 1.22, svg: footstool() }, { k: 'zfe', u: EDG - 140, s: 1, svg: CAST.zeus({ no: ['throne', 'na'], add: inHand(CAST.arm('na', ...ZARM, 'fist'), '<g transform="translate(5 -2) scale(1.05)">' + CAST.cup + '</g>') }) }, { k: 'tab', u: EDG + 58, s: 0.92, svg: table() },
    { k: 'ho0', u: EDG + 158, s: 1, flip: true, svg: CAST.host(0, { add: inHand(CAST.arm('na', [15, -196], [42, -164], [74, -186], 11, 'fist'), CAST.jug) }) }, { k: 'ho1', u: EDG + 232, s: 1, flip: true, svg: CAST.host(1, { add: CAST.arm('na', [15, -196], [40, -166], [60, -200], 11, 'open') }) },
    // Achilles, whose life is short; and what he is owed
    ...[-520, -255, 10, 275, 540].map((d, i) => ({ k: 'sw' + i, u: AC + d, y: 700, s: 1, svg: ocean(9, 30) })), { k: 'shp', u: AC - 250, y: 646, s: 0.8, svg: ashore('s12-ship') }, { k: 'thd', u: AC + 118, y: 0, s: 1, svg: line('M0 0 V1', 2.2) }, { k: 'spi', u: AC + 118, y: 400, s: 0.8, svg: SPINDLE }, { k: 'ach', u: AC, s: 1.1, svg: seated() },    { k: 'bri', u: AC + 172, flip: true, s: 0.98, svg: CAST.briseis() + CAST.arm('na', [-13, -176], [6, -148], [17, -164], 9.4, 'open', true) }, { k: 'aga', u: AC + 290, flip: true, s: 1, svg: CAST.agamemnon({ no: ['kst', 'na'], add: hand2('na', [34, -194], [53, -157], [80, -176], 14, ['open']) }) }, { k: 'por', u: AC + 420, flip: true, s: CAST.tall(5), svg: CAST.soldier(5, { stand: true, bare: true, hand: 'open' }) }, { k: 'tri', u: AC + 378, y: 552, s: 0.9, svg: tripod() }, { k: 'tr2', u: AC + 236, s: 0.9, svg: tripod() },
    word('iach', AC - 96, 470, 'АХИЛЛЭС'),
    // the Trojans win: the Achaeans run to their ships
    ...[-560, -300].map((d, i) => ({ k: 'bs' + i, u: BT + d, y: 646, s: 0.8, svg: ashore('s12-bs' + i) })), ...RUN.map(([d, m], i) => ({ k: 'r' + i, u: BT + d, flip: true, s: CAST.tall(m), svg: CAST.soldier(m, { stand: true, bare: true, hand: 'open' }) })), { k: 'hec', u: BT + 205, flip: true, s: 1.03, svg: CAST.hector({ level: true, shout: true }) }, ...FOE.map(([d, m], i) => ({ k: 'f' + i, u: BT + d, flip: true, s: CAST.tall(m), svg: CAST.soldier(m, { stand: true, level: true, trojan: true }) })), { ...over('ihec', BT + 300, 346, 'ХЭКТОР'), name: '' },
    // the hall of Zeus
    ...[-690, -320, 268, 690].map((d, i) => ({ k: 'co' + i, u: HL + d, s: 1, svg: pillar() })), ...Object.entries(SIT).map(([k, q]) => ({ k: 'h' + k, u: HL + q[1], s: 1, flip: q[2], svg: sitting(q) })), { k: 'hzt', u: HL + 128, s: 1, flip: true, svg: inHandZeus() }, { k: 'hhs', u: HL - 150, s: 1, svg: CAST.hera(HERA) },
    { k: 'hep', u: HL - 560, s: 1, svg: smith() }, ...[0, 1, 2, 3].map((i) => ({ k: 'pu' + i, u: HL, y: 480, s: 0.5, svg: scratch([curl(0, 0, 17, 2.8, 1, 1.15) + ' M-17 6 q-9 5 -16 3'], 3.6) })), over('ihep', HL - 52, 360, 'ХЭФАЙСТОС'), word('ih2', HL - 236, 462, 'ХЭРА'), over('iz2', HL + 150, 346, 'ЗЕВС'),
    // the dark beach
    { k: 'b1', u: -4100, s: 1, svg: CAST.border() }, ...[-490, 430].map((d, i) => ({ k: 'ns' + i, u: BE + d, y: 646, s: 0.85, svg: ashore('s12-ns' + i) })), ...SLEEP.map(([d, m], i) => ({ k: 'sl' + i, u: BE + d, s: 0.8, flip: i > 0, svg: CAST.fallen(m) })),
  ],
};
function inHandZeus() { return CAST.zeus({ no: ['na'], add: hand2('na', ...ZARM, ['open', 'fist']) + inHand(CAST.arm('na-bolt', ...ZARM, 'fist'), '<g class="blt" transform="rotate(-78) scale(.92)">' + CAST.bolt + '</g>') }); }

// ---------------------------------------------------------------- how they move
const says = (who, t) => LINES.reduce((m, l) => (l.who === who ? Math.max(m, clamp(Math.min((t - l.start - 0.2) / 0.3, (l.end - 0.3 - t) / 0.4))) : m), 0);
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = 'var(--lit,#F1E6D2)'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const walk = (w, F, k, p, f) => { F[k].y = 704 + walkLegs(V, w.el[k], p, f); };
const flap = (el, f) => el.querySelectorAll('.wg').forEach((g, i) => setT(g, 'translate(0 -5) scale(1 ' + (i ? f * 0.95 : f).toFixed(3) + ') translate(0 5)'));
const spear = (el, p, x0, y0) => { const h = [lerp(x0, x0 + 46, p), lerp(y0, y0 - 6, p)]; CAST.reach(el, 'fa', h, { turn: 80 }); setT(el.querySelector('.spr'), 'translate(' + n1(h[0]) + ' ' + n1(h[1]) + ')'); };
// a place on the head of Zeus that is bowed by a degrees, on the vase (d: how far away from BEG the pair is); and on his knee
const onHead = (a, x, y, d = 0) => { const r = (4 + a) * RAD, px = 1.2 * x, py = 1.2 * y; return [d + ZU + ZK * (8 + px * Math.cos(r) - py * Math.sin(r)), TOP + ZK * (-202 + px * Math.sin(r) + py * Math.cos(r))]; };
const KNEE = [73, -113], P0 = [24, -121];                            // (P0: where he lays his own fist, farther back)
// BEG: how far she is on her knees (p), where her hands are on the way (0 at her side, 1 there), how far his head is bowed
function beg(el, o) {
  const { p = 1, knee = 1, chin = 1, bow = 0, d = 0, u = TU + d, y = STEP, grip = 0, up = -20 } = o, k = CAST.kneel(el, p, 12), her = (U, Y, back, turn) => { const q = k.at((u - U) / TK, (Y - y) / TK), a = (turn - k.r) * RAD; return [[q[0] - back * Math.cos(a), q[1] - back * Math.sin(a)], turn - k.r]; };
  const [a, ta] = her(d + ZU + ZK * KNEE[0], TOP + ZK * KNEE[1], 14 - 3 * grip, 34 + 8 * grip), [b, tb] = her(...onHead(bow, 31, 7, d), 11, -42);
  CAST.reach(el, 'na', mix([22, -128], a, knee), { turn: lerp(50, ta, knee) }); CAST.reach(el, 'fa', mix([44, -146], b, chin), { turn: lerp(10, tb, chin) });
  CAST.nod(el, up * p);
}

// Thetis leaves: she bends her knees, springs up, and dives over the edge of the ridge, behind the cloud. Her body is drawn anew for every picture:
// it lies along the way her head has gone (at first only half as bent as the way), so it curves like a dolphin's. q: seconds since the cut; 0, 0 where she stands
const DIVE = { s0: 222, up: 214, over: 54, down: 128, turn: 2.85 };      // (straight up, a quick turn over, so that she stays under the border, and a wide one down)
function diver(q, headSvg) {
  const low = go(q, 0.02, 0.19) * (1 - go(q, 0.2, 0.3)), p = clamp((q - 0.27) / 0.88), s = DIVE.s0 + 735 * (0.5 * p + 0.5 * p ** 2.2), fl = go(q, 0.3, 0.55), half_ = Math.PI / 2, angle = (x) => { const d = x - DIVE.up, a = d / DIVE.over; return a < half_ ? Math.max(0, a) : Math.min(DIVE.turn, half_ + (d - half_ * DIVE.over) / DIVE.down); };
  const neck = [0, -DIVE.up], steps = Math.ceil((s - DIVE.up) / 3), step = (s - DIVE.up) / steps; for (let i = 0; i < steps; i++) { const a = angle(DIVE.up + (i + 0.5) * step); neck[0] += step * Math.sin(a); neck[1] -= step * Math.cos(a); }
  // the line of her back, from the neck (k 0) to the ankles (k 222): where it is, and how it leans
  const lag = lerp(0.5, 0.86, clamp((s - 290) / 150)), LEN = 222, N = 37, C = [neck], A = [], bend = (k) => low * (k < 74 ? 0.62 * (1 - k / 110) : k < 146 ? -0.46 : 0.3);
  for (let i = 0; i <= N; i++) { const k = i * 6; A.push(angle(s - lag * k) + bend(k)); if (i < N) C.push([C[i][0] - 6 * Math.sin(A[i]), C[i][1] + 6 * Math.cos(A[i])]); }
  if (p === 0) { const [dx, dy] = C[N]; C.forEach((c) => { c[0] -= dx; c[1] -= dy; }); }
  const at = (k) => { const x = clamp(k / 6, 0, N - 1e-6), i = Math.floor(x), f = x - i, a = lerp(A[i], A[i + 1], f), over = k < 0 ? k : Math.max(0, k - LEN); return [lerp(C[i][0], C[i + 1][0], f) - over * Math.sin(a), lerp(C[i][1], C[i + 1][1], f) + over * Math.cos(a), a]; };
  const M = (x, k) => { const [u, v, a] = at(k); return [u + x * Math.cos(a), v + x * Math.sin(a)]; }, P = ([x, y]) => n1(x) + ' ' + n1(y), path = (list, shut) => 'M' + list.map(P).join(' L') + (shut ? ' Z' : ''), span = (a, b, n, f) => Array.from({ length: n + 1 }, (_, i) => f(lerp(a, b, i / n)));
  const wave = (k, w = 1) => w * Math.sin(q * 17 - k * 0.035), W = [[20, 13], [28, 22], [44, 22], [74, 17.5], [100, 22], [150, lerp(27, 22, fl)], [214, lerp(38, 27, fl)]], half = (k) => { let i = 0; while (i < W.length - 2 && k > W[i + 1][0]) i++; const f = clamp((k - W[i][0]) / (W[i + 1][0] - W[i][0])); return lerp(W[i][1], W[i + 1][1], f * f * (3 - 2 * f)); }, sway = (k) => fl * 7 * clamp((k - 90) / 120) * wave(k), B = (x, k) => M(x + sway(k), k);
  const skin = 'stroke:#17110E;stroke-width:1.7;stroke-linejoin:round', white = 'white-line';
  const arm = (x, a) => { const [u, v, b] = at(33), S = M(x, 33), dir = (d) => [Math.sin(b + d * RAD), -Math.cos(b + d * RAD)], d1 = dir(a[0]), d2 = dir(a[0] + a[1]), E = [S[0] + 43 * d1[0], S[1] + 43 * d1[1]], H = [E[0] + 41 * d2[0], E[1] + 41 * d2[1]], T_ = [H[0] + 25 * d2[0], H[1] + 25 * d2[1]], o = (Q, d, r) => [Q[0] - d[1] * r, Q[1] + d[0] * r], m = [d1[0] + d2[0], d1[1] + d2[1]].map((z) => z / 2);
    return fill(path([o(S, d1, 9.4), o(E, m, 7.6), o(H, d2, 4.9), o([H[0] + 9 * d2[0], H[1] + 9 * d2[1]], d2, 6.4), T_, o([H[0] + 9 * d2[0], H[1] + 9 * d2[1]], d2, -5.6), o(H, d2, -4.9), o(E, m, -7.6), o(S, d1, -9.4)], true), 'white', skin) + line(path([o([H[0] - 5 * d2[0], H[1] - 5 * d2[1]], d2, 5), o([H[0] - 5 * d2[0], H[1] - 5 * d2[1]], d2, -5)]), 2.4, 'red-line'); };
  const swing = (a, b, c) => mix(mix(a, b, go(q, 0, 0.18)), c, go(q, 0.18, 0.33)), foot = (x) => { const [, , a] = at(LEN), [u, v] = B(x, LEN - 12), tip = lerp(90, 168, go(q, 0.27, 0.42)); return '<g transform="translate(' + n1(u) + ' ' + n1(v) + ') rotate(' + n1(a / RAD + tip - 90) + ')">' + fill('M-6 -8 C-6 2 -9 8 -8 12 L20 12 C27 11.6 26 8 20 7 C14 5 9 1 6 -8 Z', 'white', skin) + '</g>'; };
  const curls = (k0, c = 13) => { const w = half(k0) - 4, n = Math.max(2, Math.round(2 * w / c)), g = 2 * w / n; return span(0, n - 1, n - 1, (i) => { const x = -w + i * g, z = (a, b) => P(B(x + a * g, k0 + b * g)); return 'M' + z(0, 0) + ' C' + z(0.24, -0.66) + ' ' + z(0.86, -0.66) + ' ' + z(0.8, -0.16) + ' M' + z(0, 0) + ' Q' + z(0.5, 0.16) + ' ' + z(1, 0); }).join(' '); };
  const dolphin = (x, k, turn) => { const [, , a] = at(k); return '<g transform="translate(' + P(B(x, k)) + ') rotate(' + n1(a / RAD + turn) + ') scale(.84)"><path class="white" d="M-13 3 C-8 -7 5 -9 13 -1 L20 -6 L18 3 L20 8 L12 4 C4 6 -4 5 -13 3 Z M-2 -5 L3 -11 L6 -4 Z"/></g>'; };
  const veil = (k, f) => M(lerp(-6, -(17 + 0.2 * k + fl * 0.2 * k), f) + wave(k, (0.02 + 0.06 * fl) * k), k + 6 * f), tail = span(0, 6, 6, (i) => veil(i % 2 ? 150 : 168, i / 6));
  const robe = path([...span(20, 214, 34, (k) => B(half(k), k)), ...span(1, -1, 14, (x) => x).map((x, i) => B(x * half(214), 214 + (i % 2 ? 3.4 : -0.6))), ...span(214, 20, 34, (k) => B(-half(k), k))], true), [hx, hy, ha] = at(0), H = M(4, 0);
  return '<defs><clipPath id="s12-sea"><rect x="-400" y="-700" width="1200" height="758"/></clipPath></defs><g clip-path="url(#s12-sea)">' + arm(14, swing([128, -40], [205, -20], [-13, 1])) + foot(-7) + foot(9) +
    fill(path([...span(6, 150, 18, (k) => veil(k, 1)).reverse(), ...span(6, 150, 18, (k) => veil(k, 0)), ...tail], true), 'white', skin) + line([0.3, 0.55, 0.8].map((f) => path(span(12, 146, 16, (k) => veil(k, f)))).join(' '), 1.2) + line(path(span(0, 6, 6, (i) => veil(i % 2 ? 140 : 156, i / 6))), 2, 'red-line') +
    fill(path([M(-9, -8), M(-9, 14), M(-15, 26), M(15, 26), M(9, 14), M(9, -8)], true), 'white') + fill(robe, 'glaze', 'stroke:var(--ground);stroke-width:1.5;stroke-linejoin:round') +
    line([-0.45, 0.1, 0.6].map((x) => path(span(80, 132, 8, (k) => B(x * half(k), k)))).join(' ') + ' ' + [34, 46, 58].map((k) => path(span(-0.85, 0.85, 6, (x) => B(x * half(k), k + 7 * (1 - x * x))))).join(' '), 1.25, white) + line(curls(152) + ' ' + curls(174) + ' ' + curls(197), 2.1, white) + dolphin(-4, 116, -12) + dolphin(11, 131, 12) + line(path(span(-1, 1, 6, (x) => B(x * half(74), 74))), 3.2, white) +
    '<g transform="translate(' + P(H) + ') rotate(' + n1(ha / RAD + 2 + 9 * fl - 10 * low) + ') scale(1.04)">' + headSvg + '</g>' + arm(-7, swing([140, -46], [214, -16], [-6, 4])) + '</g>';
}

function anim(t, F, w) {
  const E_ = w.el, br = Math.sin(t * 2.1);
  // ---- the ridge: the clouds, the peaks behind it (they stand farther off, so they turn less)
  for (let i = 0; i < 8; i++) F['pf' + i].u += 0.2 * w.rot;
  CLOUDS.forEach(([u], i) => { const o = F['cl' + i]; o.u = u + 9 * Math.sin(t * 0.16 + i * 1.7) + (w.rot > 300 ? 0.1 * w.rot : 0); o.y += 2 * Math.sin(t * 0.5 + i); });
  RISE.forEach(([u, y, s], i) => { const o = F['ri' + i], p = seg(t, 0, 2.7); o.u = u + Math.sign(u || 1) * (30 + 900 * p ** 1.6); o.y = y + 150 * p; o.sx = o.sy = s * (1 + 0.35 * p); o.op = t < T.feast - 0.2 ? 1 : 0; });

  // ---- Zeus
  const z = E_.zeu, him = says('ZEUS', t), here = t >= T.twelve, sit = t > T.beg - 5, me = says('THETIS', t), hb = him * Math.sin(t * 2.2);
  F.zeu.op = here ? 1 : 0;
  const nod = 33 * go(t, T.down, T.low) ** 1.25 * (1 - go(t, T.low + 1.5, T.seen + 0.4)), jolt = t > T.low ? Math.exp(-(t - T.low) * 2.6) * Math.sin((t - T.low) * 44) : 0;
  const bow = 3 * bump(t, T.father, T.father + 2.2) - 4 * between(t, T.ever, T.honour, 0.4) + 5 * between(t, T.bad + 1.15, T.wife - 0.1, 0.5) - 4 * bump(t, T.bad, T.bad + 1.3) + 1.4 * hb * (t < T.nod ? 1 : 0.4) + 4 * between(t, T.wife + 0.3, T.look, 0.6) - 3 * between(t, T.nod, T.down, 0.8) + nod + 0.5 * jolt;
  const back = between(t, T.look + 0.05, T.hera - 0.25, 0.4);         // he looks over his shoulder: nobody is there yet
  CAST.nod(z, bow * (1 - back), Math.cos(Math.PI * back)); CAST.mane(z, bow * (1 - back) + 7 * back, 1.2 * Math.sin(t * 1.3) + (t > T.low ? 4 * Math.exp(-(t - T.low) * 1.5) * Math.sin((t - T.low) * 6) : 0));
  const gaze = between(t, T.still + 0.6, T.promise + 0.2, 0.5) + between(t, T.no, T.gods, 0.3); setT(z.querySelector('.hd .open'), 'translate(' + n1(1.5 * gaze) + ' ' + n1(-1.3 * gaze) + ')');
  // his hand: on his thigh; to his forehead ("a bad business"); over his ear ("all day"); at the end his fist on his knee
  const brow = between(t, T.bad + 1.0, T.wife + 0.2, 0.55), ear = between(t, T.allday - 0.5, T.look + 0.2, 0.5);
  if (brow > 0.02) CAST.use(z, 'na', 'open', mix(P0, [28, -222], brow), { turn: lerp(10, -52, brow), side: 1 }); else if (ear > 0.02) CAST.use(z, 'na', 'open', mix(P0, [6, -208], ear), { turn: lerp(10, -104, ear), side: 1 }); else CAST.use(z, 'na', 'fist', P0);
  F.zeu.r = 0; F.thr.op = 1;

  // ---- his eagle: it comes home with him, and sits on the throne
  const fl = F.fly, landed = T.home + 0.75; fl.op = on(t, T.twelve - 0.3, landed) ? 1 : 0; fl.u = t < T.home + 0.2 ? w.rot + lerp(170, 60, seg(t, T.twelve, T.home + 0.2)) : lerp(60 + w.rot, ZU - 83, go(t, T.home + 0.2, landed)); fl.y = lerp(360, 368, go(t, T.home, landed)) - 26 * bump(t, T.home + 0.1, landed) + 8 * Math.sin(t * 7); flap(E_.fly, 0.2 + 0.8 * Math.cos(t * 10)); fl.r = 5;
  const eg = F.eag; eg.op = t >= landed ? 1 : 0; const alarm = bump(t, T.low, T.low + 0.9); eg.sx = 0.66 * (between(t, T.grip - 1.6, T.promise, 0.2) > 0.5 || on(t, T.look + 0.3, T.hera + 1.2) ? -1 : 1); eg.sy *= 1 + 0.05 * Math.sin(t * 2.7) * 0.4 + 0.12 * alarm; eg.y -= 9 * alarm; eg.r = 2 * Math.sin(t * 0.9);

  // ---- Thetis: she comes up like a mist behind the cloud; goes to him; kneels; and does not let go
  const th = F.the, H = E_.the, come = go(t, T.there, T.there + 1.1), goes = go(t, T.comes, T.kneel + 0.3), kn = go(t, T.kneel, T.kneel + 1.0);
  th.op = t >= T.there && t < T.seen ? come : 0; th.u = lerp(246, TU, goes); th.y = lerp(STEP + 150 * (1 - come), STEP, goes) - 2.4 * Math.abs(Math.sin(t * 7)) * bump(t, T.comes, T.kneel + 0.3);
  const k1 = go(t, T.knee, T.knee + 0.55), k2 = go(t, T.chin, T.chin + 0.7), grip = bump(t, T.hand1 + 0.25, T.hand1 + 1.2) + between(t, T.grip + 0.35, T.promise, 0.35);
  const turnH = between(t, T.hera + 0.35, T.nod - 0.2, 0.3), low = between(t, T.short, T.win, 0.4);
  beg(H, { p: kn, knee: k1, chin: k2, bow: bow * (1 - back), u: th.u, y: th.y, grip, up: -17 - 3.5 * me * Math.sin(t * 1.9) - 5 * between(t, T.promise, T.promise + 1.8, 0.4) + 12 * low - 7 * between(t, T.never, T.low + 1.2, 0.6) });
  if (turnH) CAST.nod(H, -8, 1);
  // she is gone: from the ridge, head first, into the sea
  const dv = F.div; dv.op = on(t, T.seen, T.seen + 1.2) ? 1 : 0; this.face ??= E_.div.querySelector('.hd').innerHTML;
  if (dv.op) { E_.div.innerHTML = diver(t - T.seen, this.face); dv.sx = dv.sy = TK; }
  const wet = Math.max(0, t - T.seen - 0.86); if (wet && t < T.quarrel) { F.cl2.y += 9 * Math.exp(-wet * 3.4) * Math.sin(wet * 13); F.cl2.sy *= 1 - 0.1 * Math.exp(-wet * 3.4) * Math.sin(wet * 13); }        // (the cloud gives way where she goes through)

  // ---- "you will see it again": the two of them, scratched all round the vase
  ECHO.forEach((d, i) => { const a = T.again + 0.05 + 0.5 * (i >> 1), p = go(t, a, a + 0.5) * (1 - go(t, T.father - 0.2, T.father)), o = [0.9, 0.62][i >> 1] * p; F['ez' + i].op = F['et' + i].op = t < T.father + 0.1 ? o : 0; if (o) { CAST.nod(E_['ez' + i], 0); CAST.mane(E_['ez' + i], 0); CAST.use(E_['ez' + i], 'na', 'fist', P0); beg(E_['et' + i], { d }); } });
  // ---- what she once did for him: a hundred arms round his throne
  F.hun.op = on(t, T.ever - 0.1, T.honour + 0.1) ? 1 : 0; if (F.hun.op) { E_.hun.querySelectorAll('.hm').forEach((e, i) => { etch(e, t, T.ever - 0.05 + 0.028 * Math.abs(i - ARMS / 2), 0.13, 0.22); setT(e, 'rotate(' + n1(2.4 * Math.sin(t * 5 + i * 2.1)) + ')'); }); }
  // ---- of all the gods: they stand with their backs to her
  OUTS.forEach(([,,], i) => { const o = F['gd' + i], a = T.gods + 0.05 + 0.33 * i; o.op = 0.95 * go(t, a, a + 0.45) * (t < T.bad ? 1 : 0); if (o.op) CAST.nod(E_['gd' + i], -7); });

  // ---- "she is at me all day as it is"
  NAGS.forEach(([u, y, flip, s], i) => {
    const a = [T.wife + 0.35, T.allday, T.allday + 0.42, T.allday + 0.84][i], o = F['n' + i], x = F['x' + i], p = go(t, a, a + 0.25), out = go(t, T.look - 0.05, T.look + 0.25), talk = Math.sin((t - a) * 13 + i * 1.3);
    o.op = p * (1 - out); x.op = o.op; const side = flip ? -1 : 1; o.u = u + side * (3 * talk + 16 * p - 16); o.r = side * 4 * talk; o.sx *= 0.8 + 0.2 * p; o.sy *= 0.8 + 0.2 * p; x.u = o.u + side * 40 * s / 0.62; x.sx *= 0.9 + 0.35 * Math.max(0, talk); x.sy *= 0.9 + 0.2 * Math.max(0, talk);
    if (x.op) etch(E_['x' + i], t, a + 0.1, 0.05, 0.2);
  });
  // ---- Hera behind the cloud: first her crown, then her eye; and she goes down again. Then she comes out
  const pk = go(t, T.hera + 0.15, T.hera + 0.7) * (1 - go(t, T.nod + 0.35, T.nod + 0.7)); F.pek.op = on(t, T.hera, T.nod + 0.8) ? 1 : 0; F.pek.y = lerp(752, 638, pk) + EYE * 1.12; F.pek.u = -338; CAST.nod(E_.pek, 2 * Math.sin(t * 2));
  // Hera climbs the last three steps behind him: each one lifts her and shifts her weight
  const climb = 3 * seg(t, T.seen + 0.18, T.seen + 1.32), stair = Math.min(2, Math.floor(climb)), hs = (stair + eio(climb - stair)) / 3, hr = E_.hes; F.hes.op = on(t, T.seen, T.quarrel) ? 1 : 0; F.hes.u = lerp(-388, -254, (hs + climb / 3) / 2); F.hes.y = lerp(780, TOP + 4, hs); F.hes.r = climb < 3 ? (stair % 2 ? -1 : 1) * 2.8 * Math.sin(Math.PI * (climb - stair)) + 3 * Math.sin(Math.PI * climb / 3) : 0; CAST.use(hr, 'na', 'fist', [-20, -146], { side: 1 }); CAST.use(hr, 'fa', 'open', mix([34, -140], [40, -150], hs)); CAST.nod(hr, 4 - 8 * go(t, T.seen + 1.2, T.seen + 1.6));

  // ---- twelve days: twelve suns go by, and each burns as it passes
  SUNS.forEach((u, i) => { const o = F['s' + i], near = Math.exp(-(((u - w.rot) / 230) ** 2)); o.y = 470 - 52 * near; o.sx = o.sy = 0.78 + 0.5 * near; o.r = t * 40; o.op = t < T.feast - 0.15 ? 0 : (0.45 + 0.55 * near) * (1 - go(t, T.home + 0.1, T.home + 0.6)); });

  // ---- the edge of the world: they drink to him
  F.hal.y = 716 - 10 * seg(t, T.feast, T.twelve); F.hal.r = 0; for (let i = 0; i < 5; i++) { F['oc' + i].u += 10 * Math.sin(t * 1.4 + i); F['sw' + i].u += 10 * Math.sin(t * 1.2 + i); }
  const sip = go(t, T.feast + 1.35, T.feast + 2.0); CAST.reach(E_.zfe, 'na', mix([88, -140], [58, -190], sip), { turn: lerp(-4, -24, sip) }); CAST.nod(E_.zfe, -7 * sip); CAST.mane(E_.zfe, -7 * sip, 1.2 * br); CAST.reach(E_.ho0, 'na', mix([70, -170], [76, -200], bump(t, T.feast + 0.2, T.feast + 1.7)), { turn: lerp(-10, 22, bump(t, T.feast + 0.4, T.feast + 1.6)) }); CAST.nod(E_.ho0, 9 * between(t, T.feast + 0.3, T.twelve, 0.5)); CAST.nod(E_.ho1, 12 * between(t, T.feast + 1.1, T.twelve, 0.4)); CAST.reach(E_.ho1, 'na', [60, -198 + 4 * br]);

  // ---- Achilles: the thread of his life is spun, and it breaks
  const A = E_.ach, sp = F.spi, cut = t >= T.snap, Y = lerp(400, 508, seg(t, T.honour, T.snap)), fall = cut ? t - T.snap : 0; const owed = t >= T.until - 0.1;
  sp.op = !owed && t > T.honour - 0.2 ? 1 : 0; sp.y = Math.min(694, Y + 900 * fall * fall); if (sp.y >= 694) { sp.r = 90; sp.u = AC + 118 + 26 * eo(seg(fall, 0.45, 1.1)); } else sp.r = 4 * Math.sin(t * 3) + 40 * fall; sp.sx *= 0.92 + 0.08 * Math.cos(t * 30);
  const td = F.thd; td.op = sp.op; td.y = 0; const y1 = cut ? lerp(Y - 60, 330, eo(seg(fall, 0, 0.35))) : Y - 24; const curlUp = cut ? 14 * Math.sin(fall * 22) * Math.exp(-fall * 3) : 0; E_.thd.innerHTML = line('M0 250 L0 ' + n1(y1 - 20) + ' q' + n1(curlUp) + ' 10 ' + n1(curlUp * 0.4) + ' 20', 2.4) + (cut && fall < 0.5 ? line('M' + n1(5 * Math.sin(fall * 30)) + ' ' + n1(sp.y - 62) + ' Q8 ' + n1(sp.y - 44) + ' 0 ' + n1(sp.y - 24), 2.4) : '');
  const sees = go(t, T.owed + 0.35, T.owed + 0.85); const bent = lerp(30, 4, sees), R = (x, y) => { const c = Math.cos(bent * RAD), s = Math.sin(bent * RAD); return [x * c - (y + 90) * s, x * s + (y + 90) * c - 90]; };      // he sits with his elbow on his knee and his chin on his fist; then he straightens up
  setT(A.querySelector('.bod'), 'rotate(' + n1(bent) + ' 0 -90)'); CAST.reach(A, 'na', mix(R(27, -179), [62, -112], sees), { a: R(17, -157), l: mix([50, 58], [50, 50], sees), turn: lerp(-80, 24, sees), side: 1 }); CAST.reach(A, 'fa', [42, -106], { a: R(-20, -158) }); CAST.nod(A, lerp(-8 + 1.2 * br, -4, sees));
  // what he is owed: the king bows to him and brings the girl and the prizes
  const br1 = go(t, T.until - 0.1, T.owed + 0.2), bw = go(t, T.owed - 0.25, T.owed + 0.5); ['bri', 'aga', 'por', 'tri', 'tr2'].forEach((k, i) => { F[k].op = owed ? 1 : 0; F[k].u += 110 * (1 - br1) + (i === 2 || i === 3 ? 26 : 0); }); F.tr2.op = 0;
  ['bri', 'aga'].forEach((k) => { F[k].y -= 2.4 * Math.abs(Math.sin(t * 6.5)) * (1 - go(t, T.owed - 0.2, T.owed + 0.2)); }); walk(w, F, 'por', 1 - go(t, T.owed - 0.2, T.owed + 0.2), t * 8); CAST.nod(E_.bri, 6); CAST.reach(E_.por, 'na', [62, -214], { turn: -70 }); CAST.reach(E_.por, 'fa', [30, -210], { turn: -80, side: -1 }); F.tri.y = F.por.y - 152 - 60; F.tri.u = F.por.u - 44;
  F.aga.r = -5 * bw; CAST.nod(E_.aga, 30 * bw); CAST.use(E_.aga, 'na', 'open', mix([70, -160], [92, -140], bw));
  // and before that, how it was taken from him: the king comes, takes her by the arm and leads her away, and she looks back
  if (on(t, T.shame - 0.1, T.win)) {
    const comes = go(t, T.shame - 0.1, T.shame + 1.5), takes = go(t, T.took - 0.75, T.took - 0.1), turn = go(t, T.took, T.took + 0.45), s = Math.max(0, t - T.took - 0.35), way = 74 * (s < 0.5 ? s * s : s - 0.25), side = turn < 0.5 ? 1 : -1, bob = Math.max(Math.sin(Math.PI * comes), clamp(way / 20));
    [['bri', AC + 178 + way], ['aga', AC + 286 + 150 * (1 - comes) + way]].forEach(([k, u], i) => { F[k].op = 1; F[k].u = u; F[k].y = 704 - 2.4 * Math.abs(Math.sin(t * 5.5 + i)) * (i ? bob : clamp(way / 20)); F[k].r = 0; F[k].sx *= CAST.round(Math.cos(Math.PI * turn)); });
    CAST.use(E_.aga, 'na', 'open', mix([48 * side, -140], [80 * side, -152], takes), { side }); CAST.nod(E_.aga, 2 - 6 * go(t, T.took + 0.5, T.took + 1.1)); CAST.reach(E_.bri, 'na', mix([17, -164], [-44 * side, -150], takes), { side: -side }); CAST.nod(E_.bri, 6 + 5 * go(t, T.keeps, T.keeps + 0.6), side);
    CAST.nod(A, -8 + 1.2 * br - 5 * between(t, T.took + 0.2, T.keeps + 0.8, 0.5) + 6 * go(t, T.keeps + 0.7, T.keeps + 1.5));
  }

  // ---- the Trojans win
  if (on(t, T.win - 0.3, T.until + 0.2)) {
    const s = t - T.win; RUN.forEach(([d, m], i) => { const k = 'r' + i, e = E_[k]; F[k].u -= 150 * s; walk(w, F, k, 1, t * 11 + i * 1.4); const h = Math.sin(t * 11 + i); CAST.reach(e, 'na', [62, -196 + 14 * h]); CAST.reach(e, 'fa', [-48, -186 - 14 * h]); CAST.nod(e, 0, i === 2 || (i === 1 && s > 0.7) ? -1 : 1); F[k].r = -7; });
    F.hec.u -= 165 * s; walk(w, F, 'hec', 1, t * 8); spear(E_.hec, 0.5 + 0.5 * Math.sin(t * 5), -48, -150); F.hec.r = -4; CAST.nod(E_.hec, -7); F.ihec.u = F.hec.u + 150;
    FOE.forEach((_, i) => { const k = 'f' + i; F[k].u -= 160 * s; walk(w, F, k, 1, t * 8.6 + i * 1.7); spear(E_[k], 0.5 + 0.5 * Math.sin(t * 5 + i * 2), -42, -150); F[k].r = [-9, -4, -11][i]; CAST.nod(E_[k], [-9, -15, -5][i]); });        // (they shout, and each leans his own way; the Achaeans run in silence, all at one angle)
  }

  // ---- the hall: first the quarrel
  const row = on(t, T.quarrel - 0.1, T.heph), Z2 = E_.hzt, hh = E_.hhs, rage = row ? 1 : 0, laugh = go(t, T.laugh, T.laugh + 0.45), ha = (i) => laugh * (0.55 + 0.45 * Math.sin(t * 2.1 + i * 1.7)) , shakeH = (i) => laugh * Math.sin(t * 15 + i * 2.1);
  F.hhs.op = row ? 1 : 0; F.hher.op = row ? 0 : 1; F.ihep.op = 0;
  if (row) { const jab = Math.sin((t - T.quarrel) * 9); CAST.use(hh, 'na', 'fist', [-20, -146], { side: 1 }); CAST.use(hh, 'fa', 'point', [84 + 8 * jab, -214 - 5 * jab]); CAST.nod(hh, -3 + 4 * jab); F.hhs.r = 2 + 1.6 * jab; const up = go(t, T.quarrel + 1.0, T.quarrel + 1.5); CAST.use(Z2, 'na', 'bolt', mix([60, -130], [90, -214], up), { turn: lerp(-64, -8, up), side: 1 }); CAST.nod(Z2, 7 - 5 * up + 1.5 * Math.sin(t * 21) * up); CAST.mane(Z2, 6 - 9 * up, 3 * Math.sin(t * 8) * up); F.hhs.u -= 22 * up; }
  else { CAST.use(Z2, 'na', 'open', mix([62, -128], [40, -136], laugh), { turn: lerp(10, 150, laugh) }); CAST.nod(Z2, -15 * ha(1) + 2.4 * shakeH(1)); CAST.mane(Z2, -15 * ha(1), 5 * shakeH(1)); F.hzt.r = -1.5 * ha(1); F.hzt.y += 1.4 * shakeH(2); }
  Object.entries(SIT).forEach(([k, [, , flip, white]], i) => {
    const o = F['h' + k], e = E_['h' + k], side = flip ? -1 : 1, shy = row ? 1 : 0, slap = Math.max(0, Math.sin(t * 9 + i * 2)) * laugh;
    CAST.use(e, 'na', 'open', mix(white ? [30, -122] : [66, -126], white ? [34, -122 - 26 * slap] : [58, -128 - 30 * slap], laugh), { turn: 12 }); CAST.reach(e, 'fa-open', mix(white ? [58, -132] : [56, -134], white ? [8, -140] : [14, -148], laugh), { turn: lerp(8, 160, laugh) });
    CAST.nod(e, 4 * shy - 17 * ha(i + 2) + 2.6 * shakeH(i + 2), shy && (k === 'apo' || k === 'aph') ? -1 : 1); o.r = side * -3.5 * ha(i + 2) - side * 3 * shy; o.y += 1.6 * shakeH(i + 5);
  });
  this.mouths.forEach((e) => { e.style.opacity = laugh > 0.4 ? 1 : 0; });
  // the cup is given to Hera, and she smiles
  const gave = t >= T.cup + 0.25, Hh = E_.hher; if (!row && t >= T.cup - 0.3) { const g = go(t, T.cup - 0.3, T.cup + 0.2); const lift = go(t, T.cup + 0.5, T.cup + 1.2) * (1 - laugh); CAST.reach(Hh, 'fa-open', mix(mix([58, -132], [88, -150], g), [52, -176], lift), { turn: -8 }); } this.gift.style.opacity = gave ? 1 : 0;

  // ---- then Hephaestus, lame, hurrying, with the wine
  const hp = F.hep, P1 = E_.hep, STEPS = 58, HERE = -52, round = Math.cos(Math.PI * go(t, T.cup - 0.5, T.cup - 0.28) * (1 - go(t, T.cup + 0.65, T.cup + 0.9))), way = t < T.laugh ? lerp(-580, HERE, seg(t, T.heph - 0.15, T.cup - 0.5)) : lerp(HERE, 330, seg(t, T.laugh, T.dark + 0.3) ** 1.1);      // (round: he turns to his mother, gives her the cup, and turns back)
  hp.op = t >= T.heph - 0.2 ? 1 : 0; hp.u = HL + way; hp.sx *= CAST.round(round); const moving = t < T.cup - 0.5 || t > T.laugh, step = ((way / STEPS) % 2 + 2) % 2, limp = moving ? Math.sin(Math.PI * step) : 0; hp.y += 1.02 * CAST.gait(P1, way, STEPS, 9); hp.r = moving ? 7 + 9 * limp : (5 + 1.4 * Math.sin(t * 9)) * Math.sign(round);
  const huff = on(t, T.puff - 0.2, T.laugh + 0.3), hf = huff ? Math.sin((t - T.puff) * 11) : 0; CAST.nod(P1, (moving ? 5 * limp : 9 * go(t, T.puff - 0.3, T.puff)) + 3 * hf); if (huff) { hp.sy *= 1 + 0.018 * hf; hp.sx *= 1 + 0.012 * hf; }
  CAST.use(P1, 'na', 'jug', [74, -168 + 7 * limp], { turn: 14 + 12 * limp }); CAST.use(P1, 'fa', gave ? 'open' : 'cup', gave ? [30, -150 - 6 * limp] : t > T.cup - 0.3 ? mix([80, -196], [90, -174], go(t, T.cup - 0.3, T.cup)) : [80, -198 - 8 * limp], { turn: gave ? 10 : 0, side: 1 });
  [0, 1, 2, 3].forEach((i) => { const a = T.puff + 0.02 + 0.28 * i, p = seg(t, a, a + 0.75), o = F['pu' + i]; o.op = p > 0 && p < 1 ? Math.sin(Math.PI * p) ** 0.6 : 0; o.u = hp.u + 62 + 44 * p; o.y = 462 - 20 * p + 7 * (i % 2); o.sx = o.sy = 0.42 + 0.5 * p; etch(E_['pu' + i], t, a - 0.1, 0, 0.3); });
  F.ihep.op = between(t, T.heph + 0.9, T.laugh, 0.35); F.ih2.op = row ? 1 : 0; F.iz2.op = row ? 1 : 0;

  // ---- the dark beach
  SLEEP.forEach((_, i) => { F['sl' + i].y -= 1.2 * Math.sin(t * 1.6 + i); CAST.shut(E_['sl' + i]); });

  // ---- the names
  F.izeu.op = go(t, T.home + 0.6, T.home + 1.1) * (on(t, T.ever, T.honour) || on(t, T.wife, T.hera) || t > T.seen ? 0 : 1); F.ithe.op = go(t, T.there + 0.9, T.there + 1.4) * (on(t, T.gods - 0.1, T.bad) || on(t, T.wife, T.look) || t > T.seen ? 0 : 1) * (on(t, T.again, T.father) ? 0 : 1); if (on(t, T.again, T.father)) F.izeu.op = 0; F.ihes.op = on(t, T.seen, T.quarrel) ? go(t, T.seen + 1.0, T.seen + 1.4) : 0; F.iach.op = on(t, T.honour, T.win) ? 1 : 0;
  name(E_.izeu, him); name(E_.ithe, me); ['ihes', 'ihep', 'ih2', 'iz2', 'ihec', 'iach'].forEach((x) => name(E_[x], 0.6));
}

// ---------------------------------------------------------------- the shots: from, how the vase is turned, [scale, u, y] at the start and at the end; and, for a turn, to where and how long
const HOLD = [2.62, 40, 484], KN = [58, 508], CH = [14, 412];         // HOLD: the framing for everyone who begs like this in the series
const SHOTS = [
  [0, 0, [3.3, 0, 690], [1.86, 0, 500]], [T.away, 0, [1.86, 0, 500], [1.98, -6, 494]],
  [T.feast - 0.15, EDG - 640, [1.7, EDG - 640, 524], [2.0, EDG - 6, 510], EDG, 1.15], [T.feast + 1.0, EDG, [2.0, EDG - 6, 510], [2.14, EDG - 6, 504]],
  [T.twelve, EDG, [2.14, EDG - 6, 504], [1.72, 10, 500], 0, 1.75], [T.twelve + 1.75, 0, [1.72, 10, 500], [1.9, 40, 494]],
  [T.comes, 0, [2.2, 40, 492], [2.5, 40, 486]], [T.beg - 1.2, 0, [2.5, 40, 486], HOLD],
  [T.hand1, 0, [5.4, ...KN], [5.8, ...KN]], [T.hand2, 0, [5.0, ...CH], [5.4, ...CH]], [T.both, 0, HOLD, HOLD], [T.again - 0.05, 0, HOLD, [1.42, 0, 512], 0, 1.7],
  [T.father, 0, [3.5, 60, 442], [3.7, 60, 440]], [T.ever - 0.1, 0, [2.1, -20, 482], [2.24, -20, 478]],
  [T.honour, AC, [2.5, AC + 34, 556], [2.62, AC + 40, 540]], [T.short - 0.1, AC, [2.3, AC + 40, 500], [2.4, AC + 44, 508]], [T.shame - 0.1, AC + 130, [1.95, AC + 140, 540], [2.1, AC + 190, 540]],
  [T.win, BT, [1.85, BT - 60, 548], [1.9, BT - 210, 548], BT - 150], [T.until, AC + 130, [1.95, AC + 150, 540], [2.12, AC + 140, 540]],
  [T.still, 0, HOLD, [2.9, 36, 474]], [T.grip, 0, [5.4, ...KN], [5.7, ...KN]],
  [T.promise, 0, [4.4, 70, 440], [4.7, 66, 438]], [T.no, 0, [4.6, -14, 398], [4.8, -14, 398]], [T.gods - 0.1, 0, [2.6, 120, 492], [1.62, 380, 500], 370, 1.9],
  [T.bad, 0, [3.3, -14, 428], [3.5, -14, 426]], [T.wife, 0, [2.75, -14, 436], [2.65, -14, 436]],
  [T.look, 0, [2.3, -70, 494], [2.1, -110, 496]], [T.nod, 0, [3.2, 0, 432], [3.5, 0, 428]], [T.never, 0, [4.7, 78, 444], [5.0, 74, 442]], [T.take, 0, [6.0, -16, 384], [6.4, -16, 382]],
  [T.down - 0.2, 0, [3.5, -8, 420], [3.9, -8, 430]], [T.low + 0.02, 0, [0.60, 0, 420], [0.62, 0, 420]],
  [T.seen, 0, [1.9, 44, 500], [1.9, 40, 500]], [T.seen + 1.1, 0, [1.9, 40, 500], [2.0, -70, 498]],        // (first the dive, then the pair that is left)
  [T.quarrel, HL, [2.35, HL + 4, 520], [2.5, HL + 4, 510]], [T.heph, HL - 330, [2.0, HL - 400, 530], [2.15, HL - 110, 520], HL - 110, 2.0], [T.heph + 2.0, HL - 110, [2.15, HL - 110, 520], [2.35, HL - 100, 512]],
  [T.puff - 0.12, HL, [3.9, HL - 34, 474], [4.2, HL - 34, 470]], [T.laugh, HL, [1.62, HL, 530], [1.48, HL, 526]], [T.dark, HL, [1.48, HL, 526], [1.78, BE, 540], BE, T.end - T.dark - 0.12],
];

kit.scene('s12', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's12', PANEL);
    w.label.parentElement.remove(); w.ornU = [EDG + 1250, HL + 1300];
    const NS = 'http://www.w3.org/2000/svg', into = (el, svg, cls) => { const g = document.createElementNS(NS, 'g'); g.innerHTML = svg; if (cls) g.setAttribute('class', cls); el.append(g); return g; };
    this.mouths = [...Object.entries(SIT).map(([k, q]) => into(w.el['h' + k].querySelector('.hd'), MOUTHS[q[3] ? 'white' : 'dark'], 'ha')), into(w.el.hzt.querySelector('.hd'), MOUTHS.dark, 'ha')];
    this.gift = into(w.el.hher.querySelector('.fa-open .hand'), '<g transform="translate(8 -4) scale(1.15)">' + CAST.gilt(CAST.cup) + '</g>');
    this.places = CAST.grounds(w.band, 's12', [[-4100, 1500, 'olympus']]);
    this.dark = kit.h('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 46%, rgba(20,10,4,0) 22%, rgba(12,6,3,.95) 100%);opacity:0"></div>'); kit.stage.append(this.dark);
    this.night = kit.h('<div style="position:absolute;inset:0;background:rgba(14,8,6,1);opacity:0"></div>'); kit.stage.append(this.night);
    this.dust = kit.h('<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:100%;height:100%">' + Array.from({ length: 320 }, (_, i) => '<circle class="du" r="' + n1(1 + 3.4 * hash(i, 3) ** 3) + '" fill="' + ['#E9D9B4', '#CDB588', '#B99A66'][i % 3] + '"/>').join('') + '</svg>'); kit.stage.append(this.dust); this.motes = [...this.dust.querySelectorAll('.du')];
  },
  render(t) {
    const w = this.w, F = {}, i = Math.max(0, SHOTS.findLastIndex((s) => t >= s[0])), [a, r0, A, Z, r1 = r0, dur] = SHOTS[i], b = SHOTS[i + 1]?.[0] ?? END;
    const p = seg(t, a, a + (dur ?? b - a)), q = p * p * (3 - 2 * p), rot = w.rot = lerp(r0, r1, q); let [s, u, y] = mix(A, Z, q);
    w.figs.forEach((f) => { const z = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, F, w);
    // a name that the edge of the picture would cut is left out of that shot
    const inside = (f, g) => (dur || r1 !== r0 ? [[r1, Z]] : [[r0, A], [r1, Z]]).every(([r, c]) => { const h = f.name === 'flat' ? [95, 26] : [22, 120], x = (X(g.u, r) - X(c[1], r)) * c[0], z = (g.y - c[2]) * c[0]; return Math.abs(x) + h[0] * c[0] < 960 && Math.abs(z) + h[1] * c[0] < 540; });
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 || (f.name && !inside(f, g)) ? 0 : g.op, g.r); });
    w.orn.forEach((el, j) => V.place(el, w.ornU[j] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[j] - rot) > 1370 ? 0 : 1));
    V.turn(w, rot); this.places(rot);
    // the nod: it gets darker round him, and then the whole vase shakes, and dust comes down from the rim
    const quake = t > T.low ? Math.exp(-(t - T.low) * 1.9) : 0, sh = quake * 7 / s ** 0.5;
    u += sh * Math.sin(t * 71); y += sh * 0.7 * Math.sin(t * 83 + 1);
    this.dark.style.opacity = (t < T.low + 0.02 ? 0.62 * go(t, T.nod, T.down) + 0.24 * go(t, T.down, T.low) : 0).toFixed(3); this.night.style.opacity = (0.5 * go(t, T.dark + 0.1, T.end - 0.2)).toFixed(3);
    const dusty = on(t, T.low, T.seen); this.dust.style.display = dusty ? '' : 'none';
    if (dusty) this.motes.forEach((e, i) => { const t0 = T.low + 0.05 + 0.9 * hash(i, 1) ** 2, d = Math.max(0, t - t0), x = 960 + 640 * (2 * hash(i, 2) - 1) ** 3 + 260 * (2 * hash(i, 6) - 1), v = 60 + 210 * hash(i, 4); e.setAttribute('cx', n1(x + 10 * Math.sin(d * 3 + i) + (x - 960) * 0.12 * d)); e.setAttribute('cy', n1(-20 + v * d + 190 * d * d * hash(i, 5))); e.style.opacity = d > 0 ? (0.85 * (1 - seg(d, 0.9, 1.9))).toFixed(3) : 0; });
    const st = w.band.style; st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
