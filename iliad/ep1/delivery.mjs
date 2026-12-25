// What voice.mjs --perform does to a spoken sentence. Plain arithmetic on samples, no packages.

export const BEFORE = 0.04, AFTER = 0.12;                                      // seconds that trim() leaves on either side of the sound

// The first and last sample of what is heard: where the sound, over 10 ms, rises above 45 dB under its loudest.
export function heard(x, rate) {
  const step = Math.round(rate / 100), levels = [];
  for (let i = 0; i < x.length; i += step) {
    let sum = 0, n = 0;
    for (let j = i; j < Math.min(x.length, i + step); j++, n++) sum += x[j] * x[j];
    levels.push(Math.sqrt(sum / n));
  }
  const floor = Math.max(...levels) * 10 ** (-45 / 20), sound = (l) => l > floor;
  return [levels.findIndex(sound) * step, Math.min(x.length, (levels.findLastIndex(sound) + 1) * step)];
}

// Without the silence before and after it. A little is kept on both sides, more at the end, where a voice dies away, and faded.
export function trim(x, rate) {
  const [from, to] = heard(x, rate), a = Math.max(0, from - Math.round(BEFORE * rate)), b = Math.min(x.length, to + Math.round(AFTER * rate));
  const out = x.slice(a, b), fade = Math.round(0.01 * rate), tail = Math.round(0.06 * rate);
  for (let i = 0; i < fade; i++) out[i] *= i / fade;
  for (let i = 0; i < tail; i++) out[out.length - 1 - i] *= i / tail;
  return out;
}

// Higher (up > 1) or lower: played that much faster, so the sentence has to be spoken that much slower first.
export function pitched(x, up) {
  if (Math.abs(up - 1) < 1e-4) return x;
  const out = new Float32Array(Math.floor((x.length - 1) / up)), v = (i) => x[Math.max(0, Math.min(x.length - 1, i))];
  for (let i = 0; i < out.length; i++) {
    const p = i * up, k = Math.floor(p), f = p - k, [a, b, c, d] = [v(k - 1), v(k), v(k + 1), v(k + 2)];
    out[i] = b + 0.5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)));       // (Catmull-Rom)
  }
  return out;
}

// Louder or softer, as a voice does it: a raised voice is also brighter, a lowered one duller (above about 1500 Hz).
export function effort(x, db, rate) {
  const gain = 10 ** (db / 20), tilt = 10 ** (Math.max(-3.5, Math.min(2.5, db * 0.6)) / 20), k = 1 - Math.exp(-2 * Math.PI * 1500 / rate);
  let low = 0;
  return x.map((s) => { low += k * (s - low); return gain * (low + (s - low) * tilt); });
}
