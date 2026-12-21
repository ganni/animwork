// Boards for the test piece, timed by the narration cues (window.CUES, absolute
// seconds; window.S4 is where scene 4 starts). Rough on purpose: an animatic
// tests the pacing and the shots, not the drawing.
//
// Scene 3, "The father": one vase panel built with the user's black-figure kit
// (bookWorld from books.js). Chryses is the kit's old man with a staff (the same
// figure as Priam in Book 24: the two fathers rhyme), given the wool ribbons of
// Apollo's priest; Agamemnon is the kit's king. Each board is a framing of the
// panel, cut on a cue.
// Scene 4, "The shore": painted stand-ins for the 3D shots, one world drawn in
// SVG and framed by a camera (wide, medium, close).
const { seg, eo, eio, lerp } = kit;
const CUES = window.CUES, S4 = window.S4;
const at = (i) => CUES[i].start;

function overlays(kit, tag) {
  kit.stage.append(kit.h('<div class="ani-tag">' + tag + '</div>'));
  const sub = kit.h('<div class="words cap-wrap ani-sub"><p class="ani-who"></p><p class="ani-line"></p></div>');
  kit.stage.append(sub);
  return sub;
}
function subRender(sub, T) {
  const c = CUES.find((c) => c.say && T >= c.start && T < c.end);
  sub.style.opacity = c ? 1 : 0;
  if (!c) return;
  sub.children[0].textContent = c.who === 'NARRATOR' ? 'NARRATOR' : 'AS ' + c.who;
  sub.children[1].textContent = c.say;
}

// ---------------------------------------------------------------- scene 3

const ID = 's3';
const STAFF = '<path class="glaze-line" stroke-width="6" d="M-34 -300 L-46 0"/>';
const RIBBONS = '<path class="red-line" stroke-width="3" d="M-35 -290 C-26 -272 -20 -258 -23 -238"/><path class="red-line" stroke-width="3" d="M-36 -282 C-31 -264 -31 -252 -35 -234"/>' +
  '<circle class="white" cx="-34.5" cy="-297" r="4.5"/><circle class="white" cx="-35.2" cy="-287" r="4.5"/><circle class="white" cx="-35.9" cy="-277" r="4.5"/>';
const ARM = '<path class="arm" d="M10 -214 C30 -204 50 -196 66 -198 C80 -200 92 -206 100 -212"/><circle class="glaze" cx="102" cy="-213" r="7"/>';
const tripod = (x) => '<g transform="translate(' + x + ' 0)"><path class="glaze-line" stroke-width="4" d="M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0"/>' +
  '<path class="glaze" d="M-32 -72 C-32 -42 -18 -30 0 -30 C18 -30 32 -42 32 -72 Z"/><path class="red" d="M-32 -64 L32 -64 L31 -57 L-31 -57 Z"/>' +
  '<circle class="glaze-line" stroke-width="4" cx="-19" cy="-82" r="9"/><circle class="glaze-line" stroke-width="4" cx="19" cy="-82" r="9"/></g>';
const RANSOM = tripod(-40) + tripod(40) +
  '<path class="red" d="M80 0 L140 0 L140 -16 L80 -16 Z"/><path class="white" d="M83 -16 L137 -16 L137 -30 L83 -30 Z"/><path class="glaze" d="M86 -30 L134 -30 L134 -44 L86 -44 Z"/>';
// u: place on the vase; flip: faces left. m3 and m4 stand in the gap and step aside.
const CROWD = [['m1', -470, 0, 'crescent'], ['m2', -425, 0, 'dots'], ['m3', -70, 0, 'star'], ['m4', 10, 1, 'crescent'],
  ['m5', 100, 1, 'dots'], ['m6', 150, 1, 'star'], ['m7', 505, 1, 'crescent'], ['m8', 555, 1, 'dots']];
const STAFF_IN = 96, ARM_DOWN = 52;   // where the staff and arm end up when he lowers the staff
const AGA = 330, AGA_LINE = 450;   // he steps out of the line into a gap of his own
const PANEL3 = {
  cap: '',
  figs: (V, id) => [
    { k: 'aga', u: AGA, flip: true, svg: V.king() },   // first, so the line of men stands in front of him
    ...CROWD.map(([k, u, flip, em]) => ({ k, u, flip: !!flip, s: 1.0, y: 700, svg: V.warrior('', 'up', em) })),
    { k: 'ran', u: -330, svg: RANSOM },
    { k: 'chr', u: -190, svg: V.priam(id + '-chr').replace(STAFF, '<g class="' + id + '-staff">' + STAFF + RIBBONS + '</g>').replace(ARM, '<g class="' + id + '-arm">' + ARM + '</g>') },
    { k: 'ic', u: -300, y: 500, s: 1, svg: V.inscr('ХРИСЭС') },
    { k: 'ia', u: AGA + 105, y: 490, s: 1, svg: V.inscr('АГАМЭМНОН') },
  ],
};

