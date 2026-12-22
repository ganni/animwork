// The people of Episode 1 on the vase, each with one look that he keeps in every scene. Made from the black-figure kit
// (window.VASE: shared.js + books.js), which has the bodies; here they get the hair, clothes and things to know them by.
//
//   Achilles   long fair hair, no beard, a red cloak with a sun on it        Odysseus   a white felt cap, a white sash
//   Agamemnon  the king of the kit: long robe, staff                         Paris      a leopard skin, long dark hair, no beard
//   Menelaus   red hair and beard, the shield with dots                      Calchas    a white wreath and sash, a laurel branch
//   Nestor     the old man of the kit: white hair and beard                  Thersites  small, bent, thin-haired, with a stick
//
// CAST.name(k) gives the drawing (k: a prefix for classes). Parts to move: .hd the head (CAST.look turns it), .ges the
// arm he talks with (pivot 12 -206), .w-up / .w-legs / .w-kneel as in the kit (kneelTo).
window.CAST = (() => {
  const V = window.VASE;
  const HEAD = '<path class="glaze" d="M-14 -232 C-20 -254';
  const BEARD = '<path class="glaze" d="M6 -232 L30 -234 C32 -222 30 -212 24 -202 C18 -210 10 -220 6 -232 Z"/><path class="clay-line" stroke-width="1.4" d="M12 -228 C16 -220 20 -214 23 -208 M18 -230 C21 -222 24 -216 26 -212"/>';
  const NECK = '<path class="glaze" d="M-8 -240 L17 -238 L18 -212 L-10 -212 Z"/>';
  const ink = 'style="stroke:var(--ground);stroke-width:2.2;stroke-linejoin:round"';
  const rest = '<path class="arm" d="M-10 -212 C-22 -194 -26 -174 -18 -154"/>';
  const gesture = '<g class="ges"><path class="arm" d="M12 -206 C26 -190 42 -184 58 -190"/><circle class="glaze" cx="60" cy="-191" r="7"/></g>';

  // A man in a tunic. hair: over the head; cloak: behind him; over: on his chest; beard: the class of its colour, or none
  function man(k, em, o) {
    const beard = o.beard ? BEARD.replace('class="glaze"', 'class="' + o.beard + '"') : '';           // (inside the head, so that it turns with it)
    let s = V.bareable(k, em, { kneel: true, noSpear: true, noHelm: true, noShield: !o.shield, cap: beard + (o.hair ?? '') + '</g>' });
    const at = s.lastIndexOf(BEARD);                                                                    // the kit's own beard, after the head
    s = s.slice(0, at) + s.slice(at + BEARD.length);
    s = s.replace(HEAD, (o.over ?? '') + NECK + '<g class="hd">' + HEAD).replace('<g class="w-up">', '<g class="w-up">' + (o.cloak ?? ''));
    s = s.replace(/<path class="arm" d="M-6 -214[^"]*"\/>/, o.arm ?? rest);
    return o.shield || o.noGesture ? s : s.replace('</g><g class="w-legs">', gesture + '</g><g class="w-legs">');
  }

  const long = (cls) => '<path class="' + cls + '" ' + ink + ' d="M29 -256 C22 -282 -12 -284 -21 -256 C-26 -236 -31 -214 -42 -192 C-30 -190 -16 -198 -9 -212 C-4 -224 -5 -238 1 -248 C9 -256 20 -257 29 -256 Z"/>';
  const strands = (cls) => '<path class="' + cls + '" stroke-width="1.5" style="stroke-linecap:round" d="M-13 -262 C-18 -240 -22 -218 -33 -197 M-5 -268 C-11 -244 -13 -222 -23 -201 M3 -270 C-4 -252 -6 -232 -12 -210"/>';
  const band = '<path class="red-line" stroke-width="4" d="M-19 -258 C-8 -270 14 -272 29 -260"/>';
  const cloak = '<path class="red" ' + ink + ' d="M-18 -218 C-40 -184 -50 -136 -50 -88 L-16 -96 C-18 -134 -14 -174 -4 -208 Z"/><path class="clay-line" stroke-width="1.6" d="M-24 -196 C-36 -164 -40 -130 -41 -98 M-16 -192 C-26 -160 -28 -130 -28 -100"/>';
  const sun = '<g transform="translate(-9 -112) scale(.42)">' + V.emblem('sun') + '</g>';
  const spots = [[-14, -210], [-2, -200], [12, -208], [-18, -192], [6, -186], [18, -192], [-8, -178], [12, -170], [-16, -166], [0, -160]];
  const leopard = '<path class="clay" ' + ink + ' d="M-24 -222 C-6 -230 14 -228 26 -218 C28 -196 24 -170 22 -148 L-4 -138 L-24 -150 C-27 -180 -30 -206 -24 -222 Z"/>' + spots.map(([x, y]) => '<circle class="glaze" cx="' + x + '" cy="' + y + '" r="3"/>').join('') +
    '<path class="clay" ' + ink + ' d="M-22 -156 C-34 -132 -38 -108 -30 -84 C-26 -84 -24 -88 -25 -92 C-30 -110 -24 -130 -14 -148 Z"/>';
  const wreath = [[-14, -238, -60], [-9, -247, -40], [0, -252, -15], [10, -253, 5], [20, -249, 25], [27, -241, 45]].map(([x, y, a]) => '<ellipse class="white" transform="translate(' + x + ' ' + y + ') rotate(' + a + ')" rx="7" ry="3.2"/>').join('');
  const KSTAFF = /^<path[^>]*\/><circle[^>]*\/><circle[^>]*\/>/;

  return {
    achilles: (k, o = {}) => man(k, 'sun', { hair: long('clay').replace(ink, ink.replace('style="', 'style="fill:#F6DB8C;')) + strands('glaze-line') + band, cloak, over: sun, ...o }),
    paris: (k) => man(k, 'star', { hair: long('glaze') + strands('clay-line') + band, over: leopard }),
    menelaus: (k) => man(k, 'dots', { shield: true, beard: 'red', hair: '<path class="red" ' + ink + ' d="M29 -254 C22 -280 -12 -282 -20 -256 C-22 -244 -22 -234 -20 -224 L-8 -226 C-7 -238 -4 -246 2 -250 C10 -256 20 -256 29 -254 Z"/>' }),
    odysseus: (k) => man(k, 'crescent', { beard: 'glaze', over: '<path class="white" d="M-25 -218 L-12 -224 L23 -160 L22 -148 Z"/>',
      hair: '<path class="glaze" d="M-16 -250 C-22 -238 -22 -226 -18 -216 L-6 -224 L-4 -246 Z"/><path class="white" ' + ink + ' d="M-20 -248 C-22 -266 -10 -282 2 -286 C18 -286 31 -272 31 -255 C14 -262 -4 -260 -20 -248 Z"/>' }),
    thersites: (k) => man(k, 'dots', { beard: null, noGesture: false, hair: '<path class="glaze-line" stroke-width="2" d="M-14 -246 L-26 -238 M-15 -240 L-26 -229 M-14 -234 L-24 -221 M4 -272 L2 -282 M10 -272 L11 -283"/>',
      arm: '<path class="glaze-line" stroke-width="5" d="M-40 -150 L-52 6"/>' + '<path class="arm" d="M-10 -212 C-26 -196 -38 -176 -40 -152"/>' }),
    captain: (k) => V.bareable(k, 'crescent', { noSpear: true, kneel: true }),
    agamemnon: () => V.king(),
    calchas: () => V.king().replace(KSTAFF, '<path class="glaze-line" stroke-width="3.5" d="M46 -120 C56 -160 62 -200 60 -246"/>' + [[52, -186, -30], [66, -200, 40], [53, -212, -30], [68, -226, 40], [57, -244, -20]].map(([x, y, a]) => '<ellipse class="white" transform="translate(' + x + ' ' + y + ') rotate(' + a + ')" rx="4" ry="10"/>').join(''))
      .replace('<path class="red" d="M-30 -176', '<path class="white" d="M-30 -176').replace('<path class="red-line" stroke-width="5" d="M-12 -236 C0 -246 18 -246 26 -234"/>', wreath),
    nestor: (k) => V.elder(k),
    // Achilles lying down: the kit's feasting figure with his hair, and without the beard
    lying: (svg) => svg.replace('<path class="glaze" d="M222 -292 C214 -282 214 -270 222 -262 C228 -270 232 -282 232 -290 Z"/>', '').replace('<path class="clay-line" stroke-width="1.2" d="M220 -280 C222 -274 224 -270 226 -266"/>', '')
      .replace('<path class="glaze" d="M242 -316 C260 -314 266 -296 260 -274 C256 -288 250 -302 240 -308 Z"/>', '<path style="fill:#F6DB8C;stroke:var(--ground);stroke-width:2.2" d="M219 -304 C226 -324 254 -324 262 -304 C266 -284 270 -260 283 -236 C270 -234 258 -246 252 -262 C247 -278 249 -292 243 -302 C236 -309 227 -308 219 -304 Z"/><path class="glaze-line" stroke-width="1.4" d="M254 -304 C256 -284 262 -260 274 -240 M247 -306 C250 -286 254 -264 264 -246"/>'),
    // turn the head of one of these towards what is behind him: p 0 to 1
    look: (el, p) => { const h = el.querySelector('.hd'); if (h) h.setAttribute('transform', p > 0.5 ? 'translate(13 0) scale(-1 1)' : ''); },
  };
})();
