"""The sound of the evening round the farewell, made with numpy (no recordings): the wind the picture moves in (wind.py),
cloth, leaves, the fire, birds, the town far off, and the small sounds the three of them make.

    /Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13 scripts/cast/air_sound.py [4:156,10:216] [out.wav]
Shots in the order they are cut, each with its length in frames. Writes out/farewell_air.wav, 48 kHz stereo.
"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wind

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR, FPS = 48000, 24
CUT = [tuple(int(v) for v in s.split(":")) for s in (sys.argv[1] if len(sys.argv) > 1 else "4:156,10:216").split(",")]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "out", "farewell_air.wav")
START, at = {}, 0
for s, n in CUT:
    START[s] = at / FPS
    at += n
DUR = at / FPS
N = int(DUR * SR)
T = np.arange(N) / SR
rng = np.random.default_rng(12)
near, far = np.zeros((N, 2)), np.zeros((N, 2))              # far goes through the echo of the walls


def band(x, lo, hi, slope=4):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** slope) / (1 + (f / hi) ** slope), len(x))


def noise(lo, hi, n=N):
    x = band(rng.normal(0, 1, n), lo, hi)
    return x / np.sqrt(np.mean(x ** 2))


def add(bus, x, gain, pan=0.0, t=None):
    """Mix x in, from time t if it is a single sound. pan: -1 left, 1 right, a number or one for each sample."""
    if t is not None:
        i = int(t * SR)
        if i < 0 or i >= N:
            return
        x = x[:N - i]
        s = slice(i, i + len(x))
    else:
        s = slice(0, N)
    bus[s, 0] += x * gain * np.sqrt((1 - pan) / 2)
    bus[s, 1] += x * gain * np.sqrt((1 + pan) / 2)


def curve(*keys):
    return np.interp(T, [k[0] for k in keys], [k[1] for k in keys])


def when(shot, frame):
    return START[shot] + (frame - 1) / FPS


# ---- the wind at every moment, joined smoothly over the cuts
fr, G, P = [], [], []
for s, n in CUT:
    f = np.arange(1, n + 1)
    fr.append(START[s] + (f - 1) / FPS)
    G.append(wind.gust(s, f))
    P.append(wind.phase(s, f) + (P[-1][-1] if P else 0))
fr, G, P = (np.concatenate(x) for x in (fr, G, P))
k = np.hanning(15)
G = np.convolve(np.pad(G, 7, mode="edge"), k / k.sum(), "valid")
g, ph = np.interp(T, fr, G), np.interp(T, fr, P)

# everything draws back when his hand finds her cheek
hush = np.ones(N)
if 10 in START:
    a, b, c = when(10, 128), when(10, 169), when(10, 216)
    hush = curve((0, 1), (a, 1), (b, 0.38), (c, 0.42))
edges = np.minimum(1, T / 0.7) * np.minimum(1, (DUR - T) / 0.7)

for ch in (0, 1):                                           # different in each ear, or it sits inside the head
    near[:, ch] += noise(90, 320) * (0.25 + 0.75 * g) * 0.013 * hush
    near[:, ch] += noise(350, 1300) * g ** 1.6 * 0.011 * hush
    near[:, ch] += noise(2400, 7500) * g ** 2 * (0.0042 if ch == 0 else 0.0085) * hush       # the olive, on the right
# the veil and the cloak, on the same ripples that are seen running through them
flap = np.maximum(0, np.sin(ph)) ** 5 + 0.5 * np.maximum(0, np.sin(1.73 * ph + 1)) ** 7
add(near, noise(260, 1900) * flap * g ** 1.5, 0.016 * hush, 0.25)
flap = np.maximum(0, np.sin(0.8 * ph + 2)) ** 6
add(near, noise(110, 700) * flap * g ** 1.5, 0.016 * hush, -0.3)

# ---- the fire: a low flutter and dry snaps
add(near, noise(90, 420) * (0.6 + 0.4 * np.sin(2 * np.pi * 5.1 * T + 2 * np.sin(2.2 * T))), 0.0075 * hush, -0.7)
t = 0.0
while t < DUR:
    n = int(0.03 * SR)
    x = band(rng.normal(0, 1, n), 1200, 6500) * np.exp(-np.arange(n) / SR / rng.uniform(0.001, 0.005))
    add(near, x, 0.07 * rng.random() ** 3, -0.7, t)
    t += rng.exponential(0.11)


# ---- the town: people calling and talking a long way off, too far to make out a word
def voice(dur, f0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    syl = np.cumsum(rng.uniform(0.13, 0.26, int(dur / 0.13) + 2))
    k = np.searchsorted(syl, t)
    pitch = f0 * (1 + 0.16 * rng.normal(size=len(syl) + 1))[k] * (1.06 - 0.12 * t / dur)
    kern = np.hanning(int(0.06 * SR))
    kern /= kern.sum()
    pitch = np.convolve(np.pad(pitch, len(kern) // 2, mode="edge"), kern, "same")[len(kern) // 2:][:n]
    phase = 2 * np.pi * np.cumsum(pitch) / SR
    src = sum(np.sin(h * phase) / h ** 1.1 for h in range(1, 14))
    vowels = np.array([(730, 1090), (570, 840), (440, 1020), (530, 1840), (390, 1990), (300, 870)])
    pick = rng.integers(0, len(vowels), len(syl) + 1)
    out = np.zeros(n)
    for v in range(len(vowels)):
        on = np.convolve((pick[k] == v).astype(float), kern, "same")
        if on.max() > 0.01:
            a, b = vowels[v]
            out += on * (band(src, a * 0.85, a * 1.15, 6) + 0.5 * band(src, b * 0.9, b * 1.1, 6))
    beat = np.convolve(np.clip(rng.normal(0.65, 0.35, len(syl) + 1), 0, 1.2)[k], kern, "same")
    x = out * beat * np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.15)
    return x / (np.max(np.abs(x)) + 1e-9)


for _ in range(int(DUR * 2.4)):
    d = rng.uniform(0.7, 2.2)
    f0 = rng.choice([115, 130, 205, 225, 250]) * rng.uniform(0.92, 1.08)
    x = band(voice(d, f0), 180, 1500)
    t0 = rng.uniform(-0.3, DUR - 0.5)
    add(far, x, rng.uniform(0.014, 0.040) * np.interp(t0, T[::480], hush[::480]) ** 1.5, rng.uniform(-0.8, 0.8), t0)
# a smith finishing the day's work
for t in np.arange(1.3, DUR, 1.27):
    if rng.random() < 0.6 and (10 not in START or t < when(10, 120)):
        n = int(0.7 * SR)
        x = sum(a * np.sin(2 * np.pi * f * np.arange(n) / SR) * np.exp(-np.arange(n) / SR / d) for f, a, d in ((1420, 1, .16), (2710, .6, .1), (4150, .3, .05)))
        add(far, x, 0.012 * rng.uniform(0.6, 1), -0.45, t + rng.normal(0, 0.03))


# ---- birds: swifts screaming as they go over, jackdaws above the citadel
def swift(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 5200 + 900 * np.sin(np.pi * t / dur) + 260 * np.sign(np.sin(2 * np.pi * 47 * t)) * np.sin(2 * np.pi * 47 * t) ** 2
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.35 * np.sin(4 * np.pi * np.cumsum(f) / SR + 1)
    return x * (0.55 + 0.45 * np.sin(2 * np.pi * 47 * t)) * np.sin(np.pi * t / dur) ** 1.5


def daw():
    d = rng.uniform(0.09, 0.15)
    n = int(d * SR)
    t = np.arange(n) / SR
    f = np.interp(t / d, [0, 0.25, 1], [900, 1350, 780]) * rng.uniform(0.92, 1.1)
    p = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(p) + 0.6 * np.sin(2 * p) + 0.35 * np.sin(3 * p)) * np.sin(np.pi * t / d) ** 0.7


for s in START:
    for f, pan in ((14, -0.6), (30, -0.2), (47, 0.3), (58, 0.6)):
        add(far, swift(rng.uniform(0.4, 0.75)), rng.uniform(0.009, 0.016), pan, when(s, f) + rng.uniform(-0.1, 0.1))
for _ in range(int(DUR * 0.9)):
    t, pan = rng.uniform(0, DUR), rng.uniform(-0.5, 0.1)
    for j in range(rng.integers(1, 4)):
        q = t + j * rng.uniform(0.22, 0.34)
        add(far, daw(), rng.uniform(0.012, 0.028) * np.interp(q, T[::480], hush[::480]) ** 2, pan, q)


# ---- the three of them
def breath(dur, lo, hi, rise):
    n = int(dur * SR)
    u = np.arange(n) / n
    env = np.where(u < rise, u / rise, (1 - u) / (1 - rise)) ** 1.4
    return (noise(lo, hi, n) + 0.5 * noise(hi, hi * 2.2, n)) * env


def rustle(dur, lo=500, hi=4200):
    n = int(dur * SR)
    t = np.arange(n) / SR
    am = np.convolve(np.abs(rng.normal(0, 1, n // 480 + 2)), np.hanning(5) / 2, "same")
    return noise(lo, hi, n) * np.interp(t * 100, np.arange(len(am)), am) * np.sin(np.pi * t / dur) ** 1.3


def creak(dur, f0):
    """Leather taking a strain: it sticks and slips, quicker and quicker, then lets go."""
    n = int(dur * SR)
    x, t = np.zeros(n), 0.0
    while t < dur:
        x[int(t * SR)] = rng.uniform(0.5, 1)
        t += rng.uniform(0.8, 1.2) / (f0 * (0.7 + 0.8 * np.sin(np.pi * t / dur)))
    x = band(x, 420, 1500, 6)
    return x / np.max(np.abs(x)) * np.sin(np.pi * np.arange(n) / n) ** 0.8


if 4 in START:
    add(near, breath(0.55, 700, 2600, 0.75), 0.0060, 0.05, when(4, 25))         # she draws breath to say it
    add(near, breath(1.0, 450, 1700, 0.2), 0.0050, 0.05, when(4, 45))           # and lets it go unsaid
    add(near, breath(0.5, 700, 2400, 0.7), 0.0042, 0.05, when(4, 132))
    add(near, rustle(0.8), 0.0048, 0.1, when(4, 70))                            # her veil as she looks down, and up
    add(near, rustle(0.7), 0.0055, 0.1, when(4, 120))
    add(near, creak(0.5, 60), 0.010, -0.4, when(4, 98))
if 10 in START:
    add(near, rustle(1.1, 350, 3000), 0.012, 0.0, when(10, 12))                 # the boy goes over
    add(near, creak(0.55, 70), 0.016, -0.25, when(10, 20))
    add(near, rustle(0.9), 0.010, 0.15, when(10, 38))
    add(near, creak(0.4, 85), 0.011, -0.25, when(10, 60))
    add(near, breath(0.5, 600, 2200, 0.7), 0.0045, 0.25, when(10, 124))         # she looks up
    add(near, creak(0.8, 48), 0.013, -0.3, when(10, 128))                       # his arm comes up
    add(near, rustle(0.6, 700, 5000), 0.0060, 0.2, when(10, 160))               # his fingers at the edge of the veil
    add(near, breath(1.5, 420, 1600, 0.22), 0.0085, 0.25, when(10, 176))        # she shuts her eyes and breathes out

# ---- open air has no hall, but there are walls round the square: two slaps and a short dark tail
n = int(1.6 * SR)
t = np.arange(n) / SR
size = 1 << (N + n).bit_length()
for ch in (0, 1):
    ir = band(rng.normal(0, 1, n), 150, 2600) * np.exp(-t / 0.33) * 0.0065
    for d, a in ((0.071 + 0.013 * ch, 0.35), (0.183 - 0.02 * ch, 0.22), (0.41 + 0.03 * ch, 0.10)):
        ir[int(d * SR)] += a
    ir[0] += 0.45
    near[:, ch] += np.fft.irfft(np.fft.rfft(far[:, ch], size) * np.fft.rfft(ir, size), size)[:N]
mix = near * edges[:, None]
peak = np.max(np.abs(mix))
mix = np.tanh(mix * 5.0) * 0.9                             # one gain for the whole piece, and soft at the top
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
print(f"wrote {OUT}: {DUR:.2f} s, peak before gain {peak:.3f}")
print("level each second, dB:", " ".join(f"{db(mix[i * SR:(i + 1) * SR]):.0f}" for i in range(int(DUR))))