function anim3(t, F, w) {
  // Once the vase has turned in, the crowd parts and the old man walks through the
  // gap with the ransom behind him (both off the edge of the shot until then).
  const part = eio(seg(t, 1.0, 2.4)), walk = eio(seg(t, 1.0, 3.0)), on = t >= 1 ? 1 : 0;
  F.m3.u = lerp(-70, -380, part); F.m4.u = lerp(10, 205, part);
  F.chr.u = lerp(-720, -190, walk); F.chr.op = on;
  F.chr.y = 704 + (walk > 0 && walk < 1 ? -Math.abs(Math.sin(t * Math.PI * 1.6)) * 6 : 0);
  F.ran.u = lerp(-860, -330, walk); F.ran.op = on;
  F.ic.u = F.chr.u - 110; F.ic.op = seg(t, 3.4, 4.0);
  // "And the whole army shouts yes": the spears jolt three times.
  const shout = seg(t, at(5) + 0.2, at(5) + 2.4);
  if (shout > 0 && shout < 1) CROWD.forEach(([k], i) => { F[k].y -= 12 * Math.abs(Math.sin(shout * Math.PI * 3 + i * 0.3)) * (1 - shout); });
  // "One man says no": Agamemnon steps out of the line of men. (The script has him
  // stand up from a seat: that needs a seated king, drawn for the real scene.)
  const step = eio(seg(t, at(5) + 3.2, at(6) + 1.6));
  F.aga.u = lerp(AGA_LINE, AGA, step);
  F.aga.y = 704 + (step > 0 && step < 1 ? -Math.abs(Math.sin(t * Math.PI * 1.6)) * 5 : 0);
  F.ia.op = seg(t, at(6) + 1.2, at(6) + 1.8);
  // The staff is held out to all of them; at the end it is lowered and the head bows.
  const out = eio(seg(t, at(2), at(2) + 1.2)), down = eio(seg(t, at(10) + 0.1, at(10) + 1.4));
  // Lowered, the staff comes round in front and the pleading arm drops to hold it: the pose the 3D man
  // takes over at the step-off (scripts/iliad/crossing.py), staff upright ahead of him in his hand.
  w.find('staff').setAttribute('transform', 'translate(' + (STAFF_IN * down).toFixed(2) + ' ' + (-12 * out * (1 - down)).toFixed(2) + ') rotate(' + (12 * out * (1 - down) - 1.5 * down).toFixed(2) + ' -46 0)');
  w.find('arm').setAttribute('transform', 'rotate(' + (ARM_DOWN * down).toFixed(2) + ' 10 -214)');
  w.find('chr-bow').setAttribute('transform', 'rotate(' + (16 * down).toFixed(2) + ' 0 -176)');
}

// Shots, cut on the cues: [scale, band x, band y]; a function of t for a move.
const X = (u) => V.CX + V.R * Math.sin(u / V.R);
const WIDE = [1.7, 960, 540], ON_CHR = [2.4, X(-190), 520], ON_AGA = [2.4, X(AGA), 520], TWO = [2.0, (X(-190) + X(AGA)) / 2, 540];
function shot3(t) {
  if (t < at(1)) return WIDE;
  if (t < at(2)) { const p = seg(t, at(1), at(2)); return [lerp(1.7, 1.85, p), lerp(960, 900, p), 540]; }
  if (t < at(4)) return ON_CHR;
  if (t < at(7)) return WIDE;
  if (t < at(8)) return ON_AGA;
  if (t < at(10)) return TWO;
  const p = eio(seg(t, at(10) + 0.5, at(11)));   // the vase is still; push into his black shape
  return [lerp(2.4, 4.4, p), X(-190), lerp(520, 500, p)];
}

