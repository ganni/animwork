// "The one who stayed" (Episode 1, scene 15) on the vase: puts stayed.js together with the user's vase kit, the people of the episode
// (iliad/ep1/people.js, people_fine.js, cast.js) and the moving bodies (intro_figs.js, bodies.js), and renders it with their motion
// renderer. Everything generated goes into renders/iliad/stayed/ (not in git).
//
//   node iliad/ep1/voice.mjs 15                               its narration, once
//   node iliad/test/stayed/build.mjs --stills 3,9.5,20        stayed-3.png ... to look at (flat)
//   node iliad/test/stayed/build.mjs --export                 only the folder that the 3D vase reads
//   node iliad/test/stayed/build.mjs --render [--parts 3]     stayed.mp4, silent, 24 fps
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";
import { render, run } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const OUT = path.join(ROOT, "renders", "iliad", "stayed"), FPS = 24;
const read = (f) => readFileSync(f, "utf8");
const { cues, seconds } = JSON.parse(read(path.join(ROOT, "renders", "iliad", "ep1", "voice", "s15.json")));
const FRAMES = Math.round(seconds * FPS);

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, ...["people.js", "people_fine.js", "cast.js", "intro_figs.js", "bodies.js"].map((f) => path.join(ROOT, "iliad", "ep1", f))].map(read).join("\n") + `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "stayed.js"), path.join(dir, "stayed.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s15", name: "15. The one who stayed", dur: FRAMES / FPS, file: "stayed.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(4, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `stayed-${t}.png`));
  }));
} else if (what === "--render") {
  const n = Number(process.argv[process.argv.indexOf("--parts") + 1]) || 3, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "stayed.mp4"));
  console.log(path.join(OUT, "stayed.mp4"), FRAMES, "frames");
}
