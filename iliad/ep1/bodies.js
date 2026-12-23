// Whole bodies in movement: the jointed figures of the user's "Iliad intro source" (intro_figs.js, their figs.js as it is) with the heads,
// shields and clothes of our own people, and the ships, horses and chariot of that film. Loaded after people_fine.js, cast.js and intro_figs.js.
// Unlike the figures of cast.js these are drawn anew for every picture: each function gives the drawing of one moment, facing right, feet at y 0.
//
//   BODY.soldier(i, o)      soldier i of CAST.soldier (same head, shield, dress). o.d: how far he has walked, and the foot on the ground stays where it is;
//                           o.m: 0 he stands, 1 he walks; o.t: the time (breath, cloak); o.lean, o.arm [shoulder, elbow], o.spear [angle, back, fore];
//                           o.legs: other legs than walking ones, [near, far] as FG.walk gives them, and o.hy the height of the hips over them
//   BODY.trojan(i, o)       the same for the men of Troy and their allies: six heads (soft caps, a Thracian, a horse's tail), white toothed shields
//   BODY.hector(o)          the same for Hector, with his crest, his serpent and a cloak
//   BODY.stride             how far one whole cycle of two steps goes
//   BODY.horse(o)           o.ph the phase of the trot, o.m how much of it, o.c 'g' or 'w'
//   BODY.chariot(o)         two horses, a driver and soldier o.man; o.d how far it has gone, o.m, o.t
//   BODY.ship(o)            under sail, to the LEFT (flip it to sail right). o.emblem: a drawing about 40 high; o.captain: a figure facing right; o.t, o.i; o.rail: the soldiers whose shields hang there
//   BODY.little()           a ship as small as a leaf, to the right; BODY.dolphin(), to the left
//   BODY.singer(o)          the poet with his lyre; o.t, o.play
//   BODY.disc(i) .emblem(i) .head(i) .scratched(i)   shield, emblem and head of soldier i alone (and his head only scratched), their middle (the neck) at 0
window.BODY = (() => {
  const P = window.PEOPLE, { R, f1, lerp, cl, dir, add, curve, g, inc, dot, grp, limb } = FG;
  // the classes of the intro in the colours of the kit
  const ROUND = 'stroke-linecap:round;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.5;paint-order:stroke;stroke-linejoin:round', INK = 'stroke:var(--ground);stroke-width:1.9;paint-order:stroke;stroke-linejoin:round';
  const KIT = {
    g: ['glaze', RIM], gn: ['glaze'], r: ['red', INK], rn: ['red'], w: ['white', INK], wn: ['white'], b: ['bronze', 'fill:#C58B36;' + INK], m: ['mantle', 'fill:#A8652A;' + INK], i: ['clay-line', ROUND], ic: ['clay'], gl: ['glaze-line', ROUND], gd: ['glaze'],
    rl: ['red-line', 'stroke-linecap:butt;stroke-linejoin:round'], rd: ['red'], wl: ['white-line', ROUND], wd: ['white'], cs: ['clay-line', 'stroke-linecap:butt'],
  };
  const NAMES = Object.fromEntries(Object.entries(KIT).map(([k, [c, s]]) => [k, 'class="' + c + '"' + (s ? ' style="' + s + '"' : '')]));
  const kit = (svg) => svg.replace(/class="([a-z]{1,2})"/g, (all, k) => NAMES[k] ?? all);

  // ---------------------------------------------------------------- what our people bring with them
  const grab = (svg, mark) => { const from = svg.lastIndexOf('<g', svg.indexOf(mark)); let k = from, deep = 0; do { const a = svg.indexOf('<g', k), b = svg.indexOf('</g>', k); if (a >= 0 && a < b) { deep++; k = a + 2; } else { deep--; k = b + 4; } } while (deep); return svg.slice(from, k); };
  const once = (f) => { const seen = {}; return (i) => (seen[i] ??= f(i)); };
  const standing = once((i) => P.soldier(i, { stand: true }));
  const head = once((i) => grab(standing(i % 8), 'class="hd"'));
  const disc = once((i) => '<g transform="translate(-30 178)">' + grab(standing(i), 'class="shd"') + '</g>');
  const emblem = once((i) => { const s = grab(standing(i), 'class="shd"'); return grab(s.slice(s.indexOf('<g transform="translate(30 -178)">')).replace('translate(30 -178)', 'scale(1)'), 'scale(1)'); });
  const tHead = once((i) => '<g class="hd">' + P.trojanHead(i) + '</g>'), tDisc = once((i) => P.trojanDisc(i));
  const HEC = once(() => { const s = P.hector(); return { head: grab(s, 'class="hd"'), disc: '<g transform="translate(-30 164)">' + grab(s, 'class="shd"') + '</g>' }; });
  // the same head only scratched into the clay: the black becomes clay with a thin edge, and its clay lines become black
  const scratched = once((i) => { const to = { glaze: 'clay', clay: 'glaze', 'clay-line': 'glaze-line', 'glaze-line': 'clay-line', white: 'clay', red: 'clay', 'white-line': 'glaze-line', 'red-line': 'glaze-line' }; return head(i).replace(/class="([a-z-]+)"/g, (a, k) => 'class="' + (to[k] ?? k) + '"').replace(/stroke:var\(--accent\)/g, 'stroke:var(--ground)'); });
  // a head of ours on the neck of the intro's bodies (its zero is lower)
  const necked = (h, k = 1) => '<path class="glaze-line" stroke-width="17" style="stroke-linecap:butt" d="M-1 5 L4 -17"/><g transform="translate(3 -14) scale(' + k + ')">' + h + '</g>';

  // ---------------------------------------------------------------- walking: how far he has gone gives the phase, so no foot slides
  const STAND = [[13, 4, 0], [-13, 5, 6]], TABLE = (() => {
    const N = 720, D = [0]; let q = FG.walk(0, 1).map(FG.legGeo);
    for (let i = 1; i <= N; i++) { const r = FG.walk(i / N, 1).map(FG.legGeo), k = r[0].low >= r[1].low ? 0 : 1; D.push(D[i - 1] + Math.max(0.02, q[k].A[0] - r[k].A[0])); q = r; }
    return D;
  })(), stride = TABLE.at(-1);
  const phase = (d) => { const n = Math.floor(d / stride), x = d - n * stride; let a = 0, b = TABLE.length - 1; while (b - a > 1) { const m = (a + b) >> 1; if (TABLE[m] <= x) a = m; else b = m; } return n + (a + (x - TABLE[a]) / (TABLE[b] - TABLE[a])) / (TABLE.length - 1); };

  // dress: 0 a red kilt, 1 a white linen corslet, 2 a black kilt (as in people_fine.js); bronze: greaves
  function body(p, { hd, shd, dress = 0, bronze = false, cloak = 'r' }) {
    const mark = FG.helmet({ sway: p.wind || 0, ...p.look }), own = '<!--hd-->', sh = '<!--shd-->';
    let s = FG.warrior(p).replace(mark, own); if (p.shieldN) s = s.replace(FG.shield(p.shieldN[3], p.red !== 2), sh);
    const [a, b] = p.legs, H = [0, p.hy ?? FG.hipY(a, b)], ln = p.lean || 0, T = (x, y) => { const v = dir(180 - ln, y); return [H[0] + v[0] + x * Math.cos(ln * R), H[1] + v[1] + x * Math.sin(ln * R)]; };
    if (cloak === 'm') s = s.replace('class="r"', 'class="m"');
    if (dress === 1) {
      const d = curve([[-18, 9], [-15.5, 22], [-20, 46], [-25, 66], [-20, 80], [-9, 86], [0, 88], [9, 86], [20, 80], [27, 64], [24, 46], [16.5, 24], [19, 9]].map((q) => T(...q))) + 'Z', from = s.indexOf('<path class="g" d="' + d + '"/>'), to = s.indexOf(own);
      if (from > 0) s = s.slice(0, from) + s.slice(from, to).replace('class="g"', 'class="w"').replace(/class="i"/g, 'class="gl"') + s.slice(to);
      s = s.replace(/class="rn"/g, 'class="wn"');
    } else if (dress === 2) s = s.replace(/class="rn"/g, 'class="gn"');
    if (bronze) {                                                       // the greaves over the shins, the far leg's first
      const greave = (x, l) => { const q = FG.legGeo(l), K = add([H[0] + x, H[1]], q.K), A = add([H[0] + x, H[1]], q.A), M = (t) => [lerp(K[0], A[0], t), lerp(K[1], A[1], t)], L = limb([[...M(-0.06), 8.4, 9.8], [...M(0.28), 11.8, 7.8], [...M(0.62), 8.8, 6.2], [...M(0.93), 5.8, 5.6]]); return g(L.d, 'b') + L.line([[0.1, -0.5], [0.13, 0.4], [0.22, 0.2]], 1.1, 'gl') + L.line([[0.3, -0.5], [0.55, -0.6], [0.86, -0.3]], 1.1, 'gl') + L.line([[0.3, 0.5], [0.6, 0.4], [0.9, 0.2]], 1.1, 'gl'); };
      const at = s.indexOf(FG.leg([H[0] + 3, H[1]], a, { red: p.red })), n = FG.leg([H[0] + 3, H[1]], a, { red: p.red }).length;
      if (at > 0) s = s.slice(0, at) + greave(-2, b) + s.slice(at, at + n) + greave(3, a) + s.slice(at + n);
    }
    return kit(s).replace(own, () => necked(hd)).replace(sh, () => shd ?? '');
  }
  const breath = (t) => Math.sin(t * 2 * Math.PI / 3.4);
  function soldier(i, o = {}) {
    const { d = 0, m = 1, t = 0 } = o, n = i % 8, p = phase(d), b = breath(t + i * 0.7), w = Math.sin(p * 4 * Math.PI), v = Math.sin(p * 2 * Math.PI), hasCloak = n % 3 === 1;
    return body({
      legs: o.legs ?? FG.walk(p, m), hy: o.hy, lean: (o.lean ?? 1) + 3 * m, head: o.head ?? -1.2 * m * w,
      armN: o.armN ?? [22 + b, 78], shieldN: o.shield === false ? null : [4, m * 1.7 * w - b * 0.6, 1, 'star'],
      armF: o.arm ?? [32 + 5 * m * v, 95], spearF: o.bare ? null : o.spear ?? [-83 + 2.6 * m * v, 168, 128], cloak: hasCloak, wind: 3 * m + 3 * m * w + b, sk: 0, look: {},
    }, { hd: head(n), shd: disc(i), dress: [0, 1, 2, 0, 2, 0, 1, 2][n], bronze: n % 3 === 1, cloak: 'm' });
  }
  // a man of Troy or one of its allies (heads and shields: people_fine.js); called like soldier
  function trojan(i, o = {}) {
    const { d = 0, m = 1, t = 0 } = o, n = i % 6, p = phase(d), b = breath(t + i * 0.9), w = Math.sin(p * 4 * Math.PI), v = Math.sin(p * 2 * Math.PI);
    return body({
      legs: o.legs ?? FG.walk(p, m), hy: o.hy, lean: (o.lean ?? 1) + 3 * m, head: o.head ?? -1.2 * m * w,
      armN: o.armN ?? [22 + b, 78], shieldN: o.shield === false ? null : [4, m * 1.7 * w - b * 0.6, 1, 'star'],
      armF: o.arm ?? [32 + 5 * m * v, 95], spearF: o.bare ? null : o.spear ?? [-83 + 2.6 * m * v, 168, 128], cloak: n % 2 === 0, wind: 3 * m + 3 * m * w + b, sk: 0, scale: n % 3 !== 1, look: {},
    }, { hd: tHead(n), shd: tDisc(i), dress: [2, 0, 0, 2, 2, 0][n], bronze: n === 3, cloak: n === 0 ? 'm' : 'r' });
  }
  function hector(o = {}) {
    const { d = 0, m = 1, t = 0 } = o, p = phase(d), b = breath(t), w = Math.sin(p * 4 * Math.PI), v = Math.sin(p * 2 * Math.PI), H = HEC(0);
    return body({
      legs: FG.walk(p, m, STAND, 21), lean: (o.lean ?? 2) + 4 * m, head: o.head ?? -2 - 1.5 * m * w, armN: [20 + b, 80], shieldN: [6, 6 + m * 2 * w - b * 0.6, 1, 'star'],
      armF: o.arm ?? [30 + 7 * m * v, 92], spearF: o.spear ?? [-80 + 3 * m * v, 172, 136], cloak: true, wind: 7 * m + 4 * m * w + 2 * b, sword: 1, red: 1, sk: 0, look: {},
    }, { hd: H.head + (o.over ?? ''), shd: H.disc, bronze: true });
  }

  // ---------------------------------------------------------------- horses: the intro's, in a trot (the legs go in pairs, crosswise)
  const trot = (ph, m = 1) => {
    const w = 2 * Math.PI * ph, hind = (q) => { const s = Math.sin(w + q), c = Math.cos(w + q); return [4 + 25 * s, -20 + 20 * s - 34 * cl(c), -2 + 18 * s - 44 * cl(c)]; }, fore = (q) => { const s = Math.sin(w + q), c = Math.cos(w + q); return [10 + 28 * s, 2 + 22 * s - 60 * cl(c), 2 + 20 * s - 54 * cl(c)]; };
    return { legs: [hind(0), hind(Math.PI), fore(Math.PI), fore(0)].map((l, i) => l.map((x, k) => lerp(FG.STAND[i][k], x, m))), y: -m * (3 + 3.5 * Math.cos(2 * w)), pitch: -1.4 * m * Math.sin(2 * w + 0.5) };
  };
  const horse = (o = {}) => kit(rawHorse(o)), rawHorse = ({ ph = 0, m = 1, c = 'g', mane = 'r', t = 0, i = 0, nod = 0 } = {}) => FG.horse({ ...trot(ph, m), c, mane, tail: 9 * m + 5 * Math.sin(t * 5 + i), harness: 1, head: nod + 4 * m * Math.sin(ph * 4 * Math.PI + i) - 2 });
  function chariot({ d = 0, m = 1, t = 0, man = 2, c = ['w', 'g'] } = {}) {
    const ph = d / 210, b = 1.6 * m * Math.sin(ph * 4 * Math.PI + 1), car = [-46, -62 + b * 0.8], H = [[30, -6, c[0], c[0] === 'w' ? 'r' : 'g', 0.07], [0, 0, c[1], 'r', 0]], one = ([dx, dy, k, mane, q], i) => grp(196 + dx, dy, 0, rawHorse({ ph: ph + q, m, c: k, mane, t, i, nod: i * 4 }), 0.93);
    let s = one(H[0], 0) + '<!--crew-->';
    s += grp(car[0], car[1], b * 0.6, inc('M30 -8 C70 -14 96 -40 140 -74', 9, 'cs') + inc('M30 -8 C70 -14 96 -40 140 -74', 6, 'gl') + g('M-62 6 L46 6 L46 -6 L-62 -6 Z') + g('M46 4 L46 -62 C46 -78 28 -84 12 -80 C-10 -74 -20 -52 -40 -46 C-52 -42 -60 -34 -62 -4 Z') + inc('M38 -4 L38 -58 C38 -70 26 -74 14 -71 C-4 -66 -14 -46 -34 -39 C-46 -35 -52 -28 -54 -4', 1.6) + inc('M42 -4 L42 -60 C42 -74 27 -79 13 -75.6 C-7 -70 -17 -49 -37 -42.6 C-49 -38.6 -56 -31 -58 -4', 4, 'rl') +
      inc('M-46 -14 L30 -14 M-46 -22 L30 -22', 1.4) + FG.rosette(18, -44, 12, 'ic') + FG.rosette(-10, -32, 8, 'wd') + inc('M-62 -6 C-78 -14 -78 -46 -58 -50 C-50 -51 -47 -44 -50 -39', 6.4, 'cs') + inc('M-62 -6 C-78 -14 -78 -46 -58 -50 C-50 -51 -47 -44 -50 -39', 4.2, 'gl'));
    let sp = ''; for (let i = 0; i < 4; i++) sp += '<g transform="rotate(' + i * 90 + ')">' + g('M-3 -8 L-5.4 -47 L5.4 -47 L3 -8 Z') + inc('M-3.4 -40 L3.4 -40 M-3 -36 L3 -36', 1.2) + '</g>';
    s += grp(car[0] - 6, -52, (d / 52) / R, '<circle class="cs" stroke-width="15" r="47.5"/><circle class="gl" stroke-width="9.6" r="47"/><circle class="i" stroke-width="1.4" r="47"/>' + sp + '<circle class="g" r="11"/><circle class="i" stroke-width="1.4" r="7"/>' + dot(0, 0, 2.6)) + one(H[1], 1);
    const y0 = car[1] - 158 + b; let q = ''; for (const [dx, dy] of H) q += 'M' + (car[0] + 66) + ' ' + f1(y0 + 8) + ' Q' + (190 + dx) + ' ' + f1(y0 + 30 + dy) + ' ' + (322 + dx) + ' ' + f1(-190 + dy + 3 * b); s += inc(q, 1.6, 'gl');
    // the fighter behind, the driver before him with the reins
    const drv = robed({ robe: 'w', lean: 7 + b, sway: 4 * m, armF: [58, 26], handF: 'fist', armN: [50, 34], handN: 'fist', sleeve: 0, look: {} }, head(1), 0.94), hero = grp(car[0] - 26, car[1], 0, '<!--hero-->', 0.9);
    return kit(s).replace('<!--crew-->', () => kit(hero).replace('<!--hero-->', () => body({ legs: [[10, 12, 0], [-8, 14, 0]], lean: 3 + b, armN: [22, 76], shieldN: [4, 0, 1, 'star'], armF: [32, 95], spearF: [-84, 160, 124], cloak: false, wind: 4, look: {} }, { hd: head(man), shd: disc(man), dress: [0, 1, 2, 0, 2, 0, 1, 2][man % 8] })) +
      '<g transform="translate(' + (car[0] + 16) + ' ' + f1(car[1]) + ') scale(.88)">' + drv + '</g>');
  }

  // ---------------------------------------------------------------- one in a long robe, with a head of ours
  function robed(p, hd, k = 1) { const mark = FG.head({ white: p.white, ...p.look }); return kit(FG.robed(p).replace(mark, '<!--hd-->')).replace('<!--hd-->', () => necked(hd, k)); }
  function singer({ t = 0, play = 1, nod = 0, over = '' } = {}) {
    const st = Math.sin(t * 2 * Math.PI * 0.9) * play, b = breath(t);
    return robed({ robe: 'g', mantle: 'r', lean: -1 + b * 0.6, sway: 2 + 1.6 * b, armF: [44, 62], handF: 'open', haF: 10 + st * 8, armN: [30 + st * 6, 46 + st * 9], handN: 'fist', sleeve: 0, head: nod, look: {}, behind: () => grp(60, -160, 9, FG.kithara(play ? t : 0), 1.08) }, head(7) + over, 0.98);
  }

  // ---------------------------------------------------------------- ships: the intro's, with our men in them
  const HULL = g('M-206 -22 C-196 -14 -180 -8 -160 -7 L150 -7 C176 -9 196 -26 208 -52 C214 -72 210 -92 194 -98 C186 -100 180 -94 184 -89 C190 -92 196 -88 196 -76 C196 -56 186 -40 170 -36 L176 -20 L-150 -20 L-170 -26 L-196 -54 L-206 -50 L-196 -28 Z') + g('M-214 -20 C-200 24 -120 30 -60 30 L120 30 C170 28 204 4 214 -46 L200 -44 C190 -14 170 -4 150 -3 L-160 -3 C-186 -4 -204 -12 -214 -20 Z') + g('M-196 -6 C-224 -8 -248 2 -262 17 C-256 23 -246 23 -240 20 L-244 26 C-222 33 -196 32 -176 24 Z', 'gn') +
    inc('M-196 6 C-120 14 100 14 160 6 C182 0 198 -16 205 -36', 4.4, 'rl') + inc('M-190 -1 C-110 8 100 8 156 0 M-186 13 C-110 21 100 21 158 13', 1.4) + dot(-184, 6, 9, 'wd') + dot(-186, 6, 4.6, 'gd') + inc('M-196 -2 Q-184 -10 -172 -1', 1.6) + inc('M-250 16 L-236 17 M-226 4 q8 0 12 6', 1.5);
  function ship({ t = 0, i = 0, emblem: mark = '', captain = '', rail = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], shields = 1, pull = 1 } = {}) {
    const ow = t * Math.PI * 2 / 1.6 + i * 1.7, fl = Math.sin(t * Math.PI * 1.6 / 2.4 + i), bl = 10 + 4 * fl, S = (x) => 'M' + f1(-122 + x * 24.4) + ' -212 C' + f1(-122 + x * 24.4 - bl * 1.2) + ' -180 ' + f1(-122 + x * 24.4 - bl * 1.6) + ' -130 ' + f1(-104 + x * 20.8) + ' -86';
    let s = inc('M0 -10 L0 -232', 7, 'gl') + inc('M4 -226 L196 -58 M-4 -226 L-206 -40 M-126 -214 L-150 -24 M126 -214 L160 -34', 1.7, 'gl') + inc('M-134 -216 C-60 -224 60 -224 134 -216', 7, 'gl');
    s += g('M-122 -213 C-60 -220 60 -220 122 -213 C' + f1(122 - bl) + ' -180 ' + f1(122 - bl * 1.6) + ' -130 104 -86 C60 -' + f1(96 - bl) + ' -60 -' + f1(96 - bl) + ' -104 -86 C' + f1(-122 - bl * 1.6) + ' -130 ' + f1(-122 - bl * 1.2) + ' -180 -122 -213 Z');
    for (const [y0, y1] of [[-203, -196], [-104, -97]]) { const x = lerp(119, 105, (y0 + 213) / 127); s += '<path class="rn" d="M' + f1(-x - bl) + ' ' + y0 + ' C-60 ' + (y0 - 6) + ' 50 ' + (y0 - 6) + ' ' + f1(x - bl) + ' ' + y0 + ' L' + f1(x - bl - 1) + ' ' + y1 + ' C50 ' + (y1 - 6) + ' -60 ' + (y1 - 6) + ' ' + f1(-x - bl + 1) + ' ' + y1 + ' Z"/>'; }
    let q = ''; for (let k = 1; k < 10; k++) q += S(k); s += inc(q, 1.2) + '<circle class="gn" cx="' + f1(-1 - bl) + '" cy="-150" r="42"/><!--mark-->';
    for (let k = 0; k < 11; k++) { const x = -118 + k * 25, r = Math.sin(ow) * 17 * pull, l = Math.max(0, Math.cos(ow)) * 5 * pull; s += inc('M' + x + ' 4 L' + f1(x - 22 + r) + ' ' + f1(58 - l), 3.6, 'gl') + grp(x - 22 + r, 58 - l, 24 - r, g('M-3 -4 L3 -4 L5 14 L-5 14 Z')); }
    s += '<!--men-->' + HULL + inc('M196 -46 L220 52', 5, 'gl') + g('M214 28 L228 30 L236 66 L220 62 Z') + '<!--rail-->';
    const dip = Math.sin(ow) * 4 * pull, men = Array.from({ length: 10 }, (_, k) => '<g transform="translate(' + f1(-108 + k * 25 + dip) + ' -15) rotate(' + f1(-6 + dip) + ') scale(-.4 .4)">' + '<path class="glaze" d="M-20 14 C-24 -8 -12 -20 2 -20 C16 -20 26 -8 22 14 Z"/>' + necked(head((k * 3 + i) % 8)) + '</g>').join('');
    const cap = captain && '<g transform="translate(-160 -21) rotate(' + f1(0.8 * fl) + ') scale(-.5 .5)">' + captain + '</g>';
    return kit(s).replace('<!--mark-->', () => '<g transform="translate(' + f1(-1 - bl) + ' -150) scale(-.98 .98)">' + mark + '</g>').replace('<!--men-->', () => men + cap).replace('<!--rail-->', () => rail.map((n, k) => '<g transform="translate(' + (-120 + k * 26) + ' -9) scale(' + f1(-0.215 * shields * 100) / 100 + ' ' + f1(0.215 * shields * 100) / 100 + ')">' + disc(n) + '</g>').join(''));
  }
  const little = () => kit(inc('M-1 -4 V-25', 1.6, 'gl') + '<path class="gn" d="M-13 -24 C-4 -26 6 -26 12 -24 C15 -17 14 -12 10 -8 H-11 C-8 -13 -9 -18 -13 -24 Z"/><path class="rn" d="M-10.4 -19 H13.4 L13.2 -15.4 H-9.6 Z"/><path class="gn" d="M18 1 C13 6 -9 6 -15 -3 C-18 -9 -16 -14 -12 -13 C-14 -10 -12 -6 -9 -5 L13 -5 L16 -8 L18 -4 L23 1 Z"/><path class="rn" d="M-11 -2 H14 V-.6 H-10 Z"/>');
  const dolphin = () => kit(g('M-62 4 C-46 -22 -10 -28 24 -18 C40 -14 52 -8 62 0 L84 -16 C82 -6 78 2 72 6 C80 12 82 20 82 26 L58 12 C34 20 -6 22 -34 14 C-46 12 -56 10 -78 10 C-76 6 -70 4 -62 4 Z') + g('M-6 -23 C2 -36 12 -42 24 -42 C18 -34 18 -26 20 -18 Z') + g('M-18 16 C-20 26 -14 32 -4 36 C-4 28 0 22 6 18 Z') + dot(-48, 1, 2.6, 'wd') + inc('M-74 8 C-50 6 -20 10 10 8 C34 6 50 4 60 4 M-38 -12 C-32 -4 -32 6 -36 13', 1.6));

  return { soldier, trojan, hector, stride, phase, horse, chariot, robed, singer, ship, little, dolphin, disc, emblem, head: (i) => head(i), scratched, kit };
})();