// The vase panel and its shot at time t of scene 3. Scene 4 draws it too, held at
// its last frame, so the step-off starts from exactly the picture scene 3 ends on.
function vase(kit, id) {
  const w = V.bookWorld(kit, id, PANEL3);
  w.label.remove(); w.line.remove();
  return w;
}
function drawVase(w, t) {
  const rot = t < 1 ? -560 * (1 - t) ** 2 : 0;   // turns in, as the book panels do
  w.rot = rot;
  const F = {};
  w.figs.forEach((f) => { const s = f.s ?? 1.1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -s : s, sy: s, op: 1, r: 0 }; });
  anim3(t, F, w);
  if (window.NO_CHR) F.chr.op = 0;   // the clay without him, under the 3D crossing (build.mjs --still-nochr)
  w.figs.forEach((f) => { const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, g.op, g.r); });
  w.orn.forEach((el, i) => V.place(el, w.ornU[i] - rot, 704, 1.25, 1.25, 1));
  V.turn(w, rot);
  const [s, fx, fy] = shot3(t), st = w.band.style;
  st.transformOrigin = '0 0';
  st.transform = 'translate(' + (960 - s * fx).toFixed(2) + 'px,' + (540 - s * fy).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
}

kit.scene('s3', {
  init(kit) {
    this.w = vase(kit, ID);
    this.sub = overlays(kit, 'Ep 1 · 3. The father · vase');
  },
  render(t, kit) {
    drawVase(this.w, t);
    subRender(this.sub, t);
  },
});

// ---------------------------------------------------------------- scene 4

// An evening shore curving into a bay: the camp small at the far left end, the
// old man walking away from us along the tide line to the right.
const tide = [[0, 640], [500, 700], [1100, 722], [1920, 598]];
const bez = (p) => { const q = 1 - p, c = [q * q * q, 3 * q * q * p, 3 * q * p * p, p * p * p]; return [0, 1].map((k) => c.reduce((s, w, i) => s + w * tide[i][k], 0)); };
const TIDE_PTS = Array.from({ length: 201 }, (_, i) => bez(i / 200));
const tideY = (x) => { const i = TIDE_PTS.findIndex((p) => p[0] >= x); return i <= 0 ? TIDE_PTS[Math.max(i, 0)][1] : lerp(TIDE_PTS[i - 1][1], TIDE_PTS[i][1], (x - TIDE_PTS[i - 1][0]) / (TIDE_PTS[i][0] - TIDE_PTS[i - 1][0])); };
const tidePath = (dy) => 'M' + TIDE_PTS.map(([x, y]) => x.toFixed(1) + ' ' + (y + dy).toFixed(1)).join(' L');

const ROBE = '#241F1C', HAIR = '#8E8983', WOOL = '#E8E1D4', RIB = '#8B3A2A', WOOD = '#3A2E22';
const ribbonD = (sw) => ['M1 -290 C' + (8 + sw) + ' -272 ' + (10 + 1.6 * sw) + ' -257 ' + (6 + 2.2 * sw) + ' -238',
  'M0 -284 C' + (-6 + 0.6 * sw) + ' -266 ' + (-6 + 1.2 * sw) + ' -252 ' + (-3 + 1.8 * sw) + ' -234'];
function staffSvg() {
  const [a, b] = ribbonD(0);
  return '<g id="s4-staff"><path d="M0 -300 L0 8" stroke="' + WOOD + '" stroke-width="5" stroke-linecap="round"/>' +
    '<path id="s4-rib0" d="' + a + '" fill="none" stroke="' + RIB + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path id="s4-rib1" d="' + b + '" fill="none" stroke="' + RIB + '" stroke-width="3" stroke-linecap="round"/>' +
    [-297, -287, -277].map((y) => '<circle cx="0.5" cy="' + y + '" r="4.5" fill="' + WOOL + '"/>').join('') + '</g>';
}
// The old man from behind, feet at 0, about 230 tall.
const MAN = '<g id="s4-man"><g id="s4-body">' +
  '<path fill="' + ROBE + '" d="M-34 0 C-33 -70 -28 -150 -24 -188 C-18 -204 18 -204 24 -188 C28 -150 33 -70 34 0 Z"/>' +
  '<path fill="#15120F" d="M-34 0 C-34 -12 34 -12 34 0 Z"/><rect x="-6" y="-206" width="12" height="10" fill="' + ROBE + '"/>' +
  '<circle cx="0" cy="-216" r="16" fill="' + HAIR + '"/>' +
  '<g id="s4-walk" fill="none" stroke="' + ROBE + '" stroke-width="11" stroke-linecap="round"><path d="M-18 -186 C-24 -160 -26 -140 -26 -118"/><path d="M18 -186 C26 -160 30 -140 32 -120"/></g>' +
  '<g id="s4-pray" fill="none" stroke="' + ROBE + '" stroke-width="11" stroke-linecap="round" opacity="0"><path d="M-18 -186 C-30 -210 -38 -232 -44 -258"/><path d="M18 -186 C30 -210 38 -232 44 -258"/></g>' +
  '</g><g id="s4-staffpos">' + staffSvg() + '</g></g>';

