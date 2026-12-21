"""Score and sound effects for the film, synthesised from scratch with numpy.

Run with Blender's bundled Python (it has numpy):
  /Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13 scripts/sound.py
Writes out/score.wav: 30 s, 48 kHz, stereo. Cues are in film frames at 24 fps.
"""
import os, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR, FPS, DUR = 48000, 24, 30.0
N = int(SR * DUR)
rng = np.random.default_rng(6)
dry = np.zeros((N, 2))
wet_send = np.zeros((N, 2))


def at(frame):
    return frame / FPS


def place(sig, t, gain=1.0, pan=0.0, reverb=0.35):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[: N - i] * gain
    l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
    dry[i:i + len(sig), 0] += sig * l
    dry[i:i + len(sig), 1] += sig * r
    wet_send[i:i + len(sig), 0] += sig * l * reverb
    wet_send[i:i + len(sig), 1] += sig * r * reverb


def band(sig, lo, hi):
    S = np.fft.rfft(sig)
    f = np.fft.rfftfreq(len(sig), 1 / SR)
    mask = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(S * mask, len(sig))


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


NOTE = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}


def hz(name):
    return NOTE[name[:-1]] * 2 ** (int(name[-1]) - 4)


def lyre(name, dur=4.0, bright=0.5):
    """Karplus-Strong plucked string, block-vectorised."""
    f = hz(name)
    p = int(SR / f)
    n = int(dur * SR)
    y = np.zeros(n + p + 1)
    burst = rng.uniform(-1, 1, p)
    burst = np.convolve(burst, np.ones(3) / 3, "same") if bright < 0.6 else burst
    y[:p] = burst
    decay = 0.996 if f < 300 else 0.994
    i = p
    while i < n:
        j = min(i + p, n)
        y[i:j] = decay * 0.5 * (y[i - p:j - p] + y[i - p - 1:j - p - 1] if i - p - 1 >= 0 else y[i - p:j - p] * 2)
        i = j
    out = y[:n]
    out = out - np.mean(out)
    body = band(out, 90, 5200)
    return body / (np.max(np.abs(body)) + 1e-9) * env(n, 0.002, dur / 2.2)


def drum(depth=1.0):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = 52 + 70 * np.exp(-t / 0.05)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.45 * depth))
    skin = band(rng.normal(0, 1, n), 80, 900) * np.exp(-t / 0.06) * 0.35
    return tone + skin


def clink():
    """Bronze helmet set down on stone: inharmonic partials over a short knock."""
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for ratio, amp, dec in ((1.0, 1.0, 0.9), (2.32, 0.6, 0.6), (3.91, 0.45, 0.35), (5.63, 0.3, 0.22),
                            (7.8, 0.2, 0.12)):
        out += amp * np.sin(2 * np.pi * 410 * ratio * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    knock = band(rng.normal(0, 1, n), 150, 2500) * np.exp(-t / 0.015)
    return 0.5 * out / np.max(np.abs(out)) + 0.6 * knock


def rustle(dur=0.55):
    """Horsehair crest tossing: grainy band-limited noise in a few gusts."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    am = np.abs(np.sin(np.pi * t / dur)) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    return band(rng.normal(0, 1, n), 1800, 7500) * am


def swish(dur=0.9, lo=200, hi=2500):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return band(rng.normal(0, 1, n), lo, hi) * np.sin(np.pi * t / dur) ** 2


# --- bed: room tone and a low drone ------------------------------------------
t = np.arange(N) / SR
room = band(rng.normal(0, 1, N), 40, 700) * 0.035
fade = np.minimum(1, t / 2.5) * np.minimum(1, (DUR - t) / 3.0)
drone = (np.sin(2 * np.pi * hz("D2") * t) * 0.5 + np.sin(2 * np.pi * hz("A2") * t + 1) * 0.3
         + np.sin(2 * np.pi * hz("D3") * t + 2) * 0.12) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t))
swell = np.interp(t, [0, 3, 7, 7.6, 12, 17, 22, 26, 30], [0, 0.7, 0.6, 0.95, 0.5, 0.75, 0.85, 0.45, 0])
for ch in (0, 1):
    dry[:, ch] += room * fade
    wet_send[:, ch] += drone * swell * fade * 0.05
    dry[:, ch] += drone * swell * fade * 0.025

# --- cues ---------------------------------------------------------------------
def arp(notes, start, gap, gain=0.32, pan0=-0.3, pan1=0.3, dur=4.0):
    for k, nm in enumerate(notes):
        pan = pan0 + (pan1 - pan0) * k / max(1, len(notes) - 1)
        place(lyre(nm, dur), start + k * gap, gain, pan)


place(drum(1.2), at(18), 0.55, 0.0, 0.5)                       # title
arp(["D3", "A3", "D4", "F4", "A4"], at(26), 0.38)
arp(["G4", "E4"], at(96), 0.7, 0.22)
arp(["F4", "D4"], at(132), 0.55, 0.22)                          # Hector reaches
place(drum(0.8), at(177), 0.6, 0.0, 0.45)                       # the child cries out at the plume
place(rustle(), at(175), 0.22, 0.35, 0.3)
place(lyre("D#4", 3.0), at(178), 0.3, -0.2)
place(lyre("A3", 3.0), at(178), 0.22, 0.2)
arp(["D4", "C4", "A3"], at(214), 0.5, 0.2)
place(swish(0.7, 1500, 6000), at(278), 0.12, 0.3)               # helmet lifted, crest brushing
place(rustle(0.8), at(286), 0.14, 0.3)
place(clink(), at(333), 0.5, 0.1, 0.5)                          # laid on the altar
arp(["F4", "A4"], at(352), 0.3, 0.26)                           # he laughs
place(swish(1.0, 150, 1800), at(400), 0.15, 0.0)                # lifts the child
arp(["D4", "F4", "A4", "D5"], at(404), 0.16, 0.3, -0.4, 0.4)
place(lyre("F5", 4.0), at(444), 0.2, 0.2)                       # the kiss
arp(["A4", "F4", "D4"], at(480), 0.42, 0.24, 0.3, -0.3)         # back to his wife
place(drum(1.6), at(526), 0.3, 0.0, 0.6)                        # the caress
for k, nm in enumerate(["D3", "A3", "F4", "A4", "D5"]):
    place(lyre(nm, 6.0), at(527) + k * 0.045, 0.26, -0.5 + 0.25 * k)
arp(["A4", "E4", "F4"], at(610), 0.9, 0.18, -0.2, 0.2, 5.0)     # the quote
place(lyre("D4", 6.0), at(655), 0.22, 0.0)
place(lyre("D3", 6.0), at(655), 0.18, 0.0)

# --- reverb: decaying stereo noise impulse, convolved by FFT ---------------------
ir_n = int(3.2 * SR)
ir_t = np.arange(ir_n) / SR
wet = np.zeros_like(dry)
for ch in (0, 1):
    ir = band(rng.normal(0, 1, ir_n), 120, 6000) * np.exp(-ir_t / 0.75)
    ir[: int(0.012 * SR)] = 0
    L_ = N + ir_n
    nfft = 1 << (L_ - 1).bit_length()
    wet[:, ch] = np.fft.irfft(np.fft.rfft(wet_send[:, ch], nfft) * np.fft.rfft(ir, nfft), nfft)[:N]
wet *= 0.9 / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(dry))
mix = dry + 0.55 * wet
mix *= np.minimum(1, t / 0.3)[:, None] * np.minimum(1, (DUR - t) / 1.5)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.1) * 0.85

os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
path = os.path.join(ROOT, "out", "score.wav")
with wave.open(path, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print("wrote", path)
