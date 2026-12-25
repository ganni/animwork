"""The sound of the shore (Episode 1, scene 4), made with numpy, no recordings. Everything in it is something in the picture,
at the moment it is seen there: each breaker of sea.py as it falls and runs up the sand, the wind of chryses_real.py in its
gusts, his mantle, his feet and the staff, the ribbons. When the wind drops, all that is left is the sea.

    blender -b --factory-startup -P scripts/iliad/shore_sound.py -- [out.wav]      # renders/iliad/shore/shore_sound.wav, 48 kHz stereo,
                                                                                   # and shore_sound_mix.wav: with the voice over it
"""
import math, os, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import chryses_real as C
import cut, sea, shore

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else os.path.join(shore.ROOT, "renders", "iliad", "shore", "shore_sound.wav")
CACHE = os.path.join(shore.ROOT, "renders", "cache")
VOICE, SINCE, LOUD = os.path.join(shore.ROOT, "iliad", "test", "audio", "ep1-s3-4.wav"), cut.VOICE, 1.0      # the recording, where the scene begins in it, how loud all is
if "ILIAD" in os.environ:                               # the performed reading: a piece by itself, whose pauses are those of the picture
    VOICE, SINCE, LOUD = os.path.join(shore.ROOT, "renders", "iliad", "ep1", "voice", "performed", "s4.wav"), 0, 0.82                 # (as in iliad/ep1/sound.py)
    OUT = argv[0] if argv else os.path.join(os.environ["ILIAD"], "shore", "shore_sound.wav")
SR, CR = 48000, 200                                     # samples a second; and for what changes slowly
N = int(cut.LENGTH * SR)
T, TC = np.arange(N) / SR, np.arange(int(cut.LENGTH * CR) + 1) / CR
rng = np.random.default_rng(12)
mix = np.zeros((N, 2))
slow = lambda e: np.interp(T, TC, e)
curve = lambda *k: np.interp(TC, [q[0] for q in k], [q[1] for q in k])


def band(x, lo, hi, slope=4):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** slope) / (1 + (f / hi) ** slope), len(x))


def noise(lo, hi, n=N):
    x = band(rng.normal(0, 1, n), lo, hi)
    return x / np.sqrt(np.mean(x ** 2))


def add(x, gain, pan=0.0, t=0.0):
    """Mix in a single sound at scene time t. pan: -1 left, 1 right."""
    i = int(t * SR)
    if 0 <= i < N:
        x = x[:N - i] * gain
        mix[i:i + len(x), 0] += x * math.sqrt((1 - pan) / 2)
        mix[i:i + len(x), 1] += x * math.sqrt((1 + pan) / 2)


