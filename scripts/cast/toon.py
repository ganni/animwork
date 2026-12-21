"""A stronger cartoon look for the existing cast, applied after cast.build_cast() and look.enrich_materials().

Eyes: a big iris with a dark ring and a lighter lower half, read even from the side, sclera shaded round the
ball, and a dark lash line on every upper lid. Mouths: a warm red inside instead of black. Skin: soft and warm,
no plastic shine, redder where it turns from the light. Andromache's moulded hair: dark brown and satin, not
black vinyl.
    import toon; toon.apply(cast_dict, scene)
"""
import bpy, math
from lib import lin, tube, principled, smooth
from mathutils import Vector

PREFIX = dict(hector="hec_", andromache="and_", nurse="nur_", astyanax="ast_")
EYE_SIZE = dict(hector=1.2, nurse=1.15, andromache=1.04, astyanax=1.0)
# the darker the skin, the less it takes: a saturation boost on the nurse's tan turned her orange
SKIN = dict(hector=dict(sat=1.04, rim=0.3), nurse=dict(sat=0.92, rim=0.2), andromache=dict(sat=1.15, rim=0.4),
            astyanax=dict(sat=1.1, rim=0.4))


def _ramp(cr, stops):
    while len(cr.elements) > 1:
        cr.elements.remove(cr.elements[-1])
    cr.elements[0].position, cr.elements[0].color = stops[0][0], lin(stops[0][1])
    for p, col in stops[1:]:
        cr.elements.new(p).color = lin(col)


# ---------------------------------------------------------------- face shapes
# Faces are shaped while the cast is built, so these go in before cast.build_cast() (install()).
# Per character: Face parameter changes, and extra sculpt terms (ToonFace.extra).
FACE = dict(
    andromache=dict(
        # features closer together: a shorter middle face, a smaller fuller mouth higher up
        nose_z=-0.14, mouth_z=-0.405, mouth_w=0.17, lips=0.062, lower_lip=0.045,
        # a narrower jaw ending in a small defined chin, a short button nose on a soft bridge
        # (the head's own sculpted bridge, not the nose blob, made the long cone in profile: it stood 2.5 cm
        # proud of the blob)
        jaw=0.33, chin=0.06, nose=(0.1, 0.15, 0.1), bridge=0.06, alae=0.04,
        cheek=0.0,                    # (the round apples below replace the plain cheek bump)
        # (a hollow under the cheekbone made her look gaunt in three-quarter: none)
        extra=dict(apples=0.085, cheekbone=0.025, hollow=0.0, chin_pt=0.03, muzzle=0.025),
    ),
)
SKIN_OF = dict(andromache="#e3a986", hector="#c98a63", nurse="#b97a58", astyanax="#efb898")


def _bump(p, c, r, amt):
    d = (p - Vector(c)).length / r
    return amt * smooth(1 - d) if d < 1 else 0.0


class ToonFace:
    """Mixin over lib.Face: the extra sculpt terms, in units of R along the surface normal."""
    def shape(self, p):
        q = super().shape(p)
        e = self.extra
        if p.y > -0.2:
            return q
        n = q.normalized()
        out = 0.0
        for sx in (-1, 1):
            # round apples of the cheeks, high and forward, under the outer half of the eye
            out += _bump(p, (sx * 0.38, -0.86, -0.12), 0.3, e.get("apples", 0))
            # the cheekbone running back from there toward the ear
            out += _bump(p, (sx * 0.62, -0.62, -0.04), 0.26, e.get("cheekbone", 0))
            # a soft hollow below it, toward the jaw corner, so the jaw reads as narrower
            out -= _bump(p, (sx * 0.62, -0.58, -0.5), 0.3, e.get("hollow", 0))
        out += _bump(p, (0, -0.7, -0.86), 0.2, e.get("chin_pt", 0))     # the chin's point
        out += _bump(p, (0, -0.93, -0.3), 0.28, e.get("muzzle", 0))     # mouth and philtrum forward a little
        return q + n * out


def install(cast_module):
    """Make cast.make_*() build the toon faces: cast.Face becomes a factory that recognises each character by
    the skin colour it is given and adds that character's FACE changes."""
    import lib
    base = lib.Face
    if getattr(cast_module.Face, "toon", False):
        return
    who = {v: k for k, v in SKIN_OF.items()}

    def factory(*a, **kw):
        name = who.get(kw.get("skin"))
        spec = dict(FACE.get(name, {}))
        extra = spec.pop("extra", None)
        kw.update(spec)
        if extra is None:
            return base(*a, **kw)
        cls = type("ToonFace_" + name, (ToonFace, base), {})
        F = cls(*a, **kw)
        F.extra = extra
        return F
    factory.toon = True
    cast_module.Face = factory


