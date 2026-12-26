// The voice lines of Sanal's chapter (LINES, below), in the first film's voice: one wav for each piece, e1a.wav, e1b.wav and so on.
//   node ch5_voice.mjs outdir [scene ...]
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const JANGAR = "/Users/suren/codes/animwork/jangar", PYTHON = "/Users/suren/codes/vase3d-test/venv/bin/python", WBTTS = "/Users/suren/codes/wbtts", RATE = 24000, VOICE = "bm_george";
const [out, ...rest] = process.argv.slice(2);
const req = createRequire(path.join(WBTTS, "package.json"));
const kokoroPath = req.resolve("kokoro-js"), kreq = createRequire(kokoroPath);
const { KokoroTTS } = await import(pathToFileURL(kokoroPath).href);
const hf = await import(pathToFileURL(req.resolve("@huggingface/transformers")).href), Tensor = hf.Tensor ?? hf.default.Tensor;
const { phonemize } = await import(pathToFileURL(kreq.resolve("phonemizer")).href);
const { wav, loudTo } = await import("/Users/suren/codes/animwork/iliad/test/kokoro.mjs");
const tts = await KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX-timestamped", { dtype: "q8" });
const b = readFileSync(path.join(path.dirname(kokoroPath), "..", "voices", `${VOICE}.bin`));
const table = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));

// The Mongolian names in Mongolian sounds (names.json), by the rules the user approved for Geser; names_even.py then evens them out.
const NAMES = {}, MONGOLIAN = JSON.parse(readFileSync(`${JANGAR}/names.json`, "utf8"));
for (const n of MONGOLIAN) { NAMES[n.en] = n.say; NAMES[`${n.en}'s`] = n.say + (n.en.endsWith("j") ? "ɪz" : "z"); }
Object.assign(NAMES, { bows: "bˈaʊz", "and tears": "and tˈeəz", close: "klˈəʊz" });      // the khan bows, Sanal tears down the banner, the men close in; by itself the voice says an archer's bow, the tears one weeps, and "close" as in "near"
const keys = Object.keys(NAMES).sort((x, y) => y.length - x.length);
const split = new RegExp(`\\b(${keys.join("|")})(?![\\w'])|([,.;:!?]+)`, "g");
const clean = (p) => p.replace(/ʲ/g, "j").replace(/r/g, "ɹ").replace(/x/g, "k").replace(/ɬ/g, "l").replace(/\u0361/g, "");
async function sounds(text) {
  let o = "", at = 0;
  const plain = async (s) => { if (!s.trim()) return s ? " " : ""; const p = clean((await phonemize(s.trim(), "en")).join(" ")).trim(); return (/^\s/.test(s) ? " " : "") + p + (/\s$/.test(s) ? " " : ""); };
  for (const m of text.matchAll(split)) { o += await plain(text.slice(at, m.index)); o += m[1] ? NAMES[m[1]] : m[2]; at = m.index + m[0].length; }
  return (o + await plain(text.slice(at))).replace(/ +/g, " ").trim();
}
/** Speaks a text into the folder of whole lines: <key>.raw.f32, and in <key>.json the length of every sound, which names_even.py needs. */
async function speak(key, text) {
  const ph = await sounds(text), { input_ids } = tts.tokenizer(ph, { truncation: true }), n = input_ids.dims.at(-1) - 2;
  if (n !== [...ph].length) throw new Error(`the voice doesn't know every sound of this line: ${ph}`);
  const r = await tts.model({ input_ids, style: new Tensor("float32", table.slice(256 * n, 256 * n + 256), [1, 256]), speed: new Tensor("float32", [0.93], [1]) }), x = r.waveform.data;
  writeFileSync(`${lines}/${key}.raw.f32`, Buffer.from(x.buffer, x.byteOffset, x.byteLength));
  writeFileSync(`${lines}/${key}.json`, JSON.stringify({ ph, samples: x.length, dur: Array.from(r.durations.data, Number) }));
}
/** A spoken line with its names evened out, without the silence round it. */
function spoken(key) {
  const f = readFileSync(`${lines}/${key}.names.f32`), x = new Float32Array(f.buffer.slice(f.byteOffset, f.byteOffset + f.byteLength)); let a = 0, z = x.length - 1;
  while (a < z && Math.abs(x[a]) < 0.012) a++; while (z > a && Math.abs(x[z]) < 0.012) z--;
  return x.slice(Math.max(0, a - 480), z + 2400);
}

