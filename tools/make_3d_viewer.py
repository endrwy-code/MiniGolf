#!/usr/bin/env python3
"""One page to turn every hole round in 3D: the bare wood, the exploded frame, and the finished hole with the real print models.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_3d_viewer.py

Writes for-the-carpenter/skeleton/3d-viewer.html: one file, no internet or installs needed, works on a phone.
The frames as they stand (28 Dec photos) and the last wood come from make_new_wood.py, the simple add-ons from make_skeleton_pack.py, the
foamboard from make_hole04_foam_print.py, and the printed parts from the tools that make the print files (the statue from its 3MF files).
What isn't in place yet is marked in TODO and NOW below: when a part arrives, take it out of TODO, change NOW, and re-run. The colours come from
paint.py: a painted surface facing up shows the exact colour on the chart, and upright ones are a little darker. mm, z up.
"""
import base64, json, math, os, sys

import manifold3d as mf
import numpy as np
import trimesh

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M     # noqa: E402
import make_skeleton_pack as K      # noqa: E402
import make_hole01_print as P1  # noqa: E402
import make_hole02_print as P2      # noqa: E402
import make_hole03_print as P3      # noqa: E402
import make_hole04_print as P4      # noqa: E402
import make_hole08_print as P8      # noqa: E402
import make_hole04_foam_print as F4  # noqa: E402
import make_new_wood as N           # noqa: E402
import wood_parts as W8             # noqa: E402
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
    low = low ^ (P1.pk.cyl(0, 0, -1, 19, 2 * P1.BASE_R) + P1.pk.cyl(0, 0, 18.99, 400, 600))      # her foot, rounded to the printed base
    return (low + body).rotate((0, 0, -90)), top.rotate((0, 0, -90))


def loop():
    e, mid = P3.P["phi"], (P3.P["phi"] + 180) / 2
    B, Q1 = P3.base_half(), P3.arc(e, mid, ("plug", "socket"))
    Q2, Q3 = P3.arc(mid, 180, ("plug", "plug")), P3.arc(mid, 180, ("plug", "socket"))
    return P3.pk.union([B, Q1, Q2, P3.turned(Q3), P3.turned(Q1), P3.turned(B)])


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


# ------------------------------------------------------------------ the course as it is (30 Dec)
CUP = 120                                                  # the team cut every ball hole at 12 cm (27 Dec)
STAGE = {3: {"Box 1": -200, "Box 2": 200}, 8: {"Box 1": -420, "Box 2": 420}}       # how far the boxes slide apart, where the pack's GAPS don't fit
# hole: (made and standing, still to come). Kept in step with STATUS.md.
NOW = {
    1: ("Grass on, painted twice.", "the statue and her base (3D prints, not printed yet)."),
    2: ("Grass and four wheels in, painted twice.", "the tyres, cut open and stuck on. The humps are only a proposal, so they aren't shown."),
    3: ("Road painted.", "the loop, a wider opening, the cup hole, two stools and the funnel (arriving 30 Dec), taxis, markings. The taxis may move to hole 7: not decided."),
    4: ("Painted twice. Standing passengers printed.", "poles and their holes (none seen in the cup-end box), foamboard windows and doors, the other passengers, stripe."),
    5: ("Painted and touched up.", "the numbers: how to put them on is still open."),
    6: ("Grass on, lid striped, pipes cut and fixed.", "back panel, stop board, felt curtain. Tap Exploded to see the pipes cross."),
    7: ("Platforms and bridge painted.", "towers, three supports, ropes, red paint."),
    8: ("Two boxes, 242.4 cm long, painted. No sign.", "the middle box, eight printed cylinders, ramp, four triangles."),
}
# names of add-ons that aren't in place yet, and what to say about them
TODO = {"Base under": "not printed yet", "Statue": "not printed yet", "Flame": "not printed yet", "Tyre": "to be cut open and stuck on", "Loop": "not reported printed", "Road marking": "not painted yet", "Taxi window": "comes with the taxi",
        "Checks": "comes with the taxi", "Wheel": "comes with the taxi", "Passenger, seated": "being printed", "Passenger, standing": "printed, not placed yet", "Pole, metal": "still to buy",
        "Pole cap": "being printed", "Pole flange": "being printed", "Foamboard": "at the print shop", "Blue stripe": "not reported painted", "Felt": "not reported done", "Foam on": "not reported done",
        "Main rope": "still to buy", "Hanger": "still to buy", "Red paint": "not painted yet", "Cylinder": "not printed yet"}
