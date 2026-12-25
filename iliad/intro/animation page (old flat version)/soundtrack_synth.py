"""Iliad intro soundtrack: physically modelled ancient Greek instruments, timed to the film (47 s, 120 bpm grid)."""
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d
from scipy.io import wavfile
import pyloudnorm as pyln

SR = 48000
LEN = 47.0
N_TOTAL = int(SR * LEN)
rng = np.random.default_rng(7)
BEAT = 0.5

music = np.zeros((2, N_TOTAL))
lyre_bus = np.zeros((2, N_TOTAL))
aulos_bus = np.zeros((2, N_TOTAL))
foley = np.zeros((2, N_TOTAL))


def add(buf, t, sig, pan=0.0, gain=1.0):
    i = int(round(t * SR))
    if i < 0:
        sig = sig[-i:]; i = 0
    n = min(len(sig), N_TOTAL - i)
    if n <= 0:
        return
    a = (pan + 1) * np.pi / 4
    buf[0, i:i + n] += sig[:n] * np.cos(a) * gain
    buf[1, i:i + n] += sig[:n] * np.sin(a) * gain


def bp(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)


def lp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, 'high', fs=SR, output='sos'), x)


def tt(n):
    return np.arange(n) / SR


# ---------- tuning: Archytas' diatonic genus, ancient Dorian on E, mese A = 220 Hz ----------
RATIO = {0: 1.0, 1: 28 / 27, 3: 32 / 27, 5: 4 / 3, 7: 3 / 2, 8: 14 / 9, 10: 16 / 9}
SEMI = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
E2 = 110 * 3 / 4


