// Episode 1, rough cut: a board for every scene that was not made yet. The finished scenes (3, 4, 5, 7) are not here. Scenes 9 and 10 are the old
// grey stand-ins for 3D. How a board is written: boardkit.js, which comes before this in the same file.

// ---------------------------------------------------------------- 1. The sword
board(1, {
  orn: [-900, 940],
  card: ['ХАЙЛААН I', 'Ахиллэсийн хилэгнэл'], cardAt: (c) => [c.B(0, 1) + 3.0, c.L(0) + 1.6],
  figs: () => [...ring('l', RING_L, false), ...ring('r', RING_R.map((u) => u + 45), true), line('thr', 290, throne(), { flip: true }), line('aga', 235, CAST.agamemnon(), { flip: true }), line('ach', -110, CAST.swordsman(), { s: 1.1 * CAST.size('achilles') }),
    label('i2', 8, 470, 'АХИЛЛЭС'), label('i3', 402, 470, 'АГАМЭМНОН'), line('hnd', -238, '<linearGradient id="s1-g" gradientUnits="userSpaceOnUse" x1="-10" y1="-160" x2="44" y2="-204"><stop offset="0.1" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="s1-m" maskUnits="userSpaceOnUse" x="-60" y="-320" width="200" height="260"><rect x="-60" y="-320" width="200" height="260" fill="url(#s1-g)"/></mask><g mask="url(#s1-m)">' +
      CAST.arm('gr', [-10, -160], [40, -198], [68, -240], 10, 'fist', true) + '<path class="red-line" stroke-width="3.4" d="M55 -231 L64 -224"/></g>', { y: 710 })],        // (only a hand: whose, he sees in scene 7)       // (his name beside the chair, not across it)
  black: (t, c) => 1 - seg(t, c.B(0, 1) - 0.3, c.B(0, 1) + 1.2),
  shots: (c) => [[0, -1500, 0.34, 0, 440], [c.B(0, 1) - 0.3, 0, 1.75, 0, 540, 3.4], [c.L(0, 1), 0, 2.9, -60, 480], [c.B(1), 0, 4.3, -140, 420], [c.B(1, 2), 0, 1.75, 0, 540], [c.B(1, 2) + 0.6, -1700, 1.75, 0, 540, c.end - c.B(1, 2) - 0.6]],
  anim(t, F, w, c) {
    CAST.draw(w.el.ach, 40);
    const p = eio(seg(t, c.B(1) + 0.2, c.B(1) + 0.8)); F.hnd.op = seg(p, 0, 0.6); F.hnd.u -= 30 * (1 - p); CAST.nod(w.el.ach, -8 * seg(t, c.B(1) + 0.75, c.B(1) + 1));       // a white hand takes him by the hair
  },
});

