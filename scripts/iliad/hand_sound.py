"""The sound of "The hand" (Episode 1, scene 7), made with numpy, no recordings. The camp is there (sea, the low hum of the
crowd, the king's staff on the ground) until Athena comes; then there is nothing but his heart, a brush, a hand, a blade.
With the click of the sword the camp is back in the same instant. The times are those of iliad/test/hand/hand.js.

    <Blender's python> scripts/iliad/hand_sound.py        # renders/iliad/hand/hand_sound.wav, and _mix.wav with the voice over it
"""
import math, os, wave
import numpy as np
from reading import R, Reading

OUT = os.path.join(R, "hand", "hand_sound.wav")
words = Reading(7, "ep1-s7")
cues = words.cues
say = lambda i, j=0: cues[i]["sentences"][j][0] + 0.4
at = lambda i: cues[i]["start"]
SR, CR, FPS = 48000, 200, 24
LENGTH = int((words.seconds or cues[-1]["end"]) * FPS) / FPS
N = int(LENGTH * SR)
T, TC = np.arange(N) / SR, np.arange(int(LENGTH * CR) + 1) / CR
rng = np.random.default_rng(12)
mix = np.zeros((N, 2))
slow = lambda e: np.interp(T, TC, e)
curve = lambda *k: np.interp(TC, [q[0] for q in k], [q[1] for q in k])
# as in hand.js
CHEST, HILT, SLIDE = at(1) - 0.1, say(1, 1) - 0.5, say(1, 1) + 1.7
STOP, BRUSH, REACH, GRAB = at(2) + 0.15, at(2) + 0.6, at(2) + 1.75, at(2) + 2.4
TURN, EYES, NAMED = at(3) + 0.1, at(3) + 0.75, say(4) - 0.05                          # NAMED: the narrator says who she is
LEAVE, GIFTS, HOME, CLICK = say(8, 1) - 0.45, say(8, 3) - 0.35, at(11) + 0.1, at(11) + 0.95
was = STOP
(CHEST, HILT, SLIDE, STOP, BRUSH, REACH, GRAB, TURN, EYES, NAMED, LEAVE, GIFTS, HOME, CLICK) = words.now(CHEST, HILT, SLIDE, STOP, BRUSH, REACH, GRAB, TURN, EYES, NAMED, LEAVE, GIFTS, HOME, CLICK)
BEATS = 2.3 * (STOP - 0.17) / (was - 0.17)                                            # the king's staff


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


# ---------------------------------------------------------------- the camp, which stops and comes back
here = np.where(TC < STOP, 1.0, np.where(TC < CLICK, 0.0, 1.0))
gate = np.interp(T, [0, 0.9, STOP, STOP + 0.09, CLICK, CLICK + 0.012, LENGTH - 0.9, LENGTH], [0, 1, 1, 0, 0, 1, 1, 0])
swell = 0.62 + 0.38 * np.sin(2 * np.pi * T / 7.1 + 1.0)
for ch in (0, 1):
    mix[:, ch] += noise(60, 420) * swell * gate * 0.0125                             # the sea
    mix[:, ch] += noise(500, 2600) * swell ** 3 * gate * 0.0022
    hum = noise(150, 420) * (1 + 0.5 * np.sin(2 * np.pi * (0.9 + 0.2 * ch) * T + 1.7 * np.sin(0.7 * T))) + 0.5 * noise(420, 900) * np.maximum(0, np.sin(2 * np.pi * (1.7 + 0.3 * ch) * T + 2 * np.sin(1.1 * T)))
    mix[:, ch] += hum * gate * 0.0070                                                # the men
for k in range(-2, 12):                                                              # the staff of the king
    ft = STOP - 0.17 - BEATS * (k + 0.72)
    t = ft if ft < STOP else ft - STOP + CLICK
    if 0.05 < t < LENGTH - 0.4:
        g = 1.0 if t < CHEST or t > CLICK else 0.55
        add(thud(82, 0.30), 0.150 * g, 0.35, t)
        add(ring(0.12, (410, 1, 0.020), (1130, 0.5, 0.010)), 0.060 * g, 0.35, t)
        add(puff(300, 2400, 0.07, 0.05), 0.026 * g, 0.35, t)
