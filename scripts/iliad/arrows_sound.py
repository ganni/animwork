"""The sound of "The arrows" (Episode 1, scene 5), made with numpy, no recordings. On the vase sounds are few and close
(iliad/GUIDE.md): the arrows that rattle dry at every step, a bow drawn, "one clear note from the bow", what falls, and fire.
"For nine days the arrows of the god went through the army": each of the nine suns has the note of the bow again, far away.
The times are those of iliad/test/arrows/arrows.js.

    <Blender's python> scripts/iliad/arrows_sound.py        # renders/iliad/arrows/arrows_sound.wav, and _mix.wav with the voice over it
"""
import json, math, os, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "renders", "iliad", "arrows", "arrows_sound.wav")
AUDIO = os.path.join(ROOT, "iliad", "test", "audio", "ep1-s5")
cues = json.load(open(AUDIO + ".json"))["cues"]
say = lambda i: cues[i]["sentences"][0][0] + 0.4
SR, CR, FPS = 48000, 200, 24
LENGTH = int(cues[-1]["end"] * FPS) / FPS
N = int(LENGTH * SR)
T, TC = np.arange(N) / SR, np.arange(int(LENGTH * CR) + 1) / CR
rng = np.random.default_rng(8)
mix = np.zeros((N, 2))
slow = lambda e: np.interp(T, TC, e)
curve = lambda *k: np.interp(TC, [q[0] for q in k], [q[1] for q in k])
# as in arrows.js
COMES, STEP, DOWN = 4.9, 0.66, 11
LIKE, TURN, SITS, REACH, DRAW, NOTE = say(3) - 0.42, say(3) + 1.62, say(3) + 3.0, say(3) + 3.25, say(3) + 4.55, say(3) + 6.45
CAMP, DOGS, MEN, FIRE, LIT, SUNS = say(5) - 0.5, say(7) - 0.45, say(9) - 0.45, say(9) + 2.75, say(9) + 4.05, say(9) + 5.85
MULES = CAMP + 0.98, CAMP + 1.34
HOUNDS = DOGS + 0.98, DOGS + 1.28
FALLEN = [MEN + 1.0 + d for d in (0, 0.26, 0.48, 0.68, 0.90, 1.10)]


def band(x, lo, hi, slope=4):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** slope) / (1 + (f / hi) ** slope), len(x))


def noise(lo, hi, n=N):
    x = band(rng.normal(0, 1, n), lo, hi)
    return x / np.sqrt(np.mean(x ** 2))


def add(x, gain, pan=0.0, t=0.0):
    i = int(t * SR)
    if 0 <= i < N:
        x = x[:N - i] * gain
        mix[i:i + len(x), 0] += x * math.sqrt((1 - pan) / 2)
        mix[i:i + len(x), 1] += x * math.sqrt((1 + pan) / 2)


def smooth(e, seconds):
    k = np.hanning(int(seconds * CR) | 1)
    return np.convolve(np.pad(e, len(k) // 2, mode="edge"), k / k.sum(), "valid")


def puff(lo, hi, dur, rise=0.1, power=1.6):
    n = int(dur * SR)
    u = np.arange(n) / n
    return noise(lo, hi, n) * np.where(u < rise, u / rise, ((1 - u) / (1 - rise)) ** power)


def ring(dur, *partials):
    t = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t / d) for i, (f, a, d) in enumerate(partials))


def thud(f, dur):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * (f * t + f * 0.035 * (1 - np.exp(-t / 0.035)))) * np.exp(-t / (dur / 5))


def string(f, dur, bright=1.0):
    """The bowstring let go: a plucked string, its high notes dying first, a little sharp while it still swings wide."""
    t = np.arange(int(dur * SR)) / SR
    x = np.zeros(len(t))
    for h in range(1, 15):
        fh = f * h * math.sqrt(1 + 0.00035 * h * h)
        x += math.sin(math.pi * h * 0.42) / h ** (1.15 / bright) * np.sin(2 * np.pi * (fh * t + fh * 0.0009 * (1 - np.exp(-t / 0.12)))) * np.exp(-t * (0.75 + 0.42 * h) * 2.6 / dur)
    x[:240] *= np.linspace(0, 1, 240)
    return x / np.abs(x).max()


def far(x, delay=0.11, times=5):
    """The same from far off: duller, and with the hills answering."""
    y = np.zeros(len(x) + int(delay * times * 1.5 * SR))
    for k in range(times):
        i = int(delay * k * (1 + 0.13 * k) * SR)
        y[i:i + len(x)] += x * 0.55 ** k
    return band(y, 90, 900, 2)