// ---------------------------------------------------------------- 2. The wrath
const FALL = [-380, 260, -120, 420, 40, -260, 340, -30, 180, -450];
board(2, {
  orn: [900, 6400], places: [[2130, 3250, 'troy']],
  title: ['ИЛИАД', 'I · THE QUARREL'], titleAt: (c) => [c.B(1, 1), c.B(1, 2) + 0.2],
  figs: (id) => [
    ...FALL.map((u, i) => line('d' + i, u, down(i), { s: 0.8, y: 703 - (i % 3) * 17, flip: i % 2 > 0 })), ...FALL.map((u, i) => man('m' + i, u, { flip: i % 2 > 0 })),
    ...[-200, 90, 310].map((u, i) => line('b' + i, u, bird(), { s: 1, flip: i === 1 })),
    ...[1180, 1500, 1820].map((u, i) => line('sh' + i, u, ashore(id + '-h' + i), { s: 0.8, y: 646 })),
    line('gr', 1500, '<path class="glaze-line" stroke-width="2.5" d="' + Array.from({ length: 16 }, (_, i) => 'M' + (-90 + i * 12) + ' 0 q' + (i % 2 ? 3 : -3) + ' -14 ' + (i % 3 - 1) * 6 + ' -' + (20 + i * 7 % 13)).join(' ') + '"/>', { s: 1 }),
    ...V.troy('tw', 2420, 2980, 5, { tower: [2600, 2800] }), line('gate', 2700, V.scaean(true), { s: 1 }),
    line('hel', 3750, CAST.helen()), line('par', 3900, CAST.paris()), line('men', 3540, CAST.menelaus()),
    label('ip', 4032, 470, 'ПАРИС'), label('ih', 3665, 470, 'ХЭЛЭН'), label('im', 3436, 470, 'МЭНЭЛАЙ'),
    line('aga', 4620, CAST.agamemnon()), label('ia', 4500, 470, 'АГАМЭМНОН'),
    ...[['МЭНЭЛАЙ', 5000], ['НЭСТОР', 5520], ['ОДИССЭЙ', 6040]].flatMap(([nm, u], i) => [line('k' + i, u, V.ship(id + '-k' + i), { s: 0.85, y: 660 }), line('kn' + i, u, V.inscrW(nm, true), { s: 1, y: 440 })]),
    line('ach', 6750, CAST.achilles()), label('iach', 6620, 470, 'АХИЛЛЭС'),
  ],
  shots: (c) => [[-1, -150, 1.75, 0, 540], [0, 150, 1.75, 0, 540, c.B(1)], [c.B(1, 2), 1500, 1.75, 0, 540, 2.2], [c.L(1, 0) + 3, 1500, 3.1, 0, 610], [c.B(2), 2700, 1.75, 0, 540, 2],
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
  line('thr', AGA, throne(), { flip: true }), line('ags', AGA, CAST.agamemnon({ seated: true }), { flip: true, who: 'AGAMEMNON' }), line('aga', AGA, CAST.agamemnon(), { flip: true, who: 'AGAMEMNON' }),
  line('ach', ACH, CAST.achilles({ hang: true, frown: true }), { who: 'ACHILLES', ges: 'na' }),
  label('iach', ACH - 85, 470, 'АХИЛЛЭС', 'ACHILLES'), label('iaga', AGA + 100, 470, 'АГАМЭМНОН', 'AGAMEMNON'),
];
const rises = (F, t, a) => { const p = eio(seg(t, a, a + 0.7)); F.ags.op = 1 - seg(p, 0.45, 0.6); F.aga.op = seg(p, 0.4, 0.55); F.aga.sy *= lerp(0.84, 1, p); F.aga.u = lerp(AGA - 30, AGA - 60, p); };
const onAch = [3.0, -120, 480], onAga = [3.0, 215, 480], both = [2.2, 60, 520], wide = [1.75, 0, 540];
board(6, {
  orn: [-900, 940],
  figs: (id) => [...assembly(id),
    line('cal', -350, CAST.calchas(), { who: 'CALCHAS', ges: 'fa' }), above('ical', -345, 366, 'КАЛХАС', 'CALCHAS'),
    ...[-420, -140, 120, 380, 600].map((u, i) => line('f' + i, u, V.flame('fl'), { s: 1 })),
    line('gir', 1960, CAST.chryseis()), label('igir', 1875, 470, 'ХРИСЭИС'), line('gsh', 2230, V.ship(id + '-gsh'), { s: 0.8, y: 650 }),        // the girl who must go home
    line('hp', 3500, heap()), line('bri', 3400, PEOPLE.briseis()), label('ibri', 3310, 470, 'БРИСЭИС'), ...row('p', [3640, 3700, 3760], { flip: true }), ...row('q', [3040, 3100, 3160]),   // a prize, before everyone
    line('hil', 5000, hills(), { s: 1.1 }), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), line('osh', 5230, V.ship(id + '-osh'), { s: 0.8, y: 640 }),     // the mountains, and the sea
    line('crn', 3985, corn(26), { s: 1 }), ...[4100, 4290, 4470].map((u, i) => line('ox' + i, u, ox(), { s: 0.78 })),                                     // his cattle and his fields, which nobody touched
    line('pil', 5960, tripod(-150, 1.5) + tripod(-60, 1.9) + tripod(45, 1.5) + '<g transform="translate(-95 -4) scale(1.3)">' + heap() + '</g>' + tripod(110, 1.1), { s: 1 }), line('shk', 6190, CAST.agamemnon(), { flip: true }), label('ish', 6300, 470, 'АГАМЭМНОН'),   // the sharing:
    line('sha', 6660, CAST.achilles({ no: ['na'], add: '<g transform="translate(70 -184)">' + tripod(0, 0.42) + '</g>' + CAST.arm('na', [24, -208], [38, -174], [66, -178], 12, 'open') })), line('shb', 6865, PEOPLE.briseis(), { flip: true }), above('isa', 6665, 385, 'АХИЛЛЭС'), above('isb', 6875, 385, 'БРИСЭИС'), line('shs', 7130, ashore(id + '-shs'), { s: 0.8, y: 646 })],   // the great prizes, and "some small thing that I'm fond of"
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

// ---------------------------------------------------------------- 8. The staff
board(8, {
  orn: [-900, 940], init: (w) => CAST.wrath(w.el.aga),
  figs: (id) => [line('stf', ACH, GOLD_STAFF, { s: 1 }), ...assembly(id).map((f) => (f.k === 'ach' ? { ...f, ges: '', svg: CAST.achilles({ hang: true, frown: true, no: ['na'], add: CAST.arm('na', [24, -208], [42, -178], [74, -192], 12, 'fist') }) } : f)), line('nes', 38, CAST.nestor(), { who: 'NESTOR' }), above('ines', 43, 385, 'НЭСТОР', 'NESTOR'),
    ...[1840, 1960, 2080, 2010].map((u, i) => line('d' + i, u, down(i), { s: 0.85, y: 703 - (i % 2) * 20, flip: i % 2 > 0 })), line('hec', 2260, CAST.hector(), { flip: true }), label('ihec', 2390, 480, 'ХЭКТОР'),
    line('c0', 3560, centaur(), { flip: true }), line('c1', 3820, centaur(), { flip: true }), ...row('o', [3080, 3170], {}), line('mt', 3420, hills(), { s: 0.8 })],
  shots: (c) => [[0, 0, ...both], [c.L(0), 0, 3.4, -100, 450], [c.L(1), 0, 3.4, -70, 500], [c.L(1, 2), 0, ...both], [c.L(1, 2) + 2.2, 2060, 1.9, 0, 540, 1.6], [c.L(1, 3), 0, ...onAga], [c.B(2), 0, 2.3, -40, 560], [c.B(2, 1), 0, 2.4, 60, 520], [c.L(3, 1), 0, 3.0, 60, 470],
    [c.L(3, 1) + 2.3, 3440, 1.75, 0, 540, 1.6], [c.L(4), 0, ...both], [c.L(5), 0, ...onAga], [c.B(6), 0, ...wide], [c.B(6) + 0.6, -700, 2.0, 0, 540, 2.6]],
  anim(t, F, w, c) {
    F.ags.op = 0; F.aga.u = AGA + 10; F.iaga.u += 14; F.iaga.y -= 24;                  // (room for Nestor between them)
    const thr = seg(t, c.B(2) + 0.3, c.B(2) + 1.0), sit = eio(seg(t, c.B(2) + 1.0, c.B(2) + 1.6)), held = eio(seg(t, 0.2, 1.2));
    F.stf.op = held; F.stf.u = ACH + 6 + 90 * thr; F.stf.y = 704 - 60 * Math.sin(Math.PI * thr); F.stf.r = 86 * eo(thr);
    kneelTo(w.el.ach, sit * (1 - eio(seg(t, c.B(6), c.B(6) + 0.5))));
    const off = eio(seg(t, c.B(2) + 0.35, c.B(2) + 1.2));                  // his hand is on the staff until he throws it down
    CAST.reach(w.el.ach, 'na', [lerp(54, 50, off) + 26 * Math.sin(Math.PI * off), lerp(-172, -136, off)]);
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
    line('ody', -175, CAST.odysseus()), line('gir', -50, CAST.chryseis()), line('chr', 262, CAST.chryses(), { flip: true }),
    above('i0', -185, 350, 'ОДИССЭЙ'), above('i1', -35, 415, 'ХРИСЭИС'), label('i2', 340, 470, 'ХРИСЭС'),
    line('emp', 1500, throne(), { flip: true }), line('stf', 1330, '<g transform="rotate(86)">' + GOLD_STAFF + '</g>', { s: 1, y: 690 }),
    line('sh0', 2560, ashore(id + '-b0'), { s: 0.8, y: 646 }), line('sh1', 2900, ashore(id + '-b1'), { s: 0.8, y: 646 }), line('ach', 2700, sat(CAST.achilles({ hang: true, frown: true }))), above('ia', 2710, 415, 'АХИЛЛЭС')],
  shots: (c) => [[0, -420, ...wide], [0.6, 0, 1.75, 0, 540, 2.6], [c.L(0) + 3, 0, 2.7, 90, 500], [c.L(0) + 8.5, 0, ...wide], [c.B(1) + 0.8, 1450, 1.8, 0, 540, 2.0], [c.L(1), 2720, 1.8, 0, 540, 2.2], [c.L(1) + 3, 2720, 2.9, 0, 510]],
  anim(t, F, w, c) {
    const come = eio(seg(t, c.L(0), c.L(0) + 3.4)); F.gir.u += 145 * come; F.i1.u += 122 * come; F.i1.y -= 20 * come; F.shp.r = 1.2 * Math.sin(t * 1.6);
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 694, w.rot, -720, -210));
    const pray = eio(seg(t, c.L(0) + 6, c.L(0) + 7.5)); wave(w.el.chr, 'fa', -8 * pray, -84 * pray); CAST.nod(w.el.chr, -12 * pray);
    const f = w.el.alt.querySelector('.fl'); setT(f, 'scale(1.2 ' + (1.2 + 0.25 * Math.sin(t * 9)).toFixed(2) + ')');
  },
});

// ---------------------------------------------------------------- 12. The nod
board(12, {
  orn: [-620, 700], places: [[-1e4, 2200, 'olympus']],
  figs: (id) => [
    line('cl0', -520, cloud(), { s: 0.8, y: 720 }), line('cl1', 520, cloud(), { s: 0.8, y: 720 }), line('pk', 0, peak(), { s: 1 }),
    line('thz', -60, CAST.zeusThrone(), { y: 642, s: 1 }), line('zeu', -60, CAST.zeus({ no: ['throne', 'bolt'] }), { y: 642, s: 1, who: 'ZEUS' }), line('the', 125, CAST.thetis(), { flip: true, y: 646, s: 0.98, who: 'THETIS' }),
    label('iz', -185, 420, 'ЗЕВС', 'ZEUS'), label('it', 245, 440, 'ТЭТИС', 'THETIS'),
    line('her', 1145, CAST.hera()), label('ih', 1068, 470, 'ХЭРА'), line('zs2', 1390, CAST.zeus(), { flip: true, s: 1 }), line('hep', 1540, V.smith(id + '-hep')), above('ihp', 1545, 380, 'ХЭФАЙСТОС'),
    line('g0', 1830, V.seated(), { flip: true }), line('g1', 945, V.seated()),
    ...[2560, 2900, 3240].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.8, y: 646 }))],
  shots: (c) => [[0, 0, 1.75, 0, 200], [0.3, 0, 1.85, 0, 510, 3], [c.L(1), 0, 2.7, 40, 490], [c.L(2), 0, 2.7, 60, 470], [c.L(2, 2), 0, 3.6, 95, 430], [c.B(3), 0, 4.2, -50, 390], [c.L(3), 0, 3.0, 40, 470], [c.L(4), 0, 3.4, -40, 420], [c.L(4, 3), 0, 2.4, 10, 480], [c.B(5), 0, 4.4, -45, 400],
    [c.L(5), 1360, 1.8, 0, 540, 1.8], [c.L(5, 1), 1540, 2.6, 0, 500, 1.0], [c.L(5, 1) + 3.4, 1360, 1.75, 0, 540, 1.0], [c.B(6), 2900, 1.75, 0, 540, 2.6]],
  grade: (t, c) => 0.85 * eio(seg(t, c.B(6), c.B(6) + 2)),
  anim(t, F, w, c) {
    // the chair is empty, he comes home, she is there, and then she kneels
    const kn = eio(seg(t, c.B(1) + 0.2, c.B(1) + 1.6)), come = seg(t, c.L(0, 1) + 1.0, c.L(0, 1) + 1.7), she = seg(t, c.L(0, 1) + 2.6, c.L(0, 1) + 3.2);
    F.zeu.op = F.iz.op = come; F.the.op = F.it.op = she;
    F.the.sy *= lerp(1, 0.8, kn); F.the.r = -9 * kn; F.the.u += 70 * (1 - kn);
    CAST.reach(w.el.zeu, 'na', [62, -122]); CAST.reach(w.el.the, 'na', [lerp(42, 58, kn), lerp(-158, -138, kn)]); wave(w.el.the, 'fa', 0, -26 * kn);       // one hand on his knee, the other towards his beard (1.500)
    const n = eio(seg(t, c.B(5), c.B(5) + 1.6)) * (1 - eio(seg(t, c.B(5) + 2.4, c.B(5) + 3.4)));
    if (n > 0) CAST.nod(w.el.zeu, 20 * n);
    const s = t - c.B(5) - 1.6; w.shake = s > 0 ? Math.exp(-s * 2.4) : 0;
    const go = seg(t, c.L(5, 1), c.E(5)); F.hep.u += 120 * go - 15; F.ihp.u += 120 * go - 15; F.hep.r = 5 * Math.sin(t * 7); F.hep.y -= 5 * Math.abs(Math.sin(t * 7));
    const laugh = seg(t, c.L(5, 1) + 3, c.L(5, 1) + 3.6);['g0', 'g1', 'zs2', 'her'].forEach((k, i) => { F[k].r += 2.6 * laugh * Math.sin(t * 13 + i); });
  },
});

