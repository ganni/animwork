// Kokoro speech through Sonsoo's (wbtts) own copy, so nothing is installed here.
// A voice is a packaged id ("af_heart") or a weighted mix
// ("af_heart:0.3+bm_george:0.7"), mixed the way Sonsoo's scripts/tts-worker.mjs
// does it: the style tables are averaged by weight.
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const WBTTS = "/Users/suren/codes/wbtts";
const req = createRequire(path.join(WBTTS, "package.json"));
const kokoroPath = req.resolve("kokoro-js");
const { KokoroTTS, TextSplitterStream } = await import(pathToFileURL(kokoroPath).href);
const hf = await import(pathToFileURL(req.resolve("@huggingface/transformers")).href);
const Tensor = hf.Tensor ?? hf.default.Tensor;
const VOICES_DIR = path.join(path.dirname(kokoroPath), "..", "voices");

export const RATE = 24000;
const tts = await KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX-timestamped", { dtype: "q8" });

const styles = new Map();
function style(voice) {
  if (!styles.has(voice)) {
    const parts = voice.split("+").map((p) => { const [id, w = "1"] = p.split(":"); return { id, w: Number(w) }; });
    const total = parts.reduce((n, p) => n + p.w, 0);
    let mixed = null;
    for (const { id, w } of parts) {
      const b = readFileSync(path.join(VOICES_DIR, `${id}.bin`));
      const data = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
      mixed ??= new Float32Array(data.length);
      for (let i = 0; i < data.length; i += 1) mixed[i] += (data[i] * w) / total;
    }
    styles.set(voice, mixed);
  }
  return styles.get(voice);
}

// Phonemize with the mix's first voice, then synthesize each sentence with the mix.
// Returns one waveform per sentence and the phonemes used.
export async function speak(text, voice, speed) {
  const table = style(voice);
  const base = voice.split("+")[0].split(":")[0];
  const sentences = new TextSplitterStream();
  sentences.push(text);
  sentences.close();
  const parts = [], phonemes = [];
  for await (const chunk of tts.stream(sentences, { voice: base, speed })) {
    if (!chunk.phonemes) continue;
    phonemes.push(chunk.phonemes);
    const { input_ids } = tts.tokenizer(chunk.phonemes, { truncation: true });
    const n = Math.min(Math.max(input_ids.dims.at(-1) - 2, 0), 509);
    const out = await tts.model({
      input_ids,
      style: new Tensor("float32", table.slice(256 * n, 256 * n + 256), [1, 256]),
      speed: new Tensor("float32", [speed], [1]),
    });
    parts.push(out.waveform.data);
  }
  return { parts, phonemes };
}

export function concat(parts) {
  const all = new Float32Array(parts.reduce((n, p) => n + p.length, 0));
  parts.reduce((at, p) => (all.set(p, at), at + p.length), 0);
  return all;
}

export const silence = (seconds) => new Float32Array(Math.round(seconds * RATE));

export function wav(samples, rate = RATE) {
  const buf = Buffer.alloc(44 + samples.length * 2);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + samples.length * 2, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(rate, 24); buf.writeUInt32LE(rate * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34);
  buf.write("data", 36); buf.writeUInt32LE(samples.length * 2, 40);
  samples.forEach((s, i) => buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, s)) * 32767), 44 + i * 2));
  return buf;
}

// Integrated loudness (EBU R128) as ffmpeg measures it; its summary goes to stderr.
export function measure(file) {
  const { stderr, status } = spawnSync("ffmpeg", ["-hide_banner", "-nostats", "-i", file, "-af", "ebur128", "-f", "null", "-"], { encoding: "utf8" });
  const all = [...stderr.matchAll(/I:\s+(-?[\d.]+) LUFS/g)];
  if (status !== 0 || !all.length) throw new Error(`ffmpeg could not measure ${file}`);
  return Number(all.at(-1)[1]);
}

// The target loudness even where a few sharp peaks stand in the way: those, and nothing else, are turned down for some
// milliseconds (gainTo would keep the whole track low for the sake of one).
export function loudTo(samples, file, target, ceiling = 0.95, reach = Math.round(0.005 * RATE)) {
  const gain = 10 ** ((target - measure(file)) / 20), low = new Float32Array(samples.length).fill(1);
  let peaks = 0;
  for (let i = 0; i < samples.length; i++) {
    samples[i] *= gain;
    const need = ceiling / Math.abs(samples[i]);
    if (need >= 1) continue;
    peaks++;
    for (let j = Math.max(0, i - reach); j <= Math.min(samples.length - 1, i + reach); j++) low[j] = Math.min(low[j], need);
  }
  let sum = reach;                             // the mean of low over the same reach: smooth, and never above what is needed
  for (let i = 0; i <= reach; i++) sum += low[i] ?? 1;
  for (let i = 0; i < samples.length; i++) {
    samples[i] *= Math.min(1, sum / (2 * reach + 1));
    sum += (low[i + reach + 1] ?? 1) - (low[i - reach] ?? 1);
  }
  return { gain, peaks };
}

// One plain gain (no compression) to reach the target loudness, never clipping.
export function gainTo(samples, file, target) {
  let gain = 10 ** ((target - measure(file)) / 20);
  const peak = samples.reduce((m, s) => Math.max(m, Math.abs(s)), 0);
  if (peak * gain > 0.98) gain = 0.98 / peak;
  for (let i = 0; i < samples.length; i++) samples[i] *= gain;
  return gain;
}
