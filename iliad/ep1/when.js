// A scene is drawn to one reading of its words. When another reading is heard, window.WHEN says where the moments of the first are in it:
// [[there, here], ...], rising (iliad/ep1/retime.py). NOW(t) is that; without another reading it is t itself.
// A scene puts its own moments through it once, in the beginning, and so its movements keep their speed: NOW.all(T, LINES).
window.NOW = ((P) => {
  const now = (t) => {
    if (!P) return t;
    let i = P.findIndex((p) => p[0] > t); if (i < 0) i = P.length - 1; if (i < 1) i = 1;
    const [a, x] = P[i - 1], [b, y] = P[i];
    return t > b ? y + t - b : t < a ? x + t - a : x + (y - x) * (t - a) / (b - a);
  };
  now.all = (T, lines) => {
    for (const k in T) T[k] = Array.isArray(T[k]) ? T[k].map(now) : now(T[k]);
    for (const l of lines) { l.start = now(l.start); l.end = now(l.end); if (l.sentences) l.sentences = l.sentences.map((s) => s.map(now)); }
  };
  now.go = (a, b) => [now(a), now(a) + b - a];                         // a movement typed in the middle of a drawing: it begins at its moment and takes as long as it did
  return now;
})(window.WHEN);
