// Episode 1, scene 14, "The ships", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js), the people
// of iliad/ep1 and their moving bodies (bodies.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 14).
//
//   All Greeks and their ships go to the right, Hector and the Trojans to the left. No foot slides: how far a man has gone gives his step.
//   What is only spoken of is scratched: the leaves, the milk pail with its flies, the ten mouths of the singer.
//   Each captain stands in the bow of his own ship, his sign on the sail; behind him sail as many small ships as the singer says.
//   The shields on the rail of the last ship become the shields of the marching line.
//   u 0 the army   PAIL the milk pail   SG the singer   FL(i) the ships   LINE the marching line   B the border   GATE the gate of Troy
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, END = NOW(CUES.at(-1).end);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b));
const mod = (x, n) => ((x % n) + n) % n;

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  step: 0.7, march: 3.92, leaves: 5.3, flies: 7.08, singer: 11.69, tongues: 14.54, heart: 17.0, sung: 18.32,
  from: [21.94, 26.43, 30.03, 33.28, 36.96, 40.67], name: [23.14, 27.12, 30.72, 34.0, 38.05, 41.65], many: [24.0, 28.08, 31.3, 35.0, 38.85, 42.5], said: [25.14, 28.68, 31.94, 35.58, 39.38, 43.13],
  rise: 43.45, line: 44.95, hector: 46.76, king: 48.6, light: 49.8, met: 51.5, end: CUES.at(-1).end,
};
NOW.all(T, []);                                                        // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who is where
const SPEED = 128, PAIL = 960, SG = 1660, FL = (i) => 2760 + 1180 * i, SHIP = 168, DRIFT = 20;
const FLEET = [['АГАМЭМНОН', 100, 'agamemnon'], ['МЭНЭЛАЙ', 60, 'menelaus'], ['НЭСТОР', 90, 'nestor'], ['ДИОМЭД', 80, 'diomedes'], ['ИХ АЯКС', 12, 'ajax'], ['ОДИССЭЙ', 12, 'odysseus']];
const LAST = FL(5) + SHIP, LINE = 92, FOOT = 120, APART = 165, B = LAST + 5 * LINE - 46 + APART + FOOT * (END - T.line), GATE = B + 790, HS = 104;      // (APART: how far from the border the two fronts stand at the end)
const walked = (t) => { const a = T.step, r = 0.9; return t < a ? 0 : t < a + r ? SPEED * (t - a) ** 2 / (2 * r) : SPEED * (t - a - r / 2); };
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round', GOLD = '#EBC27A', BRONZE = '#C58B36';

// ---------------------------------------------------------------- what is scratched
const LEAF = 'M-15 0 C-8 -10 6 -10 15 0 C6 9 -8 9 -15 0 M-21 1 L11 0 M-6 -5 L-1 0 M2 -6 L6 0 M-6 5 L-1 0 M2 6 L6 0';
const PAILS = fill('M-37 -80 L-29 0 H29 L37 -80 Z', 'clay', 'stroke:var(--ground);stroke-width:2.4;stroke-linejoin:round') + '<ellipse class="white" cx="0" cy="-80" rx="37" ry="9" style="stroke:var(--ground);stroke-width:2.2"/>' +
  line('M-35 -62 H35 M-34.4 -56 H34.4 M-31.4 -24 H31.4 M-31 -18 H31 M-18 -72 L-14.6 0 M0 -71 V0 M18 -72 L14.6 0', 1.5) + line('M-37 -80 C-34 -132 34 -132 37 -80', 2.6) + fill('M22 -74 C22 -60 27 -60 27 -73 Z', 'white', 'stroke:var(--ground);stroke-width:1.2');
