#!/usr/bin/env python3
"""Hole 7's two Brooklyn Bridge towers, ready to print: plain smooth stone, no supports, three plates.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole07_print.py

Writes for-the-printer/hole-07-towers/: one 3MF per plate, preview.png and summary.json. Sizes come from H7 and B7 (the hole's own
drawings), so the towers fit the bridge and the cut list. mm here, cm there.

One tower is five pieces: two outer piers, the middle pier (it hangs from the top and stops 6 cm above the grass, so
the ball rolls under it) and the top in two halves, each with one pointed arch. They're glued, with 8 mm dowels to line
them up (the same dowel as hole 1's statue). Hollow: "lightning" infill, which only props up the top surfaces. Axes: x across the bridge, y along it, z up from the platform's plywood.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402
from make_hole07_build import B7  # noqa: E402
from make_hole07_sheet import H7  # noqa: E402

GRASS = B7["grass"] * 10                      # 8: the piers stand on the plywood, the ball rolls on the grass
W, DEPTH = H7["tw_w"] * 1000, H7["tw_d"] * 1000          # 360 x 120
TOP = H7["tw_h"] * 1000 + GRASS               # 468
PIER, MID, ARCH = H7["pier"] * 1000, H7["mid_pier"] * 1000, H7["arch_w"] * 1000        # 80, 50, 75
APEX = H7["arch_h"] * 1000 + GRASS            # 348
MID_Z = H7["pier_gap"] * 1000 + GRASS         # 68: the middle pier's underside
P = {
    "arch_r": 105.0,                          # the pointed arch's radius: steep enough at its tip to print with no supports
    "plinth": (34.0, 3.0),                    # height, and how far the shaft above it steps in
    "band": (9.0, 3.0),                       # the string course where the arches spring: height, step
    "cornice": (22.0, 7.0),                   # at the top: height, how far it sticks out
    "dowel": (8.4, 20.0),                     # holes for 8 x 39 mm dowels
    "cord_d": 5.0, "rod_d": 7.0,              # holes for the cable cords and the string's 6 mm rod
    "rod_z": H7["rod_h"] * 1000 + GRASS,      # 88
}
RISE = math.sqrt(P["arch_r"] ** 2 - (P["arch_r"] - ARCH / 2) ** 2)
SPRING = round(APEX - RISE)                   # where the arches start to curve, and where the piers meet the top
C = 1.5                                       # small chamfer on the outside corners: smooth to touch, quick to print


def block(x0, x1, y0, y1, z0, z1, c=C):
    """A box with its upright corners cut off."""
    if c <= 0:
        return pk.box(x0, x1, y0, y1, z0, z1)
    return pk.prism([(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)], z0, z1)


def step_out(x0, x1, y0, y1, z0, z1, s, slope=1.0, sides=(1, 1, 1, 1)):
    """A band that sticks out s from the box, its underside sloping at 45 deg so it prints in the air."""
    a, b, c, d = (s * k for k in sides)
    lo = pk.box(x0, x1, y0, y1, z0, z0 + 0.01)
    hi = pk.box(x0 - a, x1 + b, y0 - c, y1 + d, z0 + s * slope, z1)
    return mf.Manifold.batch_hull([lo, hi])


def dowel_hole(x, y, z, side):
    """A dowel hole from the joint at height z, down (side -1) or up (+1) into the piece."""
    d, dep = P["dowel"]
    return pk.cyl(x, y, z - dep, z + 1, d) if side < 0 else pk.cyl(x, y, z - 1, z + dep, d)


def outer_pier():
    """Left-hand pier, x 0 to 80 (its bridge side is x = 80). The right-hand one is the same part turned round."""
    ph, ps = P["plinth"]
    y0, y1 = -DEPTH / 2, DEPTH / 2
    # the bridge side stays flush and plain all the way up, so nothing narrows the arch; the other three step in
    shaft = block(ps, PIER, y0 + ps, y1 - ps, 0, SPRING)
    plinth = mf.Manifold.batch_hull([block(0, PIER, y0, y1, 0, ph - ps), block(ps, PIER, y0 + ps, y1 - ps, ph - 0.01, ph)])
    bh, bs = P["band"]
    band = step_out(ps, PIER, y0 + ps, y1 - ps, SPRING - bh - bs, SPRING, bs, sides=(1, 0, 1, 1))
    m = shaft + plinth + band
    for y in (-30, 30):
        m -= dowel_hole(PIER / 2, y, SPRING, -1)
    for x in (22, PIER - 20):                 # four 4 x 30 wood screws up through the platform
        for y in (y0 + 24, y1 - 24):
            m -= pk.cyl(x, y, -1, 24, pk.SCREW_D)
    m -= mf.Manifold.cylinder(26, P["rod_d"] / 2, P["rod_d"] / 2).rotate((90, 0, 0)).translate((PIER - 12, y1 + 1, P["rod_z"]))
    m -= mf.Manifold.cylinder(26, P["rod_d"] / 2, P["rod_d"] / 2).rotate((90, 0, 0)).translate((PIER - 12, y0 + 25, P["rod_z"]))
    return m


def mid_pier():
    """The hanging middle pier, drawn in place (centred on x = 0), its underside at 68."""
    y0, y1, s = -DEPTH / 2, DEPTH / 2, P["plinth"][1]
    m = block(-MID / 2, MID / 2, y0 + s, y1 - s, MID_Z, SPRING)
    for x in (-MID / 4, MID / 4):
        for y in (-30, 30):
            m -= dowel_hole(x, y, SPRING, -1)
    return m


def arch_hole(xc):
    r = P["arch_r"]
    pts = [(xc - ARCH / 2, SPRING - 1), (xc + ARCH / 2, SPRING - 1)]
    a_end = math.asin(RISE / r)
    pts += [(xc + ARCH / 2 - r + r * math.cos(a), SPRING + r * math.sin(a)) for a in np.linspace(0, a_end, 24)]
    pts += [(xc - ARCH / 2 + r - r * math.cos(a), SPRING + r * math.sin(a)) for a in np.linspace(a_end, 0, 24)[1:]]
    return mf.CrossSection([pts]).extrude(DEPTH + 40).rotate((90, 0, 0)).translate((0, DEPTH / 2 + 20, 0))


def top_half():
    """The left half of the tower's top, x -180 to 0, from the springing line up. The right half is the same part turned."""
    s, y0, y1 = P["plinth"][1], -DEPTH / 2, DEPTH / 2
    m = pk.box(-W / 2 + s, 0, y0 + s, y1 - s, SPRING, TOP)
    ch, cs = P["cornice"]
    m += step_out(-W / 2 + s, 0, y0 + s, y1 - s, TOP - ch - cs, TOP, cs + s, sides=(1, 0, 1, 1))
    m -= arch_hole(-(MID + ARCH) / 2)
    for y in (-30, 30):                       # dowels: down into the outer pier and the middle pier, across to the other half
        m -= dowel_hole(-W / 2 + PIER / 2, y, SPRING, 1) + dowel_hole(-MID / 4, y, SPRING, 1)
        m -= mf.Manifold.cylinder(21, P["dowel"][0] / 2, P["dowel"][0] / 2).rotate((0, 90, 0)).translate((-20, y, TOP - 55))
    # the main cable's cord goes through the top above each outer pier, front to back
    m -= mf.Manifold.cylinder(DEPTH + 60, P["cord_d"] / 2, P["cord_d"] / 2).rotate((90, 0, 0)).translate((-W / 2 + PIER - 12, DEPTH / 2 + 30, TOP - 45))
    return m


