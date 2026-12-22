// Episode 1, scene 7, "The hand", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js)
// and the people of iliad/ep1/cast.js, and timed by its narration (window.CUES, seconds).
//
// Two clocks. t is the film's, and Achilles and Athena live by it. ft is everyone else's: it stops while she is there. The
// king with his staff in the air, the men behind him and the bird over them hang where they were, and go pale like worn
// paint. When she is gone they go on, and nobody has seen anything.
//   u    0   the panel, as in scene 1
//   u 2600   her face from the front, as he sees it
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES;
const say = (i, j = 0) => CUES[i].sentences[j][0] + 0.4;               // (the voice is heard 0.4 s into its sentence)
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2);
const setT = (el, s) => el && el.setAttribute('transform', s);
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));

// ---------------------------------------------------------------- when things happen
const T = {
  chest: CUES[1].start - 0.1, them: say(1) + 3.35, down: say(1) + 5.55, hilt: say(1, 1) - 0.5, slide: say(1, 1) + 1.7,
  wide: CUES[2].start - 0.55, stop: CUES[2].start + 0.15, brush: CUES[2].start + 0.6, reach: CUES[2].start + 1.75, grab: CUES[2].start + 2.4,
  turn: CUES[3].start + 0.1, eyes: CUES[3].start + 0.75, alone: say(4, 1) - 0.3, why: CUES[6].start - 0.05, insult: say(6, 1) - 0.35,
  came: CUES[8].start - 0.2, leave: say(8, 1) - 0.45, call: say(8, 2) - 0.4, gifts: say(8, 3) - 0.35,
  god: CUES[10].start - 0.2, angry: CUES[10].end - 1.7, home: CUES[11].start + 0.1, click: CUES[11].start + 0.95, after: CUES[11].start + 1.6, end: CUES.at(-1).end,
};
const still = (t) => (t < T.stop ? t : t < T.click ? T.stop : t - T.click + T.stop);
const pale = (t) => eio(seg(t, T.stop + 0.1, T.stop + 0.7)) * (1 - seg(t, T.click, T.click + 0.12));

// ---------------------------------------------------------------- who stands where
const FACE = 2600, ACH = -110, ATH = -232, AGA = 235, S = 1.1;
const EM = ['star', 'dots', 'crescent'];                               // the army sits in its ring, as in scenes 1, 6 and 8 (iliad/ep1/boards.js)
const MEN = [...[-742, -662, -582, -502].map((u, i) => [u, EM[i % 3], false]), ...[470, 550, 630, 710].map((u, i) => [u, EM[i % 3], true])];
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
const toAch = (u, x) => (X(u) + x * S * Math.cos(u / V.R) - X(ACH)) / (S * Math.cos(ACH / V.R));        // a point of someone's drawing, in his

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const mirror = (s) => s + '<g transform="scale(-1 1)">' + s + '</g>';
const halo = (id) => '<defs><filter id="' + id + '" filterUnits="userSpaceOnUse" x="-460" y="-430" width="920" height="470" color-interpolation-filters="sRGB">' +
  '<feMorphology in="SourceAlpha" operator="dilate" radius="2.2" result="a"/><feFlood flood-color="#E3A73A"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';

// ---- two bones from a to b, the elbow to one side
function bones(a, b, l1, l2, side) {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 0.4), base = Math.atan2(dy, dx);
  const k = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * side;
  return [a[0] + l1 * Math.cos(base + k), a[1] + l1 * Math.sin(base + k)];
}
const limb = (a, e, b) => 'M' + n1(a[0]) + ' ' + n1(a[1]) + ' L' + n1(e[0]) + ' ' + n1(e[1]) + ' L' + n1(b[0]) + ' ' + n1(b[1]);

