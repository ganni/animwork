// Episode 1, scene 11, "The daughter", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js), the people
// of iliad/ep1 (people.js, people_fine.js, cast.js) and their moving bodies (bodies.js), and timed by its narration (window.CUES, from
// iliad/ep1/voice.mjs 11).
//
//   It begins with the last picture of scene 10 (3D, window.LAST): the light goes out of it, he is a black shape, the clay comes up behind him,
//   and he is a picture on the vase. The lines of his sea run on round the vase, and sink, and are the sea on which Odysseus' ship comes in.
//   The old man lets his staff fall: he needs both arms. His prayer goes round the vase as the smoke of the altar, into the night, where
//   Apollo still sits as we left him in scene 5. He puts his last arrow back, and the night is taken off the vase as it was brushed on.
//   Then past the king's empty throne to Achilles. The battle he longs for is only scratched, as all that isn't there.
//   u 0 the shore   SH the ship   C father and daughter   ALT the altar   AP Apollo   AS the empty assembly   AC Achilles
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, END = NOW(CUES.at(-1).end);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180, setT = (el, s) => el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b));
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), on = (t, a, b) => t >= a && t < b;

// ---------------------------------------------------------------- when things happen (the words inside a sentence: from the pauses in the voice)
const T = { drain: 0.1, home: 3.03, comes: 5.1, puts: 5.78, goes: 6.3, arms: 7.45, lifts: 10.55, prays: 11.84, smoke: 12.34, hears: 14.02, back: 14.89, over: 16.24, still: 18.93, on: 20.0, sits: 23.05, eats: 25.16, longs: 26.8, end: CUES.at(-1).end };
NOW.all(T, []);                                                        // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who is where
const SH = 1090, BEACH = 1450, C = 1985, ALT = 2200, OX = 2392, TREE = 2520, N0 = 2640, AP = 2850, PY = [3125, 3270], AS = 3860, AC = 5360, Z = 1.06;
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));
const at = (u, y, rot) => { const th = clamp((u - rot) / V.R, -1.5, 1.5); return n1(V.CX + V.R * Math.sin(th)) + ' ' + n1(V.cy(y, Math.cos(th))); };
const put = (u, y, sx, sy, rot, svg, r = 0, op = 1) => { const c = Math.cos(clamp((u - rot) / V.R, -1.5, 1.5)); return '<g transform="translate(' + at(u, y, rot) + ')' + (r ? ' rotate(' + n1(r) + ')' : '') + ' scale(' + (sx * c).toFixed(4) + ' ' + sy.toFixed(4) + ')"' + (op < 1 ? ' opacity="' + op.toFixed(3) + '"' : '') + '>' + svg + '</g>'; };

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round', GOLD = '#EBC27A', WASH = '#A87A2C';
const hand2 = (c, a, e, b, w, list, white) => list.map((h) => CAST.arm(c + '-' + h, a, e, b, w, h, white)).join('');
const GHOST = '<filter id="s11-ghost" filterUnits="userSpaceOnUse" x="-260" y="-420" width="520" height="460" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="4.4" result="a"/><feMorphology in="a" operator="erode" radius="3.4" result="b"/>' +
  '<feComposite in="a" in2="b" operator="out" result="c"/><feFlood flood-color="#17110E"/><feComposite in2="c" operator="in"/></filter>';

