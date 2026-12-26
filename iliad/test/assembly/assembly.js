// Episode 1, scene 6, "The assembly", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js)
// and the people of iliad/ep1 (people.js, cast.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 6).
//
// Three rules of this scene:
//   what is only spoken of is scratched in the clay, as Athena's gifts are in scene 7 (or it is far round the vase, and the vase turns);
//   the king's temper is a small painted flame: he swallows it, it waits in his chest, and when he stands up it climbs into his eyes;
//   the army is one body: it looks at who speaks, it flinches, it leans back.
// And its heart, on which the whole poem stands: a prize is honour. As large as the army says he is, so large is he drawn (PZ). One of the
// ranks brings the priest's daughter to the king, and he grows; the same man leads her away, and the king is small.
// Two women, never in one picture. Whoever is spoken of is there, at her full size, with her name beside her when she is first seen: the priest's
// daughter in white, with a plait, always with the king; Briseis in red, her hair bound up, always at Achilles' door or before him.
// It ends in the arrangement with which scene 7 begins.
//   u 0 the ring    1160 Menelaus   1750 the plague    3500 (PZ) the king and the girl, what a prize is, Briseis given, Apollo between
//   u 5200-7900 cattle, mountains, sea    9000 his hands    10500 the sharing    12000 the way back to the ships
//   u 13330, 13920 Ajax, Odysseus, and from them the vase turns on to 14800, the hut
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, LINES = CUES.filter((c) => c.say), END = NOW(CUES.at(-1).end);
const L = (k, j = 0) => LINES[k].sentences[j][0], E = (k) => LINES[k].end;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const setT = (el, s) => el && el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  dawn: 0.25, day: 3.3, call: L(0) + 0.3, seer: L(0, 1) - 0.25,
  swear: L(1) - 0.3, king: L(1, 1) - 0.25, swallow: L(1, 1) + 1.5, back: L(1, 1) + 3.55,
  sayit: L(2) - 0.35, alive: L(2, 1) - 0.1, mean: L(2, 2) + 0.95,
  he: L(3) - 0.35, plague: L(3, 1) - 0.2,
  rise: E(3) + 0.35, eyes: E(3) + 2.0, up: E(3) + 3.5,
  misery: L(4) + 0.2, girl: L(4, 1) - 0.15, wife: L(4, 2) - 0.1,
  give: L(5) - 0.25, another: L(5, 1) - 0.15, nothing: L(5, 2) - 0.2,
  prize: L(6) - 0.35, lose: L(6, 1) - 0.2,
  where: L(7) - 0.35, let: L(7, 1) - 0.1, three: L(7, 1) + 3, four: L(7, 1) + 4.75,
  now: L(8) - 0.35, come: L(8, 1) - 0.1, ajax: L(8, 1) + 2.18, ody: L(8, 1) + 3.08, yours: L(8, 1) + 4.08, lean: E(8) + 0.55,
  what: L(9) - 0.4, cattle: L(9, 1) - 0.2, hills: L(9, 2) - 0.6, sea: L(9, 2) + 4.46, dog: L(9, 3) - 0.1, face: L(9, 3) + 0.76, brother: L(9, 3) + 2.16,
  mine: L(9, 4) - 0.2, her: L(9, 5) - 0.05, fought: L(9, 6) - 0.1, gave: L(9, 6) + 1.74, hands: L(9, 7) + 0.05, great: L(9, 7) + 2.06, small: L(9, 7) + 4.26,
  home: L(10) - 0.55, away: L(10) + 0.75, stay: L(10, 1) - 0.1, rich: L(10, 1) + 2.42,
  run: L(11) - 0.35, knees: L(11, 1) - 0.05, others: L(11, 2) - 0.05, zeus: L(11, 2) + 2.19, ships: L(11, 3) - 0.1, king2: L(11, 3) + 1.78,
  but: L(12) - 0.4, hut: L(12, 1) - 0.15, take: L(12, 1) + 2.56, your: L(12, 1) + 4.26, greater: L(12, 1) + 5.56, end: E(12) + 0.05,
};
NOW.all(T, LINES);                                                     // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who stands where
const S = 1.1, STEP = 84, ACH = -110, ACH0 = ACH + STEP, AGA = 235, CAL = -330;
const MEN = [...[-742, -662, -582, -502].map((u) => [u, false]), ...[470, 550, 630, 710].map((u) => [u, true])], NEAR = [-672, -592, -512, -432, 462, 542, 622, 702];      // as in scenes 1, 7, 8; and before they lean back
const PL = 1750, PZ = 3500, OX = 5200, HILL = 5960, SEA = 7210, WORK = 9000, SHARE = 10500, WALK = 12000, HUT = 14800, AJ = HUT - 1470, OD = HUT - 880, MEN2 = 1160;       // (the king's staff goes from Ajax to Odysseus to the door)
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const halo = (id) => '<defs><filter id="' + id + '" filterUnits="userSpaceOnUse" x="-460" y="-430" width="920" height="470" color-interpolation-filters="sRGB">' +
  '<feMorphology in="SourceAlpha" operator="dilate" radius="2.2" result="a"/><feFlood flood-color="#E3A73A"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';
