// Episode 2, rough cut: a board for each of the ten scenes. How a board is written: ep1/boardkit.js, which comes before this in the same file.
// Who is new here (Aphrodite, Iris, Pandarus, Dione) is in people.js beside this. .scr: what is only spoken of, scratched into the clay.
//
// On this vase the ships are to the left and Troy is to the right (GUIDE.md): in scenes 2, 4, 7 and 8 the orange clay of the camp meets the cream
// clay of Troy in the middle, and nobody has crossed that line since the armies stopped. In 4 Menelaus drags Paris towards it.
const on = (t, a, b) => (t >= a && t < b ? 1 : 0), fade = (t, a, b, d = 0.4) => seg(t, a, a + d) * (1 - seg(t, b - d, b));
const scr = (s) => '<g class="scr">' + s + '</g>', put = (s, x = 0, y = 0, k = 1, r = 0) => '<g transform="translate(' + x + ' ' + y + ') rotate(' + r + ') scale(' + k + ')">' + s + '</g>';
const gl = (d, w = 3) => '<path class="glaze-line" stroke-width="' + w + '" d="' + d + '"/>', fl = (d, c = 'glaze') => '<path class="' + c + '" style="stroke:var(--ground);stroke-width:1.6" d="' + d + '"/>';
const troyMan = (k, u, o = {}) => { const i = +k.replace(/\D/g, ''); return line(k, u, CAST.soldier(i, { stand: true, trojan: true }), { s: CAST.tall(i), flip: true, man: true, ...o }); };
const troySits = (k, u, o = {}) => { const i = +k.replace(/\D/g, ''); return line(k, u, calm(CAST.soldier(i, { trojan: true, bare: true }), i), { s: CAST.tall(i), flip: true, sits: true, ...o }); };
const rests = (k, u, o = {}) => { const i = +k.replace(/\D/g, ''); return line(k, u, CAST.soldier(i, { bare: true }), { s: CAST.tall(i), sits: true, ...o }); };       // (a man of the army without his arms)
const planted = () => gl('M0 0 L0 -318', 6) + fl('M0 -352 C9 -338 9 -326 4 -312 H-4 C-9 -326 -9 -338 0 -352 Z');              // a spear with its butt in the ground
const heapOf = (i, troy) => put(troy ? WHO.trojanDisc(i) : BODY.disc(i), 0, -24, 0.8) + fl('M-66 0 C-70 -22 -40 -34 -30 -18 L-26 0 Z') + fl('M36 0 C34 -26 62 -36 74 -16 C80 -8 78 0 76 0 Z', 'white');       // his armour on the grass
const WHO = window.PEOPLE;
// a man of Troy with his mouth shut: P.soldier's Trojans always shout, and here most of them sit, watch or are dead
const calm = (svg, i) => { const a = svg.indexOf('<g class="hd"'), from = svg.indexOf('>', a) + 1; let k = from, deep = 1; while (deep) { const x = svg.indexOf('<g', k), y = svg.indexOf('</g>', k); if (x >= 0 && x < y) { deep++; k = x + 2; } else { deep--; k = y + 4; } } return svg.slice(0, from) + WHO.trojanHead(i) + svg.slice(k - 4); };
const post = (x, h) => fl('M' + (x - 9) + ' 0 L' + (x - 7) + ' ' + -h + ' H' + (x + 7) + ' L' + (x + 9) + ' 0 Z') + fl('M' + (x - 16) + ' ' + -h + ' H' + (x + 16) + ' V' + (-h - 12) + ' H' + (x - 16) + ' Z', 'red');
const hall = (w, h = 350) => post(-w, h) + post(w, h) + fl('M' + (-w - 34) + ' ' + (-h - 12) + ' H' + (w + 34) + ' V' + (-h - 24) + ' H' + (-w - 34) + ' Z') + Array.from({ length: Math.round(w / 13) }, (_, i) => '<circle class="glaze" r="6" cx="' + (-w - 20 + i * (2 * w + 40) / (Math.round(w / 13) - 1)) + '" cy="' + (-h - 32) + '"/>').join('');      // an open hall (GUIDE.md)
// The web grows down from the beam, the threads hang under it with their weights (as in ep. 1, scene 3); little men are woven into it
const loom = (web = 128) => gl('M-74 0 L-64 -300 M74 0 L64 -300', 9) + gl('M-82 -290 H82', 10) + Array.from({ length: 21 }, (_, i) => gl('M' + (-56 + i * 5.6) + ' -286 V-30', 1.2) + '<ellipse class="red" cx="' + (-56 + i * 5.6) + '" cy="-24" rx="3" ry="8"/>').join('') + fl('M-60 -286 H60 V' + (web - 286) + ' H-60 Z', 'red') +
  [0, 1].flatMap((r) => [-42, -14, 14, 42].map((x, i) => put('<g style="filter:brightness(0) invert(.92)">' + BODY.disc(i) + '</g>', x, -252 + r * 46, 0.17) + '<path class="white-line" stroke-width="2" d="M' + (x - 13) + ' ' + (-232 + r * 46) + ' L' + (x + 14) + ' ' + (-270 + r * 46) + '"/>')).join('');
const cards = (a, b) => [a, b];

// ---------------------------------------------------------------- 2. One man for all
// Helen's cloth lies over the first picture and goes: the men who were woven are the men on the vase
const woven = (w) => { w.cloth = kit.h('<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,#0003 0 2px,#0000 2px 6px),repeating-linear-gradient(90deg,#fff1 0 2px,#0000 2px 6px),#55203c"></div>'); kit.stage.append(w.cloth); };
const crane = () => '<path d="M-40 6 L-6 0 L4 -22 L12 -24 L18 -20 M-6 0 C6 6 16 4 22 -2 M0 2 C-16 -26 -40 -34 -58 -32 M4 2 C10 -20 0 -44 -14 -56"/>';
const snake = () => '<path d="M-60 -4 C-46 -20 -34 -20 -24 -6 C-14 8 0 6 8 -8 C14 -20 26 -26 34 -44 C36 -54 48 -56 54 -46 L46 -40 M54 -46 L64 -50"/>';
const stones = () => '<path d="M-96 0 L-88 -34 L-50 -40 L-40 0 Z M-40 0 L-34 -42 L6 -46 L16 0 Z M16 0 L22 -36 L64 -40 L76 0 Z M-70 -38 L-58 -74 L-20 -78 L-14 -44 Z M-10 -46 L-2 -82 L34 -80 L44 -40 Z M-36 -78 L-26 -112 L10 -112 L16 -82 Z"/>';
const LEFT2 = [-690, -610, -530, -450, -370], RIGHT2 = [420, 500, 580, 660, 740];
board(2, {
  orn: [-1500, 1500], places: [[0, 1e4, 'troy']], open: true, init: woven,
  card: ['ХАЙЛААН III', 'Мэнэлай, Парис хоёрын тулаан'], cardAt: (c) => [1.0, c.L(0) + 1.6],
  figs: () => [
    ...[0, 1, 2, 3].map((i) => line('cr' + i, 400 + i * 84, scr(crane()), { s: 1, y: 352 + (i % 2) * 26, flip: true })),
    ...LEFT2.map((u, i) => man('a' + i, u)), ...RIGHT2.map((u, i) => troyMan('t' + i, u)),
    ...LEFT2.map((u, i) => rests('as' + i, u)), ...RIGHT2.map((u, i) => troySits('ts' + i, u)),
    line('men', -190, CAST.menelaus(), { who: 'MENELAUS' }), label('im', -106, 470, 'МЭНЭЛАЙ'), line('snk', 40, scr(snake()), { s: 1.3 }), line('stn', 190, scr(stones()), { s: 1.6 }),
    line('par', 80, CAST.paris(), { flip: true, who: 'PARIS', ges: 'fa' }), label('ip', 250, 470, 'ПАРИС', 'PARIS'), line('hec', 372, CAST.hector({ level: false }), { flip: true, who: 'HECTOR' }), label('ih', 262, 440, 'ХЭКТОР', 'HECTOR'),
    line('svs', -10, scr(BODY.little({ sail: 'g' })), { s: 2.6, y: 470, flip: true }), line('svh', -20, scr(CAST.helen()), { s: 0.3, y: 424 }),
    line('prz', 0, scr(CAST.helen({ no: ['held', 'fa'] })), { s: 0.62, y: 700 }),
    ...[-520, -440, -360, -280, -200, 210, 290, 370, 450, 530].map((u, i) => line('sp' + i, u, planted(), { s: 1 })), ...[-600, -330, -120, 130, 340, 610].map((u, i) => line('hp' + i, u, heapOf(i, u > 0), { s: 0.8, y: 706 })),
  ],
  shots: (c) => [[0, 0, 2.9, -600, 480], [1.4, 0, 1.6, 0, 540, 2.2], [c.L(0), 520, 2.2, 0, 500], [c.L(0, 1), -520, 2.2, 0, 500], [c.L(0, 2), 0, 1.9, 60, 530], [c.L(1), 0, 2.1, -90, 520], [c.L(1, 1), 0, 2.2, 150, 540], [c.L(1, 2), 0, 3.0, 330, 440], [c.L(2), 0, 2.4, 250, 510],
    [c.L(2, 2), 0, 2.1, 130, 500, 1.2], [c.L(2, 3), 0, 2.4, 200, 530], [c.B(3), 0, 2.7, 270, 500], [c.L(3), 0, 3.3, 165, 520], [c.L(3, 2), 0, 1.75, 0, 540], [c.B(4), 0, 1.75, 0, 540], [c.L(4, 1), 0, 1.75, 0, 540]],
  anim(t, F, w, c) {
    w.cloth.style.opacity = 0.86 * (1 - eio(seg(t, 0.5, 1.9)));
    const near = 0.35 * (1 - eio(seg(t, 1.2, c.L(0, 1)))), back = eo(seg(t, c.L(1, 1) + 0.4, c.L(1, 1) + 1.1)), sit = seg(t, c.L(3, 2) + 0.6, c.L(3, 2) + 2.4), wv = c.L(3, 3);
    LEFT2.forEach((_, i) => { F['a' + i].u -= 330 * near; walk(w, F, 'a' + i, near > 0 ? 1 : 0, t * 7 + i); const p = seg(sit, i / 8, i / 8 + 0.3); F['a' + i].op = p < 0.5 ? 1 : 0; F['as' + i].op = p < 0.5 ? 0 : 1; });
    RIGHT2.forEach((_, i) => { F['t' + i].u += 330 * near; walk(w, F, 't' + i, near > 0 ? 1 : 0, t * 8 + i); const p = seg(sit, i / 8, i / 8 + 0.3); F['t' + i].op = p < 0.5 ? 1 : 0; F['ts' + i].op = p < 0.5 ? 0 : 1; });
    [0, 1, 2, 3].forEach((i) => { F['cr' + i].op = fade(t, c.L(0) + 1.2 + i * 0.15, c.L(0, 1)); F['cr' + i].u -= 26 * (t - c.L(0)); });
    // Paris walks out in front, sees who comes, and is back among his men
    const out = eio(seg(t, c.L(0, 2), c.L(0, 2) + 2.6)); F.par.op = F.ip.op = seg(t, c.L(0, 2), c.L(0, 2) + 0.3); F.par.u = lerp(360, 60, out) + 130 * back; F.par.y -= 60 * Math.sin(Math.PI * back); F.ip.u = F.par.u - 124; if (out < 1) walk(w, F, 'par', 1, t * 8);
    F.par.r += 9 * Math.sin(Math.PI * back); F.snk.op = 0.9 * fade(t, c.L(1, 1) + 0.2, c.L(2) - 0.2);
    const come = eio(seg(t, c.L(1), c.L(1) + 1.8)); F.men.op = F.im.op = seg(t, c.L(1), c.L(1) + 0.2) * (t < c.L(2) || t > c.L(3, 2) ? 1 : 0); F.men.u = lerp(-460, -190, come); F.im.u = F.men.u + 84; if (come < 1) walk(w, F, 'men', 1, t * 9);
    if (t > c.L(1, 1) + 0.6 && t < c.L(3)) { F.hec.op = F.ih.op = seg(t, c.L(1, 2) - 0.5, c.L(1, 2) + 0.4); } else { F.hec.op = F.ih.op = t >= c.L(3) && t < c.L(4) ? 1 : 0; }
    const less = [0, 1, 2, 3].reduce((m, j) => m - 0.05 * eio(seg(t, c.L(2, j) + 0.8, c.L(2, j) + 2.4)), 1); F.par.sx *= less; F.par.sy *= less; F.ip.y += 200 * (1 - less);                    // honour is size (GUIDE.md)
    if (t > c.B(3) + 0.6) CAST.nod(w.el.par, -9); else if (t > c.L(2)) CAST.nod(w.el.par, 12);                    // he hangs his head while he is told off, and lifts it to answer
    const s = fade(t, c.L(2, 2), c.L(2, 3)); F.svs.op = F.svh.op = s; const go = 60 * (t - c.L(2, 2)) / 5; F.svs.u += go; F.svh.u += go;
    F.stn.op = fade(t, c.L(2, 3) + 1.4, c.L(3)); F.prz.op = fade(t, c.L(3, 2) + 3.0, wv + 0.4);
    for (let i = 0; i < 10; i++) { const a = c.B(4) + 0.08 * i, p = seg(t, a, a + 0.16); F['sp' + i].op = p > 0 ? 1 : 0; F['sp' + i].y -= 90 * (1 - p) ** 2; F['sp' + i].r = 3 * Math.sin((t - a) * 40) * Math.exp(-(t - a) * 6) * (p >= 1 ? 1 : 0); }
    for (let i = 0; i < 6; i++) { F['hp' + i].op = seg(t, c.L(4) + 0.5 + i * 0.35, c.L(4) + 0.9 + i * 0.35); }
    const calm = t > c.L(4) ? 1 : 0; F.par.u += 60 * calm; F.ip.u += 60 * calm; F.men.u -= 40 * calm; F.im.u -= 40 * calm;
  },
});