# ---------------------------------------------------------------- the night: a low breath that comes with him
come = curve((0, 0), (1.4, 0), (4.0, 0.45), (LIKE, 0.65), (TURN, 1.5), (SITS + 0.2, 0.55), (DRAW, 0.35), (NOTE - 0.9, 0.0), (NOTE + 1.0, 0.0), (CAMP + 1, 0.35), (MEN, 0.5), (FIRE, 0.4), (FIRE + 1, 0), (99, 0))
for ch in (0, 1):
    mix[:, ch] += noise(38, 130) * slow(smooth(come * (1 + 0.25 * np.sin(2 * np.pi * TC / 3.1)), 0.4)) * 0.021
    mix[:, ch] += noise(240, 900) * slow(smooth(np.maximum(come - 0.6, 0), 0.5)) * 0.010
add(puff(180, 1500, 1.9, 0.6, 2.0), 0.021, 0.25, LIKE + 0.1)                          # it goes over the vase
sea = curve((0, 0), (SITS, 0), (CAMP, 1), (FIRE - 0.4, 1), (FIRE + 0.4, 0), (99, 0)) * (0.65 + 0.35 * np.sin(2 * np.pi * TC / 7.3))
still = curve((0, 1), (NOTE - 1.0, 1), (NOTE - 0.5, 0), (NOTE + 1.2, 0), (NOTE + 2.2, 1), (99, 1))                 # before the note there is nothing
for ch in (0, 1):
    mix[:, ch] += noise(60, 420) * slow(sea * still) * 0.0065

# ---------------------------------------------------------------- his steps, and the arrows on his shoulder
for k in range(1, 17):
    t = COMES + STEP * k
    near = 1.0 if LIKE - 4.7 < t < LIKE + 0.2 else 0.62
    pan = -0.55 + 0.055 * k if near < 1 else 0.0
    add(thud(74 if k < DOWN else 66, 0.26), 0.085 * near, pan, t)
    add(puff(220, 1500, 0.10, 0.06), 0.022 * near, pan, t)
    for j in range(rng.integers(9, 13)):                                             # light dry wood, knocking on wood and on leather
        d = 0.012 + abs(rng.normal(0, 0.085))
        f = rng.uniform(820, 1500)
        add(ring(0.09, (f, 1, 0.011), (f * 2.31, 0.75, 0.007), (f * 4.1, 0.4, 0.004)), 0.080 * near * rng.uniform(0.3, 1) * math.exp(-d * 5), pan + rng.uniform(-0.12, 0.12), t + d)
        if j % 3 == 0:
            add(puff(2400, 7000, 0.025, 0.1), 0.010 * near * math.exp(-d * 5), pan, t + d)
    if k < DOWN:                                                                     # a stone goes down before him
        for j in range(3):
            add(ring(0.05, (rng.uniform(1700, 2900), 1, 0.006)), 0.008 * near * 0.6 ** j, pan + 0.1, t + 0.16 + 0.11 * j + rng.uniform(0, 0.04))

# ---------------------------------------------------------------- the bow
add(puff(500, 3200, 0.5, 0.5), 0.010, 0, REACH)                                      # he reaches back
for d, f in ((0.60, 1250), (0.66, 1010), (0.75, 1430)):
    add(ring(0.10, (f, 1, 0.014), (f * 2.3, 0.6, 0.008)), 0.030, -0.1, REACH + d)
add(ring(0.08, (1650, 1, 0.012), (3900, 0.5, 0.006)), 0.028, 0.1, REACH + 1.24)       # the notch on the string
t = DRAW + 0.12
while t < DRAW + 1.2:                                                                # horn and wood, bending
    f = 180 + 170 * (t - DRAW)
    add(ring(0.06, (f, 1, 0.012), (f * 2.7, 0.5, 0.008), (f * 5.2, 0.25, 0.004)), 0.020 * rng.uniform(0.4, 1), 0.05, t)
    t += rng.uniform(0.035, 0.085)
A = 220.0
add(string(A, 5.2, 1.25), 0.30, 0.0, NOTE)                                           # "one clear note from the bow"
add(string(A * 2.003, 3.4, 1.0), 0.075, 0.12, NOTE)
add(far(string(A, 3.0)), 0.085, -0.25, NOTE + 0.09)
add(puff(1200, 7000, 0.35, 0.05, 2.4), 0.050, 0.35, NOTE + 0.01)
add(thud(120, 0.10), 0.07, 0, NOTE)


def flight(t, pan=0.0, gain=1.0, note=1.0):
    """An arrow that is heard to be loosed, comes over, and strikes at t."""
    add(string(A * note, 1.5, 1.05), 0.085 * gain, -0.55, t - 0.42)
    n = int(0.34 * SR)
    u = np.arange(n) / n
    add(noise(900, 5200, n) * u ** 2.2 * (1 - u ** 14), 0.052 * gain, pan - 0.35 + 0.0, t - 0.34)
    add(thud(150, 0.13), 0.16 * gain, pan, t)
    add(puff(500, 2600, 0.045, 0.04), 0.070 * gain, pan, t)


def fall(t, pan, weight):
    add(thud(58 + 14 * (1 - weight), 0.42), 0.17 * weight, pan, t)
    add(puff(70, 520, 0.30, 0.05), 0.075 * weight, pan, t)
    add(puff(900, 3600, 0.38, 0.12), 0.013 * weight, pan, t + 0.02)


