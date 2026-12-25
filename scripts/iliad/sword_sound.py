"""The sound of "The sword" (Episode 1, scene 1), made with numpy, no recordings. In the dark there is the sea; the vase comes with
a low breath and turns to a stop, and then the camp is only just there. The king's hum goes when he pales, the men's when they do, and
what is left is his heart, a brush, a hand. The way back is the vase turning, with fire in the middle of it. The times are those of
iliad/test/sword/sword.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/sword_sound.py        # renders/iliad/sword/sword_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import SR, noise, puff, ring, rng, thud

s = S.Scene(1)
s.music = []
A, B, C, HAND, END = s.L(0), s.L(0, 1), s.L(1), s.E(0), s.end
# as in sword.js
LIGHT, WIDE, BLADE, BREATH, NOBODY, STORY = 2.2, 6.3, B + 0.22, B + 2.5, B + 6.35, B + 7.55
BRUSH, WHITE, GRAB, TURN = HAND + 0.75, HAND + 1.2, HAND + 2.75, HAND + 5.75
(A, B, LIGHT, WIDE, BLADE, BREATH, NOBODY, STORY, BRUSH, WHITE, GRAB, TURN) = s.now(A, B, LIGHT, WIDE, BLADE, BREATH, NOBODY, STORY, BRUSH, WHITE, GRAB, TURN)

s.sea((0, 0), (0.7, 1.7), (LIGHT, 1.7), (WIDE, 1.0), (A, 0.7), (STORY, 0.7), (STORY + 1.0, 0), (99, 0))
s.crowd((0, 0), (WIDE - 0.8, 0), (WIDE + 0.6, 0.55), (NOBODY, 0.5), (NOBODY + 0.8, 0.28), (STORY, 0.28), (STORY + 1.0, 0), (99, 0))
s.turn(LIGHT + 0.2, 3.9, 1.5)                                                         # it comes out of the dark, turning, and stops
low = np.arange(int(4.2 * SR)) / SR
s.add(np.sin(2 * np.pi * 49 * low) * np.sin(np.pi * low / 4.2) ** 2, 0.05, 0, LIGHT)
s.add(thud(58, 0.5), 0.10, 0, WIDE - 0.05)

# the blade: seen, not drawn: one thin note of bronze
s.add(ring(1.8, (2790, 1, 0.55), (4110, 0.35, 0.35), (6720, 0.4, 0.25)), 0.0062, -0.1, BLADE)
s.add(puff(500, 2400, 1.0, 0.75, 1.0), 0.013, 0, BREATH + 0.1)                         # he draws a breath, and holds it

# his heart, when there is nothing else
t = STORY + 0.35
while t < TURN - 0.3:
    if abs(t - GRAB) > 0.25:
        s.add(thud(52, 0.24), 0.080, 0, t)
        s.add(thud(60, 0.18), 0.048, 0, t + 0.20)
    t += 0.86


def stroke(t0, dur, gain, lo, hi):
    """A brush with many hairs, drawn along an arm."""
    n = int(dur * SR)
    u = np.arange(n) / n
    hairs = 0.6 + 0.4 * np.interp(u, np.linspace(0, 1, 90), rng.random(90))
    s.add((noise(lo, hi, n) + 0.5 * noise(3000, 9000, n) * hairs) * hairs * np.minimum(1, u / 0.06) * np.minimum(1, (1 - u) / 0.25), gain, -0.25, t0)


stroke(BRUSH - 0.02, 0.85, 0.017, 600, 3000)                                          # dark, and then white
stroke(WHITE - 0.02, 0.90, 0.019, 900, 4200)
s.add(thud(96, 0.16), 0.095, -0.1, GRAB)                                              # the hand closes
s.add(puff(500, 3000, 0.10, 0.05), 0.030, -0.1, GRAB)
for _ in range(26):                                                                   # hair, pulled tight
    s.add(ring(0.02, (rng.uniform(1400, 3600), 1, 0.003)), 0.011 * rng.random(), -0.1, GRAB + 0.03 + 0.24 * rng.random() ** 0.8)
s.add(thud(70, 0.2), 0.034, -0.1, GRAB + 0.10)                                         # pulled back onto his heels
s.add(puff(600, 2600, 0.42, 0.22, 1.2), 0.016, 0, GRAB + 0.08)

# backwards: the vase turns under everything, the fires go by, and then there is nothing on the clay
s.wind(1.0, (0, 0), (TURN, 0), (TURN + 1.7, 0.9), (END - 1.4, 0.7), (END, 0.15), (99, 0))
s.turn(TURN, 3.2, 1.3)
s.bed(noise(38, 90), 0.020, (0, 0), (TURN, 0), (TURN + 1.7, 1), (END - 1.2, 0.8), (END, 0), (99, 0))
fire = (TURN + 2.5, TURN + 6.0)
s.fire(1.3, *fire, 0.1)
for t in (fire[0] + 0.25, fire[1] - 0.35):                                            # the painted borders pass
    s.add(puff(200, 1400, 0.35, 0.5), 0.016, 0, t)

s.write()
OUT = os.path.join(S.R, "..", "sword")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s1.wav"), os.path.join(OUT, "sword_sound_mix.wav"))
