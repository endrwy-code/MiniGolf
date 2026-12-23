#!/usr/bin/env python3
"""The "Countdown Eight" poster: a studio picture of every hole, rendered from the real 3D models in the team's colours.

Usage:
  pip install --target /tmp/bpylib bpy==5.3.1        Blender as a Python package (GPL, 430 MB: only for these pictures)
  PYTHONPATH=/tmp/bpylib python3 tools/make_poster.py             every hole, then the poster (about 20 minutes on 4 cores)
  PYTHONPATH=/tmp/bpylib python3 tools/make_poster.py 5 8         only those holes, then the poster
  ... --draft                                                     small and quick, into --out only
  ... --poster                                                    only put the poster together again
Writes: docs/poster/countdown-eight.png and docs/poster/hole-01.jpg ... hole-08.jpg
Shapes come from make_3d_viewer.py (so also needs tools/requirements-3d.txt) and colours from paint.py. Added here, all in
the team's plan: grass blades, a ball on each tee, a cup under each hole, hole 5's scores and sign lettering, hole 7's cords
and LED strings, hole 8's sign. mm until Blender, which works in metres.
"""
import base64, json, math, os, pickle, subprocess, sys, tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "poster")
NAMES = {1: "Liberty Island", 2: "Bike Wheels", 3: "The Loop", 4: "Subway Car", 5: "Boardwalk Roll", 6: "Pipes", 7: "Brooklyn Bridge", 8: "Midnight Pinball"}
SIZE = (1760, 1100)
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-{}.otf"
BALL = 42.7


# ================================================================== 1. the shapes, out of the 3D viewer's own code
def grass(solid, V, rng, per_m2=62000):
    """Blades standing on a sheet of grass: each a bent, tapering strip. Returns vertices, triangles and a shade per blade."""
    v, f = V.of_solid(solid)
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    n = np.cross(b - a, c - a)
    area = np.linalg.norm(n, axis=1) / 2
    up = np.abs(n @ solid.N) / np.maximum(area * 2, 1e-9) > 0.99
    top = up & ((a - solid.o) @ solid.N > solid.t * 0.6)
    a, b, c, area = a[top], b[top], c[top], area[top]
    k = int(area.sum() / 1e6 * per_m2)
    t = rng.choice(len(area), k, p=area / area.sum())
    r1, r2 = np.sqrt(rng.random(k))[:, None], rng.random(k)[:, None]
    p = (1 - r1) * a[t] + r1 * (1 - r2) * b[t] + r1 * r2 * c[t] - solid.N * (solid.t - 2)
    ang, bend = rng.random(k) * 2 * math.pi, rng.random(k) * 2 * math.pi
    side = np.cos(ang)[:, None] * solid.U + np.sin(ang)[:, None] * solid.V
    lean = np.cos(bend)[:, None] * solid.U + np.sin(bend)[:, None] * solid.V
    h, w, l = rng.uniform(6.5, 9.5, k)[:, None], rng.uniform(0.8, 1.25, k)[:, None], rng.uniform(0.5, 4.5, k)[:, None]
    m, e = p + solid.N * h * 0.55 + lean * l * 0.35, p + solid.N * h + lean * l
    V5 = np.stack([p - side * w, p + side * w, m - side * w * 0.8, m + side * w * 0.8, e], 1).reshape(-1, 3)
    i = np.arange(k)[:, None] * 5
    F = np.concatenate([i + [0, 1, 3], i + [0, 3, 2], i + [2, 3, 4]], 1).reshape(-1, 3)
    return V5, F, np.repeat(rng.random(k), 5)


def tube(P, r, n=10):
    """A round cord or wire through the points P."""
    P = np.asarray(P, float)
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    ref = np.array([0, 1.0, 0]) if abs(T[0][1]) < 0.9 else np.array([1.0, 0, 0])
    A = np.cross(T, ref)
    A /= np.linalg.norm(A, axis=1)[:, None]
    B = np.cross(T, A)
    q = np.arange(n) * 2 * math.pi / n
    v = (P[:, None] + r * (np.cos(q)[None, :, None] * A[:, None] + np.sin(q)[None, :, None] * B[:, None])).reshape(-1, 3)
    f = [t for i in range(len(P) - 1) for j in range(n) for t in ((i * n + j, i * n + (j + 1) % n, (i + 1) * n + j), (i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))]
    return v, np.array(f)


