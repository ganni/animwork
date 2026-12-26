// Episode 1, scene 13, "The dream", on the vase. Drawn with the black-figure kit (bookish/the-iliad/motion: shared.js + books.js) and the
// people of iliad/ep1 (people.js, people_fine.js, cast.js), and timed by its narration (window.CUES, from iliad/ep1/voice.mjs 13).
//
//   It begins with the last picture of scene 12. The dream comes from where Zeus is (from the right) and is only smoke until it needs a shape.
//   What it says goes round the king's head in letters, ТРОЙ, until his army has run away.
//   The army as corn in the west wind (2.147): the spears stand among the ears, and one wave goes through all of it.
//   Everyone runs to the left; only Odysseus runs to the right. He has the king's staff until the end, and the king has nothing in his hand.
//   Thersites stands where Achilles stood in scenes 6 to 8, and says the same things. What he only speaks of is scratched, and the blow scatters it.
//   u 0 the dark beach   1500 the real Nestor   -1400 the king's bed (black ground)   -2820 the ring   -4400 the captain   -4980 the soldier   -6200 the ships
const { seg, eo, eio, lerp } = kit;
const V = window.VASE, CUES = window.CUES, LINES = CUES.filter((c) => c.say), END = NOW(CUES.at(-1).end);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = (i, k = 0) => { const s = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };
const n1 = (x) => x.toFixed(2), RAD = Math.PI / 180;
const setT = (el, s) => el && el.setAttribute('transform', s);
const go = (t, a, b) => eio(seg(t, a, b)), between = (t, a, b, f = 0.3) => go(t, a, a + f) * (1 - go(t, b - f, b)), bump = (t, a, b) => Math.sin(Math.PI * seg(t, a, b)) ** 2;
const mix = (a, b, p) => a.map((v, i) => lerp(v, b[i], p)), on = (t, a, b) => t >= a && t < b;

// ---------------------------------------------------------------- when things happen (the words that fall inside a sentence: from the pauses in the voice)
const T = {
  dream: 8.0, like: 11.48, says: 12.55, arm: 13.87, troy: 14.75, lie: 17.62, wake: 19.75, round: 21.94, believes: 23.98,
  test: 25.55, there: 29.05, stands: 30.36, hopeless: 31.43, home: 33.32, peek: 34.2, corn: 35.65, run: 37.15, go: 37.77, ended: 39.97, athena: 42.25, hand: 43.6, up: 45.1, against: 45.75, take: 47.15,
  sir: 47.75, sit: 50.9, people: 52.1, mind: 54.7, thank: 57.13, runs: 58.0, blow: 60.3, you: 61.8, down: 63.75, betters: 64.65, all: 66.5, one: 67.5, thers: 71.75, kings: 73.1,
  what: 76.675, king: 77.895, bronze: 80.215, women: 82.245, gave: 83.685, robbed: 86.285, worth: 88.665, took: 91.375, home2: 94.85, chew: 96.19, hit: 99.75, laugh: 100.15, welt: 102.3, sits: 104.79, tear: 106.31, sick: 107.84, last: 109.95, end: CUES.at(-1).end,
};
NOW.all(T, LINES);                                                     // (in the reading that is heard: iliad/ep1/when.js)

// ---------------------------------------------------------------- who is where
const OLY = 650;                                                       // Olympus' white clay stands at the right edge, as in the last picture of scene 12; gone after the first turn
const S = 1, NB = 1500, B1 = -700, BD = -1400, B2 = -2000, RG = -2820, CA = -4400, CO = -4980, SH = -6200, OD = SH + 700;
const AGA = RG + 235, SEAT = AGA + 30, THR = RG - 110, DRM = BD + 330;
const MEN = [...[-742, -662, -582, -502].map((u) => [u, false]), ...[470, 550, 630, 710].map((u) => [u, true])];      // as in scenes 1, 6, 7 and 8
const X = (u, rot = 0) => V.CX + V.R * Math.sin(clamp((u - rot) / V.R, -1.5, 1.5));

