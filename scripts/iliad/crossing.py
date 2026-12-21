"""The step-off of Episode 1, scene 4: Chryses, still in the pose of his painted figure, takes light on the
shore at evening, then walks away along the tide line as the camera comes round behind him.

Renders two passes for iliad/test/crossing/make.sh, which blends them with the last vase frame:
    renders/iliad/crossing/beauty/####.png   the shot
    renders/iliad/crossing/matte/####.png    Chryses alone on transparent: his silhouette

    blender -b --factory-startup -P scripts/iliad/crossing.py -- [--samples 32] [--res 1920x1080]
        [--frames 1-144] [--still 1,40,100] [--no-matte]

Layout (metres, Z up): the tide line runs along X at y = 0, the sea is +Y, the beach -Y. He walks toward +X,
away from the camp. The sun is low over the sea ahead of him, so the first, side-on view is nearly backlit:
his edges catch the light first.
"""
import bpy, math, os, sys
from mathutils import Matrix, Vector, Quaternion

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "cast"))
import importlib, chryses, mocap, shots, set as stage
for m in (chryses, mocap, shots, stage):
    importlib.reload(m)
from lib import *

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.environ.get("CROSSING_OUT") or os.path.join(ROOT, "renders", "iliad", "crossing")
# 6.8 s: from the vase stopping (71.3 s in the narration) to the animatic's wide shore board (78.1 s)
FPS, N = 24, 164
HOLD_END, EASE = 56, 30          # held still until the clay has gone (2.3 s), then 30 frames to walking pace
WALK_SPEED = 0.62                # of the clip's pace: an old man
ORBIT0, ORBIT1 = 84, 160         # the camera comes round behind him over these frames
CLIP = os.path.join(ROOT, "mocap", "hector_walk.fbx")
START = Vector((0.0, -0.55, 0.0))   # on the wet sand, just above the tide line
VASE_HEAD = (1130, 240)             # px on a 1920x1080 frame: the painted head when the vase stops


