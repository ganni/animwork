// Episode 1, scene 8, "The staff", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js) and the
// people of iliad/ep1 (people.js, people_fine.js, cast.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 8).
//
//   The staff is the scene: it is put into his hand, it was a tree, he swears by it, he throws it down, and it lies between them until they go.
//   Its leaves are the only green thing in the episode, and the green goes out of them.
//   As in scene 6, what is only said is scratched in the clay (the cup, the hound, the deer), or it is far round the vase, and the vase turns.
//   At the end he stands up and says it to all of them: they gave her to him, and they have taken her back; and one after another they look down.
//   Briseis too, whom they speak of and nobody looks at: as large as they are, only in line, between the two men. In scene 9 she comes in colour.
//   It begins in the arrangement with which scene 7 ends.
//   u 0 the ring    3200 the mountain where it grew    5600 Hector    7200 the king alone    9400 Priam's wall    11800 the centaurs
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, LINES = CUES.filter((c) => c.say), END = NOW(CUES.at(-1).end);
const L = (k, j = 0) => LINES[k].sentences[j][0], E = (k) => LINES[k].end;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const setT = (el, s) => el && el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), on = (t, a, b) => t >= a && t < b;

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  give: 0.55, take: 1.3, drunk: 2.45, dog: 3.72, deer: 5.0, see: 7.1,
  stump: 9.62, cut: 11.35, bronze: 12.8, leaves: 13.05, bark: 14.55, never: 16.45, swear: 19.0, day: 21.0, fall: 24.35, you: 30.4, tear: 31.95, honour: 34.05, best: 36.0,
  raise: 38.02, throw: 38.5, hit: 38.78, sit: 40.25,
  nestor: 41.55, oldest: 45.1, priam: 47.45, hear: 50.3, better: 52.3, fought: 54.75, listened: 58.3, so: 60.35, call: 63.6, girl: 65.5, army: 68.0, gave: 68.95, king: 70.62,
  yes: 75.625, orders: 79.025, rise: 82.1, all: 82.65, back: 85.55, down: 89.9, up: 93.575, off: 94.175, end: CUES.at(-1).end,
};
NOW.all(T, LINES);                                                     // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who stands where
const S = 1.1, SA = S * CAST.size('achilles'), ACH = -110, AGA = 235, NES = 31, HAND = ACH + SA * 76, HIT = 44;
const MEN = [...[-742, -662, -582, -502].map((u) => [u, false]), ...[470, 550, 630, 710].map((u) => [u, true])];      // as in scenes 1, 6 and 7
const MT = 3200, BAT = 5600, LON = 7200, TRO = 9400, CEN = 11800;
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:#17110E;stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round', GOLD = '#F0C76E';
// ---- scratched in the clay: thin lines that draw themselves
const scratch = (list, w = 2.8) => '<g fill="none" stroke="#17110E" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round">' + list.map((d) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" d="' + d + '"/>').join('') + '</g>';
// someone painted, as a drawing: every colour is clay with a dark edge, every line is dark (.ln draws itself, see inked)
const drawn = (svg) => svg.replace(/<path class="(?:glaze|red|white)"(?: style="[^"]*")?/g, '<path class="ln" pathLength="1" stroke-dasharray="1 2" style="fill:var(--accent);stroke:#17110E;stroke-width:1.9;stroke-linejoin:round"')
  .replace(/class="(?:glaze|clay|white|red)-line"/g, 'class="glaze-line ln" pathLength="1" stroke-dasharray="1 2"').replace(/<circle class="(?:clay|white|red)"/g, '<circle class="glaze"');
const inked = (el, t, a, b, dur = 0.45) => { const c = el.querySelectorAll('.ln, circle'); c.forEach((e, j) => { const o = e.tagName === 'circle', x = a + (b - a - dur) * (o ? 1 : j / c.length), p = go(t, x, x + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = o ? p.toFixed(3) : p > 0.004 ? 1 : 0; }); };      // (the dots last)
const etch = (el, t, a, each = 0.12, dur = 0.5) => el.querySelectorAll('.dr').forEach((e, j) => { const p = go(t, a + each * j, a + each * j + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.004 ? 1 : 0; });
const CUP = ['M-36 -58 C-34 -34 -16 -26 0 -26 C16 -26 34 -34 36 -58 Z', 'M0 -26 V-6 M-16 0 C-12 -6 12 -6 16 0 Z', 'M-36 -52 C-54 -54 -54 -36 -30 -36 M36 -52 C54 -54 54 -36 30 -36', 'M-14 -64 C-10 -70 -16 -74 -12 -80 M4 -64 C8 -70 2 -74 6 -80 M20 -64 C24 -70 18 -74 22 -80'];
const HOUND = ['M31 -37 C44 -34 58 -28 74 -24 C82 -22 84 -14 78 -10 C64 -6 46 -4 32 4', 'M66 -8 L62 -1 L58 -7 M50 -4 L46 4 L42 -1', 'M-8 -56 C-22 -84 -44 -92 -60 -84 C-58 -60 -46 -40 -28 -28', 'M-22 -58 C-32 -72 -42 -76 -50 -74', 'M54 -20 l1 1 M60 -21 l1 1 M57 -15 l1 1 M64 -16 l1 1'];
const DEER = ['M-42 -50 C-20 -62 14 -62 34 -58 C40 -70 44 -84 50 -92 C58 -100 70 -94 80 -86 C76 -81 68 -80 62 -78 C60 -62 54 -46 44 -38 C20 -32 -14 -34 -34 -34 C-46 -38 -50 -46 -42 -50', 'M54 -96 C48 -110 52 -124 64 -130 M52 -106 L42 -116 M54 -114 L48 -128 M60 -95 C62 -106 70 -112 80 -114',
  'M42 -40 L66 -32 L88 -44 M34 -36 L56 -18 L80 -24', 'M-36 -40 L-62 -26 L-88 -36 M-28 -35 L-50 -12 L-78 -10', 'M-45 -49 l-11 -9 M66 -87 l1 0 M-20 -50 l1 1 M0 -50 l1 1 M20 -48 l1 1 M-10 -42 l1 1 M10 -42 l1 1'];

// ---- the speaker's staff: its zero is where a hand holds it, 140 above and 142 below. The nails (.nl) are gold, and so is the knob
const STICK = fill('M-1.4 -124 L5.4 -124 L5 142 L-1 142 Z', 'glaze', RIM) + '<circle class="glaze" cx="2" cy="-131" r="9" style="' + RIM + '"/><circle cx="2" cy="-131" r="6" style="fill:' + GOLD + '"/><circle class="glaze" cx="2" cy="-131" r="2.2"/>' +
  '<g class="nl">' + [-111, -93, -75, -57, -39, 34, 56, 78, 100, 122].map((y) => '<circle cx="2" cy="' + y + '" r="2.3" style="fill:' + GOLD + '"/><circle class="gl" cx="1.4" cy="' + (y - 0.6) + '" r=".8" style="fill:#FFF8E4"/>').join('') + '</g>' + [-120, -26, 134].map((y) => '<path style="fill:none;stroke:' + GOLD + ';stroke-width:2.6" d="M-1.2 ' + y + ' H5.2"/>').join('');
const holding = (c, a, e, b, w, k = 1, dy = 0) => CAST.arm(c, a, e, b, w, 'fist').replace(/(<g class="hand"[^>]*>)/, '$1<g transform="translate(0 ' + dy + ') scale(' + k + ')">' + STICK + '</g>');
const SHOULDER = [[24, -206], [43, -178], [74, -150], 12];
const achilles = () => CAST.swordsman(CAST.hands('na', ...SHOULDER, ['open', 'fist']) + holding('na-staff', ...SHOULDER));
const herald = () => CAST.heraldOld({ no: ['kst', 'na'], add: holding('na-staff', [18, -196], [42, -158], [76, -146], 10.8, 1.19, -12) + CAST.hands('na', [18, -196], [42, -158], [76, -146], 10.8, ['open']) });
const nestor = () => CAST.nestor({ no: ['na'], add: CAST.hands('fa', [-2, -192], [-30, -168], [-62, -182], 11, ['open']) + CAST.hands('na', [18, -192], [42, -160], [80, -152], 11, ['fist', 'open']) });
const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const bird = () => fill('M-34 2 C-20 -9 -2 -12 14 -8 C20 -14 28 -15 34 -11 L48 -8 L34 -5 C28 4 8 9 -10 6 L-36 9 Z') + '<circle class="clay" cx="29" cy="-10" r="1.6"/>' + line('M-26 4 L-10 1 M14 -6 Q18 -2 16 3', 1.4, 'clay-line') +
  '<g class="wg">' + fill('M-12 -6 C-22 -30 -44 -48 -70 -52 C-60 -44 -58 -40 -60 -36 C-50 -34 -48 -30 -50 -26 C-40 -24 -38 -20 -38 -16 C-28 -10 -14 0 6 -2 Z') + line('M-54 -44 L-14 -12 M-46 -32 L-12 -9', 1.4, 'clay-line') + '</g>' +
  '<g class="wg">' + fill('M10 -8 C12 -34 0 -56 -16 -70 C-14 -60 -16 -56 -20 -54 C-14 -46 -14 -42 -18 -40 C-12 -30 -10 -20 -8 -6 Z', 'glaze', 'stroke:var(--accent);stroke-width:1.6') + '</g>';
// ---- a mountain: black, or thinned glaze for one farther off (as in scene 6)
const peak = (i, far) => { const h = (far ? 300 : 210) + (far ? 70 : 110) * hash(i, 5), w = 0.62 * h, k = 30 * (hash(i, 6) - 0.5), p = (x, y) => n1(x) + ' ' + n1(y);
  return fill('M' + p(-w, 0) + ' L' + p(-w * 0.62, -h * 0.34) + ' L' + p(-w * 0.5, -h * 0.32) + ' L' + p(k, -h) + ' L' + p(w * 0.36, -h * 0.5) + ' L' + p(w * 0.5, -h * 0.52) + ' L' + p(w, 0) + ' Z', far ? '' : 'glaze', far ? 'fill:#8F6426' : 'stroke:var(--accent);stroke-width:2.2;stroke-linejoin:round') +
    (far ? '' : fill('M' + p(k, -h) + ' L' + p(k - w * 0.15, -h * 0.80) + ' L' + p(k - w * 0.05, -h * 0.84) + ' L' + p(k + w * 0.03, -h * 0.76) + ' L' + p(k + w * 0.13, -h * 0.83) + ' Z', 'white') + line('M' + p(k * 0.6, -h * 0.7) + ' L' + p(-w * 0.12, -h * 0.4) + ' L' + p(w * 0.05, -h * 0.12) + ' M' + p(w * 0.3, -h * 0.4) + ' L' + p(w * 0.42, -h * 0.1), 1.8, 'clay-line')); };

// ---- the tree it was. The same zero as STICK, which is inside it. Bark (.bk) in pieces, boughs (.bo) with their leaves (.lf)
const GREEN = [104, 122, 58], DRY = [150, 104, 48], TOP = -124, FOOT = 142, WIDE_ = (y) => lerp(6.4, 11.5, (y - TOP) / (FOOT - TOP));
const BOUGHS = [[-120, -1, 34, -62], [-120, 1, 38, -50], [-104, 1, 58, -28], [-94, -1, 60, -34], [-74, 1, 66, -20], [-62, -1, 70, -26], [-40, 1, 62, -24], [-28, -1, 60, -18], [-4, 1, 48, -22], [8, -1, 44, -16]];       // y, side, length, angle
const LEAVES = BOUGHS.flatMap(([, , len], b) => Array.from({ length: Math.round(len / 8) }, (_, j, n = Math.round(len / 8)) => ({ b, at: len * (0.30 + 0.70 * (j + 0.5) / n), up: j % 2 ? 1 : -1, r: 26 + 30 * hash(b * 9 + j, 1), k: 0.85 + 0.35 * hash(b * 9 + j, 2) })));
const LEAF = 'M0 0 C4 -6 12 -8 21 0 C12 8 4 6 0 0 Z';
const tree = () => {
  let bark = ''; const n = 9, h = (FOOT - TOP) / n;
  for (let i = 0; i < n; i++) { const y = TOP + i * h, a = WIDE_(y), b = WIDE_(y + h), j = (k) => 1.8 * (hash(i, k) - 0.5);
    bark += '<g class="bk">' + fill('M' + n1(2 - a) + ' ' + n1(y - 0.6) + ' L' + n1(2 - (a + b) / 2 - 1 + j(1)) + ' ' + n1(y + h / 2) + ' L' + n1(2 - b) + ' ' + n1(y + h + 0.6) + ' H' + n1(2 + b) + ' L' + n1(2 + (a + b) / 2 + 1 + j(2)) + ' ' + n1(y + h / 2) + ' L' + n1(2 + a) + ' ' + n1(y - 0.6) + ' Z', '', 'fill:#5E3A18;stroke:#17110E;stroke-width:1.6;stroke-linejoin:round') +
      line('M' + n1(2 - a * 0.4 + j(3)) + ' ' + n1(y + 4) + ' q-2 ' + n1(h * 0.3) + ' 1 ' + n1(h * 0.6) + ' M' + n1(2 + a * 0.35 + j(4)) + ' ' + n1(y + 10) + ' q2.4 ' + n1(h * 0.25) + ' -1 ' + n1(h * 0.55) + ' M' + n1(2 + j(5)) + ' ' + n1(y + 2) + ' l1 ' + n1(h * 0.3), 1.3) + '</g>'; }
  const bough = ([y, side, len, a], b) => '<g class="bo"><g transform="translate(2 ' + y + ') scale(' + side + ' 1) rotate(' + a + ')">' + line('M0 0 C' + len * 0.3 + ' -4 ' + len * 0.7 + ' 3 ' + len + ' 0', 4.4) + line('M0 0 C' + len * 0.3 + ' -4 ' + len * 0.7 + ' 3 ' + len * 0.92 + ' 0', 1.8, 'bough') + '</g></g>';
  return '<g class="core">' + STICK + '</g><g class="tr">' + BOUGHS.map(bough).join('') + bark + LEAVES.map((l) => '<g class="lf"><path d="' + LEAF + '" style="stroke:#17110E;stroke-width:1.5;stroke-linejoin:round"/>' + line('M3 0 H16', 0.9) + '</g>').join('') + '</g>' +
    '<g class="bld">' + fill('M10 -3.4 H64 V3.4 H10 Z', 'glaze', RIM) + fill('M12 -15 C-3 -12 -11 -6 -14 0 C-11 6 -3 12 12 15 C8 6 8 -6 12 -15 Z', '', 'fill:#C58B36;' + INK) + line('M4 -10 C-4 -7 -8 -3 -10 0', 1.4, 'white-line') + '</g>';
};
const LFX = LEAVES.map((l) => { const [y, side, , a] = BOUGHS[l.b], q = a * RAD, x0 = 2 + side * l.at * Math.cos(q), y0 = y + l.at * Math.sin(q); return { ...l, x: x0, y: y0, ang: side > 0 ? a + l.up * l.r : 180 - a - l.up * l.r }; });
const stump = () => fill('M-9.5 -34 C-9 -22 -12 -10 -26 -2 L-34 0 H36 L28 -3 C16 -10 13 -20 13.5 -34 Z', '', 'fill:#5E3A18;stroke:#17110E;stroke-width:1.8;stroke-linejoin:round') + line('M-4 -28 C-4 -16 -8 -8 -16 -3 M4 -28 C4 -18 5 -8 3 -2 M9 -26 C9 -16 13 -8 20 -4', 1.3) +
  '<g class="face"><ellipse cx="2" cy="-34" rx="11.8" ry="4.4" style="fill:#EBD3A0;' + INK + '"/>' + line('M-4 -34 a6 2 0 1 0 12 0 a6 2 0 1 0 -12 0 M0 -34 a2 .8 0 1 0 4 0', 0.9) + '</g>';

// ---- the battle: some stand against him, some run. On their backs they are the same men
const FIGHT = Array.from({ length: 6 }, (_, i) => ({ u: BAT - 190 + 122 * i - (i % 2 ? 40 : 0), run: i % 2 > 0, m: [1, 4, 0, 3, 6, 2][i] })), HEC0 = BAT - 560, HEC1 = BAT + 210;
const DEAD = [[-470, 5, 0, 84], [-360, 2, 0, -86], [-250, 7, 0, 83], [-415, 4, 40, -84], [-305, 3, 38, 86], [530, 1, 0, -84], [650, 6, 0, 84], [590, 0, 40, 82]];        // from the middle, which man, how high he lies on the others, on which side
const corpse = (i) => CAST.soldier(i, { stand: true, bare: true, hand: 'open' });
// ---- the king alone: what he tears is his own heart
const TEAR = ['M40 -170 C34 -156 26 -142 16 -128', 'M30 -172 C24 -158 16 -144 6 -131', 'M20 -172 C14 -160 6 -146 -4 -134'];
const lonely = () => CAST.agamemnon({ seated: true, no: ['kst', 'na'], add: TEAR.map((d) => '<path class="tear" pathLength="1" stroke-dasharray="1 2" style="fill:none;stroke:#D8432A;stroke-width:4;stroke-linecap:round" d="' + d + '"/>').join('') + CAST.hands('na', [34, -172], [66, -142], [100, -162], 14, ['open']) });
// ---- Priam on his wall; the centaurs
const priam = () => CAST.priam({ add: CAST.hands('fa', [-16, -204], [-44, -218], [-16, -250], 11, ['open']) });
const ROCK = fill('M-30 6 L-24 -16 L-4 -27 L20 -22 L31 -4 L24 16 L0 24 L-22 20 Z', '', 'fill:#8F6426;' + INK) + line('M-14 -14 L-2 -6 L-8 8 M10 -16 L14 0 L6 12', 1.6);
const PINE = line('M-96 0 H70', 8) + [-92, -76, -60, -44, -28].map((x, i) => line('M' + x + ' 0 l-20 ' + (-24 - i) + ' M' + x + ' 0 l-20 ' + (24 + i) + ' M' + (x + 6) + ' 0 l-16 ' + (-16 - i) + ' M' + (x + 6) + ' 0 l-16 ' + (16 + i), 3)).join('');
const CENTAURS = [[150, () => CAST.centaur({ add: '<g class="rk" transform="translate(50 -284)">' + ROCK + '</g>' })], [430, () => CAST.centaur({ old: true, add: '<g class="rk" transform="translate(48 -256) rotate(24)">' + PINE + '</g>' })]];
const RANGE = Array.from({ length: 11 }, (_, i) => i);

const word = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscr(w), name: true }), over = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscrW(w, true), name: 'flat' });
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: '<defs><filter id="s8-ghost" filterUnits="userSpaceOnUse" x="-200" y="-420" width="400" height="460" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="1.1" result="a"/><feMorphology in="SourceAlpha" operator="erode" radius="1.1" result="b"/>' +
      '<feComposite in="a" in2="b" operator="out" result="c"/><feFlood flood-color="#17110E"/><feComposite in2="c" operator="in"/></filter></defs>' },
    // the ring
    { k: 'b1', u: 534, y: 352, s: 0.8, svg: bird() },
    ...MEN.flatMap(([u, flip], i) => [{ k: 'w' + i, u, flip, s: CAST.tall(i), svg: CAST.soldier(i, { stand: true, bare: true, hand: 'open' }) }, { k: 'v' + i, u, flip, s: CAST.tall(i), svg: CAST.soldier(i, { stand: true, spear: false }) }, { k: 'm' + i, u, flip, s: CAST.tall(i), svg: CAST.soldier(i) }]),
    { k: 'thr', u: AGA + 30, flip: true, svg: throne() }, { k: 'her', u: HAND + 1.078 * 82, flip: true, svg: herald() }, { k: 'der', u: AGA, s: 0.8, svg: scratch(DEER, 3.2) },
    { k: 'aga', u: AGA, flip: true, svg: CAST.agamemnon() }, { k: 'agg', u: AGA, flip: true, svg: CAST.speaker() }, { k: 'cup', u: 62, y: 424, s: 0.95, svg: scratch(CUP, 3) },
    { k: 'gir', u: ACH + 58, svg: drawn(CAST.briseis()) },
    { k: 'gho', u: ACH, s: SA, svg: '<g filter="url(#s8-ghost)">' + achilles() + '</g>' }, { k: 'ach', u: ACH, s: SA, svg: achilles() }, { k: 'nes', u: NES, svg: nestor() }, { k: 'stf', u: HAND, s: SA, svg: STICK },
    word('iach', ACH - 108, 470, 'АХИЛЛЭС'), word('iaga', 358, 424, 'АГАМЭМНОН'), over('ines', NES - 10, 408, 'НЭСТОР'),
    // the mountain where it grew
    ...RANGE.map((i) => ({ k: 'pf' + i, u: MT + (i - 5) * 132, s: 1, svg: peak(i, true) })), ...RANGE.filter((i) => i !== 5).map((i) => ({ k: 'pn' + i, u: MT + (i - 5) * 150 + (i < 5 ? -26 : 26), s: 0.9, svg: peak(i + 40, false) })), { k: 'stu', u: MT, s: SA, svg: stump() }, { k: 'tre', u: MT, s: SA, svg: tree() },
    // Hector
    ...DEAD.slice(0, 5).map(([d, m], i) => ({ k: 'd' + i, u: BAT + d, s: 1, svg: corpse(m) })), { k: 'hec', u: BAT, s: 1.03, svg: CAST.hector({ level: true }) }, ...DEAD.slice(5).map(([d, m], i) => ({ k: 'd' + (i + 5), u: BAT + d, s: 1, svg: corpse(m) })),
    ...FIGHT.map((f, i) => ({ k: 'k' + i, u: f.u, flip: !f.run, s: CAST.tall(f.m), svg: f.run ? corpse(f.m) : CAST.soldier(f.m, { stand: true, level: true }) })), word('ihec', BAT, 430, 'ХЭКТОР'),
    // the king alone
    { k: 'lot', u: LON, flip: true, svg: throne() }, { k: 'lon', u: LON, flip: true, svg: lonely() },
    // Priam's wall
    { k: 'pri', u: TRO, s: 0.79, svg: priam() }, ...CAST.troy('tw', TRO - 660, TRO + 660, { h: 120 }), word('ipri', TRO - 92, 450, 'ПРИАМ'), { k: 'bt0', u: TRO - 700, s: 1, svg: CAST.border() }, { k: 'bt1', u: TRO + 700, s: 1, svg: CAST.border() },
    // the centaurs
    ...RANGE.map((i) => ({ k: 'cf' + i, u: CEN + (i - 5) * 132, s: 1, svg: peak(i + 7, true) })), ...[-900, -760, -640, 720, 850, 990].map((d, i) => ({ k: 'cn' + i, u: CEN + d, s: 0.8, svg: peak(i + 60, false) })),
    ...[[-60, 1], [-200, 6]].map(([d, m], i) => ({ k: 'l' + i, u: CEN + d, s: CAST.tall(m), svg: CAST.soldier(m, { stand: true, level: true }) })), ...CENTAURS.map(([d, f], i) => ({ k: 'c' + i, u: CEN + d, flip: true, s: 0.98, svg: f() })), { k: 'ne2', u: CEN - 400, svg: nestor() }, over('ine2', CEN - 392, 408, 'НЭСТОР'),
  ],
};

