#!/usr/bin/env python3
"""Hole 3's loop, ready to print: two identical base halves and four quarters, in PETG, with no supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole03_print.py

Writes for-the-printer/hole-03-loop/: one 3MF per plate, preview.png and summary.json. The loop's size, track width and
sideways shift come from H3 in make_hole03_sheet.py, so the print and the wood can't drift apart. mm here, cm there.

Axes: x along the lane from the module joint (a = 172), y to the LEFT as seen from the tee (the plan's c is to the
right, so y = -c), z up from the road. The ball comes in on the left lane (y = +65), climbs at +x, goes over the top
and comes out on the right lane (y = -65). Half a turn about the z axis maps the loop onto itself, so the two base
halves are the same part, and the four quarters are two shapes, two of each.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402
from make_hole03_sheet import H3  # noqa: E402

R = H3["loop_d"] * 10 / 2            # 211.5: the track floor's radius
Y0 = H3["shift"] * 10 / 2            # 65: each lane's centre from the middle
MOUTH = H3["track_w"] * 10 / 2       # 55: half the track's width at the lips
P = {
    "lip": H3["lip_h"] * 10,         # 20
    "floor": 31.0,                   # half-width of the flat floor; the lips slope up from there at 40 deg, so the quarters
                                     # print on their side with no supports, and a ball drifts back to the middle (it
                                     # touches a lip only 5 up, so 20 is plenty)
    "skin": 2.5,                     # track thickness under the floor: four lines of a 0.6 mm hotend
    "edge": 5.0,                     # flat top of each lip
    "phi": 30.0,                     # the base carries the first and last 30 deg of the curve; four 75 deg quarters do the rest
    "shift_from": 45.0,              # no sideways movement within 45 deg of the bottom, where the two lanes lie side by side
    "base": (229.0, 134.0, 11.4),    # each base half: length, half-width, thickness (the notch is 230 x 270 in 12 mm ply)
    "relief": 0.3,                   # each piece's track dips this much over the last 10 mm, so no joint ever sticks up
    "flange": 6.0, "flange_n": 25.0, # the quarters' bolting flanges: thickness, and how far out they reach
    "bolt_n": 16.0, "bolts": (-38.0, 0.0, 38.0),
    "peg_n": 16.0, "pegs": (-19.0, 19.0),       # cone-shaped pegs that line the joints up
    "foot_pegs": (-27.0, 19.0),      # off-centre at the base, so a quarter can't be bolted on the wrong way round
    "ease": 0.25,                    # the sideways shift speeds up and slows down over this share of its length
}
HALF = MOUTH + P["edge"]             # 60: half the track's outside width
BALL = H3["ball_d"] * 10
SLOPE = math.degrees(math.atan2(P["lip"], MOUTH - P["floor"]))         # 40 deg
D = math.radians


def shift(phi):
    """Track centre y at angle phi (deg, 0 = bottom, going up at +x): all the sideways movement is above the lanes."""
    u = np.clip((np.asarray(phi, dtype=float) - P["shift_from"]) / (360 - 2 * P["shift_from"]), 0, 1)
    e = P["ease"]
    v = 1 / (1 - e)
    s = np.where(u < e, v * u * u / (2 * e), np.where(u > 1 - e, 1 - v * (1 - u) ** 2 / (2 * e), v * (u - e / 2)))
    return Y0 * (1 - 2 * s)


def at(phi, q, n):
    """A point on the track: q across from its centre, n from the floor toward the loop's middle."""
    a = D(phi)
    return np.stack(np.broadcast_arrays((R - n) * math.sin(a), shift(phi) + q, R - (R - n) * math.cos(a)), axis=-1)


def sweep(rings, flat):
    """A closed solid through matching rings of points; `flat` is one ring as a 2D outline, to close the ends."""
    K, M = len(rings[0]), len(rings)
    V = np.concatenate(rings).astype(np.float32)
    i, j = np.meshgrid(np.arange(M - 1), np.arange(K), indexing="ij")
    a, b = (i * K + j).ravel(), (i * K + (j + 1) % K).ravel()
    F = [np.stack([a, b, b + K], 1), np.stack([a, b + K, a + K], 1)]
    cap = np.asarray(mf.triangulate([np.asarray(flat, dtype=float)]))
    F += [cap[:, ::-1], cap + (M - 1) * K]
    F = np.concatenate(F).astype(np.uint32)
    m = mf.Manifold(mf.Mesh(vert_properties=V, tri_verts=F))
    if m.status() == mf.Error.NoError and m.volume() < 0:
        m = mf.Manifold(mf.Mesh(vert_properties=V, tri_verts=F[:, ::-1]))
    assert m.status() == mf.Error.NoError and m.volume() > 0, m.status()
    return m


