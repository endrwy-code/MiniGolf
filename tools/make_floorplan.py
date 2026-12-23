#!/usr/bin/env python3
"""The course floor plan: every hole's footprint placed in The Yard, to scale.

Usage:  python3 tools/make_floorplan.py
Writes: venue/floor-plan.svg and .png

Claude's proposal (17 Dec, sizes brought up to date 23 Dec), not decided: it follows where the team's deck (slide 1) put each hole, moved so
that every hole has about 1 m to stand round it and every door keeps a clear path. The room comes from
tools/make_yard_sheets.py (main room 15 m and HeartTots 4.5 m measured; depth ≈ 14 m estimated).
Footprints are the outside sizes of the simple version (22 Dec, for-the-carpenter/skeleton/).
Change a position below and re-run. PNGs need node and Playwright.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOM, STAGE, DOORS, EXT_ROOM, t, dim, render, wrap_svg, ROOT, INK, INK2, INK3,
                              GRASS, GRASS_D, WATER, WATER_D, EST, PAPER)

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
    8: (6.2, 10.45),    # along y, tee at the top
    9: (-2.95, 6.80),   # only a proposal (23 Dec): drawn dashed, in the free half of the HeartTots Room
}


def box(x0, y0, w, h, fill, stroke="none", extra=""):
    return (f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{w*S:.1f}" height="{h*S:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1.5" {extra}/>')


def halo(x0, y0, w, h):
    return (f'<rect x="{X(x0-HALO):.1f}" y="{Y(y0-HALO):.1f}" width="{(w+2*HALO)*S:.1f}" height="{(h+2*HALO)*S:.1f}" '
            f'rx="14" fill="#eef4ea" stroke="#c9dcc0" stroke-dasharray="5 4"/>')


def badge(x, y, n, label, below=True):
    out = [f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="15" fill="{INK}"/>',
           t(X(x), Y(y) + 5.5, str(n), 15, "#fff", "middle", "bold")]
    if label:
        out.append(t(X(x), Y(y) + (34 if below else -24), label, 13, INK, "middle", "bold"))
    return out


def plan():
    W, H = int(X(ROOM["main_w"] + 3.4) + 30), int(Y(D) + 222)
    b = [t(40, 46, "Floor plan  ·  The Yard (TLR 1)", 24, INK, weight="bold"),
         t(40, 74, "1 m grid. Green halo = about 80 cm to stand round each hole. Orange dashed = estimated or not measured.", 14, INK2)]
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
    x, y = HOLES[1]; b.append(halo(x, y, 3.65, 1.60))
    x, y = HOLES[2]; b.append(halo(x, y, 1.22, 4.82))
    x, y = HOLES[3]; b.append(halo(x, y, 0.61, 3.32))
    x, y = HOLES[4]; b.append(halo(x, y, 0.62, 3.62))
    x, y = HOLES[5]; b.append(halo(x, y, 0.82, 2.54 - HALO))
    x, y = HOLES[6]; b.append(halo(x, y, 2.42, 2.52))
    x, y = HOLES[7]; b.append(halo(x, y, 3.62, 0.82))
    x, y = HOLES[8]; b.append(halo(x, y, 0.82, 2.42))
    x, y = HOLES[9]; b.append(halo(x, y, 1.22, 2.42))

    # 1 Statue of Liberty: 0.62 lane and ramp, then the 1.2 octagon with its ring of water
    x, y = HOLES[1]
    cx, cy = x + 2.85, y + 0.80
    octo = lambda r, c: " ".join(f"{X(cx+a):.1f},{Y(cy+d):.1f}" for a, d in
                                 [(-c, -r), (c, -r), (r, -c), (r, c), (c, r), (-c, r), (-r, c), (-r, -c)])
    b.append(f'<polygon points="{octo(0.8, 0.38)}" fill="{WATER}" stroke="{WATER_D}"/>')
    b.append(f'<polygon points="{octo(0.6, 0.30)}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    b.append(box(x, y + 0.49, 2.25, 0.62, GRASS, GRASS_D))
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{0.08*S:.1f}" fill="#6fa898" stroke="{INK}"/>')
    b += badge(x + 1.0, y + 0.80, 1, "Statue of Liberty", below=False)
    # 2 Bike wheels
    x, y = HOLES[2]
    b.append(box(x, y, 1.22, 4.82, GRASS, GRASS_D))
    for wy, wx in ((1.14, 1.00), (1.96, 0.61), (2.74, 0.22), (3.54, 1.00)):
        b.append(box(x + wx - 0.17, y + wy - 0.03, 0.35, 0.06, "#2b2f36"))
    b += badge(x + 0.61, y + 0.5, 2, "") + [t(X(x + 0.61), Y(y + 4.82) + 22, "Bike Wheels", 13, INK, "middle", "bold")]
    # 3 Loop
    x, y = HOLES[3]
    b.append(box(x, y, 0.61, 3.32, "#5a5f69", "#3a3f4a"))
    b += badge(x + 0.305, y + 0.5, 3, "") + [t(X(x + 0.305), Y(y + 3.32) + 22, "Loop", 13, INK, "middle", "bold")]
    # 4 Subway car
    x, y = HOLES[4]
    b.append(box(x, y, 0.62, 3.62, "#a3a8b0", "#5f6672"))
    b += badge(x + 0.31, y + 0.5, 4, "") + [t(X(x + 0.31), Y(y + 3.62) + 22, "Subway Car", 13, INK, "middle", "bold")]
    # 5 Arcade board: sign end against the end wall
    x, y = HOLES[5]
    b.append(box(x, y, 0.82, 2.54, "#e3c592", "#c8323c"))
    b.append(box(x, y + 2.42, 0.82, 0.12, "#c8323c"))
    b += badge(x + 0.41, y + 0.45, 5, "") + [t(X(x + 0.41) + 48, Y(y + 1.4), "Arcade", 13, INK, "start", "bold"),
                                              t(X(x + 0.41) + 48, Y(y + 1.4) + 17, "Board", 13, INK, "start", "bold")]
    # 6 Pipes: the L
    x, y = HOLES[6]
    pts = [(0, 0), (2.42, 0), (2.42, 0.62), (0.62, 0.62), (0.62, 2.52), (0, 2.52)]
    b.append(f'<polygon points="{" ".join(f"{X(x+a):.1f},{Y(y+c):.1f}" for a, c in pts)}" fill="{GRASS}" stroke="{GRASS_D}" stroke-width="1.5"/>')
    b.append(box(x, y + 0.62, 0.62, 0.70, "#efe2cc", "#a88b5c"))
    b += badge(x + 0.31, y + 2.0, 6, "") + [t(X(x + 0.62) + 14, Y(y + 1.5), "Pipes", 13, INK, "start", "bold")]
    # 7 Bridge: one width; the floor shows on both sides of the bridge
    x, y = HOLES[7]
    b.append(box(x, y, 3.62, 0.82, "#cfd3d8", "#4a5263"))
    b.append(box(x, y, 0.71, 0.82, GRASS, GRASS_D))
    b.append(box(x + 2.51, y, 1.11, 0.82, GRASS, GRASS_D))
    b.append(box(x + 0.71, y + 0.31, 1.80, 0.20, GRASS, GRASS_D))
    b += badge(x + 0.35, y + 0.41, 7, "") + [t(X(x + 1.81), Y(y + 0.82) + 22, "Bridge", 13, INK, "middle", "bold")]
    # 8 Midnight Pinball
    x, y = HOLES[8]
    b.append(box(x, y, 0.82, 2.42, GRASS, "#1f3a6e", 'stroke-width="2.5"'))
    for by, bx in ((.45, .56), (.54, .21), (.73, .66), (.80, .29), (1.62, .53), (1.69, .16), (1.88, .61), (1.97, .26)):
        b.append(f'<circle cx="{X(x+bx):.1f}" cy="{Y(y+by):.1f}" r="{0.055*S:.1f}" fill="#e8463c"/>')
    b += badge(x + 0.41, y + 1.21, 8, "") + [t(X(x + 0.82) + 6, Y(y + 1.2), "Midnight", 13, INK, "start", "bold"),
                                              t(X(x + 0.82) + 6, Y(y + 1.2) + 17, "Pinball", 13, INK, "start", "bold")]
    # 9 Corner Pocket, if the team wants it
    x, y = HOLES[9]
    b.append(box(x, y, 1.22, 2.42, "#dff0e6", EST, 'stroke-dasharray="6 4"'))
    for a in (0.08, 1.14):
        for c in (0.08, 1.21, 2.34):
            b.append(f'<circle cx="{X(x+a):.1f}" cy="{Y(y+c):.1f}" r="{0.055*S:.1f}" fill="#222"/>')
    b += badge(x + 0.61, y + 0.75, 9, "") + [t(X(x + 0.61), Y(y + 1.45), "Corner", 13, INK, "middle", "bold"),
                                             t(X(x + 0.61), Y(y + 1.45) + 16, "Pocket?", 13, INK, "middle", "bold")]
    # dimensions
    b.append(dim(X(0), Y(0) - 32, X(ROOM["main_w"]), Y(0) - 32, "15 m", -12, INK, size=14))
    b.append(dim(X(-ROOM["ht_w"]), Y(D) + 50, X(0), Y(D) + 50, "4.5 m", 13, INK, size=13))
    b.append(dim(X(-ROOM["ht_w"]) - 30, Y(0), X(-ROOM["ht_w"]) - 30, Y(D), f"≈ {D:.0f} m (estimated)", 14, EST, True, 13, side=-1))
    ly = Y(D) + 100
    notes = ["Claude’s proposal, not decided: it follows the team’s 15 Dec plan, with about 1 m round each hole and every door kept clear.",
             "Measured: 15 m and 4.5 m across. Estimated: the rooms’ depth (≈ 14 m) and the stage. Tape the depth before setting up.",
             "The holes are drawn at the simple version’s sizes (22 Dec). The team’s own plan had hole 8 in the External Meeting Room; here it’s in the main room.",
             "Hole 9, dashed, is only a proposal (23 Dec): the pool table. It could also take hole 6’s place."]
    for i, s in enumerate(notes):
        b.append(t(40, ly + i * 22, s, 14, INK2))
    return wrap_svg(W, H, "Course floor plan", b), W, H


if __name__ == "__main__":
    svg, w, h = plan()
    render(svg, w, h, os.path.join(ROOT, "venue", "floor-plan"))
