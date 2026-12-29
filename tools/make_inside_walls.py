#!/usr/bin/env python3
"""The inside wall you can see and the ball can touch, hole by hole, with every box joined up.

Usage:  python3 tools/make_inside_walls.py
Writes: docs/inside-walls.svg and .png

Sizes in cm. The boards come from make_skeleton_model.py, with hole 8's middle box (team, 28 Dec) and hole 7's low boards as built (28 Dec photo).
Planned sizes, not taped. Walls up a ramp are measured along the slope. It fails if a counted run has no board behind it, or a board or lid over it.
Not taken off, because each is under 6: the taxis (hole 3) and the wheels (hole 2), where they come up to the wall.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M                                              # noqa: E402
from make_yard_sheets import t, render, wrap_svg, ROOT, INK, INK2            # noqa: E402

GO, JOIN, BACK, OPEN = "#0f9150", "#d32f2f", "#e58a00", "#8a93a3"
S = 1.62                                                                     # px per cm
D = M.DECK / 10
R1, R5 = math.atan2(M.DECK - M.T, 750), math.radians(12)                     # the slopes of the two ramps
TOP5 = 118 + 125 * math.cos(R5)                                              # where hole 5's ramp ends, along the floor

# Things that stand against a wall and hide it. Sizes from make_new_wood.py (funnel, triangles) and make_skeleton_pack.py (hole 6's funnel wedges)
FUNNEL = ((105, 30, 148, 12), (105, -30, 148, 1))
WEDGE8 = ((30, 1), (85, -1), (275, 1), (330, -1))                            # middle of each triangle, and which wall; 20 along the wall, 10 out


def rise1(x):
    return 1.2 + max(0, x - 150) * math.tan(R1)


def rise5(x):
    return 1.2 + min(max(0, x - 118), 122) * math.tan(R5)


def runs(h):
    """[(kind, x0, y0, x1, y1, length)]: go = counted, join = hidden by a join, back = the ball can't get to it, open = no wall."""
    out = []

    def add(kind, x0, y0, x1, y1, slope=0.0):
        out.append((kind, x0, y0, x1, y1, math.hypot(x1 - x0, y1 - y0) / math.cos(slope)))
    if h == 1:
        add("go", 1.2, -30, 1.2, 30)
        for y in (30, -30):
            add("go", 1.2, y, 150, y)
            add("go", 150, y, 225, y, R1)
    if h == 2:
        add("go", 0, -60, 0, 60), add("go", 480, -60, 480, 60)
        for y in (60, -60):
            add("go", 0, y, 480, y)
    if h == 3:
        add("go", 0, -30, 0, 30), add("go", 330, -30, 330, 30)
        for y in (30, -30):
            add("go", 0, y, 105, y), add("back", 105, y, 148, y), add("go", 148, y, 330, y)
    if h == 4:
        add("go", 0, -21, 0, 21), add("go", 360, -21, 360, 21)
        for y in (21, -21):
            add("go", 0, y, 360, y)
    if h == 5:
        add("go", 1.2, -40, 1.2, 40), add("go", 252.8, -40, 252.8, 40)
        for y in (40, -40):
            add("go", 1.2, y, 118, y)
            add("go", 118, y, TOP5, y, R5)
            add("go", TOP5, y, 252.8, y)
    if h == 6:
        add("go", 0, -30, 0, 30)
        for y in (30, -30):
            add("go", 0, y, 108, y), add("back", 108, y, 120, y), add("join", 120, y, 190, y)
        add("open", 190, -30, 190, 30)
        add("go", 190, 30, 220, 30), add("go", 220, 30, 250, 0)              # the short end, then the slanted corner board
        add("go", 250, 0, 250, -26.8), add("back", 250, -26.8, 250, -50), add("go", 250, -50, 250, -210)
        add("go", 190, -210, 250, -210), add("go", 190, -30, 190, -210)
    if h == 7:
        add("go", 0, -40, 0, 40), add("go", 360, -40, 360, 40)
        for y in (40, -40):
            add("go", 0, y, 70, y), add("back", 70, y, 250, y), add("go", 250, y, 360, y)
        add("open", 70, -40, 70, 40), add("open", 250, -40, 250, 40)
    if h == 8:
        add("go", 0, -40, 0, 40), add("go", 360, -40, 360, 40)
        for s in (1, -1):
            x = 0
            for c, k in WEDGE8:
                if k == s:
                    add("go", x, 40 * s, c - 10, 40 * s), add("back", c - 10, 40 * s, c + 10, 40 * s)
                    x = c + 10
            add("go", x, 40 * s, 360, 40 * s)
    return out


