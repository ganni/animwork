// "The assembly" (Episode 1, scene 6) on the vase: puts assembly.js together with the user's vase kit and the people of the episode
// (iliad/ep1/people.js and cast.js), and renders it with their motion renderer. Everything generated goes into renders/iliad/assembly/ (not in git).
//
//   node iliad/ep1/voice.mjs 6                                   its narration, once
//   node iliad/test/assembly/build.mjs --stills 3,9.5,20         assembly-3.png ... to look at
//   node iliad/test/assembly/build.mjs --render [--parts 3]      assembly.mp4, silent, 24 fps
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";
import { render, run } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const OUT = path.join(ROOT, "renders", "iliad", "assembly"), FPS = 24;
const read = (f) => readFileSync(f, "utf8");
const { cues, seconds } = JSON.parse(read(path.join(ROOT, "renders", "iliad", "ep1", "voice", "s6.json")));
const FRAMES = Math.round(seconds * FPS);

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, path.join(ROOT, "iliad", "ep1", "people.js"), path.join(ROOT, "iliad", "ep1", "people_fine.js"), path.join(ROOT, "iliad", "ep1", "cast.js")].map(read).join("\n") + `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "assembly.js"), path.join(dir, "assembly.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s6", name: "6. The assembly", dur: FRAMES / FPS, file: "assembly.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(4, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `assembly-${t}.png`));
  }));
} else if (what === "--render") {
  const n = Number(process.argv[process.argv.indexOf("--parts") + 1]) || 3, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "assembly.mp4"));
  console.log(path.join(OUT, "assembly.mp4"), FRAMES, "frames");
}
