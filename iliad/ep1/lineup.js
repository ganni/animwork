// Everyone in people.js side by side, and under it as plain black shapes: whoever can't be told apart there has to be drawn again.
// Drawn by lineup.sh. window.SHOW, a list of names, gives those few large instead.
const N = [['chryses', 'Chryses', 170], ['chryseis', 'Chryseis', 130], ['briseis', 'Briseis', 140], ['achilles', 'Achilles', 215], ['patroclus', 'Patroclus', 150], ['agamemnon', 'Agamemnon', 215], ['menelaus', 'Menelaus', 175],
  ['odysseus', 'Odysseus', 150], ['ajax', 'Ajax', 215], ['nestor', 'Nestor', 180], ['calchas', 'Calchas', 150], ['thersites', 'Thersites', 170],
  ['heraldOld', 'Old herald', 180], ['heraldBoy', 'Young herald', 160], ['zeus', 'Zeus', 250], ['hera', 'Hera', 170], ['athena', 'Athena', 185], ['apollo', 'Apollo', 225], ['thetis', 'Thetis', 210], ['helen', 'Helen', 210],
  ['paris', 'Paris', 190], ['hector', 'Hector', 220], ['priam', 'Priam', 190]];                    // [name in people.js, what is written, how much room]
const DX = { chryses: -10, agamemnon: -6, ajax: -30, zeus: -22, nestor: -10, achilles: 12, thetis: 26, helen: -4, paris: -14, heraldBoy: -4, priam: -14, menelaus: 10, heraldOld: -10, calchas: -8, athena: -8 };
kit.scene('lineup', {
  init(kit) {
    const text = (x, y, z, n) => '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-size="' + z + '" font-family="Alegreya Sans" fill="#17110E">' + n + '</text>';
    const at = (x, y, s, k, f = '') => '<g' + f + ' transform="translate(' + x + ' ' + y + ') scale(' + s + ')">' + PEOPLE[k]() + '</g>';
    let s = '';
    if (window.SHOW) window.SHOW.forEach((k, i) => { s += at(230 + i * 365, 960, 2.4, k) + text(230 + i * 365, 1030, 34, N.find((x) => x[0] === k)[1]); });
    else for (const r of [0, 1]) {
      const row = r ? N.slice(12) : N.slice(0, 12), g = 1880 / row.reduce((a, x) => a + x[2], 0);
      let x = 20;
      for (const [k, n, w] of row) {
        const c = x + w * g / 2, d = DX[k] || 0;
        x += w * g;
        s += at(c + d * 0.9, 330 + r * 385, 0.87, k) + text(c, 359 + r * 385, 20, n) + at(c + d * 0.38, 905 + r * 150, 0.37, k, ' filter="url(#shape)"');
      }
    }
    kit.stage.append(kit.h('<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:100%;height:100%"><defs><filter id="shape" x="-1" y="-1" width="3" height="3" color-interpolation-filters="sRGB">' +
      '<feColorMatrix values="0 0 0 0 .09 0 0 0 0 .07 0 0 0 0 .05 0 0 0 1 0"/></filter></defs><rect width="1920" height="1080" fill="#E3A73A"/>' + s + '</svg>'));
  },
  render() {},
});
