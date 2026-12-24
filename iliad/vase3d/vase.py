# The 3D vase: picture(cam, folder) lights one unrolled frame of a scene (unroll.mjs) on a clay amphora. film.py makes the films.
# The renderer is vase.c, the shape comes from profile.py; build.sh makes both ready. The camera of a scene [scale, u, y] becomes a real lens before a turntable.
import ctypes, json, math, os
import cv2, numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
MADE = os.environ.get("VASE3D", os.path.join(HERE, "..", "..", "renders", "iliad", "vase3d"))      # clay.so and the ornament, made by build.sh
R, HANDLE = 880.0, 1382.3                                             # the vase's radius; the u of its first handle (the other is half round)
cv2.setNumThreads(1)
L = ctypes.CDLL(os.path.join(MADE, "clay.so"))
f4 = ctypes.c_float
P = lambda a: a.ctypes.data_as(ctypes.c_void_p)


def handles():
    pts = np.array([(215, 850), (300, 912), (372, 962), (470, 985), (575, 955), (655, 862), (705, 720), (722, 560), (708, 400), (672, 262), (610, 150)], float)      # radius, height
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; n = 170; t = np.linspace(0, d[-1], n)
    cs = CubicSpline(d, pts); p = cs(t); tn = cs(t, 1); tn /= np.linalg.norm(tn, axis=1)[:, None]
    m = 40; V = []; I = []
    for h in range(2):
        a = HANDLE / R + h * math.pi; er = np.array([math.sin(a), 0, math.cos(a)]); up = np.array([0, 1, 0]); sd = np.cross(up, er); base = len(V)
        for i in range(n):
            s = i / (n - 1); w = 60 + 34 * max(0, 1 - s / .2) ** 2 + 70 * max(0, (s - .70) / .30) ** 2.2; th = 40 + 20 * max(0, 1 - s / .10) ** 2 + 26 * max(0, (s - .72) / .28) ** 2
            c = er * p[i, 0] + up * p[i, 1]; N = er * tn[i, 1] - up * tn[i, 0]
            for j in range(m):
                q = 2 * math.pi * j / m; cq, sq = math.cos(q), math.sin(q); e = 2 / 2.6
                x = math.copysign(abs(cq) ** e, cq) * th; y = math.copysign(abs(sq) ** e, sq) * w
                nx = math.copysign(abs(cq) ** (2 - e), cq) / th; ny = math.copysign(abs(sq) ** (2 - e), sq) / w
                nn = N * nx + sd * ny; nn /= np.linalg.norm(nn); V.append([*(c + N * x + sd * y), *nn, s])
        for i in range(n - 1):
            for j in range(m):
                a0 = base + i * m + j; a1 = base + i * m + (j + 1) % m; I += [[a0, a1, a0 + m], [a1, a1 + m, a0 + m]]
    return np.array(V, np.float32), np.array(I, np.int32)


def surface(n=2048):                                                  # the clay: streaks of the wheel, blotches of the fire, hairline cracks, grain
    rng = np.random.default_rng(5); fy = np.fft.fftfreq(n)[:, None] * n; fx = np.fft.fftfreq(n)[None, :] * n
    def field(ax, ay, p, lo=1):
        k = np.sqrt((fx * ax) ** 2 + (fy * ay) ** 2); H = 1 / np.maximum(k, lo) ** p; H[0, 0] = 0
        z = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * H).real; return z / z.std()
    norm = lambda z, s=.2: np.clip(.5 + z * s, 0, 1)
    streak = norm(.75 * field(6, 1, 1.05, 8) + .45 * field(1.6, 1.6, .9, 30) + .25 * field(1, 14, 1.2, 6), .17)
    blot = norm(field(1, 1.6, 1.9, 3), .2); fine = norm(.8 * field(1, 1, .5, 60) + .5 * field(5, 1, .9, 20), .16)
    pt = rng.uniform(0, n, (420, 2)); al = np.vstack([pt + [i * n, j * n] for i in (-1, 0, 1) for j in (-1, 0, 1)])
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); wx = field(1, 1, 1.6, 6) * 7; wy = field(1, 1, 1.6, 6) * 7
    d, _ = cKDTree(al).query(np.c_[(xx + wx).ravel(), (yy + wy).ravel()], k=2, workers=2); e = (d[:, 1] - d[:, 0]).reshape(n, n)
    crack = np.clip(1 - e / 1.7, 0, 1) * np.clip(field(1, 1, 1.8, 3) * .8 - .15, 0, 1); pits = (field(1, 1, .2, 200) > 3.3) * 1.0; pits = cv2.GaussianBlur(pits, (0, 0), 1.1) * 2.2
    return np.ascontiguousarray((np.dstack([streak, blot, np.clip(crack * .8 + pits, 0, 1), fine]) * 255).astype(np.uint8))


