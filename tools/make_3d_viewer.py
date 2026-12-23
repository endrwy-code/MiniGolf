#!/usr/bin/env python3
"""One page to turn every hole round in 3D: the bare wood, the exploded frame, and the finished hole with the real print models.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_3d_viewer.py

Writes for-the-carpenter/skeleton/3d-viewer.html: one file, no internet or installs needed, works on a phone.
The wood comes from make_skeleton_model.py, the simple add-ons from make_skeleton_pack.py, and the printed parts from the
tools that make the print files (the statue from its 3MF files), so nothing here is drawn by hand. The colours come from
paint.py: a painted surface facing up shows the exact colour on the chart, and upright ones are a little darker. mm, z up.
"""
import base64, json, math, os, sys

import manifold3d as mf
import numpy as np
import trimesh

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M     # noqa: E402
import make_skeleton_pack as K      # noqa: E402
import make_hole02_print as P2      # noqa: E402
import make_hole03_print as P3      # noqa: E402
import make_hole04_print as P4      # noqa: E402
import make_hole06_print as P6      # noqa: E402
import paint                        # noqa: E402

OUT = os.path.join(M.OUT, "3d-viewer.html")
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "3d_viewer_page.html")
STATUE = os.path.join(M.ROOT, "holes", "01-statue-of-liberty", "statue", "kracken-60cm", "liberty-kracken-60cm-{}.3mf")
PLY, TEAL, GOLD = paint.rgb("wood"), (0.44, 0.66, 0.59), (0.95, 0.75, 0.24)
RED, BLUE = paint.rgb("red"), paint.rgb("blue")
CLOTH = dict(R1=(0.88, 0.48, 0.25), R2=(0.31, 0.47, 0.65), R3=(0.69, 0.48, 0.63), W1=(0.35, 0.63, 0.31), D1=(0.93, 0.79, 0.28), S1=(0.88, 0.34, 0.35), S2=(0.46, 0.72, 0.70))


# "All 8": where each hole's own (0, 0) goes when they stand side by side. Not the floor plan: that's venue/floor-plan.png.
LINEUP = {1: (0, 0), 2: (0, -1900), 3: (0, -3350), 4: (0, -4500), 5: (5500, -1300), 7: (5500, -2600), 8: (5500, -3900), 6: (5500, -5150)}
CAM = {4: (-2.0, 0.82), 5: (-2.25, 0.62), 6: (-2.72, 0.62)}                # where to look from first (round, up; radians), if not the usual spot


# ------------------------------------------------------------------ meshes
def of_solid(s):
    """A Solid (outline pushed out along N) as vertices and triangles."""
    rings = [np.asarray(s.outline, float)] + [np.asarray(c, float) for c in s.cuts]
    body = mf.CrossSection([rings[0]], mf.FillRule.NonZero)
    if body.area() == 0:
        body = mf.CrossSection([rings[0][::-1]], mf.FillRule.NonZero)
    for c in rings[1:]:
        cut = mf.CrossSection([c], mf.FillRule.NonZero)
        body -= cut if cut.area() else mf.CrossSection([c[::-1]], mf.FillRule.NonZero)
    m = body.extrude(s.t).to_mesh()
    v = np.asarray(m.vert_properties)[:, :3]
    f = np.asarray(m.tri_verts)
    w = s.o + v[:, :1] * s.U + v[:, 1:2] * s.V + v[:, 2:3] * s.N
    if np.dot(np.cross(s.U, s.V), s.N) < 0:
        f = f[:, ::-1]
    return w, f


def of_man(m, tol=0.0):
    if tol:
        m = m.simplify(tol)
    q = m.to_mesh()
    return np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts)


def edges(v, f, deg=24):
    t = trimesh.Trimesh(v, f, process=True)
    sharp = t.face_adjacency_edges[t.face_adjacency_angles > math.radians(deg)]
    return t.vertices[sharp].reshape(-1, 3)


def part(name, vf, rgb, kind, smooth=False, push=(0, 0, 0), letter="", size="", lines=True, turf=False):
    """16-bit positions in the part's own box: small, and within 0.05 mm here."""
    v, f = vf
    lo, hi = v.min(0), v.max(0)
    span = np.maximum(hi - lo, 1e-3)
    q = lambda p: base64.b64encode(np.round((p - lo) / span * 65535).clip(0, 65535).astype("<u2").tobytes()).decode()
    assert len(v) < 2 ** 32
    e = edges(v, f) if lines else np.zeros((0, 3))
    return dict(n=name, c=[round(x, 4) for x in rgb], k=kind, s=2 if turf else int(smooth), p=[round(float(x), 1) for x in push], l=letter, z=size,
                lo=[round(float(x), 3) for x in lo], sp=[round(float(x), 3) for x in span], v=q(v), i=base64.b64encode(f.astype("<u4").tobytes()).decode(), e=q(e) if len(e) else "")


