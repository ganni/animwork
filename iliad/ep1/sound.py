"""Episode 1, rough cut: simple sound under the narration of the boards. Made with numpy, as for the finished scenes
(scripts/iliad/father_sound.py), whose levels these are. Few sounds and close, a crowd is a low hum, and the sea is far off
under everything in the camp (iliad/GUIDE.md). A placeholder: a finished scene gets its own sound.

    <Blender's python> iliad/ep1/sound.py [6 7]      # renders/iliad/ep1/sound/s6.wav ... with the voice in it

Times come from the narration, as in boards.js: L(k, j) line k begins its sentence j, E(k) it ends, B(k, i) the pictures before
line k begin. The duduk is the phrase of the title card in the vase intro (bookish: Sad Duduk, Ashot_Danielyan, Pixabay;
its uploader asks that it is not put on music streaming services; films are fine).
"""
import json, math, os, subprocess, sys, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(os.environ.get("ILIAD", os.path.join(ROOT, "renders", "iliad")), "ep1")
DUDUK = "/Users/suren/codes/bookish/gilgamesh/assets/_music/ashot_danielyan-sad-duduk-middle-eastern-ambient-soundtrack-231102.mp3"
SR, CR, LOOP = 48000, 200, 24
rng = np.random.default_rng(11)


# ---------------------------------------------------------------- sounds
def band(x, lo, hi, slope=4):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** slope) / (1 + (f / hi) ** slope), len(x))


def noise(lo, hi, n=LOOP * SR):
    x = band(rng.normal(0, 1, n), lo, hi)
    return x / np.sqrt(np.mean(x ** 2))


def puff(lo, hi, dur, rise=0.1, power=1.6):
    n = int(dur * SR)
    u = np.arange(n) / n
    return noise(lo, hi, n) * np.where(u < rise, u / rise, ((1 - u) / (1 - rise)) ** power)


def ring(dur, *partials):
    t = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t / d) for i, (f, a, d) in enumerate(partials))


def thud(f, dur):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * (f * t + f * 0.035 * (1 - np.exp(-t / 0.035)))) * np.exp(-t / (dur / 5))


def men(n, dur, shape, lo, hi):
    """Many men's voices at once; shape(s, k) is how loud voice k is, s from 0 to 1."""
    m = int(dur * SR)
    s, x = np.arange(m) / m, np.zeros(m)
    for k in range(n):
        f = rng.uniform(lo, hi) * (1 + 0.08 * np.sin(np.pi * np.minimum(1, s * 1.4 + rng.uniform(-0.1, 0.1))))
        v = sum(np.sin(h * 2 * np.pi * np.cumsum(f) / SR + h * k) / h for h in range(1, 10))
        x += (band(v, 430, 780, 5) + 0.5 * band(v, 950, 1350, 5)) * shape(s, k)
    return x / np.sqrt(np.mean(x ** 2) + 1e-12)


def hum():
    """The crowd: hums on nearby notes, each coming and going. A loop."""
    n, tail = LOOP * SR, 2 * SR
    t, out = np.arange(n + tail) / SR, np.zeros((n + tail, 2))
    for k in range(18):
        f = rng.choice([82, 92, 98, 110, 123, 131, 147]) * rng.uniform(0.97, 1.03)
        ph = 2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * rng.uniform(0.2, 0.6) * t + k)
        come = np.clip(np.sin(2 * np.pi * t / rng.uniform(1.7, 4.2) + rng.uniform(0, 6)) + 0.35, 0, 1.2)
        x, p = band(sum(np.sin(h * ph) / h ** 1.2 for h in range(1, 7)), 90, 700) * come, rng.uniform(-0.85, 0.85)
        out += x[:, None] * np.array((math.sqrt((1 - p) / 2), math.sqrt((1 + p) / 2)))
    w = np.linspace(0, 1, tail)[:, None]
    out[:tail] = out[:tail] * np.sqrt(w) + out[n:] * np.sqrt(1 - w)
    return out[:n]


