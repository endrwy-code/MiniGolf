#!/usr/bin/env python3
"""Hole 8, Midnight Pinball (chosen 18 Dec, Rev 08): how it plays, how it's built, and the cutting diagram.

Usage:  python3 tools/make_hole08_build.py
Writes: holes/08-midnight-pinball/plan.svg and .png    how it plays: from above, from the side, the routes, Claude's reading
        holes/08-midnight-pinball/build.svg and .png   how it's built: the frame without grass, a cut across the ramp, the steps
        for-the-carpenter/hole-08-cutting.svg and .png  sheets B7 and B8 as in the Rev 08 cutter PDF, in cm, and the parts

Every size is in P8 below, in cm, copied from the Rev 08 package (its drawings are in mm; 1 cm = 10 mm).
x runs along the lane from the inside face of the tee-end panel, y across it from the inside face of the top rail
(the Rev 08 origin: tee at (20, 40), cup at (220, 40)); heights z above the floor.
The two sheets are drawn as Rev 08 lays them out (not re-packed), so this diagram and
for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev08.pdf pages 18-19 can't disagree.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, PRICES, EST, t, dim, render, wrap_svg  # noqa: E402

NAVY, NAVY_D, YELLOW, YELLOW_D = "#1f3a6e", "#14264a", "#f5c518", "#b88f00"
RAMP_C, RAMP_D, PLY, PLY_D = "#bcd3f2", "#5b7fb5", "#e9d6b4", "#a8875a"
BUMPER_COLS = ["#e8463c", "#f28c28", "#2fa8e0", "#9b59d0", "#e8463c", "#f28c28", "#2fa8e0", "#9b59d0"]
RED = "#c0392b"
OUT = os.path.join(ROOT, "holes", "08-midnight-pinball")

# ------------------------------------------------------------------ the design (cm), from Rev 08 -----------------
P8 = {
    "t": 1.2,                       # 12 mm plywood everywhere
    "grass": 0.8,                   # 8 mm event grass, one continuous piece over the joint
    "rib": 8.0,                     # ribs 8 high stand on the floor: deck top 9.2, grass top 10
    "lane_l": 240, "lane_w": 80,    # inside; two halves of 120, joined at x = 120
    "rail_h": 20,                   # side rails and end panels stand on the floor: 10 above the grass
    "tee": (20, 40), "cup": (220, 40), "cup_d": 10.8, "bore": 11.1, "sleeve": 8.0, "cup_depth": 6.5,
    # eight fixed bumpers: 110 mm uPVC, 15.8 long, standing on the deck through holes in the grass: 15 above the grass
    "bumpers": [(44, 25), (53, 60), (72, 15.5), (79, 52), (161, 28), (168, 64.5), (187, 20), (196, 55)],
    "post_d": 11.0, "post_len": 15.8,
    # removable ramp: a smooth hump, 5 above the grass at its crest, across the joint
    "ramp": (90, 150, 28, 52), "ramp_rise": 5.0, "skin": 0.15,
    "formers_y": (0.6, 8.2, 15.8, 23.4),    # former centres across the ramp, from its top edge
    "pads_x": (110, 130),                    # two locating pads on the deck, y = 40
    # four triangular wedges on the rails: 20 along the rail, 10 into the lane, seven layers = 8.4 high
    "wedges": [(30, 0), (155, 0), (85, 80), (210, 80)], "wedge_base": 20, "wedge_in": 10, "wedge_h": 8.4,
    "rib_x": (0.6, 30, 60, 94, 119.4, 120.6, 150, 181, 205, 239.4),   # rib centres (12 mm thick)
    "bolts_y": (10, 40, 70), "bolt_z": 4,    # three M6 bolts through the two joint ribs
    "sign": (82.4, 30),                      # removable skyline sign, outside the cup-end panel
    "kerf": 0.4,
}
P = P8
T, G = P["t"], P["grass"]
DECK = P["rib"] + T                          # 9.2: deck top
SURF = DECK + G                              # 10.0: playing surface
L, W = P["lane_l"], P["lane_w"]
OUT_L, OUT_W = L + 2 * T, W + 2 * T          # 242.4 x 82.4 outside
BALL = 4.267


def ramp_h_deck(u):
    """Former height above the DECK at u cm from the ramp's start (Rev 08: 6.5 mm at the lips, a cosine hump)."""
    span = P["ramp"][1] - P["ramp"][0]
    lip = SURF - DECK - P["skin"]            # 0.65: skin top flush with the grass at the lips
    return lip + P["ramp_rise"] / 2 * (1 - math.cos(2 * math.pi * u / span))


def ramp_top(x):
    """Height of the ramp's top surface above the floor at x (outside the ramp: the grass)."""
    x0, x1 = P["ramp"][:2]
    if x <= x0 or x >= x1:
        return SURF
    return DECK + ramp_h_deck(x - x0) + P["skin"]


def straight_window():
    """Angles (deg) from the tee that miss every bumper: the contiguous range around the cup line."""
    tx, ty = P["tee"]
    ok = []
    for i in range(-600, 601):
        a = math.radians(i / 100)
        dx, dy = math.cos(a), math.sin(a)
        clear = True
        for bx, by in P["bumpers"]:
            s = (bx - tx) * dx + (by - ty) * dy
            if s > 0 and abs((bx - tx) * dy - (by - ty) * dx) < P["post_d"] / 2 + BALL / 2:
                clear = False
                break
        if clear:
            ok.append(i / 100)
    lo = hi = 0.0
    while round(lo - 0.01, 2) in ok:
        lo = round(lo - 0.01, 2)
    while round(hi + 0.01, 2) in ok:
        hi = round(hi + 0.01, 2)
    return lo, hi


def cup_window():
    tx, cx = P["tee"][0], P["cup"][0]
    return math.degrees(math.atan((P["cup_d"] / 2) / (cx - tx)))


def crest_speeds():
    """(m/s) the slowest roll that gets over, and the crest speed above which the ball leaves the skin."""
    g, h = 9.81, P["ramp_rise"] / 100
    span = (P["ramp"][1] - P["ramp"][0]) / 100
    r = 1 / (P["ramp_rise"] / 100 / 2 * (2 * math.pi / span) ** 2)
    return math.sqrt(10 / 7 * g * h), math.sqrt(g * r), r * 100