const FLY = '<ellipse class="glaze" rx="3.6" ry="2.3" style="stroke:var(--accent);stroke-width:1.6;paint-order:stroke"/><path d="M-1 -1 C-7 -10 -1 -11 0.6 -2 M1 -1 C5 -10 9 -7 2.4 -1" style="fill:var(--second);stroke:var(--ground);stroke-width:.9"/>';
const MOUTH = '<path class="red" d="M17 -15 C20 -18 28 -18.4 31 -15.4 C30 -8 26 -4.4 21.6 -5 C18.4 -7 16.8 -11 17 -15 Z" style="stroke:var(--accent);stroke-width:1.3"/><path class="white" d="M19 -15.4 C22 -17 27 -17.2 29.6 -15.4 L28.6 -12.6 C26 -13.8 22 -13.6 19.6 -12.4 Z"/>';
const CROWN = (() => { const P = Array.from({ length: 401 }, (_, i) => { const a = (-200 + 220 * i / 400) * RAD; return [162 * Math.cos(a), 98 * Math.sin(a)]; }), D = [0]; P.slice(1).forEach((p, i) => D.push(D[i] + Math.hypot(p[0] - P[i][0], p[1] - P[i][1]))); return Array.from({ length: 10 }, (_, i) => P[D.findIndex((d) => d >= D[400] * i / 9 - 1e-6)]); })();       // where the ten heads are, at even distances
const HEART = fill('M0 15 C-15 3 -17 -9 -9.6 -13 C-4.6 -15.4 -1 -12 0 -7.6 C1 -12 4.6 -15.4 9.6 -13 C17 -9 15 3 0 15 Z', '', 'fill:' + BRONZE + ';' + INK) + line('M-11 -3 C-11.6 -8 -8.6 -11 -5 -10', 2, 'white-line') + line('M10.6 -6 C11 -1 6 6 1.6 10', 1.2);

// ---------------------------------------------------------------- the signs on the sails, about 80 high: Agamemnon's staff, Nestor's cup with the doves (11.632), the tower shield of Ajax; the others are shields of the army
const SIGN = [
  line('M0 36 V-20', 6, 'white-line') + '<circle class="white-line" stroke-width="4" cx="0" cy="-27" r="9"/><circle class="red" cx="0" cy="-27" r="4"/>' + [-6, 6, 18].map((y) => line('M-6 ' + y + ' H6', 3, 'white-line')).join('') + [-24, 24].map((x) => '<g transform="translate(' + x + ' 4)">' + Array.from({ length: 6 }, (_, i) => '<circle class="white" cx="' + n1(8 * Math.cos(i * 60 * RAD)) + '" cy="' + n1(8 * Math.sin(i * 60 * RAD)) + '" r="3"/>').join('') + '<circle class="red" r="3"/></g>').join(''),
  BODY.emblem(6),
  fill('M-22 -20 H22 C21 2 12 12 4 14 L5 24 L15 31 H-15 L-5 24 L-4 14 C-12 12 -21 2 -22 -20 Z', '', 'fill:' + GOLD) + '<g fill="none" style="stroke:' + GOLD + ';stroke-width:3.4;stroke-linecap:round"><path d="M-22 -16 C-38 -18 -36 4 -16 4 M22 -16 C38 -18 36 4 16 4"/></g>' + line('M-19 -11 H19 M-17 -5 H17', 1.6) + [-1, 1].map((k) => '<path class="white" transform="translate(' + 25 * k + ' -21) scale(' + -k + ' 1)" d="M-9 0 C-4 -8 4 -9 8 -5 L13 -4 L8 -1 C4 4 -4 3 -9 0 Z"/>').join(''),
  PEOPLE.harvestStar(),
  fill('M-21 -34 C-12 -39 12 -39 21 -34 V34 C12 39 -12 39 -21 34 Z', 'white') + fill('M-12 -26 C-4 -30 2 -22 -4 -16 C-12 -12 -17 -20 -12 -26 Z M6 6 C15 2 18 12 11 18 C3 21 0 11 6 6 Z M-14 14 C-8 11 -4 18 -8 24 C-14 26 -18 19 -14 14 Z M8 -22 C14 -24 17 -17 12 -13 C7 -12 4 -18 8 -22 Z', '', 'fill:#A8652A') + '<circle class="glaze" cx="0" cy="0" r="7"/><circle class="red" cx="0" cy="0" r="3.6"/>',
  BODY.emblem(4),
];
const CAPTAIN = FLEET.map(([, , who]) => CAST[who]());
const DRESS = [{ sail: 'r', band: 'wn' }, {}, { sail: 'w', band: 'rn' }, { band: 'wn' }, { sail: 'm', band: 'gn' }, { cheeks: true, sail: 'w', band: 'gn' }];       // no two ships alike; Odysseus' have red cheeks (2.637)
// how many small ships sail in each row, from the nearest to the farthest: the farther, the smaller and the closer together, as far as the eye goes
const ROWS = { 100: [6, 8, 10, 12, 14, 16, 17, 17], 90: [6, 8, 10, 11, 13, 14, 14, 14], 80: [6, 8, 10, 12, 14, 15, 15], 60: [6, 8, 10, 11, 12, 13], 12: [5, 7] };
const small = FLEET.map(([, n], i) => {
  const out = []; let y = 692;
  ROWS[n].forEach((c, row) => {
    const k = 1.5 * 0.865 ** row, gap = 40 * k, from = -296 - 16 * hash(row, i + 21) - (row % 2) * 0.5 * gap;
    for (let col = 0; col < c; col++) { const j = row * 40 + col; out.push({ x: from - gap * (col + 0.34 * (hash(j, i + 3) - 0.5)), y: y + 7 * k * (hash(j, i + 5) - 0.5), base: y, k, row, ph: hash(j, i) * 6, at: 0.86 * (col / c) + 0.1 * hash(j, i + 9) }); }
    y -= 21.5 * k;
  });
  return out.sort((a, b) => b.row - a.row || a.y - b.y);
});
const TINY = DRESS.map((d) => BODY.little({ sail: d.sail, band: d.band }));       // each fleet under the sails of its own leader

