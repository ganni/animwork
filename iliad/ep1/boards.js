// Episode 1, rough cut: a board for every scene that is not made yet, timed by the narration (window.EP, from voice.mjs).
// Rough on purpose: this tests the order, the pace and the framing, not the drawing. The finished scenes (3, 4, 5) are
// not here. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js, read only), whose
// PANELS, pivot, bendArm, walkLegs and kneelTo are used as they are. Scenes 9 and 10 are grey stand-ins for 3D.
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
const sitter = (em) => sat(V.bareable('x', em, { kneel: true, noSpear: true, noHelm: true }));
const bare = (k, em, o = {}) => V.bareable(k, em, { noSpear: true, noShield: true, noHelm: true, ...o });
const oldman = (k) => V.elder(k);
const GOLD_STAFF = '<g class="stf"><path class="glaze" d="M57 -300 L63 -300 L59 0 L53 0 Z"/><circle class="clay-line" stroke-width="2" cx="60" cy="-306" r="11"/><circle class="white" cx="60" cy="-306" r="7"/>' +
  [-270, -230, -190, -150, -110].map((y) => '<circle class="white" cx="59" cy="' + y + '" r="3"/>').join('') + '</g>';
const KING_STAFF = '<g class="stf">' + V.king().match(/^<path[^>]*\/><circle[^>]*\/><circle[^>]*\/>/)[0] + '</g>';       // Agamemnon's own, which he lends to Odysseus
// a ship on the beach: the kit's, with a bare mast and its stays (nine years, and nobody leaves a sail up), as on the 3D shore
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, '<path class="glaze-line" stroke-width="2" d="M0 -194 L-186 0 M0 -194 L200 -34"/>');
const throne = () =>V.seated().split('<path class="glaze" d="M-30 -190')[0];
const kingSeated = () => V.seated() + '<path class="glaze" d="M97 -300 L103 -300 L103 0 L97 0 Z"/><circle class="glaze" cx="100" cy="-306" r="10"/><path class="arm" d="M10 -176 L52 -148 L98 -166"/><circle class="glaze" cx="100" cy="-167" r="8"/>';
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
const peak = () => '<path class="stone" d="M-420 0 L-330 -34 L-250 -30 L-170 -62 L170 -62 L250 -34 L340 -40 L430 0 Z"/>';
const chariotIdle = () => '<path class="glaze" d="M-58 -120 C-40 -150 40 -150 60 -120 L70 -40 H-66 Z"/><path class="red-line" stroke-width="3" d="M-56 -112 C-20 -126 30 -126 58 -112 M-60 -84 C-20 -96 30 -96 64 -84"/>' +
  '<circle class="glaze-line" stroke-width="9" cx="0" cy="-43" r="42"/><path class="glaze-line" stroke-width="6" d="M-40 -43 H40 M0 -83 V-3"/><path class="glaze-line" stroke-width="6" d="M60 -50 L150 -20"/>';
