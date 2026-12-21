"""Expressive faces.

rig_face() replaces the curve brows and mouth that build_head draws with meshes carrying shape keys, and
adds jaw and cheek keys to the head (and lower lip). add_jaw_keys() gives other parts that ride on the
lower face (beards) the same jaw motion. Every key is a 0..1 blend; expressions mix them:

    mouth: smile, frown, wide, narrow, jaw        head: jaw, cheek        brows: brow_up, brow_sad, brow_angry

All geometry is built at rest, before the parts are bone-attached, in the head's rest coordinates.
"""
import bpy, bmesh, math
from mathutils import Vector, Matrix
from lib import principled, smooth, clamp, surface_caster, mesh_from_bm, lin

JAW_DEG = 17.0
MOUTH_LIFT = 0.0022


# ---------------------------------------------------------------- shared fields (rest head coordinates)

def _hinge(F, c):
    return Vector((c.x, c.y + 0.12 * F.R, c.z - 0.18 * F.R))


def jaw_weight(F, c, p):
    """How much of the jaw's rotation a rest point follows: 1 under the mouth, fading past the corners,
    toward the back of the jaw and above the mouth line."""
    R = F.R
    lx = abs(p.x - c.x) / (F.mouth_w * R)
    line = c.z + F.mouth_z * R + 0.012 * R + 0.12 * R * max(0.0, lx - 1.0)
    soft = 0.03 * R + 0.3 * R * max(0.0, lx - 0.85)
    below = smooth((line - p.z) / soft)
    front = smooth((c.y + 0.3 * R - p.y) / (0.55 * R))
    return below * front


def jaw_move(F, c, p, w):
    h = _hinge(F, c)
    rot = Matrix.Rotation(math.radians(JAW_DEG * w), 3, "X")
    return h + rot @ (p - h)


def cheek_move(F, c, p):
    R = F.R
    out = Vector()
    for sx in (-1, 1):
        q = Vector((c.x + sx * 0.5 * F.width * R, c.y - 0.78 * R, c.z - 0.22 * R))
        g = math.exp(-(p - q).length_squared / (0.3 * R) ** 2)
        n = (p - c).normalized()
        out += (Vector((0, 0, 0.055 * R)) + n * 0.03 * R) * g
    return p + out


def _add_keys(ob, keys):
    """keys: {name: [Vector per vertex]} in the object's local (= rest) coordinates."""
    if not ob.data.shape_keys:
        ob.shape_key_add(name="Basis", from_mix=False)
    for name, co in keys.items():
        kb = ob.shape_key_add(name=name, from_mix=False)
        for i, v in enumerate(co):
            kb.data[i].co = v
        kb.slider_min, kb.slider_max = 0.0, 1.0


def add_jaw_keys(obs, F, center, cheek=False):
    """Give meshes on the lower face (beard, lower lip) the jaw key, and the cheek key if asked."""
    c = Vector(center)
    for ob in obs:
        if ob.type != "MESH":
            continue
        mw = ob.matrix_world
        mwi = mw.inverted()
        rest = [mw @ v.co for v in ob.data.vertices]
        keys = {"jaw": [mwi @ jaw_move(F, c, p, jaw_weight(F, c, p)) for p in rest]}
        if cheek:
            keys["cheek"] = [mwi @ cheek_move(F, c, p) for p in rest]
        _add_keys(ob, keys)


# ---------------------------------------------------------------- mouth

def mouth_mat(prefix, lip_dark="#5a2224"):
    """Inside of the mouth by the vertical position across the opening (UV v): upper teeth, a dark
    throat and the tongue at the bottom; the rim darker so a closed mouth reads as a line."""
    name = prefix + "mouthin"
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.45
    uv = N.new("ShaderNodeUVMap")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(uv.outputs["UV"], sep.inputs[0])
    r = N.new("ShaderNodeValToRGB")
    cr = r.color_ramp
    cr.interpolation = "EASE"
    stops = [(0.0, lip_dark), (0.07, "#efe6da"), (0.24, "#e2d6c8"), (0.3, "#2a0d0e"), (0.62, "#3a1214"),
             (0.8, "#9e4a48"), (0.94, "#b65a55"), (1.0, lip_dark)]
    cr.elements[0].position, cr.elements[0].color = stops[0][0], lin(stops[0][1])
    cr.elements[1].position, cr.elements[1].color = stops[-1][0], lin(stops[-1][1])
    for p, col in stops[1:-1]:
        cr.elements.new(p).color = lin(col)
    L.new(sep.outputs[1], r.inputs[0])
    L.new(r.outputs[0], b.inputs["Base Color"])
    return m


