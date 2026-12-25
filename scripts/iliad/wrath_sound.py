"""The sound of "The wrath" (Episode 1, scene 2), made with numpy, no recordings but one phrase of the duduk, at the title. It begins with
one man's steps, and at the end the same steps come again: they are those of Achilles. Everything that falls is heard twice, the bronze and
then the body. The souls squeak as they go under the earth (23.101). When Zeus' eagle has gone over, nothing is heard at all. The spindles
at home whirr until the word "waiting", and the looms knock nine times, once for every year.
The times are those of iliad/test/wrath/wrath.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/wrath_sound.py        # renders/iliad/wrath/wrath_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import LOOP, SR, band, noise, puff, ring, rng, thud

MORE, OFF = 2.475, 50.3          # as in wrath.js: the line about Helen is longer than it was, and all that is written below for a time after OFF comes MORE later


def real(t):
    return t + MORE if t >= OFF else t


class Scene(S.Scene):
    clock = False                                                                                  # True: the times given to add() are those of the clock

    def add(self, x, gain, pan=0.0, t=0.0):
        super().add(x, gain, pan, t if self.clock else real(t))

    def level(self, keys):
        return super().level([(k[0] if self.when else real(k[0]), k[1]) for k in keys])


s = Scene(2)
s.music = []
s.clock = bool(s.when)                                                                             # when another reading is heard (retime.py), all times go by the clock
s.now()                                                                                            # (and the rest goes softer under its words, not under those of the film's reading)


def here(*ts):
    """Where times that are written below are in the reading that is heard, as AT() in wrath.js."""
    ts = tuple(s.moment(real(t)) if s.when else t for t in ts)
    return ts if len(ts) > 1 else ts[0]


END = s.end if s.when else s.end - MORE
# as in wrath.js
WRATH, SOULS, LEFT, DOGS, BIRDS, ZEUS, HUSH, TITLE, BEACH = 5.62, 11.45, 15.05, 17.1, 17.85, 19.72, 22.3, 24.05, 27.2
NINE, HOME, CHILDREN, WAITING, PLAIN, TROY, WOMAN = 31.48, 37.03, 40.15, 41.19, 42.15, 45.55, 49.72
SHIPS, CAME = 51.02, 51.48                                                                         # (by the clock)
LEFT2, TOOK, HELEN, KING, POWER, BEST, MOTHER, FATHER, CUT, DIE = 56.31, 57.16, 58.44, 62.73, 64.17, 69.9, 73.27, 76.24, 78.5, 79.02
# when he is hit, where (-1 to 1), slow or quick, an arrow or not
MEN = [(5.62, -0.05, 1, 0), (7.5, -0.4, 0, 0), (8.15, 0.2, 1, 1), (8.95, -0.3, 0, 1), (9.5, 0.55, 0, 1), (9.95, 0.05, 0, 1), (10.45, -0.6, 0, 1), (10.85, 0.35, 0, 1), (11.5, 0.7, 0, 1), (12.1, -0.15, 0, 1), (12.75, -0.45, 0, 1), (13.4, 0.4, 0, 1), (14.5, 0.1, 1, 1)]
(WRATH, SOULS, LEFT, DOGS, BIRDS, ZEUS, HUSH, TITLE, BEACH, NINE, HOME, CHILDREN, WAITING, PLAIN, LEFT2, TOOK, HELEN, KING, POWER, BEST, MOTHER, FATHER, CUT, DIE) = here(
    WRATH, SOULS, LEFT, DOGS, BIRDS, ZEUS, HUSH, TITLE, BEACH, NINE, HOME, CHILDREN, WAITING, PLAIN, LEFT2, TOOK, HELEN, KING, POWER, BEST, MOTHER, FATHER, CUT, DIE)
TROY, WOMAN, SHIPS, CAME = map(s.moment, (TROY, WOMAN, SHIPS, CAME))
MEN = [(here(t), *m) for t, *m in MEN]


def cloth(t, dur=0.45, gain=1.0, pan=0.0):
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


def soft(x, rise):
    return x * np.minimum(1, np.arange(len(x)) / (rise * SR))


def bronze(t, f, gain=1.0, pan=0.0, dur=1.0):
    s.add(ring(dur, (f, 1, 0.20), (f * 2.3, 0.6, 0.14), (f * 4.1, 0.3, 0.07)), 0.015 * gain, pan, t)


def wings(t, n, every, gain=1.0, pan=0.0, to=None, lo=300, hi=1900):
    for j in range(n):
        s.add(puff(lo, hi, every * 0.8, 0.5), 0.012 * gain * (0.5 + 0.5 * j / max(1, n - 1)), pan if to is None else pan + (to - pan) * j / max(1, n - 1), t + every * j)


def glide(dur, f0, f1, shake=0.0):                                                                # a voice without a body: thin, and going down
    n = int(dur * SR)
    u = np.arange(n) / n
    f = f0 * (f1 / f0) ** u * (1 + shake * np.sin(2 * np.pi * 23 * u * dur))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.35 * np.sin(2 * ph)) * np.sin(np.pi * u) ** 0.7


def croak(t, gain=1.0, pan=0.0, f=34):
    n = int(0.34 * SR)
    u = np.arange(n) / n
    s.add(band(rng.normal(0, 1, n) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * f * u * 0.34))), 480, 1900) * np.sin(np.pi * u) ** 0.6, 0.040 * gain, pan, t)


# ---------------------------------------------------------------- one man walks in, and another; and then many
s.wind(0.8, (0, 0.4), (3, 0.6), (HUSH - 3, 0.8), (HUSH - 0.4, 1.3), (HUSH + 0.6, 0.05), (TITLE + 1, 0), (BEACH, 0.3), (BEACH + 1.4, 1.0), (HOME, 0.5), (PLAIN, 0.6), (PLAIN + 1.2, 1.3), (TROY + 0.5, 0.7), (here(50.3), 0.5), (here(51.6), 0), (here(64.6), 0), (here(66.2), 0.9), (here(70.5), 0.5), (CUT - 0.05, 0.4), (CUT + 0.05, 0), (999, 0))
s.steps(here(5.05) - 4.35, here(5.05), 0.44, 1.5, -0.85, -0.12)
s.steps(here(4.9) - 3.25, here(4.9), 0.46, 1.1, 0.85, 0.12)
s.steps(here(3.6), here(9.0), 0.17, 0.65, -0.9, -0.3, 2)
s.steps(here(7.4), here(13.3), 0.19, 0.60, 0.8, 0.0, 2)
s.steps(here(9.0), here(14.4), 0.24, 0.55, -0.5, 0.0, 1)
s.shout(WRATH + 0.05, 1.1, 0.16)
s.add(puff(500, 2600, 0.24, 0.8, 1.0), 0.026, 0.05, WRATH - 0.24)                                  # the lunge
s.add(puff(400, 2300, 0.30, 0.7, 1.0), 0.024, -0.1, MEN[1][0] - 0.28)                             # the throw
for i, (t, p, slow, arrow) in enumerate(MEN):
    g = 1.25 if i == 0 else 0.95 if slow else 0.62
    if arrow:                                                                                     # it sings, and stops
        s.add(puff(1700, 6200, 0.27, 0.9, 1.0), 0.016 * (0.7 + 0.3 * slow), float(np.clip(p + 0.3, -0.9, 0.9)), t - 0.27)
    s.add(thud(rng.uniform(120, 150), 0.18), 0.11 * g, p, t)
    s.add(puff(700, 3400, 0.05, 0.03), 0.040 * g, p, t)
    s.shield(t + 0.60, 1.05 * g, p)
    if slow:
        s.add(thud(84, 0.25), 0.075 * g, p, t + 0.64)                                              # his knee
        s.shield(t + 0.92, 0.4 * g, p)
    s.add(thud(rng.uniform(56, 68), 0.45), 0.17 * g, p, t + (1.40 if slow else 0.78))                # and he
    s.add(puff(80, 520, 0.2), 0.030 * g, p, t + (1.40 if slow else 0.78))
    if i:
        s.add(ring(0.3, (rng.uniform(280, 340), 1, 0.05), (870, 0.5, 0.03)), 0.022 * g, p, t + 0.66)       # a spear
s.crowd((0, 0), (here(4), 0), (here(6), 0.35), (here(10), 0.9), (here(13.2), 0.7), (here(15.2), 0), (999, 0))

# ---------------------------------------------------------------- the souls
for i, (a, p) in enumerate(((0, -0.1), (0.42, -0.4), (0.8, -0.25), (1.1, 0.15), (1.35, 0.0), (1.62, -0.5), (1.9, 0.35))):
    at = SOULS + a
    wings(at + 0.2, 7, 0.115, 0.45, p, None, 900, 4200)
    s.add(glide(0.62, rng.uniform(2500, 3100), rng.uniform(1500, 1800), 0.03), 0.0052, p, at + 0.72)
    s.add(glide(0.55, rng.uniform(1700, 1900), rng.uniform(420, 520), 0.03), 0.0056, p, at + 1.2)
    s.add(puff(60, 420, 0.5, 0.2), 0.016, p, at + 1.62)                                            # the ground closes

# ---------------------------------------------------------------- the dogs and the birds; the will of Zeus
for a, p0, p1 in ((LEFT + 0.35, -0.9, -0.5), (LEFT + 0.85, 0.9, 0.5)):
    for x in np.arange(a, a + 1.9, 0.115):
        s.add(puff(900, 4200, 0.05, 0.2), 0.010, float(p0 + (p1 - p0) * (x - a) / 1.9), float(x))
for a, p in ((17.55, -0.5), (18.1, 0.5), (18.55, -0.5), (18.95, 0.5), (19.3, -0.5)):                # they sniff
    for k in range(3):
        s.add(puff(1100, 4600, 0.09, 0.6), 0.013, p, here(a) + 0.13 * k)
for a, p0, p1 in ((16.5, -0.9, -0.2), (16.95, 0.9, 0.3), (17.25, -0.9, -0.35), (17.5, 0.9, 0.2), (17.7, 0.9, 0.6), (17.85, -0.8, 0.05)):
    wings(here(a) + 0.1, 8, 0.13, 0.8, p0, p1)
croak(here(18.62), 1.0, 0.25)
croak(here(19.02), 0.8, 0.25, 31)
s.bed(noise(34, 105), 0.045, (0, 0), (ZEUS - 0.8, 0), (ZEUS + 0.9, 1), (HUSH - 0.9, 0.9), (HUSH + 0.3, 0), (999, 0))
for a, p in ((-0.57, 0.8), (0.63, 0.35), (1.83, 0.0), (3.03, -0.5)):                               # one beat of such wings
    s.add(puff(70, 620, 1.1, 0.5, 1.4), 0.060, p, ZEUS + a)
    s.add(puff(400, 2200, 0.8, 0.5, 1.4), 0.010, p, ZEUS + a + 0.1)
s.add(soft(thud(41, 2.4), 0.05), 0.12, 0, here(21.52))                                                  # and very far away, thunder

# ---------------------------------------------------------------- the title: one phrase
s.turn(HUSH + 0.1, 2.0, 1.5)
s.duduk(TITLE - 0.05, 7.4, 2.8)
s.turn(BEACH, 1.8, 1.2)

# ---------------------------------------------------------------- nine years on this beach
s.shore((0, 0), (BEACH + 0.2, 0), (BEACH + 1.8, 0.75), (NINE - 1, 0.6), (here(35), 0.6), (HOME, 0.28), (PLAIN, 0.35), (PLAIN + 1.6, 0), (999, 0))
for i in range(9):
    s.add(puff(1500, 6500, 0.13, 0.3), 0.034, -0.05, NINE + 0.05 + 0.3 * i)
    s.add(ring(0.12, (520 + 14 * i, 1, 0.018), (1270, 0.5, 0.012)), 0.030, -0.05, NINE + 0.06 + 0.3 * i)
for x in np.sort(rng.uniform(BEACH + 1, PLAIN, 90)):                                               # the grass
    s.add(puff(1900, 7600, float(rng.uniform(0.08, 0.3)), 0.4), 0.0035, float(rng.uniform(-0.6, 0.6)), float(x))
t = np.arange(LOOP * SR) / SR                                                                     # three spindles
s.bed(noise(420, 1500) * (0.5 + 0.5 * np.sin(2 * np.pi * round(3.02 * LOOP) / LOOP * t)) ** 2, 0.0075, (0, 0), (HOME + 0.2, 0), (HOME + 1.2, 1), (WAITING - 0.15, 1), (WAITING + 0.2, 0), (999, 0))
s.bed(sum(np.sin(2 * np.pi * round(f * LOOP) / LOOP * t) * (0.6 + 0.4 * np.sin(2 * np.pi * k * t / LOOP)) for f, k in ((220, 3), (329.6, 5), (440, 4))), 0.0022, (0, 0), (HOME, 0), (HOME + 1.5, 1), (WAITING, 1), (WAITING + 0.9, 0), (999, 0))
for j in range(9):                                                                                # the two looms: a row of cloth for every year (YEARS in wrath.js), knocked up; the weights click. The sound of the loom in scene 3, far away
    at, side = CHILDREN - 0.2 + (WAITING - CHILDREN + 0.25) * (j + 1) / 9, -0.35 if j % 2 else 0.35
    s.add(ring(0.13, (310 + 6 * j, 1, 0.020), (720, 0.7, 0.012), (1510, 0.3, 0.007)), 0.011, side, at)
    s.add(ring(0.08, (1650 + 70 * (j * 5 % 9), 1, 0.011), (3300 + 60 * (j * 4 % 9), 0.5, 0.006)), 0.0022, side, at + 0.05)

# ---------------------------------------------------------------- Troy, and the woman
s.turn(PLAIN, 3.3, 1.4)
s.bed(noise(500, 2600), 0.011, (0, 0), (here(43.0), 0), (here(43.7), 1), (here(44.6), 0), (999, 0))  # the river
s.crowd((TROY - 1.2, 0), (TROY, 0.8), (WOMAN - 0.3, 0.8), (WOMAN + 0.1, 0.12), (here(OFF - 0.01), 0.15), (here(OFF), 0.45), (here(51.6), 0), (here(64.0), 0), (here(66), 0.5), (here(69), 0.5), (here(71.2), 0), (999, 0))
cloth(WOMAN - 0.15, 0.7, 2.4, -0.05)
s.add(soft(ring(2.2, (740, 1, 0.6), (1110, 0.5, 0.5), (1480, 0.25, 0.4)), 0.12), 0.008, -0.05, WOMAN + 0.15)
s.clock = True
s.add(puff(120, 900, 1.5, 0.45, 1.5), 0.020, -0.6, SHIPS - 0.25)                                    # she looks out: one wave, far off, where the ships lie
cloth(CAME, 0.75, 1.7, -0.05)                                                                     # and draws her veil in
s.clock = bool(s.when)

# ---------------------------------------------------------------- the guest
s.turn(here(50.3), 1.7, 1.2)
s.steps(here(53.2) - 2.6, here(53.2), 0.46, 1.1, -0.6, -0.15)
s.fire(0.35, here(51.4), here(60.3), 0.5)
bronze(here(53.46), 620, 1.0, -0.05, 0.6)
cloth(here(54.2), 0.4, 0.8, -0.1)
s.steps(here(55.35), here(60.0), 0.5, 0.9, 0.1, 0.85)                                              # the host goes out
FLOOR = here(55.95) + 0.35
bronze(FLOOR, 560, 2.8, 0.0, 1.2)                                                                 # and his cup is on the floor
for k, d in enumerate((0.22, 0.40, 0.54, 0.65)):
    bronze(FLOOR + d, 640 + 40 * k, 1.5 / (k + 1), 0.05, 0.5)
s.steps(LEFT2 + 0.04, LEFT2 + 0.69, 0.30, 0.9, -0.1, 0.05)
cloth(TOOK - 0.02, 0.25, 1.6, 0.05)
cloth(TOOK + 0.55, 0.5, 1.6, 0.0)
s.steps(HELEN - 0.15, here(60.6), 0.46, 1.0, 0.0, -0.6)
s.steps(HELEN + 0.05, here(60.6), 0.38, 0.7, 0.1, -0.5)
for x in np.arange(HELEN + 0.05, here(60.6), 0.38):                                                     # her necklace
    s.add(ring(0.12, (rng.uniform(3000, 3600), 1, 0.02), (5200, 0.4, 0.012)), 0.006, 0.0, float(x))

# ---------------------------------------------------------------- his brother
s.turn(here(60.1), 1.4, 1.1)
s.steps(here(61.7) - 1.5, here(61.7), 0.42, 1.2, -0.7, -0.25)
for x in here(60.6, 61.05, 61.7):
    s.shield(x, 0.35, -0.3)
s.add(puff(80, 460, 0.14), 0.035, -0.15, KING - 0.42)                                              # a hand on his shoulder
cloth(POWER + 0.05, 0.6, 2.4, 0.0)
s.staff(POWER + 0.55, 1.0, 0.0)
for i in range(3):
    cloth(POWER + 0.78 + 0.14 * i, 0.45, 1.3, 0.3 + 0.15 * i)
s.drum(here(65.12), 0.8)

# ---------------------------------------------------------------- the ships
s.turn(here(65.2), 5.2, 1.2)
s.sea((0, 0), (here(63.9), 0), (here(65.6), 1.7), (here(69.8), 1.5), (here(71.5), 0.8), (CUT - 0.05, 0.8), (CUT + 0.05, 0), (999, 0))
for x in np.arange(here(65.5), here(69.8), 0.95):
    for p in (-0.4, 0.4):
        s.add(puff(250, 1700, 0.55, 0.3), 0.020, p, float(x) + 0.1 * (p > 0))
        s.add(ring(0.12, (240, 1, 0.03), (610, 0.5, 0.02)), 0.026, p, float(x) + 0.1 * (p > 0))
s.shout(here(66.5), 1.6, 0.35)
n = int(1.3 * SR)
u = np.arange(n) / n
s.add(noise(60, 700, n) * np.sin(np.pi * u) ** 0.6 * (0.7 + 0.3 * np.sin(2 * np.pi * 17 * u)), 0.045, -0.35, here(69.3))     # a keel on sand
s.steps(here(69.0), here(70.5), 0.52, 1.3, -0.4, 0.0)
s.staff(here(70.62), 1.1, 0.1)                                                                         # the spear of ash

# ---------------------------------------------------------------- a goddess, and a man
s.add(puff(220, 3000, 1.6, 0.5, 1.4), 0.050, -0.4, MOTHER - 0.8)
for x in np.sort(rng.uniform(MOTHER - 0.2, MOTHER + 1.6, 26)):                                      # it drips from her
    f = rng.uniform(1300, 2900)
    s.add(ring(0.09, (f, 1, 0.012), (f * 1.6, 0.4, 0.008)), 0.008, float(rng.uniform(-0.6, -0.2)), float(x))
s.add(soft(ring(3.0, (440, 1, 0.9), (660, 0.6, 0.8), (1320, 0.3, 0.5), (2640, 0.12, 0.25)), 0.35), 0.012, -0.35, MOTHER - 0.1)
for x in np.arange(FATHER - 1.04, FATHER + 0.95, 0.40):                                             # his stick, and his feet
    s.staff(float(x), 0.34, float(np.interp(x, (FATHER - 1.04, FATHER + 0.96), (0.8, 0.4))))
    s.steps(float(x) + 0.2, float(x) + 0.21, 0.5, 0.7, 0.5)
s.add(puff(180, 1300, 1.0, 0.4, 1.3), 0.018, 0.4, FATHER + 1.35)
s.add(puff(250, 1500, 0.8, 0.4), 0.020, -0.4, here(77.95))

# ---------------------------------------------------------------- "So he will die, like the rest": the steps of the first man
s.bed(noise(34, 105), 0.030, (0, 0), (CUT, 0), (CUT + 0.6, 1), (END - 0.5, 1), (END, 0.2))
s.steps(CUT + 0.12, CUT + 2.1, 0.44, 1.7, -0.8, -0.45)
wings(DIE + 0.15, 3, 0.14, 0.7, 0.2)
s.staff(CUT + 2.2, 0.8, -0.4)

s.write()
OUT = os.path.join(S.R, "..", "wrath")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s2.wav"), os.path.join(OUT, "wrath_sound_mix.wav"))