// ---- Achilles, and his sword with the silver nails, in its sheath behind his hip
const MOUTH = [-40, -141], DIR = [-0.285, -0.9585], ANG = -16.6;        // the mouth of the sheath, and the way the sword comes out of it
const achilles = () => {
  const body = CAST.achilles('s7-ach', { noGesture: true, arm: '' }).replace('<g class="hd">', '<g class="hd"><g class="hd2">')
    .replace(/(<g class="hd2">)([\s\S]*?)(<\/g>)/, '$1$2' + line('M12 -258 Q19 -258 27.5 -253.5', 2.4, 'clay-line brow') + line('M20 -236 Q24 -237 27 -235.5', 1.5, 'clay-line') + '</g>$3');
  const sword = '<g class="sw">' + fill('M-4.2 0 L4.2 0 L5 58 L0 88 L-5 58 Z', 'white', 'stroke:#17110E;stroke-width:1.5;stroke-linejoin:round') + line('M0 6 L0 74', 1.1) +
    line('M-13 0 L13 0', 6) + line('M0 0 L0 -19', 6.5) + '<circle class="glaze" cx="0" cy="-23" r="6"/><circle class="white" cx="0" cy="-23" r="2.2"/><circle class="white" cx="-9.5" cy="0" r="1.7"/><circle class="white" cx="9.5" cy="0" r="1.7"/></g>';
  const sheath = '<g transform="translate(' + MOUTH + ') rotate(' + ANG + ')">' + fill('M-7.5 0 L7.5 0 L6 80 Q0 90 -6 80 Z', 'red', 'stroke:#17110E;stroke-width:1.6') + fill('M-8.5 -1 H8.5 V8 H-8.5 Z', 'white', 'stroke:#17110E;stroke-width:1.4') +
    line('M-6.6 30 H6.6 M-6.3 36 H6.3', 1.6, 'white-line') + '<circle class="white" cx="0" cy="86" r="4.6" style="stroke:#17110E;stroke-width:1.4"/></g>';
  return body + sword + sheath + '<path class="arm swu" style="stroke:var(--accent);stroke-width:16.5"/><path class="arm swa"/><g class="fist"><path class="glaze" d="M-9 -7 Q-9 -10 -5 -10 L6 -10 Q10 -10 10 -6 L10 6 Q10 10 6 10 L-5 10 Q-9 10 -9 7 Z"/>' + line('M-1 -5 H9 M-1 0 H9.5 M-1 5 H9', 1.3, 'clay-line') + '</g>';
};
// ---- Athena. The brush that paints her is a mask: hairs that follow one S from her crest down to the hem.
const HAIRS = 19;
const athena = () => {
  const w = V.woman('s7-ath', { athena: true, spear: true }).replace(/<g class="s7-ath-arm">[\s\S]*<\/g>/, '').replace(/<path class="white-line" stroke-width="3" d="M-26 -144[^>]*\/>/, '');
  let scales = '';
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) { const x = -24 + c * 10 + (r % 2) * 5, y = -181 + r * 12; if (Math.hypot(x - 2, y + 166) > 12) scales += 'M' + (x - 4) + ' ' + y + ' q4 6 8 0 '; }
  const stroke = 'M-96 -338 C-40 -372 70 -350 66 -296 C62 -240 -78 -262 -80 -196 C-82 -140 74 -170 74 -104 C74 -40 -84 -96 -84 -30 C-84 6 0 4 92 0';
  let hairs = '';
  for (let i = 0; i < HAIRS; i++) { const o = i - (HAIRS - 1) / 2; hairs += '<path class="hr" pathLength="1" stroke-dasharray="1.02 2" stroke-width="' + n1(9 + 3 * hash(i)) + '" transform="translate(' + n1(o * 1.6) + ' ' + n1(o * 6.2) + ')" d="' + stroke + '"/>'; }
  return '<g class="wet" fill="none" stroke="#17110E" stroke-linecap="round" style="opacity:0">' + hairs.replaceAll('class="hr"', 'class="wt"').replaceAll('1.02 2', '0.075 3') + '</g><mask id="s7-paint" maskUnits="userSpaceOnUse" x="-140" y="-420" width="300" height="460"><g fill="none" stroke="#fff" stroke-linecap="round">' + hairs + '</g><rect class="dry" x="-140" y="-420" width="300" height="460" fill="#fff" style="opacity:0"/></mask>' +
    '<g class="painted" mask="url(#s7-paint)"><g class="sw2"><path class="white-line" stroke-width="10" style="stroke-linejoin:round;stroke-linecap:round" d="M-14 -176 L-34 -146 L-45 -178"/>' + w + line(scales, 1.3, 'clay-line') +
    '<circle class="white" cx="-45.5" cy="-181" r="7"/>' + line('M-51 -184 H-41 M-51 -180 H-41', 1.2) + [0, 1, 2, 3, 4].map(() => line('', 3, 'white-line snake')).join('') + '</g></g>';
};
// ---- her arm, drawn over him; and the lock of his hair that she has hold of
const hold = () => fill('', 'lock', 'fill:#F6DB8C;stroke:#17110E;stroke-width:2.2;stroke-linejoin:round') + line('', 1.3, 'glaze-line lock1') +
  '<path class="hu" style="fill:none;stroke:#17110E;stroke-width:13.5;stroke-linecap:round;stroke-linejoin:round"/><path class="ha white-line" stroke-width="10" style="stroke-linecap:round;stroke-linejoin:round"/>' + line('', 3.2, 'red-line brace') +
  '<g class="fst">' + fill('M-8 -8 Q-3 -12 3 -10 L9 -7 Q13 0 9 7 L2 10 Q-5 11 -9 6 Z', 'white', 'stroke:#17110E;stroke-width:1.5') + line('M0 -5.5 L10 -4 M0 -0.5 L11 0.5 M0 4.5 L9.5 5', 1.3) + fill('M-6 -8 Q0 -14 6 -9 Q3 -5 -3 -4 Z', 'white', 'stroke:#17110E;stroke-width:1.2') + '</g>' +
  '<g class="opn">' + fill('M-9 -5 Q-4 -9 2 -8 L20 -7 Q23 -5 20 -3.6 L10 -2.6 L23 -1 Q26 1 23 2.6 L10 2.4 L20 5.4 Q22 7.6 19 8.4 L3 7.6 Q-6 8 -9 5 Z', 'white', 'stroke:#17110E;stroke-width:1.3;stroke-linejoin:round') + fill('M-3 -7 Q3 -17 9 -17 Q11 -14 7 -8 Z', 'white', 'stroke:#17110E;stroke-width:1.2') + '</g>';

