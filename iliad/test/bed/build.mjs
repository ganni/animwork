// "The empty bed" (Episode 3, scene 6): a sketch of one picture. Puts bed.js together with the user's vase kit and the people of the episodes;
// women.js (Andromache and her women) goes inside people_fine.js, so that they are drawn with the same pen. Out: renders/iliad/bed/ (not in git).
//
//   node iliad/test/bed/build.mjs                 only the folder that the 3D vase reads
//   node iliad/test/bed/build.mjs --stills 0,1,2  and bed-0.png ... to look at (flat)
//   then, on the 3D vase:  $PY iliad/vase3d/film.py --stills bed 0,1,2,3 renders/iliad/bed
import { mkdirSync, readFileSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";
import { ILIAD, render } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), EP1 = path.join(HERE, "..", "..", "ep1"), KIT = "/Users/suren/codes/bookish/the-iliad/motion", OUT = path.join(ILIAD, "bed"), dir = path.join(OUT, "export");
const read = (f) => readFileSync(f, "utf8"), fine = read(path.join(EP1, "people_fine.js")), end = fine.lastIndexOf("})();");
mkdirSync(dir, { recursive: true });
writeFileSync(path.join(dir, "shared.js"), [read(`${KIT}/shared.js`), read(`${KIT}/books.js`), read(path.join(EP1, "people.js")), fine.slice(0, end) + read(path.join(HERE, "women.js")) + fine.slice(end), ...["cast.js", "intro_figs.js", "bodies.js"].map((f) => read(path.join(EP1, f)))].join("\n"));
copyFileSync(`${KIT}/base.css`, path.join(dir, "base.css")); copyFileSync(path.join(HERE, "bed.js"), path.join(dir, "bed.js"));
const spec = JSON.parse(read(`${KIT}/books.json`)); delete spec.about;
spec.scenes = [{ id: "bed", name: "The empty bed", dur: 4, file: "bed.js" }];
writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));

const [what, value] = process.argv.slice(2);
if (what === "--stills") await Promise.all(value.split(",").map((t) => render(dir, "--still", t, path.join(OUT, `bed-${t}.png`))));
