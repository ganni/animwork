// The figures that ornament.js draws with (Iliad intro source: shared3.js, as it is).
window.VASE = {
  R: 880, CX: 960, E: 46, N: 72, Z: 1.7, LEAD: 0, PC: 8800,
  SHIPS: [1130, 1630], DOLPHINS: [1380, 1880], DC: 5650, WC: 2660, MEN: [3760, 3990, 4220, 4450],
  MEN_EMBLEMS: ['crescent', 'dots', 'tripod', 'wheel'],
  MEN_LOOKS: [{ crest: 'arc', cloak: true, tunic: 'plain' }, { crest: 'tail', tunic: 'checks' }, { crest: 'tall', cloak: true, tunic: 'dots' }, { crest: 'arc', tunic: 'checks' }],
  FIRES: [845, 965, 1085],
  NAMES: ['АХИЛЛЭС', 'ХЭКТОР', 'ПРИАМ'], ORNAMENTS: [420, 2050],
  K: [[0, -858], [2.2, -268], [4.2, 0], [5.4, 40], [7.0, 1300], [10.4, 1420], [11.9, 2600], [15.6, 2720], [17.2, 3900], [20.6, 4100], [22.4, 5560], [26.6, 5700], [28.2, 6880], [33.0, 7660], [34.4, 8760], [38.6, 8840], [47, 9000]],
  TILE: '<path class="glaze-line" stroke-width="5" d="M-20 14 H14 V-14 H-12 V6 H6 V-6 H-3 V0 M14 14 H20"/>',
  TONGUE: 'M-15 -18 H15 V2 Q15 18 0 18 Q-15 18 -15 2 Z',
  FLAME: 'M-16 0 Q-22 -26 -6 -44 Q-4 -30 2 -28 Q0 -50 12 -64 Q10 -40 20 -26 Q24 -10 16 0 Z',
  rot(T) {
    const K = this.K;
    if (T <= K[0][0]) return K[0][1];
    for (let i = 0; i < K.length - 1; i++) {
      const a = K[i], b = K[i + 1];
      if (T <= b[0]) {
        const p = (T - a[0]) / (b[0] - a[0]);
        const e = i === 0 ? p : i === 1 ? p * (2 - p) : (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
        return a[1] + (b[1] - a[1]) * e;
      }
    }
    return K[K.length - 1][1];
  },
  cy(y, c) { return y + this.E * (c - 1); },
  edge(y) {
    const p = [];
    for (let i = 0; i <= 64; i++) {
      const th = -Math.PI / 2 + Math.PI * i / 64;
      p.push((this.CX + this.R * Math.sin(th)).toFixed(1) + ' ' + this.cy(y, Math.cos(th)).toFixed(1));
    }
    return p;
  },
  region(y0, y1) { return 'M' + this.edge(y0).join(' L') + ' L' + this.edge(y1).reverse().join(' L') + ' Z'; },
  curve(y) { return 'M' + this.edge(y).join(' L'); },
  grain(id) {
    let s = 7;
    const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    let d = '';
    for (let i = 0; i < 40; i++) d += '<circle cx="' + (r() * 160).toFixed(1) + '" cy="' + (r() * 160).toFixed(1) + '" r="' + (0.7 + r() * 1.4).toFixed(2) + '" class="' + (i % 2 ? 'grain-a' : 'grain-b') + '"/>';
    return '<pattern id="' + id + '-grain" width="160" height="160" patternUnits="userSpaceOnUse">' + d + '</pattern>';
  },
  shade(id) {
    const st = [[0, 'ground', .85], [.12, 'ground', .36], [.28, 'ground', 0], [.34, 'second', .05], [.38, 'second', .14], [.42, 'second', .05], [.47, 'second', 0], [.74, 'ground', .06], [.92, 'ground', .42], [1, 'ground', .85]];
    return '<linearGradient id="' + id + '-shade" x1="80" x2="1840" y1="0" y2="0" gradientUnits="userSpaceOnUse">' + st.map(s => '<stop offset="' + s[0] + '" style="stop-color:var(--' + s[1] + ');stop-opacity:' + s[2] + '"/>').join('') + '</linearGradient>';
  },
  skin(id, k) {
    return '<g clip-path="url(#' + id + '-' + k + ')"><rect x="0" y="200" width="1920" height="640" fill="url(#' + id + '-grain)"/><rect x="0" y="200" width="1920" height="640" fill="url(#' + id + '-shade)"/></g>';
  },
  row(id, r) {
    let s = '<g class="' + id + '-row' + r + '">';
    for (let i = 0; i < this.N; i++) s += '<g style="opacity:0">' + this.TILE + '</g>';
    return s + '</g>';
  },
  tongues(id) {
    let s = '<g class="' + id + '-rowg">';
    for (let i = 0; i < this.N; i++) s += '<g style="opacity:0"><path class="' + (i % 2 ? 'red' : 'glaze') + '" d="' + this.TONGUE + '"/></g>';
    return s + '</g>';
  },
  lotus(id) {
    let s = '<g class="' + id + '-rowl">';
    for (let i = 0; i < this.N; i++) s += '<g style="opacity:0">' + (i % 2 ? '<path class="glaze-line" stroke-width="2" d="M0 16 V4"/><circle class="red" cx="0" cy="-2" r="6"/>' : '<path class="glaze" d="M0 -16 C9 -8 11 6 0 16 C-11 6 -9 -8 0 -16 Z"/>') + '</g>';
    return s + '</g>';
  },
  band(id, content, line) {
    const clip = (k, a, b) => '<clipPath id="' + id + '-' + k + '"><path d="' + this.region(a, b) + '"/></clipPath>';
    const gl = (y, w) => '<path class="glaze-line" stroke-width="' + w + '" d="' + this.curve(y) + '"/>';
    return '<div class="' + id + '-band" style="position:absolute;inset:0;transform-origin:960px 540px;transform:scale(' + this.Z + ')"><svg class="art" viewBox="0 0 1920 1080"><defs>' +
      clip('fz', 306, 714) + this.grain(id) + this.shade(id) + '</defs>' + this.amphora(id) + '<g clip-path="url(#' + id + '-amc)">' +
      gl(254, 2) + gl(260, 4) + this.tongues(id) + gl(302, 4) +
      '<g class="' + id + '-body">' + (line ? '<path class="glaze-line" stroke-width="3" d="' + this.curve(704) + '"/>' : '') +
      '<g clip-path="url(#' + id + '-fz)"><g class="' + id + '-frieze">' + (content || '') + '</g></g></g>' +
      '<g class="' + id + '-bot"><path class="glaze" d="' + this.region(714, 720) + '"/>' + this.row(id, 'b') + gl(768, 4) + gl(776, 2) + '</g>' +
      '</g>' + this.overlay(id) + '</svg></div>';
  },
  amphora(id) {
    const body = 'M960 -800 L1332 -800 C1360 -800 1374 -780 1370 -760 C1366 -738 1352 -724 1326 -720 C1300 -716 1290 -710 1286 -696 C1260 -600 1256 -480 1286 -390 L1310 -380 L1310 -364 C1610 -336 1826 0 1840 300 C1850 900 1540 1320 1260 1440 C1230 1470 1218 1500 1224 1530 L1360 1580 C1390 1590 1390 1660 1360 1680 L960 1680 L560 1680 C530 1660 530 1590 560 1580 L696 1530 C702 1500 690 1470 660 1440 C380 1320 70 900 80 300 C94 0 310 -336 610 -364 L610 -380 L634 -390 C664 -480 660 -600 634 -696 C630 -710 620 -716 594 -720 C568 -724 554 -738 550 -760 C546 -780 560 -800 588 -800 L960 -800 Z';
    let rays = '', palm = '', tg = '';
    for (let x = 500; x <= 1420; x += 46) rays += '<path class="glaze" d="M' + (x - 19) + ' 1432 L' + x + ' 1216 L' + (x + 19) + ' 1432 Z"/>';
    for (let k = 0; k < 8; k++) {
      const x = 698 + k * 75;
      for (let j = -3; j <= 3; j++) palm += '<ellipse class="glaze" cx="' + x + '" cy="-578" rx="6" ry="25" transform="rotate(' + (j * 20) + ' ' + x + ' -544)"/>';
      palm += '<circle class="red" cx="' + x + '" cy="-538" r="8"/>';
      if (k < 7) palm += '<circle class="glaze" cx="' + (x + 37) + '" cy="-560" r="5"/><path class="glaze-line" stroke-width="2.5" d="M' + (x + 37) + ' -556 V-512"/>';
    }
    for (let x = 620; x <= 1300; x += 34) tg += '<path class="' + ((x / 34) % 2 < 1 ? 'glaze' : 'red') + '" d="M' + (x - 14) + ' -348 H' + (x + 14) + ' V-324 Q' + (x + 14) + ' -308 ' + x + ' -308 Q' + (x - 14) + ' -308 ' + (x - 14) + ' -324 Z"/>';
    let buds = '';
    for (let x = 230; x <= 1690; x += 36) {
      const c = Math.sqrt(Math.max(0, 1 - Math.pow((x - 960) / 790, 2))), y = 1000 + 34 * (c - 1);
      buds += ((x / 36) % 2 < 1 ? '<path class="glaze" d="M' + x + ' ' + (y - 16) + ' C' + (x + 9) + ' ' + (y - 8) + ' ' + (x + 10) + ' ' + (y + 6) + ' ' + x + ' ' + (y + 16) + ' C' + (x - 10) + ' ' + (y + 6) + ' ' + (x - 9) + ' ' + (y - 8) + ' ' + x + ' ' + (y - 16) + ' Z"/>' : '<circle class="red" cx="' + x + '" cy="' + (y + 4) + '" r="6"/>');
    }
    const ring = (y, w, k) => { let d = ''; for (let x = 160; x <= 1760; x += 40) { const c = Math.sqrt(Math.max(0, 1 - Math.pow((x - 960) / 800, 2))); d += (d ? ' L' : 'M') + x + ' ' + (y + k * (c - 1)).toFixed(1); } return '<path class="glaze-line" stroke-width="' + w + '" d="' + d + '"/>'; };
    buds += ring(966, 4, 34) + ring(1034, 4, 34) + ring(1042, 2, 34);
    const hR = 'M1272 -624 C1480 -750 1730 -650 1712 -380 C1704 -240 1676 -160 1640 -90';
    const hL = 'M648 -624 C440 -750 190 -650 208 -380 C216 -240 244 -160 280 -90';
    return '<g class="' + id + '-amph"><path class="vbody-line" stroke-width="66" d="' + hR + '"/><path class="vbody-line" stroke-width="66" d="' + hL + '"/>' +
      '<path class="rim" stroke-width="4" d="M1290 -666 C1500 -790 1772 -680 1748 -380 C1740 -230 1712 -150 1676 -80 M630 -666 C420 -790 148 -680 172 -380 C180 -230 208 -150 244 -80"/>' +
      '<clipPath id="' + id + '-amc"><path d="' + body + '"/></clipPath><path class="vbody" d="' + body + '"/>' +
      '<g clip-path="url(#' + id + '-amc)">' + rays + palm + tg + buds +
      '<rect class="glaze" x="0" y="-820" width="1920" height="104"/><rect class="red" x="0" y="-712" width="1920" height="5"/><rect class="glaze" x="0" y="-670" width="1920" height="5"/><rect class="glaze" x="0" y="-508" width="1920" height="6"/>' +
      '<rect class="glaze" x="0" y="-384" width="1920" height="22"/><rect class="glaze" x="0" y="-304" width="1920" height="4"/>' +
      '<rect class="glaze" x="0" y="1180" width="1920" height="6"/><rect class="red" x="0" y="1192" width="1920" height="4"/><rect class="glaze" x="0" y="1202" width="1920" height="3"/>' +
      '<rect class="glaze" x="0" y="1432" width="1920" height="260"/><rect class="red" x="0" y="1528" width="1920" height="6"/><rect class="red" x="0" y="1616" width="1920" height="5"/></g>' +
      '<path class="rim" d="' + body + '"/></g>';
  },
  overlay(id) {
    return '<g clip-path="url(#' + id + '-amc)"><rect x="-100" y="-1300" width="2120" height="3120" fill="url(#' + id + '-grain)"/><rect x="-100" y="-1300" width="2120" height="3120" fill="url(#' + id + '-shade)"/></g>';
  },
  emblem(kind) {
    const cx = 30, cy = -178;
    const pt = (r, a) => (cx + Math.cos(a) * r).toFixed(1) + ' ' + (cy + Math.sin(a) * r).toFixed(1);
    if (kind === 'sun') {
      let s = '';
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; s += '<path class="white" d="M' + pt(13, a - 0.14) + ' L' + pt(36, a) + ' L' + pt(13, a + 0.14) + ' Z"/>'; }
      return s + '<circle class="white" cx="' + cx + '" cy="' + cy + '" r="10"/>';
    }
    if (kind === 'serpent') return '<path class="white-line" stroke-width="6" d="M4 -156 C10 -196 24 -170 30 -178 C38 -190 44 -160 52 -190 C54 -198 58 -202 62 -198"/><circle class="white" cx="62" cy="-199" r="5"/>';
    if (kind === 'star') {
      let d = '';
      for (let i = 0; i < 16; i++) d += (i ? ' L' : 'M') + pt(i % 2 ? 11 : 28, i / 16 * Math.PI * 2 - Math.PI / 2);
      return '<path class="white" d="' + d + ' Z"/>';
    }
    if (kind === 'tripod') return '<path class="white-line" stroke-width="4" d="M16 -152 L30 -196 L44 -152 M30 -196 L30 -156 M20 -168 L40 -168"/><path class="white" d="M14 -200 Q30 -182 46 -200 Z"/>';
    if (kind === 'wheel') { let s = '<circle class="white-line" stroke-width="5" cx="' + cx + '" cy="' + cy + '" r="20"/><circle class="white" cx="' + cx + '" cy="' + cy + '" r="5"/>'; for (let i = 0; i < 4; i++) { const a = i * Math.PI / 4; s += '<path class="white-line" stroke-width="3" d="M' + pt(20, a) + ' L' + pt(20, a + Math.PI) + '"/>'; } return s; }
    if (kind === 'crescent') return '<path class="white" d="M34 -206 A28 28 0 1 0 34 -150 A34 34 0 0 1 34 -206 Z"/>';
    let s = '';
    for (let i = 0; i < 8; i++) s += '<circle class="white" cx="' + (cx + Math.cos(i / 8 * Math.PI * 2) * 26).toFixed(1) + '" cy="' + (cy + Math.sin(i / 8 * Math.PI * 2) * 26).toFixed(1) + '" r="4"/>';
    return s + '<circle class="white" cx="' + cx + '" cy="' + cy + '" r="9"/>';
  },
  LEG: 'M10 0 C14 20 14 44 8 62 C6 80 6 100 4 118 L26 126 C30 128 30 132 26 133 L-10 133 C-12 128 -10 122 -8 118 C-10 104 -18 92 -16 80 C-14 72 -10 66 -10 62 C-16 44 -16 20 -12 0 Z',
  LEGI: 'M2 14 C6 26 6 40 2 52 M-8 60 C-2 64 4 64 8 60 M-9 70 C-3 73 3 73 8 70 M-12 86 C-10 96 -8 106 -6 114 M-8 118 C-2 120 2 120 4 118',
  CRESTS: {
    tail: ['M18 -272 C10 -316 -44 -316 -64 -262 C-56 -248 -50 -234 -44 -222 C-50 -246 -50 -268 -34 -284 C-18 -296 4 -292 12 -270 Z', 'M12 -282 C2 -304 -30 -306 -52 -270', 'M2 -278 C-12 -292 -30 -290 -46 -266 M-52 -258 C-52 -246 -50 -236 -46 -228 M-4 -296 C-20 -300 -36 -294 -50 -280'],
    arc: ['M18 -272 C10 -312 -36 -314 -52 -268 C-46 -264 -40 -266 -34 -272 C-26 -292 -10 -296 4 -288 C10 -284 12 -278 12 -270 Z', 'M10 -284 C0 -302 -26 -304 -44 -272', 'M2 -296 C-14 -300 -30 -294 -42 -280 M-2 -290 C-14 -292 -26 -288 -34 -278'],
    tall: ['M18 -272 C14 -330 -40 -338 -62 -278 C-52 -270 -46 -262 -40 -250 C-44 -276 -36 -300 -18 -306 C0 -308 10 -294 12 -270 Z', 'M12 -290 C4 -320 -32 -326 -54 -282', 'M4 -306 C-14 -318 -38 -312 -54 -290 M0 -298 C-16 -308 -34 -304 -48 -284 M-56 -272 C-52 -264 -48 -256 -44 -250']
  },
  warrior(cls, spear, emblem, kneel, v) {
    v = v || {};
    const lvl = spear === 'level';
    const arm = lvl ? 'M-4 -214 C-18 -222 -30 -230 -36 -226 C-34 -236 -28 -244 -20 -248' : 'M-6 -214 C-20 -206 -30 -198 -32 -194 C-38 -202 -42 -212 -44 -220';
    const sp = lvl
      ? '<path class="glaze" d="M-112 -252 L176 -206 L176 -201 L-112 -247 Z"/><path class="glaze" d="M174 -211 C190 -210 206 -206 216 -201 C206 -197 190 -195 174 -197 Z"/><path class="clay-line" stroke-width="1.2" d="M180 -204 L208 -203"/>'
      : '<path class="glaze" d="M-41.5 -318 L-37 -318 L-47 6 L-51.5 6 Z"/><path class="glaze" d="M-39 -352 C-32 -342 -31 -328 -36 -315 L-42.5 -315 C-47 -328 -45 -342 -39 -352 Z"/><path class="clay-line" stroke-width="1.2" d="M-39 -346 L-39 -320"/>';
    const leg = '<path class="glaze" d="' + this.LEG + '"/><path class="clay-line" stroke-width="1.8" d="' + this.LEGI + '"/>';
    const stand = '<g class="w-lb" transform="translate(-6 -130) rotate(14)">' + leg + '</g><g class="w-lf" transform="translate(6 -130) rotate(-14)">' + leg + '</g>';
    const knee = '<path class="glaze" d="M-4 -92 C14 -82 32 -72 42 -62 C48 -44 44 -24 40 -8 L60 -2 L58 2 L28 2 C30 -16 32 -36 30 -52 C18 -60 4 -68 -8 -78 Z"/>' +
      '<path class="glaze" d="M-10 -90 C-16 -70 -20 -40 -22 -12 C-22 -4 -18 0 -12 0 L-12 2 L-26 2 C-40 2 -60 -2 -80 -4 L-82 -12 C-62 -14 -44 -12 -34 -14 C-30 -40 -26 -66 -22 -88 Z"/>' +
      '<path class="clay-line" stroke-width="2" d="M36 -52 C40 -38 40 -24 38 -12 M-28 -10 C-44 -8 -60 -8 -74 -9 M26 -66 C32 -68 36 -64 38 -60"/>';
    const cr = this.CRESTS[v.crest || 'tail'];
    const cloak = v.cloak ? '<path class="red" d="M-14 -222 C-30 -210 -44 -180 -50 -140 C-54 -120 -56 -104 -54 -92 C-44 -96 -36 -104 -30 -112 C-28 -150 -24 -190 -10 -220 Z"/><path class="glaze-line" stroke-width="1.6" d="M-26 -196 C-36 -170 -42 -140 -44 -110 M-18 -200 C-26 -176 -30 -150 -32 -122"/>' : '';
    let tunic = '<path class="clay-line" stroke-width="1.8" d="M-12 -146 L-14 -124 M0 -148 L0 -121 M12 -148 L13 -121 M22 -148 L25 -123"/>';
    if (v.tunic === 'checks') tunic += '<path class="clay-line" stroke-width="1.4" d="M-22 -140 L28 -140 M-23 -131 L29 -131"/>';
    else if (v.tunic !== 'plain') tunic += '<circle class="clay" cx="-14" cy="-138" r="2.2"/><circle class="clay" cx="6" cy="-140" r="2.2"/><circle class="clay" cx="18" cy="-134" r="2.2"/><circle class="clay" cx="-4" cy="-130" r="2.2"/>';
    let rim = '';
    for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; rim += '<circle class="clay" cx="' + (30 + Math.cos(a) * 55).toFixed(1) + '" cy="' + (-178 + Math.sin(a) * 55).toFixed(1) + '" r="1.4"/>'; }
    const upper = sp + cloak + '<path class="arm" d="' + arm + '"/>' +
      '<path class="clay-line" stroke-width="1.4" d="' + (lvl ? 'M-26 -240 C-22 -236 -18 -236 -14 -238' : 'M-34 -200 C-30 -196 -26 -196 -22 -200') + '"/>' +
      '<path class="glaze" d="M-24 -152 L26 -152 L32 -114 Q4 -108 -26 -114 Z"/>' +
      '<path class="red" d="M-25 -123 Q4 -117 31 -123 L32 -114 Q4 -108 -26 -114 Z"/>' + tunic +
      '<path class="glaze" d="M-22 -150 C-26 -180 -30 -206 -24 -222 C-6 -230 14 -228 26 -218 C28 -200 24 -172 22 -150 Z"/>' +
      '<path class="glaze" d="M6 -232 L30 -234 C32 -222 30 -212 24 -202 C18 -210 10 -220 6 -232 Z"/>' +
      '<path class="clay-line" stroke-width="1.3" d="M12 -228 C16 -220 20 -214 23 -208 M18 -230 C21 -222 24 -216 26 -212 M24 -232 C26 -226 28 -220 28 -214"/>' +
      '<path class="glaze" d="' + cr[0] + '"/><path class="red-line" stroke-width="5" d="' + cr[1] + '"/><path class="clay-line" stroke-width="1.4" d="' + cr[2] + '"/>' +
      '<path class="glaze" d="M-16 -228 C-24 -256 -12 -276 6 -276 C22 -276 30 -262 30 -246 L30 -236 L22 -234 L18 -240 L12 -236 L8 -228 Z"/>' +
      '<path class="clay-line" stroke-width="1.6" d="M14 -251 C17 -255 23 -255 27 -251 C23 -247 17 -247 14 -251 Z"/><circle class="clay" cx="21" cy="-251" r="1.8"/>' +
      '<path class="clay-line" stroke-width="1.5" d="M-12 -262 C-4 -270 10 -272 22 -266 M6 -244 C4 -236 6 -232 10 -230 M-10 -246 C-6 -238 -2 -234 4 -232 M10 -270 L18 -270"/>' +
      '<circle class="glaze" cx="30" cy="-178" r="58"/>' + rim + '<circle class="red-line" stroke-width="5" cx="30" cy="-178" r="49"/><circle class="clay-line" stroke-width="1.4" cx="30" cy="-178" r="43"/>' +
      this.emblem(emblem);
    return '<g class="' + cls + '"><g class="w-legs">' + stand + '</g><g class="w-up">' + upper + '</g>' + (kneel ? '<g class="w-kneel" style="opacity:0">' + knee + '</g>' : '') + '</g>';
  },
  stride(el, ph, amt, spread) {
    if (!el._lb) { el._lb = el.querySelector('.w-lb'); el._lf = el.querySelector('.w-lf'); }
    const sw = Math.sin(ph) * 22;
    const base = 14 + (spread || 0);
    const af = -base + amt * (base - sw), ab = base + amt * (sw - base);
    el._lb.setAttribute('transform', 'translate(-6 -130) rotate(' + ab.toFixed(2) + ')');
    el._lf.setAttribute('transform', 'translate(6 -130) rotate(' + af.toFixed(2) + ')');
    const a = Math.max(Math.abs(af), Math.abs(ab)) * Math.PI / 180;
    return 130 - 133 * Math.cos(a);
  },
  LETTERS: { A: 'M0 28 L9 0 L18 28 M4 17 L14 17', X: 'M0 0 L18 28 M18 0 L0 28', I: 'M9 0 L9 28', L: 'M0 28 L9 0 L18 28', E: 'M16 0 L2 0 L2 28 L16 28 M2 14 L13 14', Y: 'M0 0 L9 13 L18 0 M9 13 L9 28', S: 'M16 0 L2 0 L10 14 L2 28 L16 28', H: 'M2 0 L2 28 M16 0 L16 28 M2 14 L16 14', K: 'M2 0 L2 28 M16 0 L2 14 L16 28', T: 'M0 0 L18 0 M9 0 L9 28', O: 'M9 1 C16 1 18 8 18 14 C18 20 16 27 9 27 C2 27 0 20 0 14 C0 8 2 1 9 1 Z', P: 'M2 28 L2 0 L11 0 C17 0 17 14 11 14 L2 14' },
  inscr(word) {
    return '<text class="inscr" transform="rotate(90)" text-anchor="middle" dy="10">' + word + '</text>';
  },
  greek(word) {
    let d = '';
    const n = word.length, x0 = -n * 13;
    for (let i = 0; i < n; i++) {
      const g = this.LETTERS[word[i]];
      if (g) d += g.replace(/(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)/g, (m, x, y) => (x0 + i * 26 + +x) + ' ' + (+y - 14));
    }
    return '<path class="glaze-line" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="rotate(90)" d="' + d + '"/>';
  },
  ornament() {
    let fan = '';
    for (let j = -4; j <= 4; j++) fan += '<ellipse class="glaze" cx="0" cy="-196" rx="8" ry="36" transform="rotate(' + (j * 17) + ' 0 -156)"/>';
    return '<path class="glaze-line" stroke-width="6" stroke-linecap="round" d="M0 0 V-150"/>' +
      '<path class="glaze-line" stroke-width="6" stroke-linecap="round" d="M0 -20 C-6 -60 -46 -70 -70 -100 C-90 -126 -72 -156 -48 -150 C-28 -144 -32 -120 -50 -122 M0 -20 C6 -60 46 -70 70 -100 C90 -126 72 -156 48 -150 C28 -144 32 -120 50 -122"/>' +
      fan + '<circle class="red" cx="0" cy="-156" r="12"/>' +
      '<path class="glaze" d="M-36 0 C-30 -18 -14 -26 0 -28 C14 -26 30 -18 36 0 Z"/><path class="red" d="M-14 -6 C-10 -14 -4 -16 0 -16 C4 -16 10 -14 14 -6 Z"/>';
  },
  ship(cls) {
    let oars = '', crew = '';
    for (let i = 0; i < 7; i++) { const x = -130 + i * 42; oars += '<line class="glaze-line" stroke-width="5" x1="' + x + '" y1="16" x2="' + (x - 26) + '" y2="66"/>'; }
    for (let i = 0; i < 6; i++) { const x = -120 + i * 46; crew += '<circle class="glaze" cx="' + x + '" cy="-2" r="11"/><circle class="glaze" cx="' + (x + 23) + '" cy="4" r="14"/><circle class="red-line" stroke-width="3" cx="' + (x + 23) + '" cy="4" r="9"/>'; }
    return '<g class="' + cls + '"><g class="' + cls + '-oars">' + oars + '</g>' +
      '<path class="glaze" d="M-200 -10 Q-150 34 -60 36 L150 36 Q196 26 214 -34 L204 -36 Q186 8 150 10 L-160 10 Q-186 4 -200 -10 Z"/>' +
      '<path class="red" d="M-150 18 L150 18 L150 25 L-150 25 Z"/>' +
      '<path class="glaze" d="M214 -34 Q236 -70 214 -86 Q200 -92 198 -78 Q208 -80 210 -70 Q214 -54 204 -36 Z"/>' +
      '<path class="glaze" d="M-196 -6 L-238 20 L-176 16 Z"/>' +
      '<circle class="white" cx="-168" cy="20" r="6"/>' +
      '<rect class="glaze" x="-4" y="-196" width="8" height="210"/>' +
      '<rect class="glaze" x="-112" y="-198" width="224" height="8"/>' +
      '<path class="glaze" d="M-102 -190 H102 L92 -66 H-92 Z"/>' +
      '<path class="red" d="M-99 -160 H99 L98 -148 H-98 Z M-96 -120 H96 L95 -108 H-95 Z"/>' +
      '<path class="clay-line" stroke-width="2.5" d="M-50 -184 V-72 M0 -184 V-72 M50 -184 V-72"/>' + crew + '</g>';
  },
  dolphin() {
    return '<path class="glaze" d="M-50 2 Q-34 -20 8 -17 Q32 -15 46 -4 L60 -16 L56 0 L62 14 L46 5 Q20 15 -20 11 Q-40 9 -50 2 Z"/><path class="glaze" d="M-2 -16 L12 -34 L18 -14 Z"/><path class="glaze" d="M-50 2 L-64 4 L-48 7 Z"/><circle class="white" cx="-38" cy="-2" r="2.5"/><path class="clay-line" stroke-width="1.6" d="M-30 4 Q0 10 36 2"/>';
  },
  horse(cls) {
    const leg = 'M-9 0 L9 0 L7 50 C6 70 8 90 10 104 L17 112 L-3 112 L-2 104 C-4 86 -8 68 -9 50 Z';
    const L = (k, x) => '<g class="lg" data-x="' + x + '" data-k="' + k + '" transform="translate(' + x + ' -112)"><path class="glaze" d="' + leg + '"/></g>';
    return '<g class="' + cls + '">' + L(0, -92) + L(1, 84) +
      '<path class="glaze" d="M-118 -140 C-150 -150 -178 -128 -190 -92 C-172 -110 -150 -122 -126 -122 Z"/>' +
      '<path class="glaze" d="M-120 -130 C-120 -170 -60 -178 0 -172 C50 -168 96 -176 118 -160 C134 -148 128 -112 108 -100 C60 -88 -60 -86 -100 -98 C-120 -104 -122 -116 -120 -130 Z"/>' +
      '<path class="glaze" d="M92 -170 C110 -210 130 -248 160 -262 C176 -268 196 -262 206 -246 L224 -222 C228 -214 222 -206 212 -208 L190 -214 C176 -212 166 -204 150 -186 C138 -170 126 -150 116 -132 Z"/>' +
      '<path class="glaze" d="M166 -260 L170 -286 L180 -262 Z"/>' + L(2, -74) + L(3, 100) +
      '<path class="clay-line" stroke-width="2" d="M152 -256 C132 -246 112 -218 100 -182 M144 -250 C126 -238 110 -212 102 -190 M-40 -160 C-10 -150 30 -150 60 -158 M70 -130 C80 -118 92 -112 104 -110"/>' +
      '<path class="clay-line" stroke-width="1.8" d="M70 -152 C80 -138 86 -122 86 -108 M-88 -152 C-102 -138 -108 -120 -104 -104 M-60 -100 C-20 -94 30 -94 70 -102 M136 -250 C118 -238 104 -214 96 -190 M160 -258 C142 -250 124 -226 112 -200 M214 -224 C210 -218 206 -214 200 -212"/>' +
      '<path class="red-line" stroke-width="3" d="M184 -250 L212 -214 M200 -232 L168 -222 M150 -196 C140 -180 128 -164 118 -150"/>' +
      '<circle class="clay" cx="192" cy="-246" r="3"/><path class="red" d="M70 -170 C90 -180 110 -176 120 -168 L118 -160 C100 -168 86 -170 72 -162 Z"/></g>';
  },
  chariot(id) {
    let spokes = '';
    for (let i = 0; i < 4; i++) { const a = i * Math.PI / 4; spokes += '<line class="glaze-line" stroke-width="6" x1="' + (Math.cos(a) * 52).toFixed(1) + '" y1="' + (Math.sin(a) * 52).toFixed(1) + '" x2="' + (-Math.cos(a) * 52).toFixed(1) + '" y2="' + (-Math.sin(a) * 52).toFixed(1) + '"/>'; }
    const corpse = '<path class="glaze-line" stroke-width="3" d="M-300 -10 C-270 -30 -240 -50 -212 -60"/>' +
      '<g class="' + id + '-corpse"><path class="glaze" d="M-300 -18 C-330 -24 -380 -26 -420 -24 C-450 -30 -490 -32 -520 -26 C-536 -22 -540 -10 -528 -4 C-490 2 -440 4 -400 2 C-360 2 -320 0 -298 -4 Z"/>' +
      '<circle class="glaze" cx="-552" cy="-16" r="18"/><path class="glaze" d="M-562 -30 C-578 -26 -592 -16 -606 -8 C-590 -10 -576 -12 -562 -6 Z"/>' +
      '<path class="red" d="M-470 -28 C-450 -32 -430 -32 -410 -28 L-412 -20 C-430 -24 -450 -24 -468 -20 Z"/>' +
      '<path class="clay-line" stroke-width="2" d="M-380 -14 C-350 -16 -330 -14 -306 -10 M-500 -16 C-480 -12 -460 -10 -440 -12"/>' +
      '<path class="arm" d="M-500 -20 C-520 -40 -540 -46 -566 -40"/></g>';
    return '<g class="' + id + '-h0" transform="translate(132 -8)">' + this.horse('') + '</g>' + corpse +
      '<g transform="translate(-205 -64) scale(0.88)">' + this.warrior('', 'up', 'sun', false, { crest: 'tall', cloak: true, tunic: 'checks' }) + '</g>' +
      '<path class="glaze" d="M-268 -148 C-250 -168 -176 -168 -150 -148 L-146 -66 L-272 -66 Z"/>' +
      '<path class="clay-line" stroke-width="2" d="M-262 -140 C-240 -156 -184 -156 -158 -140 M-262 -118 L-152 -118"/>' +
      '<path class="red" d="M-266 -110 L-150 -110 L-150 -102 L-266 -102 Z"/>' +
      '<path class="glaze-line" stroke-width="8" d="M-150 -96 C-60 -110 20 -128 70 -140"/>' +
      '<g class="' + id + '-wheel"><circle class="glaze-line" stroke-width="10" cx="0" cy="0" r="56"/>' + spokes + '<circle class="glaze" cx="0" cy="0" r="12"/><circle class="clay-line" stroke-width="2" cx="0" cy="0" r="46"/></g>' +
      '<g class="' + id + '-h1">' + this.horse('') + '</g>' +
      '<path class="glaze-line" stroke-width="2.5" d="M-178 -196 C-60 -204 90 -216 200 -222"/>';
  },
  couch(id) {
    let stripes = '';
    for (let x = -20; x < 320; x += 26) stripes += '<path class="white-line" stroke-width="2" d="M' + x + ' -170 L' + (x + 8) + ' -152"/>';
    return '<path class="glaze" d="M-12 -18 C30 -32 130 -36 220 -30 C242 -28 252 -20 250 -12 C248 -4 230 -2 212 -4 C130 -6 50 -4 -12 -8 Z"/><circle class="glaze" cx="-28" cy="-16" r="15"/>' +
      '<path class="red" d="M150 -30 C170 -32 186 -32 200 -30 L200 -8 C186 -8 170 -8 150 -8 Z"/><path class="clay-line" stroke-width="2" d="M10 -14 C50 -20 100 -22 146 -20 M200 -20 C214 -20 228 -18 240 -14 M-36 -24 C-30 -30 -22 -30 -18 -26"/>' +
      '<path class="glaze" d="M-30 -132 L-16 -132 L-12 -40 L-4 -30 L-4 0 L-26 0 L-26 -30 L-34 -40 Z"/><path class="glaze" d="M296 -132 L310 -132 L314 -40 L322 -30 L322 0 L300 0 L300 -30 L292 -40 Z"/>' +
      '<path class="glaze" d="M-40 -152 L332 -152 L332 -132 L-40 -132 Z"/>' +
      '<path class="red" d="M-36 -172 C40 -180 240 -180 326 -172 L326 -152 L-36 -152 Z"/>' + stripes +
      '<path class="glaze" d="M282 -176 C296 -214 330 -210 336 -176 Z"/><path class="clay-line" stroke-width="2" d="M292 -186 C304 -200 322 -200 330 -186"/>' +
      '<path class="glaze" d="M42 -176 L18 -182 L14 -172 L42 -170 Z"/>' +
      '<path class="red" d="M40 -170 C70 -196 150 -208 222 -202 C242 -200 258 -190 264 -176 L264 -170 L40 -170 Z"/>' +
      '<path class="clay-line" stroke-width="2" d="M66 -180 C110 -194 170 -200 226 -194 M84 -174 C130 -186 180 -190 240 -184 M120 -196 C140 -186 150 -178 156 -170 M180 -202 C196 -190 204 -180 208 -170"/>' +
      '<path class="glaze" d="M204 -176 C198 -206 200 -240 212 -262 C222 -276 240 -280 256 -276 C268 -272 272 -258 270 -244 C266 -220 262 -196 262 -176 Z"/>' +
      '<path class="clay-line" stroke-width="1.8" d="M214 -246 C224 -238 238 -238 248 -246 M231 -236 L231 -204 M220 -218 C228 -214 236 -214 242 -218"/>' +
      '<path class="red" d="M250 -276 C266 -272 278 -256 276 -234 C272 -210 270 -192 272 -174 L252 -176 C254 -200 256 -232 250 -276 Z"/>' +
      '<path class="clay-line" stroke-width="1.6" d="M260 -262 C266 -244 264 -214 262 -186"/>' +
      '<path class="glaze" d="M228 -284 L248 -284 L246 -270 L230 -270 Z"/>' +
      '<g class="' + id + '-arm" transform="translate(214 -262)"><path class="arm" d="M0 0 C-14 16 -24 32 -26 50"/><circle class="glaze" cx="-26" cy="52" r="7"/></g>' +
      '<circle class="glaze" cx="238" cy="-298" r="19"/>' +
      '<path class="glaze" d="M222 -292 C214 -282 214 -270 222 -262 C228 -270 232 -282 232 -290 Z"/>' +
      '<path class="glaze" d="M242 -316 C260 -314 266 -296 260 -274 C256 -288 250 -302 240 -308 Z"/>' +
      '<path class="clay-line" stroke-width="1.4" d="M224 -300 C226 -302.5 230 -302.5 232 -300 C230 -298 226 -298 224 -300 Z"/><circle class="clay" cx="228" cy="-300" r="1.3"/>' +
      '<path class="clay-line" stroke-width="1.2" d="M220 -280 C222 -274 224 -270 226 -266"/>' +
      '<path class="red-line" stroke-width="4" d="M222 -308 C232 -318 252 -318 260 -306"/>' +
      '<path class="glaze" d="M42 -176 L18 -182 L14 -172 L42 -170 Z"/>';
  },
  priam(id) {
    let dots = '';
    for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) dots += '<circle class="clay" cx="' + (-30 + c * 18 + (r % 2) * 9) + '" cy="' + (-96 + r * 22) + '" r="2.4"/>';
    return '<path class="glaze-line" stroke-width="6" d="M-34 -300 L-46 0"/>' +
      '<path class="glaze" d="M-46 0 C-50 -60 -46 -130 -38 -176 C-30 -212 -12 -230 6 -232 C22 -230 32 -214 34 -194 C38 -140 40 -70 46 0 Z"/>' +
      '<path class="red" d="M-42 -150 C-20 -170 10 -186 32 -188 L34 -164 C10 -160 -14 -140 -40 -110 Z"/>' + dots +
      '<path class="clay-line" stroke-width="2" d="M-44 -14 L44 -14 M-44 -22 L44 -22"/>' +
      '<path class="clay-line" stroke-width="1.6" d="M-22 -150 C-26 -110 -28 -60 -30 -28 M10 -170 C12 -120 16 -70 18 -28 M-6 -176 C-6 -130 -4 -80 -4 -28"/><path class="red" d="M-46 -10 L46 -10 L46 -2 L-46 -2 Z"/>' +
      '<g class="' + id + '-bow"><circle class="glaze" cx="14" cy="-252" r="20"/>' +
      '<path class="white" d="M-6 -262 C0 -278 26 -278 34 -262 C22 -268 8 -268 -6 -262 Z"/>' +
      '<path class="white" d="M22 -246 C38 -232 38 -212 28 -196 C22 -212 16 -230 12 -242 Z"/>' +
      '<path class="clay-line" stroke-width="1.6" d="M18 -258 C21 -262 27 -262 30 -258 C27 -254 21 -254 18 -258 Z"/>' +
      '<path class="arm" d="M10 -214 C30 -204 50 -196 66 -198 C80 -200 92 -206 100 -212"/><circle class="glaze" cx="102" cy="-213" r="7"/></g>';
  },
  world(kit, id) {
    const items = [];
    let sd = 11;
    const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    const row = (r, x0, x1) => {
      const y = 700 - (r + 1) * 40 + 2;
      let x = x0 - rnd() * 50;
      while (x < x1) {
        const w0 = 58 + rnd() * 62;
        const a = Math.max(x + 1.5, x0), b = Math.min(x + w0 - 1.5, x1);
        if (b - a > 10) items.push({ c: (a + b) / 2, y, w: b - a, h: 37, ts: 12.0 + r * 0.28 + (a - 560) / 880 * 0.15 });
        x += w0;
      }
    };
    for (let r = 0; r < 5; r++) row(r, 560, 1440);
    for (let r = 5; r < 8; r++) { row(r, 560, 720); row(r, 1280, 1440); }
    for (let x = 740; x < 1270; x += 60) items.push({ c: x + 15, y: 480, w: 30, h: 24, ts: 12.0 + 5 * 0.28 + (x - 560) / 880 * 0.15 });
    [560, 1280].forEach(x0 => { for (let x = x0 + 6; x < x0 + 160; x += 40) items.push({ c: x + 11, y: 362, w: 22, h: 20, ts: 12.0 + 8 * 0.28 + (x - 560) / 880 * 0.15 }); });
    let c = '';
    this.SHIPS.forEach((u, i) => { c += '<g class="' + id + '-s' + i + '" style="opacity:0">' + this.ship(id + '-hull' + i) + '</g>'; });
    this.DOLPHINS.forEach((u, i) => { c += '<g class="' + id + '-d' + i + '" style="opacity:0">' + this.dolphin() + '</g>'; });
    c += '<path class="sea ' + id + '-w1" d="M0 0"/><path class="sea ' + id + '-w2" d="M0 0" style="opacity:.7"/>';
    items.forEach(s => { c += '<rect class="glaze ' + id + '-st" x="' + (-s.w / 2) + '" y="' + s.y + '" width="' + s.w + '" height="' + s.h + '" rx="2" style="opacity:0"/>'; });
    c += '<path class="clay ' + id + '-gate" style="opacity:0" d="M-54 700 V626 Q0 572 54 626 V700 Z"/>';
    this.FIRES.forEach(() => { c += '<g class="' + id + '-fire" style="opacity:0"><path class="red" d="' + this.FLAME + '"/></g>'; });
    c += '<g class="' + id + '-hero" style="opacity:0">' + this.warrior('', 'up', 'star', false, { crest: 'tall', tunic: 'dots' }) + '</g>';
    this.MEN.forEach((u, i) => { c += '<g class="' + id + '-m' + i + '" style="opacity:0">' + this.warrior('', 'up', this.MEN_EMBLEMS[i], false, this.MEN_LOOKS[i]) + '</g>'; });
    c += '<g class="' + id + '-al" style="opacity:0">' + this.warrior('', 'level', 'sun', false, { crest: 'tall', cloak: true, tunic: 'checks' }) + '</g><g class="' + id + '-hr" style="opacity:0">' + this.warrior('', 'level', 'serpent', true, { crest: 'tail', cloak: true, tunic: 'dots' }) + '</g>';
    let burst = '';
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + 0.3; burst += '<line class="glaze-line" stroke-width="6" x1="' + (Math.cos(a) * 34).toFixed(1) + '" y1="' + (Math.sin(a) * 34).toFixed(1) + '" x2="' + (Math.cos(a) * 72).toFixed(1) + '" y2="' + (Math.sin(a) * 72).toFixed(1) + '"/>'; }
    c += '<g class="' + id + '-burst" style="opacity:0">' + burst + '</g>';
    c += '<g class="' + id + '-ia" style="opacity:0">' + this.inscr(this.NAMES[0]) + '</g><g class="' + id + '-ih" style="opacity:0">' + this.inscr(this.NAMES[1]) + '</g><g class="' + id + '-ik" style="opacity:0">' + this.greek('KALOS') + '</g>';
    this.ORNAMENTS.forEach((u, i) => { c += '<g class="' + id + '-o' + i + '" style="opacity:0">' + this.ornament() + '</g>'; });
    c += '<g class="' + id + '-chariot" style="opacity:0">' + this.chariot(id) + '</g>';
    c += '<g class="' + id + '-couch" style="opacity:0">' + this.couch(id) + '</g><g class="' + id + '-priam" style="opacity:0">' + this.priam(id) + '</g>';
    c += '<g class="' + id + '-ip" style="opacity:0">' + this.inscr(this.NAMES[2]) + '</g><g class="' + id + '-ic" style="opacity:0">' + this.inscr(this.NAMES[0]) + '</g>';
    kit.stage.append(kit.h('<div class="ground">' + this.band(id, c, true) + '</div>'));
    const q = s => kit.stage.querySelector('.' + id + '-' + s);
    const qa = s => Array.from(kit.stage.querySelectorAll(s));
    return {
      items, t: qa('.' + id + '-rowt > g'), b: qa('.' + id + '-rowb > g'), g: qa('.' + id + '-rowg > g'), l: qa('.' + id + '-rowl > g'), grains: qa('pattern'),
      w1: q('w1'), w2: q('w2'), ships: this.SHIPS.map((u, i) => q('s' + i)), oars: this.SHIPS.map((u, i) => q('hull' + i + '-oars')),
      dol: this.DOLPHINS.map((u, i) => q('d' + i)), hero: q('hero'), men: this.MEN.map((u, i) => q('m' + i)),
      al: q('al'), hr: q('hr'), burst: q('burst'), ia: q('ia'), ih: q('ih'), ik: q('ik'), orn: this.ORNAMENTS.map((u, i) => q('o' + i)),
      hrUp: q('hr').querySelector('.w-up'), hrLegs: q('hr').querySelector('.w-legs'), hrKnee: q('hr').querySelector('.w-kneel'),
      stones: qa('.' + id + '-st'), gate: q('gate'), fires: qa('.' + id + '-fire'),
      chariot: q('chariot'), legs: qa('.' + id + '-chariot .lg'), h0: q('h0'), h1: q('h1'), wheel: q('wheel'), corpse: q('corpse'),
      couch: q('couch'), priam: q('priam'), bow: q('bow'), carm: q('arm'), ip: q('ip'), ic: q('ic'),
    };
  },
  wrap(u) { const C = 2 * Math.PI * this.R; return ((u + C / 2) % C + C) % C - C / 2; },
  place(el, u, y, sx, sy, op, rot) {
    const th = this.wrap(u) / this.R, c = Math.cos(th);
    if (c <= 0.02 || op === 0) { el.style.opacity = 0; return 0; }
    el.style.opacity = op == null ? 1 : op;
    el.setAttribute('transform', 'translate(' + (this.CX + this.R * Math.sin(th)).toFixed(2) + ' ' + this.cy(y, c).toFixed(2) + ')' + (rot ? ' rotate(' + rot.toFixed(3) + ')' : '') + ' scale(' + (sx * c).toFixed(4) + ' ' + sy.toFixed(4) + ')');
    return c;
  },
  waves(phase, y, rot) {
    const p = [];
    for (let u = 620; u <= 2000; u += 12) {
      const th = this.wrap(u - rot) / this.R, c = Math.cos(th);
      if (c <= 0) continue;
      p.push((this.CX + this.R * Math.sin(th)).toFixed(1) + ' ' + this.cy(y - 11 * Math.sin(2 * Math.PI * (u - phase) / 80), c).toFixed(1));
    }
    return p.length > 1 ? 'M' + p.join(' L') : 'M0 0';
  },
  turn(w, rot) {
    const ph = ((rot % 40) + 40) % 40;
    [[w.b, 744], [w.g, 280]].forEach(([els, y]) => els.forEach((g, i) => {
      const th = (i * 40 - ph - 1420) / this.R, c = Math.cos(th);
      if (c <= 0.02) { g.style.opacity = 0; return; }
      g.style.opacity = 1;
      g.setAttribute('transform', 'translate(' + (this.CX + this.R * Math.sin(th)).toFixed(2) + ' ' + this.cy(y, c).toFixed(2) + ') scale(' + c.toFixed(4) + ' 1)');
    }));
    const gx = -(((rot % 160) + 160) % 160);
    for (const p of w.grains) p.setAttribute('patternTransform', 'translate(' + gx.toFixed(2) + ' 0)');
  },
  frame(kit, w, T) {
    const { seg, eo, eio, eob, lerp } = kit;
    const rot = this.rot(T);
    const P = (el, u, y, sx, sy, op, r) => this.place(el, u - rot, y, sx, sy, op, r);
    const win = (a, b) => (T >= a && T <= b ? 1 : 0);
    const br = 1 + Math.sin(T * Math.PI * 2 / 3.2) * 0.012;
    const sh = 1 - seg(T, 11.15, 11.65);
    this.SHIPS.forEach((u0, i) => {
      const a = T * Math.PI * 2 / 2.4 + i * 1.7;
      P(w.ships[i], u0 - 20 * T, 640 + Math.sin(a) * 6, 1, 1, sh, Math.sin(a + 0.9) * 1.6);
      w.oars[i].setAttribute('transform', 'translate(0 16) skewX(' + (Math.sin(T * Math.PI * 2 / 1.3 + i * 1.7) * 22).toFixed(2) + ') translate(0 -16)');
    });
    this.DOLPHINS.forEach((u0, i) => {
      const p = ((T + i * 1.1) % 2.6) / 2.6;
      const r = Math.atan2(100 * Math.PI * Math.cos(Math.PI * p), 180) * 180 / Math.PI;
      P(w.dol[i], u0 - 20 * T - 180 * p, 690 - Math.sin(Math.PI * p) * 100, 1, 1, sh * Math.min(1, Math.sin(Math.PI * p) * 3), r);
    });
    const ph = -34 * T;
    w.w1.setAttribute('d', sh ? this.waves(ph, 668, rot) : 'M0 0');
    w.w2.setAttribute('d', sh ? this.waves(ph + 30, 704, rot) : 'M0 0');
    const wv = win(0, 19);
    w.items.forEach((s, i) => {
      const p = seg(T, s.ts, s.ts + 0.35);
      P(w.stones[i], this.WC + s.c - 1000, lerp(-16, 0, eob(p, 1.7)), 1, 1, wv * Math.min(1, p * 4));
    });
    P(w.gate, this.WC - 40, 0, 1, 1, wv * eo(seg(T, 12.5, 12.9)));
    w.fires.forEach((g, i) => {
      const a = T * Math.PI * 2 / 0.9 + i * 1.3;
      const s = eob(seg(T, 14.5 + i * 0.15, 15.0 + i * 0.15), 1.6);
      P(g, this.WC + this.FIRES[i] - 1000, 504, Math.max(0.001, s * (1 - 0.06 * Math.sin(a + 0.5))), Math.max(0.001, s * (1 + 0.14 * Math.sin(a))), s > 0 ? wv : 0);
    });
    P(w.hero, 0, 704, 1.1, 1.1 * br, win(0, 6.5));
    P(w.ik, 150, 450, 1, 1, win(0, 6.5));
    w.orn.forEach((el, i) => P(el, this.ORNAMENTS[i], 704, 1.25, 1.25, i ? 1 - seg(T, 21.5, 22.0) : win(0, 6.7)));
    const walking = T > 17.6 && T < 23, mv = 80 * Math.max(0, Math.min(T, 23) - 17.6);
    const mamt = seg(T, 17.4, 17.8) * (1 - seg(T, 22.6, 23));
    this.MEN.forEach((u0, i) => {
      const dy = this.stride(w.men[i], (T - 0.25) * Math.PI * 2, mamt) * 1.05;
      P(w.men[i], u0 + mv, 704 + dy, 1.05, 1.05, 1 - seg(T, 21.5, 22.0), mamt * 2);
    });
    this.stride(w.hero, 0, 0);
    const t = T - 22, dv = (T < 5.6 || (T > 21.7 && T < 28.6)) ? 1 : 0;
    const walk = eio(seg(t, 0.2, 2.2)), a1 = eo(seg(t, 2.2, 2.45)), b1 = eo(seg(t, 2.45, 2.65)), c1 = eob(seg(t, 2.65, 3.25), 1.6), d1 = eio(seg(t, 3.4, 6));
    const base = 600 * (1 - walk) + 22 * a1 - 102 * b1;
    const L = this.DC - 170 - (base - 26 * c1 - 12 * d1), R = this.DC + 170 + (base + 34 * c1);
    const wamt = Math.min(1, Math.sin(Math.PI * walk) * 2.5);
    const dyA = this.stride(w.al, (t - 0.25) * Math.PI * 2, wamt, 10 * b1 * (1 - d1 * 0.3)) * 1.1;
    const dyH = this.stride(w.hr, (t - 0.25) * Math.PI * 2 + Math.PI, wamt, 6 * b1) * 1.1;
    const bob = 0;
    const k = t < 2.65 ? 0 : 1 - eo(seg(t, 2.65, 2.95));
    const sx = 1 - 0.08 * k, sy = (1 + 0.06 * k) * br;
    const kp = eo(seg(t, 2.75, 3.3));
    w.hrUp.setAttribute('transform', 'translate(0 ' + (44 * kp).toFixed(2) + ') rotate(' + (-7 * kp).toFixed(2) + ' 0 -120)');
    w.hrLegs.style.opacity = kp < 0.3 ? 1 : 0;
    w.hrKnee.style.opacity = kp < 0.3 ? 0 : 1;
    P(w.al, L, 704 + dyA, 1.1 * sx, 1.1 * sy, dv);
    P(w.hr, R, 704 + (kp < 0.3 ? dyH : 0), -1.1 * sx, 1.1 * sy, dv);
    const io = seg(t, 0.6, 1.2) * dv;
    P(w.ia, L - 152, 530 + bob, 1, 1, io);
    P(w.ih, R + 156, 560 + bob + 30 * kp, 1, 1, io);
    const bp = seg(t, 2.65, 3.2), bs = lerp(0.6, 1.3, eo(bp));
    P(w.burst, (L + R) / 2, 518, bs, bs, t < 2.65 ? 0 : (1 - eo(bp)) * dv);
    if (T > 26.6) {
      const cu = 6920 + Math.max(0, Math.min(780, rot - 6880));
      const gal = seg(T, 27.4, 28.0) * (1 - seg(T, 32.8, 33.4));
      const f = T * Math.PI * 2 * 2;
      w.legs.forEach(g => {
        const kk = +g.getAttribute('data-k'), x = g.getAttribute('data-x');
        const ang = gal * (kk % 2 ? 30 * Math.sin(f + (kk > 1 ? 0.5 : 0)) : -28 * Math.sin(f + 1.6 + (kk > 1 ? 0.5 : 0)));
        g.setAttribute('transform', 'translate(' + x + ' -112) rotate(' + ang.toFixed(2) + ')');
      });
      const hb = -gal * 8 * Math.abs(Math.sin(f));
      w.h1.setAttribute('transform', 'translate(0 ' + hb.toFixed(2) + ')');
      w.h0.setAttribute('transform', 'translate(132 ' + (-8 - gal * 8 * Math.abs(Math.sin(f + 0.6))).toFixed(2) + ')');
      w.wheel.setAttribute('transform', 'translate(-210 -62) rotate(' + ((cu - 6920) / 61 * 57.3).toFixed(1) + ')');
      w.corpse.setAttribute('transform', 'translate(0 ' + (gal * 3 * Math.sin(f * 1.3)).toFixed(2) + ')');
      P(w.chariot, cu, 704, 1, 1, seg(T, 27.1, 27.5));
    } else w.chariot.style.opacity = 0;
    if (T > 33) {
      const ca = seg(T, 33.4, 33.8); P(w.couch, this.PC - 60, 704, 1.1, 1.1, ca);
      const pw = eio(seg(T, 34.6, 37.4));
      const pb = (pw > 0 && pw < 1) ? -Math.abs(Math.sin(T * Math.PI * 1.6)) * 6 : 0;
      const pu = this.PC - 520 + 290 * pw;
      P(w.priam, pu, 704 + pb, 1.1, 1.1, ca);
      w.bow.setAttribute('transform', 'rotate(' + (16 * eo(seg(T, 36.8, 38.2))).toFixed(2) + ' 0 -176)');
      w.carm.setAttribute('transform', 'translate(214 -262) rotate(' + (52 * eio(seg(T, 38.0, 39.4))).toFixed(2) + ')');
      const ii = seg(T, 35.0, 35.6);
      P(w.ip, pu - 110, 520 + pb, 1, 1, ii);
      P(w.ic, this.PC - 60 + 400, 470, 1, 1, ii);
    } else { w.couch.style.opacity = 0; w.priam.style.opacity = 0; w.ip.style.opacity = 0; w.ic.style.opacity = 0; }
    this.turn(w, rot);
  },
  caption(kit, cls, text, top) {
    const w = kit.h('<div class="words cap-wrap" style="top:' + (top || 934) + 'px"><p class="' + cls + '"></p></div>');
    w.firstChild.textContent = text;
    kit.stage.append(w);
    return w.firstChild;
  },
  capRender(kit, el, t, tIn, tOut) {
    if (t < tOut) kit.TextFx.fadeFromRight(el, t, tIn);
    else kit.TextFx.fadeOutLeft(el, t, tOut);
  },
};
