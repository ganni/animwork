// What the build scripts of the vase scenes share: the voice they are timed by, running a command, and drawing with the user's motion renderer.
import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import path from "node:path";

const ROOT = path.join(path.dirname(new URL(import.meta.url).pathname), "..", "..");
const RENDERER = "/Users/suren/codes/bookish/tools-js/motion_render.mjs";
// Where the scenes are made. With ILIAD=.../renders/iliad/performed it is there, with the performed voice, and the film's own scenes are not touched (iliad/ep1/retime.py).
export const ILIAD = process.env.ILIAD ?? path.join(ROOT, "renders", "iliad");
// The words of scene n: { cues, seconds, when, js }; js is what a scene's shared.js gets of them. own: the recording in test/audio that its film was made to, if it has one.
export function reading(n, own) {
  const v = JSON.parse(readFileSync(own && !process.env.ILIAD ? path.join(ROOT, "iliad", "test", "audio", `${own}.json`) : path.join(ILIAD, "ep1", "voice", `s${n}.json`), "utf8"));
  const cues = v.cues.map(({ phonemes, ...c }) => c), when = v.when ?? null;
  return { cues, seconds: v.seconds, when, js: `\nwindow.CUES = ${JSON.stringify(cues)};\n${moved(when)}` };
}
export const moved = (when) => `window.WHEN = ${JSON.stringify(when)};\n${readFileSync(path.join(ROOT, "iliad", "ep1", "when.js"), "utf8")}`;

export const run = (cmd, ...a) => new Promise((ok, fail) => spawn(cmd, a, { stdio: ["ignore", "ignore", "pipe"] })
  .on("exit", (c) => (c ? fail(new Error(`${cmd} ${a.join(" ")}: exit ${c}`)) : ok())).stderr.on("data", (d) => /rror/.test(d) && process.stderr.write(d)));

// The renderer names its file when it is written, and then waits for Chrome, which sometimes never quits: give it 5 s and close
// both (they are a process group of their own). Chrome also sometimes fails to start beside another: so, a second try.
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
export const render = (...a) => draw(a).catch(() => draw(a));
