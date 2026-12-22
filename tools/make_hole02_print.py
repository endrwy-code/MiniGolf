#!/usr/bin/env python3
"""Hole 2's three wheel fillers: wedges that close the gap between a rail and the tyre, so a ball can't jam there.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole02_print.py                          # for the wheel in the plan (41.3 across, tyre 5.4)
    python3 tools/make_hole02_print.py 40.5 5.1 0.8             # measured: across, tyre width, gap from rail to tyre (cm)

WAIT for the real wheels: measure one, stand it in its slot, measure its gap at the tyre's widest point (hub height),
then run this again with the three numbers. Writes for-the-printer/hole-02-wheels/. Sizes come from H2 in
make_hole02_sheets.py. mm here, cm there. Axes: x along the lane, y from the rail's face toward the wheel, z up from the grass.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402
from make_hole02_sheets import H2  # noqa: E402

GRASS = 8.0                     # pile height assumed for the whole course; measure it
PLAY = 2.0                      # the wedge stays this far off the tyre


def filler(wheel_d, tyre, gap):
    R = wheel_d / 2
    z0 = H2["deck_h"] * 10 + GRASS                              # the grass, above the floor the wheel stands on
    tall = H2["deck_h"] * 10 + H2["rail_h"] * 10 - z0           # up to the rail's top
    half = tyre / 2 + 3
    edge = lambda z: gap + R - math.sqrt(max(R * R - (R - z0 - z) ** 2, 0)) - PLAY      # how far out the wedge reaches at height z
    zs = [z for z in np.linspace(0, tall, 40) if edge(z) > 2.4]
    prof = [(0, 0)] + [(edge(z), z) for z in zs] + [(0, zs[-1])]
    m = mf.CrossSection([prof], mf.FillRule.NonZero).extrude(2 * half).rotate((90, 0, 90)).translate((-half, 0, 0))
    for sx in (-1, 1):                                          # 4 x 30 screws through the rail (1.2) into the wedge
        m -= mf.Manifold.cylinder(min(19.0, edge(12) - 2) + 1, pk.SCREW_D / 2, pk.SCREW_D / 2).rotate((-90, 0, 0)).translate((sx * (half - 12), -1, 12))
    return m, edge(0), tall


def main():
    a = [float(v) * 10 for v in sys.argv[1:4]]
    measured = len(a) == 3
    wheel_d, tyre, gap = a if measured else (H2["wheel_d"] * 10, H2["wheel_t"] * 10, H2["rail_gap"] * 10)
    folder = os.path.join(pk.OUT, "hole-02-wheels")
    m, foot, tall = filler(wheel_d, tyre, gap)
    m = pk.on_bed(m)
    b = m.bounding_box()
    parts = [(f"filler-{n}", m.translate((i * (b[3] - b[0] + 12), 0, 0))) for i, n in enumerate(("W1", "W3", "W4"))]
    name = "hole-02-wheel-fillers.3mf" if measured else "hole-02-wheel-fillers-WAIT-measure-the-wheels.3mf"
    plates = [pk.plate(folder, name, parts, "Hole 2: three wheel fillers" + ("" if measured else " (plan sizes: measure the wheels first)"),
                       plastic="PLA", nozzle="0.6", walls=3, infill=15)]
    pk.save_summary(folder, plates, wheel_mm=dict(across=wheel_d, tyre=tyre, gap=gap, measured=measured))
    R, z0 = wheel_d / 2, H2["deck_h"] * 10 + GRASS
    th = np.linspace(0, 2 * math.pi, 97)[:-1]
    ring = mf.CrossSection([np.c_[np.cos(th), np.sin(th)] * (tyre / 2) + [R - tyre / 2, 0]]).revolve(128)          # the tyre, axis z
    wheel = ring.rotate((0, 90, 0)).translate((0, gap + R, R - z0)).trim_by_plane((0, 0, 1), 0).trim_by_plane((0, -1, 0), -150)
    rail = pk.box(-110, 110, -12, 0, -8, tall)
    ball = mf.Manifold.sphere(21.35, 48).translate((-75, 24, 21.35))
    tiles = [(pk.render([(m, (142, 98, 168)), (wheel, (70, 74, 82)), (rail, (200, 160, 110)), (ball, (250, 250, 250))], 125, 25, H=460), "In place: the wedge between the rail and the tyre"),
             (pk.render([(m, (142, 98, 168))], 150, 25, H=360), f"One wedge: {b[3]-b[0]:.0f} × {b[4]-b[1]:.0f} × {b[5]-b[2]:.0f} mm")]
    s = plates[0]["slice"]
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 2, the wheel fillers: print file",
             [("Made for the measured wheels." if measured else "PLAN SIZES. Don't print yet: the wheels have to be measured first, then Claude re-runs the tool."),
              f"Three the same, for W1, W3 and W4." + (f" Test slice: {s['hours']} h, {s['grams']} g of PLA." if s else "")], tiles, cols=2)


if __name__ == "__main__":
    main()