def ccw(poly):
    p = np.asarray(poly, dtype=float)
    area = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    return p if area > 0 else p[::-1]


def channel(half_floor, dip=0.0, top=60.0):
    """The space the ball runs in, as (q, n): a flat floor, sloping lips up to the full width, open above."""
    f, L = half_floor, P["lip"]
    return ccw([(-f, -dip), (f, -dip), (MOUTH, L), (MOUTH, top), (-MOUTH, top), (-MOUTH, L)])


# ------------------------------------------------------------------ the base halves
def base_half():
    """The half on module 2: the ball climbs away on the left lane and rolls out on the right lane."""
    Lx, Wy, T = P["base"]
    lip = P["lip"]
    plate = pk.box(0, Lx, -Wy, Wy, -T, 0)
    lips = pk.box(0, Lx, -Wy, 1.5, -1, lip)                                      # block for the flat (exit) lane
    # the climbing lane: solid under the curve, its end face square to the track at 30 deg
    e = P["phi"]
    foot = R * math.tan(D(e))                                                     # where the end face meets the plate
    prof = [(0, -1), (foot, -1)]
    prof += [((R - lip) * math.sin(D(a)), R - (R - lip) * math.cos(D(a))) for a in np.linspace(e, 0, 46)]
    climb = mf.CrossSection([ccw(prof)]).extrude(Wy - 5)                         # drawn in x-z, pulled along y
    climb = climb.rotate((90, 0, 0)).translate((0, Wy, 0))
    body = plate + lips + climb
    # cut the climbing channel
    st = np.concatenate([np.linspace(0, e, 91), [e + 0.6]])
    rings = []
    for a in np.concatenate([[-0.4], st]):
        gap = (e - a) * D(1) * R
        dip = P["relief"] * max(0.0, 1 - max(gap, 0) / 10)
        c = channel(P["floor"], dip)
        rings.append(at(a, c[:, 0], c[:, 1]))
    body -= sweep(rings, channel(P["floor"]))
    # cut the flat lane: narrow and dished at the joint, opening to the full 110 at the road
    rings = []
    for x in np.concatenate([[-1.0], np.linspace(0, Lx, 60), [Lx + 1]]):
        u = np.clip((x - 40) / 165, 0, 1)
        hf = P["floor"] + (MOUTH - 0.01 - P["floor"]) * u * u * (3 - 2 * u)
        c = channel(hf)
        rings.append(np.stack([np.full(len(c), x), c[:, 0] - Y0, c[:, 1]], axis=-1))
    body -= sweep(rings, channel(P["floor"]))
    # screws down into the cleats (outside) and the middle rib: 4 x 30 wood screws, heads sunk
    for x, y in ((30, 127), (200, 127), (30, -127), (200, -127), (30, 0), (200, -2)):
        body -= pk.cyl(x, y, -T - 1, 60, pk.SCREW_CLEAR) + pk.cyl(x, y, -3.4, 120, 9.0) + pk.cyl(x, y, -6.0, -3.39, pk.SCREW_CLEAR, 9.0)
    # the arc's flange screws onto the sloping end face
    tx, tz = math.cos(D(e)), math.sin(D(e))
    for q in P["bolts"]:
        p = at(e, q, -P["bolt_n"])
        body -= along(p, (-tx, 0, -tz), pk.SCREW_D, 24) + along(p, (tx, 0, tz), pk.SCREW_D, 1)
    for q in P["foot_pegs"]:
        p = at(e, q, -P["peg_n"])
        body -= along(p - 0.01 * np.array([-tx, 0, -tz]), (-tx, 0, -tz), 8.6, 3.4, 4.6)
    # two pins across the module joint keep the halves level with each other
    for y in (-95, 95):
        body -= mf.Manifold.cylinder(21, 3.2, 3.2).rotate((0, 90, 0)).translate((-1, y, -T / 2))
    return body


def along(p, d, dia, length, dia2=None):
    """A cylinder (or cone) from point p in direction d (d lies in the x-z plane)."""
    ang = math.degrees(math.atan2(d[0], d[2]))
    return mf.Manifold.cylinder(length, dia / 2, (dia if dia2 is None else dia2) / 2, 48).rotate((0, ang, 0)).translate(tuple(float(v) for v in p))