// ---------------------------------------------------------------- 3. The wall
// Her room is behind the wall: she goes left to it, and looks left over the plain, and beyond that is the sea, and home.
const ROOM = 2700, WL = 1000, WR = 2000, SEAT = 1330, HILL = -2600, onWall = { s: 0.74, y: 566 };
const cicada = () => '<path d="M-10 0 C-8 -10 8 -10 12 0 C8 8 -8 8 -10 0 Z M-4 -4 C-18 -14 -34 -12 -40 -4 C-28 2 -14 4 -4 2 M12 0 L20 -6 M12 0 L20 4"/>';
const branch = () => '<path d="M-190 0 C-120 -14 -40 8 40 -8 C90 -16 140 -4 190 -18 M-60 -2 C-50 -26 -30 -34 -14 -40 M90 -14 C104 -32 124 -36 140 -36"/>' + [-140, -84, 6, 60, 118].map((x, i) => put(cicada(), x, -14 - (i % 2) * 4, 1, i % 2 ? 8 : -6)).join('');
const grave = () => fl('M-120 0 C-104 -64 -56 -92 0 -92 C56 -92 104 -64 120 0 Z') + '<path class="clay-line" stroke-width="2" d="M-92 -20 C-60 -60 60 -60 92 -20 M-60 -30 C-36 -50 36 -50 60 -30"/>' + put(fl('M-13 0 L-11 -62 C-8 -74 8 -74 11 -62 L13 0 Z', 'white'), 0, -88);
board(3, {
  orn: [2240, 3160], places: [[800, 1e4, 'troy']],
  figs: (id) => [
    line('hl', ROOM, hall(250), { s: 1 }), line('lom', ROOM + 70, loom(140), { s: 1.05 }), line('hrm', ROOM - 60, CAST.helen({ no: ['held', 'fa'], add: CAST.arm('fa', [18, -188], [44, -196], [74, -214], 9.4, 'open', true) }), {}), line('iri', ROOM - 330, CAST.iris(), { s: 1 }), above('iir', ROOM - 330, 390, 'ИРИС'), label('ihr', ROOM - 158, 480, 'ХЭЛЭН'),
    line('v0', ROOM - 250, scr(CAST.menelaus()), { s: 0.42, y: 480 }), line('v1', ROOM - 160, scr(CAST.paris()), { s: 0.42, y: 480, flip: true }),
    line('brn', 1700, scr(branch()), { s: 1.1, y: 356 }),
    ...[1490, 1580, 1670, 1760, 1850].map((u, i) => line('el' + i, u, CAST.elder(i), { ...onWall, flip: true })), line('pri', SEAT, CAST.priam(), { ...onWall, s: 0.8, flip: true, who: 'PRIAM' }), above('ipr', SEAT + 84, 336, 'ПРИАМ', 'PRIAM'),
    line('hel', SEAT - 110, CAST.helen({ no: ['fa', 'held'], add: CAST.arm('fa', [18, -186], [46, -188], [80, -196], 9.4, 'point', true) }), { ...onWall, s: 0.8, flip: true, who: 'HELEN' }), above('ihe', SEAT - 196, 336, 'ХЭЛЭН', 'HELEN'),
    ...CAST.troy('w', WL, WR, { h: 150 }),
    line('aga', 560, CAST.agamemnon()), label('iag', 460, 470, 'АГАМЭМНОН'), line('ody', 300, CAST.odysseus()), label('iod', 210, 480, 'ОДИССЭЙ'), line('aja', 40, CAST.ajax()), label('iaj', -70, 480, 'ИХ АЯКС'),
    ...[-230, -330].map((u, i) => line('gap' + i, u, '<g style="stroke-dasharray:7 9">' + scr(CAST.soldier(i, { stand: true, bare: true, spear: false })) + '</g>', { s: 1.02 })), man('b0', -480), man('b1', -580), man('b2', 170, { s: 0.94 }),
    line('dgt', SEAT - 250, scr(CAST.chryseis()), { s: 0.42, y: 540 }),
    line('sh0', -860, BODY.beached({ rail: [0, 1, 2] }), { s: 0.8, y: 646 }), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('hil', HILL, fl('M-520 0 C-420 -90 -300 -160 -120 -176 C60 -190 260 -150 520 0 Z').replace('class="glaze"', 'class="green"').replace('style="', 'style="fill:#6d7a3a;'), { s: 1 }), line('g0', HILL - 96, grave(), { s: 0.8, y: 548 }), line('g1', HILL + 96, grave(), { s: 0.8, y: 552 }),
  ],
  shots: (c) => [[0, ROOM - 120, 1.85, 0, 530], [c.L(0, 1), ROOM - 60, 3.0, 0, 470], [c.L(0, 1) + 4.6, ROOM - 60, 1.75, 0, 540], [c.L(0, 1) + 5.4, 1700, 1.75, 0, 540, 3.2], [c.B(1), 1700, 2.1, 0, 470], [c.L(1, 1), 1660, 3.2, 0, 400], [c.L(2), SEAT - 50, 3.0, 0, 420], [c.L(2, 3), 760, 1.75, 0, 540, 1.8],
    [c.L(3), 560, 2.4, -10, 500, 1.2], [c.L(3, 1) + 1.6, SEAT - 60, 3.4, -40, 400], [c.B(4), 420, 1.75, 0, 540, 1.0], [c.B(4) + 1.4, 60, 1.75, 0, 540, 3.0], [c.L(4, 1) - 0.4, -260, 2.0, 0, 540, 1.8], [c.L(5), SEAT - 60, 4.0, -50, 390], [c.B(6) - 0.6, SEAT - 100, 2.4, 0, 500], [c.B(6), HILL, 1.9, 0, 540, c.L(6) - c.B(6) + 1.4]],
  anim(t, F, w, c) {
    const run = eio(seg(t, 0.2, 1.7)); F.iri.u -= 200 * (1 - run); F.iir.u = F.iri.u - 8; if (run < 1) walk(w, F, 'iri', 1, t * 9); F.iir.op = seg(t, 1.4, 2);
    F.v0.op = F.v1.op = fade(t, c.L(0) + 3, c.L(0, 1)); F.v0.u -= 34; F.v1.u += 6;
    const turn = seg(t, c.L(0, 1), c.L(0, 1) + 0.6), go = seg(t, c.L(0, 1) + 4.8, c.L(0, 1) + 8.6); if (turn > 0) F.hrm.sx = 1.1 * CAST.round(1 - 2 * turn); F.hrm.u -= 620 * go; if (go > 0) { F.hrm.r = -3; F.ihr.op = 0; } if (t > c.B(1)) F.hrm.op = F.iir.op = 0;
    // she comes along the top of the wall, behind the old men, and they whisper
    const come = eio(seg(t, c.B(1) + 0.4, c.L(1, 1) + 2.4)), late = t > c.B(1) ? 1 : 0; F.hel.op = late; F.hel.u = lerp(WR - 30, SEAT - 110, come); F.ihe.u = F.hel.u - 86; F.ihe.op = late;
    [0, 1, 2, 3, 4].forEach((i) => { const p = t < c.L(1) ? 0 : 1; F['el' + i].r = 1.6 * Math.sin(t * 2.4 + i * 2) * p; CAST.nod(w.el['el' + i], 0, i % 2 && p && t < c.L(2) ? -1 : 1); });
    F.brn.op = 0.9 * fade(t, c.B(1) + 0.5, c.L(1) + 3.6);
    const lit = (k, a, b) => { const l = seg(t, a, a + 0.35) * (1 - 0.45 * seg(t, b, b + 0.5)), s = w.el[k].firstChild.style; s.paintOrder = 'stroke'; s.stroke = '#F1E6D2'; s.strokeWidth = 6.5 * l; s.strokeLinejoin = 'round'; F[k].op = seg(l, 0, 0.1) ? 1 : 0.25; };
    lit('iag', c.L(3), c.B(4)); lit('iod', c.B(4) + 1.0, c.L(4, 1)); lit('iaj', c.L(4) + 0.6, c.L(4, 1));
    F.dgt.op = fade(t, c.L(3, 2) + 2.6, c.B(4) + 0.2);
    CAST.reach(w.el.hel, 'fa', t < c.L(3) ? [34, -150] : t < c.L(4, 1) ? [84, -196 + 20 * seg(t, c.B(4), c.L(4, 1))] : [40, -166]);
    [0, 1].forEach((i) => { F['gap' + i].op = 0.85 * seg(t, c.L(4, 1) + 0.6, c.L(4, 1) + 1.8); });
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 690, w.rot, -2060, -1010) + ' ' + V.sea(-22 * t + 30, 664, w.rot, -2060, -1010));
  },
});

