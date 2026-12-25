"""Another reading of a scene that is drawn already. The scene keeps the times it was drawn to (its film's voice); here the two readings are laid
beside each other, sound against sound, and every moment of the film gets its place in the new one. The scene then asks for its moments through
that (when.js for the picture, Scene.now in sound.py for the sound), so that its movements keep their own speed and only begin earlier or later.

    <Blender's python> iliad/ep1/retime.py 6 [8 ...]        after  node iliad/ep1/voice.mjs --perform 6

Written to renders/iliad/performed/ep1/voice/: s6.wav, the new voice, and s6.json: the film's cues, the new length, and "when": [[film, new], ...].
With ILIAD=renders/iliad/performed the scene's build.mjs, sound script, make.sh and vase3d/film.py work in that folder, and the film is not touched.
"""
import json, os, shutil, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..", "renders", "iliad")
NEW, OUT = os.path.join(R, "ep1", "voice", "performed"), os.path.join(R, "performed", "ep1", "voice")
HOP = 0.01                                              # seconds between two looks at the sound
LEAD = 0.7                                              # what happens so shortly before a sentence belongs to it, and stays as near to it (or 0.65 of a shorter rest)


def load(path):
    with wave.open(path) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768


def shape(x, rate):
    """How the sound is coloured, every 10 ms: 13 cepstral numbers and how they change, evened out over the sentence (so: not how loud or high it is)."""
    hop, win, size = round(rate * HOP), rate // 40, 1024
    mel, back = lambda f: 2595 * np.log10(1 + f / 700), lambda m: 700 * (10 ** (m / 2595) - 1)
    x = np.pad(x, (win // 2, win))
    power = np.abs(np.fft.rfft(np.stack([x[i:i + win] for i in range(0, len(x) - win, hop)]) * np.hanning(win), size)) ** 2
    edge, f = back(np.linspace(mel(80), mel(7600), 30)), np.fft.rfftfreq(size, 1 / rate)
    bank = np.stack([np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, 1) for a, b, c in zip(edge, edge[1:], edge[2:])])
    c = np.log(power @ bank.T + 1e-7) @ np.cos(np.pi / 28 * (np.arange(28) + 0.5)[None] * np.arange(13)[:, None]).T
    even = lambda y: (y - y.mean(0)) / (y.std(0) + 1e-6)
    c = even(c)
    return np.hstack([c, 0.75 * even(np.gradient(c, axis=0))])


def beside(a, b):
    """Which moment of b is which moment of a (dynamic time warping): two rising lists of steps, and how far apart the sounds are on the way."""
    d = np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1))
    n, m = d.shape
    best, came = np.full((n + 1, m + 1), np.inf), np.zeros((n + 1, m + 1), int)
    best[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            ways = best[i - 1, j - 1] + d[i - 1, j - 1], best[i - 1, j] + 1.15 * d[i - 1, j - 1], best[i, j - 1] + 1.15 * d[i - 1, j - 1]
            came[i, j] = k = ways.index(min(ways))
            best[i, j] = ways[k]
    i, j, way = n, m, []
    while i and j:
        way.append((i - 1, j - 1))
        i, j = i - (came[i, j] != 2), j - (came[i, j] != 1)
    return np.array(way[::-1]), best[n, m] / len(way)


def thin(p, off=0.012):
    """Only the points that a straight line would miss."""
    if len(p) < 3:
        return p
    q = np.array(p)
    miss = np.abs(np.interp(q[:, 0], q[[0, -1], 0], q[[0, -1], 1]) - q[:, 1])
    k = int(miss.argmax())
    return thin(p[:k + 1], off)[:-1] + thin(p[k:], off) if miss[k] > off else [p[0], p[-1]]


def retime(n):
    film = json.loads(subprocess.run(["node", os.path.join(HERE, "film_voice.mjs"), str(n)], capture_output=True, text=True, check=True).stdout)
    now = json.load(open(os.path.join(NEW, f"s{n}.json")))
    (rate, old), (same, new) = load(film["wav"]), load(os.path.join(NEW, f"s{n}.wav"))
    assert rate == same, (rate, same)
    heard = [(a + 0.04, b - 0.12) for c in now["cues"] if c.get("say") for a, b in c["sentences"]]      # (BEFORE and AFTER in delivery.mjs)
    assert len(heard) == len(film["said"]), "the words are not the same"
    when, last, far = [[0, 0]], (0, 0), []
    for s, (a, b) in zip(film["said"], heard):
        rest, had = a - last[1], s["from"] - last[0]
        lead = min(LEAD, 0.65 * rest, 0.65 * had)
        if had > 0.1:
            when.append([s["from"] - lead, a - lead])
        cut = lambda x, p, q: x[round(p * rate):round(q * rate)]
        way, off = beside(shape(cut(old, s["from"] + film["zero"], s["to"] + film["zero"]), rate), shape(cut(new, a, b), rate))
        far.append((off, s["text"]))
        there, first = np.unique(way[:, 0], return_index=True)                                          # (one place for each moment: the middle of its steps)
        here = np.array([way[way[:, 0] == i, 1].mean() for i in there])
        here = np.convolve(np.pad(here, 3, mode="reflect", reflect_type="odd"), np.ones(7) / 7, "valid")
        line = [[s["from"], a]] + [[s["from"] + i * HOP, a + j * HOP] for i, j in zip(there, here)][5:-5] + [[s["to"], b]]
        when += thin(line)
        last = s["to"], b
    when.append([film["seconds"], now["seconds"]])
    keep = [when[0]]
    for p in when[1:]:                                                                                  # always forward
        if p[0] > keep[-1][0] + 1e-4:
            keep.append([p[0], max(p[1], keep[-1][1] + 1e-4)])
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(os.path.join(NEW, f"s{n}.wav"), os.path.join(OUT, f"s{n}.wav"))
    with open(os.path.join(OUT, f"s{n}.json"), "w", encoding="utf-8") as f:
        json.dump({"n": n, "title": now["title"], "seconds": now["seconds"], "cues": film["cues"], "when": [[round(a, 4), round(b, 4)] for a, b in keep]}, f, ensure_ascii=False)
    print(f"{n}. {now['title']}: {film['seconds']:.1f} s -> {now['seconds']:.1f} s, {len(keep)} points; farthest apart {max(far)[0]:.1f}: {max(far)[1]}")


for n in map(int, sys.argv[1:]):
    retime(n)
