#!/usr/bin/env python3
"""Hole 2's humps under and on the grass (team member, 25 Dec: "Humps on hole 2"). Sizes and places are Claude's proposal.

Usage:  python3 tools/make_hole02_humps.py
Writes: holes/02-bike-wheels/humps.svg and .png (cm)

Positions along the lane come from the simple version (make_skeleton_model.py, hole2). It fails if a foam piece crosses a
box joint, a wheel slot or the flat round the cup, or doesn't fit its mat.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, WOOD, t, dim, render, wrap_svg  # noqa: E402

L, W, RAIL, DECK = 480, 120, 10, 1.2
JOINTS, TEE, CUP = (120, 240, 360), 35, 433.8
SLOTS = {"W1": (110.2, 116.2, 2.6, 39.6), "W2": (191.4, 197.4, 41.5, 78.5), "W3": (269.5, 275.5, 80.4, 117.4), "W4": (349.5, 355.5, 2.6, 39.6)}
MAT, USE, THICK = 60, 58, 1.2                      # a floor mat, what's left once its teeth are cut off, its thickness
RIDGE = (24, 16, 8)                                # layer widths, bottom to top, all flush with the rail
INSET, WAVE = 6, 6                                 # each layer is this much shorter at each end; the front edge waves in by up to this
RIDGES = {"A": ("left", 134, 234), "B": ("right", 294, 350)}
SKIRT = 4                                          # the long grass runs this far past the foam, to screw it down
POCKET = 12                                        # least room beside a wheel, or a putter can't reach a ball there
HUMP, HUMP_X = (40, 18), (364, 404)                # layer widths, bottom to top; where it lies, wall to wall
HUMP_CUTS = ((31, 58, 31), (40, 40, 40))           # each layer's pieces across the lane: no seam on the middle line, to the cup
FEET = 22                                          # staples each side of the hump's middle, on box 4 only
FLAT_ROUND_CUP = 24                                # from the hump to the cup's edge, at least
# mat -> [(piece, x, y, long, wide)]
MATS = [("Ridge A", [(0, 0, 50, 24), (0, 24, 50, 16), (0, 40, 50, 8)]), ("Ridge A", [(0, 0, 50, 24), (0, 24, 50, 16), (0, 40, 50, 8)]),
        ("Ridge B", [(0, 0, 56, 24), (0, 24, 56, 16), (0, 40, 56, 8)]), ("Hump C", [(0, 0, 58, 40), (0, 40, 40, 18)]),
        ("Hump C", [(0, 0, 31, 40), (0, 40, 40, 18)]), ("Hump C", [(0, 0, 31, 40), (0, 40, 40, 18)])]
GREEN, GREEN_D, LONG, LONG_D, FOAM, FOAM_D, TYRE = "#8fb04a", "#5f7a2a", "#2f7d3b", "#14532d", "#a9c8ee", "#3f6ea8", "#2b2f36"


def check():
    for n, (side, a, b) in RIDGES.items():
        a, b = a - SKIRT, b + SKIRT
        assert not any(a < j < b for j in JOINTS), (n, "crosses a box joint")
        for s, (x0, x1, y0, y1) in SLOTS.items():
            if (y0 < RIDGE[0] + SKIRT) if side == "left" else (y1 > W - RIDGE[0] - SKIRT):
                assert b < x0 - POCKET or a > x1 + POCKET, (n, "leaves a pocket too tight for a putter beside", s)
    m = sum(HUMP_X) / 2
    assert m - FEET - 1 > JOINTS[2] and HUMP_X[1] - HUMP_X[0] == HUMP[0] and CUP - 5.4 - HUMP_X[1] >= FLAT_ROUND_CUP
    seams = [{sum(c[:i]) for i in range(1, len(c))} for c in HUMP_CUTS]
    assert all(sum(c) == W for c in HUMP_CUTS) and not seams[0] & seams[1] and all(abs(q - W / 2) > 10 for x in seams for q in x)
    have = {}
    for n, ps in MATS:
        for i, (x, y, l, w) in enumerate(ps):
            assert x + l <= USE and y + w <= USE, (n, "doesn't fit its mat")
            assert all(x >= u + q or u >= x + l or y >= v + o or v >= y + w for u, v, q, o in ps[:i]), (n, "pieces overlap")
            have.setdefault((n, w), []).append(l)
    for n, (_, a, b) in RIDGES.items():
        assert all(sum(have[f"Ridge {n}", w]) == b - a for w in RIDGE), n
    assert all(sorted(have["Hump C", w]) == sorted(c) for w, c in zip(HUMP, HUMP_CUTS))


def ridge_path(side, a, b, k, X, Y):
    """Layer k of a ridge seen from above: straight along the rail, a soft wave in front."""
    a, b, w = a + INSET * k, b - INSET * k, RIDGE[k]
    pts = [(a, 0)]
    for i in range(61):
        u = i / 60
        end = min(1.0, math.sin(math.pi * min(u, 1 - u) / 0.24) if min(u, 1 - u) < 0.12 else 1.0)
        pts.append((a + (b - a) * u, (w - WAVE * w / RIDGE[0] * (0.5 - 0.5 * math.cos(4 * math.pi * u))) * end))
    pts.append((b, 0))
    return "M" + " L".join(f"{X(x):.1f},{Y(y if side == 'left' else W - y):.1f}" for x, y in pts) + " Z"


def main():
    check()
    b = [t(40, 46, "Hole 2: humps (cm)", 26, INK, weight="bold"),
         t(40, 72, "Two ridges in long grass, on top of the lane. One low hump in front of the cup, under the short grass.", 15, INK2)]
    s, x0, y0 = 2.5, 90, 150
    X, Y = (lambda v: x0 + v * s), (lambda v: y0 + v * s)
    r = lambda ax, ay, bx, by, f, e="": b.append(f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx-ax:.1f}" height="{by-ay:.1f}" fill="{f}" {e}/>')
    r(X(-1.2), Y(-1.2), X(L + 1.2), Y(W + 1.2), WOOD)
    r(X(0), Y(0), X(L), Y(W), GREEN)
    for k, w in enumerate(HUMP):
        m = sum(HUMP_X) / 2
        r(X(m - w / 2), Y(0), X(m + w / 2), Y(W), ("#a3c25d", "#b9d477")[k], f'stroke="{GREEN_D}" stroke-dasharray="4 4"')
    for j in JOINTS:
        b.append(f'<line x1="{X(j)}" y1="{Y(0)}" x2="{X(j)}" y2="{Y(W)}" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 5"/>')
    for n, (side, a, e) in RIDGES.items():
        for k in range(3):
            b.append(f'<path d="{ridge_path(side, a, e, k, X, Y)}" fill="{(LONG, "#3a9148", "#4aa658")[k]}" stroke="{LONG_D}" stroke-width="1.2"/>')
        b.append(t(X((a + e) / 2), Y(6 if side == "left" else W - 4) + 6, n, 18, "#fff", "middle", "bold"))
    # the main first putt, off the right rail: 29 degrees at 2.7 m/s, traced in the simulation (working sheet, 25 Dec)
    hit = TEE + (W / 2 - 2.1) / math.tan(math.radians(29))
    pts = [(TEE, W / 2), (hit, W - 2.1), (301, 58)]
    near = pts[1][1] + (pts[2][1] - pts[1][1]) * (SLOTS["W3"][0] - 2.1 - hit) / (301 - hit)
    assert near + 2.1 < SLOTS["W3"][2], "the drawn putt hits W3"
    b.append('<polyline points="' + " ".join(f"{X(p):.1f},{Y(q):.1f}" for p, q in pts) + '" fill="none" stroke="#fff" stroke-width="2.6" stroke-dasharray="2 7" stroke-linecap="round"/>')
    for n, (ax, bx, ay, by) in SLOTS.items():
        r(X(ax), Y(ay - (2.6 if ay < 10 else 0)), X(bx), Y(by + (2.6 if by > 110 else 0)), TYRE, 'rx="4"')
        b.append(t(X(ax) - 6, Y((ay + by) / 2) + 5, n, 14, INK, "end", "bold"))
    b.append(f'<circle cx="{X(TEE)}" cy="{Y(W/2)}" r="6" fill="#fff" stroke="#333"/><circle cx="{X(CUP)}" cy="{Y(W/2)}" r="{5.4*s}" fill="#1f2a1c" stroke="#fff"/>')
    b += [t(X(TEE), Y(W / 2) + 26, "tee", 14, INK, "middle", "bold"), t(X(CUP), Y(W / 2) + 34, "cup", 14, INK, "middle", "bold"),
          t(X(384), Y(W / 2) + 6, "C", 18, INK, "middle", "bold"), t(X(12), Y(W) - 28, "Keep this rail clear:", 13, INK),
          t(X(12), Y(W) - 11, "the main putt (dotted) uses it", 13, INK)]
    d = lambda p, q, yy, lab: b.append(dim(X(p), yy, X(q), yy, lab, off=13, size=13, side=-1 if yy < y0 else 1))
    top, low = Y(-1.2) - 18, Y(W + 1.2) + 20
    d(0, 134, top, "134"); d(134, 234, top, "A: 100 long"); d(234, 364, top, "130"); d(364, 404, top, "C: 40"); d(404, 480, top, "76")
    d(0, 294, low, "294"); d(294, 350, low, "B: 56 long"); d(350, 480, low, "130")
    b.append(dim(X(-1.2) - 22, Y(0), X(-1.2) - 22, Y(W), "120", off=13, size=13))
    b.append(t(X(120), low + 42, "White dashes: where the four boxes join. No foam crosses a join.", 13, INK3, "middle"))
    # ---- cuts through each
    q, zy = 8.0, 700
    b.append(t(40, 560, "Cut through a ridge (A and B)", 18, INK, weight="bold"))
    b.append(t(650, 560, "Cut through the hump (C)", 18, INK, weight="bold"))

    def grass(p, z, col, back, h, step=3.2, seed=0):
        """Backing along the points, blades standing on it."""
        b.append('<polyline points="' + " ".join(f"{i:.1f},{j:.1f}" for i, j in p) + f'" fill="none" stroke="{back}" stroke-width="3.5"/>')
        n = 0
        for (i0, j0), (i1, j1) in zip(p, p[1:]):
            for m in range(max(1, int(abs(i1 - i0) / step))):
                u = m / max(1, int(abs(i1 - i0) / step)); n += 1
                i, j = i0 + (i1 - i0) * u, j0 + (j1 - j0) * u
                b.append(f'<line x1="{i:.1f}" y1="{j-2:.1f}" x2="{i+((n*7+seed)%5-2):.1f}" y2="{j-2-h*(0.8+0.2*((n*3)%4)/3):.1f}" stroke="{col}" stroke-width="1.8"/>')
    ox = 70
    r(ox - DECK * q, zy, ox + 62 * q, zy + DECK * q, "#d9b382", 'stroke="#8a6236"')
    r(ox - DECK * q, zy - RAIL * q, ox, zy, "#c79a63", 'stroke="#8a6236"')
    grass([(ox, zy - 2), (ox + 62 * q, zy - 2)], 0, GREEN_D, "#4d6b1f", 1.0 * q)
    g = 1.0 * q
    for k, w in enumerate(RIDGE):
        z0 = zy - g - k * THICK * q
        b.append(f'<path d="M{ox},{z0:.1f} L{ox+w*q:.1f},{z0:.1f} L{ox+(w-3)*q:.1f},{z0-THICK*q:.1f} L{ox},{z0-THICK*q:.1f} Z" fill="{FOAM}" stroke="{FOAM_D}"/>')
        b.append(t(ox + 10, z0 - 1.5, f"{w} wide", 9.5, "#1e3a5f"))
    topz = zy - g - 3 * THICK * q - 2
    grass([(ox, topz), (ox + 4.5 * q, topz), (ox + 13 * q, topz + THICK * q), (ox + 21 * q, topz + 2 * THICK * q), (ox + 25 * q, zy - g - 1), (ox + 28 * q, zy - g + 1)], 0, "#1f7a3a", LONG_D, 2.0 * q, 3.0)
    sx = ox + 26.5 * q
    b.append(f'<path d="M{sx-7:.1f},{zy-g-4:.1f} H{sx+7:.1f} M{sx:.1f},{zy-g-4:.1f} V{zy+DECK*q-1:.1f}" fill="none" stroke="#111" stroke-width="3"/>')
    b.append(f'<path d="M{ox+1.5},{topz} V{topz-2.2*q}" stroke="{LONG_D}" stroke-width="3.5"/><path d="M{ox-8},{topz-12} H{ox+4} V{topz-4} H{ox-8}" fill="none" stroke="#111" stroke-width="2"/>')
    b += [t(ox + 30 * q, zy - 96, "long grass (your rolls) over the foam", 14, INK), t(ox + 30 * q, zy - 76, "back edge: turn up 2, staple to the side board", 14, INK),
          t(ox + 30 * q, zy - 56, "foot: 4 × 20 screws and washers, one every 15", 14, INK), 
          t(ox + 31 * q, zy + 30, "short grass runs underneath, side to side", 14, INK), t(ox - 8, zy + 30, f"foam {3*THICK:.1f} high", 14, INK)]
    ox2 = 690
    r(ox2 - 6 * q, zy, ox2 + 56 * q, zy + DECK * q, "#d9b382", 'stroke="#8a6236"')
    m = ox2 + 24 * q
    for k, w in enumerate(HUMP):
        z0 = zy - k * THICK * q
        b.append(f'<path d="M{m-w/2*q:.1f},{z0:.1f} L{m+w/2*q:.1f},{z0:.1f} L{m+(w/2-4)*q:.1f},{z0-THICK*q:.1f} L{m-(w/2-4)*q:.1f},{z0-THICK*q:.1f} Z" fill="{FOAM}" stroke="{FOAM_D}"/>')
        b.append(t(m, z0 - 1.5, f"{w} wide", 9.5, "#1e3a5f", "middle"))
    H = 2 * THICK * q
    grass([(ox2 - 6 * q, zy - 2), (m - 20.5 * q, zy - 2), (m - 13 * q, zy - H * .52 - 3), (m - 5 * q, zy - H - 2), (m + 5 * q, zy - H - 2), (m + 13 * q, zy - H * .52 - 3), (m + 20.5 * q, zy - 2), (ox2 + 56 * q, zy - 2)], 0, GREEN_D, "#4d6b1f", 1.0 * q)
    for sx in (-FEET, FEET):
        b.append(f'<path d="M{m+sx*q-5},{zy+7} V{zy-4} H{m+sx*q+5} V{zy+7}" fill="none" stroke="#111" stroke-width="2.4"/>')
    b += [t(m, zy - 60, "short grass, one piece, over the foam", 14, INK, "middle"), t(m, zy + 30, f"foam {2*THICK:.1f} high. Staple both feet first (10 mm), then smooth away from it", 14, INK, "middle")]
    # ---- the foam
    fy, k = 800, 2.1
    b.append(t(40, fy, f"Foam: {len(MATS)} floor mats 60 × 60 × 1.2 (1 cm is fine too). Buy 8. Cut the teeth off first, and shave each layer's front edge.", 18, INK, weight="bold"))
    for i, (n, ps) in enumerate(MATS):
        mx, my = 60 + i * 218, fy + 42
        r(mx, my, mx + USE * k, my + USE * k, "#f3f4f6", 'stroke="#9ca3af" stroke-dasharray="4 3"')
        for x, y, l, w in ps:
            r(mx + x * k, my + y * k, mx + (x + l) * k, my + (y + w) * k, FOAM, f'stroke="{FOAM_D}"')
            b.append(t(mx + (x + l / 2) * k, my + (y + w / 2) * k + 5, f"{l} × {w}", 13, "#1e3a5f", "middle"))
        b.append(t(mx, my - 8, f"Mat {i+1}: {n}", 14, INK, weight="bold"))
    foot = fy + 42 + USE * k
    b += [t(40, foot + 30, "Ridges: trim the middle layer 6 shorter at each end, the top one 12, and wave the front edge in by up to 6. Long grass: 112 × 36 for A, 68 × 36 for B; trim after.", 14, INK2),
          t(40, foot + 50, "Hump, from side to side: bottom layer 31 + 58 + 31, top layer 40 + 40 + 40, so no seam lies on the middle line to the cup.", 14, INK2),
          t(40, foot + 70, "A proposal, not tested: try it all loose with a ball before fixing anything.", 14, INK2, weight="bold")]
    w, h = 1380, int(foot + 95)
    render(wrap_svg(w, h, "Hole 2: humps", b), w, h, os.path.join(ROOT, "holes/02-bike-wheels/humps"))


if __name__ == "__main__":
    main()
