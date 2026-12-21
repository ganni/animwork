"""Ambience and sound effects for the 3D farewell film, synthesised with numpy (no licensed audio).

Run with Blender's bundled Python:
  /Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13 scripts/cast/fx.py
Writes out/farewell_fx.wav (48 kHz stereo). Cue times follow the shot lengths in anim.py.
"""
import os, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR, FPS = 48000, 24
SHOT_FRAMES = [120, 96, 96, 132, 108, 96, 96, 120, 144, 168, 96, 168]
_rendered = [os.path.join(ROOT, "renders", "anim", f"shot_{i:02d}") for i in range(1, 13)]
if all(os.path.isdir(d) and os.listdir(d) for d in _rendered):          # follow what was actually rendered
    SHOT_FRAMES = [len([f for f in os.listdir(d) if f.endswith(".png")]) for d in _rendered]
START = np.concatenate([[0], np.cumsum(SHOT_FRAMES)]) / FPS        # shot k (1-based) starts at START[k-1]
DUR = START[-1] + 5.0                                               # the end card on black
N = int(SR * DUR)
rng = np.random.default_rng(11)
out = np.zeros((N, 2))


def shot_t(k, u):
    """Time of fraction u through shot k."""
    return START[k - 1] + u * SHOT_FRAMES[k - 1] / FPS


def band(sig, lo, hi):
    S = np.fft.rfft(sig)
    f = np.fft.rfftfreq(len(sig), 1 / SR)
    mask = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(S * mask, len(sig))


def place(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0:
        return
    sig = sig[: N - i] * gain
    out[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2)
    out[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)


def step(weight=1.0, bright=1.0):
    """A sandalled foot on stone: low thud plus a short grit scuff."""
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    thud = band(rng.normal(0, 1, n), 60, 420) * np.exp(-t / 0.03) * weight
    grit = band(rng.normal(0, 1, n), 1500, 6000 * bright) * np.exp(-t / 0.012) * 0.35
    return thud + grit


def jingle():
    """Bronze fittings shifting: a few small inharmonic taps."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for _ in range(3):
        f0 = rng.uniform(1800, 3200)
        d = rng.uniform(0, 0.06)
        tt = np.clip(t - d, 0, None)
        for r, a in ((1, 1), (2.7, 0.5), (5.1, 0.25)):
            s += a * np.sin(2 * np.pi * f0 * r * tt) * np.exp(-tt / 0.05) * (t >= d)
    return s / (np.max(np.abs(s)) + 1e-9)


def clink(f0=410, ring=0.9):
    """Bronze helmet on stone: inharmonic partials over a knock."""
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for r, a, dec in ((1.0, 1.0, ring), (2.32, 0.6, ring * 0.66), (3.91, 0.45, ring * 0.4), (5.63, 0.3, 0.22)):
        s += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    knock = band(rng.normal(0, 1, n), 150, 2500) * np.exp(-t / 0.015)
    return 0.5 * s / np.max(np.abs(s)) + 0.6 * knock


def rustle(dur=0.8):
    """Horsehair crest tossing."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    am = np.sin(np.pi * t / dur) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    return band(rng.normal(0, 1, n), 1800, 7500) * am


def cloth(dur=0.7):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return band(rng.normal(0, 1, n), 400, 3000) * np.sin(np.pi * t / dur) ** 2


# --- bed: dusk wind and a far murmur from the plain ---------------------------------------------------------
t = np.arange(N) / SR
gust = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t) * np.sin(2 * np.pi * 0.023 * t + 1)
wind = band(rng.normal(0, 1, N), 120, 900) * gust * 0.05
far = band(rng.normal(0, 1, N), 200, 600) * 0.012
fade = np.minimum(1, t / 1.5) * np.clip((START[-1] + 3.0 - t) / 3.0, 0, 1)
for ch in (0, 1):
    out[:, ch] += (wind + far) * fade

# --- 1: Hector strides across the court, going away from us ---------------------------------------------------
for i, tt in enumerate(np.arange(0.25, 4.9, 0.56)):
    g = 0.5 * (1 - tt / 7)
    place(step(1.0), shot_t(1, 0) + tt, g, pan=0.25)
    if i % 2 == 0:
        place(jingle(), shot_t(1, 0) + tt + 0.03, g * 0.18, pan=0.25)

# --- 2: Andromache running down the stairs, the nurse behind ---------------------------------------------------
for tt in np.arange(0.1, 4.0, 0.62):
    place(step(0.6, 1.2), shot_t(2, 0) + tt, 0.32, pan=-0.2)
for tt in np.arange(0.4, 4.0, 0.95):
    place(step(0.5, 0.8), shot_t(2, 0) + tt, 0.12, pan=-0.4)

# --- 6: the crest nods and the boy shrinks from it ------------------------------------------------------------
place(rustle(0.9), shot_t(6, 0.05), 0.09, pan=0.3)
place(rustle(0.6), shot_t(6, 0.3), 0.07, pan=0.3)
place(cloth(0.8), shot_t(6, 0.42), 0.1)

# --- 8: helmet lifted off, set on the ground --------------------------------------------------------------------
place(rustle(0.7), shot_t(8, 0.02), 0.08)
place(jingle(), shot_t(8, 0.1), 0.12)
place(clink(), shot_t(8, 0.58), 0.42)

# --- 9: lifting the boy -----------------------------------------------------------------------------------------
place(cloth(1.0), shot_t(9, 0.27), 0.12)
place(jingle(), shot_t(9, 0.3), 0.1)

# --- 10: the boy handed over; cloth -------------------------------------------------------------------------------
place(cloth(0.9), shot_t(10, 0.12), 0.1)
place(cloth(0.7), shot_t(10, 0.3), 0.08)

# --- 11: the helmet goes back on ----------------------------------------------------------------------------------
place(rustle(0.8), shot_t(11, 0.15), 0.08)
place(clink(300, 0.35), shot_t(11, 0.64), 0.22)
place(jingle(), shot_t(11, 0.7), 0.14)

# --- 12: her soft steps going away ------------------------------------------------------------------------------
for tt in np.arange(0.3, 7.0, 0.82):
    place(step(0.4, 0.9), shot_t(12, 0) + tt, 0.14 * (1 - tt / 9), pan=-0.15)

peak = np.max(np.abs(out))
out *= 0.5 / peak
os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
path = os.path.join(ROOT, "out", "farewell_fx.wav")
with wave.open(path, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print(f"wrote {path}: {DUR:.1f} s, shots end at {START[-1]:.2f} s")