// ================================================================ the shore of scene 10, painted: its picture is 1920 x 1080 and fills the frieze between its borders
const SC = 2.8, YC = 500, shU = (x) => (x - 960) / SC, shY = (y) => YC + (y - 540) / SC;
const trace = (d) => d.replace(/(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/g, (_, x, y) => (1000 + x / 3).toFixed(1) + ' ' + (540 + y / 3).toFixed(1));       // (the lines of scene 9's last picture, traced from a piece six times as large)
const HIM = {
  cloak: trace('M475,610 C500,600 560,612 620,650 C690,690 740,700 766,712 L766,800 C660,812 400,820 262,800 C236,790 244,756 276,742 C310,722 350,690 384,706 C410,716 432,716 436,700 C428,668 440,650 474,652 Z'),
  black: ['M530,300 C490,312 472,340 482,366 C492,384 512,392 524,386 L540,340 Z', 'M876,692 C900,712 922,706 926,716 C924,730 890,740 852,752 Z', 'M816,410 C840,400 868,420 876,446 C874,474 862,488 850,492 C846,474 836,470 826,480 C812,470 810,440 816,410 Z',
    'M520,380 C516,460 526,540 536,600 C534,630 600,640 690,684 C740,712 766,740 768,796 L846,790 C856,752 868,716 884,644 C912,600 928,578 936,582 C966,618 990,680 994,750 C1030,760 1090,762 1112,744 C1100,728 1060,722 1048,704 C1036,640 1016,560 1000,506 C1004,470 1000,440 972,434 C930,436 880,470 846,512 L812,540 C806,500 808,450 820,412 L862,404 C910,418 960,430 978,432 L992,440 C1000,470 1004,490 1008,506 C1026,494 1036,470 1032,444 C1028,410 1020,384 1000,376 C960,372 910,356 886,340 C866,316 836,302 796,300 L770,290 L600,300 Z'].map(trace),
  hair: trace('M724,122 C770,124 796,160 800,214 C802,250 798,276 786,290 C764,296 752,330 738,372 C724,420 690,500 640,516 C590,520 550,500 540,470 C520,420 520,330 536,296 C570,274 610,236 632,196 C650,150 684,122 724,122 Z'),
};
const him = () => fill(HIM.cloak, 'red', 'stroke:#17110E;stroke-width:2') + line(trace('M490,640 C520,690 480,750 440,790 M560,650 C590,700 580,760 560,800 M650,690 C672,730 676,770 668,800 M370,720 C370,750 340,780 316,796'), 1.6, 'clay-line') + HIM.black.map((d) => fill(d)).join('') +
  line(trace('M536,598 C620,606 720,606 800,600 M560,420 C556,480 560,540 566,594 M740,330 C752,420 748,520 744,600 M640,520 C646,550 646,580 642,600 M790,306 C800,340 806,380 812,410 M600,610 C640,640 690,660 730,690 M800,606 C790,660 800,730 806,784 M860,560 C850,620 836,700 836,770 M1000,506 C990,540 960,570 936,582 M892,350 C884,366 876,384 872,402'), 1.7, 'clay-line') +
  fill(HIM.hair, '', 'fill:#F2D384;stroke:#17110E;stroke-width:2.2') + line(trace('M700,136 C650,220 580,300 566,470 M724,130 C690,230 620,330 608,500 M748,136 C740,230 680,340 652,500 M772,154 C776,230 730,310 700,430'), 1.5) + line(trace('M656,190 C690,160 750,160 796,196'), 4.2, 'red-line');
const farShips = () => { let s = fill('M0 512 L60 496 L130 500 L210 512 L640 524 L640 530 L0 530 Z', '', 'fill:' + WASH); for (let i = 0; i < 11; i++) { const x = 96 + i * 50; s += fill('M' + x + ' 512 Q' + (x + 8) + ' 525 ' + (x + 22) + ' 525 L' + (x + 46) + ' 525 Q' + (x + 58) + ' 518 ' + (x + 61) + ' 503 L' + (x + 57) + ' 504 Q' + (x + 50) + ' 515 ' + (x + 40) + ' 515 L' + (x + 16) + ' 515 Q' + (x + 6) + ' 514 ' + x + ' 512 Z'); if (i % 3 === 1) s += line('M' + (x + 32) + ' 515 V464 M' + (x + 32) + ' 466 L' + (x + 2) + ' 513 M' + (x + 32) + ' 466 L' + (x + 60) + ' 505', 2.4); } return s; };
const onShore = (cx, svg, rot) => put(shU(cx), YC, 1 / SC, 1 / SC, rot, '<g transform="translate(' + -cx + ' -540)">' + svg + '</g>');
const SHIPS = farShips(), ISLES = fill('M1330 530 L1410 500 L1500 490 L1530 470 L1570 474 L1640 500 L1730 506 L1810 496 L1920 500 L1920 530 Z', '', 'fill:' + WASH), HIMSELF = him();
// The lines of the sea: [y, height, length of the waves, their speed, width, where the line ends: 0 for the two that run on to the ship]
const WAVES = [[530, 0, 90, 0, 3.4, 430], [566, 5, 90, 14, 2.6, 520], [628, 26, 330, 22, 7, 0], [668, 9, 120, -18, 4, 640], [702, 7, 96, 12, 3.4, 0], [736, 5, 80, -9, 3.4, 720], [764, 0, 90, 0, 4.5, 860]];
function sea(t, rot, half) {
  let s = ''; const from = Math.max(-760, rot - half - 60);
  WAVES.forEach(([y0, h, len, v, wd, stop], k) => {
    const to = Math.min(stop || BEACH + (k === 4 ? 26 : 0), rot + half + 60), low = k === 2 ? 684 : k === 4 ? 698 : k === 6 ? 712 : 692; if (to <= from) return;
    const y = (u) => { const p = eio(seg(u, 330, 940)), a = shY(y0) - h / SC * Math.abs(Math.sin(Math.PI * (u * SC - v * t - k * 41) / len)) ** 0.7 + (k === 6 ? 1.6 * Math.sin(u / 60) : 0), b = stop ? low : low - 10 * Math.sin(2 * Math.PI * (u - 30 * t - (k === 4 ? 27 : 0)) / 80); return lerp(a, b, p); };
    for (let a = from; a < to; a += 72) { const b = Math.min(to, a + 72), w = lerp(wd / SC, stop ? 1.2 : k === 2 ? 4.6 : 3.6, eio(seg(a, 330, 940))) * (stop ? 1 - 0.7 * seg(a, stop - 200, stop) : 1); let d = ''; for (let u = a; u <= b + 0.1; u += 4) d += (d ? ' L' : 'M') + at(u, y(u), rot); if (!stop && a > 640) s += '<path class="clay-line" stroke-width="' + n1(w + 4.4) + '" d="' + d + '"/>'; s += line(d, n1(w)); }
  });
  return s;
}

// ================================================================ the ship of Odysseus (red cheeks, 2.637; the sail it has in scene 14), and who stands in its bow
const YOUNG = (o) => CAST.chryseis(o).replace('<g class="open">', '<g class="low" style="opacity:0">' + line('M8.6 -28.9 C13.5 -24.6 21.7 -24.6 25.5 -29.2 M13.4 -26 l-1.2 3 M17.6 -25.2 v3.2 M21.8 -26.2 l1.2 2.8', 1.9) + '</g><g class="open">');      // (she can shut her eyes)
const ABOARD = '<g transform="translate(-52 0)">' + CAST.odysseus() + '</g><g transform="translate(46 0) scale(1.05)">' + CAST.chryseis() + '</g>';
const sails = (t) => { const r = Math.max(0, NOW(5.2) - t); return SH - 66 * (r > 0.8 ? r - 0.4 : r * r / 1.6); };

// ================================================================ the altar, the ox with its ribbons (1.447), Apollo's laurel
const altar = () => fill('M-62 0 H62 V-13 H50 V-94 H60 C70 -94 70 -112 58 -112 H-58 C-70 -112 -70 -94 -60 -94 H-50 V-13 H-62 Z', 'glaze', RIM) + fill('M-50 -84 H50 V-74 H-50 Z M-50 -30 H50 V-20 H-50 Z', 'red', INK) + line('M-50 -13 H50 M-56 -94 H56 M-50 -84 H50 M-50 -74 H50 M-50 -30 H50 M-50 -20 H50', 1.4, 'clay-line') +
  [-34, -11, 12, 35].map((x) => line('M' + (x - 9) + ' -42 V-62 H' + (x + 7) + ' V-48 H' + (x - 3) + ' V-55', 2, 'clay-line')).join('') + [-1, 1].map((k) => line('M' + 60 * k + ' -108 a5.4 5.4 0 1 ' + (k > 0 ? 1 : 0) + ' .1 9', 1.4, 'clay-line')).join('') +
  [-22, -4, 14].map((x, i) => fill('M' + (x - 20) + ' -112 L' + (x + 24) + ' ' + (-124 - 2 * i) + ' l3 6 L' + (x - 12) + ' -108 Z', 'glaze', RIM)).join('') + '<g transform="translate(0 -116)">' + V.flame('fl') + '</g>';
const COAT = 'fill:var(--second);' + INK;
function ox(t) {
  const w = (d, s = COAT) => '<path style="' + s + '" d="' + d + '"/>', leg = (x, k, far) => w(FG.limb([[x, -86, 15, 15], [x + k, -56, 9, 9], [x + k * 0.2, -34, 7, 7], [x + 1, -10, 6, 6]]).d, far ? 'fill:#CDBE9F;' + INK : COAT) + fill('M' + (x - 7) + ' -11 H' + (x + 9) + ' L' + (x + 13) + ' 0 H' + (x - 9) + ' Z'), tail = 4 * Math.sin(t * 2.2), h = 3 * Math.sin(t * 1.3);
  return leg(-62, 5, 1) + leg(58, -4, 1) + line('M-101 -140 C-116 -128 -112 -96 -' + n1(108 + tail) + ' -62', 7) + line('M-101 -140 C-116 -128 -112 -96 -' + n1(108 + tail) + ' -64', 4, 'white-line') + fill('M-' + n1(112 + tail) + ' -66 q-5 16 1 28 q9 -8 8 -28 Z') +
    w('M-104 -132 C-102 -150 -84 -152 -62 -148 C-30 -142 6 -148 34 -164 C54 -174 78 -168 88 -152 C96 -134 92 -112 82 -96 C74 -80 62 -74 48 -78 C22 -72 -22 -70 -50 -80 C-74 -76 -92 -84 -98 -102 Z') + leg(-78, 6) + leg(68, -3) + line('M-90 -138 C-78 -124 -76 -104 -82 -88 M52 -160 C42 -140 42 -112 52 -92 M8 -146 C2 -126 2 -100 8 -82 M-26 -144 C-32 -124 -32 -100 -26 -80 M74 -98 C80 -88 82 -78 78 -70 C72 -72 68 -76 64 -82', 1.6) +
    '<g transform="rotate(' + n1(h) + ' 76 -150)">' + w('M66 -164 C78 -184 96 -188 110 -180 C122 -172 134 -150 142 -132 C144 -122 136 -114 124 -116 C110 -118 98 -128 88 -128 C76 -132 66 -146 66 -164 Z') + fill('M140 -136 C146 -128 142 -114 128 -115 C126 -122 130 -132 140 -136 Z') + fill('M98 -184 C92 -204 104 -218 118 -222 C110 -208 110 -196 112 -182 Z M108 -182 C112 -200 126 -208 140 -206 C128 -198 122 -188 120 -176 Z', '', 'fill:' + GOLD + ';' + INK) + w('M92 -176 C80 -186 68 -186 60 -180 C68 -170 82 -166 92 -168 Z') +
    '<circle class="glaze" cx="114" cy="-158" r="3.4"/>' + line('M106 -164 q8 -5 15 1 M130 -120 q4 -3 8 -8', 1.5) + line('M90 -186 C100 -178 112 -178 122 -184', 4.6, 'red-line') + line('M91 -184 C86 -168 90 -152 86 -138 M84 -138 l2 -10 l3 10 M120 -183 C126 -170 122 -160 126 -150', 3, 'red-line') + '</g>';
}
const laurel = (t) => { let s = fill('M-9 0 C-5 -50 -12 -90 -4 -130 L4 -130 C2 -90 11 -50 11 0 Z', 'glaze', RIM) + line('M-2 -96 C-20 -120 -40 -130 -52 -150 M1 -110 C18 -134 34 -146 50 -160 M0 -126 C-4 -160 2 -180 0 -206', 5); [[-60, -156], [-38, -176], [-14, -206], [14, -214], [38, -186], [58, -166], [-26, -148], [26, -152], [0, -178], [-48, -132], [48, -140], [0, -240], [-34, -212], [34, -218]].forEach(([x, y], k) => { s += '<g transform="translate(' + x + ' ' + y + ') rotate(' + n1(k * 53 + 5 * Math.sin(t * 2 + k)) + ')">' + fill('M0 0 C-10 -8 -12 -20 0 -30 C12 -20 10 -8 0 0 Z M0 0 C8 -10 20 -12 30 0 C20 12 8 10 0 0 Z M0 0 C-8 10 -20 12 -30 0 C-20 -12 -8 -10 0 0 Z', 'glaze', RIM) + '</g>'; }); return s; };

// ================================================================ the old man: his staff by itself, and his arms, which come before her
const FA_C = [[16, -176], [44, -150], [78, -146], 9.6], NA_C = [[18, -198], [46, -164], [82, -172], 10.6], NA_G = [[-6, -186], [16, -150], [52, -164], 9], FA_G = [[18, -186], [40, -160], [66, -172], 8.5], NA_O = [[35, -198], [60, -158], [98, -168], 14.4];
const oldMan = () => CAST.chryses({ no: ['kst', 'na', 'fa'], add: CAST.arm('fa', ...FA_C, 'open') }).replace('<g class="open">', '<g class="shut" style="opacity:0">' + line('M9.6 -30 Q17 -24 25.4 -30.4', 1.9, 'clay-line') + '</g><g class="open">').replace(/(<path[^>]*d="M-36 -153 L-24 -154[^>]*>)(<path[^>]*>)/, '<g class="tail">$1$2</g>');      // (.tail: the end of his sash)
const hisArm = () => '<g transform="scale(' + CAST.size('chryses') + ')">' + hand2('na', ...NA_C, ['open', 'fist']) + '</g>';
const STAFF = '<g transform="scale(.98) translate(-50 0)">' + CAST.chryses({ plain: true }).match(/<g class="kst">.*?<\/g>/)[0] + '</g>';      // (its foot at 0)
// ---- the girl: her own drawing, without its gown, its foot and its plait, which are drawn new for every picture: she runs
let FOOT = '';
const girl = () => {
  let s = YOUNG({ no: ['na', 'fa'], add: CAST.arm('fa', ...FA_G, 'open', true) + CAST.arm('na', ...NA_G, 'open', true) });
  const a = s.indexOf('>') + 1, up = s.indexOf('<g class="w-up">'); FOOT = s.slice(s.indexOf('>', a) + 1, s.lastIndexOf('</g>', up)); s = s.slice(0, a) + '<g class="gown"></g>' + s.slice(up);
  const red = s.indexOf('<path class="red" d='), from = s.lastIndexOf('<path', s.lastIndexOf('<path', red - 1) - 1), over = s.indexOf('<path class="red" style=', red); s = s.slice(0, from) + s.slice(over);
  const hd = s.indexOf('>', s.indexOf('class="hd"')) + 1; return s.slice(0, hd) + '<g class="plait"></g>' + s.slice(s.indexOf('<path class="white" style="stroke:none"', hd));
};
const spline = (P, f) => { const n = P.length - 1, i = Math.min(n - 1, Math.floor(f * n)), u = f * n - i, g = (k) => P[clamp(k, 0, n)]; return [0, 1].map((j) => { const [a, b, c, d] = [g(i - 1)[j], g(i)[j], g(i + 1)[j], g(i + 2)[j]]; return 0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); }); };
const SKIN = 'stroke:var(--ground);stroke-width:1.6;stroke-linejoin:round', pts = (Q) => Q.map((p) => n1(p[0]) + ' ' + n1(p[1])).join(' L');
// w: where in her two steps she is; m: 0 she stands, 1 she runs; sway: how far the hem swings before her. Gives the drawing, and how much higher her hips are
function gown(w, m, sway) {
  const leg = (p, k) => {
    const s = Math.sin(p), c = Math.cos(p), a = lerp(3 * k, 15 + 39 * s, m) * RAD, b = a - lerp(0, 14 + 66 * Math.max(0, c) ** 1.1 + 28 * Math.max(0, s) * Math.max(0, c + 0.45), m) * RAD, N = [52 * Math.sin(a), 52 * Math.cos(a)];
    return { N, A: [N[0] + 50 * Math.sin(b), N[1] + 50 * Math.cos(b)], b };
  };
  const near = leg(w, 1), far = leg(w + Math.PI, -1), air = m * m * 10 * Math.abs(Math.sin(w + 0.5)) ** 3, low = Math.max(near.A[1], far.A[1]), hy = -low - 13.4 - air, P = (q) => [q[0] + 1, q[1] + hy];
  const limbs = [far, near].map(({ N, A, b }) => { const k = P(N), e = P(A), h = P([0, 0]); return fill(FG.limb([[...h, 12, 12], [...k, 8, 8], [lerp(k[0], e[0], 0.35), lerp(k[1], e[1], 0.35), 8.4, 6], [...e, 5, 5]]).d, 'white', SKIN) + '<g transform="translate(' + n1(e[0]) + ' ' + n1(e[1]) + ') rotate(' + n1(-b / RAD * clamp((low - A[1]) / 14)) + ')">' + FOOT + '</g>'; }).join('');
  const [F, B] = near.N[0] > far.N[0] ? [near, far] : [far, near], kf = P(F.N), kb = P(B.N), hf = P(mix(F.N, F.A, 0.62)), hb = P(mix(B.N, B.A, 0.55)), dy = hy + 115.4;
  const stand = (k) => [[1 + 17 * k, -146], [1 + 21.9 * k, -110], [1 + 26.3 * k, -60], [1 + 31.9 * k, -9]];
  const R = mix2(stand(1), [[18, -146 + dy], [Math.max(20, kf[0] * 0.55 + 13), hy + 0.45 * F.N[1] - 8], [kf[0] + 11, kf[1] - 1], [hf[0] + 13, hf[1]]], m), K = mix2(stand(-1), [[-16, -146 + dy], [Math.min(-21, kb[0] * 0.5 - 15), hy + 0.4 * B.N[1]], [Math.min(-30, kb[0] - 15), kb[1] + 2], [Math.min(-48, hb[0] - 18), Math.max(hb[1] + 4, -40)]], m);
  [R, K].forEach((Q) => { Q[2][0] += 0.45 * sway; Q[3][0] += sway; }); const rows = [0, 1, 2, 3].map((i) => (f) => mix(K[i], R[i], f)), col = (f) => { const C = rows.map((r) => r(f)); C[3][1] = Math.min(-8, C[3][1] + 9 * m * Math.sin(Math.PI * f)); return C; };
  const N = 18, hem = [], top = [], bot = []; for (let i = 0; i <= N; i++) { const C = col(i / N), [x, y] = C[3], dx = x - C[2][0], dv = y - C[2][1], l = Math.hypot(dx, dv) || 1, q = (d) => [x - dx / l * d, y - dv / l * d]; hem.push([x, y + (i % 2 ? 2.4 : 0)]); top.push(q(18)); bot.push(q(6.5)); }
  const side = (f) => Array.from({ length: 19 }, (_, i) => spline(col(f), i / 18)), zig = top.flatMap((p, i) => (i < N ? [mix(p, bot[i], 0.8), mix(mix(p, top[i + 1], 0.5), mix(bot[i], bot[i + 1], 0.5), 0.2)] : []));
  return { dy, svg: limbs + fill('M' + pts([...side(1), ...hem.slice().reverse(), ...side(0).reverse()]) + ' Z', 'white', 'stroke:var(--ground);stroke-width:1.8;stroke-linejoin:round') + line([0.14, 0.31, 0.48, 0.66, 0.84].map((f) => 'M' + pts(Array.from({ length: 13 }, (_, i) => spline(col(f), 0.08 + 0.76 * i / 12)))).join(' '), 1.25) +
    fill('M' + pts([...top, ...bot.slice().reverse()]) + ' Z', 'red') + line('M' + pts(top) + ' M' + pts(bot), 1.6) + line('M' + pts(zig), 1.2) };
}
// back: how far the plait is from hanging down, in degrees; wave: how much it whips
function plait(t, back, wave) {
  const Q = [], W = []; let x = -13, y = -22; for (let i = 0; i <= 20; i++) { const a = (17 * Math.max(0, 1 - i / 8) + back * (0.55 + 0.45 * Math.min(1, i / 6)) + wave * (i / 20) * Math.sin(t * 13 - i * 0.42)) * RAD; if (i) { x -= 5.75 * Math.sin(a); y += 5.75 * Math.cos(a); } Q.push([x, y, i % 2 ? 7.4 : 5.6, i % 2 ? 7.4 : 5.6]); W.push(a / RAD); }
  return fill(FG.limb(Q).d, 'glaze', RIM) + Q.map(([a, b], i) => (i % 2 ? '<g transform="translate(' + n1(a) + ' ' + n1(b) + ') rotate(' + n1(W[i]) + ')">' + line('M-6.4 -4 Q0 1 5 6 M6.4 -4 Q3 -1 0 1', 1.15, 'clay-line') + '</g>' : '')).join('') + '<g transform="translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(W[20]) + ') translate(24 -92)">' + fill('M-32 90 C-28 86 -20 86 -16 90 L-13 106 L-19 101 L-23 111 L-28 101 L-35 106 Z', 'red', INK) + '</g>';
}
const guide = () => CAST.odysseus({ no: ['na'], add: hand2('na', ...NA_O, ['open']) });

// ================================================================ Apollo on his rock, as he sat in scene 5 (iliad/test/arrows/arrows.js): the quiver, the silver bow, the arrow
const QA = [-4, -150], QB = [-48, -252], QD = [(QB[0] - QA[0]) / 111, (QB[1] - QA[1]) / 111], QN = [-QD[1], QD[0]], SILVER = 'stroke:var(--slv,#F1E6D2)';
const arrow = (len) => line('M0 0 H' + (len - 12), 2.6) + fill('M' + (len - 16) + ' -5 L' + len + ' 0 L' + (len - 16) + ' 5 Z') + fill('M2 -6 L24 -1.2 V1.2 L2 6 L8 0 Z', 'red');
const quiver = () => {
  let s = ''; const p = (d, n) => n1(QA[0] + QD[0] * d + QN[0] * n) + ' ' + n1(QA[1] + QD[1] * d + QN[1] * n);
  for (let i = -2; i <= 2; i++) s += '<g transform="translate(' + n1(QB[0] + QN[0] * 4.2 * i) + ' ' + n1(QB[1] + QN[1] * 4.2 * i) + ') rotate(' + n1(Math.atan2(QD[1], QD[0]) / RAD) + ')"><g class="qa">' + line('M-10 0 H' + (25 + 5 * (i & 1)), 2) + fill('M' + (12 + 5 * (i & 1)) + ' 0 l4 -4.4 h11 l-3 4.4 l3 4.4 h-11 Z', i & 1 ? 'white' : 'red') + '</g></g>';
  return '<g class="qv">' + s + fill('M' + p(0, -7) + ' L' + p(108, -13) + ' L' + p(108, 13) + ' L' + p(0, 7) + ' Z') + fill('M' + p(96, -12.4) + ' L' + p(108, -13) + ' L' + p(108, 13) + ' L' + p(96, 12.4) + ' Z', 'red') + line([20, 38, 56, 74].map((d) => 'M' + p(d, -7 - d * 0.03) + ' L' + p(d + 9, 0) + ' L' + p(d, 7 + d * 0.03)).join(' '), 1.8, 'clay-line') + '</g>';
};
const limb = (k, hand = 'fist') => CAST.arm(k, [0, 0], [30, 0], [60, 0], 12, hand);
const archer = () => CAST.sitLeg([-4, -84], [42, -70], [20, -12]) + '<g class="up">' + quiver() + CAST.apollo({ plain: true, no: ['qv', 'cloak', 'bow', 'na', 'w-legs', 'skirt'] }) + '</g>' + CAST.sitLeg([-6, -90], [66, -90], [60, -12]) + CAST.lap('white') +
  '<g class="up2"><g class="bow"><path class="white-line slv-line b0" stroke-width="6.5" style="stroke-linecap:round;' + SILVER + '"/><path class="white-line b1" stroke-width="1.7"/></g><g class="nock">' + arrow(104) + '</g>' + limb('near') + limb('far') + '</g>';
function setBow(g, G, H, p, tilt) {                                     // its grip at G, the string held at H; p is how far it is drawn
  const c = Math.cos(tilt), s = Math.sin(tilt), q = (x, y) => n1(G[0] + x * c - y * s) + ' ' + n1(G[1] + x * s + y * c), tx = -17 - 17 * p, ty = 88 - 11 * p, jx = 3 - 5 * p, kx = jx - 0.5 * (6 + 5 * p);
  g.querySelector('.b0').setAttribute('d', 'M' + q(tx - 7, -ty - 3) + ' C' + q(tx + 4, -ty) + ' ' + q(kx, -60) + ' ' + q(jx, -40) + ' Q' + q(9, 0) + ' ' + q(jx, 40) + ' C' + q(kx, 60) + ' ' + q(tx + 4, ty) + ' ' + q(tx - 7, ty + 3));
  g.querySelector('.b1').setAttribute('d', 'M' + q(tx, -ty) + ' L' + (H ? n1(H[0]) + ' ' + n1(H[1]) : q(tx, 0)) + ' L' + q(tx, ty));
}
const ROCK = fill('M-86 0 L-80 -30 L-62 -44 L-58 -66 L-30 -72 L12 -70 L30 -60 L28 -38 L44 -22 L50 0 Z', 'clay') + line('M-86 0 L-80 -30 L-62 -44 L-58 -66 L-30 -72 L12 -70 L30 -60 L28 -38 L44 -22 L50 0', 4.5) + line('M-44 -58 L-34 -36 L-48 -14 M0 -56 L8 -30 L-6 -10', 2.2);
const STARS = Array.from({ length: 64 }, (_, i) => ({ u: N0 + 30 + hash(i) * 900, y: 322 + 330 * hash(i, 1) ** 1.3, r: 1.3 + 2.4 * hash(i, 2) ** 3, p: hash(i, 3) }));
const stars = (t, rot, from) => STARS.map(({ u, y, r, p }) => (u < from + 20 ? '' : put(u, y, 1, 1, rot, r > 2.4 ? '<path class="white" style="fill:#F1E6D2" d="M0 -9 L1.7 -1.7 L9 0 L1.7 1.7 L0 9 L-1.7 1.7 L-9 0 L-1.7 -1.7 Z"/>' : '<circle style="fill:#F1E6D2" r="' + r.toFixed(2) + '"/>', 0, 0.55 + 0.45 * Math.sin(t * (1.2 + 2 * p) + p * 40)))).join('');
// ---- the pyres of the camp, and what is left of them
const TONGUES = [[-54, 1.5, 0], [54, 1.45, 1], [-28, 2.2, 2], [30, 2.1, 3], [0, 2.9, 4], [-42, 1.1, 5], [16, 1.6, 6]];
const LOGS = (() => { const ends = (y, xs) => xs.map((x) => '<circle class="glaze" cx="' + x + '" cy="' + y + '" r="10.5"/><circle class="clay-line" stroke-width="1.6" cx="' + x + '" cy="' + y + '" r="5.5"/>').join(''), log = (y) => fill('M-78 ' + (y - 7) + ' H78 Q82 ' + y + ' 78 ' + (y + 7) + ' H-78 Q-82 ' + y + ' -78 ' + (y - 7) + ' Z') + line('M-66 ' + (y - 1) + ' H-20 M-6 ' + (y + 2) + ' H40 M50 ' + (y - 2) + ' H68', 1.6, 'clay-line'); return ends(-10, [-64, -38, -12, 14, 40, 66]) + log(-28) + ends(-46, [-56, -28, 0, 28, 56]); })();
const flames = (t, i, k) => (k < 0.02 ? '' : TONGUES.map(([x, s, n], j) => { const v = t * (7 + 1.3 * (n % 3)) + n * 2.3 + i * 1.9; return '<g transform="translate(' + n1(x + 3 * Math.sin(v * 0.6)) + ' ' + (j > 4 ? -44 : -52) + ') rotate(' + n1(7 * Math.sin(v * 0.7 + 1)) + ') scale(' + (s * k * (1.02 - 0.12 * Math.sin(v + 1)) * (Math.sin(v * 0.31) > 0 ? 1 : -1)).toFixed(3) + ' ' + (s * k * (1.12 + 0.2 * Math.sin(v) + 0.12 * Math.sin(2.3 * v))).toFixed(3) + ')">' + fill(V.FLAME, 'red') + '<path style="fill:#E07B2C" transform="translate(1 -1) scale(.72)" d="' + V.FLAME + '"/><path class="white" transform="translate(1 -1) scale(.40)" d="' + V.FLAME + '"/></g>'; }).join(''));
const wisp = (t, h, k = 0) => { let s = ''; for (const o of [0, 1]) { let d = ''; for (let j = 0; j <= 24; j++) { const p = j / 24; d += (d ? ' L' : 'M') + n1((o ? 9 : -7) + (6 + 24 * p) * Math.sin(p * 7 - t * 1.6 + o * 1.4 + k) * p ** 0.7 + 20 * p) + ' ' + n1(-12 - h * p); } s += line(d, o ? 1.8 : 2.6); } return s; };
const ASH = fill('M-88 0 C-70 -10 -52 -18 -30 -20 C-8 -26 20 -24 40 -17 C62 -14 78 -6 90 0 Z', '', 'fill:#8F6426;' + INK) + line('M-52 -9 L-24 -13 M-6 -17 L18 -12 M34 -9 L56 -6', 4.4) + line('M-60 -4 h12 M4 -5 h16', 1.6);

// ================================================================ the assembly ground, and nobody there: the throne, the elders' stones (18.504), the staff where it fell, a raven
const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const STONE = (i) => fill(['M-34 0 L-31 -38 L-12 -44 L26 -42 L34 -34 L36 0 Z', 'M-36 0 L-34 -36 L-20 -42 L18 -45 L33 -40 L34 0 Z', 'M-33 0 L-35 -34 L-27 -43 L20 -41 L32 -36 L35 0 Z'][i % 3], 'white', 'stroke:var(--ground);stroke-width:3;stroke-linejoin:round') + line(['M-22 -30 L-10 -22 M8 -14 L20 -20', 'M-24 -14 L-12 -20 M10 -30 L22 -26', 'M-20 -26 L-6 -30 M6 -12 L18 -16'][i % 3], 2);
const FALLEN = '<g transform="rotate(91)">' + fill('M-1.4 -124 L5.4 -124 L5 142 L-1 142 Z', 'glaze', RIM) + '<circle class="glaze" cx="2" cy="-131" r="9" style="' + RIM + '"/><circle cx="2" cy="-131" r="6" style="fill:' + GOLD + '"/>' + [-111, -93, -75, -57, -39, 34, 56, 78, 100, 122].map((y) => '<circle cx="2" cy="' + y + '" r="2.3" style="fill:' + GOLD + '"/>').join('') + '</g>';
const RAVEN = line('M-3 -16 V0 M5 -16 V0 M-8 0 H3 M0 0 H11', 2.6) + fill('M22 -40 C8 -46 -8 -40 -20 -28 C-30 -18 -44 -8 -58 0 C-50 4 -42 3 -34 -2 C-20 -4 4 -8 14 -18 C22 -24 26 -32 22 -40 Z', 'glaze', RIM) + line('M8 -34 C-8 -30 -24 -18 -40 -4 M12 -28 C-2 -22 -16 -14 -28 -5', 1.5, 'clay-line') +
  '<g class="bk">' + fill('M10 -34 C10 -48 18 -58 28 -58 C35 -58 38 -54 39 -50 L55 -46 L39 -44 C35 -38 30 -34 26 -28 Z', 'glaze', RIM) + '<circle class="clay" cx="31" cy="-51" r="1.8"/></g>';

// ================================================================ Achilles by his ships, on the ground
const HULL = (() => { const s = BODY.ship({ rail: [] }); return s.slice(s.lastIndexOf('<path', s.indexOf('M-206 -22')), s.lastIndexOf('<path', s.indexOf('M196 -46'))); })();
const ashore = () => [-132, -36, 60, 148].map((x) => fill('M' + (x - 6) + ' 22 H' + (x + 6) + ' L' + (x + 8) + ' 67 H' + (x - 8) + ' Z', 'glaze', RIM) + line('M' + (x - 6) + ' 34 L' + (x - 24) + ' 67', 4.6)).join('') + line('M150 -8 V-62 M141 -74 L150 -61 L159 -74', 5) + line('M-172 -34 L196 -71', 7) +
  fill('M-128 -48 C-60 -62 40 -72 126 -76 C134 -72 134 -64 126 -60 C40 -54 -60 -44 -128 -34 C-134 -38 -134 -44 -128 -48 Z', 'white', INK) + line('M-100 -51 l3 14 M-60 -56 l3 15 M-20 -60 l3 15 M20 -64 l3 15 M60 -67 l3 15 M100 -71 l3 14', 2.6, 'red-line') + HULL;
const NA_A = [[24, -206], [48, -172], [30, -140], 12], FA_A = [[-14, -207], [18, -186], [52, -176], 11.5];
const sitting = () => fill('M-74 0 C-70 -16 -58 -30 -44 -34 C-20 -40 24 -36 44 -26 C54 -18 60 -8 62 0 Z', 'red', INK) + line('M-58 -4 C-52 -18 -42 -26 -32 -30 M-34 -3 C-30 -16 -22 -24 -12 -28 M28 -4 C28 -14 24 -22 16 -28', 1.4) + CAST.sitLeg([6, -30], [58, -92], [90, -12]) +
  '<g class="tr">' + CAST.arm('fa', ...FA_A, 'open') + CAST.achilles({ plain: true, kneel: false, hang: true, frown: true, no: ['na', 'fa', 'w-legs', 'skirt'] }) + '</g>' + CAST.sitLeg([-4, -26], [64, -45], [134, -13]) + fill('M-26 -46 C-10 -54 14 -56 30 -54 C42 -50 46 -38 44 -24 C22 -13 -10 -10 -28 -14 C-34 -24 -32 -38 -26 -46 Z', 'red', INK) + line('M-16 -48 C-18 -36 -18 -26 -14 -15 M-2 -52 C-2 -40 0 -26 4 -14 M12 -54 C16 -42 20 -28 22 -18 M25 -53 C31 -44 34 -34 34 -22', 1.3) +
  '<g class="tr">' + hand2('na', ...NA_A, ['open', 'fist']) + '</g>';
// ---- the battle he hears: only its outlines, as big as life
// (who; where they meet; how far behind the first; raised to throw, thrusting, or carried upright)
const GH = [{ who: 'soldier', i: 3, u: 345, from: -1, late: 0, way: 'over' }, { who: 'soldier', i: 0, u: 188, from: -1, late: 0.22, way: 'up' }, { who: 'trojan', i: 1, u: 500, from: 1, late: 0.05, way: 'low' }, { who: 'trojan', i: 4, u: 668, from: 1, late: 0.3, way: 'over' }];
const ARMS = { over: [[[-128, -62], [-8, 150, 112]], [[-196, -46], [24, 150, 112]]], low: [[[-60, 98], [-4, 150, 112]], [[40, 40], [-12, 150, 112]]], up: [[[32, 95], [-78, 168, 128]], [[44, 80], [-62, 168, 128]]] };
function battle(t, rot) {
  const all = go(t, T.longs - 0.15, T.longs + 0.3) * (1 - go(t, T.end - 0.85, T.end - 0.4)); if (all < 0.01) return '';
  return GH.map((g, k) => {
    const meet = T.longs + 0.7 + g.late, r = Math.max(0, meet - t), D = -g.from, run = clamp(r / 0.25), ph = (t - meet) * 5.4 + (k === 2 ? 1.6 : 0), hit = (1 - run) * Math.max(0, Math.sin(ph)) ** 2, u = AC + g.u - D * 250 * r + D * 14 * hit, [A0, A1] = ARMS[g.way];
    const o = { d: 9000 - 250 * r, m: run, t: t + k, arm: mix(A0[0], A1[0], hit), spear: mix(A0[1], A1[1], hit), lean: 1 + 9 * hit }; if (run < 0.05) o.legs = mix2([[24, 26, 0], [-22, 8, 10]], [[42, 44, 0], [-32, 5, 24]], hit);
    const a = all * (g.from < 0 ? go(u, AC + 80, AC + 175) : 1);                    // (his own men come out of his look, not through him)
    return a < 0.01 ? '' : put(u, 704, D * 1.04, 1.04, rot, '<g filter="url(#s11-ghost)">' + BODY[g.who](g.i, o) + '</g>', 0, a);
  }).join('');
}
const mix2 = (a, b, p) => a.map((v, i) => mix(v, b[i], p));

// ---------------------------------------------------------------- the night: how far to the right its edge is, and the hairs of the brush that takes it off
const FAR = N0 + 1700, WIPES = [[T.over, T.over + 0.55, N0 + 120], [T.over + 0.5, T.over + 1.1, N0 + 420], [T.over + 1.05, T.over + 1.65, N0 + 800], [T.over + 1.6, T.over + 2.3, FAR]];
const front = (t) => { let u = N0; for (const [a, b, to] of WIPES) if (t > a) u = lerp(u, to, go(t, a, b)); return u; };
const soft = (v, k) => { const i = Math.floor(v), f = v - i; return lerp(hash(i, k), hash(i + 1, k), f * f * (3 - 2 * f)); };
function hairs(t, rot) {
  const u0 = front(t); if (u0 >= FAR || Math.abs(u0 - rot) > 1300) return '';
  let d = 'M' + at(u0 + 3, 256, rot); const p = [];                      // (long in the picture, short over its borders, whose pattern goes on up to the edge)
  for (let y = 256, j = 0; y <= 776; y += 5, j++) { const s = 0.6 * soft(y / 74, 7) + 0.4 * soft(y / 23, 8), lag = u0 - front(t - 0.24 * s), k = eio(seg(y, 268, 350)) * (1 - eio(seg(y, 680, 764))); p.push([u0 - k * (52 * s + Math.min(lag, 110)) - (0.3 + 0.7 * k) * (j & 1 ? 9 + 22 * hash(j, 9) + 52 * hash(j, 2) ** 7 : 0), y]); }
  p.forEach(([u, y], i) => { const q = p[i + 1] ?? p[i]; d += (i ? ' Q' + at(u, y, rot) + ' ' : ' L') + at((u + q[0]) / 2, i ? y + 2.5 : y, rot); });
  return '<path style="fill:#17110E" d="' + d + ' L' + at(u0 + 3, 776, rot) + ' Z"/>';
}
// ---- the prayer: smoke from the altar, over the edge of the night, to his ear
const SMOKE = [[ALT, 568], [ALT + 16, 500], [ALT + 70, 420], [ALT + 190, 368], [ALT + 340, 372], [ALT + 480, 396], [AP - 66, 424], [AP - 30, 442]];
const way = (p) => { const n = SMOKE.length - 1, k = Math.min(n - 1, Math.floor(p * n)), f = p * n - k, g = (i) => SMOKE[clamp(i, 0, n)], c = (a, b, d, e) => 0.5 * (2 * b + (d - a) * f + (2 * a - 5 * b + 4 * d - e) * f * f + (3 * b - a - 3 * d + e) * f ** 3); return [0, 1].map((i) => c(g(k - 1)[i], g(k)[i], g(k + 1)[i], g(k + 2)[i])); };
function smoke(t, rot) {
  const head = go(t, T.smoke, T.hears - 0.05), tail = go(t, T.hears + 0.4, T.back + 0.5); if (head <= 0 || tail >= 1) return '';
  return [[0, 3.4], [2.1, 2.6], [4.2, 2]].map(([o, w], k) => { let d = ''; for (let j = 0; j <= 90; j++) { const p = j / 90; if (p < tail || p > head) continue; const [u, y] = way(p), a = (5 + 13 * Math.sin(Math.PI * p)) * (0.4 + 0.6 * seg(p, 0, 0.2)); d += (d ? ' L' : 'M') + at(u + a * 0.6 * Math.cos(p * 17 - t * 2.4 + o), y + a * Math.sin(p * 21 - t * 3 + o) + (k - 1) * 7, rot); } return d.includes('L') ? line(d, w) : ''; }).join('');
}

const over = (k, u, y, w) => ({ k, u, y, s: 1.2, svg: V.inscrW(w, true), name: true }), word = (k, u, y, w) => ({ k, u, y, s: 1.1, svg: V.inscr(w), name: true }), RAW = (k, svg = '') => ({ k, u: 0, raw: true, svg });
const PANEL = {
  cap: '',
  figs: () => [
    RAW('defs', '<defs>' + GHOST + '<clipPath id="s11-wipe"><rect x="-300" y="-500" width="900" height="600"/></clipPath><clipPath id="s11-floor"><rect x="-300" y="-500" width="700" height="501"/></clipPath></defs>'), RAW('stars'),
    RAW('shore'), RAW('ship'), RAW('sea'),
    RAW('tree'), RAW('ox'), { k: 'alt', u: ALT, s: Z, svg: altar() }, RAW('smoke'),
    { k: 'stf', u: C - 66, s: Z, svg: STAFF }, { k: 'ody', u: C, s: Z, svg: guide() }, { k: 'chr', u: C, flip: true, s: Z, svg: oldMan() }, { k: 'gir', u: C, s: Z, svg: girl() }, { k: 'ch2', u: C, flip: true, s: Z, svg: hisArm() },
    { k: 'rock', u: AP, s: 1.25, svg: ROCK }, { k: 'apo', u: AP, s: 1.25, svg: '<g clip-path="url(#s11-wipe)">' + archer() + '</g>' }, RAW('fires'),
    ...[-455, -360, -265, 205, 300].map((x, i) => ({ k: 'st' + i, u: AS + x, s: 1, svg: STONE(i) })), { k: 'emp', u: AS + 40, flip: true, s: 1.06, svg: throne() }, { k: 'gol', u: AS - 100, y: 695, s: 1, svg: FALLEN }, { k: 'rav', u: AS + 34, y: 608, flip: true, s: 1, svg: RAVEN },
    ...[-320, -800].map((x, i) => ({ k: 'sh' + i, u: AC + x, y: 704 - 67 * 1.1, s: 1.1, svg: ashore() })), RAW('fight'), { k: 'ach', u: AC, s: 1.12, svg: '<g clip-path="url(#s11-floor)">' + sitting() + '</g>' },
    over('iody', SH, 380, 'ОДИССЭЙ'), over('igir', C - 60, 404, 'ХРИСЭИС'), word('ichr', C + 78, 480, 'ХРИСЭС'), word('iapo', AP + 178, 470, 'АПОЛЛО'), over('iach', AC + 14, 446, 'АХИЛЛЭС'),
  ],
};

// ---------------------------------------------------------------- the camera: [from, to, from what, to what] each [turn of the vase, scale, u in the middle, y in the middle]
const cam = (r, s, y, u = r) => [r, s, u, y];
const VIEWS = [[0, 0.95, cam(0, SC, YC), cam(0, 2.74, YC + 1)], [0.95, 2.7, 0, cam(1030, 1.62, 536)], [2.7, 3.85, 0, cam(1186, 2.5, 550)], [3.85, 4.1, 0, cam(1198, 2.55, 549)], [4.1, 5.25, 0, cam(1960, 1.9, 534)], [5.25, 6.4, 0, cam(1900, 2.05, 530)], [6.4, 7.55, 0, cam(1880, 2.1, 526)], [7.55, 8.6, 0, cam(1908, 2.85, 500)], [8.6, 10.2, 0, cam(1911, 3.05, 496)],
  [10.2, 11.5, 0, cam(2070, 1.86, 528)], [11.5, 13.04, 0, cam(2100, 1.95, 522)], [13.04, 14.19, 0, cam(AP - 20, 2.05, 520)], [14.19, 15.79, 0, cam(AP - 10, 2.25, 512)], [15.79, 16.84, 0, cam(2465, 1.4, 536)], [16.84, 18.14, 0, cam(2450, 1.45, 536)], [18.14, 19.2, 0, cam(1948, 2.75, 502)], [19.2, 20.0, 0, cam(1947, 2.85, 500)],
  [20.0, 21.2, 0, cam(AS - 90, 1.62, 538)], [21.2, 22.5, 0, cam(AS - 40, 2.05, 566)], [22.5, 23.75, 0, cam(AC - 70, 1.6, 540)], [23.75, 25.0, 0, cam(AC - 30, 1.95, 560)], [25.0, 25.9, 0, cam(AC + 14, 3.0, 582)], [25.9, 26.4, 0, cam(AC + 16, 3.08, 580)], [26.4, 27.2, 0, cam(AC + 250, 1.5, 540)], [27.2, 99, 0, cam(AC + 225, 1.62, 545), END - NOW(27.2)]];
VIEWS.forEach((v, i) => { v[0] = NOW(v[0]); v[1] = NOW(v[1]); if (!v[2]) v[2] = VIEWS[i - 1][3]; });
const camera = (t) => { const [a, b, P, Q, d] = VIEWS.findLast((v) => t >= v[0]), p = eio(seg(t, a, d ? a + d : b)), z = mix(P, Q, p); z[1] = Math.exp(lerp(Math.log(P[1]), Math.log(Q[1]), p)); return z; };

// ---------------------------------------------------------------- how they move
function name(el, lit) {
  const s = el.querySelector('text').style;
  s.paintOrder = 'stroke'; s.stroke = lit > 0.02 ? 'var(--lit,#F1E6D2)' : 'var(--accent)'; s.strokeWidth = (lit > 0.02 ? 3.4 * lit + 0.6 : 5).toFixed(2); s.strokeLinejoin = 'round'; s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const face = (g, p) => { g.sx *= CAST.round(Math.cos(Math.PI * clamp(p))); };       // p from 0 to 1: he turns round
const turns = (g, p) => { const c = Math.cos(Math.PI * clamp(p)); g.sx *= (c < 0 ? -1 : 1) * (1 - 0.36 * Math.sin(Math.PI * clamp(p))); return c; };      // the same for a long robe, which has no thin side: only what hangs on it goes round
const walks = (el, g, d, z) => { g.y += CAST.gait(el, d / z, 74, 8) * z; };
const elbow = ([S, E0, H0], h, side) => { const far = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]), l = far(S, E0), m = far(E0, H0), d = Math.max(1, Math.min(l + m, far(S, h))), a = Math.atan2(h[1] - S[1], h[0] - S[0]) + side * Math.acos(clamp((l * l + d * d - m * m) / (2 * l * d), -1, 1)); return [S[0] + l * Math.cos(a), S[1] + l * Math.sin(a)]; };      // (of an arm that reaches h)
const inner = (g, k, u, y) => [(u - g.u) / (g.sx * k), (y - g.y) / (g.sy * k)];            // a point of the vase in the figure's own measure (k: its size)

