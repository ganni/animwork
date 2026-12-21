"""Pass 2: wrap the frieze sequence around a lit black-figure neck-amphora and film it.

  blender -b -P scripts/vase.py -- --still 1,96,360      test frames at half size
  blender -b -P scripts/vase.py -- --anim                 every frame, 1920x1080
"""
import bpy, bmesh, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    if name in argv:
        i = argv.index(name)
        if i + 1 < len(argv) and not argv[i + 1].startswith("--"):
            return argv[i + 1]
        return True
    return default


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, FRAMES = 24, 720
BAND_Z0, BAND_Z1 = 0.62, 2.02          # frieze band on the belly (height = circumference / 4.5)
W, ZMIN, ZMAX = 7.2, -0.12, 1.48       # frieze image extent, in frieze units (see frieze.py)
LIFT = 0.45                            # the vase stands on a plinth this tall

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def link(ob):
    scene.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------- amphora mesh
PROFILE = [(0.0, 0.0), (0.50, 0.0), (0.55, 0.03), (0.54, 0.08), (0.44, 0.13), (0.33, 0.2), (0.34, 0.28),
           (0.52, 0.42), (0.78, 0.68), (0.95, 1.0), (1.0, 1.32), (0.99, 1.62), (0.93, 1.92), (0.80, 2.16),
           (0.58, 2.36), (0.40, 2.52), (0.335, 2.7), (0.34, 2.88), (0.40, 3.0), (0.47, 3.06), (0.48, 3.12),
           (0.44, 3.15), (0.36, 3.12), (0.31, 3.0), (0.28, 2.8)]


