  // ================================================================ The basin (Episode 3, scene 4): Hector, whose hands are washed, the girl who pours, Paris at his breastplate, Helen among her wool. Goes inside people_fine.js, after
  // test/bed/women.js, so that they are drawn with the same pen (test/ep3/build.mjs)
  // Hector without spear and shield, both hands held out, red up to over the wrists
  P.washing = () => {
    const whole_ = P.hector({ plain: true, no: ['fa'] }), him = whole_.slice(0, whole_.indexOf('<g class="shd"')).replace('<g transform="translate(-9 0)">' + LANCE + '</g>', '');
    // (it has run down his arms while he fought: tongues of different length, and no edge like a glove's)
    const bloody = (c, a, e, b, w, ang) => {
      const m = Math.hypot(b[0] - e[0], b[1] - e[1]), d = [(b[0] - e[0]) / m, (b[1] - e[1]) / m], P_ = (t, q) => [lerp(e[0], b[0], t) - d[1] * q, lerp(e[1], b[1], t) + d[0] * q];
      const run = ([from, q, k]) => F(curve([P_(1, q - k), P_(lerp(from, 1, 0.5), q - k * 0.8), P_(from, q - k * 0.5), P_(from - 0.05, q), P_(from, q + k * 0.5), P_(lerp(from, 1, 0.5), q + k * 0.8), P_(1, q + k)]) + 'Z', 'red', 'stroke:none');
      return arm(c, a, e, b, w, '') + [[0.62, -3.4, 2.4], [0.34, -0.6, 2], [0.52, 2.4, 2.4], [0.72, 4.2, 1.8]].map(run).join('') + dot(...P_(0.2, 1.4), 1.6, 'red') + dot(...P_(0.4, -4), 1.3, 'red') + flat(b, ang, 1.08, 1, 'red');
    };
    return bloody('fa', [-14, -203], [24, -170], [68, -144], 12, 4) + him + '</g>' + bloody('na', [28, -205], [51, -157], [86, -120], 13, 12);
  };
  // her eye goes forward (dx) and down (dy): the girl and Helen look at his hands
  const glance = (svg, dx, dy) => svg.replace(/(<g class="open">.*?<circle class="glaze" cx=")([-\d.]+)(" cy=")([-\d.]+)/, (all, a, x, b, y) => a + f1(+x + dx) + b + f1(+y + dy));
  // a jug in both hands, away from her face, and tipped: its mouth is at 110 -201 of her drawing
  P.pourer = () => glance(P.mourner('girl', { calm: true, tilt: 9, far: arm('fa', [18, -188], [48, -186], [66, -218], 8.6, '', true) + at(64, -214, 66, P.jug) + flat([66, -220], 8, 0.8, -1), near: arm('na', [-10, -188], [8, -154], [40, -174], 9, '', true) + flat([40, -174], 4, 0.84) }), 2.2, 1.9);
  // a woman of the house, spinning: the distaff with its red wool in one hand, the thread running through the other, the spindle hanging from it
  P.spinner = () => P.mourner('cloth', {
    calm: true, tilt: 10,
    far: L('M55 -178 L63 -272', 3, 'glaze-line') + F('M60 -268 C48 -262 45 -238 56 -226 C70 -224 76 -246 72 -258 C70 -266 65 -270 60 -268 Z', 'red', INK) + G('M53 -254 q10 5 19 -2 M50.6 -243 q11 6 22 -1 M54 -232 q8 3 15 -1', 1.1) + arm('fa', [18, -188], [44, -168], [55, -194], 8.6, '', true) + flat([55, -192], -78, 0.74, -1),
    near: L('M56 -228 C54 -200 49 -176 48 -160 L48 -92', 1.3, 'glaze-line') + L('M48 -104 L48 -58', 2.6, 'glaze-line') + F('M48 -98 C40 -92 40 -80 48 -74 C56 -80 56 -92 48 -98 Z', 'red', INK) + F('M38 -72 H58 L55 -66 H41 Z') + arm('na', [-12, -188], [2, -148], [30, -156], 9, '', true) + flat([30, -156], -6, 0.8),
  });
  // Paris sits, bent over a breastplate that stands on his knees, a cloth in his hand
  P.polishing = () => {
    const back = P.paris({ plain: true, no: ['bow', 'na', 'fa', 'w-legs', 'skirt'] });
    const plate = at(76, -90, 7, '<g transform="scale(1.02) translate(-3 144)">' + F('M-25 -142 L-17 -156 C-18 -168 -25 -178 -27 -190 C-23 -198 -21 -208 -24 -222 L-10 -226 C-8 -212 -3 -206 3 -206 C9 -206 14 -212 16 -226 L30 -222 C27 -208 29 -198 33 -190 C31 -178 24 -168 23 -156 L31 -142 C14 -136 -8 -136 -25 -142 Z', 'bronze', 'fill:#C58B36;' + INK) + G(spiral(-10, -186, 8, 1.7, 0.4) + spiral(16, -186, 8, 1.7, 2.6, -1) + 'M-17 -164 H23 M3 -178 V-166 M-23 -146 C-8 -140 14 -140 29 -146', 1.4) + [-12, -4, 4, 12, 18].map((x) => dot(x - 1, -157, 1.6, 'glaze')).join('') + L('M-22 -199 q-2 7 3 14 M-15 -207 q-4 2 -6 6', 2, 'white-line') + '</g>');
    const cloth = F('M-13 -9 C-4 -15 10 -14 15 -6 C20 2 16 14 20 24 L12 20 L8 29 L1 21 L-6 28 L-8 17 L-16 16 C-20 6 -20 -3 -13 -9 Z', 'white', INK) + G('M-8 -4 C-9 6 -6 12 -8 17 M2 -6 C1 6 4 14 1 21 M10 -4 C9 8 13 14 12 20', 1.1) + L('M-15 12 C-4 17 8 18 18 17', 1.8, 'red-line');
    return L('M-36 -66 L30 -3 M26 -66 L-34 -3', 6.5, 'glaze-line') + L('M-42 -1 H-28 M24 -1 H38', 5, 'glaze-line') + '<circle class="white" cx="-4" cy="-35" r="3"/>' + P.sitLeg([0, -90], [40, -80], [26, -12]) +
      '<g transform="rotate(18 0 -84)"><clipPath id="ep3-par"><rect x="-200" y="-500" width="400" height="446"/></clipPath><g clip-path="url(#ep3-par)"><g transform="translate(0 47)">' + back + '</g></g></g>' +
      F('M-46 -76 H36 V-66 H-46 Z') + '<path class="red" d="M-43 -73.6 H33 V-68.6 H-43 Z"/>' + P.sitLeg([-8, -91], [68, -91], [64, -12]) + P.lap('red') + arm('fa', [6, -158], [30, -124], [60, -100], 11, '') + flat([56, -99], 14, 0.9, 1, 'glaze') + plate + at(80, -141, 6, cloth) + arm('na', [44, -148], [48, -108], [76, -138], 11.6, '') + flat([72, -138], -28, 1, 1, 'glaze');
  };
  // Helen sits with her hands in her lap. Her veil hangs
  P.helenSits = () => {
    const body = '<clipPath id="ep3-hel"><rect x="-300" y="-600" width="600" height="472"/></clipPath><g transform="translate(0 13)"><g clip-path="url(#ep3-hel)">' + glance(P.helen({ plain: true, no: ['held', 'fa', 'na'] }), 2, 2.1) +'</g></g>', veil = F(poly([...spl([[-34, -150], [-47, -110], [-60, -60], [-72, -10]]), [-62, -17], [-57, -5], [-50, -17], [-44, -4], [-38, -16], ...spl([[-36, -60], [-26, -110], [-20, -140]])], 1), 'red', INK) + G(curve([[-31, -138], [-43, -84], [-60, -20]]) + curve([[-26, -132], [-35, -80], [-48, -20]]), 1.2) + [[-42, -104], [-52, -70], [-58, -38], [-38, -72], [-46, -40]].map(([x, y]) => rosette(x, y, 3.4, 'white')).join('');
    const gold = [[-22, -103], [-4, -103], [14, -104], [32, -104], [50, -101], [66, -92], [58, -76], [72, -72], [64, -58], [75, -52], [66, -40]].map(([x, y]) => '<path style="fill:' + GOLD + '" d="M' + x + ' ' + (y - 6) + ' l4.2 6 l-4.2 6 l-4.2 -6 Z"/>' + dot(x, y, 1.2, 'red')).join('');
    const lap = F(poly([...spl([[-40, -114], [-49, -98], [-43, -83], [-20, -80], [10, -81], [38, -80], [43, -62], [44, -40], [44, -8]]), ...Array.from({ length: 11 }, (_, i) => [lerp(44, 83, i / 10), -8 + (i % 2 ? 2.8 : 0)]), ...spl([[83, -12], [88, -52], [88, -84], [80, -109], [60, -119], [30, -123], [0, -123], [-24, -120], [-40, -114]])], 1)) + L(curve([[-38, -92], [-6, -94], [24, -94], [46, -90]]) + curve([[49, -86], [53, -60], [51, -30]]), 1.2) + gold + hemline(44.6, 82.8, -28, 13, 'red', 'white-line');
    return who(1.05, veil + stool() + wfoot(60) + up(body + lap + arm('fa', [20, -175], [38, -140], [30, -126], 9.4, '', true) + flat([34, -124], 172, 0.84, -1) + arm('na', [-9, -173], [-12, -134], [14, -121], 9.8, '', true) + flat([14, -121], 2, 0.86)));
  };