const sitter = (em) => V.bareable('x', em, { kneel: true, noSpear: true, noHelm: true })
  .replace('<g class="w-up">', '<g class="w-up" transform="translate(0 44)">').replace('<g class="w-legs">', '<g class="w-legs" style="opacity:0">').replace('class="w-kneel" style="opacity:0"', 'class="w-kneel"');
const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const king = () => V.king().replace(/^(<path[^>]*\/><circle[^>]*\/><circle[^>]*\/>)/, '<g class="kst">$1</g>');
const bird = () => fill('M-34 2 C-20 -9 -2 -12 14 -8 C20 -14 28 -15 34 -11 L48 -8 L34 -5 C28 4 8 9 -10 6 L-36 9 Z') + '<circle class="clay" cx="29" cy="-10" r="1.6"/>' + line('M-26 4 L-10 1 M14 -6 Q18 -2 16 3', 1.4, 'clay-line') +
  '<g class="wg">' + fill('M-12 -6 C-22 -30 -44 -48 -70 -52 C-60 -44 -58 -40 -60 -36 C-50 -34 -48 -30 -50 -26 C-40 -24 -38 -20 -38 -16 C-28 -10 -14 0 6 -2 Z') + line('M-54 -44 L-14 -12 M-46 -32 L-12 -9', 1.4, 'clay-line') + '</g>' +
  '<g class="wg">' + fill('M10 -8 C12 -34 0 -56 -16 -70 C-14 -60 -16 -56 -20 -54 C-14 -46 -14 -42 -18 -40 C-12 -30 -10 -20 -8 -6 Z', 'glaze', 'stroke:var(--accent);stroke-width:1.6') + '</g>';

