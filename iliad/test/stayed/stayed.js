// Episode 1, scene 15, "The one who stayed", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js), the
// people of iliad/ep1 and their moving bodies (bodies.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 15).
//
//   It opens on the last picture of scene 14 (the same men in the same step) and turns away to the left before the two armies meet.
//   Il. 2.685-694, 2.771-779: fifty ships; the men throw the discus on the shore; the horses stand each beside its chariot and eat clover;
//   the chariots are covered; Achilles lies there. The shields that left the rail in scene 14 still hang on it here.
//   All lies to the left of the border B of scene 14:   HO the horses   SH the ships   DI the discus   AC Achilles, where the vase stops
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, END = CUES.at(-1).end;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b));

// ---------------------------------------------------------------- when things happen
const T = { snort: 6.15, first: 10.95, second: 14.15, myrmidons: 12.55, said: 15.9, stop: 18.2, achilles: 18.62 };
NOW.all(T, []);                                                        // (in the reading that is heard: iliad/ep1/when.js. What is typed before 7.6 s comes before the first word, and no reading moves it; the waves go their own way)
T.fly = 1.05;                                                          // (how long the discus is in the air)

// ---------------------------------------------------------------- as scene 14 left them (ships.js: LINE, FOOT, APART, HS and B)
const T14 = window.T14 ?? 54.45, LINE = 92, FOOT = 120, APART = 165, HS = 104, B = 2760 + 1180 * 5 + 168 + 5 * LINE - 46 + APART + FOOT * 9.5;       // (T14: when it ends, and 9.5 s before that its line had formed)
const greek = (k, t) => B - APART + FOOT * t - LINE * k, hecU = (t) => B + APART - HS * t;
const HO = B - 3050, SH = B - 4860, DI = B - 6400, AC = B - 8400;       // (the 3D vase shows about a tenth more at the sides than the flat picture)

const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
const put = (u, y, sx, sy, rot, svg, r = 0, op = 1) => '<g transform="translate(' + n1(X(u, rot)) + ' ' + n1(V.cy(y, Math.cos(clamp((u - rot) / V.R, -1.5, 1.5)))) + ')' + (r ? ' rotate(' + n1(r) + ')' : '') + ' scale(' + (sx * Math.cos(clamp((u - rot) / V.R, -1.5, 1.5))).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + svg + '</g>';

// ---------------------------------------------------------------- the camera: [when, turn of the vase, how fast it turns there, scale, y in the middle]; it never jumps
const K = [
  [0, B, 0, 1.6, 536], [1.0, B - 760, -1050, 1.6, 536], [2.1, B - 1470, -210, 1.78, 532], [3.1, B - 1690, -240, 1.86, 530],
  [4.9, HO + 40, -70, 1.92, 552], [7.2, HO - 110, -60, 1.98, 556], [NOW(8.6), SH + 30, -34, 1.86, 536], [NOW(10.85), SH - 40, -34, 1.92, 536],
  [NOW(12.3), DI + 20, -16, 1.84, 528], [NOW(15.75), DI - 30, -16, 1.9, 526], [T.stop, AC - 66, 0, 2.18, 566], [NOW(28.5), AC - 66, 0, 2.46, 584], [NOW(99), AC - 66, 0, 2.46, 584],
];
function camera(t) {
  const i = Math.max(0, K.findLastIndex((k) => t >= k[0])), a = K[i], b = K[i + 1], d = b[0] - a[0], p = clamp((t - a[0]) / d), q = p * p * (3 - 2 * p);
  return [a[1] * (2 * p ** 3 - 3 * p * p + 1) + a[2] * d * (p ** 3 - 2 * p * p + p) + b[1] * (3 * p * p - 2 * p ** 3) + b[2] * d * (p ** 3 - p * p), Math.exp(lerp(Math.log(a[3]), Math.log(b[3]), q)), lerp(a[4], b[4], q)];
}

