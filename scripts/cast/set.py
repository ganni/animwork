"""The Scaean Gate at dusk: city wall, gate passage with open doors, flanking tower, stairs down from
the wall walk, paved court, the wild fig tree, the houses of the lower town, and the plain beyond with
smoke and camp fires of the Greeks.

Layout (metres, Z up): the wall's inner face runs along y = WALL_Y, the gate is centred on x = 0, the
city is toward -y and the plain toward +y. The sun sets low in the west (-x), over the lower town, raking
along the inner face of the wall; set_time() sinks it over the film.
Andromache's path: down the stairs (foot at x = -3.4) and across the court to the gate.
    blender -b --factory-startup -P scripts/cast/set.py -- [--samples N] [--fog D]
"""
import bpy, bmesh, math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib
importlib.reload(lib)
from lib import *

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WALL_Y, WALL_T, WALL_H = 6.0, 4.0, 9.0
GATE_W, GATE_H = 3.2, 4.6
SOCLE = 5.4                         # dressed stone up to here, plastered mudbrick above
BLOCK_D = 0.3                       # depth of the facing blocks; the wall core sits this far back
STAIR = dict(x0=-3.4, run=0.34, width=1.5, n=33)
TOWER = (GATE_W / 2 + 1.2, GATE_W / 2 + 7.8, WALL_Y - 2.6)     # x0, x1, front face y
# toward the sun: low in the west, over the lower town, so it reaches into the court and rakes along the inner
# face of the wall (behind the wall it lit nothing the camera sees and every frame went one flat midtone)
SUN_DIR = Vector((-1.0, -0.25, 0.24)).normalized()


# ---------------------------------------------------------------- materials

def _ramp(N, cols, pos=None):
    r = N.new("ShaderNodeValToRGB")
    cr = r.color_ramp
    pos = pos or [i / (len(cols) - 1) for i in range(len(cols))]
    c = lambda v: lin(v) if isinstance(v, str) else v
    cr.elements[0].position, cr.elements[0].color = pos[0], c(cols[0])
    cr.elements[1].position, cr.elements[1].color = pos[-1], c(cols[-1])
    for p, v in zip(pos[1:-1], cols[1:-1]):
        cr.elements.new(p).color = c(v)
    return r


def _multiply(N, L, a, b):
    m = N.new("ShaderNodeMix")
    m.data_type, m.blend_type = "RGBA", "MULTIPLY"
    m.inputs[0].default_value = 1.0
    L.new(a, m.inputs[6]); L.new(b, m.inputs[7])
    return m.outputs[2]


