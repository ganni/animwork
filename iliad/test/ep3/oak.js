// Episode 3, scene 7, "The challenge": Athena and Apollo sit in the oak of Zeus "in the likeness of vultures", and look on (Il. 7.58-61). A SKETCH, one picture.
// Below them the armies are still at it, and Hector's brother, who hears the gods, has his mouth at Hector's ear (7.44-53). As in Episode 1, Troy is to the right: the Trojans look left. So Apollo sits over Hector, and Athena over the Achaeans.
// Under each of them lies a dead man, one of either side: they look down at what vultures look at. [staging]
//   t 0: the whole tree   1: the birds, from close by   2: the brother at Hector's ear
const { lerp } = kit, rand = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
// ---------------------------------------------------------------- the tree: a thick trunk, boughs, lobed leaves
const LEAF = 'M0 0 C4 -2 4 -8 9 -8 C12 -13 18 -12 19 -8 C24 -12 30 -8 28 -4 C33 -5 37 -2 37 0 C37 2 33 5 28 4 C30 8 24 12 19 8 C18 12 12 13 9 8 C4 8 4 2 0 0 Z';
const leaf = (x, y, a, k, c) => '<g transform="translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(a) + ') scale(' + n1(k) + ')">' + fill(LEAF, c, c === 'glaze' ? RIM : INK) + line('M2 0 H30 M10 0 l5 -6 M10 0 l5 6 M19 0 l5 -5 M19 0 l5 5', 1.2, c === 'glaze' ? 'clay-line' : 'white-line') + '</g>';
const acorn = (x, y) => '<g transform="translate(' + x + ' ' + y + ')">' + line('M0 -14 V-6', 2) + fill('M-5.6 -1 C-5.6 9 -2 13 0 16 C2 13 5.6 9 5.6 -1 Z', 'white', INK) + fill('M-7.4 0 C-7.4 -9 7.4 -9 7.4 0 Z') + line('M-4 -3 h8', 1, 'clay-line') + '</g>';
const TWIGS = [                                                        // [points, how thick, how many leaves, from where on it has leaves]; each once more on the other side
  [[[-166, -262], [-205, -280], [-236, -296], [-266, -294]], 8, 8, 0.2], [[[-170, -266], [-206, -300], [-236, -338]], 7, 7, 0.2], [[[-172, -266], [-196, -310], [-210, -354]], 7, 6, 0.36],
  [[[0, -300], [-14, -330], [-50, -362]], 6, 6, 0.3],
];
const oak = () => {
  const mirror = (q) => q.map(([x, y]) => [-x, y]), all = TWIGS.flatMap(([q, w, n, from], i) => [[q, w, n, i, from], [mirror(q), w, n, i + 20, from]]), path = (q) => 'M' + q[0] + ' ' + (q.length === 3 ? 'Q' + q[1] + ' ' + q[2] : 'C' + q.slice(1).join(' '));
  const on = (q, t) => { const p = q.length === 3 ? [q[0], q[1].map((v, j) => (q[0][j] + 2 * v) / 3), q[1].map((v, j) => (q[2][j] + 2 * v) / 3), q[2]] : q, u = 1 - t; return [0, 1].map((j) => u ** 3 * p[0][j] + 3 * u * u * t * p[1][j] + 3 * u * t * t * p[2][j] + t ** 3 * p[3][j]); };
  let s = fill('M-58 0 C-34 -12 -27 -50 -25 -96 C-24 -140 -26 -176 -40 -206 C-60 -232 -96 -246 -140 -250 C-160 -252 -172 -256 -182 -264 L-176 -274 C-160 -270 -148 -270 -132 -270 C-92 -272 -52 -262 -24 -240 C-14 -262 -9 -290 -7 -326 H7 C9 -290 14 -262 24 -240 C52 -262 92 -272 132 -270 C148 -270 160 -270 176 -274 L182 -264 C172 -256 160 -252 140 -250 C96 -246 60 -232 40 -206 C26 -176 24 -140 25 -96 C27 -50 34 -12 58 0 Z', 'glaze', RIM);
  s += all.map(([q, w]) => line(path(q), w)).join('');
  s += line('M-14 -14 C-8 -60 -12 -110 -10 -160 C-10 -190 -18 -214 -34 -232 M2 -20 C6 -70 -2 -120 2 -176 C2 -210 0 -250 0 -300 M15 -16 C12 -60 14 -110 12 -160 C12 -190 20 -214 36 -232 M-34 -8 C-24 -18 -20 -34 -19 -52 M34 -8 C25 -18 21 -34 20 -52 M-60 -252 C-90 -262 -120 -260 -150 -261 M60 -252 C90 -262 120 -260 150 -261', 1.5, 'clay-line') + '<ellipse cx="7" cy="-128" rx="5" ry="10" class="clay-line" stroke-width="1.5" style="fill:none"/>';
  all.forEach(([q, , n, i, from]) => { for (let j = 0; j <= n; j++) { const t = lerp(from, 1, j / n), p = on(q, t), b = on(q, Math.max(0, t - 0.05)), a = Math.atan2(p[1] - b[1], p[0] - b[0]) * 180 / Math.PI, up = j === n ? 0 : (j % 2 ? 1 : -1) * (42 + 22 * rand(i, j)); s += leaf(p[0], p[1], a + up, 0.86 + 0.2 * rand(i, j + 9), (i * 3 + j) % 6 === 2 ? 'red' : 'glaze'); } });
  return s + [[-226, -262], [226, -262], [-196, -254], [196, -254]].map(([x, y]) => acorn(x, y)).join('');
};
// ---------------------------------------------------------------- a griffon vulture: head and neck in short white down, a ruff, a long dark beak (a yellow one made it a bald eagle); the shoulders stand as high as the head, which hangs forward. Its zero is between its claws; it looks to the right. Gold, as metal, are only the eyes and the claws: these are gods
const GLD = 'fill:var(--gld,var(--straw,#EBC27A));' + INK, gold = (d) => fill(d, 'gld', GLD);
const vulture = () => {
  let s = [-10, 9].map((x) => fill('M' + (x - 9) + ' -34 C' + (x - 11) + ' -20 ' + (x - 6) + ' -12 ' + (x - 4) + ' -6 H' + (x + 5) + ' C' + (x + 7) + ' -12 ' + (x + 12) + ' -20 ' + (x + 10) + ' -34 Z', 'glaze', RIM) + line('M' + (x - 3) + ' -18 l1 8 M' + (x + 3) + ' -20 l-1 9', 1.1, 'clay-line') +
    gold('M' + (x - 5) + ' -7 H' + (x + 5) + ' C' + (x + 12) + ' -5 ' + (x + 15) + ' 0 ' + (x + 13) + ' 7 L' + (x + 8) + ' 1 L' + (x + 5) + ' 8 L' + (x + 1) + ' 1 L' + (x - 4) + ' 7 L' + (x - 7) + ' 0 Z')).join('');
  s += fill('M-44 -30 C-50 0 -52 24 -56 52 L-47 44 L-42 56 L-35 42 L-28 50 L-22 8 Z', 'glaze', RIM) + line('M-40 -6 C-43 16 -44 30 -47 44 M-32 -4 C-33 16 -33 28 -35 42', 1.2, 'clay-line');
  s += fill('M22 -64 C18 -88 4 -105 -15 -106 C-36 -104 -49 -82 -52 -52 C-53 -34 -46 -14 -28 -8 C-6 -2 18 -14 27 -36 C31 -48 27 -56 22 -64 Z', 'glaze', RIM);
  s += fill('M-52 -58 C-60 -28 -58 0 -62 34 L-53 20 L-49 36 L-42 16 L-36 26 L-30 4 C-16 -8 -10 -26 -13 -44 C-26 -36 -42 -40 -52 -58 Z', 'glaze', RIM) + line('M-48 -46 C-54 -20 -52 0 -53 20 M-39 -40 C-44 -18 -41 0 -42 16 M-28 -38 C-32 -20 -29 -8 -30 4 M-20 -40 C-22 -28 -20 -20 -21 -10', 1.3, 'clay-line');
  [[-40, -84, 4], [-44, -71, 5], [-46, -58, 4]].forEach(([x0, y0, n], r) => { for (let i = 0; i < n; i++) { const x = x0 + i * 11, y = y0 - (i * (n - 1 - i)) * 0.4; s += line('M' + n1(x) + ' ' + n1(y) + ' q5.5 9 11 0', 1.3, 'clay-line'); } });
  s += line('M4 -52 q4 6 8 0 M12 -42 q4 6 8 0 M0 -40 q4 6 8 0 M8 -30 q4 6 8 0 M-2 -26 q4 6 8 0', 1.2, 'clay-line');
  s += line('M-49.6 -54 C-40 -37 -26 -33 -14.6 -41', 8, 'clay-line') + line('M-49.6 -54 C-40 -37 -26 -33 -14.6 -41', 5.4, 'red-line') + [[-46, -48.6], [-38, -41.4], [-28.6, -38], [-19, -39]].map(([x, y]) => '<circle class="white" cx="' + x + '" cy="' + y + '" r="1.5"/>').join('');      // (the purple bar with white dots that birds' wings have on black-figure vases)
  const neck = 'M8 -86 C20 -108 38 -112 48 -98';
  s += line(neck, 18) + line(neck, 14.4, 'white-line') + line('M21 -109 l3 9 M29 -111.6 l1.6 8 M37 -109.6 l-1 7', 1);
  // the ruff: long pointed feathers in two rows, laid back from the neck
  for (let r = 0; r < 2; r++) for (let i = 0; i < 6 - r; i++) { const q = (i + r / 2) / 5; s += '<g transform="translate(' + n1(lerp(-1, 28, q) + 3 * r) + ' ' + n1(lerp(-99, -79, q) - 4 * r) + ') rotate(' + n1(lerp(158, 92, q)) + ')">' + fill('M-2 -4.6 C7 -6.6 16 -4 ' + (24 - 4 * r) + ' 1 C15 4.6 6 6 -2 4.6 Z', 'white', INK) + line('M3 0 L14 .4', 1) + '</g>'; }
  s += '<g transform="translate(49 -96) rotate(30)">' + fill('M9 -9 C18 -12 30 -9 33 2 C34.4 8 32 14 30 18 C29 11 26 7 20 6.4 C15 7 11 6 8 5 Z', 'glaze', RIM) + line('M12 0 C18 -1 25 0 29 5 M15 -5 h3', 1.1, 'clay-line') +
    fill('M-12 -3 C-11 -13 3 -15 10 -9.6 C13 -6 13 1 9 5.4 C1 9 -12 8 -12 -3 Z', 'white', INK) + '<circle class="gld" cx="3.4" cy="-3.4" r="3.7" style="' + GLD + '"/><circle class="glaze" cx="4.4" cy="-2.8" r="1.7"/>' + fill('M-3.4 -5 C-1 -9.6 6 -10 9.6 -5.6 C6 -6.4 0 -6.4 -3.4 -5 Z') + line('M-8 1 q3 3.6 8 3.4 M-9 -4 q-1 3 0 5', 1) + '</g>';      // (a heavy lid: they look down)
  return s;
};
// ---------------------------------------------------------------- the men, small under it
const Z = 0.76, brother = () => BODY.trojan(0, { m: 0, bare: true, shield: false, lean: 9, head: 2, arm: [62, 100], armN: [64, 100] });
const dead = (i, o) => BODY.slain(i, 2, { t: 1, ...o }).replace('<g class="open">', '<g class="open" transform="translate(18 -30) scale(1 0.12) translate(-18 30)">');      // (his eyes are shut)
const greek = (i, p) => BODY.soldier(i, { m: 0, ...BODY.stab(p, 1 - p) });
sketch('oak', [[1.62, 0, 500], [3.1, 0, 392], [3.3, 330, 560]], () => [
  { k: 'oak', u: 0, s: 1, svg: oak() },
  { k: 'ath', u: -80, y: 440, s: 1.14, flip: true, svg: vulture() }, { k: 'apo', u: 80, y: 440, s: 1.14, svg: vulture() },
  // the ranks behind them, "bristling with shields and helms and spears" (7.62)
  ...[[-640, 7], [-602, 4], [-528, 1], [-492, 6]].map(([u, i]) => ({ k: 'a' + -u, u, s: Z * 0.97, svg: BODY.soldier(i, { m: 0 }) })), ...[[656, 4], [618, 2], [580, 3]].map(([u, i]) => ({ k: 'b' + u, u, s: Z * 0.97, flip: true, svg: BODY.trojan(i, { m: 0 }) })),
  { k: 'g2', u: -566, s: Z, svg: greek(2, 0) }, { k: 't1', u: -332, s: Z, flip: true, svg: BODY.slain(2, 0.18, { t: 1, trojan: true }) }, { k: 'g1', u: -454, s: Z, svg: greek(5, 1) },
  { k: 'hec', u: 362, s: Z * 1.05, flip: true, svg: CAST.hector() }, { k: 'bro', u: 429, s: Z, flip: true, svg: brother() }, { k: 't3', u: 545, s: Z, flip: true, svg: BODY.trojan(1, { m: 0 }) },
  { k: 'd1', u: -100, s: Z, svg: dead(3) }, { k: 'd2', u: 100, s: Z, flip: true, svg: dead(5, { trojan: true }) },      // (in front: nobody stands on them)
  { k: 'ia', u: -132, y: 502, s: 0.8, svg: V.inscrW('АФИНА', true) }, { k: 'ib', u: 138, y: 502, s: 0.8, svg: V.inscrW('АПОЛЛО', true) }, { k: 'ih', u: 380, y: 386, s: 0.8, svg: V.inscrW('ХЭКТОР', true) },
]);
