// "The sword" (Episode 1, scene 1) on the vase: scene 7's drawing (../hand/hand.js) with sword.js behind it, the user's vase kit and
// the people of the episode, rendered with their motion renderer. Everything generated goes into renders/iliad/sword/ (not in git).
// First: node iliad/ep1/voice.mjs 1 (its narration).
//
//   node iliad/test/sword/build.mjs --stills 3,9.5,20         sword-3.png ... to look at
//   node iliad/test/sword/build.mjs --render [--parts 4]      sword.mp4, silent, 24 fps
import { mkdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import path from "node:path";
import { ILIAD, moved, reading, render, run } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion", OUT = path.join(ILIAD, "sword"), FPS = 24;
const read = (f) => readFileSync(f, "utf8"), cues = (f) => JSON.parse(read(f)).cues.map(({ phonemes, ...c }) => c);
const { cues: mine, seconds, when } = reading(1), END = when ? seconds : mine.at(-1).end, FRAMES = Math.floor(END * FPS);

const dir = path.join(OUT, "export");
mkdirSync(dir, { recursive: true });
writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, path.join(ROOT, "iliad", "ep1", "people.js"), path.join(ROOT, "iliad", "ep1", "people_fine.js"), path.join(ROOT, "iliad", "ep1", "cast.js")].map(read).join("\n") +
  `\nwindow.CUES = ${JSON.stringify(cues(path.join(HERE, "..", "audio", "ep1-s7.json")))};\nwindow.SWORD = ${JSON.stringify(mine)};\n${moved(null)}`);
writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
writeFileSync(path.join(dir, "sword.js"), read(path.join(HERE, "..", "hand", "hand.js")) + `\n${moved(when)}\n` + read(path.join(HERE, "sword.js")));       // (scene 7's own clock is not moved: here it stands still)
const spec = JSON.parse(read(`${KIT}/books.json`));
delete spec.about;
spec.fps = FPS;
spec.scenes = [{ id: "s1", name: "1. The sword", dur: END, file: "sword.js" }];
writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));

const [what, value] = process.argv.slice(2);
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(3, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `sword-${t}.png`));
  }));
} else if (what === "--render") {
  const i = process.argv.indexOf("--parts"), n = i > 0 ? Number(process.argv[i + 1]) : 4, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "sword.mp4"));
  console.log(path.join(OUT, "sword.mp4"), FRAMES, "frames");
} else console.log("--stills t,t or --render [--parts n]");
