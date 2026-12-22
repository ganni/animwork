// Episode 1, scene 3, "The father", on the vase, for real (iliad/test/animatic has the first rough boards).
// Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js) and timed by the narration
// (window.CUES, seconds). One turn of the vase holds three pictures:
//   u    0   the assembly: Chryses walks in through the men, asks, and is refused
//   u 1500   how it began: his daughter is led out of a burning town and given to Agamemnon
//   u 2600   what is promised her: his loom, and her hair turning white at it
// The scene ends on the pose the 3D man has when he takes over (scripts/iliad/shore_shot.py --shot step).
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES;
const at = (i) => CUES[i].start, say = (i, j) => CUES[i].sentences[j][0];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const bump = (t, a, b) => { const p = seg(t, a, b); return Math.sin(Math.PI * p) ** 2; };
const ID = 's3', TOWN = 1500, LOOM = 2600;

// ---------------------------------------------------------------- when things happen
const T = {
  turn: say(1, 1) - 0.6, back: at(2),                              // to the burning town, and back to him
  kings: say(3, 0), child: say(3, 1) - 0.2, take: say(3, 2) - 0.15, afraid: say(3, 3) - 0.15,
  shout: at(5), no: say(5, 1) - 0.1, aga: at(7), staff: say(7, 1) - 0.12, mine: say(7, 2) - 0.12, loom: say(7, 3) - 0.17,
  hears: 61.9, go: at(9) - 0.12, bow: at(10), end: at(11),
};
const SHOUTS = [37.55, 38.4, 39.25];

// ---------------------------------------------------------------- the figures
const HALO = '<defs><filter id="halo" filterUnits="userSpaceOnUse" x="-460" y="-430" width="920" height="433" color-interpolation-filters="sRGB">' +
  '<feMorphology in="SourceAlpha" operator="dilate" radius="2.6" result="a"/><feFlood flood-color="#E3A73A"/><feComposite in2="a" operator="in"/>' +
  '<feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';
const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" d="' + d + '"/>';
const fill = (d, c = 'glaze') => '<path class="' + c + '" d="' + d + '"/>';

// The old man: the kit's Priam (the two fathers rhyme), with his own staff, two jointed arms and feet.
const chryses = () => {
  const body = V.priam('x').replace(/^<path class="glaze-line"[^>]*\/>/, '')
    .replace(/<path class="arm"[^>]*\/><circle class="glaze" cx="102"[^>]*\/>/, '').replace('class="x-bow"', 'class="bow"');
  const foot = (k) => '<path class="glaze ' + k + '" d="M-8 1 C-4 -9 8 -11 18 -5 C24 -2 30 -1 31 1 Z"/>';
  return foot('fa') + foot('fb') + '<g class="free"><path class="arm" d=""/><path class="glaze-line palm" stroke-width="5" stroke-linecap="round" d="M0 0 q9 5 20 -4 M4 2 q8 1 15 -9"/></g>' +
    body + '<g class="staff">' + line('M0 0 L0 -300', 6) + line('M0 -8 L0 -262', 1, 'clay-line') +
    '<circle class="glaze" cx="0" cy="-304" r="6"/><path class="red-line r0" stroke-width="3.4"/><path class="red-line r1" stroke-width="3.4"/>' +
    [-292, -282, -272].map((y) => '<circle class="white" cx="0" cy="' + y + '" r="5"/>').join('') + '</g>' +
    '<path class="arm hand" d=""/><circle class="glaze fist" r="7"/>';
};
// The poses of his staff: where its foot is, how it leans, how far up he holds it.
const PLEAD = { x: 62, y: -34, a: 15, l: 182 }, FINAL = { x: 94, y: 0, a: -3.9, l: 186 };
const mixPose = (a, b, p) => ({ x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p), a: lerp(a.a, b.a, p), l: lerp(a.l, b.l, p) });
const SHOULDER = [12, -203];
// An arm of two bones from the shoulder to (x, y), the elbow hanging.
function arm(x, y, a = 66, b = 57) {
  const [sx, sy] = SHOULDER, dx = x - sx, dy = y - sy, d = clamp(Math.hypot(dx, dy), 12, a + b - 0.5);
  const base = Math.atan2(dy, dx), bend = Math.acos(clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1));
  const ex = sx + a * Math.cos(base + bend), ey = sy + a * Math.sin(base + bend);
  return 'M' + sx + ' ' + sy + ' L' + ex.toFixed(1) + ' ' + ey.toFixed(1) + ' L' + x.toFixed(1) + ' ' + y.toFixed(1);
}
// A ribbon tied under the wool: it hangs, and the wind (w: -1 to 1) lifts it.
function ribbon(i, w, t) {
  const p = [];
  for (let k = 0; k <= 12; k++) {
    const s = k / 12, sway = (3 + 9 * Math.abs(w)) * s * Math.sin(t * (2.1 + 4 * Math.abs(w)) - s * 5 + i * 1.9) * Math.min(1, Math.abs(w) * 3);
    const out = (i ? -1 : 1) * (5 + 6 * s * (1 - s)) * (1 - Math.abs(w)) + w * 62 * s ** 0.9;
    p.push((out + sway * 0.4).toFixed(1) + ' ' + (-268 + (62 - 6 * i) * s * (1 - 0.72 * Math.abs(w)) + sway).toFixed(1));
  }
  return 'M' + p.join(' L');
}

