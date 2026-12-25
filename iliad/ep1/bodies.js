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
//   BODY.ship(o)            under sail, to the LEFT (flip it to sail right). o.emblem: a drawing about 40 high; o.captain: a figure facing right; o.t, o.i; o.rail: the soldiers whose shields hang there;
//                           o.sail 'g', 'r', 'w' or 'm', o.band the class of its two stripes, o.cheeks: a red bow, as Odysseus' ships have (2.637)
//   BODY.little(o)          a ship as small as a leaf, to the right (o.sail, o.band as above); BODY.dolphin(), to the left
//   BODY.beached(o)         a ship drawn up on the sand, its bow to the left (o.rail); BODY.hulk() as small as a leaf; BODY.covered(o) a chariot under its cloth
//   BODY.grazer(o)          a horse at pasture, o.up 0 (eating) to 1 (its head raised); BODY.clover(n, seed, t) what it eats
//   BODY.athlete(i, q, what)  soldier i without his arms in any pose q; BODY.stand(hx, hy, near, far): legs for two feet that stay where they are;
//                           BODY.held(q): where his near hand is; BODY.DISCUS. q.who: one of our people instead ('odysseus'); q.has, q.hasF: [turn, drawing] in his hands
//                           q.who 'achilles' has his star; q.cloak, q.wind (how it blows), q.sword: the red sheath; q.blood 0 to 1: his open hands are red
//   BODY.moves(keys, t)     a pose q between keys [time, q, how (a power: he speeds up; none: he starts and stops softly)]
//   BODY.runner(i, o)       the same man at a run; o.d how far he has run, o.mode which arm is thrown up. BODY.achilles(o): lying with his back to us, o.b his breath
//   BODY.stab(p, back)      a spear thrust, for soldier, trojan or hector; BODY.slain(i, s, o) falls by one on his back, BODY.fleeing(i, s, o) on his face; s: seconds since the blow
//   BODY.whole(w, k, svg)   puts a body in the place of figure k of a scene, '' takes it away again
//   BODY.maid               Chryses' daughter: .girl(o) her drawing for a scene (o: other arms), .walks(el, d, m, t) her steps (d how far, m 0 to 1), or .gown and .plait by themselves (she runs, scene 11)
//   BODY.singer(o)          the poet with his lyre; o.t, o.play
//   BODY.disc(i) .emblem(i) .head(i) .scratched(i)   shield, emblem and head of soldier i alone (and his head only scratched), their middle (the neck) at 0
window.BODY = (() => {
  const P = window.PEOPLE, { R, f1, lerp, cl, dir, add, spl, poly, curve, g, inc, dot, grp, limb } = FG;
  // the classes of the intro in the colours of the kit
  const ROUND = 'stroke-linecap:round;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.5;paint-order:stroke;stroke-linejoin:round', INK = 'stroke:var(--ground);stroke-width:1.9;paint-order:stroke;stroke-linejoin:round';
  const KIT = {
    g: ['glaze', RIM], gn: ['glaze'], r: ['red', INK], rn: ['red'], w: ['white', INK], wn: ['white'], b: ['bronze', 'fill:#C58B36;' + INK], m: ['mantle', 'fill:#A8652A;' + INK], mn: ['mantle', 'fill:#A8652A'], i: ['clay-line', ROUND], ic: ['clay'], gl: ['glaze-line', ROUND], gd: ['glaze'],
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
  // near, far: [turn, a drawing] held in that hand, behind its fingers; strap: Odysseus' white one; face: the cosine of how far the head is turned round
  // sun: Achilles as he is when he stands (P.achilles, CAST.swordsman): his star, a bare chest, the white belt, and his sword in its sheath at his hip
  const SUN = () => Array.from({ length: 16 }, (_, i) => '<path class="wd" transform="rotate(' + i * 22.5 + ')" d="M-2 -5.4 L0 ' + (i % 2 ? -10.4 : -14) + ' L2 -5.4 Z"/>').join('') + dot(0, 0, 5, 'wd') + dot(0, 0, 3.2, 'gd') + dot(0, 0, 1.5, 'wd');
  // blood: 0 to 1, how red his open hands are
  function body(p, { hd, shd, dress = 0, bronze = false, cloak = 'r', near, far, strap, sun, blood = 0, face = 1 }) {
    const mark = FG.helmet({ sway: p.wind || 0, ...p.look }), own = '<!--hd-->', sh = '<!--shd-->';
    let s = FG.warrior(sun ? { ...p, sword: 0, chest: 'gl' } : p).replace(mark, own); if (p.shieldN) s = s.replace(FG.shield(p.shieldN[3], p.red !== 2), sh);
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
    if (strap) { const Q = [[-19, 80], [-13, 86], [21, 34], [18, 26]].map((q) => T(...q)); const i = s.lastIndexOf('<g ', s.indexOf(own)); s = s.slice(0, i) + g(poly(Q, 1), 'w') + Array.from({ length: 7 }, (_, j) => { const x = (j + 0.7) / 7.6; return dot(...T(lerp(-16, 19.6, x), lerp(83, 30, x)), 1.4, 'rd'); }).join('') + s.slice(i); }      // (before the head's group, which is moved to the neck)
    if (sun) {
      const i = s.lastIndexOf('<g ', s.indexOf(own)), [x, y] = T(3, 69), over = (q) => curve(q.map((v) => T(...v))), waist = (d) => over([[-18, d + 1], [0, d - 1.6], [18, d + 1]]);
      s = s.slice(0, i) + inc(over([[-23, 64], [-16, 56], [-6, 54.6], [1, 59], [8, 54.6], [17, 56], [24, 64]]), 1.5) + grp(x, y, 0, SUN(), 0.72) +
        inc(waist(14), 6.4, 'wl') + inc(waist(17.2) + waist(10.8), 1.2, 'gl') + [-12.5, -7.5, -2.5, 2.5, 7.5, 12.5].map((v) => dot(...T(v, 12.6 + (v / 15) ** 2), 1.2, 'rd')).join('') + (p.sword ? CAST.hangs(T(-25, 15), -16.6 + 0.4 * ln) : '') + s.slice(i);
    }
    [[near, 'armN', -15, 'near'], [far, 'armF', 15, 'far']].forEach(([has, k, x, tag]) => {      // what a hand holds is put in just before that arm is drawn
      if (!has) return; const A = FG.arm(T(x, 75), p[k][0], p[k][1], 'g', (k === 'armN' ? p.handN : p.handF) || 'fist', 0), i = s.indexOf(A.s);
      if (i >= 0) s = s.slice(0, i) + '<g transform="translate(' + f1(A.H[0]) + ' ' + f1(A.H[1]) + ') rotate(' + f1(has[0]) + ')"><!--' + tag + '--></g>' + s.slice(i);
    });
    if (blood) { const palm = FG.hand('open', 'g'); s = s.replaceAll(palm, palm.replace(/class="g"/g, 'class="glaze" style="fill:rgb(' + two([23, 17, 14], [154, 51, 36], blood).map(Math.round) + ');stroke:var(--accent);stroke-width:2.5;paint-order:stroke"')); }
    return kit(s).replace(own, () => necked(face === 1 ? hd : '<g transform="scale(' + CAST.round(face).toFixed(3) + ' 1)">' + hd + '</g>')).replace(sh, () => shd ?? '').replace('<!--near-->', () => near[1]).replace('<!--far-->', () => far[1]);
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
    }, { hd: tHead(n), shd: tDisc(i), dress: [2, 0, 0, 2, 2, 0][n], bronze: n === 3, cloak: n === 0 ? 'm' : 'r', face: o.face ?? 1 });
  }
  function hector(o = {}) {
    const { d = 0, m = 1, t = 0 } = o, p = phase(d), b = breath(t), w = Math.sin(p * 4 * Math.PI), v = Math.sin(p * 2 * Math.PI), H = HEC(0);
    return body({
      legs: o.legs ?? FG.walk(p, m, STAND, 21), hy: o.hy, lean: (o.lean ?? 2) + 4 * m, head: o.head ?? -2 - 1.5 * m * w, armN: o.armN ?? [20 + b, 80], shieldN: [6, 6 + m * 2 * w - b * 0.6, 1, 'star'],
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
  function ship({ t = 0, i = 0, emblem: mark = '', captain = '', rail = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], shields = 1, pull = 1, sail = 'g', band = 'rn', cheeks = false } = {}) {
    const seam = sail === 'g' ? 'i' : 'gl', ow = t * Math.PI * 2 / 1.6 + i * 1.7, fl = Math.sin(t * Math.PI * 1.6 / 2.4 + i), bl = 10 + 4 * fl, S = (x) => 'M' + f1(-122 + x * 24.4) + ' -212 C' + f1(-122 + x * 24.4 - bl * 1.2) + ' -180 ' + f1(-122 + x * 24.4 - bl * 1.6) + ' -130 ' + f1(-104 + x * 20.8) + ' -86';
    let s = inc('M0 -10 L0 -232', 7, 'gl') + inc('M4 -226 L196 -58 M-4 -226 L-206 -40 M-126 -214 L-150 -24 M126 -214 L160 -34', 1.7, 'gl') + inc('M-134 -216 C-60 -224 60 -224 134 -216', 7, 'gl');
    s += g('M-122 -213 C-60 -220 60 -220 122 -213 C' + f1(122 - bl) + ' -180 ' + f1(122 - bl * 1.6) + ' -130 104 -86 C60 -' + f1(96 - bl) + ' -60 -' + f1(96 - bl) + ' -104 -86 C' + f1(-122 - bl * 1.6) + ' -130 ' + f1(-122 - bl * 1.2) + ' -180 -122 -213 Z', sail);
    for (const [y0, y1] of [[-203, -196], [-104, -97]]) { const x = lerp(119, 105, (y0 + 213) / 127); s += '<path class="' + band + '" d="M' + f1(-x - bl) + ' ' + y0 + ' C-60 ' + (y0 - 6) + ' 50 ' + (y0 - 6) + ' ' + f1(x - bl) + ' ' + y0 + ' L' + f1(x - bl - 1) + ' ' + y1 + ' C50 ' + (y1 - 6) + ' -60 ' + (y1 - 6) + ' ' + f1(-x - bl + 1) + ' ' + y1 + ' Z"/>'; }
    let q = ''; for (let k = 1; k < 10; k++) q += S(k); s += inc(q, 1.2, seam) +'<circle class="gn" cx="' + f1(-1 - bl) + '" cy="-150" r="42"/><!--mark-->';
    for (let k = 0; k < 11; k++) { const x = -118 + k * 25, r = Math.sin(ow) * 17 * pull, l = Math.max(0, Math.cos(ow)) * 5 * pull; s += inc('M' + x + ' 4 L' + f1(x - 22 + r) + ' ' + f1(58 - l), 3.6, 'gl') + grp(x - 22 + r, 58 - l, 24 - r, g('M-3 -4 L3 -4 L5 14 L-5 14 Z')); }
    s += '<!--men-->' + (cheeks ? HULL.replace('class="gn"', 'class="r"') : HULL) +inc('M196 -46 L220 52', 5, 'gl') + g('M214 28 L228 30 L236 66 L220 62 Z') + '<!--rail-->';
    const dip = Math.sin(ow) * 4 * pull, men = Array.from({ length: 10 }, (_, k) => '<g transform="translate(' + f1(-108 + k * 25 + dip) + ' -15) rotate(' + f1(-6 + dip) + ') scale(-.4 .4)">' + '<path class="glaze" d="M-20 14 C-24 -8 -12 -20 2 -20 C16 -20 26 -8 22 14 Z"/>' + necked(head((k * 3 + i) % 8)) + '</g>').join('');
    const cap = captain && '<g transform="translate(-160 -21) rotate(' + f1(0.8 * fl) + ') scale(-.5 .5)">' + captain + '</g>';
    return kit(s).replace('<!--mark-->', () => '<g transform="translate(' + f1(-1 - bl) + ' -150) scale(-.98 .98)">' + mark + '</g>').replace('<!--men-->', () => men + cap).replace('<!--rail-->', () => rail.map((n, k) => '<g transform="translate(' + (-120 + k * 26) + ' -9) scale(' + f1(-0.215 * shields * 100) / 100 + ' ' + f1(0.215 * shields * 100) / 100 + ')">' + disc(n) + '</g>').join(''));
  }
  const little = ({ sail = 'g', band = 'rn' } = {}) => kit(inc('M-1 -4 V-25', 1.6, 'gl') + '<path class="' + sail + 'n" d="M-13 -24 C-4 -26 6 -26 12 -24 C15 -17 14 -12 10 -8 H-11 C-8 -13 -9 -18 -13 -24 Z"' + (sail === 'g' ? '' : ' style="stroke:var(--ground);stroke-width:1.2"') + '/><path class="' + band + '" d="M-10.4 -19 H13.4 L13.2 -15.4 H-9.6 Z"/><path class="gn" d="M18 1 C13 6 -9 6 -15 -3 C-18 -9 -16 -14 -12 -13 C-14 -10 -12 -6 -9 -5 L13 -5 L16 -8 L18 -4 L23 1 Z"/><path class="rn" d="M-11 -2 H14 V-.6 H-10 Z"/>');
  const dolphin = () => kit(g('M-62 4 C-46 -22 -10 -28 24 -18 C40 -14 52 -8 62 0 L84 -16 C82 -6 78 2 72 6 C80 12 82 20 82 26 L58 12 C34 20 -6 22 -34 14 C-46 12 -56 10 -78 10 C-76 6 -70 4 -62 4 Z') + g('M-6 -23 C2 -36 12 -42 24 -42 C18 -34 18 -26 20 -18 Z') + g('M-18 16 C-20 26 -14 32 -4 36 C-4 28 0 22 6 18 Z') + dot(-48, 1, 2.6, 'wd') + inc('M-74 8 C-50 6 -20 10 10 8 C34 6 50 4 60 4 M-38 -12 C-32 -4 -32 6 -36 13', 1.6));

  // ---------------------------------------------------------------- feet that stay where they are: the hip is put at hx, hy and the legs find their bend. A foot is [x, tilt (the heel off the ground), how high it is lifted]
  function stand(hx, hy, near, far) {
    const one = ([x, tilt = 0, lift = 0], off) => {
      const c = Math.cos(tilt * R), s = Math.sin(tilt * R), dx = x - hx - off, dy = -Math.max(-8 * s + 9 * c, 25 * s + 9 * c) - lift - hy, l = Math.min(128.6, Math.hypot(dx, dy)), a = Math.atan2(dx, dy) / R, up = Math.acos((68 * 68 + l * l - 61 * 61) / (2 * 68 * l)) / R, low = Math.acos((61 * 61 + l * l - 68 * 68) / (2 * 61 * l)) / R;
      return [a + up, up + low, tilt];
    };
    return { legs: [one(near, 3), one(far, -2)], hy };
  }
  // one of the men at play, any pose: q {hx, hy, near, far (as in stand), lean, head, armN, armF}; what: a drawing in his near hand
  function athlete(i, q, what = '') {
    const n = i % 8, [a, b] = q.armN, o = dir(a + b, 17);
    return '<g transform="translate(' + f1(q.hx) + ' 0)">' + body({ ...(q.legs ? { legs: q.legs, hy: q.hy } : stand(q.hx, q.hy, q.near, q.far)), lean: q.lean, head: q.head, armN: q.armN, handN: q.handN, shieldN: [o[0], o[1], 1, 'star'], armF: q.armF, handF: q.handF, spearF: q.spear ?? null, cloak: !!q.cloak, wind: q.wind ?? 0, sword: q.sword, sk: 0, look: {} }, { hd: q.who ? WHO(q.who) : head(n), shd: what, dress: q.who ? 0 : [0, 1, 2, 0, 2, 0, 2, 2][n], near: q.has, far: q.hasF, strap: q.who === 'odysseus', sun: q.who === 'achilles', blood: q.blood, face: q.face }) + '</g>';
  }
  const WHO = once((who) => grab(P[who](), 'class="hd"').replace(/<g class="hd"[^>]*>/, '<g class="hd">'));       // (the head of one of our people; call it as q.who)
  // running, as in a race on a vase: ph in cycles of two steps; gives the legs, how high the hip is, and the swing (-1 to 1) for the arms
  function running(ph, high = 1) {
    const one = (p) => { const s = Math.sin(p), c = Math.cos(p); return [16 + 46 * high * s, 14 + 82 * high * Math.pow(cl(c), 1.1) + 34 * cl(s) * cl(c + 0.45), s < 0 ? (c < 0.2 ? 52 * cl(-s * 1.2 - 0.1) : 44 * cl(c + 0.3)) : 24 * cl(c) - 8 * cl(s) * cl(-c)]; };
    const w = ph * 2 * Math.PI, legs = [one(w), one(w + Math.PI)], air = Math.pow(Math.abs(Math.sin(w + 0.5)), 3);
    return { legs, hy: FG.hipY(...legs) - 13 * high * air, swing: Math.sin(w) };
  }
  // soldier i (or q.who) running; mode 0 with both arms, 1 the near arm thrown up, 2 the far one. d: how far he has come (580 to a cycle), so that his feet don't slide
  function runner(i, { d = 0, high = 1, ph = d / (580 * high), mode = 0, lean = 15, t = 0, ...q } = {}) {
    const { legs, hy, swing: v } = running(ph, high), up = 6 * Math.sin(t * 9 + i);
    return athlete(i, { hx: 0, legs, hy, lean, head: -lean * 0.75 + 2 * v, armN: mode === 1 ? [146 + up, 22] : [4 - 48 * v, 84], armF: mode === 2 ? [150 + up, 18] : [10 + 48 * v, 84], ...q });
  }
  const between = (a, b, p) => (Array.isArray(a) ? Array.from({ length: Math.max(a.length, b.length) }, (_, i) => between(a[i] ?? 0, b[i] ?? 0, p)) : typeof a === 'number' ? lerp(a, b, p) : a);
  function moves(keys, t) {
    let i = 0; while (i < keys.length - 2 && t >= keys[i + 1][0]) i++;
    const [a, A] = keys[i], [b, B, pow] = keys[i + 1], x = Math.min(1, Math.max(0, (t - a) / (b - a))), p = pow ? x ** pow : x * x * (3 - 2 * x);
    return Object.fromEntries(Object.keys(A).map((k) => [k, between(A[k], B[k] ?? A[k], p)]));
  }
  // where that near hand holds it
  const held = (q, far = 54) => { const l = q.lean, v = dir(180 - l, 75), [a, b] = q.armN, S = [q.hx + v[0] - 15 * Math.cos(l * R), q.hy + v[1] - 15 * Math.sin(l * R)]; return add(add(S, dir(a, 41)), dir(a + b, far)); };       // (42: the hand itself)
  const DISCUS = kit('<circle class="w" r="18"/>' + '<circle class="gl" stroke-width="1.4" r="13.6"/>' + dot(0, 0, 3, 'gd'));

  // ---------------------------------------------------------------- the fight. s: seconds since the blow (before it: below 0); t: the time
  const seg = (t, a, b) => cl((t - a) / (b - a)), two = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), turned = (r, svg, y = 0) => grp(0, y, r, svg);
  // the spear over the shoulder (p 0; back 1: farther back), and over the rim of the shield into the next man (p 1): goes into soldier, trojan or hector
  const stab = (p, back = 0) => ({ arm: two([118 + 8 * back, 72 + 14 * back], [97, 10], p), lean: lerp(-2 - 5 * back, 15, p), head: lerp(0, -8, p), spear: two([5, 130, 150], [8, 130, 150], p), armN: two([20, 80], [30, 74], p) });
  // who stands against him: his head flies back, his knees give, he goes over backwards; the shield stays on his arm. He lies at 0.61. o.trojan: a man of Troy
  const DOWN = [
    [-0.02, { ...stand(0, -116, [34], [-42]), lean: 9, head: -4, arm: [114, 72], armN: [22, 78], sp: 6, rot: 0, dy: 0 }], [0.13, { ...stand(0, -109, [32], [-42]), lean: -24, head: -24, arm: [150, 20], armN: [58, 58], sp: -48, rot: 0, dy: 0 }, 0.7],
    [0.36, { legs: [[46, 70, 10], [10, 44, 10]], hy: -120, lean: -14, head: -22, arm: [172, 12], armN: [42, 46], sp: -48, rot: -44, dy: -14 }],
    [0.61, { legs: [[62, 112, 4], [6, 14, 30]], hy: -122, lean: 0, head: -14, arm: [152, 14], armN: [24, 50], sp: -48, rot: -87, dy: -24 }, 1.5],
    [0.71, { legs: [[58, 104, 4], [8, 16, 30]], hy: -122, lean: 0, head: -4, arm: [146, 18], armN: [27, 50], sp: -48, rot: -82, dy: -26 }], [0.84, { legs: [[62, 112, 4], [6, 14, 30]], hy: -122, lean: 0, head: -14, arm: [154, 12], armN: [24, 50], sp: -48, rot: -87, dy: -24 }],
  ];
  const LOST = (() => { const q = DOWN[1][1], l = q.lean, v = dir(180 - l, 75); return add(add([v[0] + 15 * Math.cos(l * R), q.hy + v[1] + 15 * Math.sin(l * R)], dir(q.arm[0], 41)), dir(q.arm[0] + q.arm[1], 42)); })();       // where his hand lets go of his spear
  function slain(i, s, { t = 0, trojan: troy = false } = {}) {
    const q = moves(DOWN, s), sway = s < 0 ? Math.sin(t * 5 + i) : 0, has = s < 0.13, p = seg(s, 0.13, 0.66), at = two(LOST, [-70, -5], p);
    const man = (troy ? trojan : soldier)(i, { m: 0, t, legs: q.legs, hy: q.hy, lean: q.lean + 2 * sway, head: q.head, arm: [q.arm[0] - 7 * sway, q.arm[1] - 9 * sway], armN: q.armN, spear: [q.sp, 120, 165], bare: !has });
    return (has ? '' : kit(FG.spear(at[0], at[1] - 70 * Math.sin(Math.PI * p), lerp(-48, -181, p), 120, 165))) + turned(q.rot, man, q.dy);
  }
  // who has thrown his shield away: he backs off (facing left), turns, gets as far as his second step, and falls on his face
  const PRONE = [
    [0.11, { lean: -15, head: -22, armN: [150, 18], armF: [168, 8], legs: [[34, 26, 0], [-24, 44, 34]], hy: -122, rot: 6, dy: 0 }, 0.7],
    [0.36, { lean: -6, head: -16, armN: [140, 14], armF: [122, 24], legs: [[4, 40, 30], [-18, 54, 44]], hy: -120, rot: 50, dy: -10 }],
    [0.61, { lean: 0, head: -8, armN: [158, 14], armF: [118, 62], legs: [[-3, 12, 66], [-12, 26, 70]], hy: -122, rot: 88, dy: -17 }, 1.5],
  ];
  function fleeing(i, s, { t = 0 } = {}) {
    const c = seg(s, -0.52, -0.34), n = seg(s, -0.36, 0), h = Math.sin(t * 6 + i), wide = (k, svg) => '<g transform="scale(' + k.toFixed(3) + ' 1)">' + svg + '</g>';
    if (s < -0.43) return wide(-Math.max(0.42, 1 - 1.8 * c), athlete(i, { hx: -4, hy: -124 - 2 * h, near: [16], far: [-26, 6 + 6 * h], lean: -9, head: 6, armN: [70 + 5 * h, 62], armF: [84 - 5 * h, 58], handN: 'open', handF: 'open' }));
    const { legs, hy, swing: v } = running(0.62 + 0.62 * n, 0.85), q = moves([[-0.01, { legs, hy, lean: 17, head: -10, armN: [4 - 60 * v, 80], armF: [14 + 60 * v, 80], rot: 0, dy: 0 }], ...PRONE], s);
    return wide(Math.max(0.42, 2.2 * c - 0.9), turned(q.rot, athlete(i, { hx: 0, ...q, handN: 'open', handF: 'open', face: s < 0.1 ? -1 : 1 }), q.dy));
  }
  // a man goes down on one knee with his shield: he puts one foot back, and his weight goes down on it. p from 0 (he stands as CAST.soldier(i, { stand: true }) does) to 1
  // (he kneels as CAST.soldier(i), who then takes his place: CAST.settles); from 1 to 0 he gets up. far: he comes walking, and has still so far to go before p begins (below 0:
  // he has got up, and gone so far; 0: he stands in that step)
  const WIDE = { hx: -10, hy: -130, near: [42, 0, 0], far: [-46, 8, 0], lean: 1, head: 0 };
  const LOWER = [[0.34, { hx: -2, hy: -119, near: [42, 0, 0], far: [-60, 34, 12], lean: 11, head: -5 }], [0.72, { hx: -8, hy: -93, near: [42, 0, 0], far: [-78, 58, 0], lean: 12, head: -7 }], [1, { hx: -14, hy: -82, near: [42, 0, 0], far: [-80, 66, 0], lean: 1, head: 0 }]];
  const REACHES = (() => { let d = 0, a = -99; for (let i = 0; i < 100; i++) { const [n, f] = FG.walk(phase(i / 100 * stride), 1), k = n[0] - f[0]; if (k > a) { a = k; d = i / 100 * stride; } } return d; })();       // where in his step his near foot is farthest forward
  const STEP = (() => { const legs = FG.walk(phase(REACHES), 1), hy = FG.hipY(...legs), foot = (l, off) => { const [x, y] = FG.legGeo(l).A, c = Math.cos(l[2] * R), s = Math.sin(l[2] * R); return [x + off, l[2], Math.max(0, -Math.max(-8 * s + 9 * c, 25 * s + 9 * c) - hy - y)]; }; return { hx: 0, hy, near: foot(legs[0], 3), far: foot(legs[1], -2), lean: 4, head: 0 }; })();      // and how he stands then, as stand() wants it
  function kneels(i, p, { t = 0, far, low = 0 } = {}) {                  // (low: how far his head hangs)
    if (far) return soldier(i, { d: REACHES - far, t, bare: true, arm: [-30, 62], ...(low ? { head: low } : {}) });
    const q = moves([[0, far == null ? WIDE : STEP], ...LOWER], p);
    return '<g transform="translate(' + f1(q.hx) + ' 0)">' + soldier(i, { ...stand(q.hx, q.hy, q.near, q.far), lean: q.lean, head: q.head + low, m: 0, t, bare: true, arm: [-30, 62] }) + '</g>';
  }
  // puts a body in the place of figure k of a scene (its own drawing is hidden); '' gives the figure back. It gives the group, for its eye (shut 0 to 1)
  function whole(w, k, svg, shut = 0) {
    const e = w.el[k]; let n = e.querySelector('.whole'); if (!n) { if (!svg) return null; n = document.createElementNS('http://www.w3.org/2000/svg', 'g'); n.setAttribute('class', 'whole'); e.append(n); }
    n.innerHTML = svg || ''; [...e.children].forEach((c) => { if (c !== n) c.style.display = svg ? 'none' : ''; });
    if (shut) n.querySelector('.hd .open')?.setAttribute('transform', 'translate(18 -30) scale(1 ' + Math.max(0.12, 1 - shut).toFixed(3) + ') translate(-18 30)');
    return n;
  }

  // ---------------------------------------------------------------- a horse at pasture: up 0 its mouth is in the clover, 1 its head is raised
  const HHEAD = (c, li, ear) => g('M-2 -9 L-5 -26 L5 -14 Z', c) + g('M-13 2 C-12 -10 -4 -15 6 -14 C15 -12 20 -6 25 2 L48 32 C53 39 51 46 44 47 L37 45.6 C33 43 32 39 29 35 C24 31 20 30 13 29 C4 28 -6 22 -9 14 Z', c) + grp(8, -11, ear, g('M-4 -1 L-3 -19 L5 1 Z', c)) + inc('M8 -11 C1 -2 1 12 9 21 C14 26 22 26 27 24', 1.4, li) + inc('M27 8 L36 20 M40 28 q3 1 4 4 M34.6 42 L42 38.6', 1.3, li) + FG.eyeM(18, 5, 0.85, li, c === 'w' ? 'gd' : 'ic');
  function grazer({ t = 0, i = 0, c = 'g', mane = 'r', up = 0, chew = 1 } = {}) {
    const li = c === 'w' ? 'gl' : 'i', ml = mane === 'w' ? 'gl' : 'i', jaw = chew * Math.sin(t * 7.4 + i), sw = Math.sin(t * 1.3 + i * 2), a = lerp(41 + 2.4 * Math.sin(t * 0.9 + i), -64 + 1.6 * Math.sin(t * 1.1 + i), up), B = [70, -142], P = add(B, [Math.cos(a * R) * lerp(114, 99, up), Math.sin(a * R) * lerp(114, 99, up)]), m = [lerp(B[0], P[0], 0.5) + lerp(9, -2, up), lerp(B[1], P[1], 0.5) - lerp(11, 0, up)];
    const O = [[-116, -150], [-104, -168], [-76, -172], [-40, -160], [0, -157], [36, -162], [62, -173], [86, -162], [104, -140], [94, -108], [66, -98], [30, -98], [-10, -104], [-46, -110], [-74, -100], [-104, -102], [-120, -126]], BD = curve(O, 1);
    const neck = limb([[B[0], B[1], 31, 30], [...m, 19, 20], [P[0], P[1], 12, 14]]), whisk = Math.max(0, Math.sin(t * 2.3 + i * 3)) ** 6, T0 = [-112, -152], k = 10 * sw + 34 * whisk;
    const tail = limb([[...T0, 6, 5], [T0[0] - 15, T0[1] - 2, 7, 7], [T0[0] - 24 - k * 0.3, T0[1] + 24, 9, 9], [T0[0] - 25 - k * 0.8, T0[1] + 60 - whisk * 6, 9, 8], [T0[0] - 23 - k * 1.3, T0[1] + 100 - whisk * 20, 2, 2]]);
    let s = g(tail.d, mane); for (const q of [-0.55, 0, 0.55]) s += tail.line([[0.1, q * 0.6], [0.4, q], [0.7, q], [0.95, q * 0.4]], 1.2, ml);
    s += FG.hleg([-78, -118], [3, -20, 6], 1, 0, c) + FG.hleg([72, -112], [lerp(16, 4, up), lerp(12, 0, up), 6], 1, 1, c) + g(BD, c) + FG.hleg([-88, -118], [10, -10, 6], 1, 0, c) + FG.hleg([84, -112], [lerp(-7, 2, up), lerp(-9, 0, up), 4], 1, 1, c) + g(neck.d, c) + g(BD, c + 'n') + g(neck.d, c + 'n');
    s += inc(curve([[64, -172], [46, -150], [46, -126], [58, -106]]) + curve([[-56, -166], [-46, -144], [-54, -118], [-66, -104]]) + curve([[-92, -160], [-82, -146], [-84, -130]]), 1.8, li) + inc(curve([[-34, -120], [-6, -114], [22, -110]]) + curve([[-28, -128], [-4, -123], [20, -119]]) + curve([[-22, -136], [0, -132], [18, -128]]) + curve([[96, -138], [88, -124], [86, -112]]) + curve([[-110, -128], [-104, -108]]) + curve([[-64, -112], [-70, -96]]) + curve([[62, -112], [68, -98]]), 1.3, li) + neck.line([[0.3, -0.45], [0.6, -0.35], [0.88, -0.4]], 1.3, li);
    const hair = []; for (let n = 0; n <= 14; n++) hair.push(neck.at(0.1 + 0.88 * n / 14, 0.62)); const top = []; for (let n = 14; n >= 0; n--) top.push(neck.at(0.1 + 0.88 * n / 14, n % 2 ? 1.22 : 1.42));
    s += g(poly([...hair, ...top], 1), mane); let q = ''; for (let n = 1; n < 14; n++) q += poly([neck.at(0.1 + 0.88 * n / 14, 1.2), neck.at(0.1 + 0.88 * (n - 0.5) / 14, 0.72)]); s += inc(q, 1.2, ml);
    return kit(s + grp(P[0], P[1] + 3, lerp(43, 2, up) + 2.2 * jaw * (1 - 0.5 * up), HHEAD(c, li, 7 * Math.sin(t * 3.1 + i) * whisk), 1));
  }
  // ---------------------------------------------------------------- cattle at pasture, as on the vases with Geryon's herd: heavy neck with its folds, dewlap, hip bones, cloven hooves
  //   BODY.cow({ t, i, c: 'g' black, 'w' white, 'q' dark red, up: 0 grazes, 1 its head is raised, bull, calf })
  const CHEAD = (c, li, ear, horn, H) => grp(-3, -9, 0, horn ? g('M4 -4 C-2 -16 -2 -32 10 -44 C16 -50 24 -52 32 -50 C22 -46 14 -38 13 -26 C12 -18 15 -10 16 -3 Z', H) : '') +
    g('M-15 -4 C-14 -15 -4 -20 8 -19 C20 -18 30 -12 42 -8 C52 -6 61 -3 63 5 C65 14 59 21 50 21.4 C44 21.6 40 19 35 18.6 C28 21 20 25 10 25 C-4 25 -16 12 -15 -4 Z', c) +
    grp(-7, -8, ear, g('M3 -4 C-8 -14 -22 -17 -33 -12 C-27 -2 -12 5 1 5 Z', c) + inc('M-4 -2 C-12 -6 -19 -9 -26 -9', 1.1, li)) + (horn ? grp(-6, -8, 0, g('M2 -6 C-9 -16 -13 -34 -4 -48 C1 -56 9 -60 18 -59 C9 -53 4 -43 5 -31 C6 -20 11 -13 14 -7 Z', H)) : '') +
    inc('M61 13 C55 15.6 49 15 43 11.6 M41 -7 C36 0 36 10 41 18', 1.4, li) + inc('M17 24 C24 17 24 7 17 0 M-2 -17 q7 5 15 3 M56 1.4 q4 .6 4 4', 1.3, li) + FG.eyeM(16, -5.5, 0.95, li, c === 'w' ? 'gd' : 'ic') + inc('M8 -13 q8 -4.6 16 .6', 1.3, li);
  const cleg = (H, a, fore, c) => {
    const li = c === 'w' ? 'gl' : 'i', U = fore ? 44 : 50, D = fore ? 40 : 44, K = add(H, dir(a[0], U)), F = add(K, dir(a[1], D)), E = add(F, dir(a[2], 7));
    const L = limb([[...H, fore ? 21 : 27, fore ? 18 : 27], [lerp(H[0], K[0], .5), lerp(H[1], K[1], .5), fore ? 13.4 : 19, fore ? 12 : 13], [...K, fore ? 8.4 : 9.6, fore ? 8.8 : 7.6], [lerp(K[0], F[0], .34), lerp(K[1], F[1], .34), 6.2, 5.8], [lerp(K[0], F[0], .84), lerp(K[1], F[1], .84), 5.8, 5.6], [...F, 7.6, 6.8], [...E, 6.4, 6.6]]);
    return grp(E[0], E[1], 0, g('M-8 -3 L8 -4 C12 1 14 6 14 11 L2.6 11 L1.4 5 L0 11 L-9 11 Z', c === 'w' ? 'gd' : c) + inc('M-8.4 .6 L9.6 -.4', 1.2, c === 'w' ? 'gl' : 'i')) + g(L.d, c) + L.line([[.5, -.75], [.545, 0], [.51, .75]], 1.2, li) + L.line([[.62, -.15], [.74, -.2], [.86, -.05]], 1, li) + inc(poly([L.at(.93, -.8), L.at(.93, .8)]), 1.1, li);
  };
  function cow({ t = 0, i = 0, c = 'g', up = 0, bull = 0, calf = 0, step = 0 } = {}) {
    const li = c === 'w' ? 'gl' : 'i', horn = c === 'w' ? 'g' : 'w', sw = Math.sin(t * 1.1 + i * 2.1), whisk = Math.max(0, Math.sin(t * 1.7 + i * 2.6)) ** 5, jaw = Math.sin(t * 5.6 + i * 1.7), br = 1.2 * Math.sin(t * 1.5 + i);
    const O = [[-121, -132], [-120, -152], [-104, -165], [-84, -163], [-52, -156], [-14, -154], [22, -159 - 5 * bull], [52, -168 - 9 * bull], [78, -160 - 6 * bull], [98, -138], [101, -112], [90, -88], [62, -76], [22, -71 + br], [-28, -73 + br], [-60, -84], [-90, -90], [-119, -110]], BD = curve(O, 1);
    // the neck: from the shoulder down to the grass, or up
    const a = lerp(38 + 1.6 * Math.sin(t * .8 + i), -34 + 2 * Math.sin(t * .9 + i), up), B = [62, -121 - 5 * bull], len = lerp(91, 102, up), P = add(B, [Math.cos(a * R) * len, Math.sin(a * R) * len]), m = [lerp(B[0], P[0], .52) + lerp(9, 2, up), lerp(B[1], P[1], .52) - lerp(10, 2, up)];
    const thick = bull ? 1.16 : 1, neck = limb([[...B, 36 * thick, 36], [...m, 28 * thick, 29], [...P, 18, 17]]);
    // the dewlap hangs from the throat to the brisket and swings
    const q = 3 * Math.sin(t * 1.9 + i), th = neck.at(.86, -1), mid = neck.at(.45, -1), lap = calf ? '' : curve([neck.at(.95, -.6), th, [mid[0] + lerp(-3, 4, up) + q * .5, mid[1] + 13 + 4 * bull], [lerp(72, 92, up) + q, -70], [lerp(56, 72, up), -74], [lerp(62, 66, up), lerp(-116, -90, up)]], 1);
    const T0 = [-119, -150], sx = 8 * sw + (bull ? 14 : 30) * whisk, tail = limb([[...T0, 6, 5], [T0[0] - 9, T0[1] + 14, 4.4, 4.4], [T0[0] - 11 - sx * .25, T0[1] + 50, 3.4, 3.4], [T0[0] - 9 - sx * .8, T0[1] + 86 - 8 * whisk, 3, 3]]), Te = [T0[0] - 9 - sx * .8, T0[1] + 86 - 8 * whisk], ta = Math.atan2(sx * .55, 40) / R;
    let s = cleg([-74, -108], [5 + 8 * step, -13 + 4 * step, 4], 0, c) + cleg([64, -102], [-9 - 6 * step, 5, 3], 1, c);
    s += g(tail.d, c) + grp(Te[0], Te[1] - 3, ta, g('M-5 0 C-9 12 -8 24 -1 34 C6 24 8 12 5 0 Z', c === 'w' ? 'g' : c) + inc('M-1 5 C-2.6 14 -2 22 -.8 29', 1, 'i'));
    if (!bull && !calf) s += g('M-62 -84 C-66 -68 -54 -58 -40 -60 C-28 -62 -24 -72 -26 -80 Z', c) + inc('M-52 -60 l-1.6 7 M-40 -59.6 l.4 7', 3, c === 'w' ? 'gl' : 'i');
    s += g(BD, c) + cleg([-90, -110], [-6 - 8 * step, -10, 4], 0, c) + cleg([80, -102], [8 + 8 * step, -4 - 5 * step, 3], 1, c);
    if (lap) s += g(lap, c);
    s += g(neck.d, c) + g(BD, c + 'n') + (lap ? g(lap, c + 'n') : '') + g(neck.d, c + 'n');
    // cut lines: shoulder, hip bone, thigh, ribs, folds of the neck and of the dewlap
    s += inc(curve([[58, -164], [40, -140], [40, -112], [54, -88]]) + curve([[-104, -162], [-86, -150], [-88, -134], [-102, -128]]) + curve([[-58, -152], [-46, -128], [-56, -102], [-74, -92]]), 1.9, li);
    s += inc([0, 1, 2, 3].map((k) => curve([[-30 + 15 * k, -136 + k], [-24 + 15 * k, -114], [-31 + 15 * k, -92]])).join(''), 1.25, li) + inc(curve([[70, -108], [80, -96], [80, -82]]) + curve([[54, -150], [66, -134], [66, -118]]), 1.3, li);
    for (const k of [.34, .47, .6, .73]) s += neck.line([[k, .62], [k + .05, .1], [k + .015, -.62]], 1.25, li);
    if (lap) s += (up > .5 ? inc(curve([[86 + q * .6, -80], [mid[0] - 2, mid[1] + 5], neck.at(.8, -.86)]) + curve([[78 + q * .4, -80], [mid[0] - 10, mid[1] + 1], neck.at(.72, -.8)]), 1.2, li) : inc(curve([[70 + q * .5, -80], [mid[0] - 1, mid[1] + 3], neck.at(.78, -.8)]), 1.2, li));
    s += grp(P[0], P[1] + 2, lerp(58, 14, up) + 1.6 * jaw * (1 - .6 * up), CHEAD(c, li, 8 * whisk + 3 * sw, calf ? 0 : 1, horn), calf ? 1.1 : bull ? 1.12 : 1.04);
    const svg = kit(s.replace(/class="(q)"/g, 'class="mantle" style="fill:#7A2416;' + INK + '"').replace(/class="(qn)"/g, 'class="mantle" style="fill:#7A2416"'));
    return calf ? '<g transform="scale(.56)">' + svg + '</g>' : svg;
  }
  // clover: n stems, from x 0 on; near ones are pulled when a horse eats (pull 0 to 1)
  function clover(n, seed = 0, t = 0, step = 13) {
    let s = ''; const h = (k, j) => { const x = Math.sin((k + seed * 17) * 91.7 + j * 47.3) * 43758.5453; return x - Math.floor(x); };
    for (let k = 0; k < n; k++) {
      const x = k * step + 7 * h(k, 1), y = -(17 + 19 * h(k, 2)), b = 5 * (h(k, 3) - 0.5) * 2 + 1.8 * Math.sin(t * 1.7 + k * 0.8 + seed), X = x + b;
      s += inc('M' + f1(x) + ' 0 Q' + f1(x) + ' ' + f1(y / 2) + ' ' + f1(X) + ' ' + f1(y), 1.9, 'gl');
      if (k % 4 === 2) { s += '<circle class="w" cx="' + f1(X) + '" cy="' + f1(y - 3) + '" r="5.4"/>' + inc('M' + f1(X - 3) + ' ' + f1(y - 5) + 'l1.4 4 M' + f1(X) + ' ' + f1(y - 6.6) + 'v5 M' + f1(X + 3) + ' ' + f1(y - 5) + 'l-1.4 4', 0.9, 'gl'); } else for (const d of [-125, 0, 125]) { const v = dir(180 + d, 5.4); s += '<circle class="g" cx="' + f1(X + v[0]) + '" cy="' + f1(y + v[1]) + '" r="4.6"/>'; }
    }
    return kit(s);
  }
  // ---------------------------------------------------------------- a chariot out of use, under its cloth, its pole on the ground (the pole to the right)
  function covered({ t = 0, i = 0 } = {}) {
    let sp = ''; for (let k = 0; k < 4; k++) sp += '<g transform="rotate(' + (k * 90 + 20 + i * 30) + ')">' + g('M-3 -8 L-5.4 -47 L5.4 -47 L3 -8 Z') + inc('M-3.4 -40 L3.4 -40 M-3 -36 L3 -36', 1.2) + '</g>';
    const w = (k) => 2.4 * Math.sin(t * 1.5 + k * 0.9 + i), hem = [], X0 = -80, X1 = 74, N = 14; for (let k = N; k >= 0; k--) hem.push([lerp(X0, X1, k / N) + w(k), -41 + 6 * Math.sin(k / N * Math.PI) + (k % 2 ? 7 : 0) + 0.5 * w(k + 3)]);
    const top = [[X0, -46], [-73, -76], [-66, -92], [-48, -100], [-26, -108], [-6, -124], [8, -144], [30, -149], [52, -140], [61, -112], [68, -80], [X1, -46]], in2 = (a, b, k) => 'M' + a[0] + ' ' + a[1] + ' Q' + (a[0] + k) + ' ' + (a[1] + b[1]) / 2 + ' ' + f1(b[0] + w(b[0])) + ' ' + b[1];
    let s = inc('M20 -50 C70 -46 130 -20 196 -5', 9, 'cs') + inc('M20 -50 C70 -46 130 -20 196 -5', 6, 'gl') + inc('M186 -18 L200 8', 5, 'gl') + grp(-6, -52, 0, '<circle class="cs" stroke-width="15" r="47.5"/><circle class="gl" stroke-width="9.6" r="47"/><circle class="i" stroke-width="1.4" r="47"/>' + sp + '<circle class="g" r="11"/><circle class="i" stroke-width="1.4" r="7"/>' + dot(0, 0, 2.6));
    s += g(poly([...spl(top), ...hem], 1), 'w') + inc(in2([-62, -92], [-60, -52], -5) + in2([-40, -102], [-38, -50], 4) + in2([-12, -120], [-19, -48], 6) + in2([8, -142], [4, -46], -4) + in2([26, -148], [24, -46], 5) + in2([46, -142], [46, -47], 6) + in2([58, -118], [62, -50], 3), 1.5, 'gl');
    const band = hem.slice().reverse().map(([x, y], k) => [x, y - 14 - (k % 2 ? 7 : 0)]); s += inc(poly(band), 6.4, 'rl') + band.filter((_, k) => k % 2).map(([x, y]) => dot(x, y, 1.6, 'wd')).join('') + inc(poly(band.map(([x, y]) => [x, y - 5])) + poly(band.map(([x, y]) => [x, y + 5])), 1.1, 'gl');
    return kit(s + inc('M-70 -84 C-30 -92 -10 -104 10 -128 M10 -128 C26 -136 44 -132 58 -118', 1.2, 'gl') + FG.rosette(30, -112, 8, 'rd') + FG.rosette(-34, -80, 7, 'rd'));
  }
  // ---------------------------------------------------------------- a ship drawn up on the sand, its bow to the left: propped, the mast taken down, the shields still on the rail (feet of the picture: the sand)
  function beached({ rail = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], props = true } = {}) {
    let s = inc('M-150 -30 L252 -74', 10, 'cs') + inc('M-150 -30 L252 -74', 6.4, 'gl') + inc('M172 -62 L176 -20 M164 -78 L172 -62 L184 -78', 5, 'gl');
    s += g('M-104 -46 C-60 -60 60 -74 128 -72 C134 -66 134 -58 128 -53 C60 -50 -50 -36 -102 -30 C-108 -34 -108 -42 -104 -46 Z', 'w') + inc('M-96 -40 C-40 -52 60 -64 124 -64 M-92 -34 C-40 -44 60 -56 122 -58', 1.1, 'gl') + inc([-78, -46, -14, 18, 50, 82, 110].map((x) => { const y = -36 - (x + 104) * 0.105; return 'M' + (x - 3) + ' ' + f1(y - 14) + ' L' + (x + 3) + ' ' + f1(y + 8); }).join(' '), 3.4, 'rl');
    s += HULL; if (props) for (const x of [-128, -44, 44, 126]) { const d = x < 0 ? -20 : 20; s += inc('M' + x + ' 8 L' + (x + d) + ' 33', 9, 'cs') + inc('M' + x + ' 8 L' + (x + d) + ' 33', 6, 'gl'); }
    return '<g transform="translate(0 -33)">' + kit(s + '<!--rail-->').replace('<!--rail-->', () => rail.map((n, k) => '<g transform="translate(' + (-120 + k * 26) + ' -9) scale(-.21 .21)">' + disc(n) + '</g>').join('')) + '</g>';
  }
  // the same as small as a leaf, for the many behind it
  const hulk = () => kit(inc('M12 -8 L-20 -12.6', 1.5, 'gl') + '<path class="gn" d="M-18 1 C-13 6 9 6 15 -3 C18 -9 16 -14 12 -13 C14 -10 12 -6 9 -5 L-13 -5 L-16 -8 L-18 -4 L-23 1 Z"/><path class="rn" d="M11 -1.4 H-14 V0 H10 Z"/>' + [-9.6, -5.6, -1.6, 2.4, 6.4].map((x) => '<circle class="wn" cx="' + x + '" cy="-5" r="1.5"/>').join('') + inc('M-9 4 L-11 7.4 M6 4 L8.4 7.4', 1.3, 'gl'));

  // ---------------------------------------------------------------- Achilles on the sand, his back to us, his head to the left; b is his breath, -1 to 1 (only his back moves)
  function achilles({ b = 0, t = 0 } = {}) {
    const FAIR = 'class="hair" style="fill:#F2D384;' + INK + '"', Q = (x, y) => [x, y + 3.4 * b * Math.exp(-(((x + 46) / 40) ** 2)) * y / 66], C = (...a) => curve(a.map((q) => Q(...q))), at = (P) => P.map(([x, y, w, v]) => [...Q(x, y), w, v ?? w]);
    const lower = limb(at([[-74, -13, 12], [-98, -11, 9.6], [-120, -8, 7.6], [-138, -8, 7.4], [-156, -6, 4.8]]));
    let s = grp(-162, -5.4, 82, FG.hand('open', 'g'), 0.92) + g(lower.d) + lower.line([[0.56, 0.4], [0.72, 0.5], [0.9, 0.3]], 1.2);
    // the feet, one on the other
    s += g('M118 -23 C132 -24 141 -27 146 -34 C152 -37 158 -32 156 -23 C154 -14 144 -10 118 -10 Z') + g('M116 -12 C132 -12 146 -15 153 -18 C161 -18 163 -8 157 -3 C150 0 134 0 116 0 Z') + inc('M151 -34 C150 -26 146 -19 138 -16 M158 -15 C156 -9 150 -5 142 -4 M126 -21 q5 5 2 10', 1.2);
    // the back: neck, shoulders, waist
    s += g(C([-104, -44], [-92, -50], [-84, -58], [-74, -68], [-60, -72], [-45, -65], [-28, -52], [-12, -43], [4, -46], [26, -56], [46, -44], [50, -20], [44, -1], [0, 0], [-40, 0], [-68, -1], [-84, -6], [-94, -18], [-104, -26]) + 'Z');
    s += inc(C([-92, -30], [-74, -33], [-56, -32], [-36, -26], [-16, -23], [2, -25]), 1.9) + inc(C([-75, -42], [-66, -51], [-53, -52], [-46, -45], [-49, -38], [-60, -37], [-67, -39]) + C([-78, -22], [-70, -12], [-56, -9], [-47, -14], [-48, -22], [-58, -26]), 1.6);
    s += inc(C([-42, -57], [-34, -47], [-32, -38]) + C([-34, -52], [-26, -43], [-24, -35]) + C([-40, -8], [-32, -13], [-29, -19]) + C([-30, -7], [-23, -12], [-20, -17]) + C([-14, -41], [-9, -34], [-10, -28]) + C([-12, -6], [-7, -12], [-9, -18]), 1.2) + [[-2, -32], [-2, -17]].map((q) => dot(...Q(...q), 1.5)).join('');
    // the red cloak over his hips and legs; his arm lies on it, the hand closed
    const hem = []; for (let k = 0; k <= 24; k++) hem.push([lerp(130, -22, k / 24), (k % 2 ? 7 : 2) + 1.4 * Math.sin(k * 1.3)]);
    s += g(poly([...spl([Q(-6, -45), Q(6, -52), [20, -62], [34, -64], [48, -57], [62, -46], [78, -43], [94, -41], [110, -33], [126, -25], [134, -16], [132, 0]]), ...hem, ...spl([[-22, 0], [-18, -14], [-13, -30], Q(-6, -45)])], 1), 'r');
    s += inc(curve([[47, -30], [70, -24], [98, -20], [131, -15]]) + curve([[22, -52], [40, -50], [52, -40], [50, -29], [36, -21], [18, -20]]), 1.9, 'gl');       // (one leg on the other, and the seat)
    s += inc(curve([[2, -45], [10, -34], [8, -20], [-4, -8]]) + curve([[12, -50], [22, -38], [22, -28]]) + curve([[60, -44], [78, -36], [100, -31], [124, -23]]) + curve([[74, -41], [92, -36], [108, -30]]) + curve([[30, -14], [54, -15], [84, -11], [118, -8]]) + curve([[8, -10], [24, -6], [34, 2]]) + curve([[44, -9], [58, -5], [66, 3]]) + curve([[74, -7], [88, -3], [94, 3]]) + curve([[-8, -4], [0, -1], [4, 4]]), 1.3, 'gl');
    const edge = [Q(-4, -46), [-9, -31], [-14, -15], [-18, 1]]; s += inc(curve(edge), 7.6, 'gl') + inc(curve(edge), 5.4, 'wl') + spl(edge, 3).map(([x, y]) => dot(x, y, 1.3, 'rd')).join('');
    const arm = limb(at([[-63, -57, 11.5], [-48, -55, 10.6], [-30, -49, 7.6], [-16, -48, 8], [5, -51, 5]])); s += g(arm.d) + arm.line([[0.06, 0.6], [0.2, 0.5], [0.34, 0.3]], 1.3) + arm.line([[0.1, -0.5], [0.22, -0.55], [0.36, -0.3]], 1.2) + arm.line([[0.62, 0.4], [0.76, 0.3], [0.9, 0.2]], 1.1) + grp(...Q(11, -52), -80, FG.hand('fist', 'g'), 0.95) + arm.line([[0.95, -0.9], [0.955, 0], [0.95, 0.9]], 1.5);
    // his fair hair: the crown to the left, the red band, and the locks that fall over his neck to the sand
    const wind = (k) => 1.5 * Math.sin(t * 1.2 + k), lock = (P, k) => { const q = P.map(([x, y], j) => { const z = Q(x, y), w = (j % 2 ? 2.2 : -2.2) * (j > 0) + (j / P.length) * wind(k); return [z[0] + w, z[1], [6.4, 6.6, 6, 4.8, 1.6][j]]; }), l = limb(q); return '<path ' + FAIR + ' d="' + l.d + '"/>' + l.line([[0.04, -0.3], [0.4, -0.2], [0.94, 0]], 1, 'gl') + l.line([[0.08, 0.35], [0.45, 0.4], [0.86, 0.3]], 1, 'gl'); };
    s += lock([[-116, -52], [-98, -52], [-82, -44], [-72, -30], [-68, -13]], 0) + lock([[-116, -22], [-116, -13], [-121, -4], [-124, 3], [-129, 9]], 5) + lock([[-117, -46], [-101, -44], [-89, -32], [-82, -14], [-79, 4]], 1) + lock([[-117, -28], [-110, -18], [-108, -7], [-110, 3], [-111, 12]], 4) + lock([[-117, -38], [-105, -32], [-97, -19], [-94, -5], [-95, 9]], 2);
    s += '<path ' + FAIR + ' d="M-112 -62 C-128 -66 -144 -56 -145 -40 C-145 -25 -132 -13 -115 -14 C-107 -28 -106 -46 -112 -62 Z"/>' + inc('M-116 -60 C-129 -60 -139 -51 -139 -39 C-139 -28 -130 -19 -118 -18 M-116 -54 C-126 -53 -133 -47 -133 -39 C-133 -31 -127 -25 -118 -24 M-115 -47 C-122 -46 -127 -43 -127 -39 C-127 -34 -122 -31 -116 -31 M-114 -40 L-121 -39', 1.1, 'gl');
    s += inc('M-112 -63 C-104 -48 -105 -28 -114 -13', 7.6, 'gl') + inc('M-112 -62 C-104 -48 -105 -28 -114 -14', 5.2, 'rl') + [[-109.4, -57], [-107, -49], [-106.3, -40], [-107, -31], [-109, -23]].map(([x, y]) => dot(x, y, 1.2, 'wd')).join('');
    return kit(s);
  }

  // ---------------------------------------------------------------- Chryses' daughter on her feet: her own drawing, without its gown, its foot and its plait, which are drawn new for every picture
  const maid = (() => {
    const { fill, line } = { fill: (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>', line: (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>' };
    const RAD = Math.PI / 180, n1 = (x) => x.toFixed(2), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), mix2 = (a, b, p) => a.map((v, i) => mix(v, b[i], p)), EDGE = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round';
    const YOUNG = (o) => window.CAST.chryseis(o).replace('<g class="open">', '<g class="low" style="opacity:0">' + line('M8.6 -28.9 C13.5 -24.6 21.7 -24.6 25.5 -29.2 M13.4 -26 l-1.2 3 M17.6 -25.2 v3.2 M21.8 -26.2 l1.2 2.8', 1.9) + '</g><g class="open">');      // (she can shut her eyes)
    let FOOT = '';
    const girl = (o) => {                                               // o: as for CAST.chryseis; without it her hands are folded before her
      let s = YOUNG(o);
      const a = s.indexOf('>') + 1, up = s.indexOf('<g class="w-up">'); FOOT = s.slice(s.indexOf('>', a) + 1, s.lastIndexOf('</g>', up)); s = s.slice(0, a) + '<g class="gown"></g>' + s.slice(up);
      const red = s.indexOf('<path class="red" d='), from = s.lastIndexOf('<path', s.lastIndexOf('<path', red - 1) - 1), over = s.indexOf('<path class="red" style=', red); s = s.slice(0, from) + s.slice(over);
      const hd = s.indexOf('>', s.indexOf('class="hd"')) + 1; return s.slice(0, hd) + '<g class="plait"></g>' + s.slice(s.indexOf('<path class="white" style="stroke:none"', hd));
    };
    const spline = (P, f) => { const n = P.length - 1, i = Math.min(n - 1, Math.floor(f * n)), u = f * n - i, g = (k) => P[clamp(k, 0, n)]; return [0, 1].map((j) => { const [a, b, c, d] = [g(i - 1)[j], g(i)[j], g(i + 1)[j], g(i + 2)[j]]; return 0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); }); };
    const SKIN = 'stroke:var(--ground);stroke-width:1.6;stroke-linejoin:round', pts = (Q) => Q.map((p) => n1(p[0]) + ' ' + n1(p[1])).join(' L');
    // w: where in her two steps she is; m: 0 she stands, 1 she runs
    const leg = (p, k, m) => { const s = Math.sin(p), c = Math.cos(p), a = lerp(3 * k, 15 + 39 * s, m) * RAD, b = a - lerp(0, 14 + 66 * Math.max(0, c) ** 1.1 + 28 * Math.max(0, s) * Math.max(0, c + 0.45), m) * RAD, N = [52 * Math.sin(a), 52 * Math.cos(a)]; return { N, A: [N[0] + 50 * Math.sin(b), N[1] + 50 * Math.cos(b)], b }; };
    // sway: how far the hem swings before her. Gives the drawing, and how much higher her hips are
    function gown(w, m, sway) {
      const near = leg(w, 1, m), far = leg(w + Math.PI, -1, m), air = m * m * 10 * Math.abs(Math.sin(w + 0.5)) ** 3, low = Math.max(near.A[1], far.A[1]), hy = -low - 13.4 - air, P = (q) => [q[0] + 1, q[1] + hy];
      const limbs = [far, near].map(({ N, A, b }) => { const k = P(N), e = P(A), h = P([0, 0]); return fill(limb([[...h, 12, 12], [...k, 8, 8], [lerp(k[0], e[0], 0.35), lerp(k[1], e[1], 0.35), 8.4, 6], [...e, 5, 5]]).d, 'white', SKIN) + '<g transform="translate(' + n1(e[0]) + ' ' + n1(e[1]) + ') rotate(' + n1(-b / RAD * clamp((low - A[1]) / 14)) + ')">' + FOOT + '</g>'; }).join('');
      const [F, B] = near.N[0] > far.N[0] ? [near, far] : [far, near], kf = P(F.N), kb = P(B.N), hf = P(mix(F.N, F.A, 0.62)), hb = P(mix(B.N, B.A, 0.55)), dy = hy + 115.4;
      const stand = (k) => [[1 + 17 * k, -146], [1 + 21.9 * k, -110], [1 + 26.3 * k, -60], [1 + 31.9 * k, -9]];
      const R = mix2(stand(1), [[18, -146 + dy], [Math.max(20, kf[0] * 0.55 + 13), hy + 0.45 * F.N[1] - 8], [kf[0] + 11, kf[1] - 1], [hf[0] + 13, hf[1]]], m), K = mix2(stand(-1), [[-16, -146 + dy], [Math.min(-21, kb[0] * 0.5 - 15), hy + 0.4 * B.N[1]], [Math.min(-30, kb[0] - 15), kb[1] + 2], [Math.min(-48, hb[0] - 18), Math.max(hb[1] + 4, -40)]], m);
      [R, K].forEach((Q) => { Q[2][0] += 0.45 * sway; Q[3][0] += sway; }); const rows = [0, 1, 2, 3].map((i) => (f) => mix(K[i], R[i], f)), col = (f) => { const C = rows.map((r) => r(f)); C[3][1] = Math.min(-8, C[3][1] + 9 * m * Math.sin(Math.PI * f)); return C; };
      const N = 18, hem = [], top = [], bot = []; for (let i = 0; i <= N; i++) { const C = col(i / N), [x, y] = C[3], dx = x - C[2][0], dv = y - C[2][1], l = Math.hypot(dx, dv) || 1, q = (d) => [x - dx / l * d, y - dv / l * d]; hem.push([x, y + (i % 2 ? 2.4 : 0)]); top.push(q(18)); bot.push(q(6.5)); }
      const side = (f) => Array.from({ length: 19 }, (_, i) => spline(col(f), i / 18)), zig = top.flatMap((p, i) => (i < N ? [mix(p, bot[i], 0.8), mix(mix(p, top[i + 1], 0.5), mix(bot[i], bot[i + 1], 0.5), 0.2)] : []));
      return { dy, svg: limbs + fill('M' + pts([...side(1), ...hem.slice().reverse(), ...side(0).reverse()]) + ' Z', 'white', 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round') + line([0.14, 0.31, 0.48, 0.66, 0.84].map((f) => 'M' + pts(Array.from({ length: 13 }, (_, i) => spline(col(f), 0.08 + 0.76 * i / 12)))).join(' '), 1.25) +
        fill('M' + pts([...top, ...bot.slice().reverse()]) + ' Z', 'red') + line('M' + pts(top) + ' M' + pts(bot), 1.6) + line('M' + pts(zig), 1.2) };
    }
    // back: how far the plait is from hanging down, in degrees; wave: how much it whips
    function plait(t, back, wave) {
      const Q = [], W = []; let x = -13, y = -22; for (let i = 0; i <= 20; i++) { const a = (17 * Math.max(0, 1 - i / 8) + back * (0.55 + 0.45 * Math.min(1, i / 6)) + wave * (i / 20) * Math.sin(t * 13 - i * 0.42)) * RAD; if (i) { x -= 5.75 * Math.sin(a); y += 5.75 * Math.cos(a); } Q.push([x, y, i % 2 ? 7.4 : 5.6, i % 2 ? 7.4 : 5.6]); W.push(a / RAD); }
      return fill(limb(Q).d, 'glaze', EDGE) + Q.map(([a, b], i) => (i % 2 ? '<g transform="translate(' + n1(a) + ' ' + n1(b) + ') rotate(' + n1(W[i]) + ')">' + line('M-6.4 -4 Q0 1 5 6 M6.4 -4 Q3 -1 0 1', 1.15, 'clay-line') + '</g>' : '')).join('') + '<g transform="translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(W[20]) + ') translate(24 -92)">' + fill('M-32 90 C-28 86 -20 86 -16 90 L-13 106 L-19 101 L-23 111 L-28 101 L-35 106 Z', 'red', 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round') + '</g>';
    }
    // how far she has walked (in her own measure) gives the phase, so that the foot she stands on stays where it is; W: how much of a walk it is
    const W = 0.4, WAY = (() => { const at = (i) => [leg(i / 720 * 2 * Math.PI, 1, W).A, leg(i / 720 * 2 * Math.PI + Math.PI, -1, W).A], D = [0]; let q = at(0); for (let i = 1; i <= 720; i++) { const r = at(i), k = q[0][1] >= q[1][1] ? 0 : 1; D.push(D[i - 1] + Math.max(0.01, q[k][0] - r[k][0])); q = r; } return D; })();
    const step = (d) => { const all = WAY[720], n = Math.floor(d / all), x = d - n * all; let a = 0, b = 720; while (b - a > 1) { const h = (a + b) >> 1; if (WAY[h] <= x) a = h; else b = h; } return (n + (a + (x - WAY[a]) / (WAY[b] - WAY[a])) / 720) * 2 * Math.PI; };
    // the whole of her, in the figure el of a scene: d how far she has walked, m 0 she stands to 1 she walks, t the time
    const walks = (el, d, m, t) => { const w = gown(step(d), W * m, -5 * m), hang = (e, s) => e.setAttribute('transform', s); el.querySelector('.gown').innerHTML = w.svg; hang(el.querySelector('.w-up'), 'translate(0 ' + n1(w.dy) + ') rotate(' + n1(3 * m) + ' 1 -128)'); el.querySelector('.plait').innerHTML = plait(t, 9 * m + 3 * m * Math.sin(2 * step(d)), 0.8 + 1.6 * m); };
    return { girl, gown, plait, walks };
  })();

  return { maid, soldier, trojan, hector, stride, phase, horse, chariot, robed, singer, ship, little, dolphin, disc, emblem, head: (i) => head(i), scratched, kit, achilles, stand, runner, running, moves, athlete, held, DISCUS, stab, slain, fleeing, kneels, whole, grazer, cow, clover, covered, beached, hulk };
})();
