// Episode 1, rough cut: the narration, read straight from the script (screenplay/01-the-quarrel.md), so that a change
// there is a change here. Each scene becomes a wav and a list of cues in renders/iliad/ep1/voice/ (not in git).
//
//   node iliad/ep1/voice.mjs            every scene that is not made elsewhere (DONE), and what each comes to
//   node iliad/ep1/voice.mjs 6 7        only these
//   node iliad/ep1/voice.mjs --list     the cues as they are read from the script, without a voice
//   node iliad/ep1/voice.mjs --time     only how long it comes to, against what it is now; writes nothing
//   node iliad/ep1/voice.mjs --ep=2     the same for another episode, into renders/iliad/ep2/voice/ (with any of the above)
//   node iliad/ep1/voice.mjs --perform  each person at their own pace, and the notes in the script followed (PART, NOTE);
//                                       into voice/performed/, beside the plain reading (with any of the above).
//                                       In Episode 1 it reads all fifteen scenes, and fits them to the finished film (fit)
//
// A cue is a line (who, say, sentences: when each begins and ends) or a pause (picture: what we see meanwhile).
// A pause is as long as the script leaves room for: the scene's length less the speech, shared out by weight, and never
// under the least a picture needs. Where the speech alone is too long, the scene is longer than the script says.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import path from "node:path";

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, "..", "..");
const MAIN = process.argv[1] === new URL(import.meta.url).pathname;                             // (others import scenes(), of Episode 1)
const EP = MAIN ? Number(process.argv.find((a) => a.startsWith("--ep="))?.slice(5) ?? 1) : 1;
const PLAYS = path.join(ROOT, "iliad", "screenplay"), SCRIPT = path.join(PLAYS, readdirSync(PLAYS).find((f) => f.startsWith(`0${EP}-`)));
const PERFORM = MAIN && process.argv.includes("--perform");
const VOICES = path.join(ROOT, "renders", "iliad", `ep${EP}`, "voice"), CACHE = path.join(VOICES, "lines"), OUT = PERFORM ? path.join(VOICES, "performed") : VOICES;
const DONE = EP === 1 && !PERFORM ? [3, 4, 5] : [];  // these have their own narration, in iliad/test/audio
const VOICE = "af_heart:0.3+am_michael:0.7", SPEED = 0.85, SENTENCE_GAP = 0.3, LUFS = -18.3;   // as in iliad/test/make-scene.mjs
const QUIET_DB = -5;
// Spoken spellings for names the voice gets wrong; the script stays as written.
const SAY = {
  Agamemnon: "Agga memnon", Achaeans: "a keeans", Calchas: "Kalkus", Thersites: "Thur sightees", Diomedes: "Dyo meedeez", Mycenae: "My seenee",
  Briseis: "Bry seeiss", Chryseis: "Cry seeiss", Thetis: "Theetiss", Hephaestus: "Hef eestus", Salamis: "Sallamiss", Menelaus: "Mennuh layuss", Argos: "Argoss", Pylos: "Pyloss",
  Myrmidons: "Murmidons", Pandarus: "Panderus", Aeneas: "a neeus", Simoisius: "Simmo eezius", Simois: "Simmowiss", Achaean: "a keean",   // (a longer name goes before the shorter one inside it)
  Andromache: "An drommakee", Atreus: "Atrius", Peleus: "Peelius", Niobe: "Nyobee",
  ...(EP === 1 && !PERFORM ? {} : { Priam: "Pryum" }),   // (Episode 1 was made with "Pree-um", in three lines)
  "see it again": "see it, again",       // (without the comma it swallows the "it")
};
// A sentence whose spelling was changed after its scene had been made: it stays as long as it was (seconds), with silence at its end, so that picture and sound still fit.
const LONG = { "Go home with your ships, and be king of your Myrmidons.": 4.375, "They are the Myrmidons, the army of Achilles.": 4.025, "You will see it again.": 2.3 };
// Pauses: [weight, least, most] in seconds.
// A picture's time goes by how many things happen in it (its sentences). HOLD: pictures that need longer than that.
const picture = (text) => { const n = text.split(/[.!?](?:\s|$)/).filter((x) => x.trim()).length; return [Math.min(4, n), 0.8 + 0.9 * Math.min(4, n), 7]; };
const SILENCE = [1.5, 1.8, 5], TURN = [0.2, 0.6, 1.2], BREATH = [0.15, 0.5, 1.0];
const HOLD = { "Patroclus gets up": 5.5, "She walks between": 6.5, "She turns her head": 3.4, "Step-off. Achilles, painted": 3.4, "Achilles, sitting on the wet": 6, "He goes on talking": 4, "It thins": 6.5, "The two of them hold still": 3.7, "He stops dead": 5.5 };