const soldier = (em) => V.warrior('', 'up', em).replace(/(<path class="glaze" d="M-41\.5[^>]*\/><path class="glaze" d="M-39 -352[^>]*\/>)<path class="arm"[^>]*\/>/,
  '<g class="spr">$1</g><path class="arm spa" d=""/>');
// The man who leads her away has her wrist where the others have a spear.
const taker = () => V.warrior('', 'up', 'dots').replace(/<path class="glaze" d="M-41\.5[^>]*\/><path class="glaze" d="M-39 -352[^>]*\/><path class="arm"[^>]*\/>/,
  '<path class="arm" d="M-6 -212 L-34 -178 L-60 -160"/><circle class="glaze" cx="-61" cy="-159" r="7"/>');

const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const KSTAFF = /^(<path[^>]*\/><circle[^>]*\/><circle[^>]*\/>)/;
const king = () => V.king().replace(KSTAFF, '<g class="kst">$1</g>');
const kingSeated = () => fill('M97 -300 L103 -300 L103 0 L97 0 Z') + '<circle class="glaze" cx="100" cy="-306" r="10"/><circle class="red-line" stroke-width="3" cx="100" cy="-306" r="5"/>' +
  '<path class="glaze" d="M-30 -190' + V.seated().split('<path class="glaze" d="M-30 -190')[1] + '<path class="arm" d="M10 -176 L52 -148 L98 -166"/><circle class="glaze" cx="100" cy="-167" r="8"/>';

const tripod = (x, y, s, gold) => '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')">' + line('M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0', 5) +
  fill('M-34 -74 C-34 -42 -18 -30 0 -30 C18 -30 34 -42 34 -74 Z', gold ? 'white' : 'glaze') + fill('M-33 -66 L33 -66 L32 -58 L-32 -58 Z', 'red') +
  '<circle class="glaze-line" stroke-width="4.5" cx="-19" cy="-85" r="9"/><circle class="glaze-line" stroke-width="4.5" cx="19" cy="-85" r="9"/></g>';
const cup = (x, y) => '<g transform="translate(' + x + ' ' + y + ')">' + fill('M-13 -24 C-13 -8 -5 -6 -3 -5 L-3 -2 L-9 0 L9 0 L3 -2 L3 -5 C5 -6 13 -8 13 -24 Z', 'white') +
  line('M-13 -20 C-21 -20 -20 -10 -10 -10 M13 -20 C21 -20 20 -10 10 -10', 2.4, 'white-line') + '</g>';
const cloth = (x, y, n) => Array.from({ length: n }, (_, i) => '<path class="' + ['red', 'white', 'glaze'][i % 3] + '" d="M' + (x - 34 + i) + ' ' + (y - i * 11) + ' h' + (68 - 2 * i) + ' q5 -5.5 0 -11 h-' + (68 - 2 * i) + ' q-5 5.5 0 11 Z"/>' +
  (i % 3 === 2 ? line('M' + (x - 28) + ' ' + (y - i * 11 - 5.5) + ' h56', 1.6, 'clay-line') : '')).join('');