function anim(t, F, w, rot, half, set) {
  const E = w.el, br = Math.sin(t * 2.1), show = (ks, v) => ks.forEach((k) => { F[k].op = v ? 1 : 0; });

  // ---- the shore, and the ship that comes over its sea
  const wet = t < NOW(8.6); set('shore', t < NOW(3.2) ? onShore(368, SHIPS, rot) + onShore(1625, ISLES, rot) + onShore(1215, HIMSELF, rot) + onShore(1455, line('M1392 806 C1420 801 1466 802 1500 809 M1408 815 C1440 811 1478 812 1512 818', 2.4), rot) : '');
  set('sea', wet ? sea(t, rot, half) : '');
  const su = sails(t); set('ship', on(t, 0.9, NOW(8.6)) ? put(su, 642 + 4 * Math.sin(t * 1.9), -1, 1, rot, BODY.ship({ t, i: 5, cheeks: true, sail: 'w', band: 'gn', emblem: BODY.emblem(4), captain: ABOARD, pull: 1 - go(t, NOW(4.4), NOW(5.2)) }), 1.1 * Math.sin(t * 1.6)) : '');

  // ---- father and daughter
  const land = on(t, NOW(4.0), T.on + 1.6), yard = land; show(['alt', 'stf', 'ody', 'chr', 'gir', 'ch2'], yard); set('tree', land ? put(TREE, 704, 1.12, 1.12, rot, laurel(t)) : ''); set('ox', land ? put(OX, 704, -1, 1, rot, ox(t)) : '');
  if (yard) {
    const flare = go(t, T.prays - 0.1, T.smoke + 0.3) * (1 - go(t, T.back, T.back + 1)); setT(E.alt.querySelector('.fl'), 'scale(' + n1(1.25 + 0.35 * flare) + ' ' + n1(1.3 + 0.24 * Math.sin(t * 9) + 0.12 * Math.sin(t * 21) + 0.9 * flare) + ') rotate(' + n1(4 * Math.sin(t * 6)) + ')');
    const G = F.gir, P = F.chr, A = F.ch2, O = F.ody, kG = CAST.size('chryseis'), kP = CAST.size('chryses'), kO = CAST.size('odysseus'), run = seg(t, T.goes, T.arms), hug = go(t, T.arms - 0.2, T.arms + 0.35), free = go(t, T.lifts - 0.2, T.lifts + 0.4), turn = go(t, T.lifts - 0.3, T.lifts + 0.4), hold = go(t, T.over + 0.1, T.over + 0.9), late = t > T.back + 0.9, since = Math.max(0, t - T.arms), rock = Math.sin((t - T.arms) * 2.1) * hug * (1 - free);
    // she is brought (the vase turns so far that the ship is out of the picture before they walk into it: they still stand in its bow), and runs the last steps by herself; when she stops, her hem and her plait go on
    if (t < T.comes) G.op = O.op = 0;
    const g0 = 1345 + 165 * (Math.min(t, T.goes) - T.comes), ran = 190 * run + 147 * run * run; G.u = g0 + ran + 12 * free;
    const fast = go(t, T.goes, T.goes + 0.3) * (1 - go(t, T.arms - 0.12, T.arms + 0.16)), after = since > 0 ? Math.exp(-3.2 * since) : 0, m = lerp(0.42 * (1 - go(t, T.arms - 0.2, T.arms + 0.1)), 1, fast), dress = gown(((g0 - 1345) / 150 + ran / 262) * 2 * Math.PI, m, -12 * fast + 30 * after * Math.sin(since * 8.5));
    const lean = 13 * fast + 1.5 * hug, lr = lean * RAD; E.gir.querySelector('.gown').innerHTML = dress.svg; setT(E.gir.querySelector('.w-up'), 'translate(0 ' + n1(dress.dy) + ') rotate(' + n1(lean) + ' 1 -128)');
    E.gir.querySelector('.plait').innerHTML = plait(t, 64 * fast + (on(t, T.comes, T.goes) ? 5 : 0) - 26 * after * Math.sin(since * 7.5) - lean * hug, 15 * fast + 3); G.r = 1.5 * hug * (1 - 0.4 * free) + 0.7 * rock;
    // he waits, leaning on his staff; sees her; lets it fall
    const shock = 12 * eo(seg(t, T.arms - 0.03, T.arms + 0.12)) * (1 - go(t, T.arms + 0.12, T.arms + 0.7)); P.u = C - 60 * go(t, T.goes + 0.1, T.arms) + shock + 24 * go(t, T.lifts + 0.1, T.lifts + 0.7); const round = turns(P, turn), side1 = round < 0 ? 1 : -1; P.r = -2 * hug * (1 - free) + 0.9 * rock; for (const [k, x] of [['.tail', -30], ['.foot', 2]]) setT(E.chr.querySelector(k), 'translate(' + x + ' 0) scale(' + n1(Math.abs(round)) + ' 1) translate(' + -x + ' 0)'); Object.assign(A, { u: P.u, sx: P.sx, r: P.r, y: P.y });
    const drop = T.puts - 0.02, f = seg(t, drop, drop + 0.6), S = F.stf; S.u = C - 58; S.sx = -Z; S.r = -83 * f * f + (t > drop + 0.6 ? 5 * Math.exp(-(t - drop - 0.6) * 6) * Math.abs(Math.sin((t - drop - 0.6) * 14)) : 0); S.y = 702;
    const open = go(t, drop + 0.02, drop + 0.5), L = (u, y) => inner(P, kP, u, y), pray = go(t, T.lifts + 0.35, T.prays) * (1 - go(t, T.over - 0.1, T.over + 0.6)), sway = 3 * Math.sin(t * 2.4);
    const naStaff = [66, -178], naOpen = [66, -236], faRest = [58, -128], faOpen = [80, -170], backU = L(G.u - 6, 556 + 7 * Math.sin((t - T.arms) * 2.6)), backL = L(G.u - 20, 590);
    let na = mix(mix(naStaff, naOpen, open), backU, hug), fa = mix(mix(faRest, faOpen, open), backL, hug); na = mix(na, [66, -272 + sway], pray); fa = mix(mix(fa, [46, -130], free), [88, -232 + sway], pray); if (late) { na = mix(na, L(G.u - 6, 540), hold); fa = mix(fa, L(P.u - 10, 566), hold); }
    CAST.use(E.ch2, 'na', open < 0.15 ? 'fist' : 'open', na, { side: late && hold > 0.05 ? -1 : 1, turn: pray > 0.5 ? -66 : undefined });
    if (hug > 0 && side1 < 0) CAST.lay(E.ch2, 'na-open', NA_C[0], mix(elbow(NA_C, na, 1), elbow(NA_C, na, -1), hug), na);      // (round her shoulders, his elbow away from her face; it stays there while he turns)
 CAST.reach(E.chr, 'fa', fa, { side: 1, turn: pray > 0.5 ? -52 : undefined });
    CAST.nod(E.chr, lerp(lerp(lerp(6 - 8 * open, 15, hug), 2, free), -17, pray) + 9 * hold + br * (1 - hold), -side1 * [[T.lifts - 0.5, T.lifts - 0.1], [T.over + 0.3, T.over + 0.8]].reduce((k, [a, b]) => { const c = Math.cos(Math.PI * go(t, a, b)); return k * (c < 0 ? -1 : 1) * Math.max(0.42, Math.abs(c)); }, 1));      // (his head turns first; it never gets thin)
    const M = (u, y) => { const [a, b] = inner(G, kG, u, y), x = a - 1, v = b - dress.dy + 128; return [1 + x * Math.cos(lr) + v * Math.sin(lr), -128 - x * Math.sin(lr) + v * Math.cos(lr)]; }; let gn = mix([44, -138], [70, -196], go(t, T.goes, T.goes + 0.35)); gn = mix(gn, M(P.u + 8, 492), hug); gn = mix(gn, M(P.u - 14, 556), go(t, T.lifts - 0.55, T.lifts)); let gf = mix(mix([40, -134], [74, -180], go(t, T.goes + 0.05, T.goes + 0.4)), M(P.u - 8, 540), hug); gf = mix(gf, [36, -132], free);
    CAST.reach(E.gir, 'na', gn, { side: 1 }); CAST.reach(E.gir, 'fa', gf, { side: 1 }); CAST.nod(E.gir, lerp(lerp(8, -7, go(t, T.puts - 0.15, T.puts + 0.25)), 3, hug) - 0.6 * lean * fast - 9 * hold + 3 * free * (1 - hold));
    const shut = go(t, T.arms + 0.15, T.arms + 0.55) * (1 - go(t, T.lifts + 0.1, T.lifts + 0.5)); E.gir.querySelector('.low').style.opacity = shut > 0.5 ? 1 : 0; E.gir.querySelector('.open').style.opacity = shut > 0.5 ? 0 : 1; CAST.shut(E.chr, go(t, T.arms + 0.25, T.arms + 0.6) * (1 - go(t, T.lifts - 0.1, T.lifts + 0.2)));
    // Odysseus has brought her; he bows his head at the prayer, and then leaves them alone
    const past = Math.max(0, t - T.goes), od = past < 0.7 ? 165 * (past - past * past / 1.4) : 57.75, off = Math.max(0, t - T.over - 0.1), gone = off < 0.6 ? 120 * off * off / 1.2 : 120 * (off - 0.3); O.u = g0 - 86 + od; walks(E.ody, O, O.u + gone, kO * Z); O.u -= gone; face(O, go(t, T.over - 0.3, T.over + 0.2)); const lead = 1 - go(t, T.goes, T.goes + 0.5);
    CAST.use(E.ody, 'na', 'open', mix([46, -124], inner(O, kO, G.u - 16, 560), lead), { side: 1 }); CAST.nod(E.ody, 5 + 13 * go(t, T.lifts + 0.4, T.prays) + br);
  }
  set('smoke', smoke(t, rot));

  // ---- Apollo hears him, and puts the arrow back; the night goes, and he with it
  const edge = front(t), night = on(t, T.lifts - 0.35, T.still + 0.4); show(['rock'], on(t, T.lifts - 0.35, T.on + 1.8)); show(['apo'], night && edge < AP + 150); set('stars', night ? stars(t, rot, edge) : '');
  if (night) {
    const el = E.apo, turned = go(t, T.hears + 0.05, T.hears + 0.4), ease = go(t, T.hears + 0.42, T.back - 0.02), up = go(t, T.back, T.back + 0.6), down = go(t, T.back + 0.68, T.back + 1.15), p = 1 - ease;
    const Gp = mix([104, -206], [86, -166], down), REST = [87, -206], FULL = [18, -208], MOUTH = [-54, -266]; let H = mix(REST, FULL, p), B = mix([40, -186], [-42, -216], p), ang = 1.1;
    if (up > 0) { H = mix(REST, MOUTH, up); H[1] -= 26 * Math.sin(Math.PI * up); B = mix([40, -186], [-44, -226], up); ang = -114 * eio(clamp(up * 1.15)); } if (down > 0) { H = mix(MOUTH, [40, -150], down); B = mix([-44, -226], [10, -164], down); }
    const lean = lerp(5, -3, p); [el.querySelector('.up'), el.querySelector('.up2')].forEach((g) => setT(g, 'translate(-4 58) rotate(' + n1(lean) + ' 0 -150)'));
    CAST.lay(el, 'near', [25, -205], mix([64, -198], [50, -168], down), Gp); CAST.lay(el, 'far', [-17, -205], B, H); setBow(el.querySelector('.up2 .bow'), Gp, up > 0 ? null : H, p, 0.1 * down);
    const nk = el.querySelector('.nock'), inside = up >= 1; nk.style.opacity = inside ? 0 : 1; setT(nk, 'translate(' + n1(H[0]) + ' ' + n1(H[1]) + ') rotate(' + n1(ang) + ')'); el.querySelectorAll('.qa').forEach((a, i) => { a.style.opacity = i === 3 && !inside ? 0 : 1; setT(a, inside ? 'translate(' + n1(3 * Math.exp(-(t - T.back - 0.6) * 7) * Math.sin(t * 60 + i)) + ' 0)' : ''); });
    CAST.nod(el, lerp(3, -4, turned), Math.cos(Math.PI * turned)); this.wipe.setAttribute('x', n1(Math.max(-300, (edge - AP) / 1.25)));
  }
  let q = ''; if (on(t, T.lifts - 0.35, T.sits)) PY.forEach((u, i) => { const k = seg(u - edge, 0, 190); q += edge < u - 6 ? put(u, 704, 0.95, 0.95, rot, LOGS + flames(t, i, k)) : put(u, 704, 0.95, 0.95, rot, ASH + wisp(t, 130 - 20 * i, i * 2)); }); set('fires', q);

  // ---- where nobody is
  const empty = on(t, T.on - 0.4, T.sits + 1.5), caw = T.on + 1.35; show(['st0', 'st1', 'st2', 'st3', 'st4', 'emp', 'gol', 'rav'], empty); if (empty) setT(E.rav.querySelector('.bk'), 'rotate(' + n1(-16 * (between(t, caw - 0.1, caw + 0.28, 0.1) + between(t, caw + 0.36, caw + 0.72, 0.1)) + 7 * Math.sin(t * 4) * (1 - go(t, caw - 0.5, caw - 0.1))) + ' 16 -36)');      // (it croaks twice)

  // ---- Achilles: his hand on his heart; then he hears it, and his hand looks for the spear
  const camp = t > T.on + 0.6; show(['sh0', 'sh1', 'ach'], camp); set('fight', camp ? battle(t, rot) : '');
  if (camp) {
    const el = E.ach, eat = go(t, T.eats - 0.25, T.eats + 0.3) * (1 - go(t, T.longs - 0.15, T.longs + 0.35)), hear = go(t, T.longs - 0.2, T.longs + 0.45) * (1 - go(t, T.end - 0.75, T.end - 0.1)), grip = go(t, T.longs + 1.0, T.longs + 1.2), lean = lerp(17, 5, hear) + 4 * eat + 0.7 * br, beat = eat * Math.max(0, Math.sin((t - T.eats) * 8.2)) ** 6;
    el.querySelectorAll('.tr').forEach((g) => setT(g, 'translate(2 100) rotate(' + n1(lean) + ' 0 -128)')); CAST.nod(el, lerp(12, -9, hear) + 9 * eat + br);
    const s = Math.sin(lean * RAD), c = Math.cos(lean * RAD), K = (x, y) => { const a = x - 2, b = y - 100 + 128; return [a * c + b * s, -a * s + b * c - 128]; };       // (a point beside him, in the measure of his body)
    const S = NA_A[0], bend = (h, side) => { const dx = h[0] - S[0], dy = h[1] - S[1], r = Math.min(80, Math.hypot(dx, dy)), a = Math.atan2(dy, dx) + side * Math.acos(r / 84); return [S[0] + 42 * Math.cos(a), S[1] + 42 * Math.sin(a)]; };      // (his elbow, at the end of an upper arm of 42)
    const lies = K(58, -58), heart = [-2 - 2 * beat, -193], out = [84, -200 + 2 * br], hand = 'na-' + (eat > 0.5 || (hear > 0.3 && grip > 0.5) || (hear < 0.02 && t > T.longs) ? 'fist' : 'open'); CAST.use(el, 'na', hand.slice(3), lies, {});
    CAST.lay(el, hand, S, mix(mix(bend(lies, -1), bend(heart, -1), eat), bend(out, 1), hear), mix(mix(lies, heart, eat), out, hear)); CAST.reach(el, 'fa', K(94, -92), { side: 1, turn: 70 });      // (this arm lies on his knee, and its hand hangs down before it)
  }

  // ---- the names
  const lit = (k, a, b, from, to) => { F[k].op = on(t, from, to) ? go(t, from, from + 0.35) * (1 - go(t, to - 0.35, to)) : 0; name(E[k], between(t, a, b, 0.18)); };
  F.iody.u = su + 204; F.iody.y = 450; F.iody.sx = F.iody.sy = 0.74; F.igir.u = F.gir.u + 70; F.igir.y = 428; F.igir.sx = F.igir.sy = 1.05;
  lit('iody', T.home, NOW(3.95), NOW(2.45), NOW(4.35)); lit('igir', NOW(5.45), NOW(6.2), NOW(5.2), NOW(6.6)); lit('ichr', NOW(6.1), NOW(7.2), T.comes, NOW(8.6)); lit('iapo', T.hears, T.hears + 1.2, T.hears - 0.2, T.hears + 2.1); lit('iach', T.sits, T.sits + 1.3, T.sits + 0.1, T.sits + 2.4);
}