def hz(name):
    midi = 12 * (int(name[1:]) + 1) + SEMI[name[0]]
    k = midi - 40
    return E2 * 2 ** (k // 12) * RATIO[k % 12]


def hum(t, sd=0.012):
    return t + rng.normal(0, sd)


# ---------- lyre / kithara: extended Karplus-Strong with fractional-delay allpass ----------
def lyre_note(freq, ring, vel, bright=0.5, pos=0.14):
    P = SR / freq
    sm = float(np.clip(0.5 - 0.3 * np.log2(freq / 165), 0.15, 0.5))
    N = int(np.floor(P - sm - 0.1))
    d = P - sm - N
    c = (1 - d) / (1 + d)
    t60 = float(np.clip(3.0 * (196 / freq) ** 0.35, 1.6, 4.5))
    g = min(0.001 ** (1 / (freq * t60)), 0.99995)
    L = int(SR * ring) + 1
    pk = max(2, int(pos * N))
    tri = np.concatenate([np.linspace(0, 1, pk, endpoint=False), np.linspace(1, 0, N - pk)])
    tri -= tri.mean()
    sm_w = max(1, int(N * (0.045 - 0.035 * bright * vel)))
    tri = np.convolve(tri, np.ones(sm_w) / sm_w, mode='same')
    exc = tri / (np.max(np.abs(tri)) + 1e-9) + 0.12 * lp(rng.uniform(-1, 1, N), 3000, 1)
    x = np.zeros(L); x[:N] = exc
    den = np.zeros(N + 3); den[0] = 1; den[1] = c
    den[N] -= g * (1 - sm) * c; den[N + 1] -= g * ((1 - sm) + sm * c); den[N + 2] -= g * sm
    y = signal.lfilter([1, c], den, x)
    rel = int(0.14 * SR)
    y[-rel:] *= np.linspace(1, 0, rel) ** 2
    y /= (np.max(np.abs(y[:N * 4])) + 1e-9)
    click = hp(rng.normal(0, 1, int(0.004 * SR)), 2500) * np.exp(-tt(int(0.004 * SR)) / 0.001) * 0.12
    y[:len(click)] += click
    return y * vel


def lyre(t, name, beats, vel, pan=-0.15, ring_k=1.4):
    dur = beats * BEAT
    ring = min(dur * ring_k + 0.45, 3.2)
    v = vel * rng.uniform(0.9, 1.05)
    add(lyre_bus, hum(t), lyre_note(hz(name), ring, v), pan)


def strum(t, names, vel, pan=-0.15, spread=0.022, ring=1.6):
    for i, n in enumerate(names):
        add(lyre_bus, t + i * spread + rng.normal(0, 0.003), lyre_note(hz(n), ring, vel * (0.75 + 0.25 * (i == len(names) - 1))), pan)


def lyre_line(start_beat, notes, vel, k=1.0, pan=-0.15, ring_k=1.4):
    b = start_beat
    for name, d in notes:
        lyre(b * BEAT, name, d * k, vel, pan, ring_k)
        b += d * k
    return b


# ---------- aulos: reed pipe, additive with formants, breath, delayed vibrato, tonguing ----------
def aulos_phrase(notes, vel, drone=False, vib_depth=11):
    """notes: list of (t_start, dur, name). Legato within the phrase."""
    t0 = notes[0][0]
    t1 = notes[-1][0] + notes[-1][1]
    n = int((t1 - t0 + 0.25) * SR)
    time = tt(n) + t0
    f = np.zeros(n); amp = np.zeros(n)
    for i, (ts, d, name) in enumerate(notes):
        a = int((ts - t0) * SR); b = int((ts - t0 + d) * SR)
        f[a:b] = hz(name)
        if i == 0:
            f[:a] = hz(name)
    f[int((t1 - t0) * SR):] = hz(notes[-1][2])
    # portamento between notes
    f = signal.lfilter([1 - 0.9985], [1, -0.9985], f, zi=[f[0] * 0.9985])[0]
    # vibrato delayed after each attack, slight drift
    vib = np.zeros(n)
    for ts, d, name in notes:
        a = int((ts - t0) * SR); b = min(n, int((ts - t0 + d) * SR))
        seg = tt(b - a)
        on = np.clip((seg - 0.3) / 0.5, 0, 1)
        vib[a:b] = on * np.sin(2 * np.pi * 5.3 * seg + rng.uniform(0, 6)) * vib_depth
    drift = lp(rng.normal(0, 1, n), 3) * 60
    cents = vib + drift
    f = f * 2 ** (cents / 1200)
    # envelope: phrase attack/release, tonguing dips at note boundaries
    env = np.ones(n)
    att = int(0.07 * SR); env[:att] = np.linspace(0, 1, att) ** 1.5
    rel = int(0.2 * SR); end = int((t1 - t0) * SR)
    env[end:] = 0; env[max(0, end - rel):end] *= np.linspace(1, 0, min(rel, end))
    if not drone:
        for ts, d, name in notes[1:]:
            a = int((ts - t0) * SR)
            w = int(0.045 * SR)
            dip = 1 - 0.5 * np.sin(np.linspace(0, np.pi, w))
            env[max(0, a - w // 2):a - w // 2 + w] *= dip[:len(env[max(0, a - w // 2):a - w // 2 + w])]
    env *= 1 + 0.04 * lp(rng.normal(0, 1, n), 6) * 20
    phase = 2 * np.pi * np.cumsum(f) / SR
    y = np.zeros(n)
    fmax = f.max()
    for h in range(1, 40):
        if h * fmax > 9000:
            break
        ah = h ** -0.8 * (1.0 if h % 2 else 0.55)
        y += ah * np.sin(h * phase + rng.uniform(0, 6))
    body = 0.45 * lp(y, 4500) + 1.1 * bp(y, 800, 1500) + 0.55 * bp(y, 2200, 3200)
    breath = bp(rng.normal(0, 1, n), 1200, 6000) * 0.05
    out = (body / (np.max(np.abs(body)) + 1e-9) + breath) * env
    out = np.tanh(1.6 * out) / np.tanh(1.6)
    out = lp(out, 6500, 2)
    return t0, out * vel


def aulos(notes, vel, pan=0.12, drone=False):
    t0, y = aulos_phrase(notes, vel, drone=drone)
    add(aulos_bus, t0, y, pan)


def beats_to_notes(start_beat, feet, k=1.0):
    out = []; b = start_beat
    for foot in feet:
        for name, d in foot:
            out.append((b * BEAT, d * k * BEAT, name)); b += d * k
    return out


# ---------- percussion ----------
MODES = np.array([1, 1.59, 2.14, 2.30, 2.65, 2.92, 3.16, 3.50, 3.60, 4.06])


def tympanon(kind='dum', vel=1.0, f0=92):
    n = int(0.9 * SR); t = tt(n)
    if kind == 'big':
        f0 = 68; amps = np.array([1, .55, .38, .3, .22, .16, .12, .09, .07, .05]); dec = 0.75
    elif kind == 'dum':
        amps = np.array([1, .5, .35, .3, .2, .15, .1, .08, .06, .05]); dec = 0.42
    else:
        f0 = 118; amps = np.array([.12, .3, .5, .55, .55, .5, .45, .4, .35, .3]); dec = 0.18
    y = np.zeros(n)
    glide = 1 + 0.05 * np.exp(-t / 0.03)
    for r, a in zip(MODES, amps):
        ph = 2 * np.pi * np.cumsum(f0 * r * glide) / SR
        y += a * np.sin(ph + rng.uniform(0, 6)) * np.exp(-t / (dec / r ** 0.7))
    slap = bp(rng.normal(0, 1, n), 700, 4500) * np.exp(-t / (0.007 if kind != 'tek' else 0.012))
    y = y / np.max(np.abs(y)) + slap * (0.35 if kind != 'tek' else 0.9)
    return y * vel


def krotala(vel=1.0):
    n = int(0.12 * SR); t = tt(n); y = np.zeros(n)
    for off, g in ((0, 1.0), (0.018 + rng.uniform(0, .006), 0.7)):
        i = int(off * SR); m = n - i; tm = t[:m]
        c = bp(rng.normal(0, 1, m), 1400, 4200) * np.exp(-tm / 0.004)
        c += 0.5 * np.sin(2 * np.pi * 2350 * tm) * np.exp(-tm / 0.018) + 0.3 * np.sin(2 * np.pi * 3420 * tm) * np.exp(-tm / 0.012)
        y[i:] += c * g
    return y / np.max(np.abs(y)) * vel


def metal(base, ratios, decays, n_s, vel, noise=0.3):
    n = int(n_s * SR); t = tt(n); y = np.zeros(n)
    for r, d in zip(ratios, decays):
        y += rng.uniform(0.4, 1) * np.sin(2 * np.pi * base * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    y /= np.max(np.abs(y))
    y += hp(rng.normal(0, 1, n), 2000) * np.exp(-t / 0.01) * noise
    return y * vel


def kymbala(vel=1.0):
    a = metal(1180, [1, 2.08, 2.92, 4.18, 5.2, 6.7], [2.6, 1.7, 1.2, 0.9, 0.6, 0.4], 3.2, 1)
    b = metal(1196, [1, 2.1, 2.95, 4.2, 5.25, 6.8], [2.4, 1.6, 1.1, 0.8, 0.5, 0.35], 3.2, 1)
    return (a + b) / 2 * vel


def bronze_clang(vel=1.0):
    return metal(372, [1, 1.54, 2.27, 2.83, 3.6, 4.4, 5.9, 7.3], [1.1, 0.9, 0.7, 0.55, 0.45, 0.35, 0.25, 0.2], 2.0, vel, noise=0.6)


def footstep(vel=1.0, armour=0.0):
    n = int(0.2 * SR); t = tt(n)
    y = lp(rng.normal(0, 1, n), 900) * np.exp(-t / 0.018) * 1.4
    y += np.sin(2 * np.pi * 62 * t) * np.exp(-t / 0.05)
    y += bp(rng.normal(0, 1, n), 1500, 5000) * np.exp(-t / 0.03) * 0.25
    if armour:
        y += metal(rng.uniform(2900, 3600), [1, 1.7, 2.6], [0.12, 0.08, 0.05], 0.2, armour, 0.1)
    return y * vel


def hoof(vel=1.0):
    n = int(0.15 * SR); t = tt(n)
    y = lp(rng.normal(0, 1, n), 1600) * np.exp(-t / 0.012) * 1.2
    y += np.sin(2 * np.pi * rng.uniform(95, 125) * t) * np.exp(-t / 0.035)
    return y * vel


def stone_knock(vel=1.0):
    n = int(0.25 * SR); t = tt(n)
    y = bp(rng.normal(0, 1, n), 120, 900) * np.exp(-t / 0.03) * 1.5
    y += np.sin(2 * np.pi * rng.uniform(140, 220) * t) * np.exp(-t / 0.05)
    y += bp(rng.normal(0, 1, n), 2000, 6000) * np.exp(-t / 0.05) * 0.15
    return y * vel


def noise_bed(t0, t1, lo, hi, level, swell_period=None, fade=0.8):
    n = int((t1 - t0) * SR); t = tt(n)
    y = bp(rng.normal(0, 1, n), lo, hi, order=2)
    env = np.ones(n)
    if swell_period:
        env = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * t / swell_period + rng.uniform(0, 6))) ** 2
    f = int(fade * SR); env[:f] *= np.linspace(0, 1, f); env[-f:] *= np.linspace(1, 0, f)
    return y / np.std(y) * env * level


# =================================== SCORE ===================================
D = lambda a, b, c: [(a, 1), (b, 0.5), (c, 0.5)]
Sp = lambda a, b: [(a, 1), (b, 1)]

# Aulos drone pipe (with breaths at line ends)
aulos([(0.4, 6.6, 'E3')], 0.218, drone=True, pan=0.1)
aulos([(7.25, 4.9, 'E3')], 0.204, drone=True, pan=0.1)
aulos([(12.35, 5.4, 'E3')], 0.204, drone=True, pan=0.1)
aulos([(17.95, 6.5, 'E3')], 0.204, drone=True, pan=0.1)
aulos([(25.2, 8.7, 'E3')], 0.204, drone=True, pan=0.1)
aulos([(34.3, 5.6, 'A3')], 0.136, drone=True, pan=0.1)
aulos([(40.0, 6.3, 'E3')], 0.231, drone=True, pan=0.1)

# Line 1 - invocation, solo lyre
lyre_line(1, sum([D('A3', 'A3', 'B3'), D('C4', 'B3', 'A3'), Sp('G3', 'A3'), D('B3', 'C4', 'D4'), D('E4', 'D4', 'C4'), [('B3', 1), ('A3', 2)]], []), 0.55)
strum(0.45, ['E3', 'A3'], 0.35)
strum(6.45, ['E3', 'B3', 'E4'], 0.3)

# Line 2 - the ships: lyre line over a rocking low string figure
for bar in range(3):
    for off, nm in ((0, 'E3'), (0.75, 'B3'), (1.5, 'G3')):
        tb = 6 + bar * 2 + off
        if tb < 11.4:
            lyre(hum(tb, 0.008), nm, 1.2, 0.26, pan=0.25, ring_k=1.0)
lyre_line(15, sum([D('E4', 'D4', 'C4'), D('D4', 'C4', 'B3'), Sp('A3', 'G3'), [('F3', 1), ('E3', 2)]], []), 0.52)

# Line 3 - Troy's walls: low, heavy
lyre_line(25, sum([D('A3', 'G3', 'F3'), Sp('E3', 'E3'), D('F3', 'G3', 'A3'), [('G3', 1), ('E3', 2)]], []), 0.55)
for b, v in ((24, 0.55), (28, 0.65), (32, 0.75)):
    add(music, hum(b * BEAT, 0.004), tympanon('big', v), -0.05)

# Line 4 - the march: aulos melody, lyre doubles foot-heads an octave below, drum + clappers in the dactyl
L4 = [D('E4', 'E4', 'D4'), D('C4', 'D4', 'E4'), D('F4', 'E4', 'D4'), [('C4', 1), ('A3', 2)]]
aulos(beats_to_notes(36, L4), 0.55, pan=0.12)
lowmap = {'E4': 'E3', 'C4': 'C3', 'F4': 'F3', 'A3': 'A2', 'D4': 'D3'}
b = 36
for foot in L4:
    lyre(b * BEAT, lowmap[foot[0][0]], 1.4, 0.45, pan=-0.25)
    b += sum(d for _, d in foot)
for bar in range(8):
    s = 17.5 + bar * 0.5 * 2
    if s >= 22.0:
        break
    add(music, hum(s, 0.005), tympanon('dum', 0.62), -0.08)
    add(music, hum(s + 0.5, 0.005), krotala(0.36), 0.35)
    add(music, hum(s + 0.75, 0.005), krotala(0.3), 0.35)

# The duel: steps quicken, silence, the clash, a falling phrase
times = [22.3]
for gap in (0.42, 0.38, 0.34, 0.3, 0.26, 0.22, 0.19):
    times.append(times[-1] + gap)
for i, tm in enumerate(times):
    add(music, tm, tympanon('tek' if i % 2 else 'dum', 0.35 + i * 0.05), 0.0)
CLASH = 24.65
add(music, CLASH, tympanon('big', 1.0), 0)
add(music, CLASH + 0.01, kymbala(0.28), 0.2)
strum(CLASH + 0.02, ['E2', 'B2', 'E3', 'G3'], 0.45, spread=0.03, ring=2.8)
aulos([(25.1, 0.25, 'A4'), (25.35, 0.25, 'G4'), (25.6, 0.5, 'F4'), (26.1, 0.5, 'G4'), (26.6, 0.4, 'F4'), (27.0, 0.8, 'E4')], 0.38, pan=0.12)

# The chariot: gallop on the frame drum, aulos high and urgent, lyre heads below
L6 = [D('E4', 'F4', 'G4'), D('A4', 'A4', 'B4'), D('C5', 'B4', 'A4'), D('B4', 'C5', 'D5'), D('E5', 'D5', 'C5'), Sp('B4', 'A4')]
aulos(beats_to_notes(56, L6), 0.5, pan=0.12)
b = 56
for foot in L6:
    lyre(b * BEAT, {'E4': 'E3', 'A4': 'A3', 'C5': 'C4', 'B4': 'B3', 'E5': 'E4'}[foot[0][0]], 1.3, 0.42, pan=-0.25)
    b += sum(d for _, d in foot)
for bar in range(6):
    s = 28 + bar
    add(music, hum(s, 0.004), tympanon('dum', 0.66), -0.05)
    add(music, hum(s + 0.5, 0.004), tympanon('tek', 0.45), 0.05)
    add(music, hum(s + 0.75, 0.004), tympanon('tek', 0.42), 0.05)
    add(music, hum(s + 0.5, 0.004), krotala(0.22), 0.4)

# Priam's plea: solo lyre lament, no drums; one high string as Achilles reaches back
lyre_line(68, [('A3', 1.5), ('C4', 0.75), ('B3', 0.75), ('A3', 1.5), ('G3', 0.75), ('F3', 0.75), ('G3', 1.5), ('A3', 0.75), ('G3', 0.75), ('F3', 1), ('E3', 1.5)], 0.48, ring_k=1.6)
lyre(39.2, 'E5', 3.0, 0.22, pan=0.3, ring_k=1.0)

# Title: deep drum, cymbals, aulos closing line with the lyre, final strum ringing out
add(music, 40.0, tympanon('big', 0.95), 0)
add(music, 40.02, kymbala(0.32), 0.15)
strum(40.03, ['E3', 'B3', 'E4'], 0.42, ring=3.0)
L8 = [D('E4', 'F4', 'G4'), D('A4', 'G4', 'F4'), Sp('E4', 'D4'), [('E4', 4)]]
aulos(beats_to_notes(81, L8), 0.5, pan=0.12)
lyre_line(81, sum(L8, []), 0.4, pan=-0.2)
strum(44.5, ['E3', 'B3', 'E4', 'B4'], 0.36, spread=0.035, ring=3.0)

# =================================== FOLEY ===================================
add(foley, 2.2, noise_bed(2.2, 4.8, 200, 1400, 0.05, fade=1.0), 0)                  # air as the view glides in
add(foley, 6.0, noise_bed(6.0, 11.8, 60, 700, 0.10, swell_period=3.2, fade=1.0), -0.3)   # sea
add(foley, 6.0, noise_bed(6.0, 11.8, 800, 4000, 0.03, swell_period=2.7, fade=1.0), 0.3)   # surf hiss
for r in range(9):                                                                     # stones settling
    for k in range(2):
        add(foley, 12.0 + r * 0.28 + k * 0.08 + rng.uniform(0, .04), stone_knock(0.16 + r * 0.01), rng.uniform(-0.4, 0.4))
fire_t = 14.5
n = int(2.6 * SR); t = tt(n)
fire = lp(rng.normal(0, 1, n), 500) * 0.06 * np.clip(t / 0.3, 0, 1) * np.clip((2.6 - t) / 0.8, 0, 1)
for _ in range(60):
    i = rng.integers(0, n - 600)
    fire[i:i + 600] += bp(rng.normal(0, 1, 600), 2500, 7000) * np.exp(-tt(600) / 0.003) * rng.uniform(0.05, 0.15)
add(foley, fire_t, fire, 0.1)
for k in range(10):                                                                    # the march, on the beat
    s = 17.5 + k * 0.5
    if s > 22.5: break
    add(foley, hum(s, 0.006), footstep(0.11, armour=0.04), rng.uniform(-0.3, 0.3))
    add(foley, hum(s + 0.03, 0.008), footstep(0.08, armour=0.03), rng.uniform(-0.3, 0.3))
for k in range(5):                                                                     # duellists stepping in
    add(foley, 22.5 + k * 0.5, footstep(0.1, armour=0.05), -0.35)
    add(foley, 22.5 + k * 0.5 + 0.02, footstep(0.1, armour=0.05), 0.35)
add(foley, CLASH, bronze_clang(0.55), 0.05)                                            # spear on bronze shield
add(foley, CLASH + 0.18, footstep(0.4), 0.2)                                           # Hector's knee hits the ground
gal_on, gal_off = 27.6, 33.2                                                           # gallop: two horses, 2 strides per second
s = 28.0
while s < gal_off:
    for horse, (pan, d0) in enumerate(((-0.15, 0.0), (0.15, 0.028))):
        for off in (0, 0.055, 0.14, 0.195):
            tm = s + off + d0
            if gal_on < tm < gal_off:
                add(foley, hum(tm, 0.004), hoof(0.15), pan)
    s += 0.5
add(foley, gal_on, noise_bed(gal_on, gal_off + 0.4, 40, 260, 0.09, fade=0.5), 0)          # wheel rumble
add(foley, gal_on, noise_bed(gal_on, gal_off + 0.4, 300, 1500, 0.025, swell_period=0.5, fade=0.5), -0.3)   # body dragged
for k, tm in enumerate((35.0, 35.625, 36.25, 36.875)):                                 # Priam's steps and staff
    add(foley, tm, footstep(0.12), -0.3)
    if k % 2 == 0:
        add(foley, tm + 0.05, stone_knock(0.1), -0.35)
add(foley, 36.8, noise_bed(36.8, 38.0, 500, 3000, 0.02, fade=0.4), -0.3)               # robe rustle as he bows
add(foley, 40.1, noise_bed(40.1, 42.4, 150, 1200, 0.035, fade=1.0), 0)                # air as the view pulls back

# =================================== MIX ===================================
body = lyre_bus + 0.4 * np.vstack([bp(lyre_bus[c], 160, 240, 1) for c in range(2)]) \
    + 0.5 * np.vstack([bp(lyre_bus[c], 380, 470, 1) for c in range(2)])
lyre_mix = np.vstack([lp(hp(body[c], 70), 6000) for c in range(2)])
lyre_mix = lyre_mix + 0.35 * np.vstack([bp(lyre_mix[c], 2000, 5000, 1) for c in range(2)])
dry = 0.9 * lyre_mix + 0.75 * aulos_bus + music + 0.8 * foley


def impulse(seconds=1.9, t60=1.5):
    n = int(seconds * SR); t = tt(n); irs = []
    for ch in range(2):
        noise = rng.normal(0, 1, n) * 10 ** (-3 * t / t60)
        noise = lp(noise, 5000)
        early = np.zeros(n)
        for d in rng.uniform(0.008, 0.07, 9):
            early[int(d * SR)] += rng.uniform(0.3, 0.7) * rng.choice([-1, 1])
        ir = early + noise * 0.25
        ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    return irs


ir = impulse()
send = 0.9 * lyre_mix + 0.75 * aulos_bus + music + 0.4 * foley
wet = np.vstack([signal.fftconvolve(send[c], ir[c])[:N_TOTAL] for c in range(2)])
mix = dry + 0.32 * wet
mix = np.vstack([hp(mix[c], 35) for c in range(2)])

# dynamic arc (dB): hushed opening, build through march and chariot, hushed lament, the biggest hit on the title
pts = [(0, -6), (4.5, -4), (6, -3), (11.5, -2), (17, 0), (22, 0.5), (24.6, 1), (25.5, 1.5), (28, 1.5), (33.5, 2), (34.3, -3.5), (39.6, -3.5), (40.0, 3.5), (43, 2.5), (47, 1)]
tx = np.arange(N_TOTAL) / SR
arc = 10 ** (np.interp(tx, [p[0] for p in pts], [p[1] for p in pts]) / 20)
mix *= arc
fade = int(1.6 * SR)
mix[:, -fade:] *= np.linspace(1, 0, fade) ** 1.5

meter = pyln.Meter(SR)
loud = meter.integrated_loudness(mix.T)
mix *= 10 ** ((-16 - loud) / 20)
thr = 10 ** (-1.5 / 20)
env = maximum_filter1d(np.max(np.abs(mix), axis=0), size=int(0.006 * SR))
gain = np.minimum(1, thr / (env + 1e-12))
win = np.hanning(int(0.008 * SR)); win /= win.sum()
gain = np.minimum(gain, np.convolve(gain, win, mode='same'))
mix *= gain
print('loudness before', round(loud, 1), 'after', round(meter.integrated_loudness(mix.T), 1), 'peak dBFS', round(20 * np.log10(np.max(np.abs(mix))), 2),
      'nan', np.isnan(mix).any(), 'limited samples %', round(100 * np.mean(gain < 0.999), 2))
out = (np.clip(mix, -1, 1).T * 32767).astype(np.int16)
wavfile.write('/home/claude/h/iliad_soundtrack.wav', SR, out)
np.save('/home/claude/h/stems.npy', np.stack([lyre_mix.sum(0), aulos_bus.sum(0), music.sum(0), foley.sum(0)]))