WOODWORKER = "from the woodworker, not in place yet"


def wider(p):
    """The holes as they were cut: 12 cm (the 24 Dec model says 10.8)."""
    p.cuts = [dict(c, d=CUP) if c.get("d") == M.CUP and c["what"] != "tunnel mouth" else dict(c) for c in p.cuts]
    return p


def pieces(h):
    """Every flat board of the hole: the frame as it stands, then the new boards, which carry the woodworker's numbers and .todo."""
    old = {M.key(p): p.letter for p in M.collect()[h]}
    P = N.built(h)
    for p in P:
        p.letter = old.get(M.key(p), "")
        p.todo = WOODWORKER if h == 8 and p.box == "Middle box" else None
        if p.todo:
            p.letter = "22" if p.kind.startswith("Deck") else "23" if p.kind == "Side board" else "24"
    if h == 3:                                             # the opening once it is widened; what is under it, read off the team's photo
        for p in P:
            p.cuts = [{**c, "a": 270, "b": 270, "u": 1585 if p.L > 1600 else 135} if c["what"] == "loop notch" else c for c in p.cuts]
        P = [p for p in P if not (p.kind == "Cross piece" and abs(p.o[0] - 1720) < 240)]
        for x, b in ((1697, "Box 1"), (1709, "Box 1"), (1720, "Box 2")):
            q = M.crosspiece(3, b, x, 600)
            q.letter, q.todo = "", None
            P.append(q)
    new = {3: ("Taxi half",), 6: ("Exit board", "Stop board"), 7: ("Tower leg half", "Tower bar")}.get(h, ())
    num = {"Taxi half": "7", "Exit board": "10", "Stop board": "11", "Tower leg half": "12", "Tower bar": "13"}
    for p in M.HOLES[h]():
        if p.kind in new:
            p.letter, p.todo = num[p.kind], WOODWORKER
            p.kind = {"Exit board": "Back panel"}.get(p.kind, p.kind)
            P.append(p)
    if h == 7:
        for x in N.SUPPORTS:
            q = M.Piece(7, "Bridge", "Bridge support", 200, M.LEG, (x - M.T / 2, -100, 0), M.Y, M.Z, push=(0, 0, -260))
            q.letter, q.todo = "14", WOODWORKER
            P.append(q)
    return [wider(p) for p in P]


def wood(h, P):
    shift = {6: {"Tee box": (-620, 0, 0), "Tunnel box": (0, 0, 0), "Green 1": (620, 0, 0), "Green 2": (620, -620, 0)}}.get(h)
    gaps = STAGE.get(h) or K.GAPS.get(h)
    out = []
    for p in P:
        off = shift[p.box] if shift else (gaps.get(p.box, 0), 0, 0) if gaps else ((int(p.box[-1]) - 1) * 620, 0, 0)
        q = part(p.kind, of_solid(K.of_piece(p)), PLY, "w", push=[a + b for a, b in zip(p.push, off)], letter=p.letter,
                 size=f"{max(p.L, p.W) / 10:g} × {min(p.L, p.W) / 10:g} cm")
        if p.todo:
            q["q"] = p.todo
        out.append(q)
    return out


def last_wood(h):
    """The woodworker's shaped pieces that aren't plain boards: the funnel, end strips and stools (hole 3), the ramp and triangles (hole 8)."""
    if h not in (3, 8):
        return [], []
    S = [s for s in N.new_pieces(h) if s.n != 7]
    out = []
    for s in S:
        n, what, a, b, *_ = N.BY[s.n]
        q = part(N.BY[s.n][2].split(",")[0], of_solid(s), PLY, "w", letter=str(n), size=f"{N.BY[n][3] / 10:g} × {N.BY[n][4] / 10:g} cm")
        q["q"] = WOODWORKER
        q["p"] = [0, -760, 0] if n in (8, 25, 26) else [0, 0, 560]
        if n in (5, 6):
            q["p"] = [-200, 0, 560]
        if h == 8 and n in (19, 20, 21):
            q["p"][0] = -420 if s.o[0] + s.outline[0][0] < 1200 else 420
        out.append(q)
    return out, [N.BY[s.n][7] for s in S]


