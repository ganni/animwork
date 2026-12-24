// The people of the film on the vase. How each of them looks is drawn in people_fine.js, or still in people.js (load people.js first, after
// the kit's shared.js and books.js, then people_fine.js); here is what the scenes need besides: how to move them, and two men the kit has.
//
// CAST.name(o) gives the drawing (o: see people.js; those who have legs can kneel). To move them:
//   CAST.nod(el, a, side)     the head: a degrees down, side 1 as drawn, -1 looking behind him, between them turning
//   CAST.look(el, p)          the same in one step: p 0 forward, 1 behind him
//   CAST.reach(el, c, b, o)   the arm of class c (na, fa) so that its hand is at b; gives the way the forearm points
//   CAST.lay(el, c, a, e, h, turn)   the same arm through three points: shoulder, elbow, hand
//   CAST.shut(el, p)          the eye of a soldier shut (p 1) or open (0); CAST.fallen(i) is one who lies dead on the ground
//   CAST.gait(el, d, step)    the legs of one who has walked d: the foot on the ground stays where it is; gives how far he sinks
//   CAST.size(name)           how large he is beside the kit's figures, for a scene that asked for him plain
//   CAST.swordsman(near)      Achilles (plain) with his hand on his sword; CAST.draw(el, d) draws it, d from 0 to 74; his other arm: near
//   CAST.hands(c, a, e, b, w, ['open', 'fist'])   one arm with several hands; CAST.use(el, c, 'open', b, o) shows one of them and is a reach
//   CAST.speaker(add)         the king with his staff in the other hand (.back, bk) and this one free (na: open, fist, point)
//   CAST.soldier(i)           one of the army, sitting ({ stand: true }: standing; bare: true: without his arms), each i another man; CAST.tall(i) is his size
//   CAST.grounds(band, id,[[u, u, 'troy']])   gives that part of the vase the ground of another place; CAST.border() is drawn where they meet
//   ...CAST.troy(k, u0, u1, { h, tower: [from, to, h], z })   the wall of Troy, as figures; CAST.gate({ w, h, z, shut }) its gate, to stand before the tower
//   CAST.wrath(el)           puts the red round the eyes of Agamemnon (from scene 6 on), and gives it
//   CAST.kneel(el, p, lean)   Thetis goes down on her knees; gives .at(x, y) for her arms. CAST.mane(el, a) lets the hair of Zeus fall when he nods a degrees
//   CAST.sitter(name)         a god sitting on a stool: hera athena apollo poseidon aphrodite, without arms. CAST.head(name) only the head; CAST.jug .cup .bolt .palmette .stool
// V.stride and kneelTo of the kit work on them too, and the feet stay flat.
window.CAST = (() => {
  const V = window.VASE, P = window.PEOPLE;
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), RAD = Math.PI / 180, n2 = (x) => x.toFixed(2);
  const setT = (el, s) => el && el.setAttribute('transform', s);

  // ---------------------------------------------------------------- the army: no two beside each other alike
  // They are drawn in people_fine.js: soldier(i) sits in the ring, soldier(i, { stand: true }) stands with his spear.
  const tall = (i) => 0.98 * [1, 1.04, 0.97, 1.02, 0.99, 0.95, 0.93, 1.03][i % 8];         // (and not all of one size)

  // ---------------------------------------------------------------- the grounds: another place has another clay
  // The camp is the vase's own orange (base.css). Troy: the pale clay and purple of Corinth. Olympus: the white ground of the vases for the dead.
  // halo: 1 draws a dark line round what is only white (people.js); lit: the light round the name of who speaks.
  const GROUNDS = {
    troy: '--accent:#E4D0A2;--main:#7D2638;--second:#FFFAF0;--lit:#FFFAF0',
    night: '--accent:#17110E;--ground:#E3A73A;--main:#B23C29',            // (that a god brings: clay figures on black, as in scene 5)
    olympus: '--accent:#EFE7D3;--main:#A8412A;--second:#FFFFFF;--lit:#F3B93A;--halo:1',
  };
  // The border between two places, as round the pictures of an amphora: a figure of the frieze, at y 704 and size 1
  const border = () => {
    let s = '<path class="clay" d="M-19 -402 H19 V0 H-19 Z"/><path class="glaze-line" stroke-width="4" d="M-19 -402 V0 M19 -402 V0"/><path class="glaze-line" stroke-width="1.6" d="M-13 -402 V0 M13 -402 V0"/>';
    for (let i = 0; i < 13; i++) s += '<path class="' + (i % 2 ? 'red' : 'glaze') + '" d="M0 ' + (-29 - i * 30) + ' L9 ' + (-15 - i * 30) + ' L0 ' + (-1 - i * 30) + ' L-9 ' + (-15 - i * 30) + ' Z"/>';
    return s;
  };
  // ---------------------------------------------------------------- the wall of Troy (from 2026-12-24 on; before it was the kit's V.troy, with a round arch and square battlements, which looked like a toy castle)
  // As it was dug up (Troy VI): flat close stones, a wall that leans back, sharp upright edges every few paces; over the stones clay brick with the ends of its beams, and on top round humps, as on the clay models of the
  // Hittite walls (Troy's own top is lost). Patroclus climbs it three times (16.702): a wall that leans can be climbed.
  // Gives figures k..., each a narrow piece, so that the wall curves with the vase: spread them into figs. u0, u1: from where to where, h: how high. tower: [from, to, how high]; z: how large its stones and humps are
  const troy = (k, u0, u1, { h = 160, tower, z = 1, seed = 11 } = {}) => {
    let sd = seed; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, STEP = 40, LEAN = 0.11, line = (d, w) => '<path class="glaze-line" stroke-width="' + w + '" d="' + d + '"/>';
    const layers = [], layer = () => { const L = Array.from({ length: Math.ceil((u1 - u0) / STEP) }, (_, i) => ({ u: u0 + STEP * (i + 0.5), s: '' })); layers.push(L); return (x, f) => { const g = L[clamp(Math.floor((x - u0) / STEP), 0, L.length - 1)]; g.s += f((q) => n2(q - g.u)); }; };
    const along = (a, b, f) => { for (let x = a; x < b - 0.4;) { const e = Math.min(b, u0 + STEP * (Math.floor((x - u0) / STEP + 1e-6) + 1)); if (e - x > 0.4) f(x, e); x = e; } };        // (cut where the pieces are cut)
    const part = (a, b, la, lb, H, brick, notches) => {                // one stretch between two edges; la, lb: which way they lean
      const A = (y) => a + la * LEAN * y, B = (y) => b - lb * LEAN * y, stone = H - brick, n = Math.max(3, Math.round(stone / (23 * z))), back = layer(), front = layer(), beam = 13 * z, l = A(stone), r = B(stone);      // (the clay brick stands upright on the leaning stones)
      const m = Math.round((r - l) / (37 * z)), w = (r - l) / m; for (let i = 0; i < m; i++) { const x = l + i * w; back(x + w / 2, (X) => '<path style="fill:var(--accent);stroke:var(--ground);stroke-width:2.3" d="M' + X(x + 1.4) + ' ' + (2 - H) + ' V' + -H + ' C' + X(x + 0.11 * w) + ' ' + -(H + 24 * z) + ' ' + X(x + 0.89 * w) + ' ' + -(H + 24 * z) + ' ' + X(x + w - 1.4) + ' ' + -H + ' V' + (2 - H) + '"/>'); }
      along(l, r, (x, e) => back((x + e) / 2, (X) => '<path style="fill:var(--accent)" d="M' + X(x) + ' ' + -stone + ' V' + -H + ' H' + X(e + 1) + ' V' + -stone + ' Z"/>'));
      const high = Array.from({ length: n }, (_, i) => 31 - 14 * i / (n - 1)), all = high.reduce((x, y) => x + y, 0); let y = 0;        // (the largest stones lie at the bottom)
      for (const q of high) {
        const t = y + q * stone / all; let x0 = A(y), x1 = A(t);
        while (x0 < B(y) - 1) {
          let e0 = x0 + 47 * z * (0.7 + 0.8 * rnd()), e1 = e0 + (rnd() - 0.5) * 4; if (B(y) - e0 < 26 * z) { e0 = B(y); e1 = B(t); }
          const [p, q0, s0, s1] = [x0, x1, e0, e1]; front((p + s0) / 2, (X) => '<path class="stone" style="stroke-width:1.8" d="M' + X(p) + ' ' + n2(-y) + ' L' + X(q0) + ' ' + n2(-t) + ' L' + X(s1) + ' ' + n2(-t) + ' L' + X(s0) + ' ' + n2(-y) + ' Z"/>'); x0 = e0; x1 = e1;
        }
        y = t;
      }
      const over = layer(); notches.forEach((x) => over(x, (X) => '<path d="M' + X(x) + ' 0 V' + -stone + ' h' + 5 * z + ' V0 Z" style="fill:color-mix(in srgb, var(--accent) 58%, var(--ground))"/>' + line('M' + X(x) + ' 0 V' + -stone, 2.8)));
      along(l, r, (x, e) => over((x + e) / 2, (X) => line([stone, stone + beam, H].map((v) => 'M' + X(x) + ' ' + n2(-v) + ' H' + X(e)).join(' '), 2.2)));
      const ends = Math.round((r - l) / (16 * z)); for (let i = 0; i < ends; i++) { const x = l + (i + 0.5) * (r - l) / ends; over(x, (X) => '<circle class="glaze" cx="' + X(x) + '" cy="' + n2(-stone - beam / 2) + '" r="' + n2(3.4 * z) + '"/>'); }
      [[a, A, la], [b, B, lb]].forEach(([, E, on], i) => on && over(E(0) + (i ? -1 : 1), (X) => line('M' + X(E(0)) + ' 0 L' + X(E(stone)) + ' ' + -stone + ' V' + -H, 2.6)));
    };
    const NOTCH = 104 * z, cuts = (from, to) => { const d = to > from ? 1 : -1, L = []; for (let x = from + d * NOTCH * 0.95; d * (to - x) > NOTCH * 0.45; x += d * NOTCH) L.push(x); return L; };
    if (tower) { const [ta, tb, th] = tower, hid = LEAN * h + 6; part(u0, ta + hid, 1, 0, h, 48 * z, cuts(u0, ta)); part(tb - hid, u1, 0, 1, h, 48 * z, cuts(u1, tb)); part(ta, tb, 1, 1, th, tower[3] ?? 60 * z, []); } else part(u0, u1, 1, 1, h, Math.min(48 * z, 0.4 * h), cuts(u0, u1));
    return layers.flatMap((L, j) => L.flatMap((g, i) => (g.s ? [{ k: k + j + '-' + i, u: g.u, s: 1, svg: g.s }] : [])));
  };
  // Its gate, to stand before the tower: two upright slabs, one great stone across, a doorway narrower at the top. w, h: half its width at the ground and its height; t: half its width above. shut: a bar over the two leaves;
  // else they open: scale .lf-a round x -w and .lf-b round x w, or open: how wide each leaf still is (1 shut, 0.2 open)
  const gate = ({ w = 62, h = 176, t = w * 0.89, z = 1, lintel = 35 * z, shut = true, open = 1 } = {}) => {
    const slab = (d) => '<path class="stone" style="stroke-width:2.8" d="' + d + '"/>', line = (d, q) => '<path class="glaze-line" stroke-width="' + q + '" d="' + d + '"/>', j = 30 * z, out = w + j + 16 * z;
    const leaf = (m) => '<g class="' + (m < 0 ? 'lf-a' : 'lf-b') + '" transform="translate(' + m * w + ' 0) scale(' + open + ' 1) translate(' + -m * w + ' 0)"><path class="red" style="stroke:var(--ground);stroke-width:3" d="M' + m * w + ' 0 V' + -h + ' H0 V0 Z"/>' + line([0.36, 0.7].map((p) => 'M' + n2(m * p * w) + ' 0 V' + -h).join(' '), 1.3) +
      [0.16, 0.84].map((p) => line('M0 ' + n2(-p * h) + ' H' + m * w, 8 * z) + [0.12, 0.36, 0.6, 0.84].map((q) => '<circle cx="' + n2(m * q * w) + '" cy="' + n2(-p * h) + '" r="' + n2(2.3 * z) + '" style="fill:var(--second)"/>').join('')).join('') + '</g>';
    return '<path class="gateway" d="M' + -w + ' 0 V' + -h + ' H' + w + ' V0 Z"/>' + leaf(-1) + leaf(1) + [-1, 1].map((m) => slab('M' + m * (w + j) + ' 0 L' + m * (w + j - 8 * z) + ' ' + -h + ' H' + m * t + ' L' + m * w + ' 0 Z')).join('') +
      slab('M' + -out + ' ' + -h + ' L' + (4 * z - out) + ' ' + -(h + lintel) + ' C' + n2(-0.45 * out) + ' ' + n2(-h - 1.2 * lintel) + ' ' + n2(0.45 * out) + ' ' + n2(-h - 1.2 * lintel) + ' ' + (out - 4 * z) + ' ' + -(h + lintel) + ' L' + out + ' ' + -h + ' Z') +
      (shut ? '<path class="glaze" d="M' + (-w - 8 * z) + ' ' + n2(-0.42 * h) + ' H' + (w + 8 * z) + ' v' + -13 * z + ' H' + (-w - 8 * z) + ' Z"/>' : '');
  };
  // band: w.band of V.bookWorld; list: [from u, to u, name of the ground]. The whole vase is drawn once more in the other colours and cut
  // to that part of its surface. Gives what has to be called with every turn.
  const grounds = (band, id, list) => {
    const NS = 'http://www.w3.org/2000/svg', svg = band.querySelector('svg'), make = (tag, at, into) => { const e = document.createElementNS(NS, tag); Object.entries(at).forEach(([k, v]) => e.setAttribute(k, v)); into.append(e); return e; };
    const live = make('g', { id: id + '-live' }, svg);
    [...svg.children].forEach((e) => { if (e !== live && e.tagName !== 'defs') live.append(e); });
    const parts = list.map(([a, b, name], i) => {
      const box = make('rect', { y: -2000, height: 5000 }, make('clipPath', { id: id + '-pl' + i }, svg)), g = make('g', { 'clip-path': 'url(#' + id + '-pl' + i + ')', style: GROUNDS[name] }, svg);
      make('use', { href: '#' + id + '-live' }, g);
      return { a, b, box, g };
    });
    const over = make('g', { 'clip-path': 'url(#' + id + '-amc)' }, svg), seams = [...new Set(list.flatMap(([a, b]) => [a, b]))].map((u) => ({ u, e: make('path', { class: 'glaze-line', 'stroke-width': 4 }, over) }));        // where two clays meet, above and below the pictures
    const x = (u) => (Math.abs(u) >= V.R * Math.PI / 2 ? Math.sign(u) * 4000 : V.R * Math.sin(u / V.R)) + V.CX;
    return (rot, now) => {                                              // (now: other edges for the same list, for a border that moves: the dawn)
      if (now) { parts.forEach((p, i) => { [p.a, p.b] = now[i]; }); [...new Set(now.flat())].forEach((u, i) => { if (seams[i]) seams[i].u = u; }); }
      parts.forEach(({ a, b, box, g }) => {
        const l = x(a - rot), r = x(b - rot);
        g.style.display = r - l < 0.1 ? 'none' : '';
        box.setAttribute('x', n2(l)); box.setAttribute('width', n2(Math.max(0, r - l)));
      });
      seams.forEach(({ u, e }) => { const q = n2(x(u - rot)); e.style.display = parts.some((p) => p.b - p.a > 0.1 && (p.a === u || p.b === u)) ? '' : 'none'; e.setAttribute('d', 'M' + q + ' -900 V256 M' + q + ' 776 V1600'); });
    };
  };

  // ---------------------------------------------------------------- how they move
  // side: 1 to -1, the cosine of how far something has turned round. These are flat pictures: thinner than this they are a blade, so the turn jumps over that part
  const round = (side) => (Math.abs(side) < 0.42 ? 0.42 * (side < 0 ? -1 : 1) : side);
  const nod = (el, a, side = 1) => {                                    // (the head is drawn a little tilted, -t in the mirror)
    const h = el.querySelector('.hd'), s = round(side), t = +(h.dataset.t ?? 0);
    const p = h.dataset.p, x = p ? p.split(' ')[0] : 4;                  // (Briseis' head is not drawn from its neck: data-p says where that is)
    setT(h, 'rotate(' + n2(s < 0 ? -a - 2 * t : a) + (p ? ' ' + p : '') + ') translate(' + x + ' 0) scale(' + s.toFixed(3) + ' 1) translate(-' + x + ' 0)');
  };
  // o: side 1 or -1, to which side the elbow goes; turn: the hand's own angle; a: another shoulder
  const reach = (el, c, b, o = {}) => {
    const g = el.querySelector('.' + c), num = (s) => s.split(' ').map(Number), a = o.a ?? num(g.dataset.a), [l1, l2] = o.l ?? num(g.dataset.l);
    const dx = b[0] - a[0], dy = b[1] - a[1], r = Math.hypot(dx, dy) || 1, d = clamp(r, Math.abs(l1 - l2) + 1, l1 + l2 - 0.4), base = Math.atan2(dy, dx);
    const q = base + Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * (o.side ?? 1), e = [a[0] + l1 * Math.cos(q), a[1] + l1 * Math.sin(q)];
    return lay(el, c, a, e, [a[0] + dx * d / r, a[1] + dy * d / r], o.turn);       // (what is too far away he does not reach)
  };
  const lay = (el, c, a, e, h, turn) => {
    const g = el.querySelector('.' + c), k = +g.dataset.k, way = Math.atan2(h[1] - e[1], h[0] - e[0]), path = 'M' + [a, e, h].map((p) => p.map(n2).join(' ')).join(' L');
    const fl = g.dataset.w ? P.flesh(a, e, h, +g.dataset.w) : null;       // (the arms of people_fine.js: an outline, and the lines in it)
    g.querySelectorAll(':scope > path').forEach((p, i) => p.setAttribute('d', fl ? fl[i] : path));
    setT(g.querySelector('.hand'), 'translate(' + n2(h[0] + 4 * Math.cos(way)) + ' ' + n2(h[1] + 4 * Math.sin(way)) + ') rotate(' + n2(turn ?? way / RAD) + ') scale(' + k + ')');
    return way / RAD;
  };
  const shut = (el, p = 1) => { el.querySelector('.shut').style.opacity = p; el.querySelector('.open').style.opacity = 1 - p; };
  // The legs of people.js: the ankles are 120.5 from the hips (the back one's a little more, which is taken off), 20.5 and 17.4 degrees out.
  const ANKLE = 120.5, legs = (el, ra, rb, ka = 0, kb = 0, ta = 0, tb = 0, fit = 1) => {
    setT(el[0], 'translate(0 ' + n2(-ka) + ') rotate(' + n2(ra) + ' 0 -128)' + (fit === 1 ? '' : ' translate(0 -128) scale(' + fit + ') translate(0 128)')); setT(el[1], 'translate(0 ' + n2(-kb) + ') rotate(' + n2(rb) + ' 0 -128)');
    setT(el[0].querySelector('.ft'), 'translate(-43 -13) rotate(' + n2(ta - ra) + ')'); setT(el[1].querySelector('.ft'), 'translate(36 -13) rotate(' + n2(tb - rb) + ')');
  };
  const gait = (el, d, step, up = 7) => {
    const k = ((d / step) % 2 + 2) % 2, s = 2 * Math.abs(1 - k) - 1, h = Math.sin(Math.PI * (k % 1)), t = Math.asin(clamp(step / 2 / ANKLE, 0, 0.6) * s) / RAD;
    legs([el.querySelector('.wl-a'), el.querySelector('.wl-b')], -20.5 + t, 17.4 - t, k < 1 ? up * h : 0, k < 1 ? 0 : up * h, k < 1 ? 16 * h : 0, k < 1 ? 0 : 16 * h, 0.981);
    return 115 - ANKLE * Math.cos(t * RAD);
  };
  const kitStride = V.stride;
  V.stride = function (l, s) {                                          // the kit's own, and for these legs the same with feet that lie flat
    if (!l?.[0]?.querySelector('.ft')) return kitStride.call(this, l, s);
    const a = 16.3 * (s - 1), b = 17.4 * (1 - s), y = (x, r) => x * Math.sin(r * RAD) + 115 * Math.cos(r * RAD);
    legs(l, a, b);
    return 115 - Math.max(y(-43, a), y(36, b));
  };

  // The red round the king's eyes ("like blazing fire", 1.104): laid under the eye. It comes when he stands up in scene 6, and stays.
  const wrath = (el) => {
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'), eye = el.querySelector('.hd .open');
    g.setAttribute('class', 'wrath'); g.setAttribute('transform', 'translate(18 -30) scale(.86) translate(-18 30)');
    g.innerHTML = '<path style="fill:var(--wrath,#D8432A)" d="M31 -30 C28 -22 14 -20 5 -25 C-1 -25 -7 -29 -13 -36 C-7 -34 -3 -34 0 -35 C-4 -40 -5 -45 -3 -51 C0 -45 4 -42 8 -41 C8 -45 10 -49 14 -52 C14 -46 17 -42 21 -40 C26 -38 30 -35 31 -30 Z"/>';
    eye.before(g);
    return g;
  };

  // Zeus nods: the locks (.lk) stay hanging while the head goes down a degrees, and slide a little further forward than that
  const mane = (el, a, sway = 0) => el.querySelectorAll('.lk').forEach((g, i) => setT(g, 'rotate(' + n2(-a * (1.12 + 0.14 * i) + sway * (1 - 0.1 * i)) + ' ' + g.dataset.r + ')'));
  // Thetis goes down on her knees, p from 0 to 1, and leans forward. at(x, y): where a point of the scene, in her own measure, is for her arms (CAST.reach)
  const kneel = (el, p, lean = 11) => {
    const d = 44 * p, r = lean * p, low = p > 0.55, h = 146 - d, c = Math.cos(-r * RAD), s = Math.sin(-r * RAD);
    el.querySelector('.low-s').style.opacity = low ? 0 : 1; el.querySelector('.low-k').style.opacity = low ? 1 : 0;
    setT(el.querySelector('.low-s'), 'scale(' + n2(1 + 0.1 * p) + ' ' + (h / 146).toFixed(3) + ')'); setT(el.querySelector('.low-k'), 'scale(1 ' + (h / 102).toFixed(3) + ')');
    setT(el.querySelector('.w-up'), 'translate(0 ' + n2(d) + ') rotate(' + n2(r) + ' 0 -146)');
    return { at: (x, y) => { const v = y - d + 146; return [x * c - v * s, x * s + v * c - 146]; }, r };
  };

  // ---------------------------------------------------------------- Achilles, and his sword with the silver nails, in its sheath behind his hip (scenes 1 and 7)
  const MOUTH = [-40, -141], DIR = [-0.285, -0.9585], ANG = -16.6, n1 = (x) => x.toFixed(1);        // the mouth of the sheath, and the way the sword comes out of it
  const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
  const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
  const hangs = ([x, y] = MOUTH, a = ANG) => {                          // the sword in its sheath, whose mouth is at x, y; a: how it hangs, in degrees
    const at = 'transform="translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(a) + ')"', sword = '<g class="sw" ' + at + '>' + fill('M-4.2 0 L4.2 0 L5 58 L0 88 L-5 58 Z', 'white', 'stroke:#17110E;stroke-width:1.5;stroke-linejoin:round') + line('M0 6 L0 74', 1.1) +
      line('M-13 0 L13 0', 6) + line('M0 0 L0 -19', 6.5) + '<circle class="glaze" cx="0" cy="-23" r="6"/><circle class="white" cx="0" cy="-23" r="2.2"/><circle class="white" cx="-9.5" cy="0" r="1.7"/><circle class="white" cx="9.5" cy="0" r="1.7"/></g>';
    const sheath = '<g ' + at + '>' + fill('M-7.5 0 L7.5 0 L6 80 Q0 90 -6 80 Z', 'red', 'stroke:#17110E;stroke-width:1.6') + fill('M-8.5 -1 H8.5 V8 H-8.5 Z', 'white', 'stroke:#17110E;stroke-width:1.4') +
      line('M-6.6 30 H6.6 M-6.3 36 H6.3', 1.6, 'white-line') + '<circle class="white" cx="0" cy="86" r="4.6" style="stroke:#17110E;stroke-width:1.4"/></g>';
    return sword + sheath;
  };
  const swordsman = (near = P.arm('na', [24, -206], [43, -178], [36, -144], 12, 'fist')) =>         // near: other drawings of the arm that is free
    P.achilles({ kneel: true, plain: true, hang: true, frown: true, no: ['na', 'fa'], add: near + hangs() + P.arm('swa', [-19, -207], [-52, -182], MOUTH, 12, 'fist') });
  // ---------------------------------------------------------------- arms with more than one hand: the class is na-open, na-fist ...; use() shows one of them and brings it to a point
  const hands = (c, a, e, b, w, list) => list.map((h) => P.arm(c + '-' + h, a, e, b, w, h)).join('');
  const use = (el, c, h, b, o) => { el.querySelectorAll('g[class^="' + c + '-"]').forEach((g) => { g.style.opacity = g.classList.contains(c + '-' + h) ? 1 : 0; }); return reach(el, c + '-' + h, b, o); };
  // the king speaking: his staff is in his other hand (.back, arm bk), and this one is free (na: open, fist, point)
  const speaker = (add = '') => '<g transform="scale(' + P.size('agamemnon') + ')"><g class="back"><g transform="translate(-84 0)">' + P.agamemnon({ plain: true }).match(/<g class="kst">.*?<\/g>/)[0] + '</g></g>' + P.arm('bk', [14, -194], [46, -158], [66, -178], 14, 'fist') + '</g>' +
    P.agamemnon({ no: ['kst', 'na'], add: add + hands('na', [34, -196], [62, -166], [98, -186], 14, ['open', 'fist', 'point']) });
  // the king getting up: his sitting and his standing drawing, each cut at the hip, so that he leans forward, pushes himself up on his staff, and his robe falls straight.
  // rise(el, p, back): p 0 he sits as P.agamemnon({ seated: true }) does, 1 he stands as P.agamemnon() does, whose place (u) he has; back: how far behind it his seat is, in his own measure
  const riser = (add = '') => {
    const half = (c, id, o) => '<g class="' + c + '"><g clip-path="url(#' + id + ')">' + P.agamemnon({ plain: true, no: ['kst', 'na'], add, ...o }) + '</g></g>', rect = (id, y, h) => '<clipPath id="' + id + '"><rect x="-240" y="' + y + '" width="480" height="' + h + '"/></clipPath>';
    return '<g transform="scale(' + P.size('agamemnon') + ')"><defs>' + rect('rise-up', -420, 316) + rect('rise-low', -168, 208) + rect('rise-lap', -119, 159) + '<clipPath id="rise-top"><path d="M-240 -420 H240 V-134 H46 A45 30 0 0 1 -44 -134 H-240 Z"/></clipPath></defs>' +
      '<g class="rs-sit">' + half('rs-top', 'rise-up', { seated: true }) + half('rs-low', 'rise-lap', { seated: true }) + '</g><g class="rs-up">' + half('rs-low', 'rise-low', {}) + half('rs-top', 'rise-top', {}) + '</g>' +
      P.agamemnon({ plain: true }).match(/<g class="kst">.*?<\/g>/)[0] + P.arm('na', [34, -194], [53, -157], [80, -176], 14, 'fist') + '</g>';
  };
  const rise = (el, p, back) => {
    const sits = p < 0.4, q = clamp((p - 0.4) / 0.6, 0, 1), up = q * q * (3 - 2 * q), lean = 22 * Math.sin(Math.PI * p ** 0.75) ** 1.3, dx = -back * (1 - up), dy = 24 * (1 - up), c = Math.cos(lean * RAD), s = Math.sin(lean * RAD), $ = (k) => el.querySelector(k);
    $('.rs-sit').style.display = sits ? '' : 'none'; $('.rs-up').style.display = sits ? 'none' : '';
    const body = $(sits ? '.rs-sit' : '.rs-up'), hip = sits ? -110 : -134;
    setT(body.querySelector('.rs-top'), 'translate(' + n2(dx) + ' ' + n2(sits ? 0 : dy) + ') rotate(' + n2(lean) + ' 0 ' + hip + ')'); nod(body, -0.55 * lean);
    setT(body.querySelector('.rs-low'), sits ? 'translate(' + n2(-back) + ' 0)' : 'matrix(1 0 ' + (-dx / 128).toFixed(4) + ' ' + ((128 - dy) / 128).toFixed(4) + ' 0 0)');
    const at = 104 - back + (back - 20) * p, x = 34, y = -194 + 134, S = [dx + x * c - y * s, dy - 134 + x * s + y * c];       // (the staff stands where it stood; and his shoulder)
    setT($('.kst'), 'translate(' + n2(at - 84) + ' 0)'); reach(el, 'na', [at - 4, -162 - 14 * p], { a: S });
  };
  // an old man in a long robe gets up on his stick (P.nestor). halves(el), once: his robe is cut at the hip, and the stick no longer moves with him.
  // stoops(el, dy, lean): how much lower his hip is, and how far he leans; at(x, y): where a point of the scene, in his own measure, is for his hands (CAST.reach)
  const halves = (el) => {
    const NS = 'http://www.w3.org/2000/svg', top = el.querySelector('.w-up'), stick = top.querySelector('.stick'), cloth = document.createElementNS(NS, 'g'), low = document.createElementNS(NS, 'g');
    while (top.firstChild !== stick) cloth.append(top.firstChild);
    low.setAttribute('class', 'hv-low'); low.innerHTML = '<defs><clipPath id="hv-l"><rect x="-240" y="-150" width="480" height="190"/></clipPath><clipPath id="hv-t"><path d="M-240 -420 H240 V-124 H42 A48 30 0 0 1 -54 -124 H-240 Z"/></clipPath></defs><g clip-path="url(#hv-l)">' + cloth.innerHTML + '</g>';
    cloth.setAttribute('clip-path', 'url(#hv-t)'); top.prepend(cloth); top.before(low, stick);
  };
  const stoops = (el, dy, lean) => {
    const c = Math.cos(lean * RAD), s = Math.sin(lean * RAD), k = (124 - dy) / 124;
    setT(el.querySelector('.hv-low'), 'scale(' + (1 + 0.12 * (1 - k)).toFixed(4) + ' ' + k.toFixed(4) + ')'); setT(el.querySelector('.w-up'), 'translate(0 ' + n2(dy) + ') rotate(' + n2(lean) + ' 0 -124)');
    return (x, y) => { const v = y - dy + 124; return [x * c + v * s, -x * s + v * c - 124]; };
  };
  // and a man who has gone down on his knee (BODY.kneels): q 0 to 1, his own drawing has taken over, and he settles
  const settles = (el, q) => setT(el.querySelector('.w-up'), 'translate(' + n2(4 * (1 - q)) + ' ' + n2(44 + 8 * (1 - q)) + ')');      // (44: how much lower P.soldier is when he kneels)
  const draw = (el, d, shake = 0) => {                                  // d: how far the sword is out, 0 to 74; gives where his fist is
    const hx = MOUTH[0] + DIR[0] * d, hy = MOUTH[1] + DIR[1] * d;
    setT(el.querySelector('.sw'), 'translate(' + n1(hx + shake) + ' ' + n1(hy) + ') rotate(' + ANG + ')');
    const f = [hx - 2.85 + shake, hy - 10], l = 43 - 10 * clamp(d / 40, 0, 1);       // (as the fist comes up behind him the arm turns away from us)
    reach(el, 'swa', f, { l: [l, l], turn: ANG + 4 });
    return f;
  };

  const kneeling = ['achilles', 'patroclus', 'menelaus', 'odysseus', 'thersites', 'ajax', 'heraldOld', 'heraldBoy', 'paris', 'hector'];
  return {
    ...P, ...Object.fromEntries(kneeling.map((n) => [n, (o = {}) => P[n]({ kneel: true, ...o })])),
    briseis: P.briseisBody, nod, round, reach, lay, shut, gait, swordsman, draw, hands, use, speaker, grounds, border, troy, gate, tall, wrath, mane, kneel, hangs, riser, rise, halves, stoops, settles,
    fallen: (i) => '<g transform="translate(150 -30) rotate(-90)">' + P.soldier(i, { stand: true, bare: true, dead: true }) + '</g>',
    look: (el, p) => nod(el, 0, p > 0.5 ? -1 : 1),
    captain: (k) => V.bareable(k, 'crescent', { noSpear: true, kneel: true }),
    // Achilles lying down: the kit's feasting figure with his hair, and without the beard
    lying: (svg) => svg.replace('<path class="glaze" d="M222 -292 C214 -282 214 -270 222 -262 C228 -270 232 -282 232 -290 Z"/>', '').replace('<path class="clay-line" stroke-width="1.2" d="M220 -280 C222 -274 224 -270 226 -266"/>', '')
      .replace('<path class="glaze" d="M242 -316 C260 -314 266 -296 260 -274 C256 -288 250 -302 240 -308 Z"/>', '<path style="fill:#F2D384;stroke:var(--ground);stroke-width:2.2" d="M219 -304 C226 -324 254 -324 262 -304 C266 -284 270 -260 283 -236 C270 -234 258 -246 252 -262 C247 -278 249 -292 243 -302 C236 -309 227 -308 219 -304 Z"/><path class="glaze-line" stroke-width="1.4" d="M254 -304 C256 -284 262 -260 274 -240 M247 -306 C250 -286 254 -264 264 -246"/>'),
  };
})();
