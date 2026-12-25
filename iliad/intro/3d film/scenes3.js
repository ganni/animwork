// The figures of each scene, posed by time. All return SVG with the origin on the ground line.
const SC = (() => {
const { R, f1, lerp, cl, dir, add, spl, poly, curve, g, inc, dot, grp, limb, spiral, rosette, eyeM, warrior, robed, kithara, horse, gallop, STAND, walk, hand, arm, head, helmet, shield, spear, inside, blazon } = FG;
const seg = (t, a, b) => cl((t - a) / (b - a)), eo = p => 1 - (1 - p) ** 3, eio = p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2, mix = (A, B, t) => Array.isArray(A) ? A.map((v, i) => Array.isArray(v) ? mix(v, B[i], t) : lerp(v, B[i], t)) : lerp(A, B, t);
const LOOK = { ach: { crest: 'high', band: 1 }, hec: { crest: 'high', ccol: 'r' } };
const breathe = T => Math.sin(T * 2 * Math.PI / 3.4);
// a foot soldier on the march; m = how much he is walking
const MEN = [['triskeles', 'low', 'r', 1], ['bird', 'high', 'g', 0], ['tripod', 'low', 'g', 1], ['crescent', 'high', 'r', 1], ['bull', 'low', 'r', 0], ['dots', 'high', 'g', 1], ['star', 'low', 'g', 1]];
const soldier = (i, T, m, ph) => { const k = MEN[i % MEN.length], b = breathe(T + i * .7); return warrior({ legs: walk(ph, m), lean: 1 + 2.5 * m, armN: [22 + b, 78], shieldN: [4, m * 1.6 * Math.sin(ph * 4 * Math.PI) - b * .6, 1, k[0]], armF: [32 + 4 * m * Math.sin(ph * 2 * Math.PI), 95], spearF: [-83 + 2.5 * m * Math.sin(ph * 2 * Math.PI), 168, 128], cloak: k[3], wind: 3 * m + 3 * m * Math.sin(ph * 4 * Math.PI) + b, look: { crest: k[1], ccol: k[2] }, sk: i % 2 }); };
const achStand = T => { const b = breathe(T); return warrior({ legs: [[12, 3, 0], [-13, 5, 6]], lean: -1, armN: [16 + b, 74], shieldN: [5, b, 1, 'sun'], armF: [34, 96], spearF: [-82, 172, 132], cloak: 1, wind: 2 + b, sword: 1, red: 1, chest: 'rl', head: b * .6, look: LOOK.ach }); };
const muse = T => { const st = Math.sin(T * 2 * Math.PI), b = breathe(T); return robed({ white: 1, robe: 'g', mantle: 'r', lean: -1 + b * .6, sway: 2 + 2 * b, armF: [44, 62], handF: 'open', haF: 10 + st * 8, armN: [30 + st * 6, 46 + st * 9], handN: 'fist', head: -9 + 2 * b, look: { fillet: 1, wind: b }, over: (N, F) => '', behind: F => grp(60, -160, 9, kithara(T), 1.08), held: N => '' }); };
// ---- the duel
function duel(T) { // t = seconds into the scene; returns poses for Achilles and Hector and their distance
  const t = T - 22, wk = eio(seg(t, .2, 2.2)), m = Math.min(1, Math.sin(Math.PI * wk) * 2.4), wind = eo(seg(t, 2.05, 2.45)), hit = eo(seg(t, 2.5, 2.65)), rec = seg(t, 2.65, 3.3), b = breathe(T), ph = t;
  const wA = walk(ph, m, [[16, 10, 0], [-15, 8, 8]], 21), wH = walk(ph + .5, m, [[16, 10, 0], [-15, 8, 8]], 21);
  const lunge = [[46, 48, 0], [-34, 5, 26]], back = [[26, 34, 0], [-24, 10, 12]], settle = [[42, 44, 0], [-31, 5, 24]];
  let la = mix(wA, back, wind); la = mix(la, lunge, hit); la = mix(la, settle, eo(rec));
  const aN = mix(mix(mix([-108, -84], [-128, -62], wind), [-168, -62], hit), [-162 + b, -66], eo(rec)), sp = mix(mix(mix(2, -8, wind), 27, hit), 31 + b * .6, eo(rec));
  const A = warrior({ legs: la, lean: mix(mix(mix(3, -9, wind), 19, hit), 15 + b * .5, eo(rec)), head: mix(0, -4, hit), armN: aN, spearN: [sp, 128, 104], headLast: 0, armF: mix(mix([48, 42], [38, 60], wind), [66, 22], hit), shieldF: [10, 2, .46, 'sun', 6], cloak: 1, wind: 2 + 9 * m + 16 * hit * (1 - .55 * rec) + 2 * b, sword: 1, red: 1, chest: 'rl', look: LOOK.ach });
  // Hector faces him (drawn mirrored); struck, he sinks to one knee
  const kn = eio(seg(t, 2.72, 3.45)), kneel = [[72, 86, 0], [-14, 78, 52]], bh = [[22, 28, 0], [-26, 10, 12]];
  let lh = mix(wH, bh, wind); lh = mix(lh, kneel, kn);
  const hy = null, spH = mix(mix(-6, -10, wind), -38, kn);
  const HH = warrior({ legs: lh, lean: mix(mix(3, 6, hit), -17 + b * .4, kn), head: mix(0, -17, kn), armN: mix([20, 76], [30, 66], kn), shieldN: mix([6, 0], [8, 6], kn).concat([1, 'serpent', 0]), armF: mix(mix([-92, -78], [-120, -60], wind), [-70, -48], kn), spearF: [mix(spH, -4, 0), 104, 118], cloak: 1, wind: 2 + 8 * m - 6 * kn * (1 - rec) + 2 * b, sk: 1, look: LOOK.hec, sword: 0 });
  return { A, H: HH, wk, hit, rec, kn, t };
}
const athena = T => { const b = breathe(T); return robed({ white: 1, athena: 1, aegis: 1, lean: 2 + b * .5, sway: 1 + 2 * b, armF: [58 + b, 34], handF: 'open', armN: [26, 84 + b], handN: 'fist', look: { crest: 'high', ccol: 'r', wind: b, sway: 2 * b }, held: N => spear(N.H[0], N.H[1], -86, 150, 128) }); };
const apollo = T => { const b = breathe(T + 1); return robed({ robe: 'g', mantle: 'r', lean: 4, sway: 5 + 2 * b, step: .5, armF: [30, 40], armN: [44 + b, 52], handN: 'fist', head: 0, look: { laurel: 1, hair: 'g', wind: 2 + b, fillet: 0 }, over: N => { const H = N.H; return inc('M' + f1(H[0] - 14) + ' ' + f1(H[1] - 62) + ' C' + f1(H[0] - 10) + ' ' + f1(H[1] - 40) + ' ' + f1(H[0] + 16) + ' ' + f1(H[1] - 34) + ' ' + f1(H[0] + 5) + ' ' + f1(H[1]) + ' C' + f1(H[0] + 16) + ' ' + f1(H[1] + 34) + ' ' + f1(H[0] - 10) + ' ' + f1(H[1] + 40) + ' ' + f1(H[0] - 14) + ' ' + f1(H[1] + 62), 5, 'gl') + inc('M' + f1(H[0] - 14) + ' ' + f1(H[1] - 62) + ' L' + f1(H[0] - 14) + ' ' + f1(H[1] + 62), 1.3, 'gl'); }, behind: () => grp(-20, -196, -24, g('M-9 -34 L9 -34 L7 30 L-7 30 Z', 'g') + inc('M-8 -24 L8 -24 M-7.6 -18 L7.6 -18 M-7 18 L7 18', 1.4) + g('M-7 -34 L-8 -48 L-3 -40 L0 -50 L3 -40 L8 -48 L7 -34 Z', 'r')) }); };
// ---- the chariot
function corpse(T, m) { // Hector's body on its back, feet towards the car at the right, arms trailing
  const j = m * (2.2 * Math.sin(T * 25.1) + 1.4 * Math.sin(T * 13.3)), w = Math.sin(T * 9) * m; let s = '';
  const H = [-86, -20 + j * .5], C = [-150, -22 - j * .3], K = [-46, -34 - j], A = [4, -44];
  const a2 = limb([[C[0] - 12, C[1] - 4, 9, 9], [C[0] - 44, C[1] - 12 + w * 3, 7, 7], [C[0] - 78, C[1] + 6 + w * 2, 5, 5]]); s += grp(C[0] - 86, C[1] + 9 + w * 2, 98, hand('open', 'g')) + g(a2.d);
  const l2 = limb([[H[0], H[1] - 3, 14, 15], [-64, -30, 14, 14], [K[0] + 2, K[1] + 8, 8, 9], [-24, -30, 9, 7], [A[0], A[1] + 6, 5, 5]]); s += g(l2.d) + grp(A[0] + 4, A[1] + 5, -104, g('M-6 -5 C-8 1 -10 5 -9 9 L25 9 C30 9 30 4.6 26 3.8 C18 2 10 0 6.4 -6 Z'));
  const l1 = limb([[H[0], H[1] - 2, 16, 16], [-66, -28 - j * .4, 14, 15], [K[0], K[1], 8.4, 9.6], [-22, -40 - j * .4, 11, 7], [A[0], A[1], 5, 5]]); s += g(l1.d) + l1.line([[.12, .4], [.26, .6], [.4, .3]], 1.5) + l1.line([[.46, .2], [.5, .7], [.55, .2]], 1.4) + l1.line([[.6, -.5], [.72, -.6], [.85, -.3]], 1.3);
  s += grp(A[0] + 3, A[1] - 2, -98, g('M-6 -5 C-8 1 -10 5 -9 9 L25 9 C30 9 30 4.6 26 3.8 C18 2 10 0 6.4 -6 Z') + inc('M20 4.4 L19 9 M15 3 L14 9', 1.1));
  const B = limb([[H[0] + 6, H[1], 17, 15], [-104, -20, 14, 12], [-126, -23, 17, 16], [C[0], C[1], 18, 19], [C[0] - 13, C[1] + 1, 10, 9]]); s += g(B.d);
  s += B.line([[.1, -.5], [.25, -.2], [.42, -.4], [.55, -.2]], 1.4) + B.line([[.62, -.9], [.66, -.2], [.62, .5]], 1.5) + B.line([[.8, -.7], [.76, 0], [.82, .6]], 1.5) + B.line([[.2, .5], [.35, .2], [.5, .45]], 1.3);
  s += inc('M-118 -36 q5 3 9 0 M-74 -44 q4 3 8 1', 4, 'rl') + inc('M-114 -34 q-2 7 -1 12 M-70 -42 q-1 6 1 10', 1.8, 'rl');
  s += grp(C[0] - 15, C[1] + 1 + w, -97 + w * 5, g('M-16 -40 C-22 -50 -24 -62 -17 -76 L-12 -66 L-9 -80 L-3 -67 L4 -76 C6 -62 4 -54 0 -46 Z') + inc('M-14 -48 C-18 -56 -18 -64 -16 -70 M-8 -50 C-11 -58 -10 -66 -9 -74 M-2 -50 C-3 -58 -1 -64 2 -70', 1.3) + head({ beard: 'g', back: 0, fillet: 0 }));
  const a1 = limb([[C[0] - 6, C[1] - 8, 10, 10], [C[0] - 30, C[1] - 30 + w * 3, 8, 8], [C[0] - 50, C[1] - 42 + w * 4, 6.6, 6.6], [C[0] - 88, C[1] - 26 + w * 5, 4.8, 4.8]]); s += grp(C[0] - 96, C[1] - 21 + w * 5, 110, hand('open', 'g')) + g(a1.d) + a1.line([[.1, .3], [.25, .5], [.4, .2]], 1.3) + a1.line([[.55, .3], [.7, .4], [.85, .1]], 1.2);
  return s;
}
function chariot(T, m, spin) {
  const ph = T * 2, hs = [[84, -15, 'g', 'r', .14], [57, -10, 'w', 'r', .06], [28, -5, 'g', 'g', .11], [0, 0, 'g', 'r', 0]], b = Math.sin(T * 25.1) * m; let s = '';
  const horses = hs.map(([dx, dy, c, mane, d], i) => { const G = gallop(ph + d, m); return grp(196 + dx, dy, 0, horse({ ...G, y: G.y, c, mane, tail: 16 * m + 6 * m * Math.sin(T * 12.5 + i), harness: 1, head: 6 * m * Math.sin(T * 12.56 + i * .7) - (i - 1.5) * 5 }), .93); });
  s += grp(-196, 0, 0, corpse(T, m)) + inc('M-192 -44 C-150 -30 -110 -52 -70 -56', 3.4, 'gl') + inc('M-196 -50 l10 10 M-196 -40 l10 -8', 2.4, 'gl');
  // the crew: Achilles looks back, the driver leans to his horses
  const car = [-46, -62 + b * .8];
  const ach = grp(car[0] - 26, car[1], 0, warrior({ legs: [[10, 12, 0], [-8, 14, 0]], lean: 3 + b, armN: [-26, -40], handN: 'fist', armF: [40, 60], cloak: 1, wind: 16 * m + 5 * Math.sin(T * 11) * m, sword: 1, red: 1, chest: 'rl', shieldN: [-6, 0, .5, 'sun', 8], look: { ...LOOK.ach, sway: 9 * m + 4 * m * Math.sin(T * 11 + 1) } }), .9);
  const drv = grp(car[0] + 16, car[1], 0, robed({ robe: 'w', lean: 9 + 2 * m + b, sway: 6 * m, armF: [58, 26], handF: 'fist', armN: [50, 34], handN: 'fist', sleeve: 0, look: { beard: 'g', wind: 6 * m }, over: N => inc('M' + f1(N.H[0] - 20) + ' ' + f1(N.H[1] + 12) + ' L' + f1(N.H[0] + 92) + ' ' + f1(N.H[1] - 40), 2.6, 'gl') }), .88);
  s += horses[0] + horses[1] + ach + drv;
  // car body, rails and pole
  s += grp(car[0], car[1], b * .6, inc('M30 -8 C70 -14 96 -40 140 -74', 9, 'cs') + inc('M30 -8 C70 -14 96 -40 140 -74', 6, 'gl') + g('M-62 6 L46 6 L46 -6 L-62 -6 Z') + g('M46 4 L46 -62 C46 -78 28 -84 12 -80 C-10 -74 -20 -52 -40 -46 C-52 -42 -60 -34 -62 -4 Z') + inc('M38 -4 L38 -58 C38 -70 26 -74 14 -71 C-4 -66 -14 -46 -34 -39 C-46 -35 -52 -28 -54 -4', 1.6) + inc('M42 -4 L42 -60 C42 -74 27 -79 13 -75.6 C-7 -70 -17 -49 -37 -42.6 C-49 -38.6 -56 -31 -58 -4', 4, 'rl') + inc('M-46 -14 L30 -14 M-46 -22 L30 -22', 1.4) + rosette(18, -44, 12, 'ic') + rosette(-10, -32, 8, 'wd') + inc('M-62 -6 C-78 -14 -78 -46 -58 -50 C-50 -51 -47 -44 -50 -39', 6.4, 'cs') + inc('M-62 -6 C-78 -14 -78 -46 -58 -50 C-50 -51 -47 -44 -50 -39', 4.2, 'gl'));
  let sp = ''; for (let i = 0; i < 4; i++) sp += '<g transform="rotate(' + i * 90 + ')">' + g('M-3 -8 L-5.4 -47 L5.4 -47 L3 -8 Z') + inc('M-3.4 -40 L3.4 -40 M-3 -36 L3 -36', 1.2) + '</g>';
  s += grp(car[0] - 6, -52, spin, '<circle class="cs" stroke-width="15" r="47.5"/><circle class="gl" stroke-width="9.6" r="47"/><circle class="i" stroke-width="1.4" r="47"/>' + sp + '<circle class="g" r="11"/><circle class="i" stroke-width="1.4" r="7"/>' + dot(0, 0, 2.6));
  s += horses[2] + horses[3];
  // reins
  const y0 = car[1] - 158 + b; let q = ''; for (const [dx, dy] of [[0, 0], [28, -5], [57, -10], [84, -15]]) q += 'M' + (car[0] + 66) + ' ' + f1(y0 + 8) + ' Q' + (190 + dx) + ' ' + f1(y0 + 30 + dy) + ' ' + (322 + dx) + ' ' + f1(-190 + dy + 3 * b); s += inc(q, 1.5, 'gl');
  return s;
}
// ---- Priam before Achilles
function priamF(T) { const m = Math.sin(Math.PI * eio(seg(T, 34.6, 37.4))), ph = (T - 35) / 1.25, bw = eio(seg(T, 36.7, 38.3)), b = breathe(T); return robed({ mantle: 'r', robe: 'g', lean: 3 + 3 * m, bow: 12 + 20 * bw + b * .6, step: Math.sin(ph * 2 * Math.PI) * Math.min(1, m * 2), sway: 4 * m, armF: mix([30, 54], [66, 16], bw), handF: 'open', haF: mix(0, 6, bw), armN: mix([22, 62], [54, 30], bw), handN: bw > .02 ? 'open' : 'fist', look: { hair: 'w', beard: 'w', long: 1, wind: 1 + m } }); }
function couch(T) {
  const rc = eio(seg(T, 38, 39.4)), b = breathe(T), ps = ['M-13 -128 L13 -128 L9 -112 L9 -86 C20 -80 20 -66 8 -62 L8 -44 L14 -36 L10 -4 L16 0 L-16 0 L-10 -4 L-14 -36 L-8 -44 L-8 -62 C-20 -66 -20 -80 -9 -86 L-9 -112 Z']; let s = '';
  // arms hanging on the wall: shield, helmet, greaves
  s += grp(-196, -322, 0, shield('sun'), .82) + inc('M-196 -374 L-196 -390', 2.6, 'gl') + inc('M-88 -352 L-86 -392', 2.4, 'gl') + grp(-92, -296, 8, helmet({ crest: 'high', band: 1 }), .86) + grp(-14, -336, 80, g('M-14 -5 L64 -3.6 L72 0 L64 4 L-14 5 Z') + inc('M-6 -4 L-6 4 M-1 -4 L-1 4 M54 -3 L54 3', 1.3) + g('M-14 -8 L-18 -8 L-18 -3 L-32 -3 L-32 -6 L-38 -6 L-38 6 L-32 6 L-32 3 L-18 3 L-18 8 L-14 8 Z', 'w')) + inc('M-20 -374 C-26 -382 -12 -384 -14 -392', 2.4, 'gl');
  // Hector beneath the couch
  s += grp(150, -4, 0, corpse(0, 0).replace(/<path class="(gl|i)" stroke-width="3.4"[^>]*>/g, ''), .98);
  // couch: legs, frame, mattress
  for (const x of [-196, 196]) s += grp(x, 0, 0, g(ps[0]) + inc('M-9 -118 L9 -118 M-8 -104 L8 -104 M-9 -40 L9 -40 M-10 -30 L10 -30', 1.4) + spiral(-6, -74, 5.6, 1.5, 0, 1, 1.4) + spiral(6, -74, 5.6, 1.5, Math.PI, -1, 1.4) + g('M-6 -28 L0 -6 L6 -28 Z', 'r')) + '';
  s += g('M-222 -140 L222 -140 L222 -124 L-222 -124 Z') + inc('M-214 -136 L214 -136 M-214 -128 L214 -128', 1.3); let z = ''; for (let i = 0; i < 34; i++) z += dot(-208 + i * 12.6, -132, 1.8, i % 2 ? 'ic' : 'wd'); s += z;
  s += g('M-210 -166 C-120 -172 120 -172 210 -166 C216 -158 216 -146 210 -140 L-210 -140 C-216 -146 -216 -158 -210 -166 Z', 'r'); let q = ''; for (let i = 0; i < 30; i++) { const x = -204 + i * 14; q += 'M' + x + ' -144 L' + (x + 7) + ' -160 L' + (x + 14) + ' -144'; } s += inc(q, 1.6, 'wl') + inc('M-208 -163 C-120 -169 120 -169 208 -163', 1.5);
  // cushions
  s += g('M126 -168 C120 -190 134 -208 160 -210 C190 -212 210 -198 212 -168 Z') + inc('M138 -170 C132 -188 146 -202 162 -204 M150 -170 C148 -184 156 -196 168 -204 M196 -170 C198 -186 190 -198 180 -206 M184 -170 C184 -184 178 -196 170 -204', 1.5) + inc('M126 -178 C150 -184 188 -184 212 -178', 4, 'rl');
  // reclining legs under a himation
  s += grp(-150, -181, -84, g('M-6 -5 C-8 1 -10 5 -9 9 L25 9 C30 9 30 4.6 26 3.8 C18 2 10 0 6.4 -6 Z')) + limbG([[-60, -186, 13, 13], [-100, -182, 11, 11], [-146, -178, 5.6, 5.6]]);
  s += grp(-128, -174, -80, g('M-6 -5 C-8 1 -10 5 -9 9 L25 9 C30 9 30 4.6 26 3.8 C18 2 10 0 6.4 -6 Z'));
  s += g('M112 -170 C116 -190 106 -214 84 -220 C62 -224 40 -222 18 -230 C0 -236 -14 -240 -26 -232 C-52 -214 -86 -196 -122 -188 C-128 -182 -126 -172 -118 -168 L-108 -160 L-100 -168 L-88 -156 L-78 -167 L-62 -152 L-50 -166 L-34 -154 L-22 -167 L-4 -156 L10 -168 L30 -158 L44 -168 Z', 'r');
  s += inc('M100 -178 C92 -206 60 -212 26 -218 M108 -172 C86 -190 40 -196 6 -218 C-6 -224 -16 -226 -24 -222 M70 -172 C40 -184 -4 -196 -20 -214 M34 -172 C0 -180 -30 -192 -40 -210 M-8 -174 C-40 -182 -60 -190 -66 -202 M-46 -174 C-70 -180 -88 -186 -94 -193', 1.7) + inc('M-120 -176 L-108 -167 L-100 -175 L-88 -163 L-78 -174 L-62 -159 L-50 -173 L-34 -161 L-22 -174 L-4 -163 L10 -175 L30 -165 L44 -175 L100 -176', 1.5); for (const c of [[52, -204], [10, -204], [-26, -200], [-62, -184], [76, -188]]) s += rosette(c[0], c[1], 5.6, 'wd');
  // Achilles' torso, propped on the cushion, facing his visitor
  const X = T0 => T0; s += '<g transform="translate(92 -196) scale(-1 1)">' + achUp(T, rc, b) + '</g>';
  return s;
}
const limbG = P => { const l = limb(P); return g(l.d) + l.line([[.2, .3], [.5, .5], [.8, .2]], 1.3); };
function achUp(T, rc, b) { // drawn facing right, mirrored by the caller; origin at the hip
  let s = ''; const P = (...a) => a, C = [[-20, 10], [-20, -8], [-22, -34], [-29, -54], [-24, -68], [-12, -75], [-3, -77], [6, -75], [18, -68], [24, -54], [21, -34], [16, -12], [18, 10]];
  const F = arm([13, -64], lerp(24, 72, rc) + b, lerp(70, 14, rc), 'g', 'open', lerp(0, 8, rc)); s += F.s;
  s += g(curve(C) + 'Z') + inc(curve([[-13, -73], [-3, -66], [8, -73]]) + curve([[-19, -44], [-12, -36], [-3, -38], [6, -36], [15, -43]]) + curve([[-3, -66], [-3, -40], [-2, -8]]) + curve([[-14, -24], [-8, -21], [-2, -23], [5, -21], [11, -24]]) + curve([[-13, -11], [-7, -8], [-2, -10], [4, -8], [10, -11]]) + curve([[-18, 0], [-10, 4], [-2, 5], [8, 4], [15, 0]]), 1.6);
  s += g('M-31 -52 C-32 -66 -20 -76 -8 -75 C-14 -62 -16 -44 -14 -20 L-10 8 L-30 10 C-34 -10 -32 -30 -31 -52 Z', 'r') + inc('M-14 -72 C-22 -58 -24 -30 -20 6 M-20 -70 C-28 -56 -29 -26 -26 6', 1.6);
  s += grp(-2, -75, -4 + rc * 8 + b, head({ beard: 'g', wind: .5, fillet: 'w' }));
  const N = arm([-17, -62], -14, 84 + b * 2, 'g', 'fist'); s += grp(N.H[0] + 6, N.H[1] - 4, 0, g('M-15 -10 C-14 2 -6 7 0 7 C6 7 14 2 15 -10 Z', 'g') + g('M-2.6 6 L2.6 6 L3 14 L10 18 L-10 18 L-3 14 Z') + inc('M-15 -6 L15 -6 M-19 -8 q-6 0 -5 5 M19 -8 q6 0 5 5', 1.6, 'i') + inc('M-14 -8 q-8 -2 -8 4 M14 -8 q8 -2 8 4', 2, 'gl')) + N.s;
  return s;
}
// ---- ships, sea, birds, walls
function ship(T, i) {
  const a = T * Math.PI * 2 / 2.4 + i * 1.7, ow = T * Math.PI * 2 / 1.6 + i * 1.7, fl = Math.sin(a * .8); let s = '';
  // rigging and sail
  s += inc('M0 -10 L0 -232', 7, 'gl') + inc('M4 -226 L196 -58 M-4 -226 L-206 -40 M-126 -214 L-150 -24 M126 -214 L160 -34', 1.7, 'gl') + inc('M-134 -216 C-60 -224 60 -224 134 -216', 7, 'gl');
  const bl = 10 + 4 * fl, L = [-122, -118, -112 - bl, -98], S = x => 'M' + (-122 + x * 24.4) + ' -212 C' + f1(-122 + x * 24.4 - bl * 1.2) + ' -180 ' + f1(-122 + x * 24.4 - bl * 1.6) + ' -130 ' + f1(-104 + x * 20.8) + ' -86';
  s += g('M-122 -213 C-60 -220 60 -220 122 -213 C' + f1(122 - bl) + ' -180 ' + f1(122 - bl * 1.6) + ' -130 104 -86 C60 -' + f1(96 - bl) + ' -60 -' + f1(96 - bl) + ' -104 -86 C' + f1(-122 - bl * 1.6) + ' -130 ' + f1(-122 - bl * 1.2) + ' -180 -122 -213 Z');
  for (const [y0, y1] of [[-196, -184], [-158, -146], [-120, -108]]) { const k = (y0 + 213) / 127, x = lerp(119, 105, k); s += '<path class="rn" d="M' + f1(-x - bl) + ' ' + y0 + ' C-60 ' + (y0 - 6) + ' 50 ' + (y0 - 6) + ' ' + f1(x - bl) + ' ' + y0 + ' L' + f1(x - bl - 1) + ' ' + y1 + ' C50 ' + (y1 - 6) + ' -60 ' + (y1 - 6) + ' ' + f1(-x - bl + 1) + ' ' + y1 + ' Z"/>'; }
  let q = ''; for (let k = 1; k < 10; k++) q += S(k); s += inc(q, 1.4); s += g(star8(0, 0), 'w', ' transform="translate(-6 -152)"') + dot(-6, -152, 5, 'gd');
  // oars behind the hull, crew, hull, rail shields
  for (let k = 0; k < 11; k++) { const x = -118 + k * 25, r = Math.sin(ow) * 17, l = Math.max(0, Math.cos(ow)) * 5; s += inc('M' + x + ' 4 L' + f1(x - 22 + r) + ' ' + f1(58 - l), 3.6, 'gl') + grp(x - 22 + r, 58 - l, 24 - r, g('M-3 -4 L3 -4 L5 14 L-5 14 Z')); }
  for (let k = 0; k < 10; k++) { const x = -108 + k * 25, d = Math.sin(ow) * 4; s += grp(x + d, -4, -6 + d, g('M-8 6 C-10 -8 -6 -18 2 -19 C9 -18 11 -8 9 6 Z') + grp(0, -17, 0, head({ beard: k % 3 ? 'g' : 'r', back: 0, fillet: k % 2 }), -.42, .42)); }
  s += grp(176, -14, 0, grp(0, 0, 0, robed({ robe: 'r', armF: [40, 30], armN: [30, 40], look: { beard: 'w', hair: 'w' }, sway: 2 * fl }), -.42, .42)); s += inc('M196 -46 L220 52', 5, 'gl') + g('M214 28 L228 30 L236 66 L220 62 Z');
  s += g('M-206 -22 C-196 -14 -180 -8 -160 -7 L150 -7 C176 -9 196 -26 208 -52 C214 -72 210 -92 194 -98 C186 -100 180 -94 184 -89 C190 -92 196 -88 196 -76 C196 -56 186 -40 170 -36 L176 -20 L-150 -20 L-170 -26 L-196 -54 L-206 -50 L-196 -28 Z') + g('M-214 -20 C-200 24 -120 30 -60 30 L120 30 C170 28 204 4 214 -46 L200 -44 C190 -14 170 -4 150 -3 L-160 -3 C-186 -4 -204 -12 -214 -20 Z') + g('M-196 -6 C-224 -8 -248 2 -262 17 C-256 23 -246 23 -240 20 L-244 26 C-222 33 -196 32 -176 24 Z', 'gn');
  s += inc('M-196 6 C-120 14 100 14 160 6 C182 0 198 -16 205 -36', 4.4, 'rl') + inc('M-190 -1 C-110 8 100 8 156 0 M-186 13 C-110 21 100 21 158 13', 1.4) + dot(-184, 6, 9, 'wd') + dot(-186, 6, 4.6, 'gd') + inc('M-196 -2 Q-184 -10 -172 -1', 1.6) + inc('M-250 16 L-236 17 M-226 4 q8 0 12 6', 1.5);
  for (let k = 0; k < 10; k++) s += grp(-120 + k * 26, -9, 0, '<circle class="g" r="12"/><circle class="' + (k % 2 ? 'rl' : 'wl') + '" stroke-width="2.8" r="7.6"/>' + dot(0, 0, 2.6, 'wd'));
  return s;
}
const star8 = () => { let P = []; for (let i = 0; i < 16; i++) { const t = i * Math.PI / 8 - Math.PI / 2, r = i % 2 ? 9 : 25; P.push([Math.cos(t) * r, Math.sin(t) * r]); } return poly(P, 1); };
function bird(f, k = 1, snake) { // flying right; f = wing phase
  const w = Math.sin(f), W = q => { const u = -w * 50 * q - 12, tip = [-62, u * 1.12 + 10], P = spl([[16, -6], [8, u * .55 - 8], [-10, u * .98 - 10], [-38, u * 1.14 - 2], tip]); const F = []; for (let i = 0; i < 6; i++) { const t = i / 5; F.push([lerp(-52, -20, t), lerp(tip[1] + 8, 12, t) + 2], [lerp(-42, -14, t), lerp(tip[1] - 1, 7, t)]); } let q2 = ''; for (let i = 0; i < 6; i++) { const t = i / 5; q2 += poly([[lerp(-44, -14, t), lerp(tip[1] + 2, 8, t)], [lerp(-26, 0, t), lerp(u * .95, -2, t)]]); } return g(poly([...P, ...F, [0, 6]], 1)) + inc(q2, 1.4) + inc(poly([[10, u * .3 - 4], [-6, u * .62], [-26, u * .92 + 2]]), 2.8, 'rl'); };
  let s = W(.7); s += g('M46 -8 L35 -14 C27 -17 20 -13 15 -8 C2 -12 -18 -8 -32 0 L-66 -7 L-59 1 L-69 5 L-58 9 L-66 16 L-30 9 C-10 14 10 10 21 1 C27 2 33 -1 36 -6 Z') + dot(30, -10, 1.5) + inc('M18 -7 C14 -2 14 2 17 4 M-36 3 L-58 -1 M-36 6 L-56 10', 1.3) + W(1);
  if (snake) s += inc('M8 8 C2 26 22 26 14 40 C6 52 28 54 24 66 C20 76 32 78 38 72', 7, 'cs') + inc('M8 8 C2 26 22 26 14 40 C6 52 28 54 24 66 C20 76 32 78 38 72', 4.6, 'rl') + inc('M4 8 L10 16 M12 8 L6 16', 2, 'gl') + inc('M38 72 l7 -4', 1.2, 'gl');
  return s;
}
const servant = T => { const b = breathe(T + 2); return robed({ robe: 'r', lean: 1, sway: 1 + b, armF: [52 + b, 40], handF: 'fist', armN: [48 + b, 42], handN: 'open', look: { fillet: 'w', wind: b * .5 }, behind: () => g('M44 -196 C40 -206 48 -214 58 -214 L82 -214 C92 -214 100 -206 96 -196 L91 -172 C86 -162 54 -162 49 -172 Z M58 -214 L56 -224 L84 -224 L82 -214 Z') + inc('M46 -200 L94 -200 M48 -190 L92 -190 M50 -178 L90 -178', 1.5) + inc('M50 -195 L90 -195', 4, 'rl') + inc('M46 -206 C32 -212 34 -190 48 -186 M94 -206 C108 -212 106 -190 92 -186', 4, 'gl') }); };
const rider = (k, m = 0) => horse({ legs: STAND, tail: 0, mane: 'r', harness: 1 }) + grp(-6, -172, 0, warrior({ hy: 0, legs: [[52, 62, 12], [50, 60, 12]], lean: 2, cloak: 1, wind: 9, armF: [40, 70], armN: [24, 74], shieldN: [2, 0, .74, k], spearF: [-78, 80, 104], look: { crest: 'high', ccol: 'g' } }), .8);
function defender(i, T) { const b = Math.sin(T * 2.2 + i * 1.9); return inc('M20 24 L' + f1(24 + b) + ' -118', 4.4, 'gl') + g('M' + f1(20.6 + b) + ' -116 C16 -126 20 -140 ' + f1(24.4 + b) + ' -152 C30 -140 33 -126 28 -116 Z') + g('M-20 30 C-22 4 -14 -4 0 -5 C14 -4 22 6 20 30 Z') + grp(0, 0, b * 2, helmet({ crest: i % 2 ? 'low' : 'high', ccol: i % 3 ? 'r' : 'g', sway: 2 * b })) + grp(-8, 26, 0, shield(['bull', 'bird', 'crescent', 'dots', 'star'][i % 5]), .5); }
const dolphin = () => g('M-62 4 C-46 -22 -10 -28 24 -18 C40 -14 52 -8 62 0 L84 -16 C82 -6 78 2 72 6 C80 12 82 20 82 26 L58 12 C34 20 -6 22 -34 14 C-46 12 -56 10 -78 10 C-76 6 -70 4 -62 4 Z') + g('M-6 -23 C2 -36 12 -42 24 -42 C18 -34 18 -26 20 -18 Z') + g('M-18 16 C-20 26 -14 32 -4 36 C-4 28 0 22 6 18 Z') + dot(-48, 1, 2.6, 'wd') + inc('M-74 8 C-50 6 -20 10 10 8 C34 6 50 4 60 4 M-38 -12 C-32 -4 -32 6 -36 13', 1.6);
return { soldier, achStand, muse, duel, athena, apollo, chariot, corpse, priamF, couch, ship, bird, servant, rider, defender, dolphin, breathe, LOOK, eio, eo, seg };
})();