def catmull(pts, n=8):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def lathe(name, prof, seg=192):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for r, z in prof:
        if r < 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            rings.append([bm.verts.new((r * math.cos(2 * math.pi * j / seg), r * math.sin(2 * math.pi * j / seg), z))
                          for j in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for j in range(seg):
            if len(a) == 1:
                bm.faces.new((a[0], b[(j + 1) % seg], b[j]))
            elif len(b) == 1:
                bm.faces.new((a[j], a[(j + 1) % seg], b[0]))
            else:
                bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return link(bpy.data.objects.new(name, me))


vase = lathe("amphora", catmull(PROFILE))


def handle(sign):
    cu = bpy.data.curves.new("handle", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = "3D", 0.055, 4, 24
    sp = cu.splines.new("BEZIER")
    pts = [(0.72, 2.2), (0.93, 2.5), (0.86, 2.86), (0.55, 2.93), (0.36, 2.86)]
    sp.bezier_points.add(len(pts) - 1)
    for bp, (r, z) in zip(sp.bezier_points, pts):
        bp.co = (sign * r, 0, z)
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = link(bpy.data.objects.new("handle", cu))
    ob.scale = (1, 1.6, 1)       # flat strap handles, wider than deep
    ob.parent = vase
    return ob


handles = [handle(1), handle(-1)]

# ---------------------------------------------------------------- materials
frieze_dir = os.path.join(ROOT, "renders", "frieze")
first = os.path.join(frieze_dir, "f_0001.png")


def glaze_material():
    m = bpy.data.materials.new("blackfigure")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial")
    bsdf = N.new("ShaderNodeBsdfPrincipled")
    L.new(bsdf.outputs[0], out.inputs[0])

    def node(kind, **kw):
        n = N.new(kind)
        for k, v in kw.items():
            setattr(n, k, v)
        return n

    def math_(op, a, b=None, clamp=False):
        n = node("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L.new(v, n.inputs[i])
        return n.outputs[0]

    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    x, y, z = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    ang = math_("ARCTAN2", y, x)
    u = math_("ADD", math_("DIVIDE", ang, 2 * math.pi), 0.75)
    v = math_("DIVIDE", math_("SUBTRACT", z, BAND_Z0), BAND_Z1 - BAND_Z0)
    uv = N.new("ShaderNodeCombineXYZ")
    L.new(u, uv.inputs[0])
    L.new(v, uv.inputs[1])

    img = N.new("ShaderNodeTexImage")
    img.extension, img.interpolation = "REPEAT", "Cubic"
    if os.path.exists(first):
        im = bpy.data.images.load(first)
        im.source = "SEQUENCE"
        img.image = im
        img.image_user.frame_duration = FRAMES
        img.image_user.frame_start = 1
        img.image_user.frame_offset = 0
        img.image_user.use_auto_refresh = True
    L.new(uv.outputs[0], img.inputs[0])

    black = (0.010, 0.0085, 0.0075, 1)
    clay = (0.50, 0.17, 0.065, 1)
    band = math_("MULTIPLY", math_("GREATER_THAN", z, BAND_Z0), math_("LESS_THAN", z, BAND_Z1))
    # rays above the foot, a clay ring on the neck
    rz = math_("DIVIDE", math_("SUBTRACT", z, 0.30), 0.22, clamp=True)
    c = math_("ABSOLUTE", math_("SUBTRACT", math_("MULTIPLY", math_("FRACT", math_("MULTIPLY", u, 40)), 2), 1))
    rays = math_("MULTIPLY", math_("MULTIPLY", math_("GREATER_THAN", z, 0.30), math_("LESS_THAN", z, 0.52)),
                 math_("LESS_THAN", c, rz))
    ring = math_("MULTIPLY", math_("GREATER_THAN", z, 2.62), math_("LESS_THAN", z, 2.67))
    ring2 = math_("MULTIPLY", math_("GREATER_THAN", z, 0.555), math_("LESS_THAN", z, 0.585))
    clay_mask = math_("MAXIMUM", math_("MAXIMUM", rays, ring), ring2)

    mix_clay = node("ShaderNodeMix", data_type="RGBA")
    mix_clay.inputs[6].default_value = black
    mix_clay.inputs[7].default_value = clay
    L.new(clay_mask, mix_clay.inputs[0])

    hsv = N.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = 1.1
    hsv.inputs["Value"].default_value = 0.8
    L.new(img.outputs[0], hsv.inputs["Color"])
    mix_band = node("ShaderNodeMix", data_type="RGBA")
    L.new(band, mix_band.inputs[0])
    L.new(mix_clay.outputs[2], mix_band.inputs[6])
    L.new(hsv.outputs[0], mix_band.inputs[7])

    # age: faint mottling in colour, roughness and surface
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 9
    noise.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], noise.inputs[0])
    mottle = node("ShaderNodeMix", data_type="RGBA", blend_type="MULTIPLY")
    mottle.inputs[0].default_value = 0.18
    L.new(mix_band.outputs[2], mottle.inputs[6])
    L.new(noise.outputs["Color"], mottle.inputs[7])
    L.new(mottle.outputs[2], bsdf.inputs["Base Color"])

    # gloss where the slip is black, matte where the clay shows
    lum = N.new("ShaderNodeRGBToBW")
    L.new(mix_band.outputs[2], lum.inputs[0])
    rough = node("ShaderNodeMapRange")
    rough.inputs["From Min"].default_value, rough.inputs["From Max"].default_value = 0.02, 0.12
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = 0.2, 0.55
    L.new(lum.outputs[0], rough.inputs["Value"])
    r2 = math_("ADD", rough.outputs[0], math_("MULTIPLY", math_("SUBTRACT", noise.outputs["Fac"], 0.5), 0.12))
    L.new(r2, bsdf.inputs["Roughness"])

    bump = N.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.04
    L.new(noise.outputs["Fac"], bump.inputs["Height"])
    L.new(bump.outputs[0], bsdf.inputs["Normal"])
    return m


glaze = glaze_material()
vase.data.materials.append(glaze)
hmat = bpy.data.materials.new("handle_glaze")
hmat.use_nodes = True
hb = hmat.node_tree.nodes["Principled BSDF"]
hb.inputs["Base Color"].default_value = (0.010, 0.0085, 0.0075, 1)
hb.inputs["Roughness"].default_value = 0.22
for h in handles:
    h.data.materials.append(hmat)

# ---------------------------------------------------------------- set: sweep, plinth, lights
def sweep():
    prof = [(-30, 0)] + [(4 + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in [math.pi / 2 * k / 12 for k in range(13)]] + [(9, 20)]
    me = bpy.data.meshes.new("sweep")
    verts, faces = [], []
    for x in (-40, 40):
        for yy, zz in prof:
            verts.append((x, yy, zz))
    n = len(prof)
    for i in range(n - 1):
        faces.append((i, i + 1, n + i + 1, n + i))
    me.from_pydata(verts, [], faces)
    for p in me.polygons:
        p.use_smooth = True
    ob = link(bpy.data.objects.new("sweep", me))
    m = bpy.data.materials.new("backdrop")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.02, 0.017, 0.015, 1)
    b.inputs["Roughness"].default_value = 0.85
    me.materials.append(m)
    return ob


sweep()
plinth = lathe("plinth", [(0, -0.0), (1.1, 0.0), (1.1, -0.35), (1.18, -0.38), (1.18, -0.45), (0, -0.45)], 128)
plinth.location.z = LIFT
vase.location.z = LIFT
pm = bpy.data.materials.new("plinth")
pm.use_nodes = True
pb = pm.node_tree.nodes["Principled BSDF"]
pb.inputs["Base Color"].default_value = (0.028, 0.025, 0.023, 1)
pb.inputs["Roughness"].default_value = 0.7
plinth.data.materials.append(pm)


def area(name, loc, power, size, color, target=(0, 0, 1.9)):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color = power, size, color
    ld.volume_factor = 0.0      # only the window beam lights the haze; the room stays dark
    ob = link(bpy.data.objects.new(name, ld))
    ob.location = loc
    tgt = link(bpy.data.objects.new(name + "_tgt", None))
    tgt.location = target
    c = ob.constraints.new("TRACK_TO")
    c.target, c.track_axis, c.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
    return ob


area("key", (-5.0, -5.5, 6.0), 2600, 3.0, (1.0, 0.86, 0.72))
area("rim", (5.5, 4.0, 5.0), 1800, 2.5, (0.75, 0.83, 1.0))
area("fill", (1.5, -8.0, 1.6), 120, 5.0, (1.0, 0.95, 0.9))
area("top", (0.0, -1.0, 8.0), 500, 1.5, (1.0, 0.92, 0.85), (0, 0, 2.6))

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.006, 0.005, 0.0045, 1)
scene.world = world

# ---------------------------------------------------------------- atmosphere
def box(name, scale, loc):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new(name, me))
    ob.scale, ob.location = scale, loc
    return ob


