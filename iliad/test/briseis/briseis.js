// Episode 1, scene 9, "Briseis", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js)
// and the people of iliad/ep1/cast.js, and timed by its narration (window.CUES, seconds).
//
// The vase is the distance between people. The two heralds have to walk round it, from the king to Achilles; and when they
// take her back the same way, it turns with her, and he goes over its edge. When she looks back there is only the edge.
//   u -618  the door of the hall       u -150  Achilles       u 300  where the heralds stop       u 1760  the king
// It ends on a painted sea with Achilles from behind, in the very lines of the first picture of scene 10 (3D), and becomes it.
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES;
const LATE = 0.42;                                                     // the voice is heard this long after its sentence begins
const say = (i, j = 0) => CUES[i].sentences[j][0] + LATE;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const n1 = (x) => x.toFixed(2);
const setT = (el, s) => el && el.setAttribute('transform', s);
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));
const glide = (p, e) => (p <= 0 ? 0 : p >= 1 ? 1 : p < e ? p * p / (2 * e * (1 - e)) : p > 1 - e ? 1 - (1 - p) ** 2 / (2 * e * (1 - e)) : (p - e / 2) / (1 - e));
const keys = (t, ...K) => { let v = K[0][1]; for (let i = 1; i < K.length; i++) if (t > K[i][0] - (K[i][2] ?? 0.8)) v = lerp(v, K[i][1], eio(seg(t, K[i][0] - (K[i][2] ?? 0.8), K[i][0]))); return v; };       // [when it is there, value, how long it takes]

// ---------------------------------------------------------------- when things happen
const B4 = CUES[4].start, B5 = CUES[5].start, B7 = CUES[7].start, B8 = CUES[8].start, B9 = CUES[9].start, END = NOW(CUES.at(-1).end);
const T = {
  arm: 0.5, bow: 1.3, set: 2.5, near: say(1, 1) - 0.15, unwilling: say(1, 2) - 0.15, yard: say(1, 2) + 1.65, stand: say(1, 2) + 3.2,
  shame: say(1, 2) + 4.15, sees: say(1, 2) + 5.45, dumb: say(1, 2) + 7.2, come: say(3) - 0.2, quarrel: say(3, 1) - 0.12, sender: say(3, 1) + 0.95, innocent: say(3, 1) + 2.62,
  friend: say(3, 2) - 0.12, rise: say(3, 2) + 1.15, goes: say(3, 2) + 1.95, dark: B4 + 0.25, face: B4 + 1.55, lead: B4 + 2.75, wrist: B4 + 4.1, let: B4 + 4.65,
  off: B5, hands: B5 + 1.45, whole: B5 + 3.0, her: say(6) - 0.2, look: B7 + 0.25, edge: B7 + 0.85, alone: B8, sea: B9, wet: B9 + 1.5,
};
NOW.all(T, CUES);                                                      // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who stands where, and how they walk
const S = 1.1, STEP = 82, DOOR = -618, ACH = -150, PAT = -290, STOP = 300, IN = STOP - 2 * STEP, KING = 1760, SET = STOP + 14 * STEP, SPEED = 84;
const toStop = (t) => { const q = glide(seg(t, T.set, T.stand), 0.07); return SET - (SET - STOP) * q * (1.4 - 0.4 * q); };       // slower and slower
const herU = (t) => (t < T.off ? DOOR + 136 * glide(seg(t, T.lead, T.let - 0.15), 0.2) : 156 + SPEED * (t - T.off));
const GAP = 110;                                                       // from the old herald to the boy
const herald = (t, i) => (t < T.come ? toStop(t - 0.22 * i) + GAP * i : t < T.off ? lerp(STOP, IN, glide(seg(t, T.come + 0.7 + 0.2 * i, T.come + 2.6 + 0.2 * i), 0.2)) + GAP * i : herU(t) + (i ? 128 : -166));
const patU = (t) => (t < T.dark + 0.8 ? lerp(PAT, DOOR, glide(seg(t, T.goes, T.dark + 0.2), 0.15)) : DOOR + 3 * STEP * glide(seg(t, T.lead - 1.05, T.let - 0.15), 0.2));

const Z = Object.fromEntries(Object.entries({ ach: 'achilles', pat: 'patroclus', ha: 'heraldOld', hb: 'heraldBoy', king: 'agamemnon' }).map(([k, n]) => [k, S * CAST.size(n)]));
const gait = (el, d, z) => z * CAST.gait(el, d / z, STEP / z);          // d: how far he has walked, z: how large he is. The foot on the ground stays where it is
// Who looks back turns only his head. His neck is drawn twice, with the body and with the head; the head's own would stick out before a man who is bent, so it is cut off as long as he looks back
const nod = (el, a, side = 1, cut = side < 0) => { CAST.nod(el, a, side); [...el.querySelector('.hd').children].slice(0, 2).forEach((e) => (cut ? e.setAttribute('clip-path', 'url(#s9-neck)') : e.removeAttribute('clip-path'))); };
const turned = (p) => Math.cos(Math.PI * p);

