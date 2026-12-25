#!/usr/bin/env python3
"""Two building manuals with no 3D printing (team, 25 Dec): hole 3 with a wooden loop, hole 8 with wooden bumpers, ramp, wedges and sign.

Usage:  PYTHONPATH=/tmp/bpylib python3 tools/make_wood_manuals.py            both manuals (about 8 minutes; Blender as in make_poster.py)
        ... --draft                                                          small, quick pictures
        ... --pages                                                          only the pages again, with the pictures already made
Writes: docs/wood-version/Hole-3-Loop-in-wood.pdf and Hole-8-Pinball-in-wood.pdf
Sizes come from wood_parts.py and make_skeleton_model.py, so a drawing can't disagree with the parts. Sizes on the pages are in cm.
"""
import html, json, math, os, pickle, subprocess, sys

import manifold3d as mf
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_skeleton_model as M      # noqa: E402
import make_skeleton_pack as K       # noqa: E402
import make_3d_viewer as V           # noqa: E402
import make_poster as POST           # noqa: E402
import paint                         # noqa: E402
import wood_parts as W               # noqa: E402
import wood_pictures as X            # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "wood-version")
TMP = os.path.join(os.environ.get("WOOD_TMP", "/tmp"), "wood-manual-pictures")
ISSUE = "25 Dec, issue 1"
L, P8, T, t = W.L, W.P8, W.T, W.t
cm = lambda mm: f"{mm / 10:.1f}".rstrip("0").rstrip(".")


# ================================================================== the pictures
def solid(m, move=(0, 0, 0), turn=None):
    if turn:
        m = m.rotate(turn)
    return m.translate(tuple(float(q) for q in move))


def piece(p, k=0.0, extra=(0, 0, 0)):
    v, f = V.of_solid(K.of_piece(p, k))
    return v + np.array(extra, float), f


def screw(at, way, length=40, r=2.2):
    """A wood screw with its head at `at`, pointing along `way`."""
    w = np.array(way, float) / np.linalg.norm(way)
    a = np.array(at, float)
    m = mf.Manifold.cylinder(length, r, r * 0.6, 12) + mf.Manifold.cylinder(4, r * 2.2, r, 16)
    z = np.array([0, 0, 1.0])
    ax, c = np.cross(z, w), float(z @ w)
    if np.linalg.norm(ax) < 1e-6:
        R = np.eye(3) if c > 0 else np.diag([1, -1, -1.0])
    else:
        q = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
        R = np.eye(3) + q + q @ q / (1 + c)
    g = m.to_mesh()
    return np.asarray(g.vert_properties)[:, :3] @ R.T + a, np.asarray(g.tri_verts)


def arrow(a, b, r=5):
    a, b = np.array(a, float), np.array(b, float)
    n = np.linalg.norm(b - a)
    v1, f1 = screw(a, b - a, 1)                               # only for its turning: build a shaft and a head along z, then turn
    m = mf.Manifold.cylinder(n - r * 5, r, r, 16) + mf.Manifold.cylinder(r * 5, r * 2.6, 0.2, 24).translate((0, 0, n - r * 5))
    w = (b - a) / n
    z = np.array([0, 0, 1.0])
    ax, c = np.cross(z, w), float(z @ w)
    q = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    R = np.eye(3) + q + q @ q / (1 + c) if c > -0.999 else np.diag([1, -1, -1.0])
    g = m.to_mesh()
    return np.asarray(g.vert_properties)[:, :3] @ R.T + a, np.asarray(g.tri_verts)


def mid(m):
    if hasattr(m, "bounding_box"):
        b = m.bounding_box()
        return [(b[i] + b[i + 3]) / 2 for i in range(3)]
    return ((m[0].min(0) + m[0].max(0)) / 2).tolist()


def exploded_box(P, box, k=0.55):
    parts, lab, n = [], {}, {}
    for p in [q for q in P if q.box == box]:
        m = piece(p, k)
        parts.append((m, "new"))
        n[p.letter] = n.get(p.letter, 0) + 1
        lab[p.letter + " " * (n[p.letter] - 1)] = (np.array(p.at(*np.mean(np.array(p.outline), 0), 12.0 if p.N[2] >= -0.5 else 0.0)) + k * np.array(p.push)).tolist()
    return parts, lab