# The four slips of each place as the scenes paint them (CAST.GROUNDS), and what they are in real clay (linear light): clay, red, white.
hexed = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255
light = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
PLACES = {"camp": 0, "troy": 1, "olympus": 2}
SLIPS = [(("17110E", "9A3324", "F1E6D2", "E3A73A"), (.72, .288, .062), (.205, .024, .016), (.80, .72, .57)),
         (("17110E", "7D2638", "FFFAF0", "E4D0A2"), (.70, .53, .285), (.150, .018, .032), (.86, .81, .70)),
         (("17110E", "A8412A", "FFFFFF", "EFE7D3"), (.80, .72, .55), (.260, .036, .020), (.90, .87, .82))]
METALS = {"gld": ("EBC27A", 0), "slv": ("DDE2E6", 1), "brz": ("C27843", 4)}      # the metal of the gods: its class in a drawing (gld, gld-line), how it is painted there, and its channel in the leaf


def palettes():
    for i, (paint, clay, red, white) in enumerate(SLIPS):
        c = np.array([hexed(h) for h in paint]); solve = np.linalg.inv(np.vstack([c.T, np.ones(4)]))       # colour -> how much of each slip
        L.set_palette(i, P(np.concatenate([solve.ravel(), light(c).ravel(), clay, red, white, c.ravel()]).astype(np.float32)))


L.set_static.argtypes = L.set_detail.argtypes = [ctypes.c_void_p] + [ctypes.c_int] * 2
L.set_dyn.argtypes = [ctypes.c_void_p] + [ctypes.c_int] * 3
L.set_blank.argtypes = [f4, f4]
L.set_front.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int, f4, f4]
_shape = np.load(os.path.join(MADE, "profile.npy")); L.set_profile(P(_shape), len(_shape))
_hv, _hi = handles(); L.set_handles(P(_hv), len(_hv), P(_hi), len(_hi))
_ornament = np.ascontiguousarray(np.vstack([np.hstack([cv2.imread(os.path.join(MADE, "ornament", f"s{j}{i}.png")) for i in range(4)]) for j in range(2)]))
_clay = surface(); L.set_static(P(_ornament), _ornament.shape[1], _ornament.shape[0]); L.set_detail(P(_clay), 2048, 2048); palettes()

lens = lambda s: float(np.interp(s, [1.3, 2.0, 3.6], [2400, 2900, 4200]))
tilt = lambda s: float(np.interp(s, [.4, 1.3, 1.8, 3.0], [4, 3, 1.6, .6]))