// ---------------------------------------------------------------- 4. The strap
// Helen stands on the wall in the corner of the panel the whole time, and nobody looks at her. The strap breaks one step before the line.
// It ends on the whole panel, and scene 5 begins there.
const town = (w, h, o = {}) => CAST.troy('x' + w, -w, w, { h, ...o }).map((f) => put(f.svg, f.u)).join('');           // a piece of the wall in one drawing, small and far away
const pool = () => '<path class="red" d="M-120 0 C-90 -13 -40 -9 -10 -14 C30 -18 60 -7 110 -10 C140 -6 126 6 90 7 C40 12 -20 6 -70 9 C-110 8 -140 6 -120 0 Z"/>';
const helmet = (strap = '') => fl('M-26 6 C-30 -30 -8 -46 14 -40 C30 -34 32 -16 30 -4 L18 -6 L14 14 L2 10 L-2 -6 C-10 -4 -18 0 -26 6 Z', 'white') + '<path class="red" style="stroke:var(--ground);stroke-width:2" d="M10 -44 C-14 -70 -56 -52 -62 -6 C-66 24 -58 40 -66 58 C-44 40 -40 10 -34 -8 C-28 -34 -10 -44 10 -44 Z"/>' + strap;
const mist = () => '<g style="opacity:.85">' + [[-60, -60, 60, 40], [0, -110, 78, 54], [56, -60, 64, 42], [0, -30, 90, 34]].map(([x, y, a, b]) => '<ellipse class="white" cx="' + x + '" cy="' + y + '" rx="' + a + '" ry="' + b + '" style="opacity:.6"/>').join('') + '</g>';
const throwing = () => gl('M-150 0 H120', 6) + fl('M118 -3 L124 -8 C140 -10 152 -6 164 0 C152 6 140 10 124 8 L118 3 Z');
const HW = 590;
board(4, {
  orn: [-1500, 2200], places: [[0, 1e4, 'troy']], open: true,
  figs: () => [
    line('hel', HW, CAST.helen({ no: ['held', 'fa'] }), { s: 0.62, y: 560, flip: true }), ...CAST.troy('w', 510, 1500, { h: 150 }), above('ihe', HW + 4, 372, 'ХЭЛЭН'),
    ...[-680, -610, -540, -470].map((u, i) => rests('as' + i, u)), ...[300, 365, 430].map((u, i) => troySits('ts' + i, u)),
    line('pol', 0, pool(), { s: 1, y: 712 }), line('aga', -150, CAST.agamemnon()), line('pri', 150, CAST.priam(), { flip: true }), line('cua', -60, put(CAST.cup, 0, 0, 1.5), { s: 1, y: 520 }), line('cup', 60, put(CAST.cup, 0, 0, 1.5), { s: 1, y: 520 }), line('cht', 330, ''),
    line('men', -230, CAST.menelaus({ no: ['shd'] }), { who: 'MENELAUS' }), line('msh', -190, BODY.disc(5), { s: 1.1, y: 520 }), label('im', -330, 470, 'МЭНЭЛАЙ', 'MENELAUS'), line('par', 210, CAST.paris({ no: ['bow'] }), { flip: true }), line('psh', 170, WHO.trojanDisc(3), { s: 1.1, y: 520 }), label('ip', 320, 470, 'ПАРИС'),
    line('hlm', 210, helmet(gl('M-6 8 C-2 26 14 30 24 14', 4)), { s: 1.1, y: 440, flip: true }), line('sp1', 0, throwing(), { s: 1, y: 500, flip: true }), line('sp2', 0, throwing(), { s: 1, y: 500 }),
    line('swd', 0, fl('M-5 0 L-3 -92 L0 -104 L3 -92 L5 0 Z', 'white') + gl('M-14 0 H14 M0 0 V18', 6), { s: 1.1, y: 470 }), ...[0, 1, 2, 3].map((i) => line('bit' + i, 0, fl('M-5 0 L-4 -24 L4 -28 L5 -2 Z', 'white'), { s: 1.2 })),
    line('wht', 0, CAST.arm('wa', [170, -290], [88, -140], [18, -16], 11, 'open', true), { s: 1.1 }), line('mis', 0, mist(), { s: 1 }),
  ],
  shots: (c) => [[0, 0, 2.9, 0, 610], [2.0, 60, 1.62, 0, 540, 1.6], [c.L(0, 1), 160, 1.62, 0, 540, 1.6], [c.L(1), 60, 1.62, 0, 540], [c.L(1) + 2.6, 60, 2.6, 90, 500], [c.L(1, 1), 60, 1.62, 0, 540], [c.L(1, 2), 60, 2.4, 70, 490], [c.L(2), 60, 2.8, 10, 450], [c.B(3), 60, 1.62, 0, 540],
    [c.L(3), 60, 3.4, 0, 560], [c.B(4) - 0.5, 60, 5.4, -4, 590], [c.B(5) - 0.4, 60, 1.62, 0, 540], [c.L(5, 1), 60, 1.62, 0, 540]],
  anim(t, F, w, c) {
    const pour = t < c.L(1) ? 1 : 0, fight = 1 - pour, leave = eio(seg(t, c.L(0, 1) - 0.6, c.L(0, 1) + 0.6));
    F.aga.op = F.cua.op = pour; F.pri.op = pour * (leave < 0.5 ? 1 : 0); F.cup.op = F.pri.op; F.pol.op = 1 - 0.0 * t; F.pol.sx = 0.2 + 0.95 * eo(seg(t, 0.4, 5)); F.cua.r = -70 * seg(t, 0.2, 0.9); F.cup.r = 70 * seg(t, 0.2, 0.9); F.cua.r *= -1; F.cup.r *= -1;
    const d = 520 * Math.max(0, t - c.L(0, 1) - 0.3) / 3; F.cht.op = t > c.L(0, 1) && t < c.L(1) ? 1 : 0; F.cht.u = 210 + d; F.cht.sx = F.cht.sy = 0.86; BODY.whole(w, 'cht', F.cht.op ? BODY.chariot({ d, m: 1, t }) : '');
    for (const k of ['men', 'im', 'msh', 'par', 'ip', 'psh', 'hlm']) F[k].op = fight;
    // the throws
    const a = c.L(1) + 0.9, p1 = seg(t, a, a + 0.55), b = c.L(1, 1) + 1.2, p2 = seg(t, b, b + 0.5), bent = seg(t, a + 0.5, a + 0.7);
    F.sp1.op = t > c.L(1) && t < c.L(1, 1) ? 1 : 0; F.sp1.u = lerp(170, -60, p1); F.sp1.y = 510 - 40 * Math.sin(Math.PI * p1); F.sp1.r = 26 * bent + 40 * seg(t, a + 0.9, a + 1.4); F.sp1.y += 170 * seg(t, a + 0.9, a + 1.4) ** 2;
    F.sp2.op = t > c.L(1, 1) && t < c.L(1, 2) + 0.4 ? 1 : 0; F.sp2.u = lerp(-200, 120, p2); F.sp2.y = 510 - 40 * Math.sin(Math.PI * p2); F.par.r = 13 * bump(t, b + 0.3, b + 2.2); F.hlm.r = F.par.r;
    // the sword comes down on the helmet and is in pieces
    const go = eio(seg(t, c.L(1, 2) - 0.4, c.L(1, 2) + 0.9)), hit = c.L(1, 2) + 2.0, up = seg(t, c.L(1, 2) + 0.7, c.L(1, 2) + 1.6), dn = seg(t, hit - 0.15, hit); F.men.u += 330 * go; if (go > 0 && go < 1) walk(w, F, 'men', 1, t * 10); F.im.u += 330 * go; F.msh.op = fight * (go < 0.1 ? 1 : 0);
    F.swd.op = t > c.L(1, 2) + 0.5 && t < hit ? 1 : 0; F.swd.u = F.men.u + 62; F.swd.y = 440 - 80 * up + 50 * dn; F.swd.r = -40 * up + 110 * dn;
    [0, 1, 2, 3].forEach((i) => { const q = t - hit; F['bit' + i].op = q > 0 && t < c.B(3) ? 1 : 0; F['bit' + i].u = 190 + (i - 1.6) * 62 * Math.min(q, 0.9); F['bit' + i].y = Math.min(706, 420 - 240 * q + 620 * q * q); F['bit' + i].r = 260 * Math.min(q, 0.9) * (i % 2 ? 1 : -1); });
    if (t > c.L(2) && t < c.B(3)) CAST.nod(w.el.men, -26);
    // by the crest, towards the ships; he is one step from the line when the strap goes
    const grab = eio(seg(t, c.B(3), c.B(3) + 0.8)), snap = c.L(4) + 0.3, drag = seg(t, c.B(3) + 0.8, snap), free = t > snap;
    if (t > c.B(3)) {
      F.men.u = lerp(100, 120, grab) - 150 * drag; F.men.sx = -1.1; walk(w, F, 'men', free ? 0 : 0.8, t * 5); F.men.r = -9 * (free ? 0 : 1); F.im.u = F.men.u - 90; CAST.nod(w.el.men, 0);
      F.par.sx = 1.1 * CAST.round(-1 + 2 * grab); F.par.r = -76 * grab; F.par.u = F.men.u + 330 * grab; F.par.y = 704 - 26 * grab; F.psh.op = 0; F.ip.op = 0; F.hlm.sx = 1.1; F.hlm.r = -76 * grab; F.hlm.u = F.men.u + lerp(90, 54, grab); F.hlm.y = lerp(440, 600, grab);
    } else { F.hlm.u = F.par.u - 7; }
    F.psh.u = F.par.u - 46;
    F.wht.op = fade(t, c.B(4) + 0.1, snap + 0.2, 0.35); F.wht.u = F.hlm.u + 10; F.wht.y = 626;
    if (free) {
      const s = eo(seg(t, snap, snap + 0.8)); F.men.u -= 90 * s; F.men.r = -14 * bump(t, snap, snap + 1.4); F.hlm.u = F.men.u - 70; F.hlm.y = lerp(600, 470, s); F.hlm.r = 0; F.im.u = F.men.u + 80; F.par.op = 1 - seg(t, snap + 0.1, snap + 0.9);
      const m = seg(t, snap + 0.1, c.L(5) + 1.5); F.mis.op = 0.9 * Math.sin(Math.PI * Math.min(1, m * 1.15)); F.mis.u = lerp(290, 900, m); F.mis.y = lerp(690, 330, eio(m));
      const q = Math.max(0, t - c.L(5, 1)), way = Math.sin(q * 0.62), dir = Math.cos(q * 0.62) > 0 ? 1 : -1; if (q > 0 && t < c.L(5, 2) + 0.4) { F.men.u = lerp(F.men.u, 90 + 190 * way, seg(q, 0, 1)); F.men.sx = 1.1 * dir; walk(w, F, 'men', 1, t * 8); F.men.r = 7 * dir; F.hlm.u = F.men.u - 50 * dir; F.hlm.y = 560; F.im.op = 0; [0, 1, 2].forEach((i) => CAST.nod(w.el['ts' + i], 10, F.men.u > 150 + i * 60 ? -1 : 1)); }
    } else F.mis.op = 0;
    F.ihe.op = 0;
  },
});

