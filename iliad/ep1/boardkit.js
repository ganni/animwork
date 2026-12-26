// What the rough boards of every episode are made of: figures, the board on the vase, and the grey stand-in for 3D. An episode's own boards.js
// comes after it in the same file (see assemble() in its build.mjs). Rough on purpose: this tests the order, the pace and the framing, not the
// drawing. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js, read only), whose walkLegs and kneelTo are used as
// they are, and with the people of cast.js. Timed by the narration (window.EP, from voice.mjs).
//
// A board has figures on the vase, each at its u, and shots: [when, turn of the vase, scale, u in the middle, y in the
// middle, seconds it takes to get there (0: a cut)]. In a shot the camera creeps in a little. Times come from the lines:
//   c.L(k, j)  line k (from 0) begins its sentence j      c.E(k)  line k ends
//   c.B(k, i)  the pictures before line k begin (i: the i-th of them); k may be one past the last line
const { seg, eo, eio, lerp } = kit;
const V = window.VASE;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const setT = (el, s) => el && el.setAttribute('transform', s);

function clock(n) {
  const cues = window.EP[n].cues, lines = cues.filter((c) => c.say), end = window.EP[n].seconds;
  const before = (k) => {
    const to = k < lines.length ? cues.indexOf(lines[k]) : cues.length, from = k ? cues.indexOf(lines[k - 1]) + 1 : 0;
    return cues.slice(from, to);
  };
  return {
    end, lines,
    L: (k, j = 0) => lines[k].sentences[Math.min(j, lines[k].sentences.length - 1)][0],
    E: (k) => lines[k].end,
    B: (k, i = 0) => { const b = before(k); return b.length ? b[Math.min(i, b.length - 1)].start : lines[k]?.start ?? end; },
    says: (who, t) => lines.reduce((m, l) => (l.who === who ? Math.max(m, clamp(Math.min((t - l.start + 0.15) / 0.3, (l.end + 0.3 - t) / 0.4))) : m), 0),
  };
}

// ---------------------------------------------------------------- figures the kit has not got
const sat = (svg) => svg
  .replace('<g class="w-up">', '<g class="w-up" transform="translate(0 44)">').replace('<g class="w-legs">', '<g class="w-legs" style="opacity:0">').replace('class="w-kneel" style="opacity:0"', 'class="w-kneel"');
const bare = (k, em, o = {}) => V.bareable(k, em, { noSpear: true, noShield: true, noHelm: true, ...o });
const GOLD_STAFF = '<g class="stf"><path class="glaze" d="M57 -300 L63 -300 L59 0 L53 0 Z"/><circle class="clay-line" stroke-width="2" cx="60" cy="-306" r="11"/><circle class="white" cx="60" cy="-306" r="7"/>' +
  [-270, -230, -190, -150, -110].map((y) => '<circle class="white" cx="59" cy="' + y + '" r="3"/>').join('') + '</g>';
// Odysseus with Agamemnon's own staff, which the king has lent him: it turns in his hand, at (65, -152)
const odysseus = () => '<g class="stf"><g transform="translate(-29 0) scale(1.12)">' + CAST.agamemnon().match(/<g class="kst">.*?<\/g>/)[0] + '</g></g><g transform="scale(' + CAST.size('odysseus') + ')">' +
  CAST.odysseus({ plain: true, no: ['na'], add: CAST.arm('na', [34, -200], [44, -164], [62, -169], 12, 'fist') }) + '</g>';