# ------------------------------------------------------------------ the printed parts, put together
def mid(cs):
    x0, y0, x1, y1 = cs.bounds()
    return np.array([(x0 + x1) / 2, (y0 + y1) / 2])


def match(fixed, moving, guess, step=1.6):
    """The (x, y) shift that lays one cut face best on the other."""
    d = np.array(guess, float)
    while step > 0.04:
        tries = [d + step * np.array([i, j]) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        best = max(tries, key=lambda t: ((fixed ^ moving.translate(tuple(t))).area(), -abs(t - d).sum()))
        if np.allclose(best, d):
            step /= 2
        d = best
    return d


def load(path):
    t = trimesh.load(path)
    t = t.to_geometry() if hasattr(t, "to_geometry") else t
    t.merge_vertices()
    return mf.Manifold(mf.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))


def statue():
    """The three print files stacked back into one figure (the plates spread them out), base centred on (0, 0), facing the tee."""
    low, upper, top = (load(STATUE.format(n)) for n in ("1-bottom", "2-top", "3-flame"))
    H = low.bounding_box()[5]
    body, tip = sorted(upper.decompose(), key=lambda m: -m.volume())[:2]
    d = -mid(low.slice(3))
    low = low.translate((*d, 0))
    face, under = low.slice(H - 0.3), body.slice(0.3)
    d = match(face, under, mid(face) - mid(under))
    body = body.translate((*d, H))
    assert (face ^ under.translate(tuple(d))).area() > 0.97 * face.area()
    # the tablet's lower corner was printed upside down: turn it back and hang it under the rest of the tablet
    tip = tip.rotate((180, 0, 0))
    lid, gap = tip.slice(tip.bounding_box()[5] - 0.3), max((under.translate(tuple(d)) - face.offset(1.5)).decompose(), key=lambda c: c.area())
    t = match(gap, lid, mid(gap) - mid(lid))
    tip = tip.translate((*t, H - tip.bounding_box()[5]))
    assert (gap ^ lid.translate(tuple(t))).area() > 0.8 * gap.area()
    body += tip
    zt = body.bounding_box()[5]
    a, b = body.slice(zt - 0.3), top.slice(0.3)
    top = top.translate((*match(a, b, mid(a) - mid(b)), zt))
    return (low + body).rotate((0, 0, -90)), top.rotate((0, 0, -90))


def loop():
    e, mid = P3.P["phi"], (P3.P["phi"] + 180) / 2
    B, Q1, Q2 = P3.base_half(), P3.arc(e, mid, ((1, 1), (1, 1))), P3.arc(mid, 180, ((-1, -1), (-1, 1)))
    return P3.pk.union([B, Q1, Q2, P3.turned(Q2), P3.turned(Q1), P3.turned(B)])


def passengers():
    """{id: (figure on the car's floor at its own spot in the car, plain figure)}; the car's floor is z = 0, y + = left."""
    out = {}
    for fid, _, x0, x1, y0, y1, _ in P4.CAST:
        cx, cy = (x0 + x1) * 5, (y0 + y1) * 5
        if fid[0] == "R":
            near = min(P4.B["poles"], key=lambda p: (p[0] * 10 - cx) ** 2 + (p[1] * 10 - cy) ** 2)
            arm = 1 if near[1] * 10 > cy else -1
            m = P4.rider(fid, dict(R1="headphones", R2="beanie", R3="beret")[fid], arm)
            out[fid] = (m.translate((near[0] * 10, near[1] * 10 - arm * 50, 0)), m)
        elif fid[0] == "S":
            a, b = P4.sitter(fid, "bun" if fid == "S1" else "headphones", fid == "S2")
            m = a + b.translate((0, 0, P4.SEAT_TOP))
            out[fid] = ((m if cy > 0 else m.rotate((0, 0, 180))).translate((cx, 210 if cy > 0 else -210, 0)), m)
        else:
            m = P4.walker() if fid == "W1" else P4.doorway()
            out[fid] = (m.translate((cx, cy, 0)), m)
    return out


