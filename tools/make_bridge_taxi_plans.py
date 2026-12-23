#!/usr/bin/env python3
"""The plans for hole 7's plywood San Francisco bridge and hole 3's taxis (team, 23 Dec), and how hole 6's pipes could cross (an idea).

Usage:  python3 tools/make_bridge_taxi_plans.py
Writes: for-the-carpenter/skeleton/MiniGolf-Bridge-and-Taxi-Plans.pdf   A4 landscape, sizes in cm

Every size comes from make_skeleton_model.py, and the pictures are renders of that model. The script fails if hole 6's pipes
touch each other, the ramp's low end, the lid or the exit board. For the team; the carpenter works from the woodcut sheets.
"""
import math, os, sys

import numpy as np
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M          # noqa: E402
import make_skeleton_pack as K           # noqa: E402
import paint                             # noqa: E402

LW, LH, MX = 841.89, 595.28, 40
RED, BLUE, GREY, YEL = (paint.rgb(k) for k in ("red", "blue", "lightgrey", "yellow"))
cm = lambda v: f"{v / 10:.1f}".rstrip("0").rstrip(".")


class Land(K.Doc):
    def __init__(self, path, title, foot):
        self.c = canvas.Canvas(path, pagesize=(LW, LH), invariant=1, pageCompression=1)
        self.c.setTitle(title)
        self.foot, self.n, self.cache = foot, 0, {}

    def head(self, big, title, sub):
        self.text(MX, LH - 66, big, 42, True)
        self.text(MX + 38, LH - 47, title, 20, True)
        self.text(MX + 38, LH - 65, sub, 10.5, grey=0.3)

    def done(self):
        self.n += 1
        self.text(MX, 20, self.foot, 8, grey=0.45)
        self.text(LW - MX, 20, str(self.n), 8, grey=0.45, align="r")
        self.c.showPage()

    def bullets(self, x, y, items, w, size=10.5, lead=13.8):
        for i, s in enumerate(items, 1):
            self.text(x, y, "•", size)
            y = self.wrap(x + 11, y, s, w - 11, size, lead) - 4
        return y

    def table(self, x, y, widths, rows, size=10, head=None):
        c = self.c
        if head:
            for a, s in zip(np.cumsum([0] + widths[:-1]), head):
                self.text(x + a, y, s, 8.5, grey=0.35)
            y -= 5
        for r in rows:
            c.setStrokeGray(0.8)
            c.setLineWidth(0.5)
            c.line(x, y, x + sum(widths), y)
            low = y
            for k, (a, s) in enumerate(zip(np.cumsum([0] + widths[:-1]), r)):
                if s:
                    low = min(low, self.wrap(x + a, y - 13, s, widths[k] - 10, size, size * 1.28, k == 0))
            y = low + 5
        return y


def box(D, x, y, w, h, rgb, dash=False, fill=True):
    c = D.c
    c.setLineWidth(0.8)
    c.setStrokeGray(0.12)
    c.setFillColorRGB(*rgb)
    c.setDash(*((3, 2),) if dash else ())
    c.rect(x, y, w, h, stroke=1, fill=int(fill))
    c.setDash()


def note(D, x, y, tx, ty, s, align="l", size=9.5):
    """A label with a thin line to the thing it names."""
    c = D.c
    c.setStrokeGray(0.35)
    c.setLineWidth(0.6)
    c.line(x, y, tx + (-3 if align == "l" else 3 if align == "r" else 0), ty + 3)
    c.setFillGray(0.2)
    c.circle(x, y, 1.6, stroke=0, fill=1)
    D.text(tx, ty, s, size, align=align)


# ================================================================== pictures ===================================
def bridge_picture():
    P = M.HOLES[7]()
    return K.render(K.dressed(7, P), 2300, az=-128, el=24, labels=False, max_h=1250, line=1.6)