def boards(h):
    if h == 8:
        P = []
        for i in range(3):
            P += M.std(8, f"Box {i + 1}", 1200 * i, 1200, 800, (0, 594, 1188), [M.hole_(1000, 400)] if i == 2 else ())
        return P + [M.end(8, "Box 1", 0, 800, True), M.end(8, "Box 3", 3600, 800, False)]
    P = M.HOLES[h]()
    if h == 7:
        P += [M.side(7, "Bridge", 700, 1800, 800, s, 200) for s in (1, -1)]
    return P


def check(h, P):
    """Every counted run: a board right behind it, 5 above the floor of the lane, nothing in front of it and no lid over it."""
    z = {1: rise1, 5: rise5}.get(h, lambda x: D + (14 if h == 6 and x < 190 else 0))
    mid = {1: (110, 0), 2: (240, 0), 3: (165, 0), 4: (180, 0), 5: (120, 0), 7: (180, 0), 8: (180, 0)}
    for kind, x0, y0, x1, y1, _ in runs(h):
        if kind == "open":
            continue
        n = max(3, int(math.hypot(x1 - x0, y1 - y0) / 4))
        for i in range(n):
            f = (i + 0.5) / n
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
            c = mid.get(h) or ((60, 0) if max(x0, x1) <= 190 and y0 > -31 and y1 > -31 else (220, -100) if y < 25 else (205, 0))
            d = math.hypot(x1 - x0, y1 - y0)
            nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            if (c[0] - x) * nx + (c[1] - y) * ny > 0:
                nx, ny = -nx, -ny                                            # points out of the lane, into the board
            at = lambda k, up=5.0: (10 * (x + k * nx), 10 * (y + k * ny), 10 * (z(x) + up))
            slanted = h == 6 and x0 != x1 and y0 != y1                       # this board is drawn on its line, thickness to the inside
            behind = any(p.inside(at(k, 2.0 if h == 7 and kind == "back" else 5.0)) for p in P for k in ((0.6, -0.6) if slanted else (0.6,)))
            assert behind, (h, kind, "no board behind", x, y)
            if kind == "go" and not slanted:
                hit = [p.kind for p in P if p.inside(at(-0.4))]
                assert not hit or (h == 6 and (x < 193 or x > 217)), (h, "something stands in front", hit, x, y)
                over = [p.kind for p in P if p.kind == "Lid" and p.inside((10 * (x - 0.6 * nx), 10 * (y - 0.6 * ny), p.o[2] + 6))]
                assert not over, (h, "a lid covers it", x, y)


def total(h, kind="go"):
    return sum(r[5] for r in runs(h) if r[0] == kind)


# ------------------------------------------------------------------ drawing
def line(x0, y0, x1, y1, col, w, dash="", cap="butt"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>'


def poly(q, fill, stroke="none", w=1, extra=""):
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in q)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


STYLE = {"go": (GO, 7, ""), "join": (JOIN, 7, ""), "back": (BACK, 7, "7 4"), "open": (OPEN, 2.5, "3 6")}
FLOOR, SOFT = "#eef1f5", "#d9dee6"
NAME = M.NAMES


