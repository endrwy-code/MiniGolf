#!/usr/bin/env python3
"""Hole 8's centre ramp as a 3D print (asked for on 27 Dec; the ramp's plan is still wood): two identical halves. No supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole08_ramp_print.py

Writes for-the-printer/hole-08-ramp/: a 3MF and an STL of one half, preview.png and summary.json. Sizes in mm. The outside is the wooden
ramp's (wood_parts.py): 600 long, 240 wide, 50 high. It's cut across the middle, where hole 8's two boxes meet, so each half stays on its own box.
"""
import os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M        # noqa: E402
import print_kit as pk                 # noqa: E402
import wood_parts as W                 # noqa: E402
from make_hole08_print import stl      # noqa: E402

X0, LONG, WIDE = W.P8["ramp"]
HIGH, HALF, NOSE = W.P8["rise"], LONG / 2, 0.6       # NOSE: how thick the front edge is, two layers; sand it to nothing
SCREWS = [(170, -80), (170, 80), (255, 0)]            # from the front edge, from the middle line: 4 x 30 screws up through the 12 deck
DEEP = 20


def top():
    """The ramp's top line over one half, (from the front edge, height): the wooden skin's own curve."""
    n = len(W.ramp_skin()) // 2
    pts = sorted((x, z) for x, z in W.ramp_skin()[n:] if x < HALF - 0.01)
    return [(x, max(z, NOSE)) for x, z in pts] + [(HALF, HIGH)]


def half():
    """One half, lying as it prints and as it's used: front edge at y = 0, across x."""
    m = mf.CrossSection([np.array([(0, 0), (HALF, 0)] + top()[::-1])], mf.FillRule.Positive).extrude(WIDE)      # (along, up, across)
    m = m.transform(np.array([[0, 0, 1, -WIDE / 2], [1, 0, 0, 0], [0, 1, 0, 0]], float))                         # -> (across, along, up)
    for y, x in SCREWS:
        m -= pk.cyl(x, y, -1, DEEP, pk.SCREW_D) + pk.cyl(x, y, -1, 0.8, pk.SCREW_D + 1.6)
    return m


def check(m):
    h = lambda y: np.interp(y, *zip(*top()))
    for y, x in SCREWS:
        assert h(y) - DEEP > 5, ("the screw hole nearly comes out of the top", y, h(y))
        for s in (-1, 1):                               # half 1 runs up to the joint, half 2 is the same part turned round
            at = X0 + HALF + s * (HALF - y)
            for p in (q for q in M.collect()[8] if q.kind == "Cross piece"):
                assert not p.o[0] - 10 < at < p.o[0] + M.T + 10, ("a screw meets a cross piece", at, p.o[0])
    a = m.translate((0, -HALF, 0))
    both = a + a.rotate((0, 0, 180))
    want = LONG, WIDE, HIGH
    b = both.bounding_box()
    assert np.allclose((b[4] - b[1], b[3] - b[0], b[5] - b[2]), want, atol=0.05), (b, want)
    assert (a ^ a.rotate((0, 0, 180))).volume() < 1, "the halves overlap"


def main():
    folder, m = os.path.join(pk.OUT, "hole-08-ramp"), half()
    check(m)
    args = dict(plastic="PLA", nozzle="0.6", walls=2, infill=10, extra={"fill_pattern": sys.argv[1] if len(sys.argv) > 1 else "lightning"}, air_ok=0)
    plates = [pk.plate(folder, "hole-08-ramp-half.3mf", [("ramp-half", m)], "Hole 8: half the ramp (print this plate TWICE)", copies=2, **args)]
    stl(os.path.join(folder, "hole-08-ramp-half.stl"), [m])
    pk.save_summary(folder, plates, size_mm=dict(long=LONG, wide=WIDE, high=HIGH))
    s, blue = plates[0]["slice"], (34, 75, 137)
    a, ball = m.translate((0, -HALF, 0)), mf.Manifold.sphere(21.35, 48).translate((-165, -180, 21.35))
    tiles = [(pk.render([(m, blue)], 35, 28, H=420), "One plate: one half"),
             (pk.render([(a, blue), (a.rotate((0, 0, 180)).translate((0, 6, 0)), (60, 105, 170)), (ball, (250, 250, 250))], 60, 24, H=420), "Two halves make the ramp. White: the golf ball"),
             (pk.render([(m.rotate((-115, 0, 0)), blue)], 20, 10, H=420), "Underneath: three screw holes")]
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 8, the ramp: print file",
             [f"{LONG / 10:g} long, {WIDE / 10:g} wide, {HIGH / 10:g} high, in two identical halves. " + (f"Test slice: {s['hours']} h and {s['grams']} g a half." if s else ""),
              "The plan is still a wooden ramp. This has the same outside shape."], tiles, cols=2)


if __name__ == "__main__":
    main()