def taxi_picture():
    P = [p for p in M.HOLES[3]() if p.box in ("Taxis", "Box 2")]
    S = [K.of_piece(p, rgb=(lambda k: k and paint.rgb(k))(paint.on_wood(3, p))) for p in P]
    for s in S:
        s.letter = None
    return K.render(S, 1700, az=-140, el=34, labels=False, max_h=900)


# ------------------------------------------------------------------ hole 6: pipes that cross, in the box as it is drawn
OD, ID = 110, 103.6                                  # "4-inch" uPVC drainage pipe, about 3.2 wall (docs/shopping-list.md)
IN, OUT = 1212, 1896                                 # inside of the front board, outside of the exit board
ZA, ZB = 306 + ID / 2, 176 + ID / 2                  # the pipe's middle where it starts (level with the mouths) and ends (on the grass)
BEND, LOWZ, HIGHZ, COLLAR = 240, 256, 330, 120       # the low pipe bends 240 in, the high one 240 before the end; the low one is a whole pipe for its first 120
PIPES = {"low": [(IN, 0, ZA), (IN + BEND, 180 * BEND / (OUT - IN), LOWZ), (OUT, 180, ZB)],
         "high": [(IN, 180, ZA), (OUT - BEND, 180 * BEND / (OUT - IN), HIGHZ), (OUT, 0, ZB)],
         "straight": [(IN, -180, ZA), (OUT, -180, ZB)]}
PCOL = {"low": RED, "high": BLUE, "straight": YEL}


def dense(p, n=300):
    p = np.array(p, float)
    return np.vstack([a + (b - a) * np.linspace(0, 1, n)[:, None] for a, b in zip(p, p[1:])])


def near(P, A):
    return np.sqrt(((P[:, None] - A[None]) ** 2).sum(2)).min(1)


def pipe_gap():
    """How far the two crossing pipes stay apart, in mm, with the top half of the low one cut away after its collar."""
    A, B = dense(PIPES["high"]), dense(PIPES["low"])
    d = np.array([OUT - IN, 180.0, 0]) / math.hypot(OUT - IN, 180)
    across, r = np.array([-d[1], d[0], 0]), OD / 2
    whole = B[B[:, 0] < IN + COLLAR]
    gaps = [near(whole[::3], A).min() - OD]
    half = B[B[:, 0] >= IN + COLLAR]
    for f in np.linspace(-1, 1, 9):                                  # the half pipe's wall, rim to rim
        gaps.append(near((half + across * r * f - np.array([0, 0, r * math.sqrt(1 - f * f)]))[::3], A).min() - r)
    for y in (-12, 0, 12):                                           # the top of a ball rolling in it
        gaps.append(near((half + across * y + np.array([0, 0, 42.7 - ID / 2 + y * y / 60]))[::3], A).min() - r)
    lid, ex = 435, [q for q in M.HOLES[6]() if q.kind == "Exit board"][0]
    assert max(A[:, 2].max(), B[:, 2].max()) + r < lid - 10, "a pipe touches the lid"
    for name, p in PIPES.items():                                    # each pipe passes between the exit board and the low cross piece
        a, b = np.array(p[-2], float), np.array(p[-1], float)
        s = (b - a) / np.linalg.norm(b - a)
        half_h = r / math.hypot(s[0], s[1]) + 12 * abs(s[2] / s[0])
        assert b[2] + half_h < M.EXIT_Z and b[2] - half_h > M.LEG, (name, half_h, "doesn't fit under the exit board")
    return min(gaps)