// ---------------------------------------------------------------- the drawings
const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const halo = (id) => '<defs><filter id="' + id + '" filterUnits="userSpaceOnUse" x="-460" y="-430" width="920" height="470" color-interpolation-filters="sRGB">' +
  '<feMorphology in="SourceAlpha" operator="dilate" radius="2.2" result="a"/><feFlood flood-color="#E3A73A"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';
const hand = (c) => '<g class="' + c + '"><g class="opn">' + CAST.hand('open') + '</g><g class="cls">' + CAST.hand('fist') + '</g></g>';
function holds(el, c, at, ang, shut) {                                 // shut: 0 open, 1 a fist
  const g = el.querySelector('.' + c), o = g.firstChild, f = g.lastChild;
  setT(g, 'translate(' + n1(at[0]) + ' ' + n1(at[1]) + ') rotate(' + n1(ang) + ')');
  o.style.opacity = shut < 0.6 ? 1 : 0; f.style.opacity = shut < 0.6 ? 0 : 1; setT(o, 'scale(' + (1 - 0.45 * shut).toFixed(3) + ' 1)');
}

const achilles = () => {                                               // on a folding stool, his hands on his knees
  const up = CAST.achilles({ plain: true, kneel: false, hang: true, no: ['na', 'fa', 'w-legs', 'skirt'] });
  return line('M-36 -66 L30 -3 M26 -66 L-34 -3', 6.5) + line('M-42 -1 H-28 M24 -1 H38', 5) + '<circle class="white" cx="-4" cy="-35" r="3"/>' +
    CAST.sitLeg([0, -90], [38, -78], [20, -12]) + up + fill('M-44 -76 L36 -76 L36 -66 L-44 -66 Z') + fill('M-42 -73.5 H34 V-69 H-42 Z', 'red') +
    CAST.sitLeg([-8, -91], [66, -91], [60, -12]) + CAST.lap('red') + CAST.arm('fa', [-20, -158], [-31, -122], [2, -112], 11.5, 'open') + CAST.arm('na', [15, -157], [40, -130], [65, -111], 12, '') + hand('nh');
};
// the heralds, an old man and a boy: x of the staff as it is drawn, and where the hand holds it
const HELD = [{ x: 80, at: [79, -147] }, { x: 66, at: [54, -162] }];
const foot = (c) => fill('M-9 1 C-5 -9 7 -11 17 -5 C23 -2 29 -1 30 1 Z', 'white ' + c, 'stroke:#17110E;stroke-width:1.2');
const palm = (c) => '<g class="' + c + '"><g transform="scale(.76)">' + CAST.hand('open', true) + '</g></g>';
const pale = (c) => CAST.arm(c, [0, 0], [27, 0], [57, 0], 9, '', true);       // (her arm: CAST.reach lays it where it belongs)
const woman = () => '<g class="low1">' + foot('f1') + foot('f2') + '</g><g class="arms1">' + pale('far') + palm('fp') + '</g><g class="body">' + CAST.briseis() + '</g><g class="arms2">' + pale('near') + palm('np') + '</g>';