// ---- scratched in the clay: thin lines that draw themselves
const scratch = (list, w = 2.8) => '<g fill="none" stroke="#17110E" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round">' + list.map((d) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" d="' + d + '"/>').join('') + '</g>';
const etch = (el, t, a, each = 0.12, dur = 0.5) => el.querySelectorAll('.dr').forEach((e, j) => { const p = go(t, a + each * j, a + each * j + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.004 ? 1 : 0; });
const THINGS = {
  tripod: ['M-34 -92 C-34 -56 -18 -42 0 -42 C18 -42 34 -56 34 -92 Z', 'M-22 -48 L-31 0 M0 -42 L0 0 M22 -48 L31 0', 'M-33 -83 H33', 'M-28 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0 M10 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0', 'M-25 -28 H25'],
  jar: ['M-13 -96 H13 M-9 -96 C-9 -84 -8 -80 -12 -74 C-34 -64 -34 -36 -10 -6 L-14 0 H14 L10 -6 C34 -36 34 -64 12 -74 C8 -80 9 -84 9 -96', 'M-10 -90 C-26 -92 -30 -78 -24 -66 M10 -90 C26 -92 30 -78 24 -66', 'M-28 -52 H28 M-26 -40 H26'],
  cup: ['M-36 -58 C-34 -34 -16 -26 0 -26 C16 -26 34 -34 36 -58 Z', 'M0 -26 V-6 M-16 0 C-12 -6 12 -6 16 0 Z', 'M-36 -52 C-54 -54 -54 -36 -30 -36 M36 -52 C54 -54 54 -36 30 -36'],
  cloth: ['M-16 -88 L-40 -74 L-34 -52 L-22 -58 L-24 0 H24 L22 -58 L34 -52 L40 -74 L16 -88 C8 -80 -8 -80 -16 -88 Z', 'M-24 -10 H24 M-24 -18 H24', 'M-14 -44 l7 -8 l7 8 l7 -8 l7 8'],
};
const BOW = ['M-30 -70 C10 -64 34 -36 34 0 C34 36 10 64 -30 70', 'M-30 -70 L-30 70', 'M-60 0 H56 M56 0 l-14 -8 M56 0 l-14 8 M-60 0 l-10 -8 M-60 0 l-10 8 M-50 0 l-10 -8 M-50 0 l-10 8'];
const EAGLE = ['M0 -30 C-10 -34 -14 -44 -8 -52 C-2 -58 8 -56 12 -48 L22 -44 L11 -41 C12 -36 8 -32 6 -30 C12 -10 10 14 0 30 C-10 14 -8 -12 0 -30', 'M-8 -22 C-40 -52 -90 -58 -132 -36 C-112 -34 -108 -26 -112 -20 C-94 -22 -86 -14 -88 -8 C-70 -10 -62 -2 -62 6 C-44 0 -22 6 -8 4', 'M8 -22 C40 -52 90 -58 132 -36 C112 -34 108 -26 112 -20 C94 -22 86 -14 88 -8 C70 -10 62 -2 62 6 C44 0 22 6 8 4', 'M0 28 L-18 58 L-6 54 L0 64 L6 54 L18 58 Z', 'M-34 -30 L-46 -2 M-60 -36 L-74 -10 M34 -30 L46 -2 M60 -36 L74 -10'];
const HOUND = ['M31 -37 C44 -34 58 -28 74 -24 C82 -22 84 -14 78 -10 C64 -6 46 -4 32 4', 'M66 -8 L62 -1 L58 -7 M50 -4 L46 4 L42 -1', 'M-8 -56 C-22 -84 -44 -92 -60 -84 C-58 -60 -46 -40 -28 -28', 'M-22 -58 C-32 -72 -42 -76 -50 -74', 'M54 -20 l1 1 M60 -21 l1 1 M57 -15 l1 1 M64 -16 l1 1'];

const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const flame = (c) => '<g class="' + c + '">' + fill(V.FLAME, 'red') + '<g transform="translate(0 -1) scale(.68)">' + fill(V.FLAME, '', 'fill:#E07A2A') + '</g><g transform="translate(0 -2) scale(.38)">' + fill(V.FLAME, 'white') + '</g></g>';
const small = (svg) => svg;
// ---- Briseis with two arms that move and feet that go, as in scene 9. leads(): her hand at H, the other on her mantle, her head low; d: how far she has gone, p: how much she goes
const foot = (c) => fill('M-9 1 C-5 -9 7 -11 17 -5 C23 -2 29 -1 30 1 Z', 'white ' + c, 'stroke:#17110E;stroke-width:1.2');
const palm = (c) => '<g class="' + c + '"><g transform="scale(.76)">' + CAST.hand('open', true) + '</g></g>', pale = (c) => CAST.arm(c, [0, 0], [27, 0], [57, 0], 9, '', true);
const woman = () => '<g class="low1">' + foot('f1') + foot('f2') + '</g><g class="arms1">' + pale('far') + palm('fp') + '</g><g class="body">' + CAST.briseis() + '</g><g class="arms2">' + pale('near') + palm('np') + '</g>';
const leads = (el, H, low, d, p) => {
  const a = CAST.reach(el, 'far', H, { a: [9, -178] }), N = [17, -164], b = CAST.reach(el, 'near', N, { a: [-13, -176] }), k = d / 62 * Math.PI, f = (c, s, l) => setT(el.querySelector(c), 'translate(' + n1(lerp(s > 0 ? 18 : 2, 8 + 25 * s * Math.sin(k), p)) + ' ' + n1(-6 * p * Math.max(0, l)) + ')');
  setT(el.querySelector('.fp'), 'translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + n1(a * 0.2 + 12) + ')'); setT(el.querySelector('.np'), 'translate(' + N.join(' ') + ') rotate(' + n1(b - 14) + ') scale(.8 1)');
  setT(el.querySelector('.hd'), 'rotate(' + n1(low) + ' 2 -204)'); el.querySelector('.open').style.opacity = 0; el.querySelector('.low').style.opacity = 1;
  f('.f1', 1, Math.cos(k)); f('.f2', -1, -Math.cos(k)); setT(el.querySelector('.dress'), 'skewX(' + n1(-2.4 * p * Math.sin(k)) + ')'); return 3 * p * Math.abs(Math.cos(k));
};
// ---- arms with more than one hand: the class is na-open, na-fist ...; use() shows one of them and brings it to a point
const hands = (c, a, e, b, w, list) => list.map((h) => CAST.arm(c + '-' + h, a, e, b, w, h)).join('');
const use = (el, c, h, b, o) => { el.querySelectorAll('g[class^="' + c + '-"]').forEach((g) => { g.style.opacity = g.classList.contains(c + '-' + h) ? 1 : 0; }); return CAST.reach(el, c + '-' + h, b, o); };
const achilles = () => CAST.achilles({ hang: true, frown: true, no: ['na', 'fa'], add: hands('fa', [-14, -208], [6, -176], [40, -168], 11.5, ['open', 'fist']) + hands('na', [24, -208], [42, -178], [74, -192], 12, ['open', 'fist']) });
// The king in two drawings: his staff before him, as in scene 7, and with the staff in his other hand, so that he can speak with this one
const COAL = '<g class="coal" style="opacity:0">' + flame('cf') + '</g>';
const king = () => CAST.agamemnon({ add: COAL }), sits = () => CAST.agamemnon({ seated: true, add: COAL }), KSIZE = CAST.size('agamemnon');
const speaker = () => CAST.speaker(COAL);
const calchas = () => CAST.calchas({ no: ['fa'], add: hands('fa', [18, -198], [46, -190], [62, -226], 10, ['open', 'point']) });
const bird = () => fill('M-34 2 C-20 -9 -2 -12 14 -8 C20 -14 28 -15 34 -11 L48 -8 L34 -5 C28 4 8 9 -10 6 L-36 9 Z') + '<circle class="clay" cx="29" cy="-10" r="1.6"/>' + line('M-26 4 L-10 1 M14 -6 Q18 -2 16 3', 1.4, 'clay-line') +
  '<g class="wg">' + fill('M-12 -6 C-22 -30 -44 -48 -70 -52 C-60 -44 -58 -40 -60 -36 C-50 -34 -48 -30 -50 -26 C-40 -24 -38 -20 -38 -16 C-28 -10 -14 0 6 -2 Z') + line('M-54 -44 L-14 -12 M-46 -32 L-12 -9', 1.4, 'clay-line') + '</g>' +
  '<g class="wg">' + fill('M10 -8 C12 -34 0 -56 -16 -70 C-14 -60 -16 -56 -20 -54 C-14 -46 -14 -42 -18 -40 C-12 -30 -10 -20 -8 -6 Z', 'glaze', 'stroke:var(--accent);stroke-width:1.6') + '</g>';
const tripod = (x, s) => '<g transform="translate(' + x + ' 0) scale(' + s + ')">' + line('M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0', 4) + fill('M-32 -66 H32 C32 -40 18 -28 0 -28 C-18 -28 -32 -40 -32 -66 Z', 'glaze', 'stroke:var(--accent);stroke-width:1.4') + fill('M-32 -62 H32 V-55 H-32 Z', 'red') + line('M-20 -66 C-22 -88 -4 -88 -6 -66 M6 -66 C4 -88 22 -88 20 -66', 4) + '</g>';
const jar = (x, s) => '<g transform="translate(' + x + ' 0) scale(' + s + ')">' + line('M-10 -90 C-28 -92 -32 -76 -24 -64 M10 -90 C28 -92 32 -76 24 -64', 4) + fill('M-13 -98 H13 L10 -92 C9 -84 8 -80 12 -74 C36 -64 36 -36 10 -6 L14 0 H-14 L-10 -6 C-36 -36 -36 -64 -12 -74 C-8 -80 -9 -84 -10 -92 Z', 'glaze', 'stroke:var(--accent);stroke-width:1.4') + fill('M-29 -56 H29 L28 -42 H-28 Z', 'red') + line('M-22 -49 l5 -4 l5 8 l5 -8 l5 8 l5 -8 l5 8 l5 -8 l5 4', 1.6, 'white-line') + '</g>';
const cloths = (x, s) => '<g transform="translate(' + x + ' 0) scale(' + s + ')">' + [['red', 0], ['white', -16], ['red', -32], ['glaze', -48]].map(([c, y], i) => fill('M' + (-46 + i * 4) + ' ' + y + ' C' + (-52 + i * 4) + ' ' + (y - 6) + ' ' + (-50 + i * 4) + ' ' + (y - 15) + ' ' + (-42 + i * 4) + ' ' + (y - 15) + ' H' + (44 - i * 3) + ' C' + (52 - i * 3) + ' ' + (y - 14) + ' ' + (52 - i * 3) + ' ' + (y - 1) + ' ' + (44 - i * 3) + ' ' + y + ' Z', c, 'stroke:#17110E;stroke-width:1.8')).join('') + '</g>';
const HERD = [                                          // (the far ones first)
  { d: -432, s: 0.9, c: 'q', up: 0, step: 0.5 }, { d: 258, s: 0.96, c: 'w', up: 0, flip: true }, { d: -84, s: 1.02, c: 'g', up: 1, bull: 1 }, { d: 212, s: 0.92, c: 'q', calf: 1, up: 0.42 },
];
const corn = (i) => {                                    // an ear of barley: grains in pairs, and their beards
  const h = 150 + 40 * hash(i, 2), b = 12 * (hash(i, 3) - 0.35), c = i % 3 === 1 ? 'red' : 'glaze'; let e = '', a = '';
  for (let k = 0; k < 5; k++) for (const s of [-1, 1]) { const y = -9 * k; e += '<path class="' + c + '" d="M0 ' + (y + 5) + ' C' + 7 * s + ' ' + (y + 3) + ' ' + 8.4 * s + ' ' + (y - 5) + ' ' + 2.4 * s + ' ' + (y - 11) + ' C' + -0.4 * s + ' ' + (y - 6) + ' 0 ' + y + ' 0 ' + (y + 5) + ' Z"/>'; a += 'M' + 5 * s + ' ' + (y - 6) + ' L' + n1((9 + k) * s) + ' ' + (y - 31); }
  return line('M0 0 C0 ' + n1(-h * 0.4) + ' ' + n1(b * 0.3) + ' ' + n1(-h * 0.8) + ' ' + n1(b) + ' ' + n1(-h), 2.6) + line('M' + n1(b * 0.05) + ' ' + n1(-h * 0.36) + ' C' + (i % 2 ? '16 -86 26 -84 30 -66' : '-16 -80 -26 -78 -30 -58'), 2.4) + '<g transform="translate(' + n1(b) + ' ' + n1(-h) + ') rotate(' + n1(b * 1.6) + ')">' + line(a, 1.1) + e + '</g>'; };
// ---- a mountain: black, or thinned glaze for one farther off
const peak = (i, far) => { const h = (far ? 300 : 210) + (far ? 70 : 110) * hash(i, 5), w = 0.62 * h, k = 30 * (hash(i, 6) - 0.5), p = (x, y) => n1(x) + ' ' + n1(y);
  return fill('M' + p(-w, 0) + ' L' + p(-w * 0.62, -h * 0.34) + ' L' + p(-w * 0.5, -h * 0.32) + ' L' + p(k, -h) + ' L' + p(w * 0.36, -h * 0.5) + ' L' + p(w * 0.5, -h * 0.52) + ' L' + p(w, 0) + ' Z', far ? '' : 'glaze', far ? 'fill:#8F6426' : 'stroke:var(--accent);stroke-width:2.2;stroke-linejoin:round') +
    (far ? '' : fill('M' + p(k, -h) + ' L' + p(k - w * 0.15, -h * 0.80) + ' L' + p(k - w * 0.05, -h * 0.84) + ' L' + p(k + w * 0.03, -h * 0.76) + ' L' + p(k + w * 0.13, -h * 0.83) + ' Z', 'white') + line('M' + p(k * 0.6, -h * 0.7) + ' L' + p(-w * 0.12, -h * 0.4) + ' L' + p(w * 0.05, -h * 0.12) + ' M' + p(w * 0.3, -h * 0.4) + ' L' + p(w * 0.42, -h * 0.1), 1.8, 'clay-line')); };
const wave = () => fill('M-104 0 C-66 -12 -50 -66 -14 -96 C22 -122 70 -106 70 -70 C70 -44 38 -38 30 -58 C40 -60 44 -72 34 -78 C16 -84 4 -66 6 -44 C10 -16 52 -4 104 0 Z', 'glaze', 'stroke:var(--accent);stroke-width:2') + line('M-60 -26 C-42 -56 -26 -84 8 -94 C32 -100 54 -92 58 -72', 2.6, 'white-line');
const WASH = '#A87A2C';
const hall = () => {                                                    // Achilles' house, as in scene 9
  let weave = '', straw = '', fringe = 'M-196 -300';
  for (let y = -282; y < -6; y += 13) for (let x = -166 + ((y / 13 | 0) % 2) * 13; x < 146; x += 26) if (x < -34 || x > 98) weave += 'M' + x + ' ' + y + ' q6.5 -6 13 0 q6.5 6 12 0 ';
  for (let i = 0; i <= 56; i++) fringe += ' L' + n1(-196 + i * 7) + ' ' + n1(-300 + (i % 2 ? 11 + 5 * Math.sin(i * 2.3) : 0));
  for (let r = 0; r < 4; r++) for (let i = 0; i < 40; i++) { const x = -190 + i * 9.8 + (r % 2) * 5, y = -308 - r * 19; straw += 'M' + n1(x) + ' ' + y + ' l' + n1(2 * Math.sin(i * 1.7 + r)) + ' -' + n1(13 + 3 * Math.sin(i * 2.9)); }
  const post = (x, w) => fill('M' + (x - w) + ' -300 H' + (x + w) + ' V0 H' + (x - w) + ' Z') + line('M' + (x - 2) + ' -290 C' + (x + 2) + ' -200 ' + (x - 4) + ' -100 ' + x + ' -8', 1.3, 'clay-line');
  return '<rect x="-176" y="-300" width="352" height="300" fill="' + WASH + '"/>' + line(weave, 2.1) + '<rect class="glaze" x="-9" y="-288" width="106" height="288"/>' + post(-172, 9) + post(-92, 6) + post(-14, 8) + post(102, 8) + post(172, 9) +
    fill('M-24 -300 H112 V-286 H-24 Z') + line('M-18 -293 H106', 1.4, 'clay-line') + fill('M-30 -3 H118 V3 H-30 Z') + fill(fringe + ' L196 -420 L-196 -420 Z') + line(straw, 1.5, 'clay-line');
};
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, line('M0 -194 L-186 0 M0 -194 L200 -34', 2));
const arrow = () => line('M-46 0 H40', 3, 'glaze-line') + fill('M40 -7 L62 0 L40 7 Z', 'white', 'stroke:#17110E;stroke-width:1.6') + line('M-46 0 l-10 -8 M-46 0 l-10 8 M-38 0 l-10 -8 M-38 0 l-10 8', 2.4);
// The king's staff, stretched out: its knob is at 0, and it comes from the right
const reaching = () => '<g transform="rotate(-90)">' + CAST.sceptre(0, 0, 1300) + '</g>';

const FIRES = Array.from({ length: 15 }, (_, i) => -770 + i * 110), RANKS = [8, 9, 12, 13], TINY = 9, RANGE = Array.from({ length: 13 }, (_, i) => i), WAVES = Array.from({ length: 12 }, (_, i) => i);
const word = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscr(w), name: true }), over = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscrW(w, true), name: 'flat' });
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: halo('s6-halo') },
    // the ring
    { k: 'cal', u: CAL, svg: calchas() }, { k: 'bow', u: CAL + 118, y: 372, s: 0.72, svg: scratch(BOW, 3.4) },
    ...MEN.flatMap(([u, flip], i) => [{ k: 'w' + i, u, flip, s: CAST.tall(i), svg: CAST.soldier(i, { stand: true, spear: false }) }, { k: 'm' + i, u, flip, s: CAST.tall(i), svg: CAST.soldier(i) }]),
    ...MEN.map(([u], i) => ({ k: 'q' + i, u, y: 446, s: 0.62, svg: scratch(THINGS[['tripod', 'jar', 'cup', 'cloth'][i % 4]], 4) })),
    ...FIRES.map((u, i) => ({ k: 'f' + i, u, s: 1, svg: flame('fl') })),
    { k: 'thr', u: AGA + 30, flip: true, svg: throne() }, { k: 'eag', u: -56, y: 408, s: 0.8, svg: scratch(EAGLE, 3.4) },
    { k: 'ags', u: AGA + 30, flip: true, svg: sits() }, { k: 'agr', u: AGA, flip: true, svg: CAST.riser(COAL) }, { k: 'aga', u: AGA, flip: true, svg: king() }, { k: 'agg', u: AGA, flip: true, svg: speaker() },
    ...[0, 1, 2, 3].map((i) => ({ k: 'g' + i, u: -262 + [-62, 0, 62, 0][i], y: [702, 702, 702, 606][i], s: 0.8, svg: scratch(THINGS.tripod, 3.2) })),
    { k: 'ach', u: ACH0, svg: achilles() }, { k: 'swd', u: ACH, s: S * CAST.size('achilles'), svg: CAST.swordsman() },
    ...Array.from({ length: TINY }, (_, i) => ({ k: 'y' + i, u: -60, s: 0.27, flip: true, svg: CAST.soldier(i, { stand: true }) })), { k: 'ys', u: -60, y: 684, s: 0.27, svg: ashore('s6-ys') },
    { k: 'b0', u: 0, y: 330, s: 0.8, svg: bird() },
    word('iach', 8, 470, 'АХИЛЛЭС'), word('iaga', 358, 424, 'АГАМЭМНОН'), over('ical', CAL, 352, 'КАЛХАС'),
    // others of the ring, farther round
    { k: 'pa', u: AJ + 150, s: 1, svg: tripod(0, 1.5) }, { k: 'aja', u: AJ, svg: CAST.ajax() }, word('iaja', AJ - 104, 440, 'ИХ АЯКС'), { k: 'po', u: OD + 120, s: 1, svg: cloths(0, 1.1) }, { k: 'odd', u: OD, svg: CAST.odysseus() }, over('iody', OD, 376, 'ОДИССЭЙ'),
    { k: 'men', u: MEN2, flip: true, svg: CAST.menelaus() }, over('imen', MEN2, 366, 'МЭНЭЛАЙ'),
    // the plague: her father across the water, and the arrows that pass over her
    { k: 'sea0', u: 0, svg: '<path class="sea" d="M0 0"/>', raw: true }, { k: 'fat', u: PL - 300, svg: CAST.chryses() }, ...[250, 330, 410].map((d, i) => ({ k: 'pf' + (90 + i), u: PL + d, s: 1, svg: flame('fl') })), { k: 'chs', u: PL + 150, flip: true, s: 1.2, svg: CAST.chryseis() }, over('ichs', PL + 150, 418, 'ХРИСЭИС'), ...[0, 1, 2, 3, 4, 5].map((i) => ({ k: 'a' + i, u: PL, y: 330, s: 1.2, svg: arrow() })),
    // the girl he wanted; what a prize is; who takes it from him. And close, for Achilles: her hand in his
    ...[-478, -400, 352, 430].map((d, i) => ({ k: 'c' + i, u: PZ + d, flip: d > 0, s: CAST.tall(RANKS[i]), svg: CAST.soldier(RANKS[i], { stand: true }) })), { k: 'pmn', u: PZ, svg: CAST.soldier(4, { stand: true, bare: true, hand: 'open' }) }, { k: 'pch', u: PZ + 30, svg: BODY.maid.girl() }, { k: 'pap', u: PZ - 110, svg: CAST.apollo() }, { k: 'pag', u: PZ + 172, flip: true, svg: speaker() },
    { k: 'pbr', u: PZ, flip: true, svg: woman() }, { k: 'pac', u: PZ - 200, svg: achilles() }, over('ipb', PZ, 412, 'БРИСЭИС'), over('ipc', PZ, 412, 'ХРИСЭИС'), word('ipa', PZ, 470, 'АПОЛЛО'),
    // cattle, mountains, sea
    ...RANGE.map((i) => ({ k: 'pf' + i, u: HILL + i * 118, s: 1, svg: peak(i, true) })), ...RANGE.map((i) => ({ k: 'pn' + i, u: HILL + 60 + i * 104, s: 1, svg: peak(i + 40, false) })),
    ...Array.from({ length: 30 }, (_, i) => ({ k: 'cn' + i, u: OX + 126 + i * 18, s: 1, svg: corn(i) })), ...HERD.map((h, i) => ({ k: 'ox' + i, u: OX + h.d, s: h.s, flip: h.flip, svg: '<g class="cow"></g>' })),
    ...WAVES.map((i) => ({ k: 'v' + i, u: SEA + i * 118, s: 1, svg: wave() })), { k: 'shi', u: SEA + 620, y: 588, s: 0.6, svg: V.ship('s6-shi') }, ...WAVES.map((i) => ({ k: 'vv' + i, u: SEA + 59 + i * 118, y: 712, s: 1, svg: wave() })),
    // his hands; the sharing; the way back
    { k: 'd0', u: WORK + 178, s: 1.04, flip: true, svg: '' }, { k: 'd1', u: WORK - 62, s: 1.04, svg: '' }, { k: 'wrk', u: WORK - 30, svg: '' },
    ...[['h0', 60, tripod(0, 2.0)], ['h1', 175, jar(0, 1.7)], ['h2', -40, cloths(0, 1.35)], ['h3', 120, tripod(0, 1.2)], ['h4', 262, cloths(0, 1.1)], ['h5', 236, tripod(0, 1.5)]].map(([k, d, svg]) => ({ k, u: SHARE - 190 + d, s: 1, svg })), { k: 'shk', u: SHARE + 250, flip: true, svg: speaker() },
    ...[0, 1, 2].map((i) => ({ k: 'sh' + i, u: WALK - 260 + i * 370, y: 646, s: 0.8, svg: ashore('s6-b' + i) })), { k: 'wb', u: WALK, svg: CAST.briseis2 ? CAST.briseis2() : window.PEOPLE.briseis() }, { k: 'wa', u: WALK, svg: achilles() }, over('iwb', WALK, 402, 'БРИСЭИС'),
    // the hut
    { k: 'hal', u: HUT, svg: hall() }, { k: 'hth', u: HUT + 48, y: 700, s: 0.6, svg: flame('fl') }, { k: 'bri', u: HUT + 48, svg: window.PEOPLE.briseis() }, word('ibri', HUT - 236, 500, 'БРИСЭИС'), { k: 'shw', u: HUT + 500, flip: true, svg: '<g style="filter:brightness(0);opacity:.66">' + speaker() + '</g>' },
    { k: 'tip', u: 0, s: 1, svg: reaching() },
  ],
};
const HALOED = /^(m\d|w\d|thr|aga|agr|ags|agg|ach|swd|cal|c\d|pmn|pch|pap|pag|pac|pbr|wa|wb|wrk|ox\d|b0)$/;

