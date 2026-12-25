// Episode 3, scene 6, "The horse let loose": the empty bed. One picture, not yet a scene; the user said yes to it on 2026-12-25. It waits for Episode 3.
// Il. 6.498-502: the women of the house mourn for Hector while he is alive. Homer has the mourning; the bed is ours [staging].
//
//   As the old vases show the laying out of the dead: a high bed inside the house, two cushions, the wife at the head of it, the other women
//   behind her and at the feet, hands on their heads. All of it is here, but he isn't.
//   The bed's cover is purple with flowers strewn over it, as the cloth that Andromache weaves (22.440).
//   t 0: her hand lies where his head would be   1: her hands go up too, last of all   2: as 0, from close by
const V = window.VASE, line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="fill:none;stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const RIM = 'stroke:var(--accent);stroke-width:2.6;paint-order:stroke;stroke-linejoin:round', INK = 'stroke:var(--ground);stroke-width:2;paint-order:stroke;stroke-linejoin:round';
const n1 = (x) => x.toFixed(2), dot = (x, y, r, c) => '<circle class="' + c + '" cx="' + n1(x) + '" cy="' + n1(y) + '" r="' + r + '"/>';
const flower = (x, y, r = 4.6) => dot(x, y, r * 0.36, 'white') + [0, 1, 2, 3, 4, 5].map((i) => dot(x + r * 0.78 * Math.cos(i * Math.PI / 3), y + r * 0.78 * Math.sin(i * Math.PI / 3), r * 0.27, 'white')).join('');

// ---------------------------------------------------------------- the open hall, as in scene 2 of Episode 1: columns, a beam, the ends of the logs; no walls
const W = 498;
const pillar = (x) => '<g transform="translate(' + x + ' 0)">' + fill('M-12 -10 L-9.4 -318 H9.4 L12 -10 Z', 'white', INK) + line('M-5.4 -12 L-4.4 -314 M0 -12 V-314 M5.4 -12 L4.4 -314', 1.1) + fill('M-17 -10 H17 V0 H-17 Z') + fill('M-10 -318 H10 L20 -332 H-20 Z', 'red', INK) + fill('M-22 -342 H22 V-332 H-22 Z') + '</g>';
const BEAM = () => { let s = line('M' + -(W + 40) + ' -345 H' + (W + 40), 5) + line('M' + -(W + 40) + ' -375 H' + (W + 40), 4); for (let i = 0, x; i <= 24; i++) x = (W + 20) * (i / 12 - 1), s += '<circle class="' + (i % 2 ? 'glaze' : 'red') + '" cx="' + n1(x) + '" cy="-360" r="10"/>' + '<circle cx="' + n1(x) + '" cy="-360" r="5" class="clay-line" stroke-width="1.3" style="fill:none"/>'; return s; };

// ---------------------------------------------------------------- the bed: high, on turned legs, his cushions on the right. x -176 to 176, its top at y -118
const leg = (x) => '<g transform="translate(' + x + ' 0)">' + fill('M-11 -112 H11 L9 -92 L12 -84 L7 -72 C13 -58 13 -38 6 -24 L10 -13 L8 0 H-8 L-10 -13 L-6 -24 C-13 -38 -13 -58 -7 -72 L-12 -84 L-9 -92 Z', 'glaze', RIM) + line('M-10 -92 H10 M-9 -82 H9 M-7 -24 H7 M-9 -13 H9', 1.4, 'clay-line') + dot(0, -48, 3.6, 'white') + '</g>';
const cushion = (x, y, w, h, c) => fill('M' + (x - w * 0.75) + ' ' + y + ' C' + (x - w - 8) + ' ' + y + ' ' + (x - w - 8) + ' ' + (y - h) + ' ' + (x - w * 0.72) + ' ' + (y - h) + ' C' + (x - w * 0.2) + ' ' + (y - h - 5) + ' ' + (x + w * 0.2) + ' ' + (y - h - 5) + ' ' + (x + w * 0.72) + ' ' + (y - h) + ' C' + (x + w + 8) + ' ' + (y - h) + ' ' + (x + w + 8) + ' ' + y + ' ' + (x + w * 0.75) + ' ' + y + ' Z', c, INK) +
  [-0.62, -0.5, 0.5, 0.62].map((k) => line('M' + n1(x + w * k) + ' ' + (y - 2) + ' q' + (k < 0 ? -3 : 3) + ' ' + n1(-h / 2) + ' 0 ' + n1(-h + 1), k % 1 === 0.5 || k === -0.5 ? 1.6 : 2.6, c === 'white' ? 'red-line' : 'white-line')).join('');
