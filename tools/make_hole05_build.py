#!/usr/bin/env python3
"""Hole 5, the Arcade Board (idea B, the team member's choice of 16 Dec): the look, the build drawing, the cut list.

Usage:  python3 tools/make_hole05_build.py
Writes: holes/05-arcade-board/look.svg and .png      how it looks from behind the tee, and how it plays
        holes/05-arcade-board/plan.svg and .png      from above and from the side, with every size (cm)
        for-the-carpenter/hole-05-cutting.svg and .png   two 12 mm sheets and one 3.6 mm sheet, and the parts list

Every size lives in H5 below; holes/05-arcade-board/working-sheet.md section 9 must match. The odds on the look sheet come from
tools/hole05_board_sim.py, which reads H5, so the two can't drift apart. PNGs need node and Playwright.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import render, wrap_svg, t, dim, ROOT, INK, INK2, INK3, PAPER, LINE  # noqa: E402

RED, RED_D, CREAM = "#c8323c", "#9e2430", "#fbf4e6"
WOOD, WOOD_D, WOOD_E = "#e2c393", "#c9a46c", "#b48a52"
HOLE_C, FELT, GREY = "#23262d", "#3b4250", "#9aa3b2"
GREEN, BLUE, AMBER = "#3f8f4a", "#2f6fa8", "#d08a1e"

# Hole 5 counts strokes like the rest of the course, but each of its six holes is worth a different number, 1 to 6
# (team member, 16 Dec): the hole's label is the strokes it scores. Which hole gets which number is Claude's proposal.
MISS_CAP = 7   # proposed: a miss means putt once more, +1; two misses score 7
ROWS = (("1", "ace 1", "#3f8f4a"), ("23", "2–3", "#86c592"), ("456", "4–6", "#bfe0c3"))

# ------------------------------------------------------------------ the design (cm) --------------------------
# x along the hole from the outside of the tee-end rail; y across from the centre line (+ = left when you face the
# sign); z up from the floor. s = distance up the slope from the ramp's foot (where the flat and the slope lines meet).
H5 = {
    "w": 80,              # inside width between the rails
    "t": 1.2,             # 12 mm plywood
    "skin": 0.36,         # 3.6 mm plywood skin over the whole playing surface: no joints for the ball to hit
    "rail": 10,           # rails stand at least 10 above the playing surface
    "tee_x": 40,          # the tee spot, from the outside of the back rail (room for a backswing: review, 16 Dec)
    "foot_x": 118,        # where the flat line and the ramp line meet (the curve rounds this corner)
    "angle": 12,          # ramp angle (degrees)
    "R": 150,             # radius of the curved joint between the flat and the ramp
    "top_s": 125,         # ramp length up the slope, from the foot to the gutter's edge
    # Scattered holes, numbered by how hard they are (team member, 16 Dec: top is 1, harder = lower). The layout is
    # Claude's, from the ball model: the numbers follow an average player's odds of sinking the hole they aim at.
    # A short ball rolls straight back down the slope, so no hole sits directly below the 1, 2 or 4 (they'd catch
    # its near misses. Spread out on 16 Dec (team member: "too close"; the 6 more central). Each box clears the ribs.
    "rows": [             # (s, [(y, finished hole diameter, score), ...]); y + is left, facing the sign
        (112, [(0, 11.1, "1")]),     # top, straight up the middle; 111 mm hole saw (hole 1's)
        (106, [(-28, 11.1, "2")]),   # top right corner; 111 mm hole saw too
        (80, [(27, 12, "3")]),       # left, halfway up
        (70, [(-9, 13, "4")]),       # just right of centre
        (48, [(-29, 13, "5")]),      # low right
        (46, [(12, 14, "6")]),       # low, a little left of centre
    ],
    "ribs_s": (20, 60, 90, 124.4),   # cross ribs under the deck (centres, s); the last one closes the deck's top end
    "gutter": 12, "gutter_depth": 8,
    "sign_h": 98, "sign_arch": 18,  # the sign stands on the floor between the side boards; arched top
    "box_side": 6.0,      # cup boxes: sides hang 6 below the deck
    "box_gap": 0.5,       # box inside = deck hole = finished hole + 2 x 0.5 (so the skin's hole may sit 5 mm off)
    "foam": 1.0,          # foam in the bottom of each box
    "kerf": 0.4,          # saw cut allowance in the cutting diagram
    "formers": 6,         # curve formers across the lane (about 15 cm apart, so a foot can't crack the skin)
    "tongue": 4,          # module 1's base runs 4 under module 2's skin: both skins meet on one board
    "skin_extra": 1.0,    # the ramp skin is cut 1 long and trimmed at the gutter edge after gluing
}


def geo():
    g = dict(H5)
    a = math.radians(H5["angle"])
    g["a"] = a
    g["z0"] = H5["t"] + H5["skin"]                               # the playing surface on the flat
    half = H5["R"] * math.tan(a / 2)
    g["s_c"] = half                                              # the straight slope starts here (s)
    g["xc0"] = H5["foot_x"] - half                               # the curve starts here; also the module joint
    g["xc1"] = H5["foot_x"] + half * math.cos(a)
    g["zc1"] = g["z0"] + half * math.sin(a)
    g["x_top"] = H5["foot_x"] + H5["top_s"] * math.cos(a)
    g["z_top"] = g["z0"] + H5["top_s"] * math.sin(a)
    g["x_g1"] = g["x_top"] + H5["gutter"]                        # the sign's front face
    g["x_end"] = g["x_g1"] + H5["t"]
    g["z_gf"] = g["z_top"] - H5["gutter_depth"]                  # top of the gutter floor
    g["outer_w"] = H5["w"] + 2 * H5["t"]
    g["side_h0"] = g["z0"] + H5["rail"]                          # side board height at the joint
    g["side_h1"] = g["z_top"] + H5["rail"]                       # and at the top
    g["arc_len"] = H5["R"] * a
    g["deck_len"] = H5["top_s"] - half
    # ribs stand on the floor with a square top edge that touches the deck at its downhill face (no bevel needed)
    g["rib_h"] = [(s - H5["t"] / 2) * math.sin(a) for s in H5["ribs_s"]]
    g["former_h"] = g["zc1"] - H5["skin"]
    g["rail1_h"] = g["side_h0"] - H5["t"]                        # run-up rails sit on the base; tops level with module 2
    g["former_x0"] = g["xc0"] + H5["tongue"]                     # formers start where module 1's tongue ends
    g["former_len"] = g["xc1"] - g["former_x0"]
    return g


G5 = geo()


def surf_z(x):
    """Height of the playing surface at x (on the centre line)."""
    g = G5
    if x <= g["xc0"]:
        return g["z0"]
    if x <= g["xc1"]:
        dx = x - g["xc0"]
        return g["z0"] + H5["R"] - math.sqrt(H5["R"] ** 2 - dx * dx)
    return g["z0"] + (x - H5["foot_x"]) * math.tan(g["a"])


def ramp_pt(s, y, lift=0.0):
    """A point on the ramp, s up the slope from the foot, y across; lift = off the surface along its normal."""
    a = G5["a"]
    return (H5["foot_x"] + s * math.cos(a) - lift * math.sin(a), y, G5["z0"] + s * math.sin(a) + lift * math.cos(a))


def former_offsets(step=5.0):
    """Heights of a former's top edge (cm), measured along it from its low end: mark these and join them."""
    g, out, d = G5, [], 0.0
    while d < g["former_len"] - 1e-6:
        out.append((d, surf_z(g["former_x0"] + d) - H5["skin"]))
        d += step
    out.append((g["former_len"], surf_z(g["xc1"]) - H5["skin"]))
    return out


def skin_pos(s):
    """Distance along the ramp skin from its front (lower) edge to a point s up the slope."""
    return G5["arc_len"] + (s - G5["s_c"])


def holes():
    for s, row in H5["rows"]:
        for y, d, lab in row:
            yield s, y, d, lab