# ---------------------------------------------------------------- the shore
def shore():
    # sand: dry and pale up the beach, dark and glossy where the sea has just been
    sand = bpy.data.materials.new("sand")
    sand.use_nodes = True
    N_, L = sand.node_tree.nodes, sand.node_tree.links
    b = N_["Principled BSDF"]
    geo = N_.new("ShaderNodeNewGeometry")
    sep = N_.new("ShaderNodeSeparateXYZ")
    L.new(geo.outputs["Position"], sep.inputs[0])
    noise = N_.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 0.6
    jit = N_.new("ShaderNodeMath"); jit.operation = "MULTIPLY_ADD"
    jit.inputs[1].default_value, jit.inputs[2].default_value = 0.8, -0.4
    L.new(noise.outputs["Fac"], jit.inputs[0])
    y = N_.new("ShaderNodeMath"); y.operation = "ADD"
    L.new(sep.outputs[1], y.inputs[0]); L.new(jit.outputs[0], y.inputs[1])
    wet = N_.new("ShaderNodeMapRange")
    wet.inputs["From Min"].default_value, wet.inputs["From Max"].default_value = -2.6, -0.2
    L.new(y.outputs[0], wet.inputs["Value"])
    col = N_.new("ShaderNodeMix"); col.data_type = "RGBA"
    col.inputs[6].default_value = lin("#cdb08a"); col.inputs[7].default_value = lin("#6d5c4a")
    L.new(wet.outputs[0], col.inputs[0]); L.new(col.outputs[2], b.inputs["Base Color"])
    rough = N_.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = 0.92, 0.42
    L.new(wet.outputs[0], rough.inputs["Value"]); L.new(rough.outputs[0], b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.22     # the low sun on wet sand blew out to white
    grain = N_.new("ShaderNodeTexNoise"); grain.inputs["Scale"].default_value = 180.0
    bump = N_.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.15
    L.new(grain.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=160, y_segments=120, size=1.0)
    for v in bm.verts:
        x, yy = v.co.x * 600, v.co.y * 60 - 58      # 1.2 km along the shore, 120 m up the beach
        v.co = Vector((x, yy, 0.0))
        if yy < -3:                                 # low dunes further up; flat where the sea runs
            v.co.z = 0.04 * (-yy - 3) ** 0.8 * (0.6 + 0.4 * math.sin(x * 0.11) * math.sin(yy * 0.23))
        else:                                       # the beach shelves under the water: the shoreline is
            v.co.z = -0.05 * max(0.0, yy + 0.2)     # where sand and sea meet, not the edge of a box
    me = bpy.data.meshes.new("sand"); bm.to_mesh(me); bm.free()
    ground = link(bpy.data.objects.new("sand", me)); me.materials.append(sand)
    for p in me.polygons:
        p.use_smooth = True
    # the sea: dark, glossy, moving; a little lighter toward the horizon with the sky in it
    sea = bpy.data.materials.new("sea")
    sea.use_nodes = True
    N_, L = sea.node_tree.nodes, sea.node_tree.links
    b = N_["Principled BSDF"]
    # at a glancing angle a true mirror shows only the pale sky over the horizon, and reads as more sand:
    # keep the reflection weak, so the water is dark under a golden glint
    b.inputs["Base Color"].default_value = lin("#14232c")
    b.inputs["Roughness"].default_value = 0.16
    b.inputs["Specular IOR Level"].default_value = 0.1
    b.inputs["Specular Tint"].default_value = (*lin("#8796a6")[:3], 1)
    tc = N_.new("ShaderNodeTexCoord")
    mp = N_.new("ShaderNodeMapping"); mp.name = "sea_map"
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    w = N_.new("ShaderNodeTexNoise"); w.noise_dimensions = "4D"; w.name = "sea_noise"
    w.inputs["Scale"].default_value = 0.35; w.inputs["Detail"].default_value = 8.0
    L.new(mp.outputs[0], w.inputs["Vector"])
    bump = N_.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.6
    L.new(w.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    # Fresnel makes any water a near-perfect mirror at the glancing angles of a shore seen from head height,
    # so the sea would show nothing but the pale sky over the horizon. Painted instead: dark water, with a
    # part of the reflection (the sun's glint path, the sky's warmth) laid over it.
    # (the water's own colour is emitted: lit diffusely, any blue turns brown under this orange light)
    dark = N_.new("ShaderNodeEmission")
    dark.inputs["Strength"].default_value = 0.55
    # long streaks of swell, lighter crests on dark troughs, and the far water going to the warm haze
    streak = N_.new("ShaderNodeMapRange")
    streak.inputs["From Min"].default_value, streak.inputs["From Max"].default_value = 0.42, 0.62
    L.new(w.outputs["Fac"], streak.inputs["Value"])
    swell = N_.new("ShaderNodeMix"); swell.data_type = "RGBA"
    swell.inputs[6].default_value = lin("#2c3f4b"); swell.inputs[7].default_value = lin("#5d6f78")
    L.new(streak.outputs[0], swell.inputs[0])
    cam = N_.new("ShaderNodeCameraData")
    far = N_.new("ShaderNodeMapRange")
    far.inputs["From Min"].default_value, far.inputs["From Max"].default_value = 15.0, 400.0
    far.interpolation_type = "SMOOTHSTEP"
    L.new(cam.outputs["View Z Depth"], far.inputs["Value"])
    haze = N_.new("ShaderNodeMix"); haze.data_type = "RGBA"
    L.new(far.outputs[0], haze.inputs[0]); L.new(swell.outputs[2], haze.inputs[6])
    haze.inputs[7].default_value = lin("#a0877a")
    L.new(haze.outputs[2], dark.inputs["Color"])
    gloss = N_.new("ShaderNodeBsdfGlossy"); gloss.inputs["Roughness"].default_value = 0.5
    gloss.inputs["Color"].default_value = lin("#d8c3a6")
    L.new(bump.outputs["Normal"], gloss.inputs["Normal"])
    mix = N_.new("ShaderNodeMixShader"); mix.inputs[0].default_value = 0.18
    L.new(dark.outputs[0], mix.inputs[1]); L.new(gloss.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], N_["Material Output"].inputs["Surface"])
    mp.inputs["Scale"].default_value = (1.0, 2.2, 1.0)       # swells longer along the shore
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * 2000, -1.0 + (v.co.y + 1) * 1500, -0.03))
    me = bpy.data.meshes.new("sea"); bm.to_mesh(me); bm.free()
    seaob = link(bpy.data.objects.new("sea", me)); me.materials.append(sea)
    w.inputs["W"].default_value = 0.0
    w.inputs["W"].keyframe_insert("default_value", frame=1)
    w.inputs["W"].default_value = 0.9
    w.inputs["W"].keyframe_insert("default_value", frame=N)
    seaob.visible_shadow = False
    return [ground, seaob]


def sky():
    """Evening: the set's dusk sky and sun, the sun low over the sea ahead of him."""
    stage.SUN_DIR = Vector((0.55, 0.8, 0.12)).normalized()
    sun = stage.build_sky_and_light(fog=0)
    sun.data.energy, sun.data.color = 7.0, (1.0, 0.66, 0.4)
    # the court's trick (the camera sees the warm sky, everything else is lit by a cool blue) turns open water
    # and a lone figure blue: here the sky lights and reflects as it looks, and the fill alone is cool
    nt = bpy.context.scene.world.node_tree
    mixer = nt.nodes["sky_light"]
    warm = mixer.inputs[7].links[0].from_socket
    nt.links.new(warm, nt.nodes["Background"].inputs["Color"])
    nt.nodes["Background"].inputs["Strength"].default_value = 0.8
    fill = bpy.data.objects["fill"]          # cool sky from the land side, on the faces turned from the sun
    fill.location = (-10, -40, 20)
    fill.rotation_euler = (Vector((0, 0, 1)) - fill.location).to_track_quat("-Z", "Y").to_euler()
    fill.data.energy = 3500
    return sun