// The ransom: bronze, gold and cloth, on two wheels.
const cart = () => {
  let spokes = '';
  for (let i = 0; i < 3; i++) { const a = i * Math.PI / 3; spokes += line('M' + (Math.cos(a) * 42).toFixed(1) + ' ' + (Math.sin(a) * 42).toFixed(1) + ' L' + (-Math.cos(a) * 42).toFixed(1) + ' ' + (-Math.sin(a) * 42).toFixed(1), 6); }
  return line('M100 -80 L250 -98', 7) + tripod(-92, -84, 0.86) + cloth(64, -84, 8) + tripod(-14, -84, 0.98, true) +
    fill('M-54 -84 L26 -84 L26 -116 L-54 -116 Z') + line('M-48 -90 H20 V-110 H-48 Z M-31 -90 V-110 M-14 -90 V-110 M3 -90 V-110', 1.8, 'clay-line') + cup(-36, -116) + cup(-4, -116) +
    fill('M-134 -84 L112 -84 L106 -66 L-128 -66 Z') + fill('M-131 -78 L109 -78 L108 -73 L-129.5 -73 Z', 'red') +
    fill('M-134 -84 L-128 -84 L-138 -132 L-145 -132 Z') + fill('M112 -84 L106 -84 L114 -120 L121 -120 Z') +
    '<g class="wheel"><circle class="glaze-line" stroke-width="9" cx="0" cy="0" r="43"/>' + spokes + '<circle class="glaze" cx="0" cy="0" r="10"/><circle class="clay-line" stroke-width="1.8" cx="0" cy="0" r="36"/></g>';
};
// A mule: the kit's horse with long ears and a short mane.
const mule = () => '<g transform="scale(.72 .68)">' + V.horse('mu').replace(/<path class="glaze" d="M166 -260 L170 -286 L180 -262 Z"\/>/,
  fill('M158 -256 C146 -286 146 -304 154 -316 C164 -302 170 -282 172 -260 Z') + fill('M170 -260 C164 -288 168 -306 178 -314 C184 -300 184 -280 182 -260 Z')) + '</g>';

// His daughter. Her hair is drawn twice, black and white: she grows old at the loom.
const HAIR = 'M-12 -230 C-4 -248 20 -250 26 -232 C14 -238 0 -236 -6 -226 C-8 -210 -10 -196 -14 -184 C-20 -170 -30 -160 -40 -150 C-38 -170 -30 -190 -24 -206 C-20 -216 -16 -224 -12 -230 Z';
const girl = (k) => V.woman(k).replace('d="' + HAIR + '"/>', 'd="' + HAIR + '"/><path class="old" style="opacity:0;fill:#D9D0C0;stroke:#17110E;stroke-width:1.6" d="' + HAIR + '"/>');
const bend = (g, pts) => { g.firstChild.setAttribute('d', 'M' + pts[0] + ' ' + pts[1] + ' C' + pts.slice(2).map((v) => v.toFixed(1)).join(' ')); g.lastChild.setAttribute('cx', pts[6]); g.lastChild.setAttribute('cy', pts[7]); };
const mixPts = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));
const HELD = [8, -180, 18, -178, 30, -168, 40, -161], WEAVE = [8, -180, 28, -178, 44, -200, 54, -226], REACH = [8, -180, 30, -190, 52, -224, 62, -258], REST = [8, -180, 16, -150, 20, -120, 18, -98];

// The loom: the web grows down from the beam, the threads hang under it with their weights.
const loom = () => {
  let warp = '', pat = '';
  for (let x = -118; x <= 118; x += 12) warp += line('M' + x + ' -286 L' + x + ' -34', 1.8) + '<path class="' + ((x / 12) % 2 ? 'glaze' : 'red') + '" d="M' + (x - 5) + ' -36 h10 l2 16 q-7 7 -14 0 Z"/>';
  for (let r = 0; r < 6; r++) {
    const y = -278 + r * 36;
    pat += '<rect class="' + (r % 2 ? 'glaze' : 'red') + '" x="-122" y="' + y + '" width="244" height="30"/><rect class="white" x="-122" y="' + (y + 30) + '" width="244" height="3"/>';
    for (let x = -110; x <= 110; x += 22) pat += r % 2 ? '<path class="clay" d="M' + x + ' ' + (y + 5) + ' l7 10 l-7 10 l-7 -10 Z"/>' : line('M' + (x - 8) + ' ' + (y + 22) + ' v-14 h13 v9 h-7', 2.2, 'clay-line');
  }
  return '<clipPath id="web"><rect class="webclip" x="-126" y="-286" width="252" height="60"/></clipPath>' +
    warp + '<g clip-path="url(#web)">' + pat + '</g><path class="glaze-line webedge" stroke-width="4" d="M-126 0 H126"/>' +
    fill('M-140 -308 L-130 -308 L-130 0 L-142 0 Z M130 -308 L140 -308 L142 0 L130 0 Z') + fill('M-156 -300 H156 V-286 H-156 Z') + fill('M-156 -296 H156 V-291 H-156 Z', 'red');
};
const column = () => fill('M-15 -272 L15 -272 L19 -8 L-19 -8 Z') + line('M-6 -268 L-8 -12 M6 -268 L8 -12', 2, 'clay-line') + fill('M-26 -8 H26 V0 H-26 Z') +
  fill('M-15 -272 C-20 -282 -30 -286 -32 -292 H32 C30 -286 20 -282 15 -272 Z') + fill('M-36 -304 H36 V-292 H-36 Z', 'red');