// ---------------------------------------------------------------- 13. The dream
const CROWD = [2050, 2110, 2170, 2230, 2290, 2350, 2410, 2470, 2530];
board(13, {
  orn: [-650, 900],
  card: ['ХАЙЛААН II', 'Хөлөг онгоцны жагсаалт'], cardAt: (c) => [0.6, c.L(0) + 1],
  figs: (id) => [
    ...[-470, -250, 260, 480].map((u, i) => line('s' + i, u, down(i), { s: 0.85, flip: i > 1 })), line('slp', 0, lying(id + '-slp'), { s: 1 }), line('drm', -170, CAST.nestor()), label('ia', 215, 520, 'АГАМЭМНОН'),       // (the dream has Nestor's shape, 2.20)
    line('aga', 1840, CAST.agamemnon()), label('iag', 1735, 470, 'АГАМЭМНОН'), ...CROWD.map((u, i) => man('c' + i, u, { flip: true })),
    ...[3300, 3640].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.85, y: 646 })), ...[2700, 2790, 2880, 2970, 3060, 3150].map((u, i) => man('n' + i, u)),
    line('ody', 3150, odysseus(), { flip: true, who: 'ODYSSEUS' }), label('iod', 3230, 450, 'ОДИССЭЙ', 'ODYSSEUS'),
    line('cap', 4376, CAST.soldier(1, { stand: true, spear: false })), line('od2', 4560, odysseus(), { flip: true, who: 'ODYSSEUS' }), label('io2', 4660, 450, 'ОДИССЭЙ', 'ODYSSEUS'), line('com', 4376, CAST.soldier(4, { stand: true, spear: false })),
    ...ring('l', [5300, 5380, 5460], false), ...ring('r', [6020, 6100, 6180], true), line('thr', 5762, CAST.thersites(), { s: 1, flip: true, who: 'THERSITES', ges: 'na' }), label('ith', 5828, 500, 'ТЭРСИТ', 'THERSITES'),
    line('od3', 5550, odysseus())],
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
    const hit = (a) => bump(t, a, a + 0.9), h = hit(c.B(4) + 0.2); strike(w.el.od2, h);
    kneelTo(w.el.com, eio(seg(t, c.L(4, 1), c.L(4, 1) + 0.8))); F.com.r -= 6 * h;
    F.thr.r -= 7; const g = hit(c.B(6) + 0.2); strike(w.el.od3, g);
    kneelTo(w.el.thr, eio(seg(t, c.B(6) + 0.6, c.B(6) + 1.4))); const ha = seg(t, c.B(6) + 0.8, c.B(6) + 1.4); ['l0', 'l1', 'l2', 'r0', 'r1', 'r2'].forEach((k, i) => { F[k].r += 3 * ha * Math.sin(t * 13 + i); });
  },
});