haze = bpy.data.materials.new("haze")
haze.use_nodes = True
hn = haze.node_tree.nodes
hn.clear()
vol = hn.new("ShaderNodeVolumePrincipled")
vol.inputs["Density"].default_value = 0.0035
vol.inputs["Anisotropy"].default_value = 0.6
haze.node_tree.links.new(vol.outputs[0], hn.new("ShaderNodeOutputMaterial").inputs["Volume"])
box("haze", (26, 28, 11), (0, -2, 5.4)).data.materials.append(haze)

# a hard beam from a high window, visible in the haze
beam_d = bpy.data.lights.new("beam", "SPOT")
beam_d.energy, beam_d.spot_size, beam_d.spot_blend = 6000, math.radians(16), 0.25
beam_d.color, beam_d.shadow_soft_size = (1.0, 0.86, 0.66), 0.08
beam = link(bpy.data.objects.new("beam", beam_d))
beam.location = (-7.5, 3.5, 10.5)
btgt = link(bpy.data.objects.new("beam_tgt", None))
btgt.location = (0.2, 0, 1.6)
bc = beam.constraints.new("TRACK_TO")
bc.target, bc.track_axis, bc.up_axis = btgt, "TRACK_NEGATIVE_Z", "UP_Y"

# an oil lamp somewhere off to the left, flickering
lamp_d = bpy.data.lights.new("lamp", "POINT")
lamp_d.color, lamp_d.shadow_soft_size = (1.0, 0.55, 0.24), 0.15
lamp = link(bpy.data.objects.new("lamp", lamp_d))
lamp.location = (-2.6, -2.4, 1.0)
for f in range(1, FRAMES + 1):
    s = f / FPS
    flick = 0.55 * math.sin(s * 7.3) + 0.3 * math.sin(s * 13.1 + 1.7) + 0.25 * math.sin(s * 23.7 + 0.4)
    lamp_d.energy = 90 * (1 + 0.18 * flick)
    lamp_d.keyframe_insert("energy", frame=f)