// ---------------------------------------------------------------- how they move
const says = (who, t) => LINES.reduce((m, l) => (l.who === who ? Math.max(m, clamp(Math.min((t - l.start + 0.15) / 0.3, (l.end + 0.3 - t) / 0.4))) : m), 0);
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const walk = (w, F, k, on, f) => { F[k].y = 704 + walkLegs(V, w.el[k], on, f); };
const face = (F, k, p) => { F[k].sx *= CAST.round(Math.cos(Math.PI * p)); };       // p from 0 to 1: he turns round
const burn = (el, t, i, k = 1) => setT(el.querySelector('.fl'), 'scale(' + n1(k * (1 + 0.07 * Math.sin(t * 7 + i * 2))) + ' ' + n1(k * (1 + 0.16 * Math.sin(t * 9 + i * 1.7) + 0.08 * Math.sin(t * 17 + i))) + ')');
const on = (t, a, b) => t >= a && t < b;

// ---- whole bodies (bodies.js): the ranks, and Achilles at his work (0: the blow, STRIKE after T.hands)
const { whole } = BODY, STRIKE = 0.36;
const TOIL = [
  [-0.2, { hx: -10, hy: -121, near: [24], far: [-38], lean: -8, head: 2, armN: [40, 60], armF: [124, 84], sp: 4, wind: -2, blood: 0 }], [0, { hx: 16, hy: -109, near: [56], far: [-40, 34], lean: 22, head: -12, armN: [-30, 40], armF: [97, 8], sp: 8, wind: 7, blood: 0 }, 1.8],
  [0.3, { hx: 18, hy: -107, near: [56], far: [-40, 36], lean: 24, head: -14, armN: [-28, 40], armF: [94, 8], sp: 9, wind: 5, blood: 0.1 }], [0.85, { hx: 22, hy: -128, near: [56], far: [-12], lean: 1, head: 10, armN: [52, 44], armF: [66, 40], sp: 9, wind: 0, blood: 1 }], [1.7, { hx: 22, hy: -129, near: [56], far: [-12], lean: 2, head: 17, armN: [50, 50], armF: [64, 46], sp: 9, wind: 0, blood: 1 }],
];
const LETGO = [100, -175];                                               // where his spear is when he lets go of it

