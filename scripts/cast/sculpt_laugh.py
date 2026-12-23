"""An open laugh for the sculpted heads. Their mouths are a groove between closed lips: opened with shape keys, the skin
stretches across the gap. Here the head is sculpted open instead, from the character's own closed one: every point is
carried back to where it sits on the calm face (jaw swung shut on its hinge, corners and cheeks let down), the calm
head is read there, and a real mouth is cut between the lips. Teeth, gums and tongue are pieces of their own.

    import sculpt_andromache, sculpt_laugh
    sculpt_laugh.open_up(1.0)           # from here on S.head and S.paint make the laughing face
    skin = S.bust(...); sculpt_laugh.teeth()

Centimetres from the point between the eyes, like the rest of the kit; the head functions get x >= 0.
"""
import bpy, math
import numpy as np
import sculpt as S
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

HINGE = (0.8, -2.2)                     # y, z of the jaw's joint, in front of the ear
JAW = math.radians(8.0)                 # how far it swings in a full laugh
CORNER = (0.95, 0.75, 1.45)             # how far the corners of the mouth go: out, back, up
BOW = 1.9                               # over what width the lower lip falls away from the corner: a D, not a box
LIFT = 0.36                             # the upper lip, up over the teeth
CHEEK = (0.15, -0.5, 0.4)
FOLD = 0.13                            # depth of the fold from the nose round the corner of the mouth
TEETH_Y = -8.12                         # the front of the upper teeth
HOW = 0.0                               # the laugh the kit is set to, 0 to 1

_calm = {}


def _mouth():
    """The line between the closed lips of the calm face: x growing outward to the corner."""
    c = _calm["lip_curves"](S.NEUTRAL)[2]
    return c[np.argsort(c[:, 0])]


def swing(P, k):
    """Points of the lower jaw (n, 3), swung open by k of the full angle."""
    a = JAW * k
    y, z = P[:, 1] - HINGE[0], P[:, 2] - HINGE[1]
    return np.stack([P[:, 0], HINGE[0] + y * math.cos(a) - z * math.sin(a), HINGE[1] + y * math.sin(a) + z * math.cos(a)], 1)


def carry(P, low, k):
    """Where points of the calm face go in a laugh of strength k. low: 1 for those under the line of the lips."""
    m = _mouth()
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    cx, cy, cz = m[-1]
    D = np.zeros_like(P)
    # the jaw: everything under a line from the corner of the mouth to the joint, softly in the cheek, but split
    # clean between the lips
    line = cz + (y - cy) * (HINGE[1] - cz) / (HINGE[0] - cy)
    soft = sstep(1.5, -2.0, z - line)
    split = sstep(cx + 0.1, cx - BOW, x)
    w = soft * (1 - split) + low * split
    D += w[:, None] * (swing(P, k) - P)
    # the corners, out and up into the cheeks
    # (spread wide: pulled more steeply than one to one, the skin folds over itself)
    g = np.exp(-((y - cy) / 3.0) ** 2 - ((z - cz) / np.where(z > cz, 2.1, 2.4)) ** 2) * sstep(-0.9, -3.4, z)
    a, b = np.exp(-((x - cx) / 1.8) ** 2), np.exp(-((x + cx) / 1.8) ** 2)            # (this side's pull and the other's)
    D += k * np.stack([(a - b) * g * CORNER[0], (a + b) * g * CORNER[1], (a + b) * g * CORNER[2]], 1)
    # the upper lip is drawn up and back against the teeth
    u = (1 - low) * split * sstep(-4.7, -6.4, z)
    D[:, 2] += k * LIFT * u
    D[:, 1] += k * 0.22 * u
    # the cheeks bunch up under the eyes
    g = np.exp(-((x - 3.5) / 1.8) ** 2 - ((y + 5.6) / 2.6) ** 2 - ((z + 3.6) / 1.7) ** 2) * sstep(-0.8, -2.2, z)
    D += k * g[:, None] * np.array(CHEEK)
    return P + D


