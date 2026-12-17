#!/usr/bin/env python3
"""Hole 8 idea, "The Ball Drop" (17 Dec): a 3D view from behind the tee, the front view of the pendulum, the numbers.

Usage:  python3 tools/make_hole08_look.py
Writes: holes/08-ball-drop/look.svg and .png

An idea for the team, not decided. Sizes are in P8 (cm): x along the lane from the tee's back rail, y across
(+ = left), z up from the floor. The pendulum: period T = 2 pi sqrt(L / g). Uses the camera from make_hole05_build.py
and the drawing helpers from make_hole07_look.py.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, t, dim, render, wrap_svg  # noqa: E402
from make_hole05_build import Cam  # noqa: E402
from make_hole07_look import poly, box  # noqa: E402

RAIL, RAIL_L = "#a8743f", "#c99a62"
FRAME, FRAME_L = "#2b2f3a", "#454b5a"
GOLD, GOLD_D, LED = "#e9d9a6", "#a89357", "#f6c443"

P8 = {
    "len": 280, "w": 60, "t": 1.2, "deck": 10, "grass": 0.8, "rail": 10,
    "tee_x": 30, "cup_x": 250,
    "gantry_x": 150,          # the pendulum's line across the lane
    "pivot_z": 110,           # the crossbar's underside, above the floor
    "ball_d": 15,             # the New Year's ball
    "clear": 1.0,             # its lowest point above the grass
    "amp": 20,                # how far it swings each side: its edge stays 2.5 inside the rails
    "post": 6,                # post size (square)
}
p = P8
p["surf"] = p["deck"] + p["grass"]
p["L"] = p["pivot_z"] - (p["surf"] + p["clear"] + p["ball_d"] / 2)        # cord to the ball's centre
p["T"] = 2 * math.pi * math.sqrt(p["L"] / 100 / 9.81)                     # seconds
GOLF_R = 2.135


def blocked_share():
    """Share of the time the big ball blocks a putt on the centre line (no timing; ignores the putt's crossing time)."""
    reach = p["ball_d"] / 2 + GOLF_R
    return 2 / math.pi * math.asin(min(1, reach / p["amp"]))


def ball_at(c, y, z, r_px_scale=1.0):
    """The glitter ball as a circle with a facet grid, at (gantry_x, y, z)."""
    X, Y = c.p((p["gantry_x"], y, z))
    X2, _ = c.p((p["gantry_x"], y + p["ball_d"] / 2, z))
    r = abs(X2 - X) * r_px_scale
    out = [f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1.5"/>']
    for k in range(-2, 3):
        out.append(f'<ellipse cx="{X:.1f}" cy="{Y + k * r * 0.33:.1f}" rx="{r * math.sqrt(max(0, 1 - (k * 0.33) ** 2)):.1f}" ry="{r * 0.12:.1f}" fill="none" stroke="{GOLD_D}" stroke-width="0.7"/>')
        out.append(f'<ellipse cx="{X + k * r * 0.33:.1f}" cy="{Y:.1f}" rx="{r * 0.12:.1f}" ry="{r * math.sqrt(max(0, 1 - (k * 0.33) ** 2)):.1f}" fill="none" stroke="{GOLD_D}" stroke-width="0.7"/>')
    out.append(f'<circle cx="{X - r * 0.35:.1f}" cy="{Y - r * 0.35:.1f}" r="{r * 0.18:.1f}" fill="#fffbe9"/>')
    return out, (X, Y, r)


def look():
    Wd, Hd = 2000, 1250
    L, w, T = p["len"], p["w"], p["t"]
    hw, su = w / 2, p["surf"]
    c = Cam(eye=(-190, -170, 190), target=(150, 0, 40), f=1300, cx=640, cy=600)
    b = [t(40, 50, "Hole 8 idea: \"The Ball Drop\", Times Square at midnight", 30, INK, weight="bold"),
         t(40, 84, "An idea for the team, not decided. A glitter New Year's ball swings across the lane like a pendulum: swing it, then time your putt. "
                   "Sizes in cm.", 16, INK2)]
    b.append('<rect x="30" y="110" width="1240" height="1100" rx="10" fill="#f6f7f9" stroke="#dde1e8"/>')
    # lane: the deck box, the grass, the far rail, the back and end rails
    b += box(c, 0, L + 2 * T, -hw - T, hw + T, 0, p["deck"], "#e8d6b0", RAIL, RAIL)
    b.append(poly(c, [(T, -hw, su), (L + T, -hw, su), (L + T, hw, su), (T, hw, su)], GRASS, GRASS_D, 0.8))
    sh = su + p["rail"]
    b += box(c, 0, L + 2 * T, hw, hw + T, 0, sh, RAIL_L, RAIL, RAIL)          # far rail
    b += box(c, L + T, L + 2 * T, -hw, hw, 0, sh, RAIL_L, RAIL, RAIL)         # end rail
    cx_ = p["cup_x"]
    U, V = c.p((cx_, 0, su + 0.05))
    b.append(f'<ellipse cx="{U:.1f}" cy="{V:.1f}" rx="15" ry="6" fill="#111"/>')
    # the far post, crossbar and sign
    gx, ps = p["gantry_x"], p["post"]
    py_ = hw + T + 3
    b += box(c, gx - ps / 2, gx + ps / 2, py_, py_ + ps, 0, p["pivot_z"] + 30, FRAME_L, FRAME, FRAME)
    # the swing arc (ghost positions) and the cord
    zc = su + p["clear"] + p["ball_d"] / 2
    pivot = (gx, 0, p["pivot_z"])
    arc = []
    for i in range(31):
        a = math.asin(p["amp"] / p["L"]) * (2 * i / 30 - 1)
        arc.append((gx, p["L"] * math.sin(a), p["pivot_z"] - p["L"] * math.cos(a)))
    b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(arc))}" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 6"/>')
    for yy in (p["amp"], -p["amp"]):
        a = math.asin(yy / p["L"])
        g, (X, Y, r) = ball_at(c, p["L"] * math.sin(a), p["pivot_z"] - p["L"] * math.cos(a))
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r:.1f}" fill="{GOLD}" fill-opacity="0.25" stroke="{GOLD_D}" stroke-opacity="0.4" stroke-dasharray="4 3"/>')
    y_now = -12
    a_now = math.asin(y_now / p["L"])
    bz = p["pivot_z"] - p["L"] * math.cos(a_now)
    by = p["L"] * math.sin(a_now)
    u1, v1 = c.p(pivot)
    u2, v2 = c.p((gx, by, bz))
    b.append(f'<line x1="{u1:.1f}" y1="{v1:.1f}" x2="{u2:.1f}" y2="{v2:.1f}" stroke="{INK}" stroke-width="1.6"/>')
    g, _ = ball_at(c, by, bz)
    b += g
    # the putt's path and the golf ball
    path = [(p["tee_x"], 0, su + GOLF_R), (gx - 30, 2, su + GOLF_R), (gx + 30, 1, su + GOLF_R), (cx_ - 8, 0, su + GOLF_R)]
    b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(path))}" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/>')
    U, V = c.p((gx - 45, 1, su + GOLF_R))
    b.append(f'<circle cx="{U:.1f}" cy="{V:.1f}" r="6.5" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
    # the crossbar and the sign (drawn after the ball so the bar reads in front at the top)
    bar_z = p["pivot_z"]
    b += box(c, gx - ps / 2, gx + ps / 2, -py_ - ps, py_ + ps, bar_z, bar_z + ps, FRAME_L, FRAME, FRAME)
    sign = [(gx - 0.5, -py_, bar_z + ps), (gx - 0.5, py_, bar_z + ps), (gx - 0.5, py_, bar_z + ps + 24), (gx - 0.5, -py_, bar_z + ps + 24)]
    b.append(poly(c, sign, "#14213d", "#0b1020", 1.5))
    m = c.affine((gx - 0.6, py_ - 6, bar_z + ps + 8), (0, -1, 0), (0, 0, -1))
    b.append(f'<text transform="{m}" x="0" y="0" font-size="8.5" font-weight="bold" fill="#ffd34d" font-family="Helvetica, Arial, sans-serif">10 · 9 · 8 · 7 · 6</text>')
    m = c.affine((gx - 0.6, py_ - 6, bar_z + ps + 19), (0, -1, 0), (0, 0, -1))
    b.append(f'<text transform="{m}" x="0" y="0" font-size="4.6" fill="#ffffff" font-family="Helvetica, Arial, sans-serif">THE BALL DROP · HOLE 8</text>')
    for i in range(13):
        yy = -py_ + 2 * py_ * i / 12
        U, V = c.p((gx - 0.7, yy, bar_z + ps + 25))
        b.append(f'<circle cx="{U:.1f}" cy="{V:.1f}" r="2.6" fill="{LED}"/>')
    # near post, near rail, back rail
    b += box(c, gx - ps / 2, gx + ps / 2, -py_ - ps, -py_, 0, p["pivot_z"] + 30, FRAME_L, FRAME, FRAME)
    b += box(c, 0, L + 2 * T, -hw - T, -hw, 0, sh, RAIL_L, RAIL, RAIL)
    b += box(c, 0, T, -hw, hw, 0, sh, RAIL_L, RAIL, RAIL)
    U, V = c.p((p["tee_x"], 0, su + GOLF_R))
    b.append(f'<circle cx="{U:.1f}" cy="{V:.1f}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    # callouts
    marks = [
        ((p["tee_x"], -hw, su), (-30, 40), "tee: give the big ball a swing, then putt"),
        ((gx, by, bz), (-80, -40), f"the New Year's ball: {p['ball_d']} across, a soft foam or printed shell in mirror tape"),
        ((gx, -py_ - ps, p["pivot_z"] - 20), (60, 10), "Times Square gantry: two posts and a crossbar, the countdown sign and LED strings"),
        ((gx + 40, 0, su), (60, 60), "swing it, then time the putt: hit the ball and you're knocked off line"),
        ((cx_, 0, su), (50, -40), "the cup, past the swing"),
    ]
    for i, (P, (dx, dy), _) in enumerate(marks):
        X, Y = c.p(P)
        b.append(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{X + dx:.1f}" y2="{Y + dy:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="3" fill="{INK}"/>')
        b.append(f'<circle cx="{X + dx:.1f}" cy="{Y + dy:.1f}" r="13" fill="{INK}"/>')
        b.append(t(X + dx, Y + dy + 5, str(i + 1), 14, "#fff", "middle", "bold"))
    for i, (_, _, txt) in enumerate(marks):
        y = 1075 + i * 25
        b.append(f'<circle cx="62" cy="{y - 5}" r="10" fill="{INK}"/>')
        b.append(t(62, y, str(i + 1), 12, "#fff", "middle", "bold"))
        b.append(t(80, y, txt, 15, INK))
    # ---------- front view: looking down the lane at the gantry ----------
    fx, S = 1330, 4.0
    b.append(t(fx, 150, "Looking down the lane at the gantry (cm)", 20, INK, weight="bold"))
    cxp, base = fx + 260, 150 + 40 + (p["pivot_z"] + 30) * S
    Yf = lambda y: cxp - y * S
    Zf = lambda z: base - z * S
    b.append(f'<line x1="{Yf(hw + 30):.1f}" y1="{Zf(0):.1f}" x2="{Yf(-hw - 30):.1f}" y2="{Zf(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{Yf(hw):.1f}" y="{Zf(su):.1f}" width="{w * S:.1f}" height="{su * S:.1f}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    for s_ in (1, -1):
        b.append(f'<rect x="{Yf(s_ * (py_ + ps) if s_ > 0 else -py_):.1f}" y="{Zf(p["pivot_z"] + 30):.1f}" width="{ps * S:.1f}" height="{(p["pivot_z"] + 30) * S:.1f}" fill="{FRAME}"/>')
        b.append(f'<rect x="{Yf(s_ * (hw + T) if s_ > 0 else -hw):.1f}" y="{Zf(sh):.1f}" width="{T * S:.1f}" height="{sh * S:.1f}" fill="{RAIL}"/>')
    b.append(f'<rect x="{Yf(py_ + ps):.1f}" y="{Zf(p["pivot_z"] + ps):.1f}" width="{2 * (py_ + ps) * S:.1f}" height="{ps * S:.1f}" fill="{FRAME}"/>')
    b.append(f'<rect x="{Yf(py_):.1f}" y="{Zf(p["pivot_z"] + ps + 24):.1f}" width="{2 * py_ * S:.1f}" height="{24 * S:.1f}" fill="#14213d"/>')
    b.append(t(Yf(0), Zf(p["pivot_z"] + ps + 12) + 6, "10 · 9 · 8 · 7 · 6", 22, "#ffd34d", "middle", "bold"))
    for yy in (p["amp"], 0, -p["amp"]):
        a = math.asin(yy / p["L"])
        yb, zb = p["L"] * math.sin(a), p["pivot_z"] - p["L"] * math.cos(a)
        op = "1" if yy == 0 else "0.35"
        b.append(f'<line x1="{Yf(0):.1f}" y1="{Zf(p["pivot_z"]):.1f}" x2="{Yf(yb):.1f}" y2="{Zf(zb):.1f}" stroke="{INK}" stroke-width="1.4" stroke-opacity="{op}"/>')
        b.append(f'<circle cx="{Yf(yb):.1f}" cy="{Zf(zb):.1f}" r="{p["ball_d"] / 2 * S:.1f}" fill="{GOLD}" fill-opacity="{op}" stroke="{GOLD_D}"/>')
    b.append(f'<circle cx="{Yf(0) + 40:.1f}" cy="{Zf(su + GOLF_R):.1f}" r="{GOLF_R * S:.1f}" fill="#fff" stroke="{INK}"/>')
    b.append(dim(Yf(-hw - 20), Zf(p["pivot_z"]), Yf(-hw - 20), Zf(zc), f"cord {p['L']:.0f}", 14, INK2, size=13))
    b.append(dim(Yf(p["amp"]), Zf(0) + 28, Yf(-p["amp"]), Zf(0) + 28, f"swing ±{p['amp']}", 12, INK2, size=13))
    b.append(dim(Yf(hw), Zf(0) + 58, Yf(-hw), Zf(0) + 58, f"lane {w}", 12, INK2, size=13))
    b.append(dim(Yf(hw + 26), Zf(0), Yf(hw + 26), Zf(p["pivot_z"]), f"{p['pivot_z']} to the bar", 14, INK2, size=13, side=-1))
    b.append(t(Yf(0), Zf(su) + 20, f"ball {p['clear']:g} above the grass: it blocks a golf ball", 12, INK2, "middle"))
    # ---------- the numbers ----------
    ny = base + 110
    b.append(t(fx, ny, "The numbers (physics; estimates, not measured)", 20, INK, weight="bold"))
    rows = [
        f"One swing back and forth: {p['T']:.1f} s ({p['L']:.0f} cm cord).",
        f"Untimed, a putt down the middle meets the ball about {blocked_share() * 100:.0f}% of the time",
        "(more for a slow putt): timing it is the skill.",
        "A light shell stops swinging within a minute, so the rule is",
        "\"swing it, then putt\". A 300–500 g ball keeps going longest.",
        "",
        "Rough materials (not a cut list):",
        "  lane: about 1 × 12 mm sheet (deck, rails, ribs);",
        "  gantry: 2 posts 6 × 6 × 140 and a bar ≈ 90 (timber or 12 mm",
        "  ply boxes), screwed to the lane's rails, braced at the feet;",
        "  the ball: a printed or foam sphere, mirror tape, a swivel;",
        "  grass ≈ 1.7 m², an LED string, the cup (uPVC 10 cm + pad).",
    ]
    for i, r_ in enumerate(rows):
        b.append(t(fx, ny + 30 + i * 22, r_, 14.5, INK2))
    b.append(t(40, Hd - 14, "Claude's sketch of an idea for hole 8, 17 Dec: nothing decided. Sizes are a starting point.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 8 idea: The Ball Drop", b), Wd, Hd


if __name__ == "__main__":
    print(f"cord {p['L']:.1f} cm, period {p['T']:.2f} s, blocked {blocked_share() * 100:.0f}% (centre line, untimed)")
    os.makedirs(os.path.join(ROOT, "holes", "08-ball-drop"), exist_ok=True)
    svg, w, h = look()
    render(svg, w, h, os.path.join(ROOT, "holes", "08-ball-drop", "look"))
