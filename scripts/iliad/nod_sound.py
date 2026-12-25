"""The sound of "The nod" (Episode 1, scene 12), made with numpy, no recordings. On the ridge there is wind, and it stops when Zeus says
nothing: his silence is the emptiest place of the episode. Thetis is the same low breath as in scene 10. What is far round the vase is
heard by itself: Ocean, the spindle, the ships, the hall. The nod is the deepest sound of the film; the whole vase rings with it.
The times are those of iliad/test/nod/nod.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/nod_sound.py        # renders/iliad/nod/nod_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import LOOP, SR, band, noise, puff, ring, rng, thud

s = S.Scene(12)
s.music = []
END = s.end
# as in nod.js
FEAST, TWELVE, HOME, THERE, COMES, KNEEL, KNEE, CHIN = 3.3, 6.35, 7.75, 8.7, 10.35, 11.35, 12.45, 13.35
AGAIN, FATHER, EVER, HONOUR, SHORT, SNAP, SHAME, TOOK, WIN, UNTIL, OWED, STILL, GRIP = 22.6, 25.45, 26.75, 28.62, 31.05, 32.75, 34.15, 37.75, 40.97, 42.83, 44.3, 45.85, 49.5
PROMISE, GODS, BAD, WIFE, ALLDAY, LOOK, HERA, NOD, DOWN, LOW = 51.6, 55.8, 60.3, 64.4, 67.1, 69.6, 71.5, 73.95, 80.0, 81.7
SEEN, QUARREL, HEPH, CUP, PUFF, LAUGH, DARK = 83.75, 86.0, 88.5, 90.55, 92.0, 93.3, 96.3
HANDS = 18.65, 20.1
(FEAST, TWELVE, HOME, THERE, COMES, KNEEL, KNEE, CHIN, AGAIN, FATHER, EVER, HONOUR, SHORT, SNAP, SHAME, TOOK, WIN, UNTIL, OWED, STILL, GRIP, PROMISE, GODS, BAD, WIFE, ALLDAY, LOOK, HERA, NOD, DOWN, LOW,
 SEEN, QUARREL, HEPH, CUP, PUFF, LAUGH, DARK, *HANDS) = s.now(FEAST, TWELVE, HOME, THERE, COMES, KNEEL, KNEE, CHIN, AGAIN, FATHER, EVER, HONOUR, SHORT, SNAP, SHAME, TOOK, WIN, UNTIL, OWED, STILL, GRIP, PROMISE, GODS, BAD, WIFE, ALLDAY,
                                                              LOOK, HERA, NOD, DOWN, LOW, SEEN, QUARREL, HEPH, CUP, PUFF, LAUGH, DARK, *HANDS)


def cloth(t, dur=0.45, gain=1.0, pan=0.0):
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


def gold(t, f=980, gain=1.0, pan=0.0, dur=0.9):
    """Thin gold: a cup, a crown, a wreath."""
    s.add(ring(dur, (f, 1, 0.16), (f * 2.32, 0.6, 0.11), (f * 4.17, 0.3, 0.05)), 0.012 * gain, pan, t)


def wings(t, n, every=0.31, gain=1.0, pan=0.0, to=None):
    for i in range(n):
        s.add(puff(260, 1700, 0.20, 0.5), 0.017 * gain, pan if to is None else pan + (to - pan) * i / n, t + every * i)


def nag(t, end, f, pan, gain=1.0):
    """A voice going on and on, without words."""
    while t < end:
        n = int(rng.uniform(0.07, 0.13) * SR)
        u, g = np.arange(n) / n, f * rng.uniform(0.88, 1.22)
        x = sum(np.sin(2 * np.pi * h * g * (1 + 0.05 * np.sin(np.pi * u)) * np.arange(n) / SR + h) / h for h in range(1, 9))
        s.add((band(x, 700, 1300, 5) + 0.6 * band(x, 2100, 3100, 5)) * np.sin(np.pi * u) ** 0.7, 0.020 * gain, pan, t)
        t += n / SR + rng.choice([0.015, 0.03, 0.03, 0.16])


# ---------------------------------------------------------------- the wind on the ridge; and the sea, where there is one
s.wind(1.25, (0, 0.9), (1.2, 1.25), (2.2, 0.75), (FEAST - 0.1, 0.7), (FEAST + 0.4, 0), (TWELVE + 0.6, 0), (HOME, 0.9), (THERE + 1, 0.55), (HONOUR - 0.1, 0.5), (HONOUR + 0.2, 0), (STILL - 0.02, 0), (STILL + 0.3, 0.30), (STILL + 1.6, 0.05), (PROMISE, 0.05),
       (PROMISE + 0.8, 0.3), (GODS + 1.5, 0.75), (BAD, 0.5), (WIFE, 0.35), (LOOK, 0.4), (NOD, 0.4), (DOWN - 1.4, 0.22), (DOWN, 0), (SEEN - 0.3, 0), (SEEN + 0.4, 0.8), (QUARREL - 0.05, 0.6), (QUARREL + 0.15, 0), (999, 0))
s.sea((0, 0), (FEAST + 0.2, 0), (FEAST + 0.9, 1.5), (TWELVE, 1.4), (TWELVE + 0.9, 0), (HONOUR - 0.05, 0), (HONOUR + 0.3, 1.1), (WIN - 0.1, 0.9), (WIN + 0.2, 0.4), (UNTIL, 0.9), (STILL - 0.15, 0.9), (STILL, 0), (DARK + 0.3, 0), (END - 0.5, 1.1), (END, 1.1))

# ---------------------------------------------------------------- up through the clouds to the throne; the edge of the world; twelve days
s.add(puff(180, 1500, 3.0, 0.45, 1.6), 0.020, 0.0, 0.0)
s.turn(FEAST - 0.15, 1.5, 1.2)
t0 = np.arange(int(1.1 * SR)) / SR                                                                # wine
s.add(noise(500, 2600, len(t0)) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t0)) * np.sin(np.pi * t0 / 1.1), 0.007, 0.15, FEAST + 0.55)
gold(FEAST + 1.5, 870, 0.8, -0.1)
gold(FEAST + 2.05, 1040, 0.5, -0.1)
s.turn(TWELVE, 2.0, 1.4)
for i in range(12):                                                                               # each sun has one note, and they go down
    q = min(max((3300 - (2500 - 178 * i)) / 3300, 0), 1)
    p = float(np.interp(q, [x * x * (3 - 2 * x) for x in np.linspace(0, 1, 200)], np.linspace(0, 1, 200)))
    f = 660 * 2 ** (-i / 12 * 1.6)
    s.add(ring(0.7, (f, 1, 0.16), (f * 2.01, 0.35, 0.10)) * np.minimum(1, np.arange(int(0.7 * SR)) / (0.02 * SR)), 0.0075, 0.4 - 0.07 * i, TWELVE + 1.75 * p)
wings(TWELVE + 0.1, 6, 0.31, 0.7, 0.2, 0.0)
wings(HOME + 0.35, 4, 0.12, 1.0, -0.2)
s.add(puff(800, 3800, 0.06, 0.1), 0.020, -0.2, HOME + 0.78)                                       # its claws

# ---------------------------------------------------------------- Thetis: a low breath, no footsteps
t = np.arange(LOOP * SR) / SR
breath = sum(np.sin(2 * np.pi * round(f * LOOP) / LOOP * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (i + 2) * t / LOOP)) / (i + 1) for i, f in enumerate((147, 220.5, 294, 441)))
s.bed(breath, 0.0042, (0, 0), (THERE - 0.1, 0), (THERE + 0.9, 1), (HONOUR - 0.2, 0.9), (HONOUR + 0.1, 0), (STILL, 0), (GRIP, 0.05), (PROMISE, 0.8), (BAD, 1), (WIFE, 0.5), (NOD, 0.7), (DOWN, 0.8), (LOW - 0.1, 0), (999, 0))
cloth(THERE + 0.1, 1.1, 0.8, 0.25)
cloth(COMES + 0.1, 0.8, 0.9, 0.2)
cloth(KNEEL + 0.1, 0.8, 1.4, 0.1)
s.add(thud(92, 0.25), 0.040, 0.1, KNEEL + 0.78)
for a in (KNEE + 0.45, CHIN + 0.6, *HANDS):                                                 # a hand is laid on him
    s.add(puff(200, 1100, 0.14, 0.15), 0.017, 0.05, a)
s.turn(AGAIN, 1.8)
for i, p in enumerate((-0.4, 0.4, -0.75, 0.75)):                                                  # the same picture again, and again
    s.add(ring(1.4, (294, 1, 0.35), (441, 0.7, 0.3), (882, 0.3, 0.2)) * np.minimum(1, np.arange(int(1.4 * SR)) / (0.05 * SR)), 0.0075 * (1 if i < 2 else 0.6), p, AGAIN + 0.1 + 0.5 * (i // 2) + 0.06 * (i % 2))

# ---------------------------------------------------------------- the hundred arms; his short life; the ships; what he is owed
s.bed(noise(32, 120), 0.030, (0, 0), (EVER - 0.1, 0), (EVER + 0.5, 1), (HONOUR - 0.3, 0.8), (HONOUR, 0), (999, 0))
for a in np.sort(rng.uniform(EVER, EVER + 0.95, 24)):
    s.add(puff(180, 1300, 0.16, 0.5), 0.013, rng.uniform(-0.7, 0.7), float(a))
s.turn(HONOUR - 0.05, 0.9, 0.8)
n = int((SNAP - HONOUR - 0.1) * SR)                                                               # the spindle turns, and it stops
u = np.arange(n) / SR
s.add(noise(900, 3200, n) * (0.5 + 0.5 * np.sin(2 * np.pi * 4.8 * u)) ** 2 * np.minimum(1, u / 0.5), 0.0050, 0.25, HONOUR + 0.1)
s.add(ring(0.7, (740, 1, 0.09), (1486, 0.6, 0.06), (3010, 0.4, 0.03)), 0.055, 0.2, SNAP)
s.add(puff(1800, 7000, 0.07, 0.03), 0.030, 0.2, SNAP)
for d, g in ((0.455, 1), (0.60, 0.5), (0.70, 0.28)):
    s.add(ring(0.18, (330, 1, 0.03), (890, 0.6, 0.02), (1700, 0.3, 0.012)), 0.060 * g, 0.25, SNAP + d)
s.steps(SHAME + 0.1, SHAME + 1.45, 0.48, 0.9, 0.7, 0.35)                                          # the king comes, and takes her with him; and then there is only the sea
cloth(TOOK - 0.55, 0.5, 1.4, 0.2)
s.steps(TOOK + 0.5, WIN - 0.35, 0.52, 0.8, 0.3, 0.6)
s.shore((0, 0), (SHAME - 0.1, 0), (SHAME + 0.5, 0.4), (TOOK, 0.4), (TOOK + 1.5, 0.8), (WIN - 0.25, 0.8), (WIN, 0), (999, 0))
s.bed(noise(38, 130), 0.034, (0, 0), (WIN - 0.1, 0), (WIN + 0.15, 1), (UNTIL - 0.15, 1), (UNTIL + 0.05, 0), (999, 0))
s.steps(WIN, UNTIL - 0.05, 0.145, 0.9, -0.5, -0.1, 3)
s.steps(WIN, UNTIL - 0.05, 0.38, 1.7, 0.2, 0.2, 2)
for a, p in ((WIN + 0.15, 0.3), (WIN + 0.62, 0.0), (WIN + 0.95, 0.5), (WIN + 1.4, 0.2)):
    s.shield(a, 1.3, p)
s.shout(WIN + 0.05, 1.7, 0.45)
s.steps(UNTIL + 0.1, OWED + 0.15, 0.48, 0.9, 0.3, 0.1)
gold(UNTIL + 0.7, 455, 1.0, 0.4, 1.2)
cloth(OWED - 0.1, 0.8, 1.5, 0.1)

# ---------------------------------------------------------------- he says nothing. She says it once more
wings(STILL + 2.05, 3, 0.09, 0.45, -0.3)                                                                 # the bird shakes itself: that is all there is
s.add(puff(250, 1500, 0.35, 0.3), 0.020, 0.05, GRIP + 0.4)                                        # she holds on tighter
s.turn(GODS - 0.1, 2.0, 0.9)
for i in range(4):                                                                                # they stand there like stones
    s.add(thud(58 - 3 * i, 0.55), 0.075, 0.1 + 0.2 * i, GODS + 0.25 + 0.33 * i)

# ---------------------------------------------------------------- "a bad business"
s.add(puff(180, 1300, 1.25, 0.35, 1.3), 0.030, -0.05, BAD + 0.05)                                 # he breathes out
cloth(BAD + 1.0, 0.5, 1.0, -0.05)
nag(WIFE + 0.35, LOOK + 0.05, 430, -0.45, 0.65)
nag(ALLDAY, LOOK + 0.05, 495, 0.35, 0.65)
nag(ALLDAY + 0.42, LOOK + 0.05, 455, 0.7, 0.6)
nag(ALLDAY + 0.84, LOOK + 0.05, 520, -0.75, 0.6)
cloth(LOOK + 0.05, 0.4, 0.9, -0.1)
gold(HERA + 0.3, 1460, 0.45, -0.6)                                                                # a crown, behind the cloud
gold(HERA + 0.52, 1720, 0.3, -0.6)

# ---------------------------------------------------------------- the nod
s.bed(noise(26, 78), 0.052, (0, 0), (NOD + 1, 0), (DOWN - 0.6, 0.18), (DOWN + 0.6, 0.5), (LOW - 0.12, 1), (LOW, 0), (999, 0))
s.add(puff(400, 2400, 1.5, 0.75, 1.2), 0.012, -0.05, DOWN + 0.2)                                  # the hair slides forward
t = np.arange(int(3.4 * SR)) / SR
s.add(np.sin(2 * np.pi * (41 * t + 0.9 * (1 - np.exp(-t / 0.05)))) * np.exp(-t / 0.85) + 0.6 * np.sin(2 * np.pi * 61.5 * t) * np.exp(-t / 0.6) + 0.55 * np.sin(2 * np.pi * 82 * t) * np.exp(-t / 0.45) + 0.3 * np.sin(2 * np.pi * 123 * t) * np.exp(-t / 0.3), 0.22, 0, LOW)
s.add(noise(30, 130, len(t)) * np.exp(-t / 0.7), 0.090, 0, LOW)
s.add(sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t / d) for i, (f, a, d) in enumerate(((187, 1, 0.8), (446, 0.55, 0.5), (803, 0.3, 0.3), (1290, 0.14, 0.2)))) * (0.55 + 0.45 * np.sin(2 * np.pi * 11 * t)), 0.044, 0, LOW)        # clay
for i in range(16):                                                                               # it rattles where it stands
    s.add(ring(0.10, (rng.uniform(900, 1500), 1, 0.012), (rng.uniform(2200, 3600), 0.5, 0.008)), 0.040 * np.exp(-i / 6), rng.uniform(-0.3, 0.3), LOW + 0.04 + 0.075 * i + rng.uniform(0, 0.02))
s.add(puff(3000, 9000, 1.7, 0.2, 2.0), 0.011, 0.2, LOW + 0.2)                                     # dust from the rim
s.add(puff(2600, 8000, 1.4, 0.3, 2.0), 0.008, -0.3, LOW + 0.5)

# ---------------------------------------------------------------- she is gone, and Hera is there
s.add(puff(400, 2600, 0.8, 0.35, 1.3), 0.024, 0.4, SEEN + 0.02)
s.add(thud(74, 0.5), 0.085, 0.75, SEEN + 1.14)                                                    # the sea, far down
s.add(puff(350, 5200, 1.1, 0.04, 2.4), 0.030, 0.75, SEEN + 1.14)
gold(SEEN + 0.55, 1460, 0.5, -0.5)
cloth(SEEN + 0.4, 0.9, 1.0, -0.5)
s.steps(SEEN + 0.54, SEEN + 1.32, 0.38, 0.8, -0.55, -0.4)                                          # Hera, three steps up

# ---------------------------------------------------------------- the hall
s.crowd((0, 0), (QUARREL - 0.1, 0), (QUARREL + 0.3, 0.55), (HEPH, 0.4), (PUFF, 0.35), (LAUGH, 0.3), (LAUGH + 0.5, 1.0), (DARK, 0.7), (DARK + 1.2, 0), (999, 0))
nag(QUARREL + 0.05, QUARREL + 1.35, 470, -0.3, 1.25)
s.bed(noise(34, 120), 0.050, (0, 0), (QUARREL + 0.9, 0), (QUARREL + 1.45, 1), (HEPH - 0.1, 0.5), (HEPH + 0.2, 0), (999, 0))       # the thunderbolt
for a in np.sort(rng.uniform(QUARREL + 1.05, HEPH - 0.15, 26)):
    s.add(puff(1500, 9000, 0.03, 0.05), 0.024 * rng.random() ** 1.5, 0.25, float(a))
way = lambda t: -580 + 528 * (t - HEPH + 0.15) / (CUP - 0.5 - HEPH + 0.15)
tt = np.arange(HEPH - 0.15, CUP - 0.5, 0.004)
for a, k in ((a, int(np.floor(way(a) / 58))) for a, b in zip(tt, tt[1:]) if np.floor(way(a) / 58) != np.floor(way(b) / 58)):                              # lame: one foot is heavier
    s.steps(a, a + 0.01, 0.5, 1.7 if k % 2 else 0.7, -0.6 + 0.6 * (way(a) + 580) / 528)
for i in range(6):                                                                                # the wine in the jug
    s.add(ring(0.12, (rng.uniform(420, 760), 1, 0.03)), 0.013, -0.3 + 0.06 * i, HEPH + 0.15 + 0.27 * i)
cloth(CUP - 0.5, 0.3, 0.9, 0.0)
gold(CUP + 0.12, 930, 1.3, -0.15, 1.2)
gold(CUP + 0.30, 1120, 0.6, -0.15)
for i in range(4):                                                                                # he puffs
    s.add(puff(350, 1900, 0.13, 0.4, 1.2), 0.016, 0.05, PUFF - 0.11 + 0.28 * i)
    s.add(puff(500, 3300, 0.20, 0.25, 1.4), 0.030, 0.08, PUFF + 0.02 + 0.28 * i)
s.laugh(LAUGH - 0.05, 3.4, 1.15)
s.laugh(LAUGH + 0.9, 3.0, 0.8)
s.turn(DARK, 2.0, 1.3)

s.write()
OUT = os.path.join(S.R, "..", "nod")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s12.wav"), os.path.join(OUT, "nod_sound_mix.wav"))