def dust():
    """Motes drifting through the air, made with geometry nodes."""
    ng = bpy.data.node_groups.new("dust", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes, ng.links
    gout = N.new("NodeGroupOutput")
    N.new("NodeGroupInput")
    pts = N.new("GeometryNodePoints")
    pts.inputs["Count"].default_value = 260
    rnd = N.new("FunctionNodeRandomValue")
    rnd.data_type = "FLOAT_VECTOR"
    # near the vase, where the light catches it; --clear-air keeps motes out from between lens and vase
    rnd.inputs["Min"].default_value = (-2.4, -1.3 if opt("--clear-air") else -3.2, 0.9)
    rnd.inputs["Max"].default_value = (1.8, 1.2, 4.0)
    L.new(rnd.outputs["Value"], pts.inputs["Position"])
    rad_ = N.new("FunctionNodeRandomValue")
    rad_.data_type = "FLOAT"
    for s in rad_.inputs:
        if s.type == "VALUE" and s.name in ("Min", "Max"):
            s.default_value = 0.0015 if s.name == "Min" else 0.004
    rad_.inputs["Seed"].default_value = 7
    time = N.new("GeometryNodeInputSceneTime")
    pos = N.new("GeometryNodeInputPosition")
    noise = N.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 0.5
    wscale = N.new("ShaderNodeMath")
    wscale.operation = "MULTIPLY"
    wscale.inputs[1].default_value = 0.05
    L.new(time.outputs["Seconds"], wscale.inputs[0])
    L.new(pos.outputs[0], noise.inputs["Vector"])
    L.new(wscale.outputs[0], noise.inputs["W"])
    centre = N.new("ShaderNodeVectorMath")
    centre.operation = "SUBTRACT"
    centre.inputs[1].default_value = (0.5, 0.5, 0.5)
    L.new(noise.outputs["Color"], centre.inputs[0])
    amp = N.new("ShaderNodeVectorMath")
    amp.operation = "SCALE"
    amp.inputs["Scale"].default_value = 1.2
    L.new(centre.outputs[0], amp.inputs[0])
    sp = N.new("GeometryNodeSetPosition")
    L.new(pts.outputs[0], sp.inputs["Geometry"])
    L.new(amp.outputs[0], sp.inputs["Offset"])
    ico = N.new("GeometryNodeMeshIcoSphere")
    ico.inputs["Radius"].default_value = 1.0
    inst = N.new("GeometryNodeInstanceOnPoints")
    L.new(sp.outputs[0], inst.inputs["Points"])
    L.new(ico.outputs["Mesh"], inst.inputs["Instance"])
    L.new(next(o for o in rad_.outputs if o.type == "VALUE"), inst.inputs["Scale"])
    mat = bpy.data.materials.new("mote")
    mat.use_nodes = True
    mb = mat.node_tree.nodes["Principled BSDF"]
    mb.inputs["Base Color"].default_value = (1.0, 0.92, 0.8, 1)
    mb.inputs["Emission Color"].default_value = (1.0, 0.85, 0.65, 1)
    mb.inputs["Emission Strength"].default_value = 0.0
    sm = N.new("GeometryNodeSetMaterial")
    sm.inputs["Material"].default_value = mat
    L.new(inst.outputs[0], sm.inputs["Geometry"])
    L.new(sm.outputs[0], gout.inputs[0])
    ob = link(bpy.data.objects.new("dust", bpy.data.meshes.new("dust")))
    mod = ob.modifiers.new("dust", "NODES")
    mod.node_group = ng
    return ob


dust()

# ---------------------------------------------------------------- shots
_prof = catmull(PROFILE)
_outer = _prof[:next(i for i, (r, z) in enumerate(_prof) if z >= 3.11)]


def radius(z):
    for (r0, z0), (r1, z1) in zip(_outer, _outer[1:]):
        if z0 <= z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0 + 1e-9)
    return 1.0


def surf(xf, zf):
    """World point on the vase where frieze point (xf, zf) lands, and its outward direction."""
    th = xf / W * 2 * math.pi
    zo = BAND_Z0 + (zf - ZMIN) / (ZMAX - ZMIN) * (BAND_Z1 - BAND_Z0)
    r = radius(zo)
    n = (math.sin(th), -math.cos(th))
    return (r * n[0], r * n[1], zo + LIFT), n


def new_cam(name, lens, fstop):
    cd = bpy.data.cameras.new(name)
    cd.lens, cd.dof.use_dof, cd.dof.aperture_fstop = lens, True, fstop
    cam = link(bpy.data.objects.new(name, cd))
    aim = link(bpy.data.objects.new(name + "_aim", None))
    c = cam.constraints.new("TRACK_TO")
    c.target, c.track_axis, c.up_axis = aim, "TRACK_NEGATIVE_Z", "UP_Y"
    return cam, aim


def key_cam(cam, aim, f, loc, tgt):
    cam.location, aim.location = loc, tgt
    cam.data.dof.focus_distance = math.dist(loc, tgt)
    cam.keyframe_insert("location", frame=f)
    aim.keyframe_insert("location", frame=f)
    cam.data.dof.keyframe_insert("focus_distance", frame=f)