def side_profile():
    """The side board's outline in (x along, z up), from the module joint to the far end."""
    g = G5
    return [(g["xc0"], 0), (g["x_end"], 0), (g["x_end"], g["side_h1"]), (g["x_top"], g["side_h1"]), (g["xc0"], g["side_h0"])]


def box_clearance():
    """Lowest point of each cup box above the floor (cm). The box hangs square to the deck."""
    a, out = G5["a"], []
    for s, y, d, lab in holes():
        inner = d + 2 * H5["box_gap"]
        under = s * math.sin(a)                                  # the deck's underside at the hole centre
        depth = H5["box_side"] + H5["skin"]                      # sides plus a 3.6 mm bottom
        low = under - depth * math.cos(a) - (inner / 2 + H5["t"]) * math.sin(a)
        out.append((lab, s, y, d, low))
    return out


def box_rib_check():
    """Each box must sit between two ribs, clear of both."""
    a, bad = G5["a"], []
    for s, y, d, lab in holes():
        half = d / 2 + H5["box_gap"] + H5["t"]
        for r in H5["ribs_s"]:
            if abs(r - s) < half + H5["t"] / 2:
                bad.append((lab, s, r))
    return bad


# ------------------------------------------------------------------ parts and cutting -------------------------
def parts():
    """(id, name, thickness mm, length, width, qty, note); lengths and widths in cm, rounded to 0.1."""
    g, w, T = G5, H5["w"], H5["t"]
    r1 = lambda v: round(v + 1e-9, 1)
    P = [
        ("1A", "run-up base", 12, r1(g["xc0"] + H5["tongue"]), r1(g["outer_w"]), 1,
         f"flat on the floor; the last {H5['tongue']} notched to {w} wide: a tongue under the ramp skin's front edge"),
        ("1B", "run-up rails", 12, r1(g["xc0"]), r1(g["rail1_h"]), 2, "on the base's edges: glued, and screwed from below every 15 cm"),
        ("1C", "back rail (tee end)", 12, w, r1(g["rail1_h"]), 1, "between the run-up rails, glued and screwed"),
        ("1D", "run-up skin", 3.6, r1(g["xc0"] - T), w, 1, "glued to the base between the rails"),
        ("2A", "side boards", 12, r1(g["x_end"] - g["xc0"]), r1(g["side_h1"]), 2,
         f"{g['side_h0']:.1f} high at the joint, {g['side_h1']:.1f} at the top: cut as a nested pair"),
        ("2B", "cross ribs", 12, w, None, 4, "heights " + ", ".join(f"{h:.1f}" for h in g["rib_h"]) +
         "; stand on the floor; square top edge, no bevel"),
        ("2C", "ramp deck", 12, r1(g["deck_len"]), w, 1, "on the ribs, between the side boards; the six holes go through it"),
        ("2D", "curve formers", 12, r1(g["former_len"]), r1(g["former_h"]), H5["formers"],
         "top edge from the offsets on the plan sheet (mark, join with a bent batten, jigsaw); stand on the floor about 15 apart"),
        ("2F", "gutter floor", 12, w, H5["gutter"], 1, f"top {g['z_gf']:.1f} above the floor, {H5['gutter_depth']} below the ramp's edge; felt on top"),
        ("2G", "gutter cleats", 12, H5["gutter"], 3, 2, "screwed to the side boards under the gutter floor"),
        ("2H", "sign", 12, H5["sign_h"], w, 1, f"on the floor between the side boards; arched top ({H5['sign_arch']} rise), corners rounded"),
        ("2J", "ramp skin", 3.6, r1(g["arc_len"] + g["deck_len"] + H5["skin_extra"]), w, 1,
         f"one piece over formers and deck; cut {H5['skin_extra']:g} long, trim at the gutter edge"),
        ("3A", "cup box sides", 12, None, H5["box_side"], 24, "four per hole, cut from two 6 cm strips"),
        ("3B", "cup box bottoms", 3.6, None, None, 6, "one per box, plus 1 cm foam inside"),
    ]
    return P


def box_sides():
    """Lengths of the 24 box sides (cm): two of inner size and two of inner + 2 x 1.2 per hole."""
    out = []
    for s, y, d, lab in holes():
        inner = d + 2 * H5["box_gap"]
        out += [inner, inner, inner + 2 * H5["t"], inner + 2 * H5["t"]]
    return out


def layout_sheets():
    """Where every part sits on the sheets: {sheet: [(id, label, polygon in (x along 244, y across 122))]}."""
    g, k, w = G5, H5["kerf"], H5["w"]
    R_ = lambda x, y, L, W: [(x, y), (x + L, y), (x + L, y + W), (x, y + W)]
    S = {"12 mm sheet 1": [], "12 mm sheet 2": [], "3.6 mm sheet": []}
    s1, s2, s3 = S["12 mm sheet 1"], S["12 mm sheet 2"], S["3.6 mm sheet"]
    # sheet 1: deck, run-up base, the two short ribs, rails, back rail, gutter floor, strips, formers, cleats
    dl, bl = g["deck_len"], g["xc0"]
    s1.append(("2C", "deck", R_(0, 0, dl, w)))
    s1.append(("1A", "run-up base", R_(dl + k, 0, bl + H5["tongue"], g["outer_w"])))
    x = dl + k + bl + H5["tongue"] + k
    for i in (0, 1):
        h = g["rib_h"][i]
        s1.append(("2B", f"rib {h:.1f}", R_(x, 0, h, w)))
        x += h + k
    y0 = g["outer_w"] + k
    rh = g["rail1_h"]
    s1.append(("1B", "rail", R_(0, y0, bl, rh)))
    s1.append(("1B", "rail", R_(0, y0 + rh + k, bl, rh)))
    s1.append(("1C", "back rail", R_(bl + k, y0, w, rh)))
    s1.append(("2F", "gutter floor", R_(bl + k, y0 + rh + k, w, H5["gutter"])))
    xf = bl + k + w + k
    s1.append(("2G", "cleat", R_(xf, y0, H5["gutter"], 3)))
    s1.append(("2G", "cleat", R_(xf, y0 + 3 + k, H5["gutter"], 3)))
    ys = y0 + rh + k + H5["gutter"] + k
    sides = box_sides()
    total = sum(sides) + k * len(sides)
    first = min(244.0, total)
    s1.append(("3A", "box-side strip", R_(0, ys, first, H5["box_side"])))
    rest = total - first
    ys2 = ys + H5["box_side"] + k
    s1.append(("3A", "box-side strip", R_(0, ys2, rest, H5["box_side"])))
    # sheet 2: the side boards as a nested pair, the two tall ribs, the sign
    L = g["x_end"] - g["xc0"]
    prof = [(px - g["xc0"], pz) for px, pz in side_profile()]
    top = lambda xx: max(pz for px, pz in prof if abs(px - xx) < 1e-6) if False else None  # noqa: E731 (unused)

    def top_at(xx):  # the board's top edge at xx (0..L)
        flat = g["x_top"] - g["xc0"]
        if xx >= flat:
            return g["side_h1"]
        return g["side_h0"] + (g["side_h1"] - g["side_h0"]) * xx / flat
    Hp = max(top_at(i * L / 400) + top_at(L - i * L / 400) for i in range(401)) + k
    s2.append(("2A", "side board", prof))
    s2.append(("2A", "side board", [(L - px, Hp - pz) for px, pz in prof]))
    y = Hp + k
    for i in (3, 2):
        h = g["rib_h"][i]
        s2.append(("2B", f"rib {h:.1f}", R_(0, y, w, h)))
        y += h + k
    fl, fh = g["former_len"], g["former_h"]
    for j in range(H5["formers"]):
        col, row = j % 2, j // 2
        s2.append(("2D", "former", R_(w + k + col * (fl + k), Hp + k + row * (fh + k), fl, fh)))
    sx = L + k
    s2.append(("2H", "sign", sign_outline(sx, 0)))
    # 3.6 mm sheet: the two skins, the six box bottoms
    s3.append(("1D", "run-up skin", R_(0, 0, g["xc0"] - H5["t"], w)))
    s3.append(("2J", "ramp skin", R_(g["xc0"] - H5["t"] + k, 0, g["arc_len"] + g["deck_len"] + H5["skin_extra"], w)))
    xb = 0
    for s, yy, d, lab in holes():
        b = d + 2 * H5["box_gap"] + 2 * H5["t"]
        s3.append(("3B", "", R_(xb, w + k, b, b)))
        xb += b + k
    return S, Hp


