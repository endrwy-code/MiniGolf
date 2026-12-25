#!/usr/bin/env python3
"""The step pictures for the wooden loop and pinball manuals: soft-lit renders with clean outlines, from wood_parts.py.

Used by make_wood_manuals.py; needs Blender as a Python package (see make_poster.py). In each picture the pieces this step is
about are wood-coloured and everything already built is pale. Returns where each label's point lands, so the page can letter it.
"""
import json, math, os, pickle, subprocess, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
LOOK = dict(old=(0.88, 0.89, 0.90), glue=(0.98, 0.80, 0.32), path=(0.86, 0.13, 0.16), steel=(0.62, 0.65, 0.70), tub=(0.20, 0.22, 0.25), string=(0.86, 0.13, 0.16),
            red=(0.81, 0.24, 0.26), yellow=(1.0, 0.73, 0.0), blue=(0.13, 0.29, 0.54), white=(0.96, 0.96, 0.96), grey=(0.67, 0.69, 0.71), road=(0.39, 0.40, 0.44), foam=(0.45, 0.70, 0.88))


def camera(P, az, el, size, fill=0.92, lens=95.0):
    """A long lens fitted round the points P (metres)."""
    az, el = math.radians(az), math.radians(el)
    d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    r = np.array([-math.sin(az), math.cos(az), 0.0])
    u = np.cross(d, r)
    lo, hi = P.min(0), P.max(0)
    tx = 18 / lens
    ty = tx * size[1] / size[0]
    at, dist = (lo + hi) / 2, float(np.linalg.norm(hi - lo)) * 3
    for _ in range(40):
        q = P - at
        z = dist - q @ d
        x, y = q @ r / z, q @ u / z
        at = at + r * (x.max() + x.min()) / 2 * dist + u * (y.max() + y.min()) / 2 * dist
        dist *= max((x.max() - x.min()) / 2 / (tx * fill), (y.max() - y.min()) / 2 / (ty * fill))
    return dict(at=at, dist=dist, d=d, r=r, u=u, tx=tx, ty=ty, lens=lens)


def project(c, pts):
    q = np.asarray(pts, float) - c["at"]
    z = c["dist"] - q @ c["d"]
    return np.stack([0.5 + q @ c["r"] / z / c["tx"] / 2, 0.5 - q @ c["u"] / z / c["ty"] / 2], -1)