# ---------------------------------------------------------------- the walk, on a time curve
def walk(ch):
    """Key the clip onto the rig with its time running on a curve: held at the moment his feet are closest,
    then easing into a slow walk. Stoop, bowed head and the staff hand are layered on each frame."""
    rig = ch["rig"]
    clip = mocap.load(CLIP)
    nf = len(clip["frames"]) - 1
    # the hold: the clip's moment with the feet closest together, so he stands rather than strides
    sep = [(clip["frames"][i]["L_foot"].translation - clip["frames"][i]["R_foot"].translation).length
           for i in range(nf)]
    t_hold = float(min(range(nf), key=lambda i: sep[i]))
    times, t = [], t_hold
    for f in range(1, N + 1):
        p = clamp((f - HOLD_END) / EASE)
        t += WALK_SPEED * clip["fps"] / FPS * p * p * (3 - 2 * p)
        times.append(t)
    rest_t = {b.name: b.matrix_local.copy() for b in rig.data.bones}
    rw = rig.matrix_world.copy()
    rwi = rw.inverted()
    src_rest = clip["rest"]
    align = {}
    for k in mocap.MAP:
        if k in rest_t:
            dt = (rw.to_3x3() @ rest_t[k].to_3x3().col[1]).normalized()
            align[k] = dt.rotation_difference(clip["rest_dir"][k])
    tgt_h = (rw @ rest_t["pelvis"].translation).z - rw.translation.z
    k_scale = tgt_h / src_rest["pelvis"].translation.z
    first = mocap.sample(clip, t_hold)["pelvis"].translation.copy()
    order = [b.name for b in rig.data.bones]
    arm = {"R_upperarm", "R_forearm", "R_hand"}
    bow = lambda f: 1.0 - 0.35 * clamp((f - HOLD_END) / EASE)      # head bowed most while he stands
    for f, tc in enumerate(times, 1):
        src = mocap.sample(clip, tc)
        pose = {}
        for name in order:
            bone, pb = rig.data.bones[name], rig.pose.bones[name]
            pb.rotation_mode = "QUATERNION"
            if name not in align:
                continue
            world_q = src[name].to_quaternion() @ src_rest[name].to_quaternion().inverted() @ align[name] @ \
                (rw @ rest_t[name]).to_quaternion()
            arm_q = rwi.to_quaternion() @ world_q
            P = pose[bone.parent.name] if bone.parent and bone.parent.name in pose else Matrix.Identity(4)
            base = (P @ rest_t[bone.parent.name].inverted() @ rest_t[name]) if bone.parent else rest_t[name]
            rot = base.to_quaternion().inverted() @ arm_q
            loc = Vector((0, 0, 0))
            if not bone.parent:
                d = (src["pelvis"].translation - first) * k_scale
                d.z = src["pelvis"].translation.z * k_scale - tgt_h - 0.03     # a little lower: bent knees
                loc = base.to_3x3().inverted() @ (rwi.to_3x3() @ d)
            pose[name] = base @ Matrix.Translation(loc) @ rot.to_matrix().to_4x4()
            pb.rotation_quaternion, pb.location = rot, loc
        bpy.context.view_layer.update()
        # an old man's stoop, and the head bowed as on the vase
        k = bow(f)
        for bone, deg in (("spine", 5), ("chest", 7), ("neck", 10 * k), ("head", 16 * k)):
            shots.rotate(ch, bone, (1, 0, 0), deg)
        # the staff hand held a little in front, the staff upright, whatever the walk does with the arm
        fwd = rig.matrix_world.to_3x3() @ Vector((0, -1, 0))
        right = rig.matrix_world.to_3x3() @ Vector((-1, 0, 0))
        hip = shots.wpos(ch, "pelvis")
        # far enough forward that, side-on, the staff stands clear in front of his face, not across it
        # (and leaning forward a little at the top, away from him)
        # (upright and where the painted hand holds it, so the two staffs lie on each other at the step-off)
        target = Vector((hip.x, hip.y, 0)) + fwd * 0.4 + right * 0.16 + Vector((0, 0, 0.9))
        shots.reach(ch, "R", target, pole_world=tuple(-fwd + Vector((0, 0, -0.4))),
                    hand_dir=tuple(Vector((0, 0, -1)) + fwd * 0.03))
        for name in order:
            pb = rig.pose.bones[name]
            pb.keyframe_insert("rotation_quaternion", frame=f)
            if not rig.data.bones[name].parent:
                pb.keyframe_insert("location", frame=f)
    return times