# ---------------------------------------------------------------- eyes
def eye_material(name, iris):
    """Angle from the gaze (object -Y) picks sclera / ring / iris / pupil; object Z lightens the iris's lower
    half (light through the cornea) and shades the sclera toward the back of the ball."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.25
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Coat Roughness"].default_value = 0.03
    b.inputs["Specular IOR Level"].default_value = 0.3
    tc = N.new("ShaderNodeTexCoord")
    nrm = N.new("ShaderNodeVectorMath"); nrm.operation = "NORMALIZE"
    L.new(tc.outputs["Object"], nrm.inputs[0])
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(nrm.outputs[0], sep.inputs[0])
    neg = N.new("ShaderNodeMath"); neg.operation = "MULTIPLY"; neg.inputs[1].default_value = -1
    L.new(sep.outputs[1], neg.inputs[0])
    # cos(angle from gaze): iris from 0.735 (43 degrees), pupil from 0.935 (21 degrees)
    ring = "#160d08"
    rgb = [int(iris.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    toward = "#e3a95a" if rgb[0] >= rgb[2] else "#a9d4f0"            # amber for brown eyes, sky for blue
    t = [int(toward[1:][i:i + 2], 16) for i in (0, 2, 4)]
    lo = Vector(lin("#%02x%02x%02x" % tuple(round(a + (b2 - a) * 0.5) for a, b2 in zip(rgb, t)))[:3])
    hi = Vector(lin(iris)[:3]) * 0.8
    r_main = N.new("ShaderNodeValToRGB")
    r_main.color_ramp.interpolation = "LINEAR"
    _ramp(r_main.color_ramp, [(0.0, "#b9b0a8"), (0.45, "#ddd5cc"), (0.6, "#ece6de"), (0.72, "#ece6de"),
                              (0.735, ring), (0.77, iris), (0.92, iris), (0.935, "#070504"), (1.0, "#050403")])
    L.new(neg.outputs[0], r_main.inputs[0])
    # iris only: a mask from the same angle
    mask = N.new("ShaderNodeMapRange")
    mask.inputs["From Min"].default_value, mask.inputs["From Max"].default_value = 0.745, 0.78
    L.new(neg.outputs[0], mask.inputs["Value"])
    pup = N.new("ShaderNodeMapRange")
    pup.inputs["From Min"].default_value, pup.inputs["From Max"].default_value = 0.92, 0.935
    pup.inputs["To Min"].default_value, pup.inputs["To Max"].default_value = 1.0, 0.0
    L.new(neg.outputs[0], pup.inputs["Value"])
    im = N.new("ShaderNodeMath"); im.operation = "MULTIPLY"
    L.new(mask.outputs[0], im.inputs[0]); L.new(pup.outputs[0], im.inputs[1])
    # lighter below, darker under the upper lid, with fine radial fibres
    zr = N.new("ShaderNodeMapRange")
    zr.inputs["From Min"].default_value, zr.inputs["From Max"].default_value = 0.35, -0.35
    L.new(sep.outputs[2], zr.inputs["Value"])
    grad = N.new("ShaderNodeMix"); grad.data_type = "RGBA"
    grad.inputs[6].default_value = tuple(hi) + (1.0,)
    grad.inputs[7].default_value = tuple(min(1.0, v) for v in lo) + (1.0,)
    L.new(zr.outputs[0], grad.inputs[0])
    fib = N.new("ShaderNodeTexWave")
    fib.wave_type, fib.rings_direction = "RINGS", "Y"
    fib.inputs["Scale"].default_value = 0.0
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 60
    noise.inputs["Detail"].default_value = 2
    L.new(tc.outputs["Object"], noise.inputs["Vector"])
    over = N.new("ShaderNodeMix"); over.data_type, over.blend_type = "RGBA", "OVERLAY"
    over.inputs[0].default_value = 0.45
    L.new(grad.outputs[2], over.inputs[6]); L.new(noise.outputs["Color"], over.inputs[7])
    fin = N.new("ShaderNodeMix"); fin.data_type = "RGBA"
    L.new(im.outputs[0], fin.inputs[0])
    L.new(r_main.outputs[0], fin.inputs[6]); L.new(over.outputs[2], fin.inputs[7])
    # the lids' contact shadow on the ball: what a drawn lid line does, but soft and from the actual lids
    ao = N.new("ShaderNodeAmbientOcclusion")
    ao.inputs["Distance"].default_value = 0.012
    ao.samples = 8
    aw = N.new("ShaderNodeMapRange")
    aw.inputs["To Min"].default_value = 0.35
    L.new(ao.outputs["AO"], aw.inputs["Value"])
    sh = N.new("ShaderNodeMix"); sh.data_type, sh.blend_type = "RGBA", "MULTIPLY"
    sh.inputs[0].default_value = 1.0
    cmb = N.new("ShaderNodeCombineColor")
    for k in range(3):
        L.new(aw.outputs[0], cmb.inputs[k])
    L.new(fin.outputs[2], sh.inputs[6]); L.new(cmb.outputs[0], sh.inputs[7])
    L.new(sh.outputs[2], b.inputs["Base Color"])
    N.remove(fib)
    return m


def bulge(eye, er):
    """A cornea: the front of the ball, over the iris, rises a little, so the iris shows from the side."""
    me = eye.data
    for v in me.vertices:
        d = v.co.normalized()
        f = -d.y
        if f > 0.68:
            v.co = v.co + d * er * 0.05 * smooth((f - 0.68) / 0.3)
    me.update()


def lash_line(prefix, s, sx, lid, er, thick=0.06, flick=0.0, col="#120c09"):
    """A dark line along the rim of the upper lid (in the lid's own space), thickest over the iris."""
    rr = er * 1.12
    pts, rad = [], []
    n = 9
    for i in range(n):
        u = i / (n - 1)
        a = math.radians(200 + 140 * u)
        outer = u if sx * math.cos(a) > 0 else 1 - u
        out = smooth((outer - 0.65) / 0.35) * flick
        pts.append((rr * math.cos(a) * (1 + 0.08 * out), rr * math.sin(a), -0.02 * er + 0.25 * er * out))
        rad.append(0.35 + 0.65 * math.sin(math.pi * u) ** 0.6)
    ob = tube(prefix + "toonlash" + s, pts, rad, principled(prefix + "lashmat", col, rough=0.5))
    ob.data.bevel_depth = er * thick
    ob.parent = lid
    return ob


def grow(ob, k):
    """Scale a part's own geometry about its origin (the eye centre), leaving its transform alone."""
    if ob.type == "MESH":
        for v in ob.data.vertices:
            v.co *= k
        ob.data.update()
    elif ob.type == "CURVE":
        for sp in ob.data.splines:
            for bp in sp.bezier_points:
                bp.co *= k
                bp.handle_left *= k
                bp.handle_right *= k
        ob.data.bevel_depth *= k


def eyes(ch, prefix, size=1.0, lash=False):
    """New eye material, a cornea bulge, and optionally bigger eyes (ball, lids and lashes together; the
    centres stay, so a bigger ball also stands further out of its socket and shows from the side)."""
    F, parts = ch["F"], ch["head"]
    er = F.eye * F.R
    m = eye_material(prefix + "toon_eye", F.iris)
    for s, sx in (("L", 1), ("R", -1)):
        eye = parts["eye" + s]
        eye.data.materials.clear()
        eye.data.materials.append(m)
        bulge(eye, er)
        if size != 1.0:
            for ob in [eye, parts["lid" + s + "up"], parts["lid" + s + "lo"]]:
                grow(ob, size)
                for kid in ob.children:
                    grow(kid, size)
        if lash:
            lash_line(prefix, s, sx, parts["lid" + s + "up"], er * size, thick=0.04, flick=0.0)


# ---------------------------------------------------------------- mouth, skin, hair
def mouth(prefix):
    m = bpy.data.materials.get(prefix + "mouthin")
    if not m:
        return
    r = next(n for n in m.node_tree.nodes if n.type == "VALTORGB")
    _ramp(r.color_ramp, [(0.0, "#5a2224"), (0.07, "#efe6da"), (0.22, "#e6dacb"), (0.28, "#6a2426"),
                         (0.6, "#7a2a2c"), (0.78, "#c0605c"), (0.94, "#c86a64"), (1.0, "#5a2224")])


def skin(prefix, sat=1.15, rim=0.45):
    """Soft warm skin: matte, no sheen, more subsurface, a touch more saturated, and redder toward the
    silhouette, where light would scatter through."""
    m = bpy.data.materials.get(prefix + "skin")
    if not m or "toon_rim" in m.node_tree.nodes:
        return
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value = 0.62
    b.inputs["Specular IOR Level"].default_value = 0.28
    b.inputs["Sheen Weight"].default_value = 0.0
    b.inputs["Coat Weight"].default_value = 0.0
    b.inputs["Subsurface Weight"].default_value = 0.22
    b.inputs["Subsurface Radius"].default_value = (1.0, 0.32, 0.16)
    sock = b.inputs["Base Color"]
    src = sock.links[0].from_socket if sock.is_linked else None
    hsv = N.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = sat
    hsv.inputs["Value"].default_value = 0.97
    if src:
        L.new(src, hsv.inputs["Color"])
    else:
        hsv.inputs["Color"].default_value = sock.default_value
    lw = N.new("ShaderNodeLayerWeight")
    lw.name = "toon_rim"
    lw.inputs["Blend"].default_value = 0.35
    k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = rim
    L.new(lw.outputs["Facing"], k.inputs[0])
    warm = N.new("ShaderNodeMix"); warm.data_type, warm.blend_type = "RGBA", "MULTIPLY"
    warm.inputs[7].default_value = (1.0, 0.52, 0.42, 1.0)
    L.new(k.outputs[0], warm.inputs[0])
    L.new(hsv.outputs[0], warm.inputs[6])
    L.new(warm.outputs[2], sock)


def satin_hair(name, col):
    m = bpy.data.materials.get(name)
    if not m:
        return
    N = m.node_tree.nodes
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    sock = b.inputs["Base Color"]
    rgb = [n for n in N if n.type == "RGB"]          # look.hair's tint scales a constant colour node
    for n in rgb:
        n.outputs[0].default_value = lin(col)
    if not sock.is_linked:
        sock.default_value = lin(col)
    r = b.inputs["Roughness"]
    if r.is_linked:
        mr = r.links[0].from_node
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.42, 0.62
    else:
        r.default_value = 0.5
    b.inputs["Specular IOR Level"].default_value = 0.35
    b.inputs["Coat Weight"].default_value = 0.0


# ---------------------------------------------------------------- the town at dusk
def lamp_material():
    """Lamplight seen through an opening: deep orange, brightest low (the lamp stands on the floor)."""
    m = bpy.data.materials.new("toon_lamplit")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin("#2a1608")
    b.inputs["Roughness"].default_value = 1.0
    b.inputs["Emission Color"].default_value = lin("#ff7418")
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    low = N.new("ShaderNodeMapRange")
    low.inputs["From Min"].default_value, low.inputs["From Max"].default_value = 0.0, 2.2
    low.inputs["To Min"].default_value, low.inputs["To Max"].default_value = 1.0, 0.4
    L.new(sep.outputs[2], low.inputs["Value"])
    k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.name = "toon_lamp_strength"
    k.inputs[1].default_value = 2.0
    L.new(low.outputs[0], k.inputs[0])
    L.new(k.outputs[0], b.inputs["Emission Strength"])
    return m


def lamps(share=0.4, seed=5, pools=False):
    """Light some of the town's doorways and windows from inside (set.build_town makes each opening a box of
    six faces in one mesh). With pools, a lit door also throws a warm pool on the street (point lights: they
    barely showed down the long street and cost ~40% render time, so off by default)."""
    import random
    ob = bpy.data.objects.get("openings")
    if not ob or "toon_lamplit" in bpy.data.materials:
        return
    me = ob.data
    me.materials.append(lamp_material())
    rng = random.Random(seed)
    M = ob.matrix_world
    for i in range(len(me.polygons) // 6):
        faces = me.polygons[i * 6:(i + 1) * 6]
        if rng.random() > share:
            continue
        for f in faces:
            f.material_index = 1
        vs = [M @ me.vertices[v].co for f in faces for v in f.vertices]
        lo, hi = Vector([min(v[k] for v in vs) for k in range(3)]), Vector([max(v[k] for v in vs) for k in range(3)])
        if lo.z > 0.3 or not pools:             # a window: the glow alone
            continue
        c = (lo + hi) / 2
        street = 1 if c.x < 0 else -1           # the street runs along x = 0
        ld = bpy.data.lights.new(f"toon_lamp{i}", "POINT")
        ld.energy, ld.color, ld.shadow_soft_size = 25.0, (1.0, 0.55, 0.22), 0.25
        ld.use_shadow = False
        ld.volume_factor = 0.4
        lo_ = bpy.data.objects.new(f"toon_lamp{i}", ld)
        bpy.context.scene.collection.objects.link(lo_)
        lo_.location = (c.x + street * 0.45, c.y, 0.7)
    me.update()


# ---------------------------------------------------------------- entry points
def apply(c, scene):
    for name, ch in c.items():
        p = PREFIX[name]
        eyes(ch, p, size=EYE_SIZE.get(name, 1.0))
        mouth(p)
        skin(p, **SKIN[name])
    satin_hair("and_hair", "#3b2619")
    lamps()


def per_frame(c, scene):
    """Lamps come up as the sun goes down (set.set_time's sun energy runs 7.5 .. 5.0 over the film)."""
    m = bpy.data.materials.get("toon_lamplit")
    sun = bpy.data.objects.get("sun")
    if m and sun:
        t = (7.5 - sun.data.energy) / 2.5
        m.node_tree.nodes["toon_lamp_strength"].inputs[1].default_value = 1.2 + 1.6 * t
        for o in bpy.data.objects:
            if o.name.startswith("toon_lamp"):
                o.data.energy = 12.0 + 28.0 * t