for base, u0, v in ((0.0, -330, 175), (None, 40, 150)):                              # the wings of the birds
    for j in range(200):
        ft = STOP + (2 * np.pi * j - 0.5 - 2 * np.pi * 120) / 9.5
        t = ft if ft < STOP else ft - STOP + CLICK
        u = u0 + v * (ft if base is not None else ft - STOP)
        if 0 < t < LENGTH - 0.2 and abs(u) < 560:
            add(puff(260, 1500, 0.13, 0.35), 0.0085, u / 700, t)

# ---------------------------------------------------------------- his heart: while the voice speaks of it, and alone after everything stops
t, gap = CHEST + 0.3, 0.74
while t < EYES - 0.1:
    alone = t > STOP
    g = 0.60 * min(1, (t - CHEST) / 2 + 0.4) * (1.25 if alone else 1)
    add(thud(52, 0.24), 0.17 * g, 0, t)
    add(thud(60, 0.18), 0.10 * g, 0, t + 0.20)
    t += gap if not alone else 0.86

# ---------------------------------------------------------------- the sword
add(puff(300, 1800, 0.28, 0.4), 0.020, -0.1, HILT + 0.45)                            # the hand closes on it
add(ring(0.07, (2100, 1, 0.010), (4700, 0.5, 0.006)), 0.018, -0.1, HILT + 0.62)


def blade(t0, t1, gain, up):
    """Bronze drawn over wood and leather, with the metal singing a little."""
    n = int((t1 - t0) * SR)
    u = np.arange(n) / n
    v = np.sin(np.pi * u ** (0.8 if up else 1.5)) ** 0.7                              # how fast it goes
    grit = 0.55 + 0.45 * np.interp(u, np.linspace(0, 1, int((t1 - t0) * 55)), rng.random(int((t1 - t0) * 55)))
    x = noise(1700, 6800, n) * v * grit * 0.7 + noise(350, 1100, n) * v * grit * 0.5
    f = 2350 + (420 * u if up else -320 * u)
    x += 0.30 * np.sin(2 * np.pi * np.cumsum(f) / SR) * v + 0.16 * np.sin(2 * np.pi * np.cumsum(f * 2.41) / SR) * v
    add(x, gain, -0.1, t0)


blade(HILT + 0.6, HILT + 1.2, 0.012, True)
blade(SLIDE, STOP + 0.35, 0.021, True)
add(ring(1.6, (2790, 1, 0.45), (6720, 0.4, 0.22), (4110, 0.35, 0.30)), 0.0085, -0.1, STOP + 0.33)
add(puff(180, 900, 0.40, 0.6), 0.016, -0.05, STOP - 0.15)                             # his front foot slides forward on the sand, and takes his weight
add(thud(78, 0.18), 0.050, -0.05, STOP + 0.24)
for d in np.cumsum(rng.uniform(0.09, 0.26, 40)):                                     # it trembles in the mouth of the sheath
    t = STOP + 0.6 + d
    if t < GRAB - 0.1:
        add(ring(0.03, (3300 + 500 * rng.random(), 1, 0.005)), 0.0055 * rng.random(), -0.1, t)

# ---------------------------------------------------------------- she is painted in, and has him by the hair
n = int(1.0 * SR)
u = np.arange(n) / n
hairs = 0.6 + 0.4 * np.interp(u, np.linspace(0, 1, 90), rng.random(90))
turns = 0.55 + 0.45 * np.abs(np.cos(np.pi * u * 3.0))                                 # an S: the brush is slower where it turns
stroke = (noise(700, 3600, n) + 0.5 * noise(3000, 9000, n) * hairs) * turns * hairs * np.minimum(1, u / 0.05) * np.minimum(1, (1 - u) / 0.22)
for ch, side in ((0, np.cos(np.pi * u * 3) * 0.25 + 0.75), (1, -np.cos(np.pi * u * 3) * 0.25 + 0.60)):
    i = int((BRUSH - 0.02) * SR)
    mix[i:i + n, ch] += stroke * side * 0.036