// ---------------------------------------------------------------- the performance (--perform)

// How each person speaks (GUIDE.md, "One voice"): pace, loudness in dB, the rest between two sentences in seconds, and
// pitch in semitones: small, as one teller leans into a part. Whoever isn't here speaks as the narrator does.
const PART = {
  NARRATOR: [1, 0, 0.7, 0], ACHILLES: [1.08, 0.5, 0.42, 0.4], AGAMEMNON: [0.95, 2, 0.6, -0.7], NESTOR: [0.95, -0.5, 0.75, -0.3],
  ODYSSEUS: [1.02, -0.5, 0.6, -0.3], AJAX: [0.95, 1, 0.9, -0.8], DIOMEDES: [1.07, 1, 0.4, 0.2], PATROCLUS: [0.98, -1.5, 0.65, 0.3],
  HECTOR: [1.02, 1, 0.55, -0.2], ANDROMACHE: [1, -1, 0.6, 0.8], PRIAM: [0.9, -2, 0.9, -0.5], HECUBA: [1.03, 0, 0.5, 0.5],
  HELEN: [0.97, -1, 0.7, 0.7], PARIS: [1, -1, 0.6, 0.4], ZEUS: [0.92, 1, 0.85, -0.8], HERA: [1.06, 0, 0.45, 0.7], ATHENA: [1, 0, 0.6, 0.5],
  APOLLO: [0.95, 1, 0.75, 0], THETIS: [0.93, -2, 0.85, 0.8], BRISEIS: [0.95, -2, 0.8, 0.8], PHOENIX: [0.92, -1.5, 0.8, -0.4],
  CHRYSES: [0.92, -1, 0.8, -0.4], CALCHAS: [0.98, -1, 0.65, 0.2], THERSITES: [1.08, 0, 0.42, 0.5],
};
// What a note in the script does to that: [word, pace times, dB, rest times, semitones]. All that match count.
// "(loud, then slow and quiet)" goes from the one to the other through the whole speech; "(friendly, at first)" wears off.
const NOTE = [
  [/fast|at once/, 1.08, 0, 0.75, 0.1], [/very fast/, 1.07, 0, 0.7, 0.2], [/slow/, 0.88, 0, 1.4, -0.1], [/loud|shout|shrill|terrified/, 1.02, 3, 0.85, 0.4],
  [/quiet|\blow\b|to himself/, 0.95, -4, 1.3, -0.3], [/very quiet|hardly any voice/, 0.95, -3, 1.2, -0.2],
  [/friendly|kindly|gently|warmly|pleasantly|fond|smiling/, 0.96, -1.5, 1.15, 0], [/crying/, 0.93, -2, 1.3, 0.2], [/hoarse/, 0.95, -1, 1.2, -0.3],
];
function manner(who, note) {
  let [pace, db, rest, pitch] = PART[who] ?? PART.NARRATOR;
  for (const [word, p, d, r, s] of NOTE) if (word.test(note)) { pace *= p; db += d; rest *= r; pitch += s; }
  return [pace, db, rest, pitch];
}
// The manner at each point k of a speech, from 0 to 1.
function arc(who, note) {
  const [from, to] = / at first/.test(note) ? [note, ""] : note.split(/,? then /), a = manner(who, from), b = manner(who, to ?? from);
  return (k) => a.map((x, i) => x + (b[i] - x) * k);
}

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
    let who = "NARRATOR", tone = "", speech = 0;
    const pause = (kind, picture) => {
      const last = cues.at(-1);
      if (last?.kind === "turn" || last?.kind === "breath") cues.pop();       // the picture is the pause
      cues.push({ kind, ...(picture ? { picture } : {}) });
    };
    for (const p of paras.slice(1)) {
      if (/^\*\*Keep the /.test(p)) continue;                                 // (a note to us)
      for (const block of p.split(/\n(?=>)|(?<=^>.*)\n(?!>)/m)) {
        if (block.startsWith(">")) {
          const line = clean(block.replace(/^>\s?/, ""));
          if (!line) { pause("breath"); continue; }
          cues.push({ who, say: line, ...(/very quiet/.test(tone) ? { quiet: true } : {}), ...(PERFORM ? { speech, note: tone.trim().replace(/^\(|\)$/g, "") } : {}) });
          continue;
        }
        const sp = block.match(/\*\*(NARRATOR|AS [A-Z ]+)\*\*(.*)$/s);
        const seen = clean(sp ? block.slice(0, sp.index) : block);
        const parts = seen.split("(silence)");
        parts.forEach((x, i) => {
          if (i) pause("silence", "(silence)");
          if (x.trim()) pause("picture", x.trim());
        });
        if (sp) {
          who = sp[1].replace("AS ", ""); tone = sp[2]; speech++;
          if (cues.length && cues.at(-1).say) pause("turn");
        }
      }
    }
    while (["turn", "breath"].includes(cues.at(-1)?.kind)) cues.pop();
    return { n: +n, title, world: world.trim(), target: m * 60 + sec, cues };
  });
}