class Scene:
    def __init__(self, n):
        self.n, v = n, json.load(open(os.path.join(R, "voice", f"s{n}.json")))
        self.cues, self.end, self.when = v["cues"], v["seconds"], v.get("when")
        self.lines = [c for c in self.cues if "say" in c]
        self.N = int(self.end * SR)
        self.T, self.TC = np.arange(self.N) / SR, np.arange(int(self.end * CR) + 2) / CR
        self.mix = np.zeros((self.N, 2))

    def L(self, k, j=0):
        s = self.lines[k]["sentences"]
        return s[min(j, len(s) - 1)][0]

    def E(self, k):
        return self.lines[k]["end"]

    def B(self, k, i=0):
        c = self.cues
        to = c.index(self.lines[k]) if k < len(self.lines) else len(c)
        b = c[(c.index(self.lines[k - 1]) + 1 if k else 0):to]
        return b[min(i, len(b) - 1)]["start"] if b else self.L(k)

    def now(self, *ts):
        """When another reading is heard (retime.py): where moments of the one the scene was made to are in it. Asked once, and from then on L, E and B are the new ones."""
        if not self.when:
            return ts
        for c in self.cues:
            c["start"], c["end"] = self.moment(c["start"]), self.moment(c["end"])
            if "say" in c:
                c["sentences"] = [[self.moment(t) for t in s] for s in c["sentences"]]
        return tuple(map(self.moment, ts))

    def moment(self, t):
        """now() for one time, which leaves L, E and B as they are."""
        if not self.when:
            return t
        a, b = zip(*self.when)
        return float(np.interp(t, a, b)) + max(0, t - a[-1])

    def add(self, x, gain, pan=0.0, t=0.0):
        i = int(t * SR)
        if 0 <= i < self.N:
            x = x[:self.N - i] * gain
            self.mix[i:i + len(x), 0] += x * math.sqrt((1 - pan) / 2)
            self.mix[i:i + len(x), 1] += x * math.sqrt((1 + pan) / 2)

    def level(self, keys):
        """A loudness over the scene from (time, level) pairs, eased a little."""
        e = np.interp(self.TC, [k[0] for k in keys], [k[1] for k in keys])
        k = np.hanning(int(0.3 * CR) | 1)
        return np.interp(self.T, self.TC, np.convolve(np.pad(e, len(k) // 2, mode="edge"), k / k.sum(), "valid"))

    def bed(self, loop, gain, *keys):
        """A loop under the scene; a mono one is a different place of itself in each ear."""
        many, g = self.N // (LOOP * SR) + 2, self.level(keys or ((0, 1),)) * gain
        for ch in (0, 1):
            x = loop[:, ch] if loop.ndim > 1 else np.roll(loop, ch * 7 * SR)
            self.mix[:, ch] += np.tile(x, many)[:self.N] * g

    # ------------------------------------------------ places
    def sea(self, *keys):                                                             # far off, under the camp
        t = np.arange(LOOP * SR) / SR
        swell = 0.6 + 0.4 * np.sin(2 * np.pi * 3 * t / LOOP) * np.sin(2 * np.pi * 2 * t / LOOP + 1)
        self.bed(noise(60, 420) * swell, 0.0075, *keys)
        self.bed(noise(700, 2600) * np.maximum(swell - 0.5, 0), 0.0016, *keys)

    def shore(self, *keys):                                                           # near: single waves come in and run out
        t = np.arange(LOOP * SR) / SR
        roar, hiss = np.zeros(len(t)), np.zeros(len(t))
        for at, size in ((0.5, 1), (6.9, 0.7), (12.2, 1.1), (18.6, 0.8)):
            a = (t - at) % LOOP
            roar += size * (1 - np.exp(-a / 0.5)) * np.exp(-a / 2.0)
            hiss += size * (1 - np.exp(-np.maximum(a - 1.2, 0) / 0.6)) * np.exp(-np.maximum(a - 1.2, 0) / 1.6)
        self.bed(noise(45, 240), 0.013, *keys)
        self.bed(noise(110, 750) * roar, 0.034, *keys)
        self.bed(noise(500, 3200) * roar ** 1.3, 0.012, *keys)
        self.bed(noise(1300, 8500) * hiss, 0.007, *keys)

    def crowd(self, *keys):
        self.bed(hum(), 0.0052, *keys)

    def wind(self, gain, *keys):
        t = np.arange(LOOP * SR) / SR
        self.bed(noise(220, 1100) * (0.55 + 0.45 * np.sin(2 * np.pi * 4 * t / LOOP) * np.sin(2 * np.pi * 3 * t / LOOP)), 0.011 * gain, *keys)

    def fire(self, gain, a, b, pan=0.0):
        self.bed(noise(80, 420), 0.011 * gain, (a, 0), (a + 0.6, 1), (b - 0.6, 1), (b, 0))
        t = a
        while t < b - 0.3:
            n = int(0.03 * SR)
            self.add(band(rng.normal(0, 1, n), 1200, 6500) * np.exp(-np.arange(n) / SR / rng.uniform(0.001, 0.005)), 0.10 * gain * rng.random() ** 3, pan, t)
            t += rng.exponential(0.09)

    # ------------------------------------------------ things that happen
    def turn(self, t, dur=1.6, gain=1.0):                                             # the vase turns
        self.add(puff(130, 900, dur, 0.5, 2.0), 0.014 * gain, 0.0, t)

    def steps(self, a, b, every=0.55, gain=1.0, pan=0.0, to=None, many=1):
        for t in np.arange(a, b, every):
            for _ in range(many):
                u, p = (t - a) / max(b - a, 0.01), pan if to is None else pan + (to - pan) * (t - a) / (b - a)
                p = float(np.clip(p + (rng.uniform(-0.6, 0.6) if many > 1 else 0), -0.9, 0.9))
                d = rng.normal(0, 0.03) if many > 1 else 0
                self.add(puff(80, 420, 0.12), 0.030 * gain * rng.uniform(0.8, 1.1), p, max(0, t + d))
                self.add(puff(900, 3800, 0.14, 0.4), 0.0060 * gain, p, max(0, t + d + 0.03))

    def staff(self, t, gain=1.0, pan=0.1):                                            # a staff on the ground
        self.add(thud(78, 0.40), 0.15 * gain, pan, t)
        self.add(puff(500, 2600, 0.07, 0.04), 0.030 * gain, pan, t)

    def shield(self, t, gain=1.0, pan=0.0):
        self.add(thud(rng.uniform(75, 120), 0.24), 0.045 * gain, pan, t)
        self.add(ring(0.8, (rng.uniform(390, 460), 1, 0.12), (rng.uniform(880, 1000), 0.6, 0.08), (rng.uniform(1900, 2300), 0.35, 0.04)), 0.014 * gain, pan, t)

    def blade(self, t, dur, gain=1.0):                                                # bronze along a scabbard
        self.add(puff(2200, 7500, dur, 0.7, 1.2), 0.016 * gain, -0.1, t)
        self.add(ring(dur + 0.8, (2350, 1, 0.35), (3870, 0.6, 0.25), (5480, 0.3, 0.15)) * np.minimum(1, np.arange(int((dur + 0.8) * SR)) / (dur * SR)), 0.0050 * gain, -0.1, t)

    def blow(self, t, pan=0.0):                                                       # the staff across a back
        self.add(puff(500, 2400, 0.28, 0.8, 1.0), 0.022, pan, t - 0.26)
        self.add(thud(135, 0.22), 0.17, pan, t)
        self.add(puff(700, 3400, 0.06, 0.03), 0.055, pan, t)

    def drum(self, t, gain=1.0):
        self.add(thud(62, 1.3), 0.20 * gain, 0, t)
        self.add(puff(150, 900, 0.10, 0.03), 0.035 * gain, 0, t)

    def laugh(self, t, dur, gain=1.0):
        when = rng.uniform(0, 0.25, 30)
        self.add(men(16, dur, lambda s, k: np.maximum(0, np.sin(2 * np.pi * (4.6 + 0.09 * k) * s * dur + k)) ** 1.5 * np.clip((s - when[k]) / 0.1, 0, 1) * np.clip((1 - s) / 0.45, 0, 1), 120, 230), 0.022 * gain, 0, t)

    def shout(self, t, dur, gain=1.0):
        self.add(men(18, dur, lambda s, k: np.minimum(1, s / 0.15) * (1 - s) ** 1.2, 110, 215) + 0.4 * noise(500, 2200, int(dur * SR)) * 0.5 * (1 - np.arange(int(dur * SR)) / (dur * SR)) ** 2, 0.026 * gain, 0, t)

    def duduk(self, t, dur, fade, gain=0.42):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "79.0", "-t", str(dur), "-i", DUDUK, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, "<f4").reshape(-1, 2) * gain
        u = np.arange(len(x)) / SR
        self.music.append((int(t * SR), x * np.clip(np.minimum(u / 0.05, (dur - u) / fade), 0, 1)[:, None]))

    music = None
    loud = None                                                                       # how loud all of it is, where a scene needs another number than the others

    def write(self):
        soft = np.minimum(1, np.minimum(self.T / 0.25, (self.end - self.T) / 0.35))[:, None]
        mix = np.tanh(self.mix * soft * 4.2) / 1.05 * 0.95
        with wave.open(os.path.join(R, "voice", f"s{self.n}.wav")) as w:
            assert SR % w.getframerate() == 0 and w.getsampwidth() == 2, w.getparams()
            said, up = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(1) / 32768, SR // w.getframerate()
        said = np.fft.irfft(np.fft.rfft(said), len(said) * up) * up
        voice = np.zeros(self.N)
        voice[:min(self.N, len(said))] = said[:self.N]
        talk = np.zeros(len(self.TC))
        for line in self.lines:
            for a, b in line["sentences"]:
                talk[(self.TC > a - 0.3) & (self.TC < b + 0.3)] = 1
        k = np.hanning(int(0.5 * CR) | 1)
        duck = np.interp(self.T, self.TC, 10 ** (-5.0 * np.convolve(np.pad(talk, len(k) // 2, mode="edge"), k / k.sum(), "valid") / 20))
        for i, x in self.music:
            x = x[:self.N - i]
            mix[i:i + len(x)] += x
        full = (mix * duck[:, None] + voice[:, None]) * (self.loud or (0.82 if self.when else 1))        # (the performed voice shouts, too: room for that, in every scene the same)
        big = np.abs(full)
        full = np.where(big > 0.8, np.sign(full) * (0.8 + 0.17 * np.tanh((big - 0.8) / 0.17)), full)
        os.makedirs(os.path.join(R, "sound"), exist_ok=True)
        with wave.open(os.path.join(R, "sound", f"s{self.n}.wav"), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((full * 32767).astype("<i2").tobytes())
        db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
        under = mix * duck[:, None]
        quiet = talk[np.minimum((self.T * CR).astype(int), len(talk) - 1)] == 0
        print(f"s{self.n}: {self.end:.1f} s; under the voice {db(under[~quiet]):.0f} dB, between the lines {db(under[quiet]):.0f} dB, the voice {db(voice[~quiet]):.0f} dB, peak {big.max():.2f}", flush=True)


# ---------------------------------------------------------------- the scenes
def s1(s):
    s.sea((0, 0), (0.6, 1.6), (s.B(0, 1), 1.0), (s.L(0), 0.6), (s.B(1, 1) - 0.1, 0.6), (s.B(1, 1) + 0.3, 0), (99, 0))
    s.turn(s.B(0, 1) + 0.2, 3.0, 1.3)
    s.blade(s.L(0, 1) - 0.3, 0.6, 0.8)
    s.add(puff(1800, 6500, 0.7, 0.4), 0.010, -0.2, s.B(1) + 0.2)                      # a hand is painted in
    s.add(puff(500, 3000, 0.30, 0.2), 0.016, -0.1, s.B(1) + 1.0)
    s.turn(s.B(1, 2) + 0.6, 3.4, 1.2)


def s2(s):
    for i in range(10):
        t = 0.3 + i * (s.E(0) - 3) / 10
        s.steps(t, t + 0.8, 0.35, 0.7, 0.2 if i % 2 else -0.2)
        s.add(puff(200, 1200, 0.4, 0.7), 0.012, 0, t + 1.15)
        s.shield(t + 1.55, 0.9, rng.uniform(-0.5, 0.5))
    for i in range(3):                                                                # wings coming down
        for j in range(9):
            s.add(puff(300, 1900, 0.16, 0.5), 0.010 * (0.4 + j / 14), -0.4 + 0.4 * i, s.E(0) - 7 + i + 0.38 * j)
    s.wind(0.8, (0, 0.6), (s.B(1) - 0.2, 0.6), (s.B(1) + 0.3, 0), (999, 0))
    s.duduk(s.B(1, 1), 10.0, 3.4)
    s.sea((0, 0), (s.B(1, 2), 0), (s.B(1, 2) + 2, 1.3), (s.B(2), 1.2), (s.B(2) + 2, 0.4), (s.L(2, 2), 0.5), (s.B(3), 1.2), (s.E(3), 0.9))
    for t in np.arange(s.B(3) + 0.3, s.L(3, 1), 1.5):                                 # oars
        s.add(puff(250, 1600, 0.7, 0.3), 0.013, -0.2, t)
        s.add(ring(0.12, (240, 1, 0.03), (610, 0.5, 0.02)), 0.020, -0.2, t)
    for t in (s.B(1, 2), s.B(2), s.L(2, 1), s.B(3)):
        s.turn(t, 1.8)


def s6(s):
    s.fire(1.0, 0, 3.0)
    gone = s.L(9, 3)                                                                  # "We came for you, dog-face": nobody makes a sound
    here = lambda a, b, on: [(a - 0.2, on), (a + 0.3, 0.15 * on), (b - 0.3, 0.15 * on), (b + 0.3, on)]
    s.crowd((0, 0.4), (3, 0.9), (s.L(0, 1), 0.4), (s.L(2), 0.5), *here(s.L(3, 1) + 2.6, s.B(4), 0.5), (s.B(4) + 0.8, 1.2), (s.L(4), 0.6), *here(s.L(6), s.L(7), 0.5), (s.L(8, 1), 0.7), (s.B(9) + 0.3, 1.3), (s.L(9), 0.45),
            (s.L(9, 1) - 0.3, 0.1), (gone, 0), (s.E(10), 0), (s.L(11), 0.3), (s.B(13), 0.3), (s.B(13) + 0.4, 0), (999, 0))
    s.sea((0, 0.8), (gone - 0.5, 0.9), (gone, 0.3), (s.B(13), 0.4), (s.B(13) + 0.4, 0), (999, 0))
    s.add(puff(200, 1100, 0.32, 0.6), 0.018, 0.35, s.B(4) + 0.1)                      # the chair, and he is up
    s.staff(s.B(4) + 0.75)
    for t in rng.uniform(s.B(9) + 0.1, s.B(9) + 1.5, 16):                             # the ring leans back
        s.add(puff(80, 460, 0.12), 0.018 * rng.uniform(0.6, 1.1), rng.uniform(-0.8, 0.8), float(t))
    for t in (0.1, 0.9, 1.35, 2.3):                                                   # a cattle bell
        s.add(ring(0.7, (640, 1, 0.12), (1510, 0.7, 0.09), (2380, 0.4, 0.05)), 0.016, -0.2 + 0.1 * t, s.L(9, 1) + t)
    s.wind(1.5, (0, 0), (s.L(9, 2) - 0.3, 0), (s.L(9, 2) + 1.2, 1), (gone - 0.4, 1), (gone, 0), (999, 0))
    for d, f in ((0.3, 420), (0.9, 510), (1.5, 380), (2.1, 455)):                     # his prizes, one on another; and the other's
        s.add(ring(1.2, (f, 1, 0.22), (f * 2.3, 0.6, 0.16), (f * 4.1, 0.3, 0.08)), 0.017, -0.2, s.L(9, 4) + d)
    s.add(ring(0.5, (1250, 1, 0.08), (2900, 0.5, 0.05)), 0.009, 0.1, s.L(9, 4) + 5.4)
    for t in (s.L(3, 1) + 2.6, s.L(6), s.L(12, 1)):
        s.turn(t, 1.4)


def s7(s):
    stop = s.B(1) + 0.9
    s.crowd((0, 0.5), (s.L(0), 0.3), (s.L(0, 1), 0.12), (stop, 0), (s.B(4) + 1.4, 0), (s.end, 0.5))
    s.sea((0, 0.8), (stop - 0.3, 0.6), (stop, 0), (s.B(4) + 1.2, 0), (s.end, 0.7))
    for t in np.arange(s.L(0) + 0.6, s.B(1), 0.98):                                   # the heart, split in two
        s.add(thud(52, 0.5), 0.13, 0, t)
        s.add(thud(47, 0.5), 0.085, 0, t + 0.26)
    s.blade(s.L(0, 1) + 0.2, s.B(1) + 0.6 - s.L(0, 1), 0.7)
    s.add(ring(3.6, (587, 1, 0.9), (881, 0.6, 0.8), (1762, 0.35, 0.5), (3530, 0.15, 0.3)) * np.minimum(1, np.arange(int(3.6 * SR)) / (0.25 * SR)), 0.013, -0.3, s.B(1) + 0.3)       # she is there
    s.add(puff(500, 3000, 0.28, 0.2), 0.022, -0.1, s.B(1) + 1.05)                     # his hair
    s.blade(s.B(4) + 0.2, 0.6, 0.9)
    s.add(ring(0.16, (1500, 1, 0.020), (3400, 0.7, 0.012), (620, 0.6, 0.03)), 0.085, -0.1, s.B(4) + 0.88)      # one click


def s8(s):
    s.crowd((0, 0.9), (s.L(0), 0.4), (s.L(1, 2), 0.3), (s.B(2), 0.1), (s.B(2) + 1.6, 1.1), (s.L(2), 0.45), (s.B(6), 0.5), (s.B(6) + 0.6, 1.1), (s.end, 0))
    s.sea((0, 0.8), (999, 0.8))
    s.staff(0.9, 0.7)
    s.add(puff(400, 2600, 0.6, 0.6), 0.020, 0, s.B(2) + 0.3)
    s.staff(s.B(2) + 1.0, 1.3)
    for i in range(7):                                                                # it rolls: gold studs on the ground
        s.add(ring(0.2, (rng.uniform(700, 900), 1, 0.03), (2100, 0.5, 0.02)), 0.030 * 0.78 ** i, 0.2 + 0.05 * i, s.B(2) + 1.15 + 0.17 * i * (1 + 0.08 * i))
    for i in range(4):
        s.shield(s.L(1, 2) + 3.4 + 1.1 * i, 0.7, -0.3 + 0.1 * i)                      # men falling in heaps
    for i in range(8):
        s.add(thud(95 if i % 2 else 80, 0.18), 0.055, 0.2, s.L(3, 1) + 2.8 + 0.42 * i + 0.1 * (i % 2))          # hooves, in the mountains
    s.steps(s.B(6) + 0.3, s.B(6) + 1.8, 0.16, 0.6, 0.3, 0.9, 3)
    s.steps(s.B(6) + 0.4, s.end, 0.5, 1.2, -0.1)                                     # and he goes the other way


def s9(s):
    s.shore((0, 0.75), (s.L(1), 0.55), (s.B(2, 1), 0.75), (999, 0.75))
    s.wind(0.4)
    s.steps(s.B(2) + 0.1, s.B(2) + 1.7, 0.5, 0.8, -0.1, -0.5)
    s.steps(s.B(2) + 2.2, s.B(2, 1), 0.5, 0.8, -0.5, 0.0)
    for i, t in enumerate(np.arange(s.B(2, 1) + 0.2, s.B(2, 1) + 7.5, 0.52)):         # three of them, going
        s.steps(t, t + 0.1, 0.5, 0.75 * 0.84 ** i, 0.1 + 0.04 * i)


def s10(s):
    calm, back = s.B(1), s.B(6)
    s.shore((0, 1.1), (calm, 1.0), (calm + 1.4, 0.28), (s.L(2), 0.3), (s.B(3), 0.5), (s.L(3), 0.3), (back, 0.3), (back + 3, 0.9), (999, 0.95))
    s.wind(0.9, (0, 0.6), (calm, 0.6), (calm + 1, 0.1), (back, 0.1), (back + 3, 0.7), (999, 0.7))
    t = np.arange(LOOP * SR) / SR
    breath = sum(np.sin(2 * np.pi * round(f * LOOP) / LOOP * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (i + 2) * t / LOOP)) / (i + 1) for i, f in enumerate((147, 220.5, 294, 441)))
    s.bed(breath, 0.0042, (0, 0), (calm + 0.6, 0), (s.L(1), 1), (back, 0.9), (back + 2.5, 0), (999, 0))        # she is there: a low breath, no footsteps
    s.add(puff(700, 4200, 2.2, 0.4), 0.010, 0.1, s.B(2) + 1.0)
    for i in range(10):                                                              # water comes into the hollow
        s.add(ring(0.12, (rng.uniform(500, 1100), 1, 0.025)), 0.014, 0.15, back + 1.2 + 0.2 * i + rng.uniform(0, 0.08))


def s11(s):
    s.sea((0, 1.3), (s.B(1), 1.0), (s.B(1) + 1.5, 0.5), (999, 0.9))
    s.fire(0.8, s.L(0) + 1.0, s.B(1) + 1.4, 0.4)
    for t in np.arange(0.5, s.L(0) + 1.5, 1.5):
        s.add(puff(250, 1600, 0.7, 0.3), 0.013, -0.4, t)
    s.steps(s.L(0) + 0.2, s.L(0) + 3.2, 0.42, 0.7, -0.2, 0.2)
    s.add(puff(500, 3000, 0.6, 0.4), 0.010, 0.2, s.L(0) + 3.2)
    s.turn(s.B(1) + 0.8, 2.0)
    s.turn(s.L(1), 2.0)


def s12(s):
    quiet = s.B(3, 1)
    s.wind(1.1, (0, 0.6), (1.6, 1), (s.B(1), 0.8), (s.L(1), 0.5), (quiet, 0.5), (quiet + 0.4, 0), (s.B(3, 2), 0), (s.L(3), 0.35), (s.B(5), 0.35), (s.B(5) + 0.6, 0), (s.L(5), 0), (999, 0))
    low = s.B(5) + 1.6
    t = np.arange(int(3.2 * SR)) / SR
    s.add(np.sin(2 * np.pi * 41 * t) * np.exp(-t / 0.9) + 0.6 * np.sin(2 * np.pi * 61.5 * t) * np.exp(-t / 0.6), 0.17, 0, low)       # the vase shakes
    s.add(noise(30, 120, int(2.4 * SR)) * np.exp(-np.arange(int(2.4 * SR)) / SR / 0.7), 0.075, 0, low)
    s.add(puff(3000, 9000, 1.8, 0.15, 2.0), 0.008, 0.2, low + 0.25)                   # dust from the rim
    s.crowd((0, 0), (s.L(5), 0), (s.L(5) + 1, 0.6), (s.B(6), 0.6), (s.B(6) + 1, 0), (999, 0))
    for i, t0 in enumerate(np.arange(s.L(5, 1) + 0.2, s.E(5) - 1, 0.95)):            # lame: one foot heavier than the other
        s.steps(t0, t0 + 0.1, 0.5, 1.2, -0.2 + 0.05 * i)
        s.steps(t0 + 0.34, t0 + 0.44, 0.5, 0.6, -0.2 + 0.05 * i)
    s.laugh(s.L(5, 1) + 3.0, 4.6, 0.8)
    s.turn(s.L(5), 1.6)
    s.turn(s.B(6), 1.7, 1.2)


def s13(s):
    s.sea((0, 0.9), (999, 0.7))
    s.wind(0.7, (0, 0.5), (1.5, 1), (s.L(0, 3), 0.7), (s.L(1), 0), (999, 0))
    s.crowd((0, 0), (s.L(1) + 0.5, 0), (s.L(1) + 2, 0.7), (s.B(2), 0.5), (s.B(2) + 0.6, 1.4), (s.L(3) - 0.4, 0.9), (s.L(3), 0.35), (s.B(5), 0.8), (s.B(5) + 1.6, 0.2), (s.B(6), 0.2), (s.B(6) + 0.5, 0.8), (999, 0.5))
    s.add(puff(300, 1700, 1.5, 0.6), 0.022, 0, s.B(2))                                # like corn in the wind
    s.shout(s.L(2) + 0.1, 2.0, 0.9)
    s.shout(s.L(2) + 2.0, 1.8, 0.6)
    s.steps(s.B(2) + 1.0, s.L(3) - 0.2, 0.13, 0.55, 0.0, 0.0, 3)
    s.steps(s.B(3), s.L(3) - 0.1, 0.27, 1.2, 0.5, 0.0)
    s.staff(s.L(3) - 0.05, 0.8)
    s.blow(s.B(4) + 0.65)
    for t in rng.uniform(s.B(5) + 0.1, s.B(5) + 1.6, 14):
        s.add(puff(80, 460, 0.12), 0.018, rng.uniform(-0.8, 0.8), float(t))
    s.blow(s.B(6) + 0.65)
    s.laugh(s.B(6) + 0.9, 3.4, 0.8)
    s.laugh(s.E(6) - 1.6, 1.6, 0.7)


def march(s, a, b, keys):
    beat, n = 0.449, int(LOOP * SR)
    x = np.zeros((n, 2))
    for k in range(int(LOOP / beat)):
        for _ in range(9):
            i, y, p = int(max(0, (k * LOOP / int(LOOP / beat) + rng.normal(0, 0.022))) * SR), puff(70, 460, 0.13), rng.uniform(-0.8, 0.8)
            y = y[:n - i] * rng.uniform(0.6, 1.1)
            x[i:i + len(y)] += y[:, None] * np.array((math.sqrt((1 - p) / 2), math.sqrt((1 + p) / 2)))
    s.bed(x, 0.017, (0, 0) if a > 0 else (0, 1), (a, 0) if a > 0 else (0.01, 1), *keys, (b, 0), (999, 0))


def s14(s):
    sing = s.L(0, 1)
    march(s, 0, sing + 0.3, [(sing - 0.6, 1)])
    march(s, s.B(2) + 0.3, s.end + 5, [(s.B(2) + 1.5, 1), (s.end, 1.2)])
    s.sea((0, 0.4), (sing - 0.5, 0.4), (sing + 0.4, 1.5), (s.B(2), 1.3), (s.B(2) + 1.5, 0.4), (999, 0.4))
    s.turn(sing + 0.1, 3.0, 1.2)
    for t in np.arange(sing + 0.6, s.B(2), 1.5):
        s.add(puff(250, 1600, 0.7, 0.3), 0.011, rng.uniform(-0.3, 0.3), t)
    for i in range(6):                                                                # "A drum, one stroke to each"
        s.drum(s.L(1, i) - 0.32)
    n = int(1.3 * SR)                                                                 # the gates
    s.add(band(np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(46, 70, n)) / SR)) * rng.uniform(0.5, 1, n), 250, 1500) * np.sin(np.pi * np.arange(n) / n), 0.030, 0.3, s.B(2) + 1.0)
    s.drum(s.L(2, 0) - 0.3, 0.8)
    s.bed(noise(28, 85), 0.055, (0, 0), (s.L(2) + 2, 0), (s.end, 1))                  # the ground hums


def s15(s):
    march(s, 0, s.L(0) + 1.5, [(1.0, 0.9), (s.B(0, 1), 0.45)])
    s.sea((0, 0.5), (s.B(0, 1), 1.0), (s.B(1), 1.2), (s.B(2), 1.7), (s.end - 2.0, 1.7), (s.end - 0.3, 0.3))
    for t in (s.L(0) + 0.8, s.L(0) + 3.7):
        s.add(puff(500, 2800, 0.6, 0.6), 0.013, 0.1, t)                               # a discus
        s.add(thud(110, 0.2), 0.045, 0.6, t + 1.1)
    s.add(puff(300, 1500, 0.5, 0.2), 0.020, 0.2, s.B(0, 1) + 1.4)                    # a horse breathes out
    s.turn(s.B(1), 2.2)
    s.duduk(s.E(1) + 0.15, s.end - s.E(1) - 0.2, 0.9, 0.36)                           # the same phrase, left unfinished


if __name__ == "__main__":                                                            # (scripts/iliad/sword_sound.py takes its tools from here; scene 1 is made there)
    for n in [int(a) for a in sys.argv[1:]] or [2, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]:
        scene = Scene(n)
        scene.music = []
        globals()[f"s{n}"](scene)
        scene.write()
