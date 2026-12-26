// Hear only the places that matter in a new cut, old beside new, each with one question. For every film, sound or picture.
//
//   node scripts/listen/listen.mjs geser/listen.json
//
// It opens a page on this Mac only. "Finished" ends it, and the answers stand beside the round: geser/listen.answers.json.
// Nothing is cut or copied: it plays the places straight out of the finished files. Paths are as seen from the folder it is started in. Needs ffmpeg.
//
// The round:  { "title": "…", "script": "geser/SCRIPT.md", "new": "renders/….m4a", "old": "renders/….m4a", "spots": [ { "id", "title", "before", "ask", "at", "epic", "ours" } ] }
//   script      its table | id | English | Монгол | … gives the Mongolian beside the English; without it there is only the English
//   epic, ours  what of the place is in the source, and what we have added; both can be missing
//   at        scenes ["f4", "f4b"], or a time "1:02-1:20"; oldAt only if the place is somewhere else in the old file; "old" can be missing
//   times     come from the file of the same name beside the recording: .txt (a reading's list of scenes) or .srt (subtitles)
// A place that was found good doesn't come back, as long as its words are the same.
import { createServer } from "node:http"; import { createReadStream, existsSync, readFileSync, statSync, writeFileSync } from "node:fs";
import path from "node:path"; import { fileURLToPath } from "node:url"; import { spawn } from "node:child_process"; import { align, duration, loudness } from "./sound.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url)), file = process.argv[2], quiet = process.argv.includes("--no-browser"), stop = (why) => { console.error(why); process.exit(1); };
if (!file) stop("Which round? node scripts/listen/listen.mjs geser/listen.json");
const round = JSON.parse(readFileSync(file, "utf8")), ANSWERS = `${file.replace(/\.json$/, "")}.answers.json`, answers = existsSync(ANSWERS) ? JSON.parse(readFileSync(ANSWERS, "utf8")) : {};
const TYPE = { ".m4a": "audio/mp4", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm" }, KINDS = round.old ? ["new", "old"] : ["new"];
const seconds = (s) => s.trim().replace(",", ".").split(":").reduce((n, x) => n * 60 + Number(x), 0), clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
for (const k of KINDS) if (!existsSync(round[k])) stop(`There is no ${round[k]}`);

/** The script's scenes: id -> { en, mn }. The first row of the table says which column is which. */
const script = new Map(); if (round.script) {
  const rows = readFileSync(round.script, "utf8").split("\n").filter((l) => l.startsWith("|")).map((l) => l.split("|").slice(1, -1).map((c) => c.trim())), head = rows.find((r) => r.includes("English") && r.includes("Монгол")); if (!head) stop(`${round.script} has no table with English and Монгол`);
  const en = head.indexOf("English"), mn = head.indexOf("Монгол"); for (const r of rows) if (/^[a-z]\d+b?$/.test(r[0])) script.set(r[0], { en: r[en], mn: r[mn] });
}
/** The Mongolian of a scene, but only while the script still says what the recording says. */
const mongolian = (x) => (script.get(x.id)?.en === x.text ? script.get(x.id).mn : undefined);
/** Everything in a recording, in order: { id, text, from, to, chapter }, from the .txt or the .srt beside it. */
async function index(media) {
  const base = media.replace(/\.\w+$/, ""), end = await duration(media); let chapter = "";
  if (existsSync(`${base}.txt`)) {
    const all = readFileSync(`${base}.txt`, "utf8").split("\n").map((l) => l.match(/^(\d+(?::\d\d)+) {2}(?:([a-z]\d+b?) {2})?(.*)$/)).filter(Boolean);
    return all.map((m, i) => { if (!m[2]) chapter = m[3]; return { id: m[2], text: /^[\d.]+( \+ [\d.]+)* s( |$)/.test(m[3]) ? (script.get(m[2])?.en ?? m[2]) : m[3], from: seconds(m[1]), to: all[i + 1] ? seconds(all[i + 1][1]) - 0.1 : end, chapter }; }).filter((x) => x.id);
  }
  if (existsSync(`${base}.srt`)) return readFileSync(`${base}.srt`, "utf8").replace(/\r/g, "").split(/\n\n+/).map((c) => c.match(/([\d:,]+) --> ([\d:,]+)[^\n]*\n([\s\S]*)/)).filter(Boolean).map((m) => ({ id: `t${Math.round(seconds(m[1]))}`, cue: true, text: m[3].trim().replace(/<[^>]+>/g, "").replace(/\n/g, " "), from: seconds(m[1]), to: seconds(m[2]), chapter }));
  return [];
}
const pieces = {}, ends = {}; for (const k of KINDS) { pieces[k] = await index(round[k]); ends[k] = await duration(round[k]); } const count = Object.fromEntries(KINDS.map((k) => [k, pieces[k].length]));
const words = (k, list) => (list ?? []).map((n) => pieces[k][n].text).join(" / ");
/** The pieces of a place, by their numbers, and what stands before and after it. */
function find(k, at) {
  if (!at || !pieces[k]) return null;
  if (typeof at !== "string") { const list = pieces[k].slice(0, count[k]).flatMap((x, n) => (at.includes(x.id) ? [n] : [])); return list.length ? { list, before: list[0] - 1, after: list.at(-1) + 1 < count[k] ? list.at(-1) + 1 : -1 } : null; }
  const [a, b] = at.split("-").map(seconds), cues = pieces[k].slice(0, count[k]).filter((x) => x.to > a + 0.2 && x.from < b - 0.2), add = (from, to, inside = []) => (to - from > 0.3 ? pieces[k].push({ from, to, text: inside.map((x) => x.text).join(" "), cues: inside }) - 1 : -1);
  const near = (p, q) => pieces[k].slice(0, count[k]).filter((x) => x.from >= p - 0.2 && x.to <= q + 0.2), p = Math.max(0, a - 8), q = Math.min(ends[k], b + 8);
  return { list: [add(a, b, cues)], before: add(p, a, near(p, a)), after: add(b, q, near(b, q)) };
}
const place = (s, at, oldAt) => ({ ...s, new: find("new", at), old: round.old ? find("old", oldAt ?? (typeof at === "string" ? null : at)) : null });
const spots = round.spots.map((s) => place({ id: s.id, title: s.title, before: s.before, ask: s.ask, epic: s.epic, ours: s.ours }, s.at, s.oldAt)); for (const s of spots) if (!s.new) stop(`${s.id}: its place isn't in ${round.new}`);
// Everything else, for those who want it: it isn't asked.
const was = new Map((pieces.old ?? []).slice(0, count.old).map((x) => [x.id, x.text])), scenes = pieces.new.slice(0, count.new).map((x) => ({ ...place({ id: `scene ${x.id}`, title: x.cue ? clock(x.from) : x.id }, [x.id]), chapter: x.chapter, changed: !!round.old && !x.cue && was.get(x.id) !== x.text }));
const items = new Map([...spots, ...scenes].map((s) => [s.id, s])), valid = (s) => (answers[s.id]?.words === words("new", s.new.list) ? answers[s.id] : null);
// Each file at an address of its own, or the browser plays what it has kept from the round before.
const address = (k) => { const s = statSync(round[k]); return `/${k}?${encodeURIComponent(path.basename(round[k]))}-${s.size}-${Math.round(s.mtimeMs)}`; };
const state = () => ({ title: round.title, media: Object.fromEntries(KINDS.map((k) => [k, { src: address(k), film: /\.(mp4|mov|webm)$/i.test(round[k]) }])), pieces: Object.fromEntries(KINDS.map((k) => [k, pieces[k].map((x) => ({ from: x.from, to: x.to, text: x.text, mn: mongolian(x) }))])), spots: spots.map((s) => ({ ...s, answer: valid(s) })), scenes: scenes.map((s) => ({ ...s, answer: valid(s) })) });
/** How loud a piece is, and when its sentences are said. Subtitles know it themselves. */
const known = new Map(); async function detail(k, n) {
  const x = pieces[k]?.[n]; if (!x) return null; const loud = await loudness(round[k], x.from, x.to), cues = x.cue ? [x] : x.cues;
  return { loud: loud.map((v) => Math.round(v * 100) / 100), lines: cues ? cues.map((c) => ({ text: c.text, half: 0, from: c.from, to: c.to })) : align(loud, x.text).map((l) => ({ ...l, from: x.from + l.from, to: x.from + l.to })) };
}

const server = createServer((req, res) => {
  const url = req.url.split("?")[0], json = (x) => { res.writeHead(200, { "content-type": "application/json", "cache-control": "no-store" }); res.end(JSON.stringify(x)); }, no = (code) => { res.writeHead(code); res.end(); };
  if (!/^(127\.0\.0\.1|localhost):\d+$/.test(req.headers.host ?? "")) return no(403);
  if (req.method === "POST") {
    if (req.headers["x-listen"] !== "1") return no(403);                                    // (another web page can't send this)
    let body = ""; req.on("data", (d) => { body += d; }); req.on("end", () => {
      if (url === "/done") { json({ ok: true }); return res.on("close", finish); }
      const { id, verdict, note, marks = [] } = JSON.parse(body), s = items.get(id); if (!s) return no(404);
      if (verdict || note || marks.length) answers[id] = { verdict, note, marks, words: words("new", s.new.list), at: new Date().toISOString() }; else delete answers[id];
      writeFileSync(ANSWERS, `${JSON.stringify(answers, null, 1)}\n`); json({ ok: true });
    }); return;
  }
  if (url === "/") { res.writeHead(200, { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" }); return res.end(readFileSync(path.join(HERE, "listen.html"))); }
  if (url === "/favicon.ico") return no(204);
  if (url === "/round") return json(state());
  const p = url.match(/^\/piece\/(new|old)\/(\d+)$/); if (p) { const key = p[1] + p[2]; if (!known.has(key)) known.set(key, detail(p[1], Number(p[2]))); return known.get(key).then((x) => (x ? json(x) : no(404)), () => { known.delete(key); no(500); }); }
  const media = KINDS.includes(url.slice(1)) ? round[url.slice(1)] : null; if (!media) return no(404);
  const size = statSync(media).size, r = /bytes=(\d*)-(\d*)/.exec(req.headers.range ?? ""), type = TYPE[path.extname(media).toLowerCase()] ?? "application/octet-stream";
  const a = r ? (r[1] ? Number(r[1]) : Math.max(0, size - Number(r[2]))) : 0, b = r?.[1] && r[2] ? Math.min(Number(r[2]), size - 1) : size - 1;
  if (a > b) { res.writeHead(416, { "content-range": `bytes */${size}` }); return res.end(); }
  res.writeHead(r ? 206 : 200, { "content-type": type, "cache-control": "no-cache", "accept-ranges": "bytes", "content-length": b - a + 1, ...(r && { "content-range": `bytes ${a}-${b}/${size}` }) });
  createReadStream(media, { start: a, end: b }).on("error", () => res.destroy()).pipe(res);
});
function finish() {
  for (const s of items.values()) {
    const x = valid(s); if (!x && !s.ask) continue; console.log(`${(x?.verdict ?? (s.ask ? "no answer" : "")).padEnd(10)} ${s.id}${s.ask ? `: ${s.title}` : ""}${x?.note ? `\n           "${x.note}"` : ""}`);
    for (const m of x?.marks ?? []) console.log(`           mark at ${clock(m.t)} (${m.which}) on "${m.line}"${m.note ? `: ${m.note}` : ""}`);
  }
  process.exit(0);
}
let port = 4747; server.on("error", (e) => { if (e.code === "EADDRINUSE" && port < 4760) server.listen(++port, "127.0.0.1"); else throw e; });
server.on("listening", () => { const at = `http://localhost:${port}/`; console.log(`${round.title}: ${at}`); if (!quiet) spawn("open", [at], { stdio: "ignore" }); });
server.listen(port, "127.0.0.1");