function world4() {
  const sea = 'M0 470 H1920 V598 ' + tidePath(0).replace(/^M/, 'L').split(' L').reverse().join(' L') + ' Z';
  let waves = '';
  [-18, -40, -66, -96, -126].forEach((dy, i) => { waves += '<path class="s4-wave" d="' + tidePath(dy) + '" fill="none" stroke="#8A97A0" stroke-width="' + (2.4 - i * 0.3) + '" stroke-dasharray="' + (60 + i * 30) + ' ' + (90 + i * 40) + '" opacity="' + (0.55 - i * 0.08) + '"/>'; });
  let camp = '';
  [[40, 0.9], [95, 0.75], [150, 1], [205, 0.8], [262, 0.7]].forEach(([x, s]) => {
    const y = tideY(x) + 4;
    camp += '<path fill="#2B2420" d="M' + (x - 20 * s) + ' ' + y + ' Q' + x + ' ' + (y + 8 * s) + ' ' + (x + 20 * s) + ' ' + y + ' L' + (x + 24 * s) + ' ' + (y - 6 * s) + ' L' + (x - 24 * s) + ' ' + (y - 6 * s) + ' Z"/>' +
      '<path stroke="#2B2420" stroke-width="1.4" d="M' + x + ' ' + (y - 6 * s) + ' V' + (y - 26 * s) + '"/>';
  });
  [70, 180].forEach((x) => { camp += '<circle cx="' + x + '" cy="' + (tideY(x) + 14) + '" r="2.4" fill="#E3A73A" opacity=".85"/>'; });
  return '<svg class="art" viewBox="0 0 1920 1080"><defs>' +
    '<linearGradient id="s4-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#232733"/><stop offset=".62" stop-color="#6B5B5E"/><stop offset="1" stop-color="#C49A6C"/></linearGradient>' +
    '<linearGradient id="s4-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E6A6B"/><stop offset=".25" stop-color="#3E4954"/><stop offset="1" stop-color="#4A5761"/></linearGradient>' +
    '<linearGradient id="s4-sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7D6E5C"/><stop offset="1" stop-color="#4E443A"/></linearGradient>' +
    '<clipPath id="s4-seaclip"><path d="' + sea + '"/></clipPath></defs>' +
    '<g id="s4-world"><rect x="-4000" y="-3000" width="10000" height="3470" fill="url(#s4-sky)"/>' +
    '<rect x="-4000" y="470" width="10000" height="4000" fill="url(#s4-sand)"/>' +
    '<path d="' + sea + '" fill="url(#s4-sea)"/><g clip-path="url(#s4-seaclip)">' + waves + '</g>' +
    '<path d="' + tidePath(10) + '" fill="none" stroke="#45413D" stroke-width="22"/>' +
    '<path id="s4-foam" d="' + tidePath(1) + '" fill="none" stroke="#CFC8BB" stroke-width="3" stroke-dasharray="120 60" opacity=".5"/>' +
    camp + MAN + '</g></svg>';
}

// Where he is: walking from START to STOP along the tide line, small with distance.
const START = 960, STOP = 1390;
function man(t4) {
  const p = eio(seg(t4, 0, at(13) - S4 + 3.0)) * 0.98 + 0.02 * seg(t4, 0, at(14) - S4);
  const x = lerp(START, STOP, p), s = lerp(0.52, 0.36, p), y = tideY(x) + 16 * s;
  return { x, y, s, walking: t4 < at(14) - S4 };
}
// Shots in scene-4 time: [zoom, world x, world y].
// The step-off opens with his head where the vase figure's head was at the end of
// scene 3's push-in (about x 1000, y 270 on screen), then pulls back to a medium
// shot from behind, held through "He is afraid, and he does as he is told."
// The wide comes on the next sentence, "He walks away in silence…".
const STAFF_X = 90;    // planted at arm's length, clear of his raised hands
const WIDE_AT = CUES[12].sentences[1][0];
function shot4(t4, m) {
  const T = S4 + t4, medium = [2.6, m.x, m.y - 150 * m.s];
  if (T < WIDE_AT) {
    const p = eio(seg(t4, 0.9, 3.2)), z = lerp(10, 2.6, p);
    return [z, m.x - 40 / z, lerp(m.y - 216 * m.s + 270 / 10, medium[2], p)];
  }
  if (T < at(14)) return [1, 960, 540];                                               // wide: the long walk
  if (T < at(15)) return medium;                                                      // medium: he stops
  if (T < at(16)) { const p = seg(T, at(15), at(16)); return [lerp(2.6, 3.1, p), medium[1], medium[2]]; }
  if (T < at(17)) return [30, m.x + (STAFF_X + 10) * m.s, m.y - 268 * m.s];           // close: the staff head, his head out of frame
  return [1, 960, 540];                                                               // wide: alone
}

