"""The sound of "The mother" (Episode 1, scene 10) with its middle on the vase, made with numpy, no recordings. The shore as in the all-3D scene (s10 in
iliad/ep1/sound.py): waves and wind, which go down when she comes, and a low breath for as long as she is there. On the vase everything near is heard:
her dress, her hands, his breath; what he only tells or wishes for is far off, and stops with the words. The thread of his life hums very softly.
The times are those of iliad/test/mother/mother.js; the tools are those of iliad/ep1/sound.py, whose own s10.wav is left as it is.

    <Blender's python> scripts/iliad/mother_vase_sound.py        # renders/iliad/mother/vase/mother_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import LOOP, SR, noise, puff, ring, rng, thud

OUT = os.path.join(os.environ.get("ILIAD", os.path.join(ROOT, "renders", "iliad")), "mother", "vase")
s = S.Scene(10)
s.music = []
if "ILIAD" in os.environ:                                                                          # the performed reading: every sentence begins where it did, so no time here changes; but both speak low, and beside the other scenes it was too soft
    s.loud = 1.17
# as in mother.js
DRAIN, MIST, RISES, TURNS, KNEELS, WHY, HIDE, TALKS, DEBT, KNEES, TROY, DIE, KING, STILL, CHILD, RAISED, TEARS, PAIN, LITTLE, GOES, STAY, KEEP, FIGHT, AWAY, LIGHT = \
    25.33, 25.5, 26.0, 26.25, 27.05, 28.18, 31.14, 38.95, 48.9, 51.62, 54.97, 58.1, 61.6, 63.855, 66.085, 68.405, 71.715, 73.745, 75.065, 79.315, 81.86, 83.4, 84.35, 85.105, 85.825
HOLLOW = s.B(6) + 1.2


def cloth(t, dur=0.45, gain=1.0, pan=0.0):
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


def breath(t, dur=0.9, gain=1.0, pan=0.0, out=True):
    s.add(puff(350, 1500, dur, 0.3 if out else 0.7, 1.6), 0.0075 * gain, pan, t)


def touch(t, gain=1.0, pan=0.0):                                                                   # a hand on skin or hair
    s.add(puff(200, 900, 0.22, 0.35, 1.4), 0.013 * gain, pan, t)


# ---------------------------------------------------------------- the shore, and she who comes out of it
s.shore((0, 1.1), (s.B(1), 1.0), (s.B(1) + 1.4, 0.28), (DRAIN, 0.3), (RISES, 0.55), (KNEELS + 0.5, 0.2), (TALKS, 0.18), (TROY, 0.12), (KING, 0.05), (STILL + 0.6, 0.18), (LITTLE, 0.06), (GOES, 0.16), (AWAY, 0.5), (LIGHT, 0.4), (LIGHT + 2.5, 0.9), (999, 0.95))
s.wind(0.9, (0, 0.6), (s.B(1), 0.6), (s.B(1) + 1, 0.1), (AWAY, 0.1), (LIGHT + 2.5, 0.7), (999, 0.7))
t = np.arange(LOOP * SR) / SR
low = sum(np.sin(2 * np.pi * round(f * LOOP) / LOOP * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (i + 2) * t / LOOP)) / (i + 1) for i, f in enumerate((147, 220.5, 294, 441)))
s.bed(low, 0.0042, (0, 0), (s.B(1) + 0.6, 0), (s.L(1), 1), (TALKS, 0.8), (TROY, 0.3), (KING, 0), (STILL + 0.4, 0.9), (LITTLE, 1.1), (FIGHT, 1.1), (AWAY + 0.5, 0.4), (LIGHT + 1.2, 0), (999, 0))
s.add(puff(700, 4200, 2.2, 0.4), 0.010, 0.1, MIST)
s.add(puff(180, 1400, 1.4, 0.35, 1.3), 0.018, 0.25, RISES - 0.1)                                   # she rises, the water runs off her
for k in range(9):
    s.add(ring(0.10, (rng.uniform(600, 1300), 1, 0.02)), 0.010, 0.25, RISES + 0.35 + 0.11 * k + rng.uniform(0, 0.06))
cloth(TURNS, 0.5, 1.0, -0.15)
cloth(KNEELS, 0.8, 1.8, 0.2)
touch(KNEELS + 1.05, 1.2)
for a, b in ((WHY + 0.2, 30.8),):                                                                 # she strokes him
    for x in np.arange(a, b, 1.31):
        touch(float(x), 0.6)
breath(29.75, 0.9, 1.0, -0.15)                                                                     # he weeps
breath(30.6, 0.35, 0.8, -0.15, False)
touch(HIDE + 0.3, 1.0)
breath(33.0, 0.8, 0.8, -0.15)
breath(35.75, 0.35, 0.9, -0.15, False)                                                             # he says it, and his head goes down
breath(38.3, 0.6, 1.0, -0.15)

# ---------------------------------------------------------------- what he tells her, and what he wishes for: far off
s.turn(TALKS, 1.4, 1.2)
cloth(TALKS + 0.6, 0.5, 1.2, -0.3)
s.steps(TALKS + 1.0, 47.4, 0.78, 0.55, -0.35, -0.7)                                               # the king leads Briseis away
s.steps(TALKS + 1.36, 47.4, 0.78, 0.3, -0.25, -0.6)
s.turn(47.23, 1.2, 0.9)
breath(45.9, 0.9, 1.0, -0.1)
cloth(DEBT - 0.3, 0.35, 1.3, -0.1)
cloth(KNEES - 0.35, 0.5, 1.5, 0.0)
touch(KNEES + 0.15, 1.6, 0.1)                                                                      # he takes hold of her knees
s.turn(TROY - 0.6, 1.4, 1.2)
far = ((0, 0), (TROY - 0.3, 0), (TROY + 0.8, 0.45), (DIE, 0.7), (DIE + 1.3, 1.0), (KING - 0.7, 0.6), (KING - 0.2, 0), (999, 0))
s.crowd(*[(a, 1.1 * v) for a, v in far])
s.bed(noise(35, 140), 0.022, *far)
s.steps(TROY - 0.2, DIE + 0.9, 0.21, 0.55, 0.4, -0.3, 3)                                          # they run past the two of them
s.shout(DIE + 0.1, 1.9, 0.42)
for x, p in ((58.88, 0.1), (59.43, -0.15), (59.88, -0.4)):                                        # three men fall: as in mother.js
    s.shield(x, 1.3, p)
    s.add(thud(88, 0.24), 0.06, p, x + 0.55)
    s.shield(x + 0.72, 0.6, p)
s.staff(KING + 0.3, 0.8, 0.05)                                                                     # and the king stands alone among them

# ---------------------------------------------------------------- she weeps
s.turn(STILL - 0.4, 1.4, 1.0)
breath(64.305, 0.4, 0.8, 0.15, False)
breath(64.805, 1.1, 1.0, 0.15)
touch(CHILD - 0.1, 1.1, 0.05)
for x in np.arange(CHILD + 0.9, RAISED - 0.2, 1.43):
    touch(float(x), 0.6)
cloth(RAISED + 0.05, 0.55, 1.4, 0.2)                                                               # she looks round to the child
s.add(ring(1.6, (587, 1, 0.5), (880, 0.4, 0.35)), 0.0035, 0.3, RAISED + 0.35)
cloth(TEARS - 0.7, 0.5, 1.2, 0.2)
touch(TEARS + 0.55, 1.2)
touch(PAIN + 0.35, 1.3)
s.turn(LITTLE - 0.3, 2.0, 1.0)
u = np.arange(int(4.6 * SR)) / SR                                                                  # the thread
s.add(np.sin(2 * np.pi * 466 * u + 1.2 * np.sin(2 * np.pi * 5.3 * u)) * np.sin(np.pi * u / 4.6) ** 0.8 * (0.7 + 0.3 * np.sin(2 * np.pi * 9.5 * u)), 0.0042, 0.0, LITTLE - 0.1)
s.add(noise(1800, 5200, len(u)) * np.sin(np.pi * u / 4.6) ** 0.8 * (0.5 + 0.5 * np.sin(2 * np.pi * 9.5 * u)), 0.0016, 0.0, LITTLE - 0.1)

# ---------------------------------------------------------------- she goes, and the shore is there again
cloth(GOES - 0.1, 0.9, 1.9, 0.15)
touch(STAY + 0.1, 1.2)
touch(KEEP - 0.1, 1.1)
s.add(puff(700, 4200, 2.4, 0.35), 0.013, 0.2, FIGHT)
s.add(puff(180, 1400, 1.3, 0.5, 1.3), 0.015, 0.3, FIGHT + 0.25)
cloth(AWAY, 0.5, 1.0, -0.15)
breath(AWAY + 0.4, 1.1, 1.0, -0.1)
for i in range(10):                                                                                # water comes into the hollow
    s.add(ring(0.12, (rng.uniform(500, 1100), 1, 0.025)), 0.014, 0.15, HOLLOW + 0.2 * i + rng.uniform(0, 0.08))

os.makedirs(os.path.join(OUT, "voice"), exist_ok=True)
shutil.copyfile(os.path.join(S.R, "voice", "s10.wav"), os.path.join(OUT, "voice", "s10.wav"))
S.R = OUT                                                                                          # (not into iliad/ep1/sound: the s10.wav there belongs to the all-3D scene)
s.write()
os.replace(os.path.join(OUT, "sound", "s10.wav"), os.path.join(OUT, "mother_sound_mix.wav"))