// ---------------------------------------------------------------- the voice

const args = process.argv.slice(2), only = args.filter((a) => /^\d+$/.test(a)).map(Number);
const mmss = (s) => `${Math.floor(Math.round(s) / 60)}:${String(Math.round(s) % 60).padStart(2, "0")}`;

if (args.includes("--list")) {
  for (const s of scenes()) {
    console.log(`\n${s.n}. ${s.title} (${s.world}, ${mmss(s.target)})`);
    s.cues.forEach((c) => console.log(c.say ? `   ${c.who}: ${c.say}` : `   [${c.kind}] ${c.picture ?? ""}`));
  }
} else if (MAIN) {
  const { RATE, speak, concat, silence, wav, measure, loudTo } = await import("../test/kokoro.mjs");
  const { trim, pitched, effort, BEFORE, AFTER } = await import("./delivery.mjs");
  const { filmVoice } = await import("./film_voice.mjs");
  mkdirSync(CACHE, { recursive: true });
  mkdirSync(OUT, { recursive: true });
  const read = async (text, speed = SPEED) => {                               // a line is only ever spoken once
    let spoken = text;
    for (const [a, b] of Object.entries(SAY)) spoken = spoken.replaceAll(a, b);
    const f = path.join(CACHE, createHash("sha1").update(`${VOICE} ${speed} ${spoken}`).digest("hex").slice(0, 16) + ".json");
    if (existsSync(f)) {
      const k = JSON.parse(readFileSync(f, "utf8"));
      return k.parts.map((b) => { const u = new Uint8Array(Buffer.from(b, "base64")); return new Float32Array(u.buffer); });
    }
    const { parts } = await speak(spoken, VOICE, speed);
    writeFileSync(f, JSON.stringify({ text, parts: parts.map((p) => Buffer.from(p.buffer, p.byteOffset, p.byteLength).toString("base64")) }));
    return parts;
  };
  // A whole scene performed. The voice leaves about 0.4 s of silence before each sentence and 0.6 s after it: that goes,
  // so that the rests are the speaker's own. A very short sentence after a long one is a blow, and gets a longer rest.
  // most: how long each sentence may be, where the pictures don't wait for it (LOCK); one that is longer is spoken quicker.
  const perform = async (cues, most = []) => {
    let nth = 0;
    for (const id of new Set(cues.filter((c) => c.say).map((c) => c.speech))) {
      const lines = cues.filter((c) => c.speech === id), all = lines.flatMap((c) => c.say.split(/(?<=[.!?])\s+/).map((text) => ({ c, text })));
      const at = arc(lines[0].who, lines[0].note), words = (x) => x.split(" ").length;
      for (const c of lines) { c.parts = []; c.plain = []; c.rests = []; }
      for (const [i, { c, text }] of all.entries()) {
        const [pace, db, rest, pitch] = at(all.length > 1 ? i / (all.length - 1) : 0), up = 2 ** (pitch / 12);
        const spoken = async (quicker) => concat((await read(text, +(SPEED * pace * quicker / up).toFixed(3))).map((p) => trim(p, RATE)));
        const long = most[nth++] ?? Infinity;
        let raw = await spoken(1);
        for (let k = 1; raw.length / up / RATE > long && k < 1.3;) raw = await spoken(k = Math.max(k + 0.02, k * raw.length / up / RATE / long));
        const blow = i && words(text) <= 4 && words(all[i - 1].text) >= 10 ? 1.5 : 1;
        c.plain.push(pitched(raw, up));
        c.parts.push(effort(c.plain.at(-1), db, RATE));
        c.rests.push(rest * blow);
      }
    }
    cues.forEach((c, i) => { if (c.kind === "breath") c.pause = 1.7 * cues[i + 1].rests[0]; });
  };
  // Episode 1 performed: its pictures are there already. Whatever is silent in the film for the sake of a picture stays as long
  // as it is, from the last sound to the next; the rests inside the talk become the speakers' own.
  // LOCK: in the 3D scenes every sentence begins when it begins in the film, so that they needn't be rendered again.
  // BEAT: the rest after a sentence that has to sink in, and whose picture needs a moment to be seen.
  const BEAT = { "There are mountains between us, all those shadowy mountains, and a whole sea, roaring.": 0.8, "We came for you, dog-face, for you and your brother.": 0.85,
    "I fought for her, and the army gave her to me.": 0.8, "I'm going home.": 1.1 };
  const LOCK = [4, 10], REST = 0.6;                                          // (and at least so much rest between two sentences there)
  const places = (n) => { const { said } = filmVoice(n); return said.map((x, i) => (said[i + 1] ? said[i + 1].from - x.from - REST : Infinity)); };
  const fit = (s) => {
    const { seconds, said } = filmVoice(s.n), locked = LOCK.includes(s.n), share = (waits, all) => {
      const w = waits.map((c) => (({ silence: SILENCE, turn: TURN, breath: BREATH })[c.kind] ?? picture(c.picture))[0]), sum = w.reduce((x, y) => x + y, 0);
      waits.forEach((c, i) => { c.pause = Math.max(0.01, all * w[i] / sum); });
    };
    let k = 0, t = 0, waits = [];
    for (const c of s.cues) {
      if (!c.say) { waits.push(c); continue; }
      c.say.split(/(?<=[.!?])\s+/).forEach((text, i) => {
        const now = said[k], last = said[k - 1];
        if (now?.text !== text) throw new Error(`scene ${s.n}: the script says "${text}", the film "${now?.text}"`);
        const film = last ? now.from - last.to - BEFORE - AFTER : now.from - BEFORE, own = Math.max(c.rests[i], (i && BEAT[last.text]) || 0);
        const seen = i ? now.rest > SENTENCE_GAP + 0.15 : !last || waits.some((x) => x.kind === "picture" || x.kind === "silence");
        let rest = seen ? Math.max(film, i ? own : 0) : i ? own : waits[0].kind === "breath" ? 1.7 * own : Math.max(TURN[1], 1.4 * own);
        if (locked) {
          rest = now.from - BEFORE - t;
          if (rest < 0.15) console.log(`    scene ${s.n}: ${(0.15 - rest).toFixed(2)} s too late for "${text}"`);
          rest = Math.max(0.15, rest);
        }
        if (i) c.rests[i] = rest; else share(waits, rest);
        t += rest + c.parts[i].length / RATE;
        k++;
      });
      waits = [];
    }
    if (!waits.length) s.cues.push(waits[0] = { kind: "silence", picture: "(the film goes on)" });
    share(waits, locked ? seconds - t : seconds - said.at(-1).to - AFTER);
    s.film = seconds;
  };
  let sum = 0, planned = 0;
  for (const s of scenes()) {
    if (DONE.includes(s.n) || (only.length && !only.includes(s.n))) continue;
    if (PERFORM) { await perform(s.cues, EP === 1 && LOCK.includes(s.n) ? places(s.n) : []); if (EP === 1) fit(s); }
    else for (const c of s.cues) if (c.say) {
      c.parts = await read(c.say);
      c.say.split(/(?<=[.!?])\s+/).forEach((x, i) => { if (LONG[x]) c.parts[i] = concat([c.parts[i], silence(Math.max(0, LONG[x] - c.parts[i].length / RATE))]); });
    }
    const gap = (c, i) => (i ? c.rests?.[i] ?? SENTENCE_GAP : 0);
    const long = (c) => c.parts.reduce((x, p, i) => x + gap(c, i) + p.length / RATE, 0);
    const speech = s.cues.filter((c) => c.say).reduce((x, c) => x + long(c), 0);
    const rests = s.cues.filter((c) => !c.say && !c.pause), rule = (c) => ({ silence: SILENCE, turn: TURN, breath: BREATH })[c.kind] ?? picture(c.picture);
    const room = s.target - speech, weight = rests.reduce((x, c) => x + rule(c)[0], 0);
    for (const c of rests) {
      const [w, lo, hi] = rule(c), hold = Object.entries(HOLD).find(([k]) => c.picture?.startsWith(k))?.[1] ?? 0;
      c.pause = Math.max(hold, Math.min(PERFORM && c.kind === "picture" ? lo + 1 : hi, Math.max(lo, room * w / weight)));   // (performed: the time saved doesn't go into the pictures)
    }
    const out = [], cues = [];
    let t = 0;
    if (args.includes("--time")) {
      const all = s.cues.reduce((x, c) => x + (c.parts ? long(c) : c.pause), 0), was = path.join(OUT, `s${s.n}.json`);
      console.log(`${String(s.n).padStart(2)}. ${s.title.padEnd(22)} ${mmss(all)}  (${existsSync(was) ? `now ${mmss(JSON.parse(readFileSync(was, "utf8")).seconds)}, ` : ""}script ${mmss(s.target)})`);
      sum += all; planned += s.target;
      continue;
    }
    const plain = s.cues.flatMap((c) => c.plain ?? []);
    for (const { parts, rests, plain: _, pause, kind, speech, note, ...c } of s.cues) {
      const start = t;
      if (!parts) { out.push(silence(pause)); t += pause; cues.push({ ...c, kind, start, end: t }); continue; }
      const gain = c.quiet && !PERFORM ? 10 ** (QUIET_DB / 20) : 1, sentences = [];
      parts.forEach((p, i) => {
        const g = gap({ rests }, i);
        if (g) { out.push(silence(g)); t += g; }
        out.push(p.map((x) => x * gain));
        sentences.push([+t.toFixed(3), +(t + p.length / RATE).toFixed(3)]);
        t += p.length / RATE;
      });
      cues.push({ ...c, start, end: t, sentences });
    }
    cues.forEach((c) => { c.start = +c.start.toFixed(3); c.end = +c.end.toFixed(3); });
    const f = path.join(OUT, `s${s.n}.wav`), all = concat(out);
    writeFileSync(f, wav(plain.length ? concat(plain) : all));                 // (performed: levelled by the voice before it is raised or lowered, so that a quiet scene stays quiet)
    loudTo(all, f, LUFS);
    writeFileSync(f, wav(all));
    writeFileSync(path.join(OUT, `s${s.n}.json`), JSON.stringify({ n: s.n, title: s.title, world: s.world, target: s.target, seconds: +t.toFixed(3), cues }, null, 1) + "\n");
    console.log(`${String(s.n).padStart(2)}. ${s.title.padEnd(22)} ${mmss(t)}  (${s.film ? `film ${mmss(s.film)}, ` : ""}script ${mmss(s.target)}, speech ${mmss(speech)})  ${measure(f)} LUFS`);
    sum += t; planned += s.target;
  }
  console.log(`    ${"in all".padEnd(22)} ${mmss(sum)}  (script ${mmss(planned)})`);
}
