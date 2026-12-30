#!/usr/bin/env python3
"""Hole 1: the statue made to be hit (team, 30 Dec): no pipe, no screws. A thick round base, and twist-and-lock joints built in.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole01_print.py

Writes for-the-printer/hole-01-statue/: a test joint, the base, the lower and upper statue, preview.png and summary.json. Sizes in mm.
The figure is the smoothed one from make_statue.py (its 60 cm files are the input): only its joints change. Her old screw and dowel holes are
filled, and her square foot is rounded to the base, so nothing sticks out.

The joint: three lugs on a round plug go in through three gaps, then she turns 50 degrees anticlockwise (from above). A slope of 0.4 pulls the
faces tight, a small rib clicks behind each lug. Big solid lugs, not springs: a print is weak across its layers, and this only squeezes and
shears them. check() proves on the solids that it goes in, turns, and can't be pulled off. A little superglue in the joint makes it permanent.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402

ST = os.path.join(pk.ROOT, "holes", "01-statue-of-liberty", "statue", "kracken-60cm", "liberty-kracken-60cm-{}.3mf")
BASE_R, BASE_H = 80.0, 70.0             # the base. 100 high until the team asked for a quicker print (30 Dec); a ball on the grass reaches about 45 to 65
LOOPS = 7                               # wall loops: the solid wall where balls hit
SHELL = LOOPS * 0.62                    # how thick that is with a 0.6 mm hotend
TURN, WIDE, GAP = 50.0, 42.0, 46.0      # degrees: the twist, a lug, a gap
LIP, LUG = 9.0, 9.0                     # how thick the lip is that the lugs hook over, and how tall a lug is
SLOPE = (-0.30, 0.10)                   # the lip under a lug: this much loose where it starts, this much tight where it stops
FOOT = dict(neck=28.0, lug=34.0)        # base to statue
WAIST = dict(neck=24.0, lug=30.0)       # lower to upper statue
FOOT_AT = (-6.0, 8.0)                   # the middle of her robe just above the foot
DOWELS, PILOTS = [(6.5, -19.2), (-38.7, -35.2)], [(50 * math.cos(a), 50 * math.sin(a)) for a in np.radians((90, 210, 330))]


def load(path):
    import trimesh
    t = trimesh.load(path)
    t = t.to_geometry() if hasattr(t, "to_geometry") else t
    t.merge_vertices()
    return mf.Manifold(mf.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))


def sector(r, a0, a1, z0, z1, r2=None):
    """A slice of cake (or of a cone, if r2 is given)."""
    pts = [(0, 0)] + [(200 * math.cos(a), 200 * math.sin(a)) for a in np.radians(np.linspace(a0, a1, 12))]
    cake = mf.CrossSection([np.array(pts)], mf.FillRule.NonZero).extrude(z1 - z0).translate((0, 0, z0))
    return pk.cyl(0, 0, z0, z1, 2 * r, None if r2 is None else 2 * r2) ^ cake


BORE = 7.0                              # the plugs are tubes with walls this thick, and the tube runs on far below them: real walls, whatever the infill


def plug(neck, lug):
    """Stands on z = 0. The lugs' undersides slope at 45 degrees, so they print with no support."""
    out = lug - neck
    m = pk.cyl(0, 0, -1, LIP + LUG, 2 * neck)
    m += pk.cyl(0, 0, LIP + LUG - 0.01, LIP + LUG + 1.5, 2 * neck, 2 * neck - 3)
    for k in range(3):
        a = 120 * k
        for r, a0, a1 in ((lug - 0.6, a - WIDE / 2, a + WIDE / 2), (lug, a + WIDE / 2 - 7, a + WIDE / 2)):       # only its last 7 degrees rub over the rib
            c = r - neck
            m += sector(neck, a0, a1, LIP - out, LIP - out + c, r) + sector(r, a0, a1, LIP - out + c - 0.01, LIP + LUG)
    return m


