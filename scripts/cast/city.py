"""Troy behind the farewell: the great wall curving round to the west with its towers, the lower town stepping up to
the citadel, trees, a well, hearth smoke, and dusty air that glows toward the sun.

build() goes on top of set.build_set(): it takes away the old bare houses and the plain horizon and puts these in.
Looking west-south-west from the meeting place: the sun is at azimuth 194 degrees, low; the citadel at about 220.
"""
import bpy, math, random
import numpy as np
from mathutils import Matrix, Vector
import lib
import set as stage
import sky
from lib import lin, principled

EYE = Vector((3.7, 3.3, 1.0))                   # where the wide shot is taken from: things are placed by how they read
HILL = Vector((-92.0, -67.0))
WALL = [(-66, 8), (-84, 4.5), (-102, -8), (-118, -27), (-131, -51), (-139, -79), (-141, -109), (-136, -139), (-123, -165)]

TOWERS = []                                     # (foot, height) of each one built, for whoever stands watch on it


def polar(az, d):
    """A place on the ground seen from EYE at this azimuth (degrees) and distance."""
    return Vector((EYE.x + d * math.cos(math.radians(az)), EYE.y + d * math.sin(math.radians(az))))


def ground(x, y):
    r = math.hypot(x - HILL.x, y - HILL.y)
    t = max(0.0, min(1.0, 1 - (r - 17) / 56))
    return 11.0 * t * t * (3 - 2 * t)


# ---------------------------------------------------------------- building with boxes

class Bag:
    """Boxes (and other bits) of one material: each point remembers its tone, its place in its own building (for
    bricks and streaks) and its height above that building's foot (for dirt)."""

    def __init__(self, seed=1):
        self.v, self.f, self.tone, self.loc = [], [], [], []
        self.rng = random.Random(seed)

    def box(self, M, x, y, z, tone=None, wob=0.0, batter=0.0):
        b, r = len(self.v), self.rng
        t = r.random() if tone is None else tone
        for k in range(8):
            s = batter if k & 4 else 0.0
            p = Vector((x[k & 1] + (s if not k & 1 else -s), y[(k >> 1) & 1] + (s if not k & 2 else -s), z[(k >> 2) & 1]))
            if wob:
                p += Vector([r.uniform(-wob, wob) for _ in range(3)])
            self.v.append(tuple(M @ p))
            self.loc.append(tuple(p))
        self.f += [tuple(b + i for i in q) for q in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))]
        self.tone += [t] * 6

    def lathe(self, M, prof, n=14, tone=None):
        t = self.rng.random() if tone is None else tone
        b = len(self.v)
        for r, z in prof:
            for i in range(n):
                a = 2 * math.pi * i / n
                p = Vector((r * math.cos(a), r * math.sin(a), z))
                self.v.append(tuple(M @ p))
                self.loc.append(tuple(p))
        for j in range(len(prof) - 1):
            for i in range(n):
                k = (i + 1) % n
                self.f.append((b + j * n + i, b + j * n + k, b + (j + 1) * n + k, b + (j + 1) * n + i))
                self.tone.append(t)

    def finish(self, name, mat, bevel=0.0, smooth=False):
        me = bpy.data.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        a = me.attributes.new("tone", "FLOAT", "FACE")
        a.data.foreach_set("value", np.array(self.tone, np.float32))
        a = me.attributes.new("loc", "FLOAT_VECTOR", "POINT")
        a.data.foreach_set("vector", np.array(self.loc, np.float32).ravel())
        me.polygons.foreach_set("use_smooth", np.full(len(me.polygons), smooth))
        me.materials.append(mat)
        ob = lib.link(bpy.data.objects.new(name, me))
        if bevel:
            m = ob.modifiers.new("bevel", "BEVEL")
            m.width, m.segments, m.limit_method = bevel, 2, "ANGLE"
        return ob


def frame(x, y, yaw, z=None):
    return Matrix.Translation((x, y, ground(x, y) if z is None else z)) @ Matrix.Rotation(yaw, 4, "Z")


