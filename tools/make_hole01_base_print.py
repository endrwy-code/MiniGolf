#!/usr/bin/env python3
"""Hole 1: a printed base under the statue, instead of the 160 mm PVC pipe (team, 30 Dec). No screws in it, no supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole01_base_print.py

Writes for-the-printer/hole-01-base/: the 3MF, preview.png and summary.json. Sizes in mm.
A round cup, printed upside down as it lies in the file: its flat top on the bed, its open end up. Same size as the pipe it replaces, 160 across
and 100 high, round so balls glance off, and taller than a ball so nothing hits her printed hem. It drops over a wooden block that is screwed
to the island, so no screw goes into the print. Four shallow corner marks on top show where her square foot (153 x 152) is glued.
"""
import os, sys

import manifold3d as mf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402

D, H, WALL, TOP = 160.0, 100.0, 3.0, 4.0
BLOCK, FOOT = 100.0, (153.0, 152.0)             # the wooden block inside; her foot


def base():
    """As it prints: top face down."""
    m = pk.cyl(0, 0, 0, 1.0, D - 2, D) + pk.cyl(0, 0, 0.99, H, D)
    m -= pk.cyl(0, 0, TOP, H + 1, D - 2 * WALL)
    # her foot is wider than the cup at its corners, so the marks are the four straight sides: shallow lines, 1.2 wide and 0.6 deep
    for x, y, w, d in ((FOOT[0] / 2, 0, 1.2, 30), (-FOOT[0] / 2, 0, 1.2, 30), (0, FOOT[1] / 2, 30, 1.2), (0, -FOOT[1] / 2, 30, 1.2)):
        m -= pk.box(x - w / 2, x + w / 2, y - d / 2, y + d / 2, -1, 0.6)
    return m


def main():
    assert BLOCK * 2 ** 0.5 < D - 2 * WALL - 4, "the block won't go in"
    folder = os.path.join(pk.OUT, "hole-01-base")
    b = base()
    p = pk.plate(folder, "hole-01-statue-base.3mf", [("statue-base", b)], "Hole 1: the statue's base (prints upside down)", plastic="PLA", nozzle="0.6", walls=3, infill=15, air_ok=200)
    pk.save_summary(folder, [p], size_mm=dict(across=D, tall=H, inside=D - 2 * WALL))
    s = p.get("slice")
    up = b.rotate((180, 0, 0)).translate((0, 0, H))
    foot = mf.Manifold.cube((*FOOT, 14)).translate((-FOOT[0] / 2, -FOOT[1] / 2, H))
    block = pk.box(-BLOCK / 2, BLOCK / 2, -BLOCK / 2, BLOCK / 2, 0, 36).translate((0, 0, -130))
    ball = mf.Manifold.sphere(21.35, 48).translate((-30, -115, 21.35))
    col, white, ply = (112, 168, 150), (250, 250, 250), (222, 189, 140)
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 1, the statue's base: print file",
             [f"{D / 10:g} across, {H / 10:g} high, open underneath. " + (f"{s['hours']} h and {s['grams']} g (test slice)." if s else "About 0.28 kg (worked out)."),
              "It drops over a wooden block screwed to the island. No screws in the print."],
             [(pk.render([(up, col), (ball, white)], 20, 24, H=420), "On the island. White: the golf ball"),
              (pk.render([(up, col), (foot, (150, 200, 184)), (block, ply)], 25, 20, H=420), "Her foot glued on top;\nthe wooden block goes inside"),
              (pk.render([(b, col)], 20, 35, H=420), "How it prints:\nupside down, open end up")], cols=3)
    print("volume cm3", round(b.volume() / 1000), "grams solid", round(b.volume() / 1000 * 1.24))


if __name__ == "__main__":
    main()
