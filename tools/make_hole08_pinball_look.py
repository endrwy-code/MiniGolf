#!/usr/bin/env python3
"""Hole 8, Midnight Pinball: how it looks (a 3D view from behind the tee) and the three home-made parts.

Usage:  python3 tools/make_hole08_pinball_look.py
Writes: holes/08-midnight-pinball/look.svg and .png

Sizes come from P8 in make_hole08_build.py, so the view matches the cut list. Uses the perspective camera from
make_hole05_build.py. Plan coordinates as in make_hole08_build.py (x along, y across from the top rail, z up, cm);
the camera's world has y flipped so the view isn't mirrored.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, t, render, wrap_svg  # noqa: E402
from make_hole05_build import Cam  # noqa: E402
import make_hole08_build as M  # noqa: E402

P, T, L, W = M.P8, M.T, M.L, M.W
DECK, SURF, RH = M.DECK, M.SURF, M.P8["rail_h"]
NAVY, NAVY_S, NAVY_D, YELLOW = "#1f3a6e", "#28488a", "#14264a", "#f5c518"
GRASS_TOP = "#5fa84c"


def w(p):
    """Plan (x, y, z) → camera world (y flipped)."""
    return (p[0], -p[1], p[2])


class Scene:
    def __init__(self, cam):
        self.c, self.faces, self.layer = cam, [], 1      # layer 0: far side, 1: on the grass (depth-sorted), 2: near side

    def face(self, pts, fill, stroke=INK3, sw=0.7, cull=True, bias=0.0, extra=""):
        P3 = [w(p) for p in pts]
        if cull and len(P3) >= 3:
            a, b, c = P3[0], P3[1], P3[2]
            u = [b[i] - a[i] for i in range(3)]
            v = [c[i] - a[i] for i in range(3)]
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            cen = [sum(p[i] for p in P3) / len(P3) for i in range(3)]
            if sum(n[i] * (self.c.e[i] - cen[i]) for i in range(3)) <= 0:
                return
        cen = [sum(p[i] for p in P3) / len(P3) for i in range(3)]
        d = math.dist(cen, self.c.e) - bias
        sp = self.c.pts(P3)
        self.faces.append((self.layer, d, f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in sp)}" fill="{fill}" stroke="{stroke}" '
                              f'stroke-width="{sw}" stroke-linejoin="round" {extra}/>'))

    def box(self, x0, x1, y0, y1, z0, z1, top, side, end, sw=0.7):
        """Six faces wound outward (in plan coordinates, which are left-handed after the flip: wind accordingly)."""
        F = self.face
        F([(x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x1, y0, z1)], top, sw=sw)          # top
        F([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], side, sw=sw)          # bottom
        F([(x0, y0, z0), (x0, y0, z1), (x1, y0, z1), (x1, y0, z0)], side, sw=sw)          # y0 face
        F([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], side, sw=sw)          # y1 face
        F([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], end, sw=sw)           # x0 face
        F([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], end, sw=sw)           # x1 face

    def svg(self):
        return [s for _, _, s in sorted(self.faces, key=lambda f: (f[0], -f[1]))]


def build_scene(c):
    s = Scene(c)
    # far side first: the far rail, the cup-end panel and the sign (the camera stands off the y = 0 rail, behind the tee)
    s.layer = 0
    s.box(0, 120, W, W + T, 0, RH, YELLOW, NAVY_S, NAVY)
    s.box(120, 240, W, W + T, 0, RH, YELLOW, NAVY_S, NAVY)
    s.box(L, L + T, -T, W + T, 0, RH, YELLOW, NAVY, NAVY_S)
    # the sign: a board outside the cup end with a skyline top
    steps = [(0, .55), (.06, .55), (.06, .7), (.12, .7), (.12, .5), (.2, .5), (.2, .85), (.23, .85), (.235, 1.0), (.24, .85),
             (.27, .85), (.27, .6), (.36, .6), (.36, .78), (.42, .78), (.42, .55), (.5, .55), (.5, .92), (.52, .92), (.53, .98),
             (.54, .92), (.56, .92), (.56, .62), (.66, .62), (.66, .74), (.74, .74), (.74, .52), (.82, .52), (.82, .68),
             (.9, .68), (.9, .5), (1, .5)]
    sw_, sh_ = P["sign"]
    xs = L + T + 0.1
    outline = [(xs, -T, 0)] + [(xs, -T + a * sw_, b * sh_) for a, b in steps] + [(xs, -T + sw_, 0)]
    s.face(outline, NAVY_D, INK, 1.0, cull=False, bias=-2)
    for k, (a, b) in enumerate(((.15, .35), (.3, .45), (.45, .3), (.6, .42), (.78, .33))):
        s.face([(xs - 0.05, -T + a * sw_, b * sh_), (xs - 0.05, -T + a * sw_ + 1.2, b * sh_),
                (xs - 0.05, -T + a * sw_ + 1.2, b * sh_ + 1.6), (xs - 0.05, -T + a * sw_, b * sh_ + 1.6)], YELLOW, YELLOW, 0.3, cull=False, bias=-1)
    s.layer = 1
    # wedges: triangular prisms on the grass against the rails
    for xc, yr in P["wedges"]:
        sg = 1 if yr == 0 else -1
        b2, hi, z1 = P["wedge_base"] / 2, P["wedge_in"], SURF + P["wedge_h"] - M.P8["grass"]
        A, B_, C = (xc - b2, yr), (xc + b2, yr), (xc, yr + sg * hi)
        s.face([(A[0], A[1], z1), (C[0], C[1], z1), (B_[0], B_[1], z1)][::(1 if sg > 0 else -1)], YELLOW, "#b88f00", 0.8)
        for P1, P2 in ((A, C), (C, B_)):
            q = [(P1[0], P1[1], SURF), (P2[0], P2[1], SURF), (P2[0], P2[1], z1), (P1[0], P1[1], z1)]
            s.face(q if sg > 0 else q[::-1], "#e0b10f", "#b88f00", 0.8)
    # the ramp: strips of skin, and its two side faces
    x0, x1, y0, y1 = P["ramp"]
    n = 24
    xsr = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
    for a, b in zip(xsr, xsr[1:]):
        za, zb = M.ramp_top(a + 1e-6), M.ramp_top(b - 1e-6)
        tone = "#c9dbf5" if zb >= za else "#a9c2e8"
        s.face([(a, y0, za), (a, y1, za), (b, y1, zb), (b, y0, zb)], tone, "#8eaad6", 0.4, bias=1)
    for yy, rev in ((y0, False), (y1, True)):
        prof = [(x, yy, M.ramp_top(x)) for x in xsr]
        q = [(x0, yy, SURF)] + prof + [(x1, yy, SURF)]
        s.face(q[::-1] if not rev else q, "#7f9fcc", "#5b7fb5", 0.6, bias=1)
    # bumpers: cylinders with a white ring on top
    nseg = 22
    for i, (bx, by) in enumerate(P["bumpers"]):
        r, zt = P["post_d"] / 2, DECK + P["post_len"]
        col = M.BUMPER_COLS[i]
        for k in range(nseg):
            a0, a1 = 2 * math.pi * k / nseg, 2 * math.pi * (k + 1) / nseg
            p0 = (bx + r * math.cos(a0), by + r * math.sin(a0))
            p1 = (bx + r * math.cos(a1), by + r * math.sin(a1))
            lit = 0.75 + 0.25 * math.cos((a0 + a1) / 2 - 2.2)
            s.face([(p0[0], p0[1], SURF), (p0[0], p0[1], zt), (p1[0], p1[1], zt), (p1[0], p1[1], SURF)],
                   shade(col, lit), shade(col, lit), 0.3)
        cap = [(bx + r * math.cos(2 * math.pi * k / nseg), by + r * math.sin(2 * math.pi * k / nseg), zt) for k in range(nseg)]
        s.face(cap[::-1], shade(col, 1.12), INK3, 0.6)
        ring = [(bx + r * 0.62 * math.cos(2 * math.pi * k / nseg), by + r * 0.62 * math.sin(2 * math.pi * k / nseg), zt + 0.02) for k in range(nseg)]
        s.face(ring[::-1], "none", "#fff", 1.4, cull=False, bias=-0.3)
    # near side last: the near rail and the tee-end panel, with lightning bolts and the joint on the near rail's outer face
    s.layer = 2
    s.box(0, 120, -T, 0, 0, RH, YELLOW, NAVY_S, NAVY)
    s.box(120, 240, -T, 0, 0, RH, YELLOW, NAVY_S, NAVY)
    s.box(-T, 0, -T, W + T, 0, RH, YELLOW, NAVY, NAVY_S)
    s.layer = 3
    for xc in (25, 75, 165, 215):
        pts = [(1, -7), (-4, 1), (0, 1), (-2, 7), (4, -1), (0, -1), (2, -7)]
        s.face([(xc + a * 1.3, -T - 0.05, RH / 2 - b * 1.0) for a, b in pts], YELLOW, YELLOW, 0.5, cull=False)
    s.face([(119.85, -T - 0.05, 0.2), (120.15, -T - 0.05, 0.2), (120.15, -T - 0.05, RH - 0.2), (119.85, -T - 0.05, RH - 0.2)],
           NAVY_D, NAVY_D, 0.4, cull=False)
    return s


def shade(hexc, k):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    f = lambda v: max(0, min(255, int(v * k)))
    return f"#{f(r):02x}{f(g):02x}{f(b):02x}"


def look():
    Wd, Hd = 2000, 1250
    c = Cam(eye=(-120, 95, 150), target=(135, -40, 6), f=1500, cx=720, cy=520)
    b = [t(40, 50, "Hole 8, Midnight Pinball: how it looks", 30, INK, weight="bold"),
         t(40, 82, f"From behind the tee. To scale: lane {L} × {W} inside, rails {RH - SURF:g} above the grass, bumpers {P['post_len'] - M.P8['grass']:g} high, "
                   f"the ramp {P['ramp_rise']:g} high, the sign {P['sign'][1]} high. Colours as Rev 08: navy, yellow, bright bumpers.", 16, INK2)]
    # floor shadow and the grass
    fl = [(-25, -25, 0), (L + 25, -25, 0), (L + 25, W + 25, 0), (-25, W + 25, 0)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in c.pts([w(p) for p in fl]))}" fill="#eef0f3"/>')
    gr = [(0, 0, SURF), (L, 0, SURF), (L, W, SURF), (0, W, SURF)]
    b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in c.pts([w(p) for p in gr]))}" fill="{GRASS_TOP}" stroke="{GRASS_D}"/>')
    # cup and tee on the grass
    for (px, py), rr, fill in ((P["cup"], P["cup_d"] / 2, "#111"), (P["tee"], 2.3, "#fff")):
        ring = [w((px + rr * math.cos(2 * math.pi * k / 30), py + rr * math.sin(2 * math.pi * k / 30), SURF + 0.01)) for k in range(30)]
        b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in c.pts(ring))}" fill="{fill}" stroke="{INK3}" stroke-width="0.6"/>')
    # the putt line, faint
    line = [w((P["tee"][0] + 4, 40, SURF + 0.05)), w((P["ramp"][0], 40, SURF + 0.05))]
    (ax, ay), (bx, by) = c.pts(line)
    b.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#fff" stroke-width="2" stroke-dasharray="2 7" opacity="0.8"/>')
    b += build_scene(c).svg()
    # labels with leaders
    def lab(p, txt, dx, dy, anchor="start"):
        x, y = c.p(w(p))
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="{INK2}" stroke-width="1"/>')
        b.append(t(x + dx + (4 if anchor == "start" else -4), y + dy + 4, txt, 13, INK, anchor))
    lab((P["tee"][0], 40, SURF), "tee", -60, 60, "end")
    lab((120, 40, SURF + P["ramp_rise"]), "removable ramp 60 × 24, 5 high", 40, -150)
    lab((P["cup"][0], 40, SURF), "cup", 60, -90)
    lab((L + T, 10, 24), "skyline sign, removable", 50, -60)
    lab((P["wedges"][2][0], 75, SURF + 8), "wedge: 7 glued layers", 120, -40)
    lab((75, -T, 10), "lightning bolts on navy rails", -60, 90, "end")
    lab((120, -T, 4), "joint: two halves bolt here", 40, 90)
    lab((P["bumpers"][1][0], P["bumpers"][1][1], SURF + 15), "bumper: 110 mm uPVC, 15 high", -60, 40, "end")
    # right-hand panel: the home-made parts
    rx, ry = 1480, 150
    b.append(t(rx, ry, "Made at home, after the mock-up", 18, INK, weight="bold"))
    items = [
        ("Bumper (×8)", ["15.8 of 110 mm uPVC on the deck, through", "a hole in the grass; two glued discs in the", "bottom, a flush cap on top; two screws up", "through the deck. Paint bright; white ring."]),
        ("Wedge (×4)", ["Seven 10 × 20 triangles from W1–W4,", "glued into a block 8.4 high; tip rounded.", "Two 4 × 40 screws in from outside the rail."]),
        ("Ramp (×1)", ["Four 60 × 6 formers from F, shaped to the", "profile (build.png), on 24 cm centres-spread;", "1.5 mm polycarbonate skin glued on; two", "pads on the deck hold it; lifts off whole."]),
        ("Sign (×1)", ["N, 82.4 × 30: jigsaw a skyline along its top,", "navy, yellow windows, the hole's name.", "Two removable bolts to the cup-end panel."]),
    ]
    yy = ry + 34
    for head, lines in items:
        b.append(t(rx, yy, head, 15, INK, weight="bold"))
        for k, s_ in enumerate(lines):
            b.append(t(rx, yy + 22 + k * 19, s_, 13, INK2))
        yy += 22 + len(lines) * 19 + 22
    b.append(t(rx, yy + 10, "Every size: plan.png and build.png.", 13, INK3))
    b.append(t(40, Hd - 22, "Claude's drawing of the Rev 08 package (18 Dec), from tools/make_hole08_pinball_look.py. Graphics are placeholders: no logos.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 8: how it looks", b), Wd, Hd


if __name__ == "__main__":
    svg, wd, hd = look()
    render(svg, wd, hd, os.path.join(ROOT, "holes", "08-midnight-pinball", "look"))
