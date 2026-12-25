kit.score(function (S, T) {
  // Ancient-Greek-inspired: one melodic line (lyre), a reed-like drone standing in for the aulos,
  // frame drum and clappers only. No chords, no bass line.
  // Mode: ancient Dorian (E F G A B C D E), centred on A, ending on E.
  // Rhythm: Homer's dactylic hexameter, long-short-short. Long = 1 beat, short = half a beat (120 bpm).
  S.tempo(120, { t0: 0 });
  S.program('aulos', 'pad', { rev: 0.5, gain: -5, bright: 0.7 });
  S.program('lyre', 'pluck', { rev: 0.45, pan: -0.1 });
  S.program('lyre2', 'pluck', { rev: 0.5, pan: 0.2, gain: -8 });
  const D = (a, b, c) => [[a, 1], [b, 0.5], [c, 0.5]];
  const Sp = (a, b) => [[a, 1], [b, 1]];
  const line = (start, feet, vel, k, track) => {
    let b = start;
    for (const foot of feet) for (const [p, d] of foot) { S.note(track || 'lyre', p, { beat: b, beats: d * (k || 1), vel: vel }); b += d * (k || 1); }
    return b;
  };
  const low = { E4: 'E3', F4: 'F3', G4: 'G3', A4: 'A3', B4: 'B3', C4: 'C3', D4: 'D3', A3: 'A2', B3: 'B2', E3: 'E2', G3: 'G2', F3: 'F2', C5: 'C4', D5: 'D4', E5: 'E4' };
  const double = (start, feet, vel) => { let b = start; for (const foot of feet) { S.note('lyre2', low[foot[0][0]], { beat: b, beats: 1, vel: vel }); for (const [, d] of foot) b += d; } };

  // Drone: E throughout, moving to A (the central note) for Priam's lament, an open fifth at the end.
  S.note('aulos', 'E2', { beat: 0, beats: 68, vel: 26 });
  S.note('aulos', 'A2', { beat: 68, beats: 12, vel: 24 });
  S.chord('aulos', ['E2', 'B2'], { beat: 80, beats: 14, vel: 34 });

  // Line 1, the invocation: rises from the centre note and settles back on it.
  line(1, [D('A3', 'A3', 'B3'), D('C4', 'B3', 'A3'), Sp('G3', 'A3'), D('B3', 'C4', 'D4'), D('E4', 'D4', 'C4'), [['B3', 1], ['A3', 2]]], 46);
  // Line 2, the ships: a gentle falling half-line to E.
  line(15, [D('E4', 'D4', 'C4'), D('D4', 'C4', 'B3'), Sp('A3', 'G3'), [['F3', 1], ['E3', 2]]], 44);
  // Line 3, the walls: low and heavy.
  line(25, [D('A3', 'G3', 'F3'), Sp('E3', 'E3'), D('F3', 'G3', 'A3'), [['G3', 1], ['E3', 2]]], 42);
  // Line 4, the march: full voice, doubled an octave below.
  const L4 = [D('E4', 'E4', 'D4'), D('C4', 'D4', 'E4'), D('F4', 'E4', 'D4'), [['C4', 1], ['A3', 2]]];
  line(36, L4, 54); double(36, L4, 40);
  // After the clash: a short fall.
  line(51, [D('A4', 'G4', 'F4'), [['F4', 1], ['E4', 2]]], 42);
  // Line 6, the chariot: high and driving, a full hexameter.
  line(56, [D('E4', 'F4', 'G4'), D('A4', 'A4', 'B4'), D('C5', 'B4', 'A4'), D('B4', 'C5', 'D5'), D('E5', 'D5', 'C5'), Sp('B4', 'A4')], 50);
  // Line 7, Priam: the same metre, slowed to a lament.
  line(68, [[['A3', 1.5], ['C4', 0.75], ['B3', 0.75]], [['A3', 1.5], ['G3', 0.75], ['F3', 0.75]], [['G3', 1.5], ['A3', 0.75], ['G3', 0.75]], [['F3', 1], ['E3', 1.5]]], 38);
  S.note('lyre', 'E5', { t: 39.2, dur: 2, vel: 30 });
  // Line 8, the title: the closing line, doubled, ending on E and left to ring.
  const L8 = [D('E4', 'F4', 'G4'), D('A4', 'G4', 'F4'), Sp('E4', 'D4'), [['E4', 4]]];
  line(81, L8, 52); double(81, L8, 40);

  // Percussion: frame drum (tom) and clappers (woodblock).
  [24, 28, 32].forEach((b, i) => S.drum('tom', { beat: b, vel: 44 + i * 6 }));
  S.drums({ tom: 'x...', woodblock: '..xx' }, { from: 36, repeat: 4, vel: 58 });
  for (let i = 0; i < 8; i++) S.drum('tom', { t: T.duel + 0.3 + i * 0.25, vel: 42 + i * 5 });
  S.drum('kick', { t: T.duel + 2.65, vel: 104 });
  S.drum('tom', { t: T.duel + 2.65, vel: 96 });
  S.fx('thud', T.duel + 2.65, { vel: 90 });
  S.drums({ tom: 'x.xx' }, { from: 56, repeat: 6, vel: 60 });
  S.drum('tom', { beat: 80, vel: 86 });
  S.drum('kick', { beat: 80, vel: 80 });

  S.fx('whoosh', 2.3, { dur: 2.2, vel: 16 });
  S.fx('whoosh', T.title + 0.1, { dur: 2.2, vel: 14 });
  S.master({ gain: -5, fadeOut: 2 });
});