def pipe_solids():
    out = []
    for name, pts in PIPES.items():
        cuts = [(np.array(a, float), np.array(b, float)) for a, b in zip(pts, pts[1:])]
        for i, (a, b) in enumerate(cuts):
            d = (b - a) / np.linalg.norm(b - a)
            U = np.cross((0, 0, 1.0), d)
            U /= np.linalg.norm(U)
            V = np.cross(d, U)
            runs = [(a, b, False)]
            if name == "low":
                m = a + (b - a) * (COLLAR / BEND)
                runs = [(a, m, False), (m, b, True)] if i == 0 else [(a, b, True)]
            for p, q, open_ in runs:
                L = np.linalg.norm(q - p)
                if open_:
                    arc = [math.pi + math.pi * k / 16 for k in range(17)]
                    o = [(OD / 2 * math.cos(t), OD / 2 * math.sin(t)) for t in arc] + [(ID / 2 * math.cos(t), ID / 2 * math.sin(t)) for t in arc[::-1]]
                    out.append(K.Solid(o, p, U, V, d, L, rgb=PCOL[name]))
                else:
                    out.append(K.Solid(K.ngon(OD / 2, 32), p, U, V, d, L, [K.ngon(ID / 2, 32)], PCOL[name]))
    return out


def pipes_open():
    keep = ("Tunnel front", "Tunnel side", "Exit board")
    S = [K.of_piece(p) for p in M.HOLES[6]() if p.box == "Tunnel box" and p.kind in keep and not (p.kind == "Tunnel side" and p.o[1] < 0)]
    for s in S:
        s.letter = None
    return K.render(S + pipe_solids(), 1500, az=-118, el=46, labels=False, max_h=1000)


def pipes_from_green():
    P = [p for p in M.HOLES[6]() if p.box in ("Tunnel box", "Green 1") and p.kind != "Tunnel ramp" and not (p.box == "Green 1" and p.kind == "Side board")]
    S = [s for s in K.dressed(6, M.HOLES[6]())]
    keep = {id(p): paint.on_wood(6, p) for p in P}
    S = [K.of_piece(p, rgb=keep[id(p)] and paint.rgb(keep[id(p)])) for p in P]
    for s in S:
        s.letter = None
    S.append(K.cover(next(p for p in P if p.box == "Green 1" and p.kind == "Deck"), K.GRASS))
    S += [K.block(1897, 1899, -300 + 30 * i + 1, -300 + 30 * i + 29, 180, M.EXIT_Z + 12, (0.1, 0.1, 0.11)) for i in range(20)]
    return K.render(S, 1300, az=38, el=26, labels=False, max_h=900)


# ================================================================== pages ======================================
def page_bridge(D):
    D.head("7", "The bridge: San Francisco, in plywood", "What it will look like. Nothing here is 3D printed, and nothing sticks out beside the bridge any more.")
    D.image(K_PIC["bridge"], MX, LH - 78, LW - 2 * MX, 372)
    y = 128
    w = (LW - 2 * MX - 40) / 3
    for i, (t_, s) in enumerate((("How it plays", "Same as before: putt from the first deck, across a bridge 20 wide and 180 long, to the cup. A ball that falls off costs 1 stroke and is played again."),
                                 ("What holds it up", "Two ribs under the bridge's edges, and the towers. Three flat strips on the floor keep the long blue sides in place. They're 1.2 thick, so you hardly see them."),
                                 ("Colours", "Towers, ribs and ropes: Talk Of The Town red. Bridge and decks: light grey. Sides and floor strips: blue. All paints you already chose."))):
        x = MX + i * (w + 20)
        D.text(x, y, t_, 12, True)
        D.wrap(x, y - 16, s, w, 10.5, 13.8)
    D.done()