def turned(m):
    return m.rotate((0, 0, 180))


def tower():
    """The five pieces in place."""
    left = outer_pier().translate((-W / 2, 0, 0))
    return [("outer pier", left), ("outer pier, turned", turned(left)), ("middle pier", mid_pier()), ("top half", top_half()), ("top half, turned", turned(top_half()))]


def check_tower(pieces):
    whole = pk.union([m for _, m in pieces])
    b = whole.bounding_box()
    base = whole.slice(1).bounds()
    assert abs(base[2] - base[0] - W) < 0.1 and abs(base[3] - base[1] - DEPTH) < 0.1, base          # the front rails butt against this
    assert abs(b[5] - TOP) < 0.1
    for i, (na, a) in enumerate(pieces):
        for nb, c in pieces[i + 1:]:
            assert (a ^ c).volume() < 1, f"{na} and {nb} overlap"
    r = H7["ball_d"] * 1000 / 2 if "ball_d" in H7 else 21.35
    for x in np.arange(-W / 2 + PIER + r + 0.5, W / 2 - PIER - r, 4):                               # the ball rolls through anywhere on the deck
        lane = mf.Manifold.cylinder(300, r, r, 48).rotate((90, 0, 0)).translate((float(x), 150, GRASS + r))
        assert (lane ^ whole).volume() < 1, f"the ball hits the tower at x = {x:.0f}"


