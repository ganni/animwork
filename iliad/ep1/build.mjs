// Episode 1, rough cut: the whole episode in one film. Finished scenes are taken as they are, the others are boards.
// Everything generated goes into renders/iliad/ep1/ (not in git).
//
//   node iliad/ep1/voice.mjs                       first: the narration of the scenes that have none
//   node iliad/ep1/build.mjs --stills 6 [2,30.5]   s6-2.png ... to look at (without times: six, spread over the scene)
//   node iliad/ep1/build.mjs --render [6 7]        s6.mp4 ... silent, flat, 960x540, 24 fps; all the boards without numbers
//   node iliad/ep1/build.mjs --export [6 7]        only their folders export/s6 ..., for the 3D vase
//   $PY iliad/vase3d/film.py --film board6         s6_3d.mp4: the same on the 3D vase, which is what --join takes
//   <Blender's python> iliad/ep1/sound.py [6 7]    sound/s6.wav ... simple sound under the narration
//   node iliad/ep1/build.mjs --join                NAME.mp4 and NAME.srt, with a scene number and a clock for notes
import { spawn, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion", RENDERER = "/Users/suren/codes/bookish/tools-js/motion_render.mjs";
const OUT = path.join(ROOT, "renders", "iliad", "ep1"), FPS = 24, DRAWN = 12;      // boards are drawn at half the rate
const NAME = "ep1_rough_v20";
const BOARDS = [1, 2, 6, 8, 9, 10, 11, 12, 13, 14, 15];
const FILMS = {                                                        // finished scenes: each stands in ORDER in place of its boards, with its .srt beside it
  sword: { file: path.join(ROOT, "renders", "iliad", "ep1_sword_dev.mp4"), scenes: [[1, 0, "The sword"]] },
  wrath: { file: path.join(ROOT, "renders", "iliad", "ep1_wrath_dev.mp4"), scenes: [[2, 0, "The wrath"]] },
  arrows: { file: path.join(ROOT, "renders", "iliad", "ep1_father_shore_arrows_dev.mp4"), scenes: [[3, 0, "The father"], [4, 71.29, "The shore"], [5, 116.833, "The arrows"]] },
  assembly: { file: path.join(ROOT, "renders", "iliad", "ep1_assembly_dev.mp4"), scenes: [[6, 0, "The assembly"]] },
  hand: { file: path.join(ROOT, "renders", "iliad", "ep1_hand_dev.mp4"), scenes: [[7, 0, "The hand"]] },
  staff: { file: path.join(ROOT, "renders", "iliad", "ep1_staff_dev.mp4"), scenes: [[8, 0, "The staff"]] },
  briseis: { file: path.join(ROOT, "renders", "iliad", "ep1_briseis_dev.mp4"), scenes: [[9, 0, "Briseis"]] },
  mother: { file: path.join(ROOT, "renders", "iliad", "ep1_mother_vase_dev.mp4"), scenes: [[10, 0, "The mother"]] },      // (scene 9 ends by turning into its first picture)
  daughter: { file: path.join(ROOT, "renders", "iliad", "ep1_daughter_dev.mp4"), scenes: [[11, 0, "The daughter"]] },              // (and it begins with its last one)
  nod: { file: path.join(ROOT, "renders", "iliad", "ep1_nod_dev.mp4"), scenes: [[12, 0, "The nod"]] },
  dream: { file: path.join(ROOT, "renders", "iliad", "ep1_dream_dev.mp4"), scenes: [[13, 0, "The dream"]] },
  ships: { file: path.join(ROOT, "renders", "iliad", "ep1_ships_dev.mp4"), scenes: [[14, 0, "The ships"]] },
  stayed: { file: path.join(ROOT, "renders", "iliad", "ep1_stayed_dev.mp4"), scenes: [[15, 0, "The one who stayed"]] },
};
const ORDER = ["sword", "wrath", "arrows", "assembly", "hand", "staff", "briseis", "mother", "daughter", "nod", "dream", "ships", "stayed"];
const read = (f) => readFileSync(f, "utf8"), voice = (n) => JSON.parse(read(path.join(OUT, "voice", `s${n}.json`)));
const run = (cmd, ...a) => runFor(0, cmd, ...a);
const runFor = (limit, cmd, ...a) => new Promise((ok, fail) => {
  let err = "";
  const p = spawn(cmd, a, { stdio: ["ignore", "ignore", "pipe"], ...(limit ? { timeout: limit * 1000 } : {}) });
  p.stderr.on("data", (d) => { err += d; });
  p.on("exit", (c, stopped) => (c || stopped ? fail(new Error(`${path.basename(cmd)} ${a.slice(-4).join(" ")}: ${stopped ? `stopped after ${limit} s` : err.slice(-900)}`)) : ok()));
});
// The renderer names its file when it is written, and then waits for Chrome, which sometimes never quits: give it 5 s and close
// both (they are a process group of their own). Chrome also sometimes fails to start beside another: so, a second try.
const live = new Set(), close = (p) => { try { process.kill(-p.pid, "SIGKILL"); } catch { /* gone already */ } };
process.on("exit", () => live.forEach(close));
for (const s of ["SIGINT", "SIGTERM"]) process.on(s, () => process.exit(1));
const draw = (limit, a) => new Promise((ok, fail) => {
  let err = "", written = false;
  const p = spawn("node", [RENDERER, ...a], { stdio: ["ignore", "pipe", "pipe"], detached: true }), late = setTimeout(() => close(p), limit * 1000);
  live.add(p);
  p.stderr.on("data", (d) => { err += d; });
  p.stdout.on("data", (d) => { if (!written && /\.(mp4|png)/.test(d)) { written = true; setTimeout(() => live.has(p) && close(p), 5000); } });
  p.on("exit", (c) => { clearTimeout(late); live.delete(p); close(p); if (written) ok(); else fail(new Error(`${a.join(" ")}: ${c === null ? `not done after ${limit} s` : err.slice(-900)}`)); });
});
const render = (...a) => draw(400, a).catch(() => draw(400, a));
const made = (f) => (existsSync(f) ? statSync(f).mtimeMs : 0);
const seconds = (f) => Number(spawnSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], { encoding: "utf8" }).stdout.trim());
const pool = async (jobs, n) => { const q = [...jobs]; await Promise.all(Array.from({ length: n }, async () => { while (q.length) await q.shift()(); })); };

