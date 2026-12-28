#!/usr/bin/env python3
"""Hole 4, the Subway Car: windows and doors cut from A1 foamboard and stuck on (a proposal, 28 Dec).

Usage:  python3 tools/make_hole04_foam.py
Writes: holes/04-subway-car/foamboard.svg and .png    how it looks, where each piece goes, and how to cut the A1 sheets

Sizes in cm, from the simple version's planned walls (make_skeleton_model.hole4), not measured on the built car.
Every row on a sheet is packed by hand below; check() fails if a piece overlaps, runs off, or is miscounted.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, EST, t, dim, render, wrap_svg  # noqa: E402

A1 = (84.1, 59.4)
L, WALL, BENCH = 360.0, 41.5, 26.5              # inside length; wall top and bench top above the room floor
DOORS, LEAF = (30, 120, 240, 330), 11.7         # door centres; two leaves each, 0.6 apart, so none crosses a joint
RUNS = ((15.5, 1), (75, 2), (180, 3), (285, 2), (344.5, 1))    # window groups: centre, how many
PITCH = 31.0                                    # big windows, centre to centre
GREY, WHITE, BLACK, BLUE, YEL = "#aab0b5", "#ffffff", "#2b2d33", "#1f4a94", "#f2c230"

# letter: (name, width, height, how many, colour, height of its bottom edge above the room floor)
P = {"A": ("door leaf, outside", LEAF, 33.8, 16, WHITE, 6),
     "B": ("door leaf, inside", LEAF, 13.2, 16, WHITE, 27),
     "C": ("front door", 13.5, 33.8, 1, WHITE, 6),
     "D": ("big window, outside", 27.5, 11.5, 14, BLACK, 26.5),
     "E": ("big window, inside", 27.5, 9.5, 14, BLACK, 29.5),
     "F": ("small window, outside", 12, 11.5, 4, BLACK, 26.5),
     "G": ("small window, inside", 12, 9.5, 4, BLACK, 29.5),
     "H": ("door window, outside", 7, 11.5, 16, BLACK, 26.5),
     "J": ("door window, inside", 7, 8.5, 16, BLACK, 29.5),
     "K": ("front window", 13.5, 11.5, 2, BLACK, 26.5),
     "M": ("front door window", 8, 11.5, 1, BLACK, 26.5)}

# each sheet: rows of (letter, how many, turned on its side?), stacked down the 59.4 side (upright: down the 84.1)
SHEETS = [("White 1 (upright)", [[("A", 5, 0)], [("A", 5, 0)], [("B", 5, 0)]]),
          ("White 2", [[("A", 6, 0), ("C", 1, 0)], [("B", 7, 0)], [("B", 4, 1)]]),
          ("Black 1", [[("D", 3, 0)]] * 4 + [[("D", 2, 0), ("K", 2, 0)]]),
          ("Black 2", [[("E", 3, 0)]] * 4 + [[("E", 2, 0), ("G", 2, 0)], [("H", 12, 0)]]),
          ("Black 3", [[("H", 4, 0), ("F", 4, 0)], [("J", 12, 0)], [("J", 4, 0), ("G", 2, 0), ("M", 1, 0)]])]


def place(rows, upright=False):
    out, y = [], 0.0
    for row in rows:
        x = h = 0.0
        for k, n, turned in row:
            w, hh = (P[k][2], P[k][1]) if turned else P[k][1:3]
            for _ in range(n):
                out.append((k, x, y, w, hh))
                x += w
            h = max(h, hh)
        y += h
    return [(k, b, a, d, c) for k, a, b, c, d in out] if upright else out      # drawn lying down


def check():
    got = {k: 0 for k in P}
    for name, rows in SHEETS:
        items = place(rows, "upright" in name)
        for i, (k, x, y, w, h) in enumerate(items):
            got[k] += 1
            assert x + w <= A1[0] + 1e-6 and y + h <= A1[1] + 1e-6, f"{name}: {k} runs off at {x + w:.1f}, {y + h:.1f}"
            assert P[k][4] == (WHITE if "White" in name else BLACK), f"{name}: {k} is the wrong colour"
            for _, a, b, c, d in items[:i]:
                assert x >= a + c - 1e-6 or a >= x + w - 1e-6 or y >= b + d - 1e-6 or b >= y + h - 1e-6, f"{name}: {k} overlaps"
    want = {k: v[3] for k, v in P.items()}
    assert got == want, f"cut {got}, want {want}"
    for inside in (0, 1):                       # on the wall: nothing overlaps, crosses a joint or leaves the wall
        spans = sorted((x, x + P[k][1]) for k, x in wall(inside) if k in "ABDEFG")
        assert spans[0][0] >= 0 and spans[-1][1] <= L
        assert all(b[0] - a[1] > 0.5 for a, b in zip(spans, spans[1:])), "pieces touch on the wall"
        assert not any(a < j < b for a, b in spans for j in (120, 240)), "a piece crosses a joint"
    for k, v in P.items():
        assert v[5] + v[2] <= WALL - 1 and (k not in "BEGJ" or v[5] > BENCH), f"{k} doesn't fit the wall's height"


def wall(inside):
    leaf, big, small, glass = "BEGJ" if inside else "ADFH"
    out = []
    for c, n in RUNS:
        k = small if n == 1 else big
        c = {15.5: 8.5, 344.5: 351.5}.get(c, c)
        out += [(k, c + (i - (n - 1) / 2) * (PITCH if n < 3 else 29.8) - P[k][1] / 2) for i in range(n)]
    for d in DOORS:
        for x in (d - 0.3 - LEAF, d + 0.3):
            out += [(leaf, x), (glass, x + (LEAF - P[glass][1]) / 2)]
    return out


def box(x, y, w, h, fill, stroke=INK, sw=0.8):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def elevation(ox, base, S, inside):
    X, Z = lambda x: ox + x * S, lambda z: base - z * S
    out = [box(X(0), Z(WALL), L * S, WALL * S, GREY, INK, 1.4)]
    if inside:
        out += [box(X(0), Z(16.5), L * S, 16.5 * S, "#e3e6e8", INK3), box(X(0), Z(BENCH), L * S, 1.2 * S, BLUE),
                t(X(L / 2), Z(20), "bench", 13, INK, "middle"), t(X(L / 2), Z(6), "(below the car's floor)", 13, INK2, "middle")]
    else:
        edges = [0] + [e for d in DOORS for e in (d - 12, d + 12)] + [L]
        for a, b in zip(edges[::2], edges[1::2]):
            out.append(box(X(a), Z(22.2), (b - a) * S, 3.2 * S, BLUE, "none"))
    for k, x in wall(inside):
        _, w, h, _, col, z = P[k]
        out.append(box(X(x), Z(z + h), w * S, h * S, col))
        out.append(t(X(x + w / 2), Z(z + h / 2) + 5 if k != "A" else Z(z + 8), k, 14, "#fff" if col == BLACK else INK, "middle", "bold"))
        if k == "B":
            out.pop()
            out.append(t(X(x + 1.2), Z(z + h - 1) + 7, k, 10, INK, "middle", "bold"))
    for j in (120, 240):
        out.append(f'<line x1="{X(j):.1f}" y1="{Z(WALL) - 8:.1f}" x2="{X(j):.1f}" y2="{Z(0) + 8:.1f}" stroke="{EST}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    return out


def sheet():
    W, H, S = 1700, 1660, 4.4
    o = [t(40, 48, "Hole 4, the train: windows and doors from A1 foamboard (cm)", 28, INK, weight="bold"),
         t(40, 78, "5 sheets, 5 mm thick: 3 black, 2 white. Proposal, 28 Dec. Sizes follow the plans: measure the built walls first.", 17, INK2),
         t(40, 122, "Outside, both long walls", 18, INK, weight="bold")]
    o += elevation(40, 320, S, False)
    o += [t(40, 366, "Inside, both long walls", 18, INK, weight="bold")] + elevation(40, 564, S, True)
    o.append(t(40, 590, "Orange dashes: the joints between boxes. No piece crosses one, so the train still comes apart.  Blue stripe: paint or tape, 3.2 wide, its bottom 19 off the floor.", 14, EST))
    # sheets
    s2, x0, y0 = 5.9, 40, 660
    o.append(t(40, 634, "How to cut the sheets (each 84.1 × 59.4; hatched = left over)", 18, INK, weight="bold"))
    o.append('<defs><pattern id="h" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#f3efe6"/><line x1="0" y1="0" x2="0" y2="9" stroke="#cbbf9f" stroke-width="2"/></pattern></defs>')
    for i, (name, rows) in enumerate(SHEETS):
        sx, sy = x0 + (i % 3) * 552, y0 + 28 + (i // 3) * 412
        o += [t(sx, sy - 8, name.replace(" (upright)", ""), 16, INK, weight="bold"), box(sx, sy, A1[0] * s2, A1[1] * s2, "url(#h)", INK, 1.6)]
        for k, x, y, w, h in place(rows, "upright" in name):
            ink = "#fff" if P[k][4] == BLACK else INK
            o.append(box(sx + x * s2, sy + y * s2, w * s2, h * s2, P[k][4], "#8d9299", 1))
            cx, cy = sx + (x + w / 2) * s2, sy + (y + h / 2) * s2
            o += [t(cx, cy, k, 17, ink, "middle", "bold"), t(cx, cy + 15, f"{P[k][1]:g}×{P[k][2]:g}", 11 if w > 8 else 9, ink, "middle")]
    # the front, in the sixth place
    sx, sy, sf = x0 + 2 * 552, y0 + 28 + 412, 5.2
    X, Z = lambda y: sx + 20 + (y + 31.2) * sf, lambda z: sy + 250 - z * sf
    o += [t(sx, sy - 8, "The front (outside, cup end)", 16, INK, weight="bold"), box(X(-31.2), Z(WALL), 62.4 * sf, WALL * sf, GREY, INK, 1.4),
          box(X(-31.2), Z(22.2), 62.4 * sf, 3.2 * sf, BLUE, "none")]
    for k, y in (("C", -6.75), ("M", -4), ("K", -26), ("K", 12.5)):
        _, w, h, _, col, z = P[k]
        o += [box(X(y), Z(z + h), w * sf, h * sf, col), t(X(y + w / 2), Z(z + (8 if k == "C" else h / 2)) + 5, k, 14, "#fff" if col == BLACK else INK, "middle", "bold")]
    o += [f'<circle cx="{X(y):.1f}" cy="{Z(12):.1f}" r="{3.2 * sf:.1f}" fill="{YEL}" stroke="{INK}"/>' for y in (-19.25, 19.25)]
    o.append(t(sx, sy + 284, "Headlights: 6.4 circles from a white offcut, painted yellow.", 14, INK2))
    # list
    y = 1530
    o.append(t(40, y - 14, "Every piece (width × height, how many; bottom edge above the room floor)", 18, INK, weight="bold"))
    for i, (k, (nm, w, h, n, _, z)) in enumerate(P.items()):
        o.append(t(40 + (i // 4) * 552, y + 14 + (i % 4) * 24, f"{k}  {nm}: {w:g} × {h:g}, cut {n}; bottom at {z:g}", 15, INK))
    return wrap_svg(W, H, "Hole 4 foamboard", o), W, H


if __name__ == "__main__":
    check()
    print(sum(v[3] for v in P.values()), "pieces,", len(SHEETS), "sheets")
    render(*sheet(), os.path.join(ROOT, "holes", "04-subway-car", "foamboard"))
