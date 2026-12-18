#!/usr/bin/env python3
"""Draw hole 7 (the bridge), round 1: Claude's reading of the team's slide, for the team to correct.

Usage:  python3 tools/make_hole07_sheet.py
Writes: holes/07-bridge/plan.svg and .png (from above, from the side, and a cross-section looking at a tower)

Every size lives in the H7 table below, in metres; the drawing labels them in cm.
Keep the numbers in step with holes/07-bridge/working-sheet.md. Reuses the drawing helpers in make_yard_sheets.py.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, LINE, GRASS, GRASS_D,
                              WOOD, STONE, EST, t, dim, render, wrap_svg)

METAL, METAL_D = "#aeb6bf", "#6b7480"
CABLE, LIGHT = "#4a4f57", "#f2b632"

# ---- hole 7, round 1 (metres). x along the hole from the tee's back rail; y across, 0 on the centre line ----
WATER, WATER_D = "#6b7380", "#3b424d"     # the drop under the bridge (no water since 18 Dec)
H7 = {
    "tee_len": 0.70, "tee_w": 0.80, "tee_x": 0.30,          # Brooklyn: the tee platform, tee spot 30 from the back rail
    "span": 1.80, "deck_w": 0.20,                             # the bridge deck: smooth metal on plywood, no rails
    "goal_len": 1.10, "goal_w": 0.80, "cup_after": 0.55,     # Manhattan: the goal platform; cup 55 past the bridge's end (80 wide, 18 Dec)
    "river_w": 0.80, "edge_t": 0.012,                         # the drop (18 Dec, no river): floor between two 12 mm side boards, one width with the platforms
    "top": 0.10, "grass": 0.008, "rail_h": 0.10, "rail_t": 0.012,
    "cup_d": 0.108, "sleeve": 0.064,
    # towers (Brooklyn style), standing on the platforms where the deck meets them
    "tw_w": 0.36, "tw_d": 0.12, "tw_h": 0.46,                 # width across, depth along the hole, height above the deck
    "arch_w": 0.075, "arch_h": 0.34, "pier_gap": 0.06,         # two pointed arches; the middle pier stops 6 cm above the deck
    "sag_to": 0.24,                                           # main cable's lowest point above the floor, mid-span
    "rod_h": 0.08,                                            # strings tie to a thin rod 8 above the deck, so they never act as rails
}
h = H7
h["deck_x0"] = h["tee_len"]
h["deck_x1"] = h["tee_len"] + h["span"]
h["length"] = h["deck_x1"] + h["goal_len"]
h["cup_x"] = h["deck_x1"] + h["cup_after"]
h["surf"] = h["top"] + h["grass"]                             # playing surface above the floor (grass top = metal top)
h["t1"] = (h["deck_x0"] - h["tw_d"], h["deck_x0"])            # Brooklyn tower, on the tee platform
h["t2"] = (h["deck_x1"], h["deck_x1"] + h["tw_d"])            # Manhattan tower, on the goal platform
h["pier"] = (h["tw_w"] - h["deck_w"]) / 2                     # outer piers stand beside the deck
h["mid_pier"] = h["deck_w"] - 2 * h["arch_w"]


def tolerance_deg(w=None):
    w = w or h["deck_w"]
    return math.degrees(math.atan(w / 2 / (h["deck_x1"] - h["tee_x"])))


def sheet():
    S = 250                                   # px per metre, top and side views
    OX = 120
    W = int(OX + h["length"] * S + 330)
    TOPY = 330                                # centre line of the top view
    SIDEY = 800                               # floor line of the side view
    FY = 1135                                 # floor line of the cross-section
    H = 1265
    X = lambda m: OX + m * S
    Yt = lambda m: TOPY + m * S
    Ys = lambda m: SIDEY - m * S
    half, rw = h["deck_w"] / 2, h["river_w"] / 2
    rt = h["rail_t"]
    b = [t(40, 44, "Hole 7, the bridge: the plan (round 2, 18 Dec: no river, one width 82.4, bridge 20)", 24, INK, weight="bold"),
         t(40, 70, "Putt from Brooklyn across a narrow bridge with no walls to the cup in Manhattan. Off line, the ball drops 10.8 to the floor between the side boards: +1, replay. "
                   "To scale; sizes in cm.", 14, INK2),
         t(40, 128, "From above", 17, INK, weight="bold")]

    # ---------------- top view ----------------
    # river and its edging
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Yt(-rw)}" width="{h["span"]*S}" height="{h["river_w"]*S}" fill="{WATER}"/>')
    for k in range(0):
        yy = -rw + 0.1 + k * 0.22
        b.append(f'<path d="M{X(h["deck_x0"]+0.08)},{Yt(yy)} q{0.1*S},{-6} {0.2*S},0 t{0.2*S},0 t{0.2*S},0 t{0.2*S},0 t{0.2*S},0 t{0.2*S},0 t{0.2*S},0 t{0.2*S},0" '
                 f'fill="none" stroke="#a9d2f2" stroke-width="1.2"/>')
    et = max(h["edge_t"] * S, 3)
    for sg in (-1, 1):
        b.append(f'<line x1="{X(h["deck_x0"])}" y1="{Yt(sg*rw)}" x2="{X(h["deck_x1"])}" y2="{Yt(sg*rw)}" stroke="#333" stroke-width="{et}"/>')
        b.append(f'<line x1="{X(h["deck_x0"])}" y1="{Yt(sg*h["tee_w"]/2)}" x2="{X(h["deck_x0"])}" y2="{Yt(sg*rw)}" stroke="#333" stroke-width="{et}"/>')
        b.append(f'<line x1="{X(h["deck_x1"])}" y1="{Yt(sg*h["goal_w"]/2)}" x2="{X(h["deck_x1"])}" y2="{Yt(sg*rw)}" stroke="#333" stroke-width="{et}"/>')
    # platforms
    b.append(f'<rect x="{X(0)}" y="{Yt(-h["tee_w"]/2)}" width="{h["tee_len"]*S}" height="{h["tee_w"]*S}" fill="{GRASS}"/>')
    b.append(f'<rect x="{X(h["deck_x1"])}" y="{Yt(-h["goal_w"]/2)}" width="{h["goal_len"]*S}" height="{h["goal_w"]*S}" fill="{GRASS}"/>')
    # deck
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Yt(-half)}" width="{h["span"]*S}" height="{h["deck_w"]*S}" fill="{METAL}" stroke="{METAL_D}" stroke-width="1.5"/>')
    for k in range(1, 9):
        xx = h["deck_x0"] + k * h["span"] / 9
        b.append(f'<line x1="{X(xx)}" y1="{Yt(-half)+3}" x2="{X(xx)}" y2="{Yt(half)-3}" stroke="#c9d0d7" stroke-width="1"/>')
    # rails (wood) round both platforms, open where the deck meets them (the tower piers close the rest)
    rs = rt * S
    def rail(x0, y0, x1, y1):
        b.append(f'<line x1="{X(x0)}" y1="{Yt(y0)}" x2="{X(x1)}" y2="{Yt(y1)}" stroke="{WOOD}" stroke-width="{max(rs,4)}" stroke-linecap="square"/>')
    tw2 = h["tw_w"] / 2
    rail(0, -h["tee_w"]/2, 0, h["tee_w"]/2)
    for sg in (-1, 1):
        rail(0, sg*h["tee_w"]/2, h["deck_x0"], sg*h["tee_w"]/2)
        rail(h["deck_x0"], sg*tw2, h["deck_x0"], sg*h["tee_w"]/2)
        rail(h["deck_x1"], sg*h["goal_w"]/2, h["length"], sg*h["goal_w"]/2)
        rail(h["deck_x1"], sg*tw2, h["deck_x1"], sg*h["goal_w"]/2)
    rail(h["length"], -h["goal_w"]/2, h["length"], h["goal_w"]/2)
    # towers from above: piers solid, arches open (the deck runs through), middle pier dashed (it's above the ball)
    for (x0, x1) in (h["t1"], h["t2"]):
        for sg in (-1, 1):
            y_in, y_out = sg * half, sg * tw2
            b.append(f'<rect x="{X(x0)}" y="{Yt(min(y_in,y_out))}" width="{(x1-x0)*S}" height="{h["pier"]*S}" fill="{STONE}" stroke="#7d7466" stroke-width="1.5"/>')
        b.append(f'<rect x="{X(x0)}" y="{Yt(-tw2)}" width="{(x1-x0)*S}" height="{h["tw_w"]*S}" fill="none" stroke="#7d7466" stroke-width="1.2" stroke-dasharray="4 3"/>')
        mp = h["mid_pier"] / 2
        b.append(f'<rect x="{X(x0)}" y="{Yt(-mp)}" width="{(x1-x0)*S}" height="{h["mid_pier"]*S}" fill="{STONE}" opacity="0.55" stroke="#7d7466" stroke-dasharray="3 2"/>')
    # cables over the deck edges
    for sg in (-1, 1):
        yc = sg * (half + 0.012)
        b.append(f'<line x1="{X(h["t1"][0]+h["tw_d"]/2)}" y1="{Yt(yc)}" x2="{X(h["t2"][0]+h["tw_d"]/2)}" y2="{Yt(yc)}" stroke="{CABLE}" stroke-width="1.5" stroke-dasharray="1 0"/>')
    # cup, tee, the line that stays on
    b.append(f'<circle cx="{X(h["cup_x"])}" cy="{Yt(0)}" r="{h["cup_d"]/2*S}" fill="#1d2433"/>')
    b.append(f'<circle cx="{X(h["tee_x"])}" cy="{Yt(0)}" r="5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    for sg in (-1, 1):
        b.append(f'<line x1="{X(h["tee_x"])}" y1="{Yt(0)}" x2="{X(h["deck_x1"])}" y2="{Yt(sg*half)}" stroke="#c0392b" stroke-width="1.3" stroke-dasharray="6 4"/>')
    b.append(f'<line x1="{X(h["tee_x"])+8}" y1="{Yt(0)}" x2="{X(h["cup_x"])-18}" y2="{Yt(0)}" stroke="white" stroke-width="2" stroke-dasharray="2 6" opacity="0.9"/>')
    # labels
    b.append(t(X(h["tee_len"]/2) - 4, Yt(-h["tee_w"]/2) - 12, "BROOKLYN (tee)", 13, GRASS_D, "middle", "bold"))
    b.append(t(X(h["deck_x1"] + h["goal_len"]/2), Yt(-h["goal_w"]/2) - 12, "MANHATTAN (cup)", 13, GRASS_D, "middle", "bold"))
    b.append(t(X(h["tee_x"]), Yt(0) + 24, "tee", 12, INK, "middle"))
    b.append(t(X(h["cup_x"]), Yt(0) + 30, "cup", 12, INK, "middle"))
    b.append(t(X((h["deck_x0"]+h["deck_x1"])/2), Yt(-rw) + 22, "THE DROP: the floor, 10.8 below the deck (dark felt optional)", 12, WATER_D, "middle", "bold"))
    b.append(t(X((h["deck_x0"]+h["deck_x1"])/2), Yt(rw) - 12, "side boards 12 mm, 20.8 tall, in line with the platform rails; a ball down here: +1, replay", 12, WATER_D, "middle"))
    b.append(t(X((h["deck_x0"]+h["deck_x1"])/2), Yt(half) + 40, "deck: painted plywood, NO rails", 12, INK, "middle", "bold"))
    b.append(t(X(h["deck_x1"]) - 6, Yt(-half) - 34,
               f"red dashes: the widest line that stays on the deck, ±{tolerance_deg():.1f}°", 11, "#c0392b", "end"))
    b.append(t(X(h["deck_x0"]) - 10, Yt(h["tee_w"]/2) + 22, "towers stand on the platforms;", 11, "#7d7466", "end"))
    b.append(t(X(h["deck_x0"]) - 10, Yt(h["tee_w"]/2) + 36, "middle pier dashed: above the ball", 11, "#7d7466", "end"))
    # dimensions (top view)
    yd = Yt(rw) + 40
    b.append(dim(X(0), yd, X(h["deck_x0"]), yd, f'{h["tee_len"]*100:.0f}'))
    b.append(dim(X(h["deck_x0"]), yd, X(h["deck_x1"]), yd, f'bridge {h["span"]*100:.0f}'))
    b.append(dim(X(h["deck_x1"]), yd, X(h["length"]), yd, f'{h["goal_len"]*100:.0f}'))
    b.append(dim(X(0), yd + 34, X(h["length"]), yd + 34, f'overall ≈ {h["length"]*100:.0f} × {(h["river_w"]+2*h["edge_t"])*100:.0f}'))
    xr = X(h["length"]) + 34
    b.append(dim(xr, Yt(-h["goal_w"]/2), xr, Yt(h["goal_w"]/2), f'{h["goal_w"]*100:.0f}', side=-1))
    xr2 = X(h["length"]) + 80
    b.append(dim(xr2, Yt(-rw), xr2, Yt(rw), f'drop {h["river_w"]*100:.0f}', side=-1))
    xl = X(0) - 34
    b.append(dim(xl, Yt(-h["tee_w"]/2), xl, Yt(h["tee_w"]/2), f'{h["tee_w"]*100:.0f}'))
    b.append(dim(X(h["deck_x0"]) + 30, Yt(-half), X(h["deck_x0"]) + 30, Yt(half), f'{h["deck_w"]*100:.0f}', size=11, off=12))
    b.append(dim(X(h["deck_x1"]), Yt(-0.30), X(h["cup_x"]), Yt(-0.30), f'{h["cup_after"]*100:.0f}', size=11))
    b.append(dim(X(0), Yt(0.25), X(h["tee_x"]), Yt(0.25), f'{h["tee_x"]*100:.0f}', size=11))

    # ---------------- side view ----------------
    b.append(t(40, Ys(0.62) - 10, "From the side", 17, INK, weight="bold"))
    b.append(f'<line x1="{X(-0.1)}" y1="{Ys(0)}" x2="{X(h["length"]+0.1)}" y2="{Ys(0)}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(-0.1), Ys(0) + 18, "floor", 11, INK2))
    # river felt and the far edging
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Ys(0.006)}" width="{h["span"]*S}" height="{0.006*S}" fill="{WATER_D}"/>')
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Ys(h["rail_h"])}" width="{h["span"]*S}" height="{h["rail_h"]*S}" fill="none" stroke="#666" stroke-dasharray="4 4"/>')
    # platforms
    for (x0, x1) in ((0, h["deck_x0"]), (h["deck_x1"], h["length"])):
        b.append(f'<rect x="{X(x0)}" y="{Ys(h["top"])}" width="{(x1-x0)*S}" height="{h["top"]*S}" fill="{WOOD}" stroke="#a8875a"/>')
        b.append(f'<rect x="{X(x0)}" y="{Ys(h["surf"])}" width="{(x1-x0)*S}" height="{h["grass"]*S}" fill="{GRASS}"/>')
    for xx in (0, h["length"] - rt):
        b.append(f'<rect x="{X(xx)}" y="{Ys(h["surf"]+h["rail_h"])}" width="{max(rt*S,3)}" height="{(h["rail_h"]+h["surf"])*S}" fill="{WOOD}" stroke="#a8875a"/>')
    # deck: a narrow plywood box with the metal on top; sides painted as a truss
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Ys(h["surf"])}" width="{h["span"]*S}" height="{h["surf"]*S}" fill="#e7d3b3" stroke="#a8875a"/>')
    n = 12
    pts = []
    for k in range(n + 1):
        xx = h["deck_x0"] + k * h["span"] / n
        pts.append(f'{X(xx):.1f},{Ys(h["surf"]-0.012 if k % 2 == 0 else 0.012):.1f}')
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#b59a73" stroke-width="1.5"/>')
    b.append(f'<rect x="{X(h["deck_x0"])}" y="{Ys(h["surf"])-2}" width="{h["span"]*S}" height="3" fill="{METAL_D}"/>')
    # cup sleeve
    b.append(f'<rect x="{X(h["cup_x"]-h["cup_d"]/2)}" y="{Ys(h["surf"])}" width="{h["cup_d"]*S}" height="{h["sleeve"]*S}" fill="white" stroke="{INK}" stroke-dasharray="3 2"/>')
    # towers
    for (x0, x1) in (h["t1"], h["t2"]):
        top = h["surf"] + h["tw_h"]
        b.append(f'<rect x="{X(x0)}" y="{Ys(top)}" width="{(x1-x0)*S}" height="{h["tw_h"]*S}" fill="{STONE}" stroke="#7d7466" stroke-width="1.5"/>')
        b.append(f'<rect x="{X(x0)-3}" y="{Ys(top)-4}" width="{(x1-x0)*S+6}" height="6" fill="#b3a993" stroke="#7d7466"/>')
    # cables: main cable sagging between the tower tops, suspenders and the Brooklyn diagonal stays
    xa = (h["t1"][0] + h["t1"][1]) / 2
    xb = (h["t2"][0] + h["t2"][1]) / 2
    ytop = h["surf"] + h["tw_h"] - 0.03
    ylow = h["sag_to"]
    cable = lambda x: ylow + (ytop - ylow) * ((x - (xa + xb) / 2) / ((xb - xa) / 2)) ** 2
    pts = [f'{X(xa + (xb-xa)*k/60):.1f},{Ys(cable(xa + (xb-xa)*k/60)):.1f}' for k in range(61)]
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CABLE}" stroke-width="2"/>')
    yrod = h["surf"] + h["rod_h"]
    b.append(f'<line x1="{X(h["t1"][1])}" y1="{Ys(yrod)}" x2="{X(h["t2"][0])}" y2="{Ys(yrod)}" stroke="{CABLE}" stroke-width="2"/>')
    for k in range(1, 14):
        xx = h["deck_x0"] + k * h["span"] / 14
        b.append(f'<line x1="{X(xx)}" y1="{Ys(cable(xx))}" x2="{X(xx)}" y2="{Ys(yrod)}" stroke="{CABLE}" stroke-width="0.8" opacity="0.7"/>')
    for d in (0.30, 0.50, 0.70):
        for (x_from, sg) in ((xa, 1), (xb, -1)):
            b.append(f'<line x1="{X(x_from)}" y1="{Ys(ytop)}" x2="{X(x_from + sg*d)}" y2="{Ys(yrod)}" stroke="{CABLE}" stroke-width="0.8" opacity="0.7"/>')
    b.append(t(X(h["deck_x0"]) + 6, Ys(0) + 34, f'thin rod {h["rod_h"]*100:.0f} above the deck on each side: the strings tie to it, clear of the ball', 11, INK2))
    for k in range(1, 30):
        xx = xa + (xb - xa) * k / 30
        b.append(f'<circle cx="{X(xx):.1f}" cy="{Ys(cable(xx)):.1f}" r="2.6" fill="{LIGHT}"/>')
    b.append(t(X((xa+xb)/2), Ys(0.42), "warm LED string along the main cables (battery)", 11, "#9a6b00", "middle"))
    # side-view dimensions
    b.append(dim(X(h["deck_x0"]) - 18, Ys(0), X(h["deck_x0"]) - 18, Ys(h["top"]), f'{h["top"]*100:.0f}', size=11, off=12))
    xt = X(h["t2"][1]) + 26
    b.append(dim(xt, Ys(h["surf"]), xt, Ys(h["surf"]+h["tw_h"]), f'{h["tw_h"]*100:.0f}', side=-1))
    b.append(t(X(h["t2"][1]) + 58, Ys(h["surf"] + h["tw_h"]/2) + 4, "tower above the deck", 11, INK2))
    b.append(t(X(h["cup_x"]), Ys(0) + 18, f'cup sleeve {h["sleeve"]*100:.1f} deep', 11, INK2, "middle"))
    b.append(t(X(h["deck_x0"]) + 6, Ys(0) + 18, "painted top flush with the grass top; deck sides painted as a truss", 11, INK2))

    # ---------------- cross-section, looking at the Manhattan tower ----------------
    S2 = 360
    FX = 300
    Xf = lambda m: FX + m * S2
    Yf = lambda m: FY - m * S2
    b.append(t(40, Yf(0.745), "Cut across the bridge, looking at the Manhattan tower", 17, INK, weight="bold"))
    b.append(f'<line x1="{Xf(-0.72)}" y1="{Yf(0)}" x2="{Xf(0.72)}" y2="{Yf(0)}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{Xf(-rw)}" y="{Yf(0.008)}" width="{h["river_w"]*S2}" height="{0.008*S2}" fill="{WATER_D}"/>')
    for sg in (-1, 1):
        b.append(f'<rect x="{Xf(sg*rw) - (4 if sg > 0 else 0)}" y="{Yf(h["rail_h"])}" width="4" height="{h["rail_h"]*S2}" fill="#333"/>')
    # goal platform behind (lighter) and its side rails
    gw = h["goal_w"] / 2
    b.append(f'<rect x="{Xf(-gw)}" y="{Yf(h["surf"])}" width="{h["goal_w"]*S2}" height="{h["surf"]*S2}" fill="{WOOD}" opacity="0.45" stroke="#a8875a"/>')
    for sg in (-1, 1):
        b.append(f'<rect x="{Xf(sg*gw) - (4 if sg > 0 else 0)}" y="{Yf(h["surf"]+h["rail_h"])}" width="4" height="{h["rail_h"]*S2}" fill="{WOOD}" opacity="0.7"/>')
    # tower with two pointed arches; the middle pier stops above the deck
    base = h["surf"]
    top = base + h["tw_h"]
    aw = h["arch_w"]
    apex = base + h["arch_h"]
    spring = apex - aw * math.sqrt(3) / 2
    pier_bot = base + h["pier_gap"]
    tw2 = h["tw_w"] / 2
    outer = f'M{Xf(-tw2)},{Yf(base)} L{Xf(-tw2)},{Yf(top)} L{Xf(tw2)},{Yf(top)} L{Xf(tw2)},{Yf(base)} Z'
    r = aw * S2
    a0, a1, m1, m2, a2, a3 = -half, -half + aw, -h["mid_pier"]/2, h["mid_pier"]/2, half - aw, half
    hole_path = (f'M{Xf(a0)},{Yf(base)} L{Xf(a0)},{Yf(spring)} A{r},{r} 0 0 1 {Xf((a0+m1)/2)},{Yf(apex)} '
                 f'A{r},{r} 0 0 1 {Xf(m1)},{Yf(spring)} L{Xf(m1)},{Yf(pier_bot)} L{Xf(m2)},{Yf(pier_bot)} L{Xf(m2)},{Yf(spring)} '
                 f'A{r},{r} 0 0 1 {Xf((m2+a3)/2)},{Yf(apex)} A{r},{r} 0 0 1 {Xf(a3)},{Yf(spring)} L{Xf(a3)},{Yf(base)} Z')
    b.append(f'<path d="{outer} {hole_path}" fill="{STONE}" fill-rule="evenodd" stroke="#7d7466" stroke-width="2"/>')
    b.append(f'<rect x="{Xf(-tw2)-6}" y="{Yf(top)-8}" width="{h["tw_w"]*S2+12}" height="10" fill="#b3a993" stroke="#7d7466"/>')
    for yy in (0.40, 0.30, 0.20):
        b.append(f'<line x1="{Xf(-tw2)}" y1="{Yf(base+yy)}" x2="{Xf(a0)}" y2="{Yf(base+yy)}" stroke="#a39a86"/>')
        b.append(f'<line x1="{Xf(a3)}" y1="{Yf(base+yy)}" x2="{Xf(tw2)}" y2="{Yf(base+yy)}" stroke="#a39a86"/>')
    # main cables at the tower top, stays down to the deck edges
    for sg in (-1, 1):
        b.append(f'<circle cx="{Xf(sg*(half+0.012))}" cy="{Yf(top-0.03)}" r="4" fill="{CABLE}"/>')
        b.append(f'<circle cx="{Xf(sg*(half+0.012))}" cy="{Yf(h["surf"]+h["rod_h"])}" r="3" fill="{CABLE}"/>')
    # deck in section (in front)
    b.append(f'<rect x="{Xf(-half)}" y="{Yf(h["surf"])}" width="{h["deck_w"]*S2}" height="{h["surf"]*S2}" fill="#e7d3b3" stroke="#a8875a" stroke-width="1.5"/>')
    b.append(f'<rect x="{Xf(-half)}" y="{Yf(h["surf"])-3}" width="{h["deck_w"]*S2}" height="4" fill="{METAL_D}"/>')
    for xx in (-half + 0.006, half - 0.006):
        b.append(f'<rect x="{Xf(xx)-2}" y="{Yf(h["surf"]-0.012)}" width="4" height="{(h["surf"]-0.012)*S2}" fill="#c9ac80"/>')
    # balls
    br = 0.02135 * S2
    b.append(f'<circle cx="{Xf(0)}" cy="{Yf(h["surf"])-br}" r="{br}" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    b.append(f'<circle cx="{Xf(half+0.09)}" cy="{Yf(0.008)-br}" r="{br}" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    b.append(f'<path d="M{Xf(half)},{Yf(h["surf"])-br} q{0.06*S2},{-8} {0.09*S2},{(h["surf"])*S2 - 10}" fill="none" stroke="{INK2}" stroke-dasharray="3 3" stroke-width="1.3"/>')
    # cross-section labels and dimensions
    b.append(dim(Xf(-half), Yf(0) + 26, Xf(half), Yf(0) + 26, f'deck {h["deck_w"]*100:.0f}', size=11))
    b.append(dim(Xf(-rw), Yf(0) + 58, Xf(rw), Yf(0) + 58, f'drop {h["river_w"]*100:.0f}', size=11))
    b.append(dim(Xf(-tw2), Yf(top) - 26, Xf(tw2), Yf(top) - 26, f'tower {h["tw_w"]*100:.0f}', size=11))
    b.append(dim(Xf(a2), Yf(apex) - 0, Xf(a3), Yf(apex) - 0, f'{aw*100:.0f}', size=10, off=-10))
    b.append(dim(Xf(-tw2) - 22, Yf(base), Xf(-tw2) - 22, Yf(top), f'{h["tw_h"]*100:.0f}', size=11))
    b.append(dim(Xf(0.33), Yf(base), Xf(0.33), Yf(pier_bot), f'{h["pier_gap"]*100:.0f}', size=10, off=10, side=-1))
    b.append(f'<line x1="{Xf(0.03)}" y1="{Yf(pier_bot)+2}" x2="{Xf(0.30)}" y2="{Yf(pier_bot)+2}" stroke="{INK3}" stroke-dasharray="2 3"/>')
    b.append(t(Xf(0.23), Yf(0.31), "off the edge, the ball", 11, WATER_D))
    b.append(t(Xf(0.23), Yf(0.31) + 15, "drops 10.8 to the floor", 11, WATER_D))

    # notes on the right
    NX = 610
    ny = Yf(0.62)
    notes = [
        ("The hole as decided (17–18 Dec)", True),
        ("• The shot is about LINE, not pace: stay on a narrow bridge with no walls.", False),
        (f"• Deck {h['deck_w']*100:.0f} wide: the line that stays on is ±{tolerance_deg():.1f}° from the tee.", False),
        (f"   20 wide ±{tolerance_deg(0.20):.1f}°, 30 wide ±{tolerance_deg(0.30):.1f}°, 40 wide ±{tolerance_deg(0.40):.1f}°. Team, 18 Dec: keep 20 (plays hard).", False),
        ("• One width, 82.4 outside, end to end: players stand on the room floor,", False),
        ("   and a ball on the bridge is ≈ 41 from the side (reach ≈ 60).", False),
        ("• Ball: 42.7 mm (the team's Decathlon balls, checked 18 Dec).", False),
        ("• Off the bridge: +1 stroke and replay from where you played (hole 1's rule).", False),
        ("• Brooklyn Bridge, not Golden Gate: the Golden Gate is in San Francisco.", False),
        ("• The towers in proportion to the deck, from the real bridge's sizes:", False),
        (f"   {h['tw_w']*100:.0f} wide, {h['tw_h']*100:.0f} above the deck; two pointed arches {h['arch_w']*100:.0f} wide.", False),
        ("   The real middle pier stands on the roadway; ours stops 6 above it.", False),
        ("• Everything else reuses hole 1: plywood boxes 10 high, 12 mm tops,", False),
        ("   8 mm grass, two side boards, a sleeved cup.", False),
        ("• Strings tie to a rod 8 above the deck: tied to the deck edge, they'd be rails.", False),
        ("• No backstays: the real cables run on to anchors on land; here they would", False),
        ("   cross the tee, so they end at the towers.", False),
    ]
    for (s, bold) in notes:
        ind = 14 if s.startswith("   ") else 0
        b.append(t(NX + ind, ny, s.strip(), 14 if bold else 12.5, INK if bold else INK2, weight="bold" if bold else "normal"))
        ny += 26 if bold else 21
    return wrap_svg(W, H, "Hole 7, the bridge: the plan", b), W, H


if __name__ == "__main__":
    svg, w, hh = sheet()
    render(svg, w, hh, os.path.join(ROOT, "holes", "07-bridge", "plan"))
    print(f"hole 7: {h['length']*100:.0f} x {(h['river_w']+2*h['edge_t'])*100:.0f} cm; deck {h['deck_w']*100:.0f} x {h['span']*100:.0f}; "
          f"line tolerance ±{tolerance_deg():.1f}°; tower {h['tw_w']*100:.0f} x {h['tw_d']*100:.0f} x {h['tw_h']*100:.0f}")