def main():
    folder = os.path.join(pk.OUT, "hole-07-towers")
    pieces = tower()
    check_tower(pieces)
    op, mp, th = pk.on_bed(outer_pier()), pk.on_bed(mid_pier()), pk.on_bed(top_half())
    gap = 9
    piers = []
    for i in range(4):
        piers.append((f"outer-pier-{i+1}", op.translate(((i % 2) * (PIER + gap), (i // 2) * (DEPTH + gap), 0))))
    for i in range(2):
        piers.append((f"middle-pier-{i+1}", mp.translate((2 * (PIER + gap) + MID / 2, i * (DEPTH + gap), 0))))
    tops = [("top-half-1", th.translate((W / 2, 0, 0))), ("top-half-2", th.translate((W / 2, DEPTH + 2 * P["cornice"][1] + gap, 0)))]
    opts = dict(plastic="PLA", nozzle="0.6", walls=2, infill=10, extra={"fill_pattern": "lightning"})
    plates = [pk.plate(folder, "hole-07-towers-1-piers.3mf", piers, "Hole 7 towers: all the piers for both towers", brim=4, air_ok=40, **opts),
              pk.plate(folder, "hole-07-towers-2-tops.3mf", tops, "Hole 7 towers: the top of one tower (print this plate TWICE)", copies=2, brim=4, air_ok=700, **opts)]
    pk.save_summary(folder, plates, arch_springs_at_mm=SPRING)
    stone, dark = (205, 196, 178), (186, 176, 156)
    cols = [stone, stone, dark, stone, stone]
    ball = mf.Manifold.sphere(21.35, 64).translate((-60, -140, GRASS + 21.35))
    whole = [(m, c) for (_, m), c in zip(pieces, cols)]
    shift = [(-50, 0, 0), (50, 0, 0), (0, 0, 0), (-50, 0, 90), (50, 0, 90)]
    tiles = [(pk.render(whole + [(ball, (250, 250, 250))], 0, 4, H=560), "From the tee. White: the ball. It rolls under\nthe middle pier and through either arch"),
             (pk.render(whole, 35, 18, H=560), "Three-quarter view: plain faces, a plinth,\na band and a cornice"),
             (pk.render([(m.translate(t), c) for (_, m), c, t in zip(pieces, cols, shift)], 25, 12, H=560), "One tower: five pieces, three shapes"),
             (pk.render([(m, stone) for _, m in piers], 30, 30, H=420), "Plate 1: the piers for both towers"),
             (pk.render([(m, stone) for _, m in tops], 30, 30, H=420), "Plate 2: one tower's top. Print it twice")]
    s = [p["slice"] for p in plates]
    tot = "" if not all(s) else (f"Test slice: {sum(p['slice']['hours'] * p['copies'] for p in plates):.0f} h and "
                                 f"{sum(p['slice']['grams'] * p['copies'] for p in plates)/1000:.1f} kg of PLA for both (0.6 mm hotend). ")
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 7, the Brooklyn Bridge towers: print files",
             [f"{W/10:.0f} wide × {DEPTH/10:.0f} deep at the foot, {H7['tw_h']*100:.0f} above the bridge (cm). No supports.", tot + "Bambu Studio's own slice is the real number."], tiles, cols=3)


if __name__ == "__main__":
    main()