def plaster_mat():
    """Limewash over mudbrick: streaked by rain, grimy at the foot, fallen away in places to show the bricks."""
    m = bpy.data.materials.new("troy_plaster")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.93

    def new(t, **kw):
        n = N.new(t)
        for k, v in kw.items():
            n.inputs[k].default_value = v
        return n
    tone = N.new("ShaderNodeAttribute")
    tone.attribute_name = "tone"
    loc = N.new("ShaderNodeAttribute")
    loc.attribute_name = "loc"
    pos = N.new("ShaderNodeNewGeometry").outputs["Position"]
    base = stage._ramp(N, ["#b98f66", "#d8bd96", "#c69a72", "#e2cfae", "#b67f5a"])
    L.new(tone.outputs["Fac"], base.inputs[0])

    def noise(vec, scale, detail, sc=(1, 1, 1)):
        mp = N.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = sc
        n = new("ShaderNodeTexNoise", Scale=scale, Detail=detail)
        L.new(vec, mp.inputs[0])
        L.new(mp.outputs[0], n.inputs["Vector"])
        return n.outputs["Fac"]

    def ramp(v, a, b_, lo=0.0, hi=1.0):
        r = N.new("ShaderNodeMapRange")
        for i, x in enumerate((a, b_, lo, hi)):
            r.inputs[i + 1].default_value = x
        L.new(v, r.inputs[0])
        return r.outputs[0]

    def mix(fac, a, c, mode="MIX"):
        n = N.new("ShaderNodeMix")
        n.data_type, n.blend_type = "RGBA", mode
        for s, i in ((fac, 0), (a, 6), (c, 7)):
            if isinstance(s, (int, float, tuple)):
                n.inputs[i].default_value = s
            else:
                L.new(s, n.inputs[i])
        return n.outputs[2]
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(loc.outputs["Vector"], sep.inputs[0])
    streak = ramp(noise(pos, 2.2, 5, (1, 1, 0.12)), 0.42, 0.72)
    col = mix(0.45, base.outputs[0], mix(streak, (1, 1, 1, 1), (0.52, 0.43, 0.36, 1)), "MULTIPLY")
    col = mix(0.6, col, mix(ramp(noise(pos, 0.7, 6), 0.35, 0.7), (0.72, 0.66, 0.6, 1), (1, 1, 1, 1)), "MULTIPLY")
    dirt = N.new("ShaderNodeMath")
    dirt.operation = "ADD"
    L.new(ramp(sep.outputs[2], 1.1, 0.0), dirt.inputs[0])
    L.new(ramp(noise(pos, 1.4, 4), 0.3, 0.7, -0.45, 0.2), dirt.inputs[1])
    col = mix(ramp(dirt.outputs[0], 0.15, 1.0, 0, 0.6), col, (0.19, 0.125, 0.08, 1))
    # bricks: along the wall is x + y of the building's own axes
    add = N.new("ShaderNodeMath")
    L.new(sep.outputs[0], add.inputs[0])
    L.new(sep.outputs[1], add.inputs[1])
    cb = N.new("ShaderNodeCombineXYZ")
    L.new(add.outputs[0], cb.inputs[0])
    L.new(sep.outputs[2], cb.inputs[1])
    br = new("ShaderNodeTexBrick", Scale=1.0)
    br.inputs["Color1"].default_value, br.inputs["Color2"].default_value = lin("#96694a"), lin("#7d553b")
    br.inputs["Mortar"].default_value = lin("#a98a68")
    br.inputs["Mortar Size"].default_value = 0.014
    br.inputs["Brick Width"].default_value, br.inputs["Row Height"].default_value = 0.44, 0.13
    L.new(cb.outputs[0], br.inputs["Vector"])
    bare = ramp(noise(pos, 0.55, 7), 0.585, 0.605)
    col = mix(bare, col, br.outputs["Color"])
    L.new(col, b.inputs["Base Color"])
    h = N.new("ShaderNodeMath")
    h.operation = "MULTIPLY_ADD"
    h.inputs[1].default_value = -0.5
    L.new(bare, h.inputs[0])
    L.new(noise(pos, 3.0, 6), h.inputs[2])
    bp = new("ShaderNodeBump", Strength=0.6, Distance=0.05)
    L.new(h.outputs[0], bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    return m


def lamp_mat():
    """A room lit by an oil lamp somewhere low inside: uneven, reddish toward the corners."""
    m = bpy.data.materials.new("troy_lamp")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    N.remove(N["Principled BSDF"])
    n = N.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 1.7, 2
    L.new(N.new("ShaderNodeNewGeometry").outputs["Position"], n.inputs["Vector"])
    r = stage._ramp(N, [(0.10, 0.022, 0.006, 1), (0.55, 0.15, 0.03, 1), (1.7, 0.62, 0.15, 1)], [0.32, 0.5, 0.72])
    L.new(n.outputs["Fac"], r.inputs[0])
    em = N.new("ShaderNodeEmission")
    L.new(r.outputs[0], em.inputs["Color"])
    L.new(em.outputs[0], N["Material Output"].inputs["Surface"])
    return m


def house(B, M, w, d, h, r, near=False):
    """One house in the frame M: front along x at y = 0, going back to y = d. Flat roof on beams, small windows."""
    t = r.random()
    B["stone"].box(M, (-0.12, w + 0.12), (-0.12, d + 0.12), (-1.5, 0.45), 0.3, 0.02)
    B["wall"].box(M, (0, w), (0, d), (-0.5, h), t, 0.03, 0.05)
    B["wall"].box(M, (-0.18, w + 0.18), (-0.18, d + 0.18), (h, h + 0.2), t * 0.6, 0.02)
    pz = h + r.uniform(0.45, 0.85)
    if r.random() < 0.75:
        for x, y in (((-0.18, w + 0.18), (-0.18, 0.1)), ((-0.18, w + 0.18), (d - 0.1, d + 0.18)),
                     ((-0.18, 0.1), (0.1, d - 0.1)), ((w - 0.1, w + 0.18), (0.1, d - 0.1))):
            B["wall"].box(M, x, y, (h + 0.2, pz), t, 0.025)
    for side in (0, 1):                                                        # beam ends, front and back
        for k in range(int(w / 0.6)):
            x = 0.3 + k * 0.6
            y = (-0.42, 0.1) if side == 0 else (d - 0.1, d + 0.42)
            B["wood"].box(M, (x - 0.07, x + 0.07), y, (h - 0.24, h - 0.09), None, 0.01)
    for k in range(int(d / 0.6)):                                              # and out of the gable sides
        y = 0.3 + k * 0.6
        for x in ((-0.4, 0.1), (w - 0.1, w + 0.4)):
            B["wood"].box(M, x, (y - 0.07, y + 0.07), (h - 0.44, h - 0.29), None, 0.01)

    def opening(face, u, z0, z1, wide, door=False):
        """A hole with a timber lintel (and sill): face 0 front, 1 back, 2 left, 3 right."""
        inn = 0.03
        bag = B["lit"] if r.random() < (0.13 if not door else 0.08) else B["dark"]
        for b, (a0, a1), (c0, c1), e in ((bag, (u - wide / 2, u + wide / 2), (z0, z1), inn),
                                         (B["wood"], (u - wide / 2 - 0.18, u + wide / 2 + 0.18), (z1, z1 + 0.14), 0.09),
                                         (B["wood"], (u - wide / 2 - 0.09, u - wide / 2), (z0, z1), 0.07),
                                         (B["wood"], (u + wide / 2, u + wide / 2 + 0.09), (z0, z1), 0.07),
                                         (B["stone"], (u - wide / 2 - 0.15, u + wide / 2 + 0.15), (z0 - 0.12, z0), 0.12)):
            if face == 0:
                b.box(M, (a0, a1), (-e, 0.2), (c0, c1))
            elif face == 1:
                b.box(M, (a0, a1), (d - 0.2, d + e), (c0, c1))
            elif face == 2:
                b.box(M, (-e, 0.2), (a0, a1), (c0, c1))
            else:
                b.box(M, (w - 0.2, w + e), (a0, a1), (c0, c1))
    door = r.uniform(1.0, w - 1.0)
    opening(0, door, 0.0, 2.05, 1.05, True)
    for face, span in ((0, w), (1, w), (2, d), (3, d)):
        u = r.uniform(0.9, 2.0)
        while u < span - 0.8:
            if not (face == 0 and abs(u - door) < 1.2):
                z = h - r.uniform(1.15, 1.5)
                opening(face, u, z, z + r.uniform(0.45, 0.7), r.uniform(0.4, 0.6))
            u += r.uniform(1.8, 3.2)
    if r.random() < 0.45:                                                      # an upper room, set back
        x0, x1 = (0.3, w * r.uniform(0.45, 0.62)) if r.random() < 0.5 else (w * r.uniform(0.38, 0.55), w - 0.3)
        y0, uh = d * r.uniform(0.25, 0.5), r.uniform(2.2, 2.9)
        B["wall"].box(M, (x0, x1), (y0, d - 0.3), (h, h + uh), t, 0.03, 0.04)
        B["wall"].box(M, (x0 - 0.15, x1 + 0.15), (y0 - 0.15, d - 0.15), (h + uh, h + uh + 0.18), t * 0.6, 0.02)
        for k in range(int((x1 - x0) / 0.6)):
            B["wood"].box(M, (x0 + 0.25 + k * 0.6, x0 + 0.38 + k * 0.6), (y0 - 0.4, y0 + 0.1), (h + uh - 0.2, h + uh - 0.06), None, 0.01)
        for xx in (x0 + (x1 - x0) * q for q in (0.3, 0.72)):
            bag = B["lit"] if r.random() < 0.2 else B["dark"]
            bag.box(M, (xx - 0.22, xx + 0.22), (y0 - 0.03, y0 + 0.2), (h + 1.1, h + 1.7))
            B["wood"].box(M, (xx - 0.36, xx + 0.36), (y0 - 0.08, y0 + 0.2), (h + 1.7, h + 1.82))
    elif r.random() < 0.5:                                                     # a reed roof on poles
        x0, y0 = r.uniform(0.3, w * 0.35), r.uniform(0.4, d * 0.4)
        x1, y1 = min(w - 0.3, x0 + 3.2), min(d - 0.3, y0 + 2.8)
        for x in (x0, x1):
            for y in (y0, y1):
                B["wood"].box(M, (x - 0.05, x + 0.05), (y - 0.05, y + 0.05), (h, h + 2.25), None, 0.03)
        for k in range(12):
            y = y0 - 0.2 + (y1 - y0 + 0.4) * k / 11
            B["reed"].box(M, (x0 - 0.35, x1 + 0.35), (y - 0.13, y + 0.13), (h + 2.2 + r.uniform(0, 0.05), h + 2.3), None, 0.05)
    if r.random() < 0.55:                                                      # jars on the roof edge
        for k in range(r.randint(1, 4)):
            jar(B, M @ Matrix.Translation((r.uniform(0.5, w - 0.5), r.uniform(0.3, 0.9), h + 0.2)), r.uniform(0.35, 0.6))
    if r.random() < 0.35:                                                      # stairs up the side to the roof
        n = int(h / 0.24)
        for k in range(n):
            y = 0.2 + k * 0.3
            if y > d:
                break
            B["wall"].box(M, (w, w + 0.95), (y, min(y + 0.31, d)), (-0.4, (k + 1) * h / n), t, 0.01)
    if near or r.random() < 0.3:                                               # an awning over the door
        for x in (door - 1.1, door + 1.1):
            B["wood"].box(M, (x - 0.05, x + 0.05), (-1.75, -1.65), (0, 2.2), None, 0.02)
        for k in range(9):
            y = -1.85 + k * 0.23
            z = 2.2 + k * 0.045
            B["reed"].box(M, (door - 1.35, door + 1.35), (y - 0.1, y + 0.12), (z, z + 0.07), None, 0.03)
    if near or r.random() < 0.4:
        for k in range(r.randint(2, 4)):
            jar(B, M @ Matrix.Translation((min(w - 0.4, door + 1.3 + k * 0.62), -0.5 - r.uniform(0, 0.25), 0)), r.uniform(0.6, 1.15))


def jar(B, M, s):
    prof = [(0.12, 0), (0.17, 0.03), (0.30, 0.35), (0.36, 0.62), (0.33, 0.82), (0.2, 0.97), (0.155, 1.02), (0.2, 1.09), (0.17, 1.10), (0.12, 1.0)]
    B["clay"].lathe(M, [(a * s, b * s) for a, b in prof])


# ---------------------------------------------------------------- the wall, the citadel

def along(pts, step):
    """Points every `step` metres along a smooth line through pts, with headings."""
    p = np.array(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, 40, endpoint=False):
            a, b, c, d = p[i - 1:i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))])
    q = np.arange(0, s[-1], step)
    return np.stack([np.interp(q, s, out[:, 0]), np.interp(q, s, out[:, 1])], 1)