def draw(h, ox, oy, joins, labels, extra=()):
    """ox, oy: the page position of x = 0, y = 0 (the middle of the tee end)."""
    X, Y = (lambda x: ox + x * S), (lambda y: oy - y * S)
    b, P = [], boards(h)
    for p in P:                                                              # floors, then the boards from above
        if abs(p.N[2]) > 0.6 and p.kind not in ("Bench top", "Ball tray", "Box floor", "Lid"):
            b.append(poly([(X(q[0] / 10), Y(q[1] / 10)) for q in (p.at(u, v) for u, v in p.outline)], FLOOR, "#c3cad5"))
    b += [e(X, Y) for e in extra]
    for p in P:
        if abs(p.N[2]) < 0.1 and any(k in p.kind for k in ("ide", "End", "end board", "Back board", "Tunnel front")) and "support" not in p.kind:
            q = [p.at(0, 0), p.at(p.L, 0), p.at(p.L, 0, M.T), p.at(0, 0, M.T)] if abs(p.U[2]) < 0.1 else [p.at(0, 0), p.at(0, p.W), p.at(0, p.W, M.T), p.at(0, 0, M.T)]
            b.append(poly([(X(a[0] / 10), Y(a[1] / 10)) for a in q], "#8b95a5"))
    for x0, y0, x1, y1 in joins:
        b.append(line(X(x0), Y(y0), X(x1), Y(y1), INK, 1.6, "6 5"))
    for kind, x0, y0, x1, y1, _ in sorted(runs(h), key=lambda r: r[0] == "go"):
        c, w, d = STYLE[kind]
        b.append(line(X(x0), Y(y0), X(x1), Y(y1), c, w, d))
    for x, y, s, kind, *a in labels:
        b.append(t(X(x), Y(y) + 6, s, 18, STYLE[kind][0] if kind in STYLE else INK2, a[0] if a else "middle", "bold", 'style="paint-order:stroke" stroke="#fff" stroke-width="5"'))
    return b


def head(x, y, h, note):
    return [t(x, y, f"{h}  {NAME[h]}", 24, INK, weight="bold"), t(x + 800, y, f"{total(h) / 100:.1f} m", 26, GO, "end", "bold"), t(x, y + 25, note, 16.5, INK2)]


def spot(x, y, r, fill, stroke=INK):
    return lambda X, Y: f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r * S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'


def shape(pts, fill, stroke="#0005"):
    return lambda X, Y: poly([(X(a), Y(c)) for a, c in pts], fill, stroke)


