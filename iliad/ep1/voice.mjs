// Rough cut: the narration of an episode, read straight from its script (screenplay/), so that a change there is a change
// here. Each scene becomes a wav and a list of cues in renders/iliad/ep1/voice/ (not in git).
//
//   node iliad/ep1/voice.mjs            every scene that is not made elsewhere (DONE), and what each comes to
//   node iliad/ep1/voice.mjs 6 7        only these
//   node iliad/ep1/voice.mjs --list     the cues as they are read from the script, without a voice
//   node iliad/ep1/voice.mjs --time     only how long it comes to, against what it is now; writes nothing
//   node iliad/ep1/voice.mjs --ep 2     Episode 2, with all of the above (what is its own: iliad/ep2/voice.json)
//   node iliad/ep1/voice.mjs --guess    without a voice: the cues alone, each sentence as long as its letters say, to draw boards by where the
//                                       voice can't run. Within about a quarter of a second for a sentence (measured on test/audio)
//
// A cue is a line (who, say, sentences: when each begins and ends) or a pause (picture: what we see meanwhile).
// A pause is as long as the script leaves room for: the scene's length less the speech, shared out by weight, and never
// under the least a picture needs. Where the speech alone is too long, the scene is longer than the script says.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..");
const args = process.argv.slice(2), EP = args.includes("--ep") ? Number(args.splice(args.indexOf("--ep"), 2)[1]) : 1, GUESS = args.includes("--guess");
const OWN = EP === 1 ? {} : JSON.parse(readFileSync(path.join(HERE, "..", `ep${EP}`, "voice.json"), "utf8"));      // script, say, hold: as SCRIPT, SAY and HOLD below
const SCRIPT = path.join(ROOT, "iliad", "screenplay", OWN.script ?? "01-the-quarrel.md");
const OUT = path.join(ROOT, "renders", "iliad", `ep${EP}`, "voice"), CACHE = path.join(OUT, "lines");
const DONE = EP === 1 ? [3, 4, 5] : [];  // these have their own narration, in iliad/test/audio
const VOICE = "af_heart:0.3+am_michael:0.7", SPEED = 0.85, SENTENCE_GAP = 0.3, LUFS = -18.3;   // as in iliad/test/make-scene.mjs
const QUIET_DB = -5;
// Spoken spellings for names the voice gets wrong; the script stays as written.
const SAY = {
  Agamemnon: "Agga memnon", Achaeans: "a keeans", Calchas: "Kalkus", Thersites: "Thur sightees", Diomedes: "Dyo meedeez", Mycenae: "My seenee",
  Briseis: "Bry seeiss", Chryseis: "Cry seeiss", Thetis: "Theetiss", Hephaestus: "Hef eestus", Salamis: "Sallamiss", Menelaus: "Mennuh layuss", Argos: "Argoss", Pylos: "Pyloss",
  Myrmidons: "Murmidons",
  "see it again": "see it, again",       // (without the comma it swallows the "it")
  ...OWN.say,
};
// A sentence whose spelling was changed after its scene had been made: it stays as long as it was (seconds), with silence at its end, so that picture and sound still fit.
const LONG = { "Go home with your ships, and be king of your Myrmidons.": 4.375, "They are the Myrmidons, the army of Achilles.": 4.025, "You will see it again.": 2.3 };
// Pauses: [weight, least, most] in seconds.
// A picture's time goes by how many things happen in it (its sentences). HOLD: pictures that need longer than that.
const picture = (text) => { const n = text.split(/[.!?](?:\s|$)/).filter((x) => x.trim()).length; return [Math.min(4, n), 0.8 + 0.9 * Math.min(4, n), 7]; };
const SILENCE = [1.5, 1.8, 5], TURN = [0.2, 0.6, 1.2], BREATH = [0.15, 0.5, 1.0];
const HOLD = OWN.hold ?? { "Patroclus gets up": 5.5, "She walks between": 6.5, "She turns her head": 3.4, "Step-off. Achilles, painted": 3.4, "Achilles, sitting on the wet": 6, "He goes on talking": 4, "It thins": 6.5, "The two of them hold still": 3.7 };