def lips_open(k):
    """The edges of the open mouth: x, height of the upper edge, height of the lower."""
    m = _mouth()
    t = np.linspace(0, 1, 60)
    s = np.linspace(0, 1, len(m))
    line = np.stack([np.interp(t, s, m[:, i]) for i in range(3)], 1)
    up, lo = carry(line, np.zeros(60), k), carry(line, np.ones(60), k)
    x = np.linspace(0, max(up[-1, 0], lo[-1, 0]), 60)
    return x, np.interp(x, up[:, 0], up[:, 2]), np.interp(x, lo[:, 0], lo[:, 2])


def calm(Q, k):
    """The points of the calm face that a laugh carries to Q."""
    x, zu, zl = lips_open(k)
    low = (Q[:, 2] < np.interp(Q[:, 0], x, (zu + zl) / 2)).astype(np.float32)
    P = Q.copy()
    for _ in range(7):
        P = P + 0.9 * (Q - carry(P, low, k))
    return P


def where_calm(P):
    """calm() for points on both sides of the face, at the laugh the kit is set to."""
    Q = np.asarray(P, float).copy()
    sg = np.where(Q[:, 0] < 0, -1, 1)
    Q[:, 0] = np.abs(Q[:, 0])
    C = calm(Q, HOW)
    C[:, 0] *= sg
    C[hollow(Q, HOW) < 0.12, 1] = 9.0                   # inside the mouth: nowhere on it, so that no hair grows there
    return C


def before_mouth(P):
    """Which points hang in front of the open mouth (a few hairs may still reach over the edge of the lip)."""
    x, zu, zl = lips_open(HOW)
    a = np.abs(P[:, 0])
    return (P[:, 1] < -5) & (a < x[-1] - 0.35) & (P[:, 2] < np.interp(a, x, zu) - 0.12) & (P[:, 2] > np.interp(a, x, zl))


def hollow(Q, k):
    """The mouth: the slot between the lips and the room behind it (negative inside)."""
    x, zu, zl = lips_open(k)
    u, l = np.interp(Q[:, 0], x, zu), np.interp(Q[:, 0], x, zl)
    slot = np.maximum(np.maximum(Q[:, 2] - u, l - Q[:, 2]) * 0.8, Q[:, 0] - x[-1] + 0.1)
    slot = np.maximum(slot, Q[:, 1] + 5.0)
    gap = zu[0] - zl[0]
    room = ellipsoid(Q, (0, -5.0, (zu[0] + zl[0]) / 2 - 0.05), (2.75, 2.85, 0.5 * gap + 0.5))
    return np.minimum(slot, room)


def head(Q, E):
    k = E.get("laugh", HOW)
    if k < 1e-3:
        return _calm["head"](Q, E)
    m = _mouth()[-1]
    c = carry(np.array([m]), np.zeros(1), k)[0]                                      # the corner now
    # the fold from the nose round the corner of the mouth, and the one the cheek makes under the eye
    # (the skin is moved in, not cut: the calm face has its own faint line there, and a cut broke through into a pit)
    flat = Q * np.array((1, 0, 1), np.float32)
    fold = chain(flat, curve([(1.85, 0, -4.5), (2.85, 0, -5.1), (c[0] + 0.6, 0, c[2] + 0.1), (c[0] + 0.55, 0, c[2] - 1.2)], 9), [0.01] * 9)
    C = Q.copy()
    C[:, 1] -= k * FOLD * np.exp(-(fold / 0.45) ** 2) * sstep(1.7, 2.6, Q[:, 0]) * sstep(-4.0, -5.5, Q[:, 1])
    d = _calm["head"](calm(C, k).astype(np.float32), E)
    bag = np.abs(Q[:, 2] - (-1.35 - 0.06 * (Q[:, 0] - S.EX) ** 2))
    d = d + k * 0.05 * np.exp(-(bag / 0.16) ** 2) * sstep(1.7, 2.3, Q[:, 0]) * sstep(5.3, 4.6, Q[:, 0]) * (Q[:, 1] < -4)
    t = Q[:, 0] - 5.1                                                                # laughter lines
    for s in (-0.5, 0.0, 0.45):
        d = d + k * 0.03 * np.exp(-((Q[:, 2] + 0.15 - s - s * t) / 0.1) ** 2) * sstep(0.0, 0.3, t) * sstep(1.3, 0.6, t) * (Q[:, 1] < -2)
    return cut(d, hollow(Q, k), 0.16)