def page_bridge_sizes(D):
    P = [p for p in M.HOLES[7]() if p.box == "Bridge box"]
    D.head("7", "The bridge: sizes", "In cm. Left: from the side, with the near blue side board taken away. Right: from the tee.")
    k, x0, y0 = 0.255, MX + 30, 246
    X, Z = (lambda v: x0 + (v - 700) * k), (lambda v: y0 + v * k)
    c = D.c
    box(D, X(700), Z(0), 1800 * k, 200 * k, [v * 0.45 + 0.55 for v in BLUE])
    order = {"Cross piece": 0, "Floor strip": 1, "Corner block": 2, "Tower bar": 3, "Bridge rib": 4, "Bridge": 5, "Tower leg half": 6}
    for p in sorted(P, key=lambda p: order.get(p.kind, -1)):
        if p.kind not in order or p.kind == "Corner block":
            continue
        (a, b), _, (e, f) = M.bbox(p)
        box(D, X(a), Z(e), (b - a) * k, (f - e) * k, paint.rgb(paint.on_wood(7, p)))
    main, hang = K.bridge_ropes()
    c.setStrokeColorRGB(*RED)
    for lines, lw in ((main[:1], 2.2), (hang[:15], 0.8)):
        c.setLineWidth(lw)
        for ln in lines:
            for a, b in zip(ln, ln[1:]):
                c.line(X(a[0]), Z(a[2]), X(b[0]), Z(b[2]))
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(X(700) - 26, Z(0), X(2500) + 26, Z(0))
    top, t0, t1 = M.DECK + M.TOWER_H, *M.TOWERS
    K.dim(D, X(700), Z(0) - 16, X(t0), Z(0) - 16, cm(t0 - 700), -1, 9)
    K.dim(D, X(t0), Z(0) - 16, X(t1), Z(0) - 16, f"{cm(t1 - t0)} between the towers", -1, 9)
    K.dim(D, X(t1), Z(0) - 16, X(2500), Z(0) - 16, cm(2500 - t1), -1, 9)
    K.dim(D, X(700), Z(0) - 38, X(2500), Z(0) - 38, "180", -1, 9)
    K.dim(D, X(700) - 14, Z(0), X(700) - 14, Z(M.DECK), cm(M.DECK), -1, 9)
    K.dim(D, X(1600) + 12, Z(M.DECK), X(1600) + 12, Z(M.DECK + 100), "10", 1, 9)
    K.dim(D, X(t0) - M.LEG_W / 2 * k, Z(top) + 14, X(t0) + M.LEG_W / 2 * k, Z(top) + 14, cm(M.LEG_W), 1, 9)
    c.setFillGray(1)
    c.setFont("B", 9)
    c.drawCentredString(X(1600), Z(110), "rib, 6 high, one under each edge")
    D.text(X(1600), Z(30), "flat strip on the floor, 10 wide", 9, True, align="c")
    # ---------------- from the tee
    fx = LW - MX - 412 * k
    Y = lambda v: fx - v * k
    for p in P:
        if p.kind in ("Long side board", "Floor strip", "Corner block", "Bridge rib", "Bridge") or (p.kind.startswith("Tower") and M.bbox(p)[0][0] < 1300):
            if p.kind == "Corner block":
                s = 1 if p.o[1] > 0 else -1
                pa = c.beginPath()
                pa.moveTo(Y(s * 400), Z(12)); pa.lineTo(Y(s * 300), Z(12)); pa.lineTo(Y(s * 400), Z(112)); pa.close()
                c.setFillColorRGB(*BLUE); c.setStrokeGray(0.12); c.setLineWidth(0.8); c.drawPath(pa, stroke=1, fill=1)
                continue
            _, (a, b), (e, f) = M.bbox(p)
            box(D, Y(b), Z(e), (b - a) * k, (f - e) * k, paint.rgb(paint.on_wood(7, p)))
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(Y(412) - 12, Z(0), Y(-412) + 12, Z(0))
    K.dim(D, Y(412), Z(0) - 16, Y(-412), Z(0) - 16, "82.4", -1, 9)
    K.dim(D, Y(100), Z(M.DECK) + 8, Y(-100), Z(M.DECK) + 8, "20", 1, 9)
    K.dim(D, Y(-124) + 60, Z(0), Y(-124) + 60, Z(top), cm(top), 1, 10)
    K.dim(D, Y(-124) + 30, Z(M.DECK), Y(-124) + 30, Z(top), cm(M.TOWER_H), 1, 9)
    for z in M.BARS[1:]:
        K.dim(D, Y(124) - 8, Z(z), Y(124) - 8, Z(z + 40), "", -1)
        D.text(Y(124) - 14, Z(z + 20) - 3, cm(z - M.DECK), 9, True, align="r")
    D.wrap(Y(124) - 104, Z(top) + 30, "Bottom of each bar, measured from the bridge", 92, 8.5, 10.5, grey=0.3)
    K.dim(D, Y(124), Z(top) + 10, Y(100), Z(top) + 10, "2.4", 1, 9)
    y = 158
    w = (LW - 2 * MX - 30) / 2
    D.text(MX, y, "New plywood pieces (they all fit on one extra sheet)", 12, True)
    D.table(MX, y - 14, [130, 90, 140], [(f"{q} × {kind.lower()}", f"{cm(a)} × {cm(b)}", use) for L_, kind, q, a, b, p in M.table(M.collect()[7])
                                        for use in [{"Bridge rib": "", "Floor strip": "", "Tower leg half": "glued in pairs: 4 legs", "Corner block": "triangles, hold the sides up", "Tower bar": "4 a tower"}.get(kind)]
                                        if kind in K.NEW_BRIDGE], 10)
    D.text(MX + w + 30, y, "Good to know", 12, True)
    D.bullets(MX + w + 30, y - 18, ("Worked out on paper: pushing down 20 kg in the middle bends the bridge about 1 mm. It isn't built or tested, so nobody stands on it.",
                                    "The towers are for looks as well as support, not for leaning on.",
                                    "It's 76.5 high now. In the lorry it goes on top, with nothing stacked on it.",
                                    "Don't print the old towers: that frees about 32 printer hours."), w - 10, 10, 13)
    D.done()