// ---- her face, as he sees it: a helmet, and in its shadow two eyes
const FACEP = 'M-56 -262 C-61 -222 -52 -178 -27 -157 C-12 -146 12 -146 27 -157 C52 -178 61 -222 56 -262 Z';
const face = () => {
  let hatch = '', scales = '';
  for (let i = 0; i <= 16; i++) { const a = Math.PI * (0.06 + 0.88 * i / 16); hatch += 'M' + n1(-92 * Math.cos(a)) + ' ' + n1(-296 - 108 * Math.sin(a)) + ' L' + n1(-104 * Math.cos(a)) + ' ' + n1(-296 - 140 * Math.sin(a)) + ' '; }
  for (let r = 0; r < 6; r++) for (let c = -9; c <= 9; c++) { const x = c * 17 + (r % 2) * 8.5, y = -92 + r * 17; if (y > -122 + 0.0044 * x * x * 1.2 + Math.abs(x) * 0.12 && Math.hypot(x, y + 34) > 31) scales += 'M' + n1(x - 7) + ' ' + y + ' q7 11 14 0 '; }
  return fill('M-163 -420 L-157 -420 L-157 60 L-163 60 Z') + fill('M-160 -470 C-150 -450 -149 -432 -155 -414 L-165 -414 C-171 -432 -170 -450 -160 -470 Z') +
    fill('M-88 -272 C-138 -380 -70 -444 0 -444 C70 -444 138 -380 88 -272 L60 -272 L-60 -272 Z') + line('M-84 -300 C-108 -372 -54 -394 0 -394 C54 -394 108 -372 84 -300', 8, 'red-line') + line(hatch, 1.8, 'clay-line') +
    mirror(fill('M52 -250 C84 -210 84 -160 104 -118 C116 -92 116 -66 108 -40 L62 -58 C66 -110 52 -160 44 -190 Z') + line('M62 -218 C76 -180 74 -146 90 -104 C96 -86 96 -70 92 -54 M56 -196 C66 -160 64 -130 76 -96', 1.8, 'clay-line')) +
    fill('M-21 -164 L21 -164 L27 -104 L-27 -104 Z', 'white') + fill('M-150 -52 C-104 -112 -52 -128 0 -106 C52 -128 104 -112 150 -52 L176 60 H-176 Z') + line(scales, 1.7, 'clay-line') +
    '<circle class="white" cx="0" cy="-34" r="24"/><circle class="glaze-line" stroke-width="2" cx="0" cy="-34" r="19"/>' + line('M-11 -40 q4 -4 8 0 M3 -40 q4 -4 8 0 M-9 -26 Q0 -20 9 -26 M0 -36 v5 M-3 -25 v5 h6 v-5', 1.8) +
    Array.from({ length: 10 }, () => line('', 4.6, 'white-line fsn')).join('') +
    fill(FACEP, 'white') + line('M-8 -193 Q0 -187 8 -193 M-14 -172 Q0 -175 14 -172', 2.4) + line('M-7 -164 Q0 -161.5 7 -164', 1.4) + '<g class="night" style="opacity:0">' + fill('M-22 -166 L22 -166 L28 -100 Q0 -112 -28 -100 Z') + fill(FACEP) + '</g>' +
    fill('M-58 -270 H58 C61 -246 59 -226 51 -213 C34 -206 16 -210 8 -222 L4 -204 Q0 -199 -4 -204 L-8 -222 C-16 -210 -34 -206 -51 -213 C-59 -226 -61 -246 -58 -270 Z') +
    fill('M-76 -252 C-84 -318 -46 -354 0 -354 C46 -354 84 -318 76 -252 C44 -270 -44 -270 -76 -252 Z') + line('M-70 -274 C-40 -290 40 -290 70 -274', 6, 'red-line') + line('M-62 -290 C-36 -304 36 -304 62 -290 M0 -350 V-306 M-20 -308 C-34 -316 -34 -334 -18 -334 C-8 -334 -8 -322 -17 -321 M20 -308 C34 -316 34 -334 18 -334 C8 -334 8 -322 17 -321', 1.8, 'clay-line') +
    mirror(fill('M77 -256 C82 -208 72 -166 45 -138 C38 -156 44 -186 51 -214 C55 -232 56 -246 55 -260 Z') + line('M70 -246 C73 -208 65 -176 48 -153', 1.8, 'clay-line') + '<circle class="white" cx="64" cy="-222" r="3"/>') +
    '<g class="glo" style="filter:blur(7px)">' + mirror('<ellipse class="white" cx="28" cy="-235" rx="21" ry="12"/>') + '</g>' + [-1, 1].map((k) => '<g transform="translate(' + 28 * k + ' -235) rotate(' + 7 * k + ')"><path class="white eye"/></g>').join('');
};
// ---- what they will bring him one day: only scratched in the clay
const gift = () => '<g fill="none" stroke="#17110E" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">' +
  ['M-34 -92 C-34 -56 -18 -42 0 -42 C18 -42 34 -56 34 -92 Z', 'M-22 -48 L-31 0 M0 -42 L0 0 M22 -48 L31 0', 'M-33 -83 H33', 'M-28 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0 M10 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0', 'M-25 -28 H25', 'M-22 -72 l7 8 l7 -8 l7 8 l7 -8 l7 8 l7 -8'].map((d) => '<path class="dr" pathLength="1" stroke-dasharray="1 2" d="' + d + '"/>').join('') + '</g>';
const GIFTS = [[52, 702, 0.95, 0.5], [-15, 702, 0.95, 1.75], [119, 702, 0.95, 1.95]];       // u, y, size, when