def ring(centre, R, r, n=72, k=12):
    """A torus standing across the lane (its axle along x)."""
    a, b = np.meshgrid(np.arange(n) * 2 * math.pi / n, np.arange(k) * 2 * math.pi / k, indexing="ij")
    v = np.stack([r * np.sin(b), (R + r * np.cos(b)) * np.cos(a), (R + r * np.cos(b)) * np.sin(a)], -1).reshape(-1, 3) + centre
    i, j = np.meshgrid(np.arange(n), np.arange(k), indexing="ij")
    q = lambda i, j: ((i % n) * k + j % k).ravel()
    f = np.concatenate([np.stack([q(i, j), q(i + 1, j), q(i + 1, j + 1)], 1), np.stack([q(i, j), q(i + 1, j + 1), q(i, j + 1)], 1)])
    return v, f


def scenes(tmp):
    import make_3d_viewer as V, make_skeleton_model as M, make_skeleton_pack as K, paint
    rng = np.random.default_rng(8)
    H = M.collect()
    R = dict(statue=[m.simplify(0.15) for m in V.statue()], loop=V.loop(), tower=V.tower(), people=V.passengers())
    dec = lambda p: (np.frombuffer(base64.b64decode(p["v"]), "<u2").reshape(-1, 3) / 65535 * p["sp"] + p["lo"],
                     np.frombuffer(base64.b64decode(p["i"]), "<u4").reshape(-1, 3))
    for h, P in H.items():
        items, W = [], V.wood(h, P)
        add, _, coats = V.add_ons(h, P, W, R)
        put = lambda vf, mat, smooth=0, shade=None, rgb=None: items.append(dict(v=np.asarray(vf[0], np.float32), f=np.asarray(vf[1], np.int32), mat=mat, smooth=smooth, shade=shade, rgb=rgb))
        for p, c in zip(W, coats):
            put(dec(p), "bare" if c is None else c)
        for p in add:
            n, rgb = p["n"], tuple(p["c"])
            if n in ("Grass", "Bike wheel"):
                continue
            v, f = dec(p)
            if n == "Blue mat":
                v = v + [0, 0, 3.2]
            key = next((k for k in paint.PAINT if np.allclose(rgb, paint.rgb(k), atol=0.002)), None)
            mat = ("statue" if n.startswith("Statue") else "flame" if n.startswith("Flame") else "stone" if "tower" in n else "metal" if n.startswith("Pole") else
                   "felt" if "mat" in n or "Felt" in n else "print" if "printed" in n or "Pipe" in n else "sign" if "sign" in n else key or "print")
            put((v, f), mat, 1 if "printed" in n or "Pole" in n or "Pipe" in n or n == "Centre ramp" else 0, rgb=rgb)
        lawn = [s for s in K.dressed(h, P)[len(P):] if s.name == "Grass"]
        for s in lawn:
            v, f, shade = grass(s, V, rng)
            put((v, f), "blades", shade=shade)
            s.t = 2.5
            put(V.of_solid(s), "turf")
        # a cup under every ball hole: a dark tub
        for p in P:
            for c in p.cuts:
                if c["shape"] == "round" and c["d"] > 100 and abs(p.N[2]) > 0.9:
                    q = np.arange(48) * 2 * math.pi / 48
                    rim = np.array([p.at(c["u"] + 57 * math.cos(a), c["v"] + 57 * math.sin(a), 0) for a in q])
                    low = rim - 62 * np.array(p.N)
                    f = [t for i in range(48) for t in ((i, (i + 1) % 48, 48 + i), ((i + 1) % 48, 48 + (i + 1) % 48, 48 + i))] + [(48, 48 + i, 48 + i + 1) for i in range(1, 47)]
                    put((np.concatenate([rim, low]), f), "cup")
        text = []                                             # (words, height, middle, right, up, material)
        top = M.DECK
        tee = {1: (260, 0, 12 + 8), 2: (260, 0, top + 8), 3: (95, 0, top), 4: (190, 0, top), 5: (300, 0, 12), 6: (230, 0, 305 + 8), 7: (240, 0, top), 8: (190, 0, top)}[h]
        if h == 2:
            for x, y in ((1132, 389), (1944, 0), (2725, -389), (3525, 389)):
                c = np.array([x, y, 205 + K.DZ])
                put(ring(c, 181, 24), "tyre", 1)
                put(ring(c, 154, 7), "spoke", 1)
                put(tube([c - [38, 0, 0], c - [12, 0, 0], c + [12, 0, 0], c + [38, 0, 0]], 15, 20), "metal", 1)
                for k in range(28):
                    a, b, s = k * 2 * math.pi / 28, (k + (1.6 if k % 4 < 2 else -1.6)) * 2 * math.pi / 28, 16 if k % 2 else -16
                    put(tube([c + [s, 13 * math.cos(b), 13 * math.sin(b)], c + [0, 154 * math.cos(a), 154 * math.sin(a)]], 1.7, 6), "spoke", 1)
        if h == 5:
            r = next(p for p in P if p.kind == "Ramp")
            for c in r.cuts:
                n = c["what"].split()[1]
                text.append((n, 80, r.at(c["u"] - 116, c["v"], 12.4), tuple(-x for x in r.V), r.U, "red"))
            text += [("BOARDWALK", 88, (2527, 0, 665), (0, -1, 0), (0, 0, 1), "white"), ("ROLL", 128, (2527, 0, 515), (0, -1, 0), (0, 0, 1), "white")]
        if h == 7:
            x0, x1, zt, zb = 640, 2560, top + 405, top + 92
            for y in (-112, 112):
                X = np.linspace(x0, x1, 61)
                Z = zb + (zt - zb) * ((X - 1600) / 960) ** 2
                put(tube(np.stack([X, 0 * X + y, Z], 1), 3.6), "cord", 1)
                put(tube([(x0 + 60, y, top + 6), (x1 - 60, y, top + 6)], 2.6), "cord", 1)
                for x in np.arange(x0 + 120, x1 - 60, 80):
                    put(tube([(x, y, top + 6), (x, y, zb + (zt - zb) * ((x - 1600) / 960) ** 2)], 1.5, 6), "cord", 1)
                for x in np.arange(x0 + 80, x1 - 40, 80):
                    z = zb + (zt - zb) * ((x - 1600) / 960) ** 2
                    items.append(dict(ball=(x, y, z - 9), r=7.5, mat="bulb"))
        if h == 8:
            text.append(("MIDNIGHT PINBALL", 50, (2411, 0, 306), (0, -1, 0), (0, 0, 1), "white"))
            for u0, u1, zt in ((0, 120, 390), (240, 330, 450), (440, 560, 470), (650, 740, 420), (120, 240, 300), (330, 440, 350), (740, 824, 330)):
                k = max(2, round((u1 - u0) / 30))
                for i in range(k):
                    for z in np.arange(292, zt - 22, 32):
                        if (i * 7 + int(z) // 32 * 5 + u0) % 4 == 0:
                            continue                          # some windows are dark
                        y, z_, w = u0 - 412 + (i + 0.5) * (u1 - u0) / k, z + 65, 6.5
                        put(([(2411.3, y - w, z_), (2411.3, y + w, z_), (2411.3, y + w, z_ + 17), (2411.3, y - w, z_ + 17)], [(0, 1, 2), (0, 2, 3)]), "window")
        items.append(dict(ball=(tee[0], tee[1], tee[2] + BALL / 2 - (3 if lawn else 0)), r=BALL / 2, mat="ball"))
        colours = {k: paint.rgb(k) for k in (*paint.PAINT, *paint.OWN)}
        pickle.dump(dict(h=h, items=items, text=text, colours=colours), open(os.path.join(tmp, f"{h}.pkl"), "wb"))


# ================================================================== 2. the studio, in Blender
def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def shoot(path, out, size, samples):
    import bpy
    from mathutils import Matrix, Vector
    D = pickle.load(open(path, "rb"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    col = D["colours"]
    made = {}

    def mat(name, rgb=None):
        key = (name, rgb)
        if key in made:
            return made[key]
        m = bpy.data.materials.new(str(key))
        m.use_nodes = True
        N, L = m.node_tree.nodes, m.node_tree.links
        B = N["Principled BSDF"]
        S = lambda **k: [B.inputs[a.replace("_", " ")].__setattr__("default_value", v) for a, v in k.items()]
        node = lambda t, **k: [n := N.new(t), [setattr(n, a, v) for a, v in k.items()]][0]
        base = lambda c: S(Base_Color=(*lin(c), 1))

        def bump(tex, strength, dist):
            b = node("ShaderNodeBump")
            b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = strength, dist
            L.new(tex, b.inputs["Height"])
            L.new(b.outputs[0], B.inputs["Normal"])
            return b

        def noise(scale, stretch=(1, 1, 1), detail=4.0):
            c, mp, n = node("ShaderNodeTexCoord"), node("ShaderNodeMapping"), node("ShaderNodeTexNoise")
            mp.inputs["Scale"].default_value = stretch
            n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, detail
            L.new(c.outputs["Object"], mp.inputs[0])
            L.new(mp.outputs[0], n.inputs["Vector"])
            return n

        def ramp(src, stops):
            r = node("ShaderNodeValToRGB")
            e = r.color_ramp.elements
            while len(e) < len(stops):
                e.new(0.5)
            for q, (at, c) in zip(e, stops):
                q.position, q.color = at, (*lin(c), 1)
            L.new(src, r.inputs[0])
            return r.outputs[0]

        def soft(radius):                                     # light catches every sawn edge
            b = node("ShaderNodeBevel", samples=6)
            b.inputs["Radius"].default_value = radius
            return b

        if name in ("wood", "bare"):
            w = col["wood"]
            g = noise(9, (0.13, 5.5, 5.5), 7)
            fine = noise(60, (0.03, 4, 4), 3)
            mix = node("ShaderNodeMix", data_type="FLOAT")
            mix.inputs[0].default_value = 0.35
            L.new(g.outputs[0], mix.inputs[2])
            L.new(fine.outputs[0], mix.inputs[3])
            L.new(ramp(mix.outputs[0], [(0.30, tuple(x * 0.80 for x in w)), (0.47, tuple(x * 0.96 for x in w)), (0.60, tuple(min(1, x * 1.05) for x in w)), (0.72, tuple(x * 0.90 for x in w))]), B.inputs["Base Color"])
            S(Roughness=0.32 if name == "wood" else 0.65, Coat_Weight=0.45 if name == "wood" else 0.0, Coat_Roughness=0.12)
            L.new(soft(0.0018).outputs[0], B.inputs["Normal"])
        elif name in ("blades", "turf"):
            g = col["grass"]
            if name == "blades":
                # lighter than the turf itself: blades shade each other, and together they come out at paint.GRASS
                a = node("ShaderNodeAttribute", attribute_name="shade")
                L.new(ramp(a.outputs["Fac"], [(0.0, (0.42, 0.67, 0.30)), (0.45, (0.53, 0.82, 0.36)), (0.8, (0.69, 0.93, 0.46)), (1.0, (0.84, 0.97, 0.58))]), B.inputs["Base Color"])
                S(Roughness=0.5, Subsurface_Weight=0.0, Specular_IOR_Level=0.35)
            else:
                base(g)
                S(Roughness=0.9)
        elif name in col:                                     # a painted board
            base(col[name])
            S(Roughness=0.5, Specular_IOR_Level=0.16)           # low sheen, so the chip's colour shows and not the room
            if name == "darkgrey":                            # the road: sand in the paint
                S(Roughness=0.85)
                n = noise(900, detail=2)
                bump(n.outputs[0], 0.5, 0.0012)
            else:
                L.new(soft(0.0022).outputs[0], B.inputs["Normal"])
        elif name == "statue":
            base((0.40, 0.66, 0.58))
            S(Roughness=0.55)
        elif name == "flame":
            base((1.0, 0.70, 0.16))
            S(Roughness=0.35, Emission_Color=(*lin((1.0, 0.62, 0.15)), 1), Emission_Strength=0.7)
        elif name == "metal":
            base((0.80, 0.82, 0.85))
            S(Metallic=1.0, Roughness=0.24)
        elif name == "spoke":
            base((0.90, 0.91, 0.93))
            S(Metallic=0.35, Roughness=0.4)
        elif name == "tyre":
            base((0.075, 0.078, 0.085))
            S(Roughness=0.62)
        elif name == "stone":
            n = noise(38, detail=8)
            L.new(ramp(n.outputs[0], [(0.3, (0.66, 0.61, 0.53)), (0.7, (0.80, 0.75, 0.67))]), B.inputs["Base Color"])
            S(Roughness=0.85)
            bump(n.outputs[0], 0.35, 0.003)
        elif name == "felt":
            base(rgb)
            S(Roughness=0.95, Sheen_Weight=0.35)
        elif name == "sign":
            base((0.105, 0.135, 0.27))
            S(Roughness=0.5)
        elif name == "window":
            base((1, 0.80, 0.30))
            S(Emission_Color=(*lin((1, 0.76, 0.28)), 1), Emission_Strength=0.9)
        elif name == "bulb":
            base((1, 0.85, 0.5))
            S(Emission_Color=(*lin((1, 0.74, 0.34)), 1), Emission_Strength=5.0)
        elif name == "cord":
            base((0.93, 0.92, 0.88))
            S(Roughness=0.7)
        elif name == "cup":
            base((0.045, 0.05, 0.055))
            S(Roughness=0.6)
        elif name == "ball":
            base((0.97, 0.97, 0.96))
            S(Roughness=0.22, Coat_Weight=0.5)
            v = node("ShaderNodeTexVoronoi")
            v.inputs["Scale"].default_value = 260
            bump(v.outputs[0], 0.25, 0.0006)
        else:                                                 # printed plastic
            base(rgb or (0.7, 0.7, 0.7))
            S(Roughness=0.34, Coat_Weight=0.2, Coat_Roughness=0.2)
        made[key] = m
        return m

    lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    pts = []
    for it in D["items"]:
        if "ball" in it:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=it["r"] / 1000, location=[x / 1000 for x in it["ball"]])
            o = bpy.context.object
            o.data.materials.append(mat(it["mat"]))
            bpy.ops.object.shade_smooth()
            continue
        v, f = it["v"] / 1000, it["f"]
        me = bpy.data.meshes.new("m")
        me.vertices.add(len(v))
        me.vertices.foreach_set("co", v.astype(np.float32).ravel())
        me.loops.add(f.size)
        me.loops.foreach_set("vertex_index", f.ravel())
        me.polygons.add(len(f))
        me.polygons.foreach_set("loop_start", np.arange(0, f.size, 3, dtype=np.int32))
        if it["shade"] is not None:
            a = me.attributes.new("shade", "FLOAT", "POINT")
            a.data.foreach_set("value", it["shade"].astype(np.float32))
        me.update(calc_edges=True)
        named = it["mat"] in ("print", "felt")
        me.materials.append(mat(it["mat"], it["rgb"] if named else None))
        if it["smooth"]:
            me.shade_smooth()
            me.set_sharp_from_angle(angle=math.radians(38))
        else:
            me.shade_flat()
        sc.collection.objects.link(bpy.data.objects.new("o", me))
        if it["mat"] != "blades":
            pts.append(v)
    for words, size_, at, right, up, m in D["text"]:
        c = bpy.data.curves.new("t", "FONT")
        c.body, c.size, c.align_x, c.align_y = words, size_ / 1000 / 0.727, "CENTER", "CENTER"      # size: height of a capital
        c.font = bpy.data.fonts.load(FONT.format("Black"), check_existing=True)
        c.extrude = 0.0004
        c.materials.append(mat(m))
        o = bpy.data.objects.new("t", c)
        r, u = Vector(right).normalized(), Vector(up).normalized()
        M4 = Matrix((r, u, r.cross(u))).transposed().to_4x4()
        M4.translation = Vector(at) / 1000 + r.cross(u) * 0.0005
        o.matrix_world = M4
        sc.collection.objects.link(o)
    P = np.concatenate(pts)
    lo, hi = P.min(0), P.max(0)
    mid = (lo + hi) / 2
    span = float(np.linalg.norm(hi - lo))

    # backdrop: one big sheet of studio paper
    bpy.ops.mesh.primitive_plane_add(size=80, location=(mid[0], mid[1], -0.0004))
    paper = bpy.data.materials.new("paper")
    paper.use_nodes = True
    q = paper.node_tree.nodes["Principled BSDF"]
    q.inputs["Base Color"].default_value = (*lin((0.905, 0.91, 0.92)), 1)
    q.inputs["Roughness"].default_value = 0.9
    bpy.context.object.data.materials.append(paper)

    # camera: a long lens, looking from behind the tee's right shoulder, fitted to the model
    az, el, fl = math.radians(-135), math.radians(35.3), 110.0
    d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    r = np.array([-math.sin(az), math.cos(az), 0.0])
    u = np.cross(d, r)
    tx = 18 / fl * 0.90
    ty = tx * size[1] / size[0] / 0.90 * 0.86
    at, dist = mid.astype(float), span * 3
    for _ in range(30):
        q_ = P[:: max(1, len(P) // 60000)] - at
        z = dist - q_ @ d
        x, y = q_ @ r / z, q_ @ u / z
        at = at + r * (x.max() + x.min()) / 2 * dist + u * (y.max() + y.min()) / 2 * dist
        dist *= max((x.max() - x.min()) / 2 / tx, (y.max() - y.min()) / 2 / ty)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.lens, cam.data.sensor_width, cam.data.clip_end = fl, 36, 500
    M4 = Matrix((Vector(r), Vector(u), Vector(d))).transposed().to_4x4()
    M4.translation = Vector(at + d * dist)
    cam.matrix_world = M4
    sc.collection.objects.link(cam)
    sc.camera = cam

    # light: a big softbox to the left and a little behind, a weak one by the camera, and a bright room
    def box(direction, size_, power):
        v = Vector(direction).normalized()
        L_ = bpy.data.lights.new("l", "AREA")
        L_.shape, L_.size, L_.energy = "DISK", size_ * span, power * span ** 2
        o = bpy.data.objects.new("l", L_)
        o.location = Vector(mid) + v * span * 4.5
        o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
        sc.collection.objects.link(o)
    box((-0.75, 0.42, 1.05), 1.5, 140)
    box((-0.5, -1.0, 0.55), 3.2, 42)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*lin((0.97, 0.98, 1.0)), 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.35

    sc.render.engine = "CYCLES"
    c = sc.cycles
    c.device, c.samples, c.use_adaptive_sampling, c.adaptive_threshold = "CPU", samples, True, 0.02
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 6, 3, 3, 2
    c.sample_clamp_indirect = 4
    sc.view_settings.view_transform, sc.view_settings.look = "Standard", "None"      # no film look: the paints keep their colour
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = *size, 100
    sc.render.image_settings.file_format, sc.render.image_settings.quality = "JPEG", 95
    sc.render.filepath = out
    bpy.ops.render.render(write_still=True)


# ================================================================== 3. the poster
def poster(pics, out, scale=3):
    tile = "".join(f'<figure><img src="file://{pics[h]}"><figcaption><b>{h:02d}</b>{n}</figcaption></figure>' for h, n in NAMES.items())
    doc = f"""<!DOCTYPE html><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1280px;padding:19px 42px 38px 29px;background:#0b1a2e;color:#fff;font-family:"Inter Display",Inter,sans-serif;font-feature-settings:"ss03","tnum"}}
header{{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:27px}}
header p{{font-size:16.5px;font-weight:700;letter-spacing:.045em;color:#74dfcb;word-spacing:.12em}}
header p i{{font-style:normal;padding:0 22px}}
h1{{font-size:65px;line-height:1.02;font-weight:800;letter-spacing:-.022em;margin-top:9px}}
header>p{{color:#ffc24a;padding-bottom:12px}}
main{{display:grid;grid-template-columns:repeat(4,1fr);gap:29px 16px}}
img{{display:block;width:100%;aspect-ratio:1.6;object-fit:cover;border-radius:5px}}
figcaption{{font-size:19.5px;font-weight:700;letter-spacing:-.003em;padding:13px 0 0}}
figcaption b{{color:#ffc24a;font-weight:800;margin-right:14px}}
</style><header><div><p>NEW YORK<i>/</i>MINI GOLF</p><h1>Countdown Eight</h1></div><p>COURSE PREVIEW<i>/</i>01 — 08</p></header><main>{tile}</main>"""
    with tempfile.TemporaryDirectory() as td:
        page = os.path.join(td, "p.html")
        open(page, "w", encoding="utf-8").write(doc)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{viewport:{{width:1280,height:640}},deviceScaleFactor:{scale}}});await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);"
              f"await p.locator('body').screenshot({{path:{json.dumps(out)}}});await b.close()}})()")
        subprocess.run(["node", "-"], input=js, text=True, check=True)
    print("wrote", out)


def main():
    a = sys.argv[1:]
    if a and a[0] == "--shoot":
        return shoot(a[1], a[2], (int(a[3]), int(a[4])), int(a[5]))
    draft, only = "--draft" in a, "--poster" in a
    out = a[a.index("--out") + 1] if "--out" in a else OUT
    holes = [int(x) for x in a if x.isdigit()] or list(NAMES)
    os.makedirs(out, exist_ok=True)
    size, samples = ((640, 400), 24) if draft else (SIZE, 72)
    pics = {h: os.path.join(out, f"hole-{h:02d}.jpg") for h in NAMES}
    if not only:
        with tempfile.TemporaryDirectory() as tmp:
            scenes(tmp)
            for h in holes:
                r = subprocess.run([sys.executable, os.path.abspath(__file__), "--shoot", f"{tmp}/{h}.pkl", pics[h], *map(str, size), str(samples)], capture_output=True, text=True)
                assert r.returncode == 0 and os.path.exists(pics[h]), r.stdout[-1500:] + r.stderr[-3000:]
                print("rendered", pics[h], flush=True)
    if all(os.path.exists(p) for p in pics.values()):
        poster(pics, os.path.join(out, "countdown-eight.png"), 1 if draft else 3)


if __name__ == "__main__":
    main()