def shoot(listing):
    """In Blender: a beauty pass and an outline pass for every scene in the list."""
    import bpy
    from mathutils import Matrix, Vector
    lin = lambda c: tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
    for path in json.load(open(listing)):
        D = pickle.load(open(path, "rb"))
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc, made = bpy.context.scene, {}

        def mat(look):
            if look in made:
                return made[look]
            m = bpy.data.materials.new(look)
            m.use_nodes = True
            N, L_ = m.node_tree.nodes, m.node_tree.links
            B = N["Principled BSDF"]
            B.inputs["Roughness"].default_value = 0.6
            B.inputs["Specular IOR Level"].default_value = 0.2
            if look == "new":
                c, mp, n, r = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeMapping"), N.new("ShaderNodeTexNoise"), N.new("ShaderNodeValToRGB")
                mp.inputs["Scale"].default_value = (0.5, 6, 6)
                n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 9, 6
                L_.new(c.outputs["Object"], mp.inputs[0]); L_.new(mp.outputs[0], n.inputs["Vector"]); L_.new(n.outputs[0], r.inputs[0])
                e = r.color_ramp.elements
                e[0].position, e[0].color = 0.32, (*lin((0.82, 0.66, 0.44)), 1)
                e[1].position, e[1].color = 0.66, (*lin((0.94, 0.81, 0.60)), 1)
                L_.new(r.outputs[0], B.inputs["Base Color"])
            else:
                B.inputs["Base Color"].default_value = (*lin(LOOK[look]), 1)
                if look in ("path", "string"):
                    B.inputs["Emission Color"].default_value = (*lin(LOOK[look]), 1)
                    B.inputs["Emission Strength"].default_value = 0.6
                if look == "steel":
                    B.inputs["Metallic"].default_value, B.inputs["Roughness"].default_value = 0.8, 0.35
            made[look] = m
            return m
        for i, it in enumerate(D["items"]):
            v, f = it["v"].astype(np.float32), it["f"]
            me = bpy.data.meshes.new("m")
            me.vertices.add(len(v)); me.vertices.foreach_set("co", v.ravel())
            me.loops.add(f.size); me.loops.foreach_set("vertex_index", f.ravel())
            me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, f.size, 3, dtype=np.int32))
            me.update(calc_edges=True)
            me.materials.append(mat(it["look"]))
            me.shade_smooth()
            me.set_sharp_from_angle(angle=math.radians(25))
            o = bpy.data.objects.new("o", me)
            o.pass_index = i % 250 + 1
            sc.collection.objects.link(o)
        c = D["cam"]
        mid, span, low = D["mid"], D["span"], D["low"]
        bpy.ops.mesh.primitive_plane_add(size=60, location=(mid[0], mid[1], low - 0.0006))
        floor = bpy.context.object
        floor.is_shadow_catcher = True
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        cam.data.lens, cam.data.sensor_width, cam.data.clip_start, cam.data.clip_end = c["lens"], 36, 0.02, 400
        M4 = Matrix((Vector(c["r"]), Vector(c["u"]), Vector(c["d"]))).transposed().to_4x4()
        M4.translation = Vector(c["at"] + c["d"] * c["dist"])
        cam.matrix_world = M4
        sc.collection.objects.link(cam)
        sc.camera = cam

        def lamp(direction, size, power):
            v = Vector(direction).normalized()
            l_ = bpy.data.lights.new("l", "AREA")
            l_.shape, l_.size, l_.energy = "DISK", size * span, power * span ** 2
            o = bpy.data.objects.new("l", l_)
            o.location = Vector(mid) + v * span * 4.5
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            sc.collection.objects.link(o)
        d = c["d"]
        s = np.array([-c["r"][0], -c["r"][1], 0.0])
        lamp((s[0] * 0.9 + d[0] * 0.2, s[1] * 0.9 + d[1] * 0.2, 1.3), 1.8, 130)
        lamp((d[0], d[1], 0.7), 3.4, 55)
        w = bpy.data.worlds.new("w")
        sc.world = w
        w.use_nodes = True
        w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
        w.node_tree.nodes["Background"].inputs[1].default_value = 0.42
        sc.render.engine = "CYCLES"
        y = sc.cycles
        y.device, y.samples, y.use_adaptive_sampling, y.adaptive_threshold = "CPU", D["samples"], True, 0.03
        y.use_denoising, y.denoiser = True, "OPENIMAGEDENOISE"
        y.max_bounces, y.diffuse_bounces = 4, 2
        sc.render.film_transparent = True
        sc.view_settings.view_transform = "Standard"
        sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = *D["size"], 100
        sc.render.image_settings.file_format, sc.render.image_settings.color_mode = "PNG", "RGBA"
        sc.render.filepath = path + ".beauty.png"
        bpy.ops.render.render(write_still=True)
        # outlines: every piece in its own flat colour, mixed with which way each face looks
        floor.hide_render = True
        m = bpy.data.materials.new("id")
        m.use_nodes = True
        N, L_ = m.node_tree.nodes, m.node_tree.links
        N.clear()
        info, geo, sep, em, out, cmb = (N.new("ShaderNode" + k) for k in ("ObjectInfo", "NewGeometry", "SeparateXYZ", "Emission", "OutputMaterial", "CombineColor"))
        dv = N.new("ShaderNodeMath"); dv.operation = "DIVIDE"; dv.inputs[1].default_value = 255
        L_.new(info.outputs["Object Index"], dv.inputs[0]); L_.new(dv.outputs[0], cmb.inputs[0])
        L_.new(geo.outputs["Normal"], sep.inputs[0])
        for k, q in ((0, 1), (2, 2)):
            a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = a.inputs[2].default_value = 0.5
            L_.new(sep.outputs[k], a.inputs[0]); L_.new(a.outputs[0], cmb.inputs[q])
        L_.new(cmb.outputs[0], em.inputs[0]); L_.new(em.outputs[0], out.inputs[0])
        sc.view_layers[0].material_override = m
        y.samples, y.use_denoising, y.use_adaptive_sampling, y.pixel_filter_type, y.max_bounces = 1, False, False, "BOX", 0
        y.filter_width = 0.01
        sc.view_settings.view_transform = "Raw"
        sc.render.resolution_percentage = 200
        sc.render.image_settings.color_depth = "16"
        sc.render.filepath = path + ".id.png"
        bpy.ops.render.render(write_still=True)
        print("shot", os.path.basename(path), flush=True)