// ---------------------------------------------------------------- the throw: poses, and the time of each before (-) and after he lets go
const POSES = [
  [-2.3, 0, -131, 28, 0, 0, -30, 0, 0, 1, 0, 14, 30, 26, 60], [-1.55, -4, -130, 30, 0, 0, -30, 0, 0, -5, -8, 80, 38, 84, 30], [-1.25, -5, -129, 30, 0, 0, -31, 0, 0, -5, -8, 78, 36, 80, 30],
  [-0.62, -14, -110, 32, 0, 0, -36, 0, 0, 30, 14, -98, -6, 34, 20], [-0.48, -13, -109, 32, 0, 0, -36, 2, 0, 31, 13, -100, -6, 32, 20], [-0.18, 8, -114, 32, 0, 0, -38, 26, 0, 20, 4, -26, 6, -14, 20],
  [0, 22, -126, 32, 0, 0, -36, 40, 0, 2, -12, 92, 4, -42, 20], [0.28, 34, -124, 34, 0, 0, -16, 36, 9, 12, -8, 144, 16, -50, 30], [0.62, 36, -127, 34, 0, 0, 6, 14, 5, 7, -8, 96, 24, -26, 30],
  [1.0, 32, -130, 34, 0, 0, 8, 0, 0, 1, -8, 34, 24, 40, 70], [1.6, 26, -131, 34, 0, 0, 4, 0, 0, 0, -6, 16, 24, 98, 114], [9, 26, -131, 34, 0, 0, 4, 0, 0, 0, -6, 16, 24, 98, 114],
];
function throwing(a) {                                                   // smooth through all of them (the slope at each is that of its neighbours)
  a = clamp(a, POSES[0][0], POSES.at(-1)[0] - 0.01); const i = POSES.findLastIndex((p) => a >= p[0]), A = POSES[i], C = POSES[i + 1], d = C[0] - A[0], p = (a - A[0]) / d;
  const slope = (j, n) => { const u = POSES[Math.max(0, j - 1)], v = POSES[Math.min(POSES.length - 1, j + 1)], w = POSES[j]; return (w[n] - u[n]) * (v[n] - w[n]) <= 0 ? 0 : (v[n] - u[n]) / (v[0] - u[0]); };
  const q = A.map((x, n) => x * (2 * p ** 3 - 3 * p * p + 1) + slope(i, n) * d * (p ** 3 - 2 * p * p + p) + C[n] * (3 * p * p - 2 * p ** 3) + slope(i + 1, n) * d * (p ** 3 - p * p));
  return { hx: q[1], hy: q[2], near: [q[3], q[4], q[5]], far: [q[6], q[7], q[8]], lean: q[9], head: q[10], armN: [q[11], q[12]], armF: [q[13], q[14]] };
}
const still = (t, i, o = {}) => { const b = Math.sin(t * 1.85 + i * 1.7); return { hx: 0, hy: -131 + 0.4 * b, near: [26], far: [-24], lean: 1 + 0.5 * b, head: 0, armN: [10 + b, 28], armF: [22 - b, 50], ...o }; };
const WHERE = DI - 235, MEN = 0.98, LAND = [DI + 318, DI + 268];
function flight(a, n) {                                                  // where the discus is, a seconds after it was let go: [u, y, turn, how flat]
  const h = BODY.held(throwing(0)), u0 = WHERE + h[0] * MEN, y0 = 704 + h[1] * MEN, p = a / T.fly; if (p >= 1) return [LAND[n], 697, 62, 0.42];
  return [lerp(u0, LAND[n], p), lerp(y0, 697, p) - 4 * 92 * p * (1 - p) * (1 - 0.18 * p), lerp(-26, 34, p) + 5 * Math.sin(a * 26), lerp(0.7, 0.36, clamp(p * 6))];
}

// ---------------------------------------------------------------- fifty ships: one, and behind it the others in straight rows
const ROWS = [7, 8, 10, 11, 13], many = []; { let y = 699; ROWS.forEach((c, row) => { const k = 1.42 * 0.87 ** row; for (let i = 0; i < c; i++) many.push({ u: SH - 178 - 45 * k * i - (row % 2) * 10, y, k, row }); y -= 25.5 * k; }); }
const BIG = BODY.beached(), BOW = BODY.beached({ rail: [4, 5, 6, 7, 8, 9, 0, 1, 2, 3] }), HULK = BODY.hulk();