def paint(P, E):
    k = E.get("laugh", HOW)
    if k < 1e-3:
        return _calm["paint"](P, E)
    Q = P.astype(np.float32).copy()
    sg = np.where(Q[:, 0] < 0, -1, 1)
    Q[:, 0] = np.abs(Q[:, 0])
    C = calm(Q, k)
    C[:, 0] *= sg
    C[:, 2] = np.where((C[:, 1] < -5) & (np.abs(C[:, 2] + 7.05) < 0.02), C[:, 2] + 0.03, C[:, 2])
    col = _calm["paint"](C, E)
    # behind the lips: wet, dark red, darker toward the throat
    h = hollow(Q, k)
    lipy = np.interp(Q[:, 0], *(lambda m: (m[:, 0], m[:, 1]))(_mouth()))
    inn = sstep(0.12, 0.02, h) * sstep(0.45, 1.0, Q[:, 1] - lipy) * (Q[:, 1] < -1)
    deep = sstep(-8.0, -5.5, Q[:, 1])
    tone = S.srgb("#7c2f2b") * (1 - deep[:, None]) + S.srgb("#2c0a0a") * deep[:, None]
    col[:, :3] = col[:, :3] * (1 - inn[:, None]) + tone * inn[:, None]
    # and the dark line the closed lips were painted with is red lip now
    edge = sstep(0.2, 0.05, h) * (1 - inn) * (Q[:, 1] < -5.5)
    col[:, :3] = col[:, :3] * (1 - edge[:, None]) + S.srgb("#93453d") * edge[:, None]
    col[:, 3] = np.maximum(col[:, 3], np.maximum(0.7 * inn, 0.45 * edge))
    return col


# ---------------------------------------------------------------- teeth, gums, tongue

def arch(x, front, half, deep):
    """y of a dental arch at |x|."""
    return front + deep * (1 - np.sqrt(np.clip(1 - (x / half) ** 2, 0, 1)))


def row(widths, front, half, deep):
    """Centres and directions of the teeth of one side, each beside the last along the arch."""
    xs = np.linspace(0, half * 0.985, 400)
    ys = arch(xs, front, half, deep)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
    out, at = [], 0.0
    for w in widths:
        m = at + w / 2
        x, y = np.interp(m, s, xs), np.interp(m, s, ys)
        x2, y2 = np.interp(m + 0.05, s, xs), np.interp(m + 0.05, s, ys)
        n = np.hypot(x2 - x, y2 - y)
        out.append((x, y, (x2 - x) / n, (y2 - y) / n, w))
        at += w
    return out