function anim(t, F, w) {
  const E_ = w.el, br = Math.sin(t * 2.4), ringing = t < T.plague || !on(t, T.plague, T.rise);
  // ---- the army: comes with the day, sits, looks, flinches, leans back
  const gap = go(t, T.lean, T.lean + 1.5), start = bump(t, T.rise + 0.55, T.rise + 1.5), point = between(t, T.misery - 0.3, T.girl, 0.4), bow = (i) => between(t, T.others + 0.15 + i * 0.09, T.zeus + 2.2, 0.55);
  MEN.forEach(([u1, flip], i) => {
    const side = flip ? 1 : -1, m = F['m' + i], q = F['w' + i], far = flip ? i - 4 : 3 - i, sit = T.dawn + (flip ? 1.0 + 0.2 * far : 1.7 + 0.25 * far), down = sit + 0.62, left = 150 * (1 - seg(t, -1.2, sit));       // (he still has so far to go; and he is on his knee)
    m.u = q.u = lerp(NEAR[i], u1, gap); q.u += side * left;
    m.op = t >= down ? 1 : 0; q.op = 1 - m.op; whole(w, 'w' + i, q.op ? BODY.kneels(i, seg(t, sit, down), { t, far: left / Math.abs(q.sx) }) : ''); CAST.settles(E_['m' + i], go(t, down, down + 0.35));
    m.r = 0.8 * Math.sin((t - END) * 1.3 + i * 1.9) + side * (3.5 * start * (0.6 + 0.6 * hash(i)) + 9 * bump(t, T.lean, T.lean + 1.9) + 2.5 * gap * (1 - go(t, T.lean + 1.9, T.lean + 3))) - side * 19 * bow(i) - side * 2.2 * between(t, T.swear, T.king, 0.5);
    const g = F['q' + i]; g.u = m.u; g.op = between(t, T.nothing + 0.1 + 0.08 * i, T.prize, 0.25); if (g.op) etch(E_['q' + i], t, T.nothing + 0.1 + 0.1 * i, 0.08, 0.35);
  });
  // ---- the night fires: each dies when the day comes over it
  const day = lerp(900, -960, seg(t, T.dawn, T.day)); this.edge = day;
  FIRES.forEach((u, i) => { const k = 1.75 * (0.75 + 0.5 * hash(i, 1)) * (1 - seg(u - day, -60, 170)); F['f' + i].op = k > 0.04 ? 1 : 0; if (F['f' + i].op) burn(E_['f' + i], t, i, k); });

  // ---- Calchas: he sits low behind the men, is called up, hides again
  const upc = go(t, T.seer + 0.7, T.seer + 1.9) * 0.86 + 0.14 * go(t, T.he, T.he + 0.7), hide = go(t, T.misery - 0.2, T.misery + 0.5), cal = F.cal;
  cal.sy *= lerp(0.70, 1, upc) * lerp(1, 0.72, hide); cal.u = lerp(CAL - 150, CAL, upc) - 40 * hide - 130 * go(t, T.girl, T.girl + 0.4); cal.op = t < T.girl && t > T.seer - 0.3 ? 1 : 0; cal.r = -3 * hide - 2 * between(t, T.swear, T.king) + 0.5 * br;
  const tells = go(t, T.he, T.he + 0.45);
  if (tells > 0 && !hide) use(E_.cal, 'fa', 'point', mix([46, -214], [86, -226], tells)); else use(E_.cal, 'fa', 'open', mix(mix([40, -178], [74, -214],between(t, T.swear, T.king) + 0.12 * Math.sin(t * 3) * says('CALCHAS', t)), [50, -238], hide));
  CAST.nod(E_.cal, 9 * (1 - go(t, T.swear, T.swear + 0.5)) + 10 * between(t, T.king - 0.4, T.sayit, 0.5) - 4 * tells + 12 * hide);
  F.ical.op = go(t, T.seer + 1.2, T.seer + 1.7) * cal.op * (1 - hide); F.ical.u = cal.u; F.ical.y = 352 + 60 * (1 - upc);
  F.bow.op = 0.9 * between(t, T.seer + 1.6, T.swear + 0.2, 0.3); if (F.bow.op) etch(E_.bow, t, T.seer + 1.6, 0.25, 0.55);

  // ---- Achilles
  const ach = F.ach, A = E_.ach, me = says('ACHILLES', t), wave1 = me * Math.sin(t * 2.6);
  const toSeer = between(t, T.sayit - 0.1, T.mean, 0.4), left = go(t, T.away, T.away + 0.45), sword = t >= T.end;
  const steps = [2 * seg(t, 0.5, 2.8), toSeer, gap, go(t, T.away + 0.35, T.away + 1.2)];       // he goes in whole steps, and stands in a full stride
  ach.u = ACH0 + STEP * (steps[0] - 2 - steps[1] - steps[2] - steps[3]); ach.op = sword ? 0 : 1; F.swd.op = sword ? 1 : 0;
  ach.y += S * 1.05 * CAST.gait(A, STEP * steps.reduce((x, y) => x + y), STEP);
  if (toSeer > 0) face(F, 'ach', toSeer); if (left > 0) face(F, 'ach', left);
  if (sword) CAST.draw(E_.swd, 2.2 * go(t, T.end + 0.7, T.end + 1.3));
  const turnBack = go(t, T.your + 0.15, T.your + 0.55) + between(t, T.stay - 0.05, T.run + 0.4, 0.4);      // (over his shoulder at the king: "and make you rich")
  let hand = ['fist', [36, -140]], far = null;
  if (on(t, T.call, T.seer)) hand = ['open', mix([40, -150], [70, -252], between(t, T.call, T.seer - 0.2, 0.6))];                       // (he asks the sky)
  else if (toSeer > 0) hand = ['open', mix([36, -140], [78, -206], go(t, T.sayit, T.sayit + 0.6))];
  else if (on(t, T.where, T.now)) { const p = between(t, T.where, T.now, 0.5); hand = ['open', mix([36, -140], [82, -178 + 6 * wave1], p)]; far = mix(mix([-20, -138], [56, -150 - 6 * wave1], p), [-82, -188 - 4 * wave1], go(t, T.three - 0.9, T.three - 0.4) * p); }        // his hands are empty
  else if (on(t, T.what, T.cattle)) hand = ['open', [54 + 4 * wave1, -138 - 5 * wave1]];
  else if (on(t, T.dog, T.hands)) hand = ['open', mix([40, -150], [86, -204], go(t, T.dog + 0.2, T.dog + 0.6))];
  use(A, 'na', ...hand); if (far) use(A, 'fa', 'open', far); else use(A, 'fa', 'fist', [-36, -142], { side: 1 });
  CAST.nod(A, on(t, T.call, T.seer) ? -9 * between(t, T.call, T.seer - 0.2, 0.6) : 1.6 * wave1 + 3 * between(t, T.what, T.cattle) - 3 * between(t, T.dog, T.hands), turnBack ? Math.cos(Math.PI * turnBack) : 1);
  // he speaks with his back too: up to the sky, down to the prophet, and at the king, for whom he takes a longer step
  const dog = go(t, T.dog + 0.1, T.dog + 0.5) * (1 - go(t, T.hands - 0.1, T.hands)), legs = [A.querySelector('.wl-a'), A.querySelector('.wl-b')];
  const bend = -8 * between(t, T.call, T.seer - 0.2, 0.6) + 7 * toSeer + (4 + 1.5 * wave1) * between(t, T.where, T.now, 0.5) - 7 * between(t, T.three - 0.9, T.now, 0.5) + (4 + 1.5 * wave1) * between(t, T.what, T.cattle, 0.4) + 11 * dog * (1 - 0.6 * go(t, T.face - 0.45, T.face - 0.05));       // (on the king alone only his hand is in the picture)
  setT(A.querySelector('.w-up'), 'rotate(' + n1(bend) + ' 0 -128)');
  if (dog > 0) { const rest = V.stride(legs, 1); ach.y += ach.sy * (V.stride(legs, 1 + 0.36 * dog) - rest); }
  ach.r = 0.4 * br;
  setT(A.querySelector('.hd .open'), turnBack ? 'translate(18 -30) scale(1 ' + n1(1 - 0.35 * turnBack) + ') translate(-18 30)' : '');

  // ---- the king: sitting, standing with his staff before him, or speaking with an open hand
  const speaks = on(t, T.misery - 0.25, T.prize) || on(t, T.now, T.lean) || on(t, T.run, T.end), rises = seg(t, T.rise, T.rise + 0.85), upright = rises >= 1;
  F.ags.op = rises > 0 ? 0 : 1; F.agr.op = rises > 0 && !upright ? 1 : 0; F.aga.op = upright && !speaks ? 1 : 0; F.agg.op = upright && speaks ? 1 : 0;
  if (F.agr.op) CAST.rise(E_.agr, rises, 30 / (S * KSIZE));
  const tap = bump(t, T.mean + 0.35, T.mean + 0.75) + bump(t, T.rise + 0.85, T.rise + 1.15), stroll = go(t, T.run + 0.1, T.others - 0.4) * (t < T.but ? 1 : 0);
  const q7 = 0.226 + (t - END) / 2.3, up7 = q7 <= 0 ? 0 : q7 < 0.18 ? eo(q7 / 0.18) : 1 - ((q7 - 0.18) / 0.10) ** 2, lift = tap + up7;       // (at the end he begins the beat of his staff in the middle of which scene 7 opens: hand.js, "beat")
  setT(E_.aga.querySelector('.kst'), 'translate(0 ' + n1(-13 * lift) + ') rotate(' + n1(-3 * up7) + ' 84 -176)'); CAST.reach(E_.aga, 'na', [80, -176 - 13 * lift]); F.aga.r = -1.6 * up7;
  const g = E_.agg, him = says('AGAMEMNON', t), beat = him * Math.sin(t * 2.3);
  F.agg.u = AGA - 96 * stroll; F.agg.r = -1.8 * point - 2.5 * between(t, T.knees, T.others, 0.5) + 0.8 * Math.sin(t * 1.5) * him; F.agg.y -= 2.5 * Math.abs(Math.sin(t * 3.1)) * bump(t, T.run, T.others - 0.4);
  let k = ['open', [92, -160 + 6 * beat]], stick = [70, 0];
  if (point > 0) k = ['point', mix([80, -150], [112, -206], point)];
  else if (on(t, T.girl, T.wife)) k = ['fist', mix([84, -160], [22, -168], go(t, T.girl, T.girl + 0.4))];
  else if (on(t, T.wife, T.another)) k = ['open', mix(mix([80, -160], [104, -196], go(t, T.wife, T.wife + 0.5)), [108, -176], go(t, T.give + 0.5, T.give + 1.2))];
  else if (on(t, T.another, T.prize)) k = ['open', [106 + 3 * beat, -172 + 5 * beat + 26 * between(t, T.nothing, T.prize, 0.5)]];
  else if (on(t, T.now, T.come)) k = ['open', mix([80, -150], [112, -186], go(t, T.now + 0.1, T.now + 0.6))];
  else if (on(t, T.come, T.lean)) { const p = go(t, T.come + 0.5, T.ajax - 0.2); const push = 7 * go(t, T.yours + 0.45, T.yours + 0.7); k = ['fist', [68 - 10 * p + push, -172]]; stick = [70 - 24 * p + push, 86 * p]; }       // (his own staff comes down, and at last touches the man in front of him)
  else if (on(t, T.run, T.knees)) k = ['open', mix([80, -150], [104, -214 + 8 * beat], go(t, T.run + 0.2, T.run + 0.8))];
  else if (on(t, T.knees, T.others)) k = ['open', [98, -138 + 5 * beat]];
  else if (on(t, T.others, T.zeus)) k = ['open', mix([98, -138], [106, -206], go(t, T.others, T.others + 0.6))];
  else if (on(t, T.zeus, T.ships)) k = ['point', mix([104, -206], [100, -248], go(t, T.zeus - 0.1, T.zeus + 0.4))];
  else if (on(t, T.ships, T.but)) k = ['open', [100 + 10 * Math.sin(t * 5), -140]];                    // (off with you)
  else if (on(t, T.but, T.hut)) k = [t < T.but + 2.6 ? 'open' : 'fist', [104, -186 + 10 * go(t, T.but + 1.6, T.but + 2.6)]];
  else if (t >= T.greater) k = ['open', mix([80, -150], [110, -200], go(t, T.greater, T.greater + 0.8))];
  use(g, 'na', ...k); setT(g.querySelector('.back'), 'translate(' + n1(stick[0]) + ' -4) rotate(' + n1(stick[1]) + ' 0 -174)'); CAST.reach(g, 'bk', [stick[0] - 3, -176]);
  CAST.nod(g, 1.8 * beat + 5 * point - 14 * between(t, T.zeus - 0.1, T.ships, 0.5) + 8 * between(t, T.ships, T.but, 0.4) + 9 * between(t, T.but, T.hut, 0.5)); CAST.nod(E_.aga, 2 * tap);
  CAST.nod(E_.ags, 3 * between(t, T.king, T.sayit, 0.6) - 4 * go(t, T.he, T.he + 0.6));
  const grand = go(t, T.greater + 0.5, T.end - 0.5) * (t < T.end ? 1 : 0), grow = 1 + 0.07 * grand; F.agg.sx *= grow; F.agg.sy *= grow;       // how much greater he is: beside him the others are small, as the man was who lost his prize
  if (grand) ['ach', 'm0', 'm1', 'm2', 'm3', 'm4', 'm5', 'm6', 'm7'].forEach((x) => { F[x].sx *= 1 - 0.42 * grand; F[x].sy *= 1 - 0.42 * grand; });
  // his temper: down his throat, into his chest, and up into his eyes
  const swal = go(t, T.swallow, T.swallow + 1.0), climb = go(t, T.eyes - 0.1, T.eyes + 0.7), wrath = go(t, T.eyes + 0.5, T.eyes + 1.1);
  [E_.ags, E_.aga, E_.agg, ...['.rs-sit', '.rs-up'].map((c) => E_.agr.querySelector(c + ' .rs-top'))].forEach((e, i) => {
    const c = e.querySelector('.coal'), s = i % 3 ? 0 : 1, P = mix(mix([28, -226 + 22 * s], [2, -152 + 8 * s], swal), [22, -262], climb);
    c.style.opacity = t < T.swallow - 0.35 || climb >= 1 ? 0 : i ? 1 : go(t, T.swallow - 0.35, T.swallow - 0.05); setT(c, 'translate(' + n1(P[0]) + ' ' + n1(P[1]) + ') scale(' + n1((0.50 + 0.05 * Math.sin(t * 9)) * (1 + 0.5 * (climb > 0 ? climb * (1 - climb) * 4 : 0))) + ' ' + n1(0.62 + 0.10 * Math.sin(t * 11 + 1)) + ')');
    if (i > 2) return;                                                 // (3 and 4: the king getting up, before it reaches his eyes)
    e.querySelector('.wrath').style.opacity = wrath * (0.86 + 0.14 * Math.sin(t * 6));
    etch(e.querySelector('.hound'), t, T.face, 0.10, 0.30); e.querySelector('.nose').style.opacity = go(t, T.face + 0.4, T.face + 0.6); e.querySelector('.hound').style.opacity = on(t, T.face, T.brother) ? 1 : 0;
  });
  // where are we going to find one? three times as much, four times
  [T.three - 0.5, T.three - 0.15, T.three + 0.2, T.four].forEach((a, i) => { F['g' + i].op = 0.9 * between(t, a, T.now + 0.3, 0.25); if (F['g' + i].op) etch(E_['g' + i], t, a, 0.06, 0.3); });
  F.eag.op = on(t, T.zeus - 0.1, T.ships) ? 0.95 : 0; F.eag.y -= 5 * Math.sin((t - T.zeus) * 1.6); if (F.eag.op) etch(E_.eag, t, T.zeus - 0.05, 0.1, 0.45);
  // the Myrmidons, as he sees them
  for (let i = 0; i < TINY; i++) { const y = F['y' + i], s = t - T.king2 + 0.55; y.op = on(t, T.ships, T.but) ? 1 : 0; y.u = -112 + i * 20 - 26 * s; y.y = 704; if (y.op) y.y += 0.27 * walkLegs(V, E_['y' + i], 1, t * 10 + i); }
  F.ys.op = on(t, T.ships, T.but) ? 1 : 0; F.ys.u = -322;
  const bs = t - END; F.b0.u = -330 + 175 * bs; F.b0.op = t > T.end ? 1 : 0; F.b0.y += 7 * Math.sin(bs * 2.2 + 2.1); F.b0.r = -4;
  E_.b0.querySelectorAll('.wg').forEach((e, i) => { const f = 0.18 + 0.82 * Math.cos((bs - 15.75) * 9.5 + 2); setT(e, 'translate(0 -5) scale(1 ' + (i ? f * 0.95 : f).toFixed(3) + ') translate(0 5)'); });

  // ---- Ajax's, Odysseus', or yours: the staff goes from one to the next, and stops at the door of Achilles' hut, before Briseis
  const q = t < T.ody ? lerp(AJ + 330, AJ + 175, eo(seg(t, T.ajax, T.ajax + 0.4))) : t < T.yours ? lerp(AJ + 175, OD + 150, go(t, T.ody - 0.05, T.ody + 0.4)) : t < T.yours + 0.28 ? lerp(OD + 150, HUT + 470, go(t, T.yours - 0.1, T.yours + 0.28)) : lerp(HUT + 470, HUT + 128, eo(seg(t, T.yours + 0.28, T.yours + 0.75)));       // (drawn back, and there it comes in at the door)
  F.tip.op = on(t, T.ajax, T.lean) ? 1 : 0; F.tip.u = q; F.tip.y = lerp(lerp(560, 600, go(t, T.ody, T.ody + 0.4)), 548, go(t, T.yours, T.yours + 0.28)); F.tip.r = -4 + go(t, T.yours, T.yours + 0.28);
  F.aja.r = -2 * go(t, T.ajax + 0.25, T.ajax + 0.6); F.odd.r = -2.5 * go(t, T.ody + 0.3, T.ody + 0.7); CAST.nod(E_.odd, 6 * go(t, T.ody + 0.3, T.ody + 0.7)); CAST.nod(E_.aja, 7 * go(t, T.ajax + 0.3, T.ajax + 0.7));
  CAST.nod(E_.men, 12 * go(t, T.brother + 0.35, T.brother + 1.0));

  // ---- the plague
  w.el.sea0.firstChild.setAttribute('d', on(t, T.plague - 1.3, T.rise) ? V.sea(-30 * t, 694, w.rot, PL - 215, PL + 70) + ' ' + V.sea(-22 * t + 30, 676, w.rot, PL - 200, PL + 50) + ' ' + V.sea(-15 * t + 11, 659, w.rot, PL - 180, PL + 30) : 'M0 0');
  const shot = (i) => T.plague + 0.4 + i * 1.25; let hit = 0; for (let i = 0; i < 6; i++) { const p = seg(t, shot(i), shot(i) + 0.95), a = F['a' + i]; a.op = p > 0 && p < 1 ? 1 : 0; a.u = PL - 560 + 900 * p; a.y = 372 - 20 * Math.sin(Math.PI * p) + 290 * p ** 10; a.r = -8 + 14 * p + 56 * p ** 7; hit += eo(seg(t, shot(i) + 0.9, shot(i) + 1.4)); }
  [0, 1, 2].forEach((i) => { const k = (0.5 + 0.42 * Math.max(0, hit - i * 0.4)) * [1, 1.35, 1.1][i], f = 'pf' + (90 + i); F[f].op = hit > i * 0.5 && t < T.rise ? 1 : 0; if (F[f].op) burn(E_[f], t, i, k); });       // (each arrow feeds the fires)
  F.fat.op = on(t, T.plague, T.rise) ? 1 : 0; CAST.nod(E_.chs, -5 * Math.sin(t * 1.1) - 6); CAST.nod(E_.fat, -8); F.chs.u -= 26 * go(t, T.plague + 4.6, T.plague + 5.8);
  // ---- the priest's daughter, three times. Only she and the king: whoever is talked about is there, as tall as she is, and Briseis has a picture of her own (below)
  const had = on(t, T.girl - 0.05, T.another), rule = on(t, T.prize - 0.1, T.where), god = on(t, T.but - 0.05, T.hut), gift = on(t, T.her - 0.05, T.hands), there = had ? /^(pch|pag|pac|ipc|c2|c3)$/ : rule ? /^(pmn|pch|pag|ipc|c\d)$/ : god ? /^(pch|pap|pag|ipa)$/ : gift ? /^(pmn|pac|pbr|ipb)$/ : /^$/;
  ['pmn', 'pch', 'pap', 'pag', 'pac', 'pbr', 'ipa', 'ipb', 'ipc', 'c0', 'c1', 'c2', 'c3'].forEach((k) => { F[k].op = there.test(k) ? 1 : 0; });
  if (had || rule || god) {
    const K = E_.pag, G = F.pch, girl = E_.pch, size = S * CAST.size('chryseis'), m = F.pmn, M = E_.pmn, lids = (p) => { girl.querySelector('.low').style.opacity = p ? 1 : 0; girl.querySelector('.open').style.opacity = p ? 0 : 1; };
    setT(K.querySelector('.back'), 'translate(70 -4)'); CAST.reach(K, 'bk', [67, -176]); K.querySelector('.wrath').style.opacity = 0.86 + 0.14 * Math.sin(t * 6); lids(false);
    let loud = 0, at = 0;
    if (had) {                                                            // "I wanted that girl": she stands there, and hears herself talked about. When he gives her back she looks up
      const claims = go(t, T.girl + 0.15, T.girl + 0.65), high = go(t, T.wife + 0.1, T.wife + 0.8), lets = go(t, T.give + 0.45, T.give + 1.15), hope = go(t, T.give + 0.9, T.give + 1.5);
      const h = mix(mix(mix([56, -132], [72, -134], claims), [96, -230 + 4 * beat], high), [62, -124], lets); h[0] -= 34 * Math.sin(Math.PI * high) + 46 * Math.sin(Math.PI * lets);       // (never before her face)
      use(K, 'na', 'open', h); CAST.nod(K, 4 * claims - 5 * high + 7 * lets + 1.6 * beat); G.u = PZ + 10;
      BODY.maid.walks(girl, 0, 0, t); CAST.nod(girl, 4 + 8 * claims - 18 * hope + 0.8 * br); lids(high > 0.4 && hope < 0.3);
      use(E_.pac, 'na', 'fist', [40, -96]); use(E_.pac, 'fa', 'fist', [-36, -142], { side: 1 }); CAST.nod(E_.pac, 0.8 * br); F.pac.u = PZ - 270; F.pac.op = t < T.wife ? 1 : 0; F.ipc.u = PZ - 78; F.ipc.op = between(t, T.girl + 0.25, T.wife, 0.3);
    }
    if (rule) {                                                           // what a prize is: a man is as large as the army says. One of the ranks brings her, and the king grows; the same man leads her away, all of them turn their backs on him, and he is small
      at = T.prize + 1.95; loud = between(t, at + 0.45, at + 4.1, 0.3);
      const far = 130 * (1 - go(t, at - 1.35, at + 0.35)), big = go(t, at + 0.7, at + 2.8), less = go(t, T.lose + 1.3, T.lose + 3.2), gone = (a) => { const s = Math.max(0, t - a); return 96 * (s < 0.6 ? s * s / 1.2 : s - 0.3); }, his = gone(T.lose + 0.5), hers = gone(T.lose + 0.72);
      const z = lerp(lerp(0.86, 1.03, big), 0.5, less), out = go(t, T.lose + 0.8, T.lose + 1.6), hold = 1 - go(t, at + 0.6, at + 1.2);
      F.pag.sx *= z; F.pag.sy *= z; F.pag.u += 18 * less; use(K, 'na', 'open', mix([58, -126], [100, -184], out)); CAST.nod(K, 4 - 10 * out + 0.8 * br);
      G.u = PZ + 6 - far - hers; face(F, 'pch', go(t, T.lose + 0.35, T.lose + 0.75)); BODY.maid.walks(girl, (hers || -far) / size, hers ? go(t, T.lose + 0.72, T.lose + 1.1) : between(t, at - 1.35, at + 0.35, 0.35), t); CAST.nod(girl, 11 - 13 * go(t, T.lose + 0.5, T.lose + 1.2) + 0.8 * br);
      m.u = PZ - 74 - far - his; m.y += S * 1.05 * CAST.gait(M, (his || -far) / S, 62); face(F, 'pmn', go(t, T.lose + 0.1, T.lose + 0.5)); CAST.reach(M, 'na', mix([30, -138], [54, -160], hold)); CAST.nod(M, 6 * hold);
      F.ipc.op = 0;
    }
    if (god) {                                                            // "Apollo is taking my prize from me": the god stands between them [staging: in Homer he is not there]
      const w = 50 * (t - T.but + 0.2), comes = go(t, T.but - 0.45, T.but + 0.45), sees = go(t, T.but + 0.85, T.but + 1.25), shuts = go(t, T.but + 2.6, T.but + 3.1);
      G.u = PZ - 262 - w; G.sx *= -1; BODY.maid.walks(girl, w / size, 1, t); CAST.nod(girl, -2);
      F.pap.u = PZ - 110 - 84 * (1 - comes); F.pap.y += S * 1.15 * CAST.gait(E_.pap, 84 * (comes - 1) / S / 1.15, 84); CAST.nod(E_.pap, 3 + 0.8 * br);
      F.pag.u = PZ + 170; use(K, 'na', shuts > 0.5 ? 'fist' : 'open', mix(mix([62, -140], [84, -168], go(t, T.but + 0.05, T.but + 0.6)), [58, -156], shuts)); CAST.nod(K, 3 - 11 * sees + 12 * shuts + 1.2 * beat);
      F.ipa.u = PZ - 252; F.ipa.y = 398; F.ipa.op = go(t, T.but + 0.7, T.but + 1.1);
    }
    // the army strikes the ground with its spears (the six beats of assembly_sound.py); and then it goes
    const up = (0.5 - 0.5 * Math.cos((t - at - 0.75) / 0.604 * 2 * Math.PI)) * loud;
    if (!god) RANKS.forEach((n, i) => {
      if (had && i < 2) return;
      const c = F['c' + i], a = rule ? T.lose + 0.75 + 0.13 * i : 1e9, went = 96 * Math.max(0, t - a - 0.3) ** 1.2, k = CAST.tall(n), m = clamp(went / 30); c.u += (i < 2 ? -1 : 1) * went; face(F, 'c' + i, go(t, a, a + 0.4));
      whole(w, 'c' + i, BODY.soldier(n, { d: went / k + 31 * i, m, t, ...(m ? {} : { ...BODY.stand(0, -132.5 - up, [14], [-16, 7 * up]), lean: 1 - 3 * up, head: -5 * up, arm: mix([32, 95], [104, 66], up), spear: [-83 - 3 * up, 168, 128] }) }));
    });
  }
  // ---- "Briseis?": her face and her name; and then who gave her to him, and her hand is laid in his. In scene 9 it is the empty hand that is seen
  if (gift) {
    const at = T.gave, laid = go(t, at - 0.35, at + 0.45), far = 74 * (1 - go(t, at - 1.35, at + 0.35)), B = E_.pbr, P = E_.pac, M = E_.pmn, m = F.pmn, hold = 1 - go(t, at + 0.5, at + 1.1), looks = t < T.fought + 0.25;
    F.pbr.u = PZ - 200 + S * 159 + far; F.pbr.y -= S * leads(B, mix([44, -140], [50, -169], laid), lerp(looks ? 2 : 8, 17, laid), far, between(t, at - 1.35, at + 0.35, 0.25));
    if (looks) { B.querySelector('.open').style.opacity = 1; B.querySelector('.low').style.opacity = 0; }
    use(P, 'na', t < at + 0.12 ? 'open' : 'fist', mix([44, -140], [97, -151], laid), { turn: 2 }); use(P, 'fa', 'fist', [-36, -142], { side: 1 }); CAST.nod(P, 7 * laid + 0.8 * br);       // (his hand closes round her fingers)
    m.u = F.pbr.u + S * 66; m.sx *= -1; m.y += S * 1.05 * CAST.gait(M, -far / S, 62); CAST.reach(M, 'na', mix([30, -138], [50, -166], hold)); CAST.nod(M, 6 * hold);       // (he who brings her, his hand on her back)
    F.ipb.u = F.pbr.u - 78; F.ipb.op = between(t, T.her - 0.1, T.fought, 0.25);
  }
  // ---- cattle that nobody touched, all those mountains, and a whole sea
  HERD.forEach((h, i) => { const o = F['ox' + i], here = on(t, T.cattle - 0.1, T.sea); o.op = here ? 1 : 0; if (here) E_['ox' + i].querySelector('.cow').innerHTML = BODY.cow({ t, i, ...h }); });
  for (let i = 0; i < 30; i++) F['cn' + i].r = 3.2 * Math.sin(t * 1.7 - i * 0.35);
  RANGE.forEach((i) => { F['pf' + i].u += 0.2 * (w.rot - HILL - 600); });
  WAVES.forEach((i) => { const a = F['v' + i], b = F['vv' + i]; a.op = b.op = on(t, T.hills, T.dog) ? 1 : 0; if (!a.op) return; const z = 0.62 + 0.75 * seg(t, T.sea - 0.6, T.dog - 0.3); a.y = 690 + 14 * Math.sin(t * 2.6 + i * 1.1); a.u -= 40 * (t - T.sea); b.u += 60 * (t - T.sea); b.y = 716 + 10 * Math.sin(t * 3 + i * 1.7); [a, b].forEach((o, j) => { o.sx *= z * (j ? 0.9 : 1.15); o.sy *= z * (j ? 0.75 : 1.25); }); });
  F.shi.r = 11 * Math.sin(t * 2.4); F.shi.y += 24 * Math.sin(t * 2.4 + 1);
  // ---- his hands do the work; the great prize; some small thing
  if (on(t, T.hands - 0.1, T.great + 0.1)) {                              // one more man of Troy goes down, and then he looks at them, and they are red
    const s = t - T.hands - STRIKE, q = BODY.moves(TOIL, s), p = seg(s, 0.3, 0.72), at = mix(LETGO, [70, -5], p);
    F.d0.u += 30 * eo(seg(s, 0, 0.6)); whole(w, 'd0', BODY.slain(0, s, { t, trojan: true }), clamp(3 * (s - 0.3))); whole(w, 'd1', BODY.slain(2, 2, { t, trojan: true }), 1);
    whole(w, 'wrk', (s < 0.3 ? '' : BODY.kit(FG.spear(at[0], at[1], lerp(8, 2, p), 130, 150))) + BODY.athlete(0, { ...q, who: 'achilles', cloak: true, sword: 1, ...(s < 0.3 ? { spear: [q.sp, 130, 150] } : { handN: 'open', handF: 'open' }) }));
  }
  ['h0', 'h1', 'h2', 'h3', 'h4', 'h5'].forEach((x, i) => { const a = T.great - 0.15 + i * 0.16, p = go(t, a, a + 0.35); F[x].op = p > 0 ? 1 : 0; F[x].y -= 130 * (1 - p); }); use(E_.shk, 'na', 'open', [108, -168]); CAST.nod(E_.shk, 8); setT(E_.shk.querySelector('.back'), 'translate(70 -4)'); CAST.reach(E_.shk, 'bk', [67, -176]);
  const d = 74 * (t - T.small); F.wa.op = F.wb.op = on(t, T.small - 0.1, T.home) ? 1 : 0; F.wa.u = WALK - 90 + d; F.wa.y += S * 1.05 * CAST.gait(E_.wa, d, 52); F.wb.u = WALK - 205 + d; F.wb.y -= 2 * Math.abs(Math.sin(t * 5)); F.iwb.u = F.wb.u - 4; F.iwb.op = go(t, T.small + 0.5, T.small + 0.9) * F.wb.op;
  use(E_.wa, 'na', 'fist', [38, -140]); use(E_.wa, 'fa', 'open', [-44, -146], { side: -1 }); CAST.nod(E_.wa, 5, Math.cos(Math.PI * between(t, T.small + 2.0, T.small + 3.5, 0.4)));
  // ---- the hut, and the shadow that comes to it
  burn(E_.hth, t, 0); const come = go(t, T.hut + 0.5, T.take + 0.9); const grab = go(t, T.take + 0.1, T.take + 0.9); F.shw.u = HUT + lerp(620, 224, come); F.shw.sx *= 1.1; F.shw.sy *= 1.1; F.bri.u = HUT + 60 - 24 * come; CAST.nod(E_.bri, 9 * come);
  use(E_.shw, 'na', grab > 0.85 ? 'fist' : 'open', mix([70, -150], [118, -178], grab)); setT(E_.shw.querySelector('.back'), 'translate(58 -4)'); CAST.reach(E_.shw, 'bk', [55, -176]); F.ibri.op = go(t, T.take - 0.1, T.take + 0.3); name(E_.ibri, 0.8);
  if (on(t, T.yours - 0.05, T.lean)) { F.shw.op = 0; F.bri.u = HUT + 48; F.ibri.op = go(t, T.yours + 0.5, T.yours + 0.8); CAST.nod(E_.bri, 2 + 7 * go(t, T.yours + 0.65, T.yours + 0.95)); }       // (and the first time it is only his staff that comes)

  // ---- the names
  F.iach.u = ach.u + (t > T.lean && left < 0.5 || toSeer > 0.5 ? 118 : -104) * (left > 0.5 ? -1 : 1);       // behind him; once there is room, before him, as in scene 7
  if (on(t, T.dog, T.hands)) F.iach.u = ach.u - 124;                      // (his hand is where it would stand)
  if (sword) F.iach.u = 8; if (on(t, T.let, T.now) || on(t, T.zeus, T.ships) || on(t, T.greater, T.end)) F.iach.op = 0; if (on(t, T.zeus - 0.12, T.ships)) F.iaga.op = 0; F.iaga.u = 358; name(E_.iach, me); name(E_.iaga, Math.max(him, 0.85 * go(t, T.rise + 0.8, T.rise + 1.6) * (1 - go(t, T.end + 0.7, END - 0.2)))); name(E_.ical, says('CALCHAS', t));
  ['iaja', 'iody', 'imen', 'iwb', 'ichs', 'ipa', 'ipb', 'ipc'].forEach((x) => name(E_[x], 0.6));
}

