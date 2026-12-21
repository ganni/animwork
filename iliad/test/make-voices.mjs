// Voice samples for the Iliad test piece, made with Kokoro through Sonsoo's
// own copy (see kokoro.mjs). Writes one WAV per voice to test/voices/, matched
// in loudness, and voices.js for compare.html.
//   node iliad/test/make-voices.mjs
import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { RATE, speak, concat, silence, wav, measure, gainTo } from "./kokoro.mjs";

// Episode 1, scenes 3 and 4: narrator, Agamemnon, and the line that returns in Episode 9.
const TEXT = [
  "One day an old man walks into the camp, Chryses, a priest of Apollo, with a ransom too large to count.",
  "Old man, don't let me find you by my ships again. Your god's staff won't help you. The girl is mine.",
  "Now go, while you can still walk.",
  "He is afraid, and he does as he is told. He walks away in silence, along the edge of the loud sea.",
];
const VOICES = {
  "heart": "af_heart",
  "michael": "am_michael",
  "heart30-michael70": "af_heart:0.3+am_michael:0.7", // the Buffett audiobooks' mix
  "heart50-michael50": "af_heart:0.5+am_michael:0.5",
  "heart30-george70": "af_heart:0.3+bm_george:0.7",
  "michael50-george50": "am_michael:0.5+bm_george:0.5",
};
const SPEED = 0.85;
const GAP_S = 0.8;

const OUT = path.join(path.dirname(new URL(import.meta.url).pathname), "voices");
mkdirSync(OUT, { recursive: true });

// Median speaking pitch (F0) by normalized autocorrelation, voiced frames only.
// Adult male speech typically sits around 85-155 Hz, female 165-255 Hz.
function medianPitch(x, sr) {
  const win = Math.round(0.04 * sr), hop = Math.round(0.01 * sr);
  const lagMin = Math.floor(sr / 400), lagMax = Math.ceil(sr / 60);
  const f0 = [];
  for (let s = 0; s + win + lagMax < x.length; s += hop) {
    let e = 0;
    for (let i = 0; i < win; i++) e += x[s + i] ** 2;
    if (e / win < 1e-4) continue;
    let best = 0, bestLag = 0;
    for (let lag = lagMin; lag <= lagMax; lag++) {
      let c = 0, e2 = 0;
      for (let i = 0; i < win; i++) { c += x[s + i] * x[s + i + lag]; e2 += x[s + i + lag] ** 2; }
      const r = c / Math.sqrt(e * e2 + 1e-12);
      if (r > best) { best = r; bestLag = lag; }
    }
    if (best > 0.75) f0.push(sr / bestLag);
  }
  f0.sort((a, b) => a - b);
  return Math.round(f0[Math.floor(f0.length / 2)]);
}

const TARGET_LUFS = -23;

const words = TEXT.join(" ").split(/\s+/).length;
const list = [];
for (const [name, voice] of Object.entries(VOICES)) {
  const parts = [];
  let speech = 0;
  for (const line of TEXT) {
    for (const p of (await speak(line, voice, SPEED)).parts) { parts.push(p); speech += p.length / RATE; }
    parts.push(silence(GAP_S));
  }
  const all = concat(parts);
  // Match loudness with one plain gain (no compression), so no voice wins by being louder.
  const file = path.join(OUT, `${name}.wav`);
  writeFileSync(file, wav(all));
  gainTo(all, file, TARGET_LUFS);
  writeFileSync(file, wav(all));
  const loud = measure(file);
  const wpm = Math.round(words / (speech / 60));
  const hz = medianPitch(all, RATE);
  list.push({ name, voice, speed: SPEED, seconds: +(all.length / RATE).toFixed(1), wpm, hz, lufs: loud });
  console.log(`${name.padEnd(19)} ${(all.length / RATE).toFixed(1)} s   ${wpm} words a minute   ${hz} Hz   ${loud} LUFS`);
}

// Read by compare.html (a script file, so the page also works opened straight from disk).
writeFileSync(path.join(OUT, "voices.js"), `window.SAMPLES = ${JSON.stringify({ text: TEXT, voices: list }, null, 2)};\n`);