const discus = '<path class="arm" d="M-6 -214 C-30 -214 -52 -226 -66 -246"/><ellipse class="white" cx="-72" cy="-254" rx="16" ry="9"/>';
// a man lying dead or asleep: the kit's dragged body, without the arm and leg that hang down from the arms that carry it
const down = () => V.fallen().replace(/<path class="arm" d="M-500 -20[^>]*\/><path class="glaze-line" stroke-width="9"[^>]*\/>/, '');
const above = (k, u, y, word, who) => ({ k, u, y, s: 1, svg: V.inscrW(word, true), who, plain: true });       // a name over a head, not beside it
const line = (k, u, svg, o = {}) => ({ k, u, svg, ...o });
const label = (k, u, y, word, who) => ({ k, u, y, s: 1, svg: V.inscr(word), who, plain: true });
const man = (k, u, em, o = {}) => line(k, u, V.warrior('', 'up', em), { s: 1, man: true, ...o });
const EM = ['star', 'dots', 'crescent'];
const row = (k, us, o = {}) => us.map((u, i) => man(k + i, u, EM[(i + (o.e ?? 0)) % 3], o));
const ring = (k, us, flip) => us.map((u, i) => line(k + i, u, sitter(EM[i % 3]), { s: 0.98, flip, sits: true }));
const walk = (w, F, k, go, f) => { F[k].y = 704 + walkLegs(V, w.el[k], go, f); };

// ---------------------------------------------------------------- a board on the vase
function board(n, B) {
  const id = 's' + n;
  kit.scene(id, {
    init(kit) {
      const c = this.c = clock(n), w = this.w = V.bookWorld(kit, id, { cap: '', turns: (B.orn ?? []).slice(2).map(() => [0, 1]), figs: () => B.figs(id, c) });
      w.ornU = [...(B.orn ?? [])]; while (w.ornU.length < 2) w.ornU.push(1e6);
      if (B.card) { w.label.textContent = B.card[0]; w.line.textContent = B.card[1]; } else { w.label.remove(); w.line.remove(); }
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
        if (f.who && !f.plain) {                                               // who speaks leans in a little, and his arm goes with the words
          const on = c.says(f.who, t), ges = w.el[f.k].querySelector('.ges');
          F[f.k].r += on * (0.9 * Math.sin(t * 3.1) + (f.flip ? -1.5 : 1.5));
          if (ges && !w.el[f.k].querySelector('.stf')) pivot(ges, on * (-16 + 10 * Math.sin(t * 2.6)), 12, -206);
        }
        if (f.who && f.plain) {
          const lit = c.says(f.who, t), s = w.el[f.k].firstChild.style;
          s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = (6.5 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
        }
      });
      w.shake = 0;
      B.anim?.(t, F, w, c);
      w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
      w.orn.forEach((el, k) => V.place(el, w.ornU[k] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[k] - rot) > 1370 ? 0 : 1));
      V.turn(w, rot);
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

// The panel of Book 1, which scenes 1 and 7 share. out: how far the sword is drawn, 0 to 1.
// Achilles without his helmet, so that there is hair for Athena to take hold of.
const swordsman = (id) => { const old = PANELS['book-01'].figs(V, id).find((f) => f.k === 'ach').svg; return CAST.achilles(id + '-ach', { noGesture: true, arm: '' }) + old.slice(old.indexOf('<g class="' + id + '-ach-sword">')); };
const quarrel = (id) => PANELS['book-01'].figs(V, id).map((f) => ({ ...f, svg: f.k === 'ach' ? swordsman(id) : f.svg, plain: /^i/.test(f.k), who: { ath: 'ATHENA', i1: 'ATHENA', ach: 'ACHILLES', i2: 'ACHILLES' }[f.k] }));
function sword(w, id, out) {
  const d = 74 * out, ax = -44 - 0.29 * d, ay = -140 - 0.96 * d;
  setT(w.el.ach.querySelector('.' + id + '-ach-sword'), 'translate(' + ax.toFixed(2) + ' ' + ay.toFixed(2) + ') rotate(-16.8)');
  w.el.ach.querySelector('.' + id + '-ach-arm').setAttribute('d', 'M-6 -214 Q' + (-30 - 0.2 * d).toFixed(1) + ' ' + (-196 - 0.2 * d).toFixed(1) + ' ' + ax.toFixed(1) + ' ' + (ay - 4).toFixed(1));
}

// ---------------------------------------------------------------- 1. The sword
board(1, {
  orn: [-900, 940],
  card: ['ХАЙЛААН I', 'Ахиллэсийн хилэгнэл'], cardAt: (c) => [c.B(0, 1) + 3.0, c.L(0) + 1.6],
  figs: (id) => [...ring('l', RING_L, false), ...ring('r', RING_R.map((u) => u + 45), true), line('thr', 290, throne(), { flip: true }), ...quarrel(id), line('hnd', -250, '<path class="white-line" stroke-width="10" d="M40 -196 C50 -210 62 -230 74 -246"/><circle class="white" cx="74" cy="-246" r="8"/>')],
  black: (t, c) => 1 - seg(t, c.B(0, 1) - 0.3, c.B(0, 1) + 1.2),
  shots: (c) => [[0, -1500, 0.34, 0, 440], [c.B(0, 1) - 0.3, 0, 1.75, 0, 540, 3.4], [c.L(0, 1), 0, 2.9, -60, 480], [c.B(1), 0, 4.3, -140, 420], [c.B(1, 2), 0, 1.75, 0, 540], [c.B(1, 2) + 0.6, -1700, 1.75, 0, 540, c.end - c.B(1, 2) - 0.6]],
  anim(t, F, w, c) {
    sword(w, 's1', 0.55); F.ath.op = F.i1.op = 0; F.i3.u = 402; F.i3.y = 470;                  // (his name beside the chair, not across it)
    F.hnd.op = seg(t, c.B(1) + 0.2, c.B(1) + 0.8); F.hnd.u = -226; F.hnd.y = 738;
  },
});

// ---------------------------------------------------------------- 2. The wrath
const FALL = [-380, 260, -120, 420, 40, -260, 340, -30, 180, -450];
board(2, {
  orn: [900, 2100, 3300, 5400],
  title: ['ИЛИАД', 'I · THE QUARREL'], titleAt: (c) => [c.B(1, 1), c.B(1, 2) + 0.2],
  figs: (id) => [
    ...FALL.map((u, i) => line('d' + i, u, down(), { s: 0.8, y: 703 - (i % 3) * 17, flip: i % 2 > 0 })), ...FALL.map((u, i) => man('m' + i, u, EM[i % 3], { flip: i % 2 > 0 })),
    ...[-200, 90, 310].map((u, i) => line('b' + i, u, bird(), { s: 1, flip: i === 1 })),
    ...[1180, 1500, 1820].map((u, i) => line('sh' + i, u, ashore(id + '-h' + i), { s: 0.8, y: 646 })),
    line('gr', 1500, '<path class="glaze-line" stroke-width="2.5" d="' + Array.from({ length: 16 }, (_, i) => 'M' + (-90 + i * 12) + ' 0 q' + (i % 2 ? 3 : -3) + ' -14 ' + (i % 3 - 1) * 6 + ' -' + (20 + i * 7 % 13)).join(' ') + '"/>', { s: 1 }),
    ...V.troy('tw', 2420, 2980, 5, { tower: [2600, 2800] }), line('gate', 2700, V.scaean(true), { s: 1 }),
    line('hel', 3760, V.woman(id + '-hel', { veil: true })), line('par', 3900, CAST.paris(id + '-par')), line('men', 3560, CAST.menelaus(id + '-men')),
    label('ip', 4000, 470, 'ПАРИС'), label('ih', 3680, 470, 'ХЭЛЭН'), label('im', 3470, 470, 'МЭНЭЛАЙ'),
    line('aga', 4620, V.king()), label('ia', 4510, 470, 'АГАМЭМНОН'),
    ...[['МЭНЭЛАЙ', 5000], ['НЭСТОР', 5520], ['ОДИССЭЙ', 6040]].flatMap(([nm, u], i) => [line('k' + i, u, V.ship(id + '-k' + i), { s: 0.85, y: 660 }), line('kn' + i, u, V.inscrW(nm, true), { s: 1, y: 440 })]),
    line('ach', 6750, CAST.achilles(id + '-ach')), label('iach', 6620, 470, 'АХИЛЛЭС'),
  ],
  shots: (c) => [[0, -150, 1.75, 0, 540], [0.01, 150, 1.75, 0, 540, c.B(1)], [c.B(1, 2), 1500, 1.75, 0, 540, 2.2], [c.L(1, 0) + 3, 1500, 3.1, 0, 610], [c.B(2), 2700, 1.75, 0, 540, 2],
    [c.L(2, 1), 3720, 1.95, 0, 540, 1.4], [c.L(2, 2), 4620, 2.4, 0, 520, 1.4], [c.B(3), 6750, 1.85, 0, 540, Math.max(3.4, c.L(3) - c.B(3) + 1.5)], [c.L(3, 1), 6750, 2.9, 0, 480]],
  anim(t, F, w, c) {
    const T = c.L(1) - 6;
    FALL.forEach((u, i) => {
      const a = 0.3 + i * (c.E(0) - 3) / FALL.length, p = seg(t, a + 0.9, a + 1.6), dir = i % 2 ? 1 : -1;
      F['m' + i].op = seg(t, a, a + 0.3) * (1 - seg(p, 0.75, 1)); F['m' + i].r = dir * 78 * p * p; F['m' + i].u += dir * 40 * p; F['d' + i].op = seg(p, 0.7, 1);
    });
    [0, 1, 2].forEach((i) => { const p = eio(seg(t, c.E(0) - 7 + i, c.E(0) - 3.5 + i)); F['b' + i].op = p > 0 ? 1 : 0; F['b' + i].y = lerp(360, 640, p); F['b' + i].u += 120 * (1 - p); setT(w.el['b' + i].querySelector('.wng'), 'scale(1 ' + (p < 1 ? Math.cos(t * 14 + i) : 0.35).toFixed(2) + ')'); });
    const go = 160 * eio(seg(t, c.L(2, 1) + 2.5, c.L(2, 2)));
    F.par.u += go; F.hel.u += go * 0.95; F.ip.u += go; F.ih.u += go; F.hel.r = 2;
    w.black = T;
  },
  black: (t, c) => 0.72 * seg(t, c.B(1, 1) - 0.3, c.B(1, 1) + 0.3) * (1 - seg(t, c.B(1, 2) - 0.2, c.B(1, 2) + 0.5)),
});

// ---------------------------------------------------------------- 6. The assembly, and 8. The staff: the same ring
const RING_L = [-640, -560, -480, -400], RING_R = [470, 550, 630, 710], ACH = -120, AGA = 270;
const assembly = (id) => [
  ...ring('l', RING_L, false), ...ring('r', RING_R, true),
  line('thr', AGA, throne(), { flip: true }), line('ags', AGA, kingSeated(), { flip: true, who: 'AGAMEMNON' }), line('aga', AGA, V.king(), { flip: true, who: 'AGAMEMNON' }),
  line('ach', ACH, CAST.achilles(id + '-ach'), { who: 'ACHILLES' }),
  label('iach', ACH - 85, 470, 'АХИЛЛЭС', 'ACHILLES'), label('iaga', AGA + 100, 470, 'АГАМЭМНОН', 'AGAMEMNON'),
];
const rises = (F, t, a) => { const p = eio(seg(t, a, a + 0.7)); F.ags.op = 1 - seg(p, 0.45, 0.6); F.aga.op = seg(p, 0.4, 0.55); F.aga.sy *= lerp(0.84, 1, p); F.aga.u = lerp(AGA - 30, AGA - 60, p); };
const onAch = [3.0, -120, 480], onAga = [3.0, 215, 480], both = [2.2, 60, 520], wide = [1.75, 0, 540];
board(6, {
  orn: [-900, 940],
  figs: (id) => [...assembly(id),
    line('cal', -350, CAST.calchas(), { who: 'CALCHAS' }), above('ical', -345, 385, 'КАЛХАС', 'CALCHAS'),
    ...[-420, -140, 120, 380, 600].map((u, i) => line('f' + i, u, V.flame('fl'), { s: 1 })),
    line('gir', 1960, V.woman(id + '-gir')), label('igir', 1875, 470, 'ХРИСЭИС'), line('gsh', 2230, V.ship(id + '-gsh'), { s: 0.8, y: 650 }),        // the girl who must go home
    line('hp', 3500, heap()), line('bri', 3400, V.woman(id + '-bri')), label('ibri', 3310, 470, 'БРИСЭИС'), ...row('p', [3640, 3700, 3760], { flip: true }), ...row('q', [3040, 3100, 3160]),   // a prize, before everyone
    line('hil', 5000, hills(), { s: 1.1 }), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('osh', 5230, V.ship(id + '-osh'), { s: 0.8, y: 640 }),     // the mountains, and the sea
    line('crn', 3985, corn(26), { s: 1 }), ...[4100, 4290, 4470].map((u, i) => line('ox' + i, u, ox(), { s: 0.78 })),                                     // his cattle and his fields, which nobody touched
    line('pil', 5960, tripod(-150, 1.5) + tripod(-60, 1.9) + tripod(45, 1.5) + '<g transform="translate(-95 -4) scale(1.3)">' + heap() + '</g>' + tripod(110, 1.1), { s: 1 }), line('shk', 6190, V.king(), { flip: true }), label('ish', 6290, 470, 'АГАМЭМНОН'),   // the sharing:
    line('sha', 6660, CAST.achilles(id + '-sha', { noGesture: true }) + '<g transform="translate(62 -186)">' + tripod(0, 0.42) + '</g><path class="arm" d="M12 -206 C26 -190 44 -180 60 -184"/>'), line('shb', 6865, V.woman(id + '-shb'), { flip: true }), above('isa', 6665, 385, 'АХИЛЛЭС'), above('isb', 6875, 385, 'БРИСЭИС'), line('shs', 7130, ashore(id + '-shs'), { s: 0.8, y: 646 })],   // the great prizes, and "some small thing that I'm fond of"
  shots: (c) => [[0, 0, ...wide], [c.L(0, 1), 0, 2.8, -300, 490], [c.L(2), 0, ...onAch], [c.L(3), 0, ...both], [c.L(3, 1) + 2.6, 2080, 1.9, 0, 540, 1.6], [c.B(4), 0, 2.3, 230, 530], [c.L(4, 1), 0, ...onAga],
    [c.L(5, 1), 0, ...both], [c.L(6), 3400, 1.9, 0, 540, 1.6], [c.L(6, 1), 3400, 2.9, 0, 490], [c.L(7), 0, ...onAch], [c.L(7, 1), 0, ...both], [c.L(8), 0, ...onAga], [c.B(9), 0, ...wide],
    [c.L(9, 1) - 0.2, 4270, 1.9, 0, 540], [c.L(9, 2) - 0.2, 5000, 1.75, 0, 540, 2.6], [c.L(9, 3), 0, 3.6, -120, 440], [c.L(9, 4), 6040, 2.0, 0, 540], [c.L(9, 4) + 3.9, 6760, 2.0, 0, 540, 1.8], [c.L(10), 0, 4.2, -118, 420], [c.L(11), 0, ...onAga], [c.L(11, 3), 0, ...both], [c.L(12), 0, ...onAga], [c.L(12, 1), 3400, 2.5, 0, 510, 1.5],
    [c.B(13), 0, ...wide]],
  anim(t, F, w, c) {
    rises(F, t, c.B(4));
    F.cal.sy *= lerp(0.7, 1, eio(seg(t, c.L(0, 1), c.L(0, 1) + 0.8))); F.cal.op = seg(t, c.L(0, 1) - 0.1, c.L(0, 1) + 0.2) * (1 - seg(t, c.B(4), c.B(4) + 0.4)); F.ical.op = F.cal.op;
    [0, 1, 2, 3, 4].forEach((i) => { const f = F['f' + i], k = 1.5 * (1 - seg(t, 0.2 + i * 0.3, 1.6 + i * 0.4)); f.sy = k * (1.1 + 0.2 * Math.sin(t * 9 + i)); f.sx = k; f.op = k > 0.05 ? 1 : 0; });
    const gap = eio(seg(t, c.B(9), c.B(9) + 1.4));                         // "A space opens between the two men"
    F.ach.u -= 45 * gap; F.iach.u -= 45 * gap; F.aga.u += 50 * gap; F.iaga.u += 20 * gap;
    RING_L.forEach((_, i) => { F['l' + i].r -= 7 * gap; F['l' + i].u -= 26 * gap; }); RING_R.forEach((_, i) => { F['r' + i].r += 7 * gap; F['r' + i].u += 26 * gap; });
    const sail = eio(seg(t, c.L(3, 1) + 2.6, c.B(4))); F.gsh.u += 90 * sail; F.gir.u += 60 * sail; F.igir.u += 60 * sail;
    [0, 1, 2].forEach((i) => { F['ox' + i].u += 16 * Math.max(0, t - c.L(9, 1)); F['ox' + i].r = 0.8 * Math.sin(t * 2 + i * 2); }); F.sha.u += 40 * eio(seg(t, c.L(9, 4) + 3.9, c.L(9, 4) + 6.5)); walk(w, F, 'sha', 1 - seg(t, c.L(9, 4) + 6, c.L(9, 4) + 6.5), t * 7);
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 690, w.rot, 5060, 5560)); F.osh.u += 25 * Math.sin(t * 0.8); F.osh.r = 1.5 * Math.sin(t * 1.7);
  },
});

// ---------------------------------------------------------------- 7. The hand
board(7, {
  orn: [-620, 620], figs: (id) => { const [ath, ach, ...rest] = quarrel(id); return [ach, ath, ...rest]; },       // her hand over his hair
  shots: (c) => [[0, 0, ...wide], [c.L(0) + 2.5, 0, 3.4, -110, 460], [c.L(0, 1), 0, 4.4, -150, 500], [c.B(1), 0, 2.7, -170, 480], [c.B(1, 1), 0, 4.4, -170, 400], [c.L(1), 0, 3.0, -170, 460], [c.L(2, 1), 0, 4.2, -240, 420], [c.L(3), 0, 3.4, -120, 440], [c.B(4), 0, ...wide]],
  anim(t, F, w, c) {
    const home = eio(seg(t, c.B(4) + 0.2, c.B(4) + 0.9));
    sword(w, 's7', (0.1 + 0.28 * eio(seg(t, c.L(0, 1), c.B(1) + 0.8))) * (1 - 0.999 * home));
    const a = eo(seg(t, c.B(1) + 0.3, c.B(1) + 0.9)) * (1 - seg(t, c.B(4) + 0.9, c.B(4) + 1.5));
    F.ath.op = F.i1.op = a;
    pivot(w.el.ath.querySelector('.s7-ath-arm'), lerp(62, 0, eio(seg(t, c.B(1) + 0.7, c.B(1) + 1.2))) + 34 * eio(seg(t, c.B(1, 1) + 0.2, c.B(1, 1) + 0.8)) + 16 * home, 8, -180);
    F.ath.u += 26;                                                                // near enough for her hand to close on his hair; she lets go when he turns
    const jerk = bump(t, c.B(1) + 1.1, c.B(1) + 2.1); F.ach.r -= 6 * jerk;
    CAST.look(w.el.ach, t > c.B(1, 1) + 0.4 && t < c.B(4) ? 1 : 0);                // he turns to her, and nobody else sees
  },
});

// ---------------------------------------------------------------- 8. The staff
board(8, {
  orn: [-900, 940],
  figs: (id) => [...assembly(id), line('stf', ACH, GOLD_STAFF, { s: 1 }), line('nes', 70, oldman(id + '-nes'), { who: 'NESTOR' }), above('ines', 75, 385, 'НЭСТОР', 'NESTOR'),
    ...[1840, 1960, 2080, 2010].map((u, i) => line('d' + i, u, down(), { s: 0.85, y: 703 - (i % 2) * 20, flip: i % 2 > 0 })), line('hec', 2260, V.warrior('', 'level', 'serpent'), { flip: true }), label('ihec', 2380, 480, 'ХЭКТОР'),
    line('c0', 3560, centaur(), { flip: true }), line('c1', 3820, centaur(), { flip: true }), ...row('o', [3080, 3170], {}), line('mt', 3420, hills(), { s: 0.8 })],
  shots: (c) => [[0, 0, ...both], [c.L(0), 0, 3.4, -100, 450], [c.L(1), 0, 3.4, -70, 500], [c.L(1, 2), 0, ...both], [c.L(1, 2) + 2.2, 2060, 1.9, 0, 540, 1.6], [c.L(1, 3), 0, ...onAga], [c.B(2), 0, 2.3, -40, 560], [c.B(2, 1), 0, 2.4, 60, 520], [c.L(3, 1), 0, 3.0, 60, 470],
    [c.L(3, 1) + 2.3, 3440, 1.75, 0, 540, 1.6], [c.L(4), 0, ...both], [c.L(5), 0, ...onAga], [c.B(6), 0, ...wide], [c.B(6) + 0.6, -700, 2.0, 0, 540, 2.6]],
  anim(t, F, w, c) {
    F.ags.op = 0; F.aga.u = AGA - 20;
    const thr = seg(t, c.B(2) + 0.3, c.B(2) + 1.0), sit = eio(seg(t, c.B(2) + 1.0, c.B(2) + 1.6)), held = eio(seg(t, 0.2, 1.2));
    F.stf.op = held; F.stf.u = ACH + 6 + 90 * thr; F.stf.y = 704 - 60 * Math.sin(Math.PI * thr); F.stf.r = 86 * eo(thr);
    kneelTo(w.el.ach, sit * (1 - eio(seg(t, c.B(6), c.B(6) + 0.5))));
    if (t < c.B(2)) pivot(w.el.ach.querySelector('.ges'), 0, 12, -206);     // his hand stays on the staff
    const up = eio(seg(t, c.B(2, 1), c.B(2, 1) + 0.8)); F.nes.op = seg(up, 0.05, 0.3); F.nes.sy *= lerp(0.7, 1, up); F.ines.op = up;
    if (t > c.L(4, 1) && t < c.L(4, 2)) F.nes.sx *= 1; else if (t > c.L(3) && t < c.L(4, 1)) F.nes.sx *= Math.sin(t * 0.9) > 0 ? 1 : -1;
    else if (t >= c.L(4, 2)) F.nes.sx *= -1;
    const go = seg(t, c.B(6) + 0.3, c.end), f = t * 9;                   // the ring breaks up
    if (go > 0) {
      F.ach.sx *= -1; F.ach.u -= 640 * go; F.iach.u -= 640 * go; walk(w, F, 'ach', 1, f);
      F.aga.sx *= -1; ['aga', 'iaga', 'nes', 'ines', 'thr'].forEach((k) => { F[k].u += 420 * go; });
      RING_R.forEach((_, i) => { F['r' + i].u += 420 * go; F['r' + i].sx *= -1; }); RING_L.forEach((_, i) => { F['l' + i].op = 1 - seg(go, 0, 0.25); });
    }
    const adv = seg(t, c.L(1, 2) + 2, c.L(1, 3)); F.hec.u -= 90 * adv; F.ihec.u -= 90 * adv; walk(w, F, 'hec', 1, t * 8);
  },
});

// ---------------------------------------------------------------- 11. The daughter
board(11, {
  orn: [-700, 620],
  figs: (id, c) => [
    line('shp', -380, V.ship(id + '-shp'), { s: 0.95, y: 646 }), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('alt', 420, altar()),
    line('ody', -160, CAST.odysseus(id + '-ody')), line('gir', -40, V.woman(id + '-gir', { arm: 'reach' })), line('chr', 230, oldman(id + '-chr'), { flip: true }),
    above('i0', -155, 385, 'ОДИССЭЙ'), above('i1', -35, 415, 'ХРИСЭИС'), label('i2', 325, 470, 'ХРИСЭС'),
    line('emp', 1500, throne(), { flip: true }), line('stf', 1330, '<g transform="rotate(86)">' + GOLD_STAFF + '</g>', { s: 1, y: 690 }),
    line('sh0', 2560, ashore(id + '-b0'), { s: 0.8, y: 646 }), line('sh1', 2900, ashore(id + '-b1'), { s: 0.8, y: 646 }), line('ach', 2700, sat(CAST.achilles(id + '-ach'))), above('ia', 2710, 440, 'АХИЛЛЭС')],
  shots: (c) => [[0, -420, ...wide], [0.6, 0, 1.75, 0, 540, 2.6], [c.L(0) + 3, 0, 2.7, 90, 500], [c.L(0) + 8.5, 0, ...wide], [c.B(1) + 0.8, 1450, 1.8, 0, 540, 2.0], [c.L(1), 2720, 1.8, 0, 540, 2.2], [c.L(1) + 3, 2720, 2.9, 0, 510]],
  anim(t, F, w, c) {
    const come = eio(seg(t, c.L(0), c.L(0) + 3.4)); F.gir.u += 160 * come; F.i1.u += 120 * come; F.i1.y -= 20 * come; F.shp.r = 1.2 * Math.sin(t * 1.6);
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 694, w.rot, -720, -210));
    pivot(w.find('chr-arm'), -34 * eio(seg(t, c.L(0) + 6, c.L(0) + 7.5)), 10, -214);
    const f = w.el.alt.querySelector('.fl'); setT(f, 'scale(1.2 ' + (1.2 + 0.25 * Math.sin(t * 9)).toFixed(2) + ')');
  },
});