// ---------------------------------------------------------------- 5. The old woman
// The same panel as 4, and now near. The women behind Helen talk through all of it. When the shawl slips there is gold at the servant's neck, real metal
// on the 3D vase; when she is angry she is larger than anybody on the wall. Then Paris' hall, which comes back at the end of 7.
const lampStand = () => fl('M-34 0 C-20 -8 -8 -10 -5 -20 L-4 -236 H4 L5 -20 C8 -10 20 -8 34 0 Z') + fl('M-26 -236 C-24 -254 20 -254 34 -246 L26 -236 Z', 'red');
const couch = () => gl('M-196 0 V-150 M196 0 V-128', 13) + gl('M-196 -92 H196', 12) + fl('M-190 -96 V-122 C-120 -132 120 -132 190 -122 V-96 Z', 'red') + gl('M-150 -100 V-124 M-90 -100 V-127 M-30 -100 V-128 M30 -100 V-128 M90 -100 V-127 M150 -100 V-124', 1.6) + fl('M-206 -122 C-214 -160 -150 -168 -138 -128 Z', 'white') + fl('M-190 -92 L-184 -44 C-120 -34 120 -34 184 -44 L190 -92 Z', 'white') + gl('M-150 -88 V-42 M-90 -88 V-39 M-30 -88 V-38 M30 -88 V-38 M90 -88 V-39 M150 -88 V-42', 1.4);
const sandal = () => ['glaze-line', 'white-line'].map((c, i) => '<path class="' + c + '" stroke-width="' + (i ? 4 : 7.5) + '" d="M-14 -6 C-10 -28 2 -28 6 -6 M8 -6 C10 -20 20 -20 22 -6"/>').join('') + fl('M-24 0 L28 0 L28 -7 L-24 -7 Z', 'white').replace('--ground);stroke-width:1.6','--ground);stroke-width:2.4');
const shine = () => scr(Array.from({ length: 15 }, (_, i) => { const a = Math.PI * (1.06 + i * 0.063); return '<path d="M' + (150 * Math.cos(a)).toFixed(0) + ' ' + (64 * Math.sin(a)).toFixed(0) + ' L' + ((i % 2 ? 196 : 218) * Math.cos(a)).toFixed(0) + ' ' + ((i % 2 ? 92 : 110) * Math.sin(a)).toFixed(0) + '"/>'; }).join(''));
const HALL = 3300, parisHall = (u) => [line('hal', u, hall(345), { s: 1 }), line('lmp', u - 268, lampStand(), { s: 1 }), line('lfl', u - 264, V.flame('lf'), { s: 0.8, y: 462 }), line('bed', u + 90, couch(), { s: 1.1 }), line('shn', u + 110, shine(), { s: 1, y: 566 }), line('pls', u + 268, CAST.paris({ no: ['bow'] }), { s: 0.98, y: 544 }), line('sd0', u + 176, sandal(), { s: 1.05, y: 700 }), line('sd1', u + 236, sandal(), { s: 1.05, y: 703 }), line('hls', u - 96, CAST.helenSits({ stool: false }), { s: 0.98, flip: true, y: 690, who: 'HELEN' })];
const asleep = (t, F, w) => { F.pls.r = -86; CAST.reach(w.el.pls, 'fa', [44, -128]); F.pls.y += 1.6 * Math.sin(t * 1.3); F.lfl.sy *= 1 + 0.12 * Math.sin(t * 8); F.shn.op = 0.6; };
const WOMEN = [800, 890, 970, 1065, 1150, 1245], wallTop = 560;
board(5, {
  orn: [-1500, 2300], places: [[0, 1e4, 'troy']], open: true,
  figs: () => [
    ...WOMEN.map((u, i) => line('wo' + i, u, CAST.woman(i), { s: 0.56, y: wallTop, flip: i % 2 === 0 })), line('hel', HW, CAST.helen({ no: ['held', 'fa'] }), { s: 0.62, y: wallTop, flip: true, who: 'HELEN' }),
    line('cr0', HW + 84, CAST.crone(0), { s: 0.54, y: wallTop, flip: true, who: 'THE OLD WOMAN' }), line('cr1', HW + 84, CAST.crone(1), { s: 0.56, y: wallTop, flip: true, who: 'THE OLD WOMAN' }), ...CAST.troy('w', 510, 1500, { h: 150 }),
    ...[300, 365, 430].map((u, i) => troySits('ts' + i, u)), ...[-540, -470, -400].map((u, i) => rests('as' + i, u)), label('ihe', HW - 76, 440, 'ХЭЛЭН', 'HELEN'), ...[0, 1, 2, 3, 4].map((i) => line('wd' + i, 0, scr('<path d="M-120 0 C-60 -16 -10 14 50 -2 C90 -12 104 -30 88 -38 C74 -42 68 -28 80 -24"/>'), { s: 0.7 - 0.08 * (i % 3), y: 380 + i * 34 })),
    // what is only spoken of: Paris on his way to a dance; the bed; two men who wait in other towns
    line('dan', HW + 148, scr(CAST.paris({ no: ['bow'] })), { s: 0.3, y: 420 }), line('oth', HW - 210, scr(put(town(200, 120), 0, 0, 0.36) + put(CAST.soldier(3, { stand: true, bare: true, spear: false }), 0, -44, 0.3)), { s: 1, y: 470 }),
    ...parisHall(HALL), label('ipa', HALL + 330, 460, 'ПАРИС', 'PARIS'),
  ],
  shots: (c) => [[0, 60, 1.62, 0, 540], [0.7, HW, 3.2, 40, 480, 2.0], [c.L(0, 1), HW, 4.4, 60, 450], [c.L(0, 2), HW, 3.4, 110, 450], [c.B(1), HW, 5.0, 40, 430], [c.B(1) + 2.0, HW, 8.6, 74, 428], [c.B(1) + 4.0, HW, 7.0, -4, 420], [c.L(1, 1), HW, 4.2, 30, 440], [c.L(1, 3), HW, 5.6, 0, 430], [c.L(1, 5), HW, 3.4, 100, 450], [c.L(1, 6), HW + 300, 2.7, 0, 460, 1.6],
    [c.B(2), HW + 300, 2.7, 0, 460], [c.L(2), HW, 5.0, 60, 420], [c.L(2, 1), HW, 6.8, 64, 408], [c.L(3), HW + 260, 2.4, 0, 480], [c.B(4), HALL, 1.75, 0, 540], [c.B(4) + 2.3, HALL, 4.6, 200, 660], [c.L(4), HALL, 2.5, -20, 530], [c.L(4, 2), HALL, 3.4, -100, 480], [c.L(4, 3), HALL, 2.2, 40, 550], [c.L(4, 5), HALL, 4.0, -112, 460], [c.L(5), HALL, 2.4, 60, 540], [c.L(5, 3), HALL, 4.4, -112, 450]],
  anim(t, F, w, c) {
    const wind = 1 - seg(t, c.B(2), c.B(2) + 0.3), slip = t > c.B(1) + 1.3 ? 1 : 0, big = eio(seg(t, c.L(2) - 0.6, c.L(2) + 1.4)), tug = bump(t, 1.6, 2.6) + bump(t, c.L(0, 1), c.L(0, 1) + 0.9) + bump(t, c.L(0, 3), c.L(0, 3) + 0.9);
    WOMEN.forEach((_, i) => { CAST.nod(w.el['wo' + i], 5 * Math.sin(t * 3.1 + i * 2.1)); F['wo' + i].r = 1.2 * Math.sin(t * 1.7 + i); });       // they never stop, and never look
    [0, 1, 2, 3, 4].forEach((i) => { F['wd' + i].u = 300 + ((i * 310 + t * 330) % 1500); F['wd' + i].op = 0.7 * wind * (t < c.B(4) ? 1 : 0) * Math.sin(Math.PI * ((i * 310 + t * 330) % 1500) / 1500); });
    // she pulls; Helen turns round to her, and sees the neck
    const turn = eio(seg(t, c.B(1) + 0.1, c.B(1) + 0.9)), go = eio(seg(t, c.L(3) + 1.8, c.L(3) + 6.2));
    F.hel.sx = 0.62 * CAST.round(-1 + 2 * turn); F.hel.u += 5 * tug + 900 * go; F.hel.y -= go > 0 && go < 1 ? 4 * Math.abs(Math.sin(t * 7)) : 0; CAST.nod(w.el.hel, go > 0 ? 16 : slip && t < c.L(1) ? -4 : 0); F.hel.op = 1 - seg(go, 0.9, 1); F.ihe.op = t > c.L(0) && t < c.L(3) ? 1 : 0;
    F.cr0.op = slip ? 0 : 1; F.cr1.op = slip * (1 - seg(t, c.L(3) + 0.6, c.L(3) + 1.8)); F.cr0.r = -9; F.cr1.r = -9 * (1 - big); F.cr1.sx *= 1 + 0.34 * big; F.cr1.sy *= 1 + 0.34 * big; F.cr1.u += 26 * big; CAST.reach(w.el.cr0, 'fa', [92 + 12 * tug, -140]); CAST.reach(w.el.cr1, 'fa', big > 0.4 ? [84, -214] : [88, -146]);
    if (big > 0) CAST.nod(w.el.hel, 10 * big);
    F.dan.op = 0.8 * fade(t, c.L(0, 2), c.B(1)); F.dan.y -= 9 * Math.abs(Math.sin(t * 5)); F.oth.op = 0.8 * fade(t, c.L(1, 1), c.L(1, 3));
    asleep(t, F, w); CAST.nod(w.el.hls, 6); if (t > c.L(5)) CAST.reach(w.el.pls, 'fa', [70, -150 - 30 * seg(t, c.L(5, 3), c.L(5, 3) + 1)]);
    const out = seg(t, c.B(6) + 1.0, c.B(6) + 1.3); F.lfl.op = 1 - out;
  },
  grade: (t, c) => 0.45 * seg(t, c.B(6) + 1.0, c.B(6) + 1.3), black: (t, c) => seg(t, c.B(6) + 1.1, c.B(6) + 2.0),
});

// ---------------------------------------------------------------- 6. The price
const goldFloor = (w) => '<path class="gld" style="fill:var(--gld,#EBC27A);stroke:var(--ground);stroke-width:2" d="M' + -w + ' 0 H' + w + ' V-16 H' + -w + ' Z"/>';
const cupOf = () => CAST.gilt(CAST.cup);
board(6, {
  orn: [-900, 1500], places: [[-1e4, -1150, 'troy'], [-1150, 1650, 'olympus']],
  card: ['ХАЙЛААН IV', 'Пандарын сум'], cardAt: (c) => [0.5, c.L(0) + 1.2],
  figs: () => [
    line('dor', -1700, lampStand() + scr('<path d="M0 -258 C-16 -280 14 -300 0 -324 C-12 -344 10 -360 4 -384"/>'), { s: 1 }),
    line('flr', 0, goldFloor(760), { s: 1 }), line('apo', -560, CAST.sitter('apollo'), { y: 688, s: 0.98 }), line('aph', -360, CAST.sitter('aphrodite'), { y: 688, s: 1 }), line('zeu', -60, CAST.zeus({ no: ['bolt'] }), { y: 688, s: 1, who: 'ZEUS' }), line('her', 300, CAST.sitter('hera'), { y: 688, s: 0.98, flip: true, who: 'HERA' }), line('ath', 520, CAST.sitter('athena'), { y: 688, s: 0.98, flip: true }),
    label('iz', -210, 440, 'ЗЕВС', 'ZEUS'), label('ih', 400, 440, 'ХЭРА', 'HERA'), line('cz', 62, cupOf(), { s: 1.15, y: 560 }), line('ch', 200, cupOf(), { s: 1.15, y: 560 }),
    line('hom', 120, put(scr(BODY.little({ sail: 'g' })), 0, 0, 2.4) + scr(put(CAST.helen({ no: ['held', 'fa'] }), 6, -16, 0.26)), { s: 1, y: 470, flip: true }), line('try', 118, scr(town(330, 150, { tower: [-90, 90, 220] })), { s: 0.36, y: 500 }),
    ...[0, 1, 2].map((i) => line('ct' + i, 60 + i * 90, scr(put(town(170, 120), 0, 0, 0.42) + put(CAST.gate(), 0, 0, 0.26)), { s: 0.9, y: 660 })),
    ...[2500, 2570, 2640, 2710, 2780, 2850, 2920, 2990, 3060].map((u, i) => rests('m' + i, u, { s: 0.32, flip: i % 3 === 0 })), ...[2535, 2675, 2745, 2885, 3025].map((u, i) => line('hp' + i, u, heapOf(i, i % 2), { s: 0.3 })),
  ],
  shots: (c) => [[0, -1700, 1.75, 0, 606], [1.2, 0, 1.75, 0, 606, 2.2], [c.L(0, 1), 0, 2.4, 110, 480], [c.L(0, 2), 0, 3.4, 270, 430], [c.L(1), 0, 2.5, 60, 470], [c.L(1, 1), 0, 3.8, -20, 400], [c.L(1, 3), 0, 3.0, 40, 450], [c.L(1, 5), 0, 4.4, -30, 390], [c.L(2), 0, 2.3, 190, 540], [c.L(2, 1), 0, 2.8, 250, 500], [c.L(2, 2), 0, 3.8, 280, 420], [c.L(3), 0, 2.6, -10, 470], [c.L(3, 1), 0, 2.1, 330, 500], [c.L(3, 1) + 3.2, 0, 3.4, 500, 430], [c.B(4), 0, 5.0, 128, 520], [c.B(4) + 1.2, 2780, 1.6, 0, 500]],
  anim(t, F, w, c) {
    F.hom.op = fade(t, c.L(0, 1), c.L(0, 1) + 2.6); F.hom.u -= 16 * (t - c.L(0, 1)); F.try.op = fade(t, c.L(0, 1) + 2.4, c.L(0, 2)) + fade(t, c.L(1, 3), c.L(1, 4) + 1.5);
    const reachZ = t > c.L(1, 3) && t < c.L(1, 5) ? 1 : 0; CAST.reach(w.el.zeu, 'na', reachZ ? [112, -196] : [92, -150]);
    [0, 1, 2].forEach((i) => { const a = c.L(2) + 2.3 + i * 0.55, g = seg(t, c.L(2, 1) + 0.5 + i * 0.5, c.L(2, 1) + 1.1 + i * 0.5); F['ct' + i].op = seg(t, a, a + 0.35) * (1 - g); F['ct' + i].r = 60 * g; F['ct' + i].y += 30 * g; });
    const k = eio(seg(t, c.B(4), c.B(4) + 0.5)); CAST.nod(w.el.ath, t > c.L(3, 1) + 4.2 ? 9 : t > c.L(3) + 0.4 ? -5 : 0); F.cz.u += 46 * k; F.ch.u -= 46 * k; if (reachZ) F.cz.op = 0;
    if (t > c.L(1, 1) && t < c.L(1, 2)) CAST.nod(w.el.zeu, 4);
  },
});

