// What the listening page needs to know about a piece of sound: how loud it is from moment to moment, and when each sentence begins.
import { execFile } from "node:child_process";

export const RATE = 8000, STEP = 0.02;                                        // (one value of loudness for every 20 ms)
const run = (cmd, args) => new Promise((done, fail) => execFile(cmd, args, { encoding: "buffer", maxBuffer: 1 << 28 }, (e, out) => (e ? fail(e) : done(out))));
export const duration = async (media) => Number(String(await run("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", media])));

/** The loudness of a piece, 0 to 1, one value for every STEP. */
export async function loudness(media, from, to) {
  const raw = await run("ffmpeg", ["-v", "error", "-ss", String(from), "-t", String(to - from), "-i", media, "-vn", "-ac", "1", "-ar", String(RATE), "-f", "s16le", "-"]);
  const x = new Int16Array(raw.buffer, raw.byteOffset, raw.length >> 1), n = RATE * STEP, out = [];
  for (let i = 0; i + n <= x.length; i += n) { let m = 0; for (let j = i; j < i + n; j++) m = Math.max(m, Math.abs(x[j])); out.push(m / 32768); }
  return out;
}
/** A text in sentences: [{ text, half }]. A slash parts the two halves of a scene. */
export const sentences = (text) => text.split(/\s\/\s/).flatMap((h, half) => h.split(/(?<=[.!?]["”»]?)\s+/).map((s) => ({ text: s.trim(), half })).filter((s) => s.text));

/** When each sentence of a piece begins and ends, in seconds from its start. Longer texts take longer, and a sentence ends in a pause: of all pauses, those that fit both best.
    First the break between the two halves of a scene, which is the longest pause near its place, and then the sentences in each half. */
export function align(loud, text) {
  const top = [...loud].sort((a, b) => a - b)[Math.floor(loud.length * 0.95)] ?? 0, quiet = loud.map((v) => v < top * 0.05), s = sentences(text);
  const first = Math.max(0, quiet.indexOf(false)), last = Math.max(first + 1, quiet.lastIndexOf(false) + 1), size = (x) => x.reduce((n, y) => n + y.text.replace(/[^\p{L}\p{N}]/gu, "").length + 2, 0);
  /** The pauses between a and b, each with what has been said before it. */
  const pauses = (a, b) => { const out = []; let said = 0; for (let i = a; i < b;) { let k = i; while (k < b && quiet[k] === quiet[i]) k++; if (!quiet[i]) said += (k - i) * STEP; else if ((k - i) * STEP >= 0.04 && i > a && k < b) out.push({ from: i, to: k, said, long: (k - i) * STEP }); i = k; } return { out, said }; };
  const plain = (list, a, b) => { let n = 0; const all = size(list); return list.map((x) => { const from = a + (n / all) * (b - a); n += size([x]); return { ...x, from, to: a + (n / all) * (b - a) }; }); };
  const within = (list, a, b) => {
    const { out: p, said } = pauses(a, b), n = list.length - 1, m = p.length; if (n < 1) return [{ ...list[0], from: a, to: b }]; if (m < n) return plain(list, a, b);
    const all = size(list), guess = list.slice(0, -1).map((_, i) => (size(list.slice(0, i + 1)) / all) * said), cost = (i, j) => ((p[j].said - guess[i]) / 0.7) ** 2 - 9 * Math.min(p[j].long, 0.5);
    const best = Array.from({ length: n }, () => new Float64Array(m).fill(Infinity)), back = Array.from({ length: n }, () => new Int32Array(m).fill(-1)), cuts = [];
    for (let i = 0; i < n; i++) { let low = i ? Infinity : 0, at = -1; for (let j = i; j < m; j++) { if (i && best[i - 1][j - 1] < low) { low = best[i - 1][j - 1]; at = j - 1; } best[i][j] = low + cost(i, j); back[i][j] = at; } }
    let j = best[n - 1].indexOf(Math.min(...best[n - 1])); for (let i = n - 1; i >= 0; i--) { cuts[i] = p[j]; j = back[i][j]; }
    return list.map((x, i) => ({ ...x, from: i ? cuts[i - 1].to : a, to: i < n ? cuts[i].from : b }));
  };
  let a = first; const out = [], halves = [...new Set(s.map((x) => x.half))].map((h) => s.filter((x) => x.half === h));
  for (const [i, h] of halves.entries()) {
    if (i === halves.length - 1) { out.push(...within(h, a, last)); break; }
    const { out: p, said } = pauses(a, last), guess = (size(h) / size(halves.slice(i).flat())) * said; if (!p.length) { out.push(...plain(halves.slice(i).flat(), a, last)); break; }
    const cut = p.reduce((x, y) => { const c = (q) => ((q.said - guess) / (0.12 * said + 0.3)) ** 2 - 45 * Math.min(q.long, 0.7); return c(y) < c(x) ? y : x; }); out.push(...within(h, a, cut.from)); a = cut.to;
  }
  return out.map((x) => ({ ...x, from: x.from * STEP, to: x.to * STEP }));
}