kit.scene('s4', {
  init(kit) {
    kit.stage.append(kit.h('<div class="ground" style="background:#000"></div>'));
    this.world = kit.h('<div style="position:absolute;inset:0">' + world4() + '</div>');
    kit.stage.append(this.world);
    // The vase as scene 3 leaves it, on top, to dissolve away.
    const w = vase(kit, 's4v');
    drawVase(w, S4 - 1e-3);
    this.vase = w.band.parentElement;
    this.sub = overlays(kit, 'Ep 1 · 4. The shore · 3D board');
    this.fade = kit.h('<div class="ani-fade"></div>');   // last, so the label goes to black too
    kit.stage.append(this.fade);
    const q = (id) => this.world.querySelector('#' + id);
    Object.assign(this, { g: q('s4-world'), man: q('s4-man'), body: q('s4-body'), walkArms: q('s4-walk'), prayArms: q('s4-pray'), staff: q('s4-staffpos'), rib: [q('s4-rib0'), q('s4-rib1')], foam: q('s4-foam'), waves: [...this.world.querySelectorAll('.s4-wave')] });
  },
  render(t4, kit) {
    const T = S4 + t4, m = man(t4);
    // The step-off: the black figure on the clay dissolves into the evening.
    this.vase.style.opacity = (1 - eio(seg(t4, 0.9, 2.2))).toFixed(3);
    // Walking: a small sway and bob, the staff in his right hand. Then the staff goes
    // into the sand beside him and his hands lift.
    const sway = m.walking ? Math.sin(t4 * Math.PI * 1.7) : 0;
    this.body.setAttribute('transform', 'translate(0 ' + (-3 * Math.abs(sway)).toFixed(2) + ') rotate(' + (1.4 * sway).toFixed(2) + ' 0 0)');
    const plant = eio(seg(T, at(14) + 0.3, at(14) + 1.0)), lift = eio(seg(T, at(14) + 1.0, at(14) + 2.4));
    this.staff.setAttribute('transform', 'translate(' + lerp(32, STAFF_X, plant).toFixed(2) + ' ' + lerp(-2 * Math.abs(sway), 10, plant).toFixed(2) + ')');
    this.walkArms.setAttribute('opacity', (1 - lift).toFixed(3));
    this.prayArms.setAttribute('opacity', lift.toFixed(3));
    this.man.setAttribute('transform', 'translate(' + m.x.toFixed(2) + ' ' + m.y.toFixed(2) + ') scale(' + m.s.toFixed(4) + ')');
    // The ribbons stir, then the wind drops completely.
    const gust = Math.sin(Math.PI * seg(T, at(16) + 0.2, at(16) + 2.2)) * (T < at(16) + 2.2 ? 1 : 0);
    const sw = 5 * gust * Math.sin(T * 9) + 2 * gust;
    ribbonD(sw).forEach((d, i) => this.rib[i].setAttribute('d', d));
    this.waves.forEach((w, i) => w.setAttribute('stroke-dashoffset', (-T * (14 + 4 * i)).toFixed(1)));
    this.foam.setAttribute('stroke-dashoffset', (T * 10).toFixed(1));
    const [z, cx, cy] = shot4(t4, m);
    this.g.setAttribute('transform', 'translate(' + (960 - z * cx).toFixed(2) + ' ' + (540 - z * cy).toFixed(2) + ') scale(' + z + ')');
    this.fade.style.opacity = eio(seg(T, CUES.at(-1).end - 2.2, CUES.at(-1).end - 0.2)).toFixed(3);
    subRender(this.sub, T);
  },
});
