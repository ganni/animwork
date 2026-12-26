// A plain spoken reading of SCRIPT.md in the first film's voice, to hear the words before anything is drawn.
//   node script_reading.mjs cachedir outname [scene ...]      writes outname.m4a (with chapters) and outname.txt
// Spoken pieces are kept in cachedir by their sounds, so after a change only the changed lines are spoken again.
// With "-" for outname it only fills the cache: several of these at once, each with its own scenes, make the whole faster.
// The Mongolian names are said in Mongolian sounds (names/names.json) and evened out by names/names.py, as the user approved them on 26 December 2026.
// Nothing is installed: Kokoro comes from ~/codes/wbtts, as in jangar/ch5_voice.mjs, and numpy and scipy from ~/codes/vase3d-test.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url)), WBTTS = "/Users/suren/codes/wbtts", PYTHON = "/Users/suren/codes/vase3d-test/venv/bin/python", RATE = 24000, VOICE = "bm_george", SPEED = 0.93;
const [cache, out, ...only] = process.argv.slice(2);
mkdirSync(cache, { recursive: true });
const req = createRequire(path.join(WBTTS, "package.json"));
const kokoroPath = req.resolve("kokoro-js"), kreq = createRequire(kokoroPath);
const { KokoroTTS } = await import(pathToFileURL(kokoroPath).href);
const hf = await import(pathToFileURL(req.resolve("@huggingface/transformers")).href), Tensor = hf.Tensor ?? hf.default.Tensor;
const { phonemize } = await import(pathToFileURL(kreq.resolve("phonemizer")).href);
const { wav } = await import(pathToFileURL(path.join(HERE, "../iliad/test/kokoro.mjs")).href);
const tts = await KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX-timestamped", { dtype: "q8" });
const b = readFileSync(path.join(path.dirname(kokoroPath), "..", "voices", `${VOICE}.bin`));
const table = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));

// The names as the first film said them (narr.py, NAMES), and over them the Mongolian ones. Of the first only Tuvans is left in this script.
const NAMES = {}, MONGOLIAN = JSON.parse(readFileSync(path.join(HERE, "names/names.json"), "utf8"));
for (const m of readFileSync(path.join(HERE, "narr.py"), "utf8").split("\n")[1].matchAll(/'([^']+)':'([^']+)'/g)) NAMES[m[1]] = m[2];
for (const n of MONGOLIAN) NAMES[n.en] = n.say;
NAMES.Tsotons = NAMES.Tsoton + "z";
for (const n of Object.keys(NAMES)) NAMES[`${n}'s`] ??= NAMES[n] + (n.endsWith("s") ? "ɪz" : "z");
const keys = Object.keys(NAMES).sort((x, y) => y.length - x.length);
const split = new RegExp(`\\b(${keys.join("|")})(?![\\w'])|([,.;:!?]+)`, "g");
const clean = (p) => p.replace(/ʲ/g, "j").replace(/r/g, "ɹ").replace(/x/g, "k").replace(/ɬ/g, "l").replace(/\u0361/g, "");
async function sounds(text) {
  let o = "", at = 0;
  const plain = async (s) => { if (!s.trim()) return s ? " " : ""; const p = clean((await phonemize(s.trim(), "en")).join(" ")).trim(); return (/^\s/.test(s) ? " " : "") + p + (/\s$/.test(s) ? " " : ""); };
  for (const m of text.matchAll(split)) { o += await plain(text.slice(at, m.index)); o += m[1] ? NAMES[m[1]] : m[2]; at = m.index + m[0].length; }
  return (o + await plain(text.slice(at))).replace(/ +/g, " ").trim();
}
const file = (name) => path.join(cache, name), save = (name, x) => writeFileSync(file(name), Buffer.from(x.buffer, x.byteOffset, x.byteLength));
const load = (name) => { const f = readFileSync(file(name)); return new Float32Array(f.buffer.slice(f.byteOffset, f.byteOffset + f.byteLength)); };
/** Speaks these sounds into the cache, unless they are there: <key>.raw.f32, and in <key>.json the length of every sound, which names.py needs. */
async function speak(ph, key, more = {}) {
  if (existsSync(file(`${key}.json`))) return;
  const { input_ids } = tts.tokenizer(ph, { truncation: true }), n = input_ids.dims.at(-1) - 2;
  if (n > 480) throw new Error(`too long for one breath (${n}): ${ph}`);
  if (n !== [...ph].length) throw new Error(`the voice doesn't know every sound of this line: ${ph}`);
  const r = await tts.model({ input_ids, style: new Tensor("float32", table.slice(256 * n, 256 * n + 256), [1, 256]), speed: new Tensor("float32", [SPEED], [1]) });
  save(`${key}.raw.f32`, r.waveform.data);
  writeFileSync(file(`${key}.json`), JSON.stringify({ ph, samples: r.waveform.data.length, dur: Array.from(r.durations.data, Number), ...more }));
}
/** Speaks a text and gives back its key in the cache. */
async function say(text) {
  const ph = await sounds(text), key = createHash("sha1").update(`${VOICE} ${SPEED} ${ph}`).digest("hex").slice(0, 16), more = {};
  for (const n of MONGOLIAN) if (n.link && ph.includes(`${n.say} ${n.link}`)) { more.link = `link-${key}`; await speak(ph.replace(`${n.say} ${n.link}`, n.say + n.link), more.link); }
  await speak(ph, key, more);
  return key;
}
/** A spoken text with its names evened out, without the silence round it. */
function spoken(key) {
  const x = load(`${key}.names.f32`); let a = 0, z = x.length - 1;
  while (a < z && Math.abs(x[a]) < 0.012) a++; while (z > a && Math.abs(x[z]) < 0.012) z--;
  return x.slice(Math.max(0, a - 480), z + 2400);
}

