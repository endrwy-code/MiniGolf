#!/usr/bin/env python3
"""Draw hole 2 (Bike wheels), version 2: the team member's answers of 16 Dec plus Claude's proposed sizes.
Usage:  python3 tools/make_hole02_sheets.py
Writes: holes/hole-02-plan.svg and .png
The numbers live in H2 below and must match holes/hole-02-bike-wheels.md section 6. Settled by the team member
(16 Dec): four half wheels, facing the player, the ball always goes round them, medium difficulty. Claude's
proposal, not yet confirmed: the lane size, 16-inch wheels and where each one stands.
Reuses the drawing helpers in make_yard_sheets.py. PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, LINE, GRASS, GRASS_D, WOOD, EST,  # noqa: E402
                              t, dim, render, wrap_svg)

# ---- hole 2, version 2 (cm) ----
# Along the lane: a = distance from the inside face of the tee-end rail.
# Across: c = distance from the inside face of the LEFT rail, as a player on the tee sees it.
SHEET = 122.0                     # a plywood sheet is 122 x 244
H2 = {
    "rail_t": 1.2, "rail_h": 10, "base_t": 1.2,
    "base_w": SHEET, "base_l": 4 * SHEET,          # four 122 x 122 squares, i.e. two sheets end to end
    "tee_a": 35, "cup_a": 440, "cup_d": 10.8,
    "wheel_d": 40,        # a 16-inch kids' wheel with its tyre: about 39-41 across
    "wheel_t": 5.0,       # tyre width, about 1.75-2.125 in
    "cut_below": 3,       # the rim is cut 3 cm below the hub, so the hub stays whole
    "foot_w": 10, "foot_h": 3,
    "wheels": [           # (name, a of the wheel, where it stands: left / centre / right)
        ("W1", 115, "left"), ("W2", 195, "centre"), ("W3", 275, "right"), ("W4", 355, "left")],
    "ball_d": 4.27,
}
H2["lane_w"] = H2["base_w"] - 2 * H2["rail_t"]          # rails sit on top of the base
H2["lane_l"] = H2["base_l"] - 2 * H2["rail_t"]
H2["chord"] = 2 * math.sqrt((H2["wheel_d"] / 2) ** 2 - H2["cut_below"] ** 2)   # width at the floor
H2["height"] = H2["wheel_d"] / 2 + H2["cut_below"]                               # height above the floor


def wheel_span(pos):
    W, d = H2["lane_w"], H2["chord"]
    return {"left": (0, d), "right": (W - d, W), "centre": ((W - d) / 2, (W + d) / 2)}[pos]


SPOKE = "#7d8696"
TYRE = "#2b2f36"
FOOT = "#e0a64a"
ROUTE = "#2f6fa8"
ROUTE2 = "#8e44ad"
NO = "#c0392b"


def top_view(x0, y0, s):
    """Plan view: the tee on the left, the cup on the right. s = px per cm."""
    L, W, rt = H2["lane_l"], H2["lane_w"], H2["rail_t"]
    X = lambda a: x0 + a * s          # along the lane
    Y = lambda c: y0 + c * s          # across (left rail at the top)
    out = []
    band = 50
    for c0 in (-rt - band, W + rt):
        out.append(f'<rect x="{X(0):.1f}" y="{Y(c0):.1f}" width="{L*s:.1f}" height="{band*s:.1f}" fill="#f1f3f6"/>')
    out.append(t(X(L / 2), Y(-rt - band / 2) + 5, "players stand here, outside the rail", 13, INK3, "middle"))
    out.append(t(X(L / 2), Y(W + rt + 38), "players stand here, outside the rail", 13, INK3, "middle"))
    out.append(f'<rect x="{X(-rt-80):.1f}" y="{Y(-rt):.1f}" width="{78*s:.1f}" height="{(W+2*rt)*s:.1f}" fill="#f1f3f6"/>')
    out.append(t(X(-rt - 41), Y(W / 2) - 8, "the group", 13, INK3, "middle"))
    out.append(t(X(-rt - 41), Y(W / 2) + 9, "waits here", 13, INK3, "middle"))
    # rails and lane
    out.append(f'<rect x="{X(-rt):.1f}" y="{Y(-rt):.1f}" width="{(L+2*rt)*s:.1f}" height="{(W+2*rt)*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<rect x="{X(0):.1f}" y="{Y(0):.1f}" width="{L*s:.1f}" height="{W*s:.1f}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    # plywood joints under the grass
    for k in (1, 2, 3):
        a = -rt + k * SHEET
        out.append(f'<line x1="{X(a):.1f}" y1="{Y(0):.1f}" x2="{X(a):.1f}" y2="{Y(W):.1f}" stroke="#ffffff" stroke-opacity="0.55" stroke-dasharray="3 5"/>')
    # tee and cup
    out.append(f'<rect x="{X(H2["tee_a"])-14:.1f}" y="{Y(W/2)-14:.1f}" width="28" height="28" rx="4" fill="#3d8a33" stroke="#fff" stroke-width="1.5"/>')
    out.append(t(X(H2["tee_a"]), Y(W / 2) + 34, "tee", 13, INK, "middle", "bold"))
    out.append(f'<circle cx="{X(H2["cup_a"]):.1f}" cy="{Y(W/2):.1f}" r="{H2["cup_d"]/2*s:.1f}" fill="#1f2a1c" stroke="#fff" stroke-width="1.5"/>')
    out.append(t(X(H2["cup_a"]), Y(W / 2) + 30, "cup", 13, INK, "middle", "bold"))
    # the blocked straight line
    w2a = H2["wheels"][1][1]
    out.append(f'<line x1="{X(H2["tee_a"])+16:.1f}" y1="{Y(W/2):.1f}" x2="{X(w2a)-10:.1f}" y2="{Y(W/2):.1f}" stroke="{NO}" stroke-width="2" stroke-dasharray="6 5"/>')
    cx, cy = X(w2a) - 10, Y(W / 2)
    out.append(f'<path d="M{cx-7:.1f},{cy-7:.1f} L{cx+7:.1f},{cy+7:.1f} M{cx-7:.1f},{cy+7:.1f} L{cx+7:.1f},{cy-7:.1f}" stroke="{NO}" stroke-width="2.5"/>')
    out.append(t(X(110), Y(W / 2) - 8, "no straight putt", 12, NO, "start"))
    # route A: one-rail bank off the right rail (26 degrees), stops in the middle, then a short putt
    r = H2["ball_d"] / 2
    ang = math.radians(26)
    tee = (H2["tee_a"], W / 2)
    hit_a = tee[0] + (W - r - tee[1]) / math.tan(ang)
    stop_a = 300
    stop_c = (W - r) - math.tan(ang) * (stop_a - hit_a)
    pts = [tee, (hit_a, W - r), (stop_a, stop_c)]
    out.append('<polyline points="' + " ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in pts)
               + f'" fill="none" stroke="{ROUTE}" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/>')
    out.append(f'<line x1="{X(stop_a):.1f}" y1="{Y(stop_c):.1f}" x2="{X(H2["cup_a"]):.1f}" y2="{Y(W/2):.1f}" stroke="{ROUTE}" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/>')
    out.append(f'<circle cx="{X(stop_a):.1f}" cy="{Y(stop_c):.1f}" r="{r*s+1:.1f}" fill="#fff" stroke="{ROUTE}" stroke-width="1.5"/>')
    out.append(t(X(300), Y(W - 8), "A: bank off the right rail (window ≈ 6°)", 12, ROUTE, "start", "bold"))
    out.append(t(X(stop_a) + 10, Y(stop_c) - 10, "then a short putt", 12, ROUTE, "start"))
    # route B: the left thread, no rail (-10 degrees); W4 then guards the cup
    ang = math.radians(-10)
    stop_a = 290
    stop_c = tee[1] + math.tan(ang) * (stop_a - tee[0])
    out.append(f'<line x1="{X(tee[0]):.1f}" y1="{Y(tee[1]):.1f}" x2="{X(stop_a):.1f}" y2="{Y(stop_c):.1f}" stroke="{ROUTE2}" stroke-width="2.2" stroke-dasharray="7 4"/>')
    out.append(f'<circle cx="{X(stop_a):.1f}" cy="{Y(stop_c):.1f}" r="{r*s+1:.1f}" fill="#fff" stroke="{ROUTE2}" stroke-width="1.5"/>')
    out.append(t(X(140), Y(9), "B: thread left of W2 (≈ 10 wide)", 12, ROUTE2, "start", "bold"))
    # wheels: a thin bar (tyre) on a wider foot
    for (name, a, pos) in H2["wheels"]:
        c0, c1 = wheel_span(pos)
        tw, fw = H2["wheel_t"], H2["foot_w"]
        out.append(f'<rect x="{X(a-fw/2):.1f}" y="{Y(c0):.1f}" width="{fw*s:.1f}" height="{(c1-c0)*s:.1f}" fill="{FOOT}" opacity="0.9"/>')
        out.append(f'<rect x="{X(a-tw/2):.1f}" y="{Y(c0):.1f}" width="{tw*s:.1f}" height="{(c1-c0)*s:.1f}" rx="5" fill="{TYRE}"/>')
        out.append(t(X(a + fw / 2) + 6, Y((c0 + c1) / 2) + 5, name, 13, INK, "start", "bold"))
    # dimensions
    out.append(dim(X(-rt), Y(W + rt) + 62 * s, X(L + rt), Y(W + rt) + 62 * s,
                   f"{H2['base_l']:.0f} outside: two 12 mm sheets end to end ({L:.0f} inside)", 14, EST))
    out.append(dim(X(L + rt) + 20, Y(-rt), X(L + rt) + 20, Y(W + rt), f"{H2['base_w']:.0f} outside ({W:.0f} inside)", 16, EST, side=-1))
    out.append(dim(X(0), Y(W) - 16, X(H2["tee_a"]), Y(W) - 16, f"{H2['tee_a']}", -11, INK2, size=11))
    out.append(dim(X(H2["cup_a"]), Y(W) - 16, X(L), Y(W) - 16, f"{L-H2['cup_a']:.0f}", -11, INK2, size=11))
    prev = H2["tee_a"]
    for (name, a, pos) in H2["wheels"] + [("cup", H2["cup_a"], "")]:
        out.append(dim(X(prev), Y(W + rt) + 12 * s, X(a), Y(W + rt) + 12 * s, f"{a-prev}", 12, INK2, size=11))
        prev = a
    out.append(t(X(H2["tee_a"]) - 8, Y(W + rt) + 12 * s + 4, "tee to each wheel, then the cup", 11, INK3, "end"))
    # end labels
    ey = Y(-rt) - band * s - 26
    out.append(t(X(-rt - 41), ey, "TEE END", 13, INK2, "middle", "bold"))
    out.append(t(X(-rt - 41), ey + 15, "(stage side on the deck's plan)", 11, INK3, "middle"))
    out.append(t(X(L + rt), ey, "CUP END →", 13, INK2, "end", "bold"))
    out.append(t(X(L + rt), ey + 15, "(toward the entrance)", 11, INK3, "end"))
    return out


def side_view(x0, ybase, s):
    """One half wheel seen from the tee, standing on its printed foot. ybase = floor line in px."""
    R = H2["wheel_d"] / 2
    rim_r, hub_r = R - 4.5, 2.2
    cb, fh, fw = H2["cut_below"], H2["foot_h"], H2["chord"] + 2
    bt = H2["base_t"]
    out = []
    top = ybase - bt * s                               # top of the base (the playing surface)
    cx = x0 + (fw / 2) * s
    hub_y = top - cb * s                               # hub centre: cut_below above the surface
    out.append(f'<rect x="{x0-60:.1f}" y="{top:.1f}" width="{(fw*s)+200:.1f}" height="{bt*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<line x1="{x0-60:.1f}" y1="{top:.1f}" x2="{x0+fw*s+140:.1f}" y2="{top:.1f}" stroke="{GRASS_D}" stroke-width="3"/>')
    out.append(t(x0 - 62, top + 8, "12 mm base", 11, INK3, "end"))
    out.append(f'<clipPath id="above"><rect x="{x0-100:.1f}" y="{top-400:.1f}" width="{fw*s+300:.1f}" height="400"/></clipPath>')
    g = ['<g clip-path="url(#above)">']
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{(R-1.8)*s:.1f}" fill="none" stroke="{TYRE}" stroke-width="{3.6*s:.1f}"/>')
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{(rim_r+0.6)*s:.1f}" fill="none" stroke="#b8bec8" stroke-width="{1.2*s:.1f}"/>')
    n = 20
    for i in range(n):
        ang = 2 * math.pi * i / n
        h0 = ang + (0.5 if i % 2 else -0.5)
        hx, hy = cx + hub_r * s * math.cos(h0), hub_y - hub_r * s * math.sin(h0)
        rx, ry = cx + rim_r * s * math.cos(ang), hub_y - rim_r * s * math.sin(ang)
        if ry < top - 1 and hy < top + 1:
            g.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="{SPOKE}" stroke-width="1.4"/>')
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{hub_r*s:.1f}" fill="#9aa2ad" stroke="{INK2}"/>')
    g.append('</g>')
    out += g
    fx0, fx1 = cx - fw / 2 * s, cx + fw / 2 * s
    out.append(f'<path d="M{fx0-10:.1f},{top:.1f} L{fx0+6:.1f},{top-fh*s:.1f} L{fx1-6:.1f},{top-fh*s:.1f} L{fx1+10:.1f},{top:.1f} Z" fill="{FOOT}" stroke="#a8742a"/>')
    bx = fx1 + 70
    br = H2["ball_d"] / 2 * s
    out.append(f'<circle cx="{bx:.1f}" cy="{top-br:.1f}" r="{br:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    out.append(t(bx, top - 2 * br - 8, "ball 4.3", 12, INK2, "middle"))
    ry = top - H2["rail_h"] * s
    out.append(f'<line x1="{x0-60:.1f}" y1="{ry:.1f}" x2="{fx1+130:.1f}" y2="{ry:.1f}" stroke="{INK3}" stroke-dasharray="4 4"/>')
    out.append(t(x0 - 62, ry + 4, "rail height, 10", 11, INK3, "end"))
    out.append(dim(fx0 + 6 + (fw - H2["chord"]) / 2 * s - 6, top + 34, fx1 - 6 - (fw - H2["chord"]) / 2 * s + 6, top + 34,
                   f"≈ {H2['chord']:.0f} across at the floor", 14, INK2))
    out.append(dim(x0 - 30, top, x0 - 30, top - H2["height"] * s, f"≈ {H2['height']:.0f} tall", 14, INK2))
    lx = fx1 + 135
    notes = [
        (top - (H2["height"] - 1) * s, "16-inch kids' wheel, cut 3 cm below the hub"),
        (top - (H2["height"] - 3.5) * s, "(the hub stays whole; the lower spokes unscrew)"),
        (top - 7.5 * s, "spokes 2–4 cm apart: a 4.3 cm ball can't pass,"),
        (top - 5.3 * s, "so each wheel is a see-through wall"),
        (top - 1.0 * s, "3D-printed foot, screwed to the base (in parts: it's longer than the printer's bed)"),
    ]
    for (yy, s_) in notes:
        out.append(t(lx, yy, s_, 12, INK, "start"))
    return out


def plan_sheet():
    w, h = 1650, 1300
    body = [
        t(50, 52, "Hole 2, Bike wheels: version 2 (16 Dec), after the team member's answers", 26, INK, "start", "bold"),
        t(50, 82, "Settled by the team member: four half wheels, facing the player; the ball always goes round them; medium. "
                  "Claude's proposal (orange): the size, 16-inch wheels, where each wheel stands. cm.", 14, INK2),
        t(50, 104, "A lane one plywood sheet wide, like Kulnari's first hole: players stand off it, but it isn't miniature. "
                   "Nowhere is more than ≈ 60 from a rail. White dashes: plywood joints under the grass.", 14, INK2),
    ]
    body += top_view(330, 330, 2.4)
    body.append(t(50, 850, "One wheel, seen from the tee (2.7× the scale above)", 17, INK, "start", "bold"))
    body += side_view(200, 1090, 6.5)
    body += [
        t(50, 1196, "How it plays: one player at a time. W2 blocks the straight putt. A: bank off the right rail past W2 and "
                    "W3 and stop in the middle, then a short putt (a 2). B: thread left of W2; W4 then guards the cup (often a 3).", 13, INK2),
        t(50, 1218, "Too hard after the bank and the ball runs on into W4. Par 3, good players 2; no realistic hole-in-one "
                    "(the only line found needs five rail bounces). About 3–4 minutes for a group of four (estimate).", 13, INK2),
        t(50, 1250, "Details and sourcing: holes/hole-02-bike-wheels.md §6. Change a number in tools/make_hole02_sheets.py and re-run.",
          13, INK3),
    ]
    return wrap_svg(w, h, "Hole 2 Bike wheels: version 2", body), w, h


if __name__ == "__main__":
    svg, w, h = plan_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "hole-02-plan"))
    spans = ", ".join(f"{n} {wheel_span(p)[0]:.1f}-{wheel_span(p)[1]:.1f}" for n, a, p in H2["wheels"])
    print(f"lane {H2['lane_w']:.1f} x {H2['lane_l']:.1f} inside; half wheel {H2['chord']:.1f} x {H2['height']:.1f}; {spans}")
