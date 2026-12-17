#!/usr/bin/env python3
"""Draw hole 6 (Pipes): how Claude reads the team's slide, round 1 (16 Dec), for the team member to correct.

Usage:  python3 tools/make_hole06_sheets.py
Writes: holes/06-pipes/reading.svg and .png (round 1: Claude's reading of the slide)
        holes/06-pipes/twist-box.svg and .png (round 2: a straight twist box; its crossings clash, see the round 3 note)
        holes/06-pipes/L-box.svg and .png (round 3: the L kept, the box after the corner, lucky and unlucky pipes)
        holes/06-pipes/round4.svg and .png (round 4: the box before the corner, three crossing routes, a wall)

Every pipe layout is checked by clearance(): where two pipes' footprints overlap, the upper one's underside
must be at least 0.5 cm above the lower one's top (an open channel's top edge, or a closed pipe's crown).

Left: the hole as Claude reads slide 9 (an L-shaped lane, a board with three holes, three pipes that cross,
three exits in the second leg, the goal). Sizes are only there to draw the picture; nothing is proposed.
Right: the deck's hole 5 and 6 blocks traced onto The Yard (positions estimated: the deck plan isn't to scale).
Uses the drawing helpers and the room tables in make_yard_sheets.py. PNGs need node and Playwright.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, GRASS, GRASS_D, WOOD, EST, ROOM, DOORS,
                              t, dim, render, wrap_svg)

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

# ---- round 2: the twist box (cm). s along the lane from the tee end, u across from the left rail ----
# Every route falls all the way. The closed pipe (right in, left out) rides over the two open channels;
# where it crosses one, its bottom is at least 6 cm above the channel's bottom (rim 5.2 + 0.3 wall + 0.5 gap).
TB = {
    "lane_w": 60, "length": 420, "tee_s": 30,
    "ramp_s0": 100, "ramp_s1": 200, "crest": 14,          # 14 cm over 100 cm, about 8 degrees
    "box_s0": 200, "box_len": 70, "box_h": 27,
    "mouths_u": (12, 30, 48), "pipe_od": 11.0, "pipe_id": 10.4, "wall": 0.3,
    "cup_s": 340, "cup_u": 48, "cup_d": 10.8,       # on the lucky pipe's line: it leaves the box heading 14° right
    "floor_hi": 7,                                    # the box floor falls from 7 cm to green level: a ball that jumps a channel rolls out
    # (name, mouth u, exit u, kind, profile of the inside bottom as (s inside the box, height))
    "routes": [
        ("left in, middle out", 12, 30, "open", [(0, 14), (47, 2.5), (70, 0)]),
        ("middle in, right out", 30, 48, "open", [(0, 14), (23, 5.0), (70, 0)]),
        ("right in, left out", 48, 12, "closed", [(0, 14), (47, 14 - 47 * math.tan(math.radians(6))), (70, 0)]),
    ],
}

# ---- round 3: the L kept; the box sits just after the corner, at the start of leg 2 (cm) ----
# Plan: x right, y down, origin at the L's outer corner. Leg 1 runs down (x 0..60), leg 2 runs right (y 0..60).
# Leg 1, the corner and the first 30 cm of leg 2 are a raised deck 14 cm high (the team's "floorboards"):
# its height replaces round 2's ramp. In the box, s runs along leg 2 from the mouths; u = y (0 = outer rail).
_f3 = math.hypot(62, 33) / 62
LB = {
    "w": 60, "leg1": 260, "leg2": 330, "chamfer": 30, "deck_h": 14,
    "box_x0": 90, "box_len": 70, "box_h": 27, "floor_hi": 7,
    "tee": (30, 235), "cup": (230, 32),
    "tray": (149, -31.2, 30, 30),           # x, y, w, h (inside): against the box, downstream of the Wrong Way exit (review 16 Dec)
    # (name, outcome, kind, mouth u, (exit s, exit u), inside-bottom profile [(s, h)])
    # The open channels end at 1.1: resting on the green's 8 mm grass, so the ball steps down onto it (review, 16 Dec).
    "routes": [
        ("Local", "middle", "open", 12, (70, 12), [(0, 14), (13.2, 6.4), (70, 1.1)]),
        ("Wrong way", "unlucky", "closed", 30, (62, -3), [(0, 14), (62, 14 - 62 * _f3 * math.tan(math.radians(5)))]),
        ("Express", "lucky", "open", 48, (70, 40), [(0, 14), (20, 9), (70, 1.1)]),
    ],
}


# ---- round 4 (17 Dec): the box BEFORE the corner, as in the team's first sketch (cm) ----
# Plan: x right, y down, origin at the L's outer corner. Leg 1 runs down (x 0..60), leg 2 runs right (y 0..60).
# The tee deck (14 above the green) is leg 1 below the box. The box sits in leg 1 with its mouths facing the tee
# and its far wall at the corner; the corner and leg 2 are the green. In the box, s runs from the mouths toward
# the corner and u = x (0 = the left rail, as the player sees it).
# Mapping (team member, 17 Dec): right mouth -> exit 1, far left, behind the wall (worst);
# left mouth -> exit 2, past the wall, kicked back left (middle); middle mouth -> exit 3, toward the cup (best).
# The right mouth's ball can't cross over the other two in a 60 box with gentle slopes (17 Dec search), so it
# drops 7.5 cm through a hole onto a low channel that runs under the two others.
_fL4 = math.hypot(70, 20) / 70
_fM4 = math.hypot(70, 22) / 70
R4 = {
    "w": 60, "leg1": 250, "leg2": 250, "chamfer": 30, "deck_h": 14,
    "box_y0": 60, "box_len": 70, "box_h": 27,
    "tee": (30, 220), "cup": (190, 30),
    "wall": (20, 60, 20, 24),             # the obstacle, between exits 1 and 2: from the box face up leg 1, 36 long (17 Dec fix: the way out past its end is 10 square to the bevel, not 7)
    "bank": [(58, 22), (80, 0), (58, 0)], # a 45-degree block that turns exit 3 down leg 2 (review 17 Dec)
    "stop_s": 6,                          # a foam-faced stop board 6 inside the right mouth, over the drop (review 17 Dec)
    "kicker": (34, 36, 46, 48),           # a 45-degree board that turns exit 2's ball to the left
    # (exit, outcome, kind, mouth u, (exit s, exit u), inside-bottom profile [(s, h)])
    "routes": [
        ("2", "middle", "open", 12, (70, 32), [(0, 14), (54, 14 - 54 * _fL4 * math.tan(math.radians(5))), (70, 1.1)]),
        ("3", "lucky", "open", 30, (70, 52), [(0, 14), (28, 14 - 28 * _fM4 * math.tan(math.radians(5))), (70, 1.1)]),
        ("1", "unlucky", "open", 48, (70, 8), [(0, 14), (5, 6.5), (70, 1.1)]),
    ],
}


def clearance(routes, L=70, n=700):
    """Smallest vertical gap between each pair of pipes wherever their footprints overlap (cm), and each pipe's slopes."""
    OD, WALL, RIM = 11.0, 0.3, 5.2

    def at(r, s_):
        kind, u0, (se, ue), prof = r[-4], r[-3], r[-2], r[-1]
        if s_ > se:
            return None
        h = height_at(prof, s_)
        return u0 + (ue - u0) * s_ / se, h - WALL, h + (RIM if kind == "open" else 10.4 + WALL)
    pairs = []
    for i in range(len(routes)):
        for j in range(i + 1, len(routes)):
            best = (None, None)
            for k in range(n + 1):
                s_ = L * k / n
                a, b = at(routes[i], s_), at(routes[j], s_)
                if not a or not b or abs(a[0] - b[0]) >= OD:
                    continue
                gap = max(a[1] - b[2], b[1] - a[2])
                if best[0] is None or gap < best[0]:
                    best = (gap, s_)
            pairs.append((i, j) + best)
    slopes = []
    for r in routes:
        u0, (se, ue), prof = r[-3], r[-2], r[-1]
        f = math.hypot(se, ue - u0) / se
        slopes.append(([math.degrees(math.atan((ha - hb) / ((b - a) * f))) for (a, ha), (b, hb) in zip(prof, prof[1:])], se * f))
    return pairs, slopes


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


