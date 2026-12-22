"""The sound of "The father" (Episode 1, scene 3), made with numpy, no recordings. On the vase sounds are few and close
(iliad/GUIDE.md): a footstep, a wheel, one shield; a crowd is a low hum; the sea is far off under everything in the camp.
The times are those of iliad/test/father/father.js. It ends in silence: the shore begins from it.

    <Blender's python> scripts/iliad/father_sound.py        # renders/iliad/father/father_sound.wav, and _mix.wav with the voice over it
"""
import json, math, os, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "renders", "iliad", "father", "father_sound.wav")
AUDIO = os.path.join(ROOT, "iliad", "test", "audio", "ep1-s3-4")
cues = json.load(open(AUDIO + ".json"))["cues"]
at, say = lambda i: cues[i]["start"], lambda i, j: cues[i]["sentences"][j][0]
SR, CR, FPS = 48000, 200, 24
FRAMES = int(next(c["start"] for c in cues if c["scene"] == 4) * FPS)
LENGTH = FRAMES / FPS
N = int(LENGTH * SR)
T, TC = np.arange(N) / SR, np.arange(int(LENGTH * CR) + 1) / CR
rng = np.random.default_rng(5)
mix = np.zeros((N, 2))
slow = lambda e: np.interp(T, TC, e)
curve = lambda *k: np.interp(TC, [q[0] for q in k], [q[1] for q in k])
TURN, BACK, TAKE, AFRAID, SHOUT, NO, AGA, MINE, LOOM, HEARS, GO, BOW = (say(1, 1) - 0.6, at(2), say(3, 2) - 0.15, say(3, 3) - 0.15, at(5), say(5, 1) - 0.1,
                                                                      at(7), say(7, 2) - 0.12, say(7, 3) - 0.17, 61.9, at(9) - 0.12, at(10))
SHOUTS = (37.55, 38.4, 39.25)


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
    """Something heavy on packed earth: a low note that falls."""
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * (f * t + f * 0.035 * (1 - np.exp(-t / 0.035)))) * np.exp(-t / (dur / 5))


# ---------------------------------------------------------------- the place: the sea far off, and men, a low hum
elsewhere = smooth(((TC > TURN + 0.6) & (TC < BACK) | (TC > MINE) & (TC < HEARS)).astype(float), 0.5)         # we are in another picture
ends = curve((0, 0), (0.8, 1), (BOW, 1), (BOW + 2.0, 0), (99, 0))                                            # "The vase stops"
swell = 0.6 + 0.4 * np.sin(2 * np.pi * TC / 7.3) * np.sin(2 * np.pi * TC / 11.9 + 1)
crowd = curve((0, 0.6), (3, 1), (10, 0.8), (at(2), 0.55), (at(3), 0.32), (SHOUT, 0.4), (SHOUT + 0.3, 1.5), (NO, 1.0), (at(6), 0.35), (at(6) + 0.7, 0), (99, 0)) * (1 - 0.9 * elsewhere)
for ch in (0, 1):
    mix[:, ch] += noise(60, 420) * slow(swell * (1 - 0.6 * elsewhere) * ends) * 0.0075
    mix[:, ch] += noise(700, 2600) * slow(np.maximum(swell - 0.5, 0) * (1 - 0.7 * elsewhere) * ends) * 0.0016
# many men's voices, none near enough to have words: hums on nearby notes, each coming and going
for k in range(26):
    f0 = rng.choice([82, 92, 98, 110, 123, 131, 147]) * rng.uniform(0.97, 1.03)
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.02 * slow(smooth(rng.normal(0, 1, len(TC)), 0.6) * 5))) / SR + rng.uniform(0, 6)
    come = np.clip(smooth(rng.normal(0.1, 1, len(TC)), 0.9) * 8, 0, 1.4)
    x = band(sum(np.sin(h * ph) / h ** 1.2 for h in range(1, 7)), 90, 700) * slow(come * crowd)
    p = rng.uniform(-0.85, 0.85)
    mix += x[:, None] * np.array((math.sqrt((1 - p) / 2), math.sqrt((1 + p) / 2))) * 0.0042