// ---------------------------------------------------------------- how they move
const says = (who, t) => LINES.reduce((m, l) => (l.who === who ? Math.max(m, clamp(Math.min((t - l.start + 0.15) / 0.3, (l.end + 0.3 - t) / 0.4))) : m), 0);
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = 'var(--lit,#F1E6D2)'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const face = (F, k, p) => { F[k].sx *= CAST.round(Math.cos(Math.PI * p)); };       // p from 0 to 1: he turns round
const flap = (el, f) => el.querySelectorAll('.wg').forEach((g, i) => setT(g, 'translate(0 -5) scale(1 ' + (i ? f * 0.95 : f).toFixed(3) + ') translate(0 5)'));
const lie = (F, k, r, y) => { F[k].r = r; F[k].y = y; };
const HOLD = [72, -150];

// ---------------------------------------------------------------- whole bodies (bodies.js), in the place of the standing figures where somebody does more than speak
const { whole } = BODY, { add } = FG;

// ---- Achilles with the staff: back over his far leg, then his whole weight behind it; he stands over it, and sits down
const HIS = { who: 'achilles', cloak: true, sword: 1 };
const HURL = [
  [T.raise, { hx: 0, hy: -131, near: [16], far: [-24], lean: 1, head: 0, armN: [58, 42], armF: [-22, 50], tn: 0, wind: 1 }],
  [T.raise + 0.27, { hx: -17, hy: -124, near: [20, 0, 16], far: [-38], lean: -15, head: 8, armN: [150, 38], armF: [44, 38], tn: -36, wind: -3 }],
  [T.throw - 0.14, { hx: -20, hy: -122, near: [22, 0, 20], far: [-38], lean: -18, head: 10, armN: [154, 40], armF: [50, 34], tn: -42, wind: -3 }],
  [T.throw, { hx: 10, hy: -113, near: [46], far: [-42, 34], lean: 19, head: -8, armN: [92, 10], armF: [-44, 26], tn: -10, wind: 6 }, 1.8],
  [T.throw + 0.12, { hx: 15, hy: -105, near: [46], far: [-42, 42], lean: 35, head: -18, armN: [36, 14], armF: [-60, 20], tn: 0, wind: 9 }, 0.7],
  [T.hit + 0.42, { hx: 16, hy: -107, near: [46], far: [-42, 42], lean: 31, head: -17, armN: [24, 18], armF: [-40, 30], tn: 0, wind: 3 }],
  [T.hit + 1.2, { hx: 27, hy: -130, near: [46], far: [6], lean: 2, head: 0, armN: [12, 32], armF: [-14, 44], tn: 0, wind: 0 }],
  [T.sit, { hx: 27, hy: -130, near: [46], far: [6], lean: 2, head: 0, armN: [12, 32], armF: [-14, 44], tn: 0, wind: 0 }],
  [T.sit + 0.34, { hx: 20, hy: -102, near: [56], far: [-18, 34], lean: 15, head: -2, armN: [22, 52], armF: [-8, 50], tn: 0, wind: 4 }],
  [T.sit + 0.66, { hx: 10, hy: -73, near: [56], far: [-44, 60], lean: 9, head: 6, armN: [40, 58], armF: [-12, 58], tn: 0, wind: 0 }],
  [T.nestor, { hx: 10, hy: -73, near: [56], far: [-44, 60], lean: 5, head: 10, armN: [40, 56], armF: [-12, 58], tn: 0, wind: 0 }],
];
const RISE = [
  [T.rise, { hx: 10, hy: -73, near: [56], far: [-44, 60], lean: 6, head: 4, armN: [40, 58], armF: [-12, 58], wind: 0 }],
  [T.rise + 0.22, { hx: 24, hy: -98, near: [54], far: [-24, 34], lean: 20, head: -10, armN: [20, 60], armF: [-20, 58], wind: 4 }],
  [T.rise + 0.5, { hx: 20, hy: -131, near: [30], far: [6], lean: 1, head: 0, armN: [8, 34], armF: [-6, 40], wind: 0 }], [T.rise + 1, { hx: 0, hy: -131, near: [13], far: [-13], lean: 1, head: 0, armN: [8, 34], armF: [-6, 40], wind: 0 }],
];
const RELEASE = HURL[3][1], GONE = 2.52;                               // the staff leaves his hand there; how many whole steps of two he goes at the end