def emboss(leaf, k):
    """The metal is beaten from behind: whatever lies between two lines (a leaf, a scale) bulges. Channels 2 and 3: which way the metal faces there, to the right and down,
    -1.5 to 1.5 as 0 to 255. k: pixels for one unit of the drawing"""
    m = cv2.add(cv2.extractChannel(leaf, 0), cv2.extractChannel(leaf, 1)); m = cv2.add(m, cv2.extractChannel(leaf, 4)) if leaf.shape[2] > 4 else m; leaf[:, :, 2:4] = 128; x, y, w, h = cv2.boundingRect(cv2.compare(m, 8, cv2.CMP_GT))
    if not w: return
    g = int(12 * k); box = np.s_[max(0, y - g):y + h - 1 + g, max(0, x - g):x + w - 1 + g]; d = cv2.distanceTransform((m[box] > 127).astype(np.uint8), cv2.DIST_L2, 5) / k
    def bulge(R, steep, soft):                                         # as steep as this at the edge, level from R units inwards
        h = .5 * R * steep * (1 - (1 - np.minimum(d, R) / R) ** 2); f = max(1, int(soft * k / 3)); s = soft * k / f      # (a wide blur is made on a smaller picture)
        small = cv2.resize(h, (max(1, h.shape[1] // f), max(1, h.shape[0] // f)), interpolation=cv2.INTER_AREA) if f > 1 else h
        small = cv2.GaussianBlur(small, (0, 0), s); return cv2.resize(small, h.shape[::-1], interpolation=cv2.INTER_CUBIC) if f > 1 else small
    h = bulge(3.4, .75, .6) + bulge(7., .55, 1.6) + bulge(26., .42, 4.5)      # (leaves, scales, the belly of a jug; the wider, the softer, so that no ridge is left where two slopes meet)
    for i, (x, y) in enumerate(((1, 0), (0, 1))): leaf[:, :, 2 + i][box] = np.clip(128 - cv2.Sobel(h, cv2.CV_32F, x, y, ksize=3, scale=.125) * k / 1.5 * 127, 0, 255)


def load(folder, c):                                                  # (Chrome leaves the alpha out of a picture that covers everything)
    f = os.path.join(folder, c["file"]); over = cv2.imread(os.path.join(folder, f"o_{c['id']}.png"), -1) if c["over"] else None
    if over is not None and over.shape[2] == 3: over = cv2.cvtColor(over, cv2.COLOR_BGR2BGRA)
    if any(c.get(m) for m in METALS):                                 # where there is gold, silver or bronze, 0 to 255: how far the picture goes towards the blue of the second one
        def seen(p): p = p.astype(np.float32); return p[:, :, :3] * p[:, :, 3:] / 255 if p.shape[2] == 4 else p
        flat = cv2.imread(f, -1); high, wide, deep = flat.shape; c["leaf"] = np.zeros((high, wide, 5 if c.get("brz") else 4), np.uint8)
        for m, (paint, i) in METALS.items():
            if not c.get(m): continue
            blue = cv2.imread(os.path.join(folder, f"{m}_{c['id']}.png"), -1); way = (np.array([0x20, 0x40, 0xFF], np.float32) - 255 * hexed(paint).astype(np.float32))[::-1]; box = np.s_[:, :]
            if blue.shape == flat.shape: x, y, w, h = cv2.boundingRect(cv2.absdiff(blue, flat).reshape(high, -1)); box = np.s_[y:y + h, x // deep:(x + w - 1) // deep + 1]      # (only the part where the two differ)
            if not flat[box].size: continue                           # (nothing differs: the metal is behind something)
            far = seen(blue[box]) - seen(flat[box]); much = far @ way / (way @ way); c["leaf"][:, :, i][box] = np.clip(much * 255 + .5, 0, 255)
            odd = ((much < -.1) | (np.abs(far - much[..., None] * way).max(2) > 70)).astype(np.uint8); odd = int(cv2.erode(odd, np.ones((3, 3), np.uint8)).sum())      # (nothing but the metal may differ: else Chrome left something out of one of the two. A line of one pixel may, it is rounded up or down)
            if odd > 40: print(f"WARNING: at {float(c['id']):.3f} s {odd} pixels differ that are not {m}", flush=True)
        emboss(c["leaf"], c["k"])
    if not c["open"] or c["sea"] is not None: return cv2.imread(f), over
    d = cv2.imread(f, -1)
    if d.shape[2] == 4: d[:, :, :3] = (d[:, :, :3] * d[:, :, 3:].astype(np.uint16) + 127) // 255      # (the renderer mixes colours that already carry their alpha)
    return d, over


def picture(c, d, W=1920, blur=0.0, n=0, pin=None):
    """c: a camera of cams.json; d: its unrolled picture; blur: how far the vase turns while the shutter is open; n: the frame's number (grain);
    pin: [scale, across, down, how far a long lens has taken over, its tilt] on top of the scene's own camera, where a picture has to lie exactly on another"""
    H = W * 9 // 16; k = H / 1080; L.set_dyn(P(d), d.shape[1], d.shape[0], d.shape[2] if d.ndim == 3 else 1); leaf = c.get("leaf")
    L.set_gild(P(leaf) if leaf is not None else None, *((*leaf.shape[1::-1], leaf.shape[2]) if leaf is not None else (0, 0, 0)))
    q = pin or (1, 0, 0, 0, 0); sea = c["sea"] is not None; s = c["s"] * q[0]; u = c["u"] + q[1]; y = c["y"] + q[2]
    far = q[3]; FL = 1 / ((1 - far) / lens(s) + far / 30000); pitch = math.radians(tilt(s) * (1 - far) + q[4] * far); dist = FL / s + R; t = c["t"]; shift = c.get("shift", 0)
    zones = [(max(a, -1e9), min(b, 1e9), name == "night", PLACES.get(name, 0)) for a, b, name in c["places"]]
    z = np.array(zones or [(0, 0, 0, 0)], np.float32); L.set_zones(P(z), len(zones))
    f = np.array(c["front"], np.float32).T.copy() if c.get("front") else None; a = b = np.zeros(2, np.float32)
    if f is not None: a, b = np.ascontiguousarray(f[0]), np.ascontiguousarray(f[1])
    L.set_front(P(a), P(b), 0 if f is None else len(a), -1400, 5)
    L.set_blank(*c.get("blank", (0, 0)))
    at = c["rot"] + c["u"]; seen = lambda lo, hi: min(1, max(0, (min(hi, at + 700) - max(lo, at - 700)) / 1400)); dark = max([seen(lo, hi) for lo, hi, night, _ in zones if night] or [0])      # how much of what we see is night: a dimmer lamp, and a flame's flicker
    if f is not None: dark = seen(-1e9, float(np.median(a)))
    flick = dark * (.07 + .03 * math.sin(t * 23) + .022 * math.sin(t * 37 + 1) + .018 * math.sin(t * 11)); sheen = float(np.interp(s, [.4, 1.2, 2.4], [1., .55, .3]))
    w = np.array([(c["rot"] + u + shift) / R, c["rot"] + u, blur, c.get("half", 1), c["v0"], c["v1"], .505, 1 - .35 * dark, 1 + .06 * dark, flick, .3, c.get("off", 0) - q[1], sheen, shift, sea, *c.get("lamp", (0, 0, 0, 0, 1))], np.float32); o = np.empty((H, W, 3), np.uint8)
    L.frame(P(o), W, H, f4(-y - R * math.tan(pitch)), f4(dist), f4(pitch), f4(FL * k), f4(0), f4(0), P(w), n)
    q = cv2.resize(o, (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(cv2.subtract(q, (222, 222, 222, 0)), (0, 0), 9 * k)
    return cv2.add(o, cv2.resize(q, (W, H)))[:, :, ::-1]


_grade = {}
def finish(im, c, over=None, after=None):                             # what lies on the screen: the lamp and the dark, a title, the glow of a fire, the picture that follows
    H, W = im.shape[:2]; im = im.astype(np.float32)
    if c["grade"] > .002:                                             # (.grade of base.css: the dusk, multiplied)
        if W not in _grade:
            y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot((x / W - .5) / .70, (y / H - .62) / .78); stops = [0, .55, 1]
            _grade[W] = np.dstack([np.interp(r, stops, [int(h[i:i + 2], 16) / 255 for h in ("CFC4C8", "A99AA6", "3E3036")]) for i in (4, 2, 0)]).astype(np.float32)
        im *= 1 - c["grade"] * (1 - _grade[W])
    if over is not None:
        v = cv2.resize(over, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) if over.shape[1] != W else over.astype(np.float32); a = v[:, :, 3:] / 255 * c.get("veil", 1)
        im = 255 - (255 - im) * (1 - v[:, :, :3] * a / 255) if c["over"] == "screen" else im * (1 - a) + v[:, :, :3] * a
    if after is not None and c["sea"]: im = im * (1 - c["sea"]) + cv2.resize(after, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[:, :, :3] * c["sea"]
    return np.clip(im + .5, 0, 255).astype(np.uint8)
