// Jointed black-figure figures. Every figure is a pure function of its pose, facing right, feet at y = 0.
const FG = (() => {
const R = Math.PI / 180, f1 = x => (Math.round(x * 10) / 10), lerp = (a, b, t) => a + (b - a) * t, cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const dir = (a, l) => [Math.sin(a * R) * l, Math.cos(a * R) * l], add = (p, q) => [p[0] + q[0], p[1] + q[1]];
const cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
const spl = (P, n = 7) => { const o = []; for (let i = 0; i < P.length - 1; i++) { const a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(P.length - 1, i + 2)]; for (let k = 0; k < n; k++) o.push(b.map((_, j) => cr(a[j], b[j], c[j], d[j], k / n))); } o.push(P[P.length - 1]); return o; };
const poly = (P, z) => 'M' + P.map(p => f1(p[0]) + ' ' + f1(p[1])).join('L') + (z ? 'Z' : '');
const curve = (P, z) => poly(spl(z ? [...P, P[0]] : P), z);
const g = (d, c = 'g', x = '') => '<path class="' + c + '" d="' + d + '"' + x + '/>';
const inc = (d, w = 1.7, c = 'i') => '<path class="' + c + '" stroke-width="' + w + '" d="' + d + '"/>';
const dot = (x, y, r, c = 'ic') => '<circle class="' + c + '" cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '"/>';
const grp = (x, y, a, s, k = 1, ky) => '<g transform="translate(' + f1(x) + ' ' + f1(y) + ') rotate(' + f1(a) + ') scale(' + k + ' ' + (ky == null ? k : ky) + ')">' + s + '</g>';
// a limb: centre line with a back and a front half-width at every point
function limb(P, caps = 1) {
  const Q = spl(P.map(p => [p[0], p[1], p[2], p[3] == null ? p[2] : p[3]]), 8), n = Q.length, T = Q.map((q, i) => { const a = Q[Math.max(0, i - 1)], b = Q[Math.min(n - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; });
  const at = (t, s) => { const u = cl(t) * (n - 1), i = Math.min(n - 2, Math.floor(u)), f = u - i, q = Q[i].map((v, j) => lerp(v, Q[i + 1][j], f)), tt = [lerp(T[i][0], T[i + 1][0], f), lerp(T[i][1], T[i + 1][1], f)], w = s < 0 ? -q[2] * -s : q[3] * s; return s < 0 ? [q[0] - tt[1] * q[2] * -s, q[1] + tt[0] * q[2] * -s] : [q[0] + tt[1] * q[3] * s, q[1] - tt[0] * q[3] * s]; };
  const L = [], Rr = []; for (let i = 0; i < n; i++) { L.push(at(i / (n - 1), -1)); Rr.push(at(i / (n - 1), 1)); }
  const cap = (q, t, sg) => { const o = []; if (!caps) return o; const a = Math.atan2(t[1], t[0]); for (let k = 1; k < 6; k++) { const b = a + sg * (Math.PI / 2 - k * Math.PI / 6), w = (q[2] + q[3]) / 2; o.push([q[0] + Math.cos(b) * w * (sg > 0 ? 1 : -1) * (sg > 0 ? 1 : 1), q[1] + Math.sin(b) * w * (sg > 0 ? 1 : -1)]); } return o; };
  const e = Q[n - 1], te = T[n - 1], ae = Math.atan2(te[1], te[0]), we = (e[2] + e[3]) / 2, b = Q[0], tb = T[0], ab = Math.atan2(tb[1], tb[0]), wb = (b[2] + b[3]) / 2, E = [], B = [];
  if (caps) for (let k = 1; k < 6; k++) { const x = ae + Math.PI / 2 - k * Math.PI / 6; E.push([e[0] + Math.cos(x) * we, e[1] + Math.sin(x) * we]); const y = ab - Math.PI / 2 - k * Math.PI / 6; B.push([b[0] + Math.cos(y) * wb, b[1] + Math.sin(y) * wb]); }
  return { d: poly([...L, ...E, ...Rr.reverse(), ...B], 1), at, line: (S, w, c) => inc(curve(S.map(q => at(q[0], q[1]))), w, c) };
}
const spiral = (x, y, r, turns, a0 = 0, sg = 1, w = 1.6, c = 'i') => { const P = []; const n = Math.ceil(turns * 14); for (let i = 0; i <= n; i++) { const a = a0 + sg * i / n * turns * 2 * Math.PI, q = r * (.12 + .88 * i / n); P.push([x + Math.cos(a) * q, y + Math.sin(a) * q]); } return inc(poly(P), w, c); };
const rosette = (x, y, r, c = 'ic') => { let s = dot(x, y, r * .34, c); for (let i = 0; i < 6; i++) s += dot(x + Math.cos(i * 60 * R) * r * .78, y + Math.sin(i * 60 * R) * r * .78, f1(r * .24), c); return s; };
const eyeM = (x, y, k = 1, c = 'i', b = 'ic') => '<circle class="' + c + '" stroke-width="' + f1(1.35 * k) + '" cx="' + x + '" cy="' + y + '" r="' + f1(2.7 * k) + '"/>' + dot(x + .2, y, f1(1.1 * k), b) + '<path class="' + b + '" d="M' + f1(x - 6 * k) + ' ' + f1(y + 1.4 * k) + 'L' + f1(x - 2.9 * k) + ' ' + f1(y - 1.2 * k) + 'L' + f1(x - 2.6 * k) + ' ' + f1(y + 1.6 * k) + 'ZM' + f1(x + 5 * k) + ' ' + f1(y + 1 * k) + 'L' + f1(x + 2.9 * k) + ' ' + f1(y - 1 * k) + 'L' + f1(x + 2.6 * k) + ' ' + f1(y + 1.5 * k) + 'Z"/>';
const eyeF = (x, y, k = 1, c = 'gl') => inc('M' + f1(x - 6 * k) + ' ' + y + 'Q' + x + ' ' + f1(y - 5 * k) + ' ' + f1(x + 6 * k) + ' ' + f1(y + k) + 'Q' + x + ' ' + f1(y + 4 * k) + ' ' + f1(x - 6 * k) + ' ' + y, 1.4 * k, c) + dot(x + .4, y - .2, 1.7 * k, c === 'gl' ? 'gd' : 'ic');
// ---------------------------------------------------------------- heads (origin at the base of the neck)
const FACE = 'M-10 6 C-10 -4 -9 -10 -9 -15 C-16 -21 -18 -34 -12 -44 C-6 -53 8 -54 15 -47 C17 -44 18 -41 19 -38 L26.5 -27.5 C27 -25.5 24 -24.8 21.6 -24.6 L24 -21.4 L21.4 -19.4 L23.4 -16.8 L20.4 -14.4 C21.4 -10.6 18.4 -7.6 14 -7.4 C10.6 -6.8 9.4 -4 9.6 6 Z';
function head(o = {}) {
  const sk = o.white ? 'w' : 'g', li = o.white ? 'gl' : 'i', hr = o.hair || 'g', hl = hr === 'w' ? 'gl' : 'i'; let s = '';
  if (o.back !== 0) { // long hair down the nape
    const h = limb([[-9, -40, 7, 6], [-15, -24, 8, 6], [-17, -6, 8, 6], [-21 - (o.wind || 0), 12, 6, 5], [-24 - 2 * (o.wind || 0), 26, 3, 3]]); s += g(h.d, hr); for (const q of [-.5, 0, .5]) s += h.line([[.05, q], [.35, q + .12], [.6, q - .12], [.95, q * .4]], 1.3, hl);
  }
  s += g(FACE, sk);
  if (o.beard) { const b = o.beard; const l = o.long ? 1 : 0; s += g('M2 -28 C6 -23 13 -21.5 19.4 -20.6 L23.4 -16.8 L21 -14 C25 -8 ' + (24 + 2 * l) + ' ' + (0 + 10 * l) + ' ' + (18 + 3 * l) + ' ' + (8 + 14 * l) + ' C8 ' + (3 + 9 * l) + ' -2 -8 1 -26 Z', b); const bl = b === 'w' ? 'gl' : 'i'; s += inc('M6 -20 C8 -10 12 -2 16 ' + (4 + 10 * l) + 'M11 -18 C13 -10 17 -4 ' + 19 + ' ' + (3 + 10 * l) + 'M16 -17 C18 -11 21 -6 21 ' + (0 + 9 * l), 1.2, bl) + inc('M16 -18.6 C18 -20.4 21 -20.6 23 -19.6', 1.6, bl); }
  else s += inc('M18 -19.2 L23 -19.4', 1.3, li);
  s += (o.white ? eyeF(13, -35.5, 1, li) : eyeM(12.6, -35.5, 1, li)) + inc('M6 -43 Q13 -47 19 -42', 1.6, li);
  if (!o.helmet) {
    s += g('M14.5 -47.5 C17 -52 12 -59 0 -58.5 C-15 -58 -23 -46 -20 -32 C-19 -25 -15 -19 -9 -17 C-6 -21 -6 -26 -3.5 -30 C-1 -34 3 -36 5 -41 C8 -45 12 -45 14.5 -47.5 Z', hr);
    s += inc('M12 -53 C4 -52 -6 -47 -10 -34 M6 -56.5 C-4 -55 -13 -48 -15 -34 M10 -48 C4 -46 -2 -40 -5 -31', 1.3, hl);
    if (o.fillet !== 0) s += inc('M15.5 -48.5 C4 -51 -10 -46 -20.5 -36', 4.6, o.fillet === 'w' ? 'wl' : 'rl');
    if (o.laurel) { for (let i = 0; i < 7; i++) { const a = -8 - i * 21, x = -1 + Math.cos(a * R) * 18, y = -38 + Math.sin(a * R) * 19; s += grp(x, y, a - 60, g('M0 0C4 -4 5 -10 0 -15C-5 -10 -4 -4 0 0Z', i % 2 ? 'r' : 'g')); } }
  }
  s += spiral(-1.5, -29.5, 3.4, 1.1, 0, 1, 1.3, li) + inc('M-9 2 Q0 6 9 2', 1.4, li);
  return s;
}
function crest(o) { // horse-hair crest; w = sway of the tail
  const w = o.sway || 0, st = o.crest || 'high';
  const P = st === 'low' ? [[25, -56, 2, 2], [17, -66, 6, 6], [0, -72, 7.5, 7.5], [-18, -65, 8.5, 8], [-30, -44, 9, 8], [-36 - w * .4, -18, 8, 8], [-42 - w, 8, 2.5, 2.5]]
    : [[34, -62, 2, 2], [28, -74, 6, 5], [9, -85, 9, 7], [-14, -82, 11, 8], [-32, -64, 12, 8], [-42 - w * .3, -36, 11, 8], [-49 - w * .7, -9, 9, 8], [-57 - w * 1.2, 18, 2.5, 2.5]];
  const L = limb(P.map(p => [p[0], p[1], p[3], p[2]])); let s = '';
  if (st !== 'low') s += g('M-6 -52 C-4 -62 -8 -70 -14 -78 L2 -80 C2 -70 4 -62 10 -54 Z') + inc('M-4 -60 L6 -62 M-7 -68 L3 -70', 1.2);
  s += g(L.d, o.ccol || 'g');
  const N = st === 'low' ? 22 : 30; let q = ''; for (let i = 1; i < N; i++) { const t = i / N, a = L.at(t, .86), b = L.at(t + .035, -.25); q += 'M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]); }
  s += inc(q, 1.1) + L.line([[.02, -.3], [.25, -.34], [.5, -.34], [.75, -.34], [.95, -.3]], 1.5);
  let k = ''; for (let i = 0; i < 13; i++) { const c = L.at(.06 + i * .062, -.66); k += dot(c[0], c[1], 1.5, o.ccol === 'r' ? 'ic' : 'wd'); } s += k;
  if (o.ccol !== 'r') s += L.line([[.05, .98], [.3, 1], [.55, 1], [.8, .98]], 3.2, 'rl');
  return s;
}
function helmet(o = {}) { // Corinthian helmet, crest, beard showing below
  let s = crest(o);
  s += g('M-9 6 C-9 -4 -9 -10 -8 -18 L10 -14 L9.6 6 Z') + g('M4 -16 C6 -6 10 2 18 9 C23 2 25 -6 23 -14 Z') + inc('M9 -11 C11 -4 14 1 17 5 M14 -11 C16 -5 18 0 19 3', 1.2);
  s += g('M11 -45 L26 -42 L28 -24 L24 -8 L10 -14 Z');
  s += g('M-21 -2 C-14 -7 -15 -14 -18 -21 C-22 -38 -13 -56 5 -57 C18 -57.6 26 -49 26.4 -39.5 L29.8 -21.6 L25.6 -21 L23.4 -32.6 C22.6 -37.6 19 -40.4 15 -39.6 C9.6 -38.6 7 -34.6 8.4 -31 C10 -27.6 15 -27.4 20.6 -28.6 L25.4 -4.6 C16.6 -2.4 9 -6 4.4 -13.6 C-1 -6.4 -9 -1.6 -21 -2 Z');
  s += eyeM(15.4, -34, .92);
  s += inc('M27.6 -23.6 L25 -34.6 C23.6 -40.4 19.4 -42.8 14 -41.8 C7 -40.4 4 -35 6 -29.8 C8 -25.6 13 -25 19 -26 L22.8 -7 C16.6 -6 10.6 -9.4 6.2 -16.8 M-16 -5 C-10 -8 -3 -12 1 -17', 1.25) + spiral(-6, -31, 6, 1.6, 1.2, 1, 1.3) + inc('M22 -49 C10 -55 -6 -51 -13 -38', 1.2);
  if (o.band) s += inc('M23 -47 C10 -53 -8 -49 -17 -33', 3.6, 'rl');
  return s;
}
function attic(o = {}) { // open-faced Attic helmet (Athena)
  let s = crest(o) + head({ ...o, helmet: 1, back: 1 });
  s += g('M18 -43 C19 -53 10 -60 -1 -59 C-16 -58 -23 -46 -20 -31 C-19 -24 -20 -18 -25 -12 C-17 -11 -10 -15 -7 -22 C-6 -28 -4 -32 -1 -34 C2 -37 6 -39 9 -42 Z') + inc('M16 -46 C6 -46 -4 -40 -8 -28', 1.4) + spiral(-8, -42, 6, 1.5, 0, 1, 1.4) + inc('M17 -45.6 C6 -51 -8 -48 -16 -34', 2.6, 'rl');
  return s;
}
// ---------------------------------------------------------------- hands
const fist = '<path class="H" d="M-6 -4 C-3 -8 5 -8 7 -3 C8.6 2 6 7 1 7.6 C-4 8 -8 3 -6 -4 Z"/><path class="K" stroke-width="1.2" d="M1 -6 L2 1 M4.4 -5 L4.6 1.6 M-2 -5 L-1.4 0"/>';
const open = '<path class="H" d="M-5 -5 C-2 -6 1 -4 4 1 L7 14 C8 17 5 18 4 15 L1.4 6 L3.4 18 C3.6 21 .6 21 0 18 L-1.6 7 L-1.8 18 C-2 21 -5 20.6 -5 17.6 L-4.8 6 L-7.4 14 C-8.6 16.6 -11 15.4 -10 12.6 L-8 0 Z"/>';
const hand = (t, sk) => (t === 'open' ? open : fist).replace(/class="H"/g, 'class="' + sk + '"').replace(/class="K"/g, 'class="' + (sk === 'w' ? 'gl' : 'i') + '"');
function arm(S, a, b, sk = 'g', h = 'fist', ha = 0, k = 1) { // shoulder, upper-arm angle, elbow bend (forearm swings forward)
  const E = add(S, dir(a, 41 * k)), W = add(E, dir(a + b, 37 * k)), H = add(W, dir(a + b, 5)), li = sk === 'w' ? 'gl' : 'i';
  const L = limb([[S[0], S[1], 10.5, 10.5], [lerp(S[0], E[0], .45), lerp(S[1], E[1], .45), 9, 10], [E[0], E[1], 7, 7], [lerp(E[0], W[0], .35), lerp(E[1], W[1], .35), 8, 7.4], [W[0], W[1], 4.6, 4.6]]);
  const s = grp(H[0], H[1], -(a + b) + ha, hand(h, sk)) + g(L.d, sk) + (sk === 'w' ? '' : L.line([[.12, .35], [.26, .55], [.4, .3]], 1.4) + L.line([[.16, -.5], [.3, -.6], [.42, -.4]], 1.3) + L.line([[.58, .4], [.72, .5], [.88, .3]], 1.2)) + L.line([[.95, -.9], [.955, 0], [.95, .9]], sk === 'w' ? 2.4 : 1.6, sk === 'w' ? 'rl' : 'i');
  return { s, E, W, H };
}
// ---------------------------------------------------------------- legs
const TH = 68, SH = 61;
function legGeo(l) { const K = dir(l[0], TH), A = add(K, dir(l[0] - l[1], SH)), fa = l[2] || 0, c = Math.cos(fa * R), s = Math.sin(fa * R), pt = (x, y) => [A[0] + x * c - y * s, A[1] + x * s + y * c]; return { K, A, fa, low: Math.max(pt(-8, 9)[1], pt(25, 9)[1]) }; }
function leg(H, l, o = {}) {
  const q = legGeo(l), K = add(H, q.K), A = add(H, q.A), M = (t) => [lerp(K[0], A[0], t), lerp(K[1], A[1], t)], m = [lerp(H[0], K[0], .45), lerp(H[1], K[1], .45)], sk = o.skin || 'g', li = 'i';
  const L = limb([[H[0], H[1], 19, 16], [m[0], m[1], 16, 17], [lerp(H[0], K[0], .82), lerp(H[1], K[1], .82), 10.5, 12], [K[0], K[1], 9, 10.4], [...M(.28), 13, 8], [...M(.62), 9.4, 6.4], [A[0], A[1] + 1, 5.6, 5.4]]);
  let s = grp(A[0], A[1], q.fa, g('M-6 -5 C-8 1 -10 5 -9 9 L25 9 C30 9 30 4.6 26 3.8 C18 2 10 0 6.4 -6 Z', sk) + inc('M20 4.4 L19 9 M15 3 L14 9', 1.1) + inc('M-3 2 a2.4 2.4 0 1 0 .1 0', 1.1));
  s += g(L.d, sk);
  s += L.line([[.10, .45], [.24, .62], [.37, .42]], 1.6) + L.line([[.14, -.35], [.28, -.5], [.40, -.3]], 1.4);
  if (o.greave !== 0) {
    s += L.line([[.465, -.95], [.452, -.3], [.43, .3], [.45, .95]], 1.7) + L.line([[.49, -.95], [.478, -.2], [.46, .5], [.475, .95]], 1.2);
    const k = L.at(.55, .25); s += spiral(k[0], k[1], 5, 1.4, 2, 1, 1.3) + L.line([[.60, .3], [.74, -.1], [.92, .1]], 1.3) + L.line([[.58, -.45], [.70, -.62], [.84, -.4]], 1.3) + L.line([[.955, -1], [.96, 0], [.955, 1]], 1.6);
    if (o.red) s += L.line([[.51, -.98], [.505, 0], [.49, .98]], 3, 'rl');
  } else s += L.line([[.46, .2], [.50, .7], [.54, .3]], 1.4) + L.line([[.58, -.4], [.70, -.6], [.82, -.3]], 1.4) + L.line([[.6, .4], [.78, .3], [.94, .2]], 1.2);
  return s;
}
const hipY = (a, b) => -Math.max(legGeo(a).low, legGeo(b).low);
// walking: p in cycles, m from 0 (standing) to 1 (full stride)
function walk(p, m = 1, stand = [[13, 4, 0], [-13, 5, 6]], amp = 19) {
  const one = (ph, st) => { const s = Math.sin(ph), c = Math.cos(ph), a = 3 + amp * s, k = 5 + 44 * Math.pow(cl(c), 1.4) * (1 - .35 * cl(s)) + (s < -.3 && c < 0 ? 8 * (-s - .3) : 0), f = c < .35 && s < 0 ? cl(-s * 1.15) * 26 : c > 0 ? 14 * cl(c) * cl(-s + .5) : 0; return st.map((v, i) => lerp(v, [a, k, f][i], m)); };
  return [one(p * 2 * Math.PI, stand[0]), one(p * 2 * Math.PI + Math.PI, stand[1])];
}
// ---------------------------------------------------------------- shields, spears
function star(n, a, b, c = 'w') { let P = []; for (let i = 0; i < n * 2; i++) { const t = i * Math.PI / n - Math.PI / 2, r = i % 2 ? b : a; P.push([Math.cos(t) * r, Math.sin(t) * r]); } return g(poly(P, 1), c); }
function blazon(k) {
  let s = '';
  if (k === 'sun') { for (let i = 0; i < 16; i++) s += '<path class="w" transform="rotate(' + i * 22.5 + ')" d="M-3.4 -15 L0 -' + (i % 2 ? 27 : 36) + ' L3.4 -15 Z"/>'; return s + dot(0, 0, 13, 'wd') + dot(0, 0, 8.6, 'gd') + dot(0, 0, 4, 'wd'); }
  if (k === 'star') return star(8, 35, 11) + dot(0, 0, 5, 'gd');
  if (k === 'serpent') return inc('M-22 22 C-34 4 -12 -4 -4 6 C4 16 20 10 14 -4 C8 -18 -12 -10 -8 -24 C-6 -32 6 -33 12 -28', 6.6, 'wl') + g('M9 -33 C16 -35 23 -31 27 -26 C21 -23 14 -23 9 -24 Z', 'w') + inc('M27 -26 L34 -28 M27 -26 L34 -23', 1.6, 'rl') + dot(16, -29.4, 1.6, 'gd') + inc('M-20 17 l5 -4 M-9 1 l1 7 M6 11 l4 5 M14 0 l-6 1 M1 -14 l-1 6', 1.6, 'gl');
  if (k === 'crescent') return g('M8 -33 A33 33 0 1 0 8 33 A39 39 0 0 1 8 -33 Z', 'w') + star(6, 9, 3.6).replace('<path', '<path transform="translate(14 0)"');
  if (k === 'triskeles') { for (let i = 0; i < 3; i++) s += '<g transform="rotate(' + i * 120 + ')"><path class="w" d="M-5 0 C-7 -9 -6 -16 -1 -20 C5 -18 12 -18 17 -16 L20 -28 L30 -27 C31 -23 28 -22 24.6 -22 L21 -9 C14 -9 8 -10 4 -10 L5 0 Z"/></g>'; return s + dot(0, 0, 6.5, 'wd'); }
  if (k === 'tripod') return g('M-20 -20 C-20 -4 20 -4 20 -20 Z', 'w') + inc('M-16 -12 L-19 32 M16 -12 L19 32 M0 -8 L0 32 M-17 14 L17 14', 4, 'wl') + '<circle class="wl" stroke-width="3.4" cx="-13" cy="-27" r="6"/><circle class="wl" stroke-width="3.4" cx="13" cy="-27" r="6"/>';
  if (k === 'bird') return g('M-34 6 C-22 -4 -16 -10 -4 -8 C6 -22 20 -30 34 -30 C28 -20 24 -12 14 -4 C20 0 26 0 32 -4 C30 8 18 12 6 8 C-2 14 -8 26 -14 30 C-16 22 -14 14 -10 8 C-18 10 -26 10 -34 6 Z', 'w') + inc('M4 -8 L24 -24 M8 -4 L22 -14', 1.8, 'gl');
  if (k === 'bull') return g('M-20 -14 C-30 -18 -32 -28 -28 -36 C-26 -26 -20 -24 -12 -24 L12 -24 C20 -24 26 -26 28 -36 C32 -28 30 -18 20 -14 C20 -4 12 14 9 26 C4 32 -4 32 -9 26 C-12 14 -20 -4 -20 -14 Z', 'w') + dot(-9, -8, 2.6, 'gd') + dot(9, -8, 2.6, 'gd') + inc('M-5 24 Q0 20 5 24 M-10 -20 Q0 -14 10 -20', 1.8, 'gl');
  for (let i = 0; i < 9; i++) s += dot(Math.cos(i * 40 * R) * 27, Math.sin(i * 40 * R) * 27, 5.4, 'wd'); return s + dot(0, 0, 10, 'wd');
}
function shield(kind, red = 1, r = 58) {
  let s = '<circle class="g" r="' + r + '"/>'; let d = ''; for (let i = 0; i < 36; i++) d += dot(Math.cos(i * 10 * R) * (r - 4), Math.sin(i * 10 * R) * (r - 4), 1.5);
  s += d + '<circle class="i" stroke-width="1.5" r="' + (r - 7.6) + '"/>' + (red ? '<circle class="rl" stroke-width="5" r="' + (r - 12) + '"/>' : '') + '<circle class="i" stroke-width="1.3" r="' + (r - 16) + '"/>';
  return s + grp(0, 0, 0, blazon(kind), (r - 17) / 41);
}
function inside(r = 58) { // the hollow of a shield, with arm band and tassels
  return '<circle class="g" r="' + r + '"/><circle class="i" stroke-width="1.6" r="' + (r - 6) + '"/><circle class="r" r="' + (r - 9) + '"/><circle class="i" stroke-width="1.4" r="' + (r - 12) + '"/>' + inc('M0 ' + (-r + 12) + 'L0 ' + (r - 12), 9, 'gl') + inc('M-4.6 ' + (-r + 12) + 'L-4.6 ' + (r - 12) + 'M4.6 ' + (-r + 12) + 'L4.6 ' + (r - 12), 1.2);
}
const spear = (x, y, a, back, fore) => { const p = [Math.cos(a * R), Math.sin(a * R)]; return grp(x, y, a, inc('M' + -back + ' 0 L' + fore + ' 0', 8, 'cs') + inc('M' + -back + ' 0 L' + fore + ' 0', 4.6, 'gl') + g('M' + (fore - 2) + ' -3.4 C' + (fore + 10) + ' -9 ' + (fore + 26) + ' -5 ' + (fore + 42) + ' 0 C' + (fore + 26) + ' 5 ' + (fore + 10) + ' 9 ' + (fore - 2) + ' 3.4 Z') + inc('M' + (fore + 4) + ' 0 L' + (fore + 34) + ' 0', 1.3) + g('M' + -back + ' -2.6 L' + (-back - 16) + ' 0 L' + -back + ' 2.6 Z')); };
// ---------------------------------------------------------------- a warrior
function warrior(p) {
  const [lf, lb] = p.legs, hy = p.hy == null ? hipY(lf, lb) : p.hy, H = [0, hy], ln = p.lean || 0, up = (d, x = 0) => { const v = dir(180 - ln, d); return [H[0] + v[0] + x * Math.cos(ln * R), H[1] + v[1] + x * Math.sin(ln * R)]; };
  const hA = p.head || 0, N = up(88), SB = up(75, -15), SF = up(75, 15), T = (x, y) => up(y, x), P = (...a) => a.map(q => T(q[0], q[1]));
  let s = '';
  // cloak behind
  if (p.cloak) { const w = p.wind || 0, a = T(4, 86), b = T(-20, 80); const Q = [a, b, T(-32 - w * .3, 50), T(-40 - w * .8, 10), T(-46 - w * 1.4, -34), T(-52 - w * 1.8, -66), T(-41 - w * 1.4, -60), T(-37 - w * 1.2, -74), T(-27 - w * .9, -56), T(-22 - w * .7, -66), T(-12, -30), T(-6, 30)]; s += g(poly([...spl(Q.slice(0, 6)), ...Q.slice(6)], 1), 'r'); s += inc(curve(P([-17, 74], [-27 - w * .3, 30], [-36 - w, -20], [-43 - w * 1.4, -58])) + curve(P([-11, 70], [-19 - w * .2, 20], [-27 - w * .7, -24], [-31 - w, -58])) + curve(P([-6, 60], [-12, 16], [-18 - w * .3, -24], [-23 - w * .6, -52])), 1.7); s += inc(poly(P([-50 - w * 1.8, -58], [-41 - w * 1.4, -53], [-37 - w * 1.2, -67], [-27 - w * .9, -49], [-22 - w * .7, -59])), 1.4); }
  // far arm, far shield
  const AF = arm(SF, p.armF[0], p.armF[1], 'g', p.handF || 'fist', p.haF || 0);
  if (p.shieldF) s += grp(...p.shieldF.slice(0, 2).map((v, i) => v + AF.W[i]), p.shieldF[4] || 0, p.shieldF[3] === 'in' ? inside() : shield(p.shieldF[3]), p.shieldF[2], 1);
  if (p.spearF) s += spear(AF.H[0], AF.H[1], ...p.spearF);
  if (!p.hideF) s += AF.s;
  s += leg([H[0] - 2, H[1]], lb, { red: p.red }) + leg([H[0] + 3, H[1]], lf, { red: p.red });
  // pleated skirt following the thighs
  const kf = dir(lf[0], TH), kb = dir(lb[0], TH), fr = kf[0] >= kb[0] ? kf : kb, bk = kf[0] >= kb[0] ? kb : kf, hem = .52, WL = T(-17, 13), WR = T(17, 13), HF = [H[0] + fr[0] * hem + 20, H[1] + Math.max(fr[1] * hem, 14) + 2], HB = [H[0] + bk[0] * hem - 20, H[1] + Math.max(bk[1] * hem, 14) + 2], sag = 5;
  const he = t => [lerp(HB[0], HF[0], t), lerp(HB[1], HF[1], t) + Math.sin(t * Math.PI) * sag + (Math.round(t * 16) % 2 ? 2.6 : 0)], wa = t => [lerp(WL[0], WR[0], t), lerp(WL[1], WR[1], t)];
  const HP = []; for (let i = 0; i <= 16; i++) HP.push(he(i / 16));
  s += g(poly([WL, ...HP, WR], 1)); const n = 8; for (let i = 0; i < n; i++) if (i % 2 === (p.sk || 0)) s += g(poly([wa((i + .08) / n), he(i / n), he((i + .5) / n), he((i + 1) / n), wa((i + .92) / n)], 1), 'rn'); let q = ''; for (let i = 1; i < n; i++) q += poly([wa(i / n), he(i / n)]); s += inc(q, 1.4);
  s += inc(poly(HP.map((h, i) => { const w = wa(i / 16); return [lerp(h[0], w[0], .14), lerp(h[1], w[1], .14)]; })), 1.3);
  // sword
  if (p.sword) { const c = T(-12, 26); s += grp(c[0], c[1], ln + 62, g('M-14 -4.6 L58 -3.4 L64 0 L58 4 L-14 4.6 Z') + inc('M-8 -4 L-8 4 M-3 -4 L-3 4 M50 -3 L50 3.6 M2 0 L46 .4', 1.3) + g('M-14 -7 L-18 -7 L-18 -3 L-32 -3 L-32 -6 L-37 -6 L-37 6 L-32 6 L-32 3 L-18 3 L-18 7 L-14 7 Z', 'w')); }
  // cuirass
  const C = [[-18, 9], [-15.5, 22], [-20, 46], [-25, 66], [-20, 80], [-9, 86], [0, 88], [9, 86], [20, 80], [27, 64], [24, 46], [16.5, 24], [19, 9]];
  s += g(curve(P(...C)) + 'Z');
  s += inc(curve(P([-10, 84], [0, 77], [10, 84])), 1.7) + inc(curve(P([-19, 12], [0, 8.6], [19, 12])), 1.6) + inc(curve(P([-17, 18], [0, 14.6], [17.6, 18])), 1.2);
  for (const d of [-1, 1]) { const c = T(d * 11.4 + 1, 60); s += spiral(c[0], c[1], 8.4, 1.8, d > 0 ? 2.8 : .4, d, 1.6, p.chest || 'i'); }
  s += inc(curve(P([-12, 46], [-6, 40], [1, 42], [8, 40], [15, 46])) + curve(P([1, 42], [1, 32], [1, 22])) + curve(P([-10, 30], [-4, 27], [1, 29], [7, 27], [12, 30])), 1.4);
  if (p.scale) { let d = ''; for (let y = 24; y < 76; y += 7) for (let x = -20 + (y % 2) * 3.5; x < 22; x += 7) { const a = T(x, y), b = T(x + 3.5, y - 4), e = T(x + 7, y); d += 'M' + f1(a[0]) + ' ' + f1(a[1]) + 'Q' + f1(b[0]) + ' ' + f1(b[1] + 2) + ' ' + f1(e[0]) + ' ' + f1(e[1]); } s += '' + inc(d, 1); }
  if (p.sword) { const a = T(17, 80), b = T(-15, 24); s += inc(poly([a, b]), 5.4, 'cs') + inc(poly([a, b]), 3.4, 'gl'); for (let i = 0; i < 9; i++) s += dot(lerp(a[0], b[0], i / 8), lerp(a[1], b[1], i / 8), 1.3, 'wd'); }
  // head, near arm
  const hd = grp(N[0], N[1] + 2, ln * .5 + hA, (p.open ? head : helmet)({ sway: p.wind || 0, ...p.look }));
  const AN = arm(SB, p.armN[0], p.armN[1], 'g', p.handN || 'fist', p.haN || 0);
  if (p.headLast) { s += (p.spearN ? spear(AN.H[0], AN.H[1], ...p.spearN) : '') + AN.s + hd; } else { s += hd + (p.spearN ? spear(AN.H[0], AN.H[1], ...p.spearN) : '') + AN.s; }
  if (p.shieldN) s += grp(AN.W[0] + p.shieldN[0], AN.W[1] + p.shieldN[1], p.shieldN[4] || 0, shield(p.shieldN[3], p.red !== 2), p.shieldN[2], 1);
  return s;
}
// ---------------------------------------------------------------- long-robed figures
function robed(p) {
  const h = p.h || 1, sk = p.white ? 'w' : 'g', li = 'i', ln = p.lean || 0, bow = p.bow || 0, sw = p.sway || 0, st = p.step || 0, main = p.robe || 'g';
  const hip = [0, -128], up = (x, y) => { const b = ln + bow * cl((y - 6) / 60), v = dir(180 - b, y); return [hip[0] + v[0] + x * Math.cos(b * R), hip[1] + v[1] + x * Math.sin(b * R)]; }, P = (...a) => a.map(q => up(q[0], q[1]));
  let s = ''; const N = up(1, 87), SB = up(-13, 76), SF = up(14, 76);
  const AF = arm(SF, ...(p.armF || [20, 40]), sk, p.handF || 'open', p.haF || 0); if (p.behind) s += p.behind(AF); s += AF.s;
  // feet
  for (const [x, l] of [[-12 - st * 13, cl(st) * 5], [9 + st * 13, cl(-st) * 5]]) s += grp(x, -9 - l, l * 2, g('M-7 -8 C-9 1 -10 5 -9 9 L24 9 C29 9 29 5 25 4 C16 2 9 -2 6 -8 Z', sk));
  const hb = -34 - sw, hf = 32 - sw * .4 + Math.abs(st) * 4;
  s += g(poly([...spl([up(-9, 85), up(-19, 78), up(-19, 50), up(-14, 26), [-19, -108], [-24 - sw * .3, -60], [hb, -9]]), [hb + 12, -7], [hb + 14, -10], [hb + 26, -8], [hb + 28, -11], [hf - 24, -9], [hf - 22, -12], [hf - 10, -9], ...spl([[hf, -11], [25, -60], [20, -108], up(14, 26), up(20, 50), up(19, 78), up(9, 85)])], 1), main);
  // folds, dotted pattern, bordered hem
  let f = ''; for (const t of [-.72, -.45, -.15, .15, .45, .74]) f += curve([[t * 16, -104], [t * 21 - sw * .3, -64], [lerp(hb, hf, (t + 1) / 2), -26]]); s += inc(f, 1.4);
  for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) { const t = (x + .5) / 6 * 2 - 1, yy = -96 + y * 15; s += (x + y) % 2 ? '' : dot(lerp(t * 17, lerp(hb, hf, (t + 1) / 2), (yy + 104) / 100), yy, 1.7, main === 'r' ? 'ic' : (x % 4 ? 'ic' : 'rd')); }
  const hl = y => [[lerp(-19, hb, (y + 108) / 99), y], [lerp(20, hf, (y + 108) / 99), y - 1]]; s += inc(poly(hl(-23)) + poly(hl(-13)), 1.5); { const [a, b] = hl(-18); let z = ''; for (let i = 0; i < 10; i++) { const x = lerp(a[0], b[0], (i + .5) / 10); z += 'M' + f1(x - 2.4) + ' -15.4 L' + f1(x) + ' -21 L' + f1(x + 2.4) + ' -15.4'; } s += inc(z, 1.4); }
  // belt and bodice
  if (!p.mantle) s += inc(curve(P([-15, 25], [0, 21], [15, 25])), 5, 'rl') + inc(curve(P([-15, 29], [0, 25], [15, 29])) + curve(P([-15, 21], [0, 17], [15, 21])), 1.3);
  s += inc(curve(P([-9, 82], [0, 75], [9, 82])), 1.6) + (p.mantle ? '' : inc(curve(P([-17, 50], [0, 44], [17, 50])) + curve(P([-17, 45], [0, 39], [17, 45])), 1.3));
  if (p.aegis) { s += g(curve(P([-22, 82], [-30, 60], [-24, 40], [-6, 34], [10, 36], [26, 44], [30, 62], [20, 82], [0, 86])) + 'Z', 'g'); let d = ''; for (let y = 42; y < 78; y += 6.4) for (let x = -24; x < 24; x += 6.4) { const a = up(x + (y % 2 ? 3 : 0), y), b = up(x + 3.2, y - 4), e = up(x + 6.4, y); d += poly([a, b, e]); } s += inc(d, 1); for (let i = 0; i < 9; i++) { const a = -200 + i * 27.5, c = up(Math.cos(a * R) * 29, 58 - Math.sin(a * R) * 25); s += grp(c[0], c[1], a + 90, inc('M0 4 C-6 -2 6 -7 0 -13 C-4 -17 -1 -20 4 -19', 2.8, 'rl')); } }
  if (p.mantle) { // himation: over the far shoulder, across the body, zig-zag fall
    const c = p.mantle; s += g(poly([...spl(P([12, 88], [20, 80], [22, 52], [19, 26])), ...spl([[24, -92], [29, -58]]), [20, -50], [17, -60], [6, -46], [2, -56], [-10, -40], [-14, -50], [-27, -32], ...spl([[-27, -70], [-22, -108], up(-18, 24), up(-8, 44), up(0, 66), up(2, 86)])], 1), c);
    s += inc(curve([up(14, 78), up(6, 50), [-6, -116], [-22, -78]]) + curve([up(17, 66), up(12, 34), [2, -104], [-18, -56]]) + curve([up(19, 48), [14, -108], [4, -78], [-6, -52]]) + curve([[21, -100], [17, -78], [10, -58]]), 1.6);
    s += inc(poly([[27, -66], [20, -57], [17, -67], [6, -53], [2, -63], [-10, -47], [-14, -57], [-26, -40]]), 1.5);
    for (const q of [[2, 58], [-8, 28], [12, 22]]) { const c2 = up(...q); s += rosette(c2[0], c2[1], 5.4, 'wd'); } s += rosette(6, -86, 5.4, 'wd') + rosette(-13, -72, 5.4, 'wd');
  }
  s += grp(N[0], N[1], bow * .35 + ln * .4 + (p.head || 0), (p.athena ? attic : head)({ white: p.white, ...p.look }));
  const AN = arm(SB, ...(p.armN || [10, 60]), sk, p.handN || 'open', p.haN || 0); if (p.held) s += p.held(AN, AF);
  if (!p.hideN) s += AN.s; if (p.over) s += p.over(AN, AF);
  if (p.sleeve !== 0 && !p.hideN) s += g(curve([up(-24, 82), up(-6, 84), add(SB, dir((p.armN || [10])[0], 24)).map((v, i) => v + (i ? 4 : 9)), add(SB, dir((p.armN || [10])[0], 26)).map((v, i) => v + (i ? 4 : -11))]) + 'Z', p.mantle && p.mantle !== 'g' ? 'g' : main) + '';
  return s;
}
function kithara(k = 0) { // concert lyre, origin at the strings' middle
  let s = g('M-22 30 C-26 44 22 44 20 30 L17 8 C22 -4 30 -14 27 -34 C26 -42 18 -44 17 -36 C17 -24 10 -16 7 -2 L-9 -2 C-12 -16 -20 -24 -20 -36 C-21 -44 -29 -42 -30 -34 C-32 -14 -24 -4 -19 8 Z') + g('M-36 -50 L34 -50 L34 -43 L-36 -43 Z', 'w') + inc('M-16 26 C-10 32 8 32 14 26 M-14 12 L12 12', 1.5) + dot(-18, 22, 2.2) + dot(16, 22, 2.2);
  let q = ''; for (let i = 0; i < 7; i++) { const x = -9 + i * 2.7, w = Math.sin(k * 50 + i * 2.3) * .8 * (Math.sin(k * 6.2832 * 1 + i) > .3 ? 1 : 0); q += 'M' + f1(x - 2) + ' -46 Q' + f1(x + w) + ' -14 ' + f1(x) + ' 24'; } return s + inc(q, 1.1, 'wl');
}
// ---------------------------------------------------------------- horse
function hleg(H, a, k = 1, fore = 1, c = 'g') { // angles: upper, lower, pastern (from straight down, + forward)
  const li = c === 'w' ? 'gl' : 'i', U = fore ? 48 : 52, Lw = fore ? 44 : 46, K = add(H, dir(a[0], U)), F = add(K, dir(a[1], Lw)), E = add(F, dir(a[2], 11));
  const L = limb([[H[0], H[1], fore ? 17 : 25, fore ? 15 : 21], [lerp(H[0], K[0], .5), lerp(H[1], K[1], .5), fore ? 10 : 15, fore ? 9.4 : 11], [K[0], K[1], fore ? 6.4 : 8, 6.6], [lerp(K[0], F[0], .3), lerp(K[1], F[1], .3), 4.6, 4.4], [lerp(K[0], F[0], .85), lerp(K[1], F[1], .85), 4.2, 4], [F[0], F[1], 6, 5], [E[0], E[1], 4.4, 4.8]]);
  return grp(E[0], E[1], -a[2] * .7, g('M-6 -4 L6 -5 L10 10 L-7 10 Z', c) + inc('M-6 1 L8 0', 1.2, li)) + g(L.d, c) + L.line([[.12, .2], [.26, .4], [.4, .2]], 1.4, li) + L.line([[.30, -.6], [.37, 0], [.33, .7]], 1.1, li) + L.line([[.52, -.2], [.66, -.3], [.78, -.1]], 1, li);
}
function horse(p = {}) {
  const c = p.c || 'g', li = c === 'w' ? 'gl' : 'i', L = p.legs, y = p.y || 0, pit = p.pitch || 0, tw = p.tail || 0; let s = '';
  const rot = (x, yy) => { const a = pit * R; return [x * Math.cos(a) - (yy + 130) * Math.sin(a), -130 + y + x * Math.sin(a) + (yy + 130) * Math.cos(a)]; };
  const T0 = rot(-112, -152), tl = limb([[...T0, 6, 5], [T0[0] - 20, T0[1] - 6 + tw * .2, 7, 7], [T0[0] - 42 - tw * .3, T0[1] + 12 + tw * .2, 10, 9], [T0[0] - 54 - tw * .7, T0[1] + 46 - tw * .5, 10, 9], [T0[0] - 62 - tw * 1.2, T0[1] + 84 - tw * 1.2, 2, 2]]);
  s += g(tl.d, p.mane || c); for (const q of [-.55, 0, .55]) s += tl.line([[.1, q * .6], [.4, q], [.7, q], [.95, q * .4]], 1.2, (p.mane || c) === 'w' ? 'gl' : 'i');
  s += hleg(rot(-80, -118), L[1], 1, 0, c) + hleg(rot(72, -112), L[3], 1, 1, c);
  const O = [[-116, -150], [-104, -168], [-76, -172], [-40, -160], [0, -157], [36, -162], [62, -174], [80, -198], [94, -222], [108, -236], [128, -226], [122, -206], [112, -184], [108, -160], [106, -134], [92, -108], [66, -98], [30, -98], [-10, -104], [-46, -110], [-74, -100], [-104, -102], [-120, -126]].map(q => rot(...q));
  const BD = curve(O, 1); s += g(BD, c); s += hleg(rot(-88, -118), L[0], 1, 0, c) + hleg(rot(84, -112), L[2], 1, 1, c) + g(BD, c + 'n') + (c === 'w' ? '' : '');
  const I = (...a) => curve(a.map(q => rot(...q)));
  s += inc(I([64, -172], [48, -150], [46, -126], [58, -106]) + I([92, -150], [84, -132], [84, -118]) + I([-56, -166], [-46, -144], [-54, -118], [-66, -104]) + I([-92, -160], [-82, -146], [-84, -130]), 1.8, li) + inc(I([-34, -120], [-6, -114], [22, -110]) + I([-28, -128], [-4, -123], [20, -119]) + I([-22, -136], [0, -132], [18, -128]) + I([90, -204], [98, -180], [96, -160]), 1.3, li);
  // mane
  const M = limb([[...rot(112, -240), 3, 4], [...rot(100, -232), 5, 8], [...rot(86, -210), 5, 10], [...rot(72, -186), 5, 10], [...rot(54, -170), 2, 4]].map(q => [q[0], q[1], q[3], q[2]])); s += g(M.d, p.mane || c); let q = ''; for (let i = 1; i < 16; i++) { const a = M.at(i / 16, .9), b = M.at(i / 16 + .03, -.9); q += poly([a, b]); } s += inc(q, 1.2, (p.mane || c) === 'w' ? 'gl' : 'i');
  // head
  const h = rot(110, -231); s += grp(h[0], h[1], (p.head || 0) + pit, g('M-2 -9 L-5 -26 L5 -14 Z', c) + g('M-13 2 C-12 -10 -4 -15 6 -14 C15 -12 20 -6 25 2 L48 32 C53 39 51 46 44 47 L37 45.6 C33 43 32 39 29 35 C24 31 20 30 13 29 C4 28 -6 22 -9 14 Z', c) + g('M4 -12 L5 -30 L13 -10 Z', c) + inc('M8 -11 C1 -2 1 12 9 21 C14 26 22 26 27 24 M7 -25 L8 -14', 1.4, li) + inc('M27 8 L36 20 M40 28 q3 1 4 4 M34.6 42 L42 38.6', 1.3, li) + eyeM(18, 5, .85, li, c === 'w' ? 'gd' : 'ic') + (p.bridle === 0 ? '' : inc('M4 -11 C2 4 6 18 12 28 M30 9 L22 29 M12 28 L37 41 M10 -11 L31 9', 2.4, 'rl')));
  if (p.harness) { s += inc(I([70, -186], [80, -160], [106, -146]), 7, 'cs') + inc(I([70, -186], [80, -160], [106, -146]), 5.4, 'rl'); const w = [[72, -180], [78, -166], [88, -156], [99, -149]].map(q => rot(...q)); for (const e of w) s += dot(e[0], e[1], 1.6, 'wd'); }
  s += inc(I([-110, -128], [-104, -108]) + I([-64, -112], [-70, -96]) + I([62, -112], [68, -98]), 1.4, li);
  return s;
}
const STAND = [[8, -10, 6], [-4, -16, 4], [4, 0, 6], [22, -26, -20]];
function gallop(ph, m = 1) { // archaic gallop: hind legs drive back, fore legs rise and reach
  const w = 2 * Math.PI * ph;
  const hind = d => { const s = Math.sin(w + d), c = Math.cos(w + d); return [2 + 40 * s, -26 + 34 * s - 34 * cl(c), -4 + 30 * s - 50 * cl(c)]; };
  const fore = d => { const s = Math.sin(w + d), c = Math.cos(w + d); return [34 + 40 * s, -4 + 44 * s - 74 * cl(c), -4 + 36 * s - 60 * cl(c)]; };
  const G = [hind(0), hind(.5), fore(2.7), fore(3.3)];
  return { legs: G.map((g, i) => g.map((v, k) => lerp(STAND[i][k], v, m))), y: -m * (10 + 9 * Math.sin(w + .6)), pitch: -m * (3 + 4.5 * Math.sin(w + 2.7)) };
}
return { R, f1, lerp, cl, dir, add, spl, poly, curve, g, inc, dot, grp, limb, spiral, rosette, eyeM, eyeF, head, helmet, attic, crest, arm, leg, legGeo, hipY, walk, blazon, shield, inside, spear, warrior, robed, kithara, horse, hleg, gallop, STAND, hand, star, FACE, eyeOf: 0 };
})();
