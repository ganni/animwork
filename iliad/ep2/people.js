// Who is new in Episode 2, put together from pieces of the others: good enough for the boards, still to be drawn (iliad/ep2/STATUS.md, "To draw").
// Loaded after ep1/bodies.js. They face right, feet at y 0, like the rest; CAST.aphrodite() has arms na and fa for CAST.reach.
{
  const C = window.CAST, P = window.PEOPLE, F = (d, c = 'glaze', st = '') => '<path class="' + c + '" d="' + d + '" style="' + (st || (c === 'glaze' ? 'stroke:var(--accent);stroke-width:1.6' : 'stroke:var(--ground);stroke-width:1.6')) + '"/>', L = (d, w = 2, c = 'glaze-line') => '<path class="' + c + '" stroke-width="' + w + '" d="' + d + '"/>';
  let n = 0;
  // Aphrodite on her feet: the sitting one of scene 12 down to her belt, and a white dress under it
  C.aphrodite = (o = {}) => {
    const id = 'aph' + n++, up = P.sitter('aphrodite');
    return '<clipPath id="' + id + '"><rect x="-200" y="-420" width="400" height="294"/></clipPath>' + F('M-20 -134 L22 -134 C26 -90 38 -40 42 0 L-40 0 C-34 -40 -24 -90 -20 -134 Z', 'white') + L('M-10 -126 C-14 -80 -20 -40 -22 -16 M2 -126 L2 -16 M12 -126 C16 -80 22 -40 24 -16', 1.3) + F('M-38 -14 L41 -14 L42 0 L-40 0 Z', 'red') +
      '<g class="w-up"><g clip-path="url(#' + id + ')">' + up + '</g>' + L('M-19 -130 H21', 6, 'red-line') + (o.no?.includes('arms') ? '' : P.arm('fa', [18, -176], [44, -158], [70, -168], 9.4, 'open', true) + P.arm('na', [-9, -174], [2, -142], [30, -140], 9.8, 'open', true)) + '</g>';
  };
  // Iris in the shape of Priam's daughter (3.124): a girl, and a wing that is only scratched
  C.iris = () => '<g class="wing scr"><path d="M-14 -176 C-60 -214 -104 -210 -128 -178 C-104 -182 -92 -176 -84 -166 C-100 -166 -108 -158 -114 -146 C-92 -152 -78 -146 -70 -138 C-84 -136 -90 -128 -92 -118 C-62 -124 -30 -138 -14 -160 Z M-28 -172 L-100 -180 M-30 -164 L-88 -154 M-32 -156 L-72 -130"/></g>' + C.chryseis();
  // Pandarus the Lycian: one of the Trojans, his shield away, with a bow of two goat's horns (4.105)
  const horns = L('M66 -268 C92 -256 74 -226 74 -206 L74 -172 C74 -152 92 -122 66 -110', 9) + L('M66 -268 C92 -256 74 -226 74 -206 M74 -172 C74 -152 92 -122 66 -110', 4.6, 'white-line') + '<g class="string">' + L('M66 -268 V-110', 1.6) + '</g>';
  C.pandarus = (o = {}) => C.soldier(o.i ?? 0, { stand: !o.sits, trojan: true, bare: true, spear: false }) + (o.bow === false ? '' : '<g class="bow">' + horns + '</g>');
  C.bow = horns;
  // Dione, Aphrodite's mother: Hera without her crown is the nearest we have
  C.dione = () => P.sitter('hera');
  // The old servant of 3.386, and who she is: the same Aphrodite under a black shawl. slip 0: over her head, an old face; 1: it has slipped, and the neck
  // is young and a god's gold shines at it. She has arms fa and na, wool in the near hand
  const shawl = (slip) => (slip
    ? F('M-30 -206 C-46 -190 -58 -120 -62 -16 L-24 -10 C-26 -80 -20 -130 -8 -168 L6 -178 C-4 -186 -14 -196 -18 -206 Z') + L('M-32 -190 C-46 -140 -50 -80 -52 -20 M-22 -180 C-34 -130 -38 -80 -38 -18', 1.6, 'clay-line')
    : F('M30 -272 C8 -298 -40 -288 -44 -242 C-50 -200 -62 -120 -62 -16 L-22 -10 C-24 -80 -16 -130 0 -164 L24 -184 C8 -194 0 -208 2 -230 C4 -250 14 -264 30 -272 Z') + L('M24 -270 C4 -286 -30 -276 -34 -240 C-40 -196 -50 -110 -52 -20 M-8 -200 C-24 -150 -34 -90 -38 -18', 1.6, 'clay-line'));
  C.crone = (slip = 0) => C.aphrodite({ no: ['arms'] }).replace(/<\/g>$/, '') + (slip ? L('M-9 -206 Q6 -194 20 -204', 5.4, 'glaze-line') + '<path class="gld" style="fill:none;stroke:#EBC27A;stroke-width:3.8" d="M-9 -206 Q6 -194 20 -204"/>' + [[-3, -201], [6, -198], [14, -201]].map(([x, y]) => '<circle class="gld" cx="' + x + '" cy="' + (y + 5) + '" r="3.4" style="fill:#EBC27A;stroke:var(--ground);stroke-width:1.2"/>').join('')
    : L('M25 -238 q6 3 5 8 M21 -226 q5 -2 9 1 M12 -250 q6 -3 12 0 M14 -230 q-3 5 0 9', 1.4) + F('M26 -276 C12 -272 4 -262 4 -246 C12 -256 20 -262 32 -262 Z', 'white')) + shawl(slip) +
    P.arm('fa', [18, -176], [44, -158], [70, -168], 9.4, 'open', true) + P.arm('na', [-9, -174], [8, -140], [40, -136], 9.8, 'fist', true) + '<g class="wool">' + F('M30 -146 a14 14 0 1 1 -1 1 Z', 'white') + L('M34 -152 q10 4 14 14 M30 -140 q12 0 20 8 M44 -124 C46 -96 38 -70 46 -40', 1.4) + '</g></g>';
  // Helen sitting: a god's stool and lap, with her own body over it
  C.helenSits = (o = {}) => { const her = P.hera; P.hera = (q) => P.helen({ ...q, no: [...q.no, 'held'] }); try { return P.sitter('hera').replace(/<g class="stool">.*?<\/g>/, (x) => (o.stool === false ? '' : x)); } finally { P.hera = her; } };
  // The women on the wall, with white faces, each a little different
  C.woman = (i) => [() => C.briseis(), () => C.chryseis(), () => C.helen({ no: ['held'] }), () => C.aphrodite()][i % 4]();
  // old men of Troy for the top of the wall
  C.elder = (i) => P[i % 2 ? 'peleus' : 'nestor']();
}
