#!/usr/bin/env python3
"""Hole 10, Quarter pipe, round 1 (17 Dec): Claude's reading of the team's slide, drawn to scale, for the team to correct.

Usage:  python3 tools/make_hole10_sheet.py
Writes: holes/10-quarter-pipe/plan.svg and .png   from above, a section across the quarter pipe, and the wall-ride numbers

Every size is in H10 below (cm). The physics: a rolling ball climbs h = 0.7 v^2 / g (v the speed square to the wall,
rolling without slipping), so the pipe's height is set by the hardest putt, not by the photo. PNGs need node and Playwright.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, PRICES, t, dim, render, wrap_svg  # noqa: E402

RAIL, HAND, HAND_D = "#a8743f", "#f4f1ea", "#9a958a"

# x along the lane from the outside of the tee's back rail; y across from the foot of the quarter pipe (+ toward the
# flat side's rail). Heights above the floor.
H10 = {
    "t": 1.2, "deck": 10, "grass": 0.8, "rail": 10,
    "len": 300, "flat_w": 80,               # the flat lane: 300 long, 80 wide (from the pipe's foot to the right rail)
    "R": 40, "lip": 10,                     # the quarter pipe: radius 40 up the left side, then a 10 vertical lip
    "tee": (30, 40),                        # (x, y)
    "hand": (120, 240, 22, 58),             # the obstacle: x0, x1, y0, y1 (a hand 120 long, 36 wide, 10 tall)
    "fingers": 4, "finger_gap": 6,          # four fingers at the far end; gaps 6 wide: a 4.3 ball rolls through, never wedges
    "cup": (272, 40),                       # behind the fingers, on the tee's line
    "modules": (100, 200),                  # module joints along the lane (three modules of 100)
}
h = H10
h["surf"] = h["deck"] + h["grass"]
h["top"] = h["surf"] + h["R"] + h["lip"]     # the pipe's top edge above the floor


def climb(v):
    """Height (cm) a rolling ball rises up the wall, from its speed square to the wall (m/s)."""
    return 0.7 * v * v / 9.81 * 100


def sheet():
    W, H = 1800, 1250
    S, ox, oy = 3.0, 140, 300
    X = lambda x: ox + x * S
    Y = lambda y: oy + y * S
    R, fw, L = h["R"], h["flat_w"], h["len"]
    b = [t(40, 46, "Hole 10, Quarter pipe, round 1: Claude's reading of the slide, to scale, for you to correct (17 Dec)", 24, INK, weight="bold"),
         t(40, 72, "A flat grass lane with a quarter pipe up its left side and a giant hand lying in the way. Thread the gap on the right "
                   "(safe), or ride the wall round the hand (the ace). Sizes in cm; a proposal, not a decision.", 14, INK2),
         t(40, 120, "1. From above", 17, INK, weight="bold")]
    # quarter pipe band (plan width R), lip, lane, rails
    b.append(f'<rect x="{X(0):.1f}" y="{Y(-R - h["t"]):.1f}" width="{L * S:.1f}" height="{h["t"] * S:.1f}" fill="{RAIL}"/>')
    for i in range(8):                        # shade the curve: steeper toward the top
        y0, y1 = -R + R * i / 8, -R + R * (i + 1) / 8
        shade = 0.95 - 0.5 * (1 - i / 8)
        b.append(f'<rect x="{X(0):.1f}" y="{Y(y0):.1f}" width="{L * S:.1f}" height="{(y1 - y0) * S + 0.5:.1f}" fill="{GRASS_D}" fill-opacity="{1 - shade:.2f}"/>')
    b.append(f'<rect x="{X(0):.1f}" y="{Y(-R):.1f}" width="{L * S:.1f}" height="{R * S:.1f}" fill="{GRASS}" fill-opacity="0.55" stroke="{GRASS_D}"/>')
    b.append(f'<rect x="{X(0):.1f}" y="{Y(0):.1f}" width="{L * S:.1f}" height="{fw * S:.1f}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    b.append(f'<rect x="{X(0):.1f}" y="{Y(fw):.1f}" width="{L * S:.1f}" height="{h["t"] * S:.1f}" fill="{RAIL}"/>')
    b.append(f'<rect x="{X(-h["t"]):.1f}" y="{Y(-R - h["t"]):.1f}" width="{h["t"] * S:.1f}" height="{(R + fw + 2 * h["t"]) * S:.1f}" fill="{RAIL}"/>')
    b.append(f'<rect x="{X(L):.1f}" y="{Y(-R - h["t"]):.1f}" width="{h["t"] * S:.1f}" height="{(R + fw + 2 * h["t"]) * S:.1f}" fill="{RAIL}"/>')
    b.append(t(X(60), Y(-R / 2) + 5, f"quarter pipe: radius {R}, rising {R} then a {h['lip']} lip (grass on 3.6 mm ply over formers)", 13, "#1d3d17", weight="bold"))
    for jx in h["modules"]:
        b.append(f'<line x1="{X(jx):.1f}" y1="{Y(-R):.1f}" x2="{X(jx):.1f}" y2="{Y(fw):.1f}" stroke="{INK3}" stroke-width="1" stroke-dasharray="4 4"/>')
    # the hand: palm and arm as a rounded bar, fingers at the far end
    x0, x1, y0, y1 = h["hand"]
    nf, gap = h["fingers"], h["finger_gap"]
    fl = 28                                               # finger length
    palm_end = x1 - fl
    b.append(f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(palm_end - x0) * S:.1f}" height="{(y1 - y0) * S:.1f}" rx="{8 * S:.1f}" fill="{HAND}" stroke="{HAND_D}" stroke-width="1.5"/>')
    fw_ = (y1 - y0 - (nf - 1) * gap) / nf
    if fw_ < 3:
        fw_ = 3
    span = nf * fw_ + (nf - 1) * gap
    fy0 = (y0 + y1) / 2 - span / 2
    for i in range(nf):
        fy = fy0 + i * (fw_ + gap)
        b.append(f'<rect x="{X(palm_end - 4):.1f}" y="{Y(fy):.1f}" width="{(fl + 4) * S:.1f}" height="{fw_ * S:.1f}" rx="{fw_ / 2 * S:.1f}" fill="{HAND}" stroke="{HAND_D}" stroke-width="1.5"/>')
    b.append(t(X((x0 + palm_end) / 2), Y((y0 + y1) / 2) + 5, "the hand (10 tall)", 13, INK, "middle", "bold"))
    # tee and cup and the two routes
    tx, ty = h["tee"]
    cx, cy = h["cup"]
    b.append(f'<circle cx="{X(tx):.1f}" cy="{Y(ty):.1f}" r="{2.2 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx), Y(ty) + 22, "tee", 12, INK, "middle", "bold"))
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{5.55 * S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx), Y(cy) + 30, "cup", 12, INK, "middle", "bold"))
    ride = f"M{X(tx + 4):.1f},{Y(ty - 1):.1f} Q{X(150):.1f},{Y(-R * 1.15):.1f} {X(cx - 8):.1f},{Y(cy - 3):.1f}"
    b.append(f'<path d="{ride}" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>')
    b.append(t(X(150), Y(-R) - 10, "the wall ride: up the pipe, down behind the fingers (pace decides the line)", 13, "#c0392b", "middle", "bold"))
    safe = f"M{X(tx + 4):.1f},{Y(ty + 1):.1f} L{X(150):.1f},{Y(69):.1f} L{X(250):.1f},{Y(71):.1f}"
    b.append(f'<path d="{safe}" fill="none" stroke="#2f6fa8" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>')
    b.append(t(X(205), Y(fw) + 26, "the safe line: through the 22 cm gap, then a short putt back to the cup", 13, "#2f6fa8", "middle", "bold"))
    # dims
    b.append(dim(X(0), Y(-R) - 46, X(L), Y(-R) - 46, f"{L} inside", -12, INK2, size=12))
    for a_, e_ in ((0, 100), (100, 200), (200, 300)):
        b.append(dim(X(a_), Y(-R) - 26, X(e_), Y(-R) - 26, "module 100", -10, INK3, size=11))
    b.append(dim(X(L) + 30, Y(-R), X(L) + 30, Y(0), f"{R}", 12, INK2, size=11))
    b.append(dim(X(L) + 30, Y(0), X(L) + 30, Y(fw), f"{fw}", 12, INK2, size=11))
    b.append(dim(X(L) + 70, Y(-R - h["t"]), X(L) + 70, Y(fw + h["t"]), f"{R + fw + 2 * h['t']:.1f} outside", 12, INK2, size=11))
    b.append(dim(X(x0), Y(fw) + 52, X(x1), Y(fw) + 52, f"hand {x1 - x0}", 12, INK3, size=11))
    # ---------- section across the lane ----------
    S2, sx, sb = 4.0, 160, 1000
    Xs = lambda y: sx + (y + R + 10) * S2
    Z = lambda z: sb - z * S2
    b.append(t(40, 690, "2. Section across the lane, looking down it from the tee (true scale)", 17, INK, weight="bold"))
    b.append(f'<line x1="{Xs(-R - 15):.1f}" y1="{Z(0):.1f}" x2="{Xs(fw + 15):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    su = h["surf"]
    arc = " ".join(f"{Xs(-R * math.sin(a)):.1f},{Z(su + R - R * math.cos(a)):.1f}" for a in [i * math.pi / 2 / 24 for i in range(25)])
    b.append(f'<polyline points="{Xs(fw):.1f},{Z(su):.1f} {Xs(0):.1f},{Z(su):.1f} {arc} {Xs(-R):.1f},{Z(h["top"]):.1f}" fill="none" stroke="{GRASS_D}" stroke-width="5"/>')
    b.append(f'<rect x="{Xs(0):.1f}" y="{Z(h["deck"]):.1f}" width="{fw * S2:.1f}" height="{h["deck"] * S2:.1f}" fill="#efe3cd" stroke="{RAIL}"/>')
    b.append(f'<rect x="{Xs(fw):.1f}" y="{Z(su + h["rail"]):.1f}" width="{h["t"] * S2:.1f}" height="{(su + h["rail"]) * S2:.1f}" fill="{RAIL}"/>')
    b.append(f'<rect x="{Xs(-R - h["t"]):.1f}" y="{Z(h["top"]):.1f}" width="{h["t"] * S2:.1f}" height="{h["top"] * S2:.1f}" fill="{RAIL}"/>')
    for zz, lab in ((su, f"grass {su}"), (su + R, f"curve top {su + R:g}"), (h["top"], f"lip top {h['top']:g}")):
        b.append(t(Xs(-R - 14), Z(zz) + 4, lab, 12, INK2, "end"))
    b.append(t(Xs(fw / 2), Z(h["deck"] / 2) + 4, "hollow deck 10 (cup depth)", 12, INK2, "middle"))
    b.append(t(Xs(-R / 2) + 60, Z(su + 30), "12 mm formers every ~33 under 3.6 mm skin", 11.5, INK3, "start"))
    for v, col in ((1.0, "#2f6fa8"), (1.5, "#e08a1e"), (2.0, "#c0392b")):
        hc = climb(v)
        a = math.acos(max(-1, 1 - hc / R)) if hc < R else math.pi / 2
        yy = -R * math.sin(a) if hc < R else -R
        b.append(f'<circle cx="{Xs(yy):.1f}" cy="{Z(su + min(hc, R + h["lip"]) + 2.1):.1f}" r="{2.13 * S2:.1f}" fill="#fff" stroke="{col}" stroke-width="2.5"/>')
    # ---------- the numbers ----------
    px = 900
    b.append(t(px, 690, "3. How high the ball rides (physics, not measured)", 17, INK, weight="bold"))
    rows = [(v, climb(v)) for v in (0.8, 1.0, 1.5, 2.0, 2.5)]
    b.append(t(px, 718, "Speed square to the wall  →  height up the pipe", 13, INK3, weight="bold"))
    for i, (v, hc) in enumerate(rows):
        b.append(t(px, 742 + i * 22, f"{v:.1f} m/s  →  {hc:.0f} cm" + ("  (over the curve: the lip stops it)" if hc > R else ""), 13.5, INK2))
    notes = [
        "A putt that rolls 3 m on carpet starts at about 1.9 m/s; hitting the wall at 30–45°,",
        f"only 1.0–1.3 m/s of it is square to the wall: the ball rides {climb(1.0):.0f}–{climb(1.3):.0f} cm up.",
        f"So a {R} cm curve is plenty, and the {h['lip']} cm lip catches the rare slammed putt.",
        "The photo's wall is far taller than any putt rides: it's for the look.",
        "The wall ride bends the ball's path back toward the middle, so a well-paced",
        "putt comes down behind the hand's fingers, near the cup.",
        "",
        "Rough materials (estimate, not a cut list):",
        f"  12 mm: deck tops, ribs, formers, rails, a back wall: about 2 sheets;",
        f"  3.6 mm: the curved skin, 3 pieces 73 × 100: 1 sheet;  ≈ S${2 * PRICES['12'] + PRICES['3.6']:.2f}.",
        "  Grass ≈ 4.6 m² (the curve may need thinner grass or felt to bend);",
        "  the hand: plywood layers or foam, painted (or printed fingers).",
    ]
    for i, n_ in enumerate(notes):
        b.append(t(px, 870 + i * 21, n_, 13, INK2))
    b.append(t(40, H - 20, f"Footprint ≈ {L + 2 * h['t']:.0f} × {R + fw + 2 * h['t']:.0f} cm, ≈ 3.3 × 3.3 m with standing room (estimate). "
                            "Three modules of 100, each small enough for a car.", 12, INK3))
    return wrap_svg(W, H, "Hole 10, round 1", b), W, H


if __name__ == "__main__":
    for v in (0.8, 1.0, 1.3, 1.5, 2.0, 2.5):
        print(f"{v} m/s square to the wall: rises {climb(v):.1f} cm")
    os.makedirs(os.path.join(ROOT, "holes", "10-quarter-pipe"), exist_ok=True)
    svg, w, hh = sheet()
    render(svg, w, hh, os.path.join(ROOT, "holes", "10-quarter-pipe", "plan"))
