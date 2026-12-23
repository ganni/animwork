// What the build scripts of the vase scenes share: running a command, and drawing with the user's motion renderer.
import { spawn } from "node:child_process";

const RENDERER = "/Users/suren/codes/bookish/tools-js/motion_render.mjs";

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