const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const king = () => throne() + CAST.agamemnon({ plain: true, seated: true });
// The hall: too big for the vase, only its door, a wall of woven branches and clay, and the edge of the thatch.
const WASH = '#A87A2C';                                                 // the glaze thinned with water, as the painters did it for what lies behind
const hall = () => {
  let weave = '', straw = '', fringe = 'M-196 -300';
  for (let y = -282; y < -6; y += 13) for (let x = -166 + ((y / 13 | 0) % 2) * 13; x < 146; x += 26) if (x < -34 || x > 98) weave += 'M' + x + ' ' + y + ' q6.5 -6 13 0 q6.5 6 12 0 ';
  for (let i = 0; i <= 56; i++) fringe += ' L' + n1(-196 + i * 7) + ' ' + n1(-300 + (i % 2 ? 11 + 5 * Math.sin(i * 2.3) : 0));
  for (let r = 0; r < 4; r++) for (let i = 0; i < 40; i++) { const x = -190 + i * 9.8 + (r % 2) * 5, y = -308 - r * 19; straw += 'M' + n1(x) + ' ' + y + ' l' + n1(2 * Math.sin(i * 1.7 + r)) + ' -' + n1(13 + 3 * Math.sin(i * 2.9)); }
  const post = (x, w) => fill('M' + (x - w) + ' -300 H' + (x + w) + ' V0 H' + (x - w) + ' Z') + line('M' + (x - 2) + ' -290 C' + (x + 2) + ' -200 ' + (x - 4) + ' -100 ' + x + ' -8', 1.3, 'clay-line');
  return '<rect x="-176" y="-300" width="352" height="300" fill="' + WASH + '"/>' + line(weave, 2.1) + '<rect class="glaze" x="-9" y="-288" width="106" height="288"/>' + post(-172, 9) + post(-92, 6) + post(-14, 8) + post(102, 8) + post(172, 9) +
    fill('M-24 -300 H112 V-286 H-24 Z') + line('M-18 -293 H106', 1.4, 'clay-line') + fill('M-30 -3 H118 V3 H-30 Z') + fill(fringe + ' L196 -420 L-196 -420 Z') + line(straw, 1.5, 'clay-line');
};
const gate = () => fill('M-9 -262 L0 -274 L9 -262 V0 H-9 Z') + line('M-2 -258 C3 -180 -4 -90 0 -8', 1.4, 'clay-line') + line('M-8 -196 H8 M-8 -190 H8 M-8 -70 H8 M-8 -64 H8', 2, 'clay-line') + line('M4 -130 L52 0', 9) + line('M7 -118 L48 -8', 1.3, 'clay-line');
const stakes = (n) => { let d = '', c = ''; for (let i = 0; i < n; i++) { const x = i * 17, h = 118 + 12 * Math.sin(i * 2.1) + 6 * Math.sin(i * 5.3), l = 3 * Math.sin(i * 1.3); d += 'M' + n1(x - 6) + ' 0 L' + n1(x - 6 + l) + ' ' + n1(-h) + ' L' + n1(x + l) + ' ' + n1(-h - 13) + ' L' + n1(x + 6 + l) + ' ' + n1(-h) + ' L' + n1(x + 6) + ' 0 Z '; } for (const y of [-84, -34]) c += 'M-8 ' + y + ' H' + (17 * n - 8) + ' '; return fill(d) + line(c, 4); };
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, '<path class="glaze-line" stroke-width="2" d="M0 -194 L-186 0 M0 -194 L200 -34"/>');

const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: halo('s9-halo') + '<defs><clipPath id="s9-neck"><path d="M-90 -120 H90 V2 H14 C4 3 -3 0 -7 -5 H-90 Z"/></clipPath></defs>' }, { k: 'sea', u: 0, svg: '<path class="sea" d="M0 0"/>', raw: true },
    { k: 'sh0', u: 760, y: 646, s: 0.8, svg: ashore('s9-a') }, { k: 'sh1', u: 1190, y: 646, s: 0.8, svg: ashore('s9-b') },
    { k: 'hall', u: DOOR - 48, svg: hall() }, { k: 'stk', u: 238, s: 1, svg: stakes(15) }, { k: 'gate', u: 222, s: 1, svg: gate() },
    { k: 'king', u: KING, flip: true, s: Z.king, svg: king() }, { k: 'pat', u: PAT, s: Z.pat, svg: CAST.patroclus({ plain: true }) }, { k: 'bri', u: DOOR, svg: woman() }, { k: 'grip', u: DOOR, svg: hand('gh') },
    { k: 'ach', u: ACH, s: Z.ach, svg: achilles() }, { k: 'hb', u: STOP + GAP, flip: true, s: Z.hb, svg: CAST.heraldBoy({ plain: true, kneel: false }) }, { k: 'ha', u: STOP, flip: true, s: Z.ha, svg: CAST.heraldOld({ plain: true, kneel: false }) },
    { k: 'ia', u: -4, y: 432, s: 1, svg: V.inscr('АХИЛЛЭС') }, { k: 'ip', u: -368, y: 440, s: 1, svg: V.inscr('ПАТРОКЛ') }, { k: 'ik', u: KING + 104, y: 474, s: 1, svg: V.inscr('АГАМЭМНОН') },
    { k: 'ib', u: 0, y: 364, s: 1, svg: V.inscrW('БРИСЭИС', true) },
  ],
};
const HALOED = /^(king|pat|bri|ach|h[ab])$/, WASHED = ['sh0', 'sh1', 'stk'];

// ---------------------------------------------------------------- how they move
const speaks = (t, i) => clamp(Math.min((t - CUES[i].start - 0.2) / 0.35, (CUES[i].end + 0.25 - t) / 0.5));
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const breath = (el, t, x, y, k, big = 1) => { const b = Math.sin(t * 1.9 + k) * big; setT(el.querySelector('.w-up'), 'translate(' + x + ' ' + n1(y - 0.6 * b) + ') translate(0 -140) scale(' + (1 + 0.007 * b).toFixed(4) + ' ' + (1 + 0.006 * b).toFixed(4) + ') translate(0 140)'); return b; };