def city_wall(B, r):
    P = along(WALL, 7.0)
    top, th = stage.WALL_H, 4.0
    for i, (p, q) in enumerate(zip(P, P[1:])):
        v = q - p
        ln, yaw = float(np.hypot(*v)), math.atan2(v[1], v[0])                  # going west then south: the town is on the left
        M = frame(p[0], p[1], yaw, min(ground(*p), ground(*q)))
        off = 0.12 * (i % 2)                                                   # the saw-tooth joints of Troy's wall
        z = -1.0
        while z < stage.SOCLE - 0.05:
            hh = min(r.uniform(0.6, 0.9), stage.SOCLE - z)
            u = -0.05
            while u < ln:
                l = min(r.uniform(1.0, 2.2), ln + 0.05 - u)
                if ln - u - l < 0.4:
                    l = ln + 0.05 - u
                lean = 0.05 * (stage.SOCLE - z)                                # it leans in as it rises
                B["block"].box(M, (u + 0.02, u + l - 0.02), (1.2, th / 2 + lean + off + r.uniform(0, 0.05)), (z + 0.015, z + hh - 0.015))
                u += l
            z += hh
        B["mud"].box(M, (-0.2, ln + 0.2), (-th / 2, th / 2 - 0.15), (0, top), 0.4, 0.04)
        B["wall"].box(M, (-0.2, ln + 0.2), (-th / 2, th / 2 + 0.02), (stage.SOCLE + 0.2, top), 0.35 + 0.1 * r.random(), 0.04)
        for k in range(int(ln / 0.9)):
            B["wood"].box(M, (k * 0.9, k * 0.9 + 0.18), (th / 2 - 0.2, th / 2 + 0.3), (top - 0.5, top - 0.3), None, 0.01)
        for k in range(3):                                                     # battlements along the outer edge
            x = ln * (k + 0.2) / 3
            B["wall"].box(M, (x, x + 1.35), (-th / 2, -th / 2 + 0.6), (top, top + 1.75 - 0.2 * r.random()), 0.4, 0.04)
        B["wall"].box(M, (-0.2, ln + 0.2), (-th / 2, -th / 2 + 0.6), (top, top + 0.8), 0.4, 0.03)
        if i in (1, 6, 12, 18, 24):                                            # (the sun goes down between the second and third)
            tower(B, M @ Matrix.Translation((ln / 2, 0, 0)), r)
    return P