def _mouth_xz(F, c, s, t, smile=0.0, frown=0.0, wide=0.0, narrow=0.0):
    R = F.R
    w = F.mouth_w * R * (1 + 0.14 * smile + 0.32 * wide - 0.38 * narrow - 0.04 * frown)
    corner = (0.03 + 0.11 * smile - 0.2 * frown) * R
    centre = (-0.025 + 0.04 * frown - 0.01 * smile) * R
    thick = 0.042 * R * (1 + 0.6 * narrow)
    k = max(0.0, 1 - s * s)
    up = c.z + F.mouth_z * R + corner * s * s + centre * k + 0.5 * thick * k ** 0.5
    lo = up - thick * k ** 0.5
    return c.x + s * w, up + (lo - up) * t


def build_mouth(prefix, F, c, hit, S=24, T=7):
    ss = [-1 + 2 * i / (S - 1) for i in range(S)]
    ts = [j / (T - 1) for j in range(T)]

    def grid(**kw):
        return [Vector(hit(*_mouth_xz(F, c, s, t, **kw), MOUTH_LIFT)) for t in ts for s in ss]
    base = grid()
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in base]
    uvl = bm.loops.layers.uv.new("UVMap")
    for j in range(T - 1):
        for i in range(S - 1):
            f = bm.faces.new((vs[j * S + i], vs[j * S + i + 1], vs[(j + 1) * S + i + 1], vs[(j + 1) * S + i]))
            for loop, (ii, jj) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                loop[uvl].uv = ((ii / (S - 1)), jj / (T - 1))
    ob = mesh_from_bm(prefix + "mouth", bm, mouth_mat(prefix), subsurf=1)
    keys = {k: grid(**{k: 1.0}) for k in ("smile", "frown", "wide", "narrow")}
    # the jaw opens the lower rows into a lens: the lower lip follows the jaw, the corners stay closed
    jaw = []
    for j, t in enumerate(ts):
        for i, s in enumerate(ss):
            p = base[j * S + i]
            w = t * max(0.0, 1 - s * s) ** 0.6
            jaw.append(jaw_move(F, c, p, w) + (p - c).normalized() * 0.004 * F.R * w)
    keys["jaw"] = jaw
    _add_keys(ob, keys)
    return ob


# ---------------------------------------------------------------- brows

def _brow_ctrl(F, c, sx, brow_up=0.0, brow_sad=0.0, brow_angry=0.0):
    R = F.R
    er = F.eye * R
    ex = c.x + sx * F.eye_x * F.width * R
    bz = c.z + F.eye_z * R + er * 1.65
    inner = (ex - sx * er * (0.95 - 0.25 * brow_angry - 0.1 * brow_sad),
             bz - er * 0.12 + er * (0.45 * brow_up + 0.85 * brow_sad - 0.4 * brow_angry))
    mid = (ex, bz + er * 0.12 + er * (0.45 * brow_up + 0.3 * brow_sad - 0.05 * brow_angry))
    outer = (ex + sx * er * 1.05, bz - er * 0.02 + er * (0.35 * brow_up - 0.3 * brow_sad + 0.15 * brow_angry))
    return inner, mid, outer


def _lagrange(a, b, cc, u):
    return (a * (2 * (u - 0.5) * (u - 1)) + b * (-4 * u * (u - 1)) + cc * (2 * u * (u - 0.5)))


def _brow_points(F, c, sx, hit, n, **kw):
    er = F.eye * F.R
    i, m, o = (Vector(p) for p in _brow_ctrl(F, c, sx, **kw))
    out = []
    for k in range(n):
        x, z = _lagrange(i, m, o, k / (n - 1))
        out.append(Vector(hit(x, z, er * 0.3)))
    return out