// ---------------------------------------------------------------- the army: a chariot, then twelve men and as many behind them, round and round the vase
const ROUND = 2 * Math.PI * 880 / 3, GAP = 600, STEP = (ROUND - GAP) / 12;
function army(rot, half, t) {                                      // gives [the rank behind, the rank before]
  const M = walked(t), back = [], front = [], a = Math.floor((rot - half - M) / ROUND) - 1, b = Math.ceil((rot + half - M) / ROUND) + 1, m = go(t, T.step, T.step + 0.8), seen = (u, w = 120) => Math.abs(u - rot) < half + w && u < SG + 720;
  for (let c = a; c <= b; c++) {
    const base = c * ROUND + M, car = base + 160;
    if (seen(car + 150, 420)) front.push(put(car, 704, 0.98, 0.98, rot, BODY.chariot({ d: M + c * 40, m, t, man: mod(c * 3 + 2, 8), c: c % 2 ? ['g', 'w'] : ['w', 'g'] })));
    for (let j = 0; j < 12; j++) {
      const u = base + GAP + 30 + j * STEP, i = mod(c * 12 + j, 24), s = CAST.tall(i), k = CAST.tall(i + 3) * 0.97;
      if (seen(u + STEP / 2) && j < 11) back.push(put(u + STEP * 0.5, 700, k, k, rot, BODY.soldier(i + 3, { d: M / k + 88 + 14 * hash(i, 4), m, t: t + i })));
      if (seen(u)) front.push(put(u, 704, s, s, rot, BODY.soldier(i, { d: M / s + 12 * hash(i, 2), m, t: t + i })));
    }
  }
  return [back.join(''), front.join('')];
}
const put = (u, y, sx, sy, rot, svg, r = 0, op = 1) => '<g transform="translate(' + n1(X(u, rot)) + ' ' + n1(V.cy(y, Math.cos(clamp((u - rot) / V.R, -1.5, 1.5)))) + ')' + (r ? ' rotate(' + n1(r) + ')' : '') + ' scale(' + (sx * Math.cos(clamp((u - rot) / V.R, -1.5, 1.5))).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + svg + '</g>';

