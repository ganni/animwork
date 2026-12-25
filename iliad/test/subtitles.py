"""English subtitles for Episode 1, scenes 3 and 4, as one film (join.sh), timed by the narration; --arrows: and scene 5 (film.sh).

    <Blender's python> iliad/test/subtitles.py OUT.srt [--arrows]
    <Blender's python> iliad/test/subtitles.py OUT.srt --only ep1-s7        one piece by itself, from its beginning

Each sentence's time is known (audio/ep1-s3-4.json, ep1-s5.json). A long one is split at its commas, and each part begins where the voice
is heard to pause nearest to where that part should come. A role the narrator takes is in quotation marks.
"""
import json, os, re, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts", "iliad"))
import cut

ROW, SPEED = 42, 20                                     # letters in a row, two rows at most; letters a second that can be read


def load(name):
    """The cues of a piece, and how loud its voice is every 10 ms."""
    path = os.path.join(HERE, "audio", name)
    with wave.open(path + ".wav") as w:
        hop = w.getframerate() // 100
        said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    return json.load(open(path + ".json"))["cues"], np.sqrt(np.convolve((said[:len(said) // hop * hop].reshape(-1, hop) ** 2).mean(1), np.ones(5) / 5, "same"))


first = load("ep1-s3-4")
shore = next(c["start"] for c in first[0] if c["scene"] == 4)
JOIN = int(shore * cut.FPS) / cut.FPS                   # where the shore begins in the film
BACK = JOIN + cut.BACK / cut.FPS                        # and where the vase comes back (film.sh)


def film(t):
    """Where a moment of the recording is in the film."""
    return t if t < cut.VOICE else JOIN + t - cut.VOICE


def rows(text):
    """The text in one or two rows, as even as it can be, or None if it doesn't fit."""
    if len(text) <= ROW:
        return text
    words = text.split()
    pairs = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
    pairs = [p for p in pairs if max(map(len, p)) <= ROW]
    return "\n".join(min(pairs, key=lambda p: abs(len(p[0]) - len(p[1])) - 8 * p[0].endswith((",", ".")))) if pairs else None


def split(text):
    """A sentence in parts that fit, cut at commas, as few and as even as possible."""
    bits = re.split(r"(?<=[,:;]) ", text)
    best = None
    for mask in range(1 << (len(bits) - 1)):
        parts = [bits[0]]
        for i, b in enumerate(bits[1:]):
            if mask >> i & 1:
                parts.append(b)
            else:
                parts[-1] += " " + b
        if all(rows("“" + p + "”") for p in parts):
            stray = sum(", " in p and len(p.rsplit(", ", 1)[1]) < 12 for p in parts[:-1])       # a word or two left behind by the cut
            rank = len(parts), stray, max(map(len, parts)) - min(map(len, parts))
            if best is None or rank < best[0]:
                best = rank, parts
    assert best, text
    return best[1]


def pause(loud, t, a, b):
    """The end of the quietest moment within 0.7 s of t, between a and the last sound before b (a sentence's time goes on after its last word)."""
    b = a + (np.flatnonzero(loud[int(a * 100):int(b * 100)] > 0.02)[-1] + 1) / 100
    i, j = int(max(t - 0.7, a + 0.4) * 100), int(min(t + 0.7, b - 0.4) * 100)
    k = i + int(np.argmin(loud[i:j] * (1 + 0.6 * np.abs(np.arange(i, j) / 100 - t))))
    while k < j and loud[k] < 0.02:
        k += 1
    return k / 100


subs = []                                               # [start, end, text] in the film
pieces = [(*first, film)] + ([(*load("ep1-s5"), lambda t: BACK + t)] if "--arrows" in sys.argv else [])
if "ILIAD" in os.environ and "--arrows" in sys.argv:    # the performed reading: three recordings, each with its own times (iliad/ep1/voice.mjs, retime.py)
    said, here = os.path.join(HERE, "..", "..", "renders", "iliad", "ep1", "voice", "performed"), os.path.join(os.environ["ILIAD"], "ep1", "voice")
    JOIN = int(json.load(open(os.path.join(here, "s3.json")))["seconds"] * cut.FPS) / cut.FPS
    BACK = JOIN + cut.BACK / cut.FPS
    pieces = [(*load(os.path.join(said, f"s{n}")), lambda t, at=at: at + t) for n, at in ((3, 0), (4, JOIN), (5, BACK))]
if "--only" in sys.argv:
    pieces = [(*load(sys.argv[sys.argv.index("--only") + 1]), lambda t: t)]
for c, loud, at in ((c, loud, at) for cues, loud, at in pieces for c in cues if c.get("say")):
    text = re.split(r"(?<=[.?!]) ", c["say"].replace("'", "’"))
    times = [list(s[:2]) for s in c["sentences"]]
    assert len(text) == len(times), (len(text), len(times), c["say"])
    if c["who"] != "NARRATOR":
        text[0] = "“" + text[0]
        text[-1] += "”"
    joined = []                                         # a very short sentence goes with the one after it, unless the speaker lets it sink in
    for s, (a, b) in zip(text, times):
        if joined and joined[-1][2] - joined[-1][1] < 1.3 and a - joined[-1][2] < 0.8 and rows(joined[-1][0] + " " + s):
            joined[-1] = [joined[-1][0] + " " + s, joined[-1][1], b]
        else:
            joined.append([s, a, b])
    for s, a, b in joined:
        parts, done, start = split(s), 0, a
        for i, p in enumerate(parts):
            done += len(p)
            end = b if i == len(parts) - 1 else pause(loud, a + (b - a) * done / sum(map(len, parts)), start, b)
            subs.append([at(start + 1e-6), at(end - 1e-6), rows(p)])
            start = end
for i, s in enumerate(subs):                            # each stays long enough to be read, and leaves a blink before the next
    stop = subs[i + 1][0] - 0.08 if i + 1 < len(subs) else s[1] + 1
    s[1] = min(max(s[1] + 0.25, s[0] + len(s[2]) / SPEED), stop)

stamp = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("\n".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{x}\n" for i, (a, b, x) in enumerate(subs, 1)))
fast = [(round(len(x) / (b - a)), x) for a, b, x in subs if len(x) / (b - a) > SPEED + 1]
print(f"{sys.argv[1]}: {len(subs)} subtitles, {len(fast)} faster than {SPEED} letters a second {fast or ''}")
