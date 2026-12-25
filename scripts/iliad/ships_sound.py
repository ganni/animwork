"""The sound of "The ships" (Episode 1, scene 14), made with numpy, no recordings. An army walks: every foot is heard when it is put down, no
two men quite together, and a chariot in the middle of them. The leaves are a wind, the flies are flies. The singer plucks his strings, and
nine more voices come in around him, without words, until there is only his heart. Then the sea, oars, and a drum: one stroke to each name,
and after it the small ships, as many as he says. The shields come off the rail and the line goes on, louder. Troy has a wind, a gate, and one
man whose steps can be counted. At the end the ground hums, and nothing answers it.
The times are those of iliad/test/ships/ships.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/ships_sound.py        # renders/iliad/ships/ships_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import LOOP, SR, band, noise, puff, ring, rng, thud

s = S.Scene(14)
s.music = []
END = s.end
# as in ships.js
STEP, LEAVES, FLIES, CUT, SINGER, TONGUES, HEART, SUNG = 0.7, 5.3, 7.08, 10.95, 11.69, 14.54, 17.0, 18.32
NAME, MANY, SAID = (23.14, 27.12, 30.72, 34.0, 38.05, 41.65), (24.0, 28.08, 31.3, 35.0, 38.85, 42.5), (25.14, 28.68, 31.94, 35.58, 39.38, 43.13)
FLEET = (100, 60, 90, 80, 12, 12)
RISE, LINE, TROY, GATE, HECTOR, KING, LIGHT, MET = 43.45, 44.95, 45.7, 46.1, 46.76, 48.6, 49.8, 51.5
STEP, LEAVES, FLIES, CUT, SINGER, TONGUES, HEART, SUNG, *N = s.now(STEP, LEAVES, FLIES, CUT, SINGER, TONGUES, HEART, SUNG, *NAME, *MANY, *SAID, RISE, LINE, TROY, GATE, HECTOR, KING, LIGHT, MET, 18.5, 47.92)
NAME, MANY, SAID, (RISE, LINE, TROY, GATE, HECTOR, KING, LIGHT, MET, SEA, STROKE) = N[:6], N[6:12], N[12:18], N[18:]
SPEED, FOOT, HS, STRIDE = 128, 120, 104, 177                                                       # how fast they walk, and how far two steps go
ease = lambda x: float(np.clip(x, 0, 1))


def soft(x, rise):
    return x * np.minimum(1, np.arange(len(x)) / (rise * SR))


def foot(t, gain, pan):                                                                            # one foot of one man, and the bronze he carries
    s.add(puff(70, 440, 0.13), 0.034 * gain * rng.uniform(0.75, 1.15), pan, t)
    s.add(puff(900, 3600, 0.12, 0.35), 0.0050 * gain, pan, t + 0.03)
    if rng.random() < 0.22:
        s.add(ring(0.16, (rng.uniform(1500, 2600), 1, 0.022), (rng.uniform(3000, 4600), 0.5, 0.014)), 0.0034 * gain, pan, t + rng.uniform(0.02, 0.10))


def walkers(n, a, b, far, level, width=0.8):
    """n men; far(t) is how far each has gone, level(t) how near they are. A foot comes down at a quarter and at three quarters of his stride."""
    t = np.arange(a, b, 0.004)
    d = np.array([far(x) for x in t])
    for k in range(n):
        size, off, pan = 0.98 * rng.uniform(0.93, 1.04), rng.uniform(0, 26), rng.uniform(-width, width)
        half = np.floor(((d / size + off) / STRIDE - 0.25) * 2)
        for i in np.nonzero(np.diff(half) > 0)[0]:
            foot(float(t[i]), level(t[i]), pan)


def walked(t):                                                                                     # (as in ships.js)
    r = 0.9
    return 0 if t < STEP else SPEED * (t - STEP) ** 2 / (2 * r) if t < STEP + r else SPEED * (t - STEP - r / 2)


# ---------------------------------------------------------------- the march: far away, and then among them
near = lambda t: float(np.interp(t, (0, 0.7, 3.6, 6.7, 7.9, 8.6, CUT - 0.05, CUT), (0.3, 0.36, 0.52, 0.50, 0.22, 0.18, 0.18, 0)))
walkers(16, 0.2, CUT - 0.05, walked, near)
s.bed(noise(38, 120), 0.0085, (0, 0), (STEP, 0.05), (3.4, 1), (6.7, 0.9), (8.2, 0.3), (CUT - 0.1, 0.25), (CUT, 0), (999, 0))        # so many that it is one sound
s.wind(0.6, (0, 0.8), (3, 0.4), (LEAVES - 0.4, 0.5), (LEAVES + 0.8, 1.6), (7.4, 0.3), (CUT, 0), (TROY - 0.7, 0), (TROY + 0.8, 2.1), (LIGHT, 1.6), (MET, 1.1), (END, 0.9))
s.turn(0.05, 3.4, 1.2)
for k in range(40):                                                                                # the horses: two and two hooves, a stride of 210
    for q in (0, 0.035, 0.07, 0.105):
        want, a, b = 210 * (0.5 * k + 0.25 + q), 0.0, CUT
        if want > walked(7.8):
            break
        for _ in range(30):
            m = (a + b) / 2
            a, b = (m, b) if walked(m) < want else (a, m)
        s.add(ring(0.09, (rng.uniform(300, 380), 1, 0.014), (rng.uniform(760, 900), 0.5, 0.008)) + 0.5 * puff(300, 1800, 0.09, 0.02), 0.019 * near(a), 0.35, a)
u = np.arange(int(8.2 * SR)) / SR                                                                  # the wheels, wood on wood
speed = np.array([min(1.0, max(0.0, (x - STEP) / 0.9)) for x in u[::480]])
wheel = band(rng.normal(0, 1, len(u)) * (0.55 + 0.45 * np.sin(2 * np.pi * 1.57 * u) ** 2), 120, 900) * np.interp(u, u[::480], speed)
s.add(wheel / np.sqrt(np.mean(wheel ** 2)) * np.interp(u, (0, 3.6, 6.7, 7.9, 8.2), (0.3, 1, 1, 0.1, 0)), 0.0085, 0.2, 0)

# ---------------------------------------------------------------- leaves, flies and milk
for x in np.sort(LEAVES - 0.4 + 2.7 * rng.beta(1.6, 2.0, 190)):
    s.add(puff(1700, 8200, rng.uniform(0.05, 0.18), 0.3), 0.009 * rng.uniform(0.3, 1.0), rng.uniform(-0.9, 0.9), float(x))
s.add(puff(260, 2100, 2.3, 0.4, 1.4), 0.017, -0.2, LEAVES - 0.4)
n = int((CUT - FLIES + 0.55) * SR)
u = np.arange(n) / SR
for k in range(9):                                                                                 # nine flies are enough for the ear; each goes round, nearer and farther
    f = rng.uniform(165, 235) * (1 + 0.05 * np.sin(2 * np.pi * rng.uniform(0.5, 1.3) * u + k) + 0.012 * np.sin(2 * np.pi * rng.uniform(5, 9) * u))
    ph = 2 * np.pi * np.cumsum(f) / SR
    w = rng.uniform(1.9, 4.1)
    loud = (0.35 + 0.65 * (0.5 + 0.5 * np.sin(w * u + 2.4 * k)) ** 2) * np.clip((u - 1.0 * k / 9) / 0.3, 0, 1)
    s.add(band(sum(np.sin(h * ph) / h for h in range(1, 12)), 300, 3600) * loud, 0.0042, rng.uniform(-0.7, 0.7), FLIES - 0.55)

# ---------------------------------------------------------------- the singer: a lyre, nine more mouths, a heart of bronze
NOTES = (220.0, 246.9, 293.7, 329.6, 293.7, 246.9, 196.0, 220.0)
for i, at in enumerate(np.arange(CUT + 0.14, HEART - 0.35, 1 / 0.9)):                              # his hand comes and goes at this pace
    for j, f in enumerate((NOTES[i % 8], NOTES[(i + 2) % 8] * 1.5)):
        s.add(soft(ring(1.7, (f, 1, 0.42), (f * 2.003, 0.5, 0.26), (f * 3.01, 0.28, 0.15), (f * 4.03, 0.12, 0.09)), 0.003), 0.016 * (1 - 0.35 * j), 0.15, float(at) + 0.07 * j)
        s.add(puff(1500, 5200, 0.03, 0.1), 0.005, 0.15, float(at) + 0.07 * j)
m = int((HEART - TONGUES + 0.6) * SR)
u = np.arange(m) / SR
for k in range(9):                                                                                 # they come one after the other, on one chord, and have no words
    f = (110, 146.8, 164.8, 110, 220, 146.8, 164.8, 196, 220)[k] * rng.uniform(0.994, 1.006) * (1 + 0.004 * np.sin(2 * np.pi * rng.uniform(4.2, 5.4) * u + k))
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = sum(np.sin(h * ph + h * k) / h for h in range(1, 10))
    v = band(v, 380, 760, 5) + 0.4 * band(v, 950, 1300, 5) + 0.25 * band(v, 90, 320)
    s.add(v / np.sqrt(np.mean(v ** 2)) * np.clip((u - 0.17 * (k + 1)) / 0.35, 0, 1) * np.clip((m / SR - u) / 0.7, 0, 1), 0.0062, -0.75 + 0.19 * k, TONGUES - 0.05)
for k in range(3):                                                                                 # it beats as it is drawn to beat, 7.2 in the sine
    at = HEART + (np.pi / 2 + 2 * np.pi * k) / 7.2 - 0.06
    g = (1.0, 0.8, 0.55)[k]
    s.add(thud(66, 0.5), 0.085 * g, 0, at)
    s.add(ring(2.2, (174, 1, 0.55), (411, 0.55, 0.40), (742, 0.35, 0.26), (1180, 0.2, 0.15)), 0.014 * g, 0, at)

# ---------------------------------------------------------------- the sea; a stroke to each name
s.turn(SEA, 2.8, 1.5)
s.sea((0, 0), (SEA - 0.2, 0), (SEA + 1.1, 1.5),(RISE, 1.5), (LINE, 0.6), (TROY + 0.4, 0.05), (MET, 0.05), (MET + 1, 0.35), (END, 0.35))
OARS = 19.4 + 1.6 * np.ceil((SEA + 0.9 - 19.4) / 1.6 - 0.35)                                       # (the rowers of BODY.ship keep time by the clock, whichever reading is heard)
for i, at in enumerate(np.arange(OARS, RISE + 0.5, 1.6)):                                          # the oars go in, and the wood answers
    s.add(puff(250, 1700, 0.75, 0.28), 0.017, 0.1 if i % 2 else -0.15, float(at))
    s.add(puff(1400, 5200, 0.4, 0.2), 0.0045, 0.1 if i % 2 else -0.15, float(at) + 0.08)
    s.add(ring(0.22, (rng.uniform(190, 230), 1, 0.05), (rng.uniform(420, 500), 0.4, 0.03)), 0.011, -0.05, float(at) - 0.14)
for i in range(6):
    s.drum(NAME[i] - 0.02, 0.72)
    s.add(puff(200, 1500, 0.9, 0.12, 1.8), 0.026, 0.1, NAME[i] + 0.06)                              # the ship heaves
    s.add(puff(120, 800, 0.4, 0.3), 0.020, 0.25, NAME[i] + 0.12)                                    # and the sail fills
    few = FLEET[i] == 12
    for k in range(12 if few else round(FLEET[i] * 0.55)):                                         # the others come into the water behind her
        at = MANY[i] + (0.55 if few else 1.05) * (k + 0.5) / (12 if few else round(FLEET[i] * 0.55))
        s.add(puff(700, 4200, 0.10, 0.12) + ring(0.10, (rng.uniform(500, 1150), 0.8, 0.02)), (0.017 if few else 0.0105) * rng.uniform(0.6, 1.1), float(np.clip(-0.05 - 0.75 * k / (FLEET[i] * 0.55), -0.9, 0.9)), float(at))
    if i < 5:
        s.turn(SAID[i] + 0.02, 1.3, 0.9)

# ---------------------------------------------------------------- the shields leave the rail and go on by land
for k in range(10):
    s.add(puff(400, 2000, 0.4, 0.5), 0.009, 0.3 - 0.06 * k, RISE + 0.05 * k + 0.1)
    s.shield(RISE + 0.05 * k + 0.80, 0.85, 0.35 - 0.08 * k)
coming = lambda t: float(np.interp(t, (RISE + 0.9, LINE, TROY - 0.1, TROY + 0.8, MET - 0.3, MET + 1.0, END),(0.12, 0.5, 0.5, 0.05, 0.05, 0.42, 0.62)))
walkers(14, RISE + 0.9, END, lambda t: FOOT * t, coming, 0.7)
s.turn(TROY - 0.35, 1.9, 1.6)

# ---------------------------------------------------------------- Troy: the gate, and Hector
n = int(1.35 * SR)
creak = band(np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(46, 70, n)) / SR)) * rng.uniform(0.5, 1, n), 250, 1500) * np.sin(np.pi * np.arange(n) / n)
s.add(creak, 0.032, 0.1, GATE - 0.05)
s.add(thud(54, 0.8), 0.10, 0.1, GATE - 0.06)                                                       # the bar
s.add(thud(48, 0.9), 0.09, 0.1, GATE + 1.12)
s.drum(STROKE, 0.72)                                                                       # his name has a stroke too
t = np.arange(GATE + 0.3, END, 0.004)
BORDER = 2760 + 1180 * 5 + 168 + 5 * 92 - 46 + 165 + FOOT * (END - LINE)                            # (B of ships.js; he is one man, so his steps are exactly those of the picture)
half = np.floor(((30000 - (BORDER + 165 + HS * (END - t))) / 1.06 / STRIDE - 0.25) * 2)
for i in np.nonzero(np.diff(half) > 0)[0]:
    g = float(np.interp(t[i], (GATE + 0.3, HECTOR + 0.6, LIGHT, MET, MET + 1.1, END), (0.4, 1.0, 1.3, 1.2, 0.8, 0.8)))
    foot(float(t[i]), g, 0.05)
    s.add(thud(84, 0.16), 0.030 * g, 0.05, float(t[i]))
    s.add(ring(0.3, (640, 1, 0.05), (1490, 0.5, 0.03)), 0.0042 * g, 0.05, float(t[i]) + 0.03)       # his bronze
walkers(12, HECTOR + 1.0, END, lambda t: HS * t, lambda t: float(np.interp(t, (HECTOR + 1, KING, MET, MET + 1.1, END), (0.06, 0.24, 0.3, 0.42, 0.62))), 0.7)
s.add(soft(ring(2.6, (1568, 1, 0.75), (2349, 0.6, 0.6), (3136, 0.4, 0.45), (4699, 0.2, 0.3)), 0.35), 0.0085, 0.05, LIGHT - 0.1)       # "with the light on his helmet"

# ---------------------------------------------------------------- the two armies: the ground
s.turn(MET - 0.3, 1.9, 1.2)
s.bed(noise(28, 85), 0.028, (0, 0), (MET - 0.3, 0), (MET + 1.3, 0.6), (END, 1.25))
s.bed(noise(50, 160), 0.013, (0, 0), (MET, 0), (END, 1.2))                                         # (the part of it that small loudspeakers can give)

s.write()
OUT = os.path.join(S.R, "..", "ships")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s14.wav"), os.path.join(OUT, "ships_sound_mix.wav"))