def height_at(prof, x):
    for (a, ha), (b, hb) in zip(prof, prof[1:]):
        if a <= x <= b:
            return ha + (hb - ha) * (x - a) / (b - a)
    return prof[-1][1]


def twist_sheet():
    W, H = 1600, 1170
    T = TB
    b = [t(40, 46, "Hole 6, round 2: the twist box. Short pipes that can't hold a ball (a concept for you to change)", 24, INK, weight="bold"),
         t(40, 72, "Straight lane, a ramp up to three mouths, a box where the pipes swap places under a lift-off lid, "
                   "and a green with the cup. All sizes in cm. Claude's proposal, not decided.", 14, INK2),
         t(40, 96, "Superseded by round 3 (holes/06-pipes/L-box.png). Correction: these crossings were checked only along the pipes' centre lines; "
                   "across their full width they clash by up to 2.9 cm.", 14, "#b2222f", weight="bold")]
    # ---------- top view ----------
    S, ox, oy = 2.6, 60, 175
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    w, L = T["lane_w"], T["length"]
    b.append(t(40, 118, "1. From above, lid off", 17, INK, weight="bold"))
    b.append(f'<rect x="{X(0):.1f}" y="{Y(0):.1f}" width="{L*S:.1f}" height="{w*S:.1f}" fill="{GRASS}" stroke="{RAIL}" stroke-width="{3.5*S:.1f}"/>')
    r0, r1 = T["ramp_s0"], T["ramp_s1"]
    b.append(f'<rect x="{X(r0):.1f}" y="{Y(0):.1f}" width="{(r1-r0)*S:.1f}" height="{w*S:.1f}" fill="{WOOD}" fill-opacity="0.8"/>')
    for k in range(1, 10):
        b.append(f'<line x1="{X(r0 + k*10):.1f}" y1="{Y(0):.1f}" x2="{X(r0 + k*10):.1f}" y2="{Y(w):.1f}" stroke="{RAIL}" stroke-opacity="0.35"/>')
    b.append(t(X((r0 + r1) / 2), Y(w / 2) + 5, f"ramp up {T['crest']} cm", 13, INK, "middle", "bold"))
    b0, bl = T["box_s0"], T["box_len"]
    b.append(f'<rect x="{X(b0):.1f}" y="{Y(-3):.1f}" width="{bl*S:.1f}" height="{(w+6)*S:.1f}" fill="#efe3cd" stroke="{RAIL}" stroke-width="2.5"/>')
    b.append(f'<rect x="{X(b0 - 1.2):.1f}" y="{Y(-3):.1f}" width="{2.4*S:.1f}" height="{(w+6)*S:.1f}" fill="#f4f1ea" stroke="{INK2}" stroke-width="1.2"/>')
    cols = {"open": ("#e8893a", 0.95), "closed": ("#c0392b", 0.95)}
    order = sorted(T["routes"], key=lambda r: r[3] == "closed")      # the closed pipe drawn on top
    b.append(f'<defs><clipPath id="boxclip"><rect x="{X(b0):.1f}" y="{Y(-3):.1f}" width="{bl*S:.1f}" height="{(w+6)*S:.1f}"/></clipPath></defs><g clip-path="url(#boxclip)">')
    for (name, mu, eu, kind, prof) in order:
        col, op = cols[kind]
        wdt = T["pipe_od"] if kind == "closed" else T["pipe_od"]
        b.append(f'<line x1="{X(b0):.1f}" y1="{Y(mu):.1f}" x2="{X(b0 + bl):.1f}" y2="{Y(eu):.1f}" stroke="#fff" stroke-width="{wdt*S + 4:.1f}"/>')
        b.append(f'<line x1="{X(b0):.1f}" y1="{Y(mu):.1f}" x2="{X(b0 + bl):.1f}" y2="{Y(eu):.1f}" stroke="{col}" stroke-width="{wdt*S:.1f}" stroke-opacity="{op}"/>')
        if kind == "open":
            b.append(f'<line x1="{X(b0):.1f}" y1="{Y(mu):.1f}" x2="{X(b0 + bl):.1f}" y2="{Y(eu):.1f}" stroke="#7a3d12" stroke-width="2" stroke-dasharray="5 5"/>')
    b.append('</g>')
    for mu in T["mouths_u"]:
        b.append(f'<rect x="{X(b0 - 1.2):.1f}" y="{Y(mu - 5.2):.1f}" width="{2.4*S:.1f}" height="{10.4*S:.1f}" fill="#222"/>')
    # green and cup
    cs, cu = T["cup_s"], T["cup_u"]
    ang = math.atan2(cu - 30, cs - b0 - bl)
    b.append(f'<line x1="{X(b0 + bl):.1f}" y1="{Y(30):.1f}" x2="{X(cs - 6*math.cos(ang)):.1f}" y2="{Y(cu - 6*math.sin(ang)):.1f}" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    b.append(f'<circle cx="{X(cs):.1f}" cy="{Y(cu):.1f}" r="{T["cup_d"]/2*S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cs), Y(w) + 22, "cup", 13, INK, "middle", "bold"))
    ts = T["tee_s"]
    b.append(f'<circle cx="{X(ts):.1f}" cy="{Y(30):.1f}" r="{5*S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(ts), Y(w) + 22, "tee", 13, INK, "middle", "bold"))
    b.append(f'<line x1="{X(ts + 7):.1f}" y1="{Y(30):.1f}" x2="{X(b0 - 4):.1f}" y2="{Y(12):.1f}" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    # labels round the box
    b.append(t(X(b0 + bl/2), Y(-3) - 30, "the box: 70 long, 27 tall, lift-off lid", 13, INK, "middle", "bold"))
    b.append(t(X(b0 + bl/2), Y(-3) - 12, "(players never see inside)", 12, INK2, "middle"))
    b.append(t(X(b0 - 4), Y(w + 3) + 22, "3 mouths, 10.4 wide", 12, INK2, "end"))
    lx = X(L) + 22
    leg = [("#e8893a", "open channel: 110 mm uPVC pipe cut in half lengthways"),
           ("#c0392b", "closed pipe: 110 mm uPVC, rides over the two channels")]
    for i, (c, s_) in enumerate(leg):
        b.append(f'<rect x="{lx}" y="{Y(2) + i*24 - 11}" width="26" height="12" fill="{c}"/>')
        b.append(t(lx + 34, Y(2) + i*24, s_, 12, INK2))
    rows = ["Where each mouth leads:",
            "•  left in → middle out: its line runs on to",
            "   the cup (the lucky one)",
            "•  middle in → right out",
            "•  right in → left out, over the other two",
            "Every pipe is under 80 long and falls",
            "all the way to the green."]
    for i, r in enumerate(rows):
        b.append(t(lx, Y(2) + 60 + i*20, r, 13, INK if i in (0, 5, 6) else INK2, weight="bold" if i == 0 else "normal"))
    b.append(dim(X(0), Y(w) + 52, X(L), Y(w) + 52, "420 (tee to back rail; lane 60 wide)", 14, INK2, size=12))
    for (a, c_, lab) in ((0, r0, "100"), (r0, r1, "100"), (b0, b0 + bl, "70"), (b0 + bl, L, "150")):
        b.append(dim(X(a), Y(w) + 82, X(c_), Y(w) + 82, lab, 13, INK3, size=11))
    # ---------- side view ----------
    S2, sx0, base = 5.0, 100, 640
    X2 = lambda s_: 60 + (s_ - sx0) * S2
    Y2 = lambda h: base - h * S2
    b.append(t(40, 470, "2. From the side (true scale): every route falls all the way, so no ball can stop inside", 17, INK, weight="bold"))
    b.append(f'<line x1="{X2(sx0) - 20:.1f}" y1="{Y2(0):.1f}" x2="{X2(310):.1f}" y2="{Y2(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<polygon points="{X2(r0):.1f},{Y2(0):.1f} {X2(r1):.1f},{Y2(0):.1f} {X2(r1):.1f},{Y2(T["crest"]):.1f}" fill="{WOOD}" stroke="{RAIL}" stroke-width="1.5"/>')
    b.append(f'<rect x="{X2(b0):.1f}" y="{Y2(T["box_h"]):.1f}" width="{bl*S2:.1f}" height="{T["box_h"]*S2:.1f}" fill="#f6efe2" stroke="{RAIL}" stroke-width="2"/>')
    b.append(f'<line x1="{X2(b0) - 6:.1f}" y1="{Y2(T["box_h"]) - 8:.1f}" x2="{X2(b0 + bl) + 6:.1f}" y2="{Y2(T["box_h"]) - 8:.1f}" stroke="{INK2}" stroke-width="3" stroke-dasharray="10 6"/>')
    b.append(t(X2(b0 + bl/2), Y2(T["box_h"]) - 16, "lift-off lid", 12, INK2, "middle"))
    b.append(f'<rect x="{X2(b0 + bl):.1f}" y="{Y2(0) - 3:.1f}" width="{(310 - b0 - bl)*S2:.1f}" height="3" fill="{GRASS}"/>')
    b.append(f'<line x1="{X2(b0):.1f}" y1="{Y2(T["floor_hi"]):.1f}" x2="{X2(b0 + bl):.1f}" y2="{Y2(0):.1f}" stroke="{RAIL}" stroke-width="2.5" stroke-dasharray="8 4"/>')
    b.append(f'<line x1="{X2(b0 + bl):.1f}" y1="{Y2(0) - 1:.1f}" x2="{X2(b0 + bl):.1f}" y2="{Y2(6):.1f}" stroke="#f6efe2" stroke-width="5"/>')
    b.append(t(X2(b0 + 4), Y2(T["floor_hi"]) + 14, "box floor", 11, RAIL))
    pc = {"left in, middle out": "#e8893a", "middle in, right out": "#b5651d", "right in, left out": "#c0392b"}
    for (name, mu, eu, kind, prof) in T["routes"]:
        pts = " ".join(f"{X2(b0 + a):.1f},{Y2(h):.1f}" for a, h in prof)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{pc[name]}" stroke-width="3.5"/>')
        if kind == "closed":
            top = " ".join(f"{X2(b0 + a):.1f},{Y2(h + T['pipe_id']):.1f}" for a, h in prof)
            b.append(f'<polyline points="{top}" fill="none" stroke="{pc[name]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    # crossing checks
    hi = T["routes"][2][4]
    for (sc, low) in ((23, T["routes"][1][4]), (47, T["routes"][0][4])):
        hh, hl = height_at(hi, sc), height_at(low, sc)
        xs = X2(b0 + sc)
        b.append(f'<line x1="{xs:.1f}" y1="{Y2(hl):.1f}" x2="{xs:.1f}" y2="{Y2(hh):.1f}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(f'<circle cx="{xs:.1f}" cy="{Y2(hl):.1f}" r="3" fill="{INK}"/><circle cx="{xs:.1f}" cy="{Y2(hh):.1f}" r="3" fill="{INK}"/>')
        b.append(t(xs + 6, Y2((hh + hl) / 2) + 4, f"{hh - hl:.1f}", 12, INK, weight="bold"))
    b.append(t(X2(b0 + 35), Y2(0) + 22, "black ticks: where the closed pipe crosses a channel; its bottom is 6.6 cm above the channel's (6 is the least that clears it)", 12, INK, "middle"))
    b.append(t(X2(r0 + 50), Y2(0) + 22, "ramp ≈ 8°", 12, INK2, "middle"))
    b.append(t(X2(r1) - 4, Y2(T["crest"]) - 8, f"mouths' sills at {T['crest']}", 12, INK, "end", "bold"))
    b.append(t(X2(b0 + bl) + 8, Y2(0) - 26, "all three come out at green level;", 12, INK2))
    b.append(t(X2(b0 + bl) + 8, Y2(0) - 10, "the far wall is open at the bottom", 12, INK2))
    # route list beside the side view
    rx = X2(310) + 30
    b.append(t(rx, Y2(27), "The lines are the inside bottom of each pipe:", 13, INK, weight="bold"))
    slopes = {"left in, middle out": "13° for 47, then 6°", "middle in, right out": "21° for 23, then 6°",
              "right in, left out": "5° for 47, then 19° (closed)"}
    for i, (name, mu, eu, kind, prof) in enumerate(T["routes"]):
        y = Y2(27) + 26 + i * 24
        b.append(f'<line x1="{rx}" y1="{y - 5}" x2="{rx + 26}" y2="{y - 5}" stroke="{pc[name]}" stroke-width="3.5"/>')
        b.append(t(rx + 34, y, f"{name}: {slopes[name]}", 13, INK2))
    notes = ["Smooth PVC and never under 5°: a ball can't stop.",
             "Steep first (the lead-in), so a slow ball is taken in.",
             "The box floor falls toward the green too, and the far",
             "wall stops 6 cm short of it: a ball that jumps a",
             "channel still rolls out. The open channels lie on",
             "that floor for their lower half."]
    for i, n in enumerate(notes):
        b.append(t(rx, Y2(27) + 112 + i * 20, n, 12, INK2))
    # ---------- how much twist ----------
    ty = 760
    b.append(t(40, ty, "3. How much twist? Each crossing needs height, and the ramp has to climb it", 17, INK, weight="bold"))
    head = ["Twist", "Inside the box", "Mouths' sills", "Ball speed needed at the ramp foot"]
    cx = [40, 420, 860, 1060]
    data = [
        ("None: the routes are hidden but don't cross", "three open channels side by side", "≈ 9 cm", "≈ 1.1 m/s (hole 1's ramp, copied)"),
        ("Two swap places", "a closed pipe over one channel; one straight", "≈ 13 cm", "≈ 1.35 m/s"),
        ("All three change (drawn above)", "a closed pipe over two channels", "≈ 14 cm", "≈ 1.4 m/s"),
        ("Keep the L: pipes turn the corner in the box", "closed pipes with bends, stacked", "≈ 20 cm or more (rough)", "≈ 1.7 m/s: hard for kids"),
    ]
    b.append(f'<rect x="30" y="{ty + 14}" width="1540" height="30" fill="#eef0f4"/>')
    for j, h_ in enumerate(head):
        b.append(t(cx[j], ty + 34, h_, 13, INK, weight="bold"))
    for i, row in enumerate(data):
        y = ty + 66 + i * 30
        if i == 2:
            b.append(f'<rect x="30" y="{y - 20}" width="1540" height="30" fill="#fff4d6"/>')
        for j, c_ in enumerate(row):
            b.append(t(cx[j], y, c_, 13, INK if j == 0 else INK2, weight="bold" if j == 0 else "normal"))
    b.append(t(40, ty + 200, "Speeds are the least a rolling ball needs to climb that height, before drag (v ≥ √(10gh/7)); "
                              "turf on the ramp adds to it. Sills from the 6 cm crossing gap plus 5° or more of fall.", 12, INK3))
    # ---------- why the long pipes would hold a ball ----------
    wy = ty + 250
    b.append(t(40, wy, "4. Why long, ribbed, crossing pipes would hold a ball (your worry, checked)", 17, INK, weight="bold"))
    why = ["A crossing makes one pipe go up and over: a soft ball stops at the bottom of the climb, inside.",
           "Flexible duct sags between supports: a ball settles in the low point.",
           "Ribbed duct holds a stopped ball: with ribs 6–8 mm apart it won't roll on until the pipe tilts more than about 8–11° (Claude's geometry, not tested).",
           "Out of reach of an arm or a putter, nobody can get it out."]
    for i, r in enumerate(why):
        b.append(t(50, wy + 26 + i * 21, "•  " + r, 13, INK2))
    return wrap_svg(W, H, "Hole 6 twist box, round 2", b), W, H


def l_sheet():
    W, H = 1600, 1090
    T = LB
    w, c = T["w"], T["chamfer"]
    b = [t(40, 46, "Hole 6, round 3: the L, with a lucky pipe and an unlucky one (a concept for you to change)", 24, INK, weight="bold"),
         t(40, 72, "Leg 1 and the corner are a raised deck, 14 cm high. The box sits just after the corner, so its pipes point at the cup. "
                   "All sizes in cm. Claude's proposal, not decided.", 14, INK2)]
    cols = {"lucky": "#2f9e44", "middle": "#e8a33a", "unlucky": "#c0392b"}
    # ---------- top view ----------
    S, ox, oy = 2.0, 110, 300
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    b.append(t(40, 118, "1. From above, lid off", 17, INK, weight="bold"))
    L1, L2 = T["leg1"], T["leg2"]
    lane = [(0, L1), (0, c), (c, 0), (L2, 0), (L2, w), (w, w), (w, L1)]
    d = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in lane) + " Z"
    b.append(f'<path d="{d}" fill="{GRASS}" stroke="{RAIL}" stroke-width="{3.5*S:.1f}" stroke-linejoin="round"/>')
    x0 = T["box_x0"]
    deck = [(0, L1), (0, c), (c, 0), (x0, 0), (x0, w), (w, w), (w, L1)]
    dd = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in deck) + " Z"
    b.append(f'<path d="{dd}" fill="#9fd08a" fill-opacity="0.55" stroke="none"/>')
    b.append(t(X(w) + 14, Y(150), "← raised deck,", 13, INK, weight="bold"))
    b.append(t(X(w) + 14, Y(150) + 16, f"   {T['deck_h']} cm high (leg 1, the corner", 12, INK))
    b.append(t(X(w) + 14, Y(150) + 32, "   and the first 30 cm of leg 2)", 12, INK))
    # box and routes
    bl = T["box_len"]
    b.append(f'<rect x="{X(x0):.1f}" y="{Y(-3):.1f}" width="{bl*S:.1f}" height="{(w+6)*S:.1f}" fill="#efe3cd" stroke="{RAIL}" stroke-width="2.5"/>')
    b.append(f'<defs><clipPath id="lclip"><rect x="{X(x0):.1f}" y="{Y(-3):.1f}" width="{bl*S:.1f}" height="{(w+6)*S:.1f}"/></clipPath></defs><g clip-path="url(#lclip)">')
    for (name, out, kind, mu, (se, ue), prof) in sorted(T["routes"], key=lambda r: r[2] == "closed"):
        b.append(f'<line x1="{X(x0):.1f}" y1="{Y(mu):.1f}" x2="{X(x0 + se):.1f}" y2="{Y(ue):.1f}" stroke="#fff" stroke-width="{11*S + 4:.1f}"/>')
        b.append(f'<line x1="{X(x0):.1f}" y1="{Y(mu):.1f}" x2="{X(x0 + se):.1f}" y2="{Y(ue):.1f}" stroke="{cols[out]}" stroke-width="{11*S:.1f}"/>')
        if kind == "open":
            b.append(f'<line x1="{X(x0):.1f}" y1="{Y(mu):.1f}" x2="{X(x0 + se):.1f}" y2="{Y(ue):.1f}" stroke="#333" stroke-width="1.5" stroke-dasharray="5 5"/>')
    b.append('</g>')
    for (name, out, kind, mu, (se, ue), prof) in T["routes"]:
        b.append(f'<rect x="{X(x0) - 3:.1f}" y="{Y(mu - 5.2):.1f}" width="6" height="{10.4*S:.1f}" fill="#222"/>')
    # tray
    tx, ty_, tw, th = T["tray"]
    b.append(f'<rect x="{X(tx):.1f}" y="{Y(ty_):.1f}" width="{tw*S:.1f}" height="{th*S:.1f}" rx="6" fill="#f3d6d1" stroke="{cols["unlucky"]}" stroke-width="2"/>')
    b.append(t(X(tx + tw) + 8, Y(ty_ + 12), "tray: \"wrong way,", 12, cols["unlucky"], weight="bold"))
    b.append(t(X(tx + tw) + 8, Y(ty_ + 12) + 15, "back to the start\"", 12, cols["unlucky"], weight="bold"))
    # tee, cup, paths
    tx0, ty0 = T["tee"]
    cx, cy = T["cup"]
    b.append(f'<circle cx="{X(tx0):.1f}" cy="{Y(ty0):.1f}" r="{5*S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx0), Y(ty0) + 32, "tee", 13, INK, "middle", "bold"))
    b.append(f'<path d="M{X(tx0):.1f},{Y(ty0 - 7):.1f} L{X(30):.1f},{Y(28):.1f} Q{X(33):.1f},{Y(22):.1f} {X(x0 - 4):.1f},{Y(30):.1f}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    ex = T["routes"][2][4]
    b.append(f'<line x1="{X(x0 + ex[0]):.1f}" y1="{Y(ex[1]):.1f}" x2="{X(cx - 6):.1f}" y2="{Y(cy + 0.7):.1f}" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{5.4*S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx), Y(w) + 22, "cup", 13, INK, "middle", "bold"))
    # outcome labels beside the exits
    b.append(t(X(x0 + bl) + 10, Y(12) + 4, "Local", 12, "#8a5a00", weight="bold"))
    b.append(t(X(x0 + bl) + 10, Y(44) + 4, "Express", 12, "#1f6e30", weight="bold"))
    b.append(t(X(x0 + bl / 2), Y(w) + 24, "the box: 70 long, 27 tall,", 12, INK, "middle", "bold"))
    b.append(t(X(x0 + bl / 2), Y(w) + 40, "lift-off lid", 12, INK, "middle", "bold"))
    # dims (leg 2's above the lane, leg 1's to its left)
    b.append(dim(X(0), Y(L1) + 46, X(w), Y(L1) + 46, "60", 12, INK2, size=11))
    b.append(dim(X(0) - 24, Y(0), X(0) - 24, Y(L1), f"{L1}", 14, INK2, size=11, side=-1))
    b.append(dim(X(0), Y(-82), X(L2), Y(-82), f"{L2}", -12, INK2, size=11))
    for (a_, c_, lab) in ((0, x0, "deck 90"), (x0, x0 + bl, "box 70"), (x0 + bl, L2, "green 170")):
        b.append(dim(X(a_), Y(-56), X(c_), Y(-56), lab, -12, INK3, size=11))
    # legend
    ly = Y(L1) + 90
    for i, (k, lab) in enumerate((("lucky", "Express (lucky): open channel, its line runs to the cup"),
                                  ("middle", "Local (middle): open channel, out beside the cup"),
                                  ("unlucky", "Wrong way (unlucky): closed pipe over the Local channel, out to the tray"))):
        b.append(f'<rect x="{40}" y="{ly + i*22 - 11}" width="26" height="12" fill="{cols[k]}"/>')
        b.append(t(74, ly + i * 22, lab, 13, INK2))
    # ---------- side view of the box ----------
    S2, base = 5.0, 400
    sx = 830
    X2 = lambda s_: sx + (s_ + 30) * S2
    Y2 = lambda h: base - h * S2
    b.append(t(800, 118, "2. The box from the side (true scale)", 17, INK, weight="bold"))
    b.append(t(800, 140, "Lines: each pipe's inside bottom. Every one falls all the way.", 13, INK2))
    b.append(f'<line x1="{X2(-30):.1f}" y1="{Y2(0):.1f}" x2="{X2(110):.1f}" y2="{Y2(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{X2(-30):.1f}" y="{Y2(T["deck_h"]):.1f}" width="{30*S2:.1f}" height="{T["deck_h"]*S2:.1f}" fill="#9fd08a" fill-opacity="0.55" stroke="{GRASS_D}"/>')
    b.append(t(X2(-15), Y2(T["deck_h"] / 2) + 4, "deck", 12, INK, "middle"))
    b.append(f'<rect x="{X2(0):.1f}" y="{Y2(T["box_h"]):.1f}" width="{bl*S2:.1f}" height="{T["box_h"]*S2:.1f}" fill="#f6efe2" stroke="{RAIL}" stroke-width="2"/>')
    b.append(f'<line x1="{X2(0):.1f}" y1="{Y2(T["floor_hi"]):.1f}" x2="{X2(bl):.1f}" y2="{Y2(0):.1f}" stroke="{RAIL}" stroke-width="2.5" stroke-dasharray="8 4"/>')
    b.append(f'<line x1="{X2(bl):.1f}" y1="{Y2(0) - 1:.1f}" x2="{X2(bl):.1f}" y2="{Y2(6):.1f}" stroke="#f6efe2" stroke-width="5"/>')
    b.append(t(X2(4), Y2(T["floor_hi"]) + 14, "box floor", 11, RAIL))
    b.append(f'<rect x="{X2(bl):.1f}" y="{Y2(0) - 3:.1f}" width="{40*S2:.1f}" height="3" fill="{GRASS}"/>')
    b.append(t(X2(bl + 25), Y2(0) + 18, "green", 12, INK2))
    for (name, out, kind, mu, (se, ue), prof) in T["routes"]:
        pts = " ".join(f"{X2(a_):.1f},{Y2(h):.1f}" for a_, h in prof)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{cols[out]}" stroke-width="3.5"/>')
        if kind == "closed":
            top = " ".join(f"{X2(a_):.1f},{Y2(h + 10.4):.1f}" for a_, h in prof)
            b.append(f'<polyline points="{top}" fill="none" stroke="{cols[out]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
            se_, he = prof[-1]
            b.append(t(X2(bl) + 8, Y2(he) + 4, "out through the side wall,", 11, cols[out]))
            b.append(t(X2(bl) + 8, Y2(he) + 18, "into the tray", 11, cols[out]))
    pairs, slopes = clearance([r[2:] for r in T["routes"]])
    rows = []
    for (name, out, kind, mu, ex_, prof), (sl, ln) in zip(T["routes"], slopes):
        rows.append((cols[out], f"{name}: {kind}, {ln:.0f} long, falls " + " then ".join(f"{v:.0f}°" for v in sl)))
    for i, (col, r) in enumerate(rows):
        y = Y2(0) + 36 + i * 22
        b.append(f'<line x1="800" y1="{y - 5}" x2="826" y2="{y - 5}" stroke="{col}" stroke-width="3.5"/>')
        b.append(t(834, y, r, 13, INK2))
    gaps = [g for (_, _, g, _) in pairs if g is not None]
    b.append(t(800, Y2(0) + 36 + 3 * 22 + 6,
               f"Checked across each pipe's full width: where the closed pipe passes over the Local channel, the smallest gap is {min(gaps):.1f} cm (0.5 needed).",
               12, INK, weight="bold"))
    b.append(t(800, Y2(0) + 36 + 3 * 22 + 24, "The Local channel starts with a steep drop so the closed pipe can pass over it. A ball that bounces out lands on the box floor,", 12, INK2))
    b.append(t(800, Y2(0) + 36 + 3 * 22 + 41, "which falls to a gap under the far wall: it still comes out on the green, as a Local would.", 12, INK2))
    # ---------- the three outcomes ----------
    oy2 = 610
    b.append(t(800, oy2, "3. The three pipes", 17, INK, weight="bold"))
    head = ["Mouth (from the outer rail)", "Pipe", "Where the ball ends up"]
    cx_ = [800, 1010, 1150]
    b.append(f'<rect x="790" y="{oy2 + 14}" width="780" height="28" fill="#eef0f4"/>')
    for j, h_ in enumerate(head):
        b.append(t(cx_[j], oy2 + 33, h_, 13, INK, weight="bold"))
    data = [("lucky", "Inner", "Express", "On the cup's line, 70 short of it: now and then it drops in"),
            ("middle", "Outer", "Local", "On the green, about 20 to the side of the cup"),
            ("unlucky", "Middle (the one", "Wrong way", "In the tray: back to the tee to play again"),
            (None, "everyone aims at)", "", "")]
    for i, (k, m_, p_, e_) in enumerate(data):
        y = oy2 + 64 + i * 24
        b.append(t(cx_[0], y, m_, 13, INK2))
        b.append(t(cx_[1], y, p_, 13, cols[k] if k else INK2, weight="bold"))
        b.append(t(cx_[2], y, e_, 13, INK2))
    notes = ["Why the box is after the corner: pipes that turn a corner need bends and much more height.",
             "After the corner, short straight pipes can aim at the cup, so the lucky and unlucky outcomes are real.",
             "Why a raised deck instead of a ramp: no ball has to climb, so a soft putt just stops on the deck,",
             "in reach, and the next putt is a short one at the mouths. A ball that hits between the mouths bounces back.",
             "Pipe: about 1.4 m of 110 mm uPVC. One 70 piece cut in half lengthways makes both open channels;",
             "a 71 piece stays whole for the closed pipe."]
    for i, n_ in enumerate(notes):
        b.append(t(800, oy2 + 180 + i * 20, n_, 12, INK2))
    b.append(t(40, H - 30, "Footprint ≈ 3.3 × 3.0 m with the tray. The tray sits against the box, downstream of the Wrong way exit, with a back board at its far end (build.png).", 12, INK3))
    return wrap_svg(W, H, "Hole 6, round 3: the L box", b), W, H


def r4_sheet():
    W, H = 1600, 1160
    T = R4
    w, c = T["w"], T["chamfer"]
    cols = {"lucky": "#2f9e44", "middle": "#e8a33a", "unlucky": "#c0392b"}
    names = {"1": "Exit 1: behind the wall", "2": "Exit 2: past the wall, kicked left", "3": "Exit 3: toward the cup"}
    mouth = {12: "left", 30: "middle", 48: "right"}
    b = [t(40, 46, "Hole 6, round 4: the box before the corner, three crossing routes, a wall (a concept to check)", 24, INK, weight="bold"),
         t(40, 72, "The team member's idea (17 Dec), drawn to scale by Claude. The mapping and the wall are decided; the sizes, the drop and "
                   "the kicker are Claude's proposal. All sizes in cm.", 14, INK2)]
    S, ox, oy = 2.4, 110, 240
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    b.append(t(40, 118, "1. From above, lid off (the tee is at the bottom; you look up leg 1)", 17, INK, weight="bold"))
    L1, L2 = T["leg1"], T["leg2"]
    lane = [(0, L1), (0, c), (c, 0), (L2, 0), (L2, w), (w, w), (w, L1)]
    d = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in lane) + " Z"
    b.append(f'<path d="{d}" fill="{GRASS}" stroke="{RAIL}" stroke-width="{3.5*S:.1f}" stroke-linejoin="round"/>')
    y0, bl = T["box_y0"], T["box_len"]
    yd = y0 + bl
    b.append(f'<rect x="{X(0):.1f}" y="{Y(yd):.1f}" width="{w*S:.1f}" height="{(L1-yd)*S:.1f}" fill="#9fd08a" fill-opacity="0.55"/>')
    b.append(t(X(w) + 50, Y(yd + 40), "← tee deck, 14 above the green", 13, INK, weight="bold"))
    b.append(t(X(w) + 50, Y(yd + 40) + 16, "   (24 off the floor)", 12, INK))
    b.append(t(X(120), Y(w) + 48, "green: the corner and leg 2, 10 off the floor", 12, INK, "middle"))
    # box
    b.append(f'<rect x="{X(-3):.1f}" y="{Y(y0):.1f}" width="{(w+6)*S:.1f}" height="{bl*S:.1f}" fill="#efe3cd" stroke="{RAIL}" stroke-width="2.5"/>')
    P = lambda s_, u: (X(u), Y(yd - s_))
    order = sorted(T["routes"], key=lambda r: r[0] != "1")   # the low route first, the two upper channels on top
    for (ex, out, kind, mu, (se, ue), prof) in order:
        (x1, y1), (x2, y2) = P(0, mu), P(se, ue)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="{11*S + 4:.1f}"/>')
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cols[out]}" stroke-width="{11*S:.1f}"/>')
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#333" stroke-width="1.5" stroke-dasharray="5 5"/>')
        if ex == "1":
            hx, hy = P(4, mu - 4 * 40 / 70)
            b.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{3.2*S:.1f}" fill="#222"/>')
    for (ex, out, kind, mu, (se, ue), prof) in T["routes"]:
        b.append(f'<rect x="{X(mu - 5.2):.1f}" y="{Y(yd) - 3:.1f}" width="{10.4*S:.1f}" height="6" fill="#222"/>')
        b.append(t(X(mu), Y(yd) + 22, mouth[mu], 12, INK, "middle", "bold"))
        ex_x, ex_y = P(se, ue)
        b.append(f'<circle cx="{ex_x:.1f}" cy="{ex_y - 14:.1f}" r="10" fill="{cols[out]}"/>')
        b.append(t(ex_x, ex_y - 9, ex, 13, "#fff", "middle", "bold"))
    hx, hy = P(4, 48 - 4 * 40 / 70)
    b.append(t(X(w) + 50, hy + 4, "← the right mouth: the ball drops 7.5 through a hole", 12, cols["unlucky"], weight="bold"))
    b.append(t(X(w) + 50, hy + 20, "   onto a low channel that runs under the other two", 12, cols["unlucky"]))
    # wall and kicker
    wx0, wy0, wx1, wy1 = T["wall"]
    b.append(f'<line x1="{X(wx0):.1f}" y1="{Y(wy0):.1f}" x2="{X(wx1):.1f}" y2="{Y(wy1):.1f}" stroke="#333" stroke-width="{2.4*S + 2:.1f}" stroke-linecap="square"/>')
    kx0, ky0, kx1, ky1 = T["kicker"]
    b.append(f'<line x1="{X(kx0):.1f}" y1="{Y(ky0):.1f}" x2="{X(kx1):.1f}" y2="{Y(ky1):.1f}" stroke="#6b4b2a" stroke-width="{2.4*S + 2:.1f}" stroke-linecap="round"/>')
    b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in T["bank"])}" fill="#6b4b2a"/>')
    b.append(t(X(72), Y(-10), "bank ↓", 12, "#6b4b2a", "middle", "bold"))
    b.append(t(X(wx1) - 4, Y(wy1) - 8, "the wall", 12, INK, "end", "bold"))
    ss = T["stop_s"]
    b.append(f'<line x1="{X(40):.1f}" y1="{Y(yd - ss):.1f}" x2="{X(56):.1f}" y2="{Y(yd - ss):.1f}" stroke="#1f6fb2" stroke-width="5"/>')
    b.append(t(X(kx1) + 40, Y(ky1) + 4, "kicker", 12, "#6b4b2a", weight="bold"))
    # ball paths on the green (Claude's estimate of where each ends up)
    paths = {
        "1": [(8, 60), (2, 50), (9, 34)],
        "2": [(32, 60), (37.8, 39.8), (24, 44)],
        "3": [(52, 60), (66.4, 13.6), (108, 2), (165, 20)],
    }
    oc = {"1": "unlucky", "2": "middle", "3": "lucky"}
    for k, pts in paths.items():
        dd = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)
        b.append(f'<path d="{dd}" fill="none" stroke="{cols[oc[k]]}" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/>')
        ex, ey = pts[-1]
        b.append(f'<circle cx="{X(ex):.1f}" cy="{Y(ey):.1f}" r="{2.1*S + 1:.1f}" fill="#fff" stroke="{cols[oc[k]]}" stroke-width="2.5"/>')
    tx0, ty0 = T["tee"]
    cx, cy = T["cup"]
    b.append(f'<circle cx="{X(tx0):.1f}" cy="{Y(ty0):.1f}" r="{5*S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx0), Y(ty0) + 32, "tee", 13, INK, "middle", "bold"))
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{5.4*S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx), Y(w) + 22, "cup", 13, INK, "middle", "bold"))
    # dims
    b.append(dim(X(0), Y(L1) + 46, X(w), Y(L1) + 46, "60", 12, INK2, size=11))
    b.append(dim(X(0) - 24, Y(0), X(0) - 24, Y(L1), f"{L1}", 14, INK2, size=11, side=-1))
    b.append(dim(X(0), Y(-28), X(L2), Y(-28), f"{L2}", -12, INK2, size=11))
    b.append(dim(X(w) + 20, Y(y0), X(w) + 20, Y(yd), "box 70", 14, INK3, size=11))
    b.append(dim(X(w) + 20, Y(yd), X(w) + 20, Y(L1), f"deck {L1 - yd}", 14, INK3, size=11))
    # ---------- side view of the box ----------
    S2, base = 5.0, 420
    sx = 900
    X2 = lambda s_: sx + (s_ + 20) * S2
    Y2 = lambda h: base - h * S2
    b.append(t(880, 118, "2. The box from the side (true scale): each route's inside bottom", 17, INK, weight="bold"))
    b.append(t(880, 140, "Mouths on the left (the tee side); the corner on the right. Every route falls all the way.", 13, INK2))
    b.append(f'<line x1="{X2(-20):.1f}" y1="{Y2(0):.1f}" x2="{X2(110):.1f}" y2="{Y2(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{X2(-20):.1f}" y="{Y2(T["deck_h"]):.1f}" width="{20*S2:.1f}" height="{T["deck_h"]*S2:.1f}" fill="#9fd08a" fill-opacity="0.55" stroke="{GRASS_D}"/>')
    b.append(t(X2(-10), Y2(T["deck_h"] / 2) + 4, "deck", 12, INK, "middle"))
    b.append(f'<rect x="{X2(0):.1f}" y="{Y2(T["box_h"]):.1f}" width="{bl*S2:.1f}" height="{T["box_h"]*S2:.1f}" fill="#f6efe2" stroke="{RAIL}" stroke-width="2"/>')
    b.append(f'<rect x="{X2(bl):.1f}" y="{Y2(0) - 3:.1f}" width="{40*S2:.1f}" height="3" fill="{GRASS}"/>')
    b.append(t(X2(bl + 20), Y2(0) + 18, "green (the corner)", 12, INK2, "middle"))
    for (ex, out, kind, mu, (se, ue), prof) in T["routes"]:
        pts = " ".join(f"{X2(a_):.1f},{Y2(h):.1f}" for a_, h in prof)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{cols[out]}" stroke-width="3.5"/>')
        rim = " ".join(f"{X2(a_):.1f},{Y2(h + 5.2):.1f}" for a_, h in prof[1:] if True)
        b.append(f'<polyline points="{rim}" fill="none" stroke="{cols[out]}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    b.append(t(X2(2), Y2(-3), "↑ the drop", 12, cols["unlucky"], weight="bold"))
    b.append(f'<rect x="{X2(T["stop_s"]):.1f}" y="{Y2(T["box_h"]):.1f}" width="6" height="{(T["box_h"] - 8)*S2:.1f}" fill="#1f6fb2"/>')
    b.append(t(X2(T["stop_s"]) + 10, Y2(T["box_h"]) + 16, "foam stop board: a hard putt can't fly over the drop", 11, "#1f6fb2"))
    b.append(f'<line x1="{X2(0):.1f}" y1="{Y2(6.6):.1f}" x2="{X2(bl):.1f}" y2="{Y2(1.1):.1f}" stroke="{INK3}" stroke-width="1.5" stroke-dasharray="2 3"/>')
    b.append(t(X2(bl) - 4, Y2(4.5), "false floor", 11, INK3, "end"))
    pairs, slopes = clearance([r[2:] for r in T["routes"]])
    for i, ((ex, out, kind, mu, ex_, prof), (sl, ln)) in enumerate(zip(T["routes"], slopes)):
        y = Y2(0) + 40 + i * 22
        desc = (f"{mouth[mu].capitalize()} mouth → exit {ex}: open channel, {ln:.0f} long, falls "
                + (f"7.5 through a hole, then {sl[1]:.1f}°" if ex == "1" else " then ".join(f"{v:.0f}°" for v in sl)))
        b.append(f'<line x1="880" y1="{y - 5}" x2="906" y2="{y - 5}" stroke="{cols[out]}" stroke-width="3.5"/>')
        b.append(t(914, y, desc, 13, INK2))
    gaps = [g for (_, _, g, _) in pairs if g is not None]
    b.append(t(880, Y2(0) + 40 + 3 * 22 + 6,
               f"Checked across each channel's full width: the smallest gap where they cross is {min(gaps):.1f} (0.5 needed).",
               12, INK, weight="bold"))
    # ---------- the three outcomes ----------
    oy2 = 620
    b.append(t(880, oy2, "3. What each mouth does", 17, INK, weight="bold"))
    rows = [("lucky", "Middle mouth → exit 3", "Out at the inside of the corner, heading into leg 2: it rolls on toward the cup. The best."),
            ("middle", "Left mouth → exit 2", "Past the wall, but the kicker turns it left: it stops against the wall. Open line, longer putt."),
            ("unlucky", "Right mouth → exit 1", "Out at the far left, in the corridor behind the wall: no line to the cup. Play out first."),
            ]
    for i, (k, a_, e_) in enumerate(rows):
        y = oy2 + 34 + i * 44
        b.append(f'<rect x="880" y="{y - 14}" width="14" height="14" fill="{cols[k]}"/>')
        b.append(t(902, y - 2, a_, 13, cols[k], weight="bold"))
        b.append(t(902, y + 16, e_, 12, INK2))
    notes = ["The wall doesn't add a stroke by rule: it usually costs one, organically (team member, 17 Dec).",
             "No tray and no \"back to the tee\" (dropped, 17 Dec). The names (Express and so on) come later.",
             "Why the drop: three crossing routes in a 60-wide box need either a 40° plunge, which throws a hard putt out,",
             "or one route on a lower level. The drop is hidden under the lid, and a falling ball can't jump out.",
             "Pipe: about 1.2 m of 110 mm uPVC, cut in half lengthways for the three channels. No closed pipe.",
             "Inside the box: a false floor sloping to the exits, so a ball that jumps a channel still comes out; cross-battens",
             "hold the channels (the crossings clear by 0.6). Exits get arches about 14 × 10 in the far wall.",
             "Reviewed 17 Dec (4 blockers fixed). The dotted ball paths are estimates: test with tape and a real ball first."]
    for i, n_ in enumerate(notes):
        b.append(t(880, oy2 + 180 + i * 20, n_, 12, INK2))
    b.append(t(40, H - 30, "Footprint ≈ 2.5 × 2.5 m, smaller than round 3 (3.3 × 3.0). Wood: about 3–4 sheets of 12 mm (estimate); the cut list follows the team's OK.", 12, INK3))
    return wrap_svg(W, H, "Hole 6, round 4: the box before the corner", b), W, H


if __name__ == "__main__":
    svg, w, h = reading_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "reading"))
    svg, w, h = twist_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "twist-box"))
    svg, w, h = l_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "L-box"))
    svg, w, h = r4_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "round4"))
    for label, routes in (("round 2", [(k, mu, (70, eu), pr) for (_, mu, eu, k, pr) in TB["routes"]]), ("round 3", [r[2:] for r in LB["routes"]]), ("round 4", [r[2:] for r in R4["routes"]])):
        pairs, slopes = clearance(routes)
        print(label, "smallest gaps where footprints overlap (cm):",
              ", ".join("never overlap" if g is None else f"{g:.2f} at s={s_:.0f}" for (_, _, g, s_) in pairs))
        print(label, "slopes (deg) and lengths (cm):", "; ".join(" then ".join(f"{v:.1f}" for v in sl) + f" over {ln:.0f}" for sl, ln in slopes))