const wall = () => fill('M-150 0 L-150 -206 L-128 -206 L-128 -222 L-104 -222 L-104 -206 L-82 -206 L-82 -222 L-58 -222 L-58 -206 L-30 -198 L-20 -160 L-34 -128 L-8 -92 L4 0 Z') +
  line('M-144 -40 H-6 M-144 -80 H-12 M-144 -120 H-36 M-144 -160 H-26 M-120 -200 V-162 M-84 -158 V-122 M-60 -198 V-162 M-120 -118 V-82 M-60 -118 V-82 M-90 -78 V-42 M-40 -78 V-42 M-120 -38 V-4 M-60 -38 V-4', 1.8, 'clay-line');

// ---------------------------------------------------------------- who stands where
// The men along his way step aside for him and close again behind; [home, emblem].
const WAY = [[-1590, 'star'], [-1545, 'dots'], [-1500, 'crescent'], [-1260, 'dots'], [-1215, 'star'], [-1010, 'crescent'], [-965, 'star'], [-920, 'dots'], [-760, 'star'], [-715, 'crescent'], [-670, 'dots'], [-530, 'crescent'], [-485, 'star']];
// The men before him: they stand in the way until one man says no, and then behind that man.
const FRONT = [[50, 'dots', 500], [98, 'crescent', 548], [146, 'star', 596]];
const REAR = [[640, 'dots'], [688, 'crescent']];
const AGA = 345, AGA_UP = 262;
const FIRE = [[1030, -216, 1.25], [1062, -202, 0.9], [1096, -126, 1.15], [985, -202, 0.8], [1124, -88, 0.8], [1158, 0, 1.0]];
const PANEL = {
  cap: '', turns: [[0, 1]],
  figs: () => [
    { k: 'defs', u: 0, svg: HALO },
    ...REAR.map(([u, em], i) => ({ k: 'b' + i, u, flip: true, s: 1, svg: soldier(em) })),
    ...FRONT.map(([u, em], i) => ({ k: 'f' + i, u, flip: true, s: 1, svg: soldier(em) })),
    ...WAY.map(([u, em], i) => ({ k: 'w' + i, u, s: 1, svg: soldier(em) })),
    { k: 'cart', u: 0, s: 1, svg: cart() }, { k: 'mule', u: 0, s: 1, svg: mule() },
    { k: 'thr', u: AGA, flip: true, svg: throne() }, { k: 'ags', u: AGA, flip: true, svg: kingSeated() }, { k: 'aga', u: AGA, flip: true, svg: king() },
    { k: 'chr', u: -190, svg: chryses() },
    { k: 'ic', u: 0, y: 500, s: 1, svg: V.inscr('ХРИСЭС') }, { k: 'ia', u: 361, y: 474, s: 1, svg: V.inscr('АГАМЭМНОН') },
    // the burning town
    { k: 'wall', u: 1130, s: 1.12, svg: wall() }, { k: 'dead', u: 1318, s: 0.92, svg: V.fallen() },...FIRE.map(([u, y, s], i) => ({ k: 'fl' + i, u, y: 704 + y * 1.12, s, svg: V.flame('') })),
    { k: 'aga2', u: 1850, flip: true, svg: king() }, { k: 'gir', u: 1440, svg: girl(ID + '-gir') }, { k: 'tak', u: 1550, s: 1.1, svg: taker() },
    { k: 'ig', u: 1355, y: 480, s: 1, svg: V.inscr('ХРИСЭИС') }, { k: 'ia2', u: 1945, y: 480, s: 1, svg: V.inscr('АГАМЭМНОН') },
    // his house
    { k: 'cl', u: LOOM - 330, s: 1.12, svg: column() }, { k: 'cr', u: LOOM + 330, s: 1.12, svg: column() },
    { k: 'loom', u: LOOM + 20, s: 1.06, svg: loom() }, { k: 'old', u: LOOM, svg: girl(ID + '-old') },
    { k: 'io', u: LOOM - 235, y: 480, s: 1, svg: V.inscr('ХРИСЭИС') },
  ],
};
const PLAIN = new Set(['defs', 'ic', 'ia', 'ig', 'ia2', 'io', 'loom', 'cl', 'cr', 'wall', 'thr']);     // drawn without the thin clay edge that parts one black figure from the next