def _ribbon(pts, radii, c, ring=8, flat=0.55):
    """Ring vertices of a flattened tube along pts (no caps here; faces added by the caller)."""
    co = []
    n = len(pts)
    for k, p in enumerate(pts):
        tng = (pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized()
        nrm = (p - c).normalized()
        b = tng.cross(nrm).normalized()
        n2 = b.cross(tng).normalized()
        for a in range(ring):
            ang = 2 * math.pi * a / ring
            co.append(p + radii[k] * (math.cos(ang) * n2 * flat + math.sin(ang) * b))
    return co


def build_brow(prefix, s, sx, F, c, hit, mat, n=12, ring=8):
    w = F.brow_w * F.R
    radii = [w * _lagrange(0.8, 1.0, 0.45, k / (n - 1)) for k in range(n)]

    def verts(**kw):
        return _ribbon(_brow_points(F, c, sx, hit, n, **kw), radii, c, ring)
    base = verts()
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in base]
    for k in range(n - 1):
        for a in range(ring):
            a2 = (a + 1) % ring
            bm.faces.new((vs[k * ring + a], vs[k * ring + a2], vs[(k + 1) * ring + a2], vs[(k + 1) * ring + a]))
    bm.faces.new([vs[a] for a in reversed(range(ring))])
    bm.faces.new([vs[(n - 1) * ring + a] for a in range(ring)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_from_bm(prefix + "brow" + s, bm, mat, subsurf=1)
    _add_keys(ob, {k: verts(**{k: 1.0}) for k in ("brow_up", "brow_sad", "brow_angry")})
    return ob


# ---------------------------------------------------------------- the whole face

def rig_face(prefix, F, parts, center):
    """Swap in the shape-keyed brows and mouth and key the head; call right after build_head."""
    c = Vector(center)
    hit = surface_caster(parts["head"])
    brow_m = principled(prefix + "browmat", F.brow_col, rough=0.6)
    for sx, s in ((1, "L"), (-1, "R")):
        old = parts["brow" + s]
        bpy.data.objects.remove(old)
        parts["brow" + s] = build_brow(prefix, s, sx, F, c, hit, brow_m)
    bpy.data.objects.remove(parts["mouth"])
    parts["mouth"] = build_mouth(prefix, F, c, hit)
    head = parts["head"]
    rest = [v.co.copy() for v in head.data.vertices]
    _add_keys(head, {"jaw": [jaw_move(F, c, p, jaw_weight(F, c, p)) for p in rest],
                     "cheek": [cheek_move(F, c, p) for p in rest]})
    if "lowerlip" in parts:
        add_jaw_keys([parts["lowerlip"]], F, c)
    return parts


# named expressions: shape key values, and lids as (upper, lower, tilt): 0 open .. 1 closed, tilt in
# degrees with negative drooping the outer corners (sad)
EXPR = {
    "neutral": dict(),
    "smile": dict(smile=1.0, cheek=0.8, lids=(0.0, 0.45, 0)),
    "beam": dict(smile=1.0, jaw=0.25, wide=0.15, cheek=1.0, brow_up=0.2, lids=(0.05, 0.6, 0)),
    "laugh": dict(smile=1.0, jaw=0.7, wide=0.35, cheek=1.0, brow_up=0.4, lids=(0.2, 0.85, 0)),
    "plead": dict(frown=0.6, jaw=0.15, brow_sad=1.0, lids=(0.05, 0.15, -16)),
    "cry": dict(frown=1.0, jaw=0.75, wide=0.7, brow_sad=1.0, cheek=0.6, lids=(0.7, 0.6, -18)),
    "fear": dict(jaw=0.35, narrow=0.25, brow_up=1.0, brow_sad=0.5, lids=(-0.2, 0.0, 0)),
    "tender": dict(smile=0.6, brow_sad=0.7, cheek=0.5, lids=(0.2, 0.5, -10)),
    "grave": dict(frown=0.3, brow_angry=0.4, brow_sad=0.35, lids=(0.3, 0.2, -4)),
    "angry": dict(frown=0.4, brow_angry=1.0, lids=(0.3, 0.1, 8)),
}


def set_expr(parts_list, **vals):
    """Set shape key values by name on every object that has them; unnamed keys go to 0."""
    for ob in parts_list:
        if ob.type != "MESH" or not ob.data.shape_keys:
            continue
        for kb in ob.data.shape_keys.key_blocks[1:]:
            kb.value = vals.get(kb.name, 0.0)