const line = (d, w, c = 'glaze-line', o = 1) => '<path class="' + c + '" stroke-width="' + w + '"' + (o < 1 ? ' opacity="' + o.toFixed(2) + '"' : '') + ' style="fill:none;stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const RAW = (k) => ({ k, u: 0, raw: true, svg: '' });
const over = (k, u, y, w, s = 1.2) => ({ k, u, y, s, svg: V.inscrW(w, true) });
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'pb', u: B, s: 1, svg: CAST.border() }, ...CAST.troy('s15-tw', B + 370, B + 1690, { h: 236, z: 1.4, tower: [B + 575, B + 1005, 374, 32] }), { k: 'arch', u: B + 790, s: 1, svg: CAST.gate({ w: 104, t: 95, h: 312, z: 1.2, lintel: 28, shut: false, open: 0.2 }) },      // (as in scene 14)
    RAW('troj'), RAW('line'), RAW('horses'), RAW('ships'), RAW('play'), RAW('sea'), RAW('ach'),
    over('im', DI, 344, 'МИРМИДОН', 1.35), over('ia', AC + 6, 486, 'АХИЛЛЭС', 1.05),
  ],
};
function name(el, lit) {
  const s = el.querySelector('text').style;
  s.paintOrder = 'stroke'; s.stroke = lit > 0.02 ? 'var(--lit,#F1E6D2)' : 'var(--accent)'; s.strokeWidth = (lit > 0.02 ? 3.4 * lit + 0.6 : 5).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}