def word(x, y, s, col=INK2, size=15):
    return lambda X, Y: t(X(x), Y(y) + 5, s, size, col, "middle")


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def insets(y):
    """Three close-ups: how high the counted wall is, what a straight join hides, and what a corner hides."""
    b, k = [], 5.2
    # 1: the lane cut across
    x, z = 120, y + 190
    b += [t(50, y, "The wall we count is above the lane", 19, INK, weight="bold")]
    for sx in (0, 1):
        ex = x + sx * (60 * k * 0.62)
        b.append(f'<rect x="{ex - (6 if sx == 0 else 0):.1f}" y="{z - 26.5 * k:.1f}" width="6" height="{26.5 * k:.1f}" fill="#8b95a5"/>')
        gx = ex + (2.5 if sx == 0 else -2.5)
        b.append(line(gx, z - 26.5 * k, gx, z - 16.5 * k, GO, 6))
    b.append(f'<rect x="{x}" y="{z - 16.5 * k:.1f}" width="{60 * k * 0.62:.1f}" height="7" fill="#b9c1cd"/>')
    b.append(f'<circle cx="{x + 92}" cy="{z - 16.5 * k - 11:.1f}" r="11" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    b.append(line(60, z, 360, z, INK, 2))
    b += [t(x + 212, z - 21 * k + 5, "10 high: counted", 17, GO, weight="bold"), t(x + 212, z - 8 * k + 5, "16.5: under it (most holes)", 17, INK2)]
    # 2: a straight join, from above
    x0, yy = 560, y + 60
    b += [t(x0, y, "Two boxes in a straight line", 19, INK, weight="bold")]
    b.append(f'<rect x="{x0}" y="{yy}" width="320" height="84" fill="{FLOOR}"/>')
    for q in (yy - 12, yy + 84):
        b.append(f'<rect x="{x0}" y="{q}" width="320" height="12" fill="#8b95a5"/>')
    b += [line(x0, yy + 2, x0 + 320, yy + 2, GO, 7), line(x0, yy + 82, x0 + 320, yy + 82, GO, 7), line(x0 + 160, yy - 24, x0 + 160, yy + 108, INK, 1.8, "6 5")]
    b += [t(x0 + 80, yy + 48, "box 1", 16, INK2, "middle"), t(x0 + 240, yy + 48, "box 2", 16, INK2, "middle"),
          t(x0, yy + 132, "Ends meet flush: nothing is hidden", 17, GO, weight="bold")]
    # 3: a corner
    x0 = 985
    b += [t(x0, y, "A corner", 19, INK, weight="bold")]
    b.append(f'<rect x="{x0 + 24}" y="{yy + 12}" width="190" height="84" fill="{FLOOR}"/>')
    b.append(f'<rect x="{x0 + 24}" y="{yy - 12}" width="190" height="24" fill="#8b95a5"/><rect x="{x0}" y="{yy - 12}" width="24" height="108" fill="#a9b2c0"/>')
    b += [line(x0 + 12, yy - 12, x0 + 12, yy + 12, JOIN, 24), line(x0 + 24, yy + 15, x0 + 214, yy + 15, GO, 7), line(x0 + 27, yy + 12, x0 + 27, yy + 96, GO, 7)]
    b += [t(x0, yy + 124, "1.2 of the end board is covered", 17, JOIN, weight="bold"), t(x0, yy + 146, "by the side board: left out", 17, JOIN, weight="bold")]
    # 4: the lid
    x0 = 1345
    b += [t(x0, y, "Hole 6, where the L joins", 19, INK, weight="bold")]
    b.append(f'<rect x="{x0}" y="{yy + 8}" width="110" height="76" fill="{FLOOR}"/><rect x="{x0 + 250}" y="{yy + 8}" width="80" height="76" fill="{FLOOR}"/>')
    b.append(f'<rect x="{x0 + 110}" y="{yy}" width="140" height="92" fill="#f3c9c6"/>')
    for q in (yy + 8, yy + 84):
        b += [line(x0, q, x0 + 110, q, GO, 7), line(x0 + 110, q, x0 + 250, q, JOIN, 7)]
    b.append(line(x0 + 250, yy + 8, x0 + 330, yy + 8, GO, 7))
    b += [t(x0 + 55, yy + 52, "tee", 16, INK2, "middle"), t(x0 + 180, yy + 52, "lid on", 16, INK, "middle"), t(x0 + 290, yy + 52, "green", 16, INK2, "middle")]
    b += [t(x0, yy + 124, "70 of wall each side is under the", 17, JOIN, weight="bold"), t(x0, yy + 146, "pipe box's lid: left out", 17, JOIN, weight="bold")]
    return b


def main():
    for h in range(1, 9):
        check(h, boards(h))
    T_ = {h: total(h) for h in range(1, 9)}
    all_ = sum(T_.values())
    W, H = 1800, 1970
    b = [t(50, 62, "The inside wall you can see and play off", 36, INK, weight="bold"), t(1750, 62, f"{all_ / 100:.1f} m in all", 36, GO, "end", "bold"),
         t(50, 94, "All eight holes from above, every box joined, one scale. Sizes in cm, from the plans: not taped yet.", 18, INK2)]
    x = 50
    for kind, s, w in (("go", "counted: you see it and the ball can touch it", 440), ("join", "hidden once the pieces are joined", 350), ("back", "behind an obstacle, or out of play", 350), ("open", "no wall here", 200)):
        c, lw, d = STYLE[kind]
        b += [line(x, 128, x + 46, 128, c, lw, d), t(x + 56, 134, s, 18, INK)]
        x += w + 12
    b += [line(x, 128, x + 46, 128, INK, 1.8, "6 5"), t(x + 56, 134, "a join", 18, INK)]
    b += [line(50, 158, 1750, 158, "#d5dae2", 1.5)] + insets(194) + [line(50, 420, 1750, 420, "#d5dae2", 1.5)]
    A, B = 50, 950
    tee, cup = (lambda x, y=0: spot(x, y, 2.6, "#fff")), (lambda x, y=0: spot(x, y, 6, "#17191c"))

    y = 462
    b += head(A, y, 1, "The island has no wall, so nothing is counted there")
    b += draw(1, A + 40, y + 150, [(150, -30, 150, 30), (225, -30, 225, 30)],
              [(75, 38, f(148.8), "go"), (187, 38, f(75 / math.cos(R1)), "go"), (75, -38, f(148.8), "go"), (187, -38, f(75 / math.cos(R1)), "go"), (-4, 0, "60", "go", "end"), (285, -45, "open edge", "open")],
              [tee(30), cup(320), spot(285, 0, 8, "#70a896"), word(110, 0, "lane"), word(187, 0, "ramp")])
    b += head(B, y, 2, "Four boxes. The wheels stop just short of the wall, so nothing is taken off")
    b += draw(2, B + 20, y + 150, [(120 * i, -60, 120 * i, 60) for i in (1, 2, 3)],
              [(240, 51, "480", "go"), (240, -51, "480", "go"), (6, 0, "120", "go", "start"), (474, 0, "120", "go", "end")],
              [tee(35), cup(434)] + [shape([(x - 2.7, c - 18.5), (x + 2.7, c - 18.5), (x + 2.7, c + 18.5), (x - 2.7, c + 18.5)], "#2b2f36") for x, c in ((113.2, 38.9), (194.4, 0), (272.5, -38.9), (352.5, 38.9))])

    y = 790
    b += head(A, y, 3, "The funnel boards cut off 43 of wall on each side")
    fun = [shape([(105, s * 30), (148, s * 30), (148, m), (105, s * 30)], "#fbe3c0") for s, m in ((1, 12), (-1, 1))]
    fun += [lambda X, Y, q=q: line(X(q[0]), Y(q[1]), X(q[2]), Y(q[3]), "#5b6472", 3) for q in FUNNEL]
    b += draw(3, A + 40, y + 118, [(172, -30, 172, 30)],
              [(52, 38, "105", "go"), (126, 38, "43", "back"), (239, 38, "182", "go"), (52, -39, "105", "go"), (126, -39, "43", "back"), (239, -39, "182", "go"), (-4, 0, "60", "go", "end"), (335, 0, "60", "go", "start")],
              fun + [tee(30, 6), cup(312, -17), shape([(149, -13.4), (195, -13.4), (195, 13.4), (149, 13.4)], "#e6a09b"), word(184, 0, "loop", INK),
                     shape([(245, -30), (247.4, -30), (247.4, 0), (245, 0)], "#ffba00"), shape([(295, 0), (297.4, 0), (297.4, 30), (295, 30)], "#ffba00")])
    b += head(B, y, 4, "Along the seat fronts (seats in blue). The wall above the seats is 8.4 m")
    seats = [shape([(0, s * 21), (360, s * 21), (360, s * 30), (0, s * 30)], "#a9bde0", "none") for s in (1, -1)]
    b += draw(4, B + 60, y + 118, [(120, -30, 120, 30), (240, -30, 240, 30)],
              [(180, 38, "360", "go"), (180, -39, "360", "go"), (-5, 0, "42", "go", "end"), (365, 0, "42", "go", "start")],
              seats + [tee(22), cup(330)])

    y = 1052
    b += head(A, y, 5, "Up the ramp it's measured along the slope")
    b += draw(5, A + 40, y + 133, [(118, -40, 118, 40)],
              [(60, 49, "116.8", "go"), (185, 49, "125 + 12.5", "go"), (60, -50, "116.8", "go"), (185, -50, "125 + 12.5", "go"), (-4, 0, "80", "go", "end"), (259, 0, "80  back board", "go", "start")],
              [tee(40)] + [cup(118 + u / 10 * math.cos(R5), 40 - v / 10) for u, v in ((1160, 380), (1010, 550), (890, 240), (720, 620), (650, 105), (460, 350))])
    b += head(B, y, 7, "Platforms only. The bridge's low boards catch a ball that's already out")
    b += draw(7, B + 60, y + 133, [],
              [(35, 49, "70", "go"), (160, 49, "180", "back"), (305, 49, "110", "go"), (35, -50, "70", "go"), (160, -50, "180", "back"), (305, -50, "110", "go"), (-5, 0, "80", "go", "end"), (365, 0, "80", "go", "start")],
              [tee(30), cup(305)])

    y = 1346
    b += head(A, y, 8, "With the new middle box. Each yellow triangle covers 20 of wall")
    lab8 = []
    for s in (1, -1):
        for k, x0, y0, x1, y1, L in runs(8):
            if y0 == y1 == 40 * s:
                lab8.append(((x0 + x1) / 2, 49 if s > 0 else -50, f(L), k))
    b += draw(8, A + 40, y + 133, [(120, -40, 120, 40), (240, -40, 240, 40)], lab8 + [(-4, 0, "80", "go", "end"), (365, 0, "80", "go", "start")],
              [tee(20), cup(340), shape([(149, -12), (211, -12), (211, 12), (149, 12)], "#a9bde0")] +
              [shape([(c - 10, 40 * s), (c + 10, 40 * s), (c, 30 * s)], "#ffba00") for c, s in WEDGE8])
    b += head(B, y, 6, "The L. The slanted corner board counts; the wall behind it doesn't")
    b += draw(6, B + 130, y + 113, [(120, -30, 120, 30), (190, -90, 250, -90)],
              [(54, 38, "108", "go"), (54, -39, "108", "go"), (112, 38, "12", "back"), (155, 38, "70", "join"), (155, -39, "70", "join"), (206, 38, "30", "go"), (240, 24, "42.4", "go", "start"), (-5, 0, "60", "go", "end"),
               (255, -13, "26.8", "go", "start"), (255, -38, "23.2", "back", "start"), (255, -130, "160", "go", "start"), (185, -120, "180", "go", "end"), (220, -219, "60", "go")],
              [tee(30), cup(220, -160), shape([(120, -30), (190, -30), (190, 30), (120, 30)], "#f3c9c6"), word(155, 0, "pipe box, lid on", INK, 13),
               shape([(250, -26.8), (228, -26.8), (250, -50)], "#fbe3c0"), shape([(220, 30), (250, 30), (250, 0)], "#fbe3c0"),
               shape([(108, 30), (120, 30), (120, 22)], "#fbe3c0"), shape([(108, -30), (120, -30), (120, -22)], "#fbe3c0")])

    # the sum
    x, y = A, 1652
    b += [t(x, y, "Added up", 24, INK, weight="bold")]
    for i, h in enumerate(range(1, 9)):
        cx, cy = x + (i // 4) * 400, y + 40 + (i % 4) * 34
        b += [t(cx, cy, f"{h}  {NAME[h]}", 19, INK), t(cx + 340, cy, f"{T_[h] / 100:.2f} m", 19, GO, "end", "bold")]
    yy = y + 190
    b += [line(x, yy - 8, x + 740, yy - 8, INK, 1.5), t(x, yy + 24, "All eight", 24, INK, weight="bold"), t(x + 740, yy + 24, f"{all_ / 100:.1f} m", 26, GO, "end", "bold")]
    b += [t(x, yy + 60, f"Without hole 8's middle box: {(all_ - 240) / 100:.1f} m. The faces of the funnel, triangles", 17, INK2), t(x, yy + 82, "and hole 6's blocks aren't counted: those are obstacles, not walls.", 17, INK2)]
    render(wrap_svg(W, H, "The inside wall you can see and play off", b), W, H, os.path.join(ROOT, "docs", "inside-walls"))
    for h, v in T_.items():
        print(h, NAME[h], f"{v:.1f}", "join", f"{total(h, 'join'):.1f}", "behind", f"{total(h, 'back'):.1f}")
    print("all", f"{all_:.1f}")


if __name__ == "__main__":
    main()
