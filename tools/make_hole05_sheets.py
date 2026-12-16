#!/usr/bin/env python3
"""Hole 5 (the deck's "wooden ramp"): four ways to play a ramp with several holes in it.

Usage:  python3 tools/make_hole05_sheets.py
Writes: holes/05-arcade-board/ideas.svg and .png

Ideas, not designs: every size is a first guess to show how each one plays, in cm.
The putt-strength bands come from the simple model below (carpet drag 0.6 m/s^2 from doc 14,
painted plywood 0.15 m/s^2 from the 3D model notes). Test with a real plank before cutting.
Must match holes/05-arcade-board/working-sheet.md. PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import render, wrap_svg, t, dim, ROOT, INK, INK2, INK3, PAPER, LINE, EST  # noqa: E402

WOOD, WOOD_D, WOOD_L = "#dcbc8e", "#c39a62", "#ecd7b6"
HOLE, GUT = "#2b2f38", "#9aa3b2"
RED, GREEN, BLUE, AMBER = "#c8323c", "#3f8f4a", "#2f6fa8", "#d08a1e"
STREET = "#8d929b"

# ---------------------------------------------------------------- the ball model ------------
G, R_BALL = 9.81, 0.02135
DRAG_CARPET, DRAG_HARD = 0.6, 0.15


def v_catch(width_m, angle_deg):
    """Fastest a centred ball can cross a hole or gap of this width and still drop in (simple fall model)."""
    gn = G * math.cos(math.radians(angle_deg))
    return max(0.0, (width_m - R_BALL) / math.sqrt(2 * R_BALL / gn))


def outcome(v_putt, angle, approach, gaps, width, top):
    """Where a straight putt ends on a ramp with gaps across it (all in metres along the slope)."""
    s5 = 5 / 7 * G * math.sin(math.radians(angle))
    a_up, a_dn = s5 + DRAG_HARD, s5 - DRAG_HARD
    v0sq = v_putt ** 2 - 2 * DRAG_CARPET * approach
    if v0sq <= 0:
        return "back"
    stop = v0sq / (2 * a_up)
    vc = v_catch(width, angle)
    for k, s in enumerate(gaps):
        if stop <= s:
            break
        if math.sqrt(v0sq - 2 * a_up * s) < vc:
            return k
    if stop > top:
        return "over"
    for k in reversed([k for k, s in enumerate(gaps) if s + width < stop]):
        if math.sqrt(2 * a_dn * (stop - (gaps[k] + width))) < vc:
            return k
    return "back"


def bands(angle, approach, gaps, width, top):
    """Putt-strength bands, as the distance the same putt would roll on flat carpet (m)."""
    out, prev, start = [], None, None
    for i in range(80, 600):
        v = i / 100
        o = outcome(v, angle, approach, gaps, width, top)
        if o != prev:
            if prev is not None:
                out.append((prev, start, v))
            prev, start = o, v
    out.append((prev, start, 6.0))
    eq = lambda v: v * v / (2 * DRAG_CARPET)
    return [(o, eq(a), eq(b)) for o, a, b in out]


# ---------------------------------------------------------------- the four ideas (cm) ------
A = {"approach": 150, "angle": 15, "slope": 115, "w": 60, "gaps": (25, 55, 85), "gap_w": 10,
     "labels": ("3", "2", "1"), "gutter": 12, "sign_h": 60}
B = {"approach": 150, "angle": 15, "slope": 115, "w": 90, "gutter": 12, "sign_h": 60, "hole_d": 10.8,
     "holes": [(25, -30, "3"), (25, 0, "3"), (25, 30, "3"), (55, -15, "2"), (55, 15, "2"), (85, 0, "1")]}
C = {"approach": 100, "angle": 7, "slope": 170, "w": 90, "gutter": 12, "sign_h": 45, "hole_d": 10.8,
     "traps": [(35, -24), (52, 22), (88, -6), (112, 26), (122, -28), (150, 24)], "cup": (150, -4)}
D = {"approach": 120, "angle": 10, "slope": 95, "w": 60, "down_angle": 12, "down": 70, "slot_d": 14,
     "slots": ("3", "2", "1", "2", "3"), "peg_pitch": 7.1}


def bands_A():
    return bands(A["angle"], A["approach"] / 100, [g / 100 for g in A["gaps"]], A["gap_w"] / 100,
                 A["slope"] / 100)


# ---------------------------------------------------------------- drawing helpers ----------
def rect(x, y, w, h, fill, stroke=INK, sw=1.2, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circ(x, y, r, fill, stroke=INK, sw=1.2, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x0, y0, x1, y1, stroke=INK, sw=1.2, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def poly(pts, fill, stroke=INK, sw=1.2, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def pline(pts, stroke=INK, sw=1.6, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def arrow(x0, y0, x1, y1, colour=INK2, sw=1.6, dashed=True):
    ang = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - 9 * math.cos(ang), y1 - 9 * math.sin(ang)
    px, py = -math.sin(ang) * 4.5, math.cos(ang) * 4.5
    da = ' stroke-dasharray="6 4"' if dashed else ""
    return (line(x0, y0, hx, hy, colour, sw, da)
            + poly([(x1, y1), (hx + px, hy + py), (hx - px, hy - py)], colour, colour, 1))


def ball(x, y, r=5.5):
    return circ(x, y, r, "#ffffff", INK, 1.2)


def text_block(x, y, lines, size=13.5, gap=19, width_chars=None):
    out = []
    for i, (label, body) in enumerate(lines):
        yy = y + i * gap
        if label:
            out.append(t(x, yy, label, size, INK, weight="bold"))
            out.append(t(x + 118, yy, body, size, INK2))
        else:
            out.append(t(x + 118, yy, body, size, INK2))
    return out


class Frame:
    """Plan and side view of one idea. x runs from the tee end; plan y is across the hole (cm)."""

    def __init__(self, ox, plan_cy, side_base, S):
        self.ox, self.cy, self.base, self.S = ox, plan_cy, side_base, S

    def X(self, cm):
        return self.ox + cm * self.S

    def Y(self, cm):
        return self.cy + cm * self.S

    def Z(self, cm):
        return self.base - cm * self.S


def ramp_xz(f, approach, angle, s):
    """Horizontal x and height z (cm) of a point s cm up a ramp that starts at `approach`."""
    a = math.radians(angle)
    return approach + s * math.cos(a), s * math.sin(a)


def side_profile(f, pts_xz, fill=WOOD):
    pts = [(f.X(x), f.Z(z)) for x, z in pts_xz]
    pts += [(f.X(pts_xz[-1][0]), f.Z(0)), (f.X(pts_xz[0][0]), f.Z(0))]
    return poly(pts, fill, INK, 1.2)


def sign(f, x_cm, z_top_cm, h_cm, label, colour=RED, w_cm=None):
    """The backboard sign, drawn in side view as a post with a panel."""
    out = [rect(f.X(x_cm), f.Z(z_top_cm + h_cm), 3 * f.S, (z_top_cm + h_cm) * f.S, colour, INK, 1)]
    out.append(t(f.X(x_cm) + 10, f.Z(z_top_cm + h_cm) + 14, label, 12, colour, weight="bold"))
    return out


# ---------------------------------------------------------------- panels --------------------
PW = 880
S = 2.35          # px per cm, the same in every panel so the four ideas compare at a glance
SIGN_DRAWN = 35   # how much of the back sign the side views show above the ramp top (cm)


def head(px, py, letter, name, sub):
    return [t(px + 30, py + 40, f"{letter}  {name}", 25, INK, weight="bold"),
            t(px + 30, py + 66, sub, 15, INK2),
            t(px + 30, py + 100, "From above", 13, INK3, weight="bold")]


def frame_for(px, py, w, top_cm, below_plan=55):
    """Plan under the heading, then the side view under the plan."""
    plan_top = py + 140
    cy = plan_top + w / 2 * S
    plan_bottom = plan_top + w * S
    side_label = plan_bottom + below_plan + 22
    base = side_label + 22 + top_cm * S
    return Frame(px + 46, cy, base, S), plan_bottom, side_label


def lane_outline(f, w, length, colour=INK):
    """Side rails and back rail of the lane, from the tee end to `length` (cm)."""
    return [rect(f.X(0) - 3, f.Y(-w / 2) - 3, length * S + 3, 3, colour, colour, 0),
            rect(f.X(0) - 3, f.Y(w / 2), length * S + 3, 3, colour, colour, 0),
            rect(f.X(0) - 3, f.Y(-w / 2) - 3, 3, w * S + 6, colour, colour, 0)]


def tee(f, w):
    return [ball(f.X(20), f.Y(0)), t(f.X(20), f.Y(0) + 22, "tee", 12, INK2, "middle")]


def top_dims(f, w, parts):
    """Dimension lines above the plan: parts = [(x0, x1, label), ...] in cm."""
    return [dim(f.X(a), f.Y(-w / 2) - 16, f.X(c), f.Y(-w / 2) - 16, lab, 11, INK2, size=12, side=-1)
            for a, c, lab in parts]


def panel_A(px, py):
    b = head(px, py, "A", "The Ladder: how hard you hit",
             "Coney Island boardwalk: the Skee Roll photo, putted, with gaps across the ramp instead of round holes")
    ang, ap, sl, w = A["angle"], A["approach"], A["slope"], A["w"]
    x_top, z_top = ramp_xz(None, ap, ang, sl)
    f, pb, sy = frame_for(px, py, w, z_top + SIGN_DRAWN, below_plan=62)
    # plan
    b.append(rect(f.X(0), f.Y(-w / 2), ap * S, w * S, WOOD_L))
    for k in range(1, 12):  # boardwalk plank lines along the lane
        yy = -w / 2 + k * w / 12
        b.append(line(f.X(0), f.Y(yy), f.X(ap), f.Y(yy), "#cdb08a", 0.8))
    b.append(rect(f.X(ap), f.Y(-w / 2), (x_top - ap) * S, w * S, WOOD))
    for s, lab in zip(A["gaps"], A["labels"]):
        x0, _ = ramp_xz(f, ap, ang, s)
        x1, _ = ramp_xz(f, ap, ang, s + A["gap_w"])
        b.append(rect(f.X(x0), f.Y(-w / 2 + 3), (x1 - x0) * S, (w - 6) * S, HOLE, HOLE, 0))
        b.append(t(f.X((x0 + x1) / 2), f.Y(w / 2) + 22, lab, 17, INK, "middle", "bold"))
    b.append(rect(f.X(x_top), f.Y(-w / 2), A["gutter"] * S, w * S, GUT))
    b.append(rect(f.X(x_top + A["gutter"]), f.Y(-w / 2 - 8), 3 * S, (w + 16) * S, RED, INK, 1))
    b += lane_outline(f, w, x_top + A["gutter"]) + tee(f, w)
    b.append(t(f.X(x_top + A["gutter"] + 3) + 10, f.Y(-8), "sign", 12, RED))
    b.append(t(f.X(x_top + A["gutter"] + 3) + 10, f.Y(8), "gutter", 12, INK2))
    b.append(t(f.X(x_top + A["gutter"] + 3) + 10, f.Y(8) + 16, "= miss", 12, INK2))
    b.append(t(f.X(ap) - 6, f.Y(w / 2) + 22, "score:", 13, INK2, "end"))
    b.append(arrow(f.X(x_top - 8), f.Y(w / 2) + 4, f.X(x_top - 8), f.Y(w / 2) + 40, INK2, 1.4, False))
    b.append(t(f.X(x_top - 8) - 8, f.Y(w / 2) + 54, "caught balls roll out a side window", 12, INK2, "end"))
    b += top_dims(f, w, [(0, ap, f"{ap} flat"), (ap, x_top, f"ramp {ang}°, {sl} long"),
                         (x_top, x_top + A["gutter"] + 3, "")])
    b.append(dim(f.X(0) - 18, f.Y(-w / 2), f.X(0) - 18, f.Y(w / 2), f"{w}", 11, INK2, size=12, side=-1))
    # side view
    b.append(t(px + 30, sy, "From the side", 13, INK3, weight="bold"))
    pts = [(0, 0), (ap, 0)] + [ramp_xz(f, ap, ang, s) for s in range(0, sl + 1, 5)]
    b.append(side_profile(f, pts))
    for s in A["gaps"]:
        xa, za = ramp_xz(f, ap, ang, s)
        xb, zb = ramp_xz(f, ap, ang, s + A["gap_w"])
        b.append(poly([(f.X(xa), f.Z(za)), (f.X(xb), f.Z(zb)), (f.X(xb), f.Z(zb) + 5), (f.X(xa), f.Z(za) + 5)],
                      HOLE, HOLE, 0))
    b.append(pline([(f.X(ap + 22), f.Z(3)), (f.X(x_top - 6), f.Z(7))], INK3, 1.2, 'stroke-dasharray="4 3"'))
    b.append(t(f.X(x_top), f.Z(0) + 18, "a tray under the gaps carries caught balls out", 11.5, INK3, "end"))
    b.append(rect(f.X(x_top), f.Z(z_top), A["gutter"] * S, z_top * S, GUT, INK, 1))
    b.append(rect(f.X(x_top + A["gutter"]), f.Z(z_top + SIGN_DRAWN), 3 * S, (z_top + SIGN_DRAWN) * S, RED, INK, 1))
    b.append(dim(f.X(x_top + A["gutter"] + 12), f.Z(0), f.X(x_top + A["gutter"] + 12), f.Z(z_top),
                 f"{z_top:.0f}", 12, INK2, size=12, side=-1))
    b.append(ball(f.X(20), f.Z(0) - 5.5))
    b.append(arrow(f.X(36), f.Z(0) - 14, f.X(ap - 12), f.Z(0) - 14, INK2))
    xs, zs = ramp_xz(f, ap, ang, 62)
    b.append(arrow(f.X(ap + 4), f.Z(6) - 16, f.X(xs), f.Z(zs) - 16, BLUE))
    b.append(t(f.X(ap - 4), f.Z(zs) - 40, "slows, stops and drops back", 12, BLUE, "end"))
    b.append(t(f.X(ap - 4), f.Z(zs) - 25, "into the gap just below", 12, BLUE, "end"))
    # strength bar
    by = f.base + 52
    b.append(t(px + 30, by, "Which gap? Only how hard you hit decides it (model, straight putt from the tee)", 13, INK3,
               weight="bold"))
    x0b, x1b, lo, hi = px + 46, px + PW - 40, 1.5, 6.5
    XB = lambda m: x0b + (min(max(m, lo), hi) - lo) / (hi - lo) * (x1b - x0b)
    cols = {"back": "#e7e9ee", 0: "#bfe0c3", 1: "#86c592", 2: "#3f8f4a", "over": "#f2c9c9"}
    names = {"back": "back to you", 0: "3", 1: "2", 2: "1", "over": "over: miss"}
    for o, a, c in bands_A():
        if c < lo:
            continue
        b.append(rect(XB(a), by + 14, XB(c) - XB(a), 30, cols[o], "#ffffff", 1.5))
        b.append(t((XB(a) + XB(c)) / 2, by + 34, names[o], 13.5, "#ffffff" if o == 2 else INK, "middle", "bold"))
    for m in range(2, 7):
        b.append(line(XB(m), by + 44, XB(m), by + 50, INK2, 1))
        b.append(t(XB(m), by + 64, f"{m} m", 12, INK2, "middle"))
    b.append(t(px + 46, by + 86, "Putt strength, as the distance the same putt would roll on flat carpet. Each band is about 1 m "
               "wide, so a", 12, INK3))
    b.append(t(px + 46, by + 102, "typical player lands in the band they aim for roughly half the time. Model estimates: "
               "test on a plank first.", 12, INK3))
    y = by + 136
    lines = [
        ("How it plays", "One putt each. Too soft rolls back to you; too hard flies into the gutter."),
        ("", "Wherever the ball stops, it drops into the gap just below. Score 3, 2 or 1."),
        ("Skill or luck", "All pace, no aim, so children get the same chance as adults."),
        ("Time", "About 15 s a player: the quickest hole on the course."),
        ("Build", "Easiest: two side boards, planks with 10 cm gaps, a tray below. No hole saw."),
        ("Watch for", "Hole 4 already scores targets by aim, so this one is the pace hole."),
    ]
    b += text_block(px + 30, y, lines)
    return b, y + len(lines) * 19


def panel_B(px, py):
    b = head(px, py, "B", "The Arcade Board: where and how hard",
             "The Skee Roll photo as a putt: round holes in a 3-2-1 pyramid on a wider ramp")
    ang, ap, sl, w = B["angle"], B["approach"], B["slope"], B["w"]
    x_top, z_top = ramp_xz(None, ap, ang, sl)
    f, pb, sy = frame_for(px, py, w, z_top + SIGN_DRAWN, below_plan=10)
    b.append(rect(f.X(0), f.Y(-w / 2), ap * S, w * S, WOOD_L))
    b.append(rect(f.X(ap), f.Y(-w / 2), (x_top - ap) * S, w * S, WOOD))
    for s, y, lab in B["holes"]:
        x, _ = ramp_xz(f, ap, ang, s + B["hole_d"] / 2)
        b.append(circ(f.X(x), f.Y(y), B["hole_d"] / 2 * S, HOLE, RED, 2.2))
        b.append(t(f.X(x) + B["hole_d"] / 2 * S + 5, f.Y(y) + 5, lab, 14, INK, weight="bold"))
    b.append(rect(f.X(x_top), f.Y(-w / 2), B["gutter"] * S, w * S, GUT))
    b.append(rect(f.X(x_top + B["gutter"]), f.Y(-w / 2 - 8), 3 * S, (w + 16) * S, RED, INK, 1))
    b += lane_outline(f, w, x_top + B["gutter"]) + tee(f, w)
    b += top_dims(f, w, [(0, ap, f"{ap} flat"), (ap, x_top, f"ramp {ang}°, {sl} long"),
                         (x_top, x_top + B["gutter"] + 3, "")])
    b.append(dim(f.X(0) - 18, f.Y(-w / 2), f.X(0) - 18, f.Y(w / 2), f"{w}", 11, INK2, size=12, side=-1))
    b.append(t(f.X(x_top + B["gutter"] + 3) + 10, f.Y(-8), "sign", 12, RED))
    b.append(t(f.X(x_top + B["gutter"] + 3) + 10, f.Y(8), "gutter", 12, INK2))
    b.append(t(f.X(x_top + B["gutter"] + 3) + 10, f.Y(8) + 16, "= miss", 12, INK2))
    xa, _ = ramp_xz(f, ap, ang, 88)
    b.append(arrow(f.X(28), f.Y(0), f.X(xa), f.Y(-1), INK3, 1.2))
    b.append(arrow(f.X(28), f.Y(2), f.X(ramp_xz(f, ap, ang, 58)[0]), f.Y(14), INK3, 1.2))
    b.append(t(px + 30, sy, "From the side", 13, INK3, weight="bold"))
    pts = [(0, 0), (ap, 0)] + [ramp_xz(f, ap, ang, s) for s in range(0, sl + 1, 5)]
    b.append(side_profile(f, pts))
    for s in sorted({h[0] for h in B["holes"]}):
        xa_, za = ramp_xz(f, ap, ang, s)
        xb_, zb = ramp_xz(f, ap, ang, s + B["hole_d"])
        b.append(rect(f.X(xa_), f.Z(za) - 1, (xb_ - xa_) * S, 6.4 * S, "#59606e", INK, 0.8))
    b.append(t(f.X(x_top), f.Z(0) + 18, "a cup under each hole (110 mm pipe offcut, soft bottom)", 11.5, INK3, "end"))
    b.append(rect(f.X(x_top), f.Z(z_top), B["gutter"] * S, z_top * S, GUT, INK, 1))
    b.append(rect(f.X(x_top + B["gutter"]), f.Z(z_top + SIGN_DRAWN), 3 * S, (z_top + SIGN_DRAWN) * S, RED, INK, 1))
    b.append(ball(f.X(20), f.Z(0) - 5.5))
    y = f.base + 60
    lines = [
        ("How it plays", "One putt each. Line picks the column, strength picks the row."),
        ("", "Off line, the ball slips between holes and rolls back to you: score 4."),
        ("Skill or luck", "Aim and pace, with some luck when a ball clips a rim."),
        ("Time", "About 20 s a player; the ball is lifted out of its cup."),
        ("Build", "Easy: a hole saw (already on hole 1's list) and six pipe-offcut cups."),
        ("The rule", "A slow ball drops into the first hole it rolls over. At 15°, a hole straight"),
        ("", "above another must be ≥ 42 cm further up, or it never gets a ball: stagger them."),
        ("Watch for", "Plays a lot like hole 4's three-hole marquee. Keep one of the two"),
        ("", "for 'aim at a target', and make the other about pace."),
    ]
    b += text_block(px + 30, y, lines)
    return b, y + len(lines) * 19


def panel_C(px, py):
    b = head(px, py, "C", "Manhole Dash: dodge the holes",
             "The Pac-Man board turned into golf: the holes are traps, and one cup waits at the top")
    ang, ap, sl, w = C["angle"], C["approach"], C["slope"], C["w"]
    x_top, z_top = ramp_xz(None, ap, ang, sl)
    f, pb, sy = frame_for(px, py, w, z_top + SIGN_DRAWN, below_plan=10)
    b.append(rect(f.X(0), f.Y(-w / 2), ap * S, w * S, "#a7acb4"))
    b.append(rect(f.X(ap), f.Y(-w / 2), (x_top - ap) * S, w * S, STREET))
    for k in (-1, 1):
        b.append(line(f.X(0), f.Y(k * 2), f.X(x_top), f.Y(k * 2), "#f1c232", 1.5, 'stroke-dasharray="14 10"'))
    for s, y in C["traps"]:
        x, _ = ramp_xz(f, ap, ang, s)
        b.append(circ(f.X(x), f.Y(y), C["hole_d"] / 2 * S, HOLE, "#5b5f66", 3))
        b.append(circ(f.X(x), f.Y(y), C["hole_d"] / 2 * S + 3, "none", "#c3c6cc", 1.2, 'stroke-dasharray="3 2"'))
    cs, cy = C["cup"]
    xc, _ = ramp_xz(f, ap, ang, cs)
    b.append(circ(f.X(xc), f.Y(cy), C["hole_d"] / 2 * S, "#ffffff", INK, 2))
    b.append(line(f.X(xc), f.Y(cy), f.X(xc) + 4, f.Y(cy) - 34, INK, 1.6))
    b.append(poly([(f.X(xc) + 4, f.Y(cy) - 34), (f.X(xc) + 22, f.Y(cy) - 28), (f.X(xc) + 4, f.Y(cy) - 22)], RED, INK, 1))
    b.append(rect(f.X(x_top), f.Y(-w / 2), C["gutter"] * S, w * S, GUT))
    b.append(rect(f.X(x_top + C["gutter"]), f.Y(-w / 2 - 8), 3 * S, (w + 16) * S, BLUE, INK, 1))
    b += lane_outline(f, w, x_top + C["gutter"]) + tee(f, w)
    b.append(pline([(f.X(26), f.Y(0)), (f.X(ap + 40), f.Y(6)), (f.X(ap + 80), f.Y(10)), (f.X(xc - 6), f.Y(cy + 2))],
                   INK, 1.4, 'stroke-dasharray="6 4"'))
    b += top_dims(f, w, [(0, ap, f"{ap} flat"), (ap, x_top, f"gentle ramp {ang}°, {sl} long"),
                         (x_top, x_top + C["gutter"] + 3, "")])
    b.append(dim(f.X(0) - 18, f.Y(-w / 2), f.X(0) - 18, f.Y(w / 2), f"{w}", 11, INK2, size=12, side=-1))
    b.append(t(f.X(x_top + C["gutter"] + 3) + 10, f.Y(-8), "back wall", 12, BLUE))
    b.append(t(f.X(x_top + C["gutter"] + 3) + 10, f.Y(8), "or gutter", 12, INK2))
    b.append(t(px + 30, sy, "From the side", 13, INK3, weight="bold"))
    pts = [(0, 0), (ap, 0)] + [ramp_xz(f, ap, ang, s) for s in range(0, sl + 1, 5)]
    b.append(side_profile(f, pts, "#b9bdc4"))
    b.append(rect(f.X(x_top), f.Z(z_top), C["gutter"] * S, z_top * S, GUT, INK, 1))
    b.append(rect(f.X(x_top + C["gutter"]), f.Z(z_top + SIGN_DRAWN), 3 * S, (z_top + SIGN_DRAWN) * S, BLUE, INK, 1))
    b.append(dim(f.X(x_top + C["gutter"] + 12), f.Z(0), f.X(x_top + C["gutter"] + 12), f.Z(z_top),
                 f"{z_top:.0f}", 12, INK2, size=12, side=-1))
    b.append(ball(f.X(20), f.Z(0) - 5.5))
    y = f.base + 60
    lines = [
        ("How it plays", "Real golf: get past the manholes into the cup at the top. Fall into a"),
        ("", "manhole and 'the sewer spits you back': +1 stroke, play again from the tee."),
        ("", "A ball that stops on the ramp rolls back off it toward you: the ramp is ≥ 5°."),
        ("Skill or luck", "A line through the gaps plus enough pace; luck when a ball clips a trap."),
        ("Time", "2–3 min a group: several tries each. Cap it at 4 strokes."),
        ("Build", "Medium: a 2.8 m street, six traps with cups or a tray below, printed"),
        ("", "manhole rims (flush, or slow balls stop against them)."),
        ("Watch for", "Traps near the cup catch most balls, because the ball is slowest there."),
        ("", "Pac-Man is a trademark: borrow the idea, not the characters."),
        ("", "If the rope-steering game is the appeal, it's a life-sized game, not golf."),
    ]
    b += text_block(px + 30, y, lines)
    return b, y + len(lines) * 19


def panel_D(px, py):
    b = head(px, py, "D", "Putt and Drop: skill up, luck down",
             "Both photos at once: putt over a crest, then the ball rattles down a peg board into a slot")
    ang, ap, sl, w = D["angle"], D["approach"], D["slope"], D["w"]
    xc, zc = ramp_xz(None, ap, ang, sl)
    da = math.radians(D["down_angle"])
    xd, zd = xc + D["down"] * math.cos(da), zc - D["down"] * math.sin(da)
    f, pb, sy = frame_for(px, py, w, zc + 8, below_plan=10)
    b.append(rect(f.X(0), f.Y(-w / 2), ap * S, w * S, WOOD_L))
    b.append(rect(f.X(ap), f.Y(-w / 2), (xc - ap) * S, w * S, WOOD))
    b.append(rect(f.X(xc), f.Y(-w / 2), (xd - xc) * S, w * S, "#1f2a44"))
    p, row, xx = D["peg_pitch"], 0, xc + 8
    while xx < xd - 6:
        yy = -w / 2 + 5 + ((p / 2) if row % 2 else 0)
        while yy < w / 2 - 4:
            b.append(circ(f.X(xx), f.Y(yy), 2.0, "#f1c232", "#f1c232", 0))
            yy += p
        xx += 6.2 * math.cos(da)
        row += 1
    sw = w / len(D["slots"])
    for i, lab in enumerate(D["slots"]):
        y0 = -w / 2 + i * sw
        b.append(rect(f.X(xd), f.Y(y0), D["slot_d"] * S, sw * S, "#e9ecf1", INK, 1))
        b.append(t(f.X(xd + D["slot_d"] / 2), f.Y(y0 + sw / 2) + 5, lab, 14, INK, "middle", "bold"))
    b += lane_outline(f, w, xd + D["slot_d"]) + tee(f, w)
    b += top_dims(f, w, [(0, ap, f"{ap} flat"), (ap, xc, f"up {ang}°"), (xc, xd, f"pegs, down {D['down_angle']}°"),
                         (xd, xd + D["slot_d"], "")])
    b.append(dim(f.X(0) - 18, f.Y(-w / 2), f.X(0) - 18, f.Y(w / 2), f"{w}", 11, INK2, size=12, side=-1))
    b.append(t(f.X(xd + D["slot_d"]) + 10, f.Y(-8), "slots", 12, INK2))
    b.append(t(f.X(xd + D["slot_d"]) + 10, f.Y(8), "and tray", 12, INK2))
    b.append(t(px + 30, sy, "From the side", 13, INK3, weight="bold"))
    pts = [(0, 0), (ap, 0)] + [ramp_xz(f, ap, ang, s) for s in range(0, sl + 1, 5)] + [(xd, zd), (xd + D["slot_d"], zd)]
    b.append(side_profile(f, pts))
    b.append(line(f.X(xc), f.Z(zc), f.X(xd), f.Z(zd), "#1f2a44", 3))
    b.append(ball(f.X(20), f.Z(0) - 5.5))
    b.append(t(f.X(xc), f.Z(zc) - 12, "crest", 12, INK2, "middle"))
    b.append(dim(f.X(xd + D["slot_d"] + 12), f.Z(0), f.X(xd + D["slot_d"] + 12), f.Z(zc), f"{zc:.0f}", 12, INK2,
                 size=12, side=-1))
    y = f.base + 60
    lines = [
        ("How it plays", "One putt each. Too soft rolls back to you (+1, try again). Over the"),
        ("", "crest, the ball bounces through the pegs into a slot: 3, 2, 1, 2, 3."),
        ("Skill or luck", "Mostly luck: the great equaliser, and the best show for the queue."),
        ("Time", "About 20 s a player."),
        ("Build", "Hardest: ≈ 90 pegs 7.1 cm apart, drilled through a jig, standing ≥ 3.5 cm"),
        ("", "proud; slots ≥ 5.5 cm wide; the crest must not hold a slow ball."),
        ("", "Numbers from the earlier plinko research (doc 14, in the backlog)."),
        ("Watch for", "Luck holes are seasoning: one or two on a course is plenty."),
        ("", "If hole 4 or 9 also turns out luck-heavy, pick A or B here instead."),
    ]
    b += text_block(px + 30, y, lines)
    return b, y + len(lines) * 19


def ideas_sheet():
    W = 40 + PW + 40 + PW + 40
    top = 140
    body_a, end_a = panel_A(40, top)
    body_b, end_b = panel_B(40 + PW + 40, top)
    h1 = max(end_a, end_b) - top + 30
    top2 = top + h1 + 30
    body_c, end_c = panel_C(40, top2)
    body_d, end_d = panel_D(40 + PW + 40, top2)
    h2 = max(end_c, end_d) - top2 + 30
    H = int(math.ceil(top2 + h2 + 60))
    frames = []
    for (px, py, h, colour) in ((40, top, h1, GREEN), (80 + PW, top, h1, AMBER),
                                (40, top2, h2, BLUE), (80 + PW, top2, h2, RED)):
        frames += [rect(px, py, PW, h, "#ffffff", LINE, 1.2, 'rx="10"'), rect(px, py, 8, h, colour, colour, 0, 'rx="4"')]
    b = [t(40, 56, "Hole 5, the wooden ramp: four ways to play a ramp with several holes in it", 30, INK, weight="bold"),
         t(40, 90, "Ideas to choose from, not designs. All four drawn at the same scale, sizes in cm, first guesses. "
                   "The question each answers: what decides which hole the ball ends in?", 16, INK2),
         t(40, 114, "A: how hard you hit.   B: where you aim, and how hard.   C: whether you dodge the traps.   "
                    "D: mostly luck.   Working sheet: holes/05-arcade-board/working-sheet.md", 16, INK2)]
    b += frames + body_a + body_b + body_c + body_d
    b.append(t(40, H - 26, "Ball model: carpet drag 0.6 m/s² (doc 14), painted plywood 0.15 m/s² (3D model notes); a centred "
                           "ball drops into a 10.8 cm hole only below ≈ 1.3 m/s, a 10 cm gap below ≈ 1.2 m/s. "
                           "Estimates, not measured.", 13, INK3))
    return wrap_svg(W, H, "Hole 5: four ways to play", b), W, H


if __name__ == "__main__":
    svg, w, h = ideas_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "05-arcade-board", "ideas"))
    print("Idea A bands (flat-carpet putt length, m):")
    for o, a, c in bands_A():
        print(f"  {o!s:6s} {a:.1f}-{c:.1f}")
    print(f"catch speed, 10.8 cm hole: {v_catch(0.108, 15):.2f} m/s; 10 cm gap: {v_catch(0.10, 15):.2f} m/s at 15°")
