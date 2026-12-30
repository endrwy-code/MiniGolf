#!/usr/bin/env python3
"""Hole 3's loop, ready to print: it clicks together, with no screws, bolts or pins (team, 30 Dec). Two identical base halves in PLA (superglue
holds it to wood; it hardly holds PETG) and four quarters in PETG (tougher, and it bends where the clips are). No supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole03_print.py
    python3 tools/make_hole03_print.py --mirror     the same loop, in on the RIGHT and out on the left (the funnel boards were nailed on that way round, 30 Dec):
                                                    for-the-printer/hole-03-loop-MIRRORED/, 3MF plates and one STL a piece. All six pieces must come from one version. The test plates serve both.

Writes for-the-printer/hole-03-loop/: one 3MF per plate, preview.png and summary.json. The loop's size, track width and
sideways shift come from H3 in make_hole03_sheet.py, so the print and the wood can't drift apart. mm here, cm there.

Axes: x along the lane from the module joint (a = 172), y to the LEFT as seen from the tee (the plan's c is to the
right, so y = -c), z up from the road. The ball comes in on the left lane (y = +65), climbs at +x, goes over the top
and comes out on the right lane (y = -65). Half a turn about the z axis maps the loop onto itself, so the two base
halves are the same part. Quarters 1 and 4 are the same part too; at the top, quarter 2 plugs into quarter 3.

Every joint of the ring is a 5 mm tongue in a closed socket (it carries the load) and, beside it, a thin spring leaf the full width of the track
whose barbs drop into windows (it only stops the joint pulling out). The quarters print on their sides, so tongue and leaf bend along their
layers, the strong way. check_joint() proves on the solids that each joint fits, locks, and that the clip isn't strained too far.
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
    body -= socket(Joint(e, -1), extra=0.25, windows=False)               # the quarter's tongue and leaf plug in here, down the slope
    return body - base_socket() + base_plug()


# ------------------------------------------------------------------ the click joints of the ring, drawn in (s, n): s into the socket, n from the track's floor
J = dict(tongue=(-6.7, -11.7), tongue_l=20.0,     # the load-bearing tongue
         leaf=(-17.0, -18.86), leaf_l=21.0, root=6.0,      # the spring leaf: 3 lines of a 0.6 hotend thick; it starts 6 back, inside its own piece
         barb=1.6, face=13.25, gap=0.25,          # how far a barb sticks out, where its holding face is, play along the joint
         slot_t=(-6.5, -11.9), slot_l=(-14.9, -19.1), deep=22.0,   # the two sockets
         out=-24.0, half=52.0, block=28.0, back=14.0,              # the thick collar: how far out, half the tongue's width, its length on the socket and the tongue side
         barbs=((-22.0, -4.0), (4.0, 50.0)))      # across the track, from its middle


class Joint:
    """A joint face at angle a; way = +1 if the socket lies on the far side of it (bigger angle), -1 if on the near side."""
    def __init__(self, a, way):
        t = np.array([math.cos(D(a)), 0, math.sin(D(a))]) * way
        n = np.array([-math.sin(D(a)), 0, math.cos(D(a))])
        self.o, self.s, self.n, self.yc = np.array([R * math.sin(D(a)), 0, R - R * math.cos(D(a))]), t, n, float(shift(a))

    def solid(self, poly, y0, y1):
        """A (s, n) outline pulled across the track from y0 to y1 (from the track's middle)."""
        m = mf.CrossSection([ccw(poly)], mf.FillRule.NonZero).extrude(y1 - y0)
        A = np.stack([self.s, self.n, [0, 1.0, 0], self.o + [0, self.yc + y0, 0]], 1)
        return m.transform(A)

    def rise(self, m, s0, y0):
        """Keep only what a print can hold: the lower edge of something that sticks out climbs at 45 degrees."""
        poly = [(s0, y0), (s0 + 60, y0 + 60), (s0 + 60, 200), (s0, 200)]
        c = mf.CrossSection([ccw(poly)], mf.FillRule.NonZero).extrude(80)
        return m ^ c.transform(np.stack([self.s, [0, 1.0, 0], self.n, self.o + [0, self.yc, 0] - 60 * self.n], 1))


def under_track(s0, s1):
    """The middle of the track's skin, seen from the joint: the collar grows out of it."""
    r = R + 1.3
    return [(s, R - math.sqrt(r * r - s * s)) for s in np.linspace(s0, s1, 9)]


def rect(s0, s1, n0, n1):
    return [(s0, n0), (s1, n0), (s1, n1), (s0, n1)]


def socket(j, extra=0.0, windows=True, flip=False):
    """What to take away for the socket. extra: more room where the socket's roof prints on a slope.
    flip: this piece gets turned round before it is plugged in (the top joint), so its windows are drawn mirrored."""
    h, e = J["half"] + 0.6, extra
    a, b = J["slot_t"]
    c, d = J["slot_l"]
    m = j.solid([(-1, a + e), (J["deep"] + e, a + e), (J["deep"] + e, b - e / 5), (-1, b - e / 5)], -h, h)       # the extra is for the roofs: they sag
    m += j.solid([(-1, c + e), (J["deep"] + e, c + e), (J["deep"] + e, d - e / 5), (-1, d - e / 5)], -h, h)
    m += j.solid([(-1, a + 1), (0, a + 1), (1.2, a), (1.2, b), (0, b - 1), (-1, b - 1)], -h, h)       # a lead-in for the tongue
    f = J["face"] - J["gap"]
    for y0, y1 in ([(-q, -p) if flip else (p, q) for p, q in J["barbs"]] if windows else ((-h, h),)):
        depth = J["out"] - 1 if windows else d - J["barb"] - 0.9 - e
        m += j.solid([(f, d + 0.5), (f - 0.25, depth), (21.0, depth), (21.0, d + 0.5)], y0 - (0.6 if windows else 0), y1 + (0.6 if windows else 0))
    return m


def leaf(j, barbs=True):
    a, b = J["leaf"]
    f, L, k = J["face"], J["leaf_l"], J["barb"]
    m = j.solid([(-J["root"] - 0.5, a), (14, a), (L, a - 0.7), (L, b + 0.6), (L - 0.6, b), (-J["root"] - 0.5, b)], -J["half"], J["half"])
    if barbs:
        for y0, y1 in J["barbs"]:
            m += j.solid([(f, b + 0.3), (f - 0.2, b - k), (f + 0.9, b - k), (L - 0.8, b), (L - 0.8, b + 0.3)], y0, y1)
    return j.rise(m, -J["root"] - 1, -J["half"] - 0.4)


def tongue(j):
    a, b = J["tongue"]
    L = J["tongue_l"]
    m = j.solid([(-2, a), (L - 1.5, a), (L, a - 1.2), (L, b + 1.2), (L - 1.5, b), (-2, b)], -J["half"], J["half"])
    return j.rise(m, -2.5, -J["half"] - 0.4)


# ------------------------------------------------------------------ the click joint between the two base halves: flat clips, under the ball's lanes
BJ = dict(y=100.0, wide=16.0, long=22.0, arm=2.5, gap=2.8, barb=1.6, reach=25.0, face=17.0, root=5.0, top=-4.6, roof=-3.4, clear=0.25)


def flat(poly, z0, z1):
    return mf.CrossSection([ccw(poly)], mf.FillRule.NonZero).extrude(z1 - z0).translate((0, 0, z0))


def base_plug():
    """At y = +100, pointing to -x: a tongue with a spring arm on each side. It lies on the bed, so it bends along its layers."""
    q, T = BJ, P["base"][2]
    w, y = q["wide"] / 2, q["y"]
    m = flat([(1, y - w), (1, y + w), (-q["long"] + 2, y + w), (-q["long"], y + w - 2), (-q["long"], y - w + 2), (-q["long"] + 2, y - w)], -T, q["top"])
    for s in (1, -1):
        a, b = w + q["gap"], w + q["gap"] + q["arm"]
        m += flat([(q["root"] + 1, y + s * a), (q["root"] + 1, y + s * b), (-q["face"], y + s * b), (-q["face"] + 0.2, y + s * (b + q["barb"])), (-q["face"] - 1, y + s * (b + q["barb"])),
                   (-q["reach"], y + s * (b - 0.3)), (-q["reach"], y + s * a)], -T, q["top"])
    edge = m ^ pk.box(-60, 1, 0, 200, -T - 1, -T + 0.5)                       # shave its bed edges, so a squashed first layer can't jam it
    return m - edge + pk.prism(edge.slice(-T + 0.25).offset(-0.45, mf.JoinType.Miter), -T, -T + 0.51) + flat([(-0.01, y - w), (-0.01, y + w), (2, y + w), (2, y - w)], -T, q["top"])


def base_socket():
    """At y = -100 (the same place once the half is turned round): the pocket, open underneath, its roof under the lane. And the slits beside the plug's own arms."""
    q, T = BJ, P["base"][2]
    c, y = q["clear"], -q["y"]
    w, b = q["wide"] / 2, q["wide"] / 2 + q["gap"] + q["arm"]
    m = flat([(-1, y - b - c), (-1, y + b + c), (q["reach"] + 1, y + b + c), (q["reach"] + 1, y - b - c)], -T - 1, q["roof"])
    for s in (1, -1):
        m += flat([(q["face"] - 0.25, y + s * (b - 1)), (q["face"] - 0.45, y + s * (b + q["barb"] + 0.7)), (q["reach"] + 1, y + s * (b + q["barb"] + 0.7)), (q["reach"] + 1, y + s * (b - 1))], -T - 1, q["roof"])
        y2, a = q["y"], w + q["gap"]
        m += flat([(-1, y2 + s * w), (-1, y2 + s * (b + q["gap"])), (q["root"], y2 + s * (b + q["gap"])), (q["root"], y2 + s * w)], -T - 1, q["roof"])
    return m


    return body


# ------------------------------------------------------------------ the arcs
def bed_plane(a0, a1):
    """The plane y = k.(x, z) + c the arc stands on when it lies on its side: under its right-hand edge everywhere."""
    ph = np.linspace(a0, a1, 46)
    pts = np.concatenate([[at(a, -HALF, n) for a in ph] for n in (-P["skin"], P["lip"])])
    A = np.c_[pts[:, 0], pts[:, 2], np.ones(len(pts))]
    k = np.linalg.lstsq(A, pts[:, 1], rcond=None)[0]
    k[2] -= max(0.0, np.max(A @ k - pts[:, 1]))
    return k


def arc(a0, a1, ends):
    """One arc of track from a0 to a1 deg, with a thick collar at each end. ends, start and end: "plug" or "socket"."""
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
    collars, holes, clips = mf.Manifold(), mf.Manifold(), mf.Manifold()
    N, up = J["out"], HALF
    for end, sgn, kind in ((a0, -1, ends[0]), (a1, 1, ends[1])):       # sgn: which way is out of this piece
        if kind == "socket":
            j = Joint(end, -sgn)
            collars += j.solid(under_track(0, J["block"] + 14) + [(J["block"], N), (0, N)], -90, up)
            holes += socket(j, flip=end == 180)
        else:
            j = Joint(end, sgn)
            collars += j.solid([(0, N), (-J["back"], N)] + under_track(-J["back"] - 14, 0), -90, up)
            c, d = J["slot_l"]
            holes += j.solid(rect(-J["root"], 1, c, d - 0.5), -J["half"] - 0.6, J["half"] + 0.6)
            clips += tongue(j) + leaf(j)
    body = body + collars - holes + clips
    n = np.array([-kx, 1.0, -kz])
    return body.trim_by_plane(tuple(n / np.linalg.norm(n)), kc / np.linalg.norm(n))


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


PETG = dict(E=2000.0, strain=0.025, shear=20.0)     # MPa; the strain a PETG clip takes a few times without marking; shear strength of a print. Handbook values, not tested


def clip_numbers():
    """Hand push to click one ring joint, how far its leaf is strained, and the pull it takes to open it again (N). Beam formulas."""
    w, t, L, y = sum(b - a for a, b in J["barbs"]) + 20, abs(J["leaf"][1] - J["leaf"][0]), J["face"] + J["root"] + 2, J["barb"]
    strain = 1.5 * t * y / L ** 2
    bend = w * t * t * PETG["E"] * strain / (6 * L)
    ramp, mu = math.atan2(y, J["leaf_l"] - 0.8 - J["face"] - 0.9), 0.3
    push = bend * (mu + math.tan(ramp)) / (1 - mu * math.tan(ramp))
    arm = t / 2 + y / 2                                                    # a pull on the barbs tips the leaf inward: when does it slip out?
    slip = 2 * PETG["E"] * (w * t ** 3 / 12) * y / (arm * L ** 2)
    shear = sum(b - a for a, b in J["barbs"]) * 5 * PETG["shear"]
    b = BJ
    base = 1.5 * b["arm"] * b["barb"] / (b["face"] + b["root"]) ** 2
    assert max(strain, base) < PETG["strain"], (strain, base)
    return dict(push_N=round(push), leaf_strain_pct=round(100 * strain, 1), base_clip_strain_pct=round(100 * base, 1), pull_to_open_N=round(min(slip, shear)))


def check_joint(name, plugged, holder, way, leafless):
    """On the solids: seated, nothing touches; 1 mm out, the barbs hold it; and without its leaf the plug slides in freely all the way."""
    seated = (plugged ^ holder).volume()
    held = (plugged.translate(tuple(-1.0 * way)) ^ holder).volume()
    assert seated < 25, f"{name}: seated, it overlaps by {seated:.0f} mm3"
    assert held > 15, f"{name}: it isn't held ({held:.0f} mm3)"
    for d in (24, 18, 12, 6, 3, 1):
        v = (leafless.translate(tuple(-float(d) * way)) ^ holder).volume()
        assert v < 25, f"{name}: the tongue jams {d} mm out ({v:.0f} mm3)"
    return round(held)


def upright_slice(j, m, s0, s1, y0, y1):
    """A slice of a joint, stood on its cut side as in the real print, its bed edge shaved so a squashed first layer can't jam it."""
    m = m ^ j.solid(rect(s0, s1, -40, 60), y0, y1)
    M = np.stack([j.s, j.n, [0, 1.0, 0]])
    if np.linalg.det(M) < 0:
        M[1] *= -1
    m = pk.on_bed(max(m.transform(np.c_[M, np.zeros(3)]).decompose(), key=lambda q: q.volume()))
    foot = m.slice(0.3)
    return m.trim_by_plane((0, 0, 1), 0.5) + foot.offset(-0.4, mf.JoinType.Miter).extrude(0.51)


def spread(parts, gap=12):
    out, x = [], 0.0
    for n, m in parts:
        m = pk.on_bed(m)
        b = m.bounding_box()
        out.append((n, m.translate((x - b[0], -(b[1] + b[4]) / 2, 0))))
        x += b[3] - b[0] + gap
    return out


def test_petg(q1, q2, mid):
    """Slices 24 wide: a ring joint, both halves, and the foot that plugs into the base."""
    side_, foot = Joint(mid, -1), Joint(P["phi"], -1)
    return spread([("ring-socket", upright_slice(side_, q1, 0, 30, 29, 70)), ("ring-plug", upright_slice(side_, q2, -16, 30, 29, 70)), ("foot-plug", upright_slice(foot, q1, -16, 30, 29, 70))])


def test_pla(b):
    """Cut from a base half, lying as it prints: the foot's socket, and the flat clip with its pocket."""
    x = lambda *a: b ^ pk.box(*a)
    foot = max(x(62, 135, 89, 124, -20, 60).decompose(), key=lambda q: q.volume())
    return spread([("foot-socket", foot), ("base-clip", x(-30, 14, 78, 122, -20, -0.5)), ("base-pocket", x(-5, 34, -122, -78, -20, -0.5))])


def main():
    mirror = "--mirror" in sys.argv
    folder = os.path.join(pk.OUT, "hole-03-loop-MIRRORED" if mirror else "hole-03-loop")
    e, mid = P["phi"], (P["phi"] + 180) / 2                                # 30, 105, 180
    B = base_half()
    Q1, Q2, Q3 = arc(e, mid, ("plug", "socket")), arc(mid, 180, ("plug", "plug")), arc(mid, 180, ("plug", "socket"))
    whole = [("base 2", B), ("quarter 1", Q1), ("quarter 2", Q2), ("quarter 3", turned(Q3)), ("quarter 4", turned(Q1)), ("base 1", turned(B))]
    for i, (na, a) in enumerate(whole):                                    # neighbours touch, but nothing overlaps
        for nb, b in whole[i + 1:]:
            v = (a ^ b).volume()
            assert v < 25, f"{na} and {nb} overlap by {v:.0f} mm3"
    ball_path_check(pk.union([m for _, m in whole]))
    bare = lambda q, *js: q - pk.union([leaf(j) for j in js])              # the same piece without its spring leaf
    foot, side_, top = Joint(e, -1), Joint(mid, -1), Joint(180, 1)
    held = {"foot": check_joint("foot", Q1, B, foot.s, bare(Q1, foot)), "side": check_joint("side", Q2, Q1, side_.s, bare(Q2, side_)),
            "top": check_joint("top", Q2, turned(Q3), top.s, bare(Q2, top))}
    pulled = (B.translate((1, 0, 0)) ^ turned(B)).volume()
    assert pulled > 15, f"the base halves aren't held ({pulled:.0f})"
    print("clips hold (mm3 of overlap 1 mm out):", held, "base", round(pulled), clip_numbers())
    q1, q2, q3 = lay_down(Q1, e, mid), lay_down(Q2, mid, 180), lay_down(Q3, mid, 180)
    pair = lambda b, n1, n2: beside(q1, b, n1, n2)
    a, b = pair(q2, "quarter-1", "quarter-2"), pair(q3, "quarter-4", "quarter-3")
    opts, L = dict(plastic="PETG", nozzle="0.6"), {"fill_pattern": "lightning"}
    if mirror:                                                             # checked above as one loop; now every piece is flipped where it lies on its plate
        flip = lambda objs: [("MIRRORED-" + n, m.mirror((1, 0, 0))) for n, m in objs]
        name = "hole-03-loop-MIRRORED-%s.3mf"
        a, b = flip(a), flip(b)
        plates = [pk.plate(folder, name % "1-base", flip([("base-half", pk.on_bed(B))]), "Hole 3 loop, MIRRORED: base half (print this plate TWICE)", copies=2, walls=2, infill=10, extra=L, air_ok=1600, plastic="PLA", nozzle="0.6"),
                  pk.plate(folder, name % "2-quarters-1-and-2", a, "Hole 3 loop, MIRRORED: quarters 1 and 2", walls=2, infill=10, extra=L, brim=4, air_ok=700, **opts),
                  pk.plate(folder, name % "3-quarters-3-and-4", b, "Hole 3 loop, MIRRORED: quarters 3 and 4", walls=2, infill=10, extra=L, brim=4, air_ok=700, **opts)]
        for n, m in flip([("base-half", pk.on_bed(B))]) + a + b:           # the same pieces as STL (team, 30 Dec), each where it lies on its plate
            pk.stl(os.path.join(folder, f"hole-03-loop-{n}.stl"), [m])
        pk.finish(plates)
        return
    plates = [pk.plate(folder, "hole-03-loop-0-TEST-PETG.3mf", test_petg(Q1, Q2, mid), "Hole 3 loop: TEST, print these first (PETG)", walls=2, infill=10, extra=L, air_ok=250, **opts),
              pk.plate(folder, "hole-03-loop-0-TEST-PLA.3mf", test_pla(B), "Hole 3 loop: TEST, print these first (PLA)", walls=2, infill=10, extra=L, air_ok=1600, plastic="PLA", nozzle="0.6"),
              pk.plate(folder, "hole-03-loop-1-base.3mf", [("base-half", pk.on_bed(B))], "Hole 3 loop: base half (print this plate TWICE)", copies=2, walls=2, infill=10, extra=L, air_ok=1600, plastic="PLA", nozzle="0.6"),
              pk.plate(folder, "hole-03-loop-2-quarters-1-and-2.3mf", a, "Hole 3 loop: quarters 1 and 2", walls=2, infill=10, extra=L, brim=4, air_ok=700, **opts),
              pk.plate(folder, "hole-03-loop-3-quarters-3-and-4.3mf", b, "Hole 3 loop: quarters 3 and 4", walls=2, infill=10, extra=L, brim=4, air_ok=700, **opts)]
    pk.save_summary(folder, plates, least_speed_m_s=round(least_speed(), 2), clips=clip_numbers(),
                    foot_extra_mm=round(max(foot_extra(e, mid), foot_extra(mid, 180)), 1))
    preview(folder, whole, B, a, b, plates)


def beside(m1, m2, n1, n2):
    """Two quarters on one plate, like stacked brackets."""
    best = None
    for t1 in range(0, 360, 10):
        a = m1.rotate((0, 0, t1))
        ba = a.bounding_box()
        fa = pk.prism(a.project().simplify(0.5), 0, 1)
        for t2 in (range(0, 360, 10) if t1 < 180 else ()):
            b = pk.prism(m2.rotate((0, 0, t2)).project().simplify(0.5), 0, 1)
            bb = b.bounding_box()
            dy = (ba[1] + ba[4] - bb[1] - bb[4]) / 2
            x = ba[3] - bb[0] + 9                                          # clear, then slide it in
            while x > ba[0] - bb[0] and fa.min_gap(b.translate((x - 6, dy, 0)), 14.0) > 9:
                x -= 6
            box_ = (max(ba[3], bb[3] + x) - min(ba[0], bb[0] + x), max(ba[4], bb[4] + dy) - min(ba[1], bb[1] + dy))
            spare = min(pk.ROOM[0] - box_[0], pk.ROOM[1] - box_[1])
            if best is None or spare > best[0]:
                best = (spare, t1, t2, x, dy)
    _, t1, t2, x, dy = best
    return [(n1, m1.rotate((0, 0, t1))), (n2, m2.rotate((0, 0, t2)).translate((x, dy, 0)))]


def foot_extra(a0, a1):
    k = bed_plane(a0, a1)
    pts = np.array([at(a, -HALF, n) for a in np.linspace(a0, a1, 46) for n in (-P["skin"], P["lip"])])
    return float(np.max(pts[:, 1] - (np.c_[pts[:, 0], pts[:, 2], np.ones(len(pts))] @ k)))


def preview(folder, whole, B, laid, laid2, plates):
    red, dark = (214, 69, 65), (176, 52, 50)
    ball = mf.Manifold.sphere(BALL / 2, 64)
    balls = [(ball.translate(tuple(float(v) for v in at(a, 0, BALL / 2 + 0.3))), (250, 250, 250)) for a in (90, 180, 270)]
    balls += [(ball.translate((-190, Y0, BALL / 2 + 0.3)), (250, 250, 250)), (ball.translate((190, -Y0, BALL / 2 + 0.3)), (250, 250, 250))]
    cols = [red, dark, red, red, dark, red]
    allp = [(m, c) for (_, m), c in zip(whole, cols)]
    apart = [(m.translate(t), c) for (_, m), c, t in zip(whole, cols, ((60, 0, -60), (120, 0, 0), (60, 0, 90), (-60, 0, 90), (-120, 0, 0), (-60, 0, -60)))]
    tiles = [(pk.render(allp + balls, 55, 22, H=560), "Put together, seen from behind the tee: in on the left lane,\nout on the right. White: the ball."),
             (pk.render(allp + balls, 0, 6, H=560), "From the side (the ball comes in from the left)"),
             (pk.render(apart, 40, 14, H=560), "The six pieces: two base halves (the same part)\nand four quarters. Everything clicks"),
             (pk.render([(pk.on_bed(B), red)], 30, 35, H=360), "Plate 1: a base half, flat. Print it twice"),
             (pk.render([(m, dark if n in ("quarter-1", "quarter-4") else red) for n, m in laid], 20, 45, H=420), "Plate 2: quarters 1 and 2, on their sides. No supports"),
             (pk.render([(m, dark if n in ("quarter-1", "quarter-4") else red) for n, m in laid2], 20, 45, H=420), "Plate 3: quarters 3 and 4"),
             (pk.render([(m, dark) for _, m in test_petg(whole[1][1], whole[2][1], (P["phi"] + 180) / 2)], 25, 40, H=360), "Test, PETG: a ring joint (two bits) and a foot.\nPrint the tests first"),
             (pk.render([(m, red) for _, m in test_pla(B)], 25, 40, H=360), "Test, PLA: the foot's socket, the base clip\nand its pocket")]
    s = [p["slice"] for p in plates]
    tot = "" if not all(s) else (f"Test slice: {sum(p['slice']['hours'] * p['copies'] for p in plates):.0f} h and "
                                 f"{sum(p['slice']['grams'] * p['copies'] for p in plates)/1000:.1f} kg in all: the base in PLA, the ring in PETG (0.6 mm hotend). ")
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 3, the loop: print files",
             [f"{R*2/10:.1f} cm across inside, track {MOUTH*2/10:.0f} cm wide, {P['lip']/10:g} cm lips sloping out at 40°, coming out {Y0*2/10:.0f} cm to the right.",
              tot + "Bambu Studio's own slice is the real number."], tiles, cols=3)


if __name__ == "__main__":
    main()