// ---------------------------------------------------------------- how they move
const WALK_END = 10.6;
function chrU(t) {                                                    // he walks in, and comes to a stop
  const p = clamp(t / WALK_END);
  return -1190 + 1000 * (p <= 0.8 ? p / 0.9 : 1 - (1 - p) ** 2 / 0.36);
}
const legs = (el) => [el.querySelector('.wl-a'), el.querySelector('.wl-b')];
const setT = (el, s) => el.setAttribute('transform', s);

function man(el, F, u, was, lift, idle) {                             // one soldier: where he is now, and an instant ago
  const go = clamp(Math.abs(u - was) / 0.04 / 55);                    // how fast he is stepping
  F.u = u;
  F.y = 704 + V.stride(legs(el), 1 + go * (Math.cos(u * 0.085) - 1)) - 7 * lift;
  F.r = idle;
  setT(el.querySelector('.spr'), 'translate(' + (-2 * lift).toFixed(2) + ' ' + (-40 * lift).toFixed(2) + ')');
  el.querySelector('.spa').setAttribute('d', 'M-6 -214 L' + (-32 - 2 * lift).toFixed(1) + ' ' + (-194 - 26 * lift).toFixed(1) + ' L' + (-44 - 2 * lift).toFixed(1) + ' ' + (-220 - 40 * lift).toFixed(1));
}

function drawChryses(el, F, t) {
  const u = chrU(t), left = clamp((-190 - u) / 60), walking = seg(left, 0, 0.6);
  F.u = u;
  // walking, the staff goes ahead, stands while he passes it, and goes ahead again
  const ph = ((u + 190) / 112 % 1 + 1) % 1, plant = 0.66, sw = seg(ph, plant, 1);
  const foot = ph < plant ? 96 - 112 * ph : lerp(96 - 112 * plant, 96, eio(sw));
  const STEP = { x: foot, y: -15 * Math.sin(Math.PI * sw), a: Math.atan2(78 - foot, 178) * 57.3, l: 181 };
  // it is held out to all of them; and sinks, with each thing he is told
  const out = eio(seg(t, at(2) + 0.1, at(2) + 1.3));
  const sink = 0.22 * eio(seg(t, T.staff + 0.6, T.staff + 2.0)) + 0.25 * eio(seg(t, T.hears + 0.3, T.hears + 2.2)) + 0.53 * eio(seg(t, T.bow + 0.1, T.bow + 1.5));
  const calm = 1 - seg(t, T.bow, T.bow + 1.6);
  const P = mixPose(mixPose(STEP, PLEAD, out), FINAL, sink);
  P.a += 0.55 * Math.sin(t * 2.3) * out * calm;                        // his arm is old
  const a = P.a * Math.PI / 180, hx = P.x + P.l * Math.sin(a), hy = P.y - P.l * Math.cos(a);
  setT(el.querySelector('.staff'), 'translate(' + P.x.toFixed(2) + ' ' + P.y.toFixed(2) + ') rotate(' + P.a.toFixed(2) + ')');
  el.querySelector('.hand').setAttribute('d', arm(hx, hy));
  const fist = el.querySelector('.fist'); fist.setAttribute('cx', hx.toFixed(1)); fist.setAttribute('cy', hy.toFixed(1));
  const w = -0.34 * walking * (1 + 0.3 * Math.sin(t * 3)) - 0.10 * out * calm - 0.95 * bump(t, T.afraid + 0.75, T.afraid + 3.5);
  el.querySelector('.r0').setAttribute('d', ribbon(0, clamp(w, -1, 1), t)); el.querySelector('.r1').setAttribute('d', ribbon(1, clamp(w * 0.86, -1, 1), t));
  // his other hand opens: "only let me have my child back"
  const open = eio(seg(t, T.child + 0.1, T.child + 1.3)) * (1 - eio(seg(t, T.staff + 0.3, T.staff + 1.5)));
  const fx = lerp(26, 70, open), fy = lerp(-140, -146, open) + 1.5 * Math.sin(t * 1.9) * open;
  const free = el.querySelector('.free'); free.style.opacity = open > 0.02 ? 1 : 0;
  free.firstChild.setAttribute('d', arm(fx, fy, 60, 54)); setT(free.lastChild, 'translate(' + fx.toFixed(1) + ' ' + fy.toFixed(1) + ') rotate(' + lerp(60, -4, open).toFixed(1) + ')');
  const bow = 9 * walking * (1 - out) - 4 * out * (1 - seg(t, T.child, T.child + 1)) + 5 * open + 7 * eio(seg(t, T.hears + 0.2, T.hears + 1.8)) + (9 - 0) * eio(seg(t, T.bow + 0.1, T.bow + 1.5));
  setT(el.querySelector('.bow'), 'rotate(' + bow.toFixed(2) + ' 0 -176)');
  const g = Math.sin((u + 190) / 112 * 2 * Math.PI + 1.2);
  setT(el.querySelector('.fa'), 'translate(' + lerp(16, 6 + 27 * g, walking).toFixed(1) + ' ' + (-5 * walking * Math.max(0, Math.cos((u + 190) / 112 * 2 * Math.PI + 1.2))).toFixed(1) + ')');
  setT(el.querySelector('.fb'), 'translate(' + lerp(-6, 6 - 27 * g, walking).toFixed(1) + ' ' + (-5 * walking * Math.max(0, -Math.cos((u + 190) / 112 * 2 * Math.PI + 1.2))).toFixed(1) + ')');
  F.y = 704 - 3.5 * walking * Math.abs(Math.cos((u + 190) / 112 * 2 * Math.PI + 1.2));
  F.r = 2.5 * walking;
}