# ------------------------------------------------------------------ the two sheets, as Rev 08 lays them -----------
# (id, label, x along 244, y across 122, length, width, colour group). Rev 08 marks every piece 8·ID.
B7_LAYOUT = [
    ("D1", "deck 120 × 80", 0, 0, 120, 80, "D"), ("D2", "deck 120 × 80", 120.4, 0, 120, 80, "D"),
    ("S1", "side rail 120 × 20", 0, 80.4, 120, 20, "S"), ("S2", "side rail 120 × 20", 120.4, 80.4, 120, 20, "S"),
    ("S3", "side rail 120 × 20", 0, 100.8, 120, 20, "S"), ("S4", "side rail 120 × 20", 120.4, 100.8, 120, 20, "S"),
]
B8_LAYOUT = [
    ("N", "sign 82.4 × 30", 0, 0, 82.4, 30, "E"), ("E1", "end 82.4 × 30 → 20", 82.8, 0, 82.4, 30, "E"),
    ("F", "ramp 60 × 30", 165.6, 0, 60, 30, "F"),
    ("E2", "end 82.4 × 20", 0, 30.4, 82.4, 20, "E"), ("W1", "wedge blank 74 × 20", 82.8, 30.4, 74, 20, "W"),
    ("W2", "wedge blank 74 × 20", 157.2, 30.4, 74, 20, "W"),
    ("W3", "wedge blank 74 × 20", 0, 50.8, 74, 20, "W"), ("W4", "wedge blank 74 × 20", 74.4, 50.8, 74, 20, "W"),
    ("P3", "plugs 58 × 20 → 11", 148.8, 50.8, 58, 20, "P"),
    ("P1", "plug blank 115 × 11", 0, 71.2, 115, 11, "P"), ("P2", "plug blank 115 × 11", 115.4, 71.2, 115, 11, "P"),
] + [(f"R{3 * s + k + 1}", "rib 80 × 8", 80.4 * k, 82.6 + 8.4 * s, 80, 8, "R") for s in range(3) for k in range(3)] \
  + [("R10", "rib 80 × 8", 0, 107.8, 80, 8, "R")]


def parts():
    """(id, part, length, width, qty, note), all 12 mm."""
    return [
        ("D1–D2", "decks (tee half, cup half)", 120, 80, 2, "a matched pair; mark the joint edges; no holes at the shop"),
        ("S1–S4", "side rails", 120, 20, 4, "stand on the floor outside the deck: 10 above the grass"),
        ("E1–E2", "end panels", 82.4, 20, 2, "cover the deck and both rails' ends; E1 ripped from 30, keep the trim"),
        ("N", "skyline sign", 82.4, 30, 1, "outside the cup end, two removable bolts; skyline cut at home"),
        ("R1–R10", "ribs", 80, 8, 10, "five a half; at x 0.6, 30, 60, 94, 119.4 | 120.6, 150, 181, 205, 239.4"),
        ("F", "ramp blank", 60, 30, 1, "home: four 60 × 6 formers, shaped to the profile"),
        ("W1–W4", "wedge blanks", 74, 20, 4, "home: seven 10 × 20 each → 28 triangles → 4 wedges of 7"),
        ("P1–P2", "plug blanks", 115, 11, 2, "home: ten 11 × 11 squares each"),
        ("P3", "plug blank", 58, 11, 1, "ripped from 20; home: five squares → 25 discs in all"),
    ]


# two possible ways round the ramp, through the real gaps between the bumpers (x, y in cm; drawn smoothed)
SIDE_ROUTES = [
    [(22, 38), (44, 35), (60, 29), (78, 25.5), (95, 16), (150, 16), (166, 18), (178, 31), (196, 39), (214, 40)],
    [(22, 42), (40, 46), (55, 51.5), (70, 60), (82, 62.5), (95, 66), (150, 66), (159, 59), (168, 50), (190, 43.5), (214, 40)],
]


