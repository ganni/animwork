// Narration for the test piece: Episode 1, scenes 3 ("The father") and 4 ("The
// shore"), in the epic narrator's voice. Spoken lines and the picture-only beats
// between them are laid on one timeline. Writes:
//   test/audio/ep1-s3-4.wav   the narration track
//   test/audio/ep1-s3-4.json  every cue with its start and end, for the animatic
//   node iliad/test/make-scene.mjs
import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { RATE, speak, concat, silence, wav, measure, gainTo } from "./kokoro.mjs";

const VOICE = "af_heart:0.3+bm_george:0.7"; // heart30-george70, chosen 2026-12-21
const SPEED = 0.85;
const TARGET_LUFS = -16; // speech level for online video
const QUIET_DB = -5;     // "(very quiet)": Kokoro can't whisper, so the prayer is only set lower

// Spoken spellings for names Kokoro gets wrong. The script text stays as written.
// Checked against the phonemes Kokoro produces (printed in the .json).
const SAY = {
  Agamemnon: "Agga memnon", // otherwise "AG-ay-m-mnon"
  Achaeans: "a keeans",     // otherwise "a-CHEE-ans"
};

// say: a line, with who speaks it. pause: seconds of picture only, with what we see.
const CUES = [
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
];
const SENTENCE_GAP = 0.3; // between sentences of one line, as Sonsoo does within a paragraph

const OUT = path.join(path.dirname(new URL(import.meta.url).pathname), "audio");
mkdirSync(OUT, { recursive: true });

const parts = [], cues = [];
let t = 0;
for (const cue of CUES) {
  if (cue.pause) {
    parts.push(silence(cue.pause));
    cues.push({ ...cue, start: +t.toFixed(2), end: +(t + cue.pause).toFixed(2) });
    t += cue.pause;
    continue;
  }
  let text = cue.say;
  for (const [name, spoken] of Object.entries(SAY)) text = text.replaceAll(name, spoken);
  const { parts: sentences, phonemes } = await speak(text, VOICE, SPEED);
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
const file = path.join(OUT, "ep1-s3-4.wav");
writeFileSync(file, wav(all));
gainTo(all, file, TARGET_LUFS);
writeFileSync(file, wav(all));
writeFileSync(path.join(OUT, "ep1-s3-4.json"), JSON.stringify({ voice: VOICE, speed: SPEED, seconds: +t.toFixed(2), cues }, null, 2) + "\n");

const scene = (n) => cues.filter((c) => c.scene === n).reduce((s, c) => s + c.end - c.start, 0);
const mmss = (s) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;
console.log(`scene 3 ${mmss(scene(3))} (script 1:05)   scene 4 ${mmss(scene(4))} (script 0:40)   total ${mmss(t)}   ${measure(file)} LUFS`);