// ---------------------------------------------------------------- 14. The ships
const FLEET = ['АГАМЭМНОН', 'МЭНЭЛАЙ', 'НЭСТОР', 'ДИОМЭД', 'ИХ АЯКС', 'ОДИССЭЙ'], FL = (i) => 2600 + i * 560;
board(14, {
  orn: [], places: [[7300, 1e4, 'troy']],                                // the two armies meet where the two clays meet
  figs: (id) => [
    ...row('a', Array.from({ length: 22 }, (_, i) => -500 + i * 105)), line('sea', 0, '<path class="sea" d="M0 0"/>', { raw: true }), ...FLEET.flatMap((nm, i) => [line('f' + i, FL(i), V.ship(id + '-f' + i), { s: 0.95, y: 650 }), line('fn' + i, FL(i), V.inscrW(nm, true), { s: 1.25, y: 432, plain: true })]),
    ...row('g', [6400, 6490, 6580, 6670, 6760]), ...V.troy('tw', 7560, 8160, 5, { tower: [7740, 7980] }), line('gate', 7860, V.scaean(false), { s: 1 }), line('hec', 7815, CAST.hector(), { flip: true, s: 1.04 }), label('ih', 7620, 470, 'ХЭКТОР'),
    ...[7900, 7980, 8060].map((u, i) => man('t' + i, u, { flip: true }))],
  shots: (c) => [[0, -100, ...wide], [0.01, 1300, 1.75, 0, 540, c.L(0, 1)], [c.L(0, 1), FL(5), 1.75, 0, 540], [c.L(0, 1) + 0.1, FL(0), 1.75, 0, 540, c.L(1, 0) - c.L(0, 1) - 0.8], ...FLEET.map((_, i) => [c.L(1, i) - 0.35, FL(i), 2.0, 0, 540, 0.8]), [c.B(2), 6740, 1.75, 0, 540, 2.2], [c.L(2), 7820, 2.0, 0, 540, 1.6], [c.B(3), 7300, 1.75, 0, 540, 1.4]],
  anim(t, F, w, c) {
    for (let i = 0; i < 22; i++) { F['a' + i].u += 60 * t; walk(w, F, 'a' + i, 1, t * 7 + i); if (F['a' + i].u > 2000) F['a' + i].op = 0; }
    w.el.sea.firstChild.setAttribute('d', V.sea(-30 * t, 694, w.rot, 2200, 5800));
    FLEET.forEach((_, i) => {
      const lit = bump(t, c.L(1, i) - 0.2, (c.lines[1].sentences[i + 1]?.[0] ?? c.E(1)) + 0.4), s = w.el['fn' + i].firstChild.style;
      F['f' + i].r = 1.3 * Math.sin(t * 1.6 + i); F['f' + i].y += 4 * Math.sin(t * 1.9 + i); s.fillOpacity = lerp(0.55, 1, lit); s.stroke = '#F1E6D2'; s.strokeWidth = 8 * lit;
    });
    const m = Math.max(0, t - c.B(2)); F.ih.op = 1 - seg(t, c.B(3) - 0.3, c.B(3) + 0.2);
    [0, 1, 2, 3, 4].forEach((i) => { F['g' + i].u += 42 * m; walk(w, F, 'g' + i, 1, t * 7 + i); });
    const h = Math.max(0, t - c.L(2)) * 52; ['hec', 'ih', 't0', 't1', 't2'].forEach((k) => { F[k].u -= h; }); walk(w, F, 'hec', 1, t * 7); [0, 1, 2].forEach((i) => walk(w, F, 't' + i, 1, t * 7 + i));
  },
});