function drawAchilles(t, el) {
  const b = breath(el, t, -8, 50, 0, 1 + seg(t, T.off, T.off + 1));
  const back = eio(seg(t, T.friend - 0.35, T.friend + 0.05)) * (1 - eio(seg(t, T.goes + 0.3, T.goes + 0.8)));
  nod(el, keys(t, [0, 13], [T.sees + 0.95, -3, 0.7], [T.quarrel + 1, 2], [T.friend + 0.1, 5, 0.4], [T.face, 20, 1.6], [T.hands, 24, 1.2], [T.alone + 1.5, 8, 1.3]) + 0.5 * b, turned(back));
  // the near hand: up to call them; open towards them, "none of this is your doing"; back to its knee, and shut while she goes past
  const KNEE = [65, -111], CALL = [70, -178], GIVE = [78, -150], beck = Math.sin((t - T.come) * 7) * seg(t, T.come, T.come + 0.2) * (1 - seg(t, T.come + 1.3, T.come + 1.7));
  const p = eio(seg(t, T.come - 0.15, T.come + 0.35)), q = eio(seg(t, T.innocent - 0.1, T.innocent + 0.7)), r = eio(seg(t, T.friend - 0.2, T.friend + 0.7));
  let H = mix(mix(mix(KNEE, CALL, p), GIVE, q), KNEE, r); H = [H[0], H[1] - 3 * beck];
  const shut = eio(seg(t, T.hands + 0.25, T.hands + 0.95)) * (1 - 0.95 * eio(seg(t, T.alone + 0.5, T.alone + 1.5)));
  const a = CAST.reach(el, 'na', H), up = Math.max(p * (1 - r), 0);      // (the other hand never leaves his thigh)
  holds(el, 'nh', [H[0] + 6 * Math.cos(a / 57.3), H[1] + 6 * Math.sin(a / 57.3)], lerp(38, -14 + 16 * beck + 10 * q, up) + 5 * shut, shut);
}
function drawHerald(t, F, el, i) {
  const u = herald(t, i), away = t >= T.off, d = away ? u : SET - u, was = herald(t - 0.05, i), v = Math.abs(u - was) / 0.05, go = clamp(v / 60);
  const z = F.sy;
  F.u = u; F.sx = away ? z : -z;
  F.y = 704 + gait(el, away ? u - herU(T.off) : d + GAP * i, z);
  const bow = keys(t, [T.bow, 0], [T.bow + 0.55 + 0.12 * i, 15, 0.55], [T.set, 0, 0.5]), about = T.set - 0.02 + 0.14 * i;
  if (t < about) F.sx = z;                                             // to the king first; and then they have to turn round, one after the other
  if (Math.abs(t - about) < 0.12) F.sx = z * CAST.round((about - t) / 0.12);
  const low = keys(t, [T.near, 4], [T.near + 2, 11, 1.5], [T.shame + 0.4, 24, 0.9], [T.innocent + 0.7 + 0.2 * i, 0, 0.8], [T.off, 9, 1.0], [T.her + 1.5, 15, 1.5]);
  // on the way one looks at the other; at the gate the other one looks at him; and neither says it
  const [a0, a1] = i ? [T.dumb + 0.35, T.dumb + 1.35] : [T.unwilling + 0.25, T.unwilling + 1.35], look = eio(seg(t, a0, a0 + 0.3)) * (1 - eio(seg(t, a1, a1 + 0.3)));
  F.r = (F.sx > 0 ? 1 : -1) * (bow + 1.5 * go + 0.08 * low) + 0.35 * Math.sin(t * 1.3 + i * 2);
  nod(el, low * (1 - 0.7 * look) + bow * 0.6 + 1.4 * go * Math.sin(d / STEP * Math.PI), turned(look));
  breath(el, t, 0, 0, i * 2);
  // the staff goes ahead, stands while he passes it, and goes ahead again
  const { x, at: [hx, h0] } = HELD[i], ph = (((away ? u : d) / STEP / 2 + 0.25 * i) % 1 + 1) % 1, sw = seg(ph, 0.5, 1), way = STEP / z, far = hx + 0.38 * way;       // (it stands for one step, and is carried for one)
  const fw = ph < 0.5 ? far - way * 2 * ph : lerp(far - way, far, eio(sw)), fx = lerp(hx + 4, fw, go), fy = -9 * go * Math.sin(Math.PI * sw), hy = h0 + fy * 0.6;
  setT(el.querySelector('.kst'), 'translate(' + n1(fx) + ' ' + n1(fy) + ') rotate(' + n1(Math.atan2(hx - fx, -hy + fy) * 57.3) + ') translate(' + -x + ' 0)');
  CAST.reach(el, 'na', [hx - 4, hy]);
}
function drawPatroclus(t, F, el, G, grip) {
  const u = patU(t), out = t > T.dark + 0.8, d = out ? u - DOOR + STEP : PAT - u, up = eio(seg(t, T.rise, T.goes - 0.05)), kn = 1 - up;
  F.u = u; F.sx = !out && t > T.goes - 0.12 ? -F.sy : F.sy;
  const bob = gait(el, d, F.sy);
  F.y = 704 + bob * up;
  el.querySelector('.w-legs').style.opacity = kn < 0.3 ? 1 : 0; el.querySelector('.w-kneel').style.opacity = kn < 0.3 ? 0 : 1;
  setT(el.querySelector('.w-up'), 'translate(0 ' + n1(44 * kn - 0.6 * Math.sin(t * 1.8 + 1)) + ') rotate(' + n1(-5 * kn) + ' 0 -120)');
  nod(el, keys(t, [0, 9], [T.sees + 0.6, 2], [T.friend + 0.5, -4, 0.4], [T.goes + 0.4, 10], [T.let + 0.9, 17, 0.8]), turned(eio(seg(t, T.wrist - 0.4, T.wrist)) * (1 - eio(seg(t, T.let + 0.5, T.let + 0.9)))), t > T.wrist - 0.2);        // (and from then on he hangs his head, which would show it as well)
  const hold = out ? 1 - eio(seg(t, T.let + 0.1, T.let + 0.7)) : 0, H = mix(out ? [-30, -144] : [lerp(16, 36, kn), lerp(-146, -140, kn)], [((herU(t) - u) + 37 * S) / F.sy, -153 * S / F.sy], hold);
  const a = CAST.reach(el, 'na', H, out ? { a: [-22, -206], l: [36, 36], side: -1 } : {});                                  // (he leads her with the arm that is behind him)
  F.op = !out ? 1 - seg(t, T.dark + 0.1, T.dark + 0.55) : seg(u - DOOR, 4, 42);                       // (he is whole before he is out of the black)
  // his hand on her wrist is painted over her, until it is back at his side
  Object.assign(G, { u: F.u, y: F.y, sx: F.sx, sy: F.sy, r: F.r, op: hold > 0 ? F.op : 0 }); holds(grip, 'gh', H, a, clamp((hold - 0.8) * 5));
  el.querySelector('.hand').style.opacity = hold > 0 ? 0 : 1;
}
function drawBriseis(t, F, el) {
  const u = herU(t), away = t >= T.off, d = away ? u : u - DOOR, v = (u - herU(t - 0.05)) / 0.05, go = clamp((t > T.off ? SPEED : v) / 70), k = d / 62 * Math.PI, g = Math.sin(k);
  F.u = u; F.op = t > T.face - 0.05 ? 1 : 0;
  F.y = 704 - 3 * go * Math.abs(Math.cos(k)); F.r = -1.5 * go;                                                            // she leans back a little: she is being led
  const f = (c, s, l) => setT(el.querySelector(c), 'translate(' + n1(lerp(s > 0 ? 18 : 2, 8 + 25 * s * g, go)) + ' ' + n1(-6 * go * Math.max(0, l)) + ')');
  f('.f1', 1, Math.cos(k)); f('.f2', -1, -Math.cos(k));
  setT(el.querySelector('.dress'), 'skewX(' + n1(-2.4 * go * g) + ')'); setT(el.querySelector('.mantle'), 'translate(0 -186) skewX(' + n1(2.2 * go + 1.6 * go * Math.sin(k - 0.8) + 0.4 * Math.sin(t * 1.4)) + ') translate(0 186)');
  // out of the black of the door: her face first
  const face = eo(seg(t, T.face, T.face + 0.75)), rest = eio(seg(t, T.face + 0.4, T.lead + 0.05));
  el.querySelector('.hd').style.opacity = face.toFixed(3);
  ['.low1', '.arms1', '.arms2', '.mantle', '.dress'].forEach((c) => { el.querySelector(c).style.opacity = rest.toFixed(3); });
  el.querySelectorAll('.body > path').forEach((e) => { e.style.opacity = rest.toFixed(3); });                             // (the neck comes with the dress, or it looks cut off)
  const look = eio(seg(t, T.look, T.look + 0.5)) * (1 - eio(seg(t, T.alone - 0.75, T.alone - 0.25)));
  const low = keys(t, [0, -2], [T.lead + 0.5, 12, 0.9], [T.whole, 16, 1], [T.her + 2.0, 20, 1.5], [T.look + 0.3, 2, 0.5], [T.alone, 14, 0.6]), sx = CAST.round(turned(look));
  setT(el.querySelector('.hd'), 'rotate(' + n1((low + 0.8 * go * Math.sin(2 * k)) * (sx < 0 ? -1 : 1)) + ' 2 -204) translate(3 0) scale(' + sx.toFixed(3) + ' 1) translate(-3 0)');
  const blink = t > T.lead && !(t > T.look && t < T.alone - 0.5);
  el.querySelector('.open').style.opacity = blink ? 0 : 1; el.querySelector('.low').style.opacity = blink ? 1 : 0;
  // the arm he led her by stays in the air for a moment, and then goes to her mantle
  const fall = eio(seg(t, T.let + 0.55, T.off)), H = mix([41, -152 + 2 * eo(seg(t, T.let + 0.1, T.let + 0.4))], [14, -142], fall), a = CAST.reach(el, 'far', H, { a: [9, -178] });
  setT(el.querySelector('.fp'), 'translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + n1(lerp(a * 0.2 + 12, 70, fall)) + ')');
  const N = [17 + 0.6 * Math.sin(t * 1.4), -163 - 5 * eio(seg(t, T.her, T.her + 1.5))], b = CAST.reach(el, 'near', N, { a: [-13, -176] });
  setT(el.querySelector('.np'), 'translate(' + n1(N[0]) + ' ' + n1(N[1]) + ') rotate(' + n1(b - 14) + ') scale(.8 1)');
  return { u };
}
function drawKing(t, el, F) {                                          // he strikes the ground with his staff, as in scene 7, and they go; later he just sits there
  const up = eio(seg(t, T.arm - 0.1, T.arm + 0.45)) * (1 - seg(t, T.arm + 0.55, T.arm + 0.67) ** 2);
  setT(el.querySelector('.kst'), 'translate(20 ' + n1(-11 * up) + ')');
  CAST.reach(el, 'na', [100, -162 - 11 * up]);
  nod(el, keys(t, [0, 0], [T.arm + 0.67, 7, 0.15], [T.set, 0, 0.8]));
  F.r = 0.3 * Math.sin(t * 1.1);
}