def socket(neck, lug):
    """What to take away from z = 0 up. Its roof is a 45 degree cone, so it needs no support either."""
    out, R, n = lug - neck, lug + 0.4, neck + 0.35
    top = LIP + LUG + 0.6
    m = pk.cyl(0, 0, -1, top, 2 * n) + pk.cyl(0, 0, -1, 1.0, 2 * n + 2, 2 * n)
    m += pk.cyl(0, 0, top - 0.01, top + R - 1, 2 * R, 2)
    rib = mf.Manifold()
    for k in range(3):
        a = 120 * k
        m += sector(R, a + TURN - GAP / 2, a + TURN + GAP / 2, -1, top)                    # the way in
        a0, a1 = a - WIDE / 2 - 1.2, a + TURN - GAP / 2 + 0.5                              # the way round, up to a stop
        n_ = 12
        for i in range(n_):
            u0, u1 = a1 + (a0 - a1) * i / n_, a1 + (a0 - a1) * (i + 1) / n_
            lift = SLOPE[0] + (SLOPE[1] - SLOPE[0]) * (i + 0.5) / n_
            z = LIP - out + lift + n - neck             # the cone starts wider here than on the plug: allow for it
            m += sector(n, u1 - 0.2, u0 + 0.2, z, z + R - n, R) + sector(R, u1 - 0.2, u0 + 0.2, z + R - n - 0.01, top)
        b = math.radians(a + WIDE / 2 + 2.6)
        rib += pk.cyl((R + 0.55) * math.cos(b), (R + 0.55) * math.sin(b), LIP, top - 1, 2.5)
    return m - rib


def base():
    """A plain solid: its strength is its wall loops, and lightning infill holds up the top. A tube runs from the wood right up through the plug."""
    n = FOOT["neck"]
    b = pk.cyl(0, 0, 0, 0.8, 2 * BASE_R - 1.6, 2 * BASE_R) + pk.cyl(0, 0, 0.79, BASE_H - 1.5, 2 * BASE_R) + pk.cyl(0, 0, BASE_H - 1.51, BASE_H, 2 * BASE_R, 2 * BASE_R - 3)
    b += plug(**FOOT).translate((*FOOT_AT, BASE_H))
    return b - pk.cyl(0, 0, -1, BASE_H + 60, 2 * (n - BORE)).translate((*FOOT_AT, 0))


def statue():
    """(lower, upper, the loose tablet corner as it lies on the plate, where the upper one's joint is). Both stand on z = 0, in the lower one's axes."""
    low, up = load(ST.format("1-bottom")), load(ST.format("2-top"))
    mid = lambda c: np.array([(c.bounds()[0] + c.bounds()[2]) / 2, (c.bounds()[1] + c.bounds()[3]) / 2])
    low = low.translate((*-mid(low.slice(12)), 0))
    H = low.bounding_box()[5]
    body, tip = sorted(up.decompose(), key=lambda m: -m.volume())[:2]
    face, under = low.slice(H - 0.3), body.slice(0.3)
    d, step = mid(face) - mid(under), 1.6
    while step > 0.04:                                    # the shift that lays the two cut faces best on each other
        best = max((d + step * np.array([i, j]) for i in (-1, 0, 1) for j in (-1, 0, 1)), key=lambda t: ((face ^ under.translate(tuple(t))).area(), -abs(t - d).sum()))
        step, d = (step / 2 if np.allclose(best, d) else step), best
    assert (face ^ under.translate(tuple(d))).area() > 0.97 * face.area()
    body = body.translate((*d, 0))
    # fill the old holes
    for m_, z0, z1, D, at in ((0, H - 21, H, 12, DOWELS), (1, 0, 21, 12, DOWELS), (0, 0, 13, 6, PILOTS)):
        for x, y in at:
            c = pk.cyl(x, y, z0, z1, D)
            low, body = (low + c, body) if m_ == 0 else (low, body + c)
    e = None
    for x in np.arange(-30, 31, 2.0):                     # the middle of the waist: the biggest circle that fits both sides of the cut
        for y in np.arange(-30, 41, 2.0):
            r = min(room(low.slice(H - 25), x, y), room(low.slice(H - 1), x, y), room(body.slice(20), x, y), room(body.slice(1), x, y))
            if e is None or r > e[0]:
                e = (r, x, y)
    assert e[0] > WAIST["lug"] + 6, e
    low = low ^ (pk.cyl(0, 0, -1, 19.0, 2 * BASE_R) + pk.cyl(0, 0, 18.99, 400, 600))                 # her square foot, rounded to the base
    low = low - socket(**FOOT).translate((*FOOT_AT, 0)) + plug(**WAIST).translate((e[1], e[2], H)) - pk.cyl(0, 0, H - 60, H + 60, 2 * (WAIST["neck"] - BORE)).translate((e[1], e[2], 0))
    body = body - socket(**WAIST).translate((e[1], e[2], 0))
    keep = lambda m: max(m.decompose(), key=lambda q: q.volume())
    return keep(low), keep(body), tip.translate((*d, 0)), (e[1], e[2], H)