def smooth(pts, X, Y):
    """A Catmull-Rom curve through pts, as an SVG path."""
    q = [pts[0]] + pts + [pts[-1]]
    d = f"M{X(pts[0][0]):.1f},{Y(pts[0][1]):.1f}"
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = q[i - 1], q[i], q[i + 1], q[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{X(c1[0]):.1f},{Y(c1[1]):.1f} {X(c2[0]):.1f},{Y(c2[1]):.1f} {X(p2[0]):.1f},{Y(p2[1]):.1f}"
    return d


def rect(x, y, w, h, fill, stroke=INK, sw=1.0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def bolt(cx, cy, r=7):
    """A small lightning-bolt mark centred at (cx, cy)."""
    k = r / 7
    pts = [(1, -7), (-4, 1), (0, 1), (-2, 7), (4, -1), (0, -1), (2, -7)]
    return f'<polygon points="{" ".join(f"{cx + a * k:.1f},{cy + b * k:.1f}" for a, b in pts)}" fill="{YELLOW}"/>'


def top_view(X, Y, S, numbers=True, grass=True):
    """The lane from above: rails, grass, joint, ramp, wedges, bumpers, tee and cup."""
    o = []
    # frame: navy rails with a yellow edge on the inside top
    o.append(rect(X(-T), Y(-T), OUT_L * S, OUT_W * S, NAVY, NAVY_D, 1.2))
    o.append(rect(X(0), Y(0), L * S, W * S, GRASS if grass else PLY, GRASS_D if grass else PLY_D, 1))
    for y0 in (-T, W):
        o.append(f'<line x1="{X(0):.1f}" y1="{Y(y0 + (T if y0 < 0 else 0)):.1f}" x2="{X(L):.1f}" y2="{Y(y0 + (T if y0 < 0 else 0)):.1f}" stroke="{YELLOW}" stroke-width="2"/>')
    for xx in (30, 100, 175, 215):
        o.append(bolt(X(xx), Y(-T / 2), max(T * S / 2.4, 3)))
        o.append(bolt(X(xx - 12), Y(W + T / 2), max(T * S / 2.4, 3)))
    # module joint
    o.append(f'<line x1="{X(120):.1f}" y1="{Y(-T - 3):.1f}" x2="{X(120):.1f}" y2="{Y(W + T + 3):.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="6 4"/>')
    # ramp with contour lines
    x0, x1, y0, y1 = P["ramp"]
    o.append(rect(X(x0), Y(y0), (x1 - x0) * S, (y1 - y0) * S, RAMP_C, RAMP_D, 1.2))
    for u in (10, 20, 30, 40, 50):
        o.append(f'<line x1="{X(x0 + u):.1f}" y1="{Y(y0):.1f}" x2="{X(x0 + u):.1f}" y2="{Y(y1):.1f}" stroke="{RAMP_D}" stroke-width="{1.4 if u == 30 else 0.6}" opacity="0.6"/>')
    # wedges
    for xc, yr in P["wedges"]:
        s = 1 if yr == 0 else -1
        b2 = P["wedge_base"] / 2
        pts = [(xc - b2, yr), (xc + b2, yr), (xc, yr + s * P["wedge_in"])]
        o.append(f'<polygon points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)}" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1.2"/>')
    # bumpers
    for i, (bx, by) in enumerate(P["bumpers"]):
        o.append(f'<circle cx="{X(bx):.1f}" cy="{Y(by):.1f}" r="{P["post_d"] / 2 * S:.1f}" fill="{BUMPER_COLS[i]}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(f'<circle cx="{X(bx):.1f}" cy="{Y(by):.1f}" r="{P["post_d"] / 2 * S * 0.62:.1f}" fill="none" stroke="#fff" stroke-width="1.5" opacity="0.8"/>')
        if numbers:
            o.append(t(X(bx), Y(by) + 5, str(i + 1), max(11, S * 3.2), "#fff", "middle", "bold"))
    # tee and cup
    o.append(f'<circle cx="{X(P["tee"][0]):.1f}" cy="{Y(P["tee"][1]):.1f}" r="{max(BALL / 2 * S, 3):.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<circle cx="{X(P["cup"][0]):.1f}" cy="{Y(P["cup"][1]):.1f}" r="{P["cup_d"] / 2 * S:.1f}" fill="#111" stroke="#fff" stroke-width="1.5"/>')
    return o


def sign_skyline(x0, z0, w, h, Xs, Zs):
    """The removable sign seen face-on: a navy board with a skyline cut along its top."""
    steps = [(0, .55), (.06, .55), (.06, .7), (.12, .7), (.12, .5), (.2, .5), (.2, .85), (.23, .85), (.235, 1.0), (.24, .85),
             (.27, .85), (.27, .6), (.36, .6), (.36, .78), (.42, .78), (.42, .55), (.5, .55), (.5, .92), (.52, .92), (.53, .98),
             (.54, .92), (.56, .92), (.56, .62), (.66, .62), (.66, .74), (.74, .74), (.74, .52), (.82, .52), (.82, .68),
             (.9, .68), (.9, .5), (1, .5)]
    pts = [(x0, z0)] + [(x0 + a * w, z0 + b * h) for a, b in steps] + [(x0 + w, z0)]
    return f'<polygon points="{" ".join(f"{Xs(a):.1f},{Zs(b):.1f}" for a, b in pts)}" fill="{NAVY}" stroke="{NAVY_D}" stroke-width="1.2"/>'


# ------------------------------------------------------------------ 1. how it plays -------------------------------
def plays_sheet():
    Wd, Hd = 2000, 1500
    S, ox, oy = 4.6, 110, 260
    X = lambda x: ox + x * S
    Y = lambda y: oy + y * S
    lo, hi = straight_window()
    cw = cup_window()
    v_min, v_air, r_crest = crest_speeds()
    b = [t(40, 50, "Hole 8, Midnight Pinball: how it plays (Rev 08, cm)", 30, INK, weight="bold"),
         t(40, 82, "Chosen 18 Dec. Putt through four bumpers, over the centre ramp or round it on either side, past four more to the cup. "
                   "Every stroke counts; all bumpers alike.", 16, INK2),
         t(40, 106, "To scale. Claude's reading of the Rev 08 package, for you to correct. Positions are held until a full-size mock-up passes.",
           16, INK2),
         t(40, 150, "1. From above", 18, INK, weight="bold")]
    b += top_view(X, Y, S)
    # the routes
    tx, ty = P["tee"]
    cx, cy = P["cup"]
    for a in (lo, hi):
        yy = ty + math.tan(math.radians(a)) * (cx - tx)
        b.append(f'<line x1="{X(tx):.1f}" y1="{Y(ty):.1f}" x2="{X(cx):.1f}" y2="{Y(yy):.1f}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="7 5"/>')
    b.append(f'<path d="M{X(tx + 8):.1f},{Y(ty):.1f} L{X(cx - 8):.1f},{Y(cy):.1f}" stroke="#fff" stroke-width="2.4" stroke-dasharray="2 7" fill="none"/>')
    for route in SIDE_ROUTES:
        b.append(f'<path d="{smooth(route, X, Y)}" fill="none" stroke="#fff" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>')
    b.append(t(X(120), Y(9), "side route", 12, "#fff", "middle", "bold"))
    b.append(t(X(120), Y(75), "side route", 12, "#fff", "middle", "bold"))
    b.append(t(X(120), Y(40) + 5, "ramp 60 × 24, 5 high", 13, NAVY_D, "middle", "bold"))
    b.append(t(X(tx), Y(ty) + 26, "tee", 12, "#fff", "middle", "bold"))
    b.append(t(X(cx), Y(cy) + 36, "cup", 12, "#fff", "middle", "bold"))
    b.append(t(X(120), Y(W + T) + 20, "module joint: the two halves bolt here; the ramp sits across it and lifts off", 12, INK2, "middle"))
    # sign behind the cup
    b.append(rect(X(L + T), Y(-T), 1.2 * S, OUT_W * S, NAVY_D, NAVY_D, 1))
    b.append(t(X(L + T) + 14, Y(W / 2) - 8, "skyline", 12, INK2))
    b.append(t(X(L + T) + 14, Y(W / 2) + 8, "sign", 12, INK2))
    # dims
    yd = Y(-T) - 46
    b.append(dim(X(-T), yd, X(L + T), yd, f"{OUT_L:g} outside (lane {L} inside)", -12, INK, size=13))
    for a_, e_ in ((0, 20), (20, 90), (90, 120), (120, 150), (150, 220), (220, 240)):
        b.append(dim(X(a_), Y(-T) - 20, X(e_), Y(-T) - 20, f"{e_ - a_:g}", -10, INK3, size=11))
    b.append(dim(X(-T) - 30, Y(-T), X(-T) - 30, Y(W + T), f"{OUT_W:g}", 14, INK2, size=12, side=-1))
    b.append(dim(X(-T) - 60, Y(0), X(-T) - 60, Y(W), f"{W} inside", 14, INK2, size=12, side=-1))
    for a_, e_ in ((0, 28), (28, 52), (52, 80)):
        b.append(dim(X(L + T) + 70, Y(a_), X(L + T) + 70, Y(e_), f"{e_ - a_:g}", -12, INK3, size=11))
    b.append(t(X(L + T) + 92, Y(40) + 4, "beside the ramp: 28 a side", 11, INK3))
    # legend under the plan
    ly = Y(W + T) + 54
    b.append(t(40, ly, f"Red dashes: every straight putt between them misses all eight bumpers (−{abs(lo):.1f}° to +{hi:.1f}° from the cup line). "
                       f"The cup itself takes ±{cw:.1f}°, so a putt aimed at the cup never meets a bumper.", 14, RED))
    b.append(t(40, ly + 22, "White dots: the centre line over the ramp and the two side routes round it. Yellow: the wedges (20 along the rail, "
                            "10 in, 8.4 high). Bumpers 11 wide, 15 above the grass, numbered as in Rev 08.", 14, INK2))
    # bumper table
    ty0 = ly + 60
    b.append(t(40, ty0, "Bumper centres (x along, y across from the top rail's inside face)", 14, INK, weight="bold"))
    for i, (bx, by) in enumerate(P["bumpers"]):
        xx = 40 + 70 + i * 82
        b.append(f'<circle cx="{xx - 18}" cy="{ty0 + 22}" r="9" fill="{BUMPER_COLS[i]}"/>')
        b.append(t(xx - 18, ty0 + 26, str(i + 1), 11, "#fff", "middle", "bold"))
        b.append(t(xx - 4, ty0 + 20, f"x {bx:g}", 12, INK2))
        b.append(t(xx - 4, ty0 + 35, f"y {by:g}", 12, INK2))
    b.append(t(40, ty0 + 30, "No.", 12, INK3))
    # ---------- side view on the centre line ----------
    S2, base = 4.6, 1030
    Z = lambda z: base - z * S2 * 1.0
    b.append(t(40, 880, "2. From the side, cut along the centre line (true scale; the tee-side rail removed)", 18, INK, weight="bold"))
    b.append(f'<line x1="{X(-12):.1f}" y1="{Z(0):.1f}" x2="{X(L + 14):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(rect(X(-T), Z(P["rail_h"]), OUT_L * S, P["rail_h"] * S2, "#e9edf5", NAVY, 1))   # far rail behind
    b.append(f'<line x1="{X(-T):.1f}" y1="{Z(P["rail_h"]):.1f}" x2="{X(L + T):.1f}" y2="{Z(P["rail_h"]):.1f}" stroke="{YELLOW_D}" stroke-width="3"/>')
    for xr in P["rib_x"]:
        b.append(rect(X(xr - T / 2), Z(P["rib"]), T * S, P["rib"] * S2, PLY, PLY_D, 0.8))
    b.append(rect(X(0), Z(DECK), L * S, T * S2, PLY, PLY_D, 0.8))
    b.append(rect(X(0), Z(SURF), L * S, G * S2, GRASS, GRASS_D, 0.6))
    # bumpers behind the centre line (lighter)
    for i, (bx, by) in enumerate(P["bumpers"]):
        b.append(rect(X(bx - P["post_d"] / 2), Z(DECK + P["post_len"]), P["post_d"] * S, P["post_len"] * S2, BUMPER_COLS[i], INK3, 0.8, 'opacity="0.35"'))
    # ramp profile
    x0, x1 = P["ramp"][:2]
    pts = [(x0 + (x1 - x0) * k / 60, ramp_top(x0 + (x1 - x0) * k / 60)) for k in range(61)]
    d = f"M{X(x0):.1f},{Z(DECK):.1f} " + " ".join(f"L{X(a):.1f},{Z(c):.1f}" for a, c in pts) + f" L{X(x1):.1f},{Z(DECK):.1f} Z"
    b.append(f'<path d="{d}" fill="{RAMP_C}" stroke="{RAMP_D}" stroke-width="1.4"/>')
    for xe in (-T, L):
        b.append(rect(X(xe), Z(P["rail_h"]), T * S, P["rail_h"] * S2, NAVY, NAVY_D, 1))
    b.append(rect(X(L + T), Z(P["sign"][1]), T * S, P["sign"][1] * S2, NAVY_D, NAVY_D, 1))
    cx_ = P["cup"][0]
    b.append(rect(X(cx_ - P["cup_d"] / 2), Z(SURF), P["cup_d"] * S, P["sleeve"] * S2, "#fff", INK, 1, 'stroke-dasharray="3 2"'))
    b.append(f'<circle cx="{X(P["tee"][0]):.1f}" cy="{Z(SURF) - BALL / 2 * S2:.1f}" r="{BALL / 2 * S2:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    xv = X(-T) - 30
    b.append(dim(xv, Z(0), xv, Z(SURF), f"{SURF:g}", 13, INK2, size=12, side=-1))
    b.append(dim(xv, Z(SURF), xv, Z(P["rail_h"]), f"{P['rail_h'] - SURF:g}", 13, INK2, size=12, side=-1))
    b.append(dim(X(120) + 8, Z(SURF), X(120) + 8, Z(SURF + P["ramp_rise"]), f"{P['ramp_rise']:g}", -11, RAMP_D, size=12))
    b.append(t(X(120), Z(SURF + P["ramp_rise"]) - 12, "crest", 11, RAMP_D, "middle"))
    b.append(t(X(L + T) + 28, Z(P["sign"][1]) - 6, f"sign {P['sign'][1]} high", 11, INK2))
    b.append(t(X(cx_), Z(0) + 18, f"cup {P['cup_depth']:g} deep", 11, INK2, "middle"))
    b.append(t(X(60), Z(0) + 18, "ribs 8 on the floor, 12 mm deck, 8 mm grass; bumpers (pale) stand behind the cut", 11, INK2, "middle"))
    # ---------- notes ----------
    ny = 1110
    b.append(t(40, ny, "3. Claude's reading, and what to check (correct anything)", 18, INK, weight="bold"))
    notes = [
        ("• The shot: a 2 m putt along the middle. The bumpers and wedges punish a miss; the ramp tests pace; the side routes are the safe way round.", INK2),
        (f"• Straight line: aim at the cup and the ball misses every bumper (clear from −{abs(lo):.1f}° to +{hi:.1f}°; the cup needs ±{cw:.1f}°). "
         "A good straight putt can hole in one, a hole-7-like line test.", RED),
        ("   Is that what you want? If the bumpers should get in the way, move one onto the centre line, after the ramp. Claude hasn't changed it.", RED),
        (f"• Pace over the ramp: the ball needs about {v_min:.1f} m/s at the ramp's foot just to get over (estimate, ignoring the grass), "
         f"and above about {v_air:.1f} m/s at the crest it leaves the surface", INK2),
        (f"   (crest radius {r_crest:.0f} cm). A firm putt will hop: that's the mock-up's main test.", INK2),
        ("• The side routes are 28 wide beside the ramp, with a wedge and two bumpers on each; the ramp's side faces act as low walls there.", INK2),
        ("• Pinball look: navy rails, yellow edges and lightning bolts, bright bumpers, a New York skyline sign at the cup end. No moving parts.", INK2),
        (f"• The sign is {P['sign'][1]} high on the floor, so its skyline stands only {P['sign'][1] - P['rail_h']:g} above the rails. Taller? It would need its own feet.", INK2),
        ("• Not measured: the External Meeting Room, where the deck places hole 8 (≈ 2.9 × 2.9 m on the sketch, estimate). "
         "The lane is 242 × 82; players stand along both sides.", EST),
        ("• Grass: Garden Group listed the 8 mm grass only as 1 × 2 m pieces (17 Dec). This lane wants one piece ≥ 2.42 × 0.82, "
         "or a seam that isn't on the ball's line.", EST),
    ]
    for i, (s, col) in enumerate(notes):
        b.append(t(40, ny + 30 + i * 23, s, 14, col))
    b.append(t(40, Hd - 22, "Claude's drawing of the Rev 08 package (18 Dec), from tools/make_hole08_build.py. Heights above the floor; "
                            "speeds are estimates; nothing here is tested.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 8: how it plays", b), Wd, Hd


# ------------------------------------------------------------------ 2. how it's built -----------------------------
def build_sheet():
    Wd, Hd = 2000, 1560
    S, ox, oy = 4.6, 110, 210
    X = lambda x: ox + x * S
    Y = lambda y: oy + y * S
    b = [t(40, 50, "Hole 8, Midnight Pinball: how it's built (cm)", 30, INK, weight="bold"),
         t(40, 82, f"Two halves, each a plywood box {OUT_L / 2:g} × {OUT_W:g} outside: a 12 mm deck on five 8 cm ribs, side rails and an end panel "
                   f"standing on the floor. Grass top {SURF:g}; rails {P['rail_h']}.", 16, INK2),
         t(40, 106, "Bolted at the joint for play, split for transport. The bumpers, wedges, ramp, sign and grass all come off first.", 16, INK2),
         t(40, 150, "1. From above, grass off (deck shown pale; ribs and bolts underneath dashed)", 18, INK, weight="bold")]
    # frame and deck
    b.append(rect(X(-T), Y(-T), OUT_L * S, OUT_W * S, NAVY, NAVY_D, 1))
    b.append(rect(X(0), Y(0), L * S, W * S, PLY, PLY_D, 1))
    for xr in P["rib_x"]:
        b.append(rect(X(xr - T / 2), Y(0), T * S, W * S, "none", PLY_D, 1, 'stroke-dasharray="4 3"'))
        if xr not in (119.4, 120.6):
            b.append(t(X(xr), Y(W + T) + 16, f"{xr:g}", 10, INK3, "middle"))
    b.append(t(X(120), Y(W + T) + 16, "119.4 | 120.6", 10, INK3, "middle"))
    b.append(t(X(-T) - 8, Y(W + T) + 16, "ribs at x", 10, INK3, "end"))
    b.append(f'<line x1="{X(120):.1f}" y1="{Y(-T - 3):.1f}" x2="{X(120):.1f}" y2="{Y(W + T + 3):.1f}" stroke="{INK}" stroke-width="1.6"/>')
    for yb in P["bolts_y"]:
        b.append(f'<circle cx="{X(120):.1f}" cy="{Y(yb):.1f}" r="4" fill="{INK}"/>')
    b.append(t(X(120) - 8, Y(P["bolts_y"][0]) + 4, "3 × M6 × 40 through both joint ribs", 11, INK, "end"))
    # ramp footprint and pads, posts, wedges, cup
    x0, x1, y0, y1 = P["ramp"]
    b.append(rect(X(x0), Y(y0), (x1 - x0) * S, (y1 - y0) * S, "none", RAMP_D, 1.2, 'stroke-dasharray="6 4"'))
    for yf in P["formers_y"]:
        b.append(rect(X(x0), Y(y0 + yf - T / 2), (x1 - x0) * S, T * S, RAMP_C, RAMP_D, 0.6, 'opacity="0.6"'))
    for xp in P["pads_x"]:
        b.append(rect(X(xp - 3), Y(40 - 3.2), 6 * S, 6.4 * S, PLY_D, INK, 0.8))
    b.append(t(X(x0) + 4, Y(y0) - 6, "ramp footprint: four formers; two pads on the deck locate it", 11, RAMP_D))
    for i, (bx, by) in enumerate(P["bumpers"]):
        b.append(f'<circle cx="{X(bx):.1f}" cy="{Y(by):.1f}" r="{P["post_d"] / 2 * S:.1f}" fill="none" stroke="{BUMPER_COLS[i]}" stroke-width="2.4"/>')
        for dy in (-2.5, 2.5):
            b.append(f'<circle cx="{X(bx):.1f}" cy="{Y(by + dy):.1f}" r="1.8" fill="{INK}"/>')
    for xc, yr in P["wedges"]:
        s = 1 if yr == 0 else -1
        b2 = P["wedge_base"] / 2
        pts = [(xc - b2, yr), (xc + b2, yr), (xc, yr + s * P["wedge_in"])]
        b.append(f'<polygon points="{" ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in pts)}" fill="{YELLOW}" stroke="{YELLOW_D}" stroke-width="1" opacity="0.8"/>')
    b.append(f'<circle cx="{X(P["cup"][0]):.1f}" cy="{Y(40):.1f}" r="{P["bore"] / 2 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    b.append(t(X(P["cup"][0]), Y(40) + 4, "⌀11.1", 11, INK, "middle"))
    b.append(t(X(P["bumpers"][0][0]), Y(W) - 6, "each post: two screws up through the deck, ±2.5 from its centre", 11, INK2, "middle"))
    b.append(dim(X(-T), Y(-T) - 22, X(120), Y(-T) - 22, f"{OUT_L / 2:g} (tee half)", -10, INK2, size=12))
    b.append(dim(X(120), Y(-T) - 22, X(L + T), Y(-T) - 22, f"{OUT_L / 2:g} (cup half)", -10, INK2, size=12))
    b.append(dim(X(L + T) + 28, Y(-T), X(L + T) + 28, Y(W + T), f"{OUT_W:g}", -12, INK2, size=12))
    # ---------- cut across at the crest (x = 120), looking toward the cup ----------
    S3, FX, FZ = 6.2, 220, 960
    Xc = lambda y: FX + y * S3
    Zc = lambda z: FZ - z * S3
    b.append(t(40, 668, "2. Cut across the lane at the ramp's crest, looking toward the cup", 18, INK, weight="bold"))
    b.append(f'<line x1="{Xc(-12):.1f}" y1="{Zc(0):.1f}" x2="{Xc(W + 12):.1f}" y2="{Zc(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(rect(Xc(-T), Zc(P["rail_h"]), T * S3, P["rail_h"] * S3, NAVY, NAVY_D, 1))
    b.append(rect(Xc(W), Zc(P["rail_h"]), T * S3, P["rail_h"] * S3, NAVY, NAVY_D, 1))
    for xx in (Xc(-T), Xc(W)):
        b.append(rect(xx, Zc(P["rail_h"]) - 3, T * S3, 3, YELLOW, YELLOW_D, 0.6))
    b.append(rect(Xc(0), Zc(P["rib"]), W * S3, P["rib"] * S3, PLY, PLY_D, 1))
    b.append(t(Xc(W / 2), Zc(P["rib"] / 2) + 4, "joint rib 80 × 8 (bolted to its twin)", 12, INK2, "middle"))
    b.append(rect(Xc(0), Zc(DECK), W * S3, T * S3, PLY, PLY_D, 1))
    b.append(rect(Xc(0), Zc(SURF), y0 * S3, G * S3, GRASS, GRASS_D, 0.6))
    b.append(rect(Xc(y1), Zc(SURF), (W - y1) * S3, G * S3, GRASS, GRASS_D, 0.6))
    hc = ramp_h_deck(30)
    for yf in P["formers_y"]:
        b.append(rect(Xc(y0 + yf - T / 2), Zc(DECK + hc), T * S3, hc * S3, PLY, PLY_D, 1))
    b.append(rect(Xc(y0), Zc(DECK + hc + P["skin"]) - 1, (y1 - y0) * S3, max(P["skin"] * S3, 2), RAMP_D, RAMP_D, 0.5))
    pad_h = 2 * T
    b.append(rect(Xc(40 - 3.2), Zc(DECK + pad_h), 6.4 * S3, pad_h * S3, PLY_D, INK, 0.8))
    for idx in (4, 5):   # bumpers 5 and 6, the next ones toward the cup, seen behind the cut
        bx, by = P["bumpers"][idx]
        b.append(rect(Xc(by - P["post_d"] / 2), Zc(DECK + P["post_len"]), P["post_d"] * S3, P["post_len"] * S3, BUMPER_COLS[idx], INK3, 0.8, 'opacity="0.35"'))
    for (yy, lab) in ((14, "side route 28"), (66, "side route 28")):
        b.append(f'<circle cx="{Xc(yy):.1f}" cy="{Zc(SURF) - BALL / 2 * S3:.1f}" r="{BALL / 2 * S3:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
    b.append(f'<circle cx="{Xc(40):.1f}" cy="{Zc(DECK + hc + P["skin"]) - BALL / 2 * S3:.1f}" r="{BALL / 2 * S3:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
    b.append(dim(Xc(0), Zc(0) + 24, Xc(y0), Zc(0) + 24, f"{y0:g}", 12, INK2, size=12))
    b.append(dim(Xc(y0), Zc(0) + 24, Xc(y1), Zc(0) + 24, f"ramp {y1 - y0:g}", 12, INK2, size=12))
    b.append(dim(Xc(y1), Zc(0) + 24, Xc(W), Zc(0) + 24, f"{W - y1:g}", 12, INK2, size=12))
    xl = Xc(-T) - 30
    b.append(dim(xl, Zc(0), xl, Zc(P["rib"]), f"{P['rib']:g}", 13, INK2, size=11, side=-1))
    b.append(dim(xl, Zc(P["rib"]), xl, Zc(DECK), "1.2", 13, INK2, size=11, side=-1))
    b.append(dim(xl - 34, Zc(0), xl - 34, Zc(SURF), f"{SURF:g}", 13, INK, size=12, side=-1))
    b.append(dim(xl - 34, Zc(SURF), xl - 34, Zc(P["rail_h"]), f"{P['rail_h'] - SURF:g}", 13, INK, size=12, side=-1))
    xr_ = Xc(W + T) + 26
    b.append(dim(xr_, Zc(DECK), xr_, Zc(DECK + hc + P["skin"]), f"{hc + P['skin']:.2f}".rstrip("0"), -12, RAMP_D, size=11))
    b.append(t(Xc(40), Zc(DECK + hc) - 40, "1.5 mm polycarbonate skin on four formers", 11, RAMP_D, "middle"))
    # ramp profile table, right of the cut
    rx, ry = 1000, 700
    b.append(t(rx, ry, "3. The ramp's formers: height above the deck (cm)", 16, INK, weight="bold"))
    us = (0, 5, 10, 15, 20, 25, 30)
    for k, u in enumerate(us):
        b.append(t(rx + 150 + k * 62, ry + 30, f"{u}", 12, INK3, "middle"))
        b.append(t(rx + 150 + k * 62, ry + 52, f"{ramp_h_deck(u):.2f}", 13, INK, "middle", "bold"))
    b.append(t(rx, ry + 30, "from the end", 12, INK3))
    b.append(t(rx, ry + 52, "height", 12, INK3))
    b.append(t(rx, ry + 78, "Mirror after 30 (the crest); 60 long. Same numbers as Rev 08's workshop page, in cm.", 12, INK2))
    # a small true-scale former
    FU, FH = 8.0, 40.0                       # px per cm along, px per cm up (heights ×5, to read)
    fx0, fz0 = rx + 40, ry + 360
    b.append(rect(fx0, fz0 - 6 * FH, 60 * FU, 6 * FH, "none", INK3, 0.8, 'stroke-dasharray="4 3"'))
    pts = [(k * 1.0, ramp_h_deck(k * 1.0)) for k in range(61)]
    d = f"M{fx0:.1f},{fz0:.1f} " + " ".join(f"L{fx0 + u * FU:.1f},{fz0 - h * FH:.1f}" for u, h in pts) + f" L{fx0 + 60 * FU:.1f},{fz0:.1f} Z"
    b.append(f'<path d="{d}" fill="{PLY}" stroke="{PLY_D}" stroke-width="1.2"/>')
    for u in (0, 10, 20, 30, 40, 50, 60):
        b.append(f'<line x1="{fx0 + u * FU:.1f}" y1="{fz0:.1f}" x2="{fx0 + u * FU:.1f}" y2="{fz0 - ramp_h_deck(u) * FH:.1f}" stroke="{PLY_D}" stroke-width="0.6"/>')
    b.append(dim(fx0, fz0 + 18, fx0 + 60 * FU, fz0 + 18, "60", 12, INK2, size=12))
    b.append(t(fx0 + 30 * FU, fz0 - 6 * FH - 10, "one former in its 60 × 6 blank (dashed); heights drawn ×5 to read", 11, INK3, "middle"))
    # ---------- the steps ----------
    ny = 1080
    b.append(t(40, ny, "4. Building it (Rev 08's workshop pages, in cm)", 18, INK, weight="bold"))
    steps = [
        "1. Measure first: the plywood's thickness t and the finished grass g. Ends and sign = 80 + 2t; ribs = 10 − t − g. Rev 08 assumes t 1.2, g 0.8.",
        "2. Shop: sheets B7 and B8 (for-the-carpenter/hole-08-cutting.png), all rectangles. No holes at the shop. Keep E1's 10 cm trim for the ramp pads.",
        "3. Each half: glue and screw the deck onto five ribs (four 3.5 × 35 screws a rib at y 6, 28, 52, 74), the side rails onto the rib ends,",
        "   and the end panel onto the outer rib (five 3.5 × 20). The joint end has no panel: its rib sits flush with the deck edge.",
        "4. Clamp the two halves level, drill both joint ribs together at y 10, 40, 70, 4 above the floor: three M6 × 40 bolts, washers, locknuts.",
        "5. Mock-up before any hole: grass loose, bumpers as offcut pipe, the ramp taped. Play slow, firm and side-route putts (the plan sheet's checks).",
        "6. Then: the 11.1 cup bore (try it in scrap first), the turf cut-outs, the posts (two discs glued in the bottom, a cap on top, two screws",
        "   up through the deck), the wedges (seven triangles glued, tip rounded, two 4 × 40 screws through the rail) and the ramp (pads glued on the deck).",
        "7. Cup: 8 of pipe in the bore on a disc, a 0.3 soft pad: 6.5 deep (design rules: 6–6.8).",
        "8. Paint: navy rails, a yellow top edge, lightning bolts. The sign bolts outside the cup end with two removable bolts.",
        "9. Transport: posts, wedges, ramp, sign and grass off; unbolt; two halves 121.2 × 82.4 × 20, about the size of hole 2's modules.",
    ]
    for i, s in enumerate(steps):
        b.append(t(40, ny + 30 + i * 22, s, 13.5, INK2))
    b.append(t(40, ny + 30 + len(steps) * 22 + 24, f"Plywood: 2 sheets of 12 mm, B7 and B8 (S${2 * PRICES['12']:.2f}), added once to the holes 1–7 order. "
                                                     "Cutting: for-the-carpenter/hole-08-cutting.png.", 14, INK, weight="bold"))
    b.append(t(40, Hd - 20, "Claude's drawing of the Rev 08 package (18 Dec); for the team to check. Heights above the floor. Nothing tested.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 8: how it's built", b), Wd, Hd


# ------------------------------------------------------------------ 3. cutting diagram ----------------------------
def cutting_sheet():
    sc = 3.0
    Wd = int(40 + 244 * sc + 60 + 760)
    Hd = int(190 + 2 * (122 * sc + 52) + 60)
    b = [t(40, 56, "Hole 8, Midnight Pinball: cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, f"2 sheets of 12 mm plywood, 122 × 244 (S${2 * PRICES['12']:.2f} at Sing Mah Hup Kee's prices), called B7 and B8 in the "
                   f"Rev 08 order. Saw allowance {P['kerf']} between parts.", 16, INK2),
         t(40, 114, "Laid out exactly as Rev 08's pages 18–19 (in mm there). Every part is a rectangle; F, W and P are blanks shaped at home "
                    "after the mock-up.", 16, INK2)]
    cols = {"D": "#d9e6f2", "S": "#c9d3ea", "E": "#e3efd9", "F": "#bcd3f2", "W": "#fde9a8", "P": "#f4d9c6", "R": "#e4e7ea"}
    y0 = 140
    for name, lay, note in (("B7", B7_LAYOUT, "decks and side rails"), ("B8", B8_LAYOUT, "ends, sign, ribs and blanks")):
        b.append(t(40, y0 + 18, f"12 mm sheet {name} · {note}", 17, INK, weight="bold"))
        top = y0 + 30
        b.append(rect(40, top, 244 * sc, 122 * sc, "#f3f3f3", INK, 1.4, 'stroke-dasharray="0"'))
        for pid, lab, x, y, w, h, g in lay:
            b.append(rect(40 + x * sc, top + y * sc, w * sc, h * sc, cols[g], INK, 0.9))
            txt = f"{pid} {lab}" if w * sc > 140 else pid
            b.append(t(40 + (x + w / 2) * sc, top + (y + h / 2) * sc + 4, txt, 12.5 if h * sc > 30 else 10, INK, "middle",
                       "bold" if w * sc > 140 else "normal"))
        if name == "B8":
            b.append(t(40 + 166 * sc, top + 111.8 * sc + 4, "offcut 163.6 × 8: keep", 10, INK3, "middle"))
            b.append(t(40 + 236 * sc, top + 60 * sc, "keep", 10, INK3, "middle"))
        y0 = top + 122 * sc + 22
    tx, ty = 40 + 244 * sc + 50, 160
    b.append(t(tx, ty, "Parts (all 12 mm; mark each 8·ID)", 20, INK, weight="bold"))
    ty += 28
    for h_, dx in (("ID", 0), ("Part", 70), ("Size", 280), ("Qty", 380), ("Note", 420)):
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 6
    for pid, name, Lp, Wp, q, note in parts():
        ty += 21
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 70, ty, name, 13, INK))
        b.append(t(tx + 280, ty, f"{Lp:g} × {Wp:g}", 13, INK2))
        b.append(t(tx + 380, ty, f"{q}", 13, INK2))
        b.append(t(tx + 420, ty, note, 11.5, INK3))
    ty += 34
    b.append(t(tx, ty, "Before the shop cuts", 15, INK, weight="bold"))
    pre = ["B7 needs 240.8 × 121.2 usable after squaring. Measure the sheet's thickness: if it isn't 1.2,",
           "ends and sign become 80 + 2t and ribs 10 − t − grass (Rev 08's formula)",
           "If 8 cm is below the shop's narrowest rip, take the last 39.4 panel home whole"]
    for i, s in enumerate(pre):
        b.append(t(tx, ty + 22 + i * 19, s, 13, INK2))
    ty += 22 + len(pre) * 19 + 20
    b.append(t(tx, ty, "Also needed (not plywood)", 15, INK, weight="bold"))
    hw = ["≈ 150 of 110 mm uPVC: eight 15.8 posts and an 8 cup sleeve (from the course's 5.8 m length)",
          "One piece of 8 mm grass ≥ 242 × 82 (1 × 2 m pieces are too short: ask for a roll cut)",
          "Flexible polycarbonate 63 × 24 × 0.15 for the ramp's skin; check it bends to a 36.5 radius cold",
          "3 × M6 × 40 bolts, washers, locknuts; 3.5 × 35, 3.5 × 30, 3.5 × 20 and 4 × 40 screws; PVA; PVC-to-wood glue",
          "A 0.3 soft pad for the cup; a 111 mm hole saw (shared); edge sealer",
          "Paint: navy, yellow, four bright bumper colours; the skyline sign's graphics; removable tape"]
    for i, s in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, s, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 8 cutting", b), Wd, Hd


cut_sheets = cutting_sheet


def pack():
    """For make_cut_list.py: the two sheets as Rev 08 lays them out."""
    return [B7_LAYOUT, B8_LAYOUT]


def check():
    """Assertions that the Rev 08 numbers hang together; run on every build."""
    k = P["kerf"]
    for lay in (B7_LAYOUT, B8_LAYOUT):
        for pid, _, x, y, w, h, _ in lay:
            assert x + w <= 244 + 1e-6 and y + h <= 122 + 1e-6, pid
        for i, a in enumerate(lay):
            for c in lay[i + 1:]:
                ov = not (a[2] + a[4] + k - 1e-6 <= c[2] or c[2] + c[4] + k - 1e-6 <= a[2] or
                          a[3] + a[5] + k - 1e-6 <= c[3] or c[3] + c[5] + k - 1e-6 <= a[3])
                assert not ov, (a[0], c[0])
    assert len(B7_LAYOUT) == 6 and len(B8_LAYOUT) == 21
    assert 7 * 10 + 6 * k <= 74 and 10 * 11 + 9 * k <= 115 and 5 * 11 + 4 * k <= 58 and 4 * 6 + 3 * k <= 30
    assert abs(ramp_top(P["ramp"][0] + 1e-9) - SURF) < 0.01 and abs(ramp_top(120) - SURF - P["ramp_rise"]) < 0.01
    r = P["post_d"] / 2
    for i, (bx, by) in enumerate(P["bumpers"]):
        assert by - r >= BALL and W - by - r >= BALL, i + 1                         # a ball passes the rail
        assert bx + r < P["ramp"][0] or bx - r > P["ramp"][1], i + 1                # off the ramp
        for xc, yr in P["wedges"]:                                                  # clear of the wedges
            tip = (xc, yr + (P["wedge_in"] if yr == 0 else -P["wedge_in"]))
            for (ax, ay), (cx_, cy_) in (((xc - 10, yr), tip), (tip, (xc + 10, yr))):
                dx, dy = cx_ - ax, cy_ - ay
                s = max(0, min(1, ((bx - ax) * dx + (by - ay) * dy) / (dx * dx + dy * dy)))
                assert math.hypot(bx - ax - s * dx, by - ay - s * dy) - r > BALL, (i + 1, xc)
        for j, (cx2, cy2) in enumerate(P["bumpers"][i + 1:]):
            assert math.hypot(bx - cx2, by - cy2) - 2 * r > BALL
    for xr in P["rib_x"]:
        assert abs(xr - P["cup"][0]) > P["bore"] / 2 + T / 2
    assert 8 * P["post_len"] + P["sleeve"] <= 150
    for route in SIDE_ROUTES:                                                       # drawn routes pass the bumpers
        for (ax, ay), (cx_, cy_) in zip(route, route[1:]):
            for k in range(21):
                px, py = ax + (cx_ - ax) * k / 20, ay + (cy_ - ay) * k / 20
                for bx, by in P["bumpers"]:
                    assert math.hypot(px - bx, py - by) > r + BALL / 2, ("route", bx, by)


if __name__ == "__main__":
    check()
    lo, hi = straight_window()
    v_min, v_air, r_c = crest_speeds()
    print(f"hole 8: {OUT_L:g} x {OUT_W:g} outside; straight line clear {lo:.2f}..{hi:.2f} deg (cup ±{cup_window():.2f}); "
          f"ramp: over at {v_min:.2f} m/s, airborne above {v_air:.2f} m/s at the crest (R {r_c:.1f} cm)")
    for fn, base in ((plays_sheet, os.path.join(OUT, "plan")), (build_sheet, os.path.join(OUT, "build")),
                     (cutting_sheet, os.path.join(ROOT, "for-the-carpenter", "hole-08-cutting"))):
        svg, w, h = fn()
        render(svg, w, h, base)
