"""Puts a baked walking man (chryses_real.py) into a scene and sets him to any baked frame.

    him = player.Man("renders/cache/chryses_walk.blend")
    him.pose(66, Vector((x, y, z)))          # the baked world, moved by that much

The .blend holds his rig, skin, cloth and strands; the .npz beside it holds, frame by frame, the simulated cloth, the
ribbons, and where the head and the staff are. Hair and beard are given their stir here.
"""
import bpy, os
import numpy as np
from mathutils import Matrix, Vector

WIND = np.array((-1.0, -0.30, 0.05)) / np.linalg.norm((-1.0, -0.30, 0.05))


class Man:
    def __init__(self, path, objs=None):
        self.d = dict(np.load(os.path.splitext(path)[0] + ".npz", allow_pickle=False))
        if objs is None:
            with bpy.data.libraries.load(path, link=False) as (src, dst):
                dst.objects = [n for n in src.objects if n.startswith("chrw_")]
            objs = [o for o in dst.objects if o]
            for o in objs:
                bpy.context.scene.collection.objects.link(o)
        self.objs = objs
        self.rig = next(o for o in objs if o.type == "ARMATURE")
        self.frames = [int(f) for f in self.d["frames"]]
        self.fps = bpy.context.scene.render.fps
        self.rest = {o.name: Matrix([o["base"][i * 4:i * 4 + 4] for i in range(4)]) for o in objs if "base" in o}
        self.strands = {}
        for o in objs:
            if o.type == "CURVES" and o.get("sway"):
                hc = o.data
                X = np.empty(len(hc.points) * 3, np.float32)
                hc.position_data.foreach_get("vector", X)
                self.strands[o.name] = X.reshape(len(hc.curves), -1, 3)

    def pose(self, f, at=Vector((0, 0, 0))):
        i = self.frames.index(f)
        bpy.context.scene.frame_set(f)
        root = Matrix.Translation(at)
        mat = lambda k: Matrix(self.d[k][i].tolist())
        self.rig.matrix_world = root @ self.rest[self.rig.name]
        for o in self.objs:
            how = o.get("follows")
            if how in ("head", "staff"):
                o.matrix_world = root @ mat(how) @ self.rest[o.name]
            elif how == "baked":
                o.matrix_world = root
                o.data.vertices.foreach_set("co", self.d[o.name][i].ravel())
                o.data.update()
        self.sway(f / self.fps, np.array(mat("head").to_3x3()), float(self.d["air"][i]) if "air" in self.d else 1.0)
        bpy.context.view_layer.update()

    def sway(self, t, H, air=1.0):
        """Strands give to the gusts, tips most; neighbours move together. air: how much of the wind there is; as it
        goes they sink to the way they hang without it ("slack_" in the .npz)."""
        local = lambda v: np.asarray(v) @ H
        w, up, side = local(WIND), local((0, 0, 1)), local(np.cross(WIND, (0, 0, 1)))
        for name, X in self.strands.items():
            r = X[:, 0]
            ph = 38 * r[:, 0] + 27 * r[:, 1] + 45 * r[:, 2]
            v = np.linspace(0, 1, X.shape[1])[None, :] ** 1.7
            L = np.linalg.norm(X[:, -1] - r, axis=1)[:, None]
            a = np.sin(5.1 * t + ph)[:, None] * 0.6 + 0.4 * np.sin((8.7 * t + 1.7 * ph + 1)[:, None] - 2.2 * v)
            b = np.sin((6.3 * t + 1.3 * ph + 2)[:, None] - 1.8 * v)
            D = 0.075 * L * v * a
            U = 0.095 * L * v * b
            S = 0.05 * L * v * np.sin((4.1 * t + 0.8 * ph)[:, None] - v)
            if air < 1:
                X = X * air + self.d["slack_" + name].reshape(X.shape) * (1 - air)
            Y = X + air * (D[..., None] * w + U[..., None] * up + S[..., None] * side)
            hc = bpy.data.objects[name].data
            hc.position_data.foreach_set("vector", Y.astype(np.float32).ravel())
            hc.update_tag()