const strike = (el, h) => setT(el.querySelector('.stf'), 'rotate(' + (62 * h).toFixed(1) + ' 65 -152)');
// the hand of the arm c moves from where it was drawn
function wave(el, c, dx, dy) {
  const g = el.querySelector('.' + c); if (!g) return;
  const [ax, ay, ex, ey, hx, hy] = g.at ??= g.querySelector('path').getAttribute('d').match(/-?[\d.]+/g).map(Number);
  CAST.reach(el, c, [hx + dx, hy + dy], { side: Math.sign((hx - ax) * (ey - ay) - (hy - ay) * (ex - ax)) || 1 });
}
// a ship on the beach: the kit's, with a bare mast and its stays (nine years, and nobody leaves a sail up), as on the 3D shore
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, '<path class="glaze-line" stroke-width="2" d="M0 -194 L-186 0 M0 -194 L200 -34"/>');
const throne = () =>V.seated().split('<path class="glaze" d="M-30 -190')[0];
// Achilles lying down: the kit's feasting figure, without his couch
const lying = (k) => { const s = V.couch(k), a = s.indexOf('<path class="glaze" d="M42 -176'); return '<g transform="translate(-150 172)">' + s.slice(a) + '</g>'; };
const bird = () => '<path class="glaze" d="M-30 0 C-16 -10 0 -12 14 -8 L30 -14 L24 -2 C14 8 -6 10 -30 0 Z"/><g class="wng"><path class="glaze" d="M-6 -6 C-18 -34 -40 -48 -62 -50 C-48 -32 -34 -14 -14 -2 Z M4 -8 C10 -34 28 -50 50 -54 C40 -34 28 -16 14 -4 Z"/></g>';
const hills = () => '<path class="glaze" d="M-420 0 L-330 -120 L-290 -90 L-190 -230 L-120 -130 L-70 -170 L20 -40 L60 0 Z"/><path class="white" d="M-190 -230 L-220 -188 L-196 -196 L-176 -180 L-158 -186 Z"/>' +
  '<path class="clay-line" stroke-width="2" d="M-330 -120 L-300 -60 L-320 -20 M-190 -230 L-170 -140 L-200 -60 M-70 -170 L-60 -100 L-80 -30"/>';
const altar = () => '<path class="glaze" d="M-60 0 H60 V-14 H48 V-96 H62 V-112 H-62 V-96 H-48 V-14 H-60 Z"/><path class="red" d="M-48 -40 H48 V-30 H-48 Z"/><g transform="translate(0 -112)">' + V.flame('fl') + '</g>';
const heap = () => '<path class="white" d="M-70 0 C-66 -30 -30 -34 -28 -60 C-10 -76 14 -70 22 -48 C52 -46 66 -24 70 0 Z"/><path class="glaze-line" stroke-width="3" d="M-40 -8 a12 12 0 1 1 1 0 M10 -14 a14 14 0 1 1 1 0 M44 -6 a10 10 0 1 1 1 0 M-8 -44 a10 10 0 1 1 1 0"/>';
const centaur = () => { const h = V.horse('').replace(/<path class="glaze" d="M92 -170[^"]*"\/>/, '').replace('<path class="glaze" d="M166 -260 L170 -286 L180 -262 Z"/>', '').replace('<circle class="clay" cx="192" cy="-246" r="3"/>', '').replace(/<path class="clay-line" stroke-width="2" d="M152 -256[^"]*"\/>/, '');
  return h + '<g transform="translate(98 -28)">' + bare('x', 'dots').match(/<g class="w-up">.*?<\/g>(?=<g class="w-legs">)/)[0] + '</g>'; };
const ox = () => '<path class="glaze" d="M-112 -146 C-74 -164 14 -166 66 -158 C86 -178 108 -182 126 -172 L156 -140 C158 -130 150 -124 140 -126 L116 -128 C108 -108 96 -92 82 -82 L-94 -86 C-114 -98 -124 -128 -112 -146 Z"/>' +
  '<path class="glaze" d="M-100 -100 L-76 -96 L-84 -48 L-80 0 L-98 0 L-102 -48 Z M-70 -96 L-46 -96 L-60 -46 L-56 0 L-74 0 L-78 -46 Z M40 -98 L64 -98 L56 -46 L58 0 L42 0 L40 -46 Z M66 -98 L90 -104 L82 -46 L84 0 L68 0 L66 -46 Z"/>' +
  '<path class="glaze-line" stroke-width="7" d="M112 -172 C100 -192 108 -212 126 -220 M124 -170 C130 -190 146 -198 160 -196"/><path class="glaze-line" stroke-width="5" d="M-112 -142 C-132 -120 -130 -80 -126 -50"/>' +
  '<path class="white" d="M-60 -150 C-40 -160 -10 -158 -4 -140 C-10 -118 -50 -116 -62 -130 Z"/><circle class="clay" cx="124" cy="-152" r="3"/><path class="clay-line" stroke-width="1.8" d="M72 -152 C64 -132 66 -112 76 -96 M-92 -140 C-100 -124 -96 -106 -86 -96"/>';