// ---------------------------------------------------------------- 12. The nod
const zeus = () => { const h = V.head(2, 4); return V.seated().replace(h, '<g class="znod">' + h + '</g>') + '<path class="arm" d="M8 -178 C24 -160 40 -140 62 -126"/><circle class="glaze" cx="64" cy="-125" r="8"/>'; };
board(12, {
  orn: [-620, 700, 2150],
  figs: (id) => [
    line('cl0', -520, V.cloud(), { s: 0.8, y: 720 }), line('cl1', 520, V.cloud(), { s: 0.8, y: 720 }), line('pk', 0, peak(), { s: 1 }),
    line('thz', -60, throne(), { y: 642 }), line('zeu', -60, zeus(), { y: 642, who: 'ZEUS' }), line('the', 105, V.woman(id + '-the', { veil: true, arm: 'reach' }), { flip: true, y: 646, s: 0.98, who: 'THETIS' }),
    line('arm', 105, '<path class="white-line" stroke-width="9" d="M-2 -122 C24 -112 44 -98 62 -90"/><circle class="white" cx="64" cy="-90" r="6"/>', { flip: true, y: 646, s: 1 }),
    label('iz', -175, 420, 'ЗЕВС', 'ZEUS'), label('it', 215, 440, 'ТЭТИС', 'THETIS'),
    line('her', 1180, V.woman(id + '-her', { arm: 'raise' })), label('ih', 1090, 470, 'ХЭРА'), line('zs2', 1360, V.seated(), { flip: true }), line('hep', 1540, V.smith(id + '-hep')), above('ihp', 1545, 380, 'ХЭФАЙСТОС'),
    line('g0', 1760, V.seated(), { flip: true }), line('g1', 980, V.seated()),
    ...[2560, 2900, 3240].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.8, y: 646 }))],
  shots: (c) => [[0, 0, 1.75, 0, 200], [0.3, 0, 1.85, 0, 510, 3], [c.L(1), 0, 2.9, 40, 520], [c.L(2), 0, 2.7, 60, 470], [c.L(2, 2), 0, 3.6, 95, 430], [c.B(3), 0, 4.2, -50, 390], [c.L(3), 0, 3.0, 40, 470], [c.L(4), 0, 3.4, -40, 420], [c.L(4, 3), 0, 2.4, 10, 480], [c.B(5), 0, 4.4, -45, 400],
    [c.L(5), 1360, 1.8, 0, 540, 1.8], [c.L(5, 1), 1540, 2.6, 0, 500, 1.0], [c.L(5, 1) + 3.4, 1360, 1.75, 0, 540, 1.0], [c.B(6), 2900, 1.75, 0, 540, 2.6]],
  grade: (t, c) => 0.85 * eio(seg(t, c.B(6), c.B(6) + 2)),
  anim(t, F, w, c) {
    // the chair is empty, he comes home, she is there, and then she kneels
    const kn = eio(seg(t, c.B(1) + 0.2, c.B(1) + 1.6)), come = seg(t, c.L(0, 1) + 1.0, c.L(0, 1) + 1.7), she = seg(t, c.L(0, 1) + 2.6, c.L(0, 1) + 3.2);
    F.zeu.op = F.iz.op = come; F.the.op = F.it.op = she; F.arm.op = seg(kn, 0.7, 1);
    F.the.sy *= lerp(1, 0.8, kn); F.the.r = -9 * kn; F.the.u += 70 * (1 - kn); F.arm.sy *= 0.8;
    const n = eio(seg(t, c.B(5), c.B(5) + 1.6)) * (1 - eio(seg(t, c.B(5) + 2.4, c.B(5) + 3.4)));
    setT(w.el.zeu.querySelector('.znod'), 'rotate(' + (20 * n).toFixed(2) + ' 0 -190)');
    const s = t - c.B(5) - 1.6; w.shake = s > 0 ? Math.exp(-s * 2.4) : 0;
    const go = seg(t, c.L(5, 1), c.E(5)); F.hep.u += 170 * go - 60; F.ihp.u += 170 * go - 60; F.hep.r = 5 * Math.sin(t * 7); F.hep.y -= 5 * Math.abs(Math.sin(t * 7));
    const laugh = seg(t, c.L(5, 1) + 3, c.L(5, 1) + 3.6);['g0', 'g1', 'zs2', 'her'].forEach((k, i) => { F[k].r += 2.6 * laugh * Math.sin(t * 13 + i); });
  },
});