// ---------------------------------------------------------------- the camera: [from, to, what it does (p: how far between them, already eased unless flat)] gives [turn of the vase, scale, u in the middle, y in the middle]
const at = FL, mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));
const track = (t) => 90 + 0.86 * walked(t);                             // with the army, a little slower than the men
const K = [], CUT = NOW(10.95), shot = (a, b, f) => K.push([NOW(a), NOW(b), f]);       // (shot: its times are typed, and go through the reading that is heard)
shot(0, 3.9, (p, t) => { const r = track(t) - 1500 * (1 - eo(clamp(t / 3.9))); const [s, y] = mix([Math.log(0.4), 420], [Math.log(1.78), 540], eio(clamp((t - 0.5) / 3.3))); return [r, Math.exp(s), r, y]; });
shot(3.9, 6.75, (p, t) => [track(t), lerp(1.78, 1.9, p), track(t), lerp(540, 536, p)]);
shot(6.75, 8.0, (p, t, a) => { const r = lerp(track(a) + 0.86 * SPEED * (t - a), PAIL, p); return [r, lerp(1.9, 3.0, p), r + 10 * p, lerp(536, 618, p)]; });
shot(8.0, 10.95, (p, t, a, b) => [PAIL, lerp(3.0, 3.24, seg(t, a, b)), PAIL + 10, lerp(618, 623, seg(t, a, b))]);
shot(10.95, 13.9, (p, t, a, b) => { const r = SG - 30 - 260 * (1 - eo(seg(t, a, a + 1.95))); return [r, lerp(2.34, 2.46, seg(t, a, b)), r + 14, 556]; });       // (a cut: the vase turns on to the singer, who stands alone)
shot(13.9, 15.3, (p) => [SG - 30, lerp(2.46, 3.0, p), lerp(SG - 16, SG + 14, p), lerp(556, 448, p)]);
shot(15.3, 16.75, (p, t, a, b) => [SG - 30, lerp(3.0, 3.1, seg(t, a, b)), SG + 14, 448]);
shot(16.75, 17.5, (p) => [SG - 30, lerp(3.1, 4.6, p), lerp(SG + 14, SG + 6, p), lerp(448, 492, p)]);
shot(17.5, 18.5, (p, t, a, b) => [SG - 30, lerp(4.6, 4.8, seg(t, a, b)), SG + 6, 492]);
shot(18.5, 21.2, (p) => { const r = lerp(SG - 30, at(0), p); return [r, lerp(4.8, 1.96, eo(p)), r + 36 * (1 - p), lerp(492, 528, eo(p))]; });
FLEET.forEach((_, i) => {
  const a = i ? T.said[i - 1] + 1.18 : NOW(21.2), b = i < 5 ? T.said[i] + 0.06 : T.rise;
  K.push([a, b, (p, t) => [at(i), lerp(1.96, 2.04, seg(t, a, b)), at(i), lerp(528, 526, seg(t, a, b))]]);
  if (i < 5) K.push([b, T.said[i] + 1.18, (p) => { const r = lerp(at(i), at(i + 1), p); return [r, 2.04 - 0.3 * Math.sin(Math.PI * p) - 0.08 * p, r, lerp(526, 528, p)]; }]);
});
K.push([T.rise, NOW(45.35), (p) => [at(5) + 150 * p, lerp(2.04, 1.72, p), lerp(at(5), at(5) + 150, p), lerp(526, 536, p)]]);
shot(45.35, 46.8, (p) => { const r = lerp(at(5) + 150, GATE - 40, p); return [r, lerp(1.72, 1.86, p), r, lerp(536, 530, p)]; });
shot(46.8, 48.5, (p, t, a, b) => [GATE - 40, lerp(1.86, 1.92, seg(t, a, b)), GATE - 40, 530]);
shot(48.5, 49.75, (p, t) => { const h = hecU(t) + 4; return [lerp(GATE - 40, h, p), lerp(1.92, 3.7, p), lerp(GATE - 40, h, p), lerp(530, 446, p)]; });
shot(49.75, 51.2, (p, t, a, b) => { const h = hecU(t) + 4; return [h, lerp(3.7, 3.95, seg(t, a, b)), h, 446]; });
shot(51.2, 52.7, (p, t) => { const h = hecU(t) + 4; return [lerp(h, B, p), lerp(3.95, 1.52, eo(p)), lerp(h, B, p), lerp(446, 536, eo(p))]; });
shot(52.7, 99, (p, t, a) => [B, lerp(1.52, 1.6, seg(t, a, END)), B, 536]);
function camera(t) { const [a, b, f] = K.findLast((k) => t >= k[0]); return f(eio(clamp((t - a) / (b - a))), t, a, b); }

const hecU = (t) => B + APART + HS * (END - t);
const greek = (k, t) => B - APART - FOOT * (END - t) - LINE * k;           // the k-th man of the line, k 0 is its first