// ---- the centaurs, unturned: the hind hooves stay where they are, the body rises at the hip (a, degrees), the fore legs beat
const beast = (i, a, paw, na, fa, rock, bend = 0) => {
  const beat = Math.sin(paw), legs = [[8 - a, -10 - a, 6 - a], [-6 - a, -18 - a, 2 - a], [lerp(6, 62, seg(a, 0, 14)) + 16 * beat, lerp(0, -26, seg(a, 0, 14)) - 14 * beat, lerp(6, -38, seg(a, 0, 14))], [lerp(18, 40, seg(a, 0, 14)) - 18 * beat, lerp(-14, -52, seg(a, 0, 14)) + 16 * beat, lerp(-10, -50, seg(a, 0, 14))]];
  const svg = CAST.centaur({ old: i === 1, legs, add: '<g class="rk" transform="' + rock + '">' + (i ? PINE : ROCK) + '</g>' }), box = document.createElementNS('http://www.w3.org/2000/svg', 'g'); box.innerHTML = '<g transform="rotate(' + n1(-a) + ' -84 -118)">' + svg + '</g>';
  CAST.reach(box, 'na', na); CAST.reach(box, 'fa', fa, { side: -1 }); setT(box.querySelector('.w-up'), 'rotate(' + n1(bend) + ' 0 -145)'); return box.innerHTML;
};