// ---------------------------------------------------------------- 13. The dream
const CROWD = [2050, 2110, 2170, 2230, 2290, 2350, 2410, 2470, 2530];
board(13, {
  orn: [-650, 900],
  card: ['ХАЙЛААН II', 'Хөлөг онгоцны жагсаалт'], cardAt: (c) => [0.6, c.L(0) + 1],
  figs: (id) => [
    ...[-470, -250, 260, 480].map((u, i) => line('s' + i, u, down(), { s: 0.85, flip: i > 1 })), line('slp', 0, lying(id + '-slp'), { s: 1 }), line('drm', -170, oldman(id + '-drm')), label('ia', 215, 520, 'АГАМЭМНОН'),
    line('aga', 1840, V.king()), label('iag', 1750, 470, 'АГАМЭМНОН'), ...CROWD.map((u, i) => man('c' + i, u, EM[i % 3], { flip: true, s: 1 })),
    ...[3300, 3640].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.85, y: 646 })), ...[2700, 2790, 2880, 2970, 3060, 3150].map((u, i) => man('n' + i, u, EM[i % 3], { s: 1 })),
    line('ody', 3150, CAST.odysseus(id + '-ody') + KING_STAFF, { flip: true, who: 'ODYSSEUS' }), label('iod', 3230, 450, 'ОДИССЭЙ', 'ODYSSEUS'),
    line('cap', 4400, CAST.captain(id + '-cap')), line('od2', 4560, CAST.odysseus(id + '-od2') + KING_STAFF, { flip: true, who: 'ODYSSEUS' }), label('io2', 4660, 450, 'ОДИССЭЙ', 'ODYSSEUS'), line('com', 4400, bare(id + '-com', 'dots', { noShield: false, kneel: true })),
    ...ring('l', [5300, 5380, 5460], false), ...ring('r', [6020, 6100, 6180], true), line('thr', 5735, CAST.thersites(id + '-thr'), { s: 0.88, flip: true, who: 'THERSITES' }), label('ith', 5790, 500, 'ТЭРСИТ', 'THERSITES'),
    line('od3', 5560, CAST.odysseus(id + '-od3') +'<g class="rod">' + KING_STAFF + '</g>')],
  grade: (t, c) => 0.9 * (1 - eio(seg(t, c.L(0, 3), c.L(1) + 1))),
  shots: (c) => [[0, -300, ...wide], [0.2, 0, 1.75, 0, 540, 3], [c.L(0), 0, 2.6, -30, 540], [c.L(0, 1), 0, 3.6, -120, 440], [c.L(0, 3), 0, 2.4, 40, 560], [c.L(1), 2100, 1.75, 0, 540, 1.8], [c.B(2) + 0.4, 2300, 1.75, 0, 540, 1.8], [c.L(2), 3000, 1.75, 0, 540, 3],
    [c.B(3), 3050, 2.3, 0, 520], [c.L(3), 4480, 2.8, 0, 490], [c.B(4), 4480, 2.3, 0, 520], [c.L(4), 4480, 3.0, 0, 500], [c.B(5), 5740, 1.75, 0, 540, 1.2], [c.L(5), 5740, 3.2, -30, 500], [c.L(5, 3), 5740, 2.2, 0, 530], [c.B(6), 5700, 2.4, 0, 530], [c.L(6), 5740, 3.2, -30, 560], [c.E(6) - 2, 5740, 1.75, 0, 540]],
  anim(t, F, w, c) {
    F.drm.op = 0.5 * seg(t, 1.5, 2.5) * (1 - seg(t, c.L(0, 3), c.L(0, 3) + 0.8)); F.drm.y -= 24 + 5 * Math.sin(t * 1.2);
    const bend = eio(seg(t, c.B(2), c.B(2) + 0.9)), go = Math.max(0, t - c.B(2) - 1.0);          // like corn in the wind, and then they run
    CROWD.forEach((_, i) => { const k = 'c' + i, g = Math.max(0, go - (CROWD.length - i) * 0.06); F[k].r += 13 * bend * (g > 0 ? 0.6 : 1); if (g > 0) { F[k].sx *= -1; F[k].u += 330 * g; walk(w, F, k, 1, t * 11 + i); } });
    [0, 1, 2, 3, 4, 5].forEach((i) => { const k = 'n' + i, u0 = F[k].u; F[k].u = 2500 + ((u0 - 2500 + 260 * Math.max(0, t - c.L(2))) % 1100); F[k].r = 7; F[k].op = t > c.L(2) - 1.5 && t < c.L(3) ? 1 : 0; walk(w, F, k, 1, t * 11 + i); });
    const o = seg(t, c.B(3) - 0.5, c.L(3)); F.ody.op = F.iod.op = o > 0 ? 1 : 0; F.ody.u -= 200 * o; F.iod.u -= 200 * o; walk(w, F, 'ody', 1, t * 10);
    F.cap.op = t < c.B(4) ? 1 : 0; F.com.op = 1 - F.cap.op;
    const hit = (a) => bump(t, a, a + 0.9), h = hit(c.B(4) + 0.2); setT(w.el.od2.querySelector('.stf'), 'rotate(' + (62 * h).toFixed(1) + ' 58 -160)');
    kneelTo(w.el.com, eio(seg(t, c.L(4, 1), c.L(4, 1) + 0.8))); F.com.r -= 6 * h;
    F.thr.r -= 7; const g = hit(c.B(6) + 0.2); setT(w.el.od3.querySelector('.stf'), 'rotate(' + (62 * g).toFixed(1) + ' 58 -160)');
    kneelTo(w.el.thr, eio(seg(t, c.B(6) + 0.6, c.B(6) + 1.4))); const ha = seg(t, c.B(6) + 0.8, c.B(6) + 1.4); ['l0', 'l1', 'l2', 'r0', 'r1', 'r2'].forEach((k, i) => { F[k].r += 3 * ha * Math.sin(t * 13 + i); });
  },
});