function anim(t, F, w) {
  const E = w.el;
  E.sea.firstChild.setAttribute('d', V.sea(-26 * t, 684, w.rot, 560, 1430));
  drawKing(t, E.king, F.king); drawAchilles(t, E.ach); drawHerald(t, F.ha, E.ha, 0); drawHerald(t, F.hb, E.hb, 1); drawPatroclus(t, F.pat, E.pat, F.grip, E.grip);
  const her = drawBriseis(t, F.bri, E.bri);
  // inside the door they have no edge: black on black
  E.bri.setAttribute('filter', t < T.lead + 0.35 ? '' : 'url(#s9-halo)'); if (t < T.lead + 0.35) E.bri.removeAttribute('filter');
  if (t > T.dark + 0.05 && t < T.lead + 0.35) E.pat.removeAttribute('filter'); else E.pat.setAttribute('filter', 'url(#s9-halo)');
  const inShot = (...s) => s.some(([a, b]) => t >= a && t < b);         // a name that the edge of the picture would cut is left out of that shot
  F.ia.op = inShot([T.yard, T.shame], [T.sees, T.sender], [T.friend, T.goes], [T.alone, T.sea]) ? 1 : 0;
  F.ip.op = inShot([T.yard, T.shame], [T.friend, T.goes]) ? 1 : 0;
  F.ik.op = inShot([0, T.near], [T.sender, T.innocent], [T.edge, T.alone]) ? 1 : 0;
  F.ib.u = her.u - 4; F.ib.op = inShot([T.off, T.hands], [T.her, T.edge]) ? seg(t, T.off + 0.1, T.off + 0.6) : 0;
  name(E.ia, speaks(t, 3)); [E.ip, E.ik].forEach((e) => name(e, 0));
}