def foamboard(P):
    """Hole 4's printed windows and doors, 5 mm boards, each on its own wall. The night skyline printed on them is shown as plain navy."""
    WHITE, FRAME, GLASS, LAMP = (0.96, 0.97, 0.98), (0.09, 0.10, 0.14), (0.10, 0.15, 0.30), (0.96, 0.76, 0.25)
    out, walls = [], [p for p in P if p.kind == "Side wall"]
    front = max((p for p in P if p.kind == "End wall"), key=lambda p: p.o[0])

    def put(k, a, place, skin):
        """place(u0, u1, z0, z1, off, thick) makes the block; off is the distance from the wall."""
        _, w, h, _, z = F4.P[k]
        door = k in "ABC"
        out.append(K.named(place(a, a + w, z, z + h, 0, 5, WHITE if door else FRAME), "Foamboard " + F4.P[k][0], skin=skin))
        if k == "L":
            out.append(K.named(place(a + 1.2, a + w - 1.2, z + 1.2, z + h - 1.2, 5, 1, LAMP), "Foamboard headlight", skin=skin))
        elif door:
            gh = 8.5 if k == "B" else 11.5
            top = z + h - (2.4 if k == "B" else 2.0)
            out.append(K.named(place(a + w / 2 - 3.5, a + w / 2 + 3.5, top - gh, top, 5, 1, GLASS), "Foamboard " + F4.P[k][0], skin=skin))
        else:
            out.append(K.named(place(a + 1, a + w - 1, z + 1, z + h - 1, 5, 1, GLASS), "Foamboard " + F4.P[k][0], skin=skin))
    for s in (1, -1):
        for inside in (False, True):
            def side_(a, b, z0, z1, off, t, c):
                y = sorted((s * (300 - off - t), s * (300 - off))) if inside else sorted((s * (312 + off), s * (312 + off + t)))
                return K.block(a * 10, b * 10, *y, z0 * 10, z1 * 10, c)
            for k, x in F4.placed(inside):
                mid = min(3599, max(1, (x + F4.P[k][1] / 2) * 10))
                put(k, x, side_, next(p for p in walls if p.o[1] * s > 0 and p.box == f"Box {int(mid // 1200) + 1}"))
    x0 = front.o[0] + 12
    for k, y in F4.FRONT:
        put(k, y, lambda a, b, z0, z1, off, t, c: K.block(x0 + off, x0 + off + t, 312 - b * 10, 312 - a * 10, z0 * 10, z1 * 10, c), front)
    return out


def wheels():
    """Hole 2: bare rims standing now (about 31 across, read from a photo), and the tyres that go round them."""
    out = []
    for x, y in ((1132, 389), (1944, 0), (2725, -389), (3525, 389)):
        ring = lambda r0, r1, t, c, n: out.append(K.named(K.Solid(K.ngon(r1, 48), (x - t / 2, y, 205), M.Y, M.Z, M.X, t, [K.ngon(r0, 48)], c), n))
        ring(146, 158, 26, K.STEEL, "Bike wheel, bare rim")
        ring(158, 205, 46, (0.16, 0.16, 0.18), "Tyre")
        out.append(K.named(K.Solid(K.ngon(24, 16), (x - 40, y, 205), M.Y, M.Z, M.X, 80, rgb=K.STEEL), "Bike wheel, bare rim"))
        for k in range(8):
            a = math.pi * k / 4
            c, s = math.cos(a), math.sin(a)
            out.append(K.named(K.Solid([(20, -2.5), (148, -2.5), (148, 2.5), (20, 2.5)], (x - 3, y, 205), (0, c, s), (0, -s, c), M.X, 6, rgb=K.STEEL), "Bike wheel, bare rim"))
    return out