function anim(t, F, w) {
  const E_ = w.el, br = Math.sin(t * 2.4);
  // ---- the ring: it sits; when "every one of you wants Achilles" it stands and stretches out its hands to him; at the end it goes away
  const want = between(t, T.day + 0.35, T.fall - 0.05, 0.5), flinch = bump(t, T.hit, T.hit + 0.9), start = bump(t, T.drunk, T.drunk + 0.8), off = t >= T.up;
  MEN.forEach(([u, flip], i) => {
    const side = flip ? 1 : -1, m = F['m' + i], b = F['w' + i], v = F['v' + i], far = flip ? i - 4 : 3 - i, gets = T.up + 0.05 + 0.07 * far, goes = gets + 0.5, up = seg(t, gets, goes);
    const wants = on(t, T.day, T.fall), stands = off && up > 0;
    b.op = wants ? 1 : 0; v.op = stands ? 1 : 0; m.op = b.op || v.op ? 0 : 1;
    m.r = 0.8 * Math.sin(t * 1.3 + i * 1.9) + side * (6 * flinch * (0.6 + 0.6 * hash(i)) + 3 * start * (0.5 + 0.6 * hash(i, 1)));
    if (t > T.rise) {                                                   // they look up at him; and then, one after another, down
      const low = go(t, T.down + 0.16 * far + 0.12 * hash(i, 2), T.down + 0.16 * far + 0.75); CAST.nod(E_['m' + i], -7 * go(t, T.rise + 0.1 * far, T.rise + 0.6 + 0.1 * far) * (1 - low) + 27 * low); m.r += (flip ? -1 : 1) * 3 * low;
    }
    if (wants) {
      const p = clamp(want * 1.3 - 0.06 * far), q = E_['w' + i], sway = Math.sin(t * 2.2 + i * 1.7); b.u -= side * (18 + 26 * p); b.sy *= lerp(0.9, 1, clamp(p * 2)); b.r = -side * (4 + 5 * p + 1.2 * sway);
      CAST.reach(q, 'na', mix([44, -146], [84 + 3 * sway, -214 + 5 * sway], p)); CAST.reach(q, 'fa', mix([-26, -146], [58 - 3 * sway, -232 - 4 * sway], p), { side: -1 }); CAST.nod(q, -6 * p);
    }
    if (stands) {                                                       // everyone goes to the right: those on the left come past him
      const s = Math.max(0, t - goes), d = 205 * s * Math.min(1, s / 0.5); v.u += d; if (flip) v.sx *= CAST.round(Math.cos(Math.PI * seg(t, goes - 0.1, goes + 0.14))); whole(w, 'v' + i, BODY.kneels(i, 1 - up, { t, far: -d / Math.abs(m.sx), low: 24 }));      // (nobody looks at him)
    } else whole(w, 'v' + i, '');
  });
  const fl = F.b1; fl.u = 534 + 170 * t; fl.y = 338 - 10 * t; fl.op = t < T.drunk ? 1 : 0; fl.r = -6; flap(E_.b1, 0.18 + 0.82 * Math.cos(t * 9.5 + 1));

  // ---- the herald brings the speaker's staff
  const H = F.her, gone = go(t, T.take + 0.1, T.take + 0.4), away = Math.max(0, t - T.take - 0.35); H.op = t < T.drunk ? 1 : 0; CAST.use(E_.her, 'na', t < T.take ? 'staff' : 'open', mix([60, -146], [76, -146], go(t, 0, T.give)), t < T.take ? { turn: 0 } : {});
  H.u += 30 * (1 - go(t, -0.6, T.give)); CAST.nod(E_.her, 7 * bump(t, T.take - 0.3, T.take + 0.7)); if (gone) face(F, 'her', gone); if (away) { H.u += 170 * away; H.y += walkLegs(V, E_.her, clamp(away * 4), t * 9); }

  // ---- Achilles, and the staff in his hand
  const ach = F.ach, A = E_.ach, me = says('ACHILLES', t), beat = me * Math.sin(t * 2.6), sit = go(t, T.sit, T.sit + 0.7) * (1 - go(t, T.rise, T.rise + 0.45)), want2 = go(t, T.day + 0.4, T.day + 1.5) * (t < T.fall ? 1 : 0);
  let arm = ['staff', HOLD], turn = 0;
  if (t < T.take) arm = ['open', mix([38, -146], [74, -158], go(t, 0.35, T.take))];
  else if (t < T.see) { const p = between(t, T.drunk - 0.1, T.see - 0.05, 0.35); arm[1] = mix(HOLD, [82, -164], p); turn = 70 * p + 3 * beat * p; }                // he points it at the king
  else if (on(t, T.swear, T.day)) { const p = go(t, T.swear + 0.45, T.swear + 1.0); arm[1] = mix(HOLD, [66, -194], p); turn = -4 * p; }                         // he swears
  else if (on(t, T.day, T.fall)) { arm[1] = [66, -194]; turn = -4; }
  else if (on(t, T.honour, T.raise)) arm[1] = [72, -150 + 3 * beat];
  else if (on(t, T.raise, T.throw)) { const p = go(t, T.raise, T.throw - 0.06), q = seg(t, T.throw - 0.08, T.throw); arm[1] = mix(mix(HOLD, [52, -230], p), [78, -226], q); turn = lerp(-34 * p, -8, q); }
  else if (t >= T.throw) { const q = eo(seg(t, T.throw, T.throw + 0.22)); arm = [q < 1 || t < T.throw + 0.7 ? 'open' : 'fist', mix(mix([78, -226], [70, -136], q), [40, -140], go(t, T.throw + 0.5, T.throw + 1.1))]; }
  if (arm[0] === 'staff') CAST.use(A, 'na', 'staff', arm[1], { turn }); else CAST.use(A, 'na', ...arm);
  CAST.draw(A, 0);
  const sulk = go(t, T.king + 0.9, T.king + 1.5) * (1 - go(t, T.rise, T.rise + 0.3)), hot = bump(t, T.throw - 0.15, T.hit + 0.3), glare = go(t, T.orders + 0.2, T.orders + 0.6);
  CAST.nod(A, 1.6 * beat - 5 * between(t, T.swear + 0.4, T.day, 0.3) + 9 * between(t, T.sit + 0.3, T.king + 0.9, 0.6) + 7 * sulk * (1 - glare) + 8 * hot, Math.cos(Math.PI * sulk * (1 - glare)));
  setT(A.querySelector('.w-up'), 'translate(0 ' + n1(44 * sit) + ') rotate(' + n1(-7 * sit + 7 * hot) + ' 0 -120)'); A.querySelector('.w-legs').style.opacity = sit < 0.3 ? 1 : 0; A.querySelector('.w-kneel').style.opacity = sit < 0.3 ? 0 : 1;
  ach.r = 0.4 * br * (1 - sit);
  const turnL = go(t, T.back - 0.15, T.back + 0.25), went = GONE * BODY.stride * seg(t, T.off, T.end - 0.5) ** 1.12, m = seg(t, T.off - 0.05, T.off + 0.3) * (1 - seg(t, T.end - 0.62, T.end - 0.5));                    // and he goes the other way
  if (turnL) { face(F, 'ach', turnL); ach.u = ACH - SA * went; }
  if (on(t, T.raise, T.nestor)) { const q = BODY.moves(HURL, t); ach.r = 0; whole(w, 'ach', BODY.athlete(0, { ...q, ...HIS, ...(t < T.throw ? { has: [q.tn, STICK] } : { handN: t < T.sit ? 'open' : 'fist' }) })); }
  else if (t >= T.rise) {                                              // "I won't fight you" to the king; "all of you": he turns to them, and his hand goes out to them
    const q = BODY.moves(RISE, t), p = BODY.phase(went), v = Math.sin(p * 2 * Math.PI); ach.r = 0;
    const speak = go(t, T.all + 0.2, T.all + 0.9) * (1 - go(t, T.down, T.down + 0.8)), show = go(t, T.back, T.back + 0.6) * (1 - go(t, T.back + 2.6, T.back + 3.2));
    q.armN = mix(q.armN, mix([34, 52], [66, 24], show), speak); q.head += -2 * speak + 8 * go(t, T.down, T.down + 0.9);
    whole(w, 'ach', BODY.athlete(0, { ...q, ...HIS, handN: 'open', ...(t > T.off - 0.05 ? { legs: FG.walk(p, m), hy: undefined, hx: 0, lean: 1 + 7 * m, head: -3 * m, armN: [8 - 26 * m * v, 34 + 14 * m], armF: [-6 + 28 * m * v, 40 + 12 * m], wind: 9 * m } : {}) }));
  } else whole(w, 'ach', '');
  ach.op = 1 - want2; F.gho.op = 0.9 * go(t, T.day + 0.3, T.day + 0.9) * (t < T.fall ? 1 : 0); if (F.gho.op) { CAST.use(E_.gho, 'na', 'staff', [66, -194], { turn: -4 }); CAST.draw(E_.gho, 0); CAST.nod(E_.gho, -5); }       // when they want him he is not there: only his outline, scratched

  // ---- the staff thrown down: it strikes the border, cracks it, falls over, rolls
  const st = F.stf; st.op = t >= T.throw ? 1 : 0;
  if (st.op) {
    const a = seg(t, T.throw, T.hit) ** 1.6, b = seg(t, T.hit, T.hit + 0.46), roll = eo(seg(t, T.hit + 0.5, T.hit + 1.9)), hop = 9 * Math.sin(Math.PI * seg(t, T.hit + 0.46, T.hit + 0.66)) + 3 * Math.sin(Math.PI * seg(t, T.hit + 0.66, T.hit + 0.8));
    const low = SA * FOOT, lean = (r, foot) => [foot + low * Math.sin(r * RAD), 704 - low * Math.cos(r * RAD), r], h = BODY.held(RELEASE, 42), P0 = [ACH + SA * h[0], 704 + SA * h[1], RELEASE.tn];
    if (t < T.hit) [st.u, st.y, st.r] = mix(P0, lean(14, HIT), a);
    else { [st.u, st.y, st.r] = lean(lerp(14, 90, b * b), HIT - 84 * b * b); st.u += 26 * roll; st.y -= 6 * b * b + hop; st.r -= hop * 0.6; }       // (it stands on its foot for a moment, and the foot slips back)
    const f = roll * 4 * Math.PI, nl = E_.stf.querySelector('.nl'); setT(nl, 'translate(' + n1(3.2 * Math.sin(f)) + ' 0)'); nl.style.opacity = Math.cos(f) > -0.15 ? 1 : 0;
  }
  this.crack.querySelectorAll('.dr').forEach((e, i) => { const p = seg(t, T.hit + 0.02 * i, T.hit + 0.10 + 0.05 * i); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0 ? 1 : 0; });
  const cx = X(HIT, w.rot) - X(HIT); this.crack.style.opacity = Math.abs(w.rot) < 900 ? 1 : 0; setT(this.crack, 'translate(' + n1(cx) + ' 0)');

  // ---- the king
  const speaks = t >= T.yes || on(t, T.drunk, T.see), him = says('AGAMEMNON', t), hb = him * Math.sin(t * 2.3), red = t >= T.yes ? 0.35 + 0.65 * go(t, T.orders, T.orders + 0.5) * (0.85 + 0.15 * Math.sin(t * 19)) : 0.35 + 0.65 * between(t, T.dog, T.see, 0.3);
  F.aga.op = speaks ? 0 : 1; F.agg.op = speaks ? 1 : 0; F.aga.r = 0.7 * Math.sin(t * 1.7) - 2.4 * start; F.agg.r = 0.8 * Math.sin(t * 1.5) * him - 2.2 * between(t, T.orders, T.rise + 0.4, 0.3) - 2.4 * start;
  CAST.nod(E_.aga, -5 * between(t, T.girl + 0.9, T.king, 0.5)); CAST.nod(E_.agg, -4 * between(t, T.dog, T.deer, 0.25) + 6 * between(t, T.deer + 0.2, T.see + 0.5, 0.3) + 8 * (bump(t, T.yes + 0.35, T.yes + 1.1) + 0.7 * bump(t, T.yes + 1.2, T.yes + 1.9)) - 3 * between(t, T.orders, T.rise + 0.4, 0.3));
  if (t < T.yes) CAST.use(E_.agg, 'na', t < T.deer ? 'fist' : 'open', mix([66, -138], [44, -158], go(t, T.deer, T.deer + 0.3)), { side: 1 }); else if (t < T.orders - 0.05) CAST.use(E_.agg, 'na', 'open', [92, -160 + 6 * hb]); else if (t < T.rise + 0.1) CAST.use(E_.agg, 'na', 'point', mix([84, -160], [108, -236 + 4 * hb], go(t, T.orders - 0.05, T.orders + 0.35))); else CAST.use(E_.agg, 'na', 'fist', mix(mix([108, -236 + 4 * hb], [46, -188], go(t, T.rise + 0.1, T.rise + 0.45)), [70, -138], go(t, T.rise + 0.35, T.rise + 0.8)));
  setT(E_.agg.querySelector('.back'), 'translate(-70 0)'); CAST.reach(E_.agg, 'bk', [-58, -176]);        // (his staff is behind him here, away from his face)
  this.wraths.forEach((g) => { g.style.opacity = red.toFixed(3); });
  const hound = between(t, T.dog, T.deer + 0.1, 0.2); E_.agg.querySelector('.hound').style.opacity = hound.toFixed(3); if (hound) etch(E_.agg.querySelector('.hound'), t, T.dog, 0.08, 0.3);
  F.cup.op = on(t, T.drunk, T.dog) ? 1 : 0; if (F.cup.op) etch(E_.cup, t, T.drunk + 0.35, 0.1, 0.3); F.cup.r = 14 * go(t, T.drunk + 0.7, T.drunk + 1.2);
  const run = seg(t, T.deer + 0.25, T.see), d = F.der; d.op = on(t, T.deer, T.see) ? 1 : 0;               // his heart jumps out of him and runs
  if (d.op) { etch(E_.der, t, T.deer - 0.05, 0.03, 0.3); const z = lerp(0.42, 0.78, seg(run, 0, 0.35)); d.sx = d.sy = z; d.u = AGA - 26 + 460 * run ** 1.25; const j = (run * 3.2) % 1; d.y = lerp(566, 446, eo(seg(run, 0, 0.3))) - 26 * Math.sin(Math.PI * j) * (run > 0 ? 1 : 0); d.r = 13 * (j - 0.5) * (run > 0 ? 1 : 0); }
  if (off) { const g = 205 * Math.max(0, t - T.up - 0.5); face(F, 'agg', go(t, T.up + 0.2, T.up + 0.55)); F.agg.u += g; F.agg.y -= 2.5 * Math.abs(Math.sin(t * 6)); F.thr.op = 1; F.iaga.op = 1 - go(t, T.up + 0.2, T.up + 0.6); }

  // ---- Nestor
  const nes = F.nes, N = E_.nes, he = says('NESTOR', t), nb = he * Math.sin(t * 2.0), rise = go(t, T.nestor + 0.55, T.nestor + 1.9), both = t >= T.priam; nes.op = t >= T.nestor ? 1 : 0; nes.r = 0.6 * br;
  const inHis = CAST.stoops(N, 58 * (1 - rise), 6 * (1 - rise) + 10 * bump(t, T.nestor + 0.3, T.nestor + 1.8));       // (he leans over his stick, and gets up on it)
  const left = t >= T.king ? go(t, T.king, T.king + 0.4) * (1 - go(t, T.yes - 0.1, T.yes + 0.3)) : between(t, T.better + 1.5, T.fought, 0.35);
  N.querySelector('.stick').style.opacity = both ? 0 : 1; F.nes.u += off ? 190 * Math.max(0, t - T.up - 0.4) : 0;
  setT(N.querySelector('.stick'), 'translate(-20 0)');                  // (nearer to him, or he seems to hold the king's staff)
  if (!both) CAST.use(N, 'na', 'fist', inHis(lerp(67, 60, rise), lerp(-98, -152, rise))); else CAST.use(N, 'na', 'open', on(t, T.king, T.yes) ? [56, -160 + 7 * nb] : mix([70, -142 + 5 * nb], [66, -152 + 5 * nb], go(t, T.call - 0.1, T.call + 0.35)));
  const across = go(t, T.girl + 0.5, T.girl + 1.0) * (t < T.king ? 1 : 0); CAST.use(N, 'fa', 'open', both && !off ? [-58 - 8 * across, -172 + 4 * across - 5 * nb] : [-30, -140], { side: -1 }); N.querySelector('.fa-open').style.opacity = both ? 1 : 0; if (left) face(F, 'nes', left);
  if (t > T.rise) { const q = go(t, T.rise + 0.1, T.rise + 0.9); CAST.use(N, 'na', 'open', mix([66, -152], [30, -122], q)); CAST.use(N, 'fa', 'open', mix([-58, -172], [-30, -128], q), { side: -1 }); }      // (it was no use: he lets his hands sink)
  CAST.nod(N, 1.5 * nb + 8 * (1 - rise) - 3 * between(t, T.oldest, T.priam) + 14 * go(t, T.down, T.down + 0.8), 1);
  // Briseis: she is drawn when he says her name, his hand goes across her, and when he turns to the other matter she is gone. (While the picture was with the centaurs Achilles has made room for her)
  const g = F.gir, eyes = go(t, T.gave, T.gave + 0.5); g.op = t < T.girl - 0.4 ? 0 : 1 - go(t, T.king + 0.05, T.king + 0.9);
  if (g.op) { inked(E_.gir, t, T.girl - 0.4, T.girl + 0.8); CAST.nod(E_.gir, -2 + 13 * eyes); E_.gir.querySelector('.open').style.opacity = eyes > 0.4 ? 0 : 1; E_.gir.querySelector('.low').style.opacity = eyes > 0.4 ? 1 : 0; }
  const room = on(t, T.so, T.yes) ? 45 : 0; ach.u -= room;

  // ---- the mountain: the tree, the bronze, the staff
  const tr = E_.tre, cut = go(t, T.cut, T.cut + 0.5), Y0 = 704 - SA * 34 - SA * FOOT; F.tre.y = Y0 - 20 * cut; F.tre.r = 2.2 * Math.sin(Math.PI * seg(t, T.cut, T.cut + 0.8)) + 0.8 * Math.sin(t * 1.5) * (1 - cut); E_.stu.querySelector('.face').style.opacity = cut > 0.05 ? 1 : 0;
  const p1 = seg(t, T.leaves, T.leaves + 1.3), y1 = lerp(TOP - 14, 40, p1), p2 = seg(t, T.bark, T.bark + 1.45), y2 = lerp(FOOT + 6, TOP - 12, p2), bld = tr.querySelector('.bld');
  // the axe is raised, swings down round the end of its handle, and is taken away
  const chop = on(t, T.cut - 0.9, T.cut + 0.5), high = lerp(44, 74, go(t, T.cut - 0.85, T.cut - 0.24)) * (1 - seg(t, T.cut - 0.2, T.cut) ** 2) + 16 * go(t, T.cut + 0.16, T.cut + 0.48);
  bld.style.opacity = Math.max(between(t, T.cut - 0.85, T.cut + 0.48, 0.24), between(t, T.leaves - 0.18, T.leaves + 1.38, 0.12), between(t, T.bark - 0.09, T.bark + 1.6, 0.12)).toFixed(3);
  if (chop) setT(bld, 'translate(' + n1(4 + 14 * go(t, T.cut + 0.16, T.cut + 0.48)) + ' ' + FOOT + ') rotate(' + n1(high) + ' 78 8)'); else if (t < T.bark - 0.1) setT(bld, 'translate(' + n1(12 + 5 * Math.sin(t * 34)) + ' ' + n1(y1) + ') rotate(-32)'); else setT(bld, 'translate(' + n1(13 + 3 * Math.sin(t * 30)) + ' ' + n1(y2) + ') rotate(34)');
  if (on(t, T.stump - 0.2, T.swear)) {
    const free = (y) => (y - TOP + 14) / (54 - TOP) * 1.3 + T.leaves, floor = FOOT + 34 - 3 + 20 / SA, dry = go(t, T.never, T.never + 1.5);
    tr.querySelectorAll('.bo').forEach((e, i) => { const s = t - free(BOUGHS[i][0]), side = BOUGHS[i][1]; if (s <= 0) { setT(e, ''); e.style.opacity = 1; return; } const y = Math.min(330 * s * s, floor - BOUGHS[i][0] - 4); setT(e, 'translate(' + n1(side * 46 * Math.min(s, 1)) + ' ' + n1(y) + ') rotate(' + n1(side * 70 * Math.min(s, 0.9)) + ' 2 ' + BOUGHS[i][0] + ')'); e.style.opacity = (1 - seg(s, 0.75, 1.1)).toFixed(3); });
    tr.querySelectorAll('.lf').forEach((e, i) => {
      const l = LFX[i], s = Math.max(0, t - free(BOUGHS[l.b][0]) - 0.35 * hash(i, 7)), h = hash(i, 8), vy = 62 + 40 * h, land = (floor - l.y) / vy, q = Math.min(s, land), k = seg(q, 0, 0.5), x = l.x + (l.x > 2 ? 1 : -1) * 26 * h * k + 13 * Math.sin(q * 3.2 + i) * k, y = l.y + vy * q - 3 * hash(i, 9) * k;
      const a = s > 0 ? l.ang + 60 * Math.sin(q * 3.4 + i) * k : l.ang + 3 * Math.sin(t * 2.1 + i); setT(e, 'translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(s > land ? (a > 0 ? 8 : -8) * h : a) + ') scale(' + n1(l.k) + ' ' + n1(l.k * (s > land ? 0.7 : 1)) + ')');
      e.firstChild.style.fill = 'rgb(' + mix(GREEN, DRY, clamp(dry * 1.3 - 0.3 * h)).map(Math.round).join(',') + ')';
    });
    tr.querySelectorAll('.bk').forEach((e, i) => { const y = TOP + (i + 0.5) * (FOOT - TOP) / 9, s = t - (T.bark + 1.45 * (FOOT + 6 - y) / (FOOT + 6 - TOP + 12)), side = i % 2 ? 1 : -1; if (s <= 0) { setT(e, ''); e.style.opacity = 1; return; } setT(e, 'translate(' + n1(side * (14 + 40 * s)) + ' ' + n1(260 * s * s) + ') rotate(' + n1(side * 150 * s) + ' 2 ' + n1(y) + ')'); e.style.opacity = (1 - seg(s, 0.45, 0.8)).toFixed(3); });
  }
  RANGE.forEach((i) => { F['pf' + i].u += 0.22 * (w.rot - MT); F['cf' + i].u += 0.22 * (w.rot - CEN); });

  // ---- Hector goes through them
  const WAY = T.you + 0.1 - T.fall, HX = lerp(HEC0, HEC1, seg(t, T.fall + 0.1, T.fall + 0.1 + WAY)); F.hec.u = HX; F.ihec.u = HX - 122;
  if (on(t, T.fall - 0.1, T.you + 1.1)) {
    let hitting = 0, back = 0; FIGHT.forEach((f, i) => {
      const o = F['k' + i], a = T.fall + 0.1 + (f.u + (f.run ? -10 : -30) - 190 - HEC0) / (HEC1 - HEC0) * WAY, s = t - a, p = seg(s, 0, 0.61);
      hitting = Math.max(hitting, seg(s, -0.16, 0) ** 2 * (1 - go(s, 0.1, 0.42))); back = Math.max(back, bump(s, -0.5, 0));
      o.u += f.run ? 15 * Math.max(0, Math.min(t, a - 0.45) - T.fall) * 0.5 - 40 + 78 * seg(s, -0.45, 0) ** 1.6 + 62 * eo(p) : 26 * eo(p); o.y -= 22 * (i % 3 === 2 ? 1 : 0) * p * p;
      whole(w, 'k' + i, BODY[f.run ? 'fleeing' : 'slain'](f.m, s, { t }), clamp(3 * (s - 0.3)));
    });
    whole(w, 'hec', BODY.hector({ d: (HX - HEC0) / 1.03, m: 1, t, ...BODY.stab(hitting,back * (1 - hitting)) }));
  }
  DEAD.forEach(([, m, h, r], i) => { const k = 'd' + i, q = E_[k]; lie(F, k, r, 704 - 25 - h); V.stride([q.querySelector('.wl-a'), q.querySelector('.wl-b')], 0.25 + 0.5 * hash(i, 3)); CAST.reach(q, 'na', [[60, -262], [70, -200], [44, -146]][i % 3]); CAST.reach(q, 'fa', [[-30, -146], [-62, -232], [-50, -262]][i % 3]); CAST.nod(q, -14 + 20 * hash(i, 4)); setT(q.querySelector('.hd .open'), 'translate(18 -30) scale(1 .14) translate(-18 30)'); });

  // ---- the king alone
  const K = E_.lon, pull = [0, 1, 2].map((i) => seg(t, T.tear + 0.05 + 0.52 * i, T.tear + 0.38 + 0.52 * i)), at = pull.findLastIndex((p) => p > 0), pq = at < 0 ? 0 : pull[at], back = at >= 0 && at < 2 ? go(t, T.tear + 0.40 + 0.52 * at, T.tear + 0.56 + 0.52 * at) : 0;
  const claw = [[50, -184], [38, -186], [28, -186]], low = [[22, -124], [12, -126], [2, -130]], cur = at < 0 ? mix([90, -140], claw[0], go(t, T.you + 0.6, T.tear)) : mix(mix(claw[at], low[at], eo(pq)), claw[Math.min(2, at + 1)], back);
  const rests = go(t, T.tear + 1.62, T.tear + 1.95), turnK = lerp(172, 100, rests); CAST.use(K, 'na', 'open', cur, { turn: turnK });
  // (his hand passes close by his shoulder, where reach() would throw the elbow behind him: so the elbow is given, always before him)
  const EC = [74, -153], EL = [59, -136], el = at < 0 ? mix([52, -132], EC, go(t, T.you + 0.6, T.tear)) : mix(mix(EC, EL, eo(pq)), EC, back); CAST.lay(K, 'na-open', [34, -172], mix(el, [36, -128], rests), mix(cur, [74, -134], rests), turnK);
  K.querySelectorAll('.tear').forEach((e, i) => { e.style.strokeDashoffset = (1 - eo(pull[i])).toFixed(3); e.style.opacity = pull[i] > 0 ? 1 : 0; }); CAST.nod(K, 10 + 9 * go(t, T.tear, T.honour) - 6 * pull.reduce((m, p) => Math.max(m, Math.sin(Math.PI * p)), 0)); F.lon.r = 0.6 * br;

  // ---- Priam hears it
  const ear = go(t, T.hear - 0.35, T.hear + 0.2), glad = go(t, T.hear + 0.7, T.hear + 1.1), PR = E_.pri; F.pri.y = 704 - 120 + 4; F.pri.u = TRO - 8 + 10 * ear; F.pri.r = 1.5 * glad * Math.sin(t * 12) + 2 * ear; CAST.use(PR, 'fa', 'open', mix([-34, -146], [-10, -252], ear), { side: 1 });
  CAST.nod(PR, 5 * ear + 5 * glad * Math.sin(t * 9)); F.pri.y -= 2 * glad * Math.abs(Math.sin(t * 9)); F.ipri.op = go(t, T.priam + 1.0, T.priam + 1.4);

  // ---- better men than these, and they listened to him
  const hush = go(t, T.listened - 0.1, T.listened + 0.5), tt = t < T.listened ? t : lerp(T.listened, T.listened + 0.35, seg(t, T.listened, T.listened + 0.5));
  if (on(t, T.fought - 0.1, T.so + 0.1)) {
    // the rock comes down on the shield (ROCKS), he springs up under it and drives the beast back (T.fought + 3.1), and then they hear the old man and it stands on four feet again
    const down = T.fought + 2.2, up = T.fought + 3.1, hit = seg(tt, down - 0.2, down) ** 2 * (1 - go(tt, down + 0.16, down + 0.62)), low = go(tt, down - 0.05, down + 0.1) * (1 - go(tt, up - 0.24, up - 0.02)), first = seg(tt, T.fought + 0.9, T.fought + 1.1) ** 2 * (1 - go(tt, T.fought + 1.25, T.fought + 1.6)), blow = Math.max(hit, first);
    const drive = seg(tt, up - 0.16, up) ** 2 * (1 - 0.5 * go(tt, up + 0.1, up + 0.5)), rear = (18 + 2 * Math.sin(tt * 3)) * (1 - 0.8 * blow) + 5 * drive, stoop = go(t, T.listened + 0.2, T.listened + 0.45), a0 = lerp(rear, 0, stoop), sink = go(t, T.listened + 0.35, T.listened + 0.95);
    const R0 = mix(mix([52, -282], [100, -244], blow), [56, -170], sink);
    F.c0.u += -8 * blow + 26 * drive + 46 * stoop; whole(w, 'c0', beast(0, a0, tt * 9, add(R0, [12, 34]), add(R0, [-14, 30]), 'translate(' + n1(R0[0]) + ' ' + n1(R0[1]) + ') rotate(' + n1(-14 + 40 * blow) + ')', 16 * blow - 6 * drive + 0.7 * a0));
    const sw = Math.sin(tt * 3.4 + 0.6), land = 0.5 - 0.5 * Math.cos((tt - T.fought - 2.55) * 3.4), a1 = lerp(20 * land, 0, stoop), P1 = mix([62, -252], [66, -206], sink);
    F.c1.u += -14 * sw + 18 * stoop; whole(w, 'c1', beast(1, a1, tt * 8 + 1, add(P1, [3, 3]), add(P1, [-22, 40]), 'translate(' + n1(P1[0]) + ' ' + n1(P1[1]) + ') rotate(' + n1(lerp(62 + 18 * sw, 82, sink)) + ')', 6 * sw + 0.6 * a1));
    const S0 = { ...BODY.stand(0, -121, [32], [-36]), lean: 6, head: -10, arm: [118, 70], armN: [58, 72], sp: -8 }, S1 = { ...BODY.stand(-8, -84, [36], [-46, 44]), lean: -8, head: -16, arm: [60, 60], armN: [104, 38], sp: -28 }, S2 = { ...BODY.stand(14, -118, [50], [-40, 22]), lean: 17, head: -20, arm: [122, 14], armN: [74, 34], sp: -22 }, S3 = { ...BODY.stand(0, -131, [13], [-13]), lean: 0, head: 0, arm: [32, 95], armN: [22, 78], sp: -83 };
    const show = (m, q, o = {}) => BODY.soldier(m, { m: 0, t, legs: q.legs, hy: q.hy, lean: q.lean, head: q.head, arm: q.arm, armN: q.armN, spear: [q.sp, 124, 160], ...o }), P = (A, B, p) => BODY.moves([[0, A], [1, B]], p);
    whole(w, 'l0', show(1, P(P(P(S0, S1, Math.max(low, 0.5 * first)), S2, drive), S3, hush)));
    const jab = seg((tt * 0.8) % 1, 0.5, 0.64) ** 2 * (1 - go((tt * 0.8) % 1, 0.68, 0.95)), J0 = { ...BODY.stand(-8, -120, [28], [-42]), lean: -1, head: -4, arm: [124, 82], armN: [40, 76], sp: -4 }, J1 = { ...BODY.stand(14, -112, [46], [-42, 28]), lean: 17, head: -12, arm: [98, 12], armN: [44, 66], sp: -2 };
    F.l1.u -= 14; whole(w, 'l1', show(6, P(P(J0, J1, jab), S3, hush)));
  }
  const M = E_.ne2; F.ne2.op = t > T.listened - 0.4 ? 1 : 0; F.ne2.u += -120 * (1 - go(t, T.listened - 0.35, T.listened + 0.4)); M.querySelector('.stick').style.opacity = 0; CAST.use(M, 'na', 'open', [84, -196 + 6 * nb]); CAST.use(M, 'fa', 'open', [-40, -150], { side: -1 }); CAST.nod(M, 2 * nb); F.ine2.op = go(t, T.listened + 0.3, T.listened + 0.7);

  // ---- the names
  F.iach.u = off ? ach.u + 112 : ACH - 108 - room; F.iach.op = off ? go(t, T.off + 1.9, T.off + 2.3) : t > T.back - 0.1 ? 0 : 1 - want2; F.ines.op = go(t, T.nestor + 1.4, T.nestor + 1.9) * (1 - go(t, T.girl - 0.9, T.girl - 0.5)); if (on(t, T.dog, T.see)) F.iach.op = 0;
  if (on(t, T.deer, T.see) || on(t, T.day, T.fall)) F.iaga.op = 0; if (t < T.take + 1) F.iach.op = go(t, 0, 0.5);
  name(E_.iach, me); name(E_.iaga, him); name(E_.ines, Math.max(he, between(t, T.nestor + 1.5, T.priam))); ['ihec', 'ipri', 'ine2'].forEach((x) => name(E_[x], 0.6));
}