def sign_outline(x0, y0, n=24):
    """The sign laid flat on the sheet: width along x (80), height along y (98); the arch at the far y end."""
    w, h, rise = H5["w"], H5["sign_h"], H5["sign_arch"]
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h - rise)]
    for i in range(n + 1):
        yy = w / 2 - w * i / n
        pts.append((x0 + yy + w / 2, y0 + sign_top(yy)))
    pts.append((x0, y0 + h - rise))
    return pts


def sign_top(yy):
    w, h, rise = H5["w"], H5["sign_h"], H5["sign_arch"]
    r = ((w / 2) ** 2 + rise ** 2) / (2 * rise)
    return h - r + math.sqrt(max(0.0, r * r - yy * yy))


def check_layout():
    """No part may overlap another or leave its sheet."""
    S, _ = layout_sheets()
    problems = []

    def bbox(p):
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        return min(xs), min(ys), max(xs), max(ys)
    for name, items in S.items():
        for pid, lab, p in items:
            x0, y0, x1, y1 = bbox(p)
            if x0 < -1e-6 or y0 < -1e-6 or x1 > 244 + 1e-6 or y1 > 122 + 1e-6:
                problems.append(f"{name}: {pid} {lab} leaves the sheet ({x1:.1f} x {y1:.1f})")
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                a, b = bbox(items[i][2]), bbox(items[j][2])
                if items[i][0] == "2A" and items[j][0] == "2A":
                    continue  # the nested pair is checked by construction (Hp)
                if a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6:
                    problems.append(f"{name}: {items[i][0]} overlaps {items[j][0]}")
    return problems


# ------------------------------------------------------------------ svg helpers --------------------------------
def P2(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def poly(pts, fill, stroke=INK, sw=1.0, extra=""):
    return f'<polygon points="{P2(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def pline(pts, stroke=INK, sw=1.2, extra=""):
    return f'<polyline points="{P2(pts)}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def line(x0, y0, x1, y1, stroke=INK, sw=1.0, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def rect(x, y, w, h, fill, stroke=INK, sw=1.0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill, stroke=INK, sw=1.0, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def leader(x0, y0, x1, y1, label, anchor="start", size=14, colour=INK, weight="normal", dy=5):
    out = [line(x0, y0, x1, y1, INK2, 1.0), circle(x0, y0, 2.5, INK2, INK2, 0)]
    off = 6 if anchor == "start" else -6
    out.append(t(x1 + off, y1 + dy, label, size, colour, anchor, weight))
    return out


# ------------------------------------------------------------------ the look: a perspective view ---------------
class Cam:
    def __init__(self, eye, target, f, cx, cy):
        self.e, self.f, self.cx, self.cy = eye, f, cx, cy
        fw = [target[i] - eye[i] for i in range(3)]
        n = math.sqrt(sum(c * c for c in fw))
        self.fw = [c / n for c in fw]
        up = (0, 0, 1)
        r = (self.fw[1] * up[2] - self.fw[2] * up[1], self.fw[2] * up[0] - self.fw[0] * up[2], self.fw[0] * up[1] - self.fw[1] * up[0])
        n = math.sqrt(sum(c * c for c in r))
        self.r = [c / n for c in r]
        self.u = (self.r[1] * self.fw[2] - self.r[2] * self.fw[1], self.r[2] * self.fw[0] - self.r[0] * self.fw[2],
                  self.r[0] * self.fw[1] - self.r[1] * self.fw[0])

    def p(self, P):
        d = [P[i] - self.e[i] for i in range(3)]
        xc = sum(d[i] * self.r[i] for i in range(3))
        yc = sum(d[i] * self.u[i] for i in range(3))
        zc = sum(d[i] * self.fw[i] for i in range(3))
        return (self.cx + self.f * xc / zc, self.cy - self.f * yc / zc)

    def pts(self, Ps):
        return [self.p(P) for P in Ps]

    def affine(self, origin, ux, vx):
        """SVG matrix mapping local (u, v) cm to the screen, near `origin`; ux, vx = 3D unit steps for u and v."""
        O = self.p(origin)
        U = self.p(tuple(origin[i] + ux[i] for i in range(3)))
        V = self.p(tuple(origin[i] + vx[i] for i in range(3)))
        return f"matrix({U[0]-O[0]:.4f},{U[1]-O[1]:.4f},{V[0]-O[0]:.4f},{V[1]-O[1]:.4f},{O[0]:.2f},{O[1]:.2f})"


def surface_profile(n=40):
    """(x, z) along the playing surface from the back rail to the gutter edge."""
    g = G5
    xs = [H5["t"], g["xc0"]] + [g["xc0"] + (g["xc1"] - g["xc0"]) * i / n for i in range(1, n + 1)] + [g["x_top"]]
    return [(x, surf_z(x)) for x in xs]


def hole_ring(c, s, y, r, n=40, lift=0.05):
    return c.pts([ramp_pt(s + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n), lift) for i in range(n)])