def tower(B, M, r):
    s, h = 4.3, 14.0 + r.uniform(-0.6, 1.0)
    TOWERS.append((M.translation.copy(), h))
    z = -1.0
    while z < h - 0.05:
        hh = min(r.uniform(0.65, 0.95), h - z)
        for face in range(4):
            R = M @ Matrix.Rotation(face * math.pi / 2, 4, "Z")
            u = -s
            while u < s:
                l = min(r.uniform(1.1, 2.3), s - u)
                if s - u - l < 0.4:
                    l = s - u
                lean = 0.035 * (h - z)
                B["block"].box(R, (u + 0.015, u + l - 0.015), (s - 0.6, s + lean + r.uniform(-0.01, 0.04)), (z + 0.012, z + hh - 0.012))
                u += l
        z += hh
    B["mud"].box(M, (-s + 0.2, s - 0.2), (-s + 0.2, s - 0.2), (0, h), 0.4)
    B["block"].box(M, (-s - 0.25, s + 0.25), (-s - 0.25, s + 0.25), (h, h + 0.35), 0.5)
    for face in range(4):
        R = M @ Matrix.Rotation(face * math.pi / 2, 4, "Z")
        for k in range(4):
            x = -s + (2 * s) * (k + 0.12) / 4
            B["wall"].box(R, (x, x + 1.45), (s - 0.45, s + 0.15), (h + 0.35, h + 1.9), 0.45, 0.03)
        for x in (-1.6, 1.6):
            bag = B["lit"] if r.random() < 0.3 else B["dark"]
            bag.box(R, (x - 0.28, x + 0.28), (s - 0.3, s + 0.1), (h - 2.6, h - 1.4))


def citadel(B, r):
    """Priam's house and Athena's temple on the hill: terraces, red columns that widen upward, stepped flat roofs."""
    toward = math.atan2(EYE.y - HILL.y, EYE.x - HILL.x)
    M = frame(HILL.x, HILL.y, toward + math.pi / 2, 11.0)                      # its front, y = 0, faces the meeting place

    def block(x, y, z, tone=0.5):
        B["wall"].box(M, x, y, z, tone, 0.03, 0.06)
        B["wall"].box(M, (x[0] - 0.4, x[1] + 0.4), (y[0] - 0.4, y[1] + 0.4), (z[1], z[1] + 0.45), 0.9, 0.02)
        for k in range(int((x[1] - x[0]) / 0.9)):
            B["wood"].box(M, (x[0] + 0.3 + k * 0.9, x[0] + 0.55 + k * 0.9), (y[0] - 0.75, y[0]), (z[1] - 0.4, z[1] - 0.12))

    def columns(x0, x1, n, y, z, h):
        for k in range(n):
            x = x0 + (x1 - x0) * k / (n - 1)
            B["red"].lathe(M @ Matrix.Translation((x, y, z)), [(0.4, 0), (0.4, 0.15), (0.29, 0.16), (0.38, h - 0.5), (0.55, h - 0.35), (0.55, h - 0.12), (0.45, h)], 16, 0.5)
        B["wall"].box(M, (x0 - 0.8, x1 + 0.8), (y - 0.6, y + 0.6), (z + h, z + h + 0.7), 0.9)
    z = 2.6
    course = -2.0                                                              # the terrace, in big stones
    while course < z:
        u = -19.0
        while u < 19:
            l = min(r.uniform(1.2, 2.6), 19 - u)
            B["block"].box(M, (u + 0.02, u + l - 0.02), (-3.0 - r.uniform(0, 0.05), 0), (course + 0.015, course + 0.75))
            u += l
        course += 0.77
    B["mud"].box(M, (-18.9, 18.9), (-2.9, 22), (-2, z - 0.02), 0.5)
    block((-9, 9), (3.0, 15), (z, z + 6.2))
    block((-5.5, 5.5), (6, 14), (z + 6.6, z + 9.8), 0.7)
    block((-17.5, -9.6), (2, 12), (z, z + 4.2), 0.2)
    block((9.6, 17.5), (1, 12), (z, z + 4.8), 0.3)
    columns(-7.6, 7.6, 7, 0.4, z, 5.4)
    B["wall"].box(M, (-8.6, 8.6), (-0.3, 3.2), (z + 6.1, z + 6.5), 0.9)
    columns(-3.6, 3.6, 4, 5.2, z + 6.6, 2.5)
    for x in (-5.4, -2.7, 0, 2.7, 5.4):
        (B["lit"] if x in (0, 2.7) else B["dark"]).box(M, (x - 0.65, x + 0.65), (2.9, 3.2), (z, z + 3.1))
    for x in (-15.8, -13.4, -11, 11, 13.5, 16):
        y = 2.0 if x < 0 else 1.0
        (B["lit"] if r.random() < 0.4 else B["dark"]).box(M, (x - 0.4, x + 0.4), (y - 0.04, y + 0.2), (z + 1.6, z + 2.9))