// ---------------------------------------------------------------- the shots: from, how the vase is turned, [scale, u, y] at the start and at the end; and, for a turn, to where and how long
const WIDE = [1.75, 0, 540], HY = 704 - SA * 150, SY = 704 - SA * (34 + FOOT) - 20;           // the heights of his hand on the staff, and of the same place on the staff in the mountains
const SHOTS = [                      // (the first is close on the two hands: from as far as scene 7 ends, the herald would appear out of nothing)
  [0, 0, [3.7, -90, 472], [3.85, -92, 468]], [T.drunk, 0, [2.35, 66, 512], [2.5, 76, 506]], [T.dog, 0, [4.3, 168, 432], [4.6, 164, 430]], [T.deer, 0, [2.6, 270, 500], [2.4, 390, 500]],
  [T.see, 0, [5.2, HAND, 628], [5.2, HAND, 408]],
  [T.stump, MT - 620, [1.75, MT - 620, 530], [2.0, MT, 520], MT, 1.25], [T.stump + 1.25, MT, [2.0, MT, 520], [2.12, MT, 522]], [T.bronze, MT, [2.5, MT, 506], [2.62, MT, 510]], [T.never, MT, [2.5, MT, 532], [3.0, MT, SY + 4]],
  [T.swear, 0, [3.0, HAND, HY + 4], [2.5, -56, 500], 0, 1.3], [T.day, 0, [1.72, 0, 536], [1.86, 0, 530]],
  [T.fall, BAT - 900, [1.8, BAT - 900, 530], [1.9, BAT - 330, 536], BAT - 330, 1.1], [T.fall + 1.1, BAT - 330, [1.9, BAT - 330, 536], [2.0, BAT + 230, 540], BAT + 230],
  [T.you, LON - 520, [1.8, LON - 520, 530], [2.0, LON - 10, 530], LON, 1.0], [T.you + 1.0, LON, [2.0, LON - 10, 530], [2.15, LON - 10, 526]], [T.tear, LON, [3.3, LON - 24, 500], [3.6, LON - 24, 500]],
  [T.honour, 0, [3.3, -92, 462], [4.5, -92, 434]],
  [T.raise, 0, [1.95, -10, 536], [1.95, -6, 538]], [T.hit + 0.62, 0, [3.4, HIT + 60, 650], [3.5, HIT + 84, 652]], [T.sit - 0.12, 0, [2.3, -40, 540], [2.35, -40, 540]],
  [T.nestor, 0, [2.2, 60, 540], [2.45, 64, 520]], [T.oldest - 0.15, 0, [3.6, 78, 492], [3.9, 82, 484]],
  [T.priam, TRO - 620, [1.75, TRO - 620, 530], [2.0, TRO, 500], TRO, 1.15], [T.priam + 1.15, TRO, [2.0, TRO, 500], [2.1, TRO, 494]], [T.hear - 0.2, TRO, [3.5, TRO + 6, 392], [3.7, TRO + 6, 392]],
  [T.better, 0, [2.5, 60, 520], [2.6, 60, 516]], [T.fought, CEN - 640, [1.75, CEN - 640, 530], [1.85, CEN + 90, 530], CEN + 90, 1.2], [T.fought + 1.2, CEN + 90, [1.85, CEN + 90, 530], [1.95, CEN + 110, 530]], [T.listened - 0.35, CEN + 90, [1.95, CEN + 110, 530], [1.95, CEN - 210, 530], CEN - 190, 0.8],
  [T.so, 0, [2.2, 52, 532], [2.55, 22, 528]], [T.army, 0, [5.0, -36, 492], [5.4, -44, 490]], [T.king, 0, [2.7, -58, 530], [2.9, -62, 530]],
  [T.yes, 0, [3.0, 196, 470], [3.15, 190, 466]], [T.orders - 0.1, 0, [3.7, 172, 440], [4.0, 168, 436]],
  [T.rise - 0.05, 0, [1.95, 10, 540], [2.1, 10, 536]], [T.back - 0.1, 0, [3.0, ACH - 24, 484], [3.2, ACH - 28, 480]], [T.back + 2.35, -560, [2.3, -470, 545], [2.6, -500, 545]], [T.down + 1.75, 0, [1.72, 0, 540], [1.75, 0, 540]],
  [T.up, 0, [1.75, 0, 540], [1.75, 0, 540]], [T.off + 0.25, 0, [1.75, 0, 540], [1.95, ACH - SA * GONE * BODY.stride + 10, 536], ACH - SA * GONE * BODY.stride + 10, T.end - 0.75 - T.off],
];

