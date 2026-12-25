"""The sound of "Briseis" (Episode 1, scene 9), made with numpy, no recordings. Little of it, and near: two men's feet and two staffs on
sand, slower and slower; a stool; a curtain of a door; a hand let go. When she looks back there is almost nothing; then he is alone,
and the sea comes, and grows until it is the sea of scene 10. The times and the walk are those of iliad/test/briseis/briseis.js.

    <Blender's python> scripts/iliad/briseis_sound.py     # renders/iliad/briseis/vase/briseis_sound.wav, and _mix.wav with the voice over it
"""
import math, os, wave
import numpy as np
from reading import R, Reading

OUT = os.path.join(R, "briseis", "vase", "briseis_sound.wav")
words = Reading(9)
cues = words.cues
say = lambda i, j=0: cues[i]["sentences"][j][0] + 0.42
at = lambda i: cues[i]["start"]
SR, CR, FPS = 48000, 200, 24
LENGTH = int((words.seconds or cues[-1]["end"]) * FPS) / FPS
N = int(LENGTH * SR)
T, TC = np.arange(N) / SR, np.arange(int(LENGTH * CR) + 1) / CR
rng = np.random.default_rng(9)
mix = np.zeros((N, 2))
slow = lambda e: np.interp(T, TC, e)
curve = lambda *k: np.interp(TC, [q[0] for q in k], [q[1] for q in k])
# as in briseis.js
ARM, BOW, SET, NEAR, UNWILLING = 0.5, 1.3, 2.5, say(1, 1) - 0.15, say(1, 2) - 0.15
YARD, STAND, SHAME, SEES, COME = say(1, 2) + 1.65, say(1, 2) + 3.2, say(1, 2) + 4.15, say(1, 2) + 5.45, say(3) - 0.2
RISE, GOES, DARK, LEAD, LET = say(3, 2) + 1.15, say(3, 2) + 1.95, at(4) + 0.25, at(4) + 2.75, at(4) + 4.65
OFF, HANDS, WHOLE, HER, LOOK, EDGE, ALONE, SEA, WET = at(5), at(5) + 1.45, at(5) + 3.0, say(6) - 0.2, at(7) + 0.25, at(7) + 0.85, at(8), at(9), at(9) + 1.5
(ARM, BOW, SET, NEAR, UNWILLING, YARD, STAND, SHAME, SEES, COME, RISE, GOES, DARK, LEAD, LET, OFF, HANDS, WHOLE, HER, LOOK, EDGE, ALONE, SEA, WET) = words.now(
    ARM, BOW, SET, NEAR, UNWILLING, YARD, STAND, SHAME, SEES, COME, RISE, GOES, DARK, LEAD, LET, OFF, HANDS, WHOLE, HER, LOOK, EDGE, ALONE, SEA, WET)
STEP, SPEED, WAY = 82, 84, 14 * 82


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


def thud(f, dur):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * (f * t + f * 0.035 * (1 - np.exp(-t / 0.035)))) * np.exp(-t / (dur / 5))


def glide(p, e):
    p = np.clip(p, 0, 1)
    return np.where(p < e, p * p / (2 * e * (1 - e)), np.where(p > 1 - e, 1 - (1 - p) ** 2 / (2 * e * (1 - e)), (p - e / 2) / (1 - e)))


def steps(way, t0, t1, every=STEP, first=1.0):
    """When a man who has gone way(t) puts a foot down."""
    t = np.arange(t0, t1, 0.002)
    d = way(t) / every
    return [float(t[i]) for i in np.nonzero(np.floor(d[1:] - first + 1) > np.floor(d[:-1] - first + 1))[0]]


def tread(t, gain, pan):                                                              # a bare or sandalled foot on sand
    g = gain * rng.uniform(0.8, 1.15)
    add(thud(70 + 8 * rng.random(), 0.14), 0.060 * g, pan, t)
    add(puff(350, 2300, 0.16, 0.12), 0.030 * g, pan, t - 0.01)
    add(puff(900, 4200, 0.20, 0.5), 0.010 * g, pan, t + 0.10)