# ---------------------------------------------------------------- trees

def leaf_mat():
    m = bpy.data.materials.new("troy_leaf")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.55
    at = N.new("ShaderNodeAttribute")
    at.attribute_name = "tone"
    c = stage._ramp(N, ["#2c3a1e", "#4c5a30", "#6f7850"])
    L.new(at.outputs["Fac"], c.inputs[0])
    L.new(c.outputs[0], b.inputs["Base Color"])
    tr = N.new("ShaderNodeBsdfTranslucent")                                    # low sun through the leaves
    tr.inputs["Color"].default_value = lin("#8a8a34")
    mx = N.new("ShaderNodeMixShader")
    mx.inputs[0].default_value = 0.4
    L.new(b.outputs[0], mx.inputs[1])
    L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N["Material Output"].inputs["Surface"])
    return m


def leaves(name, at, size, mat, rng, up=None):
    """A mesh of small leaf blades at the points `at`."""
    n = len(at)
    d = rng.normal(size=(n, 3)) if up is None else rng.normal(size=(n, 3)) * 0.45 + np.array((0, 0, 1.0))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    s = np.cross(d, rng.normal(size=(n, 3)))
    s /= np.linalg.norm(s, axis=1, keepdims=True)
    ln = size * rng.uniform(0.7, 1.3, (n, 1))
    V = np.stack([at, at + d * ln * 0.5 + s * ln * 0.16, at + d * ln, at + d * ln * 0.5 - s * ln * 0.16], 1).reshape(-1, 3)
    me = bpy.data.meshes.new(name)
    me.vertices.add(4 * n)
    me.vertices.foreach_set("co", V.astype(np.float32).ravel())
    me.loops.add(4 * n)
    me.loops.foreach_set("vertex_index", np.arange(4 * n, dtype=np.int32))
    me.polygons.add(n)
    me.polygons.foreach_set("loop_start", np.arange(0, 4 * n, 4, dtype=np.int32))
    me.update(calc_edges=True)
    me.attributes.new("tone", "FLOAT", "FACE").data.foreach_set("value", rng.random(n).astype(np.float32))
    me.materials.append(mat)
    return me


def olive(seed, mat, bark):
    """An old olive: a leaning, split trunk and a loose silvery crown. About 4.5 m."""
    rnd, rng = random.Random(seed), np.random.default_rng(seed)
    tips, parts = [], []

    def branch(p, d, ln, r, depth):
        mid = p + d * ln * 0.5 + Vector([rnd.uniform(-0.16, 0.16) * ln for _ in range(3)])
        q = p + d * ln
        parts.append(lib.tube(f"ol{len(parts)}", [tuple(p), tuple(mid), tuple(q)], [r, r * 0.82, r * 0.62], bark, res=5))
        if depth <= 1:
            tips.extend([mid, q])
        if depth == 0:
            return
        for k in range(3):
            nd = (d * 0.55 + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.1, 0.65)))).normalized()
            branch(q, nd, ln * rnd.uniform(0.62, 0.92), r * 0.58, depth - 1)
    for k in range(2):
        branch(Vector((0.15 * k, 0.1 * k, -0.15)), Vector((-0.45 + 0.9 * k, 0.15, 1)).normalized(), 1.35, 0.24 - 0.05 * k, 3)
    wood = lib.join(parts, f"olive_wood{seed}")
    # foliage in separate sprays with sky between them, not one ball
    T = np.array(tips)
    keep = T[rng.random(len(T)) < 0.62]
    keep = np.concatenate([keep + rng.normal(size=keep.shape) * 0.14 for _ in range(3)])
    pick = rng.integers(0, len(keep), 34000)
    at = keep[pick] + rng.normal(size=(34000, 3)) * np.array((0.15, 0.15, 0.09)) * rng.uniform(0.6, 1.5, (len(keep), 1))[pick]
    return wood, leaves(f"olive{seed}", at, 0.085, mat, rng)


def cypress(seed, mat):
    rng = np.random.default_rng(seed)
    n = 22000
    z = rng.beta(1.25, 1.5, n)
    prof = np.interp(z, [0, 0.06, 0.25, 0.6, 0.85, 1], [0.05, 0.55, 0.85, 0.62, 0.3, 0.0])
    a = rng.uniform(0, 2 * math.pi, n)
    rad = prof * (0.75 + 0.35 * rng.random(n)) * (1 + 0.16 * np.sin(a * 5 + z * 23 + seed) + 0.1 * np.sin(a * 3 - z * 41))
    at = np.stack([rad * np.cos(a), rad * np.sin(a), 0.3 + z * 9.0], 1)
    return leaves(f"cypress{seed}", at, 0.42, mat, rng, up=True)


# ---------------------------------------------------------------- smoke, air

