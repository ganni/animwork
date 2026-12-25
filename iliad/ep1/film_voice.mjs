// What the voice does in the finished film of Episode 1: when each sentence is heard, in seconds from the start of its scene.
// voice.mjs --perform reads it, so that a new reading leaves every silent picture the time it has; and retime.py.
import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { heard } from "./delivery.mjs";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", ".."), AUDIO = path.join(HERE, "..", "test", "audio");
// The scenes whose film has its own recording: [file, where the scene begins in it, how long the scene is in the film] (FILMS in build.mjs).
const OWN = { 3: ["ep1-s3-4", 0, 71.3], 4: ["ep1-s3-4", 71.3, 45.53], 5: ["ep1-s5", 0, 40.7], 7: ["ep1-s7", 0, 59.175] };

function samples(file) {
  const b = readFileSync(file), at = b.indexOf("data") + 8;
  return { rate: b.readUInt32LE(24), x: new Int16Array(b.buffer.slice(b.byteOffset + at, b.byteOffset + at + b.readUInt32LE(at - 4))) };
}

// { seconds, said: [{ text, from, to, rest }], cues, wav, zero }: rest is the pause before the sentence as it was set, without the
// silence the voice itself leaves at both ends of a sentence; zero is where the scene begins in the wav.
export function filmVoice(n) {
  const [name, zero, length] = OWN[n] ?? [], file = name ? path.join(AUDIO, name) : path.join(ROOT, "renders", "iliad", "ep1", "voice", `s${n}`);
  const film = JSON.parse(readFileSync(`${file}.json`, "utf8")), { rate, x } = samples(`${file}.wav`), said = [];
  let before = 0;
  for (const c of film.cues.filter((c) => c.say && (c.scene ?? n) === n)) {
    c.say.split(/(?<=[.!?])\s+/).forEach((text, i) => {
      const [a, b] = c.sentences[i].map((t) => Math.round(t * rate)), [from, to] = heard(x.subarray(a, b), rate);
      said.push({ text, from: (a + from) / rate - (zero ?? 0), to: (a + to) / rate - (zero ?? 0), rest: c.sentences[i][0] - before });
      before = c.sentences[i][1];
    });
  }
  return { seconds: length ?? film.seconds, said, cues: film.cues, wav: `${file}.wav`, zero: zero ?? 0 };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) console.log(JSON.stringify(filmVoice(+process.argv[2])));      // for retime.py