# ------------------------------------------------------------------ the arcs
def bed_plane(a0, a1):
    """The plane y = k.(x, z) + c the arc stands on when it lies on its side: under its right-hand edge everywhere."""
    ph = np.linspace(a0, a1, 46)
    pts = np.concatenate([[at(a, -HALF, n) for a in ph] for n in (-P["skin"], P["lip"])])
    A = np.c_[pts[:, 0], pts[:, 2], np.ones(len(pts))]
    k = np.linalg.lstsq(A, pts[:, 1], rcond=None)[0]
    k[2] -= max(0.0, np.max(A @ k - pts[:, 1]))
    return k


def arc(a0, a1, peg_ends):
    """One arc of track from a0 to a1 deg, with a flange at each end. peg_ends, start and end: which pegs stick
    out (+1) and which are sockets (-1). At the very top the two halves of the loop are the same part turned round, so
    each has one of each."""
    kx, kz, kc = bed_plane(a0, a1)
    f, L, s = P["floor"], P["lip"], P["skin"]

    def ring(a, sec):
        out = np.array([at(a, q, n) for q, n in sec])
        low = np.array([q <= -HALF + 1e-6 for q, _ in sec])               # the right-hand edge goes down to the bed plane
        out[low, 1] = kx * out[low, 0] + kz * out[low, 2] + kc
        return out

    def section(dip):
        return [(-HALF, -s), (HALF, -s), (HALF, L), (MOUTH, L), (f, -dip), (-f, -dip), (-MOUTH, L), (-HALF, L)]
    rings = []
    for a in np.linspace(a0, a1, 2 * int(a1 - a0) + 1):
        gap = min(a - a0, a1 - a) * D(1) * R
        rings.append(ring(a, section(P["relief"] * max(0.0, 1 - gap / 10))))
    body = sweep(rings, section(0))
    # flanges, with a 45 deg fillet at the root
    dphi = math.degrees(P["flange"] / (R + 15))
    for end, sgn in ((a0, 1), (a1, -1)):
        fr = []
        for u in np.linspace(0, 1, 5):
            sec = [(-HALF, -P["flange_n"]), (HALF, -P["flange_n"]), (HALF, -s + 1), (-HALF, -s + 1)]
            fr.append(ring(end + sgn * u * dphi, sec))
        body += sweep(fr, [(-HALF, -P["flange_n"]), (HALF, -P["flange_n"]), (HALF, -s + 1), (-HALF, -s + 1)])
        fr = []
        for u in np.linspace(0, 1, 5):
            reach = -s - 5 * (1 - u) - 0.01
            sec = [(-HALF, reach), (HALF, reach), (HALF, -s + 1), (-HALF, -s + 1)]
            fr.append(ring(end + sgn * (dphi * 0.98 + math.degrees(5 * u / R)), sec))
        body += sweep(fr, [(-HALF, -9), (HALF, -9), (HALF, -s + 1), (-HALF, -s + 1)])
    for (end, sgn), peg in zip(((a0, 1), (a1, -1)), peg_ends):
        t = np.array([math.cos(D(end)), 0, math.sin(D(end))]) * sgn        # into the piece
        for q in P["bolts"]:
            p = at(end, q, -P["bolt_n"])
            body -= along(p - 2 * t, t, pk.SCREW_CLEAR, P["flange"] + 6)
        for q, kind in zip(P["foot_pegs"] if end == P["phi"] else P["pegs"], peg):
            p = at(end, q, -P["peg_n"])
            if kind > 0:
                body += along(p + 0.5 * t, -t, 8.0, 0.5) + along(p, -t, 8.0, 3.0, 4.0)
            else:
                body -= along(p - 0.01 * t, t, 8.6, 3.4, 4.6)
    return body


def lay_down(m, a0, a1):
    """Turn an arc onto its right-hand edge, ready for the bed."""
    kx, kz, _ = bed_plane(a0, a1)
    n = np.array([-kx, 1.0, -kz]); n /= np.linalg.norm(n)                  # the plane's upward normal becomes z
    u = np.cross([0, 0, 1.0], n); u /= np.linalg.norm(u)
    M = np.stack([u, np.cross(n, u), n])                                  # rows: new x, y, z
    return pk.on_bed(m.transform(np.c_[M, np.zeros(3)]))


def turned(m):
    return m.rotate((0, 0, 180))


