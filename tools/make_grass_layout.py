#!/usr/bin/env python3
"""How to cut the grass: one new 2 m wide length for the long lanes, the seven rolls already bought for everything else.

Usage:  python3 tools/make_grass_layout.py
Writes: docs/grass-cutting.svg and .png

Sizes in cm, from the simple version (22 Dec). It fails if a piece doesn't fit its roll, two pieces overlap or one is missing.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import t, dim, render, wrap_svg, ROOT, INK, INK2  # noqa: E402

# every grass piece: (hole, what) -> (length, width)
NEED = {(1, "lane"): (149, 60), (1, "ramp"): (77, 60), (1, "island"): (120, 120), (2, "whole lane"): (480, 120), (6, "tee"): (120, 60),
        (6, "covered ramp"): (70, 60), (6, "green"): (240, 60), (7, "tee deck"): (80, 70), (7, "goal deck"): (110, 80), (7, "bridge"): (180, 20),
        (8, "whole lane"): (240, 80)}
# roll -> (length, width, [(piece, x, y, turned)]); measured sizes of the seven rolls as reported 18 Dec
ROLLS = [("NEW: one 5 m length off a 2 m wide roll", 500, 200, [((2, "whole lane"), 0, 0, 0), ((8, "whole lane"), 0, 120, 0), ((6, "green"), 240, 120, 0),
                                                              ((7, "bridge"), 240, 180, 0)]),
         ("Have: 150 × 199", 199, 150, [((1, "lane"), 0, 0, 1), ((1, "ramp"), 60, 0, 1), ((6, "covered ramp"), 60, 77, 1)]),
         ("Have: 148 × 130", 148, 130, [((1, "island"), 0, 0, 0)]),
         ("Have: 148 × 126", 148, 126, [((6, "tee"), 0, 0, 0)]),
         ("Have: 148 × 118", 148, 118, [((7, "goal deck"), 0, 0, 0)]),
         ("Have: 148 × 108", 148, 108, [((7, "tee deck"), 0, 0, 0)]),
         ("Have: 130 × 108, spare", 130, 108, []),
         ("Have: 170 × 147, odd shape, spare", 170, 147, [])]
COL = {1: "#8fc7a0", 2: "#f3c76b", 6: "#b9a3dc", 7: "#8db8e8", 8: "#f0a08c"}


def check():
    seen = []
    for name, L, W, items in ROLLS:
        boxes = []
        for key, x, y, turned in items:
            l, w = NEED[key][::-1] if turned else NEED[key]
            assert x + l <= L and y + w <= W, (name, key)
            assert all(x >= b[2] or b[0] >= x + l or y >= b[3] or b[1] >= y + w for b in boxes), (name, key, "overlaps")
            boxes.append((x, y, x + l, y + w))
            seen.append(key)
    assert sorted(seen) == sorted(NEED), set(NEED) - set(seen)


def main():
    check()
    k, b = 2.0, [t(40, 44, "Cutting the grass, holes 1, 2, 6, 7 and 8 (cm)", 24, INK, weight="bold"),
                 t(40, 70, "One new 5 m length does every long lane with no seam. The seven rolls you have do the rest. Lay each hole's pile the same way.", 15, INK2)]
    spots = [(70, 130), (70, 600), (520, 600), (870, 600), (70, 960), (420, 960), (770, 960), (70, 1265)]
    for (name, L, W, items), (ox, oy) in zip(ROLLS, spots):
        b.append(t(ox, oy - 10, name, 15, INK, weight="bold"))
        b.append(f'<rect x="{ox}" y="{oy}" width="{L * k}" height="{W * k}" fill="#ececec" stroke="{INK}" stroke-dasharray="{"" if items else "6 4"}"/>')
        for key, x, y, turned in items:
            l, w = NEED[key][::-1] if turned else NEED[key]
            b.append(f'<rect x="{ox + x * k}" y="{oy + y * k}" width="{l * k}" height="{w * k}" fill="{COL[key[0]]}" stroke="{INK}"/>')
            cx, cy = ox + (x + l / 2) * k, oy + (y + w / 2) * k
            size = f"{NEED[key][0]} × {NEED[key][1]}"
            if w < 30:
                b.append(t(cx, cy + 5, f"Hole {key[0]} {key[1]}, {size}", 14, INK, "middle", "bold"))
            else:
                b.append(t(cx, cy - 12, f"Hole {key[0]}", 15, INK, "middle", "bold"))
                b.append(t(cx, cy + 6, key[1], 13, INK, "middle"))
                b.append(t(cx, cy + 23, size, 13, INK, "middle"))
    ox, oy = spots[0]
    b.append(dim(ox, oy + 415, ox + 1000, oy + 415, "500", 14, INK2, size=14))
    b.append(dim(ox - 16, oy + 240, ox - 16, oy, "120", 14, INK2, size=14, side=-1))
    b.append(dim(ox - 16, oy + 400, ox - 16, oy + 240, "80", 14, INK2, size=14, side=-1))
    b.append(t(ox + 420, 1330, "Ask the shop to slit the new length into a 120 and an 80 strip:", 16, INK, weight="bold"))
    b.append(t(ox + 420, 1354, "both are cuts you need, and the rolls then fit in a car.", 16, INK))
    b.append(t(ox + 420, 1390, "Pool table (hole 9), if you want it: buy 7.5 m instead of 5.", 16, INK))
    render(wrap_svg(1200, 1600, "Cutting the grass", b), 1200, 1600, os.path.join(ROOT, "docs", "grass-cutting"))


if __name__ == "__main__":
    main()