# ------------------------------------------------------------------ the scenes
def wood(h, P):
    shift = {6: {"Tee box": (-620, 0, 0), "Tunnel box": (0, 0, 0), "Green 1": (620, 0, 0), "Green 2": (620, -620, 0)}}.get(h)
    out = []
    for p in P:
        off = shift[p.box] if shift else (K.GAPS[h].get(p.box, 0), 0, 0) if h in K.GAPS else ((int(p.box[-1]) - 1) * 620, 0, 0)
        out.append(part(p.kind, of_solid(K.of_piece(p)), PLY, "w", push=[a + b for a, b in zip(p.push, off)], letter=p.letter,
                        size=f"{max(p.L, p.W)} × {min(p.L, p.W)} mm"))
    return out


def add_ons(h, P, W, R):
    """The team's parts: simple shapes from the team copy, with every printed part swapped for its real model."""
    S = K.dressed(h, P)
    coats = [paint.on_wood(h, p) for p in P]
    rest = [s for s in S[len(P):] if not s.stand_in]         # the plain stand-ins go: the real print models take their place
    out = [part(s.name, of_solid(s), s.rgb, "a", turf=s.name == "Grass", lines=s.skin is None and not s.thin and "Pole" not in s.name) for s in rest]
    on = [s.skin or getattr(s, "on", None) for s in rest]    # the board that a sheet of grass or a coat of paint lies on
    man = lambda n, m, rgb, tol, smooth=False: out.append(part(n, of_man(m, tol), rgb, "a", smooth, lines=False))
    if h == 1:
        man("Statue of Liberty, printed", R["statue"][0].translate((2850, 0, 200 + K.DZ)), TEAL, 0, True)
        man("Flame, printed", R["statue"][1].translate((2850, 0, 200 + K.DZ)), GOLD, 0, True)
    if h == 3:
        man("Loop, printed", R["loop"].translate((1720, 0, M.DECK)), RED, 0.05)
    if h == 4:
        for fid, (m, _) in R["people"].items():
            man("Passenger, printed", m.translate((0, 0, M.DECK)), CLOTH[fid], 0.35, True)
        for x, y in P4.B["poles"]:
            man("Pole cap, printed", P4.pole_cap().rotate((180, 0, 0)).translate((x * 10, y * 10, 355 + K.DZ)), (0.45, 0.47, 0.5), 0.1)
            man("Pole flange, printed", P4.flange().translate((x * 10, y * 10, 101 + K.DZ)), (0.45, 0.47, 0.5), 0.1)
        for x0, x1 in P4.seat_runs():
            n = int((x1 - x0) * 10 // 306)
            seats, L = (4, 306) if n else (2, 153)
            n = max(n, 1)
            for i in range(n):
                x = (x0 + x1) * 5 - n * L / 2 + i * L
                c = P4.seat_cover(seats)
                b = c.bounding_box()
                c = c.translate((-b[0], -b[1], -b[2]))
                for s in (1, -1):
                    q = c.translate((x, 212, 200 + K.DZ)) if s > 0 else c.rotate((0, 0, 180)).translate((x + L, -212, 200 + K.DZ))
                    man("Seat cover, printed", q, BLUE, 0.15)
    if h == 6:
        for i, n in enumerate(P6.ORDER):
            m, (x, y) = P6.stand(n, i + 1)
            man("Pipe stand, printed", m.rotate((0, math.degrees(P6.FALL), 0)).translate((x, y, M.FLOOR_TOP(x))), (0.45, 0.47, 0.5), 0.05)
        for i in range(4):
            man("Funnel wedge, printed", P6.wedge(i)[0].translate((1200, 0, M.DECK + 150)), paint.rgb("brown"), 0.05)
    lift(P, W, out, on, [s.skin is not None for s in rest])
    return out, [[round(x, 4) for x in (paint.rgb(c) if c else PLY)] for c in coats], coats


def lift(P, W, out, on, skin):
    """Pulling the finished hole apart: each add-on rises off the board it sits on, grass first, then what stands on the grass."""
    flat = [(p, w, [w["lo"][k] + w["sp"][k] for k in range(3)]) for p, w in zip(P, W) if abs(p.N[2]) > 0.9]
    for i, a in enumerate(out):
        lo, hi = a["lo"], [a["lo"][k] + a["sp"][k] for k in range(3)]
        if i < len(on) and on[i] is not None:
            w = W[next(j for j, p in enumerate(P) if p is on[i])]
            a["p"] = list(w["p"]) if skin[i] else [w["p"][0], w["p"][1], w["p"][2] + 130]      # paint stays on its board
            continue
        together = {"Main rope": [0, 0, 450], "Hanger": [0, 0, 450], "Felt curtain": [330, 0, 0], "Half pipe": [0, 0, 500], "Pipe stand": [0, 0, 400], "Foam on": [0, -600, 0]}
        move = next((v for k, v in together.items() if a["n"].startswith(k)), None)      # hole 7's ropes and hole 6's pipes move in one piece
        if move:
            a["p"] = move
            continue
        size = max(a["sp"][0] * a["sp"][1], 1)
        over = [(max(0, min(hi[0], h[0]) - max(lo[0], w["lo"][0])) * max(0, min(hi[1], h[1]) - max(lo[1], w["lo"][1])) / size, w, h) for _, w, h in flat]
        over = [o for o in over if o[0] > 0.15]
        if hi[2] < 5 and over:                                # the blue mat stays on the floor, under its island
            w = max(over, key=lambda o: o[0])[1]
            a["p"] = [w["p"][0], w["p"][1], 0]
        elif over:
            below = [o for o in over if o[2][2] <= lo[2] + 40]
            top = max(o[2][2] for o in below) if below else min(o[2][2] for o in over)
            use = [o for o in (below or over) if abs(o[2][2] - top) < 2]
            s = sum(o[0] for o in use)
            a["p"] = [round(sum(o[0] * o[1]["p"][k] for o in use) / s, 1) for k in range(3)]
            a["p"][2] += 300
        else:                                                 # the skyline: goes with the end board it stands against
            mid = [(l + h) / 2 for l, h in zip(lo, hi)]
            w = min(W, key=lambda w: sum((w["lo"][k] + w["sp"][k] / 2 - mid[k]) ** 2 for k in range(3)))
            a["p"] = [w["p"][0] * 1.25, w["p"][1], w["p"][2]]


def main():
    H = M.collect()
    R = dict(statue=[m.simplify(0.25) for m in statue()], loop=loop(), people=passengers())
    scenes = []
    for h, P in H.items():
        W = wood(h, P)
        add, coat, names = add_ons(h, P, W, R)
        scenes.append(dict(t=f"{h}  {M.NAMES[h]}", g="hole", d=f"{len(P)} pieces of plywood. Finished {K.SIZE[h]} mm.", paint=coat, coat=names, key=paint.KEY[h], cam=CAM.get(h), parts=W + add))
    one = lambda n, m, rgb, tol=0.05, smooth=False: part(n, of_man(m, tol), rgb, "a", smooth, lines=False)
    show = lambda t, d, parts: scenes.append(dict(t=t, g="print", d=d, parts=parts))
    show("Statue", "Hole 1. 60 cm tall, printed in three pieces. Model by The Kracken (CC BY 4.0).", [one("Statue", R["statue"][0], TEAL, 0, True), one("Flame", R["statue"][1], GOLD, 0, True)])
    show("Loop", "Hole 3. About 42 cm across: two base halves and four quarters.", [one("Loop", R["loop"], RED)])
    row, x = [], 0
    for fid, (_, m) in R["people"].items():
        b = m.bounding_box()
        row.append(one("Passenger " + fid, m.rotate((0, 0, 90)).translate((x, 0, 0)), CLOTH[fid], 0.35, True))
        x += 190
    show("Passengers", "Hole 4. Seven figures, about 28 cm standing. The two seated ones are shown without their bench.", row)
    show("Small parts", "Hole 4: a seat cover, a pole cap and a flange. Hole 2: a wheel filler (made again once the real wheels are measured).",
         [one("Seat cover", P4.seat_cover(4), BLUE), one("Pole cap", P4.pole_cap().translate((60, -70, 0)), (0.45, 0.47, 0.5)),
          one("Flange", P4.flange().translate((140, -70, 0)), (0.45, 0.47, 0.5)), one("Wheel filler", FILL().translate((230, -90, 0)), (0.35, 0.36, 0.4))])
    html = open(PAGE, encoding="utf-8").read().replace("/*DATA*/null", json.dumps(scenes, separators=(",", ":")))
    html = html.replace("/*PAINT*/null", json.dumps({k: [*paint.swatch(k)[:2], paint.css(k)] for k in (*paint.PAINT, *paint.OWN)})).replace("/*LINEUP*/null", json.dumps(LINEUP))
    open(OUT, "w", encoding="utf-8").write(html)
    print(f"{OUT}: {os.path.getsize(OUT) / 1e6:.1f} MB,", {s["t"]: len(s["parts"]) for s in scenes})


def FILL():
    m = P2.filler(*(P2.H2[k] * 10 for k in ("wheel_d", "wheel_t", "rail_gap")))[0]
    b = m.bounding_box()
    return m.translate((-b[0], -b[1], -b[2]))


if __name__ == "__main__":
    main()