def page_ropes(D):
    D.head("7", "The bridge: ropes", "Two thick ropes over the towers, and 30 thin cords hanging from them. They're for looks: they don't carry the bridge.")
    main, hang = K.bridge_ropes()
    ln = lambda p: sum(np.linalg.norm(np.subtract(b, a)) for a, b in zip(p, p[1:])) / 1000
    m1, total = ln(main[0]), sum(map(ln, hang))
    y = LH - 98
    D.text(MX, y, "What to buy", 13, True)
    y = D.table(MX, y - 14, [92, 150, 188], [
        ("2 main ropes", f"8 mm thick. {m1:.1f} m each, plus 30 cm to tie: buy 8 m", "Soft braided polyester or cotton, red. It hangs in a smooth curve. Avoid stiff, shiny plastic rope (polypropylene): it kinks."),
        ("30 hangers", f"3 to 4 mm thick. {total:.1f} m, plus the knots: about 16 m, so buy 20 m or a 30 m bundle", "Paracord (nylon or polyester), red. It knots easily and hardly stretches. Avoid elastic."),
        ("4 big screw eyes", "12 mm or more inside", "One on top of each leg. Drill a small hole first, 0.6 from one face, not in the glue line."),
        ("Can't find red?", "", "Buy white cotton rope and brush on the red paint you're already buying."),
        ("LED string, if you like", "two, about 3 m each, battery", "Wind one along each main rope.")], 10)
    y -= 26
    D.text(MX, y, "How to put them on", 13, True)
    y -= 18
    for i, s in enumerate(("Paint the bridge first, and let it dry.",
                           "Put a screw eye on top of each leg. Drill a 10 mm hole in each rib, 5 from each end of the bridge and 3 below its underside.",
                           "Thread each main rope: in through one end hole, over both towers, in through the other end hole. Knot one end inside.",
                           "Pull until the lowest point hangs 10 above the bridge, then knot the other end. Don't pull it tight: that would bend the towers in.",
                           "Drill 5 mm holes along both ribs, one every 10 and 2.5 below the bridge's underside: 11 between the towers and 2 outside each.",
                           "Hangers, from the middle outwards: tie to the main rope, pass through the hole, knot inside. Just straight, not tight."), 1):
        D.text(MX, y, str(i), 11, True)
        y = D.wrap(MX + 16, y, s, 410, 10.5, 13.4) - 3.5
    # ---------------- two details
    c, x = D.c, MX + 480
    D.text(x, LH - 98, "Top of a tower", 13, True)
    k, ox, oy = 0.75, x + 72, LH - 268
    box(D, ox, oy, 60 * k, 130 * k, RED)
    c.setStrokeGray(0.25)
    c.setLineWidth(2.4)
    c.circle(ox + 30 * k, oy + 130 * k + 13, 9, stroke=1, fill=0)
    c.line(ox + 30 * k, oy + 130 * k + 4, ox + 30 * k, oy + 130 * k - 12)
    c.setStrokeColorRGB(*[v * 0.8 for v in RED])
    c.setLineWidth(6.5)
    p = c.beginPath()
    p.moveTo(ox - 58, oy + 18); p.curveTo(ox - 20, oy + 90, ox + 6, oy + 130 * k + 13, ox + 30 * k, oy + 130 * k + 13)
    p.curveTo(ox + 60, oy + 130 * k + 13, ox + 70, oy + 70, ox + 112, oy + 14)
    c.drawPath(p, stroke=1, fill=0)
    note(D, ox + 30 * k + 8, oy + 130 * k + 18, ox + 92, oy + 130 * k + 22, "screw eye in the top of the leg")
    note(D, ox + 84, oy + 50, ox + 122, oy + 62, "main rope, free to slide")
    note(D, ox + 20, oy + 24, ox + 122, oy + 30, "leg, 6 wide from the side")
    D.text(x, LH - 306, "A hanger, seen from the end of the bridge", 13, True)
    k, ox, oy = 1.5, x + 210, LH - 482
    box(D, ox - 110 * k, oy + 60 * k, 110 * k, 12 * k, GREY)
    box(D, ox - 12 * k, oy, 12 * k, 60 * k, RED)
    c.setStrokeColorRGB(*[v * 0.8 for v in RED])
    hy = oy + (128 - 93) * k
    c.setLineWidth(2.6)
    c.line(ox - 17 * k, hy, ox + 2, hy)
    c.line(ox + 2, hy, ox + 12 * k, oy + 150)
    c.setFillColorRGB(*[v * 0.8 for v in RED])
    c.circle(ox - 18 * k, hy, 4.5, stroke=0, fill=1)
    c.circle(ox + 12 * k, oy + 152, 7, stroke=0, fill=1)
    D.text(ox - 60 * k, oy + 63.5 * k, "bridge", 9.5, align="c")
    note(D, ox - 6 * k, oy + 10, ox + 24, oy + 6, "rib")
    D.text(ox - 24 * k, hy - 3, "knot inside", 9.5, align="r")
    note(D, ox + 5, hy + 16, ox + 34, hy + 12, "hanger")
    note(D, ox + 12 * k, oy + 152, ox + 34, oy + 149, "main rope")
    D.text(x, 78, "When a ball stops on the bridge", 12, True)
    D.wrap(x, 62, "The ropes get in the way of a putter. Claude's suggestion: put the ball back at the start of the bridge, no extra stroke.", LW - MX - x, 10.5, 13.4)
    D.done()