# ------------------------------------------------------------------ checks: does the ball fit, and does it go round?
def ball_path_check(whole):
    """Roll a ball's volume along the track, in the middle and hard against each side: it must touch nothing else."""
    worst = 1e9
    r = BALL / 2
    for a in np.arange(0, 361, 5):
        for off in (-1, 0, 1):
            q = off * (P["floor"] - r * math.tan(D(SLOPE / 2)) - 0.5)  # where the ball just meets the sloping lip
            c = at(a, q, r + 0.35)
            hit = (mf.Manifold.sphere(r, 48).translate(tuple(float(v) for v in c)) ^ whole).volume()
            assert hit < 1.0, f"the ball hits something at {a} deg, off-centre {q:.0f}: {hit:.1f} mm3"
            worst = min(worst, hit)
    for x in np.arange(5, 330, 10):                                        # both flat lanes, and the road either side
        for y, sx in ((Y0, -1), (-Y0, 1)):
            c = (sx * float(x), y, r + 0.35)
            hit = (mf.Manifold.sphere(r, 48).translate(c) ^ whole).volume()
            assert hit < 1.0, f"the ball hits something on the flat at x = {sx*x}: {hit:.1f} mm3"


def least_speed(steps=20000):
    """Speed at the bottom (m/s) for a rolling ball to stay on the track over the top, no losses: v2 = 27/7 g (R - r)."""
    return math.sqrt(27 / 7 * 9.81 * (R - BALL / 2) / 1000)


def pins():
    """Two 6 mm pins, 38 long (plus a spare), lying down with a small flat."""
    out = []
    for i in range(3):
        m = mf.Manifold.cylinder(36.8, 3, 3, 48).translate((0, 0, 0.6)) + mf.Manifold.cylinder(0.6, 2.4, 3, 48) + \
            mf.Manifold.cylinder(0.6, 3, 2.4, 48).translate((0, 0, 37.4))
        m = m.rotate((0, 90, 0)).trim_by_plane((0, 0, 1), -2.3)
        out.append((f"pin-{i+1}", pk.on_bed(m).translate((0, 12 * i, 0))))
    return out


def main():
    folder = os.path.join(pk.OUT, "hole-03-loop")
    e, mid = P["phi"], (P["phi"] + 180) / 2                                # 30, 105, 180
    B, Q1, Q2 = base_half(), arc(e, mid, ((1, 1), (1, 1))), arc(mid, 180, ((-1, -1), (-1, 1)))
    whole = [("base 2", B), ("quarter 1", Q1), ("quarter 2", Q2), ("quarter 3", turned(Q2)), ("quarter 4", turned(Q1)), ("base 1", turned(B))]
    for i, (na, a) in enumerate(whole):                                    # neighbours touch, but nothing overlaps
        for nb, b in whole[i + 1:]:
            v = (a ^ b).volume()
            assert v < 60, f"{na} and {nb} overlap by {v:.0f} mm3"
    ball_path_check(pk.union([m for _, m in whole]))
    q1, q2 = lay_down(Q1, e, mid), lay_down(Q2, mid, 180)
    laid = nest(q1, q2)
    opts = dict(plastic="PETG", nozzle="0.6")
    plates = [pk.plate(folder, "hole-03-loop-1-base.3mf", [("base-half", pk.on_bed(B))], "Hole 3 loop: base half (print this plate TWICE)",
                       copies=2, walls=2, infill=8, air_ok=30, **opts),
              pk.plate(folder, "hole-03-loop-2-quarters.3mf", laid, "Hole 3 loop: the four quarters", walls=2, infill=8, brim=4, **opts),
              pk.plate(folder, "hole-03-loop-3-pins.3mf", pins(), "Hole 3 loop: joint pins", walls=3, infill=30, **opts)]
    pk.save_summary(folder, plates, least_speed_m_s=round(least_speed(), 2),
                    foot_extra_mm=round(max(foot_extra(e, mid), foot_extra(mid, 180)), 1))
    preview(folder, whole, B, laid, plates)


def foot_extra(a0, a1):
    k = bed_plane(a0, a1)
    pts = np.array([at(a, -HALF, n) for a in np.linspace(a0, a1, 46) for n in (-P["skin"], P["lip"])])
    return float(np.max(pts[:, 1] - (np.c_[pts[:, 0], pts[:, 2], np.ones(len(pts))] @ k)))