// Each line is spoken in one breath and then cut at its pauses (|), so that the pictures can wait for the words.   node voice_ch.mjs outdir
const LINES = { e1: "A foreign khan is preparing for war. / Jangar sends Sanal to him, alone. / If the khan wants peace, he says, bring me his word. / If he wants war,| bring me his banner, and his horses. / To follow you, I left everyone I had, says Sanal. / Who will think of me, out there? / If you are in trouble, says Jangar,| I will not leave you there. / Sanal is the man for it, says wise Altan Tseej. / As clever as I am,| and as brave as Khongor.",
 e2: "Then the others stand up, one after another. / Savar gives him his axe.| Khongor gives him his sword.| Gumbe gives him his dagger.",
 e3: "On the road a lovely woman offers him food and drink. / I am in a hurry, says Sanal.| I will eat on my way back. / Then a beak of black steel grows out of her face. / She is a witch. / You would not taste my food, she cries.| Then my beak will taste your heart! / For forty-nine days she flies after him. / She has almost caught his horse,| when Khongor's sword cuts off the beak.",
 e4: "Peace, or war? asks Sanal. / The khan chooses war. / With his friends' weapons he fights his way out of the khan's hall,| and tears down the banner, / and drives away all the khan's black horses.",
 e5: "The khan rides after him, with his whole army. / He catches Sanal's horse by the tail. / Seize him! he shouts,| and his men close in all around. / Five thousand spears strike Sanal in the back,| and five thousand strike his horse. / Sanal grits his teeth, and shouts Jangar's battle cry. / At that, his horse rears up,| and shakes itself,| until the last spear has fallen out. / And the men he leaves behind say: / Now that is the messenger of a mighty khan!",
 e5b: "He drives the black horses on, toward home,| through a land with no water, and no grass.",
 e6: "At the white mountain, his own horse can go no further. / So Sanal lifts his horse onto his own back, / and carries it up the mountain.",
 e7: "Far away, wise Altan Tseej sees Sanal, alone among his enemies. / The heroes all try to get through the door at once. / Savar rides ahead of them all, under a cloud of red dust.",
 e7b: "Sanal sees the red dust, and knows who is coming. / At every feast, he thinks, Savar will say:| I saved you, all by myself. / So he leads out his horse,| and goes down to fight.",
 e8: "Come here, my friend, Savar calls. / First let me hold you. / The enemy are only sheep. Where would they go? / Then the others come,| and together they win the day. / Three times the khan bows down before Jangar. / Here is his banner, says Sanal,| and here are his horses. / But Jangar looks only at Sanal. / And Sanal rides home, among his friends." };
const lines = mkdtempSync(path.join(tmpdir(), "ch5_voice-")), todo = Object.entries(LINES).filter(([n]) => !rest.length || rest.includes(n));
for (const n of MONGOLIAN) if (n.ts) await speak(`ts-${n.say}`, n.ts);
for (const [n, l] of todo) for (const [i, part] of l.split(" / ").entries()) await speak(`${n}-${i}`, part.replaceAll("|", ""));
const even = spawnSync(PYTHON, ["-W", "ignore", `${JANGAR}/names_even.py`, lines], { encoding: "utf8" });
if (even.status !== 0) throw new Error(even.stderr);
console.log(even.stdout.trim());
for (const [n, l] of todo) {
  let k = 0; const o = [];
  for (const [line, part] of l.split(" / ").entries()) {
    const seg = part.split("|"), x = spoken(`${n}-${line}`), total = seg.join("").length, quiet = []; let from = -1;
    for (let i = 0; i < x.length; i++) { let q = Math.abs(x[i]) < 0.010; if (q) { if (from < 0) from = i; } else { if (from >= 0 && i - from > 0.05 * RATE) quiet.push([from, i]); from = -1; } }
    const cuts = [0]; let c = 0;
    for (const s of seg.slice(0, -1)) { c += s.length; const at = c / total * x.length; let best = null, bs = -1; for (const [a, b2] of quiet) { const m = (a + b2) / 2, sc = (b2 - a) / RATE - Math.abs(m - at) / RATE * 0.35; if (m > cuts.at(-1) + 0.2 * RATE && sc > bs) { bs = sc; best = [a, b2]; } } cuts.push(best ? Math.round((best[0] + best[1]) / 2) : Math.round(at)); }
    cuts.push(x.length);
    seg.forEach((s, i) => { const y = x.slice(cuts[i], cuts[i + 1]); let a = 0, z = y.length - 1; while (a < z && Math.abs(y[a]) < 0.012) a++; while (z > a && Math.abs(y[z]) < 0.012) z--; const w = y.slice(Math.max(0, a - 400), Math.min(y.length, z + 1800)); const id = n + "abcdefghijkl"[k++]; writeFileSync(`${out}/${id}.wav`, wav(w)); o.push(`${id} ${(w.length / RATE).toFixed(2)}`); });
  }
  console.log(o.join("  "));
}