# ---------------------------------------------------------------- what is seen
def walk(t):
    p = np.clip(t / 10.6, 0, 1)
    return -1190 + 1000 * np.where(p <= 0.8, p / 0.9, 1 - (1 - p) ** 2 / 0.36)


def when(us):
    """The times at which he passes these places."""
    t = np.arange(0, 10.6, 0.005)
    return np.interp(us, walk(t), t)


for i, u in enumerate(np.arange(-190 - 56 * 17, -190 + 1, 56)):                     # his feet; and the staff at every second step
    t = float(when(u))
    if t > 0.15:
        add(puff(80, 420, 0.12), 0.030 * rng.uniform(0.8, 1.1), -0.15, t)
        add(puff(900, 3800, 0.14, 0.4), 0.0065, -0.15, t + 0.03)
        if i % 2:
            add(thud(105, 0.16), 0.050, -0.05, t + 0.02)
            add(puff(700, 2600, 0.05, 0.05), 0.012, -0.05, t + 0.02)
hooves = np.arange(-1190, -192, 30.2)
for i, u in enumerate(hooves):                                                       # the mule, and the wheel that wants grease
    t = float(when(u)) + rng.uniform(-0.02, 0.02)
    if t > 0.1:
        add(thud(150 + 25 * (i % 2), 0.09), 0.016, -0.55, t)
        add(puff(500, 1700, 0.05, 0.05), 0.008, -0.55, t)
rolling = np.gradient(walk(TC), TC) / 105
rolling[0] = rolling[1]
add(noise(60, 260) * slow(np.clip(rolling, 0, 1) * curve((0, 0), (0.5, 1), (99, 1))), 0.010, -0.65)
for u in np.arange(-1150, -200, 148):                                                # (it cries once in every half turn)
    t, d = float(when(u)), 0.36
    n = int(d * SR)
    s = np.arange(n) / n
    f = 620 + 170 * np.sin(np.pi * s) + 14 * np.sin(2 * np.pi * 31 * s * d)
    x = sum(np.sin(2 * np.pi * h * np.cumsum(f) / SR) / h for h in (1, 2, 3, 5)) * np.sin(np.pi * s) ** 1.4
    add(band(x, 500, 3200), 0.0042, -0.65, t)
# the vase turning to the other picture, and there: fire, and two people's steps
add(puff(130, 900, 1.5, 0.5, 2.0), 0.013, 0.2, TURN)
fire = smooth(((TC > TURN + 0.9) & (TC < BACK)).astype(float), 0.4)
add(noise(80, 420) * (0.6 + 0.4 * np.sin(2 * np.pi * 5.1 * T + 2 * np.sin(2.2 * T))) * slow(fire), 0.017, -0.6)
t = TURN + 0.9
while t < BACK - 0.05:
    n = int(0.03 * SR)
    add(band(rng.normal(0, 1, n), 1200, 6500) * np.exp(-np.arange(n) / SR / rng.uniform(0.001, 0.005)), 0.10 * rng.random() ** 3, -0.6, t)
    t += rng.exponential(0.09)
for t in np.arange(TURN + 1.3, BACK - 0.1, 0.55):
    add(puff(80, 420, 0.12), 0.024 * rng.uniform(0.8, 1.1), 0.05, t)
    add(puff(1500, 5200, 0.22, 0.4), 0.0038, 0.0, t + 0.1)
# the staff held out: cloth, wool, a breath of wind on "Be afraid of Apollo"
add(puff(400, 3000, 1.1, 0.45), 0.0062, -0.1, at(2) + 0.15)
add(puff(400, 2600, 0.9, 0.45), 0.0045, -0.1, say(3, 1))
add(ring(1.6, (1870, 1, 0.30), (2790, 0.6, 0.22), (4310, 0.35, 0.12)), 0.0050, -0.2, TAKE + 0.9)                    # gold
wind = curve((0, 0), (AFRAID + 0.5, 0), (AFRAID + 2.0, 1), (AFRAID + 3.4, 0), (99, 0))
for ch in (0, 1):
    mix[:, ch] += noise(220, 1300) * slow(wind) * 0.013 + noise(2200, 6500) * slow(wind ** 2) * 0.0022