def room(cs, x, y):
    """The biggest circle round (x, y) that stays inside a section."""
    r = 1e9
    for ring in cs.to_polygons():
        a = np.asarray(ring, float) - (x, y)
        b = np.roll(a, -1, axis=0)
        t = np.clip(-(a * (b - a)).sum(1) / np.maximum(((b - a) ** 2).sum(1), 1e-9), 0, 1)[:, None]
        r = min(r, np.linalg.norm(a + t * (b - a), axis=1).min())
    inside = (cs ^ mf.CrossSection.square((0.2, 0.2), True).translate((x, y))).area() > 0.03
    return r if inside else 0


def check():
    """In through the gaps, round 50 degrees, and locked."""
    for d in (FOOT, WAIST):
        p, body = plug(**d) - pk.cyl(0, 0, -2, 60, 2 * (d["neck"] - BORE)), pk.cyl(0, 0, 0, 60, 2 * d["lug"] + 16)
        s = body - socket(**d)
        hit = lambda turn, z: (s.rotate((0, 0, turn)).translate((0, 0, z)) ^ p.trim_by_plane((0, 0, 1), 0.01)).volume()
        for z in (20, 12, 6, 2, 0.05):
            assert hit(-TURN, z) < 1, ("it doesn't go in", z, hit(-TURN, z))
        rub = [hit(-t, 0.02) for t in (40, 30, 20, 10)]
        assert max(rub) < 12, ("it jams on the way round", rub)
        assert hit(0, 0.02) < 40, ("too tight when locked", hit(0, 0.02))
        assert hit(0, 1.0) > 150, ("it lifts off", hit(0, 1.0))
        assert hit(8, 0.02) > 100, "it turns too far"
        print("twist joint", d, "rub on the way", [round(v, 1) for v in rub], "locked", round(hit(0, 0.02), 1), "1 mm up", round(hit(0, 1.0)))


def ball_hit(v=4.0):
    """A golf ball straight at the base at v m/s: peak push (N), and the bending stress it leaves in the wall (MPa). Hertz contact on a shell, by hand formulas."""
    E, m, k = 3000.0, 0.0459, 616.0                       # PLA, MPa; the ball, kg; its contact stiffness, N/mm^1.5 (about 100 MPa: a guess, varied little by it)
    shell = 2.3 * E * SHELL ** 2 / BASE_R
    energy, F = 500 * m * v * v, 1.0
    while 0.4 * F * (F / k) ** (2 / 3) + F * F / (2 * shell) < energy:
        F += 1
    return round(F), round(1.2 * F / SHELL ** 2)


def pull(neck, up, newton=30.0):
    """A child hangs newton on the torch, `up` mm above the joint: the stress across the layers at the plug's root (MPa). Only the outer and inner two lines of its wall count."""
    ro, ri = neck, neck - BORE
    second = math.pi / 4 * (ro ** 4 - (ro - 1.24) ** 4 + (ri + 1.24) ** 4 - ri ** 4)
    return round(newton * up * ro / second, 1)