# ---------------------------------------------------------------- the camera
def camera(ch):
    """Side-on at first, framed as the painted figure is framed when the vase stops (his head near the top,
    a little right of centre, the robe running off the bottom); then back and round behind him."""
    scene = bpy.context.scene
    cd = bpy.data.cameras.new("cam"); cd.lens = 50; cd.sensor_width = 36
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    hips = []
    for f in range(1, N + 1):
        scene.frame_set(f)
        hips.append(shots.wpos(ch, "pelvis"))
    for f in range(1, N + 1):
        lo, hi = max(0, f - 13), min(N, f + 12)
        c = sum(hips[lo:hi], Vector()) / (hi - lo)              # smoothed: no bob in the camera
        u = clamp((f - ORBIT0) / (ORBIT1 - ORBIT0))
        u = u * u * (3 - 2 * u)
        ang = math.radians(-90 + 90 * u)            # -90: from the beach side; 0: from behind him
        dist = 3.55 + 2.6 * u
        h = 1.16 + 0.42 * u
        # side-on (ang -90) the camera is on the beach side of him, -Y; behind him (ang 0) it is -X
        pos = Vector((c.x - dist * math.cos(ang), c.y + dist * math.sin(ang), h))
        look = Vector((c.x + 0.05 + 2.5 * u, c.y, 1.16 + 0.05 * u))
        cam.location = pos
        cam.rotation_euler = (look - pos).to_track_quat("-Z", "Y").to_euler()
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    # Lock the first frame to the vase's last: his head where the painted head is (iliad/test/animatic,
    # render/still.png at 71.25 s), by lens shift, eased out as he walks.
    from bpy_extras.object_utils import world_to_camera_view
    scene.frame_set(1)
    skull = (shots.wpos(ch, "head") + shots.wpos(ch, "head", tail=True)) / 2
    p = world_to_camera_view(scene, cam, skull)
    sx, sy = p.x - VASE_HEAD[0] / 1920, (p.y - (1 - VASE_HEAD[1] / 1080)) * 1080 / 1920
    for f, k in ((1, 1.0), (HOLD_END, 1.0), (ORBIT0, 0.0)):
        cd.shift_x, cd.shift_y = sx * k, sy * k
        cd.keyframe_insert("shift_x", frame=f); cd.keyframe_insert("shift_y", frame=f)
    return cam


# ---------------------------------------------------------------- render
def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    scene = reset()
    shore()
    sky()
    ch = chryses.make_chryses()
    rig = ch["rig"]
    # he carries the staff with his hand higher than at rest: slide it down through his grip to the sand
    bpy.context.view_layer.update()
    ch["staff"].matrix_world = Matrix.Translation((0, 0, -0.17)) @ ch["staff"].matrix_world
    rig.location = START
    rig.rotation_euler = (0, 0, math.radians(90))          # facing +X, along the shore
    bpy.context.view_layer.update()
    chryses.finish_look(ch, scene)
    walk(ch)
    camera(ch)
    if "--cloth" in argv:     # live cloth rode the robe up to his knees once he walked; skinned it stays long
        for garment_ob, pin, colliders in ch.get("cloth", []):
            live_cloth(garment_ob, pin, colliders, 1, N)
    res = tuple(int(v) for v in opt("--res", "1920x1080").split("x"))
    stage.setup_render(scene, int(opt("--samples", "32")), res)
    scene.render.image_settings.file_format = "PNG"
    scene.frame_start, scene.frame_end = (int(v) for v in opt("--frames", f"1-{N}").split("-"))
    stills = [int(v) for v in opt("--still", "").split(",") if v]
    for f in range(1, scene.frame_end + 1):        # the cloth runs in order before any frame is rendered
        scene.frame_set(f)

    def render(sub):
        out = os.path.join(OUT, sub)
        os.makedirs(out, exist_ok=True)
        if stills:
            for f in stills:
                scene.frame_set(f)
                scene.render.filepath = os.path.join(out, f"still_{f:04d}.png")
                bpy.ops.render.render(write_still=True)
        else:
            scene.render.filepath = os.path.join(out, "")
            bpy.ops.render.render(animation=True)

    render("beauty")
    if "--no-matte" not in argv:
        # his silhouette: everything else hidden, the world transparent, his materials unchanged
        mine = set(ch["objs"].values()) | {rig}
        for ob in bpy.data.objects:
            if ob.type in ("MESH", "CURVES", "CURVE") and ob not in mine and ob.parent not in mine:
                ob.hide_render = True
        scene.render.film_transparent = True
        scene.render.image_settings.color_mode = "RGBA"
        render("matte")


main()