def tone_mat(name, cols=None, rough=0.85, bump=0.35, wscale=1.4, ao=True):
    """Stone (or plaster, wood) whose colour varies block by block through a per-face 'tone' attribute,
    weathered by noise, darkened in crevices by AO, with a fine chiselled bump.
    Called with the name of an existing material it just returns it."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    at = N.new("ShaderNodeAttribute"); at.attribute_name = "tone"
    ramp = _ramp(N, cols)
    L.new(at.outputs["Fac"], ramp.inputs[0])
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = wscale
    nz.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    wr = _ramp(N, [(0.7, 0.66, 0.6, 1), (1, 1, 1, 1)], [0.35, 0.68])
    L.new(nz.outputs["Fac"], wr.inputs[0])
    col = _multiply(N, L, ramp.outputs[0], wr.outputs[0])
    if ao:
        aon = N.new("ShaderNodeAmbientOcclusion")
        aon.inputs["Distance"].default_value = 0.3
        aor = _ramp(N, [(0.42, 0.37, 0.33, 1), (1, 1, 1, 1)], [0.15, 0.9])
        L.new(aon.outputs["AO"], aor.inputs[0])
        col = _multiply(N, L, col, aor.outputs[0])
    L.new(col, b.inputs["Base Color"])
    fine = N.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 11
    fine.inputs["Detail"].default_value = 6
    L.new(tc.outputs["Object"], fine.inputs["Vector"])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.inputs["Distance"].default_value = 0.02
    L.new(fine.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def stone_mat(name, base=("#c9b18a", "#a88d68", "#8a7457"), mortar="#76664f", brick=(1.9, 0.78)):
    """Textured ashlar for surfaces too far or too hidden to need real blocks (wall core, passage)."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.85
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    comb = N.new("ShaderNodeCombineXYZ")
    add = N.new("ShaderNodeMath"); add.operation = "ADD"
    L.new(sep.outputs[0], add.inputs[0]); L.new(sep.outputs[1], add.inputs[1])
    L.new(add.outputs[0], comb.inputs[0]); L.new(sep.outputs[2], comb.inputs[1])
    br = N.new("ShaderNodeTexBrick")
    br.offset = 0.5
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = brick[0]
    br.inputs["Row Height"].default_value = brick[1]
    br.inputs["Mortar Size"].default_value = 0.025
    br.inputs["Color1"].default_value = lin(base[0])
    br.inputs["Color2"].default_value = lin(base[1])
    br.inputs["Mortar"].default_value = lin(mortar)
    L.new(comb.outputs[0], br.inputs["Vector"])
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 0.6
    noise.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], noise.inputs["Vector"])
    ramp = _ramp(N, [base[2], (1, 1, 1, 1)], [0.3, 0.7])
    L.new(noise.outputs["Fac"], ramp.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    mix.inputs[0].default_value = 0.55
    L.new(br.outputs["Color"], mix.inputs[6]); L.new(ramp.outputs[0], mix.inputs[7])
    L.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def mud_mat():
    """Plastered mudbrick: warm ochre, patchy, with rain streaks running down from the parapet."""
    m = bpy.data.materials.get("mudbrick")
    if m:
        return m
    m = bpy.data.materials.new("mudbrick")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.92
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.7; nz.inputs["Detail"].default_value = 7
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    base = _ramp(N, ["#a37552", "#c99d72", "#dbb68a"], [0.3, 0.5, 0.72])
    L.new(nz.outputs["Fac"], base.inputs[0])
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.6, 1.6, 0.35)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    st = N.new("ShaderNodeTexNoise"); st.inputs["Scale"].default_value = 1.5; st.inputs["Detail"].default_value = 3
    L.new(mp.outputs[0], st.inputs["Vector"])
    sr = _ramp(N, [(0.82, 0.76, 0.72, 1), (1, 1, 1, 1)], [0.4, 0.62])
    L.new(st.outputs["Fac"], sr.inputs[0])
    L.new(_multiply(N, L, base.outputs[0], sr.outputs[0]), b.inputs["Base Color"])
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 6; fine.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], fine.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.02
    L.new(fine.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def paving_mat():
    """Irregular flagstones: Voronoi cells, each its own tone, with sunken soil-filled joints."""
    m = bpy.data.materials.get("paving")
    if m:
        return m
    m = bpy.data.materials.new("paving")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.8
    tc = N.new("ShaderNodeTexCoord")
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.3, 1.0)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    v1 = N.new("ShaderNodeTexVoronoi"); v1.feature = "F1"
    v2 = N.new("ShaderNodeTexVoronoi"); v2.feature = "DISTANCE_TO_EDGE"
    for v in (v1, v2):
        v.inputs["Scale"].default_value = 1.25
        v.inputs["Randomness"].default_value = 0.8
        L.new(mp.outputs[0], v.inputs["Vector"])
    sep = N.new("ShaderNodeSeparateColor")
    L.new(v1.outputs["Color"], sep.inputs[0])
    tone = _ramp(N, ["#b08e66", "#c6a47a", "#d6b88c", "#b8966c"], [0.0, 0.35, 0.7, 1.0])
    L.new(sep.outputs[0], tone.inputs[0])
    joint = N.new("ShaderNodeMapRange")
    joint.inputs["From Min"].default_value, joint.inputs["From Max"].default_value = 0.008, 0.04
    L.new(v2.outputs["Distance"], joint.inputs["Value"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    wr = _ramp(N, [(0.66, 0.62, 0.57, 1), (1, 1, 1, 1)], [0.3, 0.7])
    L.new(nz.outputs["Fac"], wr.inputs[0])
    stone = _multiply(N, L, tone.outputs[0], wr.outputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs[6].default_value = lin("#7d6650")
    L.new(joint.outputs[0], mix.inputs[0])
    L.new(stone, mix.inputs[7])
    L.new(mix.outputs[2], b.inputs["Base Color"])
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 9
    L.new(tc.outputs["Object"], fine.inputs["Vector"])
    h = N.new("ShaderNodeMath"); h.operation = "MULTIPLY_ADD"; h.inputs[1].default_value = 0.15
    L.new(fine.outputs["Fac"], h.inputs[0]); L.new(joint.outputs[0], h.inputs[2])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.03
    L.new(h.outputs[0], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def hazed(m, haze="#d8a47e", near=40.0, far=2200.0, top=0.8):
    """Aerial perspective: blend toward a glowing haze colour with distance from the camera."""
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    out = N["Material Output"]
    surf = out.inputs["Surface"].links[0].from_socket
    cam = N.new("ShaderNodeCameraData")
    mr = N.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = near, far
    mr.inputs["To Max"].default_value = top
    L.new(cam.outputs["View Distance"], mr.inputs["Value"])
    em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = lin(haze)
    em.inputs["Strength"].default_value = 1.0
    mx = N.new("ShaderNodeMixShader")
    L.new(mr.outputs[0], mx.inputs[0]); L.new(surf, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs["Surface"])
    return m


# ---------------------------------------------------------------- geometry helpers

def bm_box(bm, layer, tone, c0, c1):
    """Axis-aligned box from corner c0 to c1 into bm; each face gets `tone` in the float layer."""
    xs, ys, zs = (c0[0], c1[0]), (c0[1], c1[1]), (c0[2], c1[2])
    v = [bm.verts.new((xs[i & 1], ys[(i >> 1) & 1], zs[(i >> 2) & 1])) for i in range(8)]
    for f in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)):
        face = bm.faces.new([v[i] for i in f])
        if layer is not None:
            face[layer] = tone


def box(name, x0, x1, y0, y1, z0, z1, mat, bevel=0.0):
    bm = bmesh.new()
    bm_box(bm, None, 0.0, (x0, y0, z0), (x1, y1, z1))
    ob = mesh_from_bm(name, bm, mat, smooth_shade=False, subsurf=0)
    if bevel:
        b = ob.modifiers.new("bevel", "BEVEL")
        b.width, b.segments = bevel, 2
    return ob


class Masonry:
    """Collects stone blocks into one mesh with a per-block tone, finished with a bevel."""

    def __init__(self, seed):
        self.bm = bmesh.new()
        self.layer = self.bm.faces.layers.float.new("tone")
        self.rng = random.Random(seed)

    def block(self, c0, c1, tone=None):
        bm_box(self.bm, self.layer, self.rng.random() if tone is None else tone, c0, c1)

    def face(self, along, plane, out, u0, u1, z0, z1, course=(0.55, 0.85), length=(0.9, 2.1),
             depth=BLOCK_D, gap=0.03, skip=None):
        """Blocks laid in courses on a vertical face. `along` is the face's horizontal axis ('x' or 'y'),
        the face lies at `plane` on the other axis and points toward `out` (+1/-1)."""
        r = self.rng
        z = z0
        while z < z1 - 0.01:
            h = r.uniform(*course)
            if z1 - z - h < 0.3:
                h = z1 - z
            u, first = u0, True
            while u < u1 - 0.01:
                l = r.uniform(*length) * (r.uniform(0.35, 1.0) if first else 1.0)
                first = False
                if u1 - u - l < 0.4:
                    l = u1 - u
                if not (skip and skip(u + l / 2, z + h / 2)):
                    outer = plane + out * r.uniform(-0.01, 0.035)
                    inner = plane - out * depth
                    a, b = u + gap / 2, u + l - gap / 2
                    za, zb = z + gap / 2, z + h - gap / 2
                    lo, hi = min(inner, outer), max(inner, outer)
                    if along == "x":
                        self.block((a, lo, za), (b, hi, zb))
                    else:
                        self.block((lo, a, za), (hi, b, zb))
                u += l
            z += h

    def finish(self, name, mat, bevel=0.035):
        ob = mesh_from_bm(name, self.bm, mat, smooth_shade=False, subsurf=0)
        b = ob.modifiers.new("bevel", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, 2, "ANGLE"
        return ob


# ---------------------------------------------------------------- the wall, gate and tower

def build_walls():
    core = stone_mat("wall_stone")
    mud = mud_mat()
    stone = tone_mat("block_stone", ["#9d8463", "#b79d78", "#c8b08a", "#d4bf98", "#ab916c"])
    big = tone_mat("gate_stone", ["#a88f6b", "#bfa680", "#cbb38e"], bump=0.45)
    y0, y1 = WALL_Y, WALL_Y + WALL_T
    g = GATE_W / 2
    tx0, tx1, ty = TOWER
    NEAR = 40.0                      # real blocks within this distance of the gate, texture beyond
    parts = []
    for side, s in (("L", -1), ("R", 1)):
        a, b = sorted((s * g, s * NEAR))
        parts.append(box(f"core_{side}", a, b, y0 + BLOCK_D, y1, 0, SOCLE, core))
        a2, b2 = sorted((s * NEAR, s * 140))
        parts.append(box(f"far_{side}", a2, b2, y0, y1, 0, SOCLE, core))
        a3, b3 = sorted((s * g, s * 140))
        parts.append(box(f"upper_{side}", a3, b3, y0 + 0.18, y1, SOCLE, WALL_H, mud))
    parts.append(box("upper_gate", -g - 0.2, g + 0.2, y0 + 0.18, y1, GATE_H + 0.95, WALL_H, mud))
    parts.append(box("passage_roof", -g, g, y0 + 0.4, y1, GATE_H, GATE_H + 0.95, core))

    M = Masonry(7)
    in_tower = lambda u, z: tx0 - 0.2 < u < tx1 + 0.2
    M.face("x", y0, -1, -NEAR, -g - 0.6, 0, SOCLE)
    M.face("x", y0, -1, g + 0.6, NEAR, 0, SOCLE, skip=in_tower)
    # a projecting string course where the stone gives way to mudbrick
    for s in (-1, 1):
        a, b = sorted((s * (g + 0.6), s * NEAR))
        u = a
        while u < b:
            l = min(M.rng.uniform(1.4, 2.6), b - u)
            M.block((u + 0.015, y0 - 0.08, SOCLE - 0.02), (u + l - 0.015, y0 + 0.3, SOCLE + 0.22))
            u += l
    # the tower: blocks on its front and both sides, a stepped parapet on top
    TH = WALL_H + 4.5
    M.face("x", ty, -1, tx0, tx1, 0, TH, course=(0.6, 0.9), length=(1.0, 2.2))
    for x, out in ((tx0, -1), (tx1, 1)):
        M.face("y", x, out, ty + BLOCK_D, y1 + 1.5, 0, TH, course=(0.6, 0.9), length=(1.0, 2.2),
               skip=lambda u, z: u > y0 + 0.2 and z < WALL_H)
    parts.append(box("tower_core", tx0 + BLOCK_D, tx1 - BLOCK_D, ty + BLOCK_D, y1 + 1.5, 0, TH, core))
    for i in range(4):
        x = tx0 + 0.4 + i * 1.8
        M.block((x, ty, TH), (x + 1.05, ty + 0.6, TH + 1.1))
        M.block((x, y1 + 0.9, TH), (x + 1.05, y1 + 1.5, TH + 1.1))
    M.block((tx0 - 0.08, ty - 0.08, TH - 0.25), (tx1 + 0.08, y1 + 1.58, TH))     # cornice
    parts.append(M.finish("masonry", stone))

    # gate: monolithic jambs and a lintel, dressed bigger and lighter than the wall
    G = Masonry(3)
    for s in (-1, 1):
        a, b = sorted((s * g, s * (g + 0.6)))
        z = 0.0
        for h in (1.25, 1.1, 1.3, GATE_H - 3.65):
            G.block((a, y0 - 0.38, z + 0.015), (b, y0 + 0.45, z + h - 0.015))
            z += h
    G.block((-g - 0.75, y0 - 0.45, GATE_H + 0.01), (g + 0.75, y0 + 0.5, GATE_H + 0.95))
    G.block((-g - 0.9, y0 - 0.5, GATE_H + 0.95), (g + 0.9, y0 + 0.55, GATE_H + 1.1))
    G.block((-g, y0 + 0.4, -0.02), (g, y1, 0.05), tone=0.2)                       # threshold
    parts.append(G.finish("gate_stones", big, bevel=0.05))

    # wall walk parapet in mudbrick
    for i in range(-70, 71):
        x = i * 2.0
        if abs(x) < 1.0 or tx0 - 1 < x < tx1 + 1:
            continue
        parts.append(box(f"merlon{i}", x - 0.6, x + 0.6, y0 + 0.18, y0 + 0.78, WALL_H, WALL_H + 1.1, mud, 0.03))
    # beam ends of the wall walk's timber deck, just under the parapet
    beam = principled("beam", "#5b4330", rough=0.8)
    bm = bmesh.new()
    for i in range(-60, 61):
        x = i * 0.9 + 0.45
        if abs(x) < g + 0.3 or tx0 - 0.3 < x < tx1 + 0.3:
            continue
        bm_box(bm, None, 0, (x - 0.09, y0 - 0.12, WALL_H - 0.5), (x + 0.09, y0 + 0.3, WALL_H - 0.32))
    parts.append(mesh_from_bm("beam_ends", bm, beam, smooth_shade=False, subsurf=0))

    # open doors: planks with cross battens and bronze studs, standing against the passage walls
    wood = tone_mat("gate_wood", ["#4a3221", "#5e4029", "#6e4c30"], rough=0.7, bump=0.5, wscale=3)
    stud = principled("gate_stud", "#9a7240", rough=0.3, metal=1.0)
    D = Masonry(9)
    for s in (-1, 1):
        a, b = sorted((s * (g - 0.16), s * (g - 0.04)))
        for k in range(7):
            ya = y0 + 0.5 + k * 0.225
            D.block((a, ya + 0.004, 0.03), (b, ya + 0.221, GATE_H - 0.12))
        for k in (0.5, 2.0, 3.6):
            ba, bb = (a - 0.03, b) if s > 0 else (a, b + 0.03)
            D.block((ba, y0 + 0.5, k), (bb, y0 + 2.07, k + 0.18), tone=0.1)
    parts.append(D.finish("doors", wood, bevel=0.01))
    for s in (-1, 1):
        for r in range(6):
            for c in range(4):
                parts.append(blob(f"stud{s}{r}{c}", (s * (g - 0.175), y0 + 0.65 + c * 0.42, 0.45 + r * 0.72),
                                  (0.03, 0.03, 0.03), stud, 2, subsurf=0))
    return parts


def build_stairs():
    """Solid stone stairs against the inner wall face, climbing left from near the gate to the wall walk:
    one course of blocks per step, and a projecting tread on each step."""
    x0, run, width, n = STAIR["x0"], STAIR["run"], STAIR["width"], STAIR["n"]
    rise = WALL_H / n
    y_out, y_in = WALL_Y - width, WALL_Y + 0.05
    x_end = x0 - n * run - 2.5
    M = Masonry(21)
    for k in range(n):
        z0, z1 = k * rise, (k + 1) * rise
        x_hi = x0 - k * run
        u, first = x_end, True
        while u < x_hi - 0.01:
            l = M.rng.uniform(0.9, 1.9) * (M.rng.uniform(0.3, 1) if first else 1)
            first = False
            if x_hi - u - l < 0.35:
                l = x_hi - u
            M.block((u + 0.012, y_out + M.rng.uniform(0, 0.02), z0 + 0.012), (u + l - 0.012, y_in, z1 - 0.012))
            u += l
        M.block((x_hi - run - 0.01, y_out - 0.035, z1 - 0.07), (x_hi + 0.035, y_in, z1 + 0.012))
    return [M.finish("stairs", tone_mat("stair_stone", ["#9a8262", "#b49a76", "#c4ac86"]), bevel=0.022)]


# ---------------------------------------------------------------- ground, plain, sky

def plain_z(x, y):
    far = max(0.0, y - 60) / 1600
    return (-0.05 - 0.6 * smooth((y - WALL_Y - 8) / 40)
            + far * (6 * math.sin(x * 0.004 + 1.3) + 4 * math.sin(y * 0.006) + 3 * math.sin(x * 0.011 + y * 0.003)))


def build_ground():
    court = box("court", -600, 600, -400, WALL_Y + 0.02, -0.3, 0.0, paving_mat())
    plain_m = principled("plain", "#9c8650", rough=0.95)
    nt = plain_m.node_tree
    noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 0.02
    ramp = _ramp(nt.nodes, ["#7a6a3c", "#b49a5a"])
    nt.links.new(noise.outputs["Fac"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    hazed(plain_m)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=140, y_segments=140, size=1.0)
    for v in bm.verts:
        x, y = v.co.x * 2600, WALL_Y + 1600 + v.co.y * 1600
        v.co = Vector((x, y, plain_z(x, y)))
    plain = mesh_from_bm("plain", bm, plain_m, subsurf=0)
    road = box("road", -1.9, 1.9, WALL_Y + WALL_T - 0.1, WALL_Y + 400, -0.03, 0.01,
               hazed(principled("road", "#806b4c", rough=0.95)))
    objs = [court, plain, road]
    # Ida's foothills on the horizon, two ranges, the far one paler
    for k, (yy, base, amp, col) in enumerate(((2900, 120, 1.0, "#7a6670"), (3600, 260, 1.6, "#9a8090"))):
        bm = bmesh.new()
        pts = []
        for i in range(180):
            x = -4200 + i * 48
            h = base + amp * (90 * math.sin(i * 0.11 + 0.4 + k) + 50 * math.sin(i * 0.37 + 2 * k) + 20 * math.sin(i * 0.9 + 2))
            pts.append((bm.verts.new((x, yy, -30)), bm.verts.new((x, yy + 30 * math.sin(i), h))))
        for (a0, a1), (b0, b1) in zip(pts, pts[1:]):
            bm.faces.new((a0, b0, b1, a1))
        hm = hazed(principled(f"hills{k}", col, rough=1.0), near=500, far=4500, top=0.55 + 0.2 * k)
        objs.append(mesh_from_bm(f"hills{k}", bm, hm, subsurf=0))
    return objs


def smoke_mat():
    """A dark plume: a billboard whose opacity comes from stretched noise, fading at edges and top."""
    m = bpy.data.materials.get("smoke")
    if m:
        return m
    m = bpy.data.materials.new("smoke")
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    out = N["Material Output"]
    N.remove(N["Principled BSDF"])
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["UV"], sep.inputs[0])
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 0.45, 1.0)
    L.new(tc.outputs["UV"], mp.inputs["Vector"])
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 4.0
    noise.inputs["Detail"].default_value = 7
    noise.inputs["Roughness"].default_value = 0.6
    L.new(mp.outputs[0], noise.inputs["Vector"])

    def math_node(op, a=None, b=None, c=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L.new(v, n.inputs[i])
        return n.outputs[0]

    def remap(v, a, b):
        n = N.new("ShaderNodeMapRange")
        n.inputs["From Min"].default_value, n.inputs["From Max"].default_value = a, b
        L.new(v, n.inputs["Value"])
        return n.outputs[0]
    # horizontal falloff about a centre line that drifts with height, the plume widening upward
    cx = math_node("MULTIPLY_ADD", sep.outputs[1], 0.28, 0.36)
    dist = math_node("ABSOLUTE", math_node("SUBTRACT", sep.outputs[0], cx))
    wid = math_node("MULTIPLY_ADD", sep.outputs[1], 0.32, 0.09)
    fall = remap(math_node("DIVIDE", dist, wid), 1.0, 0.25)
    top = remap(sep.outputs[1], 1.0, 0.5)
    dens = remap(noise.outputs["Fac"], 0.3, 0.58)
    alpha = math_node("MULTIPLY", math_node("MULTIPLY", math_node("MULTIPLY", fall, top), dens), 0.9)
    # dark grey-brown, lit warm at the base by the fires, fading into the haze above
    grad = _ramp(N, ["#6b4630", "#4c423d", "#6e6168"], [0.0, 0.2, 1.0])
    L.new(sep.outputs[1], grad.inputs[0])
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 0.55
    L.new(grad.outputs[0], em.inputs["Color"])
    tr = N.new("ShaderNodeBsdfTransparent")
    mix = N.new("ShaderNodeMixShader")
    L.new(alpha, mix.inputs[0])
    L.new(tr.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs["Surface"])
    return m


def build_camp():
    """Smoke plumes rising from the Greek camp toward the sea, and the dots of its fires."""
    m = smoke_mat()
    obs = []
    for i, (x, y, h) in enumerate(((-420, 1400, 300), (-160, 1750, 380), (90, 1250, 240), (360, 1900, 420),
                                   (-700, 2100, 340), (620, 1550, 280), (-30, 2300, 460))):
        bm = bmesh.new()
        uv = bm.loops.layers.uv.new("UVMap")
        w = h * 0.6
        vs = [bm.verts.new(c) for c in ((x - w / 2, y, -10), (x + w / 2, y, -10), (x + w / 2, y, h - 10), (x - w / 2, y, h - 10))]
        f = bm.faces.new(vs)
        for loop, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            loop[uv].uv = c
        obs.append(mesh_from_bm(f"smoke{i}", bm, m, smooth_shade=False, subsurf=0))
    fire = principled("campfire", "#ff8a3a", emission=("#ff9a48", 60.0))
    rnd = random.Random(4)
    bm = bmesh.new()
    for i in range(70):
        x, y = rnd.uniform(-900, 800), rnd.uniform(1100, 2300)
        r = rnd.uniform(3.0, 6.0)
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r,
                                   matrix=Matrix.Translation((x, y, plain_z(x, y) + r * 0.3)))
    obs.append(mesh_from_bm("campfires", bm, fire, subsurf=0))
    return obs


def build_sky_and_light(fog=0.0025):
    scene = bpy.context.scene
    world = bpy.data.worlds.new("dusk")
    world.use_nodes = True
    nt = world.node_tree
    N, L = nt.nodes, nt.links
    bg = N["Background"]
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = _ramp(N, ["#f0b26e", "#de8e5c", "#8f7a8e", "#2f4068"], [0.0, 0.1, 0.27, 0.58])
    L.new(sep.outputs[2], ramp.inputs[0])
    dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = SUN_DIR
    L.new(tc.outputs["Generated"], dot.inputs[0])
    glow = N.new("ShaderNodeMapRange")
    glow.inputs["From Min"].default_value, glow.inputs["From Max"].default_value = 0.8, 1.0
    L.new(dot.outputs["Value"], glow.inputs["Value"])
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.5
    L.new(glow.outputs[0], pw.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "ADD"
    mix.inputs[7].default_value = lin("#ffd08a")
    L.new(pw.outputs[0], mix.inputs[0])
    L.new(ramp.outputs[0], mix.inputs[6])
    # the camera sees the dusk gradient; what the sky lends to shadows is a dimmer, cooler blue, so shade
    # reads cold against the warm sun
    lp = N.new("ShaderNodeLightPath")
    sky_light = N.new("ShaderNodeMix"); sky_light.data_type = "RGBA"
    sky_light.name = "sky_light"
    L.new(lp.outputs["Is Camera Ray"], sky_light.inputs[0])
    sky_light.inputs[6].default_value = (*[c * 0.6 for c in lin("#5f82d6")[:3]], 1)
    L.new(mix.outputs[2], sky_light.inputs[7])
    L.new(sky_light.outputs[2], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0
    scene.world = world
    if fog:
        # thin warm air over the court (not a world volume, which would swallow the sky's light in Eevee),
        # so the sun through the gate draws a shaft
        vm = bpy.data.materials.new("air")
        vm.use_nodes = True
        vn = vm.node_tree.nodes
        vn.remove(vn["Principled BSDF"])
        vs = vn.new("ShaderNodeVolumeScatter")
        vs.inputs["Density"].default_value = fog
        vs.inputs["Anisotropy"].default_value = 0.55
        vs.inputs["Color"].default_value = lin("#ffe6cc")
        vm.node_tree.links.new(vs.outputs[0], vn["Material Output"].inputs["Volume"])
        air = box("air", -40, 40, -60, WALL_Y + WALL_T + 30, -0.5, 22, vm)
        air.visible_shadow = False
        for attr, val in (("volumetric_end", 120.0), ("volumetric_tile_size", "4"), ("use_volumetric_shadows", True)):
            if hasattr(scene.eevee, attr):
                setattr(scene.eevee, attr, val)
    sun_d = bpy.data.lights.new("sun", "SUN")
    sun_d.energy, sun_d.angle = 7.0, math.radians(1.2)
    sun_d.color = (1.0, 0.7, 0.42)
    sun = link(bpy.data.objects.new("sun", sun_d))
    sun.rotation_euler = SUN_DIR.to_track_quat("Z", "Y").to_euler()
    # skylight off the walls: a soft cool fill from the city side
    fill_d = bpy.data.lights.new("fill", "AREA")
    # weaker than the sun by a wide margin, and cooler, so shadows read blue against warm sunlit faces
    fill_d.energy, fill_d.size, fill_d.color = 6000, 40, (0.55, 0.64, 1.0)
    fill = link(bpy.data.objects.new("fill", fill_d))
    fill.location = (-15, -70, 45)
    fill.rotation_euler = (Vector((0, 4, 1)) - fill.location).to_track_quat("-Z", "Y").to_euler()
    return sun


def sun_dir(t):
    """Toward the sun at story time t (0 = first shot, 1 = last): it sinks from about 16 degrees to 5."""
    elev = math.radians(16 - 11 * t)
    h = Vector((SUN_DIR.x, SUN_DIR.y, 0)).normalized()
    return (h * math.cos(elev) + Vector((0, 0, math.sin(elev)))).normalized()


def set_time(t):
    """The sun sets over the farewell: golden at the start, lower, redder and dimmer as she walks away."""
    sun = bpy.data.objects["sun"]
    d = sun_dir(t)
    sun.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    sun.data.energy = 7.5 - 2.5 * t
    sun.data.color = (1.0, 0.74 - 0.2 * t, 0.48 - 0.22 * t)
    w = bpy.context.scene.world.node_tree.nodes
    w["Background"].inputs["Strength"].default_value = 1.0 - 0.3 * t


# ---------------------------------------------------------------- the town side and props

def build_town():
    """Houses of the lower town lining the street that runs from the gate up to the citadel."""
    rng = random.Random(17)
    plaster = tone_mat("house_plaster", ["#b88f69", "#cfaa80", "#dcc19b", "#c49a74"], rough=0.92, bump=0.2, wscale=0.9)
    dark = principled("doorway", "#1f1712", rough=1.0)
    beam = principled("beam", "#5b4330", rough=0.8)
    H, B, Dk = Masonry(31), bmesh.new(), bmesh.new()
    for s in (-1, 1):
        y = -12.0
        while y > -44:
            w, d, h = rng.uniform(4.5, 7), rng.uniform(6, 9), rng.uniform(3.3, 5.6)
            xf = s * rng.uniform(3.4, 4.4)                     # the street face
            xa, xb = sorted((xf, xf + s * d))
            t = rng.random()
            H.block((xa, y - w, 0), (xb, y, h), tone=t)
            H.block((xa - 0.15, y - w - 0.15, h), (xb + 0.15, y + 0.15, h + 0.22), tone=t * 0.5)      # roof slab
            if rng.random() < 0.5:                                                                     # parapet
                H.block((xa - 0.15, y - w - 0.15, h + 0.22), (xb + 0.15, y - w + 0.1, h + 0.6), tone=t)
            for k in range(int(w / 0.55)):
                yy = y - 0.3 - k * 0.55
                bm_box(B, None, 0, (min(xf - s * 0.4, xf + s * 0.1), yy - 0.07, h - 0.3),
                       (max(xf - s * 0.4, xf + s * 0.1), yy + 0.07, h - 0.14))
            dy = y - rng.uniform(1.0, w - 2.0)
            bm_box(Dk, None, 0, (min(xf - s * 0.03, xf + s * 0.05), dy - 0.55, 0),
                   (max(xf - s * 0.03, xf + s * 0.05), dy + 0.55, 2.05))
            for k in range(rng.randint(1, 2)):
                wy = y - rng.uniform(0.8, w - 0.8)
                bm_box(Dk, None, 0, (min(xf - s * 0.03, xf + s * 0.05), wy - 0.25, h - 1.25),
                       (max(xf - s * 0.03, xf + s * 0.05), wy + 0.25, h - 0.8))
            y -= w + rng.uniform(0.0, 1.0)
    objs = [H.finish("houses", plaster, bevel=0.06), mesh_from_bm("house_beams", B, beam, smooth_shade=False, subsurf=0),
            mesh_from_bm("openings", Dk, dark, smooth_shade=False, subsurf=0)]
    # the citadel: a stone terrace wall and Priam's palace with a red-columned portico above the town
    M = Masonry(41)
    M.face("x", -48.0, -1, -60, 60, 0, 6.5, course=(0.6, 0.9))
    objs.append(M.finish("terrace", tone_mat("block_stone")))
    objs.append(box("terrace_core", -60, 60, -90, -48 + BLOCK_D, 0, 6.5, stone_mat("wall_stone")))
    objs.append(box("palace", -14, 14, -70, -54, 6.5, 14.5, plaster))
    objs.append(box("palace_roof", -14.6, 14.6, -70.6, -53.4, 14.5, 15.1, principled("roofbeam", "#6a5038", rough=0.85)))
    col = principled("column", "#8a3b2a", rough=0.6)
    for i in range(10):
        x = -13.5 + i * 3
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.36, depth=6.1, location=(x, -51.2, 6.5 + 3.05))
        c = bpy.context.active_object
        c.name = f"column{i}"
        c.data.materials.append(col)
        objs.append(c)
    objs.append(box("portico_roof", -14.5, 14.5, -54, -50.5, 12.6, 13.2, plaster))
    return objs


def amphora(name, at, s, mat):
    prof = [(0.0, 0.0), (0.05, 0.01), (0.09, 0.07), (0.17, 0.3), (0.2, 0.46), (0.18, 0.6), (0.11, 0.72),
            (0.065, 0.8), (0.06, 0.9), (0.08, 0.93), (0.065, 0.95)]
    return lathe(name, [(r * s, z * s) for r, z in prof], mat, seg=24, subsurf=1, center=at[:2])


def build_props():
    clay = principled("terracotta", "#b4683f", rough=0.6)
    objs = []
    rng = random.Random(8)
    tx0, tx1, ty = TOWER
    for i, (x, y) in enumerate(((tx0 + 0.6, ty - 0.35), (tx0 + 1.15, ty - 0.3), (tx0 + 0.9, ty - 0.82),
                                (tx1 - 0.6, ty - 0.4))):
        objs.append(amphora(f"amphora{i}", (x, y), rng.uniform(0.85, 1.1), clay))
    # a stone bench in the fig's shade, against the tower
    B = Masonry(51)
    B.block((tx0 + 2.4, ty - 0.55, 0), (tx0 + 2.7, ty - 0.05, 0.42), tone=0.3)
    B.block((tx0 + 4.4, ty - 0.55, 0), (tx0 + 4.7, ty - 0.05, 0.42), tone=0.4)
    B.block((tx0 + 2.25, ty - 0.62, 0.42), (tx0 + 4.85, ty, 0.55), tone=0.6)
    objs.append(B.finish("bench", tone_mat("block_stone"), bevel=0.02))
    return objs


def build_tufts():
    """Dry grass tufts where paving meets the walls and stairs, and a few in the court's joints."""
    rng = random.Random(23)
    grass = principled("grass", "#8a8a45", rough=0.7, sss=0.1)
    nt = grass.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.8
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    r = _ramp(nt.nodes, ["#6d7436", "#9a9450", "#b8a463"], [0.3, 0.55, 0.75])
    nt.links.new(nz.outputs["Fac"], r.inputs[0])
    nt.links.new(r.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    tx0, tx1, ty = TOWER
    sx0, sx1 = STAIR["x0"] - STAIR["n"] * STAIR["run"] - 2.5, STAIR["x0"]
    spots = []
    for _ in range(140):
        x = rng.uniform(-35, 35)
        if abs(x) < 2.4:
            continue
        if sx0 < x < sx1:
            y = WALL_Y - STAIR["width"] - 0.08
        elif tx0 < x < tx1:
            y = ty - 0.08
        else:
            y = WALL_Y - 0.1
        spots.append((x, y - rng.uniform(0, 0.25)))
    for _ in range(30):
        spots.append((rng.uniform(-12, 12), rng.uniform(-10, 3)))
    bm = bmesh.new()
    for cx, cy in spots:
        k = rng.uniform(0.6, 1.3)
        for _ in range(rng.randint(7, 13)):
            a = rng.uniform(0, 6.28)
            lean = rng.uniform(0.15, 0.6)
            h = rng.uniform(0.12, 0.3) * k
            w = rng.uniform(0.012, 0.02)
            base = Vector((cx + rng.uniform(-0.06, 0.06), cy + rng.uniform(-0.06, 0.06), 0))
            d = Vector((math.cos(a), math.sin(a), 0))
            side = Vector((-d.y, d.x, 0)) * w
            mid = base + d * lean * h * 0.4 + Vector((0, 0, h * 0.6))
            tip = base + d * lean * h + Vector((0, 0, h))
            vs = [bm.verts.new(base - side), bm.verts.new(base + side), bm.verts.new(mid + side * 0.6),
                  bm.verts.new(mid - side * 0.6)]
            t = bm.verts.new(tip)
            bm.faces.new(vs)
            bm.faces.new((vs[3], vs[2], t))
    return [mesh_from_bm("tufts", bm, grass, smooth_shade=False, subsurf=0)]


def build_fig(at=(5.2, 1.0)):
    """The wild fig by the gate: a short thick bole forking low into a broad crown of leaf clumps."""
    bark = principled("fig_bark", "#6b6155", rough=0.8)
    nt = bark.node_tree
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6
    r = _ramp(nt.nodes, ["#57504a", "#8a8072"], [0.35, 0.65])
    nt.links.new(nz.outputs["Fac"], r.inputs[0])
    nt.links.new(r.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    leaf = principled("fig_leaf", "#4d6a2c", rough=0.6, sss=0.2, sss_radius=(0.3, 1.0, 0.2))
    nt = leaf.node_tree
    noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 4
    ramp = _ramp(nt.nodes, ["#3c5522", "#6f8a38"])
    nt.links.new(noise.outputs["Fac"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    rnd = random.Random(11)
    x, y = at
    parts, tips = [], []

    def branch(p, d, length, r, depth):
        q = p + d * length
        mid = p + d * length * 0.5 + Vector((rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15), 0))
        parts.append(tube(f"fig_b{len(parts)}", [tuple(p), tuple(mid), tuple(q)], [r, r * 0.85, r * 0.7], bark, res=6))
        if depth == 0:
            tips.append(q)
            return
        for k in range(3 if depth > 1 else 2):
            nd = (d * 0.6 + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0.2, 0.7)))).normalized()
            branch(q, nd, length * rnd.uniform(0.6, 0.78), r * 0.62, depth - 1)
    branch(Vector((x, y, -0.05)), Vector((-0.2, 0.1, 1)).normalized(), 1.3, 0.3, 3)
    clumps = []
    for i, t in enumerate(tips):
        s = rnd.uniform(0.75, 1.15)
        clumps.append(blob(f"fig_leaves{i}", tuple(t + Vector((0, 0, 0.2))), (0.9 * s, 0.85 * s, 0.6 * s), leaf, 4,
                           lambda q, i=i: q * (1 + 0.18 * math.sin(5 * q.x + i) * math.sin(4 * q.y + 2 * i)
                                               + 0.12 * math.sin(7 * q.z + i))))
    return [join(parts, "fig_trunk")] + clumps


def build_set(fog=0.005):
    # (dust motes were tried and dropped: lit specks against shade or sky read as snow or stars)
    objs = (build_walls() + build_stairs() + build_ground() + build_camp() + build_town() + build_props()
            + build_tufts() + build_fig())
    sun = build_sky_and_light(fog)
    return objs, sun


def setup_render(scene, samples=48, res=(1920, 1080)):
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = samples
    scene.eevee.use_raytracing = True
    scene.eevee.use_shadows = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.fps = 24


def setup_cycles(scene, samples=128, res=(1920, 1080)):
    """Path-traced: soft shadows, bounce light between walls and faces, true shafts in the court's haze."""
    setup_render(scene, samples, res)
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    c = scene.cycles
    c.device = "GPU"
    c.samples = samples
    c.use_adaptive_sampling, c.adaptive_threshold = True, 0.02
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 6, 3, 3
    c.transmission_bounces, c.volume_bounces, c.transparent_max_bounces = 4, 0, 8
    c.volume_step_rate, c.volume_max_steps = 4.0, 256
    c.caustics_reflective = c.caustics_refractive = False
    c.blur_glossy = 1.0
    # character lights shape the faces; they should not glow in the haze
    for ob in bpy.data.objects:
        if ob.type == "LIGHT" and ob.name.startswith("shot_"):
            ob.visible_volume_scatter = False


if __name__ == "__main__":
    import time
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 32
    fog = float(argv[argv.index("--fog") + 1]) if "--fog" in argv else 0.005
    scene = reset()
    t = time.time()
    build_set(fog)
    print("SET built in", round(time.time() - t, 1), "s")
    setup_render(scene, samples)
    cd = bpy.data.cameras.new("cam")
    cd.clip_start, cd.clip_end = 0.05, 9000
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    out = os.path.join(ROOT, "renders", "set")
    os.makedirs(out, exist_ok=True)
    views = {"wide": (30, (-6.5, -10.0, 2.8), (0.5, 5.0, 3.8)),
             "gate": (28, (2.0, -6.0, 1.4), (0.0, 12.0, 3.0)),
             "stairs": (30, (3.5, 0.5, 1.6), (-7.0, 5.0, 3.6)),
             "town": (28, (0.6, 4.8, 1.7), (0.0, -30.0, 4.0))}
    for name, (lens, loc, aim) in views.items():
        cd.lens = lens
        cam.location = loc
        cam.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(out, f"set_{name}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print("RENDER", name, round(time.time() - t, 1), "s")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "set.blend"))