add(puff(120, 700, 0.5, 0.5), 0.016, -0.25, REACH + 0.2)
add(thud(96, 0.16), 0.15, -0.1, GRAB)                                                # the hand closes
add(puff(500, 3000, 0.10, 0.05), 0.050, -0.1, GRAB)
for j in range(26):                                                                  # hair, pulled tight
    add(ring(0.02, (rng.uniform(1400, 3600), 1, 0.003)), 0.018 * rng.random(), -0.1, GRAB + 0.03 + 0.24 * rng.random() ** 0.8)
add(puff(600, 2600, 0.42, 0.22, 1.2), 0.026, 0.0, GRAB + 0.08)                       # and he draws in his breath
add(thud(70, 0.2), 0.055, -0.1, GRAB + 0.10)                                         # pulled back onto his heels
add(puff(160, 800, 0.22, 0.2), 0.014, -0.1, GRAB + 0.08)
add(puff(250, 1600, 0.36, 0.45), 0.018, 0, TURN - 0.02)                              # he turns

# ---------------------------------------------------------------- her eyes; and, as long as she is there, a thread of sound that nobody else hears
glow = smooth(curve((0, 0), (EYES + 0.3, 0), (EYES + 1.1, 1), (NAMED - 0.1, 1), (NAMED + 0.6, 0.36), (CLICK - 0.25, 0.26), (CLICK - 0.02, 0), (99, 0)), 0.25) * np.where(TC < CLICK, 1, 0)
for ch in (0, 1):
    for f, a, b in ((523.3, 0.5, 0.21), (784.9, 0.8, 0.33), (1174.7, 0.5, 0.27), (1567.0, 0.28, 0.41)):
        mix[:, ch] += np.sin(2 * np.pi * (f + 0.7 * ch) * T + 1.2 * np.sin(2 * np.pi * b * T + ch)) * slow(glow) * a * (0.75 + 0.25 * np.sin(2 * np.pi * b * 1.7 * T + f)) * 0.012
    mix[:, ch] += noise(40, 110) * slow(np.minimum(1, glow * 1.4) * smooth(np.where(TC < NAMED + 0.3, 1.0, 0.0), 0.8)) * 0.050
add(thud(44, 1.3), 0.17, 0, EYES + 0.38)                                             # they open

# ---------------------------------------------------------------- her hand on his; the gifts; the click
add(puff(200, 1300, 0.12, 0.08), 0.040, -0.1, LEAVE + 1.08)
add(thud(120, 0.10), 0.050, -0.1, LEAVE + 1.08)
for k, a in enumerate((0.5, 1.75, 1.95)):                                            # a point that scratches the clay
    for j in range(6):
        add(puff(2600, 8200, 0.46, 0.25, 0.9) * (0.5 + 0.5 * np.interp(np.arange(int(0.46 * SR)), np.linspace(0, 0.46 * SR, 40), rng.random(40))), 0.0060 if k == 0 else 0.0042, (0.15, -0.05, 0.35)[k], GIFTS + a + 0.12 * j)
blade(HOME, CLICK, 0.021, False)
add(ring(0.30, (1480, 1, 0.022), (3130, 0.8, 0.014), (5210, 0.5, 0.009), (760, 0.6, 0.035)), 0.22, -0.05, CLICK - 0.005)
add(thud(150, 0.12), 0.17, -0.05, CLICK)
add(puff(1500, 7000, 0.02, 0.05), 0.12, -0.05, CLICK - 0.004)
add(puff(400, 1500, 0.9, 0.3, 1.3), 0.010, 0, CLICK + 1.5)                           # he lets his breath go

peak = float(np.abs(mix).max())
mix = np.tanh(mix * 2.3) / 1.02 * 0.95

# ---------------------------------------------------------------- the voice, as in father_sound.py
with wave.open(words.wav) as w:
    assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
    said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    up = SR // w.getframerate()
    said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
voice = np.pad(said, (0, max(0, N - len(said))))[:N]
loud = np.sqrt(np.array([np.mean(voice[int(t * SR):int(t * SR) + 2400] ** 2) if t < LENGTH - 0.05 else 0 for t in TC]))
talk, k = (loud > 0.012).astype(float), int(0.22 * CR)
talk = np.array([talk[max(i - k, 0):i + k + 1].max() for i in range(len(talk))])
duck = 10 ** (-4.0 * smooth(talk, 0.35) / 20)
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
