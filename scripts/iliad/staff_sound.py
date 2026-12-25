"""The sound of "The staff" (Episode 1, scene 8), made with numpy, no recordings. The staff is the sound of the scene: it is wood when it
is handed over, a living tree in the mountains, and wood again when he swears by it and throws it down; after that the crowd has no
centre. The other places (the mountain, Hector's field, the king alone, Troy, the centaurs) are each heard by themselves, and the camp
is not. The times are those of iliad/test/staff/staff.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/staff_sound.py        # renders/iliad/staff/staff_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import SR, noise, puff, ring, rng, thud

s = S.Scene(8)
s.music = []
END = s.end
# as in staff.js
GIVE, TAKE, DRUNK, DOG, DEER, SEE = 0.55, 1.3, 2.45, 3.72, 5.0, 7.1
STUMP, CUT, BRONZE, LEAVES, BARK, NEVER, SWEAR, DAY, FALL, YOU, TEAR, HONOUR, BEST = 9.62, 11.35, 12.8, 13.05, 14.55, 16.45, 19.0, 21.0, 24.35, 30.4, 31.95, 34.05, 36.0
RAISE, THROW, HIT, SIT = 38.02, 38.5, 38.78, 40.25
NESTOR, OLDEST, PRIAM, HEAR, BETTER, FOUGHT, LISTENED, SO, GIRL, ARMY, GAVE, KING = 41.55, 45.1, 47.45, 50.3, 52.3, 54.75, 58.3, 60.35, 65.5, 68.0, 68.95, 70.62
YES, ORDERS, GETUP, BACK, DOWN, UP, OFF = 75.625, 79.025, 82.1, 85.55, 89.9, 93.575, 94.175
(GIVE, TAKE, DRUNK, DOG, DEER, SEE, STUMP, CUT, BRONZE, LEAVES, BARK, NEVER, SWEAR, DAY, FALL, YOU, TEAR, HONOUR, BEST, RAISE, THROW, HIT, SIT, NESTOR, OLDEST, PRIAM, HEAR, BETTER, FOUGHT, LISTENED, SO, GIRL, ARMY, GAVE, KING, YES, ORDERS,
 GETUP, BACK, DOWN, UP, OFF) = s.now(GIVE, TAKE, DRUNK, DOG, DEER, SEE, STUMP, CUT, BRONZE, LEAVES, BARK, NEVER, SWEAR, DAY, FALL, YOU, TEAR, HONOUR, BEST, RAISE, THROW, HIT, SIT, NESTOR, OLDEST, PRIAM, HEAR, BETTER, FOUGHT, LISTENED, SO,
                                     GIRL, ARMY, GAVE, KING, YES, ORDERS, GETUP, BACK, DOWN, UP, OFF)
away = [(STUMP, SWEAR),(FALL, HONOUR), (PRIAM, BETTER), (FOUGHT, SO)]                             # the vase is turned to somewhere else


def scratch(t, dur, gain=1.0, pan=0.0):
    """A point drawn over dry clay."""
    n = int(dur * SR)
    u = np.arange(n) / n
    grain = np.interp(u, np.linspace(0, 1, max(8, int(dur * 70))), rng.uniform(0.25, 1, max(8, int(dur * 70))))
    s.add(noise(2300, 6800, n) * grain * np.minimum(1, u / 0.05) * np.minimum(1, (1 - u) / 0.15), 0.0052 * gain, pan, t)


def camp(*keys):
    """Loudness keys of the camp, with the camp gone while the vase is elsewhere."""
    at = lambda t: float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))
    out = [k for k in keys if not any(a <= k[0] <= b for a, b in away)]
    for a, b in away:
        out += [(a - 0.05, at(a - 0.05)), (a + 0.35, 0), (b - 0.2, 0), (b + 0.25, at(b + 0.25))]
    return sorted(out)


def wood(t, gain=1.0, pan=0.0, f=210):
    """Wood struck or taken in the hand."""
    s.add(ring(0.22, (f, 1, 0.035), (f * 2.7, 0.6, 0.022), (f * 5.1, 0.3, 0.012)), 0.060 * gain, pan, t)
    s.add(puff(500, 2600, 0.05, 0.05), 0.022 * gain, pan, t)


def rustle(t, dur, gain=1.0, pan=0.0):
    """Cloth and leather, or men moving on the ground."""
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


s.crowd(*camp((0, 0.9), (TAKE + 0.4, 0.45), (DRUNK, 0.3), (DEER, 0.35), (SEE, 0.12), (SWEAR, 0.12), (DAY, 0.25), (DAY + 1.6, 1.0), (FALL, 0.9), (HONOUR, 0.25), (RAISE, 0.05), (HIT, 0.0), (HIT + 0.5, 1.3), (SIT, 0.8), (NESTOR + 0.6, 0.5), (OLDEST, 0.12),
              (BETTER, 0.2), (SO, 0.12), (GIRL - 0.4, 0.12), (GIRL + 0.6, 0.03), (KING, 0.03), (KING + 0.9, 0.12), (YES, 0.25), (ORDERS, 0.1), (GETUP, 0.35), (GETUP + 0.8, 0.12), (BACK, 0.05), (DOWN, 0), (UP - 0.1, 0), (UP + 0.8, 1.2), (OFF + 1.8, 0.4), (END, 0)))
s.sea(*camp((0, 0.7), (DRUNK, 0.4), (RAISE, 0.4), (HIT, 0.2), (SIT, 0.5), (YES, 0.4), (GETUP, 0.35), (DOWN, 0.4), (DOWN + 1.2, 0.9), (UP, 0.8), (OFF + 1, 0.6), (END, 1.0)))

# ---------------------------------------------------------------- it is handed over, and he points it
s.steps(0.0, GIVE + 0.1, 0.33, 0.6, 0.3, 0.1)
wood(TAKE - 0.02, 0.9, -0.05)
s.steps(TAKE + 0.4, DRUNK, 0.33, 0.6, 0.0, 0.4)
s.add(puff(400, 2400, 0.4, 0.6), 0.018, 0.0, DRUNK - 0.05)
scratch(DRUNK + 0.35, 0.6, 0.9, 0.1)                                                               # a cup, a hound, a deer
scratch(DOG, 0.7, 1.2, 0.2)
s.add(puff(70, 260, 0.7, 0.3, 1.2) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 31 * np.arange(int(0.7 * SR)) / SR))), 0.026, 0.2, DOG + 0.3)        # very low, a dog
scratch(DEER, 0.45, 0.9, 0.2)
for i in range(6):                                                                                # small hooves, away
    s.add(puff(600, 2400, 0.05, 0.1), 0.016 * 0.86 ** i, 0.25 + 0.1 * i, DEER + 0.42 + 0.29 * i)
    s.add(puff(600, 2400, 0.05, 0.1), 0.012 * 0.86 ** i, 0.25 + 0.1 * i, DEER + 0.50 + 0.29 * i)
for i in range(5):                                                                                # the gold nails go past, one by one
    s.add(ring(0.5, (1318 + 90 * i, 1, 0.10), (2790 + 150 * i, 0.4, 0.06)), 0.0045, 0.0, SEE + 0.25 + 0.42 * i)

# ---------------------------------------------------------------- the mountain
s.turn(STUMP, 1.4)
s.wind(1.3, (0, 0), (STUMP, 0), (STUMP + 0.9, 1), (LEAVES, 0.8), (NEVER, 0.7), (SWEAR - 0.05, 0.5), (SWEAR + 0.3, 0), (999, 0))
s.bed(noise(1800, 6200), 0.0030, (0, 0), (STUMP + 0.4, 0), (STUMP + 1.2, 1), (LEAVES, 1), (LEAVES + 1.4, 0.2), (BARK, 0), (999, 0))      # its leaves in the wind
s.add(puff(400, 2600, 0.24, 0.8, 1.0), 0.020, 0.2, CUT - 0.24)
s.add(thud(96, 0.4), 0.15, 0, CUT)                                                                # one blow
wood(CUT, 1.6, 0.05, 170)
s.add(ring(0.9, (1160, 1, 0.12), (2480, 0.5, 0.08)), 0.010, 0.1, CUT)
for i in range(9):                                                                                # the bronze goes down, and the leaves; then up, and the bark
    t = LEAVES + 0.02 + 0.145 * i
    s.add(puff(1500, 5600, 0.10, 0.2), 0.016, 0.1, t)
    s.add(puff(2200, 7000, 0.9, 0.5), 0.0035, rng.uniform(-0.4, 0.4), t + 0.3)
for i in range(9):
    s.add(puff(700, 3400, 0.13, 0.7, 1.0), 0.020, 0.1, BARK + 0.02 + 0.16 * i)
    s.add(thud(rng.uniform(130, 190), 0.1), 0.020, rng.uniform(-0.3, 0.3), BARK + 0.5 + 0.16 * i)

# ---------------------------------------------------------------- the oath; and all their hands
s.turn(SWEAR, 1.3)
s.add(puff(300, 1800, 0.5, 0.7), 0.014, 0, SWEAR + 0.45)
for t in rng.uniform(DAY + 0.3, DAY + 1.7, 16):
    rustle(float(t), 0.3, 0.9, rng.uniform(-0.8, 0.8))
scratch(DAY + 0.3, 1.0, 1.1, -0.1)                                                                # only his outline

# ---------------------------------------------------------------- Hector
s.turn(FALL, 1.3, 1.2)
s.bed(noise(38, 110), 0.028, (0, 0), (FALL + 0.1, 0), (FALL + 0.8, 1), (YOU - 0.1, 1), (YOU + 0.5, 0), (999, 0))
s.steps(FALL + 0.55, YOU, 0.776, 1.6, -0.1, 0.1)                                                  # (when his feet come down: BODY's stride)
for i in range(6):                                                                                # the men he comes to, as in FIGHT
    u = -190 + 122 * i - (40 if i % 2 else 0)
    t = FALL + 0.1 + (u - (10 if i % 2 else 30) - 190 + 560) / 770 * (YOU + 0.1 - FALL)
    p = -0.2 + 0.1 * i
    if not 0 < t < YOU + 0.2:
        continue
    s.add(puff(500, 2600, 0.22, 0.8, 1.0), 0.020, p, t - 0.2)
    s.shield(t, 1.3, p)
    s.add(thud(82, 0.35), 0.12, p, t + 0.6)
    if i % 2 == 0:
        s.shield(t + 0.62, 0.9, p)
        wood(t + 0.66, 0.7, p, 160)

# ---------------------------------------------------------------- the king alone, tearing at himself: nothing else is heard
s.turn(YOU, 1.0)
for i in range(3):
    s.add(puff(700, 3600, 0.34, 0.75, 1.0), 0.030, 0.05, TEAR + 0.04 + 0.52 * i)
s.bed(noise(60, 230), 0.010, (0, 0), (YOU + 0.6, 0), (TEAR, 1), (HONOUR - 0.1, 1.2), (HONOUR, 0), (999, 0))

# ---------------------------------------------------------------- "you gave no honour to the best of the Achaeans"; the throw
s.bed(noise(45, 160), 0.012, (0, 0), (HONOUR + 0.3, 0), (BEST, 0.6), (RAISE, 1.6), (HIT - 0.04, 1.8), (HIT + 0.02, 0), (999, 0))
s.add(puff(400, 2200, 0.45, 0.8, 1.0), 0.020, -0.1, RAISE)
s.add(puff(500, 3200, 0.28, 0.85, 1.0), 0.034, 0.0, THROW)
s.staff(HIT, 1.7, 0.1)
wood(HIT, 2.2, 0.1, 185)
for i, t in enumerate((0.01, 0.05, 0.08, 0.14, 0.19, 0.27)):                                      # the vase cracks
    s.add(ring(0.12, (rng.uniform(2300, 4200), 1, 0.012), (rng.uniform(900, 1500), 0.7, 0.018)), 0.050 * 0.8 ** i, 0.1, HIT + t)
wood(HIT + 0.46, 1.3, 0.15, 170)
wood(HIT + 0.66, 0.7, 0.15, 178)
for i in range(7):                                                                                # it rolls: gold nails on the ground
    s.add(ring(0.2, (rng.uniform(700, 900), 1, 0.03), (2100, 0.5, 0.02)), 0.026 * 0.80 ** i, 0.15 + 0.03 * i, HIT + 0.78 + 0.15 * i * (1 + 0.08 * i))
for t in rng.uniform(HIT + 0.05, HIT + 0.7, 14):                                                  # they start back
    rustle(float(t), 0.2, 1.2, rng.uniform(-0.85, 0.85))
for t, p in ((HIT + 0.15, -0.6), (HIT + 0.3, 0.7)):
    s.shield(t, 0.6, p)
rustle(SIT + 0.05, 0.6, 1.3, -0.1)
s.add(thud(80, 0.25), 0.06, -0.1, SIT + 0.6)

# ---------------------------------------------------------------- Nestor
rustle(NESTOR + 0.6, 1.2, 1.1, 0.05)
s.staff(NESTOR + 0.75, 0.45, 0.1)
s.staff(NESTOR + 1.85, 0.55, 0.1)
s.turn(PRIAM, 1.5)
s.wind(1.0, (0, 0), (PRIAM + 0.2, 0), (PRIAM + 1.1, 1), (BETTER - 0.15, 0.9), (BETTER + 0.05, 0), (999, 0))      # on Troy's wall
for i in range(5):                                                                                # an old man, delighted
    s.add(puff(500, 1500, 0.11, 0.3), 0.014, 0.05, HEAR + 0.75 + 0.19 * i)
    s.add(ring(0.12, (330 + 14 * (i % 2), 1, 0.04), (660, 0.5, 0.03), (990, 0.3, 0.02)), 0.010, 0.05, HEAR + 0.75 + 0.19 * i)
s.staff(HEAR + 0.75, 0.4, 0.15)
s.turn(FOUGHT, 1.5)
s.wind(0.9, (0, 0), (FOUGHT, 0), (FOUGHT + 0.8, 1), (LISTENED, 1), (LISTENED + 0.5, 0.35), (SO - 0.1, 0.35), (SO + 0.1, 0), (999, 0))
for i in range(8):                                                                                # hooves, and then they hear him and there is none
    s.add(thud(95 if i % 2 else 78, 0.20), 0.080, 0.35 - 0.05 * (i % 3), FOUGHT + 0.7 + 0.36 * i + 0.09 * (i % 2))
for t, p in ((FOUGHT + 1.1, -0.1), (FOUGHT + 2.2, -0.2), (FOUGHT + 3.1, 0.0)):
    s.shield(t, 1.0, p)
s.add(thud(56, 0.5), 0.09, 0.4, FOUGHT + 2.55)
s.add(thud(60, 0.5), 0.07, 0.4, LISTENED + 0.45)                                                  # the rock is put down
scratch(GIRL - 0.4, 1.2, 1.1, -0.1)                                                               # Briseis, drawn; the camp is still, and one breath out as she closes her eyes
s.add(puff(500, 2200, 0.9, 0.3, 1.5), 0.010, -0.05, GAVE + 0.75)
for t in (KING + 0.1, SO + 0.25):
    rustle(t, 0.45, 0.8, 0.0)
rustle(KING + 0.95, 0.5, 0.9, -0.2)                                                               # he turns his face away

# ---------------------------------------------------------------- the king answers; Achilles says it to all of them, they look down, and there is only the sea
s.bed(noise(60, 230), 0.010, (0, 0), (YES, 0), (YES + 1.0, 0.6), (ORDERS, 0.8), (ORDERS + 0.6, 1.9), (GETUP, 1.2), (GETUP + 0.8, 0), (999, 0))
s.add(puff(180, 2600, 0.8, 0.5, 1.4), 0.020, 0.1, ORDERS)
rustle(GETUP, 0.6, 1.3, -0.1)                                                                     # he gets up
s.steps(GETUP + 0.42, GETUP + 0.5, 1, 1.1, -0.1)
rustle(BACK - 0.1, 0.4, 1.0, -0.15)                                                               # and turns to them
for i in range(8):                                                                                # a head goes down, and the next
    rustle(DOWN + 0.12 + 0.16 * (i // 2) + 0.07 * (i % 2), 0.22, 0.45, -0.7 if i % 2 else 0.7)

# ---------------------------------------------------------------- it is over: they go one way and he goes the other
for t in rng.uniform(UP + 0.1, UP + 0.9, 14):
    rustle(float(t), 0.25, 1.2, rng.uniform(-0.8, 0.8))
for t in (UP + 0.25, UP + 0.45, UP + 0.7):
    s.shield(t, 0.7, rng.uniform(-0.7, 0.7))
s.steps(UP + 0.6, UP + 2.6, 0.16, 0.6, 0.2, 0.9, 3)
s.steps(OFF + 0.38, END - 0.4, 0.51, 1.35, -0.1, -0.1)
s.turn(OFF + 0.2, 2.6, 0.8)

s.write()
OUT = os.path.join(S.R, "..", "staff")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s8.wav"), os.path.join(OUT, "staff_sound_mix.wav"))
