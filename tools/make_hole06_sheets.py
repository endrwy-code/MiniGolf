#!/usr/bin/env python3
"""Draw hole 6 (Pipes): how Claude reads the team's slide, round 1 (16 Dec), for the team member to correct.

Usage:  python3 tools/make_hole06_sheets.py
Writes: holes/hole-06-reading.svg and .png

Left: the hole as Claude reads slide 9 (an L-shaped lane, a board with three holes, three pipes that cross,
three exits in the second leg, the goal). Sizes are only there to draw the picture; nothing is proposed.
Right: the deck's hole 5 and 6 blocks traced onto The Yard (positions estimated: the deck plan isn't to scale).
Uses the drawing helpers and the room tables in make_yard_sheets.py. PNGs need node and Playwright.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, GRASS, GRASS_D, WOOD, EST, ROOM, DOORS,
                              t, render, wrap_svg)

RAIL = "#a8743f"
PIPE = ["#d9472b", "#e8893a", "#b8322a"]

# ---- Claude's reading of the hole (cm; illustrative only) ----
R6 = {
    "lane_w": 60, "leg1": 330, "leg2": 280, "chamfer": 40,
    "tee": (30, 305),
    "board_y": 120,                    # the face with the three holes, across leg 1
    "holes_x": (13, 30, 47), "hole_d": 9,
    "exits_x": (95, 160, 225),         # where the pipes drop the ball into leg 2 (far, middle, near the cup)
    "cup": (255, 30), "cup_d": 10.8,
}

# ---- the deck plan's hole 5 and 6 blocks, traced (metres, Yard axes; estimates) ----
# x across the main room from the HeartTots wall (negative = inside the HeartTots Room), y from the stage-end wall.
DECK = {
    "bar": (-2.3, 10.64, 3.0, 11.79),
    "left_block": [(-2.63, 9.46), (-4.45, 10.27), (-3.33, 11.79), (-1.88, 11.22)],
    "top_arm": (-2.53, 9.42, -0.09, 10.38),
    "right_block": [(2.94, 10.66), (3.81, 11.79), (3.03, 12.54), (2.13, 11.39)],
    "dot_top": (-0.68, 9.97), "dot_right": (2.73, 11.33),
    "badge6": (3.72, 11.4), "badge5": (-2.39, 12.31),
}


def reading_panel(ox, oy, S):
    """Plan view of the hole as Claude reads it. (ox, oy) = outer top-left corner of the lane."""
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    r = R6
    w, c = r["lane_w"], r["chamfer"]
    b = []
    # grass and rails
    pts = [(0, r["leg1"]), (0, c), (c, 0), (r["leg2"], 0), (r["leg2"], w), (w, w), (w, r["leg1"])]
    d = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts) + " Z"
    b.append(f'<path d="{d}" fill="{GRASS}" stroke="{RAIL}" stroke-width="{3.5*S:.1f}" stroke-linejoin="round"/>')
    # the box in the corner that hides where the pipes cross (photo: a pallet box)
    by = r["board_y"]
    box = [(0, by), (0, c), (c, 0), (w + 8, 0), (w + 8, by)]
    db = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in box) + " Z"
    b.append(f'<path d="{db}" fill="{WOOD}" fill-opacity="0.55" stroke="{RAIL}" stroke-width="2" stroke-dasharray="6 4"/>')
    # the board with three holes
    b.append(f'<rect x="{X(0):.1f}" y="{Y(by - 3):.1f}" width="{w*S:.1f}" height="{6*S:.1f}" fill="#f4f1ea" stroke="{INK2}" stroke-width="1.5"/>')
    for hx in r["holes_x"]:
        b.append(f'<rect x="{X(hx - r["hole_d"]/2):.1f}" y="{Y(by - 3):.1f}" width="{r["hole_d"]*S:.1f}" height="{6*S:.1f}" fill="#222"/>')
    # three pipes: from each hole, crossing inside the box, out over the far rail, in at an exit
    # (hole, exit, height of the run above leg 2, the curve inside the box): the left and right pipes cross
    routes = [
        (0, 2, -14, ((13, 70), (62, 50), (60, -14))),
        (1, 0, -24, ((30, 60), (4, 40), (24, -24))),
        (2, 1, -34, ((47, 70), (-2, 55), (12, -34))),
    ]
    for k, (hi, ei, ry, (c1, c2, e)) in enumerate(routes):
        hx, ex = r["holes_x"][hi], r["exits_x"][ei]
        p = (f"M{X(hx):.1f},{Y(by - 4):.1f} C{X(c1[0]):.1f},{Y(c1[1]):.1f} {X(c2[0]):.1f},{Y(c2[1]):.1f} "
             f"{X(e[0]):.1f},{Y(e[1]):.1f} L{X(ex - 18):.1f},{Y(ry):.1f} "
             f"Q{X(ex):.1f},{Y(ry):.1f} {X(ex):.1f},{Y(3):.1f}")
        b.append(f'<path d="{p}" fill="none" stroke="#fff" stroke-width="{7*S + 3:.1f}" stroke-opacity="0.9" stroke-linecap="round"/>')
        b.append(f'<path d="{p}" fill="none" stroke="{PIPE[k]}" stroke-width="{7*S:.1f}" stroke-linecap="round"/>')
    for i, ex in enumerate(r["exits_x"]):
        b.append(f'<rect x="{X(ex - 6):.1f}" y="{Y(-1):.1f}" width="{12*S:.1f}" height="{4*S:.1f}" fill="#222"/>')
        lab = ["far", "middle", "near the cup"][i]
        b.append(t(X(ex), Y(w) + 18, f"exit: {lab}", 12, INK, "middle"))
    # the cup (goal) and the tee
    cx, cy = r["cup"]
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{r["cup_d"]/2*S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx), Y(cy) - 18, "goal", 13, INK, "middle", "bold"))
    tx, ty = r["tee"]
    b.append(f'<circle cx="{X(tx):.1f}" cy="{Y(ty):.1f}" r="{5*S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx), Y(ty) + 34, "Start here", 14, INK, "middle", "bold"))
    # the ball's path: tee to the middle hole, then out of its pipe (the far exit) to the cup
    b.append(f'<path d="M{X(tx):.1f},{Y(ty - 7):.1f} L{X(30):.1f},{Y(by + 6):.1f}" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" fill="none"/>')
    ex0 = r["exits_x"][0]
    b.append(f'<path d="M{X(ex0):.1f},{Y(6):.1f} Q{X(ex0 + 20):.1f},{Y(52):.1f} {X(cx - 8):.1f},{Y(cy + 2):.1f}" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" fill="none"/>')
    # a miss: off the board and back toward the player
    b.append(f'<path d="M{X(20):.1f},{Y(by + 8):.1f} Q{X(8):.1f},{Y(by + 60):.1f} {X(14):.1f},{Y(by + 110):.1f}" stroke="#ffe066" stroke-width="2.5" stroke-dasharray="6 5" fill="none" marker-end="url(#arr)"/>')
    # numbered callouts
    def badge(x, y, n):
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{INK}"/>'
                + t(x, y + 5, str(n), 13, "#fff", "middle", "bold"))
    b.append(badge(X(tx) + 30, Y(ty), 1))
    b.append(badge(X(w) + 34, Y(by) + 6, 2))
    b.append(badge(X(-18), Y(60), 3))
    b.append(badge(X(r["exits_x"][1]) + 22, Y(w) + 40, 4))
    b.append(badge(X(cx) + 22, Y(cy) + 24, 5))
    b.append(badge(X(-14), Y(by + 70), 6))
    # scale note
    b.append(t(X(0), Y(r["leg1"]) + 64, "Sizes only to draw the picture (lane 60 cm wide, like hole 1). Nothing is proposed.", 12, INK3))
    return b


def placement_panel(ox, oy, S):
    """The deck's blocks traced onto the bottom-left of The Yard. (ox, oy) = where x = -4.5, y = 8 goes."""
    x0, y0, x1 = -4.5, 8.0, 6.5
    D = ROOM["depth"]
    X = lambda m: ox + (m - x0) * S
    Y = lambda m: oy + (m - y0) * S
    b = []
    for i in range(int(x0), int(x1) + 1):
        b.append(f'<line x1="{X(i):.1f}" y1="{Y(y0):.1f}" x2="{X(i):.1f}" y2="{Y(D):.1f}" stroke="#eef0f4"/>')
    for j in range(int(y0), int(D) + 1):
        b.append(f'<line x1="{X(x0):.1f}" y1="{Y(j):.1f}" x2="{X(x1):.1f}" y2="{Y(j):.1f}" stroke="#eef0f4"/>')
    b.append(f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(0 - x0)*S:.1f}" height="{(D - y0)*S:.1f}" fill="#f3f5f8"/>')
    # walls: HeartTots far wall, shared wall, entrance wall (open-ended at the top: the rooms carry on)
    for (a, bb, c, d) in [(x0, y0, x0, D), (0, y0, 0, D), (x0, D, x1, D)]:
        b.append(f'<line x1="{X(a):.1f}" y1="{Y(bb):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="{INK}" stroke-width="3"/>')
    b.append(t(X(-2.25), Y(8.45), "HeartTots Room", 13, INK, "middle", "bold"))
    b.append(t(X(3.5), Y(8.45), "Main room", 13, INK, "middle", "bold"))
    b.append(t(X(1.0), Y(D) + 22, "entrance wall (≈ 14 m from the stage wall: estimated)", 11, EST, "start"))
    # doors from the sketch
    for (x, y, o, kind) in DOORS:
        half = (0.8 if kind == "double" else 0.45)
        if o == "v" and y0 <= y <= D and x == 0.0:
            b.append(f'<line x1="{X(x):.1f}" y1="{Y(y - half):.1f}" x2="{X(x):.1f}" y2="{Y(y + half):.1f}" stroke="{PAPER}" stroke-width="7"/>')
            b.append(f'<line x1="{X(x):.1f}" y1="{Y(y - half):.1f}" x2="{X(x):.1f}" y2="{Y(y + half):.1f}" stroke="{EST}" stroke-width="2.5" stroke-dasharray="3 3"/>')
        if o == "h" and abs(y - D) < 0.01 and x0 <= x <= x1:
            b.append(f'<line x1="{X(x - half):.1f}" y1="{Y(y):.1f}" x2="{X(x + half):.1f}" y2="{Y(y):.1f}" stroke="{PAPER}" stroke-width="7"/>')
            b.append(f'<line x1="{X(x - half):.1f}" y1="{Y(y):.1f}" x2="{X(x + half):.1f}" y2="{Y(y):.1f}" stroke="{EST}" stroke-width="2.5" stroke-dasharray="3 3"/>')
            b.append(t(X(x), Y(y) - 10, "double door", 11, EST, "middle"))
    b.append(t(X(0) + 8, Y(9.38) + 4, "door", 11, EST))
    b.append(t(X(0) + 8, Y(12.35), "door", 11, EST))
    # the deck's blocks
    G = f'fill="{GRASS}" fill-opacity="0.75" stroke="{GRASS_D}" stroke-width="1.5"'
    bx0, by0, bx1, by1 = DECK["bar"]
    b.append(f'<rect x="{X(bx0):.1f}" y="{Y(by0):.1f}" width="{(bx1-bx0)*S:.1f}" height="{(by1-by0)*S:.1f}" {G}/>')
    for key in ("left_block", "right_block"):
        pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in DECK[key])
        b.append(f'<polygon points="{pts}" {G}/>')
    ax0, ay0, ax1, ay1 = DECK["top_arm"]
    b.append(f'<rect x="{X(ax0):.1f}" y="{Y(ay0):.1f}" width="{(ax1-ax0)*S:.1f}" height="{(ay1-ay0)*S:.1f}" {G}/>')
    for key in ("dot_top", "dot_right"):
        x, y = DECK[key]
        b.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{0.2*S:.1f}" fill="#222"/>')
    for key, n in (("badge6", "6"), ("badge5", "5")):
        x, y = DECK[key]
        b.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{0.42*S:.1f}" fill="#fff" stroke="{GRASS_D}" stroke-width="3"/>')
        b.append(t(X(x), Y(y) + 6, n, 16, INK, "middle", "bold"))
    # callouts
    b.append(f'<circle cx="{X(0):.1f}" cy="{Y(11.2):.1f}" r="{0.75*S:.1f}" fill="none" stroke="#d23" stroke-width="2.5"/>')
    b.append(t(X(-0.9), Y(13.35), "A: the lane crosses the wall", 12, "#b2222f", "end", "bold"))
    b.append(t(X(-0.9), Y(13.35) + 15, "where the sketch has a door", 12, "#b2222f", "end"))
    b.append(t(X(4.6), Y(12.75), "B: the end with the '6'", 12, "#b2222f", "start", "bold"))
    b.append(t(X(4.6), Y(12.75) + 15, "is ≈ 1.5–2.5 m from the double", 12, "#b2222f", "start"))
    b.append(t(X(4.6), Y(12.75) + 30, "door to the entrance area", 12, "#b2222f", "start"))
    # scale bar
    b.append(f'<line x1="{X(4.5):.1f}" y1="{Y(8.95):.1f}" x2="{X(6.5):.1f}" y2="{Y(8.95):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(5.5), Y(8.95) - 6, "2 m", 11, INK, "middle"))
    return b


def reading_sheet():
    W, H = 1560, 1030
    b = [t(40, 46, "Hole 6, Pipes: how Claude reads the slide (round 1, 16 Dec). Correct anything that's wrong.", 24, INK, weight="bold"),
         t(40, 72, "From slide 9 (the L-shaped lane, \"3 diff holes\", \"3 diff pipes\", \"goal\"), the hand sketch "
                   "(a box with crossing pipes at the corner of an L) and the photo (red ducting crossing inside a pallet box).", 14, INK2),
         '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#ffe066"/></marker></defs>']
    b.append(t(40, 118, "1. How I picture the play (top view)", 17, INK, weight="bold"))
    b += reading_panel(150, 200, 1.75)
    lx, ly = 700, 150
    rows = [
        ("1", "Start here: tee at the end of the long leg. Grass all the way."),
        ("2", "\"3 diff holes\": a low board right across the lane near the corner, with three"),
        ("", "ball-sized holes at floor level (the photo's white board). You pick one and aim."),
        ("3", "\"3 diff pipes\": each hole is the mouth of its own pipe. The pipes cross over each"),
        ("", "other inside a box at the corner (the red ducting), so you can't tell which goes where."),
        ("4", "The pipes take the ball round the corner and let it out into the short leg at three"),
        ("", "different places: one far from the cup, one in the middle, one close. Part luck."),
        ("5", "\"Goal\": putt out from wherever your ball came out."),
        ("6", "Miss all three holes: the ball bounces off the board and rolls back to you. Go again."),
        ("", ""),
        ("?", "\"PVC pipes cut in half (metal welding)\": I read it as grey PVC pipe that a metal"),
        ("", "workshop saws in half along its length, so the pipes are open channels. Not sure."),
        ("?", "The pipe routes above (over the far rail) are a guess drawn to show the idea."),
    ]
    for i, (n, s) in enumerate(rows):
        y = ly + 24 + i * 22
        if n:
            b.append(f'<circle cx="{lx + 10}" cy="{y - 5}" r="10" fill="{INK if n != "?" else EST}"/>')
            b.append(t(lx + 10, y, n, 12, "#fff", "middle", "bold"))
        b.append(t(lx + 30, y, s, 14, INK2))
    b.append(t(700, 500, "2. Where the deck puts it: the deck's blocks traced onto The Yard", 17, INK, weight="bold"))
    b.append(t(700, 520, "Bottom-left corner of the rooms. Traced from the deck plan, which isn't to scale: positions ± 0.5 m or worse.", 12, INK2))
    b += placement_panel(720, 545, 72)
    return wrap_svg(W, H, "Hole 6 reading, round 1", b), W, H


if __name__ == "__main__":
    svg, w, h = reading_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "hole-06-reading"))
