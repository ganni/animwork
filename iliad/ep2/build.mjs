// Episode 2, rough cut: every scene as a board, on the flat vase or in grey (boards.js), under the narration. Goes into renders/iliad/ep2/ (not in git).
//
//   node iliad/ep1/voice.mjs --ep=2               first: the narration, renders/iliad/ep2/voice/ (the pictures take all their times from it)
//   node iliad/ep2/build.mjs --stills 4 [2,30.5]   stills/s4-2.png ... to look at (without times: six, spread over the scene)
//   node iliad/ep2/build.mjs --render [4 5]        s4.mp4 ... silent, 960x540, 24 fps (drawn at 12), without numbers all ten
//   node iliad/ep2/build.mjs --join                NAME.mp4 and NAME.srt: the whole episode, with a scene number and a clock for notes
//
// It needs only this repository, Playwright or Chrome, and ffmpeg: the vase is vase3d/ornament_kit.js with kit_here.js over it. The finished scenes
// are made with the kit in bookish, as in Episode 1. CHROME: another browser; FONTS: a folder with Forum.ttf and AlegreyaSans.ttf.
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";

const HERE = import.meta.dirname, EP1 = path.join(HERE, "..", "ep1"), OUT = path.join(HERE, "..", "..", "renders", "iliad", "ep2");
const NAME = "ep2_rough_v2", FPS = 24, DRAWN = 12, W = 960, H = 540, SCENES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const FONTS = process.env.FONTS ?? "/Users/suren/codes/bookish/tools/fonts", MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const read = (f) => readFileSync(f, "utf8"), voice = (n) => JSON.parse(read(path.join(OUT, "voice", `s${n}.json`)));
const font = (name, file) => { const f = path.join(FONTS, file); return existsSync(f) ? `@font-face{font-family:'${name}';src:url(data:font/ttf;base64,${readFileSync(f).toString("base64")})}` : ""; };
const run = (cmd, ...a) => { const p = spawnSync(cmd, a, { encoding: "utf8", maxBuffer: 1e9 }); if (p.status !== 0) throw new Error(`${cmd}: ${p.stderr.slice(-1200)}`); return p.stdout; };

function page() {
  const js = [["vase3d", "ornament_kit.js"], ["ep2", "kit_here.js"], ["ep1", "people.js"], ["ep1", "people_fine.js"], ["ep1", "cast.js"], ["ep1", "intro_figs.js"], ["ep1", "bodies.js"], ["ep2", "people.js"]].map((f) => read(path.join(HERE, "..", ...f))).join("\n;\n");
  const boards = read(path.join(EP1, "boardkit.js")) + "\n" + read(path.join(HERE, "boards.js"));
  return `<!doctype html><meta charset=utf-8><style>${font("Forum", "Forum.ttf")}${font("Alegreya Sans", "AlegreyaSans.ttf")}
html,body{margin:0;background:#17110E}#stage{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;transform-origin:0 0;--display:Forum;--sans:'Alegreya Sans'}
${read(path.join(HERE, "..", "vase3d", "ornament.css"))}
.stone{fill:var(--accent);stroke:var(--ground);stroke-width:2.4;stroke-linejoin:round}.gateway{fill:var(--ground)}
.scr *{fill:none!important;stroke:var(--ground)!important;stroke-width:1.7px!important}</style><div id=stage></div><script>${js};window.EP=${JSON.stringify(Object.fromEntries(SCENES.map((n) => [n, voice(n)])))}</script><script>{\n${boards}\n}</script>`;
}
async function browser() {
  let pw; try { pw = createRequire(import.meta.url)("playwright"); } catch { pw = createRequire("/opt/node-tools/node_modules/")("playwright"); }
  const exe = process.env.CHROME ?? (existsSync(MAC) ? MAC : undefined);
  return pw.chromium.launch(exe ? { executablePath: exe } : {});
}
async function open(b, n, w, h) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  p.on("pageerror", (e) => { throw e; });
  await p.setContent(page(), { waitUntil: "load" });
  await p.evaluate(([id, k]) => { document.getElementById("stage").style.transform = `scale(${k})`; kit.open(id); return document.fonts.ready.then(() => 1); }, ["s" + n, w / 1920]);
  return p;
}
const pool = async (jobs, n) => { const q = [...jobs]; await Promise.all(Array.from({ length: n }, async () => { while (q.length) await q.shift()(); })); };