kit.scene('s8', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's8', PANEL);
    w.label.parentElement.remove(); w.ornU = [-1010, 940];
    const NS = 'http://www.w3.org/2000/svg', into = (el, svg, cls) => { const g = document.createElementNS(NS, 'g'); g.innerHTML = svg; if (cls) g.setAttribute('class', cls); el.append(g); return g; };
    CAST.halves(w.el.nes); this.wraths = [CAST.wrath(w.el.aga), CAST.wrath(w.el.agg)];
    into(w.el.agg.querySelector('.hd'), '<g class="hound" style="opacity:0">' + scratch(HOUND, 2.8) + '<g class="nose">' + fill('M70 -27 C80 -28 88 -22 84 -15 C78 -12 71 -16 70 -27 Z') + fill('M52 -1 C54 10 62 16 66 11 C68 5 64 -2 62 -4 Z', 'red', 'stroke:#17110E;stroke-width:1.6') + '</g></g>');
    const x = X(HIT), Q = (d) => 'M' + n1(x + d[0]) + ' ' + d[1] + d[2];
    this.crack = into(kit.stage.querySelector('.s8-bot'), scratch([Q([0, 702, ' l-5 13 l8 11 l-5 14 l7 13 l-4 12 l3 10']), Q([-4, 715, ' l-13 8 l-3 11 l-9 9']), Q([3, 726, ' l14 6 l5 12 l12 7']), Q([-2, 740, ' l-10 9 l-2 10']), Q([0, 704, ' l12 -5 l9 3 M' + n1(x) + ' 704 l-13 -4 l-7 2'])], 2.3));
    this.places = CAST.grounds(w.band, 's8', [[TRO - 700, TRO + 700, 'troy']]);
    this.dark = kit.h('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%, rgba(20,10,4,0) 26%, rgba(12,6,3,.95) 100%);opacity:0"></div>'); kit.stage.append(this.dark);
  },
  render(t) {
    const w = this.w, F = {}, i = Math.max(0, SHOTS.findLastIndex((s) => t >= s[0])), [a, r0, A, Z, r1 = r0, dur] = SHOTS[i], b = SHOTS[i + 1]?.[0] ?? END;
    const p = seg(t, a, a + (dur ?? b - a)), q = p * p * (3 - 2 * p), rot = w.rot = lerp(r0, r1, q), [s, u, y] = mix(A, Z, q);
    w.figs.forEach((f) => { const z = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, F, w);
    // a name that the edge of the picture would cut is left out of that shot
    const inside = (f, g) => (dur || r1 !== r0 ? [[r1, Z]] : [[r0, A], [r1, Z]]).every(([r, c]) => { const h = f.name === 'flat' ? [95, 26] : [22, 120], x = (X(g.u, r) - X(c[1], r)) * c[0], z = (g.y - c[2]) * c[0]; return Math.abs(x) + h[0] * c[0] < 960 && Math.abs(z) + h[1] * c[0] < 540; });
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 || (f.name && !inside(f, g)) ? 0 : g.op, g.r); });
    w.orn.forEach((el, j) => V.place(el, w.ornU[j] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[j] - rot) > 1370 ? 0 : 1));
    V.turn(w, rot); this.places(rot);
    this.dark.style.opacity = [[T.day + 0.2, T.fall, 0.42], [T.fall - 0.6, T.you, 0.5], [T.you - 0.5, T.honour, 0.8]].reduce((m, [x, z, k]) => (t < z ? Math.max(m, k * go(t, x, x + 1)) : m), 0).toFixed(3);       // (with the cut it is gone)
    const st = w.band.style; st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
