// Narration for the test piece: Episode 1, scenes 3 ("The father") and 4 ("The
// shore"), in the epic narrator's voice. Spoken lines and the picture-only beats
// between them are laid on one timeline. Writes:
//   test/audio/ep1-s3-4.wav   the narration track
//   test/audio/ep1-s3-4.json  every cue with its start and end, for the animatic
//   node iliad/test/make-scene.mjs                    the timeline as the voice makes it
//   node iliad/test/make-scene.mjs --keep-times       another voice on the timeline there is: each sentence is read
//                                                     just so fast that it fits, and the pictures can stay as they are
//   node iliad/test/make-scene.mjs ep1-s5             another piece (PIECES), with files of its own
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { RATE, speak, concat, silence, wav, measure, loudTo } from "./kokoro.mjs";

const VOICE = "af_heart:0.3+am_michael:0.7"; // heart30-michael70, chosen for now 2026-12-22; before it heart30-george70 (British: "a little too AI-ish")
const SPEED = 0.85;
const TARGET_LUFS = -18.3; // what the sounds of both scenes were mixed to
const QUIET_DB = -5;     // "(very quiet)": Kokoro can't whisper, so the prayer is only set lower

// Spoken spellings for names Kokoro gets wrong. The script text stays as written.
// Checked against the phonemes Kokoro produces (printed in the .json).
const SAY = {
  Agamemnon: "Agga memnon", // otherwise "AG-ay-m-mnon"
  Achaeans: "a keeans",     // otherwise "a-CHEE-ans"
};

// say: a line, with who speaks it. pause: seconds of picture only, with what we see.
const PIECES = { "ep1-s3-4": [
  { scene: 3, pause: 3.0, picture: "The crowd of the army parts. An old man walks through the gap; behind him, the cart." },
  { scene: 3, who: "NARRATOR", say: "One day an old man walks into the camp, Chryses, a priest of Apollo, with a ransom too large to count. The Achaeans took his daughter when they sacked a town, and she was given to Agamemnon." },
  { scene: 3, pause: 1.6, picture: "He holds the staff out to all of them." },
  { scene: 3, who: "CHRYSES", say: "Kings, and all you soldiers, may the gods let you take the city of Priam, and bring you safe home. Only let me have my child back. Take what I have brought. Be afraid of Apollo." },
  { scene: 3, pause: 0.9 },
  { scene: 3, who: "NARRATOR", say: "And the whole army shouts yes. One man says no." },
  { scene: 3, pause: 2.0, picture: "Agamemnon stands. The painted crowd goes still." },
  { scene: 3, who: "AGAMEMNON", say: "Old man, don't let me find you by my ships again. Your god's staff won't help you. The girl is mine. She will grow old in my house, a long way from you, walking up and down at my loom, and coming to my bed." },
  { scene: 3, pause: 1.3 },
  { scene: 3, who: "AGAMEMNON", say: "Now go, while you can still walk." },
  { scene: 3, pause: 3.2, picture: "The priest lowers the staff. The vase stops. The camera pushes into his black shape." },
  { scene: 4, pause: 2.5, picture: "Step-off. The silhouette takes light: grey hair, a wet hem, walking away along the tide line." },
  { scene: 4, who: "NARRATOR", say: "He is afraid, and he does as he is told. He walks away in silence, along the edge of the loud sea." },
  { scene: 4, pause: 7.0, picture: "Only the waves. He walks for longer than is comfortable." },
  { scene: 4, pause: 2.5, picture: "He stops. The staff goes into the sand. His hands lift, seen from behind." },
  { scene: 4, who: "CHRYSES", quiet: true, say: "Apollo. Lord of the silver bow. If I ever put a roof on a temple for you, and you were glad of it, hear me. Let your arrows make them pay for my tears." },
  { scene: 4, pause: 3.0, picture: "The ribbons on the staff stir. Then the wind drops completely." },
  { scene: 4, who: "NARRATOR", say: "Remember him: a father with a ransom, asking for his child. There will be another, before the end." },
  { scene: 4, pause: 2.0 },
], "ep1-s5": [
  { scene: 5, pause: 2.6, picture: "Return. The old man's shape goes black, and clay comes up behind him." },
  { scene: 5, who: "NARRATOR", say: "And Apollo hears him, and comes down from the top of Olympus with rage in his heart, and the arrows rattle on his shoulder at every step." },
  { scene: 5, pause: 0.3 },
  { scene: 5, who: "NARRATOR", say: "He comes like the night." },
  { scene: 5, pause: 5.6, picture: "The night goes over the vase. He sits, away from the ships. He draws. One clear note from the bow." },
  { scene: 5, who: "NARRATOR", say: "The mules first." },
  { scene: 5, pause: 1.1 },
  { scene: 5, who: "NARRATOR", say: "Then the dogs." },
  { scene: 5, pause: 1.1 },
  { scene: 5, who: "NARRATOR", say: "Then the men." },
  { scene: 5, pause: 2.1, picture: "The men fall. One of them lies on a pile of wood, his arrow in him. Fires: one, then three, then a row with no gaps. Nine small suns go over." },
  { scene: 5, who: "NARRATOR", say: "In the camp they see no god, only a plague, and the fires for the dead." },
  { scene: 5, until: 40.7, picture: "The fires burn on, and the last suns go." },
], "ep1-s7": [
  { scene: 7, pause: 2.8, picture: "The panel from Scene 1, the same framing. This time it moves." },
  { scene: 7, who: "NARRATOR", say: "And the heart in that rough chest is split in two: cut through them all and kill him, or hold it down? And while he is still deciding, the sword is already coming out." },
  { scene: 7, pause: 4.6, picture: "The blade slides. Everyone else is frozen. Athena is painted in behind him in one stroke, and her hand closes on his hair. His head jerks back." },
  { scene: 7, pause: 1.6, picture: "He turns. Her eyes are two points of bare white." },
  { scene: 7, who: "NARRATOR", say: "The goddess Athena. No one sees her but him." },
  { scene: 7, pause: 0.35, picture: "The whole camp, pale and still, and the two of them." },
  { scene: 7, who: "ACHILLES", say: "Why are you here? To watch him insult me?" },
  { scene: 7, pause: 0.7 },
  { scene: 7, who: "ATHENA", say: "I came to stop you, if you will listen. Leave the sword. Call him anything you like. One day they will bring you gifts three times as great, because of this insult." },
  { scene: 7, pause: 0.7 },
  { scene: 7, who: "ACHILLES", say: "When a god speaks, a man has to listen, however angry he is." },
  { scene: 7, pause: 5.0, picture: "The sword goes home. One click. She is gone, and the clay where she stood is empty." },
] };
const PIECE = process.argv.slice(2).find((a) => !a.startsWith("--")) ?? "ep1-s3-4", CUES = PIECES[PIECE];
if (!CUES) throw new Error(`no piece ${PIECE}: ${Object.keys(PIECES).join(", ")}`);
const SENTENCE_GAP = 0.3; // between sentences of one line, as Sonsoo does within a paragraph