def tooth_field(P, teeth, edge, up):
    """up: +1 for teeth that hang from above their edge, -1 for those standing below it."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    d = np.full(len(P), 9.0, np.float32)
    for i, (cx, cy, tx, ty, w) in enumerate(teeth):
        short = (0.0, 0.07, -0.02, 0.08, 0.12, 0.16, 0.2)[min(i, 6)]                 # the edge is not one straight line
        u = (x - cx) * tx + (y - cy) * ty
        v = (x - cx) * -ty + (y - cy) * tx                                           # into the mouth
        h = (z - edge) * up - short                                                  # from the biting edge to the root
        thick = 0.2 + 0.12 * sstep(0.0, 0.8, h) + (0.22 if i > 2 else 0.0)
        wide = 0.5 * w * (0.965 - 0.16 * sstep(0.25, 1.1, h)) - (0.07 * sstep(0.18, 0.0, h) if i != 2 else 0.2 * sstep(0.4, 0.0, h))
        q = np.stack([np.abs(u) - wide, np.abs(v - thick - 0.05 * (1 - h)) - thick, np.abs(h - 0.6) - 0.6], 1) + 0.09
        d = np.minimum(d, np.sqrt((np.maximum(q, 0) ** 2).sum(1)) + np.minimum(q.max(1), 0) - 0.09)
    return d


def _wet(name, color, rough, sss, tint):
    m = bpy.data.materials.new(S.PRE + name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*S.srgb(color), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.4
    b.inputs["Subsurface Weight"].default_value, b.inputs["Subsurface Scale"].default_value = sss, 0.003
    b.inputs["Subsurface Radius"].default_value = tint
    return m


def teeth(k=None, tone="#b3a182"):
    """Both rows with their gums, and the tongue, placed for a laugh of strength k. Returns the objects."""
    k = HOW if k is None else k
    enamel = _wet("enamel", tone, 0.22, 0.25, (1.0, 0.8, 0.6))
    gum = _wet("gum", "#8d3f3b", 0.3, 0.3, (1.0, 0.3, 0.2))
    tongue = _wet("tongue", "#93443f", 0.38, 0.3, (1.0, 0.3, 0.2))
    out = []

    def make(name, f, lo, hi, h, mat, jaw):
        P, F = S.nets(f, lo, hi, h)
        if jaw:
            P = swing(P, k).astype(np.float32)
        out.append(S.mesh(S.PRE + name, P, F, mat))
    f0 = TEETH_Y
    up = row((0.86, 0.67, 0.78, 0.70, 0.68, 1.0), f0, 2.95, 4.7)
    lo = row((0.54, 0.60, 0.69, 0.70, 0.72, 1.1), f0 + 0.32, 2.7, 4.5)
    ue, le = -7.38, -7.22
    make("teeth_up", lambda p: tooth_field(p, up, ue, 1), (-3.4, -8.6, -7.7), (3.4, -3.0, -5.6), 0.05, enamel, False)
    make("teeth_low", lambda p: tooth_field(p, lo, le, -1), (-3.2, -8.3, -9.0), (3.2, -3.0, -6.9), 0.05, enamel, True)

    def gums(teeth_, z, side):
        pts = [(0, teeth_[0][1] + 0.34, z)] + [(a, b + 0.3 * c, z) for a, b, c, _, _ in teeth_]

        def f(P):
            Q = P.copy()
            Q[:, 0] = np.abs(Q[:, 0])
            scal = 0.05 * np.cos(2 * np.pi * Q[:, 0] / 0.75)
            Q[:, 2] += side * scal
            return chain(Q, pts, [0.44] * len(pts))
        return f
    make("gum_up", gums(up, ue + 1.32, 1), (-3.6, -8.8, -7.0), (3.6, -3.0, -5.0), 0.09, gum, False)
    make("gum_low", gums(lo, le - 1.3, -1), (-3.6, -8.6, -9.4), (3.6, -3.0, -7.6), 0.09, gum, True)

    def lick(P):
        d = ellipsoid(P, (0, -5.2, -8.1), (1.75, 2.35, 0.62))
        return d + 0.09 * np.exp(-(P[:, 0] / 0.2) ** 2) * (P[:, 2] > -8.1)
    make("tongue", lick, (-2.2, -8.0, -9.2), (2.2, -2.4, -7.2), 0.09, tongue, True)
    return out


def open_up(k=1.0):
    """Set the kit to the laughing face of the character it is set up for."""
    global HOW, JAW, CORNER, LIFT, FOLD
    for n in ("head", "paint", "lip_curves"):
        _calm.setdefault(n, getattr(S, n))
    HOW = k
    if S.PRE == "hecx_":                                # a narrower mouth under a moustache: he has to open it further
        import sculpt_hector as SH
        JAW, CORNER, LIFT, FOLD = math.radians(10.5), (1.3, 0.8, 1.35), 0.22, 0.05
        SH.STACHE, SH.SWEEP = 0.95, 2.0
    # crescent eyes: the cheeks push the lower lids up. This is the face the brows, lashes and keys start from
    S.NEUTRAL = dict(S.NEUTRAL, up=1 - 0.34 * k, lo=1 - 1.3 * k, brow_up=0.2 * k, tear=0)
    S.KEYS = {"close": dict(close=1.0), "lower": dict(up=0.4), "brow_in": dict(brow_in=1.0), "brow_up": dict(brow_up=1.0)}
    S.CALM, S.CLEAR = where_calm, before_mouth
    S.head, S.paint = head, paint
    S.LIPS = _calm.setdefault("LIPS", S.LIPS) * (1 - 0.2 * k)                          # stretched lips are thinner
    S.MOUTH_FINE = (3.5, -10.6)