def main():
    folder = os.path.join(pk.OUT, "hole-01-statue")
    check()
    b = base()
    low, up, tip, (wx, wy, H) = statue()
    whole = [(b, "base"), (low.translate((0, 0, BASE_H)), "lower"), (up.translate((0, 0, BASE_H + H)), "upper")]
    for i, (p, n) in enumerate(whole):
        for q, o in whole[i + 1:]:
            assert (p ^ q).volume() < 60, (n, o, (p ^ q).volume())
    F, stress = ball_hit()
    bend = dict(foot=pull(FOOT["neck"], 580), waist=pull(WAIST["neck"], 330))
    assert max(bend.values()) < 12, bend                  # PLA across its layers: about 25 to 30 at best
    print("30 N on the torch, MPa across the layers:", bend)
    print(f"a ball at 4 m/s: about {F} N, {stress} MPa in the base's wall (PLA breaks at about 45 or more)")
    test = [("plug", (pk.cyl(0, 0, -4, 0, 2 * FOOT["lug"] + 6) + plug(**FOOT) - pk.cyl(0, 0, -5, 60, 2 * (FOOT["neck"] - BORE))).translate((0, 0, 4))),
            ("socket", (pk.cyl(0, 0, 0, 21, 2 * FOOT["lug"] + 10) - socket(**FOOT)).translate((2 * FOOT["lug"] + 18, 0, 0)))]
    light = {"fill_pattern": "lightning"}
    T = dict(plastic="PLA", nozzle="0.6")
    plates = [pk.plate(folder, "hole-01-0-TEST-TWIST.3mf", test, "Hole 1 statue: TEST JOINT, print and twist this first", walls=3, infill=10, extra=light, air_ok=60, **T),
              pk.plate(folder, "hole-01-1-base.3mf", [("base", b)], "Hole 1 statue: the base", walls=LOOPS, infill=10, extra=light, air_ok=700, **T),
              pk.plate(folder, "hole-01-2-lower.3mf", [("lower", low)], "Hole 1 statue: foot to hips", walls=3, infill=10, extra=light, air_ok=120, meta=dict(designer="The Kracken", licence=LICENCE), **T),
              pk.plate(folder, "hole-01-3-upper.3mf", [("upper", up), ("tablet-corner", tip)], "Hole 1 statue: hips to torch (tree supports ON)", walls=3, infill=10, supports=True, brim=6, meta=dict(designer="The Kracken", licence=LICENCE), **T)]
    pk.save_summary(folder, plates, ball_at_4_m_s=dict(push_N=F, wall_stress_MPa=stress), torch_30N_MPa=bend, base_mm=dict(across=2 * BASE_R, high=BASE_H, wall=round(SHELL, 1)))
    green, pale, dark = (112, 168, 150), (150, 200, 184), (84, 136, 120)
    ball = mf.Manifold.sphere(21.35, 48).translate((-20, -118, 21.35))
    cut = lambda m: m.trim_by_plane((1, 0, 0), FOOT_AT[0])
    s = [p["slice"] for p in plates]
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 1, the statue: print files",
             [f"The base is {BASE_R / 5:g} cm across, {BASE_H / 10:g} high, with a {SHELL:.1f} mm wall ({LOOPS} wall loops). Everything twists together and locks: no pipe, no screws.",
              f"Test slice: {sum(q['hours'] for q in s):.0f} h and {sum(q['grams'] for q in s) / 1000:.1f} kg of PLA in all, plus the flame. Bambu Studio's own slice is the real number." if all(s) else ""],
             [(pk.render([(whole[0][0], dark), (whole[1][0], green), (whole[2][0], green), (ball, (250, 250, 250))], 25, 12, H=620), "Together. White:\nthe golf ball"),
              (pk.render([(whole[0][0], dark), (whole[1][0].rotate((0, 0, 0)).translate((0, 0, 60)), green), (whole[2][0].translate((0, 0, 120)), green)], 25, 12, H=620), "The three pieces"),
              (pk.render([(cut(whole[0][0]), dark), (cut(whole[1][0].trim_by_plane((0, 0, -1), -BASE_H - 90)), pale)], 90, 0, H=420), "Cut in half: the lugs under the lip,\nand the thick wall at ball height"),
              (pk.render([(m, c) for (_, m), c in zip(test, (dark, pale))], 20, 40, H=360), "Plate 0: the test joint. Print this first")], cols=2)


LICENCE = "CC BY 4.0 (adapted for printing; see reference/statue-models/README.md)"

if __name__ == "__main__":
    main()