def staff(t, gain, pan):
    add(thud(118, 0.13), 0.055 * gain, pan, t)
    add(puff(500, 2600, 0.05, 0.05), 0.020 * gain, pan, t)


def cloth(t, dur, gain, pan=0.0):
    add(puff(700, 4800, dur, 0.4, 1.2), 0.013 * gain, pan, t)


# ---------------------------------------------------------------- the sea: far, then hardly there, then everything
near = smooth(curve((0, 0), (0.8, 0.8), (SET, 1), (YARD, 0.62), (COME, 0.5), (DARK, 0.42), (OFF, 0.5), (WHOLE, 0.72), (LOOK, 0.5), (EDGE, 0.16), (ALONE - 0.1, 0.16), (ALONE + 0.9, 0.42), (SEA, 0.9), (WET, 1.7), (LENGTH, 3.4)), 0.5)
swell = 0.62 + 0.38 * np.sin(2 * np.pi * (T - LENGTH) / 7.3 + 1.2)                 # a wave is coming in where scene 10 begins
for ch in (0, 1):
    mix[:, ch] += noise(60, 420) * swell * slow(near) * 0.0120
    mix[:, ch] += noise(500, 2600) * swell ** 3 * slow(near) * 0.0026
    mix[:, ch] += noise(900, 6000) * slow(near) * np.interp(T, [0, WET - 0.4, LENGTH], [0, 0, 1]) * (0.6 + 0.4 * np.sin(2 * np.pi * T / 2.9 + ch)) * 0.0040          # near water, when it is wet

# ---------------------------------------------------------------- the heralds
for i in (0, 1):
    pan, g = -0.12 + 0.2 * i, 1.0 - 0.2 * i
    q = lambda t: glide((t - 0.22 * i - SET) / (STAND - SET), 0.07)
    for t in steps(lambda t: WAY * q(t) * (1.4 - 0.4 * q(t)), SET, STAND + 0.4):
        tread(t, g * (1.0 if t < NEAR else 1.25), pan if t < YARD else 0.4 + 0.1 * i)
    for t in steps(lambda t: WAY * q(t) * (1.4 - 0.4 * q(t)), SET, STAND + 0.4, 164, 0.8 + 0.25 * i):
        staff(t, g, pan if t < YARD else 0.4 + 0.1 * i)
    a = COME + 0.7 + 0.2 * i
    for t in steps(lambda t: 2 * STEP * glide((t - a) / 1.9, 0.2), a, a + 2.0) + [a + 1.85]:
        tread(t, g, 0.35)
    staff(a + 0.95, g, 0.35)
    cloth(BOW + 0.12 * i, 0.55, 1.2, pan)                                              # they bow, and turn round
    cloth(SET - 0.15 + 0.14 * i, 0.40, 1.5, pan)
    cloth(SHAME - 0.1 + 0.3 * i, 0.6, 0.5, 0.05)
cloth(ARM, 0.6, 0.8, 0.35)

# ---------------------------------------------------------------- Patroclus: up, to the door, into the dark; and out of it with her
cloth(RISE, 0.6, 1.1, -0.1)
way = lambda t: 4 * STEP * glide((t - GOES) / (DARK + 0.2 - GOES), 0.15)
for k, t in enumerate(steps(way, GOES, DARK + 0.3)):
    tread(t, 1.15 - 0.15 * k, -0.05 - 0.05 * k)
for k, t in enumerate((DARK + 0.55, DARK + 0.95)):                                     # two more, inside
    add(thud(62, 0.18), 0.030 - 0.010 * k, -0.15, t)