for i, t in enumerate(MULES):
    flight(t, -0.25 + 0.5 * i)
    add(thud(88, 0.16), 0.075, -0.2 + 0.5 * i, t + 0.50)                              # its knees
    fall(t + 0.82, -0.25 + 0.5 * i, 1.0)
for i, t in enumerate(HOUNDS):
    flight(t, -0.15 + 0.35 * i, 0.9)
    fall(t + 0.56, -0.15 + 0.35 * i, 0.45)
for i in range(2):                                                                   # they have seen what the men have not
    for t in np.arange(DOGS + 0.06 + 0.17 * i, HOUNDS[i] - 0.06, 0.42):
        n = int(0.13 * SR)
        u = np.arange(n) / n
        f = (430 + 90 * i) * (1 + 0.35 * np.sin(np.pi * u ** 0.7))
        x = sum(np.sin(2 * np.pi * h * np.cumsum(f) / SR) / h ** 0.7 for h in range(1, 9)) + 1.4 * noise(600, 2600, n)
        add(band(x * np.sin(np.pi * u ** 0.5) ** 1.3, 420, 2400), 0.022, -0.1 + 0.3 * i, float(t))
for i, t in enumerate(FALLEN):
    flight(t, -0.35 + 0.12 * i, 0.72 + 0.04 * i, (1, 1, 0.94, 1, 1.06, 1, 0.94)[i])
    fall(t + 0.70, -0.35 + 0.12 * i, 0.8)
    if i in (2, 4):                                                                 # a shield goes down with its man
        add(ring(1.1, (412 + 30 * i, 1, 0.16), (931, 0.6, 0.11), (2050, 0.35, 0.06)), 0.030, -0.35 + 0.12 * i, t + 0.70)

# ---------------------------------------------------------------- the fires, and nine days
burn = curve((0, 0), (LIT - 0.05, 0), (LIT + 0.6, 0.45), (LIT + 1.4, 0.75), (LIT + 3.4, 1.25), (LIT + 4.8, 1.0), (LENGTH - 1.2, 0.8), (LENGTH, 0), (99, 0))
for ch in (0, 1):
    mix[:, ch] += noise(55, 340) * (0.65 + 0.35 * np.sin(2 * np.pi * (4.3 + 0.6 * ch) * T + 2 * np.sin(1.9 * T + ch))) * slow(burn) * 0.034
    mix[:, ch] += noise(500, 2400) * slow(burn) * 0.0042
t = LIT + 0.02
while t < LENGTH - 0.3:
    n = int(0.03 * SR)
    add(band(rng.normal(0, 1, n), 1200, 6500) * np.exp(-np.arange(n) / SR / rng.uniform(0.001, 0.005)), 0.19 * rng.random() ** 3, rng.uniform(-0.8, 0.8), t)
    t += rng.exponential(0.035)
add(puff(90, 700, 0.9, 0.35), 0.050, 0, LIT)                                 # the first one catches
for i in range(9):
    add(far(string(A * (0.5 if i == 8 else 1), 3.2 if i == 8 else 2.2), 0.13, 6), 0.125 - 0.006 * i + 0.05 * (i == 8), -0.6 + 0.15 * i, SUNS + 0.42 * i + 0.35)

mix *= np.minimum(1, (LENGTH - T) / 0.9)[:, None]
peak = float(np.abs(mix).max())
mix = np.tanh(mix * 2.3) / 1.02 * 0.95

# ---------------------------------------------------------------- the voice, as in father_sound.py
with wave.open(AUDIO + ".wav") as w:
    assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
    said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    up = SR // w.getframerate()
    said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
voice = np.pad(said, (0, max(0, N - len(said))))[:N]
loud = np.sqrt(np.array([np.mean(voice[int(t * SR):int(t * SR) + 2400] ** 2) if t < LENGTH - 0.05 else 0 for t in TC]))
talk, k = (loud > 0.012).astype(float), int(0.22 * CR)
talk = np.array([talk[max(i - k, 0):i + k + 1].max() for i in range(len(talk))])
duck = 10 ** (-5.0 * smooth(talk, 0.35) / 20)
full = mix * slow(duck)[:, None] + voice[:, None]
over = float(np.abs(full).max())
big = np.abs(full)
full = np.where(big > 0.8, np.sign(full) * (0.8 + 0.17 * np.tanh((big - 0.8) / 0.17)), full)


def write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


write(OUT, mix)
write(OUT.replace(".wav", "_mix.wav"), full)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
each = lambda x: " ".join(f"{db(x[i * SR:(i + 1) * SR]):.0f}" for i in range(int(LENGTH)))
print(f"SOUND {OUT}: {LENGTH:.3f} s, peak before gain {peak:.3f}, peak of the mix {over:.2f}")
print("SOUND picture each second, dB:", each(mix * slow(duck)[:, None]))
print("SOUND voice each second, dB:  ", each(voice))