def close_shot(name, f0, f1, a, b, lens=85, fstop=2.2):
    """a, b: (xf, zf, frame height in frieze units, azimuth deg, elevation deg) at shot start and end."""
    cam, aim = new_cam(name, lens, fstop)
    vfov = 2 * math.atan(10.125 / lens)
    for f, (xf, zf, h, az, el) in ((f0, a), (f1, b)):
        P, n = surf(xf, zf)
        d = h * (BAND_Z1 - BAND_Z0) / (ZMAX - ZMIN) / 2 / math.tan(vfov / 2)
        az, el = math.radians(az), math.radians(el)
        dx, dy = n[0] * math.cos(az) - n[1] * math.sin(az), n[0] * math.sin(az) + n[1] * math.cos(az)
        loc = (P[0] + d * dx * math.cos(el), P[1] + d * dy * math.cos(el), P[2] + d * math.sin(el))
        key_cam(cam, aim, f, loc, P)
    scene.timeline_markers.new(name, frame=f0).camera = cam
    return cam


# story beats in film frames (story frame + 72): flinch 178, helmet down 334, lift 422, caress 527
wide1, aim1 = new_cam("S1_wide", 60, 5.6)
key_cam(wide1, aim1, 1, (-4.4, -12.8, 3.1), (-1.25, 0.0, 2.15))     # vase on the right third: title sits left
key_cam(wide1, aim1, 150, (-1.5, -9.6, 2.45), (0.0, 0.0, 1.95))
scene.timeline_markers.new("S1_wide", frame=1).camera = wide1
close_shot("S2_flinch", 151, 200, (0.03, 0.86, 0.7, -8, 4), (0.0, 0.84, 0.62, -5, 4))
close_shot("S3_mother", 201, 262, (-0.16, 0.72, 0.72, -24, -7), (-0.14, 0.74, 0.64, -19, -5))
close_shot("S4_helmet", 263, 350, (0.10, 0.78, 0.92, 18, 3), (0.05, 0.72, 0.82, 13, 2))
close_shot("S5_lift", 351, 470, (0.0, 0.72, 1.18, -4, -11), (0.02, 0.80, 1.0, 3, -8), lens=70, fstop=2.8)
close_shot("S6_caress", 471, 560, (-0.03, 0.76, 0.86, 7, 2), (-0.04, 0.78, 0.74, 3, 2))
wide7, aim7 = new_cam("S7_pullback", 60, 5.6)
key_cam(wide7, aim7, 561, (0.2, -6.6, 2.05), (-0.05, -0.6, 1.85))
key_cam(wide7, aim7, 640, (1.2, -10.8, 2.7), (-1.2, 0.0, 2.05))      # vase on the right third: quote sits left
key_cam(wide7, aim7, 720, (1.5, -12.0, 2.9), (-1.35, 0.0, 2.05))
scene.timeline_markers.new("S7_pullback", frame=561).camera = wide7
scene.camera = wide1

for f, deg in ((1, -150), (140, 0), (561, 0), (720, 14)):
    vase.rotation_euler = (0, 0, math.radians(deg))
    vase.keyframe_insert("rotation_euler", frame=f)

# ---------------------------------------------------------------- render
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, FRAMES
scene.render.engine = "BLENDER_EEVEE"
ee = scene.eevee
ee.taa_render_samples = int(opt("--samples", 64))
for attr, val in (("use_raytracing", True), ("use_shadows", True), ("use_gtao", True),
                  ("use_volumetric_shadows", True), ("volumetric_tile_size", "4"), ("volumetric_samples", 96),
                  ("volumetric_end", 40.0), ("volumetric_ray_depth", 8)):
    if hasattr(ee, attr):
        setattr(ee, attr, val)
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"

if opt("--still"):
    scene.render.resolution_percentage = 50
    for t in [int(v) for v in str(opt("--still")).split(",")]:
        scene.frame_set(t)
        scene.camera = max((m for m in scene.timeline_markers if m.frame <= t), key=lambda m: m.frame).camera
        scene.render.filepath = os.path.join(ROOT, "renders", "stills", f"vase_{t:04d}.png")
        bpy.ops.render.render(write_still=True)
if opt("--anim"):
    scene.render.resolution_percentage = 100
    if opt("--range"):                       # e.g. --range 151-262 to re-render some shots
        scene.frame_start, scene.frame_end = map(int, str(opt("--range")).split("-"))
    scene.render.filepath = os.path.join(ROOT, "renders", "vase", "v_")
    bpy.ops.render.render(animation=True)
if opt("--save"):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "vase.blend"))