// ---------------------------------------------------------------- 14. The ships
const FLEET = ['АГАМЭМНОН', 'МЭНЭЛАЙ', 'НЭСТОР', 'ДИОМЭД', 'ИХ АЯКС', 'ОДИССЭЙ'], FL = (i) => 2600 + i * 560;
board(14, {
  orn: [],
  figs: (id) => [
    ...row('a', Array.from({ length: 22 }, (_, i) => -500 + i * 105)), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), ...FLEET.flatMap((nm, i) => [line('f' + i, FL(i), V.ship(id + '-f' + i), { s: 0.95, y: 650 }), line('fn' + i, FL(i), V.inscrW(nm, true), { s: 1.25, y: 432, plain: true })]),
    ...row('g', [6560, 6650, 6740, 6830, 6920]), ...V.troy('tw', 7560, 8160, 5, { tower: [7740, 7980] }), line('gate', 7860, V.scaean(false), { s: 1 }), line('hec', 7800, V.warrior('', 'up', 'serpent'), { flip: true }), label('ih', 7620, 470, 'ХЭКТОР'),
    ...[7900, 7980, 8060].map((u, i) => man('t' + i, u, EM[i], { flip: true }))],
  shots: (c) => [[0, -100, ...wide], [0.01, 1300, 1.75, 0, 540, c.L(0, 1)], [c.L(0, 1), FL(5), 1.75, 0, 540], [c.L(0, 1) + 0.1, FL(0), 1.75, 0, 540, c.L(1, 0) - c.L(0, 1) - 0.8], ...FLEET.map((_, i) => [c.L(1, i) - 0.35, FL(i), 2.0, 0, 540, 0.8]), [c.B(2), 6740, 1.75, 0, 540, 2.2], [c.L(2), 7820, 2.0, 0, 540, 1.6], [c.B(3), 7300, 1.75, 0, 540, 1.4]],
  anim(t, F, w, c) {
    for (let i = 0; i < 22; i++) { F['a' + i].u += 60 * t; walk(w, F, 'a' + i, 1, t * 7 + i); if (F['a' + i].u > 2000) F['a' + i].op = 0; }
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 694, w.rot, 2200, 5800));
    FLEET.forEach((_, i) => {
      const lit = bump(t, c.L(1, i) - 0.2, (c.lines[1].sentences[i + 1]?.[0] ?? c.E(1)) + 0.4), s = w.el['fn' + i].firstChild.style;
      F['f' + i].r = 1.3 * Math.sin(t * 1.6 + i); F['f' + i].y += 4 * Math.sin(t * 1.9 + i); s.fillOpacity = lerp(0.55, 1, lit); s.stroke = '#F1E6D2'; s.strokeWidth = 8 * lit;
    });
    const m = Math.max(0, t - c.B(2)); [0, 1, 2, 3, 4].forEach((i) => { F['g' + i].u += 62 * Math.max(0, t - c.L(2)) + 20 * m; walk(w, F, 'g' + i, 1, t * 7 + i); });
    const h = Math.max(0, t - c.L(2)) * 52; ['hec', 'ih', 't0', 't1', 't2'].forEach((k) => { F[k].u -= h; }); walk(w, F, 'hec', 1, t * 7); [0, 1, 2].forEach((i) => walk(w, F, 't' + i, 1, t * 7 + i));
  },
});