def smooth(e, seconds):
    k = np.hanning(int(seconds * CR) | 1)
    return np.convolve(np.pad(e, len(k) // 2, mode="edge"), k / k.sum(), "valid")


# ---------------------------------------------------------------- who hears it: from where, shot by shot
start = {n: cut.at(n, a) for n, _, a, _ in cut.CUT}
which = np.searchsorted([start[s[0]] for s in cut.CUT], TC, "right") - 1
# the sea is as far off as the camera; close on the ribbons it draws back, and so it does once the wind has gone
FROM = {"step": 0.85, "walk": 1.0, "pray": 1.0, "ribbons": 0.72, "alone": 0.66}
level = smooth(np.array([FROM[cut.CUT[i][0]] for i in which]), 0.5) * curve((0, 0), (1.3, 0), (3.4, 1), (99, 1))

# ---------------------------------------------------------------- the sea
hit = lambda a, rise, fall: np.where(a > 0, (1 - np.exp(-np.maximum(a, 0) / rise)) * np.exp(-np.maximum(a, 0) / fall), 0)
E = {k: np.zeros((len(TC), 2)) for k in ("thump", "roar", "wash", "hiss", "fizz")}
clock = cut.SEA0 + TC
for w in sea.waves():
    for x in np.arange(-24, 25, 4.0):
        before = float(np.interp(x, sea.GX, w.falls))               # it falls here this long before it reaches the beach
        y = float(np.interp(before, sea.TAU, sea.YS))
        size = w.gain * float(np.interp(x, sea.GX, w.env))
        far, pan = math.hypot(x, y + 7), 0.75 * x / math.hypot(x, y + 7)
        ear = np.array((math.sqrt((1 - pan) / 2), math.sqrt((1 + pan) / 2)))
        a, b = clock - (w.arrives - before), clock - w.arrives + 0.4 - 0.5 * float(np.interp(x, sea.GX, w.lag))
        near = size / (far / 9) ** 1.1
        E["thump"] += (hit(a, 0.05, 0.55) * near ** 1.4)[:, None] * ear
        E["roar"] += (hit(a, 0.22, 1.9) * near)[:, None] * ear
        E["wash"] += (hit(a - 0.25, 0.45, 2.3) * near)[:, None] * ear
        close = size / (math.hypot(x, 7) / 7) ** 1.3
        E["hiss"] += (hit(b, 0.55, 1.5) * close)[:, None] * ear
        E["fizz"] += (hit(b - 1.6, 0.9, 1.9) * close)[:, None] * ear
for k, p in (("thump", 1.3), ("roar", 2.4), ("wash", 2.2), ("hiss", 2.0), ("fizz", 1.6)):     # so that each wave is heard to come, and to go
    E[k] = E[k].mean() * (E[k] / E[k].mean()) ** p
print("SEA", {k: round(float(v.max()), 2) for k, v in E.items()}, flush=True)
grit = np.interp(T * 900, np.arange(int(cut.LENGTH * 900) + 2), np.maximum(rng.normal(-0.6, 1, int(cut.LENGTH * 900) + 2), 0) ** 2)     # bubbles going out
still = 1 - np.array([C.air(cut.CUT[i][2] + (t - start[cut.CUT[i][0]]) * cut.FPS, cut.CUT[i][1]) for i, t in zip(which, TC)])
for ch in (0, 1):                                           # (different in each ear, or it sits inside the head)
    s = noise(45, 240) * (0.015 + 0.004 * slow(smooth(E["roar"][:, ch], 3.0)))                # the whole sea, a long way out
    s += noise(40, 170) * slow(E["thump"][:, ch]) * 0.050
    s += noise(110, 750) * slow(E["roar"][:, ch]) * 0.030
    s += noise(500, 3200) * slow(E["wash"][:, ch]) * 0.0125
    s += noise(1300, 8500) * slow(E["hiss"][:, ch]) * 0.0085
    s += noise(2600, 11000) * grit * slow(E["fizz"][:, ch]) * 0.0036
    mix[:, ch] += s * slow(level)

# ---------------------------------------------------------------- the wind, and what it moves
g = smooth(np.array([C.gust((cut.CUT[i][2] + (t - start[cut.CUT[i][0]]) * cut.FPS) / 24) for i, t in zip(which, TC)]), 0.30)
rib = np.load(os.path.join(CACHE, "ribbons.npz"))
stir = np.interp(TC, [start["ribbons"] + (q - 528) / 24 for q in (528, 536, 546, 558, 570)], [0, 0, 1, 1, 0])
blow = np.clip(g + 0.8 * stir, 0.15, 2.6) * smooth(1 - still, 0.25) * curve((0, 0), (1.5, 0), (3.6, 1), (99, 1))
for ch in (0, 1):
    mix[:, ch] += noise(80, 300) * slow(blow) * 0.020
    mix[:, ch] += noise(320, 1150) * slow(blow) ** 1.7 * 0.0125
    mix[:, ch] += noise(1900, 6500) * slow(blow) ** 2.2 * 0.0022
phase = 2 * math.pi * np.cumsum(3.1 + 1.6 * slow(blow)) / SR
flap = np.maximum(0, np.sin(phase)) ** 5 + 0.6 * np.maximum(0, np.sin(1.73 * phase + 1)) ** 7
heavy = smooth(np.array([{"step": 1.0, "walk": 0.55, "pray": 0.75}.get(cut.CUT[i][0], 0.0) for i in which]), 0.15)
x = noise(120, 900) * flap * slow(blow ** 1.5 * heavy) * 0.019                                 # the mantle
mix += x[:, None] * np.array((0.75, 0.62))
for s in (0, 1):                                                                               # the ribbons, close: they flick
    P = rib[f"r{s}"].reshape(len(rib["frames"]), -1, 5, 3)[:, :, 2]
    v = np.linalg.norm(np.diff(P[:, 40:], axis=0), axis=2).max(1) * 24
    turn = np.abs(np.diff(v, prepend=v[0]))
    e = np.interp(TC, start["ribbons"] + np.arange(len(v)) / 24, (v / 3) ** 2 * 0.6 + turn * 0.5, left=0, right=0)
    f = 2 * math.pi * np.cumsum(10.5 + 2.5 * s + 3 * np.interp(T, TC, smooth(rng.normal(0, 1, len(TC)), 0.3) * 4)) / SR
    x = noise(650, 4600) * (0.25 + np.maximum(0, np.sin(f)) ** 6) * slow(smooth(e, 0.06)) * 0.040
    mix += x[:, None] * np.array((0.8, 0.6))


# ---------------------------------------------------------------- him: bare feet on wet sand, the staff, cloth
def puff(lo, hi, dur, rise=0.1, power=1.6):
    n = int(dur * SR)
    u = np.arange(n) / n
    return noise(lo, hi, n) * np.where(u < rise, u / rise, ((1 - u) / (1 - rise)) ** power)


def foot(t, gain, pan):
    gain *= rng.uniform(0.8, 1.15)
    add(puff(70, 330, 0.13, 0.12), gain, pan, t)
    add(puff(420, 2100, 0.16, 0.25), gain * 0.40, pan, t + 0.015)
    add(puff(500, 2600, 0.20, 0.45), gain * 0.26, pan, t + 0.17)                               # the ball of it comes down, and presses water out
    add(puff(2400, 7000, 0.24, 0.3) * np.maximum(rng.normal(0, 1, int(0.24 * SR)), 0), gain * 0.10, pan, t + 0.19)


def staff(t, gain, pan):
    add(puff(60, 260, 0.09, 0.05), gain, pan, t)
    add(puff(600, 3400, 0.11, 0.1), gain * 0.35, pan, t + 0.004)


def rustle(t, dur, gain, pan=0.0):
    n = int(dur * SR)
    am = np.convolve(np.abs(rng.normal(0, 1, n // 480 + 4)), np.hanning(5) / 2, "same")
    add(noise(380, 3400, n) * np.interp(np.arange(n) / 480, np.arange(len(am)), am) * np.sin(np.pi * np.arange(n) / n) ** 1.3, gain, pan, t)


for name, who, a, b in cut.CUT:
    if name in ("ribbons", "alone"):
        continue
    d = np.load(os.path.join(CACHE, f"chryses_{who}.npz"))
    gain = {"step": 0.050, "walk": 0.026, "pray": 0.040}[name]
    x0, x1 = (float(d["hip"][list(d["frames"]).index(q)][0]) for q in (a, b))
    pan = lambda f: 0.55 * (2 * (float(np.interp(f, d["frames"], d["hip"][:, 0])) - x0) / (x1 - x0) - 1) if name == "walk" else 0.0
    for f in d["steps"][:, 0]:
        if a < f <= b:
            foot(cut.at(name, f), gain, pan(f))
    down = d["tips"][:, 2] < 0.002
    for k in np.nonzero(down[1:] & ~down[:-1])[0] + 1:
        f = int(d["frames"][k])
        if a < f <= b and who == "walk":
            staff(cut.at(name, f), gain * 0.9, pan(f) + 0.05)
at = lambda f: cut.at("pray", f)
add(puff(60, 300, 0.16, 0.06), 0.085, 0.2, at(C.DRIVEN - 3))                                   # into the sand, a hand's breadth
add(puff(500, 4200, 0.42, 0.18, 2.2) * (0.4 + 0.6 * np.abs(rng.normal(0, 1, int(0.42 * SR)))), 0.030, 0.2, at(C.DRIVEN - 4))
rustle(at(C.LETGO + 4), 1.9, 0.0095)                                                          # his arms go up
rustle(at(C.HEAR[0]), 0.9, 0.0060)
rustle(at(C.LOWER[0] + 2), 1.7, 0.0100)                                                       # and come down

mix *= np.minimum(1, (cut.LENGTH - T) / 1.4)[:, None]
peak = float(np.abs(mix).max())
mix = np.tanh(mix * 1.7) / 1.05 * 0.72


# ---------------------------------------------------------------- the voice, and the shore under it
def write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


with wave.open(VOICE) as w:
    assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
    said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    up = SR // w.getframerate()
    said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
voice = np.zeros(N)
i = int(SINCE * SR)
n = min(len(said) - i, N)
voice[:n] = said[i:i + n]
if "ILIAD" in os.environ:
    voice *= slow(curve((0, 1), (20.5, 1), (21.2, 1.41), (99, 1.41)))      # there he prays softly, and by the loud sea it was lost: 3 dB
loud = np.sqrt(np.convolve(np.pad(voice ** 2, (0, SR // CR * len(TC) - N if SR // CR * len(TC) > N else 0))[:SR // CR * len(TC)].reshape(len(TC), -1).mean(1), np.ones(9) / 9, "same"))
talk = (loud > 0.012).astype(float)
k = int(0.35 * CR)
talk = np.array([talk[max(i - k, 0):i + k + 1].max() for i in range(len(talk))])              # it makes room just before he speaks, and stays down between words
duck = 10 ** (-7.5 * smooth(talk, 0.6) / 20)
full = (mix * slow(duck)[:, None] + voice[:, None]) * LOUD
over = float(np.abs(full).max())
if over > 0.97:
    full *= 0.97 / over
write(OUT, mix)
write(OUT.replace(".wav", "_mix.wav"), full)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
each = lambda x: " ".join(f"{db(x[i * SR:(i + 1) * SR]):.0f}" for i in range(int(cut.LENGTH)))
print(f"SOUND {OUT}: {cut.LENGTH:.2f} s, peak before gain {peak:.3f}, peak of the mix {over:.2f}")
print("SOUND shore each second, dB:     ", each(mix * slow(duck)[:, None]))
for what, a, b in (("the walk", 12.0, 18.0), ("the last shot", cut.at("alone", cut.shot("alone")[1]), cut.LENGTH - 0.25)):
    q = [db(mix[int(t * SR):int((t + 0.25) * SR)]) for t in np.arange(a, b, 0.25)]
    print(f"SOUND {what}, dB every quarter second:", " ".join(f"{v:.0f}" for v in q))
print("SOUND voice each second, dB:     ",each(voice).replace("-180", "."))
