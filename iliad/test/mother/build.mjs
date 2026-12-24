// "The mother" (Episode 1, scene 10) with its middle on the vase: puts mother.js together with the user's vase kit, the
// people of the episode (iliad/ep1/people.js, people_fine.js, cast.js) and the moving bodies (intro_figs.js, bodies.js). It begins and ends with a
// picture of the 3D scene, taken from its finished frames. Everything generated goes into renders/iliad/mother/vase/ (not in git).
//
//   ~/codes/vase3d-test/venv/bin/python -I iliad/test/mother/cutout.py       first, once: Achilles cut out of the two pictures
//   node iliad/test/mother/build.mjs --stills 27,31.5,60                     vase-27.png ... to look at (flat); seconds of the whole scene
//   node iliad/test/mother/build.mjs --export                                only the export, for iliad/vase3d/film.py --film mother
import { execFileSync } from "node:child_process";
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { render } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..", "..");
const KIT = "/Users/suren/codes/bookish/the-iliad/motion", R = path.join(ROOT, "renders", "iliad", "mother"), OUT = path.join(R, "vase"), FPS = 24;
// The pictures of the 3D scene are numbered from 1. The vase begins after number IN, and ends before number OUT + 1 goes on (make.sh has them too).
export const IN = 606, LAST = 2027, OUT_PIC = 1680;
const PICS = { in: `04_near/${String(IN).padStart(4, "0")}.png`, out: `07_near/${OUT_PIC}.png` };
const read = (f) => readFileSync(f, "utf8"), CURVE = "format=gbrp,curves=all='0/0 0.20/0.135 0.45/0.43 0.70/0.755 0.88/0.94 1/1',scale=1920:1080:flags=lanczos";      // (the contrast of mother_render.sh)
const png = (...a) => "data:image/png;base64," + execFileSync("ffmpeg", ["-v", "error", ...a, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], { maxBuffer: 1 << 26 }).toString("base64");

function assemble(dir) {
  mkdirSync(dir, { recursive: true });
  const { cues } = JSON.parse(read(path.join(ROOT, "renders", "iliad", "ep1", "voice", "s10.json")));
  const pics = Object.fromEntries(Object.entries(PICS).map(([k, f]) => { const im = path.join(R, "final", f); return [k, { all: png("-i", im, "-vf", CURVE), him: png("-i", im, "-i", path.join(OUT, `mask_${k}.png`), "-filter_complex", `[0]${CURVE},format=rgba[a];[1]format=gray[m];[a][m]alphamerge`) }]; }));
  writeFileSync(path.join(dir, "shared.js"), [`${KIT}/shared.js`, `${KIT}/books.js`, ...["people.js", "people_fine.js", "cast.js", "intro_figs.js", "bodies.js"].map((f) => path.join(ROOT, "iliad", "ep1", f))].map(read).join("\n") +
    `\nwindow.CUES = ${JSON.stringify(cues.map(({ phonemes, ...c }) => c))};\nwindow.FROM = ${IN / FPS};\nwindow.PICS = ${JSON.stringify(pics)};\n`);
  writeFileSync(path.join(dir, "base.css"), read(`${KIT}/base.css`));
  copyFileSync(path.join(HERE, "mother.js"), path.join(dir, "mother.js"));
  const spec = JSON.parse(read(`${KIT}/books.json`));
  delete spec.about;
  spec.fps = FPS;
  spec.scenes = [{ id: "s10", name: "10. The mother", dur: (LAST - IN) / FPS, file: "mother.js" }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
  return dir;
}

const [what, value] = process.argv.slice(2), dir = assemble(path.join(OUT, "export"));
if (what === "--stills") {
  const ts = value.split(","), n = Math.min(4, ts.length);
  await Promise.all(Array.from({ length: n }, async (_, k) => {
    for (const t of ts.filter((_, i) => i % n === k)) await render(dir, "--still", String(Number(t) - IN / FPS), path.join(OUT, `vase-${t}.png`));
  }));
}