// ---------------------------------------------------------------- 15. The one who stayed
board(15, {
  orn: [3300],
  figs: (id) => [
    ...row('a', [-300, -200, -100, 0, 100, 420]), line('h0', 1240, V.horse(''), { s: 0.85 }), line('ch', 1490, chariotIdle(), { s: 1 }), line('h1', 1710, V.horse(''), { s: 0.85 }),
    ...[2160, 2500, 2840].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.85, y: 646 })), line('d0', 2330, bare(id + '-d0', 'dots') + discus), line('d1', 2690, bare(id + '-d1', 'dots')),
    { ...above('im', 2510, 375, 'МИРМИДОН'), s: 1.35 },                                 // his army has a name
    line('ach', 3800, CAST.lying(lying(id + '-ach')), { s: 1.1 }), label('ia', 4040, 540, 'АХИЛЛЭС'), line('b9', 4260, ashore(id + '-b9'), { s: 0.85, y: 646 })],
  shots: (c) => [[0, 0, ...wide], [0.01, 1490, 1.75, 0, 540, c.B(0, 1) + 0.6], [c.L(0) - 1.2, 2510, 1.9, 0, 520, 1.8], [c.B(1), 3820, 1.9, 0, 560, 2.4], [c.L(1), 3820, 2.7, 10, 610], [c.B(2), 3820, 2.7, 10, 610]],
  black: (t, c) => seg(t, c.end - 2.2, c.end - 0.6),
  anim(t, F, w, c) {
    const lit = seg(t, c.L(0, 1) - 0.1, c.L(0, 1) + 0.4) * (1 - seg(t, c.E(0) + 0.2, c.E(0) + 1)), s = w.el.im.firstChild.style;
    s.fillOpacity = lerp(0.55, 1, lit); s.stroke = '#F1E6D2'; s.strokeWidth = 8 * lit;
    [0, 1, 2, 3, 4, 5].forEach((i) => { F['a' + i].u += 60 * t; F['a' + i].sx *= 1; walk(w, F, 'a' + i, 1, t * 7 + i); });
    F.d0.r = 7 * Math.sin(t * 2.2);
  },
});