def perspective(c):
    g, w, T = G5, H5["w"], H5["t"]
    hw, ow = w / 2, g["outer_w"] / 2
    b = []
    # floor shadow
    b.append(poly(c.pts([(-6, -ow - 6, 0), (g["x_end"] + 6, -ow - 6, 0), (g["x_end"] + 6, ow + 6, 0), (-6, ow + 6, 0)]),
                  "#e9ebef", "none", 0))
    # far (right) side: run-up rail and side board, inner faces and tops
    prof = side_profile()
    b.append(poly(c.pts([(px, hw, max(pz, 0)) for px, pz in [(H5["t"], g["z0"]), (g["xc0"], g["z0"]), (g["xc0"], g["side_h0"]), (H5["t"], T + H5["rail"])]]),
                  RED, RED_D, 1))
    inner = [(g["xc0"], g["z0"])] + [(x, z) for x, z in surface_profile() if x > g["xc0"]] + [(g["x_top"], g["z_gf"]),
             (g["x_g1"], g["z_gf"]), (g["x_g1"], g["side_h1"]), (g["x_top"], g["side_h1"]), (g["xc0"], g["side_h0"])]
    b.append(poly(c.pts([(x, hw, z) for x, z in inner]), RED, RED_D, 1))
    for y0, y1 in ((hw, ow),):
        tops = [(H5["t"], T + H5["rail"]), (g["xc0"], g["side_h0"]), (g["x_top"], g["side_h1"]), (g["x_end"], g["side_h1"])]
        b.append(poly(c.pts([(x, y0, z) for x, z in tops] + [(x, y1, z) for x, z in reversed(tops)]), "#e2747c", RED_D, 1))
    # the sign: stripes, name panel, score key
    xs = g["x_g1"]
    nst = 8
    for i in range(nst):
        ya, yb = -hw + w * i / nst, -hw + w * (i + 1) / nst
        ptsg = [(xs, ya, g["z_gf"])] + [(xs, ya + (yb - ya) * j / 6, sign_top(ya + (yb - ya) * j / 6)) for j in range(7)] + [(xs, yb, g["z_gf"])]
        b.append(poly(c.pts(ptsg), RED if i % 2 == 0 else CREAM, RED_D, 0.8))
    edge = [(xs, -hw + w * j / 40, sign_top(-hw + w * j / 40)) for j in range(41)]
    b.append(pline(c.pts(edge), RED_D, 2))
    for j in range(13):  # marquee bulbs along the arch
        yy = -hw + 4 + (w - 8) * j / 12
        X, Y = c.p((xs - 0.3, yy, sign_top(yy) - 3.5))
        b.append(circle(X, Y, 3.2, "#ffe58a", "#d9a400", 0.8))
    panel = [(xs - 0.4, -34, 76), (xs - 0.4, 34, 76), (xs - 0.4, 34, 55), (xs - 0.4, -34, 55)]
    b.append(poly(c.pts(panel), CREAM, RED_D, 1.5))
    m = c.affine((xs - 0.5, 0, 67.5), (0, -1, 0), (0, 0, -1))
    b.append(f'<text transform="{m}" x="0" y="0" font-size="6.6" font-weight="bold" fill="{RED}" text-anchor="middle" '
             f'font-family="Helvetica, Arial, sans-serif">BOARDWALK ROLL</text>')
    m = c.affine((xs - 0.5, 0, 59.5), (0, -1, 0), (0, 0, -1))
    b.append(f'<text transform="{m}" x="0" y="0" font-size="4.2" fill="{INK}" text-anchor="middle" '
             f'font-family="Helvetica, Arial, sans-serif">lowest score wins · 1 to 6</text>')
    # gutter floor (felt)
    b.append(poly(c.pts([(g["x_top"], -hw, g["z_gf"]), (g["x_g1"], -hw, g["z_gf"]), (g["x_g1"], hw, g["z_gf"]), (g["x_top"], hw, g["z_gf"])]),
                  FELT, INK, 0.8))
    # the playing surface: run-up, curve, ramp (one varnished plywood skin)
    prof_s = surface_profile()
    for (xa, za), (xb, zb) in zip(prof_s, prof_s[1:]):
        b.append(poly(c.pts([(xa, -hw, za), (xb, -hw, zb), (xb, hw, zb), (xa, hw, za)]), WOOD, WOOD, 0.6))
    # painted boardwalk planks along the lane (also aiming lines)
    for k in range(1, 8):
        yy = -hw + k * w / 8
        b.append(pline(c.pts([(x, yy, z + 0.05) for x, z in prof_s]), WOOD_E, 1.1 if k != 4 else 1.6,
                       '' if k != 4 else 'stroke-dasharray="10 7"'))
    # the top edge of the ramp
    b.append(pline(c.pts([(g["x_top"], -hw, g["z_top"]), (g["x_top"], hw, g["z_top"])]), WOOD_E, 2))
    # holes: red ring, dark hole, painted score
    for s, y, d, lab in holes():
        b.append(poly(hole_ring(c, s, y, d / 2 + 2.2), RED, RED_D, 0.8))
        b.append(poly(hole_ring(c, s, y, d / 2), HOLE_C, INK, 0.8))
        m = c.affine(ramp_pt(s - d / 2 - 6.0, y, 0.1), (0, -1, 0), (-math.cos(G5["a"]), 0, -math.sin(G5["a"])))
        b.append(f'<text transform="{m}" x="0" y="0" font-size="5.6" font-weight="bold" fill="{RED}" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif">{lab}</text>')
    # tee mark and ball, and the ace line
    tz = g["z0"] + 0.05
    b.append(poly(c.pts([(H5['tee_x'] - 4, -6, tz), (H5['tee_x'] + 4, -6, tz), (H5['tee_x'] + 4, 6, tz), (H5['tee_x'] - 4, 6, tz)]),
                  "none", RED, 2))
    sa, ya, da, la = 112, 0, 11.1, "1"
    path = [(H5["tee_x"] + 6, 0, surf_z(H5["tee_x"] + 6) + 0.3)] + [(x, 0, z + 0.3) for x, z in prof_s if x > H5["tee_x"] + 6 and x < ramp_pt(sa - 8, 0)[0]]
    b.append(pline(c.pts(path), "#ffffff", 2.4, 'stroke-dasharray="3 6" stroke-linecap="round"'))
    bx, by = c.p((H5["tee_x"], 0, g["z0"] + 2.135))
    bx2, _ = c.p((H5["tee_x"], 2.135, g["z0"] + 2.135))
    b.append(circle(bx, by, abs(bx2 - bx) + 0.8, "#ffffff", INK, 1.2))
    # near side last: back rail, run-up rail, side board
    b.append(poly(c.pts([(0, -ow, 0), (0, ow, 0), (0, ow, T + H5["rail"]), (0, -ow, T + H5["rail"])]), RED, RED_D, 1))
    b.append(poly(c.pts([(0, -ow, T + H5["rail"]), (0, ow, T + H5["rail"]), (T, ow, T + H5["rail"]), (T, -ow, T + H5["rail"])]), "#e2747c", RED_D, 1))
    near = [(0, 0), (g["xc0"], 0), (g["xc0"], g["side_h0"]), (0, T + H5["rail"])]
    b.append(poly(c.pts([(x, -ow, z) for x, z in near]), RED, RED_D, 1))
    b.append(poly(c.pts([(x, -ow, z) for x, z in prof]), RED, RED_D, 1))
    tops = [(0, T + H5["rail"]), (g["xc0"], g["side_h0"]), (g["x_top"], g["side_h1"]), (g["x_end"], g["side_h1"])]
    b.append(poly(c.pts([(x, -ow, z) for x, z in tops] + [(x, -hw, z) for x, z in reversed(tops)]), "#e2747c", RED_D, 1))
    jx, jy = c.p((g["xc0"], -ow, 0))
    jx2, jy2 = c.p((g["xc0"], -ow, g["side_h0"]))
    b.append(line(jx, jy, jx2, jy2, RED_D, 1.5))
    # end of the sign above the side boards (its edge)
    b.append(poly(c.pts([(xs, -hw, g["side_h1"]), (xs, -hw, sign_top(-hw)), (xs + T, -hw, sign_top(-hw)), (xs + T, -hw, g["side_h1"])]), RED_D, RED_D, 0.6))
    return b