const corn = (n) => Array.from({ length: n }, (_, i) => { const x = i * 21, h = 104 + (i * 13) % 26, b = (i % 3 - 1) * 6; return '<path class="glaze-line" stroke-width="2.6" d="M' + x + ' 0 Q' + x + ' -' + h / 2 + ' ' + (x + b) + ' -' + h + '"/><ellipse class="red" transform="translate(' + (x + b) + ' -' + (h + 12) + ') rotate(' + b * 2 + ')" rx="4.5" ry="15"/>'; }).join('');
const tripod = (x, s) => '<g transform="translate(' + x + ' 0) scale(' + s + ')"><path class="glaze-line" stroke-width="4" d="M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0"/><path class="glaze" d="M-32 -66 H32 C32 -40 18 -28 0 -28 C-18 -28 -32 -40 -32 -66 Z"/><path class="red" d="M-32 -62 H32 V-55 H-32 Z"/>' +
  '<path class="glaze-line" stroke-width="4" d="M-20 -66 C-22 -88 -4 -88 -6 -66 M6 -66 C4 -88 22 -88 20 -66"/></g>';
const cloud = () => '<g style="stroke:var(--ground);stroke-width:5;stroke-linejoin:round">' + V.cloud() + '</g>' + V.cloud();       // (white on white: with a line round it)
const peak = () => '<path class="stone" d="M-420 0 L-330 -34 L-250 -30 L-170 -62 L170 -62 L250 -34 L340 -40 L430 0 Z"/>';
const chariotIdle = () => '<path class="glaze" d="M-58 -120 C-40 -150 40 -150 60 -120 L70 -40 H-66 Z"/><path class="red-line" stroke-width="3" d="M-56 -112 C-20 -126 30 -126 58 -112 M-60 -84 C-20 -96 30 -96 64 -84"/>' +
  '<circle class="glaze-line" stroke-width="9" cx="0" cy="-43" r="42"/><path class="glaze-line" stroke-width="6" d="M-40 -43 H40 M0 -83 V-3"/><path class="glaze-line" stroke-width="6" d="M60 -50 L150 -20"/>';
const discus = '<ellipse class="white" cx="-72" cy="-254" rx="17" ry="10" style="stroke:var(--ground);stroke-width:2"/>';
const down = (i) => CAST.fallen(i);                                    // a man lying dead or asleep
const above = (k, u, y, word, who) => ({ k, u, y, s: 1, svg: V.inscrW(word, true), who, plain: true });       // a name over a head, not beside it
const line = (k, u, svg, o = {}) => ({ k, u, svg, ...o });
const label = (k, u, y, word, who) => ({ k, u, y, s: 1, svg: V.inscr(word), who, plain: true });
const man = (k, u, o = {}) => { const i = +k.replace(/\D/g, ''); return line(k, u, CAST.soldier(i, { stand: true }), { s: CAST.tall(i), man: true, ...o }); };       // one of the army, by the number in his key
const row = (k, us, o = {}) => us.map((u, i) => man(k + i, u, o));
const ring = (k, us, flip) => us.map((u, i) => line(k + i, u, CAST.soldier(i + (flip ? 4 : 0)), { s: CAST.tall(i + (flip ? 4 : 0)), flip, sits: true }));      // the same men in the same places as in scenes 1, 6 and 7
const walk = (w, F, k, go, f) => { F[k].y = 704 + walkLegs(V, w.el[k], go, f); };

