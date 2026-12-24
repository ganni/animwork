// "Briseis" (Episode 1, scene 9) on the vase: puts briseis.js together with the user's vase kit and the people of the episode
// (iliad/ep1/cast.js), and renders it with their motion renderer. Everything generated goes into renders/iliad/briseis/vase/ (not in git).
// First: node iliad/ep1/voice.mjs 9 (its narration), and scene 10's film (its first picture is what this scene turns into).
//
//   node iliad/test/briseis/build.mjs --stills 3,9.5,20         vase-3.png ... to look at
//   node iliad/test/briseis/build.mjs --render [--parts 4]      briseis.mp4, silent, 24 fps
import { spawn, spawnSync } from "node:child_process";
import { mkdirSync, readFileSync, renameSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const RENDERER = "/Users/suren/codes/bookish/tools-js/motion_render.mjs";
const OUT = path.join(ROOT, "renders", "iliad", "briseis", "vase"), FPS = 24;
const NEXT = path.join(ROOT, "renders", "iliad", "mother", "mother_dev.mp4");
const read = (f) => readFileSync(f, "utf8");
const { cues } = JSON.parse(read(path.join(ROOT, "renders", "iliad", "ep1", "voice", "s9.json")));
const END = cues.at(-1).end, FRAMES = Math.floor(END * FPS);

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  const shore = spawnSync("ffmpeg", ["-v", "error", "-i", NEXT, "-frames:v", "1", "-vf", "scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int", "-f", "image2pipe", "-c:v", "png", "-"], { maxBuffer: 1 << 26 }).stdout;
  if (!shore?.length) throw new Error(`no first picture in ${NEXT}`);
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, path.join(ROOT, "iliad", "ep1", "people.js"), path.join(ROOT, "iliad", "ep1", "people_fine.js"), path.join(ROOT, "iliad", "ep1", "cast.js")].map(read).join("\n") + `\nwindow.CUES = ${JSON.stringify(cues)};\nwindow.SHORE = "data:image/png;base64,${shore.toString("base64")}";\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "briseis.js"), path.join(dir, "briseis.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s9", name: "9. Briseis", dur: END, file: "briseis.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}
const run = (cmd, ...a) => new Promise((ok, fail) => spawn(cmd, a, { stdio: ["ignore", "ignore", "pipe"] })
  .on("exit", (c) => (c ? fail(new Error(`${cmd} ${a.join(" ")}: exit ${c}`)) : ok())).stderr.on("data", (d) => /rror/.test(d) && process.stderr.write(d)));
// The renderer names its file when it is written, and then waits for Chrome, which sometimes never quits: give it 5 s and close
// both (they are a process group of their own). Chrome also sometimes fails to start beside another: so, a second try. (As in ep1/build.mjs)
const live = new Set(), close = (p) => { try { process.kill(-p.pid, "SIGKILL"); } catch { /* gone already */ } };
process.on("exit", () => live.forEach(close));
for (const s of ["SIGINT", "SIGTERM"]) process.on(s, () => process.exit(1));
const draw = (a) => new Promise((ok, fail) => {
  let err = "", written = false;
  const p = spawn("node", [RENDERER, ...a], { stdio: ["ignore", "pipe", "pipe"], detached: true }), late = setTimeout(() => close(p), 300000);
  live.add(p);
  p.stderr.on("data", (d) => { err += d; });
  p.stdout.on("data", (d) => { if (!written && /\.(mp4|png)/.test(d)) { written = true; setTimeout(() => live.has(p) && close(p), 5000); } });
  p.on("exit", () => { clearTimeout(late); live.delete(p); close(p); if (written) ok(); else fail(new Error(`${a.join(" ")}: ${err.slice(-900) || "not done in time"}`)); });
});
const render = (...a) => draw(a).catch(() => draw(a));

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(4, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", t, path.join(OUT, `vase-${t}.png`));
  }));
} else if (what === "--render") {
  const i = process.argv.indexOf("--parts"), n = i > 0 ? Number(process.argv[i + 1]) : 4, cut = (k) => Math.round(FRAMES * k / n) / FPS;
  const parts = Array.from({ length: n }, (_, k) => path.join(OUT, `part${k}.mp4`));
  await Promise.all(parts.map((p, k) => render(dir, p, "--from", String(cut(k)), "--to", String(cut(k + 1)))));
  writeFileSync(path.join(OUT, "parts.txt"), parts.map((p) => `file '${p}'`).join("\n"));
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(OUT, "parts.txt"), "-c", "copy", path.join(OUT, "tmp.mp4"));
  renameSync(path.join(OUT, "tmp.mp4"), path.join(OUT, "briseis.mp4"));
  console.log(path.join(OUT, "briseis.mp4"), FRAMES, "frames");
} else console.log("--stills t,t or --render [--parts n]");