const OUT = path.join(path.dirname(new URL(import.meta.url).pathname), "audio");
mkdirSync(OUT, { recursive: true });

const KEPT = process.argv.includes("--keep-times") ? JSON.parse(readFileSync(path.join(OUT, `${PIECE}.json`), "utf8")) : null;

// The sentences of a line, each as long as it was before (the speed that does it is found in a few tries).
async function fitted(text, spans) {
  const texts = text.split(/(?<=[.!?])\s+/), out = { parts: [], phonemes: [] };
  if (texts.length !== spans.length) throw new Error(`${texts.length} sentences, ${spans.length} times: ${text}`);
  for (const [i, s] of texts.entries()) {
    const n = Math.round((spans[i][1] - spans[i][0]) * RATE);
    let speed = SPEED, best = null;
    for (let k = 0; k < 6; k++) {
      const r = await speak(s, VOICE, speed), x = r.parts[0];
      if (r.parts.length !== 1) throw new Error(`read in ${r.parts.length} parts: ${s}`);
      if (!best || Math.abs(x.length - n) < Math.abs(best.x.length - n)) best = { x, speed, phonemes: r.phonemes };
      if (Math.abs(x.length - n) < 0.03 * RATE) break;
      speed *= x.length / n;
    }
    const fit = new Float32Array(n);           // what is over or under is silence at the end
    fit.set(best.x.subarray(0, n));
    const lost = best.x.subarray(n).reduce((m, v) => Math.max(m, Math.abs(v)), 0);
    console.log(`${(best.x.length / RATE).toFixed(2)} s for ${(n / RATE).toFixed(2)} at speed ${best.speed.toFixed(3)}${lost > 0.01 ? `  CUT INTO (${lost.toFixed(3)})` : ""}  ${s.slice(0, 50)}`);
    out.parts.push(fit);
    out.phonemes.push(...best.phonemes);
  }
  return out;
}

const parts = [], cues = [];
let t = 0;
for (const [at, { until, ...cue }] of CUES.entries()) {
  if (until) {                             // a pause that lasts to a fixed moment, so that a line before it can change and the pictures stay
    cue.pause = +(until - t).toFixed(3);
    if (cue.pause <= 0) throw new Error(`the lines run past ${until} s: ${t.toFixed(2)}`);
  }
  if (cue.pause) {
    parts.push(silence(cue.pause));
    cues.push({ ...cue, start: +t.toFixed(2), end: +(t + cue.pause).toFixed(2) });
    t += cue.pause;
    continue;
  }
  let text = cue.say;
  for (const [name, spoken] of Object.entries(SAY)) text = text.replaceAll(name, spoken);
  const { parts: sentences, phonemes } = KEPT ? await fitted(text, KEPT.cues[at].sentences) : await speak(text, VOICE, SPEED);
  const gain = cue.quiet ? 10 ** (QUIET_DB / 20) : 1;
  const start = t, spans = [];
  sentences.forEach((s, i) => {
    if (i) { parts.push(silence(SENTENCE_GAP)); t += SENTENCE_GAP; }
    parts.push(s.map((x) => x * gain));
    spans.push([+t.toFixed(2), +(t + s.length / RATE).toFixed(2)]);
    t += s.length / RATE;
  });
  cues.push({ ...cue, start: +start.toFixed(2), end: +t.toFixed(2), sentences: spans, phonemes: phonemes.join(" ") });
}

const all = concat(parts);
const file = path.join(OUT, `${PIECE}.wav`);
writeFileSync(file, wav(all));
loudTo(all, file, TARGET_LUFS);
writeFileSync(file, wav(all));
writeFileSync(path.join(OUT, `${PIECE}.json`), JSON.stringify({ voice: VOICE, speed: SPEED, seconds: +t.toFixed(2), cues }, null, 2) + "\n");

const scene = (n) => cues.filter((c) => c.scene === n).reduce((s, c) => s + c.end - c.start, 0);
const mmss = (s) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;
const SCRIPT = { 3: "1:05", 4: "0:40", 5: "0:25", 7: "0:45" };
console.log([...new Set(CUES.map((c) => c.scene))].map((n) => `scene ${n} ${mmss(scene(n))} (script ${SCRIPT[n]})`).join("   "), `  total ${mmss(t)}   ${measure(file)} LUFS`);