// ---------------------------------------------------------------- 9 and 10: grey stand-ins for 3D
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
const shoreline = () => '<rect x="-3000" y="-1500" width="8000" height="2080" fill="' + G.sky + '"/><rect x="-3000" y="560" width="8000" height="190" fill="' + G.sea + '"/>' + LN('M-3000 640 H5000 M-3000 690 H5000', 2, '#868d93') +
  '<g class="wave">' + LN('M-3000 748 q60 -12 120 0 ' + 't120 0 '.repeat(64), 7, '#c9cdd0') + '</g><rect x="-3000" y="750" width="8000" height="60" fill="' + G.wet + '"/><rect x="-3000" y="806" width="8000" height="1500" fill="' + G.sand + '"/>';
const at = (el, x, y, s = 1, o = 1, r = 0) => { setT(el, 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + r.toFixed(2) + ') scale(' + s.toFixed(4) + ')'); el.style.opacity = o; };

grey(9, {
  svg: () => shoreline() + [0, 1, 2].map((i) => P('M' + (1500 + i * 260) + ' 752 q90 -10 190 0 l22 -58 l-30 26 h-150 z', G.far)).join('') +
    P('M-200 1000 L-200 420 L160 300 L520 420 L520 1000 Z', G.hut) + P('M190 1000 V560 H350 V1000 Z', '#23211f') +
    '<g class="h0">' + back(G.far, true) + '</g><g class="h1">' + back(G.far, true) + '</g><g class="bri">' + back('#d5cfc4', true) + P('M-8 -176 L-14 -170 L-20 -162 L-14 -159 L-13 -153 L-4 -152 Z', '#d5cfc4').replace('<path', '<path class="look"') + '</g><g class="pat">' + back() + '</g><g class="ach">' + seatedBack(KNEES) + '</g>',
  cam: (c) => [[0, 960, 600, 1.0], [c.L(0, 1), 1180, 700, 1.9], [c.L(1), 820, 740, 1.7], [c.B(2), 560, 720, 1.35], [c.B(2, 1), 860, 720, 1.15], [c.B(2, 1) + 3.2, 770, 860, 3.0], [c.L(2), 1330, 700, 1.7], [c.B(3), 1480, 735, 3.4], [c.B(3, 1), 960, 640, 1.0]],
  anim(t, q, c) {
    at(q('ach'), 800, 1010, 1.7);
    q('look').style.opacity = t > c.B(3) + 0.5 && t < c.B(3) + 2.1 ? 1 : 0;           // her face, once
    const go = seg(t, c.B(2, 1), c.end), step = Math.abs(Math.sin(t * 5)) * 4 * (go > 0 && go < 1 ? 1 : 0), x = 1150 + 420 * go, y = 880 - 105 * go, s = lerp(1.05, 0.34, go);
    at(q('h0'), x - 90 * s, y - step * s, s); at(q('h1'), x + 100 * s, y - step * s, s);
    const inn = eio(seg(t, c.B(2), c.B(2) + 1.6)), out = eio(seg(t, c.B(2) + 2.2, c.B(2, 1))), hid = inn > 0.98 && out < 0.02;
    at(q('pat'), t < c.B(2) + 2 ? lerp(610, 270, inn) : lerp(270, 520, out), t < c.B(2) + 2 ? 985 : 990, 1.55, hid ? 0 : 1);
    if (go > 0) at(q('bri'), lerp(650, x, eio(seg(go, 0, 0.3))), lerp(980, y - step * s, eio(seg(go, 0, 0.3))), lerp(1.4, s * 0.94, eio(seg(go, 0, 0.3))), 1); else at(q('bri'), lerp(270, 650, out), 980, 1.4, out > 0.02 ? 1 : 0);
  },
});
grey(10, {
  svg: () => shoreline() + '<ellipse class="calm" cx="1000" cy="640" rx="700" ry="40" fill="#8b9298" opacity="0"/><g class="ach">' + seatedBack('<g class="rest">' + KNEES + '</g>' + HELD) + '</g><g class="stand">' + back() + '</g>' +
    '<ellipse class="hollow" cx="1140" cy="905" rx="92" ry="17" fill="#6d6963" opacity="0"/><g class="mist" filter="url(#soft)"><ellipse cx="0" cy="-90" rx="90" ry="120" fill="#e4e6e8"/><ellipse cx="-70" cy="-50" rx="110" ry="70" fill="#dfe2e4"/><ellipse cx="80" cy="-40" rx="110" ry="60" fill="#dfe2e4"/></g>',
  cam: (c) => [[0, 960, 600, 1.0], [c.L(0), 960, 760, 1.8, 6], [c.B(1), 980, 640, 1.05], [c.B(2), 1040, 760, 1.6], [c.L(2), 1050, 770, 2.2, 5], [c.B(3), 960, 830, 3.0], [c.L(3), 1040, 770, 2.0], [c.B(6), 1100, 850, 2.4], [c.B(6) + 2.6, 960, 590, 0.95, 3]],   // few and long: the sea carries it
  anim(t, q, c) {
    const sit = seg(t, 2.0, 3.0), h = eio(seg(t, 3.4, 4.6)) * (1 - eio(seg(t, c.E(0) + 0.5, c.E(0) + 2))), talk = seg(t, c.B(3), c.B(3) + 0.5) * (1 - seg(t, c.B(4), c.B(4) + 0.6)), up = Math.max(h, talk);
    at(q('stand'), 960, 900, 1.15, sit < 0.5 ? 1 : 0); at(q('ach'), 960, 915, 1.05, sit < 0.5 ? 0 : 1, 1.2 * Math.sin(t * 0.9) * (1 - up) + 1.2 * Math.sin(t * 6) * seg(t, 2.8, 3.2) * (1 - seg(t, c.L(0) - 0.4, c.L(0))));
    q('rest').style.opacity = 1 - up; const held = q('held'); held.style.opacity = up; setT(held, 'rotate(' + (5 * talk * Math.sin(t * 3.3)).toFixed(2) + ' 0 -104)');
    q('calm').style.opacity = 0.9 * seg(t, c.B(1), c.B(1) + 1.2);
    const come = eio(seg(t, c.B(1) + 0.8, c.B(2) + 2)), gone = eio(seg(t, c.B(6), c.B(6) + 3));
    at(q('mist'), lerp(1000, 1150, come) + 6 * Math.sin(t * 0.8), lerp(650, 905, come) - 60 * gone, lerp(0.35, 1.1, come), 0.6 * seg(t, c.B(1) + 0.8, c.B(1) + 2) * (1 - gone));
    q('hollow').style.opacity = 0.9 * seg(t, c.B(2) + 1.6, c.B(2) + 2.6); q('hollow').setAttribute('fill', gone > 0.6 ? '#9aa1a6' : '#6d6963');
  },
});
