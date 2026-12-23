#!/usr/bin/env python3
"""Hole 6's printed helpers for the crossing pipes: four stands that hold the two upper half pipes, and the four funnel wedges.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole06_print.py

Writes for-the-printer/hole-06-pipes/: one 3MF, preview.png and summary.json. The pipes' routes come from make_skeleton_pack.py, so each
stand has the right height and slope for its place on the sloping box floor. One to four dots on its side say which is which. mm.
It fails if a stand comes closer than 3 to the low pipe, or a wedge covers a mouth.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M          # noqa: E402
import make_skeleton_pack as K           # noqa: E402
import print_kit as pk                   # noqa: E402

ORDER = ["left front", "middle front", "left bend", "middle bend"]          # 1 to 4 dots
FALL = math.atan(M.FLOOR_FALL)


def tube(pts, r):
    """A solid rod along the pipe's middle line, a little past both ends."""
    out = []
    for a, b in zip(pts, pts[1:]):
        a, b = np.array(a, float), np.array(b, float)
        L = np.linalg.norm(b - a)
        d = (b - a) / L
        pitch, yaw = math.degrees(math.acos(d[2])), math.degrees(math.atan2(d[1], d[0]))
        out.append(mf.Manifold.cylinder(L + 80, r, r).translate((0, 0, -40)).rotate((0, pitch, yaw)).translate(tuple(a)))
    return pk.union(out)


def stand(name, dots):
    pipe, s = K.STANDS[name]
    x, y, z = K.pipe_at(pipe, s)
    yaw = math.degrees(math.atan2(K.PIPES[pipe][-1][1] - K.PIPES[pipe][0][1], K.PIPES[pipe][-1][0] - K.PIPES[pipe][0][0]))
    seat = z - K.PIPE_OD / 2
    body = pk.prism(pk.round_rect(-17, 17, -29, 29, 5), M.FLOOR_TOP(x) - 40, seat + 16)
    for i in range(dots):                                        # on the flat face toward the mouths
        body -= mf.Manifold.sphere(3.5, 24).translate((-17 - 1.0, -5 * (dots - 1) + 10 * i, M.FLOOR_TOP(x) + 30))
    body = body.rotate((0, 0, yaw)).translate((x, y, 0))
    body -= tube(K.PIPES[pipe], K.PIPE_OD / 2 + 0.4)
    low = tube(K.PIPES["right"], K.PIPE_OD / 2 + 4)
    body -= low + low.translate((0, 0, 25)) + low.translate((0, 0, 50))
    # flat on the sloping box floor: turn the floor level, cut there
    body = body.translate((-x, -y, -M.FLOOR_TOP(x))).rotate((0, -math.degrees(FALL), 0)).trim_by_plane((0, 0, 1), 0)
    body = max(body.decompose(), key=lambda m: m.volume())
    flat = body.slice(0.2)
    cx, cy = [(flat.bounds()[i] + flat.bounds()[i + 2]) / 2 for i in (0, 1)]
    for dx in (-10, 10):
        body -= pk.cyl(cx + dx, cy, -1, 18, pk.SCREW_D)
    return body.simplify(0.01), (x, y)


def wedge(i):
    """A flat-backed wedge with a round nose, two pilot holes in its back: screwed on through the front board from inside the box."""
    t = np.array(K.funnel_wedges()[i], float) - (1200, 0)
    cs = mf.CrossSection([t if np.linalg.det([t[1] - t[0], t[2] - t[0]]) > 0 else t[::-1]], mf.FillRule.NonZero)
    cs = cs.offset(-4, mf.JoinType.Miter, 4.0).offset(4, mf.JoinType.Round, 2.0, 32) + (cs ^ mf.CrossSection.square((30, 2000)).translate((-30, -1000)))
    m = cs.extrude(40)
    y0, y1 = sorted((t[0][1], t[2][1]))
    ys = [y1 - 15, y1 - 45] if i == 0 else [y0 + 15, y0 + 45] if i == 3 else [(y0 + y1) / 2 - 25, (y0 + y1) / 2 + 25]
    for y in ys:
        m -= mf.Manifold.cylinder(23, pk.SCREW_D / 2, pk.SCREW_D / 2).rotate((0, -90, 0)).translate((1, y, 20))
    return m, ys


def main():
    folder = os.path.join(pk.OUT, "hole-06-pipes")
    stands = [stand(n, i + 1) for i, n in enumerate(ORDER)]
    low = K.PIPES["right"]
    wedges = [wedge(i) for i in range(4)]
    front = next(p for p in M.HOLES[6]() if p.kind == "Tunnel front")
    for (m, ys), t in zip(wedges, K.funnel_wedges()):
        for y in ys:                                             # the screws land in wood, clear of the mouths
            assert all(abs(front.at(c["u"], 0)[1] - y) > c["d"] / 2 + 5 for c in front.cuts), y
    objs, x = [], 0.0
    for (m, _), n in zip(stands, ORDER):
        q = K.PIPES[K.STANDS[n][0]]
        m = m.rotate((0, 0, -math.degrees(math.atan2(q[-1][1] - q[0][1], q[-1][0] - q[0][0]))))      # square to the bed
        b = m.bounding_box()
        objs.append(("stand-" + n.replace(" ", "-"), m.translate((x - b[0], -b[1], -b[2]))))
        x += b[3] - b[0] + 12
    y0 = max(m.bounding_box()[4] for _, m in objs) + 12
    x = 0.0
    for (m, _), n in zip(wedges, ("left-side", "between-left-and-middle", "between-middle-and-right", "right-side")):
        b = m.bounding_box()
        if x + b[3] - b[0] > pk.ROOM[0]:
            x, y0 = 0.0, max(q.bounding_box()[4] for _, q in objs) + 12
        objs.append(("wedge-" + n, m.translate((x - b[0], y0 - b[1], -b[2]))))
        x += b[3] - b[0] + 12
    plates = [pk.plate(folder, "hole-06-pipe-stands-and-wedges.3mf", objs, "Hole 6: four pipe stands and four funnel wedges", plastic="PLA", nozzle="0.6", walls=2, infill=10, air_ok=30, extra={"fill_pattern": "lightning"})]     # the roofs of 3.4 mm screw holes
    where = {n: [round((x - 1214) / 10, 1), round((300 - y) / 10, 1)] for (m, (x, y)), n in zip(stands, ORDER)}
    pk.save_summary(folder, plates, stands_cm=dict(note="from the box floor's upper edge, and from its left edge (as you play), to the stand's middle", **where))
    s = plates[0]["slice"]
    grey, brown = (150, 156, 164), (133, 96, 80)
    tiles = [(pk.render([(m, grey if n.startswith("stand") else brown) for n, m in objs], 25, 35, H=460), "The plate: four stands (1 to 4 dots) and four wedges")]
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 6, the crossing pipes: printed helpers",
             ["Stands: screwed up through the box floor. Wedges: on the tee, screwed on through the front board." + (f" Test slice: {s['hours']} h, {s['grams']} g." if s else "")], tiles, cols=1)
    print({n: v for n, v in where.items()}, {n: [round(v, 1) for v in np.subtract(m.bounding_box()[3:], m.bounding_box()[:3])] for n, m in objs})


if __name__ == "__main__":
    main()