kit.scene('s11', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's11', PANEL);
    w.label.textContent = w.line.textContent = ''; w.ornU = [-9000, -9000];
    const NS = 'http://www.w3.org/2000/svg', edge = document.createElementNS(NS, 'g'); w.band.querySelector('.s11-bot').after(edge); let was = '';       // (the brush goes over the borders of the picture too)
    this.hairs = (s) => { if (s !== was) { edge.innerHTML = s; was = s; } };
    this.wipe = kit.stage.querySelector('#s11-wipe rect'); this.places = CAST.grounds(w.band, 's11', [[N0, FAR, 'night']]);
    // the last picture of scene 10, and he by himself, cut out of it
    const shapes = [HIM.cloak, ...HIM.black, HIM.hair].map((d) => '<path d="' + d + '" style="fill:#fff;stroke:#fff;stroke-width:11;stroke-linejoin:round"/>').join(''), pic = '<image href="' + window.LAST + '" width="1920" height="1080" ';
    this.last = kit.h('<div style="position:absolute;inset:0"><svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:100%;height:100%"><defs><mask id="s11-him" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">' + shapes + '</mask></defs>' + pic + 'class="all"/><g mask="url(#s11-him)">' + pic + 'class="him"/></g></svg></div>');
    kit.stage.append(this.last);
  },
  render(t) {
    const w = this.w, [rot, s, u0, y0] = camera(t), half = Math.min(1380, 1180 / s + 260), F = {}; w.rot = rot;
    const set = (k, svg) => { const e = w.el[k]; if (e.last !== svg) { e.innerHTML = svg; e.last = svg; } };
    w.figs.forEach((f) => { const z = f.s ?? 1; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, F, w, rot, half, set);
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 ? 0 : g.op, g.r); });
    w.orn.forEach((el) => V.place(el, 0, 704, 1, 1, 0)); V.turn(w, rot);
    const edge = front(t), night = on(t, T.lifts - 0.6, T.over + 2.3); this.places(rot, [night ? [edge, FAR] : [9e4, 9e4]]); this.hairs(night ? hairs(t, rot) : '');
    // the light goes out of the last picture, first round him, then of himself
    const all = 1 - go(t, T.drain, T.drain + 0.62), him = 1 - go(t, T.drain + 0.62, T.drain + 1.0), dark = go(t, T.drain, T.drain + 0.6), L = this.last;
    L.style.display = him > 0.004 ? '' : 'none'; L.querySelector('.all').style.opacity = all.toFixed(3); const h = L.querySelector('.him').style; h.opacity = him.toFixed(3); h.filter = 'brightness(' + lerp(1, 0.16, dark).toFixed(3) + ') saturate(' + lerp(1, 0.5, dark).toFixed(3) + ')';
    if (w.gradeEl) w.gradeEl.style.opacity = (0.34 * go(t, T.hears - 0.9, T.hears + 0.2) * (1 - go(t, T.over, T.over + 1.2)) + 0.3 * go(t, T.sits - 0.5, T.sits + 0.9) +0.2 * go(t, T.end - 0.8, T.end)).toFixed(3);
    const st = w.band.style; st.transformOrigin = '0 0'; st.transform = 'translate(' + (960 - s * X(u0, rot)).toFixed(2) + 'px,' + (540 - s * y0).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