// ---------------------------------------------------------------- a board on the vase
function board(n, B) {
  const id = 's' + n, places = B.places ?? [], edges = B.open ? [] : [...new Set(places.flatMap(([a, b]) => [a, b]))].filter((u) => Math.abs(u) < 9e3);      // [from u, to u, ground]: see CAST.grounds; open: the clays meet without a painted border
  const figs = (c) => [...edges.map((u, i) => line('edge' + i, u, CAST.border(), { s: 1 })), ...B.figs(id, c)];
  kit.scene(id, {
    init(kit) {
      const c = this.c = clock(n), w = this.w = V.bookWorld(kit, id, { cap: '', turns: (B.orn ?? []).slice(2).map(() => [0, 1]), figs: () => figs(c) });
      this.ground = places.length ? CAST.grounds(w.band, id, places) : () => {};
      w.ornU = [...(B.orn ?? [])]; while (w.ornU.length < 2) w.ornU.push(1e6);
      if (B.card) { w.label.textContent = B.card[0]; w.line.textContent = B.card[1]; } else { w.label.remove(); w.line.remove(); }
      B.init?.(w);
      this.shots = B.shots(c);
      this.black = kit.h('<div style="position:absolute;inset:0;background:#0b0807;opacity:0"></div>');
      this.title = B.title ? kit.h('<div class="words cap-wrap" style="top:400px;gap:26px"><p class="title-name">' + B.title[0] + '</p><p class="title-by">' + B.title[1] + '</p></div>') : null;
      kit.stage.append(this.black); if (this.title) kit.stage.append(this.title);
    },
    render(t) {
      const { w, c, shots } = this, F = {};
      let i = shots.findLastIndex((s) => t >= s[0]); if (i < 0) i = 0;
      const S = shots[i], P = shots[Math.max(0, i - 1)], until = shots[i + 1]?.[0] ?? c.end, p = S[5] && i ? eio(seg(t, S[0], S[0] + S[5])) : 1;
      const v = [1, 2, 3, 4].map((k) => lerp(P[k] * (k === 2 ? 1.05 : 1), S[k], p));
      v[1] *= 1 + 0.05 * p * seg(t, S[0] + (S[5] ?? 0), until);
      const rot = w.rot = v[0];
      w.figs.forEach((f) => { const s = f.s ?? 1.1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -s : s, sy: s, op: 1, r: 0 }; });
      w.figs.forEach((f, k) => {
        if (f.man || f.sits) F[f.k].r = 0.6 * Math.sin(t * 1.1 + k * 1.7);
        if (f.who && !f.plain) {                                               // who speaks leans in a little, and his head and his free arm (ges) go with the words
          const on = c.says(f.who, t);
          F[f.k].r += on * (0.7 * Math.sin(t * 3.1) + (f.flip ? -1.5 : 1.5));
          CAST.nod(w.el[f.k], on * (1.5 + 2.5 * Math.sin(t * 3.7)));
          if (f.ges) wave(w.el[f.k], f.ges, on * 5 * Math.sin(t * 1.9), on * (-14 + 11 * Math.sin(t * 2.6)));
        }
        if (f.who && f.plain) {
          const lit = c.says(f.who, t), s = w.el[f.k].firstChild.style;
          s.paintOrder = 'stroke'; s.stroke = 'var(--lit, #F1E6D2)'; s.strokeWidth = (6.5 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
        }
      });
      w.shake = 0;
      B.anim?.(t, F, w, c);
      w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
      w.orn.forEach((el, k) => V.place(el, w.ornU[k] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[k] - rot) > 1370 ? 0 : 1));
      V.turn(w, rot); this.ground(rot);
      const [, s, u, y] = v, st = w.band.style, fx = V.CX + V.R * Math.sin(clamp(u, -1300, 1300) / V.R), q = w.shake;
      st.transformOrigin = '0 0';
      st.transform = 'translate(' + (960 - s * fx + 9 * q * Math.sin(t * 80)).toFixed(2) + 'px,' + (540 - s * y + 7 * q * Math.sin(t * 67 + 1)).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
      w.gradeEl.style.opacity = (B.grade?.(t, c) ?? 0).toFixed(3);
      this.black.style.opacity = (B.black?.(t, c) ?? 0).toFixed(3);
      if (B.card) { const [a, b] = B.cardAt(c); V.capRender(kit, w.label, t, a, b); V.capRender(kit, w.line, t, a + 0.2, b + 0.1); }
      if (this.title) { const [a, b] = B.titleAt(c); this.title.style.opacity = (seg(t, a, a + 0.7) * (1 - seg(t, b - 0.6, b))).toFixed(3); }
    },
  });
}

