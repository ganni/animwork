"""What moves in Troy besides the three of them: the wind (wind.py) in the veil, cloak, plume, leaves and grass, washing on a
line, a fire, dust in the light, birds, a guard on the wall and people going about their evening.

build() is called when the shot has been animated, so the cloth knows which way its wearer stands.
"""
import bpy, math, os
import numpy as np
from mathutils import Matrix, Vector
import anim, city, lib, sky
import sculpt_shot as SS
import set as stage
import wind
from lib import lin, principled

INTO = math.radians(205)                                    # as in acting.py: into the frame, and to its right
AHEAD = Vector((math.cos(INTO), math.sin(INTO), 0))
RIGHT = Vector((AHEAD.y, -AHEAD.x, 0))
BLOWS = (RIGHT * 0.93 - AHEAD * 0.36).normalized()          # across the frame and a little toward us
CACHE = os.path.join(anim.ROOT, "renders", "real", "cache")


def polar(az, d):
    return city.polar(az, d).to_3d()


def sstep(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Nodes:
    """A few words for wiring sums in a node tree."""

    def __init__(self, tree):
        self.t, self.N, self.L = tree, tree.nodes, tree.links

    def new(self, kind, **inputs):
        n = self.N.new(kind)
        for k, v in inputs.items():
            self.put(v, n.inputs[k.replace("_", " ")])
        return n

    def put(self, v, sock):
        if isinstance(v, bpy.types.NodeSocket):
            self.L.new(v, sock)
        else:
            sock.default_value = v

    def math(self, op, *a):
        n = self.N.new("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate(a):
            self.put(v, n.inputs[i])
        return n.outputs[0]

    def remap(self, v, a, b, lo=0.0, hi=1.0):
        n = self.N.new("ShaderNodeMapRange")
        n.interpolation_type = "SMOOTHSTEP"
        for i, x in enumerate((v, a, b, lo, hi)):
            self.put(x, n.inputs[i])
        return n.outputs[0]

    def keyed(self, values, first):
        """A number that takes these values on consecutive frames."""
        n = self.N.new("ShaderNodeValue")
        for i, v in enumerate(values):
            n.outputs[0].default_value = float(v)
            n.outputs[0].keyframe_insert("default_value", frame=first + i)
        return n.outputs[0]


# ---------------------------------------------------------------- the wind in cloth and hair

def tilt(rig, first, last):
    """For every frame, how much farther along each axis of the resting head a hanging thing falls because the head is
    not upright."""
    s, down = bpy.context.scene, Vector((0, 0, -1))
    D = []
    for f in range(1, last + 1):
        s.frame_set(f)
        D.append(SS.head_matrix(rig).to_3x3().normalized().inverted() @ down - down)
    s.frame_set(1)
    return np.array([D[0]] * (1 - first) + D)


def wind_group(shot, first, last):
    """Moves every point along its own `lean` with the strength of the wind, along its `ripple` as waves run by, and by
    its `drop` (Andromache's loose locks) so that it hangs straight down however she holds her head."""
    ng = bpy.data.node_groups.new("wind", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    q = Nodes(ng)
    fr = np.arange(first, last + 1)
    G, P = q.keyed(wind.gust(shot, fr), first), q.keyed(wind.phase(shot, fr), first)

    def attr(name, kind):
        n = q.N.new("GeometryNodeInputNamedAttribute")
        n.data_type = kind
        n.inputs["Name"].default_value = name
        return n.outputs["Attribute"]

    def scaled(v, k):
        n = q.N.new("ShaderNodeVectorMath")
        n.operation = "SCALE"
        q.put(v, n.inputs[0])
        q.put(k, n.inputs["Scale"])
        return n.outputs[0]
    ph = attr("wave", "FLOAT")
    s = q.math("ADD", q.math("SINE", q.math("SUBTRACT", ph, P)),
               q.math("MULTIPLY", 0.45, q.math("SINE", q.math("ADD", q.math("MULTIPLY", ph, 1.73), q.math("MULTIPLY", P, -1.6)))))
    add = q.N.new("ShaderNodeVectorMath")
    q.put(scaled(attr("lean", "FLOAT_VECTOR"), G), add.inputs[0])
    q.put(scaled(attr("ripple", "FLOAT_VECTOR"), q.math("MULTIPLY", s, q.math("ADD", G, 0.25))), add.inputs[1])
    fall = q.N.new("ShaderNodeCombineXYZ")
    for i, v in enumerate(tilt(bpy.data.objects["and_rig"], first, last).T):
        q.put(q.keyed(v, first), fall.inputs[i])
    both = q.N.new("ShaderNodeVectorMath")
    q.put(add.outputs[0], both.inputs[0])
    q.put(scaled(fall.outputs[0], attr("drop", "FLOAT")), both.inputs[1])
    sp = q.N.new("GeometryNodeSetPosition")
    q.put(q.N.new("NodeGroupInput").outputs[0], sp.inputs["Geometry"])
    q.put(both.outputs[0], sp.inputs["Offset"])
    q.put(sp.outputs[0], q.N.new("NodeGroupOutput").inputs[0])
    return ng


def points(ob):
    n = len(ob.data.points if ob.type == "CURVES" else ob.data.vertices)
    co = np.empty(n * 3, np.float32)
    if ob.type == "CURVES":
        ob.data.position_data.foreach_get("vector", co)
    else:
        ob.data.vertices.foreach_get("co", co)
    return co.reshape(-1, 3).astype(float)


def blow(ob, ng, lean, ripple, wave):
    """Give ob its movement: lean and ripple are world vectors in metres for each point, wave the place along the ripples."""
    R = np.array(ob.matrix_world.to_3x3().normalized())     # rows of v @ R are R^T v: from the world into the object
    for name, v in (("lean", lean), ("ripple", ripple)):
        a = ob.data.attributes.new(name, "FLOAT_VECTOR", "POINT")
        a.data.foreach_set("vector", (np.broadcast_to(v, (len(wave), 3)) @ R).astype(np.float32).ravel())
    ob.data.attributes.new("wave", "FLOAT", "POINT").data.foreach_set("value", np.asarray(wave, np.float32))
    m = ob.modifiers.new("wind", "NODES")
    m.node_group = ng
    # after the pose and the falling cloth, before it is thickened and smoothed
    at = max((i for i, o in enumerate(ob.modifiers) if o.type in ("ARMATURE", "CORRECTIVE_SMOOTH", "CLOTH")), default=-1)
    ob.modifiers.move(len(ob.modifiers) - 1, at + 1)


def garment(ob, ng, weight, lean, ripple, k, across=5.0):
    """Cloth hanging on a body: it may lift off it and flutter, but is never blown into it."""
    p = points(ob)
    out = np.stack([p[:, 0], p[:, 1], np.zeros(len(p))], 1)
    out /= np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-6)
    out = out @ np.array(ob.matrix_world.to_3x3().normalized()).T
    W = np.array(BLOWS)
    free = sstep(-0.1, 0.7, out @ W)[:, None]
    w = weight(p)[:, None]
    away = W * free + out * 0.25 * (1 - free)
    blow(ob, ng, (away + (0, 0, 0.18)) * w * lean * (0.25 + 0.75 * free), away * w * ripple, k * (2.0 - p[:, 2]) + across * p[:, 0] + 3 * p[:, 1])


def cloth_and_hair(ng):
    O = bpy.data.objects
    veil = O.get("andx_veil")
    if veil:
        garment(veil, ng, lambda p: np.clip((1.60 - p[:, 2]) / 0.75, 0, 1) ** 1.25, 0.13, 0.030, 15)
    garment(O["andx_chiton"], ng, lambda p: np.clip((0.62 - p[:, 2]) / 0.55, 0, 1) ** 1.5, 0.05, 0.012, 14, 11)
    garment(O["hec_cloak"], ng, lambda p: np.clip((1.40 - p[:, 2]) / 1.1, 0, 1) ** 1.4, 0.16, 0.040, 9)
    garment(O["hec_skirt"], ng, lambda p: np.clip((0.95 - p[:, 2]) / 0.35, 0, 1) ** 1.5, 0.025, 0.008, 20, 16)
    plume, helm = O.get("hecx_plume") or O["hec_plume"], O.get("hecx_helmet") or O["hec_helmet"]
    p = points(plume)
    mid = sum((Vector(b) for b in helm.bound_box), Vector()) / 8
    r = np.linalg.norm(p - np.array(plume.matrix_world.inverted() @ helm.matrix_world @ mid), axis=1)
    w = sstep(0.16, 0.42, r)[:, None]
    blow(plume, ng, (np.array(BLOWS) + (0, 0, 0.5)) * w * 0.035, (np.array(BLOWS) * 0.6 + (0, 0, 0.8)) * w * 0.012, 26 * r + 30 * p[:, 0])
    wisps = O.get("andx_wisps")
    if wisps:
        k = len(wisps.data.points) // len(wisps.data.curves)
        u = np.tile(np.linspace(0, 1, k), len(wisps.data.curves))
        w = (u ** 1.6)[:, None]
        p = points(wisps)
        blow(wisps, ng, np.array(BLOWS) * w * 0.012, (np.array(BLOWS) + np.array(AHEAD) * 0.5) * w * 0.005, 3.5 * u + 25 * p[:, 0])
        drop = np.repeat(p[::k, 2], k) - p[:, 2]
        wisps.data.attributes.new("drop", "FLOAT", "POINT").data.foreach_set("value", (0.8 * np.maximum(drop, 0)).astype(np.float32))


# ---------------------------------------------------------------- leaves and grass

def rustling(m, shot, n, sway, flutter, grass=False):
    """Leaves move in the material itself: cheap, however many there are."""
    q = Nodes(m.node_tree)
    pos = q.N.new("ShaderNodeNewGeometry").outputs["Position"]
    fr = np.arange(1, n + 1)
    G, P = q.keyed(wind.gust(shot, fr), 1), q.keyed(wind.phase(shot, fr), 1)

    def noise(scale, rate):
        t = q.N.new("ShaderNodeTexNoise")
        t.noise_dimensions = "4D"
        q.put(pos, t.inputs["Vector"])
        q.put(q.math("MULTIPLY", P, rate), t.inputs["W"])
        t.inputs["Scale"].default_value, t.inputs["Detail"].default_value = scale, 1.0
        return q.math("SUBTRACT", t.outputs[0], 0.42)
    k = q.math("ADD", q.math("MULTIPLY", noise(0.45, 0.35), sway * 2), q.math("MULTIPLY", noise(7.0, 0.6), flutter * 2))
    k = q.math("MULTIPLY", k, q.math("ADD", G, 0.2))
    if grass:
        z = q.N.new("ShaderNodeSeparateXYZ")
        q.put(pos, z.inputs[0])
        k = q.math("MULTIPLY", k, q.math("MULTIPLY", z.outputs[2], 5.0))
    v = q.N.new("ShaderNodeVectorMath")
    v.operation = "SCALE"
    v.inputs[0].default_value = BLOWS + Vector((0, 0, 0.0 if grass else 0.25))
    q.put(k, v.inputs["Scale"])
    d = q.N.new("ShaderNodeVectorDisplacement")
    d.space = "WORLD"
    d.inputs["Midlevel"].default_value = 0.0
    q.put(v.outputs[0], d.inputs["Vector"])
    out = next(o for o in q.N if o.type == "OUTPUT_MATERIAL" and o.is_active_output)
    q.put(d.outputs[0], out.inputs["Displacement"])
    m.displacement_method = "DISPLACEMENT"
    m.max_vertex_displacement = 0.3


# ---------------------------------------------------------------- washing, fire, dust

def washing(ng):
    """Dyed wool drying on a line between two poles, in front of the house on the left."""
    a, b = polar(227.5, 22.5), polar(219.3, 20.8)
    wood, r = bpy.data.materials["beam"], np.random.default_rng(4)
    for i, p in enumerate((a, b)):
        lib.tube(f"line_pole{i}", [(p.x, p.y, 0), (p.x + 0.03, p.y, 1.2), (p.x, p.y, 2.45)], [0.05, 0.045, 0.035], wood, res=3)
    top = lambda t: a.lerp(b, t) + Vector((0, 0, 2.38 - 0.5 * t * (1 - t)))
    lib.tube("line_rope", [tuple(top(t)) for t in (0, 0.25, 0.5, 0.75, 1)], [0.012] * 5, principled("line_rope", "#8d7a5a", rough=0.95), res=4)
    ln = (b - a).length
    d = (b - a).normalized()
    # the wind crosses the line: its share square to the cloth is what lifts it
    nrm = Vector((-d.y, d.x, 0))
    nrm = nrm if nrm.dot(BLOWS) > 0 else -nrm
    for i, (t0, wide, long, col) in enumerate(((0.05, 0.85, 1.25, "#b98a35"), (0.34, 1.0, 1.05, "#d9ccb0"), (0.68, 0.8, 1.3, "#7a2a26"))):
        nu, nv = 26, 30
        U, H = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij")
        T = t0 + U * wide / ln
        base = np.array([top(t) for t in T[:, 0]])[:, None, :] + H[..., None] * np.array((0, 0, -long))
        fold = 0.035 * np.sin(U * 19 + i) * (0.4 + H) + 0.03 * np.sin(U * 7 + 2 * i)
        V = (base + fold[..., None] * np.array(nrm)).reshape(-1, 3)
        F = [(x * nv + y, x * nv + y + 1, (x + 1) * nv + y + 1, (x + 1) * nv + y) for x in range(nu - 1) for y in range(nv - 1)]
        me = bpy.data.meshes.new(f"washing{i}")
        me.from_pydata(V.tolist(), [], F)
        me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
        m = principled(f"washing{i}", col, rough=0.9)
        me.materials.append(m)
        ob = lib.link(bpy.data.objects.new(f"washing{i}", me))
        h = H.reshape(-1)
        w = (h ** 1.4)[:, None]
        blow(ob, ng, (np.array(nrm) + np.array((0, 0, 0.45)) * w) * w * 0.42, np.array(nrm) * w * 0.075, 5.5 * h + 3.0 * U.reshape(-1) + i * 1.9)


def card(name, at, w, h, mat):
    """An upright picture facing the meeting place, standing on `at`."""
    d = (city.EYE.xy - at.xy).normalized()
    s, z = Vector((-d.y, d.x, 0)) * w / 2, Vector((0, 0, h))
    me = bpy.data.meshes.new(name)
    me.from_pydata([at - s, at + s, at + s + z, at - s + z], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l.uv = c
    me.materials.append(mat)
    ob = lib.link(bpy.data.objects.new(name, me))
    ob.visible_shadow = False
    return ob


def see_through(name):
    """A glowing, partly clear material: (its node words, u, v, function to finish it with colour, strength and alpha)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    q = Nodes(m.node_tree)
    q.N.remove(q.N["Principled BSDF"])
    uv = q.N.new("ShaderNodeSeparateXYZ")
    q.put(q.N.new("ShaderNodeTexCoord").outputs["UV"], uv.inputs[0])

    def finish(color, strength, alpha):
        em, mx = q.N.new("ShaderNodeEmission"), q.N.new("ShaderNodeMixShader")
        q.put(color, em.inputs["Color"])
        q.put(strength, em.inputs["Strength"])
        q.put(alpha, mx.inputs[0])
        q.put(q.N.new("ShaderNodeBsdfTransparent").outputs[0], mx.inputs[1])
        q.put(em.outputs[0], mx.inputs[2])
        q.put(mx.outputs[0], q.N["Material Output"].inputs["Surface"])
        return m
    return q, uv.outputs[0], uv.outputs[1], finish


def flicker(f, seed=0.0):
    f = np.asarray(f, float)
    return 1 + 0.16 * np.sin(f * 0.83 + seed) + 0.11 * np.sin(f * 1.71 + 2 * seed) + 0.08 * np.sin(f * 2.9 + 1)


def fire(shot, n):
    """A bowl of fire on a tripod, lit for the watch at the foot of the wall on the left."""
    at = polar(228.0, 13.5)
    iron = principled("brazier", "#2b2320", rough=0.6, metal=0.7)
    B = city.Bag(9)
    M = Matrix.Translation(at)
    B.lathe(M, [(0.04, 0.78), (0.2, 0.82), (0.3, 0.92), (0.33, 1.02), (0.30, 1.02), (0.2, 0.9)], 18)
    B.finish("brazier", iron, smooth=True)
    for k in range(3):
        a = 2.1 * k + 0.4
        o = Vector((math.cos(a), math.sin(a), 0))
        lib.tube(f"brazier_leg{k}", [tuple(at + o * 0.36), tuple(at + o * 0.2 + Vector((0, 0, 0.45))), tuple(at + o * 0.26 + Vector((0, 0, 0.95)))],
                 [0.018, 0.016, 0.016], iron, res=4)
    fr = np.arange(1, n + 1)
    for k, (w, h, dx, spd) in enumerate(((0.62, 0.95, 0.0, 1.0), (0.42, 0.68, 0.09, 1.25))):
        q, u, v, finish = see_through(f"flame{k}")
        t = q.keyed(fr / 24 * spd + k * 5, 1)
        vec = q.N.new("ShaderNodeCombineXYZ")
        q.put(q.math("MULTIPLY", u, 2.6), vec.inputs[0])
        q.put(q.math("SUBTRACT", q.math("MULTIPLY", v, 1.9), q.math("MULTIPLY", t, 1.7)), vec.inputs[1])
        q.put(q.math("MULTIPLY", t, 0.5), vec.inputs[2])
        nz = q.new("ShaderNodeTexNoise", Vector=vec.outputs[0], Scale=2.0, Detail=3.0)
        bend = q.keyed(0.10 + 0.22 * wind.gust(shot, fr), 1)            # it leans over in the wind
        mid = q.math("ADD", 0.36, q.math("MULTIPLY", bend, q.math("POWER", v, 1.5)))
        x = q.math("SUBTRACT", u, mid)
        x = q.math("ABSOLUTE", q.math("ADD", x, q.math("MULTIPLY", q.math("SUBTRACT", nz.outputs[0], 0.5), q.math("MULTIPLY", v, 0.75))))
        wid = q.math("MULTIPLY", 0.27, q.math("POWER", q.math("MAXIMUM", q.math("SUBTRACT", 1.0, v), 0.0), 0.75))
        heat = q.math("SUBTRACT", 1.0, q.math("DIVIDE", x, q.math("MAXIMUM", wid, 0.001)))
        heat = q.math("SUBTRACT", heat, q.math("MULTIPLY", q.math("SUBTRACT", nz.outputs[0], 0.42), q.math("MULTIPLY", v, 3.0)))
        rp = stage._ramp(q.N, [(0.9, 0.09, 0.008, 1), (3.4, 0.75, 0.06, 1), (7.0, 3.0, 0.55, 1)], [0.0, 0.35, 0.85])
        q.put(heat, rp.inputs[0])
        alpha = q.math("MULTIPLY", q.remap(heat, 0.0, 0.3), q.math("MULTIPLY", q.remap(v, 0.0, 0.06), 0.9))
        toward = (city.EYE - at).normalized()
        card(f"flame{k}", at + RIGHT * dx + toward * 0.05 * k + Vector((0, 0, 0.93)), w, h, finish(rp.outputs[0], 1.0, alpha))
    ld = bpy.data.lights.new("fire", "POINT")
    ld.color, ld.shadow_soft_size, ld.use_shadow = (1.0, 0.42, 0.12), 0.25, False
    lo = lib.link(bpy.data.objects.new("fire", ld))
    lo.location = at + Vector((0, 0, 1.45))
    for f, k in zip(fr, flicker(fr)):
        ld.energy = 170 * float(k)
        ld.keyframe_insert("energy", frame=int(f))


def lamps(n):
    """The oil lamps behind the windows waver, each in its own time."""
    m = bpy.data.materials["troy_lamp"]
    q = Nodes(m.node_tree)
    t = next(x for x in q.N if x.type == "TEX_NOISE")
    t.noise_dimensions = "4D"
    q.put(q.keyed(np.arange(1, n + 1) * 0.045, 1), t.inputs["W"])


def dust(shot, n):
    """Low veils of dust the wind lifts off the square."""
    fr = np.arange(1, n + 1)
    run = wind.phase(shot, fr)
    g = wind.gust(shot, fr)
    for k, (az, d, w, h, a) in enumerate(((205, 17, 26, 2.6, 0.34), (204, 11.5, 18, 1.3, 0.22), (203, 27, 34, 4.0, 0.34))):
        q, u, v, finish = see_through(f"dust_smoke{k}")
        vec = q.N.new("ShaderNodeCombineXYZ")
        q.put(q.math("SUBTRACT", q.math("MULTIPLY", u, w / h * 0.42), q.keyed(run * 0.16 + k * 3, 1)), vec.inputs[0])
        q.put(q.math("MULTIPLY", v, 1.1), vec.inputs[1])
        q.put(q.keyed(fr / 24 * 0.12 + k, 1), vec.inputs[2])
        nz = q.new("ShaderNodeTexNoise", Vector=vec.outputs[0], Scale=1.6, Detail=5.0)
        thick = q.remap(nz.outputs[0], 0.46, 0.75)
        side = q.math("MULTIPLY", q.remap(u, 0.0, 0.18), q.remap(u, 1.0, 0.82))
        up = q.math("MULTIPLY", q.remap(v, 0.0, 0.3), q.remap(v, 1.0, 0.25))
        alpha = q.math("MULTIPLY", q.math("MULTIPLY", thick, side), q.math("MULTIPLY", up, q.keyed(a * (0.35 + 0.65 * g), 1)))
        p = polar(az, d)
        # brighter on the right, where the sun stands
        rp = stage._ramp(q.N, [(*(sky.horizon(x) * 0.8), 1) for x in (30, 14, 5, 12)], [0.0, 0.4, 0.72, 1.0])
        q.put(u, rp.inputs[0])
        card(f"dust_smoke{k}", Vector((p.x, p.y, -0.02)), w, h, finish(rp.outputs[0], 1.0, alpha))


# ---------------------------------------------------------------- motes and birds: every point of every frame worked out here

def played(name, faces, X, mat):
    """A mesh that takes the positions X (frames, points, 3) from frame 1 on, read from a point cache file."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name + ".pc2")
    with open(path, "wb") as fh:
        fh.write(b"POINTCACHE2\0" + np.array([1, X.shape[1]], "<i4").tobytes() + np.array([1, 1], "<f4").tobytes()
                 + np.array([X.shape[0]], "<i4").tobytes() + X.astype("<f4").tobytes())
    me = bpy.data.meshes.new(name)
    me.from_pydata(X[0].tolist(), [], faces)
    me.materials.append(mat)
    ob = lib.link(bpy.data.objects.new(name, me))
    m = ob.modifiers.new("play", "MESH_CACHE")
    m.cache_format, m.filepath, m.frame_start = "PC2", path, 1
    ob.visible_shadow = False
    return ob


def motes(shot, n, at):
    """Specks in the air round them, alight when we look toward the sun."""
    r = np.random.default_rng(shot)
    k = 420
    box = np.array((5.0, 5.0, 2.6))
    p0 = r.random((k, 3)) * box
    fr = np.arange(1, n + 1)
    go = np.concatenate([[0], np.cumsum(0.08 + 0.42 * wind.gust(shot, fr))[:-1]]) / 24
    t = fr[:, None] / 24
    ph = r.uniform(0, 6.28, (3, k))
    own = 0.7 + 0.6 * r.random(k)
    P = p0[None] + (go[:, None] * own)[..., None] * np.array(BLOWS)
    P[..., 2] += 0.05 * np.sin(t * 0.9 + ph[0]) + 0.02 * np.sin(t * 2.3 + ph[1])
    P[..., 0] += 0.04 * np.sin(t * 0.7 + ph[2])
    P = P % box + np.array((at[0], at[1], 0.15)) - np.array((2.5, 2.5, 0))
    size = (0.0007 + 0.0014 * r.random(k) ** 2)[None, :, None, None]
    O = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
    X = (P[:, :, None] + O * size).reshape(n, -1, 3)
    F = [tuple(6 * i + j for j in f) for i in range(k) for f in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
    m = bpy.data.materials.new("motes")
    m.use_nodes = True
    q = Nodes(m.node_tree)
    q.N.remove(q.N["Principled BSDF"])
    dot = q.N.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = -Vector(SUN)
    q.put(q.N.new("ShaderNodeNewGeometry").outputs["Incoming"], dot.inputs[0])
    ang = q.math("ARCCOSINE", q.math("MINIMUM", dot.outputs["Value"], 0.99999))
    s = q.math("EXPONENT", q.math("MULTIPLY", ang, -5.5))
    em, mx = q.new("ShaderNodeEmission", Color=(1.0, 0.62, 0.30, 1), Strength=q.math("MULTIPLY", s, 2.6)), q.N.new("ShaderNodeMixShader")
    # away from the sun they are not bright enough to see, and below the horizon there is only dark ground behind them
    level = q.N.new("ShaderNodeSeparateXYZ")
    q.put(q.N.new("ShaderNodeNewGeometry").outputs["Incoming"], level.inputs[0])
    q.put(q.math("MULTIPLY", q.remap(s, 0.03, 0.25), q.remap(level.outputs[2], 0.12, -0.02)), mx.inputs[0])
    q.put(q.N.new("ShaderNodeBsdfTransparent").outputs[0], mx.inputs[1])
    q.put(em.outputs[0], mx.inputs[2])
    q.put(mx.outputs[0], q.N["Material Output"].inputs["Surface"])
    m.surface_render_method = "BLENDED"
    return played(f"motes{shot}", F, X, m)


def birds(shot, n):
    """Jackdaws turning over the citadel before they roost, and a few swifts cutting low over the roofs."""
    r = np.random.default_rng(40 + shot)
    t = np.arange(n) / 24.0
    # one bird, 1 m across, flying along +x: beak, tail, and wings with an elbow
    B = np.array([(0.24, 0, 0), (0, 0, 0.04), (-0.13, 0, 0.0), (-0.3, 0.06, 0), (-0.3, -0.06, 0), (0.06, 0.22, 0), (-0.12, 0.2, 0),
                  (-0.02, 0.5, 0), (0.06, -0.22, 0), (-0.12, -0.2, 0), (-0.02, -0.5, 0)], float)
    F1 = [(0, 5, 6, 1), (1, 6, 2), (5, 7, 6), (0, 1, 9, 8), (1, 2, 9), (8, 9, 10), (2, 3, 4)]
    X, F = [], []

    def fly(path, span, beat, glide):
        """path(t) -> (n, 3)."""
        P, Q = path(t), path(t + 0.04)
        d = Q - P
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        side = np.cross((0, 0, 1.0), d)
        side /= np.linalg.norm(side, axis=1, keepdims=True)
        turn = np.cross(d[:, :2], np.roll(d, -3, 0)[:, :2])                 # they bank into the turn
        turn[-3:] = turn[-4]
        up = np.cross(d, side)
        roll = np.clip(turn * 9, -0.9, 0.9)[:, None]
        side, up = side * np.cos(roll) + up * np.sin(roll), up * np.cos(roll) - side * np.sin(roll)
        ph = r.uniform(0, 6.28)
        on = sstep(-0.3, 0.3, np.sin(t * 0.9 + ph) + glide)
        a = on * np.sin(2 * math.pi * beat * t + ph) * 0.75 + 0.12
        y = np.abs(B[:, 1])
        z = B[:, 2] + a[:, None] * np.where(y > 0.3, 0.42, y * 0.8)
        F.extend(tuple(len(X) * 11 + i for i in f) for f in F1)
        X.append(P[:, None] + span * (B[:, 0, None] * d[:, None] + B[:, 1, None] * side[:, None] + z[..., None] * up[:, None]))
    c = polar(200.5, 118)
    for k in range(19):
        R, a0, h, v = r.uniform(7, 19), r.normal(0, 0.55), r.uniform(-3.5, 3.5), r.uniform(8.0, 9.5)
        ox, oy = r.normal(0, 3, 2)
        fly(lambda s, R=R, a0=a0, h=h, v=v, ox=ox, oy=oy: np.stack(
            [c.x + ox + R * np.cos(a0 + 2.2 + s * v / 14), c.y + oy + R * np.sin(a0 + 2.2 + s * v / 14), 26 + h + 1.5 * np.sin(s * 0.8 + a0 * 5)], 1),
            r.uniform(0.8, 1.0), r.uniform(3.6, 4.4), 0.35)
    for k in range(5):
        a, b = polar(222 - 2.2 * k, 60 + 4 * k), polar(186 + 1.5 * k, 48 + 5 * k)
        t0, z0 = r.uniform(-1.0, 0.8) - 0.5 * (k % 2), r.uniform(12, 18)
        d = (b - a).normalized()
        fly(lambda s, a=a, d=d, t0=t0, z0=z0, k=k: np.stack(
            [a.x + d.x * 13 * (s + t0) - d.y * 3 * np.sin(s * 1.1 + k), a.y + d.y * 13 * (s + t0) + d.x * 3 * np.sin(s * 1.1 + k),
             z0 + 2.2 * np.sin(s * 1.3 + k)], 1), 0.42, 7.5, 0.1)
    m = bpy.data.materials.new("bird")                      # against the light: dark, with the evening in between
    m.use_nodes = True
    q = Nodes(m.node_tree)
    q.put(q.new("ShaderNodeEmission", Color=(0.16, 0.085, 0.075, 1)).outputs[0], q.N["Material Output"].inputs["Surface"])
    return played(f"birds{shot}", F, np.stack(X, 1).reshape(n, -1, 3), m)


# ---------------------------------------------------------------- the people

def person(kinds, kind, at, toward, first=0, hold=1, size=1.0):
    """Put a baked figure (crowd.py) at `at`, facing or walking `toward`. hold: film frames for each of its phases."""
    src = kinds["crowd_" + kind]
    ob = lib.link(bpy.data.objects.new("folk_" + kind, src.data))
    d = Vector(toward).normalized()
    ob.matrix_world = Matrix.Translation(at) @ Matrix.Rotation(math.atan2(d.x, -d.y), 4, "Z") @ Matrix.Scale(size, 4)
    N, travel = src["phases"], src["travel"]
    ng = bpy.data.node_groups.new("phase", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    q = Nodes(ng)
    f = q.N.new("GeometryNodeInputSceneTime").outputs["Frame"]
    k = q.math("FLOOR", q.math("DIVIDE", q.math("ADD", f, float(first)), float(hold)))
    # a walk goes round; a stance goes to its end and back
    k = q.math("FLOORED_MODULO", k, float(N)) if travel else q.math("PINGPONG", k, float(N - 1))
    at_ = q.N.new("GeometryNodeInputNamedAttribute")
    at_.data_type = "INT"
    at_.inputs["Name"].default_value = "phase"
    away = q.math("GREATER_THAN", q.math("ABSOLUTE", q.math("SUBTRACT", at_.outputs["Attribute"], k)), 0.5)
    de = q.N.new("GeometryNodeDeleteGeometry")
    de.domain = "FACE"
    q.put(q.N.new("NodeGroupInput").outputs[0], de.inputs["Geometry"])
    q.put(away, de.inputs["Selection"])
    mv = q.N.new("ShaderNodeCombineXYZ")
    q.put(q.math("MULTIPLY", f, -travel), mv.inputs[1])
    tr = q.N.new("GeometryNodeTransform")
    q.put(de.outputs[0], tr.inputs["Geometry"])
    q.put(mv.outputs[0], tr.inputs["Translation"])
    q.put(tr.outputs[0], q.N.new("NodeGroupOutput").inputs[0])
    ob.modifiers.new("phase", "NODES").node_group = ng
    ob.visible_shadow = at.z < 3        # up on the wall, with the sun this low, a guard's shadow strode across the square
    return ob


def on_the_wall(az):
    """Where the wall walk is seen in this direction, and which way it runs there (south along it)."""
    P = city.along(city.WALL, 1.0)
    a = np.degrees(np.arctan2(P[:, 1] - city.EYE.y, P[:, 0] - city.EYE.x)) % 360
    i = int(np.argmin(np.abs(a - az)))
    d = P[min(i + 3, len(P) - 1)] - P[max(i - 3, 0)]
    d /= np.hypot(*d)
    return Vector((*P[i], city.ground(*P[i]) + stage.WALL_H)), Vector((*d, 0))


def folk(shot, n):
    with bpy.data.libraries.load(os.path.join(anim.ROOT, "crowd.blend")) as (src, dst):
        dst.objects = list(src.objects)
    K = {o.name: o for o in dst.objects}
    up = Vector((0, 0, 1))
    # a guard on his round passes under the sun as the boy changes hands
    p, d = on_the_wall(194.0)
    meet = 78 if shot == 10 else 60
    # (they stand a step higher and a little larger than life, or the battlements would swallow them)
    person(K, "guard_walk", p - d * K["crowd_guard_walk"]["travel"] * 1.2 * meet + Vector((-d.y, d.x, 0)) * 0.7 + up * 0.6, d, size=1.2)
    for i in (1, 2):                                                # and one keeps watch on each of the nearer towers
        t, h = city.TOWERS[i]
        person(K, "guard_stand", t + up * (h + 1.75), RIGHT * (0.8 if i == 1 else -0.6) - AHEAD, first=20 * i, hold=3, size=1.2)
    # a woman brings water home past the well
    a, b = (polar(226.2, 19.6), polar(213.0, 22.0)) if shot == 10 else (polar(221.0, 21.0), polar(203.0, 24.0))
    person(K, "jar_walk", a + up * 0.045, b - a, first=7)
    # two others have stopped to talk behind the yard wall, against the light
    a = polar(191.6, 24.5)
    person(K, "nurse_stand", a + up * 0.05, RIGHT - AHEAD * 0.4, hold=3)
    person(K, "woman_stand", a + RIGHT * 0.78 + AHEAD * 0.2 + up * 0.05, -RIGHT - AHEAD * 0.15, first=31, hold=3)
    return {m for o in K.values() for m in o.data.materials if m}


# ---------------------------------------------------------------- everything

SUN = (0, 0, 1)


def build(shot, n, sun, spot, first=1):
    """All of it, for a shot of n frames. first: the frame the cloth starts to fall."""
    global SUN
    SUN = tuple(sun)
    M = bpy.data.materials
    ng = wind_group(shot, first, n)
    cloth_and_hair(ng)
    birds(shot, n)
    old = set(M)
    washing(ng)
    fresh = set(M) - old
    fresh |= folk(shot, n)
    motes(shot, n, spot)
    fire(shot, n)
    fresh.add(M["brazier"])
    dust(shot, n)
    lamps(n)
    rustling(M["troy_leaf"], shot, n, 0.09, 0.035)
    rustling(M["fig_leaf"], shot, n, 0.05, 0.02)
    rustling(M["grass"], shot, n, 0.10, 0.03, grass=True)
    city.air(fresh, sun)