kit.scene('s15', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's15', PANEL);
    w.label.textContent = w.line.textContent = ''; w.ornU = [-90000, -90000];
    this.places = CAST.grounds(w.band, 's15', [[B, B + 2600, 'troy']]);
  },
  render(t) {
    const w = this.w, [rot, s, y0] = camera(t), half = 960 / s + 60; w.rot = rot;
    const set = (k, svg) => { const e = w.el[k]; if (e.last !== svg) { e.innerHTML = svg; e.last = svg; } }, near = (u, r = 200) => Math.abs(u - rot) < half + r;
    let q = '';

    // ---- the two armies, as they were a moment ago; the vase turns away from them
    if (t < 1.6) {
      for (let k = 7; k >= 0; k--) { const u = hecU(t) + 118 + 96 * k, i = [0, 3, 1, 2, 5, 4, 7, 6][k], z = 0.95 * CAST.tall(i); if (near(u)) q += put(u, 704, -z, z, rot, BODY.trojan(i, { d: (30000 - u) / z + 16 * hash(k, 7), t: T14 + t + k })); }
      q += put(hecU(t), 704, -1.06, 1.06, rot, BODY.hector({ d: (30000 - hecU(t)) / 1.06, t: T14 + t }));
    }
    set('troj', q); q = '';
    if (t < 3.8) for (let k = 13; k >= 0; k--) { const u = greek(k, t), i = k + 5, z = CAST.tall(i); if (near(u)) q += put(u, 704, z, z, rot, BODY.soldier(i, { d: (u + 20000) / z + 14 * hash(k, 3), t: T14 + t + k })); }
    set('line', q); q = '';

    // ---- the horses, each beside its chariot. One lifts its head, breathes out, and goes on eating
    if (Math.abs(rot - HO - 300) < 1900) {
      const lift = go(t, 4.9, 5.7) * (1 - go(t, 6.5, 7.5)), shake = t > T.snort ? 7 * Math.sin((t - T.snort) * 24) * Math.exp(-(t - T.snort) * 5) : 0, Z = 0.96;
      const horse = (u, dir, o) => { if (near(u, 260)) q += put(u, 704, dir * Z, Z, rot, BODY.grazer({ t, ...o })); }, grass = (u, n, seed) => { if (near(u + 60, 160)) q += put(u, 705, 1, 1, rot, BODY.clover(n, seed, t)); }, car = (u, dir, i) => { if (near(u, 260)) q += put(u, 704, dir * Z, Z, rot, BODY.covered({ t, i })); };
      horse(HO + 905, 1, { i: 4, c: 'w', mane: 'r', up: 0 }); car(HO + 740, -1, 1); horse(HO + 560, 1, { i: 5, c: 'g', mane: 'r', up: go(t, 3.4, 4.2) }); grass(HO + 1050, 12, 3);
      car(HO - 40, 1, 0); horse(HO - 270, -1, { i: 1, c: 'w', mane: 'r', up: clamp(lift + shake * 0.012) }); horse(HO + 215, 1, { i: 0, c: 'g', mane: 'w', up: 0 }); grass(HO - 505, 9, 1); grass(HO + 362, 10, 2);
      car(HO - 1010, -1, 2); horse(HO - 690, -1, { i: 2, c: 'g', mane: 'r', up: 0 }); grass(HO - 900, 6, 5);
      if (t > T.snort && t < T.snort + 0.9) { const a = t - T.snort, h = 1 - go(t, T.snort + 0.3, T.snort + 0.9); q += put(HO - 433, 524, -1, 1, rot, line('M' + n1(4 + 30 * eo(a / 0.9)) + ' -4 q8 -5 16 0 M' + n1(2 + 34 * eo(a / 0.9)) + ' 4 q8 -4 17 2 M' + n1(26 * eo(a / 0.9)) + ' 12 q6 -2 13 3', 1.8, 'glaze-line', 0.8 * h)); }
    }
    set('horses', q); q = '';

    // ---- the ships, in good order: nothing moves here
    if (Math.abs(rot - SH) < 1500) {
      for (let r = ROWS.length - 1; r >= 0; r--) {
        const here = many.filter((m) => m.row === r), a = here.at(-1).u - 34 * here[0].k, b = here[0].u + 30 * here[0].k, y = here[0].y + 7.5 * here[0].k; let d = ''; for (let u = a; u <= b; u += 14) d += (d ? 'L' : 'M') + n1(X(u, rot)) + ' ' + n1(V.cy(y, Math.cos((u - rot) / V.R)));
        if (r) q += line(d, 1.1, 'glaze-line', 0.6); here.forEach((m) => { q += put(m.u, m.y, m.k, m.k, rot, HULK); });
      }
      q += put(SH + 172, 704, 1, 1, rot, BIG);
    }
    set('ships', q); q = '';

    // ---- the men on the shore, and the discus
    if (Math.abs(rot - DI) < 1500) {
      const Q = [T.first, T.second], land = Q.map((x) => x + T.fly), look = (u) => { const m = t < land[0] + 0.3 ? 0 : 1, p = t - Q[m]; if (p < 0) return 0; const [fu, fy] = flight(Math.min(p, T.fly), m), g = Math.atan2(fy - 470, Math.abs(fu - u) + 60) / RAD; return clamp(g * 0.55, -26, 20) * (p > T.fly + 0.5 ? 1 - go(p, T.fly + 0.5, T.fly + 1.2) : go(p, 0, 0.25)); };
      const one = (u, dir, i, pose, what, z = MEN, y = 704) => { if (near(u, 160)) q += put(u, y, dir * z, z, rot, BODY.athlete(i, pose, what)); };
      one(DI - 505, 1, 7, still(t, 7, { head: look(DI - 505), armF: [30, 118], armN: [18, 60] }), '', 0.97);
      one(DI - 424, 1, 6, still(t, 3, { head: look(DI - 424), armN: [12, 22], armF: [18, 34] }), '', 0.95, 701);
      one(DI + 440, -1, 4, still(t, 4, { head: look(DI + 440), armN: [22, 96], armF: [32 + 40 * between(t, land[1], 99, 0.4), 95 - 70 * between(t, land[1], 99, 0.4)], spear: null }), '', 1);
      if (t < NOW(11.8)) one(WHERE, 1, 2, throwing(t - T.first), t < T.first ? BODY.DISCUS : ''); else one(WHERE, 1, 2, throwing(t - T.second), t < T.second ? BODY.DISCUS : '');
      Q.forEach((x, m) => { const p = t - x; if (p <= 0) return; const [u, y, r, f] = flight(p, m); q += put(u, y, 1.05, 1.05, rot, '<g transform="rotate(' + n1(r) + ') scale(1 ' + f.toFixed(3) + ')">' + BODY.DISCUS + '</g>'); if (p > T.fly && p < T.fly + 0.7) for (let j = 0; j < 12; j++) { const e = p - T.fly, v = 60 + 90 * hash(j, m), an = (-160 + 140 * hash(j, m + 5)) * RAD, y1 = 702 + v * Math.sin(an) * e + 260 * e * e; if (y1 < 705) q += put(u + v * Math.cos(an) * e * 1.2 + 6, y1, 1, 1, rot, '<circle class="glaze" r="' + n1(1.5 + 1.3 * hash(j, 8)) + '"/>'); } });
    }
    set('play', q); q = '';

    // ---- the sea comes to the sand, and Achilles lies there
    if (Math.abs(rot - AC) < 1600) {
      if (near(AC + 680, 300)) q += put(AC + 680, 704, 1.06, 1.06, rot, BOW);       // (as the picture closes in, it goes out of it, and he is alone)
      // from the farthest row of waves to the nearest: they grow, and each runs up the sand and back; the last one almost reaches his hand
      [[612, 0.2, 1.5, 4.5, 44, 0.6], [630, 1.1, 2.1, 6.5, 54, 0.75], [650, 1.9, 2.9, 9, 66, 0.9], [673, 2.6, 3.9, 12, 80, 1], [697, 3.2, 5, 15, 96, 1]].forEach(([y, o, wd, h, len, op], i) => {
        const edge = AC - 250 - 27 * (4 - i) + (10 + 3 * i) * Math.sin(t * 2 * Math.PI / 5.2 - o), ph = (14 + 5 * i) * t + 31 * i, foam = []; let d = '';
        for (let u = Math.max(AC - 1500, rot - half - 40); u <= edge; u += 6) {
          const k = clamp((edge - u) / 130), e = k * k * (3 - 2 * k), y1 = y + 5 * (1 - e) - h * e * Math.sin(2 * Math.PI * (u - ph) / len) - 0.35 * h * e * Math.sin(4 * Math.PI * (u - ph) / len + 0.9);
          d += (d ? 'L' : 'M') + n1(X(u, rot)) + ' ' + n1(y1); if (i > 1 && u > edge - 74) foam.push(n1(X(u, rot)) + ' ' + n1(y1 - wd * 0.5 - 2.4));
        }
        if (d) q += line(d, wd + 4, 'clay-line') + line(d, wd, 'glaze-line', op) + (foam.length > 2 ? line('M' + foam.join('L'), 1.4 + 0.5 * i, 'white-line') : '');
      });
      set('sea', q); q = '';
      const deep = lerp(1.25, 0.8, seg(t, NOW(21), NOW(26))), b = deep * Math.sin((t - T.achilles) * 2 * Math.PI / 4.4 - 0.5);
      if (near(AC, 300)) q += put(AC + 22, 703, 1.32, 1.32, rot, BODY.achilles({ b, t }));
    } else set('sea', '');
    set('ach', q);

    w.figs.forEach((f) => { if (f.raw) return; const z = f.s ?? 1; V.place(w.el[f.k], f.u - rot, f.y ?? 704, z, z, Math.abs(f.u - rot) > 1370 ? 0 : 1); });
    name(w.el.im, between(t, T.myrmidons - 0.1, NOW(14.6))); name(w.el.ia, between(t, T.achilles, NOW(21.9), 0.4));
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0));
    V.turn(w, rot); this.places(rot);
    const hum = 0.9 * (1 - go(t, 0, 0.9)), sh = hum / s ** 0.5, st = w.band.style, u = rot + sh * Math.sin((T14 + t) * 61), y = y0 + sh * Math.sin((T14 + t) * 73 + 1);       // (the ground still hums, and then no more)
    st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