const over = (k, u, y, w) => ({ k, u, y, s: 1.2, svg: V.inscrW(w, true), name: true });
const RAW = (k) => ({ k, u: 0, raw: true, svg: '' });
const DOOR = { w: 104, t: 95, h: 312 };                               // the gate of Troy: half its width below and above, its height
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, raw: true, svg: '<defs><clipPath id="s14-door"><path class="s14-doorway" d="M0 0"/></clipPath></defs>' },
    { k: 'pb', u: B, s: 1, svg: CAST.border() },
    RAW('leaves'), RAW('back'), RAW('front'), RAW('pail'),
    ...CAST.troy('s14-tw', GATE - 420, GATE + 900, { h: 236, z: 1.4, tower: [GATE - 215, GATE + 215, 374, 32] }),
    { k: 'arch', u: GATE, s: 1, svg: CAST.gate({ ...DOOR, z: 1.2, lintel: 28, shut: false }) },
    RAW('singer'), RAW('fleet'), RAW('ship'), RAW('sea'), RAW('line'), RAW('rise'), { k: 'out', u: 0, raw: true, svg: '<g class="s14-troj"></g>' },
    ...FLEET.map(([nm], i) => over('nm' + i, FL(i) + SHIP, 366, nm)), over('ih', GATE - 40, 352, 'ХЭКТОР'),
  ],
};
function name(el, lit) {
  const s = el.querySelector('text').style;
  s.paintOrder = 'stroke'; s.stroke = lit > 0.02 ? 'var(--lit,#F1E6D2)' : 'var(--accent)'; s.strokeWidth = (lit > 0.02 ? 3.4 * lit + 0.6 : 5).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}