// ---------------------------------------------------------------- 7. The arrow
const PAN = 900, HIT = -900, arrow = () => gl('M-62 0 H48', 3.2) + fl('M46 -2 L62 -7 L58 0 L62 7 L46 2 Z') + fl('M-62 0 L-76 -9 H-54 L-44 0 L-54 9 H-76 Z', 'white');
const fallingStar = () => put(WHO.harvestStar(), 0, 0, 1.15) + [[-20, -70], [14, -100], [-6, -140], [26, -60], [-34, -110], [6, -180]].map(([x, y], i) => '<circle class="' + (i % 2 ? 'red' : 'white') + '" cx="' + x + '" cy="' + y + '" r="' + (5 - i * 0.5) + '" style="stroke:var(--ground);stroke-width:1.2"/>').join('') + '<path class="red-line" stroke-width="4" d="M0 -44 V-250 M-16 -40 L-28 -190 M16 -40 L26 -200"/>';
const blood = (id) => '<path class="red-line blood" stroke-width="5" d="M4 -132 C16 -118 24 -96 28 -74 C34 -54 36 -34 37 -14 M-2 -130 C-14 -108 -22 -88 -26 -70 C-32 -50 -38 -32 -42 -14" style="stroke:#A3201A" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>';
board(7, {
  orn: [-2400, 2300], places: [[300, 1e4, 'troy']], open: true,
  figs: () => [
    ...[1040, 1130, 1220, 600, 520, 420].map((u, i) => troySits('ts' + i, u)), ...[180, 100, -60, -180, -340, -460, -580].map((u, i) => rests('as' + i, u, { flip: i % 3 === 1 })), ...[1090, 560, 140, -120, -400, -520].map((u, i) => line('hp' + i, u, heapOf(i, u > 300), { s: 0.8, y: 706 })),
    ...[1000, 1180, 480, 60, -220, -300, -620, -700, -1130, -1210].map((u, i) => line('pl' + i, u, planted(), { s: 1 })),
    line('pan', PAN, calm(CAST.pandarus({ bow: false }), 0), { flip: true }), line('pas', PAN, calm(CAST.pandarus({ sits: true, bow: false }), 0), { flip: true }), above('ip', PAN + 12, 338, 'ПАНДАР'), line('bow', PAN, '<g transform="translate(-70 190)">' + CAST.bow + '</g>', { s: 1.1, y: 520, flip: true }), line('arr', PAN, arrow(), { s: 1.1, y: 520, flip: true }),
    line('adg', PAN - 110, scr(CAST.athena()), { s: 1.18 }), line('ads', PAN - 110, calm(CAST.soldier(5, { trojan: true, bare: true }), 5), { who: 'ATHENA' }), label('iad', PAN - 210, 470, 'АФИНА', 'ATHENA'), line('str', PAN - 110, fallingStar(), { s: 1, y: 300 }),
    line('gft', PAN - 20, put(CAST.cup, -40, 0, 1.2) + put(CAST.cup, 6, 0, 1.2), { s: 1, y: 380 }),
    line('ath', HIT + 205, CAST.athena({ no: ['spear', 'na', 'fa'], add: CAST.arm('fa', [20, -190], [52, -178], [84, -176], 10, 'open', true) }), { s: 1.2, flip: true }), line('mth', HIT + 330, scr(put(CAST.sitter('aphrodite'), 0, 0, 0.9) + '<ellipse cx="52" cy="-104" rx="34" ry="13"/><circle cx="84" cy="-116" r="11"/>'), { s: 0.8, y: 640 }), line('fly', HIT + 330, scr('<path d="M-8 0 C-4 -6 6 -6 9 0 C6 5 -4 5 -8 0 Z M0 -4 L-8 -14 M3 -4 L8 -15"/>'), { s: 1.4, y: 520 }),
    line('men', HIT, CAST.menelaus({ no: ['shd'], add: '' }) + blood(), { who: 'MENELAUS' }), label('im', HIT - 80, 480, 'МЭНЭЛАЙ', 'MENELAUS'), line('aga', HIT - 180, CAST.agamemnon({ no: ['kst', 'na'], add: CAST.arm('na', [34, -196], [70, -168], [112, -156], 14, 'fist') }), { who: 'AGAMEMNON' }), label('ia', HIT - 290, 470, 'АГАМЭМНОН', 'AGAMEMNON'),
    line('try', HIT + 260, scr(town(420, 160, { tower: [-90, 90, 240] })), { s: 0.42, y: 440 }), ...[-150, -80, -10, 60, 130, 200].map((x, i) => line('fr' + i, HIT + 260 + x * 0.8, V.flame('fl'), { s: 0.9, y: 384 + (i % 2) * 14 })),
    line('grv', HIT + 190, scr(grave()), { s: 0.8, y: 500 }), line('jmp', HIT + 190, scr(CAST.soldier(1, { stand: true, trojan: true, bare: true })), { s: 0.42, y: 430 }),
    ...[-120, -260, -420, 160, 420, 560].map((u, i) => (u > 300 ? troyMan : man)('up' + i, u)),
    ...parisHall(3300),
  ],
  shots: (c) => [[0, PAN - 60, 1.75, 0, 480], [c.L(0), PAN - 60, 2.7, 0, 510], [c.L(0, 1), PAN - 60, 3.3, 0, 480], [c.L(1), PAN - 30, 2.4, 0, 510], [c.L(1, 1) + 1.0, PAN - 40, 3.4, 30, 464], [c.L(1, 1) + 5.8, PAN - 60, 4.6, 10, 500], [c.B(2) + 0.3, HIT + 190, 1.75, 0, 540, 2.3], [c.L(2), HIT + 190, 2.2, 0, 520], [c.L(2, 1), HIT + 40, 3.4, -30, 560], [c.L(2, 1) + 3.4, HIT, 3.6, 0, 650, 4],
    [c.L(3), HIT - 90, 2.6, 0, 500], [c.L(4), HIT - 90, 3.6, -90, 440], [c.L(4) + 3.2, HIT, 2.0, 0, 520, 1.2], [c.L(4, 1), HIT - 90, 3.4, -80, 450], [c.L(4, 2), HIT, 2.1, 20, 510], [c.L(5), HIT - 60, 3.2, 40, 460], [c.B(6) - 0.4, 140, 1.75, 0, 540, 1.1], [c.B(6, 1), 3300, 1.75, 0, 540], [c.B(6, 1) + 2.0, 3300, 3.0, -90, 500, 2.4]],
  anim(t, F, w, c) {
    const fell = seg(t, 0.2, 1.5); F.str.op = t < 1.8 ? 1 - seg(t, 1.5, 1.8) : 0; F.str.y = lerp(220, 660, fell ** 1.6); F.str.u += 60 * (1 - fell); const here = seg(t, 1.6, 2.2); F.ads.op = here * (t < c.L(1, 1) ? 1 : 0); F.adg.op = 0.55 * here * (t < c.L(1) + 1 ? 1 : 0); F.iad.op = F.ads.op;
    F.ads.r += 5 * seg(t, 2.4, 3.2); F.gft.op = fade(t, c.L(0, 2) + 0.3, c.L(1));
    // he gets up, takes the bow, and the string comes to his chest
    const stood = t > c.L(1, 1) + 0.4 ? 1 : 0, pull = eio(seg(t, c.L(1, 1) + 3.6, c.B(2) - 0.2)), shot = c.B(2) + 0.25; F.pan.op = stood; F.pas.op = 1 - stood; if (!stood) F.ip.y += 42; F.bow.op = F.arr.op = stood; F.bow.u = PAN - 74; F.bow.y = 500;
    const px = t > shot ? 0 : 58 * pull; w.el.bow.querySelector('.string path').setAttribute('d', 'M66 -268 L' + (66 - px).toFixed(1) + ' -190 L66 -110');
    CAST.reach(w.el.pan, 'fa', [70, -196]); CAST.reach(w.el.pan, 'na', t > shot ? [18, -196] : [lerp(56, 16, pull), -194]);
    const small = lerp(0.6, 1, seg(t, shot, shot + 0.5)); F.arr.sx *= small; F.arr.sy *= small; F.arr.u = PAN - 116 + px * 1.1; F.arr.y = 500;      // on the string, and at full draw its iron is at the bow (4.123)
     const f = seg(t, shot, shot + 2.3), land = c.L(2) + 3.4;
    if (t > shot) { F.arr.u = lerp(PAN - 90, HIT + 260, f); F.arr.y = 470 - 40 * Math.sin(Math.PI * f); const g = seg(t, land - 0.5, land); if (f >= 1) { F.arr.u = lerp(HIT + 260, HIT + 60, g) + 3 * Math.sin(t * 9) * (1 - g); F.arr.y = lerp(470, 556, g); F.arr.r = -24 * g; } if (t > c.L(3)) F.arr.op = 0; }
    F.ath.op = fade(t, c.B(2) + 1.6, c.L(2, 1), 0.7); CAST.reach(w.el.ath, 'fa', [84, lerp(-206, -150, eio(seg(t, land - 0.6, land)))]);
    F.mth.op = F.fly.op = fade(t, c.L(2) + 3.6, c.L(2, 1)); const b = seg(t, c.L(2) + 5.4, c.L(2) + 6.4); F.fly.u += 34 + 120 * b; F.fly.y += 40 - 110 * b + 3 * Math.sin(t * 30);
    w.el.men.querySelector('.blood').setAttribute('stroke-dashoffset', (100 * (1 - seg(t, c.L(2, 1) + 2.6, c.L(2, 1) + 8.6))).toFixed(1));
    F.aga.op = F.ia.op = t > c.L(2, 1) ? 1 : 0; F.aga.u -= 160 * (1 - eio(seg(t, c.L(2, 1) + 7, c.L(3) + 0.4))); F.ia.u = F.aga.u - 104; CAST.reach(w.el.men, 'na', t > c.L(3) ? [-46, -168] : [-20, -140]); F.men.r += t > land ? -4 : 0; if (t > c.L(2, 1)) F.im.u = HIT + 86;
    const burn = fade(t, c.L(4) + 3.2, c.L(4, 1)); F.try.op = burn; for (let i = 0; i < 6; i++) { F['fr' + i].op = burn * seg(t, c.L(4) + 4.2 + i * 0.2, c.L(4) + 4.6 + i * 0.2); F['fr' + i].sy *= 1 + 0.2 * Math.sin(t * 9 + i * 2); }
    F.grv.op = fade(t, c.L(4, 2) + 0.4, c.L(5)); F.jmp.op = F.grv.op * seg(t, c.L(4, 2) + 1.6, c.L(4, 2) + 2); F.jmp.y -= 46 * Math.abs(Math.sin(t * 4.4));
    const end = t > c.B(6) - 0.4; for (let i = 0; i < 6; i++) F['up' + i].op = end && t > c.B(6) + 0.1 * i ? 1 : 0; for (let i = 0; i < 10; i++) { const p = seg(t, c.B(6) + 0.08 * i, c.B(6) + 0.08 * i + 0.3); F['pl' + i].y -= 130 * p; F['pl' + i].op = 1 - seg(p, 0.6, 1); }
    ['ts3', 'ts4', 'as0', 'as2', 'as3', 'as4'].forEach((k, i) => { if (end && t > c.B(6) + 0.1 * i) F[k].op = 0; });
    asleep(t, F, w); const heard = eio(seg(t, c.B(6, 1) + 2.4, c.B(6, 1) + 3.4)); CAST.nod(w.el.hls, 6 * (1 - heard), CAST.round(1 - 2 * heard));
  },
});

