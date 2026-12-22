// "The arrows" (Episode 1, scene 5) on the vase: puts arrows.js together with the user's vase kit and renders it with their
// motion renderer, as father/build.mjs does. Everything generated goes into renders/iliad/arrows/ (not in git).
//
//   node iliad/test/arrows/build.mjs --stills 3,9.5,20         arrows-3.png ... to look at
//   node iliad/test/arrows/build.mjs --render [--parts 3]      arrows.mp4, silent, 24 fps
import { spawn } from "node:child_process";
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const RENDERER = "/Users/suren/codes/bookish/tools-js/motion_render.mjs";
const OUT = path.join(ROOT, "renders", "iliad", "arrows"), FPS = 24;
const read = (f) => readFileSync(f, "utf8");
const { cues } = JSON.parse(read(path.join(HERE, "..", "audio", "ep1-s5.json")));
const END = cues.at(-1).end, FRAMES = Math.floor(END * FPS);

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  writeFileSync(path.join(dir, "shared.js"), read(`${KIT}/shared.js`) + "\n" + read(`${KIT}/books.js`) + `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "arrows.js"), path.join(dir, "arrows.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s5", name: "5. The arrows", dur: END, file: "arrows.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}
const run = (cmd, ...a) => new Promise((ok, fail) => spawn(cmd, a, { stdio: ["ignore", "ignore", "pipe"] })
  .on("exit", (c) => (c ? fail(new Error(`${cmd} ${a.join(" ")}: exit ${c}`)) : ok())).stderr.on("data", (d) => /rror/.test(d) && process.stderr.write(d)));
const render = (...a) => run("node", RENDERER, ...a).catch(() => run("node", RENDERER, ...a));     // (Chrome sometimes fails to start beside another)

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(3, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `arrows-${t}.png`));
  }));
} else if (what === "--render") {
  const n = Number(process.argv[process.argv.indexOf("--parts") + 1]) || 3, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "arrows.mp4"));
  console.log(path.join(OUT, "arrows.mp4"), FRAMES, "frames");
}