kit.scene('s14', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's14', PANEL);
    w.label.textContent = w.line.textContent = ''; w.ornU = [-9000, -9000]; this.door = kit.stage.querySelector('.s14-doorway'); this.troj = kit.stage.querySelector('.s14-troj');
    this.places = CAST.grounds(w.band, 's14', [[B, B + 2600, 'troy']]);
  },
  render(t) {
    const w = this.w, [rot, s, u0, y0] = camera(t), half = Math.min(1380, 1180 / s + 260); w.rot = rot;
    const set = (k, svg) => { const e = w.el[k]; if (e.last !== svg) { e.innerHTML = svg; e.last = svg; } };
    const F = {}; w.figs.forEach((f) => { const z = f.s ?? 1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: z, sy: z, op: 1 }; });

    // ---- the army on the march, and what it is as many as
    const [back, front] = t < CUT ? army(rot, half, t) : ['', '']; set('back', back); set('front', front);
    let q = '';
    if (t > T.leaves - 0.5 && t < NOW(8.2)) for (let i = 0; i < 120; i++) {
      const a = T.leaves - 0.4 + 0.9 * hash(i, 1), o = between(t, a, NOW(7.3) + 0.8 * hash(i, 2), 0.4); if (o <= 0) continue;
      const z = 0.75 + 0.6 * hash(i, 3), u = rot + mod(hash(i, 4) * 1500 + (190 + 90 * hash(i, 5)) * (t - a), 1500) - 750, y = 316 + 300 * hash(i, 6) ** 1.5 + 16 * Math.sin(t * 2.4 + i) + 14 * (t - a);
      q += put(u, y, z, z * (0.45 + 0.55 * Math.abs(Math.cos(t * 2.1 + i))), rot, line(LEAF, 1.8), 40 * Math.sin(t * 1.7 + i * 2) + 25, o);
    }
    set('leaves', q); q = '';
    if (t > NOW(6.3) && t < CUT) {
      [[0, 1.08], [-118, 0.86], [112, 0.92]].forEach(([x, z], i) => { q += put(PAIL + x, 712, z, z, rot, PAILS, 0, go(t, NOW(6.35) + 0.18 * i, NOW(6.75) + 0.18 * i)); });
      for (let i = 0; i < 46; i++) { const a = T.flies - 0.5 + 1.1 * hash(i, 1), v = 1.9 + 2.2 * hash(i, 2), r = 26 + 150 * hash(i, 3), k = t * v + i * 2.4, x = r * Math.cos(k) + 9 * Math.sin(t * 9 + i), y = 604 - 40 * hash(i, 4) + 0.24 * r * Math.sin(k * 1.27) + 5 * Math.sin(t * 13 + i * 3); q += put(PAIL + x, y, 1.3 * (Math.sin(k) > 0 ? -1 : 1), 1.3, rot, FLY, 20 * Math.sin(k * 1.3), go(t, a, a + 0.25)); }
    }
    set('pail', q); q = '';

    // ---- the singer: ten mouths, ten tongues, a heart of bronze
    if (t >= CUT && t < NOW(21)) {
      const mouth = (k) => clamp(0.6 + 0.6 * Math.sin(t * 9 + k * 1.9)), talk = t > T.singer - 0.1 && t < T.sung, heart = between(t, T.heart - 0.1, NOW(19.4), 0.35), beat = 1 + 0.12 * Math.max(0, Math.sin((t - T.heart) * 7.2)) ** 3;
      const says = (k) => (mouth(k) > 0.12 ? '<g transform="translate(0 -15) scale(1 ' + mouth(k).toFixed(2) + ') translate(0 15)">' + MOUTH + '</g>' : ''), own = talk ? says(0) : '';
      if (t > T.tongues - 0.2 && t < NOW(17.7)) for (let i = 0; i < 10; i++) {
        const o = go(t, T.tongues - 0.05 + 0.17 * i, T.tongues + 0.2 + 0.17 * i) * (1 - go(t, NOW(16.75), NOW(17.4))), [x, y] = CROWN[i], r = lerp(0.6, 1, o); if (o <= 0) continue;
        q += put(SG + 2 + x * r, 474 + y * r, 0.5, 0.5, rot, BODY.scratched(7) + says(i + 1), 0, o);
      }
      if (t < NOW(15.4)) {                                                // the army of his song walks past behind him, as small as it is in a song
        const z = 0.3, M = 40 * (t - CUT), gone = 1 - go(t, NOW(14.5), NOW(15.3)); let few = '';
        for (let k = Math.floor((-470 - M) / 31); k <= Math.ceil((470 - M) / 31); k++) few += put(SG - 30 + 31 * k + M, 704, z, z, rot, BODY.soldier(mod(k * 5, 24), { d: (M + 31 * k) / z + 20 * hash(k, 8), t: t + k }));
        q = '<g opacity="' + n1(gone) + '">' + few + '</g>' + q;
      }
      q = put(SG, 704, 1.02, 1.02, rot, BODY.singer({ t, nod: -5 + 2.5 * Math.sin(t * 1.9), over: own })) + q;
      if (heart > 0) { let rays = ''; for (let i = 0; i < 12; i++) { const a = i * 30 * RAD, r = 19.5 + 1.5 * Math.sin(t * 7.2 + i), l = r + (i % 2 ? 4 : 7); rays += 'M' + n1(r * Math.cos(a)) + ' ' + n1(r * Math.sin(a)) + ' L' + n1(l * Math.cos(a)) + ' ' + n1(l * Math.sin(a)) + ' '; } q += put(SG + 6, 704 - 186 * 1.02, heart * beat, heart * beat, rot, '<g style="fill:none;stroke:' + GOLD + ';stroke-width:2.4;stroke-linecap:round"><path d="' + rays + '"/></g>' + HEART); }
    }
    set('singer', q); q = '';

    // ---- the ships
    const ends = 1 - go(t, T.rise + 0.45, T.rise + 1.05), water = t > NOW(18.4) && ends > 0; let fleet = '', far = '';
    if (water) {
      FLEET.forEach(([, n], i) => {
        const u = FL(i) + DRIFT * (t - T.name[i]); if (Math.abs(u - rot) > half + 520) return;
        const hit = t > T.name[i] ? Math.exp(-(t - T.name[i]) * 4) : 0, bob = 4 * Math.sin(t * 1.9 + i) - 9 * hit * Math.sin((t - T.name[i]) * 9), r = 1.2 * Math.sin(t * 1.6 + i) + 1.6 * hit * Math.sin((t - T.name[i]) * 9);
        const here = small[i], rows = Math.max(...here.map((h) => h.row)) + 1, full = n > 12 ? 1.05 : 0.55, x0 = lerp(-270, here.reduce((m, h) => Math.min(m, h.x), 0) - 26, seg(t, T.many[i], T.many[i] + full));
        for (let k = rows - 1; k >= 0; k--) {
          const base = here.find((h) => h.row === k).base, o = go(t, T.many[i] - 0.15, T.many[i] + 0.3) * ends; if (o <= 0) break;
          const left = Math.max(x0, here.reduce((m, h) => (h.row === k ? Math.min(m, h.x) : m), 0) - 16 * here.find((h) => h.row === k).k);
          let d = ''; for (let x = left; x <= -262; x += 7) d += (d ? 'L' : 'M') + n1(X(u + SHIP + x + 50, rot)) + ' ' + n1(base + 3 + 1.5 * Math.sin(x * 0.42 + t * 3 + k * 2)); fleet += '<path class="glaze-line" stroke-width="1.1" opacity="' + (0.6 * o).toFixed(2) + '" d="' + d + '"/>';
          here.filter((h) => h.row === k).forEach((h) => { const p = seg(t, T.many[i] - 0.1 + full * h.at, T.many[i] + 0.12 + full * h.at); if (p > 0) fleet += put(u + SHIP + h.x + 50, h.y + 1.6 * Math.sin(t * 2.2 + h.ph) - 9 * (1 - eo(p)), h.k * 0.96, h.k * 0.96, rot, TINY[i], 3 * Math.sin(t * 1.8 + h.ph), p * ends); });
        }
        const pop = 1 + 0.16 * hit;
        q += put(u + SHIP, 646 + bob, -1, 1, rot, BODY.ship({ t, i, ...DRESS[i], emblem: '<g transform="scale(' + pop.toFixed(3) + ')">' + SIGN[i] + '</g>', captain: CAPTAIN[i], rail: t > T.rise && i === 5 ? [] : Array.from({ length: 10 }, (_, k) => k + i) }), -r, ends);
      });
      for (const [u, o] of [[FL(0) - 560, 0.2], [FL(1) - 600, 1.3], [FL(2) - 590, 0.8], [FL(4) - 420, 0.1], [FL(5) - 400, 1.2]]) { const p = mod(t + o, 2.3) / 2.3, h = Math.sin(Math.PI * p); if (h > 0.06 && Math.abs(u - rot) < half + 200) far += put(u + 190 * p, 716 - 118 * h, -0.8, 0.8, rot, BODY.dolphin(), Math.atan2(-118 * Math.PI * Math.cos(Math.PI * p), 190) / RAD, ends); }
      for (const [y, o, wd] of [[684, 0, 4.6], [698, 27, 3.6]]) { const d = V.sea(34 * t + o, y, rot, Math.max(SG + 96, rot - half - 60), Math.min(FL(5) + 900, rot + half + 60)); far += '<path class="clay-line" stroke-width="' + (wd + 4.4) + '" opacity="' + n1(ends) + '" d="' + d + '"/><path class="sea" style="stroke-width:' + wd + '" opacity="' + n1(ends) + '" d="' + d + '"/>'; }
    }
    set('fleet', fleet); set('ship', q); set('sea', far); q = '';

    // ---- the shields leave the rail and are carried by men
    if (t > T.rise && t < T.line + 0.02) {
      const u = FL(5) + SHIP + DRIFT * (t - T.name[5]);
      for (let k = 9; k >= 0; k--) {
        const p = go(t, T.rise + 0.05 * k, T.rise + 0.85 + 0.05 * k), i = k + 5, e = FL(5) + SHIP + 120 - 26 * k, z = CAST.tall(i), x = lerp(e + DRIFT * (t - T.name[5]), greek(k, t) + 32 * z, p), y = lerp(637, 704 - 176 * z, p) - 70 * Math.sin(Math.PI * p);
        q += put(x, y, lerp(0.215, z, p) * (p < 0.02 ? -1 : 1), lerp(0.215, z, p), rot, BODY.disc(i));
      }
    }
    set('rise', q); q = '';
    if (t > T.rise + 0.9) for (let k = 13; k >= 0; k--) {
      const u = greek(k, t), i = k + 5, z = CAST.tall(i); if (Math.abs(u - rot) > half + 120) continue;
      q += put(u, 704, z, z, rot, BODY.soldier(i, { d: (u + 20000) / z + 14 * hash(k, 3), t: t + k, shield: !(k < 10 && t < T.line) }), 0, k < 10 ? go(t, T.rise + 0.9, T.line - 0.05) : go(t, T.line - 0.3, T.line + 0.2));
    }
    set('line', q); q = '';

    // ---- out of Troy
    const open = go(t, NOW(46.1), NOW(47.2)); [['.lf-a', -DOOR.w], ['.lf-b', DOOR.w]].forEach(([c, x]) => w.el.arch.querySelector(c).setAttribute('transform', 'translate(' + x + ' 0) scale(' + lerp(1, 0.2, open).toFixed(3) + ' 1) translate(' + -x + ' 0)'));
    if (t > NOW(46.4)) {
      // the right side of the gate is before them and hides them, the left side is behind them: so they come out of the wall. They pass under the stone
      // with their spears lowered and their heads bent, and raise both when they are outside (up: how far each has). Until the leaves are open, only what stands between them is seen
      const gap = DOOR.w * lerp(0, 0.8, open), left = lerp(gap, 1300, seg(t, NOW(47.15), NOW(47.9)) ** 3), under = left < 2 * DOOR.w ? 704 - DOOR.h : 0, right = [Math.min(DOOR.t, open < 1 ? gap : DOOR.w), Math.min(DOOR.w, open < 1 ? gap : DOOR.w)];
      this.door.setAttribute('d', 'M' + n1(X(GATE - left, rot)) + ' 1200 V' + under + ' H' + n1(X(GATE, rot)) + ' V' + (704 - DOOR.h) + ' H' + n1(X(GATE + right[0], rot)) + ' L' + n1(X(GATE + right[1], rot)) + ' 704 V1200 Z');
      const up = (u) => go(GATE - u, 14, 142);
      for (let k = 7; k >= 0; k--) {
        const u = hecU(t) + 118 + 96 * k, i = [0, 3, 1, 2, 5, 4, 7, 6][k], z = 0.95 * CAST.tall(i); if (u > GATE + 230) continue;
        const p = up(u); q += put(u, 704, -z, z, rot, BODY.trojan(i, { d: (30000 - u) / z + 16 * hash(k, 7), t: t + k, ...(p < 1 ? { lean: lerp(7, 1, p), spear: [lerp(-47, -83, p), 168, 128] } : {}) }));
      }
      const g = seg(t, T.light - 0.05, T.light + 1.15), glow = Math.sin(Math.PI * g), ray = (n, a, b) => { let d = ''; for (let i = 0; i < n; i++) { const x = (i * 360 / n + 14 * g - 7) * RAD, l = i % 2 ? b * 0.42 : i % 4 ? b : b * 0.76; d += 'M' + n1(a * Math.cos(x)) + ' ' + n1(a * Math.sin(x)) + ' L' + n1(l * Math.cos(x)) + ' ' + n1(l * Math.sin(x)) + ' '; } return d; };
      const shine = glow > 0.01 ? '<path d="M-17 -38 C-8 -50 12 -51 27 -43" pathLength="1" stroke-dasharray=".34 2" stroke-dashoffset="' + n1(0.34 - 1.34 * g) + '" style="fill:none;stroke:#FFFAF0;stroke-width:4.4;stroke-linecap:round"/><g transform="translate(6 -51) scale(' + n1(glow) + ')"><path d="' + ray(8, 5, 34) + '" style="fill:none;stroke:#FFFAF0;stroke-width:1.7;stroke-linecap:round"/><path d="M0 -20 L3.4 -3.4 L15 0 L3.4 3.4 L0 20 L-3.4 3.4 L-15 0 L-3.4 -3.4 Z" style="fill:#FFFAF0"/></g>' : '';
      // Hector is taller than the gate: under it he is drawn a little smaller, and he comes to his full height outside (walked: how far his feet have gone at that size, so that they don't slide)
      const u = hecU(t), p = up(u), tallH = (x) => lerp(0.965, 1.06, up(x)), out = GATE - 142; let walked = (30000 - Math.min(u, out)) / 1.06; if (u > out) for (let i = 0; i < 24; i++) walked -= (u - out) / 24 / tallH(out + (u - out) * (i + 0.5) / 24);
      q += put(u, 704, -tallH(u), tallH(u), rot, BODY.hector({ d: walked, t, over: shine, ...(p < 1 ? { lean: lerp(24, 2, p), head: lerp(14, -2, p), spear: [lerp(-32, -80, p), 172, 136] } : {}) }));
      q = '<g clip-path="url(#s14-door)">' + q + '</g>';
    }
    if (this.last !== q) { this.troj.innerHTML = q; this.last = q; }
    const past = NOW(48.45); F.ih.u = hecU(past + 0.12 * Math.log(1 + Math.exp((t - past) / 0.12))) - 264;      // (his name stands beside the tower until he is past it, and then goes with him)
    F.ih.op = go(t, NOW(47.6), NOW(48.1)) * (1 - go(t, NOW(49.0), NOW(49.4))); name(w.el.ih, between(t, NOW(47.6), NOW(49.4)));

    FLEET.forEach((_, i) => { F['nm' + i].u += DRIFT * (t - T.name[i]); F['nm' + i].op = i === 5 ? ends : 1; name(w.el['nm' + i], go(t, T.name[i] - 0.1, T.name[i] + 0.12) * (1 - go(t, T.said[i], T.said[i] + 0.4))); });
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op); });
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0));
    V.turn(w, rot); this.places(rot);
    // the ground hums under the two armies
    const hum = 0.9 * go(t, T.met, T.end), sh = hum / s ** 0.5, st = w.band.style, u = u0 + sh * Math.sin(t * 61), y = y0 + sh * Math.sin(t * 73 + 1);
    st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