const [what, ...rest] = process.argv.slice(2), wanted = rest.filter((a) => /^\d+$/.test(a)).map(Number);
if (what === "--stills") {
  const n = wanted[0], len = voice(n).seconds, times = rest[1] ? rest[1].split(",") : Array.from({ length: 6 }, (_, i) => ((i + 0.5) * len / 6).toFixed(1));
  mkdirSync(path.join(OUT, "stills"), { recursive: true });
  const b = await browser(), p = await open(b, n, W, H);
  for (const t of times) { await p.evaluate((x) => kit.seek(x), Number(t)); await p.screenshot({ path: path.join(OUT, "stills", `s${n}-${t}.png`) }); }
  await b.close();
} else if (what === "--render") {
  const b = await browser(), parts = (wanted.length ? wanted : SCENES).map((n) => ({ n, frames: Math.round(voice(n).seconds * DRAWN) }));
  await pool(parts.map(({ n, frames }) => async () => {
    const p = await open(b, n, W, H), film = path.join(OUT, `s${n}.mp4`), { spawn } = await import("node:child_process");
    const ff = spawn("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", String(DRAWN), "-i", "-", "-vf", `fps=${FPS}`, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", film], { stdio: ["pipe", "inherit", "inherit"] });
    const done = new Promise((ok, no) => ff.on("exit", (c) => (c ? no(new Error(`ffmpeg s${n}`)) : ok())));
    for (let i = 0; i < frames; i++) { await p.evaluate((x) => kit.seek(x), i / DRAWN); if (!ff.stdin.write(await p.screenshot({ type: "jpeg", quality: 92 }))) await new Promise((r) => ff.stdin.once("drain", r)); }
    ff.stdin.end(); await done; await p.close(); console.log(`s${n}.mp4  ${frames} pictures`);
  }), 4);
  await b.close();
} else if (what === "--join") {
  const stamp = (s) => new Date(Math.round(s * 1000)).toISOString().slice(11, 23).replace(".", ","), mute = !existsSync(path.join(OUT, "voice", "s1.wav")), ins = [], graph = [], subs = [], marks = [];
  let at = 0;
  const f = path.join(FONTS, "AlegreyaSans.ttf"), box = `${existsSync(f) ? `fontfile=${f}:` : ""}fontsize=17:fontcolor=white@0.9:box=1:boxcolor=black@0.45:boxborderw=6`;
  SCENES.forEach((n, i) => {
    const v = voice(n), film = path.join(OUT, `s${n}.mp4`), wav = path.join(OUT, "voice", `s${n}.wav`), len = Math.round(v.seconds * FPS) / FPS;
    if (!existsSync(film) || statSync(film).mtimeMs < statSync(path.join(OUT, "voice", `s${n}.json`)).mtimeMs) throw new Error(`scene ${n}: draw it first (--render ${n})`);
    ins.push("-i", film);
    graph.push(`[${ins.length / 2 - 1}:v]fps=${FPS},tpad=stop_mode=clone:stop_duration=1,trim=end=${len},setpts=PTS-STARTPTS,setsar=1[v${i}]`);
    if (!mute) { ins.push("-i", wav); graph.push(`[${ins.length / 2 - 1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end=${len},asetpts=PTS-STARTPTS[a${i}]`); }
    marks.push([at, `${n}  ${v.title}`]);
    for (const c of v.cues) if (c.say) c.say.split(/(?<=[.!?])\s+/).forEach((s, j) => {       // a subtitle for each sentence, in two or three pieces when it is long
      const [from, to] = c.sentences[j] ?? [c.start, c.end], bits = [""];
      for (const w of s.split(" ")) { if ((bits.at(-1) + w).length > 80) bits.push(""); bits[bits.length - 1] += (bits.at(-1) ? " " : "") + w; }
      let k = from; for (const x of bits) { const d = (to - from) * x.length / bits.reduce((z, y) => z + y.length, 0); subs.push([at + k, at + k + d, x]); k += d; }
    });
    at += len;
  });
  const srt = path.join(OUT, `${NAME}.srt`), script = path.join(OUT, "join.txt"), film = path.join(OUT, `${NAME}.mp4`), n = SCENES.length;
  writeFileSync(srt, subs.map(([x, y, s], i) => `${i + 1}\n${stamp(x)} --> ${stamp(y)}\n${s}\n`).join("\n"));
  const tags = marks.map(([s, name], i) => `drawtext=${box}:x=16:y=14:text='${name}':enable='between(t,${s.toFixed(3)},${((marks[i + 1]?.[0] ?? at) - 0.02).toFixed(3)})'`).join(",");
  const burn = mute ? `,subtitles=${srt}:force_style='FontName=Alegreya Sans,FontSize=15,Outline=1,MarginV=14'` : "";      // (no sound here: then the words have to be read)
  writeFileSync(script, [...graph, `${SCENES.map((_, i) => `[v${i}]${mute ? "" : `[a${i}]`}`).join("")}concat=n=${n}:v=1:a=${mute ? 0 : 1}[cv]${mute ? "" : "[s]"}`, `[cv]${tags},drawtext=${box}:x=w-tw-16:y=14:text='%{pts\\:hms}'${burn}[v]`].join(";\n"));
  run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", ...ins, "-filter_complex_script", script, "-map", "[v]", ...(mute ? [] : ["-map", "[s]", "-c:a", "aac", "-b:a", "160k"]), "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", film);
  marks.forEach(([s, name]) => console.log(stamp(s).slice(3, 8), name)); console.log(stamp(at).slice(3, 8), "end", film);
} else console.log("--stills N [t,t], --render [N ...], --join");