def pictures():
    H = M.collect()
    P3, P_8 = H[3], H[8]
    lp, F = W.loop_parts(), W.fence_layers()
    fence = [((v, f), "yellow") for _, _, v, f in F]
    R, Y = L["r"], (W.X0, 0, W.ROAD)
    pics = {}
    # ---------------------------------------------------------------- hole 3
    cut = {"side right", "lip right"}
    pics["how"] = dict(parts=[(m, "new") for k, m in lp.items() if k not in cut] + fence + [(POST.tube(W.ball_path(), 4.5), "path"), (arrow((480, -56, 21), (640, -57, 21), 6), "path")],
                       az=-62, el=22, size=(1700, 1150), fill=0.94,
                       labels={"in": (-600, 62, 21), "out": (640, -57, 21), "fence": (-185, 40, 250), "lane": (130, 118, 20)})
    for b, name in (("Box 1", "road1"), ("Box 2", "road2")):
        parts, lab = exploded_box(P3, b)
        pics[name] = dict(parts=parts, az=-125, el=30, size=(1500, 800), labels=lab)
    # both skins wrapped round the two discs that came out of the side boards, held off each other by three scraps
    disc = mf.Manifold.cylinder(T, R, R, 120).rotate((90, 0, 0))
    wrap = lambda y: POST.tube([((R + 9) * math.sin(q), y, R - (R + 9) * math.cos(q)) for q in np.linspace(0.62, 2 * math.pi - 0.62, 70)], 4)
    pics["bend"] = dict(parts=[(disc.translate((0, y, R)), "old") for y in (-88, 100)] + [(W.box(-14, 14, -88, 88, -6, 6).rotate((0, 0, 0)).translate((130 * math.cos(q), 0, R + 130 * math.sin(q))), "old") for q in (0.5, 2.6, 4.7)] +
                        [(lp["skin A"], "new"), (lp["skin B"], "new")] + [(wrap(y), "string") for y in (-70, 10, 85)],
                        az=-62, el=20, size=(1300, 1000), labels={"disc": (-70, -100, 250), "rope": (170, -70, 330), "tongue": (180, -60, 0), "tongue ": (-200, 60, 0)})
    pics["panels"] = dict(parts=[(solid(lp["side left"], (-270, 60, 0)), "new"), (solid(lp["lip left"], (-270, 190, 0)), "new"),
                                 (solid(lp["side right"], (270, 180, 0)), "new"), (solid(lp["lip right"], (270, 50, 0)), "new")],
                          az=-112, el=18, size=(1700, 800), labels={"L1": (-430, 171, 60), "L4": (-430, 315, 60), "L1 ": (430, 60, 60), "L4 ": (430, -75, 60)})
    down = lambda m, up=0: solid(m, (0, 0, 125 + up), (-90, 0, 0))              # the left side board lies on the table, lip down
    left, ties, skins = ["side left", "lip left"], ["tie top", "tie far", "tie near"], ["skin A", "skin B"]
    pics["flat1"] = dict(parts=[(down(lp[k]), "old") for k in left] + [(down(lp[k]), "new") for k in ties], az=-70, el=42, size=(1300, 950),
                         labels={"L2": (0, 413, 235), "L2 ": (211, 202, 235), "L2  ": (-211, 202, 235)})
    pics["flat2"] = dict(parts=[(down(lp[k]), "old") for k in left + ties] + [(down(lp["skin A"], 0), "new"), (down(lp["skin B"], 0), "new")], az=-70, el=42, size=(1300, 950),
                         labels={"A": (-190, 260, 245), "B": (190, 260, 245), "join": (0, 404, 245)})
    pics["close"] = dict(parts=[(down(lp[k]), "old") for k in left + ties + skins] + [(down(lp["side right"], 190), "new"), (down(lp["lip right"], 230), "new")] +
                         [(screw((x, y, 640), (0, 0, -1), 60, 3.4), "steel") for x, y in ((-18, 413), (18, 413), (211, 184), (211, 220), (-211, 184), (-211, 220))],
                         az=-70, el=34, size=(1300, 1050), labels={"L1 + L4": (-200, 40, 445)})
    base = [f"base {i}" for i in (1, 2, 3)]
    pics["base"] = dict(parts=[(solid(m, (0, 0, 150)), "old") for k, m in lp.items() if k not in base] + [(solid(lp[k], (0, 0, 40 * i - 60)), "new") for i, k in enumerate(base)] +
                        [(screw((x, y, -170), (0, 0, 1), 50, 3.4), "steel") for x in (-180, -100, 100, 180) for y in (-116, 116)],
                        az=-125, el=16, size=(1300, 1050), labels={"L6": (-229, -100, -29), "L6 ": (-229, -100, 9), "L6  ": (-229, -100, -69)})
    pics["fence"] = dict(parts=[(m, "old") for k, m in lp.items() if k not in cut] + fence, az=-60, el=20, size=(1500, 1150), fill=0.95,
                         labels={"L7": (-196, 48, 260), "L8": (150, -8, 10), "L8 ": (-190, 8, 10)})
    drop = [(solid(m, (W.X0, 0, W.ROAD + 330)), "new") for m in lp.values()] + [((v + np.array([W.X0, 0, W.ROAD + 330]), f), "yellow") for _, _, v, f in F]
    near = [p for p in P3 if p.box in ("Box 1", "Box 2")]
    clip = W.box(1080, 2360, -330, 330, -5, 300)
    road = [(clip_mesh(piece(p), clip), "old") for p in near]
    pics["drop"] = dict(parts=[q for q in road if q[0] is not None] + drop + [(arrow((W.X0, 0, 470), (W.X0, 0, 330), 9), "path")], az=-125, el=30, size=(1300, 1150),
                        labels={"notch": (W.X0 - 120, -125, 165), "F": (1520, -60, 153)})
    whole = [(piece(p), "old") for p in P3 if p.box != "Taxis"]
    here = lambda m: solid(m, Y)
    pics["street"] = dict(parts=whole + [(here(m), "new") for m in lp.values()] + [((v + np.array(Y), f), "yellow") for _, _, v, f in F] + [(solid(m, (0, 0, W.ROAD)), "new") for m in W.funnel()] +
                          [(piece(p), "new") for p in P3 if p.box == "Taxis"] + [(foam(), "foam"), (W.box(2443, 2450, -300, 0, W.ROAD, W.ROAD + 60), "foam")],
                          az=-122, el=34, size=(1700, 1050), fill=0.96, labels={"loop": (W.X0, 0, W.ROAD + 437), "L3": (1270, 205, 265), "L3 ": (1270, -145, 265), "taxi 1": (2462, -150, 262), "taxi 2": (2962, 150, 262), "foam": (3270, 60, 215)})
    # ---------------------------------------------------------------- hole 8
    parts, lab = exploded_box(P_8, "Box 1", 0.5)
    pics["pin1"] = dict(parts=parts, az=-125, el=32, size=(1500, 850), labels=lab)
    rp, ex = W.ramp_parts(), dict(skin=(0, 0, 170), cleat=(0, 0, -70))
    x0 = P8["ramp"][0]
    pics["ramp"] = dict(parts=[(solid(m, ex.get(k.split()[0], (0, {"rib 1": -70, "rib 3": 70}.get(k, 0), 0))), "new") for k, m in rp.items()], az=-118, el=26, size=(1500, 950),
                        labels={"P8": (x0 + 300, 0, 220), "P1": (x0 + 120, -190, 15), "P1 ": (x0 + 120, 184, 15), "P1  ": (x0 + 480, 0, 15), "P2": (x0 + 268, -60, 38), "P2 ": (x0 + 338, 60, 38), "P3": (x0 + 180, -92, -58), "P3 ": (x0 + 420, -92, -58)})
    deck = [(piece(p), "old") for p in P_8]
    up = lambda m: solid(m, (0, 0, W.ROAD))
    pics["rampon"] = dict(parts=[(clip_mesh(m, W.box(780, 1620, -260, 260, 100, 300)), k) for m, k in deck if clip_mesh(m, W.box(780, 1620, -260, 260, 100, 300)) is not None] +
                          [(up(rp[k]), "new") for k in ("cleat 1", "cleat 2")] + [(solid(m, (0, 0, W.ROAD + 150)), "new") for k, m in rp.items() if "cleat" not in k] +
                          [(arrow((1200, 0, W.ROAD + 140), (1200, 0, W.ROAD + 30), 7), "path")], az=-112, el=30, size=(1500, 950),
                          labels={"P3": (x0 + 180, -92, W.ROAD + 12), "P3 ": (x0 + 420, -92, W.ROAD + 12), "joint": (1200, -240, W.ROAD)})
    wp = W.wedge_parts(0, "right")
    pics["wedge"] = dict(parts=[(solid(m, (0, 0, 95) if k == "lid" else (0, 0, 0)), "new") for k, m in wp.items()] + [(W.box(-190, 190, -412, -400, -165, 100), "old"), (W.box(-190, 190, -400, -210, -12, 0), "old")] +
                         [(screw((x, -440, 169), (0, 1, 0), 40, 2.6), "steel") for x in (-50, 50)] + [(screw((x, y, 235), (0, 0, -1), 40, 2.6), "steel") for x, y in ((-42, -352), (42, -352), (-14, -324), (22, -332))],
                         az=118, el=34, size=(1500, 1000), labels={"P6": (0, -360, 175), "P4": (60, -345, 40), "P5": (-60, -345, 40), "rail": (150, -400, 80)})
    sq = lambda ln, at: mf.CrossSection([np.array([(-45, -45), (45, -45), (45, 45), (-45, 45)], float)], mf.FillRule.NonZero).extrude(ln).translate(at)
    oc = mf.CrossSection([np.array(W.octagon(90))], mf.FillRule.NonZero)
    lay = lambda m, y: m.rotate((0, 90, 0)).translate((0, y, 45))
    pics["post"] = dict(parts=[(lay(sq(560, (0, 0, 0)), 330), "new"), (lay(oc.extrude(560), 170), "new")] + [(oc.extrude(P8["bump_h"]).translate((60 + 150 * i, 10, 0)), "new") for i in range(4)],
                        az=-108, el=32, size=(1500, 900), labels={"1": (0, 330, 90), "2": (0, 170, 90), "3": (60, 10, 158)})
    dk = W.box(-170, 170, -150, 150, -12, 0)
    pics["fix"] = dict(parts=[(dk, "old"), (solid(oc.extrude(P8["bump_h"]), (0, 0, 90)), "new")] + [(screw((x, 0, -110), (0, 0, 1), 60, 3), "steel") for x in (-22, 22)], az=-118, el=8, size=(1100, 1000),
                       labels={"deck": (-170, -150, -6), "screws": (22, 0, -90)})
    sp = W.sign_parts()
    endb = next(p for p in P_8 if p.letter == "D" and p.o[0] > 2000)
    pics["sign"] = dict(parts=[(piece(endb), "old")] + [(solid(sp["sign"], (90, 0, W.ROAD)), "new")] + [(solid(sp[k], (200, 0, W.ROAD)), "new") for k in ("batten 1", "batten 2")], az=52, el=16, size=(1500, 1000),
                        labels={"P9": (2505, 150, 420), "P7": (2627, 88, 330), "P7 ": (2627, -137, 330), "D": (2412, -330, 120)})
    bits = [(up(m), "blue") for k, m in rp.items()] + [(up(m), "yellow") for q in P8["wedge"] for m in W.wedge_parts(*q).values()] + \
           [(up(W.bumper(*q)), c) for q, c in zip(P8["bump"], P8["bump_col"])] + [(up(m), "blue") for m in sp.values()]
    pics["all8"] = dict(parts=deck + bits, az=-122, el=40, size=(1700, 1000), fill=0.96,
                        labels={str(i + 1): (x, 400 - y, W.ROAD + 158) for i, (x, y) in enumerate(P8["bump"])})
    return pics