// ---------------------------------------------------------------- the shots: from, how the vase is turned, [scale, u, y] at the start and at the end; and, for a turn, to where and how long
const WIDE = [1.75, 0, 540], both = (a, b = a + 0.12, u = 80) => [[a, u, 520], [b, u, 514]];
const SHOTS = [
  [0, 0, [1.42, 0, 520], [1.72, 0, 536]], [T.call + 0.5, 0, [1.72, 0, 536], [1.95, -20, 526]], [NOW(9.01), 0, [3.3, 0, 446], [3.7, 4, 430]], [T.seer, 0, [2.5, -330, 520], [2.9, -300, 500]],
  [T.swear, 0, [2.55, -190, 500], [2.7, -190, 494]], [T.king, 0, [3.5, 232, 494], [4.0, 226, 496]], [T.back, 0, [3.6, -300, 480], [3.75, -296, 474]],
  [T.sayit, 0, [2.5, -190, 510], [2.62, -190, 506]], [T.alive, 0, [3.6, -130, 470], [3.8, -128, 466]], [T.mean, 0, [2.1, 60, 520], [2.35, 120, 510], 0, 1.6],
  [T.he, 0, [2.0, -60, 516], [2.1, -40, 512]], [T.plague, 700, [1.8, 700, 530], [2.1, PL + 20, 528], PL + 20, 1.5],
  [T.rise - 0.1, 0, [2.0, 150, 512], [2.12, 150, 506]], [T.eyes, 0, [4.6, 214, 432], [6.0, 208, 412]], [T.up, 0, [1.75, 0, 536], [1.85, 0, 530]],
  [T.misery - 0.2, 0, [2.0, -40, 516], [2.1, -40, 512]], [T.girl, PZ, [1.95, PZ, 536], [2.0, PZ + 6, 534]], [T.wife, PZ, [3.0, PZ + 112, 490], [3.15, PZ + 104, 486]],
  [T.another, 0, [3.3, 170, 470], [3.5, 165, 468]], [T.nothing, 0, [1.7, 0, 540], [1.8, 0, 536]],
  [T.prize, 2700, [1.8, 2700, 536], [1.9, PZ, 536], PZ, 1.1], [T.prize + 1.1, PZ, [1.9, PZ, 536], [1.98, PZ, 534]], [T.lose, PZ, [1.98, PZ, 534], [1.8, PZ, 536]],
  [T.where, 0, [2.5, -20, 505], [2.62, -20, 500]], [T.let, 0, [1.95, 40, 520], [2.05, -70, 520]],
  [T.now, 0, [3.2, 170, 470], [3.45, 165, 466]], [T.come, 0, [2.5, 160, 500], [2.6, 150, 500]], [T.ajax, AJ + 60, [2.0, AJ + 60, 520], [2.0, AJ + 60, 520]], [T.ody - 0.05, AJ + 60, [2.0, AJ + 60, 520], [2.2, OD + 50, 530], OD + 50, 0.45], [T.yours - 0.05, OD + 50, [2.2, OD + 50, 530], [2.0, HUT + 80, 530], HUT + 60, 0.55],
  [T.lean, 0, [1.8, 0, 536], [1.62, 0, 534]],
  [T.what, 0, [3.3, -100, 468], [3.5, -98, 464]], [T.cattle, OX - 40, [1.9, OX - 60, 545], [1.95, OX - 20, 545], OX], [T.hills, OX, [1.95, OX - 20, 545], [1.75, HILL + 780, 530], HILL + 780, T.sea - T.hills], [T.sea, HILL + 780, [1.75, HILL + 780, 530], [1.62, SEA + 600, 530], SEA + 600, 1.7],
  [T.dog, 0, [3.7, -92, 462], [4.0, -88, 458]], [T.face, 0, [4.0, 184, 404], [4.3, 182, 402]], [T.brother, MEN2, [2.9, MEN2, 500], [3.05, MEN2, 496]],
  [T.mine, 0, [4.0, -92, 456], [4.2, -90, 454]], [T.her, PZ - 100, [4.3, PZ + 28, 498], [4.4, PZ + 26, 499]], [T.fought, PZ - 100, [4.4, PZ + 26, 499], [5.8, PZ - 104, 534]],
  [T.hands, WORK, [2.1, WORK + 20, 560], [2.6, WORK + 50, 520]], [T.great, SHARE, [1.95, SHARE, 530], [2.05, SHARE + 10, 526]], [T.small, WALK, [2.0, WALK - 60, 540], [2.15, WALK + 90, 540], WALK + 120],
  [T.home, 0, [3.9, -98, 450], [4.0, -98, 448]], [T.away - 0.05, 0, [2.0, 30, 520], [2.05, 30, 518]], [T.stay, 0, [3.0, -190, 474], [3.15, -190, 470]], [T.rich, 0, [4.0, 184, 436], [4.2, 182, 434]],
  [T.run, 0, [2.0, 30, 518], [2.2, 60, 512]], [T.knees, 0, [2.9, 90, 480], [3.05, 80, 476]], [T.others, 0, [1.7, 0, 536], [1.76, 0, 534]], [T.zeus - 0.12, 0, [2.5, 60, 480], [2.7, 40, 455]], [T.ships, 0, [2.15, -70, 556], [2.25, -84, 562]],
  [T.but, PZ, [1.95, PZ - 14, 536], [2.02, PZ - 8, 534]], [T.hut, HUT + 60, [2.0, HUT + 80, 530], [2.4, HUT + 60, 526]], [T.your, 0, [4.4, -140, 436], [4.8, -140, 432]], [T.greater, 0, [1.9, 30, 536], [1.75, 30, 520]], [T.end, 0, [1.70, 0, 540], WIDE],
];

