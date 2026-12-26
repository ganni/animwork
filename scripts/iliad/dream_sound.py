"""The sound of "The dream" (Episode 1, scene 13), made with numpy, no recordings. The dream has four notes, one for each letter of ТРОЙ;
they go round the king's head as the letters do, softer and softer, until they fall on the ground when he loses his staff. The lie is cut
short by an old man snoring. The corn is heard before the men are: a wind in dry ears from right to left. Both blows are the same blow. In
the ring there is a hum that stops when Thersites weeps, and at the end they laugh, and it isn't funny.
The times are those of iliad/test/dream/dream.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/dream_sound.py        # renders/iliad/dream/dream_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import LOOP, SR, band, noise, puff, ring, rng, thud

s = S.Scene(13)
s.music = []
END = s.end
# as in dream.js
DREAM, LIKE, SAYS, ARM, TROY, LIE, WAKE, ROUND, BELIEVES = 8.0, 11.48, 12.55, 13.87, 14.75, 17.62, 19.75, 21.94, 23.98
TEST, THERE, STANDS, HOPELESS, HOME, PEEK, CORN, RUN, GO, ENDED = 25.55, 29.05, 30.36, 31.43, 33.32, 34.2, 35.65, 37.15, 37.77, 39.97
ATHENA, HAND, UP, AGAINST, TAKE, SIR, SIT, PEOPLE, MIND, THANK, RUNS, BLOW, YOU, SITS1, BETTERS, ALL, ONE, THERS, KINGS = 42.25, 43.6, 45.1, 45.75, 47.15, 47.75, 50.9, 52.1, 54.7, 57.13, 58.0, 60.3, 61.8, 63.75, 64.65, 66.5, 67.5, 71.75, 73.1
WHAT, KING, BRONZE, WOMEN, GAVE, ROBBED, WORTH, TOOK, HOME2, CHEW, HIT, LAUGH, WELT, SITS, TEAR, SICK, LAST = 76.675, 77.895, 80.215, 82.245, 83.685, 86.285, 88.665, 91.375, 94.85, 96.19, 99.75, 100.15, 102.3, 104.79, 106.31, 107.84, 109.95
(DREAM, LIKE, SAYS, ARM, TROY, LIE, WAKE, ROUND, BELIEVES, TEST, THERE, STANDS, HOPELESS, HOME, PEEK, CORN, RUN, GO, ENDED, ATHENA, HAND, UP, AGAINST, TAKE, SIR, SIT, PEOPLE, MIND, THANK, RUNS, BLOW, YOU, SITS1, BETTERS, ALL, ONE, THERS, KINGS,
 WHAT, KING, BRONZE, WOMEN, GAVE, ROBBED, WORTH, TOOK, HOME2, CHEW, HIT, LAUGH, WELT, SITS, TEAR, SICK, LAST) = s.now(
    DREAM, LIKE, SAYS, ARM, TROY, LIE, WAKE, ROUND, BELIEVES, TEST, THERE, STANDS, HOPELESS, HOME, PEEK, CORN, RUN, GO, ENDED, ATHENA, HAND, UP, AGAINST, TAKE, SIR, SIT, PEOPLE, MIND, THANK, RUNS, BLOW, YOU, SITS1, BETTERS, ALL, ONE, THERS, KINGS,
    WHAT, KING, BRONZE, WOMEN, GAVE, ROBBED, WORTH, TOOK, HOME2, CHEW, HIT, LAUGH, WELT, SITS, TEAR, SICK, LAST)


def cloth(t, dur=0.45, gain=1.0, pan=0.0):
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


def soft(x, rise):
    return x * np.minimum(1, np.arange(len(x)) / (rise * SR))


def bronze(t, f, gain=1.0, pan=0.0, dur=1.0):
    s.add(ring(dur, (f, 1, 0.20), (f * 2.3, 0.6, 0.14), (f * 4.1, 0.3, 0.07)), 0.015 * gain, pan, t)


NOTES = (392, 466, 587, 523)                                                                      # Т Р О Й


def letter(i, t, gain=1.0, pan=0.0):
    f = NOTES[i]
    s.add(soft(ring(1.3, (f, 1, 0.34), (f * 2.005, 0.45, 0.24), (f * 3.01, 0.2, 0.12)), 0.03), 0.018 * gain, pan, t)


def snore(t, gain=1.0, pan=-0.1):
    n = int(1.05 * SR)
    u = np.arange(n) / n
    rattle = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(np.interp(u, (0, 1), (27, 21))) / SR))
    s.add(band(rng.normal(0, 1, n) * rattle, 130, 900) * np.sin(np.pi * u) ** 0.8 * 1.6, 0.060 * gain, pan, t)
    s.add(puff(500, 2300, 0.75, 0.3, 1.4), 0.017 * gain, pan, t + 1.18)


def sit_down(t, gain=1.0, pan=0.0):
    s.add(puff(80, 460, 0.14), 0.024 * gain, pan, t)
    s.shield(t + 0.08, 0.55 * gain, pan)


# ---------------------------------------------------------------- the dark beach, as scene 12 left it; under the night no wind, and then the morning
s.sea((0, 1.1), (DREAM, 1.0), (DREAM + 2.4, 0.15), (LIE - 0.08, 0.15), (LIE + 0.02, 1.1), (WAKE - 0.12, 1.1), (WAKE, 0.1), (TEST, 0.15), (THERE - 1, 0.6), (CORN, 0.4), (GO, 0.6), (ENDED, 1.6), (ATHENA, 1.2), (ATHENA + 0.5, 0.7), (AGAINST, 0.7), (TAKE, 0.4), (ONE, 0.3),
      (HOME2, 0.3), (HOME2 + 0.6, 0.9), (CHEW, 0.5), (HIT, 0), (SITS, 0.1), (SICK, 0.7), (LAST, 0.6), (END, 0.6))
s.wind(0.9, (0, 0.5), (1.0, 0.8), (DREAM + 2, 0.3), (LIKE, 0.1), (TEST, 0.1), (THERE, 0.35), (PEEK, 0.45), (CORN - 0.2, 0.7), (CORN + 0.8, 2.4), (GO, 1.2), (ENDED, 0.8), (ATHENA, 0.4), (SIR, 0.1), (999, 0.1))
for i in range(4):                                                                                # they sleep
    s.add(puff(180, 900, 1.3, 0.45, 1.3), 0.012, -0.4 if i % 2 else 0.4, 0.3 + 1.15 * i)
s.add(soft(puff(500, 3400, 5.0, 0.55, 1.2), 0.5), 0.012, 0.35, 0.4)                                # the smoke comes over them
s.turn(DREAM - 0.35, 2.9, 1.3)
t = np.arange(LOOP * SR) / SR                                                                     # it stands beside him: something breathes that has no body
air = sum(np.sin(2 * np.pi * round(f * LOOP) / LOOP * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (i + 2) * t / LOOP)) / (i + 1) for i, f in enumerate((196, 293.7, 392, 784, 1174)))
s.bed(air, 0.0040, (0, 0), (DREAM + 1.2, 0), (LIKE, 0.8), (ARM, 1), (LIE - 0.12, 1), (LIE - 0.04, 0), (WAKE, 0), (WAKE + 0.2, 0.8), (WAKE + 1.5, 0), (999, 0))
s.add(puff(700, 4200, 1.0, 0.6), 0.013, 0.2, LIKE - 0.25)                                          # it takes a shape
for i in range(5):                                                                                # small men with small spears
    s.add(ring(0.12, (1650 + 120 * i, 1, 0.02), (3300, 0.5, 0.012)), 0.013, -0.55 + 0.06 * i, ARM + 0.10 + 0.13 * i)
s.steps(ARM + 0.3, LIE - 0.4, 0.45, 0.35, -0.5, -0.4, 2)
for i in range(4):
    letter(i, TROY + 0.05 + 0.13 * i, 1.25, 0.3 - 0.1 * i)
s.shout(TROY + 0.8, 1.3, 0.16)                                                                    # far away, and it isn't true

# ---------------------------------------------------------------- "It's a lie"
snore(LIE + 0.95, 2.2)

# ---------------------------------------------------------------- he wakes, and it goes on round his head
s.add(puff(500, 2900, 0.35, 0.75, 1.0), 0.026, 0.1, WAKE + 0.12)
cloth(WAKE + 0.15, 0.6, 1.8, 0.05)
s.add(thud(84, 0.3), 0.045, 0.05, WAKE + 0.72)
for i in range(4):                                                                                # (sin v = 1: the letter is in front of him)
    k = 0
    while True:
        at = WAKE + (np.pi / 2 - 2.6 + 1.02 * i + 2 * np.pi * k) / 1.9
        k += 1
        if at > TAKE:
            break
        if at < WAKE + 0.8:
            continue
        g = float(np.interp(at, (WAKE, ROUND, BELIEVES, TEST, THERE, HOPELESS, CORN), (0.9, 1.0, 1.0, 0.6, 0.45, 0.35, 0.25))) * (0 if GO - 1.2 < at < AGAINST + 1 else 1)
        letter(i, at - 0.12, g, 0.25)
        letter(i, at + 0.30, 0.45 * g, -0.45)
s.add(puff(200, 1200, 0.8, 0.4, 1.3), 0.018, 0, BELIEVES + 0.1)
cloth(TEST - 0.25, 0.6, 1.3, 0.2)
s.turn(TEST - 0.25, 3.0, 1.1)
s.steps(TEST, THERE - 0.1, 0.52, 1.0, 0.2, 0.0)
for a in np.arange(TEST + 0.4, THERE, 1.04):
    s.staff(float(a), 0.35, 0.1)

# ---------------------------------------------------------------- the assembly
s.crowd((0, 0), (TEST + 0.6, 0), (THERE - 0.6, 0.9), (STANDS - 0.2, 0.8), (STANDS + 0.4, 0.12), (HOPELESS + 1.2, 0.2), (HOME + 0.2, 0.5), (PEEK, 1.0), (CORN, 0.5), (RUN, 1.0), (GO, 2.0), (ENDED, 1.7), (ATHENA, 0.9), (ATHENA + 0.3, 0.2), (AGAINST, 0.5), (AGAINST + 0.3, 1.2), (SIR, 0.9), (SIR + 0.4, 0.45), (PEOPLE, 0.6), (PEOPLE + 1.6, 0.25), (MIND, 0.2),
        (BLOW - 0.6, 0.6), (BLOW + 0.1, 0.1), (YOU, 0.1), (BETTERS + 0.6, 0.4), (ONE, 0.5), (WHAT - 0.2, 0.08), (KING, 0.2), (BRONZE, 0.3), (GAVE, 0.35), (GAVE + 0.4, 0.8), (ROBBED, 0.35), (HOME2, 0.4), (CHEW, 0.6), (HIT - 0.7, 0.25), (HIT - 0.05, 0), (LAUGH, 0.5), (WELT, 0.3), (SITS, 0.05), (SICK - 0.1, 0), (LAST, 0), (LAST + 0.3, 0.9), (END, 0.6))
s.add(puff(200, 1100, 0.32, 0.6), 0.018, 0.2, THERE - 0.02)                                        # the chair
s.staff(STANDS + 0.92, 0.9, 0.15)
s.add(puff(180, 1300, 1.1, 0.35, 1.3), 0.024, 0.1, HOPELESS - 0.05)                                # and he sighs
for i in range(4):                                                                                # on their feet
    s.add(puff(80, 460, 0.13), 0.022, -0.5 + 0.3 * i, HOME + 0.5 + 0.16 * i)

# ---------------------------------------------------------------- corn
rustle = lambda a, dur, g, p0, p1: [s.add(puff(1800, 8200, rng.uniform(0.05, 0.16), 0.3), g * rng.uniform(0.3, 1.0), float(np.clip(p0 + (p1 - p0) * (x - a) / dur + rng.normal(0, 0.12), -0.9, 0.9)), float(x)) for x in np.sort(rng.uniform(a, a + dur, int(90 * dur)))]
rustle(CORN - 0.05, 0.45, 0.011, 0.0, 0.0)
rustle(CORN + 0.40, 1.15, 0.024, 0.75, -0.75)
s.add(puff(180, 1500, 1.9, 0.55, 1.3), 0.050, 0.0, CORN + 0.05)

# ---------------------------------------------------------------- and they go
s.shout(RUN + 0.1, 1.3, 0.7)
s.shout(GO + 0.9, 2.0, 1.15)                                                                      # "cheering"
s.shout(ENDED + 0.3, 1.8, 0.7)
s.steps(RUN, ATHENA - 0.1, 0.115, 0.75, 0.2, -0.2, 3)
s.turn(GO, 2.2, 1.2)
for i, p in enumerate((-0.2, 0.0, 0.2)):                                                          # the props
    s.add(ring(0.25, (210 + 40 * i, 1, 0.045), (560, 0.6, 0.03), (1210, 0.3, 0.02)), 0.085, p, ENDED + 0.14 + 0.12 * i)
    s.add(thud(90, 0.2), 0.060, p, ENDED + 0.48 + 0.12 * i)
n = int(1.5 * SR)
u = np.arange(n) / n
s.add(noise(60, 700, n) * np.sin(np.pi * u) ** 0.6 * (0.7 + 0.3 * np.sin(2 * np.pi * 17 * u)), 0.040, -0.1, ENDED + 0.55)       # a keel on sand
s.add(puff(300, 5200, 1.2, 0.06, 2.0), 0.040, -0.4, ENDED + 1.55)                                  # and in the water
s.add(puff(250, 1500, 0.5, 0.3), 0.030, -0.3, ENDED + 1.35)                                       # the sail fills

# ---------------------------------------------------------------- Athena: the same sound as when she took Achilles by the hair
s.add(soft(ring(2.8, (587, 1, 0.8), (881, 0.6, 0.7), (1762, 0.35, 0.45), (3530, 0.15, 0.25)), 0.25), 0.013, 0.35, ATHENA + 0.05)
s.add(puff(200, 1100, 0.16, 0.15), 0.022, 0.0, HAND + 0.02)
cloth(UP + 0.05, 0.6, 2.6, -0.15)                                                                 # the cloak
s.steps(UP + 0.25, TAKE - 0.05, 0.27, 1.5, 0.1, 0.0)
s.steps(AGAINST, SIR, 0.13, 0.7, 0.8, -0.8, 2)
s.shout(AGAINST - 0.1, 1.4, 0.35)
s.turn(AGAINST, 1.0, 0.9)
s.add(puff(300, 1800, 0.14, 0.2), 0.035, 0.1, TAKE - 0.03)                                        # he takes the staff
s.add(ring(0.3, (330, 1, 0.05), (890, 0.5, 0.03)), 0.045, 0.1, TAKE)
for i in range(4):                                                                                # the letters fall on the ground
    f = NOTES[i]
    s.add(ring(0.28, (f * 2, 1, 0.045), (f * 5.1, 0.5, 0.025), (f * 8.3, 0.3, 0.014)), 0.032, 0.05 + 0.1 * i, TAKE + 0.58 + 0.06 * i)

# ---------------------------------------------------------------- the captain; the common soldier
s.steps(SIR, SIR + 0.5, 0.28, 0.9, 0.2)
s.staff(SIR + 0.12, 0.45, 0.2)
for a, p in ((PEOPLE + 0.35, 0.0), (PEOPLE + 0.75, -0.3), (PEOPLE + 1.05, -0.5), (PEOPLE + 1.3, 0.4), (PEOPLE + 1.55, 0.6)):
    sit_down(a, 0.9, p)
s.steps(BLOW - 0.55, BLOW, 0.15, 1.0, -0.3, -0.2, 2)
s.blow(BLOW, -0.15)
s.staff(BLOW + 1.02, 0.6, 0.15)
for a, p in ((SITS1 + 0.25, -0.05), (BETTERS + 0.5, -0.35), (ALL + 0.1, -0.5), (ALL + 0.35, -0.65)):
    sit_down(a, 1.0, p)
for i in range(8):                                                                                # the ring sits down, one after the other
    sit_down(ONE + 0.27 + 0.17 * ((i * 3) % 8), 0.75, (-0.8, -0.65, -0.5, -0.4, 0.4, 0.5, 0.65, 0.8)[i])

# ---------------------------------------------------------------- Thersites: his bandy legs; the prizes, one on another; the king with a tripod between his teeth
for i, a in enumerate((ONE + 1.65, ONE + 1.9)):
    s.steps(a, a + 0.01, 0.5, 1.2 if i else 0.6, -0.15)
for i, f in enumerate((420, 505, 455, 560, 390, 610, 475)):
    bronze(BRONZE + 0.25 + 0.24 * i, f, 0.75, -0.1 if i == 0 else 0.4)
for i in range(2):
    cloth(WOMEN + 0.05 + 0.4 * i, 0.5, 0.9, 0.05)
s.bed(noise(34, 110), 0.026, (0, 0), (ROBBED, 0), (WORTH, 0.35), (WORTH + 1.0, 1), (HOME2 - 0.2, 0.8), (HOME2 + 0.1, 0), (999, 0))        # Achilles, growing
cloth(TOOK - 0.35, 0.4, 0.8, 0.0)                                                                 # she is there again, and the king pulls her to his chair
cloth(TOOK + 0.3, 0.7, 1.5, 0.15)
s.steps(TOOK + 0.4, TOOK + 1.05, 0.28, 0.5, 0.0, 0.2)
for a in np.arange(HOME2 + 0.5, CHEW + 1.6, 0.8):                                                # oars
    s.add(puff(250, 1600, 0.6, 0.3), 0.011, -0.4, float(a))
for a in np.arange(CHEW + 0.62, HIT - 0.75, 2 * np.pi / 9):                                       # he bites it
    s.add(ring(0.20, (rng.uniform(820, 900), 1, 0.030), (rng.uniform(2000, 2300), 0.6, 0.02)), 0.016, 0.3, float(a))
s.steps(HOME2, CHEW + 1.2, 0.5, 0.45, -0.7, -0.3)
s.blow(HIT, -0.05)
s.add(thud(58, 0.5), 0.10, 0, HIT)
for i in range(7):                                                                                # and all of it flies apart
    bronze(HIT + 0.03 + 0.05 * i, rng.uniform(380, 900), 0.8, rng.uniform(-0.6, 0.8), 0.6)
s.laugh(LAUGH, 2.2, 1.15)
s.laugh(LAUGH + 0.5, 1.9, 0.7)
s.steps(HIT + 0.62, HIT + 0.95, 0.3, 0.9, -0.25)                                                  # one step nearer
s.staff(HIT + 1.0, 0.6, -0.15)

# ---------------------------------------------------------------- the welt, the tear; and once more they laugh
s.add(puff(1500, 6000, 0.7, 0.1, 1.8), 0.007, -0.05, WELT + 0.2)
s.add(puff(80, 460, 0.16), 0.040, -0.05, SITS + 0.18)
s.add(thud(76, 0.3), 0.050, -0.05, SITS + 0.2)
for i, a in enumerate((TEAR - 0.35, TEAR + 0.55)):                                                # one breath, and one more
    s.add(puff(700, 3000, 0.22, 0.7, 1.0), 0.014, 0.0, a)
s.add(ring(0.16, (1180, 1, 0.022), (1900, 0.4, 0.014)), 0.016, 0.03, TEAR + 0.35)
s.laugh(LAST - 0.02, END - LAST + 0.5, 1.7)

s.write()
OUT = os.path.join(S.R, "..", "dream")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s13.wav"), os.path.join(OUT, "dream_sound_mix.wav"))
