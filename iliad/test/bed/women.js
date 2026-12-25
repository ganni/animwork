  // ================================================================ Andromache, the nurse with the child, and the women of the house. A sketch: build.mjs puts this inside people_fine.js, before its end, so that
  // they are drawn with the same pen. When the user says yes, it moves into people_fine.js.
  // Hands on the head: so Greek vases since Homer's own time show a woman who mourns. The elbows stand out on both sides, and the face is between them.
  const turnBy = ([x, y], t) => { const c = Math.cos(t * RAD), s = Math.sin(t * RAD); return [x * c - y * s, x * s + y * c]; };
  // a flat hand, the fingers together: laid on hair, on a cushion, under a child. Its zero is the wrist; up -1: its other side
  const flat = (p, a, k = 0.8, side = 1, c = 'white') => '<g class="hand" transform="translate(' + f1(p[0]) + ' ' + f1(p[1]) + ') rotate(' + f1(a) + ') scale(' + k + ' ' + k * side + ')">' + (([st, l]) => F('M1 -6 C3 -11 8 -13.6 11 -12.6 C13 -11.6 11.4 -9 9 -6.4 Z', c, st) + F('M-7 -4.8 C-2 -6.8 4 -7.6 10 -7 L23 -5.4 C27 -4.8 27 -1.4 24.4 -.8 C27.4 -.4 27.2 3 24 3 C24.4 5.4 22 6.2 19 5.8 C17 8 12 7.6 8 7 C2 7.4 -3 6.4 -7 4.6 Z', c, st) + L('M11 -3.4 L24 -.8 M11 0 L23.6 2.8 M10 3.4 L19 5.6', 1.05, l))(c === 'white' ? [SKIN, 'glaze-line'] : [RIM, 'clay-line']) + '</g>';
  // both arms up. (hx, hy), tilt, hk: where her head is, and how far she bows it. The wrists are given as on the head itself, so the hands stay on it
  const onHead = ([hx, hy], tilt, hk, at_ = {}) => {
    const H = (p) => { const q = turnBy([p[0] * hk, p[1] * hk], tilt); return [hx + q[0], hy + q[1]]; }, dir = (a, b) => Math.atan2(b[1] - a[1], b[0] - a[0]) / RAD;
    const N = H(at_.N ?? [-31, -39]), n = H([-9, -60]), K = H(at_.K ?? [34, -55]), k = H([4, -66]);
    const near = arm('na', at_.sn ?? [-12, hy + 24], at_.en ?? [-51, hy - 7], N, 9.2, '', true) + flat(N, dir(N, n), 0.82), far = arm('fa', at_.sf ?? [18, hy + 24], at_.ef ?? [67, hy - 11], K, 8.8, '', true) + flat(K, dir(K, k), 0.8, -1);
    return { near, far };
  };
  // the face of one who cries: her brow drawn up in the middle, her mouth open, a tear. low: she looks down
  // shut: her eyes are closed; still: her mouth is, too (Andromache, before her hands go up)
  const crying = ({ low = 0, eye = 1.32, shut = false, still = false, ...o } = {}) => {
    let s = wface({ nose: -1.8, eye, brow: 0, lid: shut, ...o }).replace('M22.6 -13.8 C24.4 -13.2 25.8 -13.4 27 -14', still ? 'M22 -12 C23.4 -13.6 25.2 -14.2 27 -13.8' : 'M22.4 -12.6 C23.6 -14.2 25.2 -14.4 26.6 -13.6 M22.4 -12.6 C23.4 -10.8 25 -10.4 26.8 -11.2');
    if (shut) s = s.replace('<g class="open">', '<g class="open" style="opacity:0">').replace('<g class="low" style="opacity:0">', '<g class="low">');
    if (low) { const e = eye, x = f1(17.6 + 0.4 * e), y = f1(-30 - 0.5 * e); s = s.replace('cx="' + x + '" cy="' + y + '"', 'cx="' + f1(+x + 1.6) + '" cy="' + f1(+y + low) + '"'); }
    return s + G('M8.6 -37 C13 -38.6 18.6 -41.4 23.4 -43.8', 1.7) + G('M20 -24.4 q-1.4 3.2 -.8 6.4', 1) + '<path class="glaze" d="M19.2 -18.4 q-2.2 3.4 0 4.4 q2.2 -1 0 -4.4 Z"/>';
  };
  // long loose hair: it hangs straight down, however far she bows her head
  const loose = (tilt, c = 'glaze', l = 'clay-line', long = 92) => [[-17, -38, -5, 6.4], [-13, -34, 0, 6.8], [-8, -27, 4, 6.6], [-4, -19, 7, 5.8]].map(([x, y, out, w], i) => { const d = turnBy([out, long - 5 * i], -tilt); return lock([x, y], [x + d[0], y + d[1]], w, c, l, 2.4, 0); }).join('');
  const kerchief = (c = 'red') => F('M26 -47 C20 -61 3 -65 -10 -59 C-25 -53 -32 -37 -28 -22 C-25 -13 -14 -9 -7 -13 C-9 -24 -5 -33 3 -38 C10 -42 19 -44 26 -47 Z', c, INK) + G('M22 -51 C8 -57 -10 -51 -17 -37 C-20 -29 -20 -21 -17 -13 M12 -58 C-4 -61 -20 -51 -24 -36 C-26 -28 -25 -22 -22 -15', 1.2);
  const ribbon = L('M-20.4 -39 C-8 -54 13 -56 26.6 -46.4', 5, 'glaze-line') + L('M-20.4 -39 C-8 -54 13 -56 26.4 -46.4', 3.2, 'red-line');
  const AGE = G('M9 -23.6 q5 3.2 9.4 1.8 M4 -46 q6 -2 11 0', 1.05), GREY = '#EFE7D6';
  const maidOf = {
    first: (t) => [loose(t), wavy()], cloth: () => ['', wavy() + kerchief('white') + rosette(-13, -40, 3.6, 'red') + rosette(-2, -52, 3.2, 'red') + rosette(-20, -25, 3.2, 'red')], girl: (t) => [loose(t, 'glaze', 'clay-line', 84), wavy() + ribbon],
    nurse: () => ['', AGE + wavy(GREY, 'glaze-line') + kerchief('red')],
  };
  const SHAPE = { first: [1, 'glaze', 17, 34, 12], cloth: [0.97, 'red', 18, 35, 6], girl: [0.83, 'white', 16, 30, 18], nurse: [0.95, 'glaze', 21, 37, 13] };       // [size, gown, waist, hem, how far she bows her head]
  // o.arms: where her elbows are, as in onHead; o.far, o.near: other arms than those on her head; o.calm: she doesn't cry; o.tilt: how far she bows her head
  P.mourner = (name, o = {}) => {
    O = o; try {
      const [k, c, wa, hem, bows] = SHAPE[name], tilt = o.tilt ?? bows, g = gown(c, wa, hem, 23), l = ln(c), dark = c !== 'white', [under, over] = maidOf[name](tilt), { near, far } = onHead([4, -214], tilt, 1.06, o.arms);
      const inside = [[-6, -178], [8, -178], [-5, -160], [7, -160]].map(([x, y]) => rosette(x, y, 3.2, dark ? 'white' : 'red')).join('');
      const skirt = name === 'first' ? [-118, -98, -78, -58, -40].map((y) => '<path class="white" d="M' + f1(g.X(0.1, y)) + ' ' + (y - 6) + ' l4.6 6 l-4.6 6 l-4.6 -6 Z"/>').join('') : name === 'cloth' ? [-112, -84, -56].flatMap((y, r) => [-0.55, 0.05, 0.62].map((q) => rosette(g.X(q + (r % 2 ? 0.12 : 0), y), y, 3.2, 'white'))).join('') : '';
      return who(k, wfoot(14) + up(wneck(4, -214) + g.d + falls(g, name === 'first' ? [-0.74, -0.46, -0.2, 0.42, 0.72] : [-0.72, -0.4, -0.06, 0.3, 0.66], -128, l) + skirt + hemline(g.X(-1, -20) + 0.6, g.X(1, -20) - 0.6, -27, 12, c === 'red' ? 'glaze' : 'red', dark ? 'white-line' : 'glaze-line') + inside +
        L('M' + (1 - wa) + ' -147 Q1 -144 ' + (1 + wa) + ' -147', 6, 'glaze-line') + L('M' + (1 - wa) + ' -147 Q1 -144 ' + (1 + wa) + ' -147', 3.6, c === 'white' ? 'red-line' : 'white-line') +
        head(4, -214, tilt, 1.06, under + (o.calm ? wface({ nose: -2.2, eye: 1.36 }) : crying({ low: 0.8, shut: name === 'cloth' })) + earring() + over) + (o.far ?? far) + (o.near ?? near)));
    } finally { O = {}; }
  };

  // the girl hides her face in both hands
  P.weeper = () => P.mourner('girl', { far: arm('fa', [18, -188], [60, -178], [50, -222], 8.6, '', true) + flat([50, -222], -118, 0.95, -1), near: arm('na', [-10, -188], [25, -168], [38, -219], 9, '', true) + flat([38, -219], -99, 1.05, -1) });

  // ================================================================ Astyanax, a year old, in the nurse's arms: his mother's white skin (black, as the vases paint boys, he looked like a doll among them), short dark hair, a purple shirt.
  // He is the only one who doesn't mourn: he pulls at his mother's veil
  const child = () => {
    const skin = (d) => F(d, 'white', SKIN);
    const hd = skin('M-12 7 C-18 -3 -14 -17 -1 -18.4 C9 -19 15.4 -13 16 -6 C16.2 -3 19.4 -.4 19.2 1.4 C18.8 2.8 17 2.8 16.4 3.4 L17.6 6 C17.4 7 16.6 7.2 16 7.4 L16.6 9.4 C16 13 11 15 6 14.6 C-2 14.6 -8 12 -12 7 Z') +
      F('M15 -9.6 C11 -20.6 -4 -23 -12 -15 C-19 -8 -18 4 -11 9.4 C-9 5 -10 0 -6 -4 C-2 -8 1 -7 4 -10 C8 -9 12 -8.6 15 -9.6 Z') + L('M11 -13 C3 -18 -6 -16 -11 -8 M4 -16.6 C-4 -19 -12 -13 -14 -5 M-7 -6 C-11 -2 -12 2 -11 6', 1) +
      F('M4 -1.4 C6.4 -5 12 -5 14.4 -1.6 C12 1 6.6 1 4 -1.4 Z', 'white', 'stroke:var(--ground);stroke-width:1.3;stroke-linejoin:round') + dot(10, -1.8, 2, 'glaze') + G('M4 -5.6 q5 -3 9.6 -1.2', 1.2) + L('M13.4 7 q2 .8 3.6 .2', 1.6, 'red-line') + G('M-4.4 1 a3 3 0 1 1 .4 4.6', 1.1);
    const lg = (x, y, a) => at(x, y, a, skin('M-6 -5 C2 -8 12 -7 19 -5 C22 -2 23 4 23.6 12 L31 14.6 C34 15.6 33.4 19.4 30 19.4 L16 19 C15 12 13 8 11 6 C5 7 -2 7 -6 5 Z') + G('M16 13 h7', 1), 0.84);
    return lg(45, -126, -4) + lg(39, -122, 8) + F(curve([[35, -173], [28, -156], [25, -132], [27, -118], [38, -114], [52, -118], [57, -129], [53, -153], [48, -172]], 1), 'red', INK) + G('M33 -161 q-3 18 -2 38 M41 -147 q-1 14 0 28', 1.1) + L('M29 -122 Q40 -116 54 -123', 2.2, 'white-line') + L('M35 -171 Q42 -165 48.4 -171', 2.2, 'white-line') +
      at(43, -187, 0, hd, 1.04);
  };
  const reaching = () => F(limb([[47, -161, 6, 6], [58, -156, 5.4, 5.4], [68, -161, 4.2, 4.2], [76, -167, 3.4, 3.4]]).d, 'white', SKIN) + F('M73 -166 C73 -171 77 -174 82 -172.6 C86 -171 86 -166 82 -164 C78 -162 74 -163 73 -166 Z', 'white', SKIN) + G('M78 -170 l5 1.6 M78 -167 l5 .6', 1);
  // (both her arms are round him: the far one comes from behind, and its hand lies on his shirt)
  P.nurse = () => P.mourner('nurse', { arms: { ef: [26, -146], sf: [18, -186] }, far: arm('fa', [18, -186], [34, -146], [62, -140], 8.8, '', true) + child() + flat([63, -138], 172, 0.8, -1) + reaching(), near: arm('na', [-13, -188], [-15, -140], [27, -115], 10, '', true) + flat([27, -115], -6, 0.86, -1) });

  // ================================================================ Andromache: a long white veil with a purple border (as in 3D), and a purple gown with black over it
  // rest: her hand lies on something at that place (wrist, and how it is turned); without it both are on her head
  P.andromache = (o = {}) => {
    O = o; try {
      const g = gown('red', 18, 39, 24), WH = 'white', border = (Q) => L(curve(Q), 6.4, 'red-line'), tilt = o.tilt ?? 13, { near, far } = onHead([4, -222], tilt, 1.05, { sn: [-11, -194], sf: [20, -194], N: [-32, -45], K: [35, -59], ef: [68, -230], en: [-54, -226] });
      const back = F(poly([...spl([[0, -214], [-24, -210], [-37, -184], [-43, -140], [-50, -84], [-58, -22]]), [-50, -27], [-46, -17], [-40, -27], [-35, -16], [-30, -27], [-25, -17], ...spl([[-23, -70], [-20, -130], [-12, -180], [4, -204]])], 1), WH, INK) + G(curve([[-12, -207], [-27, -168], [-35, -110], [-48, -34]]) + curve([[-5, -205], [-19, -158], [-27, -104], [-36, -34]]), 1.25) + border([[-22.6, -203], [-33.4, -182], [-39, -140], [-46, -84], [-53.4, -30]]);
      const bodice = F(curve([[-24, -190], [-21, -202], [-6, -206], [5, -199], [16, -206], [23, -202], [26, -190], [23, -168], [20, -145]]) + ' L-18 -145 ' + curve([[-18, -145], [-21, -168], [-24, -190]]).replace('M', 'L') + 'Z') + L(curve([[-20, -188], [-6, -180], [6, -178], [22, -189]]) + curve([[-17, -174], [-4, -167], [8, -165], [20, -173]]), 1.25) + L('M-6 -199 Q5 -188 16 -199', 3, 'white-line') + [[-13, -160], [2, -156], [16, -160]].map(([x, y]) => rosette(x, y, 3.4, 'white')).join('');
      const band = [-0.12, 0.34].map((k) => L(curve([[g.X(k, -138), -138], [g.X(k, -90), -90], [g.X(k, -30), -30]]), 1.8, 'white-line')).join('') + [-124, -106, -88, -70, -52, -36].map((y, i) => i % 2 ? rosette(g.X(0.11, y), y, 3.8, 'white') : '<path class="glaze" d="M' + f1(g.X(0.11, y)) + ' ' + (y - 6.4) + ' l4.6 6.4 l-4.6 6.4 l-4.6 -6.4 Z"/>').join('');
      const over = F('M24.6 -51 C13 -68 -12 -69 -23 -50 C-31 -34 -27 -10 -30 26 L-7 25 C-6 6 -12 -14 -10.6 -28 C-7 -42 9 -50 24.6 -51 Z', WH, 'stroke:none') + G('M-30 26 C-27 -10 -31 -34 -23 -50 C-12 -69 13 -68 24.6 -51', 2) + G('M8 -62 C-8 -61 -19 -51 -21 -34 C-23 -16 -21 0 -23 18 M-2 -57 C-12 -52 -17 -42 -18 -28 C-19 -12 -16 4 -17 19', 1.2) + L('M23 -50 C9 -48.6 -4.6 -41 -8.4 -28 C-11.4 -14 -5 6 -6.6 22', 5.4, 'red-line') + G('M24.6 -48 C10 -47 -2.6 -39.6 -6 -28 C-9 -14 -2.4 6 -3.8 24', 1.3);
      const hand = o.rest && arm('fa', [20, -190], o.rest.e, o.rest.w, 9.4, '', true) + flat(o.rest.w, o.rest.a, 0.86, -1);
      return who(1.03, wfoot(18) + up(back + wneck(4, -222) + g.d + falls(g, [-0.8, -0.46, 0.66], -128, 'glaze-line') + band + hemline(g.X(-1, -20) + 0.8, g.X(1, -20) - 0.8, -27, 12, 'glaze', 'white-line') + bodice + L('M-18 -146 Q1 -143 20.4 -146', 6.2, 'glaze-line') + L('M-18 -146 Q1 -143 20.4 -146', 3.8, 'white-line') +
        head(4, -222, tilt, 1.05, crying({ nose: -1.6, eye: 1.44, low: 1.5, still: !!o.rest }) + earring() + wavy() + over) + (hand || far) + near));
    } finally { O = {}; }
  };