def page_taxis(D):
    D.head("3", "The two taxis", "Plywood shapes, 2.4 thick, standing across the road after the loop. The carpenter cuts and glues them; we paint them.")
    P = M.HOLES[3]()
    k, x, y = 1.12, MX + 16, LH - 268
    D.text(MX, LH - 98, "What the carpenter cuts: 4 of these", 13, True)
    c = D.c
    pa = c.beginPath()
    for i, (u, v) in enumerate(M.TAXI):
        (pa.moveTo if i == 0 else pa.lineTo)(x + u * k, y + v * k)
    pa.close()
    c.setFillColorRGB(*YEL)
    c.setStrokeGray(0)
    c.setLineWidth(1.2)
    c.drawPath(pa, stroke=1, fill=1)
    K.dim(D, x + 90 * k, y + 100 * k + 9, x + 210 * k, y + 100 * k + 9, "12", 1, 10)
    K.dim(D, x, y - 14, x + 300 * k, y - 14, "30", -1, 10)
    K.dim(D, x + 300 * k + 14, y, x + 300 * k + 14, y + 50 * k, "5", 1, 10)
    K.dim(D, x + 300 * k + 14, y + 50 * k, x + 300 * k + 14, y + 100 * k, "5", 1, 10)
    for a, b, s in ((0, 60, "6"), (60, 90, "3"), (210, 240, "3"), (240, 300, "6")):
        K.dim(D, x + a * k, y + 16, x + b * k, y + 16, s, 1, 9)
    yy = y - 48
    for i, s in enumerate(("Cut four, straight cuts only. They fit in the leftover of hole 3's second sheet, so they need no extra wood.",
                           "Glue two and two, face to face: two taxis, 2.4 thick.",
                           "We paint both yellow (Deep Marigolds): both faces and all the edges. Dark grey windows on the top part if you like.",
                           "Glue felt on the side of taxi 1 that faces the tee. It stops the ball that comes out of the loop.",
                           "Stand them on the road and screw up from under the deck, two screws each, 0.6 from one face: a screw in the glue line splits them."), 1):
        D.text(MX, yy, str(i), 11, True)
        yy = D.wrap(MX + 16, yy, s, 350, 10.5, 13.6) - 4
    # ---------------- where they go
    x = MX + 418
    D.image(K_PIC["taxi"], x, LH - 84, LW - MX - x, 215)
    D.text(x, 262, "Where they stand on the second box (from above)", 13, True)
    j = 1720                                                       # where the second box starts: the notched end
    k = (LW - MX - x) / (3312 - j)
    X, Y = (lambda v: x + (v - j) * k), (lambda v: 170 + v * k)
    box(D, X(j), Y(-300), (3300 - j) * k, 600 * k, paint.rgb("darkgrey"))
    box(D, X(j), Y(-135), 230 * k, 270 * k, RED)
    for s in (1, -1):
        box(D, X(j), Y(300) if s > 0 else Y(-312), (3312 - j) * k, 12 * k, GREY)
    box(D, X(3300), Y(-312), 12 * k, 624 * k, GREY)
    for tx, ty in M.TAXIS:
        box(D, X(tx), Y(ty), 24 * k, 300 * k, YEL)
    cup = next(q for p in P for q in p.cuts if q["what"] == "cup")
    deck2 = next(p for p in P if p.kind == "Deck, box 2")
    cx, cy = deck2.at(cup["u"], cup["v"])[:2]
    c.setFillGray(0.05)
    c.circle(X(cx), Y(cy), cup["d"] / 2 * k, stroke=0, fill=1)
    c.setFillGray(1)
    c.setFont("B", 9.5)
    c.drawString(X(2450) + 12, Y(-190), "taxi 1")
    c.drawRightString(X(2950) - 5, Y(170), "taxi 2")
    c.drawCentredString(X(cx), Y(cy) + (18 if cy < 0 else -26), "cup")
    c.drawCentredString(X(j + 115), Y(-10), "loop")
    c.setStrokeGray(1)
    c.setLineWidth(1.2)
    c.line(X(2030), Y(5), X(2400), Y(5))
    c.line(X(2400), Y(5), X(2385), Y(20))
    c.line(X(2400), Y(5), X(2385), Y(-10))
    K.dim(D, X(j), Y(-312) - 14, X(2450), Y(-312) - 14, "73", -1, 9)
    K.dim(D, X(j), Y(-312) - 34, X(2950), Y(-312) - 34, "123 from the second box's notched end", -1, 9)
    D.done()