// The script: chapter headings and scenes, in order.
const NUM = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen"];
const items = []; let ch = 0;
for (const line of readFileSync(path.join(HERE, "SCRIPT.md"), "utf8").split("\n")) {
  const h = line.match(/^## ([IVX]+)\. (.*?) \/ /), s = line.match(/^\| ([a-z]\d+b?) \| (.*?) \| /);
  if (h?.[1] === "XIV") break; // the voice ends with Rogmo's ladle (m4): chapter XIV is writing and music
  if (h) items.push({ title: `${h[1]}. ${h[2]}`, halves: [`Chapter ${NUM[++ch]}. ${h[2]}${/[?!]$/.test(h[2]) ? "" : "."}`] });
  else if (s) items.push({ id: s[1], halves: s[2].split(" / ") });
}
const todo = only.length ? items.filter((i) => only.includes(i.id)) : items;

// Pauses in seconds: within a scene, after it, round a chapter's title, and the silences that the script itself asks for.
const IN = 0.55, AFTER = 1.5, CHAPTER = 2.6, SILENCE = { i13: 5, i13b: 4, i16: 3, l11: 3, l12: 4, m4: 5 };
const keyOf = new Map(); let done = 0;
for (const n of MONGOLIAN) if (n.ts) await speak(await sounds(n.ts), `ts-${n.say}`);
for (const it of todo) { for (const half of it.halves) keyOf.set(half, await say(half)); if (++done % 20 === 0) console.log(`${done} of ${todo.length}`); }
if (out === "-") { console.log(`${todo.length} scenes spoken`); process.kill(process.pid, "SIGTERM"); await new Promise(() => {}); }
const py = spawnSync(PYTHON, ["-W", "ignore", path.join(HERE, "names/names.py"), cache], { encoding: "utf8" });
if (py.status !== 0) throw new Error(py.stderr);
console.log(py.stdout.trim());

const parts = [], marks = []; let at = 0;
const put = (x) => { parts.push(x); at += x.length; }, hush = (s) => put(new Float32Array(Math.round(s * RATE)));
hush(0.5);
for (const it of todo) {
  if (it.title) hush(CHAPTER - AFTER);
  marks.push({ ...it, at: at / RATE });
  for (const [k, half] of it.halves.entries()) { if (k) hush(IN); put(spoken(keyOf.get(half))); }
  hush(it.title ? 1.4 : SILENCE[it.id] ?? AFTER);
}
const all = new Float32Array(at); let p = 0; for (const x of parts) { all.set(x, p); p += x.length; }

const tmp = path.join(cache, `${path.basename(out)}.wav`), meta = path.join(cache, `${path.basename(out)}.chapters.txt`);
const loud = (f) => Number([...spawnSync("ffmpeg", ["-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=verbose", "-f", "null", "-"], { encoding: "utf8" }).stderr.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].at(-1)[1]);
writeFileSync(tmp, wav(all)); const gain = -16 - loud(tmp);
const chapters = marks.filter((m) => m.title); if (!only.length) chapters.unshift({ title: "Prologue", at: 0 });
writeFileSync(meta, ";FFMETADATA1\ntitle=Geser: the second script, a plain reading\n" + chapters.map((c, i) => `[CHAPTER]\nTIMEBASE=1/1000\nSTART=${Math.round(c.at * 1000)}\nEND=${Math.round((chapters[i + 1]?.at ?? at / RATE) * 1000)}\ntitle=${c.title}\n`).join(""));
const ff = spawnSync("ffmpeg", ["-y", "-v", "error", "-i", tmp, "-i", meta, "-map", "0:a", "-map_metadata", "1", "-map_chapters", "1", "-af", `volume=${gain.toFixed(2)}dB,alimiter=limit=0.8:level=false`, "-c:a", "aac", "-b:a", "80k", "-movflags", "+faststart", `${out}.m4a`], { encoding: "utf8" });
if (ff.status !== 0) throw new Error(ff.stderr);
const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
writeFileSync(`${out}.txt`, marks.map((m) => m.title ? `\n${clock(m.at)}  ${m.title}\n` : `${clock(m.at)}  ${m.id}  ${m.halves.join(" / ")}`).join("\n") + "\n");
console.log(`${marks.filter((m) => m.id).length} scenes, ${clock(at / RATE)}, ${loud(`${out}.m4a`)} LUFS`);