def look_sheet():
    W, H = 2060, 1290
    c = Cam(eye=(-150, -135, 165), target=(150, 0, 18), f=1250, cx=620, cy=540)
    g = G5
    b = [t(40, 56, "Hole 5, the Arcade Board: how it looks and how it plays", 30, INK, weight="bold"),
         t(40, 90, "From behind the tee, at eye height. The team member chose idea B, the name BOARDWALK ROLL and six holes worth 1 to 6 "
                   "strokes (16 Dec); which hole gets which number, the miss rule and the look are Claude's proposal.", 16, INK2),
         t(40, 114, f"About {g['x_end']:.0f} × {g['outer_w']:.0f} cm, {g['z_top'] + 0:.0f} cm high at the top of the ramp, "
                    f"{H5['sign_h']} cm to the top of the sign. Sizes and parts: holes/05-arcade-board/plan.png and for-the-carpenter/hole-05-cutting.png.",
           16, INK2)]
    b.append(rect(30, 135, 1150, 1090, "#f6f7f9", LINE, 1, 'rx="10"'))
    b += perspective(c)
    # numbered markers on the drawing, with a key underneath (no long leader lines)
    marks = [
        (c.p(ramp_pt(112, 0, 0)), (22, -14), "the ace: ⌀11.1, top middle, scores 1 (hardest)"),
        (c.p(ramp_pt(106, -28, 0)), (24, -6), "holes scattered, numbered by difficulty: 2 top right … 6 low middle"),
        (c.p(ramp_pt(46, 12, 0)), (-30, 12), "6: biggest (⌀14), low, a little left of centre: the easiest"),
        (c.p((g["x_top"] + 6, -30, g["z_gf"])), (16, -10), "gutter: too hard. Putt once more, +1"),
        (c.p((g["x_g1"], 20, 86)), (-30, -10), "sign: red and white stripes, marquee bulbs (LED string)"),
        (c.p((g["xc1"] - 8, 20, surf_z(g["xc1"] - 8))), (-34, 0), "curved joint: no bump where the ramp starts"),
        (c.p((70, 22, g["z0"])), (-34, 0), "wooden run-up: varnished plywood, painted planks"),
        (c.p((H5["tee_x"], 0, g["z0"])), (-36, 14), f"tee: {H5['foot_x'] - H5['tee_x']} cm from the foot of the ramp"),
        (c.p((150, -g["outer_w"] / 2, 16)), (0, 34), "red rails 10 cm above the surface; sign end to a wall; keep both sides open"),
    ]
    for i, ((X, Y), (dx, dy), _) in enumerate(marks):
        b.append(line(X, Y, X + dx, Y + dy, INK, 1.2))
        b.append(circle(X, Y, 2.5, INK, INK, 0))
        b.append(circle(X + dx, Y + dy, 12, INK, "#ffffff", 1.5))
        b.append(t(X + dx, Y + dy + 5, str(i + 1), 14, "#ffffff", "middle", "bold"))
    ky = 1070
    for i, (_, _, txt) in enumerate(marks):
        col, row = i // 5, i % 5
        kx = 60 + col * 560
        b.append(circle(kx, ky + row * 26 - 5, 10, INK, "#ffffff", 1))
        b.append(t(kx, ky + row * 26, str(i + 1), 12, "#ffffff", "middle", "bold"))
        b.append(t(kx + 18, ky + row * 26, txt, 14.5, INK))
    # gameplay panel
    from hole05_board_sim import layout_from_h5, retry_rule, odds, sensitivity, putt_speed, targets
    lay = layout_from_h5()
    od = odds(lay)
    sens = sensitivity(lay)
    px = 1215
    b.append(t(px, 170, "How it plays", 24, INK, weight="bold"))
    rules = [
        "1.  Each player putts once from the tee, up the ramp.",
        "2.  Every hole has its own number, 1 to 6: that's your strokes.",
        "     The harder the hole, the lower the number: the top is 1.",
        "3.  Rolled back to you, or in the gutter? Putt once more, +1.",
        f"     Two misses: write {MISS_CAP} and move on.",
        "4.  Next player. A group of four takes about 2 minutes.",
    ]
    for i, r_ in enumerate(rules):
        b.append(t(px, 206 + i * 25, r_, 16, INK2))
    b.append(t(px, 380, "What you'll see", 20, INK, weight="bold"))
    seen = [
        "The ball runs up the planks, slows on the slope and either",
        "drops into a hole or stops and rolls back, crossing the",
        "holes again on the way down. Wherever it stops, everyone",
        "waiting can see it. The 1 is high up the middle; the 2 sits",
        "high in a corner; the easy 5 and 6 are low and big, the 6",
        "near the middle.",
    ]
    for i, r_ in enumerate(seen):
        b.append(t(px, 412 + i * 23, r_, 15.5, INK2))
    b.append(t(px, 560, "Model odds, going for the ace (one putt): best case", 20, INK, weight="bold"))
    b.append(t(px, 584, "If every player's pace is right on average. Estimates from tools/hole05_board_sim.py; test once built.", 13, INK3))
    cols = [(k, colr, lab) for k, lab, colr in ROWS] + [("back", "#e7e9ee", "back"), ("over", "#f2c9c9", "gutter")]
    names = {"good": "Good putter", "average": "Average", "beginner": "Beginner"}
    y = 612
    for sk in ("good", "average", "beginner"):
        d = od[("1", sk)]
        b.append(t(px, y + 20, names[sk], 15, INK, weight="bold"))
        x = px + 130
        for key, colr, lab in cols:
            v = sum(d.get(k, 0.0) for k in key) if key[0].isdigit() else d.get(key, 0.0)
            wd = 600 * v
            if wd > 0.5:
                b.append(rect(x, y + 3, wd, 26, colr, "#ffffff", 1.2))
                if wd > 34:
                    b.append(t(x + wd / 2, y + 21, f"{v * 100:.0f}%", 13, "#ffffff" if key == "1" else INK, "middle", "bold"))
            x += wd
        y += 38
    x = px + 130
    for key, colr, lab in cols:
        b.append(rect(x, y + 6, 14, 14, colr, "#ffffff", 1))
        b.append(t(x + 19, y + 18, lab, 13, INK2))
        x += 105
    y += 40
    a0, a1, m0, m1 = sens["average"]
    b.append(t(px, y, f"Less ideal (pace 10% off either way, or holes that catch faster balls): an average", 14, INK2))
    b.append(t(px, y + 20, f"player's ace {a0 * 100:.0f}–{a1 * 100:.0f}%, misses {m0 * 100:.0f}–{m1 * 100:.0f}%. That's why rule 3 gives a second putt.", 14, INK2))
    y += 62
    b.append(t(px, y, "With the 'putt once more' rule (rule 3), best case", 20, INK, weight="bold"))
    y += 30
    rr = retry_rule(lay, cap=MISS_CAP)
    for sk in ("good", "average", "beginner"):
        avg, putts, dist = rr[sk]
        b.append(t(px, y, f"{names[sk]}: about {avg:.1f} strokes on average; ace {dist[1] * 100:.0f}%, "
                          f"a {MISS_CAP} {dist[MISS_CAP] * 100:.0f}%; {putts:.1f} putts each", 15, INK2))
        y += 24
    y += 22
    b.append(t(px, y, "Putt strength", 20, INK, weight="bold"))
    y += 28
    tg = targets(lay)
    v1 = putt_speed(lay, tg["1"][0] + tg["1"][2] / 2 + 0.08, tg["1"][1])
    v3 = putt_speed(lay, tg["5"][0] + tg["5"][2] / 2 + 0.08, tg["5"][1])
    b += [t(px, y, f"The ace needs a medium putt: on a carpet green the same hit would", 15, INK2),
          t(px, y + 22, f"roll about {v1 * v1 / 1.2:.1f} m. The big 5 and 6 need less, like a {v3 * v3 / 1.2:.1f} m putt on carpet.", 15, INK2),
          t(px, y + 44, "Players stand beside the run-up, outside the rail, as on hole 1.", 15, INK2)]
    b.append(t(40, H - 18, "Proposal, not decided: the size, rules and look are for the team to change. Ball model assumptions are "
                           "listed at the top of tools/hole05_board_sim.py.", 13, INK3))
    return wrap_svg(W, H, "Hole 5: the Arcade Board", b), W, H