out = lambda t: 3 * STEP * glide((t - LEAD + 0.65) / (LET + 0.5 - LEAD), 0.2)
for t in steps(out, LEAD - 0.6, LET - 0.1):
    tread(t, 0.9, 0.05)
for t in steps(lambda t: 136 * glide((t - LEAD) / (LET - 0.15 - LEAD), 0.2), LEAD, LET - 0.1, 62):
    tread(t, 0.45, -0.1)
    cloth(t - 0.1, 0.45, 0.9, -0.1)
cloth(LET + 0.1, 0.45, 0.9, 0.0)                                                       # the hand that lets go; and hers that comes down
cloth(LET + 0.6, 0.5, 0.6, -0.1)

# ---------------------------------------------------------------- the three go. On his hands one hears them pass out of the picture; at her look they stop being heard
loud = lambda t: float(np.interp(t, [OFF, HANDS, HANDS + 0.1, WHOLE, HER, LOOK, EDGE, ALONE], [1.0, 0.9, 0.55, 0.40, 0.75, 0.5, 0.12, 0.0]))
side = lambda t: 0.0 if t < HANDS or t > WHOLE else 0.5
for who, every, first, g in ((0, STEP, 1.0, 0.8), (1, STEP, 0.55, 0.8), (2, 62, 0.8, 0.4)):
    for t in steps(lambda t: SPEED * (t - OFF), OFF, ALONE - 0.1, every, first):
        tread(t, g * loud(t), side(t) + (0.15, -0.15, 0)[who])
        if who == 2:
            cloth(t - 0.1, 0.5, 0.9 * loud(t), side(t))
for t in steps(lambda t: SPEED * (t - OFF), OFF, ALONE - 0.1, 164, 0.7):
    staff(t, 0.8 * loud(t), side(t) + 0.1)
add(puff(250, 1500, 0.7, 0.45, 1.1), 0.017, 0, HANDS + 0.15)                          # he breathes in, and his hand shuts
add(thud(88, 0.14), 0.045, 0, HANDS + 0.80)
add(puff(500, 2000, 0.16, 0.2), 0.022, 0, HANDS + 0.68)
cloth(LOOK, 0.5, 1.3, 0.0)                                                             # she turns her head
add(puff(350, 1700, 0.55, 0.35, 1.2), 0.010, 0, LOOK + 0.35)
add(puff(220, 1300, 1.1, 0.25, 1.3), 0.013, 0, ALONE + 0.45)                           # his hand opens; he lets the breath go

# ---------------------------------------------------------------- one low tone under the parting, which is gone when she sees the edge
tone = smooth(curve((0, 0), (LET, 0), (HANDS, 0.7), (HER, 0.9), (LOOK, 1), (EDGE, 0), (99, 0)), 0.25)
for ch in (0, 1):
    for f, a in ((73.4, 1.0), (110.0, 0.55), (146.8, 0.30)):
        mix[:, ch] += np.sin(2 * np.pi * (f + 0.15 * ch) * T + 0.6 * np.sin(2 * np.pi * 0.23 * T + f)) * slow(tone) * a * 0.0105

peak = float(np.abs(mix).max())
mix = np.tanh(mix * 2.3) / 1.02 * 0.95

# ---------------------------------------------------------------- the voice, as in hand_sound.py
with wave.open(words.wav) as w:
    assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
    said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    up = SR // w.getframerate()
    said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
voice = np.pad(said, (0, max(0, N - len(said))))[:N]
level = np.sqrt(np.array([np.mean(voice[int(t * SR):int(t * SR) + 2400] ** 2) if t < LENGTH - 0.05 else 0 for t in TC]))
talk, k = (level > 0.012).astype(float), int(0.22 * CR)
talk = np.array([talk[max(i - k, 0):i + k + 1].max() for i in range(len(talk))])
duck = 10 ** (-3.0 * smooth(talk, 0.35) / 20)
full = (mix * slow(duck)[:, None] + voice[:, None]) * words.level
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