const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: halo('s7-halo') },
    ...MEN.map(([u, em, flip], i) => ({ k: 'm' + i, u, flip, s: 0.98, svg: sitter(em) })), { k: 'thr', u: AGA + 30, flip: true, svg: throne() },
    { k: 'b0', u: 0, y: 330, s: 0.8, svg: bird() }, { k: 'b1', u: 0, y: 352, s: 0.8, svg: bird() },
    ...GIFTS.map(([u, y, s], i) => ({ k: 'g' + i, u, y, s, svg: gift() })),
    { k: 'aga', u: AGA, flip: true, svg: king() }, { k: 'ath', u: ATH, svg: athena() }, { k: 'ach', u: ACH, svg: achilles() }, { k: 'hold', u: ACH, svg: hold() },
    { k: 'i1', u: -338, y: 480, s: 1, svg: V.inscr('АФИНА') }, { k: 'i2', u: 8, y: 470, s: 1, svg: V.inscr('АХИЛЛЭС') }, { k: 'i3', u: 372, y: 424, s: 1, svg: V.inscr('АГАМЭМНОН') },
    { k: 'face', u: FACE, s: 0.84, svg: face() },
  ],
};
const HALOED = /^(m\d|thr|aga|ath|ach|b\d)$/;
const AMBIENT = [...MEN.map((_, i) => 'm' + i), 'b0', 'b1', 'thr', 'aga', 'i3'];
const CLAY = [227, 167, 58], PAINTS = [['--ground', [23, 17, 14]], ['--main', [154, 51, 36]], ['--second', [241, 230, 210]]];

// ---------------------------------------------------------------- how they move
const speaks = (t, i) => clamp(Math.min((t - CUES[i].start - 0.2) / 0.35, (CUES[i].end + 0.25 - t) / 0.5));
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const out = (t) => 74 * (0.03 + 0.10 * eio(seg(t, T.hilt + 0.5, T.hilt + 1.2)) + 0.42 * seg(t, T.slide, T.stop + 0.35) ** 1.25) * (1 - eio(seg(t, T.home, T.click)) ** 1.6);
const turned = (t) => (t < T.angry ? eio(seg(t, T.turn, T.turn + 0.34)) : 1 - eio(seg(t, T.angry, T.angry + 0.4)));