const speaks = (t, i) => clamp(Math.min((t - at(i) + 0.15) / 0.35, (at(i + 1) - t) / 0.5));
function name(el, lit) {                                              // a painted name brightens while its owner speaks
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = (6.5 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2);
  s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}

function anim(t, F, w) {
  const E = w.el, alive = 1 - seg(t, at(6), at(6) + 0.7);              // "The painted crowd goes still"
  const sway = (i) => 0.55 * Math.sin(t * 1.15 + i * 1.7) * alive;
  const lift = (i) => SHOUTS.reduce((s, a) => s + bump(t, a + (i * 0.37 % 1) * 0.09, a + 0.62 + (i * 0.37 % 1) * 0.09), 0);
  drawChryses(E.chr, F.chr, t);
  const u = chrU(t), aside = (h, c) => h + 122 * Math.tanh((h - c) / 62);
  WAY.forEach(([h], i) => {
    man(E['w' + i], F['w' + i], aside(h, u), aside(h, chrU(t - 0.04)), lift(i), sway(i));
    if (h > u) F['w' + i].sx *= -1;                                    // they look at him as he comes, and as he goes
  });
  const clear = (h, to, i, s) => lerp(h, to, eio(seg(s, T.no + 0.75 + 0.12 * (2 - i), T.no + 2.5 + 0.12 * (2 - i))));
  FRONT.forEach(([h, , to], i) => {
    const x = clear(h, to, i, t), was = clear(h, to, i, t - 0.04);
    man(E['f' + i], F['f' + i], x, was, lift(i + 4), sway(i + 5));
    if (x - was > 0.4) F['f' + i].sx = 1;
  });
  REAR.forEach(([h], i) => man(E['b' + i], F['b' + i], h, h, lift(i + 9), sway(i + 9)));
  F.mule.u = u - 292; F.cart.u = u - 512;
  const f = u * 0.052, amp = 0.55 * clamp((-190 - u) / 40);
  E.mule.querySelectorAll('.lg').forEach((g) => {
    const k = +g.dataset.k, ang = amp * 26 * Math.sin(f + [0, Math.PI, Math.PI * 0.55, Math.PI * 1.55][k]);
    setT(g, 'translate(' + g.dataset.x + ' -112) rotate(' + ang.toFixed(2) + ')');
  });
  F.mule.y = 704 - 2.5 * amp * Math.abs(Math.sin(f)); F.mule.r = 0.5 * Math.sin(t * 0.9) * (1 - amp) * alive;
  setT(E.cart.querySelector('.wheel'), 'translate(-8 -47) rotate(' + (u / 47 * 57.3).toFixed(1) + ')');
  F.cart.y = 704 - 1.2 * amp * Math.abs(Math.sin(u * 0.11));
  F.ic.u = u - 104; F.ic.op = seg(t, 5.3, 6.2); name(E.ic, speaks(t, 3));

  // Agamemnon: seated; he stands, comes down one step, and is the only thing that moves
  const up = eio(seg(t, T.no + 1.0, T.no + 1.5)), step = eio(seg(t, T.no + 1.7, T.no + 3.1));
  F.ags.op = 1 - seg(up, 0.5, 0.62); F.ags.u = AGA - 6 * up; F.ags.y = 704 - 8 * up;
  F.aga.op = seg(up, 0.38, 0.5); F.aga.sy = 1.1 * lerp(0.84, 1, eo(up)); F.aga.u = lerp(AGA - 50, AGA_UP, step);
  F.aga.y = 704 - 5 * Math.abs(Math.sin(step * Math.PI * 2));
  const strike = bump(t, T.aga - 0.55, T.aga - 0.05), point = eio(seg(t, T.go + 0.2, T.go + 0.9)) * (1 - 0.35 * eio(seg(t, T.bow - 0.5, T.bow + 0.6)));
  setT(E.aga.querySelector('.kst'), 'translate(0 ' + (-16 * strike).toFixed(2) + ') rotate(' + (57 * point).toFixed(2) + ' 55 -162)');
  F.ia.op = seg(t, T.no + 3.2, T.no + 3.9); name(E.ia, Math.max(speaks(t, 7), speaks(t, 9)));

  // the town: she is taken by the wrist, and given
  const p = seg(t, T.turn, T.back), go = 170 * p, trail = 14 * Math.sin(p * 21);
  F.tak.u = 1545 + go; F.gir.u = F.tak.u - 112; F.gir.r = -4 + 1.2 * Math.sin(p * 21 + 1);
  F.tak.y = 704 + 1.1 * V.stride(legs(E.tak), Math.cos(F.tak.u * 0.075)); F.gir.y = 704 - 2.5 * Math.abs(Math.sin(p * 21)); F.tak.r = 0.03 * trail;
  bend(w.find('gir-arm'), HELD);
  F.ig.u = F.gir.u - 82; F.ig.op = seg(t, T.turn + 1.4, T.turn + 2.0); name(E.ig, 0); name(E.ia2, 0);
  F.ia2.op = seg(t, T.back - 1.6, T.back - 1.0);
  FIRE.forEach(([, , s], i) => {
    const a = t * 8.5 + i * 2.1, k = 1.12 * s;
    F['fl' + i].sy = k * (1.25 + 0.22 * Math.sin(a) + 0.12 * Math.sin(2.3 * a)); F['fl' + i].sx = k * (1.1 - 0.12 * Math.sin(a + 1)) * (Math.sin(a * 0.37) > 0 ? 1 : -1); F['fl' + i].r = 5 * Math.sin(0.7 * a);
  });

  // the loom: up and down, and each time she is older
  const s = t < T.loom ? 0 : seg(t, T.loom, T.hears), years = eio(seg(t, T.loom + 0.7, T.hears - 0.3));
  const way = [[0, 0.16, -20, 105], [0.20, 0.48, 105, -125], [0.52, 0.80, -125, 95], [0.84, 1.08, 95, -40]];
  let x = -20, dir = 1, move = 0;
  way.forEach(([a, b, from, to]) => { if (s >= a && s > 0) { const q = eio(seg(s, a, b)); x = lerp(from, to, q); dir = Math.sign(to - from); move = Math.sin(Math.PI * q); } });
  const tired = 1 - 0.05 * years;
  F.old.u = LOOM + x; F.old.sx = 1.1 * dir; F.old.sy = 1.1 * tired; F.old.r = dir * (7.5 * years + (t < T.loom ? 3.5 * eio(seg(t, T.mine + 0.5, T.mine + 2.2)) : 0));
  F.old.y = 704 - 3 * move * Math.abs(Math.sin(x * 0.09));
  bend(w.find('old-arm'), t < T.loom ? mixPts(WEAVE, REST, eio(seg(t, T.mine + 0.3, T.mine + 1.7))) 
    : mixPts(REST, mixPts(WEAVE, REACH, 0.5 + 0.5 * Math.sin(t * 5.2)), eio(clamp((158 - Math.abs(x + 64 * dir - 20)) / 34))));   // (only while there is web before her)
  E.old.querySelector('.old').style.opacity = clamp(years * 1.15 - 0.1).toFixed(3);
  const web = lerp(46, 214, years);
  E.loom.querySelector('.webclip').setAttribute('height', web.toFixed(1)); setT(E.loom.querySelector('.webedge'), 'translate(0 ' + (-286 + web).toFixed(1) + ')');
  name(E.io, 0);
}