function assemble(n) {                                                 // a folder for each scene, so that they can be drawn side by side
  const dir = path.join(OUT, "export", `s${n}`), v = voice(n);
  mkdirSync(dir, { recursive: true });
  writeFileSync(path.join(dir, "shared.js"), read(`${KIT}/shared.js`) + "\n" + read(`${KIT}/books.js`) + "\n" + read(path.join(HERE, "people.js")) + "\n" + read(path.join(HERE, "people_fine.js")) + "\n" + read(path.join(HERE, "cast.js")) + `\nwindow.EP = ${JSON.stringify(Object.fromEntries(BOARDS.map((b) => [b, voice(b)])))};\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  writeFileSync(path.join(dir, "boards.js"), read(path.join(HERE, "boardkit.js")) + "\n" + read(path.join(HERE, "boards.js")));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = DRAWN;
  spec.scenes = [{ id: `s${n}`, name: v.title, dur: v.seconds, file: "boards.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 1));
  return dir;
}

const [what, ...rest] = process.argv.slice(2), wanted = rest.filter((a) => /^\d+$/.test(a)).map(Number);
if (what === "--stills") {
  const n = wanted[0], v = voice(n), dir = assemble(n), times = rest[1] ? rest[1].split(",") : Array.from({ length: 6 }, (_, i) => ((i + 0.5) * v.seconds / 6).toFixed(1));
  mkdirSync(path.join(OUT, "stills"), { recursive: true });
  await pool(times.map((t) => () => render(dir, "--still", t, path.join(OUT, "stills", `s${n}-${t}.png`))), 3);
} else if (what === "--export") {
  (wanted.length ? wanted : BOARDS).forEach(assemble);
} else if (what === "--render") {
  const jobs = (wanted.length ? wanted : BOARDS).flatMap((n) => {
    const dir = assemble(n), len = voice(n).seconds, k = Math.max(1, Math.round(len / 30)), cut = (i) => Math.round(len * DRAWN * i / k) / DRAWN;
    const since = Math.max(made(path.join(HERE, "boards.js")), made(path.join(HERE, "boardkit.js")), made(path.join(HERE, "cast.js")), made(path.join(HERE, "people.js")), made(path.join(HERE, "people_fine.js")), made(path.join(OUT, "voice", `s${n}.json`)));
    return Array.from({ length: k }, (_, i) => {
      const part = path.join(dir, `part${i}.mp4`), done = made(part) > since && Math.abs(seconds(part) - cut(i + 1) + cut(i)) < 0.1;      // (kept from a render that stopped halfway)
      return { n, i, k, go: async () => { if (!done) await render(dir, part, "--from", String(cut(i)), "--to", String(cut(i + 1))); } };
    });
  });
  await pool(jobs.map((j) => j.go), 4);
  for (const n of new Set(jobs.map((j) => j.n))) {
    const dir = path.join(OUT, "export", `s${n}`), k = jobs.find((j) => j.n === n).k;
    writeFileSync(path.join(dir, "parts.txt"), Array.from({ length: k }, (_, i) => `file 'part${i}.mp4'`).join("\n"));
    await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(dir, "parts.txt"), "-vf", `scale=960:540:flags=area,fps=${FPS}`, "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", path.join(OUT, `s${n}.mp4`));
    console.log(`s${n}.mp4`);
  }
} else if (what === "--join") {
  const length = (f, s = "v") => Number(spawnSync("ffprobe", ["-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f], { encoding: "utf8" }).stdout.trim());
  for (const f of Object.values(FILMS)) {
    f.seconds = length(f.file);
    const sound = length(f.file, "a");
    if (!(Math.abs(f.seconds - sound) <= 0.3)) throw new Error(`${path.basename(f.file)}: picture ${f.seconds} s, sound ${sound} s: is it still being made?`);
  }
  const order = ORDER, ins = [], v = [], a = [], marks = [], subs = [];
  const frames = (s) => Math.round(s * FPS) / FPS;
  let at = 0;
  const font = "/Users/suren/codes/bookish/tools/fonts/AlegreyaSans.ttf";
  order.forEach((n, i) => {
    const film = FILMS[n], file = film ? film.file : path.join(OUT, `s${n}_3d.mp4`), len = frames(film ? film.seconds : voice(n).seconds);
    ins.push("-i", file);
    if (!existsSync(file)) throw new Error(`no ${file}`);
    if (!film && Math.abs(seconds(file) - len) > 0.15) throw new Error(`${path.basename(file)}: ${seconds(file)} s, its narration ${len} s: draw it again (vase3d/film.py)`);
    v.push(`[${ins.filter((x) => x === "-i").length - 1}:v]scale=960:540,fps=${FPS},tpad=stop_mode=clone:stop_duration=1,trim=end=${len},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v${i}]`);
    if (film) {
      a.push(`[${ins.filter((x) => x === "-i").length - 1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end=${len},asetpts=PTS-STARTPTS[a${i}]`);
      for (const [k, start, title] of film.scenes) marks.push([at + start, `${k}  ${title}`]);
      const srt = film.file.replace(/mp4$/, "srt");
      for (const b of read(srt).trim().split(/\n\s*\n/)) { const [, when, ...text] = b.split("\n"), [x, y] = when.split(" --> ").map((s) => { const [h, m, q] = s.replace(",", ".").split(":").map(Number); return h * 3600 + m * 60 + q; }); subs.push([at + x, at + y, text.join("\n")]); }
    } else {
      const wav = path.join(OUT, "sound", `s${n}.wav`);
      if (!existsSync(wav) || statSync(wav).mtimeMs < statSync(path.join(OUT, "voice", `s${n}.json`)).mtimeMs) throw new Error(`scene ${n}: the narration is newer than its sound: run sound.py ${n}`);
      ins.push("-i", wav);
      a.push(`[${ins.filter((x) => x === "-i").length - 1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end=${len},asetpts=PTS-STARTPTS[a${i}]`);
      const x = voice(n);
      marks.push([at, `${n}  ${x.title}  (rough)`]);
      for (const c of x.cues) if (c.say) {                             // a subtitle for each sentence, in two or three pieces when it is long
        const texts = c.say.split(/(?<=[.!?])\s+/), spans = texts.length === c.sentences.length ? texts.map((s, j) => [s, ...c.sentences[j]]) : [[c.say, c.start, c.end]];
        for (const [s, from, to] of spans) {
          const bits = [""];
          for (const w of s.split(" ")) { if ((bits.at(-1) + w).length > 80) bits.push(""); bits[bits.length - 1] += (bits.at(-1) ? " " : "") + w; }
          let k = from;
          for (const b of bits) { const d = (to - from) * b.length / bits.reduce((z, y) => z + y.length, 0); subs.push([at + k, at + k + d, b]); k += d; }
        }
      }
    }
    at += len;
  });
  const stamp = (s) => new Date(Math.round(s * 1000)).toISOString().slice(11, 23).replace(".", ",");
  const srt = path.join(OUT, `${NAME}.srt`), txt = path.join(OUT, "marks.txt");
  writeFileSync(srt, subs.map(([x, y, s], i) => `${i + 1}\n${stamp(x)} --> ${stamp(y)}\n${s}\n`).join("\n"));
  const box = `fontfile=${font}:fontsize=17:fontcolor=white@0.9:box=1:boxcolor=black@0.45:boxborderw=6`;
  const tags = marks.map(([s, name], i) => `drawtext=${box}:x=16:y=14:text='${name}':enable='between(t,${s.toFixed(3)},${((marks[i + 1]?.[0] ?? at) - 0.02).toFixed(3)})'`).join(",");
  const graph = [...v, ...a, `${order.map((_, i) => `[v${i}][a${i}]`).join("")}concat=n=${order.length}:v=1:a=1[cv][s]`, `[cv]${tags},drawtext=${box}:x=w-tw-16:y=14:text='%{pts\\:hms}'[v]`].join(";\n");
  writeFileSync(txt, graph);
  await run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", ...ins, "-i", srt, "-filter_complex_script", txt, "-map", "[v]", "-map", "[s]", "-map", `${ins.length / 2}:s`, "-c:s", "mov_text", "-metadata:s:s:0", "language=eng", "-disposition:s:0", "0",
    "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", path.join(OUT, `${NAME}.mp4`));
  marks.forEach(([s, name]) => console.log(stamp(s).slice(3, 8), name));
  console.log(stamp(at).slice(3, 8), "end", path.join(OUT, `${NAME}.mp4`));
} else console.log("--stills N [t,t], --render [N ...], --export [N ...], --join");