function sword(t, el) {                                                // gives where his fist is
  const d = out(t), hx = MOUTH[0] + DIR[0] * d, hy = MOUTH[1] + DIR[1] * d;
  const tremble = 0.5 * Math.sin(t * 31) * seg(t, T.hilt, T.slide) * (1 - seg(t, T.leave, T.leave + 1.2));
  setT(el.querySelector('.sw'), 'translate(' + n1(hx + tremble * 0.4) + ' ' + n1(hy) + ') rotate(' + ANG + ')');
  const f = [hx + 0.285 * -10 + tremble * 0.4, hy - 10], a = [-8, -212], l = lerp(43, 33, clamp(d / 40)), e = bones(a, f, l, l, 1);       // (as the fist comes up behind him the arm turns away from us)
  ['.swu', '.swa'].forEach((c) => el.querySelector(c).setAttribute('d', limb(a, e, f)));
  setT(el.querySelector('.fist'), 'translate(' + n1(f[0]) + ' ' + n1(f[1]) + ') rotate(' + (ANG + 4) + ')');
  return f;
}
function drawAchilles(t, el) {
  const hard = seg(t, T.chest, T.chest + 1) * (1 - 0.5 * seg(t, T.god, T.god + 2)), br = Math.sin(t * 2.7) * (0.5 + 0.8 * hard);     // the breath of someone who is holding it down
  setT(el.querySelector('.w-up'), 'translate(0 ' + n1(-0.7 * br) + ') translate(0 -140) scale(' + (1 + 0.010 * br).toFixed(4) + ' ' + (1 + 0.007 * br).toFixed(4) + ') translate(0 140)');
  const pull = eo(seg(t, T.grab + 0.02, T.grab + 0.2)) * (1 - 0.35 * eio(seg(t, T.grab + 0.3, T.grab + 0.9))) * (1 - eio(seg(t, T.turn - 0.1, T.turn + 0.2)));
  const p = turned(t), sx = Math.cos(Math.PI * p), side = Math.abs(sx) < 0.16 ? 0.16 * (sx < 0 ? -1 : 1) : sx;
  const nod = 5 * eio(seg(t, T.god + 1.5, T.god + 2.6)) * (1 - seg(t, T.angry, T.angry + 0.4)) + 4 * eio(seg(t, T.angry + 0.3, T.angry + 1)) * (1 - 0.6 * seg(t, T.after, T.after + 1.4));
  const a = (-25 * pull + nod) * (sx < 0 ? -1 : 1) + 0.5 * br;
  setT(el.querySelector('.hd'), 'rotate(' + n1(a) + ' 4 -222) translate(6.5 0) scale(' + side.toFixed(3) + ' 1) translate(-6.5 0)');
  return { pull, a: a * Math.PI / 180 };
}
// Her hand: from her side to his hair; from there, when he has turned, away; and down on the fist that holds the sword.
function drawHold(t, el, fist, head, lean) {
  const S0 = [toAch(ATH, 9) + lean, -181], from = [toAch(ATH, 30), -128];
  const spin = (x, y) => [4 + (x - 4) * Math.cos(head.a) - (y + 222) * Math.sin(head.a), -222 + (x - 4) * Math.sin(head.a) + (y + 222) * Math.cos(head.a)];
  const HAIR = [-31, -221], held = [HAIR[0] - 13 * head.pull, HAIR[1] - 1 * head.pull], away = [-64, -176], over = [fist[0] - 3, fist[1] - 3];
  const r = eio(seg(t, T.reach, T.grab - 0.05)), g = eio(seg(t, T.turn - 0.1, T.turn + 0.35)), l = eio(seg(t, T.leave + 0.35, T.leave + 1.1));
  const H = mix(mix(mix(from, held, r), away, g), over, l), closed = (t > T.grab - 0.03 && t < T.turn - 0.06) || t > T.leave + 1.05;
  const e = bones(S0, H, 47, 47, 1), d = limb(S0, e, H);
  el.querySelector('.hu').setAttribute('d', d); el.querySelector('.ha').setAttribute('d', d);
  const w = [lerp(e[0], H[0], 0.74), lerp(e[1], H[1], 0.74)], k = Math.atan2(H[1] - e[1], H[0] - e[0]);
  el.querySelector('.brace').setAttribute('d', 'M' + n1(w[0] - 5 * Math.sin(k)) + ' ' + n1(w[1] + 5 * Math.cos(k)) + ' L' + n1(w[0] + 5 * Math.sin(k)) + ' ' + n1(w[1] - 5 * Math.cos(k)));
  const ang = lerp(k * 57.3, l > 0.5 ? 14 : k * 57.3, l);
  [['.fst', closed], ['.opn', !closed]].forEach(([c, on]) => { const q = el.querySelector(c); q.style.opacity = on ? 1 : 0; setT(q, 'translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + n1(ang) + ')'); });
  // the lock: from the back of his head to her fist, tight, and its end hanging out of it
  const on = t > T.grab - 0.03 && t < T.turn - 0.06, A = spin(-15, -258), B = spin(-13, -232), L = el.querySelector('.lock'), L1 = el.querySelector('.lock1');
  L.style.opacity = L1.style.opacity = on ? 1 : 0;
  if (on) {
    const x = H[0], y = H[1], sag = 3 * (1 - head.pull);
    L.setAttribute('d', 'M' + n1(A[0]) + ' ' + n1(A[1]) + ' Q' + n1((A[0] + x) / 2 - 2) + ' ' + n1((A[1] + y) / 2 - 3 + sag) + ' ' + n1(x - 3) + ' ' + n1(y - 5) + ' C' + n1(x - 14) + ' ' + n1(y + 4) + ' ' + n1(x - 17) + ' ' + n1(y + 18) + ' ' + n1(x - 13) + ' ' + n1(y + 34) + ' C' + n1(x - 6) + ' ' + n1(y + 26) + ' ' + n1(x + 1) + ' ' + n1(y + 16) + ' ' + n1(x + 5) + ' ' + n1(y + 5) + ' Q' + n1((B[0] + x) / 2) + ' ' + n1((B[1] + y) / 2 + sag) + ' ' + n1(B[0]) + ' ' + n1(B[1]) + ' Z');
    L1.setAttribute('d', 'M' + n1(lerp(A[0], B[0], 0.35)) + ' ' + n1(lerp(A[1], B[1], 0.35)) + ' L' + n1(x) + ' ' + n1(y - 2) + ' M' + n1(lerp(A[0], B[0], 0.7)) + ' ' + n1(lerp(A[1], B[1], 0.7)) + ' L' + n1(x + 2) + ' ' + n1(y + 2) + ' M' + n1(x - 5) + ' ' + n1(y + 8) + ' Q' + n1(x - 11) + ' ' + n1(y + 18) + ' ' + n1(x - 11) + ' ' + n1(y + 28));
  }
}
const snakes = (els, t, at) => els.forEach((e, i) => {                 // the snakes on the edge of her aegis
  const [x, y, dx, dy, len] = at(i); let d = '';
  for (let k = 0; k <= 10; k++) { const s = k / 10, w = 0.17 * len * Math.sin(s * 7 - t * 4.2 + i * 1.7) * s ** 0.6; d += (k ? ' L' : 'M') + n1(x + dx * len * s - dy * w) + ' ' + n1(y + dy * len * s + dx * w); }
  e.setAttribute('d', d);
});

function anim(t, F, w) {
  const E = w.el, ft = still(t), gone = t >= T.click, here = t >= T.brush && !gone, p = pale(t);
  // those for whom it has stopped
  MEN.forEach((_, i) => { F['m' + i].r = 0.8 * Math.sin(ft * 1.3 + i * 1.9); });
  const beat = (T.stop - 0.17 - ft) / 2.3, q = 1 - (((beat % 1) + 1) % 1), up = q < 0.18 ? eo(q / 0.18) : q < 0.28 ? 1 - ((q - 0.18) / 0.10) ** 2 : 0;      // he beats the ground with his staff; it stops in the air
  setT(E.aga.querySelector('.kst'), 'translate(0 ' + n1(-20 * up) + ') rotate(' + n1(-3 * up) + ' 55 -162)');
  F.aga.r = -1.6 * up + 0.7 * Math.sin(ft * 1.7);
  [['b0', -330 + 175 * ft, 2.1], ['b1', 40 + 150 * (ft - T.stop), 0.9]].forEach(([k, u, ph]) => {
    F[k].u = u; F[k].op = Math.abs(u) < 900 ? 1 : 0; F[k].y += 7 * Math.sin(ft * 2.2 + ph); F[k].r = -4;
    const f = 0.18 + 0.82 * Math.cos((ft - T.stop) * 9.5 + (k === 'b1' ? 0.5 : 2));
    E[k].querySelectorAll('.wg').forEach((g, i) => setT(g, 'translate(0 -5) scale(1 ' + (i ? f * 0.95 : f).toFixed(3) + ') translate(0 5)'));
  });
  AMBIENT.forEach((k) => PAINTS.forEach(([v, c]) => E[k].style.setProperty(v, 'rgb(' + c.map((x, i) => Math.round(lerp(x, CLAY[i], 0.62 * p))).join(',') + ')')));      // (the paint pales, and does not let through what is behind it)
  // the two for whom it has not
  const fist = sword(t, E.ach), head = drawAchilles(t, E.ach), lean = 1.6 * speaks(t, 8) * Math.sin(t * 1.5) - 3 * head.pull;
  F.ath.op = here ? 1 : 0; F.hold.op = here && t >= T.reach - 0.1 ? 1 : 0;
  if (here) {
    const b = clamp((t - T.brush) / 0.95), dry = t > T.brush + 1.15;
    const along = (i) => clamp(b * (1.10 + 0.10 * hash(i, 4)) - 0.10 * hash(i, 5)) ** 1.15;
    E.ath.querySelectorAll('.hr').forEach((h, i) => { const s = along(i); h.style.strokeDashoffset = (1.02 * (1 - s)).toFixed(4); h.style.opacity = s > 0.002 ? 1 : 0; });
    E.ath.querySelectorAll('.wt').forEach((h, i) => { h.style.strokeDashoffset = (0.06 - along(i)).toFixed(4); });          // the brush itself, wet, ahead of what it leaves
    E.ath.querySelector('.wet').style.opacity = b > 0 && b < 1 ? (0.9 * (1 - seg(b, 0.9, 1))).toFixed(3) : 0;
    E.ath.querySelector('.dry').style.opacity = dry ? 1 : 0;
    setT(E.ath.querySelector('.sw2'), 'translate(' + n1(lean * 0.6) + ' 0)');
    snakes([...E.ath.querySelectorAll('.snake')], t, (i) => [-28 + i * 14.5, -143 + 4 * Math.sin(i / 4 * Math.PI), 0.06 * (i - 2), 1, 17]);
    drawHold(t, E.hold, fist, head, lean * 0.6);
  }
  const near = (...shots) => shots.some(([a, b]) => t >= a && t < b);             // a name that the edge of the picture would cut is left out of that shot
  F.i1.op = here && !near([T.insult, T.came], [T.leave, T.call], [T.god, T.click]) ? seg(t, T.brush + 1.0, T.brush + 1.5) : 0;
  F.i2.op = near([T.them, T.down], [T.hilt, T.wide], [T.leave, T.gifts], [T.home, T.after]) ? 0 : 1;
  F.i3.op = near([T.gifts, T.god]) ? 0 : 1;
  name(E.i1, speaks(t, 8)); name(E.i2, Math.max(speaks(t, 6), speaks(t, 10))); name(E.i3, 0);
  // her eyes
  F.face.op = t >= T.eyes && t < T.alone ? 1 : 0;
  if (F.face.op) {
    const o = eo(seg(t, T.eyes + 0.35, T.eyes + 0.75)), n = eio(seg(t, T.eyes + 0.55, T.eyes + 1.5)), el = E.face;
    el.querySelectorAll('.eye').forEach((e) => e.setAttribute('d', 'M-19 0 Q-2 ' + n1(-1.5 - 17 * o) + ' 19 -1 Q2 ' + n1(1.5 + 13 * o) + ' -19 0 Z'));
    el.querySelector('.night').style.opacity = n.toFixed(3); el.querySelector('.glo').style.opacity = (0.75 * n * (0.9 + 0.1 * Math.sin(t * 17))).toFixed(3);
    snakes([...el.querySelectorAll('.fsn')], t, (i) => { const x = (i < 5 ? -1 : 1) * (34 + 24 * (i % 5)), y = -118 + 0.0040 * x * x; return [x, y, x * 0.0046, -0.72, 26]; });
  }
  // the gifts
  GIFTS.forEach(([, , , a], i) => {
    const f = F['g' + i]; f.op = t > T.gifts + a && t < T.god ? 0.85 * (1 - seg(t, T.god - 0.9, T.god - 0.2)) : 0;
    if (f.op) E['g' + i].querySelectorAll('.dr').forEach((e, j) => { e.style.strokeDashoffset = (1 - eio(seg(t, T.gifts + a + 0.12 * j, T.gifts + a + 0.12 * j + 0.5))).toFixed(3); });
  });
}

// ---------------------------------------------------------------- the shots: [from, to, [scale, u, y] at the start, at the end]
const WIDE = [1.75, 0, 540];
const SHOTS = [
  [0, T.chest, WIDE, [1.80, 0, 540]],
  [T.chest, T.them, [3.7, -122, 500], [4.6, -96, 484]],
  [T.them, T.down, [2.5, 352, 514], [2.62, 348, 508]],
  [T.down, T.hilt, [4.6, -92, 436], [4.9, -92, 434]],
  [T.hilt, T.wide, [5.0, -150, 560], [5.4, -156, 546]],
  [T.wide, T.grab, [2.15, -84, 512], [2.3, -112, 505]],
  [T.grab, T.eyes, [4.0, -146, 446], [4.3, -146, 442]],
  [T.eyes, T.alone, [3.3, FACE, 498], [4.0, FACE, 503]],
  [T.alone, T.why, [1.42, 0, 520], [1.47, 0, 520]],                    // no one sees her but him: the whole camp, pale, and the two of them
  [T.why, T.insult, [3.2, -160, 474], [3.3, -158, 472]],
  [T.insult, T.came, [4.7, -112, 440], [4.95, -112, 438]],
  [T.came, T.leave, [3.7, -218, 452], [3.9, -214, 450]],
  [T.leave, T.call, [5.0, -164, 548], [5.3, -164, 546]],
  [T.call, T.gifts, [2.8, 306, 498], [2.95, 302, 492]],
  [T.gifts, T.god, [2.4, -8, 556], [2.6, -8, 570]],
  [T.god, T.home, [4.3, -140, 446], [4.6, -130, 442]],
  [T.home, T.after, [5.3, -160, 556], [5.4, -160, 556]],
  [T.after, 1e9, WIDE, [1.70, 0, 540]],
];

kit.scene('s7', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's7', PANEL);
    w.label.parentElement.remove(); w.ornU = [-900, 940];
    w.figs.forEach((f) => { if (HALOED.test(f.k)) w.el[f.k].setAttribute('filter', 'url(#s7-halo)'); });
  },
  render(t) {
    const w = this.w, F = {}, rot = w.rot = t >= T.eyes && t < T.alone ? FACE : 0;
    w.figs.forEach((f) => { const s = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -s : s, sy: s, op: 1, r: 0 }; });
    anim(t, F, w);
    w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
    w.orn.forEach((el, i) => V.place(el, w.ornU[i] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[i] - rot) > 1370 ? 0 : 1));
    V.turn(w, rot);
    const [a, b, A, Z] = SHOTS.find(([, e]) => t < e), p = seg(t, a, Math.min(b, T.end)), q = p * p * (3 - 2 * p), [s, u, y] = A.map((v, i) => lerp(v, Z[i], q)), st = w.band.style;
    st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