// ---------------------------------------------------------------- a grey stand-in for 3D
// One flat world seen by a camera [when, x, y, scale, seconds to get there]; figures seen from behind, as they will be built.
const G = { sky: '#8d9196', sea: '#6f767c', wet: '#77736d', sand: '#8f8a82', far: '#5f646a', man: '#3c4046', light: '#b9b3a6', hut: '#4c4a47' };
const P = (d, f, o = 1) => '<path d="' + d + '" fill="' + f + '" opacity="' + o + '"/>';
const LN = (d, w, f) => '<path d="' + d + '" fill="none" stroke="' + f + '" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"/>';
// standing, from behind: feet at 0, 180 high
const back = (f = G.man, robe = false) => '<circle cx="0" cy="-166" r="13" fill="' + f + '"/>' + P('M-24 -146 C-10 -153 10 -153 24 -146 L20 -88 L' + (robe ? '26 0 L-26 0' : '17 -62 L-17 -62') + ' L-20 -88 Z', f) +
  (robe ? '' : LN('M-9 -66 L-10 -2 M9 -66 L10 -2', 13, f)) + LN('M-22 -140 L-28 -96 L-26 -70 M22 -140 L28 -96 L26 -70', 9, f);
// Achilles, sitting on the sand, from behind: fair hair, forearms on his knees
const seatedBack = (arms) => P('M-62 -112 C-40 -132 40 -132 62 -112 C70 -70 64 -24 56 0 L-56 0 C-64 -24 -70 -70 -62 -112 Z', G.man) + P('M-22 -176 C-26 -206 26 -206 22 -176 C30 -150 26 -128 18 -122 L-18 -122 C-26 -128 -30 -150 -22 -176 Z', G.light) + arms +
  P('M-104 0 C-100 -34 -76 -56 -58 -40 L-50 0 Z M104 0 C100 -34 76 -56 58 -40 L50 0 Z', G.man);
const KNEES = LN('M-56 -104 L-84 -66 L-98 -52 M56 -104 L84 -66 L98 -52', 17, G.man), HELD = '<g class="held">' + LN('M-56 -104 L-96 -100 L-118 -138 M56 -104 L96 -100 L118 -138', 17, G.man) + '</g>';
function grey(n, B) {
  kit.scene('s' + n, {
    init(kit) {
      this.c = clock(n); this.cam = B.cam(this.c);
      kit.stage.append(kit.h('<div class="ground" style="background:' + G.sky + '"><svg class="art" viewBox="0 0 1920 1080"><defs><filter id="soft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter></defs><g class="cam">' + B.svg() + '</g></svg></div>'));
      this.g = kit.stage.querySelector('.cam');
    },
    render(t) {
      const cam = this.cam; let i = cam.findLastIndex((s) => t >= s[0]); if (i < 0) i = 0;
      const S = cam[i], Q = cam[Math.max(0, i - 1)], p = S[4] && i ? eio(seg(t, S[0], S[0] + S[4])) : 1, v = [1, 2, 3].map((k) => lerp(Q[k], S[k], p));
      const s = v[2] * (1 + 0.04 * seg(t, S[0], cam[i + 1]?.[0] ?? this.c.end));
      setT(this.g, 'translate(' + (960 - s * v[0]).toFixed(1) + ' ' + (540 - s * v[1]).toFixed(1) + ') scale(' + s.toFixed(4) + ')');
      B.anim(t, (k) => this.g.querySelector('.' + k), this.c);
    },
  });
}
const at = (el, x, y, s = 1, o = 1, r = 0) => { setT(el, 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + r.toFixed(2) + ') scale(' + s.toFixed(4) + ')'); el.style.opacity = o; };
