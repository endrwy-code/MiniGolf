#!/usr/bin/env python3
"""Measurements-only plans (top and side views), in the style of hole 1's plan-simple.png.

Usage:  python3 tools/make_simple_plans.py
Writes: holes/NN-*/plan-simple.svg and .png for holes 2, 3, 4, 5, 6, 7 and 8 (hole 8 reads its sizes from make_hole08_build.py).

Every size is copied from the hole's README.md (the settled design, 16-17 Dec), in cm.
These are slide drawings: the full plans (plan.png, build.png) stay the source for building.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (EARLIER, t, dim, render, wrap_svg, ROOT, INK, INK2, INK3, GRASS, GRASS_D,
                              WATER, WATER_D, WOOD)

LIGHT_WOOD, PALE_WOOD = "#efe2cc", "#f3ecdf"
ROAD, TAXI, LOOP = "#5a5f69", "#f2c230", "#d94a3a"
FLOOR4, SEAT = "#a3a8b0", "#3f6fb5"
RAMP, RED, DARK = "#e3c592", "#c8323c", "#3a3f4a"


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Frame:
    """Top view above, side view below. x along the hole (cm), y across from the centre line (cm, + = right
    as seen from the tee), z up from the room floor (cm)."""

    def __init__(self, title, length, width, S, side_h, left_pad=120):
        self.S, self.L, self.Wd = S, length, width
        self.OX = left_pad
        self.TOPY = 140 + width / 2 * S
        self.SIDEY = self.TOPY + width / 2 * S + 110 + side_h * S
        self.W = int(self.OX + length * S + 150)
        self.H = int(self.SIDEY + 90)
        self.b = [t(30, 36, title, 18, INK, weight="bold"),
                  t(30, self.TOPY - width / 2 * S - 72, "TOP", 12, INK3, weight="bold"),
                  t(30, self.SIDEY - side_h * S - 30, "SIDE", 12, INK3, weight="bold")]

    X = lambda self, v: self.OX + v * self.S
    Y = lambda self, v: self.TOPY + v * self.S
    Z = lambda self, v: self.SIDEY - v * self.S

    def rect(self, x0, y0, x1, y1, fill, stroke="none", sw=1, extra=""):
        self.b.append(f'<rect x="{self.X(x0):.1f}" y="{self.Y(y0):.1f}" width="{(x1-x0)*self.S:.1f}" '
                      f'height="{(y1-y0)*self.S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def srect(self, x0, z0, x1, z1, fill, stroke="none", sw=1, extra=""):
        self.b.append(f'<rect x="{self.X(x0):.1f}" y="{self.Z(z1):.1f}" width="{(x1-x0)*self.S:.1f}" '
                      f'height="{(z1-z0)*self.S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def circle(self, x, y, d, fill, stroke="none", sw=1):
        self.b.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{max(d/2*self.S, 2.5):.1f}" '
                      f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def tee(self, x, y=0):
        self.circle(x, y, 4.3, "#fff", "#333", 1.2)

    def cup(self, x, y=0, d=10.8):
        self.circle(x, y, d, "#222")

    def floor(self):
        self.b.append(f'<line x1="{self.X(-15):.1f}" y1="{self.Z(0)}" x2="{self.X(self.L+15):.1f}" y2="{self.Z(0)}" '
                      f'stroke="{INK}" stroke-width="2"/>')

    def overall(self, half_w=None):
        hw = self.Wd / 2 if half_w is None else half_w
        yd = self.Y(-hw) - 30
        self.b.append(dim(self.X(0), yd, self.X(self.L), yd, n(self.L), -13, INK, size=15))
        xr = self.X(self.L) + 40
        self.b.append(dim(xr, self.Y(-hw), xr, self.Y(hw), n(self.Wd), 16, INK, size=15, side=-1))

    def chain(self, xs, y, colour=INK2):
        yc = self.Y(y) + 30
        for a, c in zip(xs, xs[1:]):
            self.b.append(dim(self.X(a), yc, self.X(c), yc, n(c - a), 13, colour, size=14))

    def zdim(self, x, z0, z1, label, side=1, colour=INK2, size=13):
        self.b.append(dim(x, self.Z(z0), x, self.Z(z1), label, -13 * side, colour, size=size, side=1))

    def svg(self, title):
        return wrap_svg(self.W, self.H, title, self.b), self.W, self.H


# ---------------------------------------------------------------- hole 2, bike wheels
def hole2():
    L, Wd, half = 487.0, 122.0, 60.0
    f = Frame("Hole 2  ·  cm" + EARLIER, L, Wd, 2.0, 45)
    f.rect(0, -61, L, 61, WOOD)
    f.rect(1, -half, L - 1, half, GRASS)
    for j in (121.8, 243.6, 365.4):
        f.b.append(f'<line x1="{f.X(j)}" y1="{f.Y(-half)}" x2="{f.X(j)}" y2="{f.Y(half)}" stroke="#fff" '
                   f'stroke-opacity="0.6" stroke-dasharray="5 4"/>')
    wheels = [(112, -half, -half + 35), (195, -17.5, 17.5), (275, half - 35, half), (355, -half, -half + 35)]
    for x, y0, y1 in wheels:
        f.rect(x - 2.7, y0, x + 2.7, y1, "#2b2f36")
    f.tee(35)
    f.cup(440)
    f.overall()
    f.chain([0, 35, 112, 195, 275, 355, 440, 485], half)
    xl = f.X(0) - 26
    f.b.append(dim(xl, f.Y(-half), xl, f.Y(half), "120", 14, INK2, size=14, side=-1))
    # side
    f.floor()
    for x, *_ in wheels:
        cz = 20.5
        f.b.append(f'<circle cx="{f.X(x):.1f}" cy="{f.Z(cz):.1f}" r="{18.5*f.S:.1f}" fill="none" stroke="#2b2f36" '
                   f'stroke-width="{4*f.S:.1f}"/>')
        f.b.append(f'<circle cx="{f.X(x):.1f}" cy="{f.Z(cz):.1f}" r="{2*f.S:.1f}" fill="#9aa0a8"/>')
    f.srect(0, 0, L, 10, PALE_WOOD, "#a88b5c", 1, 'fill-opacity="0.9"')
    f.srect(0, 9.2, L, 10, GRASS)
    f.srect(0, 10, L, 20, LIGHT_WOOD, WOOD, 1, 'fill-opacity="0.35"')
    xv = f.X(0) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(10), "10", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(10), xv, f.Z(20), "10", 13, INK2, size=13, side=-1))
    xw = f.X(112 - 20.5) - 14
    f.b.append(dim(xw, f.Z(0), xw, f.Z(41), "⌀ 41", 16, INK2, size=13, side=-1))
    xs = f.X(355 + 20.5) + 14
    f.b.append(dim(xs, f.Z(10), xs, f.Z(41), "31 up", -16, INK2, size=13))
    xo = f.X(L) + 40
    f.b.append(dim(xo, f.Z(0), xo, f.Z(41), "41", 16, INK, size=15, side=-1))
    return f.svg("Hole 2, measurements only")


# ---------------------------------------------------------------- hole 3, loop
def hole3():
    L, Wd, half = 332.0, 61.0, 29.2
    f = Frame("Hole 3  ·  cm" + EARLIER, L, Wd, 2.9, 55)
    f.rect(-1, -30.5, L - 1, 30.5, WOOD)
    f.rect(0, -half, 330, half, ROAD)
    for k in range(5):                                    # crosswalk at the tee
        f.rect(4 + 0, -24 + k * 10.5, 16, -24 + k * 10.5 + 5, "#e6e8ec")
    f.b.append(f'<line x1="{f.X(40)}" y1="{f.Y(0)}" x2="{f.X(100)}" y2="{f.Y(0)}" stroke="{TAXI}" stroke-width="2.5" stroke-dasharray="10 8"/>')
    f.b.append(f'<line x1="{f.X(200)}" y1="{f.Y(0)}" x2="{f.X(300)}" y2="{f.Y(0)}" stroke="{TAXI}" stroke-width="2.5" stroke-dasharray="10 8"/>')
    for s in (-1, 1):                                     # funnel walls
        f.b.append(f'<line x1="{f.X(105)}" y1="{f.Y(s*half)}" x2="{f.X(150)}" y2="{f.Y(s*5.5)}" stroke="{WOOD}" stroke-width="5"/>')
    f.rect(150, -5.5, 194, 18.5, LOOP, "#8f2a20", 1.5)    # the loop, seen from above
    f.rect(243.8, -0.8, 246.2, half, TAXI, "#8a6d10")     # T1, right rail
    f.rect(293.8, -half, 296.2, 0.8, TAXI, "#8a6d10")     # T2, left rail
    f.rect(325, -half, 330, half, "#f08a5d")              # foam end
    f.tee(30)
    f.cup(312, 17)
    f.overall(30.5)
    f.chain([0, 30, 105, 150, 194, 245, 295, 312, 330], half)
    # side
    f.floor()
    f.srect(0, 0, 330, 10, PALE_WOOD, "#a88b5c")
    f.srect(0, 9.2, 330, 10, ROAD)
    f.srect(0, 10, 330, 20, LIGHT_WOOD, WOOD, 1, 'fill-opacity="0.35"')
    f.b.append(f'<circle cx="{f.X(172):.1f}" cy="{f.Z(10+21):.1f}" r="{20*f.S:.1f}" fill="none" stroke="{LOOP}" stroke-width="{2.5*f.S:.1f}"/>')
    for x in (245, 295):
        f.srect(x - 1.2, 10, x + 1.2, 20, TAXI, "#8a6d10")
    f.srect(325, 10, 330, 16, "#f08a5d")
    xv = f.X(0) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(10), "10", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(10), xv, f.Z(20), "10", 13, INK2, size=13, side=-1))
    xl = f.X(194) + 16
    f.b.append(dim(xl, f.Z(10), xl, f.Z(52), "⌀ 42", -16, INK2, size=13))
    xt = f.X(245) + 14
    f.b.append(dim(xt, f.Z(10), xt, f.Z(20), "10", -13, INK2, size=13))
    xo = f.X(L) + 40
    f.b.append(dim(xo, f.Z(0), xo, f.Z(52), "52", 16, INK, size=15, side=-1))
    return f.svg("Hole 3, measurements only")


# ---------------------------------------------------------------- hole 4, subway car
def hole4():
    L, half = 360.0, 30.0
    f = Frame("Hole 4  ·  cm" + EARLIER, 362.4, 62.4, 2.6, 40)
    f.OX += 1.2 * f.S                                     # x = 0 at the inside of the tee wall
    f.rect(-1.2, -31.2, 361.2, 31.2, "#7d828b")
    f.rect(0, -half, L, half, FLOOR4)
    runs = [17.5, 65, 95, 65, 17.5]
    x = 0.0
    for i, r in enumerate(runs):
        for s in (-1, 1):
            f.rect(x, s * half if s < 0 else half - 9, x + r, -half + 9 if s < 0 else half, SEAT, "#294a7d")
        x += r
        if i < len(runs) - 1:
            for s in (-1, 1):
                y0 = -half + 9 if s < 0 else half - 9
                f.rect(x, y0 - 0.6, x + 25, y0 + 0.6, "#e7b43a")
            x += 25
    for j in (120, 240):
        f.b.append(f'<line x1="{f.X(j)}" y1="{f.Y(-half)}" x2="{f.X(j)}" y2="{f.Y(half)}" stroke="#fff" '
                   f'stroke-opacity="0.7" stroke-dasharray="5 4"/>')
    poles = [(75, 0), (110, 9), (165, 9), (200, -9), (250, 9), (290, 0)]
    from make_hole04_people import CAST                     # the passengers (18 Dec): what the ball meets; build y is + left
    for _, kind, x0, x1, y0, y1, _ in CAST:
        f.rect(x0, -y1, x1, -y0, "#7a4fa0" if kind == "walk" else "#e07a3f", "#333")
    for px, py in poles:
        f.circle(px, py, 2.6, "#e9ebee", "#333", 1.2)
    f.tee(22)
    f.cup(330)
    f.OX -= 1.2 * f.S
    f.overall()
    f.OX += 1.2 * f.S
    f.chain([0, 22, 75, 110, 165, 200, 250, 290, 330, 360], half + 1.2)
    xl = f.X(-1.2) - 26
    f.b.append(dim(xl, f.Y(-21), xl, f.Y(21), "aisle 42", 14, INK2, size=13, side=-1))
    # side
    f.floor()
    f.srect(-1.2, 0, 361.2, 10, "#6b7079")
    f.srect(-1.2, 10, 361.2, 35, "#c9ccd2", "#8b9099")
    for d in (30, 120, 240, 330):
        f.srect(d - 12.5, 10, d + 12.5, 33, "#e8eaed", "#a3a8b0")
    f.b.append(f'<line x1="{f.X(-1.2)}" y1="{f.Z(20)}" x2="{f.X(361.2)}" y2="{f.Z(20)}" stroke="{SEAT}" stroke-width="2" stroke-dasharray="6 4"/>')
    xv = f.X(-1.2) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(10), "10", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(10), xv, f.Z(20), "10", 13, SEAT, size=13, side=-1))
    f.b.append(dim(xv, f.Z(20), xv, f.Z(35), "15", 13, INK2, size=13, side=-1))
    f.b.append(t(f.X(180), f.Z(20) - 8, "seat tops", 12, SEAT, "middle"))
    xo = f.X(361.2) + 40
    f.b.append(dim(xo, f.Z(0), xo, f.Z(35), "35", 16, INK, size=15, side=-1))
    return f.svg("Hole 4, measurements only")


# ---------------------------------------------------------------- hole 5, arcade board
def hole5():
    L, Wd, half = 253.5, 82.4, 40.0
    f = Frame("Hole 5  ·  cm" + EARLIER, L, Wd, 3.1, 100)
    foot, top, gut = 118.0, 240.3, 252.3
    f.rect(0, -41.2, L, 41.2, RED)
    f.rect(1.2, -half, foot, half, RAMP)
    f.rect(foot, -half, top, half, "#d6b37a")
    f.rect(top, -half, gut, half, DARK)
    c = math.cos(math.radians(12))
    holes = [(1, 116, 2), (2, 101, -15), (3, 89, 16), (4, 72, -22), (5, 65, 29.5), (6, 46, 5)]
    for s, up, ac in holes:
        x, y = foot + up * c, -ac
        f.circle(x, y, 14, RED)
        f.circle(x, y, 11.1, "#222")
        f.b.append(t(f.X(x) - 30, f.Y(y) + 6, str(s), 17, RED, "middle", "bold"))
    f.tee(40)
    f.overall(41.2)
    f.chain([0, 40, foot, top, gut], 41.2)
    x6 = foot + 46 * c
    f.b.append(dim(f.X(x6 - 5.55), f.Y(-5) - 34, f.X(x6 + 5.55), f.Y(-5) - 34, "⌀ 11.1", -12, INK, size=13))
    # side
    f.floor()
    z_top = 1.56 + (top - foot) * math.tan(math.radians(12))
    f.b.append(f'<path d="M{f.X(102.2)},{f.Z(11.6)} L{f.X(L)},{f.Z(37.5)} L{f.X(L)},{f.Z(0)} L{f.X(102.2)},{f.Z(0)} Z" '
               f'fill="#f4d3d6" fill-opacity="0.6" stroke="{RED}"/>')
    f.srect(0, 0, foot, 1.56, RAMP, "#a88b5c")
    f.srect(0, 1.56, 1.2, 11.6, RED)
    f.b.append(f'<path d="M{f.X(foot)},{f.Z(1.56)} L{f.X(top)},{f.Z(z_top)}" stroke="#a88b5c" stroke-width="5"/>')
    f.srect(top, 19.5, gut, 20.7, DARK)
    f.srect(L - 2, 0, L, 98, RED)
    f.b.append(t(f.X(foot + 40), f.Z(1.56 + 40 * math.tan(math.radians(12))) - 20, "12°", 16, INK, weight="bold"))
    xr = f.X(L) + 18
    f.b.append(dim(xr, f.Z(0), xr, f.Z(z_top), "27.5", -14, INK2, size=13))
    xr2 = f.X(L) + 56
    f.b.append(dim(xr2, f.Z(0), xr2, f.Z(37.5), "37.5", -14, INK2, size=13))
    xo = f.X(L) + 100
    f.b.append(dim(xo, f.Z(0), xo, f.Z(98), "98 sign", -16, INK, size=15))
    f.W += 40
    return f.svg("Hole 5, measurements only")


# ---------------------------------------------------------------- hole 7, bridge
def hole7():
    L, Wd = 362.4, 82.4                                    # one width end to end (18 Dec: no river)
    f = Frame("Hole 7  ·  cm" + EARLIER, L, Wd, 2.6, 60)
    d0, d1 = 71.2, 251.2
    f.rect(d0, -40, d1, 40, "#7a828e")                     # the drop: the floor between the side boards
    for s in (-1, 1):
        f.rect(d0, 40 if s > 0 else -41.2, d1, 41.2 if s > 0 else -40, "#9b6b3a")
    f.rect(0, -41.2, d0, 41.2, "#9b6b3a")
    f.rect(1.2, -40, d0, 40, GRASS)
    f.rect(d1, -41.2, L, 41.2, "#9b6b3a")
    f.rect(d1, -40, L - 1.2, 40, GRASS)
    f.rect(d0, -10, d1, 10, "#9aa0ab", "#4a5263")
    for x0 in (d0 - 12, d1):
        for s in (-1, 1):
            f.rect(x0, s * 10 if s > 0 else -18, x0 + 12, 18 if s > 0 else -10, "#c8bfae", "#8b8270")
    f.tee(30)
    f.cup(d1 + 55)
    f.overall()
    f.chain([0, d0, d1, L], 41.2)
    f.b.append(dim(f.X(d0 + 22), f.Y(-10), f.X(d0 + 22), f.Y(10), "20", -13, INK, size=13, side=1))
    f.b.append(dim(f.X(d1), f.Y(14), f.X(d1 + 55), f.Y(14), "55", 12, INK, size=13))
    xl = f.X(0) - 26
    f.b.append(dim(xl, f.Y(-41.2), xl, f.Y(41.2), "82.4", 14, INK2, size=14, side=-1))
    # side
    f.floor()
    f.srect(0, 0, d0, 10, PALE_WOOD, "#a88b5c")
    f.srect(0, 10, d0, 10.8, GRASS)
    f.srect(d1, 0, L, 10, PALE_WOOD, "#a88b5c")
    f.srect(d1, 10, L, 10.8, GRASS)
    f.srect(d0, 0, d1, 20.8, "#f3e6d3", "#b08a5a")           # far side board S1 (behind the bridge)
    f.srect(d0, 1.2, d1, 10.8, "#d7dbe1", "#8b9099")
    for x0 in (d0 - 12, d1):
        f.srect(x0, 10.8, x0 + 12, 56.8, "#c8bfae", "#8b8270")
    for a, b_ in ((0, d0 - 12), (d1 + 12, L)):
        f.b.append(f'<line x1="{f.X(a)}" y1="{f.Z(20.8)}" x2="{f.X(b_)}" y2="{f.Z(20.8)}" stroke="#9b6b3a" stroke-width="2" stroke-dasharray="6 4"/>')
    xv = f.X(0) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(10.8), "10.8", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(10.8), xv, f.Z(20.8), "10", 13, INK2, size=13, side=-1))
    xt = f.X(d1 + 12) + 16
    f.b.append(dim(xt, f.Z(10.8), xt, f.Z(56.8), "46", -14, INK2, size=13))
    xo = f.X(L) + 40
    f.b.append(dim(xo, f.Z(0), xo, f.Z(56.8), "56.8", 16, INK, size=15, side=-1))
    return f.svg("Hole 7, measurements only")

# ---------------------------------------------------------------- hole 6, pipes (round 4 build, OK'd 17 Dec)
def hole6():
    S = 2.1
    f = Frame("Hole 6  ·  cm" + EARLIER, 440, 252, S, 40)
    f.b[2] = t(30, f.SIDEY - 40 * S - 30, "SIDE, UNFOLDED FROM THE TEE", 12, INK3, weight="bold")
    P = lambda x, y: f"{f.X(x):.1f},{f.Y(y - 126):.1f}"
    lane = [(30, 0), (250, 0), (250, 60), (60, 60), (60, 250), (0, 250), (0, 30)]
    f.b.append(f'<polygon points="{" ".join(P(*q) for q in lane)}" fill="{GRASS}"/>')
    f.rect(0, 130 - 126, 60, 250 - 126, "#9ad08a")
    f.rect(0, 60 - 126, 60, 130 - 126, LIGHT_WOOD)
    for (u0, u1, col) in ((12, 32, "#e8a33a"), (30, 52, "#2f9e44"), (48, 8, "#c0392b")):
        f.b.append(f'<line x1="{f.X(u0):.1f}" y1="{f.Y(4):.1f}" x2="{f.X(u1):.1f}" y2="{f.Y(-66):.1f}" stroke="{col}" '
                   f'stroke-opacity="0.45" stroke-width="{10*S:.1f}"/>')
    f.b.append(f'<polygon points="{" ".join(P(*q) for q in lane)}" fill="none" stroke="#a8743f" stroke-width="{2.4*S:.1f}"/>')
    f.b.append(f'<line x1="{f.X(0)}" y1="{f.Y(4)}" x2="{f.X(60)}" y2="{f.Y(4)}" stroke="#a8743f" stroke-width="2"/>')
    f.b.append(f'<line x1="{f.X(0)}" y1="{f.Y(-66)}" x2="{f.X(60)}" y2="{f.Y(-66)}" stroke="#a8743f" stroke-width="2"/>')
    for u in (12, 30, 48):
        f.circle(u, 4, 11.1, "#222")
    from make_hole06_build import wedges as h6_wedges          # the four play fixes (17 Dec): funnel wedges, the wall 36
    from make_hole06_sheets import R4 as h6_R4
    for tri in h6_wedges():
        f.b.append(f'<polygon points="{" ".join(P(*q) for q in tri)}" fill="#7a4a24"/>')
    wx0, wy0, wx1, wy1 = h6_R4["wall"]
    f.b.append(f'<line x1="{f.X(wx0)}" y1="{f.Y(wy0 - 126)}" x2="{f.X(wx1)}" y2="{f.Y(wy1 - 126)}" stroke="#2b2f36" stroke-width="{1.6*S:.1f}"/>')
    f.b.append(f'<line x1="{f.X(34)}" y1="{f.Y(-90)}" x2="{f.X(46)}" y2="{f.Y(-78)}" stroke="#7a4a24" stroke-width="{1.6*S:.1f}"/>')
    f.b.append(f'<polygon points="{P(58, 22)} {P(80, 0)} {P(58, 0)}" fill="#7a4a24"/>')
    f.tee(30, 220 - 126)
    f.cup(190, 30 - 126)
    yd = f.Y(-126) - 30
    f.b.append(dim(f.X(-1.2), yd, f.X(251.2), yd, "252", -13, INK, size=15))
    xl = f.X(-1.2) - 64
    f.b.append(dim(xl, f.Y(-127.2), xl, f.Y(125.2), "252", 16, INK, size=15, side=-1))
    xc = f.X(-1.2) - 14
    for a, b_ in ((250, 130), (130, 60), (60, 0)):
        f.b.append(dim(xc, f.Y(a - 126), xc, f.Y(b_ - 126), n(a - b_), 13, INK2, size=13, side=1))
    f.b.append(dim(f.X(0), f.Y(124) + 22, f.X(60), f.Y(124) + 22, "60", 13, INK2, size=14))
    xr = f.X(251.2) + 18
    f.b.append(dim(xr, f.Y(-126), xr, f.Y(-66), "60", -14, INK2, size=14))
    f.b.append(t(f.X(70), f.Y(-4), "pipe box, lid on", 13, INK2))
    f.b.append(t(f.X(70), f.Y(14), "3 mouths ⌀ 11.1", 13, INK2))
    # side, unfolded along the centre line: tee deck 120, box 70, then the green 250
    f.floor()
    f.srect(0, 0, 120, 24, PALE_WOOD, "#a88b5c")
    f.srect(0, 24, 120, 24.8, "#9ad08a")
    f.srect(120, 0, 190, 37, LIGHT_WOOD, "#a88b5c")
    f.srect(190, 0, 440, 10, PALE_WOOD, "#a88b5c")
    f.srect(190, 10, 440, 10.8, GRASS)
    for a, b_, z in ((0, 120, 34.8), (190, 440, 20.8)):
        f.b.append(f'<line x1="{f.X(a)}" y1="{f.Z(z)}" x2="{f.X(b_)}" y2="{f.Z(z)}" stroke="#a8743f" stroke-width="2" stroke-dasharray="6 4"/>')
    for x, z, lab in ((60, 24.8, "tee deck"), (155, 37, "box"), (315, 10.8, "green")):
        f.b.append(t(f.X(x), f.Z(z) - 8, lab, 12, INK2, "middle"))
    xv = f.X(0) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(24.8), "24.8", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(24.8), xv, f.Z(34.8), "10", 13, INK2, size=13, side=-1))
    xb = f.X(190) + 16
    f.b.append(dim(xb, f.Z(0), xb, f.Z(37), "37", -14, INK2, size=13))
    xo = f.X(440) + 30
    f.b.append(dim(xo, f.Z(0), xo, f.Z(10.8), "10.8", 16, INK2, size=13, side=-1))
    f.b.append(dim(f.X(120), f.Z(0) + 26, f.X(190), f.Z(0) + 26, "70", 13, INK2, size=13))
    return f.svg("Hole 6, measurements only")


# ---------------------------------------------------------------- hole 8, Midnight Pinball (Rev 08, 18 Dec)
def hole8():
    import make_hole08_build as M
    P, T = M.P8, M.T
    L, Wd = M.OUT_L, M.OUT_W                     # 242.4 x 82.4 outside; y here from the centre line
    f = Frame("Hole 8  ·  cm", L, Wd, 3.6, 35)
    c = lambda y: y - 40                         # Rev 08's y (from the top rail) to the centre line
    xo = lambda x: x + T                         # Rev 08's x (from the tee-end panel's inside) to outside
    f.rect(0, -Wd / 2, L, Wd / 2, M.NAVY)
    f.rect(T, -40, L - T, 40, GRASS)
    x0, x1, y0, y1 = P["ramp"]
    f.rect(xo(x0), c(y0), xo(x1), c(y1), "#bcd3f2", "#5b7fb5")
    for xc, yr in P["wedges"]:
        sg = 1 if yr == 0 else -1
        pts = [(xo(xc - 10), c(yr)), (xo(xc + 10), c(yr)), (xo(xc), c(yr + sg * 10))]
        f.b.append(f'<polygon points="{" ".join(f"{f.X(a):.1f},{f.Y(b):.1f}" for a, b in pts)}" fill="{M.YELLOW}" stroke="#b88f00"/>')
    for i, (bx, by) in enumerate(P["bumpers"]):
        f.circle(xo(bx), c(by), 11, M.BUMPER_COLS[i], INK, 1)
    f.b.append(f'<line x1="{f.X(xo(120)):.1f}" y1="{f.Y(-41.2) - 4:.1f}" x2="{f.X(xo(120)):.1f}" y2="{f.Y(41.2) + 4:.1f}" stroke="{INK}" stroke-dasharray="5 4"/>')
    f.tee(xo(20))
    f.cup(xo(220))
    f.overall()
    f.chain([0, xo(20), xo(x0), xo(120), xo(x1), xo(220), L], 41.2)
    xr = f.X(xo(x0)) + 30
    f.b.append(dim(xr, f.Y(c(y1)), xr, f.Y(c(y0)), "24", 13, INK, size=13))
    f.b.append(t(f.X(xo(120)), f.Y(0) + 5, "ramp 60 × 24", 13, INK, "middle", "bold"))
    xl = f.X(0) - 26
    f.b.append(dim(xl, f.Y(40), xl, f.Y(-40), "80", 14, INK2, size=14))
    # side, along the centre line
    f.floor()
    f.srect(0, 0, L, M.P8["rail_h"], "#e9edf5", M.NAVY)
    f.srect(T, M.DECK, L - T, M.SURF, GRASS)
    f.srect(T, 0, L - T, M.DECK, PALE_WOOD, "#a88b5c")
    pts = [(xo(x0 + (x1 - x0) * k / 40), M.ramp_top(x0 + (x1 - x0) * k / 40)) for k in range(41)]
    d = f"M{f.X(xo(x0)):.1f},{f.Z(M.SURF):.1f} " + " ".join(f"L{f.X(a):.1f},{f.Z(z):.1f}" for a, z in pts) + " Z"
    f.b.append(f'<path d="{d}" fill="#bcd3f2" stroke="#5b7fb5"/>')
    for i, (bx, by) in enumerate(P["bumpers"]):
        f.srect(xo(bx) - 5.5, M.SURF, xo(bx) + 5.5, M.SURF + 15, M.BUMPER_COLS[i], "none", 1, 'opacity="0.35"')
    f.srect(L, 0, L + 1.2, 30, M.NAVY_D)
    xv = f.X(0) - 26
    f.b.append(dim(xv, f.Z(0), xv, f.Z(10), "10", 13, INK2, size=13, side=-1))
    f.b.append(dim(xv, f.Z(10), xv, f.Z(20), "10", 13, INK2, size=13, side=-1))
    f.b.append(dim(f.X(xo(120)) + 10, f.Z(10), f.X(xo(120)) + 10, f.Z(15), "5", -11, INK, size=12))
    xo2 = f.X(L) + 40
    f.b.append(dim(xo2, f.Z(0), xo2, f.Z(30), "30", 16, INK, size=15, side=-1))
    return f.svg("Hole 8, measurements only")


if __name__ == "__main__":
    for fn, folder in ((hole2, "02-bike-wheels"), (hole3, "03-loop"), (hole4, "04-subway-car"),
                       (hole5, "05-arcade-board"), (hole6, "06-pipes"), (hole7, "07-bridge"),
                       (hole8, "08-midnight-pinball")):
        svg, w, h = fn()
        render(svg, w, h, os.path.join(ROOT, "holes", folder, "plan-simple"))