# ------------------------------------------------------------------ the build drawing ---------------------------
def plan_sheet():
    g, w, T = G5, H5["w"], H5["t"]
    S = 3.4
    W, H = 1900, 1720
    ox, oy_plan, oy_side = 120, 450, 1200
    X = lambda x: ox + x * S
    Yp = lambda y: oy_plan + y * S
    Zs = lambda z: oy_side - z * S
    hw, ow = w / 2, g["outer_w"] / 2
    b = [t(40, 56, "Hole 5, the Arcade Board: from above and from the side (cm)", 30, INK, weight="bold"),
         t(40, 90, "Two modules that bolt together on the flat: the run-up (1) and the ramp box (2). Plywood only, 12 mm "
                   "structure and a 3.6 mm skin; six cup boxes underneath.", 16, INK2),
         t(40, 114, "Every size comes from H5 in tools/make_hole05_build.py; change it there and re-run. "
                    "Holes are measured up the slope from the foot (where the flat and slope lines meet).", 16, INK2)]
    # ---- plan
    b.append(t(40, 190, "From above", 18, INK, weight="bold"))
    b.append(rect(X(0), Yp(-ow), g["xc0"] * S, g["outer_w"] * S, RED, RED_D, 1))
    b.append(rect(X(g["xc0"]), Yp(-ow), (g["x_end"] - g["xc0"]) * S, g["outer_w"] * S, RED, RED_D, 1))
    b.append(rect(X(T), Yp(-hw), (g["x_top"] - T) * S, w * S, WOOD, WOOD_E, 1))
    b.append(rect(X(g["xc0"]), Yp(-hw), (g["xc1"] - g["xc0"]) * S, w * S, "#d8b682", "none", 0))
    b.append(rect(X(g["x_top"]), Yp(-hw), H5["gutter"] * S, w * S, FELT, INK, 1))
    b.append(rect(X(g["x_g1"]), Yp(-hw), T * S, w * S, RED_D, RED_D, 1))
    for k in range(1, 8):
        yy = -hw + k * w / 8
        b.append(line(X(T), Yp(yy), X(g["x_top"]), Yp(yy), WOOD_E, 0.8, '' if k != 4 else 'stroke-dasharray="8 6"'))
    for r in H5["ribs_s"]:
        xr = H5["foot_x"] + r * math.cos(g["a"])
        b.append(line(X(xr), Yp(-hw), X(xr), Yp(hw), INK3, 1, 'stroke-dasharray="3 4"'))
    for s, y, d, lab in holes():
        xh = H5["foot_x"] + s * math.cos(g["a"])
        rx, ry = d / 2 * math.cos(g["a"]) * S, d / 2 * S
        b.append(f'<ellipse cx="{X(xh):.1f}" cy="{Yp(-y):.1f}" rx="{rx + 2.2 * S * math.cos(g["a"]):.1f}" ry="{ry + 2.2 * S:.1f}" fill="{RED}"/>')
        b.append(f'<ellipse cx="{X(xh):.1f}" cy="{Yp(-y):.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{HOLE_C}"/>')
        b.append(t(X(xh) - rx - 12, Yp(-y) + 6, lab, 17, RED, "middle", "bold"))
        b.append(t(X(xh), Yp(-y) + ry + 18, f"⌀{d:g}", 12.5, INK2, "middle"))
    b.append(circle(X(H5["tee_x"]), Yp(0), 2.135 * S, "#ffffff", INK, 1.2))
    b.append(t(X(H5["tee_x"]), Yp(0) + 26, "tee", 13, INK2, "middle"))
    b.append(rect(X(g["xc0"]), Yp(-hw), H5["tongue"] * S, w * S, "none", INK, 1.2, 'stroke-dasharray="3 3"'))
    b.append(line(X(g["xc0"]), Yp(-ow) - 6, X(g["xc0"]), Yp(ow) + 6, INK, 2, 'stroke-dasharray="6 4"'))
    b.append(t(X(g["xc0"]), Yp(ow) + 22, f"joint; module 1's base runs {H5['tongue']} under module 2's skin (dashed)", 12.5, INK, "middle"))
    # plan dims
    yd = Yp(-ow) - 30
    b.append(dim(X(0), yd, X(H5["tee_x"]), yd, f"{H5['tee_x']}", 12, INK2, size=12.5, side=-1))
    b.append(dim(X(H5["tee_x"]), yd, X(H5["foot_x"]), yd, f"{H5['foot_x'] - H5['tee_x']} tee to the foot", 12, INK2, size=12.5, side=-1))
    b.append(dim(X(H5["foot_x"]), yd, X(g["x_top"]), yd, f"{g['x_top'] - H5['foot_x']:.1f} ramp (seen from above); {H5['top_s']} up the slope",
                 12, INK2, size=12.5, side=-1))
    b.append(dim(X(g["x_top"]), yd, X(g["x_g1"]), yd, f"{H5['gutter']}", 12, INK2, size=12.5, side=-1))
    yd2 = yd - 34
    b.append(dim(X(0), yd2, X(g["xc0"]), yd2, f"module 1: {g['xc0']:.1f}", 12, INK, size=13, side=-1))
    b.append(dim(X(g["xc0"]), yd2, X(g["x_end"]), yd2, f"module 2: {g['x_end'] - g['xc0']:.1f}", 12, INK, size=13, side=-1))
    b.append(dim(X(0), yd2 - 34, X(g["x_end"]), yd2 - 34, f"overall {g['x_end']:.1f}", 12, INK, size=13, side=-1))
    b.append(dim(X(g["x_end"]) + 26, Yp(-ow), X(g["x_end"]) + 26, Yp(ow), f"{g['outer_w']:.1f} outside, {w} inside", 12, INK2, size=12.5))
    # hole position table under the plan
    yt = Yp(ow) + 60
    b.append(t(X(0), yt, "Holes (centres)", 15, INK, weight="bold"))
    cols_ = [(120, "up the slope"), (230, "along the skin from"), (390, "across: + left,"), (530, "finished hole"),
             (640, "deck hole"), (740, "skin hole cut with")]
    for dx, h_ in cols_:
        b.append(t(X(0) + dx, yt, h_, 13, INK2))
    b.append(t(X(0) + 230, yt + 16, "its front edge", 13, INK2))
    b.append(t(X(0) + 390, yt + 16, "facing the sign", 13, INK2))
    b.append(t(X(0) + 640, yt + 16, "(+1, jigsaw)", 13, INK2))
    yy = yt + 38
    for s, row in H5["rows"]:
        for y, d, lab in row:
            tool = {11.1: "111 mm hole saw (hole 1's)"}.get(d, "jigsaw, string compass")
            b.append(t(X(0), yy, f"scores {lab}", 13.5, RED, weight="bold"))
            b.append(t(X(0) + 120, yy, f"{s}", 13.5, INK))
            b.append(t(X(0) + 230, yy, f"{skin_pos(s):.1f}", 13.5, INK))
            b.append(t(X(0) + 390, yy, f"{y:+g}" if y else "0", 13.5, INK))
            b.append(t(X(0) + 530, yy, f"{d:g}", 13.5, INK))
            b.append(t(X(0) + 640, yy, f"{d + 2 * H5['box_gap']:g}", 13.5, INK))
            b.append(t(X(0) + 740, yy, tool, 13.5, INK2))
            yy += 20
    # ---- side view
    b.append(t(40, oy_side - 360, "From the side (near side board removed)", 18, INK, weight="bold"))
    b.append(line(X(-10), Zs(0), X(g["x_end"] + 40), Zs(0), INK3, 1))
    b.append(rect(X(0), Zs(T), (g["xc0"] + H5["tongue"]) * S, T * S, WOOD_D, INK, 0.8))       # 1A with its tongue
    b.append(rect(X(0), Zs(T + g["rail1_h"]), T * S, g["rail1_h"] * S, RED, RED_D, 0.8))      # 1C
    prof = side_profile()
    b.append(poly([(X(x), Zs(z)) for x, z in prof], "#f3d3d6", RED_D, 1, 'stroke-dasharray="5 3"'))   # far side board
    b.append(t(X(g["x_top"] - 60), Zs(g["side_h1"]) - 10, "far side board (2A), 10 above the surface", 12.5, RED_D, "middle"))
    for r, h in zip(H5["ribs_s"], g["rib_h"]):
        xr = H5["foot_x"] + r * math.cos(g["a"])
        b.append(rect(X(xr - T / 2), Zs(h), T * S, h * S, WOOD_D, INK, 0.8))
    # formers
    fx = [g["former_x0"] + g["former_len"] * i / 20 for i in range(21)]
    b.append(poly([(X(x), Zs(surf_z(x) - H5["skin"])) for x in fx] + [(X(g["xc1"]), Zs(0)), (X(g["former_x0"]), Zs(0))], WOOD_D, INK, 0.8))
    # deck
    d0, d1 = ramp_pt(g["s_c"], 0, -H5["skin"]), ramp_pt(H5["top_s"], 0, -H5["skin"])
    d2, d3 = ramp_pt(H5["top_s"], 0, -H5["skin"] - T), ramp_pt(g["s_c"], 0, -H5["skin"] - T)
    b.append(poly([(X(p[0]), Zs(p[2])) for p in (d0, d1, d2, d3)], WOOD_D, INK, 0.8))
    # skin
    prof_s = surface_profile()
    b.append(pline([(X(x), Zs(z)) for x, z in prof_s], WOOD_E, 3))
    # cup boxes (section through each hole's centre)
    a = g["a"]
    for s, y, d, lab in holes():
        if y > 0:
            continue
        inner = d + 2 * H5["box_gap"]
        half = inner / 2 + T
        dep = H5["box_side"] + H5["skin"]
        q = [ramp_pt(s - half, 0, -H5["skin"] - T), ramp_pt(s + half, 0, -H5["skin"] - T),
             ramp_pt(s + half, 0, -H5["skin"] - T - dep), ramp_pt(s - half, 0, -H5["skin"] - T - dep)]
        b.append(poly([(X(p[0]), Zs(p[2])) for p in q], "#7b8494", INK, 0.8))
        h0, h1 = ramp_pt(s - d / 2, 0, 0.1), ramp_pt(s + d / 2, 0, 0.1)
        b.append(line(X(h0[0]), Zs(h0[2]), X(h1[0]), Zs(h1[2]), HOLE_C, 4))
        tp = ramp_pt(s, 0, 4)
        b.append(t(X(tp[0]), Zs(tp[2]) - 6, lab, 15, RED, "middle", "bold"))
    # gutter, cleat, sign
    b.append(rect(X(g["x_top"]), Zs(g["z_gf"]), H5["gutter"] * S, T * S, FELT, INK, 0.8))
    sg = [(g["x_g1"], 0), (g["x_end"], 0), (g["x_end"], H5["sign_h"]), (g["x_g1"], H5["sign_h"])]
    b.append(poly([(X(x), Zs(z)) for x, z in sg], RED, RED_D, 1))
    b.append(circle(X(H5["tee_x"]), Zs(g["z0"] + 2.135), 2.135 * S, "#ffffff", INK, 1.2))
    # side dims
    b.append(dim(X(g["x_end"]) + 30, Zs(0), X(g["x_end"]) + 30, Zs(H5["sign_h"]), f"sign {H5['sign_h']}", 12, INK2, size=12.5, side=-1))
    b.append(dim(X(g["x_end"]) + 90, Zs(0), X(g["x_end"]) + 90, Zs(g["z_top"]), f"{g['z_top']:.1f}", 12, INK2, size=12.5, side=-1))
    b.append(dim(X(g["x_top"]) - 2, Zs(g["z_top"]), X(g["x_top"]) - 2, Zs(g["z_gf"]), f"{H5['gutter_depth']}", 12, INK2, size=12, side=1))
    b.append(dim(X(-14), Zs(0), X(-14), Zs(g["z0"]), "", 8, INK2, size=11))
    b.append(t(X(-20), Zs(g["z0"]) + 4, f"{g['z0']:.2f}", 11.5, INK2, "end"))
    b.append(dim(X(g["xc0"]), Zs(-14), X(g["xc1"]), Zs(-14), f"curve R {H5['R']}", 12, INK2, size=12))
    b.append(t(X(g["xc0"]), Zs(-44), f"{H5['formers']} formers (2D) on the floor under the curve, after module 1's {H5['tongue']} cm tongue", 12, INK2))
    offs = "  ·  ".join(f"{d_:.0f} → {h_:.2f}" if abs(d_ - round(d_)) < 1e-6 else f"{d_:.1f} → {h_:.2f}" for d_, h_ in former_offsets())
    b.append(t(X(g["xc0"]), Zs(-64), "Former top edge, height above the floor at cm along it from the low end:  " + offs, 12, INK2))
    b.append(t(X(H5["foot_x"] + 30 * math.cos(a)), Zs(-30), "", 12, INK2))
    ax = ramp_pt(40, 0, 16)
    b.append(t(X(ax[0]), Zs(ax[2]), f"{H5['angle']}°", 16, INK, "middle", "bold"))
    labels = [(H5["ribs_s"][0], "rib"), (H5["ribs_s"][1], "ribs (2B)")]
    rib_txt = "ribs at " + ", ".join(f"{r:g}" for r in H5["ribs_s"]) + " up the slope; heights " + \
              ", ".join(f"{h:.1f}" for h in g["rib_h"])
    b.append(t(X(g["xc1"]) + 40, Zs(-30), rib_txt, 12.5, INK2))
    b.append(t(X(g["x_top"] - 40), Zs(-30), "", 12, INK2))
    # ---- cup box detail (deck drawn level for clarity; on the ramp it tilts 12°)
    dx0, dy0, sc = 1290, 900, 9.0
    b.append(t(dx0, dy0 - 60, "Cup box under a ⌀14 hole (section, drawn level)", 16, INK, weight="bold"))
    inner, d = 15.0, 14.0
    wide = inner + 2 * T + 20
    top_y = dy0
    L0 = dx0
    b.append(rect(L0, top_y, wide * sc, H5["skin"] * sc, WOOD_E, INK, 0.6))
    b.append(rect(L0, top_y + H5["skin"] * sc, wide * sc, T * sc, WOOD_D, INK, 0.6))
    hx0 = L0 + (wide - d) / 2 * sc
    b.append(rect(hx0, top_y - 1, d * sc, H5["skin"] * sc + 2, "#ffffff", "none", 0))
    b.append(rect(L0 + (wide - inner) / 2 * sc, top_y + H5["skin"] * sc, inner * sc, T * sc + 1, "#ffffff", "none", 0))
    bx0 = L0 + (wide - inner - 2 * T) / 2 * sc
    by0 = top_y + (H5["skin"] + T) * sc
    b.append(rect(bx0, by0, T * sc, H5["box_side"] * sc, WOOD_D, INK, 0.6))
    b.append(rect(bx0 + (inner + T) * sc, by0, T * sc, H5["box_side"] * sc, WOOD_D, INK, 0.6))
    b.append(rect(bx0, by0 + H5["box_side"] * sc, (inner + 2 * T) * sc, H5["skin"] * sc, WOOD_E, INK, 0.6))
    b.append(rect(bx0 + T * sc, by0 + (H5["box_side"] - H5["foam"]) * sc, inner * sc, H5["foam"] * sc, "#f2c94c", INK, 0.6))
    b.append(circle(bx0 + (T + inner / 2) * sc, by0 + (H5["box_side"] - H5["foam"] - 2.135) * sc, 2.135 * sc, "#ffffff", INK, 1.2))
    total = H5["skin"] + T + H5["box_side"] - H5["foam"]
    xr = bx0 + (inner + 2 * T) * sc + 60
    b.append(dim(xr, top_y, xr, by0 + (H5["box_side"] - H5["foam"]) * sc, f"{total:.1f} deep to the foam", 14, INK2, size=12.5, side=-1))
    b.append(dim(hx0, top_y - 16, hx0 + d * sc, top_y - 16, f"hole {d:g}", 12, INK2, size=12.5, side=-1))
    b.append(dim(bx0 + T * sc, by0 + (H5["box_side"] + 2.2) * sc, bx0 + (T + inner) * sc, by0 + (H5["box_side"] + 2.2) * sc,
                 f"inside {inner:g}", 14, INK2, size=12.5))
    b.append(t(L0 + wide * sc + 8, top_y - 6, "skin 3.6 + deck 12", 12, INK3))
    b.append(t(bx0 - 8, by0 + H5["box_side"] * sc / 2, f"sides {H5['box_side']:g}", 12, INK3, "end"))
    b.append(t(bx0 + (T + inner / 2) * sc, by0 + (H5["box_side"] + 6.4) * sc, "foam 1 · bottom 3.6", 12, INK3, "middle"))
    low = min(c_[4] for c_ in box_clearance())
    notes = ["The deck hole and the box are 1 cm wider than the finished",
             "hole in the skin, so the skin may sit 5 mm off without a",
             "ledge. Sides (3A) screwed down through the deck from",
             "above before the skin goes on (pilot holes, 30 mm screws);",
             "bottom (3B) glued and pinned last; 1 cm foam inside so the",
             f"ball can't bounce out. Lowest box corner: {low:.1f} cm above",
             "the floor, which is why no hole is lower than 46 up the slope."]
    for i, n_ in enumerate(notes):
        b.append(t(dx0, dy0 + 150 + i * 20, n_, 13.5, INK2))
    # build notes
    nx, ny = 40, 1460
    b.append(t(nx, ny, "Build order (short)", 18, INK, weight="bold"))
    steps = [
        "1. Shop: the rectangles and strips (cutting sheet). At home: the side boards' diagonal, the formers' tops (offsets above), the sign's arch, 1A's notch.",
        "2. Module 1: glue the rails (1B) and back rail (1C) onto the base (1A) and screw from below every 15 cm; glue the run-up skin (1D) up to the tongue.",
        "3. Module 2: stand the four ribs (2B) and six formers (2D) on the floor between the side boards (2A); screw through the boards into the ribs.",
        "4. Deck (2C), on the bench: cut the six deck holes 1 cm wider than the finished holes; screw each box's sides (3A) down through it from above; fix the deck on the ribs.",
        "5. Ramp skin (2J), on the bench: cut the six finished holes (table), sand the edges. Glue it over formers and deck, weighted overnight; pin along every former and rib.",
        "6. Putt 20 balls at each hole and check the numbers still run hardest (1) to easiest (6); swap painted numbers if not. Glue and pin the box bottoms (3B), foam inside.",
        "7. Gutter cleats (2G), gutter floor (2F) with felt; the sign (2H) with four angle brackets and M6 bolts, felt below the side boards' tops. Paint, then two coats of varnish.",
        "8. On site: non-slip underlay under it all; slide module 1's tongue under module 2's skin; two flat plates across the joint on the outside (12 mm screws).",
    ]
    for i, s_ in enumerate(steps):
        b.append(t(nx, ny + 30 + i * 22, s_, 13.5, INK2))
    return wrap_svg(W, H, "Hole 5 plan", b), W, H


