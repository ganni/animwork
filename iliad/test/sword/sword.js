// Episode 1, scene 1, "The sword", on the vase. It is the panel of scene 7 at the moment when everything stops, so it is drawn by
// scene 7's own code: build.mjs puts this file behind ../hand/hand.js, and PANEL, anim, X, T and the rest come from there.
// Its narration is window.SWORD (seconds); window.CUES is still scene 7's.
//
// Nothing moves (the script). What moves is the light, the camera, one breath, and a hand. As the voice takes the story away
// ("no commander", "no story") the king goes pale, and then the army and the names: the same paleness as in scene 7, where
// nobody sees her but him. Then the vase runs backwards, past what those ten days were, to clay with nothing on it.
//   u     0   the panel                 u 790 to 1510   more of the army, for one shot
//   u -1900   the pyres (scene 5)       u -3100         the old man before the king (scene 3)       u -4150   bare clay (scene 2 begins on it)
{
  const LINES = window.SWORD.filter((c) => c.say), PICT = window.SWORD.filter((c) => !c.say), END = window.SWORD.at(-1).end;
  // ---------------------------------------------------------------- when things happen: the words, as they are heard in the recording
  const A = LINES[0].sentences[0][0], B = LINES[0].sentences[1][0], C = LINES[1].start, HAND = LINES[0].end;
  const M = {
    light: 2.2, wide: 6.3, card: 5.7, cardOff: A - 0.45, he: A + 0.12, king: A + 1.72, blade: B + 0.22, breath: B + 2.5, army: B + 4.05, alone: B + 5.95, nobody: B + 6.35, story: B + 7.55, gone: B + 7.8,
    clay: HAND - 0.02, brush: HAND + 0.75, white: HAND + 1.2, grab: HAND + 2.75, back: HAND + 5.15, turn: HAND + 5.75, end: END,
  };
  NOW.all(M, LINES);                                                   // (in the reading that is heard: iliad/ep1/when.js)
  const NIGHT = [-2560, -1240], PYRE = -1900, OLD = -3340, HOME = -4150;            // (HOME and scene 2's first picture stand at the same place of the meander and of the grain of the clay)

  // ---------------------------------------------------------------- the clocks
  const T0 = T.grab - 0.2;                                               // scene 7's clock: it stands still with her hand open behind his hair
  const seven = (t) => T0 + clamp(t - M.grab + 0.17, 0, 1.15);
  const turn = (t) => {                                                  // even, with a soft start and a soft end
    const x = clamp(t - M.turn, 0, M.end - M.turn), a = 1.7, b = 1.1, L = M.end - M.turn, top = 1 / (L - a / 2 - b / 2);
    return HOME * top * (x < a ? x * x / (2 * a) : x < L - b ? x - a / 2 : L - a / 2 - b / 2 - (L - x) ** 2 / (2 * b));
  };

  // ---------------------------------------------------------------- the pictures scene 7 has not got
  const logs = () => {
    const ends = (y, xs) => xs.map((x) => '<circle class="glaze" cx="' + x + '" cy="' + y + '" r="10.5"/><circle class="clay-line" stroke-width="1.6" cx="' + x + '" cy="' + y + '" r="5.5"/>').join('');
    const log = (y) => fill('M-78 ' + (y - 7) + ' H78 Q82 ' + y + ' 78 ' + (y + 7) + ' H-78 Q-82 ' + y + ' -78 ' + (y - 7) + ' Z') + line('M-66 ' + (y - 1) + ' H-20 M-6 ' + (y + 2) + ' H40 M50 ' + (y - 2) + ' H68', 1.6, 'clay-line');
    return ends(-10, [-64, -38, -12, 14, 40, 66]) + log(-28) + ends(-46, [-56, -28, 0, 28, 56]);
  };
  const TONGUES = [[-60, 1.7, 0, -40], [58, 1.6, 1, -40], [-28, 2.4, 2, -44], [30, 2.2, 3, -44], [2, 3.0, 4, -46], [-68, 0.75, 5, -4], [-22, 0.6, 6, -4], [26, 0.65, 7, -4], [70, 0.75, 8, -4]], TALL = 5;       // x, size, its own time, y; the tall ones burn behind him, the others under him
  // on each of them one of the men, his eye closed, with the arrow in him that killed him (scene 5)
  const dead = (i) => '<g transform="translate(84 -72) rotate(-90) scale(.6)">' + CAST.soldier([0, 2, 5, 6, 4, 3, 7][i], { stand: true, bare: true, dead: 'laid' }) +
    line('M8 -178 L104 -192', 4) + fill('M88 -190 L112 -203 L122 -201 L106 -192 L123 -186 L113 -182 Z', 'red', 'stroke:var(--accent);stroke-width:1') + '</g>';
  const pyre = (i) => TONGUES.slice(0, TALL).map(tongue).join('') + logs() + dead(i) + TONGUES.slice(TALL).map(tongue).join('');
  const sky = (i) => Array.from({ length: 6 }, (_, j) => '<circle class="white" cx="' + n1(-100 + 200 * hash(i, j)) + '" cy="' + n1(-385 + 150 * hash(i, j + 9)) + '" r="' + n1(1.1 + 2 * hash(i, j + 20) ** 3) + '"/>').join('');
  const tongue = () => ('<g class="fl"><path class="red" d="' + V.FLAME + '"/><path style="fill:#E07B2C" transform="translate(1 -1) scale(.72)" d="' + V.FLAME + '"/><path class="white" transform="translate(1 -1) scale(.40)" d="' + V.FLAME + '"/></g>');
  const PYRES = [-2, -1, 0, 1, 2].map((i) => PYRE + i * 262), MORE = Array.from({ length: 10 }, (_, i) => 790 + i * 80), GUARD = [-3142, -3082, -3022];

  // Her arm twice: dark first, and white over it, as white was painted on these vases. Each is uncovered by the hairs of a brush.
  const ROWS = 27;
  const mask = (k) => '<mask id="s1-' + k + '" maskUnits="userSpaceOnUse" x="-260" y="-420" width="420" height="460"><g class="hairs" fill="none" stroke="#fff" stroke-width="2.2">' +
    Array.from({ length: ROWS }, () => '<path pathLength="1"/>').join('') + '</g><circle class="dry" fill="#fff" r="44"/></mask><g class="' + k + '" mask="url(#s1-' + k + ')"' + (k === 'under' ? ' style="--second:#17110E;--main:#17110E"' : '') + '>' + hold() + '</g>';
  // An arm with flesh on it: from shoulder a over a soft elbow e to wrist b, wide where an arm is wide. Closed, to be filled.
  const flesh = (a, e, b) => {
    const N = 22, wide = [[0, 9.4], [0.2, 8.6], [0.46, 6.6], [0.6, 7.4], [0.78, 5.9], [1, 4.3]], on = [[], []], P0 = mix(a, e, 0.45), P1 = mix(e, b, 0.5);
    const at = (s) => (s < 0.3 ? mix(a, P0, s / 0.3) : s > 0.7 ? mix(P1, b, (s - 0.7) / 0.3) : (() => { const q = (s - 0.3) / 0.4; return mix(mix(P0, e, q), mix(e, P1, q), q); })());
    for (let i = 0; i <= N; i++) {
      const s = i / N, p = at(s), f = at(Math.max(0, s - 0.02)), g = at(Math.min(1, s + 0.02)), d = Math.hypot(g[0] - f[0], g[1] - f[1]) || 1, j = Math.max(1, wide.findIndex(([x]) => x >= s)), r = lerp(wide[j - 1][1], wide[j][1], ease((s - wide[j - 1][0]) / (wide[j][0] - wide[j - 1][0])));
      [1, -1].forEach((k, h) => on[h].push(n1(p[0] - k * r * (g[1] - f[1]) / d) + ' ' + n1(p[1] + k * r * (g[0] - f[0]) / d)));
    }
    return 'M' + on[0].join(' L') + ' L' + on[1].reverse().join(' L') + ' Z';
  };
  const uncover = (el, k, p, S0, E0, H0) => {
    const m = el.querySelector('#s1-' + k), way = (a, b) => { const d = Math.hypot(b[0] - a[0], b[1] - a[1]); return [(b[0] - a[0]) / d, (b[1] - a[1]) / d]; }, f = way(S0, E0), g = way(E0, H0);
    m.querySelectorAll('.hairs path').forEach((h, i) => {
      const o = (i - (ROWS - 1) / 2) * 1.4, from = 0.02 + 0.40 * (0.35 * hash(i >> 2, 6) + 0.65 * hash(i, 7)) ** 1.2, to = from + (1.02 - from) * clamp(p * (1.12 + 0.1 * hash(i, 8)) - 0.1 * hash(i, 9)) ** 1.1;
      h.setAttribute('d', 'M' + n1(S0[0] - f[1] * o) + ' ' + n1(S0[1] + f[0] * o) + ' L' + n1(E0[0] - (f[1] + g[1]) / 2 * o * 1.3) + ' ' + n1(E0[1] + (f[0] + g[0]) / 2 * o * 1.3) + ' L' + n1(H0[0] + g[0] * 32 - g[1] * o) + ' ' + n1(H0[1] + g[1] * 32 + g[0] * o));
      h.setAttribute('stroke-dasharray', '0 ' + from.toFixed(3) + ' ' + Math.max(0, to - from).toFixed(4) + ' 3'); h.style.opacity = p > 0 ? 1 : 0;
    });
    const dry = m.querySelector('.dry'); dry.setAttribute('cx', n1(H0[0])); dry.setAttribute('cy', n1(H0[1])); dry.style.opacity = p >= 1 ? 1 : 0;
  };

  const figs = () => [
    ...PANEL.figs().map((f) => (f.k === 'hold' ? { ...f, svg: mask('under') + mask('over') } : f)),
    ...MORE.map((u, i) => ({ k: 'x' + i, u, flip: true, s: CAST.tall(i + 8), svg: CAST.soldier(i + 8) })),
    ...NIGHT.map((u, i) => ({ k: 'e' + i, u, s: 1, svg: CAST.border() })),
    ...Array.from({ length: 6 }, (_, i) => ({ k: 'z' + i, u: NIGHT[0] + 110 + i * 220, s: 1, svg: sky(i) })),
    ...PYRES.map((u, i) => ({ k: 'p' + i, u, s: 1.12, svg: pyre(i) })),
    ...GUARD.map((u, i) => ({ k: 'w' + i, u, flip: true, s: CAST.tall(i + 1), svg: CAST.soldier(i + 1, { stand: true }) })),       // (between him and the king, and they look at him)
    { k: 'thr2', u: -2790, flip: true, s: S * BIG.aga, svg: throne() }, { k: 'ags', u: -2790, flip: true, s: S * BIG.aga, svg: CAST.agamemnon({ plain: true, seated: true }) }, { k: 'old', u: OLD, s: S, svg: CAST.chryses() },
  ];

  // ---------------------------------------------------------------- the shots: [from, to, [scale, turn of the vase, u, y] at the start, at the end]
  const PANEL_AT = [1.75, 0, 0, 552], FAR = [0.34, 1560, 0, 440];
  const VIEWS = [
    [M.wide, M.he, PANEL_AT, [1.80, 0, 0, 552]],
    [M.he, M.king, [3.9, 0, -118, 470], [4.2, 0, -110, 462]],
    [M.king, M.blade, [3.0, 0, 250, 470], [3.15, 0, 250, 464]],
    [M.blade, M.breath, [5.4, 0, -152, 566], [5.8, 0, -154, 540]],
    [M.breath, M.army, [4.7, 0, -104, 452], [4.95, 0, -102, 448]],
    [M.army, M.alone, [2.5, 790, 0, 560], [2.5, 1150, 0, 560]],
    [M.alone, M.story - 0.15, [2.4, 0, 362, 500], [2.5, 0, 358, 497]],
    [M.story - 0.15, M.clay, [1.75, 0, 0, 540], [1.62, 0, 0, 536]],
    [M.clay, M.back, [3.75, 0, -178, 452], [4.0, 0, -168, 446]],
    [M.back, 1e9, [1.62, 0, 0, 536], [1.8375, 0, 0, 540]],
  ];
  const ease = (p) => p * p * (3 - 2 * p);
  function view(t) {
    if (t < M.wide) { const p = eio(seg(t, M.light + 0.5, M.wide)), q = ease(seg(t, 0, M.wide)); return [Math.exp(lerp(Math.log(FAR[0]), Math.log(PANEL_AT[0]), p)), lerp(FAR[1], 0, q), 0, lerp(FAR[3], PANEL_AT[3], p)]; }
    const [a, b, P, Q] = VIEWS.find(([, e]) => t < e), p = ease(seg(t, a, Math.min(b, M.end)));
    const r = P.map((x, i) => lerp(x, Q[i], a === M.army ? seg(t, a, b) : p));
    if (a === M.back) r[1] = turn(t);
    return r;
  }
  // The light: [when, x, y, how wide (pixels), how dark it is round it]
  const LIGHT = [
    [0, 730, 380, 150, 1], [M.light, 730, 380, 150, 1], [M.light + 1.5, 880, 460, 430, 0.97], [M.wide - 0.5, 960, 540, 1250, 0.55], [M.wide + 0.6, 960, 540, 1500, 0.32], [M.he - 0.01, 960, 540, 1500, 0.32],
    [M.he, 930, 470, 1050, 0.5], [M.king - 0.01, 930, 470, 1000, 0.55], [M.king, 960, 470, 1050, 0.5], [M.blade - 0.01, 960, 470, 1050, 0.5],
    [M.blade, 900, 860, 700, 0.62], [M.breath - 0.01, 960, 330, 760, 0.62], [M.breath, 960, 430, 900, 0.55], [M.army - 0.01, 960, 430, 780, 0.62],
    [M.army, 960, 560, 1200, 0.45], [M.alone - 0.01, 960, 560, 1200, 0.45], [M.alone, 960, 480, 1150, 0.45], [M.story - 0.16, 960, 480, 950, 0.62],
    [M.story - 0.15, 960, 540, 1350, 0.4], [M.gone + 1.1, 800, 560, 640, 0.74], [M.clay - 0.01, 800, 560, 620, 0.76],
    [M.clay, 900, 470, 900, 0.5], [M.back - 0.01, 960, 470, 900, 0.5], [M.back, 800, 560, 760, 0.62], [M.turn + 1.8, 960, 540, 1500, 0.3], [M.turn + 4, 960, 540, 1700, 0], [99, 960, 540, 1700, 0],
  ];
  function light(t) {
    const i = Math.max(0, LIGHT.findLastIndex(([a]) => t >= a)), P = LIGHT[i], Q = LIGHT[i + 1] ?? P, p = ease(seg(t, P[0], Q[0]));
    return P.map((x, k) => lerp(x, Q[k], p)).slice(1);
  }

  const paint = (el, p) => { PAINTS.forEach(([k, c]) => el.style.setProperty(k, 'rgb(' + c.map((x, i) => Math.round(lerp(x, CLAY[i], p))).join(',') + ')')); el.style.setProperty('--worn', (p / 0.74).toFixed(3)); };      // (--worn: how far gold has lost its shine, for the 3D vase)
  const ARMY = [...MEN.map(([u], i) => ['m' + i, u]), ...MORE.map((u, i) => ['x' + i, u]), ['b0', -300], ['b1', 100]];

  kit.scene('s1', {
    init(kit) {
      const w = this.w = V.bookWorld(kit, 's1', { cap: '', turns: [], figs });
      w.ornU = [-900, 1e6];
      w.label.textContent = 'ХАЙЛААН I'; w.line.textContent = 'Ахиллэсийн хилэгнэл';
      w.label.parentElement.style.top = '958px'; w.label.style.fontSize = '30px';
      w.figs.forEach((f) => { if (HALOED.test(f.k) || /^x\d$/.test(f.k)) w.el[f.k].setAttribute('filter', 'url(#s7-halo)'); });
      CAST.wrath(w.el.aga);
      this.ground = CAST.grounds(w.band, 's1', [[...NIGHT, 'night']]);
      this.dark = kit.h('<div style="position:absolute;inset:0;pointer-events:none"></div>'); w.label.parentElement.before(this.dark);
    },
    render(t) {
      const w = this.w, F = {}, [s, rot, u, y] = view(t); w.rot = rot;
      w.figs.forEach((f) => { const k = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -k : k, sy: k, op: 1, r: 0 }; });
      anim(seven(t), F, w);                                              // everyone, as scene 7 has them at that moment
      F.ath.op = F.i1.op = F.face.op = 0;
      // one breath, and he holds it
      const br = eio(seg(t, M.breath + 0.1, M.breath + 1.2)) * (1 - 0.6 * seg(t, M.grab, M.grab + 0.2));
      setT(w.el.ach.querySelector('.w-up'), 'rotate(' + n1(bow(seven(t))) + ' 0 ' + HIP + ') translate(0 ' + n1(-1.6 * br) + ') translate(0 -140) scale(' + (1 + 0.022 * br).toFixed(4) + ' ' + (1 + 0.016 * br).toFixed(4) + ') translate(0 140)');
      // the paint pales: the king, then the army from the middle out, then the names
      const kp = 0.74 * eio(seg(t, M.nobody, M.nobody + 1.0));
      ['aga', 'thr', 'i3'].forEach((k) => paint(w.el[k], kp));
      ARMY.forEach(([k, at]) => { const a = M.story + 0.0011 * Math.abs(at - ACH); paint(w.el[k], 0.74 * eio(seg(t, a, a + 0.8))); });
      const now = (...shots) => shots.some(([a, b]) => t >= a && t < b);              // what the edge of the picture would cut is left out of that shot
      F.i2.op = now([M.king, M.story - 0.15]) || t >= M.clay ? 0 : 1 - eio(seg(t, M.gone + 0.2, M.gone + 1.1));
      F.i3.op = now([M.he, M.king], [M.army, M.alone]) || t >= M.back ? 0 : 1 - eio(seg(t, M.gone, M.gone + 0.9));
      if (now([M.he, M.king], [M.breath, M.army])) F.b0.op = F.b1.op = F.aga.op = 0;
      // the hand
      F.hold.op = t >= M.brush ? 1 : 0;
      if (F.hold.op) {
        // (in scene 7 she stands close behind him; here there is nobody yet, so the arm comes from further off, out of the bare clay)
        const u = w.el.hold.querySelector('.under'), [hx, hy] = u.querySelector('.fst').getAttribute('transform').match(/-?[\d.]+/g).map(Number), e = [hx - 56, hy + 50], s0 = [hx - 150, hy + 42], k = Math.atan2(hy - e[1], hx - e[0]);
        const ha = u.querySelector('.ha'); u.querySelector('.hu').setAttribute('d', 'M0 0'); ha.setAttribute('d', flesh(s0, e, [hx, hy]));
        [ha, w.el.hold.querySelector('.over .ha')].forEach((q) => { q.setAttribute('style', 'fill:var(--second);stroke:#17110E;stroke-width:1.8;stroke-linejoin:round'); });
        ['.fst', '.opn'].forEach((c) => setT(u.querySelector(c), 'translate(' + n1(hx) + ' ' + n1(hy) + ') rotate(' + n1(k * 57.3) + ') scale(1.12)'));
        const bx = lerp(e[0], hx, 0.72), by = lerp(e[1], hy, 0.72);
        u.querySelector('.brace').setAttribute('d', 'M' + n1(bx - 5 * Math.sin(k)) + ' ' + n1(by + 5 * Math.cos(k)) + ' L' + n1(bx + 5 * Math.sin(k)) + ' ' + n1(by - 5 * Math.cos(k)));
        const src = [...w.el.hold.querySelectorAll('.under *')], dst = w.el.hold.querySelectorAll('.over *');
        src.forEach((e, i) => { ['d', 'transform'].forEach((a) => e.hasAttribute(a) && dst[i].setAttribute(a, e.getAttribute(a))); dst[i].style.opacity = e.style.opacity; });
        uncover(w.el.hold, 'under', seg(t, M.brush, M.brush + 0.8), s0, e, [hx, hy]); uncover(w.el.hold, 'over', seg(t, M.white, M.white + 0.85), s0, e, [hx, hy]);
      }
      // what the vase runs back past, its fires burning backwards
      PYRES.forEach((_, i) => w.el['p' + i].querySelectorAll('.fl').forEach((e, j) => {
        const [x, z, n, y0] = TONGUES[j], q = -t * (7 + 1.3 * (n % 3)) + n * 2.3 + i * 1.9;
        setT(e, 'translate(' + n1(x + 3 * Math.sin(q * 0.6)) + ' ' + y0 + ') rotate(' + n1(7 * Math.sin(q * 0.7 + 1)) + ') scale(' + (z * (1.02 - 0.12 * Math.sin(q + 1)) * (Math.sin(q * 0.31) > 0 ? 1 : -1)).toFixed(3) + ' ' + (z * (1.12 + 0.2 * Math.sin(q) + 0.12 * Math.sin(2.3 * q))).toFixed(3) + ')');
      }));
      // and the old man, whose prayer goes back into his hands: he straightens, his arm comes down, he goes away backwards
      const un = eio(seg(t, M.turn + 6.7, M.turn + 8.7));
      CAST.reach(w.el.old, 'fa', [lerp(80, 40, un), lerp(-218, -122, un)]); CAST.nod(w.el.old, lerp(-9, 8, un)); F.old.r = lerp(5, 0, un); F.old.u -= 46 * un;
      w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
      w.orn.forEach((el, i) => V.place(el, w.ornU[i] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[i] - rot) > 1370 ? 0 : 1));
      V.turn(w, rot); this.ground(rot);
      const st = w.band.style;
      st.transformOrigin = '0 0';
      st.transform = 'translate(' + (960 - s * X(u)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
      const [lx, ly, lr, ld] = light(t), c = (a) => 'rgba(14,7,3,' + a.toFixed(3) + ')';
      this.dark.style.background = ld < 0.004 ? 'none' : t < M.light ? '#0b0807' : 'radial-gradient(' + lr.toFixed(0) + 'px ' + (lr * 0.82).toFixed(0) + 'px at ' + lx.toFixed(0) + 'px ' + ly.toFixed(0) + 'px, ' + c(ld * (1 - seg(t, M.light, M.light + 1.1))) + ' 0%, ' + c(ld * Math.max(0.12, 1 - seg(t, M.light, M.light + 1.1))) + ' 45%, ' + c(ld * 0.6) + ' 75%, ' + c(ld) + ' 105%)';
      V.capRender(kit, w.label, t, M.card, M.cardOff); V.capRender(kit, w.line, t, M.card + 0.25, M.cardOff + 0.1);
    },
  });
}
