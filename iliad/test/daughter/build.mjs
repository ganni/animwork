// "The daughter" (Episode 1, scene 11) on the vase: puts daughter.js together with the user's vase kit, the people of the episode
// (iliad/ep1/people.js, people_fine.js, cast.js) and the moving bodies (intro_figs.js, bodies.js), and renders it with their motion
// renderer. It begins with the last picture of scene 10 (3D), which turns into paint. Everything generated goes into renders/iliad/daughter/ (not in git).
//
//   node iliad/ep1/voice.mjs 11                                 its narration, once
//   node iliad/test/daughter/build.mjs --stills 3,9.5,20         daughter-3.png ... to look at (flat)
//   node iliad/test/daughter/build.mjs --render [--parts 3]      daughter.mp4, silent, 24 fps
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import path from "node:path";
import { render, run } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion", BEFORE = path.join(ROOT, "renders", "iliad", "mother", "mother_dev.mp4");
const OUT = path.join(ROOT, "renders", "iliad", "daughter"), FPS = 24;
const read = (f) => readFileSync(f, "utf8");
const { cues, seconds } = JSON.parse(read(path.join(ROOT, "renders", "iliad", "ep1", "voice", "s11.json")));
const FRAMES = Math.round(seconds * FPS);

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  const last = spawnSync("ffmpeg", ["-v", "error", "-sseof", "-0.3", "-i", BEFORE, "-an", "-vf", "reverse,scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int", "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], { maxBuffer: 1 << 26 }).stdout;
  if (!last?.length) throw new Error(`no last picture in ${BEFORE}`);
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, ...["people.js", "people_fine.js", "cast.js", "intro_figs.js", "bodies.js"].map((f) => path.join(ROOT, "iliad", "ep1", f))].map(read).join("\n") +
    `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\nwindow.LAST = "data:image/png;base64,${last.toString("base64")}";\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "daughter.js"), path.join(dir, "daughter.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s11", name: "11. The daughter", dur: FRAMES / FPS, file: "daughter.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(4, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `daughter-${t}.png`));
  }));
} else if (what === "--render") {
  const n = Number(process.argv[process.argv.indexOf("--parts") + 1]) || 3, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "daughter.mp4"));
  console.log(path.join(OUT, "daughter.mp4"), FRAMES, "frames");
}