// ---------------------------------------------------------------- 8. The boy from the river
const poplar = () => fl('M-9 0 C-7 -120 -6 -220 -4 -300 H4 C6 -220 7 -120 9 0 Z') + fl('M0 -404 C-30 -350 -40 -300 -22 -262 C-12 -250 12 -250 22 -262 C40 -300 30 -350 0 -404 Z') + '<path class="clay-line" stroke-width="2" d="M0 -380 V-262 M0 -340 L-18 -304 M0 -340 L18 -304 M0 -306 L-18 -276 M0 -306 L18 -276"/>';
const sheep = () => fl('M-40 -24 C-46 -52 -20 -62 0 -58 C22 -64 42 -52 38 -28 C34 -16 -34 -14 -40 -24 Z', 'white') + fl('M34 -52 C48 -58 60 -46 56 -36 L42 -32 Z') + gl('M-28 -20 V0 M-16 -18 V0 M16 -18 V0 M28 -20 V0', 5) + gl('M-24 -38 q6 -8 12 0 q6 -8 12 0 M0 -44 q6 -8 12 0', 1.6);
const babe = () => fl('M-34 0 C-40 -20 -20 -26 4 -24 C20 -24 24 -4 14 0 Z', 'white') + gl('M-24 -2 L-16 -22 M-10 0 L-2 -23', 2) + fl('M18 -24 a12 12 0 1 1 -1 1 Z', 'white') + gl('M24 -14 q4 -3 7 0', 1.4);
const POP = 3600, RIV = 2700;
const SHIPS = -1750, CITY = 760;
board(8, {
  orn: [-2600, 5200], places: [[0, 1420, 'troy']], open: true,
  figs: () => [
    line('apo', CITY + 190, CAST.apollo(), { s: 1.18, y: 700, flip: true, who: 'APOLLO' }), above('iao', CITY + 340, 420, 'АПОЛЛО', 'APOLLO'), ...CAST.troy('w', CITY, 1420, { h: 150 }),
    ...[-360, -300, -240, -180].map((u, i) => line('a' + i, u, CAST.soldier(i, { stand: true, level: true }), { s: CAST.tall(i), man: true })), ...[210, 280, 350, 420].map((u, i) => line('t' + i, u, CAST.soldier(i, { stand: true, level: true, trojan: true }), { s: CAST.tall(i), man: true, flip: true })),
    line('mt', 1760, hills(), { s: 1.15 }), line('m2', 2340, hills(), { s: 0.7, flip: true }), line('slp', 1620, fl('M-20 0 L-20 -150 C120 -140 420 -40 720 0 Z')), line('wom', 1900, CAST.briseis(), { s: 0.86, y: 640 }), line('fa', 1790, CAST.peleus(), { s: 0.86, y: 620 }), line('mo', 1710, CAST.helen({ no: ['held', 'fa'] }), { s: 0.78, y: 604 }), ...[2010, 2090, 2170, 2060].map((u, i) => line('s' + i, u, sheep(), { s: 0.9, y: 672 + (i % 2) * 22 })),
    line('riv', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('bab', RIV - 60, babe(), { s: 1.5, y: 690 }),
    line('boy', 130, CAST.pandarus({ bow: false, i: 2 }), { flip: true, s: 1.06 }), line('bs', 98, WHO.trojanDisc(4), { s: 1.06, y: 520 }), above('ib', 140, 368, 'СИМОИСИЙ'), line('aja', -330, CAST.ajax(), {}), label('iaj', -432, 470, 'ИХ АЯКС'), line('spr', -190, throwing(), { s: 1.1, y: 520 }),
    line('pop', POP, poplar(), { s: 1 }), line('axe', POP - 120, CAST.soldier(3, { stand: true, bare: true, spear: false }), { s: 0.98 }), line('whl', POP + 260, '<g transform="translate(0 -58)"><circle class="glaze-line" stroke-width="10" r="52"/><path class="glaze-line" stroke-width="6" d="M-52 0 H52 M0 -52 V52"/></g>', { s: 1 }),
    ...[POP - 120, POP + 1010].map((u, i) => line('da' + i, u, CAST.fallen(i), { s: 0.94, y: 706 - i * 6 })), ...[POP + 545, POP + 780].map((u, i) => line('dt' + i, u, CAST.fallen(i + 3), { s: 0.94, y: 706 - i * 6, flip: true })),
    // the whole battle, from the city to the ships, and the one who sits with his back to it
    ...[-60, -330, -640, -930].map((u, i) => line('ba' + i, u, CAST.soldier(i + 1, { stand: true, level: true }), { s: CAST.tall(i + 1), man: true })), ...[120, -150, -460, -750].map((u, i) => line('bt' + i, u, CAST.soldier(i + 2, { stand: true, level: true, trojan: true }), { s: CAST.tall(i + 2), man: true, flip: true })), ...[-230, -545, -840].map((u, i) => line('bd' + i, u, CAST.fallen(i + 2), { s: 0.9, y: 712 })),
    ...[-420, -130, 170].map((d, i) => line('sh' + i, SHIPS + d, BODY.beached({ rail: [i, i + 3] }), { s: 0.62, y: 640 - (i % 2) * 8 })), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('ach', SHIPS + 330, sat(CAST.achilles()), { flip: true }), label('iac', SHIPS + 430, 500, 'АХИЛЛЭС'),
  ],
  shots: (c) => [[0, 0, 1.75, 0, 540], [1.7, 1860, 1.75, 0, 540, 1.7], [c.L(0) + 1.4, 1960, 2.2, -20, 530, 1.6], [c.L(0) + 7.0, RIV, 2.2, 0, 580, 2.4], [c.L(0, 1), RIV, 3.6, -40, 640, 1.2], [c.B(1) + 0.3, 30, 1.85, 0, 520, 2.4], [c.L(1), 120, 3.2, 20, 450, 1.2], [c.L(1, 1) - 0.6, -40, 1.85, 0, 540, 0.9], [c.L(1, 1) + 4.4, POP - 20, 1.75, 0, 540], [c.L(1, 1) + 11.5, POP + 100, 1.9, 0, 560, 2.0], [c.B(2), POP + 190, 2.4, 0, 610],
    [c.B(2, 2), 420, 1.6, 0, 540], [c.B(2, 2) + 2.4, CITY + 60, 2.3, 60, 500, 1.8], [c.L(2, 1), CITY - 40, 1.9, 0, 520], [c.L(2, 2), CITY + 60, 3.2, 130, 430], [c.B(3), 300, 1.7, 0, 540], [c.B(3) + 0.4, SHIPS + 120, 1.7, 0, 540, c.B(3, 1) - c.B(3) - 0.4], [c.B(3, 1) + 0.4, SHIPS + 250, 2.6, 60, 560, 1.8], [c.B(3, 2), POP + 240, 1.6, 0, 560]],
  anim(t, F, w, c) {
    const run = 1 - seg(t, 0, 0.9) ** 1.4, clash = t - 0.9; for (let i = 0; i < 4; i++) { F['a' + i].u -= 260 * run - 24; F['t' + i].u += 260 * run - 24; if (run > 0) { walk(w, F, 'a' + i, 1, t * 11 + i); walk(w, F, 't' + i, 1, t * 11 + i); } if (t > 6) F['a' + i].op = 0; }
    const all = t > c.B(2, 2) ? 1 : 0, later = t > 6 && !all ? 1 : 0; w.shake = clash > 0 ? Math.exp(-clash * 3) + 0.25 * bump(t, c.B(2, 2), c.B(2, 2) + 0.8) : 0; F.pop.op = 1; F.boy.op = F.bs.op = F.ib.op = F.aja.op = F.iaj.op = F.spr.op = later; if (later) [0, 1, 2, 3].forEach((i) => { F['t' + i].u = 210 + 80 * i + 40; });
    const w0 = 34 * Math.max(0, t - 1.6) / 3, slope = (u) => 710 - 144 * clamp(1 - (u - 1640) / 640) ** 1.25;      // down from the mountain, on foot
    ['wom', 'fa', 'mo'].forEach((k, i) => { F[k].u += w0; F[k].y = slope(F[k].u) - 4 * Math.abs(Math.sin(t * 4 + i)); }); [0, 1, 2, 3].forEach((i) => { F['s' + i].u += w0 * 1.2; F['s' + i].y = slope(F['s' + i].u) + 2 + (i % 2) * 8 - 3 * Math.abs(Math.sin(t * 6 + i)); });
    w.el.riv.firstChild.setAttribute('d', [700, 684, 668].map((y, i) => V.sea(-24 * t + 20 * i, y, w.rot, RIV + 20 + 30 * i, POP - 270)).join(' ')); F.bab.op = seg(t, c.L(0) + 7.6, c.L(0) + 8.8);
    // the spear, and he falls as the tree falls: the cut comes at the same angle
    const h = c.L(1, 1) + 1.9, th = seg(t, h - 0.4, h); F.spr.u = lerp(-190, 40, th); F.spr.op = later * (t > c.L(1, 1) - 0.4 ? 1 : 0); const fall = seg(t, h + 0.2, h + 2.9); F.boy.r = 46 * fall ** 1.6; F.ib.op *= 1 - seg(t, h, h + 0.8); F.spr.r = 0; F.spr.u += 10 * fall; F.bs.op = later * (t < h ? 1 : 0); if (t > h) F.spr.u = 40 + 40 * fall;
    const cut = c.L(1, 1) + 4.4, chop = c.L(1, 1) + 11.4; F.axe.op = t > cut && t < c.B(2) ? seg(t, chop - 2.4, chop - 1.6) * (1 - seg(t, chop + 3.4, chop + 4.4)) : 0; F.axe.r = 8 * Math.sin(t * 6) * (t < chop ? 1 : 0); F.pop.r = 90 * seg(t, chop, chop + 1.3) ** 2; F.pop.y = 704 - 8 * seg(t, chop, chop + 1.3); F.whl.op = fade(t, chop + 1.9, c.B(2) - 0.2);
    // then the noise again: Troy's men go backwards, and he calls to them from the city
    [0, 1, 2, 3].forEach((i) => { const b = 'ba' + i, tr = 'bt' + i, q = t - c.B(2, 2); F[b].op = F[tr].op = all; if (i < 3) F['bd' + i].op = all; if (all) { const back = i ? 0 : 9 * Math.min(q, 8); F[b].u += back + 7 * Math.sin(t * 5 + i); F[tr].u += back - 7 * Math.sin(t * 5 + i); F['t' + i].u = 300 + 75 * i + (t < c.L(2) + 1 ? 14 * Math.min(q, 6) : 84); if (t < c.L(2) + 1) walk(w, F, 't' + i, -1, t * 7 + i); } });
    const up = eio(seg(t, c.B(2, 2) + 1.4, c.B(2, 2) + 3.0)); F.apo.op = up; F.apo.y += 150 * (1 - up); F.iao.op = all * seg(t, c.L(2) - 0.8, c.L(2) - 0.2); if (t > c.L(2)) CAST.reach(w.el.apo, 'na', [64, -232]);
    F.ach.op = all; F.ach.r = 0.5 * Math.sin(t * 0.9); CAST.nod(w.el.ach, 14); F.iac.op = all * seg(t, c.B(3, 1) - 0.6, c.B(3, 1) + 0.4); w.el.sea.firstChild.setAttribute('d', [672, 654].map((y, i) => V.sea(-20 * t + 24 * i, y, w.rot, SHIPS - 900, SHIPS - 560)).join(' '));
    ['da0', 'da1', 'dt0', 'dt1'].forEach((k) => { F[k].op = t > c.B(3) ? 1 : 0; });
  },
});

// ---------------------------------------------------------------- 9. The wrist
const boulder = () => '<path class="stone" d="M-62 30 L-70 -16 L-34 -52 L22 -56 L64 -24 L62 24 L20 44 L-30 46 Z"/><path class="glaze-line" stroke-width="2" d="M-34 -52 L-18 -10 L-62 30 M-18 -10 L36 -2 L62 24 M36 -2 L22 -56"/>';
const fold = () => '<path class="white" style="stroke:var(--ground);stroke-width:2" d="M-54 -196 C-24 -176 16 -172 48 -186 L62 -4 C20 8 -52 8 -100 -10 C-86 -80 -70 -140 -54 -196 Z"/>' + gl('M-52 -190 C-50 -120 -64 -60 -74 -12 M-48 -188 C-30 -120 -26 -60 -28 -2 M-44 -188 C-6 -130 12 -60 18 -2', 1.4) + '<path class="red" d="M-98 -20 C-52 -4 20 -4 61 -14 L62 -4 C20 8 -52 8 -100 -10 Z"/>';
const drops = () => [[0, 0, 7], [10, 26, 6], [-6, 48, 5], [6, 74, 4]].map(([x, y, r]) => '<path d="M' + x + ' ' + (y - 2 * r) + ' C' + (x + r) + ' ' + (y - r * 0.4) + ' ' + (x + r) + ' ' + (y + r) + ' ' + x + ' ' + (y + r) + ' C' + (x - r) + ' ' + (y + r) + ' ' + (x - r) + ' ' + (y - r * 0.4) + ' ' + x + ' ' + (y - 2 * r) + ' Z" style="fill:#CFE3E6;stroke:var(--ground);stroke-width:1.2"/>').join('');
const OLY = 2700, TREE = 4500;
board(9, {
  orn: [-1500, 3600], places: [[300, 1500, 'troy'], [1900, 3500, 'olympus']], open: true,
  card: ['ХАЙЛААН V', 'Диомэд Афродитаг шархдуулав'], cardAt: (c) => [0.5, c.L(0) + 1.6],
  figs: () => [
    line('gap', 460, CAST.apollo(), { s: 1.3, flip: true }), line('gat', -330, CAST.athena(), { s: 1.26 }), line('gaf', 330, CAST.aphrodite(), { s: 1.2, flip: true }),
    ...[-680, -580].map((u, i) => man('a' + i, u)), ...[560, 640].map((u, i) => troyMan('t' + i, u)),
    line('ath', -300, CAST.athena({ no: ['na'], add: CAST.arm('na', [-9, -186], [30, -196], [84, -216], 10, 'open', true) }), { s: 1.16, who: 'ATHENA' }), label('ia', -420, 440, 'АФИНА', 'ATHENA'),
    line('pan', 520, CAST.pandarus(), { flip: true }), label('ip', 610, 480, 'ПАНДАР'), line('pdd', 600, CAST.fallen(0), { flip: true }), line('ar', 300, arrow(), { s: 1.1, y: 494, flip: true }),
    line('aen', 330, CAST.soldier(5, { stand: true, trojan: true, bare: true }), { flip: true }), line('aek', 330, calm(CAST.soldier(5, { trojan: true, bare: true }), 5), { flip: true }), label('iae', 430, 520, 'ЭНЭЙ'), line('stn', 0, boulder(), { s: 0.9, y: 420 }),
    line('aph', 410, CAST.aphrodite(), { s: 1.12, flip: true }), above('iap', 440, 360, 'АФРОДИТА'), line('fld', 352, fold(), { s: 1 }),
    line('apo', 420, CAST.apollo(), { s: 1.3, flip: true, who: 'APOLLO' }), above('iao', 610, 344, 'АПОЛЛО', 'APOLLO'),
    line('dio', -120, CAST.diomedes({}), { who: 'DIOMEDES' }), label('id', -220, 480, 'ДИОМЭД', 'DIOMEDES'), line('fir', -112, V.flame('fl'), { s: 1.1, y: 400 }), line('mst', -96, mist(), { s: 0.4, y: 452 }), line('spd', 0, throwing(), { s: 1, y: 500 }), line('drp', 300, drops(), { s: 1.0, y: 520 }), line('cut', 300, gl('M-7 -9 L7 9', 4), { s: 1, y: 510 }),
    line('flr', OLY, goldFloor(620), { s: 1 }), line('dne', OLY + 150, CAST.dione(), { flip: true, y: 688 }), line('ap2', OLY + 40, CAST.aphrodite({ no: ['arms'] }), { y: 700, s: 0.92 }), line('arm', OLY + 40, CAST.arm('wr', [10, -150], [48, -140], [84, -150], 10, 'open', true), { s: 1, y: 690 }), line('ct2', OLY + 116, gl('M-6 -7 L6 7', 3.4), { s: 1, y: 541 }), line('ze2', OLY - 300, CAST.zeus({ no: ['bolt'] }), { y: 688, s: 1, who: 'ZEUS' }), label('iz', OLY - 440, 440, 'ЗЕВС', 'ZEUS'),
    line('pop', TREE, poplar(), { s: 1 }), line('rv', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('d0', TREE - 120, CAST.fallen(1), { s: 0.94 }), line('d1', TREE + 545, CAST.fallen(4), { s: 0.94, flip: true }),
  ],
  shots: (c) => [[0, 0, 3.4, -70, 520], [1.8, 0, 1.75, 0, 540, 2], [c.L(0, 1), 0, 1.75, 30, 540], [c.L(0, 1) + 1.6, 0, 3.0, -110, 480], [c.L(1), 0, 2.4, -190, 490], [c.B(2) - 0.2, 0, 1.7, 0, 540, 1.2], [c.L(2) + 0.6, 0, 1.75, 60, 540], [c.L(2, 1), 0, 2.1, 300, 520, 1.0], [c.B(3), 0, 1.75, 90, 540], [c.L(3) + 1.5, 0, 5.2, 304, 512], [c.B(4), 0, 4.2, 306, 530], [c.B(4) + 1.4, 0, 2.2, 260, 510], [c.L(4), 0, 2.7, 60, 480], [c.L(5), 0, 1.85, 200, 530],
    [c.L(6), 0, 2.8, 330, 440], [c.L(6, 1), 0, 1.8, 160, 530], [c.B(7), OLY, 2.1, 20, 550], [c.L(7), OLY, 2.6, -220, 470], [c.L(7, 1), OLY, 2.9, 70, 560], [c.B(8), OLY, 5.0, 116, 545], [c.B(8) + 1.0, TREE + 220, 1.6, 0, 560, 1.5]],
  anim(t, F, w, c) {
    F.fir.op = seg(t, 1.6, 2.2) * (t < c.B(7) ? 1 : 0); F.fir.sy *= 1 + 0.2 * Math.sin(t * 9); const fight = t < c.L(2) + 2.2 ? 1 : 0;
    // the arrow through the shoulder, and out again
    const hit = c.L(0, 1) + 1.0, out = c.L(0, 2) + 1.2; F.ar.op = t > hit - 0.4 && t < out + 0.5 ? 1 : 0; F.ar.u = lerp(420, -92, seg(t, hit - 0.4, hit)) + 90 * seg(t, out, out + 0.4); F.dio.r = -7 * bump(t, hit, hit + 1.2);
    F.pan.op = fight; F.ip.op = fight * (t < c.L(1) || t > c.L(2) ? 1 : 0); F.pdd.op = t > c.L(2) + 2.2 && t < c.L(5) ? 1 : 0;
    const she = fade(t, c.L(1) - 0.3, c.L(2) + 0.4, 0.5); F.ath.op = F.ia.op = she; const wipe = seg(t, c.L(1) + 1.2, c.L(1) + 3.6); F.mst.op = she * (1 - wipe); F.mst.u += 100 * wipe; CAST.reach(w.el.ath, 'na', [84 + 26 * wipe, -216]);
    // behind the fighting men there are larger ones, who were there all the time
    const seen = 0.55 * fade(t, c.B(2), c.L(2, 1), 0.9); F.gap.op = seen; F.gat.op = t > c.L(2) ? seen : 0; F.gaf.op = seen;
    const sth = c.L(2) + 1.4; F.spd.op = t > c.L(2) + 0.3 && t < sth + 0.8 ? 1 : 0; F.spd.u = lerp(-40, 470, seg(t, sth, sth + 0.5));
    const st = c.L(2) + 6.4, p = seg(t, st, st + 0.8), lift = eio(seg(t, c.L(2) + 3, st)); F.stn.op = t > c.L(2) + 2.8 && t < c.L(2, 1) + 1 ? 1 : 0; F.stn.u = lerp(-100, 320, p); F.stn.y = lerp(lerp(680, 390, lift), 590, p) - 90 * Math.sin(Math.PI * p) + 80 * seg(t, st + 0.8, st + 1.1);
    const down = t > st + 0.8; F.aen.op = !down && t > c.L(2) ? 1 : 0; F.aek.op = down && t < c.L(6, 1) + 3 ? 1 : 0; F.iae.op = t > c.L(2) + 2.4 && t < c.B(3) ? 1 : 0; F.aek.r = 16;
    const come = eio(seg(t, c.L(2, 1), c.L(2, 1) + 1.6)), hurt = c.L(3) + 2.2, gone = seg(t, c.L(4) + 4, c.L(4) + 5); F.aph.op = F.iap.op = come * (1 - gone); F.aph.u += 120 * (1 - come) + 40 * seg(t, c.B(4), c.B(4) + 0.6) + 260 * gone; F.iap.u = F.aph.u + 50; F.fld.op = seg(t, c.L(2, 1) + 4, c.L(2, 1) + 5.2) * (1 - seg(t, c.B(4), c.B(4) + 0.4)); CAST.reach(w.el.aph, 'fa', t > c.B(4) + 0.3 ? [70, -250] : [100, -176]); CAST.nod(w.el.aph, t > c.B(4) ? -16 : 6);
    // straight through the crowd, and he jumps
    const rush = eio(seg(t, c.B(3), c.L(3) + 0.9)), jump = seg(t, c.L(3) + 0.7, hurt + 0.2); if (t > c.B(3) && t < c.B(7)) { F.dio.u = lerp(-120, 150, rush); if (rush < 1) walk(w, F, 'dio', 1, t * 12); F.dio.y -= 74 * Math.sin(Math.PI * jump); F.dio.r = 8 * (1 - jump); }
    F.cut.op = fade(t, hurt, c.L(4)); F.cut.u = F.aph.u - 116; F.cut.y = 508; F.drp.op = seg(t, c.B(4), c.B(4) + 0.2) * (1 - seg(t, c.L(4) - 0.2, c.L(4) + 0.2)); F.drp.u = F.cut.u; F.drp.y = 516 + 70 * Math.max(0, t - c.B(4));
    // Apollo, and three times through his arms
    const g = seg(t, c.L(5) - 0.2, c.L(5) + 0.6) * (t < c.B(7) ? 1 : 0), three = seg(t, c.L(5, 1), c.L(5, 1) + 5.0); F.apo.op = g; F.iao.op = g; if (g > 0) { F.dio.u = 110 + (three < 1 ? 130 * Math.max(0, Math.sin(three * 6 * Math.PI)) : 60 * (1 - seg(t, c.L(6), c.L(6) + 0.8))) - 180 * eio(seg(t, c.L(6, 1) + 0.6, c.L(6, 1) + 2.4)); F.dio.r = three < 1 ? 7 * Math.sin(three * 6 * Math.PI) : 0; }
    CAST.reach(w.el.apo, 'na', t > c.L(5, 1) + 5 ? [70, -240] : [40, -170]);
    F.id.u = F.dio.u - 100; F.fir.u = F.dio.u + 8; F.fir.y = F.dio.y - 300;
    F.ct2.op = 1 - seg(t, c.B(8) + 0.2, c.B(8) + 0.9); CAST.nod(w.el.ap2, 26); F.ap2.r = 10; F.pop.r = 90; F.pop.y = 696; w.el.rv.firstChild.setAttribute('d', [700, 686].map((y, i) => V.sea(-24 * t + 20 * i, y, w.rot, TREE - 900, TREE - 270)).join(' '));
  },
});

// ================================================================ in 3D: grey stand-ins. Only the cloth has its color, because it is what the eye should find
// ---------------------------------------------------------------- 1 and 10. The loom
// One room, seen from inside: a high window on the left, a loom as wide as a wall with the web growing down from its beam, bare threads hanging under it.
// The men on it are the vase's own, so that at the start of scene 2 each of them can turn black where he stands.
const WEB = { x: 420, y: 190, w: 1080, h: 420, foot: 830 };
const wovenMen = () => {
  const one = (x, y, k, svg, flip) => '<g transform="translate(' + x + ' ' + y + ') scale(' + (flip ? -k : k) + ' ' + k + ')">' + svg + '</g>', out = [], X = WEB.x, Y = WEB.y;
  for (let r = 0; r < 3; r++) for (let i = 0; i < 14; i++) {
    const x = X + 48 + i * 76, y = Y + 128 + r * 130, left = i < 7, k = 0.4;
    if (r === 1 && (i === 3 || i === 10)) { out.push(one(x + 30, y, 0.42, V.horse(''), !left)); continue; }
    if (r === 1 && (i === 4 || i === 11)) continue;
    if (r === 2 && i === 7) { out.push(one(x + 2, y - 3, 0.33, CAST.fallen(2), true)); continue; }
    out.push(one(x, y, k * (0.96 + 0.03 * (i % 3)), CAST.soldier(i + r, { stand: true, trojan: !left, level: r !== 1 }), !left));
  }
  return '<g class="wov">' + out.join('') + '</g>';
};
const webAndThreads = () => '<style>.wov path,.wov circle,.wov ellipse{fill:#C9A78C!important;stroke:#4B1B36!important}.wov .glaze-line,.wov .clay-line,.wov .red-line,.wov .white-line{fill:none!important}.wov .red,.wov .white{fill:#E6D3BC!important}.wov .glaze-line{stroke:#C9A78C!important}</style>' +
  '<defs><pattern id="weft" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="3" fill="none"/><path d="M0 0.5 H4" stroke="#2c0e20" stroke-width="0.8" opacity="0.55"/><path d="M0.5 0 V3" stroke="#8a4a68" stroke-width="0.5" opacity="0.4"/></pattern></defs>' +
  Array.from({ length: 136 }, (_, i) => { const x = WEB.x + 4 + i * 7.94; return '<path d="M' + x.toFixed(1) + ' ' + (WEB.y + WEB.h) + ' L' + (x + (i % 2 ? 1.6 : -1.6)).toFixed(1) + ' ' + (WEB.foot - 26) + '" stroke="#cfc4b2" stroke-width="1.7"/>'; }).join('') +
  Array.from({ length: 27 }, (_, i) => '<ellipse cx="' + (WEB.x + 24 + i * 39.8).toFixed(1) + '" cy="' + (WEB.foot - 10) + '" rx="11" ry="19" fill="#6b625a"/>').join('') +
  '<rect x="' + WEB.x + '" y="' + WEB.y + '" width="' + WEB.w + '" height="' + WEB.h + '" fill="#4B1B36"/>' + wovenMen() + '<rect x="' + WEB.x + '" y="' + WEB.y + '" width="' + WEB.w + '" height="' + WEB.h + '" fill="url(#weft)"/>';
const loomRoom = (wall, floor, beam) => '<rect x="-2000" y="-1500" width="6000" height="2360" fill="' + wall + '"/><rect x="-2000" y="860" width="6000" height="2000" fill="' + floor + '"/>' + P('M-60 120 H110 V470 H-60 Z', beam) + LN('M25 120 V470 M-60 295 H110', 8, wall) +
  P('M110 130 L1010 860 L380 860 L110 470 Z', beam, 0.22) + P('M' + (WEB.x - 54) + ' 880 L' + (WEB.x - 34) + ' 110 h22 L' + (WEB.x - 26) + ' 880 Z M' + (WEB.x + WEB.w + 54) + ' 880 L' + (WEB.x + WEB.w + 34) + ' 110 h-22 L' + (WEB.x + WEB.w + 26) + ' 880 Z', '#3a332d') + P('M' + (WEB.x - 70) + ' 150 H' + (WEB.x + WEB.w + 70) + ' V190 H' + (WEB.x - 70) + ' Z', '#4a4038');
const EDGE = [1120, WEB.y + WEB.h];                                        // where she is working: the foot of the web, right of the middle
// Helen from behind, standing: a light veil, one arm up to the cloth. Feet at 0, 180 high. The arm is drawn apart, so that it can move
const helenBack = () => P('M-15 -164 C-18 -186 18 -186 15 -164 C22 -140 26 -110 24 -84 L-24 -84 C-26 -110 -22 -140 -15 -164 Z', '#d8d0c2') + P('M-23 -142 C-10 -150 10 -150 23 -142 L19 -90 L29 0 L-29 0 L-19 -90 Z', '#c8bfb0') + LN('M-13 -160 C-20 -120 -21 -90 -19 -50 M13 -160 C20 -120 21 -90 19 -50', 1.6, '#aaa192');
const hand = () => P('M-60 14 C-40 -4 -16 -12 6 -12 L30 -10 C36 -9 36 -3 30 -2 L12 0 L34 3 C40 4 39 11 33 11 L12 10 L28 14 C33 16 31 22 26 21 L4 20 C-14 24 -34 34 -52 44 Z', '#d9cdbb') + P('M-60 14 L-52 44 L-330 190 L-360 120 Z', '#c8bfb0');
const shuttle = () => '<g class="shu"><path d="M-46 0 C-24 -10 24 -10 46 0 C24 10 -24 10 -46 0 Z" fill="#8d7a5e"/><path d="M-20 0 H20" stroke="#a33a5e" stroke-width="7"/></g>';
grey(1, {
  svg: () => loomRoom('#6f7378', '#5b5a57', '#cfd5d8') + webAndThreads() + shuttle() + '<path class="new" d="M0 0" stroke="#7a2f55" stroke-width="3"/><g class="hel">' + helenBack() + '</g><path class="lim" d="M0 0" fill="none" stroke="#d9cdbb" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><g class="hnd">' + hand() + '</g>',
  // threads, very close; a long way over the men, from the camp's side to the dead one in the middle; the hand; then the room, and her name
  cam: (c) => [[0, EDGE[0] - 40, EDGE[1] + 6, 6.2], [2.3, 520, 560, 3.3], [2.31, 960, 520, 3.3, 5.0], [c.L(0) + 0.2, EDGE[0] - 60, EDGE[1] - 20, 3.0, 2.4], [c.L(0) + 4.4, 960, 560, 1.0], [c.L(0) + 9.4, 820, 330, 2.3], [c.L(0) + 9.41, 1180, 330, 2.3, 4.4], [c.L(0) + 14, 1010, 600, 1.45], [c.L(1) - 0.2, 1040, 610, 1.9], [c.B(2), EDGE[0] - 20, EDGE[1] + 14, 3.7]],
  anim(t, q, c) {
    const wide = (t > c.L(0) + 4.4 && t < c.L(0) + 9.4) || (t > c.L(0) + 14 && t < c.B(2)), out = seg(t, 0.2, 1.0), home = seg(t, 1.4, 2.2), x = lerp(-250, 250, eio(out) - eio(home));
    at(q('shu'), EDGE[0] - 40 + x, EDGE[1] + 12, 1, t < 2.3 ? 1 : 0); q('new').setAttribute('d', t < 2.3 ? 'M' + (EDGE[0] - 370) + ' ' + (EDGE[1] + 2) + ' H' + (EDGE[0] - 40 + x) : 'M0 0');
    const come = eio(seg(t, c.L(0) - 0.4, c.L(0) + 2.2)), stop = seg(t, c.B(2) + 0.6, c.B(2) + 1.6), work = (1 - stop) * 14 * Math.sin(t * 2.4), hx = lerp(EDGE[0] + 300, EDGE[0], come) + work, hy = lerp(EDGE[1] + 190, EDGE[1] + 2, come) + 16 * eio(stop);
    at(q('hnd'), hx, hy, 0.62, wide || t < c.L(0) - 0.4 ? 0 : 1); setT(q('hnd'), 'translate(' + hx.toFixed(1) + ' ' + hy.toFixed(1) + ') scale(-0.62 0.62)');
    at(q('hel'), EDGE[0] - 90, 985, 2.15, wide ? 1 : 0); q('lim').style.opacity = wide ? 1 : 0; q('lim').setAttribute('d', 'M' + (EDGE[0] - 46) + ' 690 L' + (EDGE[0] + 16) + ' 700 L' + (EDGE[0] + 4 + work).toFixed(1) + ' ' + (EDGE[1] + 6));
  },
});
grey(10, {
  svg: () => loomRoom('#5d4c42', '#3f342e', '#e8a262') + webAndThreads() + '<path class="new" d="M0 0" stroke="#7a2f55" stroke-width="3"/>' + shuttle() + '<g class="hnd">' + hand() + '</g>' + P('M110 130 L1500 610 L1500 830 L420 830 L110 470 Z', '#f0a45c', 0.2) + '<rect class="blk" x="-2000" y="-1500" width="6000" height="4400" fill="#0b0807" opacity="0"/>',
  // no movement but the light: the room without her, the men, the threads where today will go. Then the hand of scene 1, and one thread goes through
  cam: (c) => [[0, 960, 560, 1.0], [5.2, 1010, 430, 2.2], [c.B(0, 1) + 0.4, EDGE[0], EDGE[1] + 50, 3.0], [c.B(0, 2), EDGE[0] - 20, EDGE[1] + 14, 3.7]],
  anim(t, q, c) {
    const a = c.B(0, 2), come = eio(seg(t, a + 0.2, a + 1.3)), push = eio(seg(t, a + 1.4, a + 2.9)), x = lerp(120, -200, push);
    at(q('shu'), EDGE[0] + lerp(420, 120, come) + (push > 0 ? x - 120 : 0), EDGE[1] + 12, 1, t > a ? 1 : 0); q('new').setAttribute('d', push > 0 ? 'M' + (EDGE[0] + 380) + ' ' + (EDGE[1] + 2) + ' H' + (EDGE[0] + x) : 'M0 0');
    q('hnd').style.opacity = t > a ? 1 : 0; setT(q('hnd'), 'translate(' + (EDGE[0] + lerp(480, 178, come) - 90 * push).toFixed(1) + ' ' + (EDGE[1] + lerp(150, 14, come)).toFixed(1) + ') scale(-0.62 0.62)');
    q('blk').style.opacity = lerp(0, 0.3, seg(t, 0, a)) + 0.7 * eio(seg(t, a + 3.0, c.end - 0.9));
  },
});