def finish(path, out, quiet):
    """Lays the outlines over the beauty pass, on white."""
    from PIL import Image
    a = Image.open(path + ".beauty.png").convert("RGBA")
    im = Image.new("RGBA", a.size, "white")
    im.alpha_composite(a)
    import zlib, struct                                       # 16-bit PNG colour, which Pillow would cut to 8
    raw = open(path + ".id.png", "rb").read()
    w, h = struct.unpack(">II", raw[16:24]); kind = raw[25]; ch = {2: 3, 6: 4}[kind]
    data, k = b"", 8
    while k < len(raw):
        n = struct.unpack(">I", raw[k:k + 4])[0]
        if raw[k + 4:k + 8] == b"IDAT":
            data += raw[k + 8:k + 8 + n]
        k += n + 12
    z = zlib.decompress(data)
    bpp, row = ch * 2, w * ch * 2
    img, prev = np.zeros((h, row), np.uint8), np.zeros(row, np.uint8)
    for y in range(h):
        f, line = z[y * (row + 1)], np.frombuffer(z, np.uint8, row, y * (row + 1) + 1).copy()
        if f == 1:
            q = line.reshape(-1, bpp); line = np.cumsum(q, 0, dtype=np.uint64).astype(np.uint8).ravel()
        elif f == 2:
            line = line + prev
        elif f in (3, 4):
            L_, P_ = line.tolist(), prev.tolist()
            for i in range(row):
                l_, u = L_[i - bpp] if i >= bpp else 0, P_[i]
                if f == 3:
                    L_[i] = (L_[i] + (l_ + u) // 2) & 255
                else:
                    ul = P_[i - bpp] if i >= bpp else 0
                    p = l_ + u - ul
                    pa, pb, pc = abs(p - l_), abs(p - u), abs(p - ul)
                    L_[i] = (L_[i] + (l_ if pa <= pb and pa <= pc else u if pb <= pc else ul)) & 255
            line = np.array(L_, np.uint8)
        img[y] = prev = line
    v = img.reshape(h, w, ch, 2).astype(np.float32)
    v = (v[..., 0] * 256 + v[..., 1]) / 65535
    who, nx, nz = np.round(v[..., 0] * 255).astype(int), v[..., 1], v[..., 2]
    skip = np.isin(who, quiet)
    e = np.zeros((h, w), bool)
    for ax in (0, 1):
        s1, s2 = [slice(None)] * 2, [slice(None)] * 2
        s1[ax], s2[ax] = slice(1, None), slice(None, -1)
        s1, s2 = tuple(s1), tuple(s2)
        turn = (np.abs(nx[s1] - nx[s2]) + np.abs(nz[s1] - nz[s2]) > 0.11) & (who[s1] == who[s2]) & (who[s1] > 0) & ~skip[s1]
        e[s1] |= (who[s1] != who[s2]) | turn
    from PIL import ImageFilter
    m = Image.fromarray((e * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).resize(im.size, Image.LANCZOS)
    m = m.point(lambda q: min(255, int(q * 1.15)))
    im.paste((38, 40, 44, 255), mask=m)
    im.convert("RGB").save(out, quality=93, subsampling=0)


def draw(pics, folder, draft=False, workers=2):
    """pics: {name: dict(parts=[(mesh, look)], az, el, size, fill, labels={text: point})}, mm. Returns {name: (file, {label: (x, y) from 0 to 1})}."""
    os.makedirs(folder, exist_ok=True)
    out, jobs = {}, []
    for name, p in pics.items():
        items, quiet, pts = [], [], []
        for i, (m, look) in enumerate(p["parts"]):
            if hasattr(m, "to_mesh"):
                q = m.to_mesh()
                m = np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts)
            v, f = np.asarray(m[0], float) / 1000, np.asarray(m[1], np.int32)
            items.append(dict(v=v, f=f, look=look))
            if look in ("path",):
                quiet.append(i % 250 + 1)
            if p.get("fit") is None or p["fit"](look, i):
                pts.append(v)
        P = np.concatenate(pts)
        allv = np.concatenate([it["v"] for it in items])
        size = p.get("size", (1500, 1000))
        size = tuple(int(s * (0.45 if draft else 1)) for s in size)
        cam = camera(P, p.get("az", -128), p.get("el", 30), size, p.get("fill", 0.9))
        path = os.path.join(folder, name + ".pkl")
        pickle.dump(dict(items=items, cam=cam, mid=allv.mean(0), span=float(np.linalg.norm(P.max(0) - P.min(0))), low=float(allv[:, 2].min()), size=size, samples=16 if draft else 56), open(path, "wb"))
        jobs.append(path)
        lab = {k: project(cam, np.asarray(q, float) / 1000).tolist() for k, q in p.get("labels", {}).items()}
        out[name] = (os.path.join(folder, name + ".jpg"), lab, quiet, path, size)
    procs = []
    for k in range(workers):
        mine = jobs[k::workers]
        if mine:
            lst = os.path.join(folder, f"list-{k}.json")
            json.dump(mine, open(lst, "w"))
            procs.append(subprocess.Popen([sys.executable, os.path.abspath(__file__), "--shoot", lst], stdout=subprocess.DEVNULL, stderr=open(lst + ".err", "w")))
    for k, q in enumerate(procs):
        assert q.wait() == 0, open(os.path.join(folder, f"list-{k}.json.err")).read()[-2500:]
    for name, (f, lab, quiet, path, size) in out.items():
        finish(path, f, quiet)
    return {n: (v[0], v[1], v[4]) for n, v in out.items()}


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "--shoot":
    shoot(sys.argv[2])