# ------------------------------------------------------------------ cutting diagram -----------------------------
def cutting_sheet():
    S_, Hp = layout_sheets()
    sc = 3.0
    W, H = 1900, 1420
    b = [t(40, 56, "Hole 5, the Arcade Board: cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, "Three sheets of 122 × 244: two of 12 mm and one of 3.6 mm (S$59.23 at Sing Mah Hup Kee's prices). "
                   f"Saw allowance {H5['kerf']} between parts.", 16, INK2),
         t(40, 114, "Ask the shop for every rectangle and strip, including the 2A blank (151.6 × 52) and the 2H blank (80 × 98); "
                    "cut the diagonal, the curves, 1A's notch and the holes at home. Measure the car: the longest pieces are 151 cm.", 16, INK2)]
    cols = {"1": "#f3e3c9", "2": "#e6d2b2", "3": "#d9e6f2"}
    y0 = 150
    for name, items in S_.items():
        b.append(t(40, y0 + 18, name, 17, INK, weight="bold"))
        top = y0 + 30
        b.append(rect(40, top, 244 * sc, 122 * sc, "#fbfbfb", INK, 1.4))
        for pid, lab, p in items:
            pts = [(40 + x * sc, top + y * sc) for x, y in p]
            b.append(poly(pts, cols[pid[0]], INK, 0.9))
            xs, ys = [q[0] for q in pts], [q[1] for q in pts]
            cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
            wpx, hpx = max(xs) - min(xs), max(ys) - min(ys)
            if pid == "2A":  # first board is tall at the right, the second (turned round) tall at the left
                first = items.index((pid, lab, p)) == 0
                cx = min(xs) + wpx * (0.78 if first else 0.22)
                cy = min(ys) + hpx * (0.35 if first else 0.65)
            size = 13 if min(wpx, hpx) > 22 else 10.5
            if min(wpx, hpx) > 8:
                b.append(t(cx, cy + 4, f"{pid} {lab}" if wpx > 95 else pid, size, INK, "middle", "bold" if wpx > 95 else "normal"))
        y0 = top + 122 * sc + 22
    # parts table
    tx, ty = 40 + 244 * sc + 50, 170
    b.append(t(tx, ty, "Parts", 20, INK, weight="bold"))
    ty += 30
    heads = [("ID", 0), ("Part", 40), ("mm", 225), ("Size", 270), ("Qty", 395), ("Note", 435)]
    for h_, dx in heads:
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 8
    for pid, name, th, L, Wd, q, note in parts():
        ty += 21
        size = (f"{L:g} × {Wd:g}" if L and Wd else (f"{L:g} long" if L else (f"{Wd:g} wide strip" if Wd else "see note")))
        if pid == "2A":
            size = f"{L:g} × {Wd:g}"
        if pid == "2B":
            size = f"{L:g} × (see note)"
        if pid == "3B":
            size = "17.4, 16.4, 14.2 sq."
        if pid == "3A":
            size = f"{H5['box_side']:g} wide, {sum(box_sides()):.0f} long"
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 40, ty, name, 13, INK))
        b.append(t(tx + 225, ty, f"{th:g}", 13, INK2))
        b.append(t(tx + 270, ty, size, 13, INK2))
        b.append(t(tx + 395, ty, f"{q}", 13, INK2))
        # wrap long notes
        words, cur, lines_ = note.split(), "", []
        for wd in words:
            if len(cur) + len(wd) + 1 > 44:
                lines_.append(cur)
                cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines_.append(cur)
        for i, ln in enumerate(lines_):
            b.append(t(tx + 435, ty + i * 16, ln, 12, INK3))
        ty += 16 * (len(lines_) - 1)
    ty += 40
    b.append(t(tx, ty, "Box side lengths (3A), cut from the strip", 15, INK, weight="bold"))
    ty += 22
    sides = box_sides()
    for i, (s, y, d, lab) in enumerate(holes()):
        inner = d + 2 * H5["box_gap"]
        b.append(t(tx, ty, f"hole {lab} ⌀{d:g} (s {s}, y {y:+g}): 2 × {inner:.1f} and 2 × {inner + 2 * H5['t']:.1f}", 13, INK2))
        ty += 19
    ty += 22
    b.append(t(tx, ty, "Hardware (not plywood)", 15, INK, weight="bold"))
    hw = ["Wood screws: 30 mm (≈ 100) and 12 mm (≈ 20); panel pins; PVA glue",
          "Sign: four 50 mm steel angle brackets, eight M6 × 30 bolts,",
          "  washers and nuts (through the side boards and the sign)",
          "Joint: two flat mending plates, with 12 mm screws",
          "Non-slip rug underlay, about 260 × 85, under the whole hole",
          "Felt for the gutter floor and the sign's face behind it",
          "1 cm EVA foam for the six box bottoms",
          "Red paint, white paint, clear water-based varnish (satin)",
          "Optional: warm-white LED string; suction-cup ball pick-ups"]
    for i, h_ in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, h_, 13, INK2))
    return wrap_svg(W, H, "Hole 5 cutting", b), W, H