def smoke(name, at, w, h, color, strength, dens, seed):
    """A column of hearth smoke on a card facing the meeting place; it climbs and curls as the frames go by."""
    m = stage.smoke_mat().copy()
    m.name = name
    N = m.node_tree.nodes
    em = next(n for n in N if n.type == "EMISSION")
    for l in list(em.inputs["Color"].links):
        m.node_tree.links.remove(l)
    em.inputs["Color"].default_value, em.inputs["Strength"].default_value = (*color, 1), strength
    for n in N:
        if n.type == "MATH" and n.operation == "MULTIPLY" and abs(n.inputs[1].default_value - 0.9) < 1e-4 and not n.inputs[1].links:
            n.inputs[1].default_value = dens
    mp = next(n for n in N if n.type == "MAPPING")
    mp.inputs["Location"].default_value = (seed * 3.1, 0, seed)
    mp.inputs["Scale"].default_value = (1.0, 1.5, 1.0)                         # puffs, not hanging folds
    c = mp.inputs["Location"].driver_add("default_value", 1).driver
    c.expression = f"-frame*{0.9 / 24 / h * 1.6:.6f}"
    c = mp.inputs["Location"].driver_add("default_value", 2).driver
    c.expression = f"{seed}+frame*0.0016"
    d = (EYE.xy - at.xy).normalized()
    s = Vector((-d.y, d.x, 0)) * w / 2
    z = Vector((0, 0, h))
    me = bpy.data.meshes.new(name)
    me.from_pydata([at - s, at + s, at + s + z, at - s + z], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l.uv = c
    me.materials.append(m)
    ob = lib.link(bpy.data.objects.new(name, me))
    ob.visible_shadow = False
    return ob


def air(materials, sun, depth=165.0):
    """Dust between the camera and far things: everything fades into the colour the sky has in that direction."""
    for m in materials:
        if not m or not m.use_nodes or m.name in ("air",) or "smoke" in m.name:
            continue
        nt = m.node_tree
        N, L = nt.nodes, nt.links
        out = next((n for n in N if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None)
        if not out or not out.inputs["Surface"].links:
            continue
        src = out.inputs["Surface"].links[0].from_socket

        def math_(op, a, b=0.0):
            n = N.new("ShaderNodeMath")
            n.operation = op
            for i, v in enumerate((a, b)):
                if isinstance(v, (int, float)):
                    n.inputs[i].default_value = v
                else:
                    L.new(v, n.inputs[i])
            return n.outputs[0]
        dot = N.new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        dot.inputs[1].default_value = -Vector(sun)
        L.new(N.new("ShaderNodeNewGeometry").outputs["Incoming"], dot.inputs[0])
        ang = math_("DIVIDE", math_("ARCCOSINE", math_("MINIMUM", dot.outputs["Value"], 0.99999)), math.pi)
        rp = N.new("ShaderNodeValToRGB")
        stops = (0, 4, 10, 18, 32, 60, 110, 180)
        for i, a in enumerate(stops):
            el = rp.color_ramp.elements[0] if i == 0 else rp.color_ramp.elements[-1] if i == len(stops) - 1 else rp.color_ramp.elements.new(a / 180)
            el.position = a / 180
            el.color = (*(sky.horizon(a) * 0.86), 1)
        L.new(ang, rp.inputs[0])
        d = math_("MAXIMUM", math_("SUBTRACT", N.new("ShaderNodeCameraData").outputs["View Distance"], 7.0), 0.0)
        fac = math_("SUBTRACT", 1.0, math_("EXPONENT", math_("DIVIDE", d, -depth)))
        # thicker toward the light, as dust is
        fac = math_("MULTIPLY", fac, math_("ADD", 0.86, math_("MULTIPLY", 0.3, math_("EXPONENT", math_("MULTIPLY", ang, -9.0)))))
        fac = math_("MULTIPLY", math_("MINIMUM", fac, 0.96), N.new("ShaderNodeLightPath").outputs["Is Camera Ray"])
        em = N.new("ShaderNodeEmission")
        L.new(rp.outputs[0], em.inputs["Color"])
        mx = N.new("ShaderNodeMixShader")
        L.new(fac, mx.inputs[0])
        L.new(src, mx.inputs[1])
        L.new(em.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], out.inputs["Surface"])


def earthen(m):
    """The flagstones lie round the gate only; farther out they give way to trodden earth."""
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    pos = N.new("ShaderNodeNewGeometry").outputs["Position"]

    def noise(scale, detail):
        n = N.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, detail
        L.new(pos, n.inputs["Vector"])
        return n.outputs["Fac"]
    dist = N.new("ShaderNodeVectorMath")
    dist.operation = "DISTANCE"
    dist.inputs[1].default_value = (0, 1.5, 0)
    L.new(pos, dist.inputs[0])
    a = N.new("ShaderNodeMath")
    a.operation = "MULTIPLY_ADD"
    a.inputs[1].default_value = 14.0
    L.new(noise(0.35, 6), a.inputs[0])
    L.new(dist.outputs["Value"], a.inputs[2])
    mr = N.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 17.5, 21.0
    L.new(a.outputs[0], mr.inputs[0])
    e = stage._ramp(N, ["#6d4f35", "#96714c", "#b08a5e"], [0.3, 0.52, 0.75])
    L.new(noise(0.8, 9), e.inputs[0])
    mx = N.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    src = b.inputs["Base Color"].links[0].from_socket
    L.new(mr.outputs[0], mx.inputs[0])
    L.new(src, mx.inputs[6])
    L.new(e.outputs[0], mx.inputs[7])
    L.new(mx.outputs[2], b.inputs["Base Color"])
    bp = next(n for n in N if n.type == "BUMP")
    hs = bp.inputs["Height"].links[0].from_socket
    hm = N.new("ShaderNodeMix")
    L.new(mr.outputs[0], hm.inputs[0])
    L.new(hs, hm.inputs[2])
    L.new(noise(2.2, 8), hm.inputs[3])
    # worn stones: soft joints with sand in them, and a grain that this low light picks out
    ma = N.new("ShaderNodeMath")
    ma.operation = "MULTIPLY_ADD"
    ma.inputs[1].default_value = 0.5
    L.new(noise(14.0, 9), ma.inputs[0])
    L.new(hm.outputs[0], ma.inputs[2])
    L.new(ma.outputs[0], bp.inputs["Height"])
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.5, 0.016
    for n in N:
        if n.type == "MAP_RANGE" and abs(n.inputs["From Max"].default_value - 0.04) < 1e-5:
            n.inputs["From Min"].default_value, n.inputs["From Max"].default_value = 0.0, 0.06
            n.interpolation_type = "SMOOTHSTEP"


# ---------------------------------------------------------------- everything

def trim(name, keep):
    """Cut an old set piece back: drop its faces whose middle is not kept."""
    import bmesh
    ob = bpy.data.objects.get(name)
    if not ob:
        return
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not keep(f.calc_center_median())], context="FACES")
    bm.to_mesh(ob.data)
    bm.free()


