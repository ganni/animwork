"""Surface detail for the cast, added after everything is built.

Every material made with lib.principled is plain colour. This pass walks them and, by kind, adds what the eye
expects at close range: a fine weave and uneven dye in cloth, worn shine and scratches in metal, pores in skin,
strands in hair, grain in leather. All of it is driven by Generated coordinates (the undeformed mesh), so the
pattern stays put on cloth and skin as the rigs and the cloth simulation move them.
"""
import bpy
from lib import lin

FABRIC = ("chiton", "veil", "cloak", "dress", "apron", "tunic", "skirt")
HAIR = ("hair", "beard", "curl", "brow")
LEATHER = ("leather", "sandal", "bracer", "cord", "strap")
SKIP = ("eye", "lid", "plume", "smoke", "air", "sky", "floor", "strand")


def _principled(m):
    if not m.use_nodes or not m.node_tree:
        return None
    return next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)


def _source(nt, sock):
    """The socket feeding `sock`, or a constant node carrying its value."""
    if sock.is_linked:
        return sock.links[0].from_socket
    if sock.type == "RGBA":
        n = nt.nodes.new("ShaderNodeRGB")
        n.outputs[0].default_value = sock.default_value
    else:
        n = nt.nodes.new("ShaderNodeValue")
        n.outputs[0].default_value = sock.default_value
    return n.outputs[0]


def _coords(nt, scale):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = scale
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    return mp.outputs[0]


def _noise(nt, vec, scale, detail=2.0, rough=0.5):
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    n.inputs["Roughness"].default_value = rough
    nt.links.new(vec, n.inputs["Vector"])
    return n.outputs["Fac"]


def _range(nt, val, lo, hi, a=0.0, b=1.0):
    r = nt.nodes.new("ShaderNodeMapRange")
    r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = a, b
    r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = lo, hi
    nt.links.new(val, r.inputs["Value"])
    return r.outputs[0]


def _tint(nt, b, factor):
    """Multiply the base colour by a scalar field (uneven dye, mottling)."""
    src = _source(nt, b.inputs["Base Color"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    for k in range(3):
        nt.links.new(factor, comb.inputs[k])
    nt.links.new(src, mix.inputs[6])
    nt.links.new(comb.outputs[0], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])


def _bump(nt, b, height, strength, distance):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    bp.inputs["Distance"].default_value = distance
    nt.links.new(height, bp.inputs["Height"])
    if b.inputs["Normal"].is_linked:
        nt.links.new(b.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])


def _rough(nt, b, field):
    nt.links.new(field, b.inputs["Roughness"])


def _wave(nt, vec, scale, direction, distortion=0.0, profile="SIN"):
    w = nt.nodes.new("ShaderNodeTexWave")
    w.wave_type, w.bands_direction, w.wave_profile = "BANDS", direction, profile
    w.inputs["Scale"].default_value = scale
    w.inputs["Distortion"].default_value = distortion
    w.inputs["Detail"].default_value = 1.0
    nt.links.new(vec, w.inputs["Vector"])
    return w.outputs["Fac"]


def fabric(nt, b):
    v = _coords(nt, (1.0, 1.0, 1.0))
    warp, weft = _wave(nt, v, 260, "X"), _wave(nt, v, 260, "Z")
    weave = nt.nodes.new("ShaderNodeMath")
    weave.operation = "MULTIPLY"
    nt.links.new(warp, weave.inputs[0])
    nt.links.new(weft, weave.inputs[1])
    _bump(nt, b, weave.outputs[0], 0.12, 0.0015)
    # dye that took unevenly, and wear along the folds
    _tint(nt, b, _range(nt, _noise(nt, v, 7.0, 4.0, 0.6), 0.84, 1.1, 0.3, 0.7))
    base = b.inputs["Roughness"].default_value
    _rough(nt, b, _range(nt, _noise(nt, v, 30.0), base - 0.06, min(base + 0.08, 1.0), 0.3, 0.7))


def metal(nt, b):
    v = _coords(nt, (1.0, 1.0, 1.0))
    base = b.inputs["Roughness"].default_value
    # only the faintest unevenness: on mirror-like bronze any rougher patch stops reflecting the sky and reads
    # as a burn mark, so no wear tint and a very small roughness swing
    wear = _noise(nt, v, 11.0, 3.0, 0.55)
    _rough(nt, b, _range(nt, wear, max(base - 0.03, 0.05), base + 0.03, 0.35, 0.7))
    # fine scratches: noise stretched hard along one axis
    sv = _coords(nt, (6.0, 160.0, 6.0))
    scratch = _range(nt, _noise(nt, sv, 9.0, 1.0), 0.0, 1.0, 0.62, 0.7)
    _bump(nt, b, scratch, 0.05, 0.0004)


def skin(nt, b):
    v = _coords(nt, (1.0, 1.0, 1.0))
    # no pore bump: head and body share this material and Generated coordinates span each object's own box,
    # so pores on the head became 3 mm sand grains on the body in raking light
    _tint(nt, b, _range(nt, _noise(nt, v, 16.0, 3.0), 0.95, 1.04, 0.35, 0.65))


def hair(nt, b):
    v = _coords(nt, (1.0, 1.0, 1.0))
    strands = _wave(nt, v, 90, "X", distortion=6.0)
    _bump(nt, b, strands, 0.35, 0.002)
    _tint(nt, b, _range(nt, strands, 0.82, 1.15))
    base = b.inputs["Roughness"].default_value
    _rough(nt, b, _range(nt, strands, max(base - 0.18, 0.2), base + 0.05))


def leather(nt, b):
    v = _coords(nt, (1.0, 1.0, 1.0))
    _bump(nt, b, _noise(nt, v, 140.0, 4.0, 0.7), 0.2, 0.001)
    _tint(nt, b, _range(nt, _noise(nt, v, 9.0, 3.0), 0.8, 1.08, 0.3, 0.7))


def kind(m, b):
    n = m.name.lower()
    if any(k in n for k in SKIP):
        return None
    if b.inputs["Metallic"].default_value > 0.5:
        return metal
    if any(k in n for k in HAIR):
        return hair
    if "skin" in n:
        return skin
    if any(k in n for k in FABRIC):
        return fabric
    if any(k in n for k in LEATHER):
        return leather
    return None


def enrich_materials(objs):
    """Add surface detail to the materials used by objs (each material once)."""
    done = set()
    counts = {}
    for ob in objs:
        for slot in getattr(ob, "material_slots", []):
            m = slot.material
            if not m or m.name in done:
                continue
            done.add(m.name)
            b = _principled(m)
            if not b:
                continue
            f = kind(m, b)
            if f:
                f(m.node_tree, b)
                counts[f.__name__] = counts.get(f.__name__, 0) + 1
    return counts