// ---------------------------------------------------------------- the painted shore, in the lines of the first picture of scene 10 (1920 x 1080)
const at = (d) => d.replace(/(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/g, (_, x, y) => n1(1000 + x / 3) + ' ' + n1(540 + y / 3));       // (traced from a piece of it, six times as large)
const wave = (y, a, len, ph) => { let d = ''; for (let x = -40; x <= 1960; x += 10) d += (d ? ' L' : 'M') + x + ' ' + n1(y - a * Math.abs(Math.sin(Math.PI * (x - ph) / len)) ** 0.7); return d; };
const shore = () => {
  let ships = '', smoke = '';
  for (let i = 0; i < 11; i++) { const x = 96 + i * 50; ships += fill('M' + x + ' 512 Q' + (x + 8) + ' 525 ' + (x + 22) + ' 525 L' + (x + 46) + ' 525 Q' + (x + 58) + ' 518 ' + (x + 61) + ' 503 L' + (x + 57) + ' 504 Q' + (x + 50) + ' 515 ' + (x + 40) + ' 515 L' + (x + 16) + ' 515 Q' + (x + 6) + ' 514 ' + x + ' 512 Z'); if (i % 3 === 1) ships += line('M' + (x + 32) + ' 515 V464 M' + (x + 32) + ' 466 L' + (x + 2) + ' 513 M' + (x + 32) + ' 466 L' + (x + 60) + ' 505', 2.4); }
  return '<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:100%;height:100%"><defs>' + V.grain('s9t') + V.shade('s9t') + '</defs><rect width="1920" height="1080" style="fill:var(--accent)"/>' +
    '<path d="M0 512 L60 496 L130 500 L210 512 L640 524 L640 530 L0 530 Z M1330 530 L1410 500 L1500 490 L1530 470 L1570 474 L1640 500 L1730 506 L1810 496 L1920 500 L1920 530 Z" fill="' + WASH + '"/>' + smoke + ships + line('M0 530 H1920', 3.4) +
    [0, 1, 2, 3, 4].map((i) => '<path class="wv glaze-line" style="stroke-linejoin:round" stroke-width="' + [2.6, 7, 4, 3.4, 3.4][i] + '"/>').join('') + line('M0 764 C400 758 900 768 1400 762 C1600 760 1800 764 1920 762', 4.5) + line('M0 868 C300 858 520 872 900 866', 2.4) +
    '<g class="him" style="stroke-linejoin:round">' + fill(at('M475,610 C500,600 560,612 620,650 C690,690 740,700 766,712 L766,800 C660,812 400,820 262,800 C236,790 244,756 276,742 C310,722 350,690 384,706 C410,716 432,716 436,700 C428,668 440,650 474,652 Z'), 'red', 'stroke:#17110E;stroke-width:2') +
    line(at('M490,640 C520,690 480,750 440,790 M560,650 C590,700 580,760 560,800 M650,690 C672,730 676,770 668,800 M370,720 C370,750 340,780 316,796'), 1.6, 'clay-line') +
    fill(at('M530,300 C490,312 472,340 482,366 C492,384 512,392 524,386 L540,340 Z')) + fill(at('M876,692 C900,712 922,706 926,716 C924,730 890,740 852,752 Z')) + fill(at('M816,410 C840,400 868,420 876,446 C874,474 862,488 850,492 C846,474 836,470 826,480 C812,470 810,440 816,410 Z')) +
    fill(at('M520,380 C516,460 526,540 536,600 C534,630 600,640 690,684 C740,712 766,740 768,796 L846,790 C856,752 868,716 884,644 C912,600 928,578 936,582 C966,618 990,680 994,750 C1030,760 1090,762 1112,744 C1100,728 1060,722 1048,704 C1036,640 1016,560 1000,506 C1004,470 1000,440 972,434 C930,436 880,470 846,512 L812,540 C806,500 808,450 820,412 L862,404 C910,418 960,430 978,432 L992,440 C1000,470 1004,490 1008,506 C1026,494 1036,470 1032,444 C1028,410 1020,384 1000,376 C960,372 910,356 886,340 C866,316 836,302 796,300 L770,290 L600,300 Z')) +
    line(at('M536,598 C620,606 720,606 800,600 M560,420 C556,480 560,540 566,594 M740,330 C752,420 748,520 744,600 M640,520 C646,550 646,580 642,600 M790,306 C800,340 806,380 812,410 M600,610 C640,640 690,660 730,690 M800,606 C790,660 800,730 806,784 M860,560 C850,620 836,700 836,770 M1000,506 C990,540 960,570 936,582 M892,350 C884,366 876,384 872,402'), 1.7, 'clay-line') +
    fill(at('M724,122 C770,124 796,160 800,214 C802,250 798,276 786,290 C764,296 752,330 738,372 C724,420 690,500 640,516 C590,520 550,500 540,470 C520,420 520,330 536,296 C570,274 610,236 632,196 C650,150 684,122 724,122 Z'), 'lock', 'fill:#F2D384;stroke:#17110E;stroke-width:2.2') +
    line(at('M700,136 C650,220 580,300 566,470 M724,130 C690,230 620,330 608,500 M748,136 C740,230 680,340 652,500 M772,154 C776,230 730,310 700,430'), 1.5) + line(at('M656,190 C690,160 750,160 796,196'), 4.2, 'red-line') + '</g>' +
    '<rect width="1920" height="1080" fill="url(#s9t-grain)"/><rect width="1920" height="1080" fill="url(#s9t-shade)" opacity=".7"/></svg><img src="' + window.SHORE + '" style="position:absolute;inset:0;width:100%;height:100%;opacity:0">';
};

// ---------------------------------------------------------------- the shots: [from, to, what the vase turns to, [scale, u from there, y] at the start, at the end]
const middle = (t) => herald(t, 0) + GAP / 2, YARD = 20;
const SHOTS = [
  [0, T.set + 0.4, () => 1630, [2.0, 0, 535], [2.08, -6, 530]],
  [T.set + 0.4, T.near, (t) => lerp(1630, middle(t) - 30, eio(seg(t, T.set + 0.4, T.set + 1.7))), [2.08, -6, 530], [1.95, 0, 535]],
  [T.near, T.unwilling, middle, [2.7, 0, 520], [2.8, -4, 516]],
  [T.unwilling, T.yard, middle, [3.9, 2, 446], [4.1, 0, 444]],
  [T.yard, T.shame, () => YARD, [1.72, 0, 540], [1.78, 0, 540]],
  [T.shame, T.sees, () => 340, [3.9, -4, 448], [4.15, -4, 448]],
  [T.sees, T.dumb, () => -130, [3.3, 0, 500], [3.45, 4, 496]],
  [T.dumb, T.come, () => YARD + 40, [2.15, 10, 536], [2.22, 10, 534]],
  [T.come, T.quarrel, () => YARD, [2.3, 20, 532], [2.4, 0, 528]],
  [T.quarrel, T.sender, () => -110, [3.5, 0, 500], [3.6, 0, 498]],
  [T.sender, T.innocent, () => KING, [2.7, 0, 515], [2.8, 0, 512]],
  [T.innocent, T.friend, () => 60, [2.7, 36, 505], [2.85, 36, 500]],
  [T.friend, T.goes, () => -220, [3.4, 6, 494], [3.5, 0, 480]],
  [T.goes, T.face - 0.1, () => -500, [2.0, 40, 535], [2.15, -50, 532]],
  [T.face - 0.1, T.lead + 0.15, () => DOOR, [3.7, 6, 482], [4.0, 6, 478]],
  [T.lead + 0.15, T.wrist, () => -480, [2.35, -40, 525], [2.45, 0, 522]],
  [T.wrist, T.off, () => -420, [3.6, 0, 496], [3.8, -4, 498]],
  [T.off, T.hands, (t) => herU(t), [2.05, -110, 535], [2.05, -40, 535]],
  [T.hands, T.whole, () => ACH, [5.0, 62, 572], [5.3, 64, 572]],
  [T.whole, T.her, (t) => herU(t), [1.16, 0, 560], [1.02, 0, 560]],
  [T.her, T.edge, (t) => herU(t), [3.3, 4, 478], [3.9, -2, 466]],
  [T.edge, T.alone, (t) => herU(t), [1.02, 0, 560], [1.05, 0, 560]],
  [T.alone, 1e9, () => -90, [2.2, 0, 535], [2.32, 0, 535]],
];

kit.scene('s9', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's9', PANEL);
    w.label.parentElement.remove(); w.ornU = [-1010, 2130];
    w.figs.forEach((f) => { if (HALOED.test(f.k)) w.el[f.k].setAttribute('filter', 'url(#s9-halo)'); });
    WASHED.forEach((k) => { w.el[k].style.setProperty('--ground', WASH); w.el[k].style.setProperty('--main', '#B9782F'); w.el[k].style.setProperty('--second', '#EBC27A'); });
    w.el.sea.firstChild.style.stroke = WASH;
    this.sea = kit.h('<div style="position:absolute;inset:0;opacity:0">' + shore() + '</div>');
    kit.stage.append(this.sea);
  },
  render(t) {
    const w = this.w, F = {}, [a, b, R, A, Z] = SHOTS.find(([, e]) => t < e), rot = w.rot = R(t);
    w.figs.forEach((f) => { const s = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -s : s, sy: s, op: 1, r: 0 }; });
    anim(t, F, w);
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1375 ? 0 : g.op, g.r); });
    w.orn.forEach((el, i) => V.place(el, w.ornU[i] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[i] - rot) > 1370 ? 0 : 1));
    V.turn(w, rot);
    const p = seg(t, a, Math.min(b, T.sea)), [s, u, y] = mix(A, Z, p * p * (3 - 2 * p)), st = w.band.style;
    st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * (V.CX + V.R * Math.sin(u / V.R))).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
    // the painted sea, and then the sea
    this.sea.style.opacity = t >= T.sea ? 1 : 0;
    if (t >= T.sea) {
      [[566, 5, 90, 14], [628, 26, 330, 22], [668, 9, 120, -18], [702, 7, 96, 12], [736, 5, 80, -9]].forEach(([y0, h, len, v], i) => this.sea.querySelectorAll('.wv')[i].setAttribute('d', wave(y0, h, len, v * (t - T.sea) + i * 41)));
      this.sea.querySelector('img').style.opacity = eio(seg(t, T.wet, END - 0.35)).toFixed(3);
    }
  },
});