// ---------------------------------------------------------------- the script

const clean = (s) => s.replace(/`\[staging[^`]*`/g, "").replace(/\*+/g, "").replace(/\s+/g, " ").trim();

export function scenes() {
  const text = readFileSync(SCRIPT, "utf8");
  return text.split(/^## /m).slice(1).map((s) => {
    const [head, ...rest] = s.split("\n"), [, n, title] = head.match(/^(\d+)\. (.*)$/);
    const body = rest.join("\n").replace(/^---\s*$/m, "").trim(), paras = body.split(/\n(?!>)\s*\n|\n\n/);
    const [world, , length] = paras[0].split(" · ").length > 3 ? [paras[0].split(" · ")[0], 0, paras[0].split(" · ").at(-1)] : paras[0].split(" · ");
    const [m, sec] = length.trim().split(":").map(Number);
    const cues = [];
    let who = "NARRATOR", tone = "";
    const pause = (kind, picture) => {
      const last = cues.at(-1);
      if (last?.kind === "turn" || last?.kind === "breath") cues.pop();       // the picture is the pause
      cues.push({ kind, ...(picture ? { picture } : {}) });
    };
    for (const p of paras.slice(1)) {
      if (/^\*\*Keep the (first|second)/.test(p)) continue;                   // (a note to us)
      for (const block of p.split(/\n(?=>)|(?<=^>.*)\n(?!>)/m)) {
        if (block.startsWith(">")) {
          const line = clean(block.replace(/^>\s?/, ""));
          if (!line) { pause("breath"); continue; }
          cues.push({ who, say: line, ...(/very quiet/.test(tone) ? { quiet: true } : {}) });
          continue;
        }
        const sp = block.match(/\*\*(NARRATOR|AS [A-Z]+(?: [A-Z]+)*)\*\*(.*)$/s);
        const seen = clean(sp ? block.slice(0, sp.index) : block);
        const parts = seen.split("(silence)");
        parts.forEach((x, i) => {
          if (i) pause("silence", "(silence)");
          if (x.trim()) pause("picture", x.trim());
        });
        if (sp) {
          who = sp[1].replace("AS ", ""); tone = sp[2];
          if (cues.length && cues.at(-1).say) pause("turn");
        }
      }
    }
    while (["turn", "breath"].includes(cues.at(-1)?.kind)) cues.pop();
    return { n: +n, title, world: world.trim(), target: m * 60 + sec, cues };
  });
}

// ---------------------------------------------------------------- the voice

const only = args.filter((a) => /^\d+$/.test(a)).map(Number);
const mmss = (s) => `${Math.floor(Math.round(s) / 60)}:${String(Math.round(s) % 60).padStart(2, "0")}`;

if (args.includes("--list")) {
  for (const s of scenes()) {
    console.log(`\n${s.n}. ${s.title} (${s.world}, ${mmss(s.target)})`);
    s.cues.forEach((c) => console.log(c.say ? `   ${c.who}: ${c.say}` : `   [${c.kind}] ${c.picture ?? ""}`));
  }
} else if (process.argv[1] === new URL(import.meta.url).pathname) {
  const guessed = { RATE: 100, concat: (x) => new Float32Array(x.reduce((n, p) => n + p.length, 0)), silence: (s) => new Float32Array(Math.round(s * 100)), measure: () => "no voice, guessed," };
  const { RATE, speak, concat, silence, wav, measure, loudTo } = GUESS ? guessed : await import("../test/kokoro.mjs");
  mkdirSync(CACHE, { recursive: true });
  const read = async (text) => {                                              // a line is only ever spoken once
    if (GUESS) return text.split(/(?<=[.!?])\s+/).map((x) => silence(1.09 + 0.0632 * x.length + 0.142 * (x.match(/[,;:]/g) ?? []).length));
    let spoken = text;
    for (const [a, b] of Object.entries(SAY)) spoken = spoken.replaceAll(a, b);
    const f = path.join(CACHE, createHash("sha1").update(`${VOICE} ${SPEED} ${spoken}`).digest("hex").slice(0, 16) + ".json");
    if (existsSync(f)) {
      const k = JSON.parse(readFileSync(f, "utf8"));
      return k.parts.map((b) => { const u = new Uint8Array(Buffer.from(b, "base64")); return new Float32Array(u.buffer); });
    }
    const { parts } = await speak(spoken, VOICE, SPEED);
    writeFileSync(f, JSON.stringify({ text, parts: parts.map((p) => Buffer.from(p.buffer, p.byteOffset, p.byteLength).toString("base64")) }));
    return parts;
  };
  let sum = 0, planned = 0;
  for (const s of scenes()) {
    if (DONE.includes(s.n) || (only.length && !only.includes(s.n))) continue;
    for (const c of s.cues) if (c.say) {
      c.parts = await read(c.say);
      c.say.split(/(?<=[.!?])\s+/).forEach((x, i) => { if (LONG[x]) c.parts[i] = concat([c.parts[i], silence(Math.max(0, LONG[x] - c.parts[i].length / RATE))]); });
    }
    const long = (c) => c.parts.reduce((x, p) => x + p.length / RATE, 0) + SENTENCE_GAP * (c.parts.length - 1);
    const speech = s.cues.filter((c) => c.say).reduce((x, c) => x + long(c), 0);
    const rests = s.cues.filter((c) => !c.say), rule = (c) => ({ silence: SILENCE, turn: TURN, breath: BREATH })[c.kind] ?? picture(c.picture);
    const room = s.target - speech, weight = rests.reduce((x, c) => x + rule(c)[0], 0);
    for (const c of rests) {
      const [w, lo, hi] = rule(c), hold = Object.entries(HOLD).find(([k]) => c.picture?.startsWith(k))?.[1] ?? 0;
      c.pause = Math.max(hold, Math.min(hi, Math.max(lo, room * w / weight)));
    }
    const out = [], cues = [];
    let t = 0;
    if (args.includes("--time")) {
      const all = s.cues.reduce((x, c) => x + (c.parts ? long(c) : c.pause), 0), was = path.join(OUT, `s${s.n}.json`);
      console.log(`${String(s.n).padStart(2)}. ${s.title.padEnd(22)} ${mmss(all)}  (${existsSync(was) ? `now ${mmss(JSON.parse(readFileSync(was, "utf8")).seconds)}, ` : ""}script ${mmss(s.target)})`);
      sum += all; planned += s.target;
      continue;
    }
    for (const { parts, pause, kind, ...c } of s.cues) {
      const start = t;
      if (!parts) { out.push(silence(pause)); t += pause; cues.push({ ...c, kind, start, end: t }); continue; }
      const gain = c.quiet ? 10 ** (QUIET_DB / 20) : 1, sentences = [];
      parts.forEach((p, i) => {
        if (i) { out.push(silence(SENTENCE_GAP)); t += SENTENCE_GAP; }
        out.push(p.map((x) => x * gain));
        sentences.push([+t.toFixed(3), +(t + p.length / RATE).toFixed(3)]);
        t += p.length / RATE;
      });
      cues.push({ ...c, start, end: t, sentences });
    }
    cues.forEach((c) => { c.start = +c.start.toFixed(3); c.end = +c.end.toFixed(3); });
    const f = path.join(OUT, `s${s.n}.wav`), all = concat(out);
    if (!GUESS) {
      writeFileSync(f, wav(all));
      loudTo(all, f, LUFS);
      writeFileSync(f, wav(all));
    }
    writeFileSync(path.join(OUT, `s${s.n}.json`), JSON.stringify({ ...(GUESS ? { guessed: true } : {}), n: s.n, title: s.title, world: s.world, target: s.target, seconds: +t.toFixed(3), cues }, null, 1) + "\n");
    console.log(`${String(s.n).padStart(2)}. ${s.title.padEnd(22)} ${mmss(t)}  (script ${mmss(s.target)}, speech ${mmss(speech)})  ${measure(f)} LUFS`);
    sum += t; planned += s.target;
  }
  console.log(`    ${"in all".padEnd(22)} ${mmss(sum)}  (script ${mmss(planned)})`);
}