def build(sun):
    r = random.Random(23)
    O = bpy.data.objects
    for n in ("houses", "house_beams", "openings"):
        if n in O:
            O.remove(O[n])
    # the straight wall now ends where the curve begins, and the old terrace stays by its street
    for n in ("far_L", "upper_L"):
        for v in O[n].data.vertices:
            v.co.x = max(v.co.x, WALL[0][0] - 2)
    for o in [o for o in O if o.name.startswith("merlon") and o.data.vertices[0].co.x < WALL[0][0] - 2]:
        O.remove(o)
    trim("terrace", lambda c: c.x > -30)
    for v in O["terrace_core"].data.vertices:
        v.co.x = max(v.co.x, -30)

    # what stands far off casts no shadow, or this low sun would never reach the square; what is near throws long ones
    kinds = ("wall", "stone", "block", "mud", "wood", "dark", "lit", "reed", "clay", "red")
    B, near_B = ({k: Bag(i + s) for i, k in enumerate(kinds)} for s in (5, 50))
    P = city_wall(B, r)
    citadel(B, r)
    # the street up from the gate, both sides, as before
    spots = []
    for s in (-1, 1):
        y = -12.0
        while y > -44:
            w, d, h = r.uniform(5, 7.5), r.uniform(6.5, 9), r.uniform(3.2, 5.0)
            xf = s * r.uniform(3.4, 4.4)
            M = frame(xf, y - w, math.pi / 2) if s > 0 else frame(xf, y, -math.pi / 2)
            # front along the street: local x runs up it, local y away from it
            if s > 0:
                M = Matrix.Translation((xf, y, 0)) @ Matrix(((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
            else:
                M = Matrix.Translation((xf, y - w, 0)) @ Matrix(((0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
            house(B, M, w, d, h, r)
            spots.append((Vector((xf + s * d / 2, y - w / 2)), 6.5))
            y -= w + r.uniform(0.0, 1.0)
    # the lower town, thrown over the ground between the square and the wall and kept apart by its lanes
    for tries in range(6000):
        az, d = r.uniform(180, 236), 22 + 135 * math.sqrt(r.random())
        near = np.interp(az, [180, 187, 191, 199, 206, 212, 218, 236], [30, 34, 62, 66, 48, 38, 25, 22])
        p = polar(az, d)
        if d < near or p.x > -9 or (p - HILL).length < 27 or p.y > 1:
            continue
        if np.min(np.hypot(*(P - np.array(p)).T)) < 9.5 or any((p - q).length < k + 4.6 for q, k in spots):
            continue
        w, dp = r.uniform(5, 8), r.uniform(5, 7.5)
        h = r.uniform(2.9, 4.9) * (0.8 if 190 < az < 199 else 1)
        yaw = math.radians(az - 90) + r.choice((0, 0, 0, math.pi / 2, -math.pi / 2)) + r.uniform(-0.25, 0.25)
        spots.append((p, 0.5 * math.hypot(w, dp) * 0.92))
        M = frame(p.x, p.y, yaw) @ Matrix.Translation((-w / 2, -dp / 2, 0))
        house(near_B if d < 40 and not 189 < az < 200 else B, M, w, dp, h, r, near=d < 34)
    print("TOWN", len(spots), "houses")
    far_B, B = B, near_B

    # the well in the square
    W = polar(214.5, 18.5)
    M = frame(W.x, W.y, math.radians(213.5 - 90) + 0.35)
    for c in range(4):
        for k in range(11):
            R = M @ Matrix.Rotation((k + 0.5 * (c % 2)) * 2 * math.pi / 11, 4, "Z")
            B["block"].box(R, (-0.29, 0.29), (0.72, 1.06 + r.uniform(0, 0.04)), (c * 0.24, c * 0.24 + 0.225), None, 0.012)
    for x in (-1.0, 1.0):
        B["wood"].box(M, (x - 0.07, x + 0.07), (-0.07, 0.07), (0, 2.3), None, 0.02)
    B["wood"].box(M, (-1.35, 1.35), (-0.08, 0.08), (2.2, 2.36), None, 0.02)
    B["wood"].box(M, (-0.02, 0.02), (-0.02, 0.02), (0.9, 2.2), 0.9)
    jar(B, M @ Matrix.Translation((1.5, 0.5, 0)), 0.75)
    jar(B, M @ Matrix.Translation((1.95, -0.05, 0)), 0.55)
    # a low yard wall and jars under the olive on the right
    Q = polar(186, 21)
    M = frame(Q.x, Q.y, math.radians(186 - 90))
    for c in range(3):
        u = -4.5
        while u < 5:
            l = r.uniform(0.5, 1.1)
            B["block"].box(M, (u + 0.01, u + l - 0.01), (-0.25, 0.25), (c * 0.28, c * 0.28 + 0.27), None, 0.02)
            u += l
    for k in range(4):
        jar(B, M @ Matrix.Translation((-2.9 + k * 0.72, -0.75 - 0.1 * (k % 2), 0)), 0.65 + 0.35 * r.random())

    glow = lamp_mat()
    mats = dict(wall=plaster_mat(), stone=stage.tone_mat("stair_stone"), block=stage.tone_mat("block_stone"), mud=stage.mud_mat(),
                wood=principled("beam", "#4a3423", rough=0.85), dark=principled("doorway", "#15100d", rough=1.0), lit=glow,
                reed=principled("troy_reed", "#a08355", rough=0.95), clay=principled("troy_clay", "#9c5a38", rough=0.75),
                red=principled("troy_column", "#7c2f22", rough=0.6))
    for bags, tag in ((far_B, "far_"), (near_B, "near_")):
        for k, b in bags.items():
            if b.f:
                o = b.finish("troy_" + tag + k, mats[k], bevel={"wall": 0.05, "block": 0.035, "stone": 0.03}.get(k, 0.0),
                             smooth=k in ("clay", "red"))
                o.visible_shadow = tag == "near_"

    # the hill
    n = 120
    X, Y = np.meshgrid(np.linspace(-175, 10, n), np.linspace(-185, 5, n))
    V = [(x, y, ground(x, y) - 0.03) for x, y in zip(X.ravel(), Y.ravel())]
    F = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)]
    me = bpy.data.meshes.new("troy_hill")
    me.from_pydata(V, [], F)
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    earthen(bpy.data.materials["paving"])
    me.materials.append(bpy.data.materials["paving"])
    lib.link(bpy.data.objects.new("troy_hill", me))

    leaf = leaf_mat()
    bark = principled("troy_bark", "#5a4c3e", rough=0.9)
    ol = [olive(s, leaf, bark) for s in (3, 8)]
    for w, _ in ol:
        w.hide_render = True
    for i, (az, d, k) in enumerate(((186.5, 24, 1.05), (182.5, 33, 1.15), (217.0, 29, 0.95), (209, 52, 1.2), (201, 74, 1.3), (190, 66, 1.2),
                                    (224, 60, 1.2), (214, 72, 1.2), (196, 88, 1.3), (184, 60, 1.2), (206, 90, 1.3))):
        w, me = ol[i % 2]
        p = polar(az, d)
        M = frame(p.x, p.y, i * 2.1) @ Matrix.Scale(k, 4)
        for data in (w.data, me):
            o = lib.link(bpy.data.objects.new(f"troy_olive{i}", data))
            o.matrix_world = M
            o.visible_shadow = d < 34
    cy = [cypress(s, leaf) for s in (1, 2, 3)]
    rows = [(188.4, 78, 1.0), (189.3, 81, 1.15), (203.5, 82, 1.05), (204.4, 85, 0.9), (211.5, 92, 1.0), (212.2, 95, 1.15), (213.0, 97, 0.95),
            (227.8, 98, 1.1), (228.8, 100, 1.0), (183.4, 90, 1.1), (199.8, 112, 1.1), (216.0, 88, 0.8)]
    for i, (az, d, k) in enumerate(rows):
        p = polar(az, d)
        o = lib.link(bpy.data.objects.new(f"troy_cypress{i}", cy[i % 3]))
        o.matrix_world = frame(p.x, p.y, i * 1.7) @ Matrix.Scale(k, 4)
        o.visible_shadow = False

    # loose stones, thicker toward the edge of the square, each with its long shadow
    S = Bag(77)
    for k in range(900):
        az, d = r.uniform(180, 232), 5.5 + 26 * r.random() ** 0.7
        p, s = polar(az, d), r.uniform(0.012, 0.05) * (1 + (d > 12))
        if (p - Vector((-0.2, 1.5))).length < 1.6:
            continue
        S.box(Matrix.Translation((p.x, p.y, s * 0.3)) @ Matrix.Rotation(r.uniform(0, 6), 4, "Z"), (-s, s), (-s * 0.7, s * 0.7), (-s * 0.6, s * 0.5), None, s * 0.35)
    o = S.finish("troy_pebbles", stage.tone_mat("stair_stone"))
    o.modifiers.new("round", "SUBSURF").render_levels = 1

    # hearths being lit for the evening, and beyond the wall the smoke of the burning plain
    for i, (az, d, w, h) in enumerate(((207.5, 70, 6, 13), (217, 82, 7, 15), (201.5, 96, 7, 15), (188, 72, 6, 13))):
        p = polar(az, d)
        c = sky.horizon(abs(az - 194)) * 1.15 + 0.03
        smoke(f"hearth_smoke{i}", Vector((p.x, p.y, ground(p.x, p.y) + 4)), w, h, tuple(c), 1.0, 0.34, i + 1.0)
    for i, (az, d, w, h) in enumerate(((186.5, 420, 80, 84), (184.5, 560, 80, 95))):
        p = polar(az, d)
        c = sky.horizon(abs(az - 194) + 12) * 0.42
        smoke(f"war_smoke{i}", Vector((p.x, p.y, -5)), w, h, tuple(c), 1.0, 0.6, i + 7.0)

    air({s.material for o in bpy.data.objects for s in o.material_slots}, sun)


def bloom(scene):
    """The sun and the lamps spill a little light over what is next to them, as in any real lens."""
    ng = bpy.data.node_groups.new("finish", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N, L = ng.nodes, ng.links
    rl, gl, out = N.new("CompositorNodeRLayers"), N.new("CompositorNodeGlare"), N.new("NodeGroupOutput")
    gl.inputs["Type"].default_value = "Bloom"
    for k, v in (("Threshold", 1.6), ("Strength", 0.55), ("Size", 0.7), ("Saturation", 1.0), ("Maximum", 12.0)):
        if k in gl.inputs:
            gl.inputs[k].default_value = v
    L.new(rl.outputs["Image"], gl.inputs["Image"])
    L.new(gl.outputs["Image"], out.inputs[0])
    scene.compositing_node_group = ng