def foam():
    m = mf.Manifold.cylinder(560, 32, 32, 40).rotate((90, 0, 0)).translate((3300, 280, W.ROAD + 34))
    return m ^ W.box(3200, 3300, -300, 300, W.ROAD, W.ROAD + 80)


def clip_mesh(vf, clip):
    m = mf.Manifold(mf.Mesh(np.array(vf[0], np.float32, order="C"), np.array(vf[1], np.uint32, order="C")))
    assert m.status() == mf.Error.NoError
    m = m ^ clip
    if m.is_empty():
        return None
    q = m.to_mesh()
    return np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts)


def cover(h, out, draft):
    """The finished, painted hole, by the poster's studio."""
    P = M.collect()[h]
    items = []

    def put(m, mat, smooth=0, rgb=None, move=(0, 0, 0)):
        if hasattr(m, "to_mesh"):
            q = m.to_mesh()
            m = np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts)
        items.append(dict(v=(np.asarray(m[0], float) + np.array(move, float)).astype(np.float32), f=np.asarray(m[1], np.int32), mat=mat, smooth=smooth, shade=None, rgb=rgb))
    for p in P:
        put(V.of_solid(K.of_piece(p)), paint.on_wood(h, p) or "bare")
    drop = ("Loop", "Funnel board", "Cylinder, 3D printed", "Centre ramp", "Wedge", "Skyline sign")
    for s in K.dressed(h, P)[len(P):]:
        if s.name not in drop and not s.stand_in:
            key = next((k for k in paint.PAINT if np.allclose(s.rgb, paint.rgb(k), atol=0.002)), None)
            put(V.of_solid(s), key or "print", rgb=tuple(s.rgb), move=(0, 62, 0) if s.name == "Road marking" else (0, 0, 0))      # the dashes point into the loop
    at = (W.X0, 0, W.ROAD)
    text = []
    if h == 3:
        for k, m in W.loop_parts().items():
            put(m, "darkgrey" if "base" in k else "red", 1 if "skin" in k or "lip" in k or "side" in k else 0, move=at)
        for _, _, v, f in W.fence_layers():
            put((v, f), "yellow", 1, move=at)
        for m in W.funnel():
            put(m, "lightgrey", move=(0, 0, W.ROAD))
        put(foam(), "print", 1, rgb=X.LOOK["foam"])
        items.append(dict(ball=(300, 62, W.ROAD + 22.4), r=21.35, mat="ball"))
    else:
        up = (0, 0, W.ROAD)
        for m in W.ramp_parts().values():
            put(m, "blue", 1, move=up)
        for q in P8["wedge"]:
            for m in W.wedge_parts(*q).values():
                put(m, "yellow", move=up)
        for q, c in zip(P8["bump"], P8["bump_col"]):
            put(W.bumper(*q), c, move=up)
        for k, m in W.sign_parts().items():
            put(m, "sign", move=up)
        items.append(dict(ball=(190, 0, W.ROAD + 21.4), r=21.35, mat="ball"))
        text.append(("MIDNIGHT PINBALL", 48, (2411.6, 0, 306), (0, -1, 0), (0, 0, 1), "white"))
        for u0, u1, zt in ((0, 120, 250), (240, 330, 310), (440, 560, 330), (650, 740, 280), (120, 240, 160), (330, 440, 210), (740, 824, 190)):
            k = max(2, round((u1 - u0) / 30))
            for i in range(k):
                for z in np.arange(152, zt - 22, 32):
                    if (i * 7 + int(z) // 32 * 5 + u0) % 4 == 0:
                        continue
                    y, z_ = u0 + (i + 0.5) * (u1 - u0) / k - 412, z + 205
                    put(([(2411.4, y - 6.5, z_), (2411.4, y + 6.5, z_), (2411.4, y + 6.5, z_ + 17), (2411.4, y - 6.5, z_ + 17)], [(0, 1, 2), (0, 2, 3)]), "window")
    for p in P:
        for c in p.cuts:
            if c["shape"] == "round" and c["d"] > 100:
                put(W.mf.Manifold.cylinder(60, 57, 57, 48).translate((*p.at(c["u"], c["v"], 0)[:2], W.ROAD - 74)) - W.mf.Manifold.cylinder(62, 55, 55, 48).translate((*p.at(c["u"], c["v"], 0)[:2], W.ROAD - 72)), "cup")
    path = out + ".pkl"
    pickle.dump(dict(h=h, items=items, text=text, colours={k: paint.rgb(k) for k in (*paint.PAINT, *paint.OWN)}), open(path, "wb"))
    size, n = ((640, 400), 24) if draft else ((1760, 1100), 72)
    r = subprocess.run([sys.executable, os.path.join(HERE, "make_poster.py"), "--shoot", path, out, *map(str, size), str(n)], capture_output=True, text=True)
    assert r.returncode == 0 and os.path.exists(out), r.stderr[-2500:]


def main():
    a = sys.argv[1:]
    draft = "--draft" in a
    W.check()
    os.makedirs(TMP, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    pics = pictures()
    only = [q for q in a if not q.startswith("--")]
    if "--pages" not in a:
        got = X.draw({k: v for k, v in pics.items() if not only or k in only}, TMP, draft)
        old = json.load(open(os.path.join(TMP, "made.json"))) if only and os.path.exists(os.path.join(TMP, "made.json")) else {}
        json.dump({**old, **got}, open(os.path.join(TMP, "made.json"), "w"))
        for h in (3, 8):
            if not only or f"cover{h}" in only:
                cover(h, os.path.join(TMP, f"cover{h}.jpg"), draft)
    import wood_pages
    wood_pages.build(json.load(open(os.path.join(TMP, "made.json"))), TMP, OUT, ISSUE)


if __name__ == "__main__":
    main()