def page_pipes(D, gap):
    D.head("6", "The pipes: how they would cross", "An idea, not decided. It fits inside the box the carpenter is already making, so nothing has to wait.")
    D.text(MX, LH - 92, "Inside the box, lid off", 12, True)
    D.image(K_PIC["pipes"], MX, LH - 98, 330, 232)
    D.text(MX + 350, LH - 92, "From the side", 12, True)
    c, k = D.c, 0.34
    x0, y0 = MX + 372, LH - 312
    X, Z = (lambda v: x0 + (v - 1080) * k), (lambda v: y0 + v * k)
    wood = (0.94, 0.90, 0.82)
    box(D, X(1080), Z(293), 120 * k, 12 * k, wood)
    for a, b, e, f in ((1200, 1212, 0, 435), (1200, 1900, 435, 447), (1884, 1896, 0, 153), (1884, 1896, M.EXIT_Z, 435), (1900, 2060, 153, 165)):
        box(D, X(a), Z(e), (b - a) * k, (f - e) * k, wood)
    c.setFillGray(1)
    c.rect(X(1200) - 0.6, Z(306), 12 * k + 1.2, 108 * k, stroke=0, fill=1)
    for name in ("straight", "low", "high"):
        p = PIPES[name]
        c.setStrokeColorRGB(*PCOL[name])
        c.setLineWidth(4.5 if name != "straight" else 2.2)
        c.setLineJoin(1)
        if name == "straight":
            c.setDash(5, 3)
        pa = c.beginPath()
        for i, q in enumerate(p):
            (pa.moveTo if i == 0 else pa.lineTo)(X(q[0]), Z(q[2] - ID / 2))
        c.drawPath(pa, stroke=1, fill=0)
        c.setDash()
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(X(1060), Z(0), X(2080), Z(0))
    D.text(X(1140), Z(322), "tee", 9.5, align="c")
    D.text(X(1980), Z(178), "green", 9.5, align="c")
    D.text(X(1550), Z(388), "goes over", 9.5, True, align="c")
    D.text(X(1500), Z(165), "goes under", 9.5, True, align="c")
    D.text(X(1550), Z(60), "The lines are the pipes' floors: where the ball rolls.", 8.5, grey=0.35, align="c")
    y = 226
    w = 452
    D.text(MX, y, "The three pipes (all 110 mm drainage pipe, about 2.3 m in total)", 12, True)
    y = D.table(MX, y - 14, [96, 110, 246], [
        ("Left mouth", "comes out in the middle", "Two straight lengths with one gentle bend. Runs nearly level, over the other pipe, then dips."),
        ("Middle mouth", "comes out on the left", "Two straight lengths with one gentle bend. Dips first, then runs nearly level underneath. Cut its top half off after the first 12, or the pipes don't fit."),
        ("Right mouth", "comes out on the right", "One straight length.")], 10)
    y -= 20
    D.wrap(MX, y, f"Each bend is about 19°. Join the two lengths with strong tape on the outside. Don't use elbow fittings: they're too sharp, and a ball can stop in them. The covered ramp comes out first (it isn't screwed down); the board that held its high end stays. The pipes rest on blocks of offcut wood, and offcuts fill the gaps between their ends, so no ball rolls back in. On paper the crossing pipes clear each other by about {gap / 10:.0f} cm. Test 20 balls down each before the lid goes on, and see which exit turns out best.", w, 10, 13)
    x = MX + 480
    D.text(x, 226, "What players see from the green", 12, True)
    D.image(K_PIC["green"], x, 218, LW - MX - x, 118)
    D.wrap(x, 88, "A board and a black felt curtain close the back. You see where a ball comes out, but not which mouth it went into. The carpenter's pages have this board now; the felt is ours.", LW - MX - x, 10, 13)
    D.done()


K_PIC = {}


def main():
    gap = pipe_gap()
    assert gap > 8, gap
    K_PIC.update(bridge=bridge_picture(), taxi=taxi_picture(), pipes=pipes_open(), green=pipes_from_green())
    out = os.path.join(M.OUT, "MiniGolf-Bridge-and-Taxi-Plans.pdf")
    D = Land(out, "Mini golf: plans for the bridge and the taxis", f"Mini golf  ·  bridge and taxi plans  ·  {K.ISSUE}  ·  sizes in cm")
    page_bridge(D)
    page_bridge_sizes(D)
    page_ropes(D)
    page_taxis(D)
    page_pipes(D, gap)
    D.save()
    print(out, D.n, "pages; crossing pipes clear by", round(gap, 1), "mm")


if __name__ == "__main__":
    main()
