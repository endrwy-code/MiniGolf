#!/usr/bin/env python3
"""Draw Claude's first reading of hole 2 (Bike wheels), for the team member to correct.
Usage:  python3 tools/make_hole02_sheets.py
Writes: holes/hole-02-reading.svg and .png
Every size is a guess from the deck's slide 5 and its hand sketch (16 Dec). The numbers live in H2
below and must match holes/hole-02-bike-wheels.md section 2. Reuses the helpers in make_yard_sheets.py.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, LINE, GRASS, GRASS_D, WOOD, EST,  # noqa: E402
                              t, dim, render, wrap_svg)

# ---- hole 2, Claude's reading (cm) ----
# Along the lane: a = distance from the inside face of the tee-end rail.
# Across: c = distance from the inside face of the LEFT rail, as a player on the tee sees it.
H2 = {
    "lane_w": 90, "lane_l": 300, "rail_t": 1.2, "rail_h": 10, "base_t": 1.2,
    "tee_a": 30, "cup_a": 275, "cup_d": 10.8,
    "wheel_d": 30,        # a 12-inch kids' wheel with its tyre: about 30-32 across
    "wheel_t": 5.5,       # tyre width, about 2.125 in
    "cut_below": 3,       # the rim is cut 3 cm below the hub, so the hub stays whole
    "foot_w": 9, "foot_h": 3,
    "wheels": [           # (name, a of the wheel, c of its left end)
        ("W1", 80, 0), ("W2", 130, 30), ("W3", 180, 60), ("W4", 230, 0)],
    "ball_d": 4.27,
}
H2["chord"] = 2 * math.sqrt((H2["wheel_d"] / 2) ** 2 - H2["cut_below"] ** 2)   # width at the floor
H2["height"] = H2["wheel_d"] / 2 + H2["cut_below"]                               # height above the floor

SPOKE = "#7d8696"
TYRE = "#2b2f36"
FOOT = "#e0a64a"
ROUTE = "#2f6fa8"
NO = "#c0392b"


def top_view(x0, y0, s):
    """Plan view: the tee on the left, the cup on the right. s = px per cm."""
    L, W, rt = H2["lane_l"], H2["lane_w"], H2["rail_t"]
    X = lambda a: x0 + a * s          # along the lane
    Y = lambda c: y0 + c * s          # across (left rail at the top)
    out = []
    # standing room bands
    band = 50
    for (c0, lab) in ((-rt - band, "players stand here, outside the rail"), (W + rt, "players stand here, outside the rail")):
        out.append(f'<rect x="{X(0):.1f}" y="{Y(c0):.1f}" width="{L*s:.1f}" height="{band*s:.1f}" fill="#f1f3f6"/>')
        out.append(t(X(L / 2), Y(c0 + band / 2) + 5, lab, 13, INK3, "middle"))
    out.append(f'<rect x="{X(-rt-80):.1f}" y="{Y(-rt):.1f}" width="{78*s:.1f}" height="{(W+2*rt)*s:.1f}" fill="#f1f3f6"/>')
    out.append(t(X(-rt - 41), Y(W / 2) - 8, "the group", 13, INK3, "middle"))
    out.append(t(X(-rt - 41), Y(W / 2) + 9, "waits here", 13, INK3, "middle"))
    # rails and lane
    out.append(f'<rect x="{X(-rt):.1f}" y="{Y(-rt):.1f}" width="{(L+2*rt)*s:.1f}" height="{(W+2*rt)*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<rect x="{X(0):.1f}" y="{Y(0):.1f}" width="{L*s:.1f}" height="{W*s:.1f}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    # tee and cup
    out.append(f'<rect x="{X(H2["tee_a"])-14:.1f}" y="{Y(W/2)-14:.1f}" width="28" height="28" rx="4" fill="#3d8a33" stroke="#fff" stroke-width="1.5"/>')
    out.append(t(X(H2["tee_a"]), Y(W / 2) + 34, "tee", 13, INK, "middle", "bold"))
    out.append(f'<circle cx="{X(H2["cup_a"]):.1f}" cy="{Y(W/2):.1f}" r="{H2["cup_d"]/2*s:.1f}" fill="#1f2a1c" stroke="#fff" stroke-width="1.5"/>')
    out.append(t(X(H2["cup_a"]), Y(W / 2) + 32, "cup", 13, INK, "middle", "bold"))
    # the blocked straight line
    out.append(f'<line x1="{X(H2["tee_a"])+16:.1f}" y1="{Y(W/2):.1f}" x2="{X(130)-10:.1f}" y2="{Y(W/2):.1f}" stroke="{NO}" stroke-width="2" stroke-dasharray="6 5"/>')
    cx, cy = X(130) - 10, Y(W / 2)
    out.append(f'<path d="M{cx-7:.1f},{cy-7:.1f} L{cx+7:.1f},{cy+7:.1f} M{cx-7:.1f},{cy+7:.1f} L{cx+7:.1f},{cy-7:.1f}" stroke="{NO}" stroke-width="2.5"/>')
    # a 2-shot route
    p = [(H2["tee_a"], W / 2), (172, 19), (H2["cup_a"], W / 2)]
    pts = " ".join(f"{X(a):.1f},{Y(c):.1f}" for a, c in p)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{ROUTE}" stroke-width="2.2" stroke-dasharray="2 5" stroke-linecap="round"/>')
    out.append(f'<circle cx="{X(172):.1f}" cy="{Y(19):.1f}" r="{H2["ball_d"]/2*s:.1f}" fill="#fff" stroke="{ROUTE}" stroke-width="1.5"/>')
    # wheels: a thin bar (tyre) on a wider foot
    for (name, a, c) in H2["wheels"]:
        d, tw, fw = H2["chord"], H2["wheel_t"], H2["foot_w"]
        out.append(f'<rect x="{X(a-fw/2):.1f}" y="{Y(c):.1f}" width="{fw*s:.1f}" height="{d*s:.1f}" fill="{FOOT}" opacity="0.9"/>')
        out.append(f'<rect x="{X(a-tw/2):.1f}" y="{Y(c):.1f}" width="{tw*s:.1f}" height="{d*s:.1f}" rx="5" fill="{TYRE}"/>')
        out.append(t(X(a + fw / 2) + 6, Y(c + d / 2) + 5, name, 13, INK, "start", "bold"))
    # labels on the lane
    out.append(t(X(H2["tee_a"]) + 30, Y(W / 2) + 20, "no straight putt: W2 blocks it", 12, NO, "start"))
    out.append(t(X(172), Y(10), "a 2-shot route", 12, ROUTE, "middle", "bold"))
    # dimensions
    out.append(dim(X(0), Y(W + rt) + 60 * s, X(L), Y(W + rt) + 60 * s, f"{L} inside (guess)", 14, EST))
    out.append(dim(X(L + rt) + 20, Y(0), X(L + rt) + 20, Y(W), f"{W} inside (guess)", 16, EST, side=-1))
    for (a, lab) in ((H2["tee_a"], "30"), ):
        out.append(dim(X(0), Y(W) - 16, X(a), Y(W) - 16, lab, -11, INK2, size=11))
    out.append(dim(X(H2["cup_a"]), Y(W) - 16, X(L), Y(W) - 16, f"{L-H2['cup_a']}", -11, INK2, size=11))
    # wheel stations along the bottom rail
    prev = H2["tee_a"]
    for (name, a, c) in H2["wheels"] + [("cup", H2["cup_a"], 0)]:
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
    rim_r, hub_r = R - 4.5, 2.0
    cb, fh, fw = H2["cut_below"], H2["foot_h"], H2["chord"] + 2
    bt = H2["base_t"]
    out = []
    top = ybase - bt * s                               # top of the base (the playing surface)
    cx = x0 + (fw / 2) * s
    hub_y = top - cb * s                               # hub centre: cut_below above the surface
    # base and grass
    out.append(f'<rect x="{x0-60:.1f}" y="{top:.1f}" width="{(fw*s)+200:.1f}" height="{bt*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<line x1="{x0-60:.1f}" y1="{top:.1f}" x2="{x0+fw*s+140:.1f}" y2="{top:.1f}" stroke="{GRASS_D}" stroke-width="3"/>')
    out.append(t(x0 - 62, top + 8, "12 mm base", 11, INK3, "end"))
    # clip everything of the wheel below the surface
    out.append(f'<clipPath id="above"><rect x="{x0-100:.1f}" y="{top-400:.1f}" width="{fw*s+300:.1f}" height="400"/></clipPath>')
    g = [f'<g clip-path="url(#above)">']
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{R*s:.1f}" fill="none" stroke="{TYRE}" stroke-width="{3.6*s:.1f}"/>')
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{(rim_r+0.6)*s:.1f}" fill="none" stroke="#b8bec8" stroke-width="{1.2*s:.1f}"/>')
    n = 16
    for i in range(n):
        ang = 2 * math.pi * i / n
        # tangential lacing look: spoke leaves the hub at an offset angle
        h0 = ang + (0.5 if i % 2 else -0.5)
        hx, hy = cx + hub_r * s * math.cos(h0), hub_y - hub_r * s * math.sin(h0)
        rx, ry = cx + rim_r * s * math.cos(ang), hub_y - rim_r * s * math.sin(ang)
        if ry < top - 1 and hy < top + 1:
            g.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="{SPOKE}" stroke-width="1.4"/>')
    g.append(f'<circle cx="{cx:.1f}" cy="{hub_y:.1f}" r="{hub_r*s:.1f}" fill="#9aa2ad" stroke="{INK2}"/>')
    g.append('</g>')
    out += g
    # foot
    fx0, fx1 = cx - fw / 2 * s, cx + fw / 2 * s
    out.append(f'<path d="M{fx0-10:.1f},{top:.1f} L{fx0+6:.1f},{top-fh*s:.1f} L{fx1-6:.1f},{top-fh*s:.1f} L{fx1+10:.1f},{top:.1f} Z" fill="{FOOT}" stroke="#a8742a"/>')
    # ball and rail height
    bx = fx1 + 70
    br = H2["ball_d"] / 2 * s
    out.append(f'<circle cx="{bx:.1f}" cy="{top-br:.1f}" r="{br:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    out.append(t(bx, top - 2 * br - 8, "ball 4.3", 12, INK2, "middle"))
    ry = top - H2["rail_h"] * s
    out.append(f'<line x1="{x0-60:.1f}" y1="{ry:.1f}" x2="{fx1+130:.1f}" y2="{ry:.1f}" stroke="{INK3}" stroke-dasharray="4 4"/>')
    out.append(t(x0 - 62, ry + 4, "rail height, 10", 11, INK3, "end"))
    # dimensions
    out.append(dim(fx0 + 6 + (fw - H2["chord"]) / 2 * s - 6, top + 34, fx1 - 6 - (fw - H2["chord"]) / 2 * s + 6, top + 34,
                   f"≈ {H2['chord']:.0f} across at the floor", 14, INK2))
    out.append(dim(x0 - 30, top, x0 - 30, top - H2["height"] * s, f"≈ {H2['height']:.0f} tall", 14, INK2))
    # callouts
    lx = fx1 + 135
    notes = [
        (top - (H2["height"] - 1) * s, "12-inch kids' wheel, cut 3 cm below the hub"),
        (top - (H2["height"] - 4) * s, "(the hub stays whole; the lower spokes unscrew)"),
        (top - 7 * s, "spokes 2–4 cm apart: a 4.3 cm ball can't pass,"),
        (top - 4.8 * s, "so each wheel is a see-through wall"),
        (top - 0.8 * s, "3D-printed foot, screwed to the base"),
    ]
    for (yy, s_) in notes:
        out.append(t(lx, yy, s_, 12, INK, "start"))
    return out


def reading_sheet():
    w, h = 1400, 1250
    body = [
        t(50, 52, "Hole 2, Bike wheels: Claude's reading (16 Dec), to be corrected", 26, INK, "start", "bold"),
        t(50, 82, "Not a design. Drawn from the deck's slide 5 and its hand sketch so the team member can mark what's wrong. "
                  "Every size is a guess (orange). cm.", 14, INK2),
        t(50, 104, "Top view: tee on the left, cup on the right. Four half wheels zigzag, as on the hand sketch; "
                   "the slide's picture has three and leaves the middle open.", 14, INK2),
    ]
    s = 3.0
    body += top_view(300, 330, s)
    body.append(t(50, 850, "One wheel, seen from the tee (2.5× the scale above)", 17, INK, "start", "bold"))
    body += side_view(200, 1070, 7.5)
    body += [
        t(50, 1160, "How it plays (my reading): one player at a time plays until holed or capped. Shot 1 goes left of W2 (a window "
                    "about 10 wide); going right costs a stroke, as W3 is in the way. Shot 2 slips past W4 into the cup.", 13, INK2),
        t(50, 1182, "Good players take 2, most 3 (par 3); no straight ace. Players stand outside the rails: the centre line is "
                    "45 from either side. About 3–4 minutes for a group of four (estimate).", 13, INK2),
        t(50, 1214, "Questions for the team member are in holes/hole-02-bike-wheels.md §4. "
                    "Change a number in tools/make_hole02_sheets.py and re-run.", 13, INK3),
    ]
    return wrap_svg(w, h, "Hole 2 Bike wheels: Claude's reading", body), w, h


if __name__ == "__main__":
    svg, w, h = reading_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "hole-02-reading"))
    print(f"half wheel {H2['chord']:.1f} across x {H2['height']:.1f} tall")