kit.scene('s6', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's6', PANEL);
    w.label.parentElement.remove(); w.ornU = [-900, 940];
    w.figs.forEach((f) => { if (HALOED.test(f.k)) w.el[f.k].setAttribute('filter', 'url(#s6-halo)'); });
    const NS = 'http://www.w3.org/2000/svg', into = (el, svg) => { const g = document.createElementNS(NS, 'g'); g.innerHTML = svg; el.append(g); };
    ['ags', 'aga', 'agg'].forEach((k) => { CAST.wrath(w.el[k]); into(w.el[k].querySelector('.hd'), '<g class="hound" style="opacity:0">' + scratch(HOUND, 2.8) + '<g class="nose">' + fill('M70 -27 C80 -28 88 -22 84 -15 C78 -12 71 -16 70 -27 Z') + fill('M52 -1 C54 10 62 16 66 11 C68 5 64 -2 62 -4 Z', 'red', 'stroke:#17110E;stroke-width:1.6') + '</g></g>'); });
    CAST.wrath(w.el.pag);
    this.night = CAST.grounds(w.band, 's6', [[-1370, 1370, 'night']]);
    this.dark = kit.h('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%, rgba(20,10,4,0) 30%, rgba(12,6,3,.95) 100%);opacity:0"></div>'); kit.stage.append(this.dark);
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
    V.turn(w, rot);
    this.night(rot, [[-1390, t < T.day ? this.edge : -1390]]);
    this.dark.style.opacity = Math.max(1 - seg(t, 0, 0.9), 0.75 * between(t, T.hills + 1.2, T.dog, 0.9), 0.45 * between(t, T.hut, T.your, 0.6)).toFixed(3);
    const st = w.band.style; st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