// ---------------------------------------------------------------- the vase turning, and the shots
function rotation(t) {
  if (t < T.turn) return chrU(t) + 190 - (t < 1 ? 560 * (1 - t) ** 2 : 0);
  if (t < T.back) return TOWN * eio(seg(t, T.turn, T.turn + 1.4)) + 70 * seg(t, T.turn + 1.4, T.back);
  if (t >= T.mine && t < T.hears) return LOOM;
  if (t >= T.take && t < T.afraid) return -640;                       // round to what he has brought
  return 0;
}
// [scale, u at the middle, y at the middle]: from one to the other while the shot lasts
const SHOTS = [
  [0, T.turn, [1.7, 0, 540], [1.84, 0, 548]],
  [T.turn, T.back, [1.84, 0, 548], [1.84, 0, 548]],
  [T.back, T.child, [1.95, -70, 540], [2.45, -118, 520]],
  [T.child, T.take, [3.35, -150, 478], [3.55, -145, 474]],
  [T.take, T.afraid, [2.75, -50, 580], [2.9, 40, 578]],
  [T.afraid, T.shout, [4.5, -78, 388], [4.8, -72, 386]],
  [T.shout, T.no, [1.72, 0, 540], [1.80, 0, 540]],
  [T.no, T.aga, [2.25, 300, 535], [2.45, 262, 525]],
  [T.aga, T.staff, [2.9, 240, 495], [3.1, 240, 490]],
  [T.staff, T.mine, [3.2, -130, 478], [3.3, -140, 480]],
  [T.mine, T.loom, [3.5, 0, 478], [3.8, 5, 470]],
  [T.loom, T.hears, [1.86, 0, 540], [2.75, 5, 512]],
  [T.hears, T.go, [3.7, -150, 462], [4.0, -152, 462]],
  [T.go, T.bow, [1.98, 28, 540], [1.98, 28, 540]],
];
function shot(t, rot) {
  if (t >= T.bow) {                                                   // "The camera pushes into his black shape"
    const p = eio(seg(t, T.bow + 0.5, T.end));
    return [lerp(2.4, 4.4, p), V.CX + V.R * Math.sin(-190 / V.R), lerp(520, 500, p)];
  }
  const [a, b, A, B] = SHOTS.find(([, e]) => t < e), p = seg(t, a, b), q = p * p * (3 - 2 * p), v = A.map((x, i) => lerp(x, B[i], q));
  return [v[0], V.CX + V.R * Math.sin(v[1] / V.R), v[2]];
}

kit.scene('s3', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, ID, PANEL);
    w.label.remove(); w.line.remove();
    w.ornU = [-1790, 800, 2110];
    w.figs.forEach((f) => { if (!PLAIN.has(f.k)) w.el[f.k].setAttribute('filter', 'url(#halo)'); });
  },
  render(t) {
    const w = this.w, rot = w.rot = rotation(t), F = {};
    w.figs.forEach((f) => { const s = f.s ?? 1.1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -s : s, sy: s, op: 1, r: 0 }; });
    anim(t, F, w);
    if (window.NO_CHR) F.chr.op = 0;                                  // the clay without him, under the crossing to 3D
    w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, g.op, g.r); });
    w.orn.forEach((el, i) => V.place(el, w.ornU[i] - rot, 704, 1.25, 1.25, 1));
    V.turn(w, rot);
    const [s, fx, fy] = shot(t, rot), st = w.band.style;
    st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * fx).toFixed(2) + 'px,' + (540 - s * fy).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