if __name__ == "__main__":
    probs = check_layout()
    for p in probs:
        print("LAYOUT PROBLEM:", p)
    bad = box_rib_check()
    for p in bad:
        print("BOX HITS RIB:", p)
    for lab, s, y, d, low in box_clearance():
        print(f"box under hole {lab} (s {s}, y {y:+g}, d {d}): lowest corner {low:.1f} cm above the floor")
    g = G5
    print(f"curve from x {g['xc0']:.1f} to {g['xc1']:.1f}; ramp top x {g['x_top']:.1f} z {g['z_top']:.1f}; end x {g['x_end']:.1f}")
    print(f"side boards {g['x_end'] - g['xc0']:.1f} long, {g['side_h0']:.1f} to {g['side_h1']:.1f} high")
    print("ribs", [round(h, 2) for h in g["rib_h"]], "deck", round(g["deck_len"], 1), "skins",
          round(g["xc0"] - H5["t"], 1), round(g["arc_len"] + g["deck_len"], 1), "former h", round(g["former_h"], 2))
    for fn, base in ((look_sheet, "holes/05-arcade-board/look"), (plan_sheet, "holes/05-arcade-board/plan"),
                     (cutting_sheet, "for-the-carpenter/hole-05-cutting")):
        svg, w, h = fn()
        render(svg, w, h, os.path.join(ROOT, *base.split("/")))
