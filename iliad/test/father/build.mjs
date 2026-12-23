// "The father" (Episode 1, scene 3) on the vase: puts father.js together with the user's vase kit and renders it
// with their motion renderer. Everything generated goes into renders/iliad/father/ (not in git).
//
//   node iliad/test/father/build.mjs --stills 5,40.5,71.25     father-5.png ... to look at
//   node iliad/test/father/build.mjs --clay                    clay-with.png, clay-without.png: its last frame, and that without him
//   node iliad/test/father/build.mjs --render [--parts 3]      father.mp4, silent, 24 fps, up to the frame before the shore
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";
import { render, run } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const OUT = path.join(ROOT, "renders", "iliad", "father"), FPS = 24;
const read = (f) => readFileSync(f, "utf8");
const { cues } = JSON.parse(read(path.join(HERE, "..", "audio", "ep1-s3-4.json")));
const END = cues.find((c) => c.scene === 4).start, FRAMES = Math.floor(END * FPS);

function assemble(dir, extra = "") {
  mkdirSync(dir, { recursive: true });
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, path.join(ROOT, "iliad", "ep1", "people.js"), path.join(ROOT, "iliad", "ep1", "people_fine.js"), path.join(ROOT, "iliad", "ep1", "cast.js")].map(read).join("\n") + `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\n${extra}`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "father.js"), path.join(dir, "father.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s3", name: "3. The father", dur: END, file: "father.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(3, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `father-${t}.png`));
  }));
} else if (what === "--clay") {
  const t = String((FRAMES - 1) / FPS), bare = assemble(path.join(OUT, "export-bare"), "window.NO_CHR = true;\n");
  await Promise.all([render(dir, "--still", t, path.join(OUT, "clay-with.png")), render(bare, "--still", t, path.join(OUT, "clay-without.png"))]);
} else if (what === "--render") {
  const n = Number(process.argv[process.argv.indexOf("--parts") + 1]) || 3, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "father.mp4"));
  console.log(path.join(OUT, "father.mp4"), FRAMES, "frames");
}