const bed = () => {
  let s = leg(-160) + leg(160) + fill('M-180 -108 H180 V-90 H-180 Z', 'glaze', RIM);
  s += fill('M166 -108 L170 -150 C170 -168 194 -168 192 -152 C191 -143 181 -144 182 -151 L184 -108 Z', 'glaze', RIM) + fill('M-168 -108 L-172 -130 C-173 -144 -192 -143 -190 -131 C-189 -124 -181 -125 -182 -131 L-184 -108 Z', 'glaze', RIM);      // (its ends roll outwards)
  s += fill('M-160 -125 C-100 -127 100 -127 158 -125 C168 -124 168 -107 158 -107 H-160 C-170 -107 -170 -124 -160 -125 Z', 'white', INK) + line('M80 -112 H156', 1.1);
  // the cover, drawn tight over the bed and hanging straight: nobody has slept in it
  s += fill('M-168 -124 C-100 -127 0 -127 66 -125 V-44 H-168 Z', 'red', INK) + line('M-168 -108 H66', 1.3) + line('M-168 -58 H66', 2.2, 'white-line') + line(Array.from({ length: 19 }, (_, i) => 'M' + (-164 + i * 12.4) + ' -47 l4.4 -7.6 l4.4 7.6').join(''), 1.3, 'white-line') + line(Array.from({ length: 40 }, (_, i) => 'M' + n1(-166 + i * 5.38) + ' -43 v7').join(''), 1.7, 'red-line');
  for (let r = 0; r < 2; r++) for (let i = 0; i < 9; i++) { const x = -152 + i * 23.6 + (r ? 11.8 : 0); if (x < 40) s += flower(x, -94 + r * 21, 5); }
  s += line('M-166 -116 H64', 1.3, 'white-line');
  s += fill('M46 -125.4 C56 -126 66 -126 74 -125 V-44 H46 Z', 'white', INK) + line('M52 -124 V-45 M68 -124 V-45', 1.8, 'red-line');            // (turned back, by the cushions)
  return s + '<g transform="translate(118 -126)">' + cushion(0, 0, 40, 25, 'white') + '</g><g transform="translate(125 -147) rotate(-9)">' + cushion(0, 0, 35, 25, 'red') + '</g>';
};
const stool = () => fill('M-46 -24 H46 V-15 H-46 Z', 'glaze', RIM) + fill('M-40 -15 h12 l-3 15 h-9 Z M40 -15 h-12 l3 15 h9 Z', 'glaze', RIM) + line('M-40 -19.6 H40', 1.8, 'white-line');
// the wool that they have put down: a basket, and the spindle beside it
const basket = () => fill('M-15 0 C-17 -22 -20 -40 -28 -56 H28 C20 -40 17 -22 15 0 Z', 'white', INK) + line('M-25 -48 H25 M-21.6 -37 H21.6 M-18 -14 H18', 1.4) + line('M-20 -36 l5 10 l5 -10 l5 10 l5 -10 l5 10 l5 -10 l5 10 l5 -10', 1.5, 'red-line') + [[-14, -60, 11], [2, -64, 13], [16, -59, 10]].map(([x, y, r]) => '<circle class="red" cx="' + x + '" cy="' + y + '" r="' + r + '" style="' + INK + '"/>' + line('M' + (x - r * 0.6) + ' ' + (y - 2) + ' q' + n1(r * 0.6) + ' -7 ' + n1(r * 1.2) + ' 0 M' + (x - r * 0.5) + ' ' + (y + 4) + ' q' + n1(r * 0.5) + ' -6 ' + r + ' 0', 1.1)).join('');

const P = window.PEOPLE, REST = { e: [44, -157], w: [69, -176], a: 10 };        // her far hand on his cushion
const FIGS = () => [
  { k: 'hall', u: 0, s: 1, svg: BEAM() + pillar(-W) + pillar(W) },
  { k: 'bskt', u: 418, s: 0.95, svg: basket() },
  { k: 'w3', u: -428, s: 1, svg: P.mourner('cloth') }, { k: 'w2', u: -332, s: 1, svg: P.weeper() }, { k: 'w1', u: -230, s: 1, svg: P.mourner('first') },
  { k: 'stl', u: -30, s: 1, svg: stool() }, { k: 'bed', u: 0, s: 1, svg: bed() },
  { k: 'an0', u: 218, s: 1, flip: true, svg: P.andromache({ rest: REST, tilt: 17 }) }, { k: 'an1', u: 218, s: 1, flip: true, svg: P.andromache() },
  { k: 'nur', u: 337, s: 1, flip: true, svg: P.nurse() },
  { k: 'ian', u: 214, y: 391, s: 0.92, svg: V.inscrW('АНДРОМАХЭ', true) },
];
const SHOTS = [[1.66, 0, 526], [1.66, 0, 526], [2.9, 190, 508], [2.9, -330, 508]];      // (3: the women at the foot, from close by)

kit.scene('bed', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 'bed', { cap: '', figs: FIGS });
    w.label.textContent = w.line.textContent = ''; w.ornU = [-90000, -90000];
    this.places = CAST.grounds(w.band, 'bed', [[-2600, 2600, 'troy']]);
  },
  render(t) {
    const w = this.w, n = Math.min(3, Math.floor(t + 1e-6)), [s, u, y] = SHOTS[n]; w.rot = u;
    w.figs.forEach((f) => { const z = f.s ?? 1; V.place(w.el[f.k], f.u - u, f.y ?? 704, f.flip ? -z : z, z, (f.k === 'an0' && n === 1) || (f.k === 'an1' && n !== 1) ? 0 : 1); });
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0));
    V.turn(w, u); this.places(u);
    const st = w.band.style; st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * 960).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s + ')';
  },
});