const line = (d, w, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" style="stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>';
const fill = (d, c = 'glaze', style = '') => '<path class="' + c + '"' + (style ? ' style="' + style + '"' : '') + ' d="' + d + '"/>';
const INK = 'stroke:#17110E;stroke-width:1.8;stroke-linejoin:round', RIM = 'stroke:var(--accent);stroke-width:2.4;paint-order:stroke;stroke-linejoin:round', GOLD = '#EBC27A';
// ---- scratched: thin lines that draw themselves (dark on the clay, clay on the black ground)
const scratch = (list, w = 2.4) => '<g fill="none" style="stroke:var(--ground)" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round">' + list.map((l) => { const [d, wide] = [l].flat(); return '<path class="dr" pathLength="1" stroke-dasharray="1 2"' + (wide ? ' style="stroke-width:' + wide + ';stroke-linecap:butt"' : '') + ' d="' + d + '"/>'; }).join('') + '</g>';       // ([line, how wide]: a line of its own width)
const etch = (el, t, a, each = 0.12, dur = 0.5) => el.querySelectorAll('.dr').forEach((e, j) => { const p = go(t, a + each * j, a + each * j + dur); e.style.strokeDashoffset = (1 - p).toFixed(3); e.style.opacity = p > 0.004 ? 1 : 0; });
const ghost = (s) => '<g filter="url(#s13-ghost)">' + s + '</g>';

// ---- the king's bed; and he in it, from the hips up. Drawn with the pillow on the left
const leg = (x) => '<g transform="translate(' + x + ' 0)">' + fill('M-9 -64 H9 L7 -52 L10 -46 L6 -38 C10 -30 10 -20 5 -14 L8 -7 L6 0 H-6 L-8 -7 L-5 -14 C-10 -20 -10 -30 -6 -38 L-10 -46 L-7 -52 Z', 'glaze', RIM) + line('M-8 -52 H8 M-7 -45 H7 M-6 -14 H6', 1.4, 'clay-line') + '<circle class="clay" cx="0" cy="-27" r="2.6"/></g>';
const meander = (a, b, y) => { let d = ''; for (let x = a; x < b - 10; x += 15) d += 'M' + x + ' ' + (y + 4) + ' v-8 h10 v5 h-5 v-2 '; return line(d, 1.3, 'clay-line'); };
const bed = () => leg(-196) + leg(172) + fill('M-214 -76 H190 V-58 H-214 Z', 'glaze', RIM) + meander(-206, 186, -67) + fill('M-222 -132 C-214 -140 -206 -136 -207 -126 L-203 -76 L-214 -76 Z', 'glaze', RIM) + fill('M-208 -92 C-120 -96 100 -95 186 -91 L187 -76 H-210 Z', 'white', INK) + line('M-190 -84 H176', 1.2) +
  fill('M-206 -92 C-212 -112 -196 -118 -168 -117 C-138 -117 -122 -110 -126 -92 Z', 'red', INK) + line('M-196 -96 C-198 -108 -186 -112 -170 -112 M-140 -96 C-136 -104 -140 -110 -150 -112', 1.2, 'white-line') + line('M-207 -112 l-9 -5 M-207 -98 l-10 2 M-208 -105 l-11 -1', 2.2, 'white-line');
const cover = () => fill('M-34 -96 C-30 -122 0 -130 40 -128 C78 -132 112 -122 146 -126 C160 -140 178 -136 182 -118 L190 -92 C194 -74 190 -52 192 -34 L180 -28 L168 -35 L154 -27 L140 -34 L124 -26 L108 -34 L92 -26 L76 -34 L60 -26 L44 -34 L28 -27 L12 -34 L-4 -28 L-16 -36 L-26 -30 C-30 -50 -38 -76 -34 -96 Z', 'red', INK) +
  line('M-29 -47 C40 -40 130 -40 191 -48 M-30 -53 C40 -46 130 -46 191 -54', 2, 'white-line') + line('M-16 -110 C20 -120 60 -116 100 -118 M-24 -92 C30 -104 90 -100 150 -112 M150 -122 C158 -100 160 -80 158 -58 M178 -120 C184 -100 184 -80 182 -58 M120 -96 C122 -84 122 -72 120 -58 M70 -94 C72 -82 70 -70 72 -58 M20 -92 C18 -80 22 -70 20 -58', 1.4);
const SHUT = line('M10.4 -30 Q17.4 -24.4 25.2 -30.2', 1.6, 'clay-line') + line('M13 -27.4 l-1.6 2.2 M17.6 -26.6 v2.4 M22 -27.6 l1.4 2', 1, 'clay-line');
const lids = (svg) => svg.replace('<g class="open">', '<g class="shut" style="opacity:0">' + SHUT + '</g><g class="open">');
const hand2 = (c, a, e, b, w, list, white) => list.map((h) => CAST.arm(c + '-' + h, a, e, b, w, h, white)).join('');
const inHand = (svg, thing) => svg.replace(/(<g class="hand"[^>]*>)/, '$1' + thing);
const sleeper = () => '<g class="bod">' + lids(CAST.agamemnon({ bust: true, no: ['kst', 'na'], add: hand2('na', [34, -172], [44, -128], [36, -88], 14, ['open']) })) + '</g>';

// ---- the dream: Nestor, but thin and long, and from the hips down only smoke
const dream = () => '<g mask="url(#s13-fade)"><g transform="scale(.84 1.1)">' + CAST.nestor({ no: ['stick', 'na'], add: hand2('na', [18, -192], [42, -160], [80, -152], 11, ['open', 'point']) }) + '</g></g>';
const smoke = (t, q, len = 330, w = 25) => {                            // q 0: it flies, its head on the left; q 1: it stands upright beside the bed
  const N = 30, P = Array.from({ length: N + 1 }, (_, i) => { const s = i / N; return mix([len * (s - 0.4), -214 + (12 + 34 * s) * Math.sin(s * 7.4 - t * 4.2)], [(10 + 24 * s) * Math.sin(s * 6.2 - t * 2.6), -292 * (1 - s) - 4], q); });
  const L = [], R = []; P.forEach((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(N, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, s = i / N, h = w * (Math.sin(Math.PI * s ** 0.55) * (1 - 0.55 * s) + 0.03), nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l; L.push(n1(p[0] + nx * h) + ' ' + n1(p[1] + ny * h)); R.unshift(n1(p[0] - nx * h) + ' ' + n1(p[1] - ny * h)); });
  return 'M' + [...L, ...R].join(' L') + ' Z';
};
const WISP = '<path class="white s0" style="stroke:var(--accent);stroke-width:1.6;stroke-linejoin:round"/><path class="white s1" style="opacity:.6"/><path class="white s2" style="opacity:.6"/>';
const wisp = (el, t, q) => { el.querySelector('.s0').setAttribute('d', smoke(t, q)); const a = el.querySelector('.s1'), b = el.querySelector('.s2'); a.setAttribute('d', smoke(t + 1.3, q, 250, 5)); setT(a, q > 0.5 ? 'translate(16 0)' : 'translate(24 -26)'); b.setAttribute('d', smoke(t + 2.4, q, 270, 4)); setT(b, q > 0.5 ? 'translate(-18 0)' : 'translate(34 24)'); };

// ---- what is scratched: walls, ships, a house, tripods, the labyrinth
// Troy, in lines: the wall and the gate of CAST.troy and CAST.gate. Stones that lean back, clay brick upright on them with the round ends of its beams, round humps on top; the gate two upright slabs and one great stone across
const humps = (n, w, m = 1) => (' c' + n1(0.1 * w * m) + ' -11 ' + n1(0.9 * w * m) + ' -11 ' + n1(w * m) + ' 0').repeat(n), ring = (x, y, r) => 'M' + n1(x - r) + ' ' + y + ' a' + r + ' ' + r + ' 0 1 0 ' + 2 * r + ' 0 a' + r + ' ' + r + ' 0 1 0 ' + -2 * r + ' 0', row = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join(' ');
const TROY = ['M-150 0 L-144.5 -50 V-76' + humps(7, 14.4), 'M150 0 L144.5 -50 V-76' + humps(7, 14.4, -1), 'M-51 0 L-42.2 -80 V-123' + humps(6, 14.07) + ' V-80 L51 0',
  ['M0 0 V-42', 23], 'M-26 -43 L-24 -54 C-10 -57 10 -57 24 -54 L26 -43 Z M-22 0 L-20 -43 M22 0 L20 -43',
  'M-144.5 -50 H-45.5 M144.5 -50 H45.5 M-42.2 -80 H42.2 M-144.5 -63 H-44 M144.5 -63 H44 M-42.2 -93 H42.2', row(7, (i) => ring(-137 + 14 * i, -56.5, 1.7) + ' ' + ring(137 - 14 * i, -56.5, 1.7)) + ' ' + row(6, (i) => ring(-35 + 14 * i, -86.5, 1.7)),
  'M-148 -18 H-49 M148 -18 H49 M-146.3 -35 H-47 M146.3 -35 H47 M-48 -27 H-21 M48 -27 H21 M-45 -56 H-25 M45 -56 H25', 'M-116 0 V-18 M-82 0 V-18 M-130 -18 V-35 M-96 -18 V-35 M-66 -18 V-35 M-112 -35 V-50 M-78 -35 V-50 M112 0 V-18 M76 0 V-18 M128 -18 V-35 M92 -18 V-35 M64 -18 V-35 M114 -35 V-50 M80 -35 V-50 M-35 0 V-27 M35 0 V-27 M-14 -57 V-80 M18 -57 V-80'];
const SHIP = ['M-74 -10 C-52 12 50 12 72 -20 C84 -38 74 -46 66 -40', 'M-74 -10 L-92 2 L-62 4', 'M0 2 V-88', 'M-36 -82 H36 C44 -58 42 -42 34 -26 H-34 C-26 -44 -28 -62 -36 -82 Z', 'M-30 -62 H40 M-29 -44 H38', 'M-40 0 l-10 18 M-20 4 l-10 16 M0 5 l-10 16 M20 4 l-10 16 M40 0 l-10 18', 'M-104 22 q11 -9 22 0 q11 9 22 0 q11 -9 22 0 q11 9 22 0 q11 -9 22 0 q11 9 22 0 q11 -9 22 0 q11 9 22 0'];
// home: an open hall, as in scene 2 (two columns, a beam, over it the round ends of the logs; no walls, no gable). His wife and his child stand in it
const post = (x) => 'M' + (x - 5) + ' -101 L' + (x - 3.4) + ' 0 M' + (x + 5) + ' -101 L' + (x + 3.4) + ' 0 M' + (x - 5) + ' -101 C' + (x - 10) + ' -103 ' + (x - 10) + ' -107 ' + (x - 9) + ' -109 H' + (x + 9) + ' C' + (x + 10) + ' -107 ' + (x + 10) + ' -103 ' + (x + 5) + ' -101 Z';
const HOUSE = ['M-88 0 H88', post(-74), post(74), 'M-86 -109.5 H86 V-116 H-86 Z', row(11, (i) => ring(-78 + 15.6 * i, -122, 3)), 'M-90 -128 H90 V-134 H-90 Z'];
// (small people are drawn for their size: few lines, and none of them thinner than the hall's. She holds out her hand to the ship, he waves)
const small = (d, w = 2.3, body = 'none') => '<path style="fill:' + body + ';stroke:var(--ground);stroke-width:' + w + ';stroke-linecap:round;stroke-linejoin:round" d="' + d + '"/>', CLAY = 'var(--accent)';
const WIFE = small('M-14 0 C-12 -24 -10 -42 -7 -57 L-9 -71 C-6 -77 5 -77 8 -71 L6 -57 C9 -40 13 -20 15 0 Z', 2.3, CLAY) + small('M-7 -57 H6 M-13 -7 H14') + small(ring(-10.4, -92, 4), 2, CLAY) + small('M-4.4 -74 L-5 -82 C-12 -96 3 -104 8.6 -94 L12 -88 L9.2 -86.6 C9.6 -82 7.6 -80.6 4 -81 L4.4 -74', 2.3, CLAY) + small('M8.4 -95 C2 -95 -3 -91 -5.4 -83') + small('M1 -72 C7 -69 11 -66 15 -63 L29 -70 L31 -65 L15 -57 C9 -59 3 -62 0 -65 Z', 2, CLAY);
const CHILD = small('M-4.6 -16 V-1 H1 M4.6 -16 V-1 H10.4') + small('M-7.5 -36 C-9 -28 -10.4 -22 -11 -14 H11 C10.4 -22 8.6 -28 7 -36 C4 -39 -4 -39 -7.5 -36 Z', 2.3, CLAY) + small('M-8.8 -25 H8.8') + small('M-3.4 -38 C-11 -42 -10.6 -55 -0.6 -56 C6.4 -56.4 8.6 -51.6 9 -48.6 L11.8 -44.6 L9 -43.4 C9 -39.8 6.4 -38.8 2.8 -39', 2.3, CLAY) + small('M3 -33 L14 -41 L18 -53', 2.6);
const TRIPOD = ['M-34 -92 C-34 -56 -18 -42 0 -42 C18 -42 34 -56 34 -92 Z', 'M-22 -48 L-31 0 M0 -42 L0 0 M22 -48 L31 0', 'M-33 -83 H33', 'M-28 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0 M10 -103 a9 10 0 1 1 18 0 a9 10 0 1 1 -18 0', 'M-25 -28 H25', 'M-22 -72 l7 8 l7 -8 l7 8 l7 -8 l7 8 l7 -8'];
const tripod = () => line('M-20 -34 L-28 0 M0 -30 L0 0 M20 -34 L28 0', 4.4) + fill('M-32 -66 H32 C32 -40 18 -28 0 -28 C-18 -28 -32 -40 -32 -66 Z', '', 'fill:' + GOLD + ';' + INK) + fill('M-32 -62 H32 V-55 H-32 Z', 'red', 'stroke:#17110E;stroke-width:1.2') + [-22, 22].map((x) => '<circle cx="' + x + '" cy="-76" r="9" style="fill:none;stroke:#17110E;stroke-width:6"/><circle cx="' + x + '" cy="-76" r="9" style="fill:none;stroke:' + GOLD + ';stroke-width:2.8"/>').join('');

// ---- corn: a stalk that bends, and its ear
const EAR = (() => { let s = line('M0 0 V-46', 2.2) + line('M-7 -40 L-13 -66 M-3 -46 L-5 -74 M3 -46 L5 -74 M7 -40 L13 -66', 1.3); for (let i = 0; i < 5; i++) for (const k of [-1, 1]) s += '<path transform="translate(0 ' + (-4 - 9.5 * i) + ') scale(' + k + ' 1) rotate(26)" d="M0 1 C6 -2 7 -10 1 -15 C-3 -10 -3 -3 0 1 Z" style="fill:' + GOLD + ';stroke:#17110E;stroke-width:1.5;stroke-linejoin:round"/>'; return s + '<path transform="translate(0 -48)" d="M0 1 C5 -3 5 -10 0 -15 C-5 -10 -5 -3 0 1 Z" style="fill:' + GOLD + ';stroke:#17110E;stroke-width:1.5"/>'; })();
const stalk = () => '<path class="glaze-line st" stroke-width="4" style="stroke-linecap:round"/><path class="glaze-line lf" stroke-width="3" style="stroke-linecap:round"/><g class="ear">' + EAR + '</g>';
const bend = (el, h, a) => {                                            // the higher, the more it is bent; a: how far, in degrees, at the ear
  let x = 0, y = 0, d = 'M0 0', m; for (let i = 1; i <= 10; i++) { const q = a * (i / 10) ** 1.4 * RAD; x += h / 10 * Math.sin(q); y -= h / 10 * Math.cos(q); d += ' L' + n1(x) + ' ' + n1(y); if (i === 5) m = [x, y]; }
  el.querySelector('.st').setAttribute('d', d); el.querySelector('.lf').setAttribute('d', 'M' + n1(m[0]) + ' ' + n1(m[1]) + ' q' + n1(10 + a * 0.3) + ' -34 ' + n1(30 + a * 0.5) + ' ' + n1(-20 + Math.abs(a) * 0.3)); setT(el.querySelector('.ear'), 'translate(' + n1(x) + ' ' + n1(y) + ') rotate(' + n1(a * 1.15) + ')');
};
const FIELD = Array.from({ length: 13 }, (_, i) => RG - 1190 + 78 * i), CORN = Array.from({ length: 42 }, (_, i) => ({ u: RG - 1230 + 27 * i + 12 * hash(i, 1), h: 262 + 52 * hash(i, 2), back: i % 2 > 0 }));

// ---- Odysseus with the king's staff, and what else he can do with his hands; the king who speaks; Thersites
const KST = '<g transform="scale(1.19) translate(-84 178)">' + window.PEOPLE.agamemnon({ plain: true }).match(/<g class="kst">.*?<\/g>/)[0] + '</g>';
const NA = [[35, -198], [56, -160], [40, -203], 14.4], FA = [[-32, -202], [-36, -166], [20, -160], 14];
const odysseus = () => CAST.odysseus({ no: ['na', 'fa'], add: hand2('na', ...NA, ['open', 'fist', 'point']) + inHand(CAST.arm('na-staff', ...NA, 'fist'), KST) }).replace('<g class="w-up">', '<g class="w-up">' + hand2('fa', ...FA, ['open', 'fist']) + inHand(CAST.arm('fa-staff', ...FA, 'fist'), KST));
const CLOAK = fill('M-30 -206 C-46 -190 -56 -120 -62 -64 L-50 -70 L-40 -58 L-28 -68 L-16 -56 L-4 -68 L10 -58 L18 -70 C18 -120 24 -170 30 -204 C12 -214 -14 -214 -30 -206 Z', 'red', INK) + line('M-24 -196 C-34 -150 -40 -110 -42 -70 M-8 -200 C-14 -150 -18 -110 -18 -68 M10 -200 C8 -150 4 -110 4 -68', 1.4) + line('M-60 -76 L-50 -81 L-40 -70 L-28 -79 L-16 -67 L-4 -79 L10 -69 L18 -80', 2, 'white-line');
const thersites = () => CAST.thersites({ no: ['na'], add: hand2('na', [20, -198], [46, -166], [78, -186], 10, ['open', 'fist', 'point']) });
const throne = () => V.seated().split('<path class="glaze" d="M-30 -190')[0];
const sitting = () => CAST.agamemnon({ seated: true, no: ['kst', 'na'], add: hand2('na', [34, -172], [66, -142], [100, -162], 14, ['open', 'fist']) + inHand(CAST.arm('na-tri', [34, -172], [66, -142], [100, -162], 14, 'fist'), '<g transform="rotate(-34) translate(-2 30) scale(.72)">' + tripod() + '</g>') });
const ashore = (k) => V.beached(k).replace(/<rect class="glaze" x="-112"[\s\S]*?V-72"\/>/, '<path class="glaze-line" stroke-width="2" d="M0 -194 L-186 0 M0 -194 L200 -34"/>');
const setSail = (k) => V.ship(k).replace(/(<path class="glaze" d="M-102[\s\S]*?V-72"\/>)/, '<g class="sail">$1</g>');
const asleep = () => '<g transform="translate(150 -30) rotate(-90)">' + lids(CAST.nestor({ no: ['stick', 'na'], add: CAST.arm('na', [18, -192], [34, -158], [12, -132], 11, 'open') })) + '</g>';
const SNORE = ['M0 0 C10 -16 26 -10 22 2 C18 12 6 8 10 -2', 'M24 -24 C36 -44 56 -36 50 -20 C45 -8 30 -14 36 -26', 'M56 -54 C72 -78 96 -66 88 -46 C80 -32 62 -40 70 -56'];

// ---- the men who sit down again: where, which man, when
const BACK = [['ca0', CA, 1, true, T.people + 0.35], ['ca1', CA - 96, 3, true, T.people + 0.75], ['ca2', CA - 178, 6, true, T.people + 1.05], ['ca3', CA + 214, 7, true, T.people + 1.3], ['ca4', CA + 294, 2, true, T.people + 1.55],
  ['co0', CO, 4, true, T.down + 0.25], ['co1', CO - 152, 0, true, T.betters + 0.5], ['co2', CO - 236, 5, true, T.all + 0.1], ['co3', CO - 318, 2, true, T.all + 0.35]].map(([k, u, m, flip, at]) => ({ k, u, m, flip, at }));
const RUN = [[-430, 1], [-300, 4], [-190, 7], [-60, 0], [60, 3], [190, 2], [310, 5], [440, 6]], SLEEP = [[-190, 2], [170, 5]], PAIR = [[-250, 6], [-110, 1], [150, 3], [330, 4]];
const HEAP = [[-112, 704, 0.84], [94, 704, 0.86], [162, 704, 0.86], [96, 613, 0.8], [160, 613, 0.8], [98, 528, 0.72], [158, 528, 0.72]], WOMEN = [['briseis', -178, 0.86], ['chryseis', -236, 0.84]];

const LITTLE = [4, 1, 6, 3, 2], LAUGH = '<path class="red" d="M17 -15 C20 -18 28 -18.4 31 -15.4 C30 -8 26 -4.4 21.6 -5 C18.4 -7 16.8 -11 17 -15 Z" style="stroke:var(--accent);stroke-width:1.3"/><path class="white" d="M19 -15.4 C22 -17 27 -17.2 29.6 -15.4 L28.6 -12.6 C26 -13.8 22 -13.6 19.6 -12.4 Z"/>';

const word = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscr(w), name: true }), over = (k, u, y, w) => ({ k, u, y, s: 1, svg: V.inscrW(w, true), name: 'flat' });
const PANEL = {
  cap: '',
  figs: () => [
    { k: 'defs', u: 0, svg: '<defs><filter id="s13-ghost" filterUnits="userSpaceOnUse" x="-220" y="-440" width="440" height="480" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="1.1" result="a"/><feMorphology in="SourceAlpha" operator="erode" radius="1.1" result="b"/>' +
      '<feComposite in="a" in2="b" operator="out" result="c"/><feFlood flood-color="#17110E"/><feComposite in2="c" operator="in"/></filter><linearGradient id="s13-gr" gradientUnits="userSpaceOnUse" x1="0" y1="-176" x2="0" y2="-34"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="s13-fade" maskUnits="userSpaceOnUse" x="-220" y="-440" width="440" height="470"><rect x="-220" y="-440" width="440" height="470" fill="url(#s13-gr)"/></mask></defs>' },
    // the dark beach; the real Nestor on it
    ...[-490, 430].map((d, i) => ({ k: 'ns' + i, u: d, y: 646, s: 0.85, svg: ashore('s13-ns' + i) })), ...SLEEP.map(([d, m], i) => ({ k: 'sl' + i, u: d, s: 0.8, flip: i > 0, svg: CAST.fallen(m) })),
    { k: 'nsh', u: NB - 330, y: 646, s: 0.85, svg: ashore('s13-nsh') }, { k: 'nes', u: NB, s: 1, svg: asleep() }, { k: 'sno', u: NB - 118, y: 610, s: 0.9, svg: scratch(SNORE, 3) }, over('ines', NB + 60, 560, 'НЭСТОР'),
    // the king's bed, on black
    { k: 'b0', u: OLY, s: 1, svg: CAST.border() }, { k: 'b1', u: B1, s: 1, svg: CAST.border() }, { k: 'b2', u: B2, s: 1, svg: CAST.border() }, ...Array.from({ length: 26 }, (_, i) => ({ k: 'st' + i, u: B2 + 60 + 46 * i + 24 * hash(i, 1), y: 316 + 110 * hash(i, 2), s: 0.7 + 0.7 * hash(i, 3), svg: fill('M0 -5 L1.4 -1.4 L5 0 L1.4 1.4 L0 5 L-1.4 1.4 L-5 0 L-1.4 -1.4 Z', 'white') })),
    { k: 'trd', u: BD - 70, y: 530, s: 0.94, svg: scratch(TROY, 2.6) }, { k: 'kgt', u: BD - 68, y: 406, s: 0.27, svg: CAST.agamemnon({ no: ['kst', 'na'], add: CAST.arm('na', [34, -194], [62, -226], [56, -270], 14, 'open') }) }, ...LITTLE.map((m, i) => ({ k: 'he' + i, u: BD - 420 + 44 * i, y: 530, s: 0.31, svg: CAST.soldier(m, { stand: true }) })),
    { k: 'bed', u: BD, flip: true, svg: bed() }, { k: 'kin', u: BD, flip: true, svg: sleeper() }, { k: 'cov', u: BD, flip: true, svg: cover() }, { k: 'drm', u: DRM, flip: true, svg: dream() }, { k: 'wsp', u: 600, svg: WISP }, over('idr', DRM - 6, 376, 'НЭСТОР'),
    // the ships
    { k: 'sea', u: 0, raw: true, svg: '<path class="sea" d="M0 0"/>' }, ...[[330, 0], [890, 1]].map(([d, i]) => ({ k: 'sb' + i, u: SH + d, y: 646, s: 0.85, svg: ashore('s13-sb' + i) })), ...[-126, -6, 114].map((d, i) => ({ k: 'pr' + i, u: SH - 40 + d * 0.85, s: 1, svg: fill('M-5 -60 H5 V0 H-5 Z', 'glaze', RIM) })), { k: 'sgo', u: SH - 40, y: 646, s: 0.85, flip: true, svg: setSail('s13-sgo') },
    // the ring
    ...CORN.filter((c) => c.back).map((c, i) => ({ k: 'e' + i, u: c.u, s: 1, svg: stalk() })), ...FIELD.map((u, i) => ({ k: 'c' + i, u, flip: true, s: CAST.tall(i + 2), svg: CAST.soldier(i + 2, { stand: true }) })), ...CORN.filter((c) => !c.back).map((c, i) => ({ k: 'f' + i, u: c.u, s: 1, svg: stalk() })),
    ...RUN.map(([d, m], i) => ({ k: 'r' + i, u: RG + d, flip: true, s: CAST.tall(m), svg: '' })),
    ...HEAP.map(([d, y, s], i) => ({ k: 'tp' + i, u: AGA + d, y, s, svg: scratch(TRIPOD, 2.7) })), ...WOMEN.map(([n, d, s], i) => ({ k: 'wo' + i, u: AGA + d, s, flip: d > 0, svg: ghost(CAST[n]()) })), { k: 'gac', u: RG + 62, s: 1, svg: ghost(CAST.achilles({ hang: true, kneel: false })) },
    ...MEN.flatMap(([u, flip], i) => [{ k: 'v' + i, u: RG + u, flip, s: CAST.tall(i), svg: CAST.soldier(i, { stand: true, spear: false }) }, { k: 'm' + i, u: RG + u, flip, s: CAST.tall(i), svg: CAST.soldier(i) }]),
    { k: 'thr', u: SEAT, flip: true, svg: throne() }, { k: 'ks', u: SEAT, flip: true, svg: sitting() }, { k: 'kq', u: SEAT, flip: true, svg: CAST.agamemnon({ seated: true }) }, { k: 'kr', u: AGA, flip: true, svg: CAST.riser() }, { k: 'kw', u: AGA, flip: true, svg: CAST.agamemnon() }, { k: 'kt', u: AGA, flip: true, svg: CAST.speaker() },
    { k: 'trw', u: RG + 6, y: 520, s: 1.05, svg: scratch(TROY, 2.6) }, { k: 'shs', u: RG + 60, y: 470, s: 1, svg: scratch(SHIP, 2.6) }, { k: 'hou', u: RG - 226, y: 520, s: 1, svg: scratch(HOUSE, 2.6) }, { k: 'wif', u: RG - 256, y: 519, s: 1, svg: WIFE }, { k: 'kid', u: RG - 200, y: 519, s: 1, svg: CHILD },
    ...[0, 1, 2].map((i) => ({ k: 'lv' + i, u: RG + 60, y: 402, s: 0.66, svg: scratch(SHIP, 3.2) })), { k: 'thi', u: THR, svg: thersites() },
    // those who run, those who are made to sit down, Athena, Odysseus
    ...BACK.flatMap(({ k, u, m, flip }) => [{ k: 'a' + k, u, flip, s: CAST.tall(m), svg: CAST.soldier(m, { stand: true, bare: k !== 'ca0', hand: 'open', spear: false }) }, { k: 'z' + k, u, flip, s: CAST.tall(m), svg: CAST.soldier(m) }]),
    { k: 'hdk', u: CA - 92, y: 612, s: 1, flip: true, svg: CAST.head('agamemnon') }, ...LITTLE.slice(1).map((m, i) => ({ k: 'te' + i, u: CA - 196 - 42 * i, y: 446, flip: true, s: 0.27, svg: CAST.soldier(m, { stand: true, spear: false }) })),
    { k: 'ath', u: OD + 96, flip: true, svg: CAST.athena({ no: ['na'], add: CAST.arm('na', [-14, -188], [12, -158], [58, -170], 9.8, 'open', true) }) }, { k: 'ody', u: OD, svg: odysseus() }, { k: 'clo', u: OD, s: 0.94, flip: true, svg: CLOAK },
    ...['Т', 'Р', 'О', 'Й'].map((c, i) => ({ k: 'lt' + i, u: BD, y: 400, s: 1.35, svg: V.inscrW(c, true) })),
    over('iaga', AGA + 6, 352, 'АГАМЭМНОН'), word('iath', OD + 186, 470, 'АФИНА'), word('iody', OD - 92, 480, 'ОДИССЭЙ'), over('iod2', CA + 126, 352, 'ОДИССЭЙ'), word('ithi', THR - 78, 500, 'ТЭРСИТ'),
  ],
};
const EB = CORN.filter((c) => c.back), EF = CORN.filter((c) => !c.back);

// ---------------------------------------------------------------- how they move
const says = (who, t) => LINES.reduce((m, l) => (l.who === who ? Math.max(m, clamp(Math.min((t - l.start - 0.1) / 0.3, (l.end - 0.2 - t) / 0.4))) : m), 0);
function name(el, lit) {
  const s = el.firstChild.style;
  s.paintOrder = 'stroke'; s.stroke = 'var(--lit,#F1E6D2)'; s.strokeWidth = (3.4 * lit).toFixed(2); s.strokeLinejoin = 'round'; s.strokeOpacity = lit.toFixed(2); s.fillOpacity = lerp(0.72, 1, lit).toFixed(2);
}
const walk = (w, F, k, p, f) => { F[k].y = 704 + walkLegs(V, w.el[k], p, f); };
const face = (F, k, p) => { F[k].sx *= CAST.round(Math.cos(Math.PI * p)); };       // p from 0 to 1: he turns round
// ---- whole bodies (bodies.js) for those who run and for the two blows: such a drawing takes the place of the standing figure k, or gives it back (no drawing)
const whole = (w, k, svg) => { const e = w.el[k]; let g = e.querySelector('.whole'); if (!g) { if (!svg) return; g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.setAttribute('class', 'whole'); e.append(g); } g.innerHTML = svg || ''; [...e.children].forEach((c) => { if (c !== g) c.style.display = svg ? 'none' : ''; }); };
const FAST = 640;                                                       // how fast they run (u a second)
const run = (w, k, m, u, t, i, o = {}) => whole(w, k, BODY.runner(m, { d: -u / CAST.tall(m) + 217 * i, t, mode: i % 3, ...o }));        // (to the left; the steps go with the ground)
// a man who pushes a ship: q from 0 (he still runs) to 1
const push = (u, i, q) => { const d = -u + 90 * i; return { d, high: lerp(1, 0.62, q), ph: d / 470, lean: lerp(15, 42, q), head: lerp(-11, -30, q), armN: [lerp(20, 58, q), lerp(80, 12, q)], armF: [lerp(20, 48, q), lerp(80, 16, q)] }; };
// they go with the ship to the edge of the water and stop there, stand up straight, and throw up their arms
const AFLOAT = T.ended + 1.36, shove = (t) => (t < AFLOAT ? slide(t) : slide(AFLOAT) + (slide(AFLOAT) - slide(AFLOAT - 0.02)) / 0.02 * 0.13 * (1 - Math.exp((AFLOAT - t) / 0.13)));
const cheer = (how, t, i) => { const c = seg(t, AFLOAT + 0.1 + 0.05 * i, AFLOAT + 0.46 + 0.05 * i); if (!c) return {}; const { legs, hy } = BODY.running(how.ph, how.high), h = Math.sin(t * 10 + i * 1.9); return BODY.moves([[0, { legs, hy, lean: how.lean, head: how.head, armN: how.armN, armF: how.armF }], [1, { ...BODY.stand(0, -131 - 3 * h, [17], [-22]), lean: -5 + 2 * h, head: -9, armN: [i % 2 ? 152 + 9 * h : 128 + 14 * h, 22], armF: [160 - 9 * h, 18] }]], c); };
// Odysseus strikes at the moment 0: back on his far leg, then his whole weight goes over the near one, and the far foot comes after
const BLOW = [
  [-0.62, { hx: -4, hy: -129, near: [24], far: [-28], lean: 1, head: 0, armN: [52, 76], armF: [14, 34], tn: -8 }],
  [-0.15, { hx: -20, hy: -122, near: [18, 0, 15], far: [-38], lean: -13, head: 8, armN: [150, 54], armF: [52, 30], tn: -34 }],
  [0, { hx: 15, hy: -110, near: [57], far: [-44, 36], lean: 22, head: -10, armN: [84, 8], armF: [-48, 26], tn: 74 }, 1.7],
  [0.1, { hx: 19, hy: -106, near: [57], far: [-43, 42], lean: 28, head: -12, armN: [74, 9], armF: [-56, 26], tn: 82 }, 0.7],
  [0.34, { hx: 20, hy: -107, near: [57], far: [-43, 42], lean: 26, head: -14, armN: [74, 12], armF: [-50, 28], tn: 80 }],
  [0.72, { hx: 36, hy: -124, near: [57], far: [-2, 14, 13], lean: 9, head: -5, armN: [56, 44], armF: [-8, 32], tn: 34 }],
  [1.05, { hx: 43, hy: -131, near: [57], far: [23], lean: 1, head: -2, armN: [46, 70], armF: [8, 32], tn: 0 }],
];
const strikes = (s, more = {}) => { const q = BODY.moves(BLOW, s); return { ...q, has: [q.tn, KST], ...more }; };
// the man he strikes: thrown forward, his arms fly up; then a hand at his neck, and he looks round
const STRUCK = [
  [0, { hx: 0, hy: -122, near: [34, 0, 10], far: [-46, 30], lean: 16, head: -12, armN: [30, 80], armF: [30, 80] }],
  [0.1, { hx: 14, hy: -108, near: [50], far: [-44, 40], lean: 36, head: -34, armN: [118, 14], armF: [100, 18] }, 0.6],
  [0.42, { hx: 26, hy: -101, near: [56], far: [-34, 34], lean: 42, head: -8, armN: [64, 26], armF: [52, 22] }],
  [0.95, { hx: 24, hy: -118, near: [56], far: [-12], lean: 20, head: 6, armN: [168, 118], armF: [22, 30] }],
  [2.0, { hx: 24, hy: -119, near: [56], far: [-12], lean: 18, head: 8, armN: [166, 116], armF: [20, 30] }],        // (he hears what he is; the hand comes down, and so does his head)
  [2.8, { hx: 18, hy: -127, near: [56], far: [-12], lean: 8, head: 15, armN: [16, 46], armF: [8, 24] }],
];

function anim(t, F, w) {
  const E_ = w.el, br = Math.sin(t * 2.1), hide = (...ks) => ks.forEach((k) => { F[k].op = 0; });

  // ---- the dark beach, and the smoke that comes over it; it stops beside the king's bed, and there it takes a shape
  SLEEP.forEach((_, i) => { F['sl' + i].y -= 1.2 * Math.sin(t * 1.6 + i); CAST.shut(E_['sl' + i]); });
  const W = F.wsp, D = F.drm, shape = go(t, T.like - 0.15, T.like + 0.75), gone = go(t, T.wake + 0.05, T.wake + 0.95), stand = go(t, T.dream + 1.7, T.dream + 3.3);
  W.u = t < T.dream - 0.3 ? lerp(760, -60, seg(t, 0.3, T.dream - 0.3) ** 0.9) : lerp(-60, DRM, go(t, T.dream - 0.3, T.dream + 2.7)); W.y = 704 - 20 * (1 - stand) + 7 * Math.sin(t * 1.5) * (1 - stand); W.op = t < T.like + 0.9 ? (1 - shape) * go(t, 0.15, 1.0) : t > T.wake ? 0.9 * bump(t, T.wake + 0.1, T.wake + 1.7) : 0; if (W.op) wisp(E_.wsp, t, t > T.wake ? 1 : stand);
  if (t > T.wake) { W.u = DRM + 40 * seg(t, T.wake, T.wake + 1.7); W.y = 704 - 90 * seg(t, T.wake, T.wake + 1.7) ** 1.4; }
  D.op = on(t, T.like - 0.2, T.wake + 1) ? shape * (1 - gone) : 0; D.y = 704 - 14 + 5 * Math.sin(t * 1.4) - 26 * gone; D.sx *= 0.9 + 0.1 * shape + 0.02 * Math.sin(t * 2.3); D.sy *= 1 + 0.06 * (1 - shape) + 0.1 * gone; D.r = -3 - 1.5 * Math.sin(t * 1.1); const talk = on(t, T.says, T.lie) ? Math.sin(t * 2.4) : 0;
  if (D.op) { const pt = go(t, T.arm - 0.15, T.arm + 0.35); CAST.use(E_.drm, 'na', pt > 0.4 ? 'point' : 'open', mix([66, -146], [84, -206 + 5 * talk], pt)); CAST.nod(E_.drm, 11 + 3 * talk - 5 * pt); }
  F.idr.op = between(t, T.like + 0.9, T.lie, 0.4);

  // ---- "arm your men, today you will take Troy": scratched into the black over him
  const drawn = on(t, T.arm - 0.2, T.lie); hide('trd', 'kgt'); LITTLE.forEach((_, i) => hide('he' + i));
  if (drawn) {
    LITTLE.forEach((_, i) => { const k = 'he' + i, o = F[k], a = T.arm - 0.1 + 0.13 * (LITTLE.length - 1 - i), y = o.y; o.op = go(t, a, a + 0.25); o.u += 9 * (t - T.arm); o.y = y + 0.31 * walkLegs(V, E_[k], 1, t * 7 + i); });
    F.trd.op = 1; etch(E_.trd, t, T.troy - 0.1, 0.07, 0.42); const k = go(t, T.troy + 0.75, T.troy + 1.05); F.kgt.op = k; F.kgt.y -= 5 * Math.abs(Math.sin(t * 7)); CAST.reach(E_.kgt, 'na', [58, -276 + 10 * Math.sin(t * 14)]); CAST.nod(E_.kgt, -10);
  }

  // ---- the king asleep; he starts up, looks for whoever that was, hears it all round him, believes it
  const K = E_.kin, up = go(t, T.wake + 0.1, T.wake + 0.75), start = bump(t, T.wake + 0.55, T.wake + 1.3), bel = go(t, T.believes - 0.1, T.believes + 0.5), breath = Math.sin(t * 1.5) * (1 - up);
  setT(K.querySelector('.bod'), 'translate(-20 ' + n1(-6 - 1.6 * breath) + ') rotate(' + n1(lerp(-79, -9, up) + 5 * start + 0.9 * breath) + ' 0 -92)'); CAST.shut(K, t < T.wake + 0.22 ? 1 : 0);
  const look = t < T.round ? between(t, T.wake + 1.0, T.round - 0.1, 0.25) : between(t, T.round + 0.75, T.round + 1.6, 0.25); CAST.nod(K, up ? -4 * up + 4 * Math.sin(t * 3.4) * between(t, T.round, T.believes) - 6 * bel : 6, Math.cos(Math.PI * look)); CAST.use(K, 'na', 'open', mix(mix(mix([4, -140], [44, -92], up), [70, -150], start), [30, -190], bel * bump(t, T.believes, T.believes + 2.4)));
  F.kin.y = 704; F.cov.sy *= 1 + 0.012 * breath; if (t > T.test - 0.25) { F.kin.op = 0; }

  // ---- the letters come out of the dream's mouth; then they go round the king's head, and he takes them with him
  const UP0 = T.stands - 0.2, UP1 = T.stands + 0.6, stood = go(t, UP0 + 0.1, UP1);      // (from the one to the other he gets up)
  const kingU = t < T.test - 0.25 ? BD + 42 : t < T.there ? F.kw.u : lerp(SEAT, AGA, stood), headY = t < T.test - 0.25 ? 704 - lerp(150, 338, up) : t < T.there ? 704 - 350 : 704 - lerp(326, 350, stood), fallen = t > T.take;
  const way = lerp(B2 + 110, SEAT, seg(t, T.test - 0.25, T.there - 0.15)); const KU = t < T.test - 0.25 ? BD + 42 : t < T.there ? way : kingU;
  [0, 1, 2, 3].forEach((i) => {
    const o = F['lt' + i], a = T.troy + 0.05 + 0.13 * i, p = go(t, a, a + 0.6), v = (t - T.wake) * 1.9 - i * 1.02 + 2.6, orbit = go(t, T.wake + 0.3, T.wake + 1.4), sn = Math.sin(v), cs = Math.cos(v);
    const rest = [BD + 172 + 37 * (i - 1.5), 474 + 5 * Math.sin(t * 2 + i)], mouth = [DRM - 34, 430], ring = [KU + 88 * cs, headY + 19 * sn + 6];
    [o.u, o.y] = mix(mix(mouth, rest, p), ring, orbit); o.op = t < a || on(t, T.lie, T.wake) ? 0 : p; o.sx *= lerp(0.4, 1, p); o.sy *= lerp(0.4, 1, p);
    if (orbit > 0.6) { o.sx *= 1 + 0.16 * sn; o.sy *= 1 + 0.16 * sn; if (sn < -0.1 && Math.abs(cs) < 0.62) o.op = 0; }        // (behind his crown we don't see it)
    if (t > T.go && !fallen) o.op = t > T.against ? o.op : 0;
    if (fallen) { const s = t - T.take - 0.06 * i, y0 = headY + 17 * Math.sin((T.take - T.wake) * 1.9 - i * 1.02 + 2.6), u0 = AGA + 84 * Math.cos((T.take - T.wake) * 1.9 - i * 1.02 + 2.6); o.u = u0 + 16 * (i - 1.5) * Math.min(1, Math.max(0, s) * 2); o.y = Math.min(692, y0 + 900 * Math.max(0, s) ** 2); o.r = o.y >= 692 ? [80, -74, 90, 70][i] : 200 * Math.max(0, s); o.op = t < T.sir ? 1 : 0; }
  });

  // ---- he goes out of the black into the morning, sits down in the ring, stands up again, and lies to them
  const kw = F.kw, kq = F.kq, kt = F.kt, ks = F.ks; hide('kw', 'kq', 'kt', 'ks');
  kw.u = way; if (on(t, T.test - 0.25, T.there)) { kw.op = 1; kw.y -= 2.6 * Math.abs(Math.sin(t * 6.2)); kw.r = -2; CAST.nod(E_.kw, -9 + 3 * Math.sin(t * 6.2)); }
  if (on(t, T.there, UP0)) { kq.op = 1; CAST.nod(E_.kq, lerp(-4 + 1.5 * br, 0, go(t, UP0 - 0.3, UP0)), 1); }
  F.kr.op = on(t, UP0, UP1) ? 1 : 0; if (F.kr.op) CAST.rise(E_.kr, seg(t, UP0, UP1), 30 / (S * CAST.size('agamemnon')));
  const speak = on(t, UP1, T.sir);
  if (speak) {
    kt.op = 1; const e = E_.kt, over = go(t, UP1, UP1 + 0.35), sad = between(t, T.hopeless - 0.1, T.peek, 0.35), send = between(t, T.home, T.peek + 0.1, 0.3), pk = between(t, T.peek, T.corn, 0.25), left = t >= T.take;
    CAST.use(e, 'na', 'open', left ? mix([92, -150], [76, -196], bump(t, T.take, T.take + 0.7)) : mix(mix(mix([78, -150], [30, -262], sad - send), [104, -176], send), [48, -206], pk), { turn: sad - send > 0.5 ? -50 : pk > 0.5 ? -72 : undefined, side: 1 });
    CAST.nod(e, 17 * (sad - send) - 3 * send + 7 * pk + 2 * br - (left ? 6 : 0)); setT(e.querySelector('.hd .open'), 'translate(' + n1(3.4 * pk * Math.sin(t * 5)) + ' ' + n1(0.8 * pk) + ')'); kt.r = 2 * (sad - send); e.querySelector('.back').style.opacity = left ? 0 : 1; setT(e.querySelector('.back'), 'translate(' + n1(lerp(84, -70, over)) + ' 0)'); CAST.reach(e, 'bk', left ? [-30, -150] : [lerp(80, -58, over), -176]);       // (over: his staff goes into his other hand, behind him)
  }
  const wall = between(t, T.hopeless + 0.15, T.home + 0.05, 0.25), dreamHome = between(t, T.home + 0.05, T.corn, 0.25);
  F.trw.op = wall; if (wall) etch(E_.trw, t, T.hopeless + 0.1, 0.08, 0.4); F.shs.op = dreamHome; F.hou.op = dreamHome; F.wif.op = F.kid.op = 0.95 * go(t, T.home + 0.3, T.home + 0.5) * (t < T.corn ? 1 : 0); if (dreamHome) { etch(E_.shs, t, T.home, 0.05, 0.25); etch(E_.hou, t, T.home + 0.02, 0.05, 0.22); F.shs.u -= 34 * seg(t, T.home, T.corn); F.shs.r = 2 * Math.sin(t * 2.2); F.shs.y += 3 * Math.sin(t * 2.6); }

  // ---- the ring: it sits; at "go home" it is on its feet; later it is brought back, one after the other
  const nodding = between(t, T.gave, T.robbed + 0.6, 0.3), hush = go(t, T.sick - 0.1, T.sick + 0.7) * (1 - go(t, T.last - 0.05, T.last + 0.25)), ha = Math.max(between(t, T.laugh, T.welt + 0.6, 0.35), go(t, T.last - 0.05, T.last + 0.3)), jump = bump(t, T.hit, T.hit + 0.5);
  MEN.forEach(([u, flip], i) => {
    const v = F['v' + i], m = F['m' + i], far = flip ? i - 4 : 3 - i, side = flip ? 1 : -1, gets = T.home + 0.3 + 0.16 * far, back = T.one - 0.15 + 0.17 * ((i * 3) % 8), sits = t < T.go ? 1 - seg(t, gets, gets + 0.6) : seg(t, back, back + 0.6), away = on(t, T.corn, T.all);
    const kneel = sits >= 1; m.op = !away && kneel ? 1 : 0; v.op = !away && !kneel ? 1 : 0; BODY.whole(w, 'v' + i, v.op && sits > 0 ? BODY.kneels(i, sits, { t }) : ''); CAST.settles(E_['m' + i], t < T.go ? 1 : go(t, back + 0.6, back + 0.95)); const e = E_[(kneel ? 'm' : 'v') + i], shake = ha * Math.sin(t * 15 + i * 2.1), o = kneel ? m : v;
    const watch = on(t, T.test - 0.3, T.there + 0.2) && flip ? (way > RG + u ? 1 : 0) : 0;            // (they look round at the king as he comes in past them)
    CAST.nod(e, (kneel ? 0 : 3 * Math.sin(t * 5 + i * 2)) + nodding * (7 + 9 * Math.sin(t * 5.4 + i * 0.9)) - 15 * ha * (0.6 + 0.4 * Math.sin(t * 2.1 + i)) + 2.6 * shake + 15 * hush, watch || (hush > 0.5 && !flip) || (!kneel && t < T.go && (i + (t * 1.3 | 0)) % 2) ? -1 : 1);
    o.r = 0.7 * Math.sin(t * 1.3 + i * 1.9) + side * (3.4 * ha * (0.6 + 0.4 * Math.sin(t * 2.1 + i * 1.7)) + 2 * jump); o.y += 1.6 * shake;
  });

  // ---- corn in the west wind: one wave from the king outwards; then the field breaks loose
  const field = on(t, T.corn - 0.12, T.go), blowAt = (u) => { const a = T.corn + 0.42 + 0.72 * (RG - 170 - u) / 1050, p = seg(t, a, a + 0.42); return eio(p) * (1 - 0.30 * go(t, a + 0.42, a + 0.95)) + 0.09 * Math.sin(t * 5 + u * 0.012) * p; };
  [[EB, 'e'], [EF, 'f']].forEach(([list, k]) => list.forEach((c, i) => { const o = F[k + i], g = go(t, T.corn - 0.05 + 0.3 * hash(i, 4), T.corn + 0.32 + 0.3 * hash(i, 4)); o.op = field ? 1 : 0; if (!field) return; o.sy *= Math.max(0.01, g); o.y -= k === 'e' ? 6 : 0; bend(E_[k + i], c.h, -46 * blowAt(c.u) - 2 * Math.sin(t * 2 + i)); }));
  FIELD.forEach((u, i) => { const k = 'c' + i, o = F[k], b = blowAt(u), g = Math.max(0, t - T.run - 0.05 * i); o.op = field ? 1 : 0; if (!field) return; o.r = -15 * b * (g > 0 ? 0.7 : 1); CAST.nod(E_[k], 10 * b); if (g > 0) { o.u -= 330 * g; walk(w, F, k, clamp(g * 4), t * 11 + i); } else V.stride([E_[k].querySelector('.wl-a'), E_[k].querySelector('.wl-b')], 1); });

  // ---- and they go: round the vase to the ships. (The camera runs with them.) The props are knocked out, and one ship is already in the water
  const going = on(t, T.go, T.ended), at = on(t, T.ended, T.athena), odd = on(t, T.athena, T.against + 0.95), pass = on(t, T.against + 0.95, T.sir), by = on(t, T.sir, T.people);
  RUN.forEach(([d, m], i) => {
    const k = 'r' + i, o = F[k]; o.op = 0; let how = {};
    if (going) o.u = w.rot + d + 30 * Math.sin(t * 0.9 + i) - 34 * (t - T.go);
    else if (at) { if (i > 5) return; const place = SH + 246 + 88 * i - 430 * shove(t), far = SH + 570 + 200 * (i - 2) - 560 * (t - T.ended); o.u = i < 2 ? place : Math.max(place, far); how = push(o.u, i, i < 2 ? 1 : clamp(1 - (far - place) / 110)); how = { ...how, ...cheer(how, t, i) }; }        // two push already; the others come and push too; and when she floats they let go
    else if (odd) o.u = OD + 560 + 205 * i + 40 * hash(i, 9) - 800 * (t - T.against);
    else if (pass) { if (i > 2) return; o.u = RG + [40, -170, 1330][i] - FAST * (t - T.against - 0.95); }        // (not behind the two of them)
    else if (by) { if (i > 1) return; o.u = CA + 330 + 380 * i - FAST * (t - T.sir); }
    else return;
    o.op = 1; run(w, k, m, o.u, t, i, how);
  });
  const sl = slide(t), sg = F.sgo; sg.u = SH - 40 - 430 * sl; sg.y = 646 + 20 * bump(t, T.ended + 0.5, T.ended + 1.6) * 0.4 + 8 * sl + 3 * Math.sin(t * 2.6) * sl; sg.r = -4 * bump(t, T.ended + 0.5, T.ended + 1.8) + 1.5 * Math.sin(t * 2.1) * sl; const hoist = go(t, T.ended + 0.7, T.ended + 1.7); setT(E_.sgo.querySelector('.sail'), 'translate(0 -190) scale(1 ' + n1(lerp(0.1, 1, hoist)) + ') translate(0 190)'); E_.sgo.querySelector('.s13-sgo-oars').style.opacity = sl > 0.35 ? 1 : 0;
  [0, 1, 2].forEach((i) => { const o = F['pr' + i], p = seg(t, T.ended + 0.12 + 0.12 * i, T.ended + 0.5 + 0.12 * i); o.r = 88 * p * p; o.u += 26 * p; }); E_.sea.firstChild.setAttribute('d', w.rot < SH + 1100 ? V.sea(-30 * t, 696, w.rot, SH - 1700, SH - 210) : 'M0 0');

  // ---- Athena finds Odysseus: he stands by his ship and has not touched it. Then he throws his cloak away and runs against the stream
  const at0 = go(t, T.athena + 0.05, T.athena + 1.05), hn = go(t, T.hand - 0.3, T.hand + 0.15), A = F.ath, O = F.ody, e = E_.ody; A.op = on(t, T.athena, T.against + 0.95) ? 1 : 0; A.u = OD + 98 + 560 * (1 - at0); A.y = 704 - 30 * Math.sin(Math.PI * at0) - 3 * (1 + Math.sin(t * 1.8)); A.r = -13 * Math.sin(Math.PI * Math.min(1, at0 * 1.15));
  if (A.op) { CAST.reach(E_.ath, 'na', mix([30, -140], [67, -164], hn), { turn: lerp(20, 30, hn) }); CAST.nod(E_.ath, 9 * at0); }
  let o1 = { u: OD, flip: true, na: ['fist', [44, -196]], fa: ['fist', [16, -158]], r: 0, nod: 14, side: 1, walk: 0 };
  const turned = go(t, T.up, T.up + 0.28), me = says('ODYSSEUS', t), beat = me * Math.sin(t * 2.3), runs = (u, o = {}) => BODY.runner(0, { who: 'odysseus', d: u, t, ...o });
  if (t < T.against) { const l = go(t, T.hand - 0.05, T.hand + 0.25) * (1 - turned); o1.nod = 14 * (1 - l) * (1 - turned); o1.side = Math.cos(Math.PI * l); o1.turn = turned; const s = Math.max(0, t - T.up - 0.2); o1.u = OD + 330 * s * Math.min(1, s * 2.5); o1.walk = clamp(s * 5); if (s > 0) o1.q = runs(o1.u, { high: lerp(0.4, 1, clamp(s * 4)), ph: 0.24 + (o1.u - OD) / 580, lean: 15 * clamp(s * 5) }); }
  else if (t < T.against + 0.95) { o1.u = w.rot + 10; o1.flip = false; o1.q = runs(o1.u); }
  else if (t < T.sir) { const q = seg(t, T.against + 0.95, T.take), has = t >= T.take, s = Math.max(0, t - T.take - 0.12); o1 = { u: lerp(AGA - 560, AGA - 116, 1 - (1 - q) ** 1.4), na: [has ? 'staff' : 'open', has ? mix([92, -190], [66, -218], go(t, T.take, T.take + 0.3)) : mix([60, -170], [94, -188], go(t, T.take - 0.35, T.take))], fa: ['fist', [-40, -160]], r: 8 * (1 - q), nod: -3, side: 1, walk: 1 - go(t, T.take - 0.15, T.take + 0.05), tn: 0 }; if (t < T.take - 0.13) o1.q = runs(o1.u, { armN: [lerp(20, 78, q), lerp(80, 18, q)], lean: 15 - 9 * q }); if (s > 0) { o1.turn = go(t, T.take + 0.12, T.take + 0.36); const d = 700 * s * s; o1.u -= d; if (o1.turn > 0.5) o1.q = runs(d, { ph: 0.22 + d / 580, high: lerp(0.5, 1, clamp(s * 3)), armN: [30, 74], has: [-58, KST] }); } }
  else if (t < T.blow - 0.55) { const bow = bump(t, T.sir + 0.15, T.sir + 1.5), sit = between(t, T.sit - 0.1, T.people + 0.2, 0.3), wide = between(t, T.people + 0.1, T.mind - 0.3, 0.35), think = between(t, T.mind + 0.1, T.blow - 0.7, 0.35); o1 = { u: CA + 112, flip: true, na: ['open', mix(mix(mix([82, -178], [78, -132 + 5 * beat], sit), [96, -196 + 6 * beat], wide), [84, -226 + 4 * beat], think)], fa: ['staff', [-46, -168]], r: -4 * bow, nod: 13 * bow + 3 * beat, side: 1, walk: 0, tn: 0 }; }
  else if (t < T.one - 0.1) {                                           // (he and the others change places with the cut, not a picture before it)
    const raise = go(t, T.blow - 0.5, T.blow - 0.12), hit = seg(t, T.blow - 0.12, T.blow) ** 1.6, off = go(t, T.blow + 0.25, T.blow + 0.8), show = between(t, T.betters - 0.1, T.all, 0.3), jab = between(t, T.you - 0.1, T.down - 0.3, 0.2);
    const p = mix(mix(mix([60, -190], [22, -270], raise), [92, -204], hit), [70, -180], off), free = t > T.you - 0.1; o1 = { u: CO + 128, flip: true, na: free ? [show > 0.5 ? 'open' : 'point', mix(mix([66, -140], [98, -204 + 4 * beat], jab), [44, -150], show)] : ['staff', p], fa: free ? ['staff', [-46, -168]] : ['fist', [-44, -150]], r: -6 * hit * (1 - off), nod: 6 * hit + 2 * beat - 5 * show, side: 1, walk: 0, tn: lerp(lerp(lerp(0, -16, raise), 74, hit), 0, off) };        // (one shot for the blow, and for "You" the staff is in his other hand)
    if (t < T.you - 0.1) { o1.u = CO + 176; o1.q = BODY.athlete(0, strikes(t - T.blow, { who: 'odysseus' })); }
  } else {                                                              // behind Thersites: he comes, he waits until he has said it, he strikes
    const come = go(t, T.home2 - 0.3, T.chew + 1.4), raise = go(t, T.hit - 0.62, T.hit - 0.14), hit = seg(t, T.hit - 0.14, T.hit) ** 1.6, off = go(t, T.hit + 0.3, T.hit + 1.0), near = go(t, T.hit + 0.4, T.hit + 1.1); o1 = { u: lerp(THR - 420, THR - 232, come) + 60 * near, na: ['staff', mix(mix(mix([62, -186], [22, -272], raise), [98, -204], hit), [62, -186], off)], fa: ['fist', [-42, -154]], r: 7 * hit * (1 - off), nod: 5 + 5 * hit, side: 1, walk: Math.sin(Math.PI * come) + 0.6 * Math.sin(Math.PI * near), tn: lerp(lerp(lerp(0, -16, raise), 79, hit), 0, off), slow: true };        // (the gold knob comes down on the hump; then one step nearer)
    if (on(t, T.hit - 0.7, T.welt - 0.1)) { o1.u = THR - 226; o1.q = BODY.athlete(0, strikes(t - T.hit, { who: 'odysseus' })); }
    if (t < T.home2 - 0.1) o1.none = true;                              // (he is there with the new shot, at its left edge)
  }
  O.op = t < T.athena - 0.1 || o1.none ? 0 : 1; O.u = o1.u; if (o1.flip) O.sx *= -1; if (o1.turn) face(F, 'ody', o1.turn); O.r = o1.r * (o1.turn > 0.5 && t > T.take && t < T.sir ? -1 : 1); whole(w, 'ody', O.op ? o1.q : ''); if (O.op && o1.q) O.r = 0; else if (O.op) { walk(w, F, 'ody', o1.walk, t * (o1.slow ? 7 : 11.5)); CAST.use(e, 'na', o1.na[0], o1.na[1], { turn: o1.na[0] === 'staff' ? o1.tn : undefined, side: 1 }); CAST.use(e, 'fa', o1.fa[0], o1.fa[1], { turn: o1.fa[0] === 'staff' ? 0 : undefined }); CAST.nod(e, o1.nod, o1.side); }
  const cl = F.clo, fly = seg(t, T.up + 0.05, T.up + 0.75); cl.op = on(t, T.athena, T.against) ? 1 : 0; cl.u = OD - 40 * fly; cl.y = 704 - 60 * Math.sin(Math.PI * fly) + 128 * fly * fly; cl.r = -70 * fly; cl.sy *= 1 - 0.55 * fly * fly;

  // ---- the captain, and his people; the common soldier: the same words, and the staff
  BACK.forEach(({ k, u, m, at: when }, i) => {
    const a = F['a' + k], z = F['z' + k], near = k.startsWith('ca') ? on(t, T.sir, T.one) : on(t, T.blow - 0.55, T.one), p = go(t, when - 0.2, when + 0.2), sits = p > 0.5; a.op = near && !sits ? 1 : 0; z.op = near && sits ? 1 : 0; if (!near) return; a.sy *= 1 - 0.16 * p; z.sy *= 1 + 0.2 * (1 - p);
    const e = E_[(sits ? 'z' : 'a') + k], hitA = k === 'co0' ? go(t, T.blow - 0.03, T.blow + 0.1) * (1 - 0.6 * go(t, T.blow + 0.3, T.blow + 1.0)) : 0, turnBack = k === 'ca0' ? go(t, T.sir + 0.2, T.sir + 0.5) : k === 'co0' ? go(t, T.blow + 0.35, T.blow + 0.7) : go(t, when - 0.7, when - 0.4);
    CAST.nod(e, (k === 'ca0' ? 6 * bump(t, T.sit, T.sit + 1.2) + 5 * bump(t, T.mind + 1.2, T.mind + 2.4) : k === 'co0' ? 16 * hitA + 12 * go(t, T.down, T.down + 0.5) : 5) , Math.cos(Math.PI * turnBack));
    if (sits) { z.r = 0.7 * Math.sin(t * 1.4 + i); return; }
    whole(w, 'a' + k, '');
    if (k === 'co0' && t < T.down - 0.15) {                             // he runs past Odysseus, and gets it across his back
      if (t < T.blow - 0.02) { a.u += FAST * (T.blow - t); whole(w, 'aco0', BODY.runner(m, { ph: 0.36 - (T.blow - t) * FAST / 580, t })); }
      else whole(w, 'aco0', BODY.athlete(m, { ...BODY.moves(STRUCK, t - T.blow), face: Math.cos(Math.PI * go(t, T.blow + 0.45, T.blow + 0.8)) }));
      return;
    }
    if (k !== 'ca0' && k !== 'co0') {                                   // the others come running and stop where he is (three run on, while he strikes)
      const there = when - 0.7, left = Math.max(0, there - t), on_ = k.startsWith('co') && t < T.you - 0.1, slow = seg(left, 0, 0.35);
      if (on_) { a.u += FAST * (T.blow - t); run(w, 'a' + k, m, a.u, t, i); }
      else if (left) { a.u += FAST * (left < 0.35 ? left * left / 0.7 : left - 0.175); run(w, 'a' + k, m, a.u, t, i, { high: lerp(0.35, 1, slow), ph: 0.5 - (a.u - u) / 580, mode: 0, lean: 15 * slow }); }
      else { walk(w, F, 'a' + k, 0, 0); CAST.reach(e, 'na', [34, -146]); CAST.reach(e, 'fa', [-28, -146]); }
    }
    if (k === 'co0') { walk(w, F, 'aco0', 0, 0); CAST.reach(e, 'na', [34, -146]); CAST.reach(e, 'fa', mix([-46, -176], [-26, -232], hitA), { side: 1 }); a.sy *= 1 - 0.12 * hitA; }
    a.r += -13 * hitA; if (k === 'ca0') { const wv = between(t, T.people - 0.1, T.people + 0.5, 0.2); a.r += -2 * wv; }
  });
  const th = between(t, T.mind + 0.25, T.blow - 0.55, 0.3); F.hdk.op = th;        // the king tests them: his eye goes along the row, and the one who runs is seen
  if (th) { const seen = go(t, T.runs - 0.1, T.runs + 0.35); F.hdk.r = -3 * seen + 1.5 * Math.sin(t * 2.2) * (1 - seen); setT(E_.hdk.querySelector('.hd .open'), 'translate(' + n1(2.6 * Math.sin(t * 3) * (1 - seen) + 2.6 * seen) + ' 0)'); }
  LITTLE.slice(1).forEach((m, i) => { const k = 'te' + i, o = F[k], a = T.mind + 0.45 + 0.13 * i, flees = i === 3 ? Math.max(0, t - T.runs) : 0; o.op = th * go(t, a, a + 0.3); if (!o.op) return; CAST.nod(E_[k], 3 * Math.sin(t * 2 + i) + (i < 3 ? 9 * go(t, T.runs + 0.2, T.runs + 0.6) : 0)); if (flees) { const far = 100 * flees * Math.min(1, flees * 3); o.u -= far; whole(w, k, BODY.runner(m, { d: far / 0.27, t })); } else whole(w, k, ''); });

  // ---- Thersites, on the spot where Achilles stood
  const H = E_.thi, z = F.thi, his = says('THERSITES', t), tb = his * Math.sin(t * 2.9), low = go(t, T.sits - 0.05, T.sits + 0.4), hitT = go(t, T.hit - 0.02, T.hit + 0.09) * (1 - 0.35 * go(t, T.hit + 0.5, T.hit + 1.3)) * (1 - 0.8 * low), jolt = t > T.hit ? Math.exp(-(t - T.hit) * 4) * Math.sin((t - T.hit) * 34) : 0;
  z.op = t >= T.one - 0.2 ? 1 : 0; const sitG = low > 0.5; H.querySelector('.low-s').style.opacity = sitG ? 0 : 1; H.querySelector('.low-k').style.opacity = sitG ? 1 : 0; setT(H.querySelector('.low-s'), 'scale(1 ' + n1(1 - 0.35 * low) + ')'); setT(H.querySelector('.w-up'), 'translate(0 ' + n1(104 * low + 12 * hitT) + ') rotate(' + n1(28 * hitT + 10 * low + 1.6 * tb + 1.4 * jolt) + ' 0 -120)'); setT(H.querySelector('.rag'), low ? 'translate(0 -140) scale(1 ' + n1(1 - 0.62 * low) + ') translate(0 140)' : '');
  z.u = THR + 14 * hitT; z.r = 0.8 * Math.sin(t * 1.9) * (1 - low);
  let arm = ['open', [56, -150]]; const lift = (a, b) => between(t, a, b, 0.25);
  const quar = between(t, T.kings - 0.05, T.what - 0.35, 0.3);          // (he quarrels with the king before we hear what he says)
  if (t < T.what) arm = quar > 0.4 ? ['point', mix([48, -150], [92, -206 + 14 * Math.sin(t * 7)], quar)] : ['open', [34 + 14 * quar, -142]]; else if (t < T.bronze - 0.2) arm = ['open', [80, -188 + 9 * tb]]; else if (t < T.gave - 0.1) arm = ['point', [88, -202 + 6 * tb]]; else if (t < T.robbed - 0.1) arm = ['open', mix([80, -196], [36, -176], lift(T.gave, T.robbed) * (0.6 + 0.4 * Math.sin(t * 5)))]; else if (t < T.took) arm = ['open', [94, -220 + 5 * tb]]; else if (t < T.home2 - 0.2) arm = ['point', [92, -176 + 6 * tb]]; else if (t < T.chew) arm = ['open', [-20, -248 + 6 * tb]]; else if (t < T.hit - 0.05) arm = ['point', [90, -198 + 8 * tb]]; else if (t < T.sits) arm = ['open', mix([80, -160], [18, -150], go(t, T.hit, T.hit + 0.3))]; else arm = ['open', mix([26, -140], [50, -222], between(t, T.tear + 0.25, T.sick + 0.2, 0.4))];
  CAST.use(H, 'na', arm[0], arm[1], { side: t > T.sits ? 1 : t > T.home2 - 0.2 && t < T.chew ? -1 : 1, turn: t > T.tear && t < T.sick + 0.2 ? -60 : undefined }); CAST.nod(H, -6 + 3 * tb - 5 * quar * Math.sin(t * 7) +6 * bump(t, T.king, T.king + 0.8) + 18 * hitT + 16 * low, t > T.home2 && t < T.chew - 0.1 ? Math.cos(Math.PI * between(t, T.home2, T.chew, 0.25)) : 1); CAST.reach(H, 'fa', mix([-14, -140], [-40, -170], go(t, T.hit + 0.1, T.hit + 0.5) * (1 - low)), { side: 1 });
  const we = H.querySelector('.welt').style; we.opacity = go(t, T.hit + 0.02, T.hit + 0.2); we.setProperty('--swell', (0.35 + 0.8 * eo(seg(t, T.welt - 0.1, T.welt + 1.5)) + 0.07 * Math.sin(t * 7) * go(t, T.welt + 1, T.welt + 1.6)).toFixed(3));
  this.tears.forEach((g, i) => { const p = seg(t, T.tear - 0.7 + 0.9 * i, T.tear + 0.35 + 0.9 * i); g.style.opacity = p > 0 && p < 1 ? 1 : 0; setT(g, 'translate(' + n1(16 + 3 * p) + ' ' + n1(-21 + 21 * p * p) + ') scale(' + n1(0.5 + 0.7 * Math.min(1, p * 4)) + ')'); });

  // ---- the king on his chair, with nothing in his hand; the prizes round him; Achilles grows, and he shrinks
  const rich = on(t, T.bronze - 0.1, T.hit + 0.6), burst = seg(t, T.hit, T.hit + 0.55), small = between(t, T.worth - 0.1, T.home2 + 0.2, 0.5), hot = between(t, T.king, T.hit, 0.4); F.thr.op = 1;
  if (t >= T.one - 0.2) {
    ks.op = 1; [ks, F.thr].forEach((o) => { o.sx *= 1 - 0.42 * small; o.sy *= 1 - 0.42 * small; }); const Q = E_.ks, gn = on(t, T.chew + 0.55, T.hit), bite = Math.max(0, Math.sin(t * 9)); CAST.use(Q, 'na', gn ? 'tri' : hot > 0.5 ? 'fist' : 'open', gn ? [64, -196 - 3 * bite] : mix(mix([72, -132], [66, -128 + 3 * Math.sin(t * 20) * hot], hot), mix([116, -176], [92, -172], go(t, T.took + 0.3, T.took + 1.05)), between(t, T.took - 0.15, T.home2 - 0.1, 0.4)), gn ? { side: 1, turn: 8 * bite - 20 } : { side: 1 });
    CAST.nod(Q, gn ? 4 + 6 * bite : -5 * bump(t, T.king, T.king + 1.2) + 6 * go(t, T.robbed, T.worth) * (1 - go(t, T.hit, T.hit + 0.4)) + 1.2 * br - 10 * ha * (0.6 + 0.4 * Math.sin(t * 2.4)) + 8 * hush); ks.r = 0.6 * br * (1 - ha) - 2 * ha;
  }
  HEAP.forEach(([d], i) => { const o = F['tp' + i], a = T.bronze + 0.1 + 0.24 * i, q = E_['tp' + i]; o.op = rich && t > a - 0.05 ? 1 - burst ** 2 : 0; if (o.op) { etch(q, t, a, 0.04, 0.24); o.y -= 8 * bump(t, a + 0.1, a + 0.4); } o.u += (d > 0 ? 1 : -1) * 260 * burst + 0; o.y -= 150 * Math.sin(Math.PI * burst * 0.8) * (0.5 + hash(i)); o.r = 160 * (hash(i, 3) - 0.5) * burst; });
  WOMEN.forEach(([, d], i) => { const o = F['wo' + i], a = T.women + 0.05 + 0.4 * i; o.op = rich ? go(t, a, a + 0.35) * (1 - go(t, T.robbed - 0.15, T.robbed + 0.2)) : 0; o.u -= 24 * (1 - go(t, a, a + 0.5)); if (o.op) CAST.nod(E_['wo' + i], 16); });
  // "You took his prize, and you keep it": she is there once more, beside Achilles; the small king pulls her to his chair, and his hand stays on her
  if (on(t, T.took - 0.4, T.home2 + 0.1)) { const o = F.wo0, pull = go(t, T.took + 0.3, T.took + 1.05); o.op = 0.95 * between(t, T.took - 0.4, T.home2 + 0.1, 0.35); o.u = lerp(AGA - 104, AGA - 46, pull); o.r = 3 * bump(t, T.took + 0.3, T.took + 1.05); CAST.nod(E_.wo0, 10 + 8 * pull); }
  const big = go(t, T.worth - 0.15, T.worth + 1.1), g = F.gac; g.op = on(t, T.robbed - 0.1, T.home2 + 0.1) ? 0.95 * between(t, T.robbed, T.home2 + 0.1, 0.35) : 0; g.sx = g.sy = lerp(0.66, 1.17, big); if (g.op) CAST.nod(E_.gac, 2 * br);
  [0, 1, 2].forEach((i) => { const o = F['lv' + i], a = T.home2 + 0.15 + 0.5 * i, p = seg(t, a, a + 4.6); o.op = on(t, T.home2, T.hit + 0.6) && t > a ? (1 - seg(p, 0.8, 1)) * (1 - burst ** 2) : 0; if (o.op) etch(E_['lv' + i], t, a, 0.05, 0.25); o.u = RG + 120 - 560 * p; o.y = 420 + 4 * Math.sin(t * 2.4 + i * 2) - 90 * burst; o.r = 2.4 * Math.sin(t * 2 + i) + 60 * burst * (i - 1); });

  // ---- the names
  F.iaga.op = on(t, T.there + 0.5, T.corn) ? go(t, T.there + 0.6, T.there + 1.0) * (t < T.home ? 1 : 1) : on(t, T.one + 1.5, T.bronze - 0.3) ? go(t, T.one + 1.6, T.one + 2) : 0; if (t > T.one) { F.iaga.u = SEAT; F.iaga.y = 350; } else F.iaga.op = 0;
  F.iath.op = on(t, T.athena, T.against) ? go(t, T.athena + 0.9, T.athena + 1.3) : 0; F.iody.op = on(t, T.athena + 0.2, T.up) ? go(t, T.athena + 0.3, T.athena + 0.7) : 0; F.iod2.op = on(t, T.sir, T.blow - 0.55) || on(t, T.blow + 0.6, T.all) ? go(t, T.sir + 0.4, T.sir + 0.8) : 0; if (t >= T.blow - 0.55) F.iod2.u = CO + 140; F.ithi.op = between(t, T.thers, T.home2 - 0.3, 0.4);
  name(E_.iody, me); name(E_.iod2, me); name(E_.ithi, his); this.laughs.forEach((e) => { e.style.opacity = ha > 0.4 ? 1 : 0; }); ['iaga', 'iath', 'ines', 'idr'].forEach((x) => name(E_[x], 0.6));

  // ---- the real Nestor
  F.ines.op = go(t, T.lie + 0.5, T.lie + 0.9); CAST.shut(E_.nes); F.nes.sy *= 1 + 0.022 * Math.sin((t - T.lie) * 2.8); const zz = (t - T.lie) / 1.9; F.sno.op = on(t, T.lie, T.wake) ? 1 : 0; etch(E_.sno, t, T.lie + 0.25, 0.3, 0.35); F.sno.y -= 8 * zz; this.snout.forEach((s) => { s.style.opacity = 1; });
}
const slide = (t) => go(t, T.ended + 0.45, T.ended + 2.5);

// ---------------------------------------------------------------- the shots: from, how the vase is turned, [scale, u, y] at the start and at the end; and, for a turn, to where and how long
const SHOTS = [
  [0, 0, [1.78, 0, 540], [1.84, -20, 536]], [T.dream - 0.35, 0, [1.84, -20, 536], [1.9, BD + 90, 526], BD + 60, 2.9], [T.dream + 2.55, BD + 60, [1.9, BD + 90, 526], [2.2, BD + 130, 512]],
  [T.like + 1.0, BD + 60, [2.2, BD + 130, 512], [1.98, BD + 56, 506]], [T.troy + 1.2, BD + 60, [1.98, BD + 56, 506], [2.06, BD + 56, 504]],
  [T.lie - 0.06, NB, [2.5, NB - 10, 596], [2.75, NB - 40, 600]], [T.wake - 0.1, BD + 60, [2.2, BD + 110, 520], [2.35, BD + 90, 508]], [T.round - 0.1, BD + 40, [3.5, BD + 44, 440], [3.7, BD + 44, 436]],
  [T.test - 0.25, B2 + 60, [2.0, B2 + 70, 520], [2.0, AGA - 40, 520], AGA - 40, T.there - T.test + 0.25], [T.there, AGA - 40, [2.0, AGA - 40, 520], [2.2, AGA - 20, 510]], [T.hopeless - 0.1, RG + 80, [2.2, RG + 120, 506], [2.3, RG + 100, 500]], [T.home, RG + 40, [1.95, RG + 10, 520], [2.0, RG + 10, 520]], [T.peek - 0.02, RG + 235, [4.3, AGA - 26, 426], [4.6, AGA - 26, 424]],
  [T.corn - 0.12, RG - 640, [1.75, RG - 640, 520], [1.75, RG - 690, 520]], [T.go, RG - 700, [1.75, RG - 700, 530], [1.75, SH + 90, 530], SH + 90], [T.ended, SH + 60, [1.75, SH + 60, 530], [1.75, SH - 170, 530], SH - 170],
  [T.athena, OD + 30, [2.1, OD + 50, 510], [2.4, OD + 40, 500]], [T.against, OD + 130, [2.0, OD + 130, 530], [2.0, OD + 700, 530], OD + 700], [T.against + 0.95, AGA - 80, [2.4, AGA - 90, 520], [2.5, AGA - 70, 510]],
  [T.sir, CA + 40, [2.7, CA + 50, 500], [2.85, CA + 50, 494]], [T.people + 0.1, CA + 20, [1.95, CA + 40, 530], [2.0, CA + 40, 530]], [T.mind, CA - 10, [2.1, CA - 20, 500], [2.18, CA - 26, 494]],
  [T.blow - 0.55, CO + 40, [2.5, CO + 40, 520], [2.6, CO + 44, 516]], [T.you - 0.1, CO + 50, [3.4, CO + 60, 470], [3.6, CO + 60, 468]], [T.down - 0.15, CO + 40, [2.5, CO + 50, 520], [2.6, CO + 50, 520]], [T.all - 0.05, CO, [1.75, CO, 540], [1.7, CO, 540]],
  [T.one - 0.1, RG, [1.72, RG, 540], [1.95, RG - 40, 536]], [T.thers - 0.12, RG - 110, [2.75, THR - 14, 556], [2.9, THR - 12, 552]], [T.kings - 0.08, RG + 70, [2.1, RG + 66, 530], [2.2, RG + 70, 528]], [T.what - 0.1, RG - 110, [3.4, THR - 22, 512], [3.5, THR - 20, 506]], [T.king - 0.05, RG + 80, [2.15, RG + 84, 524], [2.2, RG + 90, 522]],
  [T.bronze - 0.1, RG + 150, [2.05, RG + 176, 520], [1.72, RG + 160, 524]], [T.gave - 0.1, RG, [1.7, RG, 536], [1.76, RG, 534]], [T.robbed - 0.1, RG + 60, [2.0, RG + 70, 516], [1.84, RG + 70, 504]], [T.took - 0.1, RG + 150, [2.5, RG + 170, 560], [2.75, RG + 190, 572]],
  [T.home2 - 0.1, RG - 60, [1.95, RG - 60, 520], [2.0, RG - 70, 518]], [T.chew + 0.45, RG + 200, [3.0, SEAT - 40, 520], [3.2, SEAT - 40, 516]], [T.hit - 0.7, RG - 60, [2.1, RG - 70, 524], [2.1, RG - 64, 524]], [T.laugh + 0.1, RG, [1.7, RG, 536], [1.62, RG, 534]],
  [T.welt - 0.1, RG - 120, [4.3, THR - 10, 510], [4.6, THR - 8, 508]], [T.sits - 0.2, RG - 110, [2.6, THR + 10, 580], [2.7, THR + 10, 592]], [T.tear - 0.25, RG - 100, [4.6, THR + 34, 584], [4.9, THR + 34, 584]], [T.sick - 0.1, RG + 530, [3.6, RG + 550, 506], [3.75, RG + 552, 502]], [T.last + 0.42, RG + 530, [3.75, RG + 552, 502], [1.5, RG, 540], RG, 0.95],
];

kit.scene('s13', {
  init(kit) {
    const w = this.w = V.bookWorld(kit, 's13', PANEL);
    w.label.textContent = 'ХАЙЛААН II'; w.line.textContent = 'Хөлөг онгоцны жагсаалт'; w.label.parentElement.style.top = '948px'; w.label.style.fontSize = '30px'; w.label.style.color = '#EBD9AE'; w.line.style.color = '#F6EBD3';      // (light, for it is night)
    w.ornU = [-9000, NB + 760];                                          // (one of the two is never seen: at the right edge it would show in the first picture)
    const NS = 'http://www.w3.org/2000/svg', into = (el, svg, cls) => { const g = document.createElementNS(NS, 'g'); g.innerHTML = svg; if (cls) g.setAttribute('class', cls); el.append(g); return g; };
    ['kin', 'kw', 'kq', 'kt', 'ks'].forEach((k) => CAST.wrath(w.el[k])); w.el.kr.querySelectorAll('.rs-top').forEach((e) => CAST.wrath(e)); w.el.kin.querySelector('.wrath').style.opacity = 0.4;
    this.laughs = MEN.map((_, i) => into(w.el['m' + i].querySelector('.hd'), LAUGH));
    this.tears = [0, 1].map(() => into(w.el.thi.querySelector('.hd'), '<path d="M0 -6 C4 0 4.6 5 0 6.4 C-4.6 5 -4 0 0 -6 Z" class="white" style="stroke:#17110E;stroke-width:1"/>'));
    this.snout = [into(w.el.nes.querySelector('.hd'), '<path class="red" d="M21 -15.4 C24 -18 29 -17.6 30.4 -15.6 C31 -11 27 -8.4 23.6 -9.4 C21.4 -10.6 20.8 -13 21 -15.4 Z" style="stroke:var(--accent);stroke-width:1.2"/>')];
    this.places = CAST.grounds(w.band, 's13', [[B2, B1, 'night'], [OLY, OLY + 1800, 'olympus']]);
    this.dark = kit.h('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%, rgba(20,10,4,0) 26%, rgba(12,6,3,.95) 100%);opacity:0"></div>'); w.label.parentElement.before(this.dark);
    this.night = kit.h('<div style="position:absolute;inset:0;background:rgba(14,8,6,1);opacity:0"></div>'); w.label.parentElement.before(this.night);
  },
  render(t) {
    const w = this.w, F = {}, i = Math.max(0, SHOTS.findLastIndex((s) => t >= s[0])), [a, r0, A, Z, r1 = r0, dur] = SHOTS[i], b = SHOTS[i + 1]?.[0] ?? END;
    const p = seg(t, a, a + (dur ?? b - a)), q = p * p * (3 - 2 * p), rot = w.rot = lerp(r0, r1, q); let [s, u, y] = mix(A, Z, q);
    w.figs.forEach((f) => { const z = f.s ?? S; F[f.k] = { u: f.u, y: f.y ?? 704, sx: f.flip ? -z : z, sy: z, op: 1, r: 0 }; });
    anim.call(this, t, F, w);
    const turned = go(t, T.dream - 0.2, T.dream + 2.3), white = t < T.dream + 2.5, edge = B1 - 110 * (1 - turned); F.b1.u = edge; F.b0.op = white ? 1 : 0; [23, 24, 25].forEach((k) => { F['st' + k].op *= seg(turned, 0.8, 1); });        // (the night stays out of the first picture: its border comes the last bit during the turn)
    // a name that the edge of the picture would cut is left out of that shot
    const inside = (f, g) => (dur || r1 !== r0 ? [[r1, Z]] : [[r0, A], [r1, Z]]).every(([r, c]) => { const h = f.name === 'flat' ? [95, 26] : [22, 120], x = (X(g.u, r) - X(c[1], r)) * c[0], z = (g.y - c[2]) * c[0]; return Math.abs(x) + h[0] * c[0] < 960 && Math.abs(z) + h[1] * c[0] < 540; });
    w.figs.forEach((f) => { if (f.raw) return; const g = F[f.k]; V.place(w.el[f.k], g.u - rot, g.y, g.sx, g.sy, Math.abs(g.u - rot) > 1370 || (f.name && !inside(f, g)) ? 0 : g.op, g.r); });
    w.orn.forEach((el, j) => V.place(el, w.ornU[j] - rot, 704, 1.25, 1.25, Math.abs(w.ornU[j] - rot) > 1370 ? 0 : 1));
    V.turn(w, rot); this.places(rot, [[B2, edge], [OLY, white ? OLY + 1800 : OLY]]); V.capRender(kit, w.label, t, 0.6, 5.2); V.capRender(kit, w.line, t, 0.8, 5.3);
    // the blows go through the vase
    const quake = Math.max(t > T.blow ? 0.7 * Math.exp(-(t - T.blow) * 6) : 0, t > T.hit ? Math.exp(-(t - T.hit) * 5) : 0), sh = quake * 5 / s ** 0.5;
    u += sh * Math.sin(t * 71); y += sh * 0.7 * Math.sin(t * 83 + 1);
    this.night.style.opacity = (t < T.dream + 2.6 ? lerp(0.5, 0.12, go(t, T.dream, T.dream + 2.4)) : on(t, T.lie - 0.06, T.wake - 0.1) ? 0.46 : 0.12 * (1 - go(t, T.test - 0.2, T.test + 1.2))).toFixed(3);
    this.dark.style.opacity = Math.max(on(t, T.like, T.lie - 0.06) ? 0.4 * go(t, T.like, T.like + 1) : 0, 0.5 * go(t, T.sits, T.sick) * (1 - go(t, T.last - 0.1, T.last + 0.3))).toFixed(3);
    const st = w.band.style; st.transformOrigin = '0 0';
    st.transform = 'translate(' + (960 - s * X(u, rot)).toFixed(2) + 'px,' + (540 - s * y).toFixed(2) + 'px) scale(' + s.toFixed(4) + ')';
  },
});