// ---------------------------------------------------------------- 15. The one who stayed
board(15, {
  orn: [3300],
  figs: (id) => [
    ...row('a', [-300, -200, -100, 0, 100, 420]), line('h0', 1240, V.horse(''), { s: 0.85 }), line('ch', 1490, chariotIdle(), { s: 1 }), line('h1', 1710, V.horse(''), { s: 0.85 }),
    ...[2160, 2500, 2840].map((u, i) => line('b' + i, u, ashore(id + '-b' + i), { s: 0.85, y: 646 })), line('d0', 2330, discus + CAST.soldier(4, { stand: true, bare: true })), line('d1', 2690, CAST.soldier(0, { stand: true, bare: true, hand: 'open' })),
    { ...above('im', 2510, 375, 'МИРМИДОН'), s: 1.35 },                                 // his army has a name
    line('ach', 3800, CAST.lying(lying(id + '-ach')), { s: 1.1 }), label('ia', 4040, 540, 'АХИЛЛЭС'), line('b9', 4260, ashore(id + '-b9'), { s: 0.85, y: 646 })],
  shots: (c) => [[0, 0, ...wide], [0.01, 1490, 1.75, 0, 540, c.B(0, 1) + 0.6], [c.L(0) - 1.2, 2510, 1.9, 0, 520, 1.8], [c.B(1), 3820, 1.9, 0, 560, 2.4], [c.L(1), 3820, 2.7, 10, 610], [c.B(2), 3820, 2.7, 10, 610]],
  black: (t, c) => seg(t, c.end - 2.2, c.end - 0.6),
  anim(t, F, w, c) {
    const lit = seg(t, c.L(0, 1) - 0.1, c.L(0, 1) + 0.4) * (1 - seg(t, c.E(0) + 0.2, c.E(0) + 1)), s = w.el.im.firstChild.style;
    s.fillOpacity = lerp(0.55, 1, lit); s.stroke = '#F1E6D2'; s.strokeWidth = 8 * lit;
    [0, 1, 2, 3, 4, 5].forEach((i) => { F['a' + i].u += 60 * t; F['a' + i].sx *= 1; walk(w, F, 'a' + i, 1, t * 7 + i); });
    F.d0.r = 7 * Math.sin(t * 2.2); CAST.reach(w.el.d0, 'fa', [-62, -246], { side: -1 });
  },
});

