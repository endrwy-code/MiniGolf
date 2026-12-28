#!/usr/bin/env python3
"""The course floor plan: every hole's footprint placed in The Yard, to scale.

Usage:  python3 tools/make_floorplan.py
Writes: venue/floor-plan.svg and .png

Claude's proposal (17 Dec, holes drawn from the 3D models since 27 Dec), not decided: it follows where the team's deck (slide 1) put each hole, moved so
that every hole has about 1 m to stand round it and every door keeps a clear path. The room comes from
tools/make_yard_sheets.py (main room 15 m and HeartTots 4.5 m measured; depth ≈ 14 m estimated).
The holes come from make_skeleton_model.py, their colours from paint.py.
Change a position below and re-run. PNGs need node and Playwright.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOM, STAGE, DOORS, EXT_ROOM, t, dim, render, wrap_svg, ROOT, INK, INK2, INK3,
                              WATER, WATER_D, EST, PAPER)
import numpy as np                      # noqa: E402
from scipy.spatial import ConvexHull    # noqa: E402
import make_skeleton_model as M         # noqa: E402
import paint                            # noqa: E402
import wood_parts as W8                 # noqa: E402  (hole 8's bumpers, wedges and ramp)

S, PAD = 58, 70                         # px per metre
OX, OY = PAD + 4.5 * S + 40, 120        # origin: top of the wall between the HeartTots Room and the main room
X = lambda m: OX + m * S
Y = lambda m: OY + m * S
D = ROOM["depth"]
HALO = 0.8                               # standing room drawn round each hole (m)

# (number, name, x0, y0, x1, y1) in metres; shapes are drawn per hole below
HOLES = {
    1: (10.0, 3.8),     # lane along x, island at the right
    2: (6.4, 4.0),      # along y, tee at the top
    3: (3.2, 4.0),      # along y, tee at the top
    4: (-3.0, 1.0),     # along y, HeartTots Room
    5: (-2.65, 11.46),  # along y, sign end against the HeartTots end wall
    6: (1.5, 9.1),      # the L: leg 1 down the left, leg 2 across the top
    7: (10.0, 7.3),     # along x
    8: (10.0, 9.45),    # along x since 28 Dec: 3.62 long with its middle box, too long for its old place below the bike wheels
}


def box(x0, y0, w, h, fill, stroke="none", extra=""):
    return (f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{w*S:.1f}" height="{h*S:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1.5" {extra}/>')


def halo(x0, y0, w, h):
    return (f'<rect x="{X(x0-HALO):.1f}" y="{Y(y0-HALO):.1f}" width="{(w+2*HALO)*S:.1f}" height="{(h+2*HALO)*S:.1f}" '
            f'rx="14" fill="#eef4ea" stroke="#c9dcc0" stroke-dasharray="5 4"/>')


def place(n):
    """Where hole n's own metres (x from the tee end, y to the player's left) land on the plan."""
    x, y = HOLES[n]
    if n in (1, 7, 8):                                          # played to the right
        cy = y + (0.80 if n == 1 else 0.412)
        return lambda u, v: (x + u, cy - v)
    if n == 6:                                               # played up the page, then to the right
        return lambda u, v: (x + 0.312 - v, y + 2.524 - 0.012 - u)
    w = {2: 0.612, 3: 0.312, 4: 0.312, 5: 0.412}[n]
    return lambda u, v: (x + w + v, y + 0.012 + u)           # played down the page


def hole(n, pieces):
    """One hole from above, straight from the 3D model: every board in its own colour, then the cups and what stands on it."""
    at, out = place(n), []
    pts = lambda q: " ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in (at(u / 1000, v / 1000) for u, v in q))
    poly = lambda q, fill, line="#0004": out.append(f'<polygon points="{pts(q)}" fill="{fill}" stroke="{line}" stroke-width=".7"/>')
    dot = lambda u, v, r, fill, line=INK: (lambda c: out.append(f'<circle cx="{X(c[0]):.1f}" cy="{Y(c[1]):.1f}" r="{r / 1000 * S:.1f}" fill="{fill}" stroke="{line}" stroke-width=".7"/>'))(at(u / 1000, v / 1000))
    rows = []
    for p in pieces:
        q = np.array([[p.o[k] + u * p.U[k] + v * p.V[k] + d * p.N[k] for k in range(3)] for u, v in p.outline for d in (0, M.T)])
        flat = abs(p.N[2]) > 0.6
        key = "grass" if n in paint.TURF and flat and p.box != "Tunnel box" else paint.on_wood(n, p) or paint.BORDER[n]
        ring = [tuple(q[2 * i][:2]) for i in range(len(p.outline))] if flat else [tuple(c) for c in ConvexHull(q[:, :2]).points[ConvexHull(q[:, :2]).vertices]]
        rows.append((q[:, 2].max(), ring, paint.swatch(key)[2]))
    for _, ring, fill in sorted(rows, key=lambda r: r[0]):
        poly(ring, fill)
    for p in pieces:
        for c in p.cuts:
            u, v = (p.o[k] + c["u"] * p.U[k] + c["v"] * p.V[k] for k in (0, 1))
            if c["shape"] == "round" and abs(p.N[2]) < 0.6:
                continue                                     # hole 6's pipe mouths, in an upright board
            if c["shape"] == "round" and c["d"] > 60:
                dot(u, v, 60, "#17191c")
            elif c["shape"] == "round":
                dot(u, v, 22, "#e9ebee")
            elif "wheel" in c["what"]:
                poly([(u - 25, v - 185), (u + 25, v - 185), (u + 25, v + 185), (u - 25, v + 185)], "#2b2f36")
    col = {k: v[2] for k, v in paint.PAINT.items()}
    if n == 1:
        dot(2850, 0, 80, "#70a896")
    if n == 3:
        poly([(1492, -134), (1948, -134), (1948, 134), (1492, 134)], col["red"])
    if n == 8:
        a, (_, ln, w) = W8.P8L["ramp"], W8.P8["ramp"]
        poly([(a, -w / 2), (a + ln, -w / 2), (a + ln, w / 2), (a, w / 2)], col["blue"])
        for u, side in W8.P8L["wedge"]:
            k = 1 if side == "left" else -1
            poly([(u - 100, k * 400), (u + 100, k * 400), (u, k * 300)], col["yellow"])
        for (u, v), c in zip(W8.P8L["bump"], W8.P8["bump_col"]):
            dot(u, 400 - v, 52, col[c])
    return out


def plan():
    W, H = int(X(ROOM["main_w"] + 3.4) + 30), int(Y(D) + 222)
    b = [t(40, 46, "Floor plan  ·  The Yard (TLR 1)", 24, INK, weight="bold"),
         t(40, 74, "The number is where you start. Black dots are the cups.", 14, INK2)]
    for i in range(-4, int(ROOM["main_w"]) + 1):
        b.append(f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(D)}" stroke="#eef0f4"/>')
    for j in range(0, int(D) + 1):
        b.append(f'<line x1="{X(-ROOM["ht_w"])}" y1="{Y(j)}" x2="{X(ROOM["main_w"])}" y2="{Y(j)}" stroke="#eef0f4"/>')
    b.append(box(-ROOM["ht_w"], 0, ROOM["ht_w"], D, "none", INK, 'stroke-width="2"'))
    b.append(box(0, 0, ROOM["main_w"], D, "none", INK, 'stroke-width="2.5"'))
    for (x0, y0, x1, y1) in STAGE:
        b.append(box(x0, y0, x1 - x0, y1 - y0, "#dcdfe5", EST, 'stroke-dasharray="6 4"'))
    b.append(t(X(6.95), Y(1.6), "Stage", 15, INK, "middle", "bold"))
    mx0 = ROOM["main_w"] - ROOM["mca_w"]
    b.append(box(mx0, D - ROOM["mca_d"], ROOM["mca_w"], ROOM["mca_d"], "#5f6672"))
    b.append(t(X(mx0 + ROOM["mca_w"] / 2), Y(D - 1.5) + 5, "Media Control Area", 15, "#fff", "middle", "bold"))
    ex0, ey0, ex1, ey1 = EXT_ROOM
    b.append(box(ex0, ey0, ex1 - ex0, ey1 - ey0, "#f3f5f8", EST, 'stroke-dasharray="6 4"'))
    b.append(t(X((ex0 + ex1) / 2), Y(ey0) + 24, "External", 13, INK, "middle", "bold"))
    b.append(t(X((ex0 + ex1) / 2), Y(ey0) + 40, "Meeting Room", 13, INK, "middle", "bold"))
    b.append(t(X((ex0 + ex1) / 2), Y(ey0) + 58, "in or out?", 12, EST, "middle"))
    for (x, y, o, kind) in DOORS:
        half = (0.8 if kind == "double" else 0.45) * S
        if o == "v":
            b.append(f'<line x1="{X(x)}" y1="{Y(y)-half}" x2="{X(x)}" y2="{Y(y)+half}" stroke="{PAPER}" stroke-width="7"/>')
        else:
            b.append(f'<line x1="{X(x)-half}" y1="{Y(y)}" x2="{X(x)+half}" y2="{Y(y)}" stroke="{PAPER}" stroke-width="7"/>')
    b.append(t(X(3.2), Y(D) + 26, "entrance", 13, INK2, "middle"))
    b.append(t(X(-2.25), Y(0) - 12, "HeartTots Room", 14, INK, "middle", "bold"))
    b.append(t(X(10.6), Y(D) + 26, "Main room", 14, INK, "middle", "bold"))

    # halos first, so the holes sit on top
    for n, w, h in ((1, 3.65, 1.60), (2, 1.22, 4.82), (3, 0.62, 3.32), (4, 0.62, 3.62), (5, 0.82, 2.54 - HALO), (6, 2.42, 2.52), (7, 3.62, 0.82), (8, 3.62, 0.82)):
        b.append(halo(*HOLES[n], w, h))
    x, y = HOLES[1]
    octo = [(-c, -r) for r, c in ((0.8, 0.38),)] + [(0.38, -0.8), (0.8, -0.38), (0.8, 0.38), (0.38, 0.8), (-0.38, 0.8), (-0.8, 0.38), (-0.8, -0.38)]
    b.append(f'<polygon points="{" ".join(f"{X(x + 2.85 + u):.1f},{Y(y + 0.8 + v):.1f}" for u, v in octo)}" fill="{WATER}" stroke="{WATER_D}"/>')
    model = {**M.collect(), 8: W8.frame8()}
    for n in HOLES:
        b += hole(n, model[n])
    names = {1: (x + 0.95, y + 0.30, "Statue of Liberty", "middle"), 2: (7.01, 9.15, "Bike Wheels", "middle"), 3: (3.51, 7.65, "Loop", "middle"), 4: (-2.69, 4.95, "Subway Car", "middle"),
             5: (-1.68, 12.85, "Arcade Board", "start"), 6: (2.28, 10.75, "Pipes", "start"), 7: (11.81, 8.45, "Bridge", "middle"), 8: (11.81, 10.5, "Pinball", "middle")}
    size = {1: "3.45 × 1.2 m", 2: "4.82 × 1.22 m", 3: "3.32 × 0.62 m", 4: "3.62 × 0.62 m", 5: "2.54 × 0.82 m", 6: "2.52 × 2.42 m", 7: "3.62 × 0.82 m", 8: "3.62 × 0.82 m"}
    for n, (u, v, s, at) in names.items():
        up = n == 1
        b += [t(X(u), Y(v) - (15 if up else 0), s, 13, INK, at, "bold"), t(X(u), Y(v) + (0 if up else 15), size[n], 11.5, INK2, at)]
    for n, (u, v) in {1: (x - 0.38, y + 0.8), 2: (7.01, 3.62), 3: (3.51, 3.62), 4: (-2.69, 0.62), 5: (-2.24, 11.08), 6: (1.81, 12.0), 7: (9.62, 7.71), 8: (9.62, 9.86)}.items():
        b += [f'<circle cx="{X(u):.1f}" cy="{Y(v):.1f}" r="15" fill="{INK}"/>', t(X(u), Y(v) + 5.5, str(n), 15, "#fff", "middle", "bold")]
    # dimensions
    b.append(dim(X(0), Y(0) - 32, X(ROOM["main_w"]), Y(0) - 32, "15 m", -12, INK, size=14))
    b.append(dim(X(-ROOM["ht_w"]), Y(D) + 50, X(0), Y(D) + 50, "4.5 m", 13, INK, size=13))
    b.append(dim(X(-ROOM["ht_w"]) - 30, Y(0), X(-ROOM["ht_w"]) - 30, Y(D), f"≈ {D:.0f} m (estimated)", 14, EST, True, 13, side=-1))
    ly = Y(D) + 100
    notes = ["Claude’s proposal, not decided: it follows the team’s 15 Dec plan, with room to stand round each hole and every door kept clear.",
             "Measured: 15 m and 4.5 m across, and the media area. Estimated: the depth (≈ 14 m), the stage and the doors. Tape the depth before setting up.",
             "1 m grid. Pale green: 80 cm to stand in. Orange dashed: not measured.",
             "27 Dec: the eight holes at today’s sizes and colours, from the 3D models. 28 Dec: hole 8 is longer (3.62 m), so it moved to below the Bridge."]
    for i, s in enumerate(notes):
        b.append(t(40, ly + i * 22, s, 14, INK2))
    return wrap_svg(W, H, "Course floor plan", b), W, H


if __name__ == "__main__":
    svg, w, h = plan()
    render(svg, w, h, os.path.join(ROOT, "venue", "floor-plan"))
