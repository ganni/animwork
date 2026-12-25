kit.score(function (S, T) {
  // Original slow underscore: felt piano over held strings, a sub root and a soft low drum. One bar is 3 seconds.
  S.tempo(80);
  const CH = { c: [52, 56, 61], a: [52, 57, 61], e: [52, 56, 59], b: [52, 54, 59], f: [54, 57, 61] };
  const RT = { c: 37, a: 33, e: 40, b: 35, f: 42 };
  // scene: [chords, a bar each; loudness; drum pattern 0 none, 1 slow, 2 walking, 3 full]
  const SONG = {
    open: ['ca', .5, 0], spice: ['eb', .56, 1], houses: ['ca', .66, 2], fall: ['fb', .8, 3], desert: ['ca', .42, 0],
    fremen: ['eb', .52, 1], worm: ['ca', .8, 3], throne: ['eb', .9, 3], cost: ['fb', .72, 2], title: ['cae', .56, 0],
  };
  const HIT = { 1: [[0, .5]], 2: [[0, .6], [2, .4], [3.5, .26]], 3: [[0, .85], [1.5, .4], [2, .62], [3, .42], [3.5, .5]] };
  Object.keys(SONG).forEach((id) => S.scene(T[id], (n) => {
    const [ch, v, d] = SONG[id];
    [...ch].forEach((k, b) => {
      const o = b * 4, c = CH[k], last = id === 'title' && b === 2;
      n('pad', o, 4, c, v * .6, 'strings');
      n('pad', o, 4, [RT[k] + 12, RT[k] + 19], v * .42, 'pad');
      n('bass', o, last ? 4 : 3.6, RT[k], v * .4, 'sub');
      if (last) { n('keys', o, 4, [52, 59, 64, 68], .5, 'felt'); return; }
      n('keys', o, 2.5, c, Math.min(1, v * 1.05), 'felt');
      n('keys', o + 1.5, 2, c[2] + 12, v * .72, 'felt');
      n('keys', o + 2.5, 1.5, [c[1], c[2]], v * .72, 'felt');
      if (d > 1) n('keys', o + 3, 1, c[0] + 12, v * .6, 'felt');
      (HIT[d] || []).forEach(([s, h]) => n('drums', o + s, .5, null, v * h, 'big'));
      if (d === 3) [0, .5, 1, 1.5, 2, 2.5, 3, 3.5].forEach((s, i) => n('drums', o + s, .25, null, v * (i % 2 ? .16 : .26), 'shaker'));
    });
  }));
  const fx = (id, f) => S.scene(T[id], f);
  Object.keys(SONG).forEach((id) => fx(id, (n, at) => n('air', at(0), at(id === 'title' ? 8 : 6.2) - at(0), null, id === 'throne' ? .3 : id === 'fall' ? .24 : .13, 'wind')));
  fx('fall', (n, at) => { n('fx', at(2.6), 3, null, .5, 'boom'); n('fx', at(3.1), 4, null, .3, 'thunder'); });
  fx('fremen', (n, at) => [[.9, 76], [2.4, 71], [3.9, 68]].forEach(([s, m]) => n('fx', at(s), 1, m, .4, 'drop')));
  fx('worm', (n, at) => n('fx', at(.1), at(5) - at(0), null, .45, 'thunder'));
  fx('throne', (n, at) => n('fx', at(.6), at(3) - at(.6), null, .3, 'swell'));
  S.master({ fadeOut: 1.8, loudness: -15 });
});