// ---------------------------------------------------------------- 9 and 10: grey stand-ins for 3D
const shoreline = () => '<rect x="-3000" y="-1500" width="8000" height="2080" fill="' + G.sky + '"/><rect x="-3000" y="560" width="8000" height="190" fill="' + G.sea + '"/>' + LN('M-3000 640 H5000 M-3000 690 H5000', 2, '#868d93') +
  '<g class="wave">' + LN('M-3000 748 q60 -12 120 0 ' + 't120 0 '.repeat(64), 7, '#c9cdd0') + '</g><rect x="-3000" y="750" width="8000" height="60" fill="' + G.wet + '"/><rect x="-3000" y="806" width="8000" height="1500" fill="' + G.sand + '"/>';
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
  svg: () => shoreline() + '<ellipse class="calm" cx="1000" cy="640" rx="700" ry="40" fill="#8b9298" opacity="0"/><g class="ach">' + seatedBack('<g class="rest">' + KNEES + '</g>' + HELD) + '</g>' +
    '<ellipse class="hollow" cx="1140" cy="905" rx="92" ry="17" fill="#6d6963" opacity="0"/><g class="mist" filter="url(#soft)"><ellipse cx="0" cy="-90" rx="90" ry="120" fill="#e4e6e8"/><ellipse cx="-70" cy="-50" rx="110" ry="70" fill="#dfe2e4"/><ellipse cx="80" cy="-40" rx="110" ry="60" fill="#dfe2e4"/></g>',
  cam: (c) => [[0, 960, 600, 1.0], [c.L(0), 960, 760, 1.8, 6], [c.B(1), 980, 640, 1.05], [c.B(2), 1040, 760, 1.6], [c.L(2), 1050, 770, 2.2, 5], [c.B(3), 960, 830, 3.0], [c.L(3), 1040, 770, 2.0], [c.B(6), 1100, 850, 2.4], [c.B(6) + 2.6, 960, 590, 0.95, 3]],   // few and long: the sea carries it
  anim(t, q, c) {
    const h = eio(seg(t, 3.4, 4.6)) * (1 - eio(seg(t, c.E(0) + 0.5, c.E(0) + 2))), talk = seg(t, c.B(3), c.B(3) + 0.5) * (1 - seg(t, c.B(4), c.B(4) + 0.6)), up = Math.max(h, talk);
    at(q('ach'), 960, 915, 1.05, 1, 1.2 * Math.sin(t * 0.9) * (1 - up) + 1.2 * Math.sin(t * 6) * (1 - seg(t, 2.8, 3.6)));      // he cries, then his hands go out
    q('rest').style.opacity = 1 - up; const held = q('held'); held.style.opacity = up; setT(held, 'rotate(' + (5 * talk * Math.sin(t * 3.3)).toFixed(2) + ' 0 -104)');
    q('calm').style.opacity = 0.9 * seg(t, c.B(1), c.B(1) + 1.2);
    const come = eio(seg(t, c.B(1) + 0.8, c.B(2) + 2)), gone = eio(seg(t, c.B(6), c.B(6) + 3));
    at(q('mist'), lerp(1000, 1150, come) + 6 * Math.sin(t * 0.8), lerp(650, 905, come) - 60 * gone, lerp(0.35, 1.1, come), 0.6 * seg(t, c.B(1) + 0.8, c.B(1) + 2) * (1 - gone));
    q('hollow').style.opacity = 0.9 * seg(t, c.B(2) + 1.6, c.B(2) + 2.6); q('hollow').setAttribute('fill', gone > 0.6 ? '#9aa1a6' : '#6d6963');
  },
});
