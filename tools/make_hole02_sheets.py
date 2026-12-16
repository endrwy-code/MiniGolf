#!/usr/bin/env python3
"""Draw hole 2 (Bike wheels), version 3: whole wheels standing in slots through the deck (team member, 16 Dec round 3).
Usage:  python3 tools/make_hole02_sheets.py
Writes: holes/02-bike-wheels/plan.svg and .png, for-the-carpenter/hole-02-cutting.svg and .png (plywood cutting diagram, cm)
The numbers live in H2 below and must match holes/02-bike-wheels/working-sheet.md section 8. Settled by the team member
(16 Dec): four 16-inch wheels facing the player, the ball always goes round them, medium difficulty, bought on Shopee,
whole wheels dropped through slots in the deck with about a quarter below the surface. Claude's proposal, not yet
confirmed: the 10 cm deck, the lane size and where each wheel stands.
Reuses the drawing helpers in make_yard_sheets.py. PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, PAPER, LINE, GRASS, GRASS_D, WOOD, EST,  # noqa: E402
                              KERF, PRICES, t, dim, render, wrap_svg)

# ---- hole 2, version 2 (cm) ----
# Along the lane: a = distance from the inside face of the tee-end rail.
# Across: c = distance from the inside face of the LEFT rail, as a player on the tee sees it.
SHEET = 122.0                     # a plywood sheet is 122 x 244
MOD_L = (244 - KERF) / 2          # a sheet cut once across: two module tops, 122 wide x 121.85 along the lane
H2 = {
    "rail_t": 1.2, "rail_h": 10, "base_t": 1.2,
    "base_w": SHEET, "base_l": 4 * MOD_L,          # four modules, each a half sheet, i.e. two sheets end to end
    "rib_h": 8.8,         # the deck stands on 8.8 cm ribs: surface 10 above the floor (as hole 1's island)
    # left faces of the two inner ribs in each module, from the left outer edge (edge ribs are flush). Placed per module
    # so no rib crosses a wheel under the deck (module 4: clear of the cup sleeve)
    "inner_ribs": [(52.0, 88.0), (30.0, 91.0), (46.0, 76.0), (40.0, 80.8)],
    "plate": (20, 8),     # splice plates across each module joint, on the outside of the side rails
    "tee_a": 35, "cup_a": 440, "cup_d": 10.8,
    "wheel_d": 41.3,      # a 16 x 2.125 wheel: 30.5 bead seat + 2 x 5.4 tyre. Measure the real ones
    "rim_d": 30.5,
    "wheel_t": 5.4,       # tyre width, 2.125 in
    "rail_gap": 0.5,      # a rail wheel's widest point (hub height) clears the rail by this
    "slot_w": 6.0,        # slot across the deck for each wheel: tyre 5.4 + play
    "guide_l": 34.0,      # two guide strips under the top, one each side of each slot, hold the wheel upright
    "wheels": [           # (name, a of the wheel, where it stands: left / centre / right)
        ("W1", 112, "left"), ("W2", 195, "centre"), ("W3", 275, "right"), ("W4", 355, "left")],
    "ball_d": 4.27,
}
H2["lane_w"] = H2["base_w"] - 2 * H2["rail_t"]          # rails sit on top of the base
H2["lane_l"] = H2["base_l"] - 2 * H2["rail_t"]
H2["deck_h"] = H2["base_t"] + H2["rib_h"]               # the wheel stands on the floor, so this much is below the surface
R_ = H2["wheel_d"] / 2


def chord_at(h):
    """Width of the wheel at height h above the floor (the wheel stands on the floor)."""
    return 2 * math.sqrt(max(R_ ** 2 - (R_ - h) ** 2, 0))


H2["sunk_frac"] = H2["deck_h"] / H2["wheel_d"]
H2["chord"] = chord_at(H2["deck_h"])                       # width where it comes through the grass
H2["chord_ball"] = chord_at(H2["deck_h"] + H2["ball_d"] / 2)   # width the ball meets
H2["chord_under"] = chord_at(H2["deck_h"] - H2["base_t"])  # widest part under the top: the guides cover it
H2["height"] = H2["wheel_d"] - H2["deck_h"]                # showing above the grass
H2["slot_l"] = math.ceil(H2["chord"] + 1)


def wheel_centre(pos):
    W = H2["lane_w"]
    off = R_ + H2["rail_gap"]
    return {"left": off, "right": W - off, "centre": W / 2}[pos]


def wheel_span(pos, d=None):
    d = H2["chord_ball"] if d is None else d
    c = wheel_centre(pos)
    return (c - d / 2, c + d / 2)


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
        a = -rt + k * MOD_L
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
    out.append(t(X(300), Y(W - 8), "A: bank off the right rail (window ≈ 7°)", 12, ROUTE, "start", "bold"))
    out.append(t(X(stop_a) + 10, Y(stop_c) - 10, "then a short putt", 12, ROUTE, "start"))
    # route B: the left thread, no rail (-10 degrees); W4 then guards the cup
    ang = math.radians(-10)
    stop_a = 290
    stop_c = tee[1] + math.tan(ang) * (stop_a - tee[0])
    out.append(f'<line x1="{X(tee[0]):.1f}" y1="{Y(tee[1]):.1f}" x2="{X(stop_a):.1f}" y2="{Y(stop_c):.1f}" stroke="{ROUTE2}" stroke-width="2.2" stroke-dasharray="7 4"/>')
    out.append(f'<circle cx="{X(stop_a):.1f}" cy="{Y(stop_c):.1f}" r="{r*s+1:.1f}" fill="#fff" stroke="{ROUTE2}" stroke-width="1.5"/>')
    out.append(t(X(140), Y(9), "B: thread left of W2 (≈ 10 wide)", 12, ROUTE2, "start", "bold"))
    # wheels: the slot in the deck, the tyre where it meets the grass, and its full width (at the hub) dashed
    for (name, a, pos) in H2["wheels"]:
        tw, sw = H2["wheel_t"], H2["slot_w"]
        s0, s1 = wheel_span(pos, H2["slot_l"])
        f0, f1 = wheel_span(pos, H2["wheel_d"])
        out.append(f'<rect x="{X(a-sw/2):.1f}" y="{Y(s0):.1f}" width="{sw*s:.1f}" height="{(s1-s0)*s:.1f}" fill="{FOOT}" opacity="0.9"/>')
        out.append(f'<rect x="{X(a-tw/2):.1f}" y="{Y(f0):.1f}" width="{tw*s:.1f}" height="{(f1-f0)*s:.1f}" rx="5" fill="none" stroke="{TYRE}" stroke-dasharray="3 3"/>')
        c0, c1 = wheel_span(pos)
        out.append(f'<rect x="{X(a-tw/2):.1f}" y="{Y(c0):.1f}" width="{tw*s:.1f}" height="{(c1-c0)*s:.1f}" rx="5" fill="{TYRE}"/>')
        out.append(t(X(a + sw / 2) + 6, Y((c0 + c1) / 2) + 5, name, 13, INK, "start", "bold"))
        if pos in ("left", "right"):                       # printed filler between the tyre and the rail
            fc0, fc1 = (0, f0 + 1.5) if pos == "left" else (f1 - 1.5, H2["lane_w"])
            if pos == "left":
                fc1 = f0 + (R_ - H2["chord"] / 2) + 0.5
            else:
                fc0 = f1 - (R_ - H2["chord"] / 2) - 0.5
            out.append(f'<rect x="{X(a-sw/2):.1f}" y="{Y(fc0):.1f}" width="{sw*s:.1f}" height="{(fc1-fc0)*s:.1f}" fill="{ROUTE2}" opacity="0.75"/>')
    # dimensions
    out.append(dim(X(-rt), Y(W + rt) + 62 * s, X(L + rt), Y(W + rt) + 62 * s,
                   f"≈ {H2['base_l']:.0f} outside: four modules of 122 × {MOD_L:.1f}, two 12 mm sheets ({L:.0f} inside)", 14, EST))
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
    """One rail wheel (W1) seen from the tee, standing on the floor through its slot. ybase = floor line in px."""
    R = R_
    rim_r, hub_r = H2["rim_d"] / 2, 2.2
    bt, rh, dh = H2["base_t"], H2["rib_h"], H2["deck_h"]
    rt, rail_h = H2["rail_t"], H2["rail_h"]
    out = []
    top = ybase - dh * s                               # the playing surface
    rail_x = x0                                        # inside face of the left rail
    cx = rail_x + (R + H2["rail_gap"]) * s
    cy = ybase - R * s                                 # the wheel stands on the floor
    span = (2 * R + 70) * s
    # deck: top, hollow, rail; the slot through the top
    out.append(f'<rect x="{rail_x-rt*s:.1f}" y="{top:.1f}" width="{span:.1f}" height="{bt*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<rect x="{rail_x-rt*s:.1f}" y="{top+bt*s:.1f}" width="{rt*s:.1f}" height="{rh*s:.1f}" fill="{WOOD}"/>')
    out.append(f'<rect x="{rail_x-rt*s:.1f}" y="{top-rail_h*s:.1f}" width="{rt*s:.1f}" height="{rail_h*s:.1f}" fill="{WOOD}"/>')
    gx0, gx1 = cx - H2["guide_l"] / 2 * s, cx + H2["guide_l"] / 2 * s
    out.append(f'<rect x="{gx0:.1f}" y="{top+bt*s:.1f}" width="{gx1-gx0:.1f}" height="{rh*s:.1f}" fill="#f3e3c6" stroke="{WOOD}" stroke-dasharray="4 3"/>')
    out.append(f'<line x1="{rail_x-60:.1f}" y1="{ybase:.1f}" x2="{rail_x+span+120:.1f}" y2="{ybase:.1f}" stroke="{INK2}" stroke-width="2"/>')
    out.append(f'<line x1="{rail_x:.1f}" y1="{top:.1f}" x2="{rail_x+span:.1f}" y2="{top:.1f}" stroke="{GRASS_D}" stroke-width="3"/>')
    # the whole wheel
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{(R-1.8)*s:.1f}" fill="none" stroke="{TYRE}" stroke-width="{3.6*s:.1f}"/>')
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{(rim_r+0.6)*s:.1f}" fill="none" stroke="#b8bec8" stroke-width="{1.2*s:.1f}"/>')
    n = 28
    for i in range(n):
        ang = 2 * math.pi * i / n
        h0 = ang + (0.5 if i % 2 else -0.5)
        hx, hy = cx + hub_r * s * math.cos(h0), cy - hub_r * s * math.sin(h0)
        rx, ry = cx + rim_r * s * math.cos(ang), cy - rim_r * s * math.sin(ang)
        out.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="{SPOKE}" stroke-width="1.2"/>')
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{hub_r*s:.1f}" fill="#9aa2ad" stroke="{INK2}"/>')
    # the guide strip in front of the wheel hides its lower part: draw it again, see-through
    out.append(f'<rect x="{gx0:.1f}" y="{top+bt*s:.1f}" width="{gx1-gx0:.1f}" height="{rh*s:.1f}" fill="#f3e3c6" fill-opacity="0.55" stroke="{WOOD}" stroke-dasharray="4 3"/>')
    out.append(f'<rect x="{rail_x-rt*s:.1f}" y="{top:.1f}" width="{span:.1f}" height="{bt*s:.1f}" fill="{WOOD}" fill-opacity="0.85"/>')
    # printed filler between rail and tyre
    gap = H2["rail_gap"] + R - H2["chord"] / 2
    out.append(f'<path d="M{rail_x:.1f},{top:.1f} L{rail_x+(gap+0.3)*s:.1f},{top:.1f} '
               f'Q{rail_x+0.6*s:.1f},{top-5*s:.1f} {rail_x+0.5*s:.1f},{top-9*s:.1f} L{rail_x:.1f},{top-9*s:.1f} Z" fill="{ROUTE2}" opacity="0.8"/>')
    # ball
    bx = cx + (R + 14) * s
    br = H2["ball_d"] / 2 * s
    out.append(f'<circle cx="{bx:.1f}" cy="{top-br:.1f}" r="{br:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    out.append(t(bx, top - 2 * br - 8, "ball 4.3", 12, INK2, "middle"))
    ry = top - rail_h * s
    out.append(f'<line x1="{rail_x:.1f}" y1="{ry:.1f}" x2="{rail_x+span:.1f}" y2="{ry:.1f}" stroke="{INK3}" stroke-dasharray="4 4"/>')
    out.append(t(bx, ry - 6, "rail top: 10 above the grass", 11, INK3, "middle"))
    # dimensions
    dx = rail_x - 70
    out.append(dim(dx, ybase, dx, top, f"{dh:.0f}: deck", 14, INK2, size=11))
    out.append(dim(dx, top, dx, top - H2["height"] * s, f"≈ {H2['height']:.0f} showing", 14, INK2, size=11))
    out.append(dim(cx - H2["chord"] / 2 * s, top - 2, cx + H2["chord"] / 2 * s, top - 2,
                   f"≈ {H2['chord']:.0f} at the grass", -8, INK2, size=11))
    out.append(dim(cx - R * s, cy, cx + R * s, cy, f"≈ {H2['wheel_d']:.0f} at the hub", -8, INK2, size=11))
    lx = rail_x + span + 30
    notes = [
        (cy - 10 * s, f"Whole 16-inch wheel, not cut. About {H2['sunk_frac']*100:.0f}% of it ({H2['deck_h']:.0f} cm) is below the grass:"),
        (cy - 7.4 * s, "it stands on the floor, through a slot in the deck top"),
        (cy - 4.8 * s, f"(slot {H2['slot_l']} × {H2['slot_w']:.0f}; the grass covers it, with a slit for the wheel)."),
        (cy - 1.2 * s, f"Guides: two strips {H2['guide_l']:.0f} × {rh} under the top, one on each side of the slot,"),
        (cy + 1.4 * s, "keep it upright. No printed feet. It lifts out for transport."),
        (top - 6.5 * s, "Purple: a small printed filler between the rail and the tyre"),
        (top - 3.9 * s, "(W1, W3, W4), so a ball can't wedge in the gap."),
        (top + 5 * s, "Hollow deck on 8.8 cm ribs; no rib crosses a wheel"),
    ]
    for (yy, s_) in notes:
        out.append(t(lx, yy, s_, 12, INK, "start"))
    return out


def plan_sheet():
    w, h = 1650, 1400
    body = [
        t(50, 52, "Hole 2, Bike wheels: version 3 (16 Dec): whole wheels standing through the deck", 26, INK, "start", "bold"),
        t(50, 82, "Settled by the team member: four 16-inch wheels facing the player, a quarter of each below the grass; the ball always "
                  "goes round them; medium. Claude's proposal (orange): the size, the 10 cm deck, where each wheel stands. cm.", 14, INK2),
        t(50, 104, "A lane one plywood sheet wide, like Kulnari's first hole: players stand off it, but it isn't miniature. "
                   "White dashes: module joints under the grass. Orange: the slot; black: the tyre where the ball meets it; dashed: its full width.", 14, INK2),
    ]
    body += top_view(330, 330, 2.4)
    body.append(t(50, 850, "W1 seen from the tee (2.7× the scale above)", 17, INK, "start", "bold"))
    body += side_view(200, 1200, 6.5)
    body += [
        t(50, 1290, "How it plays: everyone at once, shot by shot (each player has a coloured ball). W2 blocks the straight putt. A: bank off the right rail past "
                    "W2 and W3 and stop in the middle, then a short putt (a 2).", 13, INK2),
        t(50, 1312, "B: thread left of W2; W4 then guards the cup (often a 3). Par 3, good players 2; no realistic hole-in-one. "
                    "A ball moved by another ball goes back where it was.", 13, INK2),
        t(50, 1344, "Details: holes/02-bike-wheels/working-sheet.md §8. Change a number in tools/make_hole02_sheets.py and re-run.",
          13, INK3),
    ]
    return wrap_svg(w, h, "Hole 2 Bike wheels: version 3", body), w, h


# =============================== cutting diagram =============================================
RIB = None


def cut_parts():
    """Parts per sheet, in cm: (id, x, y, w, h, label). The sheet is 244 wide (x) and 122 tall (y)."""
    k, M, rh = KERF, MOD_L, H2["rib_h"]
    a = [("A1", 0, 0, M, 122, "module 1 top (tee end)"), ("A2", M + k, 0, M, 122, "module 2 top")]
    b = [("B1", 0, 0, M, 122, "module 3 top"), ("B2", M + k, 0, M, 122, "module 4 top (cup end)")]
    c = []
    for i in range(11):                                   # left half: 10 cm strips for rails
        lab = ("side rail" if i < 8 else "end rail, trim to 119.6" if i < 10 else "spare")
        c.append((f"R{i+1}" if i < 10 else "–", 0, i * (10 + k), M, 10, lab))
    py = 11 * (10 + k)
    pw, ph = H2["plate"]
    for i in range(6):                                    # splice plates from what's left
        c.append((f"P{i+1}", i * (pw + k), py, pw, ph, ""))
    # 18 rib pieces: E1-E8 edge ribs, I1-I8 inner ribs, K1-K2 end caps; then 3 strips for the 8 guides
    ribs = [(f"E{i+1}", "edge rib") for i in range(8)]
    ribs += [(f"I{i+1}", "inner rib, trim to 120.6" if i + 1 in (1, 2, 7, 8) else "inner rib") for i in range(8)]
    ribs += [("K1", "end cap, trim to 119.6"), ("K2", "end cap, trim to 119.6")]
    n_c = int(122 // (rh + k))                            # strips from C's right half
    for i in range(n_c):
        pid, lab = ribs[i]
        c.append((pid, M + k, i * (rh + k), M, rh, lab))
    d = [("–", M + k, 0, M, 122, "spare (half sheet, for other holes)")]
    rest = ribs[n_c:]
    for i, (pid, lab) in enumerate(rest):
        d.append((pid, 0, i * (rh + k), M, rh, lab))
    y = len(rest) * (rh + k)
    gl = H2["guide_l"]
    gi = 0
    for row in range(3):
        for col in range(3):
            if gi < 8:
                d.append((f"G{gi+1}", col * (gl + k), y, gl, rh, ""))
            gi += 1
        y += rh + k
    d.append(("–", 0, y, M, 122 - y, "spare"))
    return [("A", a), ("B", b), ("C", c), ("D", d)]


def cut_sheets():
    S = 3.4
    W = int(244 * S + 120 + 400)
    top0, gap = 150, 122 * S + 95
    H = int(top0 + 4 * gap + 20)
    price = PRICES["12"]
    b = [t(40, 44, "Hole 2, version 3 (10 cm deck, wheels through slots): plywood cutting diagram (all sizes in cm)", 24, INK, weight="bold"),
         t(40, 70, f"Four 12 mm sheets (122 × 244 cm), S${4*price:.2f} at Sing Mah Hup Kee's prices. Saw cuts allow 0.3 cm. "
                   "Hatched or white = spare. Not confirmed: the team member is still to OK the size and the 10 cm deck.", 14, INK2),
         t(40, 92, f"The shop: cut every sheet once across the middle (4 cuts), then rip C's left half into 10 cm strips, and C's right half "
                   f"and one half of D into {H2['rib_h']} cm strips. Short trims, slots and the cup hole are done at home.", 14, INK2)]
    k0 = KERF
    for si, (name, parts) in enumerate(cut_parts()):
        ox, oy = 60, top0 + si * gap
        X = lambda v: ox + v * S
        Y = lambda v: oy + v * S
        b.append(t(ox, oy - 14, f"Sheet {name}: 12 mm plywood, 122 × 244 cm (S${price:.2f} incl. GST)", 16, INK, weight="bold"))
        b.append(f'<defs><pattern id="h{si}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#e2e5eb" stroke-width="3"/></pattern></defs>')
        b.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{244*S}" height="{122*S}" fill="url(#h{si})" stroke="{INK}" stroke-width="2"/>')
        for (pid, x, y, w, hh, label) in parts:
            spare = label.startswith("spare")
            fill = "#ffffff" if spare else "#f3e3c6"
            b.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w*S:.1f}" height="{hh*S:.1f}" fill="{fill}" stroke="#8b6b3d" stroke-width="1.2"/>')
            if hh >= 100:
                ly = Y(y + hh / 2) - (90 if pid == "B2" else 0)
                lx_ = X(x + w / 2) - (35 * S if pid == "A2" else 0)
                b.append(t(lx_, ly - 8, pid, 18, INK, "middle", "bold"))
                b.append(t(lx_, ly + 14, label, 13, INK, "middle"))
                b.append(t(lx_, ly + 32, f"122 × {w:.1f}", 12, INK2, "middle"))
                if pid in ("A1", "A2", "B1", "B2"):           # wheel slots
                    m = {"A1": 0, "A2": 1, "B1": 2, "B2": 3}[pid]
                    for (nm, wa, pos) in H2["wheels"]:
                        la = wa + H2["rail_t"] - m * MOD_L   # along this module top, from its tee-side edge
                        if 0 < la < MOD_L:
                            c0, c1 = wheel_span(pos, H2["slot_l"])
                            sx = x + la - H2["slot_w"] / 2
                            b.append(f'<rect x="{X(sx):.1f}" y="{Y(c0 + H2["rail_t"]):.1f}" width="{H2["slot_w"]*S:.1f}" height="{(c1-c0)*S:.1f}" fill="#fff" stroke="#8b6b3d" stroke-dasharray="4 3"/>')
                            b.append(t(X(sx + H2["slot_w"]) + 4, Y((c0 + c1) / 2 + H2["rail_t"]) + 4, f"{nm} slot", 11, INK2, "start"))
                if pid == "B2":
                    hx, hy = x + w - 46.2, 61       # cup centre: 46.2 from the far end, centred
                    b.append(f'<circle cx="{X(hx):.1f}" cy="{Y(hy):.1f}" r="{5.55*S:.1f}" fill="#fff" stroke="#8b6b3d" stroke-dasharray="4 3"/>')
                    b.append(t(X(hx), Y(hy) + 34, "cup hole ⌀11.1", 11, INK2, "middle"))
            elif w > 30:
                txt = f"{pid}  {label}" if pid != "–" else label
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 4, txt, 11 if hh >= 10 else 10, INK2 if spare else INK, "middle"))
            else:
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 4, pid, 10, INK, "middle"))
        b.append(dim(X(0), Y(122) + 16, X(244), Y(122) + 16, "244", 12, INK2, size=11))
        b.append(dim(X(0) - 16, Y(0), X(0) - 16, Y(122), "122", 14, INK2, size=11, side=-1))
        nx = X(244) + 24
        rh = H2["rib_h"]
        ribs = H2["inner_ribs"]
        if name == "A":
            lines = ["A1, A2: the tops of modules 1 and 2.", f"One cut across the middle: each is", f"122 wide × {MOD_L:.1f} along the lane.",
                     "", "Each module is a hollow box:", f"a 12 mm top on four {rh} cm ribs,", "with 10 cm rails on top. Surface 10",
                     "above the floor, rails 20.", "",
                     f"Wheel slots, {H2['slot_l']} × {H2['slot_w']:.0f} (jigsaw, at home):",
                     "dashed. Measure the real wheels first.", "", "Each module fits a car boot that", "takes 122 cm (measure first)."]
        elif name == "B":
            lines = ["B1, B2: the tops of modules 3 and 4.", "B1 has two slots (W3 and W4).", "", "B2 has the cup: a 111 mm hole saw,",
                     "centre 61 from each long edge and", "46 from the far end. A 10 cm piece", "of 110 mm uPVC stands on the floor",
                     "under it, with a 3.6 cm foam pad", "inside: 6.4 deep."]
        elif name == "C":
            lines = [f"R1–R8: side rails, {MOD_L:.1f} × 10, two per", "module, on top of the long edges.",
                     "R9, R10: end rails for modules 1 and 4,", "trimmed to 119.6, between the side rails.",
                     f"P1–P6: splice plates {H2['plate'][0]} × {H2['plate'][1]}, screwed", "across each joint, outside the side rails.",
                     "", f"E1–E8: edge ribs {MOD_L:.1f} × {rh}, two per", "module, flush with the long edges.",
                     "I1–I8: inner ribs, two per module. Left faces", "from the left edge (they dodge the wheels):",
                     f"  module 1: {ribs[0][0]:g} and {ribs[0][1]:g}; module 2: {ribs[1][0]:g} and {ribs[1][1]:g}",
                     f"  module 3: {ribs[2][0]:g} and {ribs[2][1]:g}; module 4: {ribs[3][0]:g} and {ribs[3][1]:g}",
                     "Trim the four for modules 1 and 4", "(I1, I2, I7, I8) to 120.6, for the end caps."]
        else:
            lines = ["D: one half ripped into the last ribs", f"and the guides; the other half is spare.", "",
                     f"K1, K2: end caps, 119.6 × {rh}, closing", "the deck at the tee end and the far end.", "",
                     f"G1–G8: wheel guides, {H2['guide_l']:.0f} × {rh}, two per", "wheel, screwed under the top on each",
                     f"side of its slot, {H2['slot_w']:.0f} apart, so the wheel", "drops between them onto the floor."]
        for i, ln in enumerate(lines):
            b.append(t(nx, Y(0) + 14 + i * 17, ln, 12, INK2))
    return wrap_svg(W, H, "Hole 2 cutting diagram", b), W, H


if __name__ == "__main__":
    svg, w, h = plan_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "02-bike-wheels", "plan"))
    svg, w, h = cut_sheets()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "hole-02-cutting"))
    spans = ", ".join(f"{n} {wheel_span(p)[0]:.1f}-{wheel_span(p)[1]:.1f}" for n, a, p in H2["wheels"])
    print(f"lane {H2['lane_w']:.1f} x {H2['lane_l']:.1f} inside; deck {H2['deck_h']:.1f}, sunk {H2['sunk_frac']:.2f}; "
          f"wheel at grass {H2['chord']:.1f}, at ball {H2['chord_ball']:.1f}, under top {H2['chord_under']:.1f}, showing {H2['height']:.1f}; "
          f"slot {H2['slot_l']}; ball-height spans {spans}")
