// Sketches for Episode 3, one picture each: "basin" (scene 4) and "oak" (scene 7). Puts them together with the user's vase kit and the people of the episodes; pen.js and test/bed/women.js go inside
// people_fine.js, so that everybody is drawn with the same pen. Out: renders/iliad/basin/ and renders/iliad/oak/ (not in git).
//
//   node iliad/test/ep3/build.mjs                       the folders that the 3D vase reads
//   $PY iliad/vase3d/film.py --stills basin 0,1 OUTDIR   (and the same for oak)
import { mkdirSync, readFileSync, writeFileSync, copyFileSync } from "node:fs";
import path from "node:path";
import { ILIAD } from "../draw.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), EP1 = path.join(HERE, "..", "..", "ep1"), KIT = "/Users/suren/codes/bookish/the-iliad/motion";
const read = (f) => readFileSync(f, "utf8"), fine = read(path.join(EP1, "people_fine.js")), end = fine.lastIndexOf("})();");
const shared = [read(`${KIT}/shared.js`), read(`${KIT}/books.js`), read(path.join(EP1, "people.js")), fine.slice(0, end) + read(path.join(HERE, "..", "bed", "women.js")) + read(path.join(HERE, "pen.js")) + fine.slice(end), ...["cast.js", "intro_figs.js", "bodies.js"].map((f) => read(path.join(EP1, f)))].join("\n");
for (const id of ["basin", "oak"]) {
  const dir = path.join(ILIAD, id, "export"), spec = JSON.parse(read(`${KIT}/books.json`));
  mkdirSync(dir, { recursive: true }); delete spec.about;
  writeFileSync(path.join(dir, "shared.js"), shared); copyFileSync(`${KIT}/base.css`, path.join(dir, "base.css"));
  writeFileSync(path.join(dir, `${id}.js`), read(path.join(HERE, "common.js")) + read(path.join(HERE, `${id}.js`)));
  spec.scenes = [{ id, name: id, dur: 3, file: `${id}.js` }];
  writeFileSync(path.join(dir, "scenes.json"), JSON.stringify(spec, null, 2));
}