# "And the whole army shouts yes": three times, spears up and shields struck
for i, t0 in enumerate(SHOUTS):
    n = int(0.72 * SR)
    s = np.arange(n) / n
    env = np.minimum(1, s / 0.12) * (1 - s) ** 1.3
    for ch in (0, 1):
        roar = np.zeros(n)
        for k in range(22):
            f = rng.uniform(105, 210) * (1 + 0.10 * np.sin(np.pi * np.minimum(1, s * 1.5 + rng.uniform(-0.1, 0.1))))
            src = sum(np.sin(h * 2 * np.pi * np.cumsum(f) / SR + h * k) / h for h in range(1, 12))
            roar += band(src, 430, 780, 5) + 0.5 * band(src, 950, 1350, 5)
        roar = roar / np.sqrt(np.mean(roar ** 2)) + 0.5 * noise(500, 2200, n)
        j = int((t0 + 0.02) * SR)
        mix[j:j + n, ch] += roar * env * (0.026 + 0.003 * i)
    for k in range(9):
        t = t0 + 0.06 + abs(rng.normal(0, 0.035))
        add(thud(rng.uniform(75, 130), 0.24), 0.030, rng.uniform(-0.8, 0.8), t)
        add(ring(0.7, (rng.uniform(390, 460), 1, 0.10), (rng.uniform(880, 1000), 0.6, 0.07), (rng.uniform(1900, 2300), 0.35, 0.04)), 0.0075, rng.uniform(-0.8, 0.8), t)
# "One man says no": the chair, the men stepping back, and then nothing
add(puff(200, 1100, 0.32, 0.6), 0.016, 0.35, NO + 1.0)
for t in np.sort(rng.uniform(NO + 0.9, NO + 2.7, 15)):
    add(puff(80, 460, 0.12), 0.017 * rng.uniform(0.6, 1.1), rng.uniform(0.1, 0.8), float(t))
for t in (NO + 2.05, NO + 2.75):
    add(puff(70, 330, 0.16), 0.036, 0.25, t)
add(thud(78, 0.40), 0.16, 0.12, AGA - 0.10)                                          # his staff on the ground
add(puff(500, 2600, 0.07, 0.04), 0.030, 0.12, AGA - 0.10)
# the loom: the batten knocks the web up, the weights click together
for t in np.arange(LOOM + 0.25, HEARS - 0.15, 0.604):
    add(ring(0.16, (310, 1, 0.022), (720, 0.7, 0.014), (1510, 0.3, 0.008)), 0.034, 0.05, float(t))
    add(puff(700, 2600, 0.24, 0.5), 0.0048, 0.05, float(t) - 0.24)
    for k in range(3):
        add(ring(0.09, (rng.uniform(1500, 2300), 1, 0.012), (rng.uniform(3100, 3900), 0.5, 0.007)), 0.0050, rng.uniform(-0.4, 0.4), float(t) + 0.05 + 0.07 * k + rng.uniform(0, 0.03))
# he lowers his staff, and it stands on the ground
add(puff(400, 3000, 1.0, 0.45), 0.0060, -0.05, BOW + 0.25)
add(thud(98, 0.28), 0.085, 0.05, BOW + 1.42)
add(puff(700, 2600, 0.06, 0.05), 0.016, 0.05, BOW + 1.42)

mix *= np.minimum(1, (LENGTH - T) / 0.4)[:, None]
peak = float(np.abs(mix).max())
mix = np.tanh(mix * 4.2) / 1.05 * 0.95

# ---------------------------------------------------------------- the voice, as in shore_sound.py
with wave.open(AUDIO + ".wav") as w:
    assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
    said = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768
    up = SR // w.getframerate()
    said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
voice = said[:N]
loud = np.sqrt(np.array([np.mean(voice[int(t * SR):int(t * SR) + 2400] ** 2) if t < LENGTH - 0.05 else 0 for t in TC]))
talk, k = (loud > 0.012).astype(float), int(0.30 * CR)
talk = np.array([talk[max(i - k, 0):i + k + 1].max() for i in range(len(talk))])
duck = 10 ** (-5.0 * smooth(talk, 0.5) / 20)
full = mix * slow(duck)[:, None] + voice[:, None]
over = float(np.abs(full).max())
big = np.abs(full)                                                                    # (only the tops are held in, so that he is as loud here as in the next scene)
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