def add_ons(h, P, W, R):
    """The team's parts: simple shapes from the team copy, with every printed part swapped for its real model."""
    gone = ("Blue mat", "Pipe under", "Skyline sign", "Cylinder", "Centre ramp", "Wedge", "Funnel board", "Bike wheel", "Window", "Door", "Cab ", "Headlight")      # dropped, or drawn from newer sizes here
    dress = [s for s in K.dressed(h, P)[len(P):] if not s.stand_in and not s.name.startswith(gone)]
    if h == 2:
        dress += wheels()
    if h == 4:
        dress += foamboard(P)
    if h == 7:                                             # the bridge's two long edges are to be red; its top stays grey
        br = next(p for p in P if p.kind == "Bridge")
        dress += [K.named(K.block(700, 2500, *sorted((s * 100, s * 101)), M.LEG, M.DECK, RED), "Red paint on the bridge's edge", skin=br) for s in (1, -1)]
    coats = ["brown" if p.kind == "Stop board" else paint.on_wood(h, p) for p in P]
    out = [part(s.name, of_solid(s), s.rgb, "a", turf=s.name == "Grass", lines=s.skin is None and not s.thin and "Pole" not in s.name) for s in dress]
    on = [s.skin or getattr(s, "on", None) for s in dress]    # the board that a sheet of grass or a coat of paint lies on
    man = lambda n, m, rgb, tol, smooth=False: out.append(part(n, of_man(m, tol), rgb, "a", smooth, lines=False))
    if h == 1:
        man("Base under the statue, printed", P1.base().rotate((0, 0, -90)).translate((2850, 0, M.DECK)), TEAL, 0.05)
        man("Statue of Liberty, printed", R["statue"][0].translate((2850, 0, 200 + K.DZ)), TEAL, 0, True)
        man("Flame, printed", R["statue"][1].translate((2850, 0, 200 + K.DZ)), GOLD, 0, True)
    if h == 3:
        man("Loop, printed", R["loop"].translate((1720, 0, M.DECK)), RED, 0.05)
    if h == 4:
        for fid, (m, _) in R["people"].items():
            man("Passenger, " + ("seated" if fid[0] == "S" else "standing"), m.translate((0, 0, M.DECK)), CLOTH[fid], 0.35, True)
        for x, y in P4.B["poles"]:
            man("Pole cap, printed", P4.pole_cap().rotate((180, 0, 0)).translate((x * 10, y * 10, 355 + K.DZ)), (0.45, 0.47, 0.5), 0.1)
            man("Pole flange, printed", P4.flange().translate((x * 10, y * 10, 101 + K.DZ)), (0.45, 0.47, 0.5), 0.1)
    if h == 8:
        for i, (x, y) in enumerate(W8.P8L["bump"]):
            c = P8.COLOURS[i % 4]
            man(f"Cylinder {i + 1}, printed", P8.cylinder().translate((x, 400 - y, M.DECK)), tuple(v / 255 for v in c[1]), 0.05)
    lift(P, W, out, on, [s.skin is not None for s in dress])
    for a in out:
        why = next((v for k, v in TODO.items() if a["n"].startswith(k)), None)
        if why:
            a["q"] = why
    return out, coats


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
    H = {h: pieces(h) for h in M.HOLES}
    R = dict(statue=[m.simplify(0.25) for m in statue()], loop=loop(), people=passengers())
    scenes = []
    for h, P in H.items():
        W = wood(h, P)
        extra, colours = last_wood(h)
        add, names = add_ons(h, P, W, R)
        W, names = W + extra, names + colours
        if h == 8:                                        # today the two old boxes stand end to end: the cup end is 120 cm nearer
            for w, p in zip(W, P):
                if p.box == "Box 2":
                    w["t"] = -1200
        coat = [[round(x, 4) for x in (paint.rgb(c) if c else PLY)] for c in names]
        size = "362.4 × 82.4 × 26.5" if h == 8 else " × ".join(f"{float(v) / 10:g}" for v in K.SIZE[h].replace("L-shape, ", "").split(" × "))
        done, left = NOW[h]
        scenes.append(dict(t=f"{h}  {'Boardwalk Roll' if h == 5 else M.NAMES[h]}", g="hole", d=f"{size} cm, planned.", done=done, left=left, paint=coat, coat=names, key=paint.KEY[h], cam=CAM.get(h), parts=W + add))
    one = lambda n, m, rgb, tol=0.05, smooth=False: part(n, of_man(m, tol), rgb, "a", smooth, lines=False)
    show = lambda t, d, parts: scenes.append(dict(t=t, g="print", d=d, parts=parts))
    show("Statue", "Hole 1. 60 cm tall, the three pieces and the base twist together. Model by The Kracken (CC BY 4.0).", [one("Statue", R["statue"][0], TEAL, 0, True), one("Flame", R["statue"][1], GOLD, 0, True)])
    show("Loop", "Hole 3. About 42 cm across: two base halves and four quarters that click together, no screws.", [one("Loop", R["loop"], RED)])
    row, x = [], 0
    for fid, (_, m) in R["people"].items():
        b = m.bounding_box()
        row.append(one("Passenger " + fid, m.rotate((0, 0, 90)).translate((x, 0, 0)), CLOTH[fid], 0.35, True))
        x += 190
    show("Passengers", "Hole 4. Seven figures, about 28 cm standing. The two seated ones are shown without their bench.", row)
    show("Small parts", "Hole 4: a pole cap, a flange, and a seat cover (the first to drop if time runs out). Hole 2: a wheel filler (made again once the wheels are measured).",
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