def nest(q1, q2):
    """The four quarters like stacked brackets, turned a little so they stay well inside the bed."""
    def bulge_right(m):
        t = min(np.arange(0, 180, 1.0), key=lambda t: (lambda b: b[3] - b[0])(m.rotate((0, 0, t)).bounding_box()))
        m = m.rotate((0, 0, t))
        b = m.bounding_box()
        m = m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0))
        x_at = lambda y: (lambda c: (c[0] + c[3]) / 2)(m.trim_by_plane((0, 1, 0), y - 5).trim_by_plane((0, -1, 0), -y - 5).bounding_box())
        return m if x_at(0) > (x_at(90) + x_at(-90)) / 2 else m.rotate((0, 0, 180))
    flat = {k: pk.prism(m.project().simplify(0.3), 0, 1) for k, m in (("a", bulge_right(q1)), ("b", bulge_right(q2)))}
    solid = {"a": bulge_right(q1), "b": bulge_right(q2)}
    best = None
    for order in ("abba", "abab", "baab"):
        for ta in range(-24, 25, 4):
            for tb in range(ta - 8, ta + 9, 4):
                x, spots, prev = 0.0, [], None
                for k in order:
                    m = flat[k].rotate((0, 0, tb if k == "b" else ta))
                    b = m.bounding_box()
                    m = m.translate((0, -(b[1] + b[4]) / 2, 0))
                    if prev is not None:
                        while prev.min_gap(m.translate((x, 0, 0)), 12.0) < 8.5:
                            x += 3.0
                    prev = m.translate((x, 0, 0))
                    spots.append((k, x, tb if k == "b" else ta, -(b[1] + b[4]) / 2))
                    box_ = prev.bounding_box() if len(spots) == 1 else [min(box_[i], prev.bounding_box()[i]) for i in range(3)] + [max(box_[i], prev.bounding_box()[i]) for i in range(3, 6)]
                spare = min(pk.ROOM[0] - (box_[3] - box_[0]), pk.ROOM[1] - (box_[4] - box_[1]))
                if best is None or spare > best[0]:
                    best = (spare, spots)
    names = {"a": iter(("quarter-1", "quarter-4")), "b": iter(("quarter-2", "quarter-3"))}
    return [(next(names[k]), solid[k].rotate((0, 0, t)).translate((x, dy, 0))) for k, x, t, dy in best[1]]


def preview(folder, whole, B, laid, plates):
    red, dark = (214, 69, 65), (176, 52, 50)
    ball = mf.Manifold.sphere(BALL / 2, 64)
    balls = [(ball.translate(tuple(float(v) for v in at(a, 0, BALL / 2 + 0.3))), (250, 250, 250)) for a in (90, 180, 270)]
    balls += [(ball.translate((-190, Y0, BALL / 2 + 0.3)), (250, 250, 250)), (ball.translate((190, -Y0, BALL / 2 + 0.3)), (250, 250, 250))]
    cols = [red, dark, red, red, dark, red]
    allp = [(m, c) for (_, m), c in zip(whole, cols)]
    apart = [(m.translate(t), c) for (_, m), c, t in zip(whole, cols, ((60, 0, -60), (120, 0, 0), (60, 0, 90), (-60, 0, 90), (-120, 0, 0), (-60, 0, -60)))]
    tiles = [(pk.render(allp + balls, 55, 22, H=560), "Put together, seen from behind the tee: in on the left lane,\nout on the right. White: the ball."),
             (pk.render(allp + balls, 0, 6, H=560), "From the side (the ball comes in from the left)"),
             (pk.render(apart, 40, 14, H=560), "The six pieces: two base halves (the same part)\nand four quarters (two shapes, two of each)"),
             (pk.render([(pk.on_bed(B), red)], 30, 35, H=360), "Plate 1: a base half, flat. Print it twice"),
             (pk.render([(m, dark if n in ("quarter-1", "quarter-4") else red) for n, m in laid], 20, 45, H=420), "Plate 2: all four quarters on their sides. No supports")]
    s = [p["slice"] for p in plates]
    tot = "" if not all(s) else (f"Test slice: {sum(p['slice']['hours'] * p['copies'] for p in plates):.0f} h and "
                                 f"{sum(p['slice']['grams'] * p['copies'] for p in plates)/1000:.1f} kg of PETG in all (0.6 mm hotend). ")
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 3, the loop: print files",
             [f"{R*2/10:.1f} cm across inside, track {MOUTH*2/10:.0f} cm wide, {P['lip']/10:g} cm lips sloping out at 40°, coming out {Y0*2/10:.0f} cm to the right.",
              tot + "Bambu Studio's own slice is the real number."], tiles, cols=3)


if __name__ == "__main__":
    main()
