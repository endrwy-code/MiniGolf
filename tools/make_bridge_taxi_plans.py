#!/usr/bin/env python3
"""The plans for hole 7's plywood San Francisco bridge and hole 3's taxis (team, 23 Dec), and hole 6's crossing pipes (team, 24 Dec).

Usage:  python3 tools/make_bridge_taxi_plans.py
Writes: for-the-carpenter/skeleton/MiniGolf-Bridge-and-Taxi-Plans.pdf   A4 landscape, sizes in cm
        holes/03-loop/taxis.png                                         the taxis in four pictures
        holes/06-pipes/pipe-cuts.png                                    how to cut hole 6's three half pipes (also page 8)

Every size comes from make_skeleton_model.py, and the pictures are renders of that model. The script fails if hole 6's pipes
touch each other or anything else in the box. For the team; the carpenter works from the woodcut sheets.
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
    S += K.taxi_paint(P)
    return K.render(S, 1700, az=-140, el=34, labels=False, max_h=900)


def taxi_sheet():
    """holes/03-loop/taxis.png: from four boards to two taxis on the road, in four pictures."""
    from PIL import Image, ImageDraw, ImageFont
    f = lambda z, b=True: ImageFont.truetype(K.FD + ("Bold.ttf" if b else "Regular.ttf"), z)
    P = M.HOLES[3]()
    half = [p for p in P if p.kind == "Taxi half"][:2]
    wood = paint.rgb("wood")
    plain = lambda p, dx=0.0, dy=0.0, rgb=wood: K.of_piece(p, rgb=rgb, shift=(dx - p.o[0], dy - p.o[1], -p.o[2]))
    def bare(S):
        for s in S:
            s.letter = None
        return S
    ball = lambda x, y, z=0.0: [K.Solid(K.ngon(max(0.6, math.sqrt(max(0, 21.35 ** 2 - (h + 1.1 - 21.35) ** 2))), 36), (x, y, z + h), M.X, M.Y, M.Z, 2.2, rgb=(0.97, 0.97, 0.97)) for h in np.arange(0, 42.7, 2.2)]
    for_ball = lambda S: [setattr(s, "thin", True) for s in S] and S
    v = dict(az=-157, el=16, labels=False, line=1.6)
    one = K.render(bare([plain(half[0], i * 95, i * 40) for i in range(4)]), 1000, max_h=620, **v)
    two = K.render(bare([plain(half[0]), plain(half[1], 70)]), 1000, max_h=620, **v)
    near = [p for p in P if p.kind == "Taxi half"][:2]
    skins = K.taxi_paint(near)
    for s in skins:
        s.o = s.o - np.array(near[0].o)
    three = K.render(bare([plain(near[0], 0, 0, YEL), plain(near[1], 12, 0, YEL)]) + skins + for_ball(ball(-70, 235)), 1000, max_h=620, **v)
    S = K.dressed(3, P)
    keep = [s for i, s in enumerate(S) if (P[i].box != "Box 1" if i < len(P) else getattr(s, "name", "") not in ("Road marking", "Funnel board"))]
    four = K.render(keep + for_ball(ball(2405, 60, M.DECK)), 1900, az=-146, el=40, labels=False, max_h=1000, line=1.6)
    W, rows = 2100, 0
    im = Image.new("RGB", (W, 1960), "white")
    d = ImageDraw.Draw(im)
    d.text((60, 40), "Hole 3: the two New York taxis", font=f(64), fill=(20, 25, 40))
    d.text((60, 118), "Flat plywood cut-outs, 30 cm long and 10 cm tall. They stand across the road as obstacles.", font=f(34, False), fill=(70, 75, 90))
    for i, (pic, a, b) in enumerate(((one, "1. The woodworker cuts 4", "All the same shape, straight cuts"), (two, "2. Glues them in pairs", "2 boards make 1 taxi, 2.4 cm thick"), (three, "3. We paint them", "White: a golf ball, for size"))):
        x = 60 + i * 670
        pic = pic.copy()
        pic.thumbnail((620, 400), Image.LANCZOS)
        im.paste(pic, (x + (620 - pic.width) // 2, 205 + (360 - pic.height) // 2))
        d.text((x, 590), a, font=f(38), fill=(20, 25, 40))
        d.text((x, 638), b, font=f(29, False), fill=(70, 75, 90))
    four.thumbnail((1980, 1050), Image.LANCZOS)
    im.paste(four, ((W - four.width) // 2, 740))
    y = 740 + four.height + 10
    d.text((60, y), "4. They go on the road after the loop", font=f(38), fill=(20, 25, 40))
    d.text((60, y + 50), "The ball comes out of the loop and stops against taxi 1. Putt round its open end, then past taxi 2, to the cup behind them.", font=f(29, False), fill=(70, 75, 90))
    im = im.crop((0, 0, W, y + 110))
    im.save(os.path.join(M.ROOT, "holes", "03-loop", "taxis.png"), optimize=True)


# ------------------------------------------------------------------ hole 6: the crossing half pipes (their sizes: make_skeleton_pack.py)
PCOL = {k: paint.rgb(v) for k, v in K.PIPE_COL.items()}


HALF_W, HALF_L, HALF_T = 100, 980, 3.0          # the team's half pipes, measured 27 Dec: 10 across, 98 long. The wall is an estimate.
#                                                 The printed stands stay cut for 110 pipe (K.PIPE_OD): a 100 pipe sits in them at the same height, 5 loose each side
ROUGH = {"left": 210, "middle": 420}            # the second pieces, sawn over-long, then trimmed in the box


def cut_marks(n, od=HALF_W):
    """Where to saw the half pipe from mouth n, mm. A list of pieces, each {line: (start, end)} along the pipe from the point where its floor
    meets the front board (or the bend), for the left edge, the right edge (as the ball rolls, open side up) and the bottom."""
    r, out = od / 2 - HALF_T, []
    p = [np.array(K.pipe_at(n, s)) - (0, 0, K.PIPE_ID / 2) for s in [1.2] + ([K.BENDS[n]] if n in K.BENDS else []) + [69.6]]
    for i, (a, b) in enumerate(zip(p, p[1:])):
        L = np.linalg.norm(b - a)
        d = (b - a) / L
        side = np.cross((0, 0, 1.0), d)
        side /= np.linalg.norm(side)
        up = np.cross(d, side)
        at = lambda off, x: (x - (a + off)[0]) / d[0]
        lines = {"left": side * od / 2 + up * r, "right": -side * od / 2 + up * r, "bottom": np.zeros(3)}
        out.append({k: (at(o, a[0]) if i == 0 else 0.0, at(o, b[0]) if i == len(p) - 2 else L) for k, o in lines.items()})
    return out


def pipe_gap(od=K.PIPE_OD, wall=3.2):
    """The smallest gap, mm, straight up and down, wherever two half pipes cross. Fails if a pipe touches a board of the box."""
    r, rim = od / 2, od / 2 - wall
    s = np.linspace(1.2, 69.6, 1400)
    at = {n: np.array([K.pipe_at(n, v) for v in s]) - (0, 0, K.PIPE_ID / 2) for n in K.PIPES}
    gaps = []
    for hi in ("left", "middle"):
        lean = math.hypot(1, (K._EXIT[hi] - K._MOUTH[hi]) / 70)
        lean2 = math.hypot(1, (K._EXIT["right"] - K._MOUTH["right"]) / 70)
        over = np.abs(at[hi][:, 1] - at["right"][:, 1]) < r * (lean + lean2) / 2
        gaps.append((at[hi][over, 2] - wall - at["right"][over, 2] - rim * (at[hi][over, 2] > at["right"][over, 2]))[s[over] < 60].min())
    v = next(q for q in M.HOLES[6]() if q.kind == "Stop board")
    mid = at["middle"][(at["middle"][:, 0] > 1268) & (at["middle"][:, 0] < 1294)]
    assert mid[:, 1].min() - r * math.hypot(1, 22 / 70) > v.o[1] + v.L - 1, "the middle pipe touches the stop board"
    assert all((q[-1, 2] + rim) < M.EXIT_Z for q in at.values()), "a pipe doesn't fit under the exit board"
    return min(gaps)


def cuts_sheet():
    """holes/06-pipes/pipe-cuts.png: the saw marks on three 98 half pipes, and the room at the crossing, to scale."""
    from PIL import Image, ImageDraw, ImageFont
    f = lambda z, b=True: ImageFont.truetype(K.FD + ("Bold.ttf" if b else "Regular.ttf"), z)
    W, k, x0 = 2100, 1.86, 140
    im = Image.new("RGB", (W, 2400), "white")
    d = ImageDraw.Draw(im)
    ink, soft, red = (20, 25, 40), (80, 85, 100), (205, 20, 30)
    tint = lambda n, t=0.45: tuple(int(255 * (1 - t + t * v)) for v in PCOL[n])
    X = lambda v: x0 + v * k
    d.text((60, 36), "Hole 6: cut the three half pipes", font=f(62), fill=ink)
    d.text((60, 112), "Each half is 10 across and 98 long. Seen from above, open side up. The ball rolls left to right, so its LEFT edge is the top one. Sizes in cm.", font=f(29, False), fill=soft)
    row = lambda i: 270 + i * 362
    one = lambda v: f"{v / 10:.1f}".removesuffix(".0")

    def tick(v, y, up, s, col=red):
        d.line((X(v), y, X(v), y + (-20 if up else 20)), fill=col, width=4)
        d.text((X(v), y + (-24 if up else 24)), s, font=f(32), fill=col, anchor="mb" if up else "mt")

    def saw(a, b, y):
        d.line((X(a), y, X(b), y + HALF_W * k), fill=red, width=7)
    for i, (n, title) in enumerate((("right", "1. RIGHT mouth (the low pipe): one piece"), ("left", "2. LEFT mouth: two pieces"), ("middle", "3. MIDDLE mouth: two pieces"))):
        m, y = cut_marks(n), row(i)
        y1 = y + HALF_W * k
        shift = -min(m[0]["left"][0], m[0]["right"][0])                     # the longer edge starts at the pipe's own end
        L0, R0 = m[0]["left"][0] + shift, m[0]["right"][0] + shift
        d.text((60, y - 106), title, font=f(37), fill=ink)
        d.rectangle((X(0), y, X(HALF_L), y1), fill=(232, 232, 235), outline=(120, 125, 135), width=3)
        L1, R1 = m[0]["left"][1] + shift, m[0]["right"][1] + shift
        d.polygon([(X(L0), y), (X(L1), y), (X(R1), y1), (X(R0), y1)], fill=tint(n), outline=ink)
        saw(L0, R0, y)
        saw(L1, R1, y)
        mid = (y + y1) / 2
        d.text((X((L0 + L1 + R0 + R1) / 4), mid), "the piece" if n == "right" else "first piece", font=f(34), fill=ink, anchor="mm")
        tick(L0, y, True, one(L0)) if L0 > 1 else None
        tick(R0, y1, False, one(R0)) if R0 > 1 else None
        tick(L1, y, True, one(L1))
        tick(R1, y1, False, one(R1))
        end = max(L1, R1)
        if n != "right":
            q = L1 + ROUGH[n]
            d.rectangle((X(L1), y, X(q), y1), fill=tint(n, 0.25), outline=ink, width=2)
            saw(q, q, y)
            saw(L1, L1, y)
            e = {v: L1 + m[1][v][1] for v in ("left", "right", "bottom")}       # the final trim, dashed: an upright cut, so it bows out at the floor
            us = np.linspace(-1, 1, 61)                                       # u: -1 left edge, 1 right edge
            trim = [(X((e["left"] * (1 - u) + e["right"] * (1 + u)) / 2 + (e["bottom"] - (e["left"] + e["right"]) / 2) * math.sqrt(1 - u * u)), y + (y1 - y) * (1 + u) / 2) for u in us]
            for j in range(0, 60, 6):
                d.line(trim[j:j + 4], fill=ink, width=4)
            d.text((X(L1 + m[1]["left"][1] / 2), mid), "second" if n == "left" else "second piece", font=f(30 if n == "left" else 34), fill=ink, anchor="mm")
            tick(q, y, True, one(q))
            tick(q, y1, False, one(q))
            end = q
        d.text((X((end + HALF_L) / 2), mid), "spare", font=f(30, False), fill=soft, anchor="mm")
    y = row(2) + HALF_W * k + 84
    d.line((60, y - 14, W - 60, y - 14), fill=(200, 203, 210), width=2)
    d.text((60, y), "Red: saw here, measured from the left end. Dashed: second pieces are left long. Mark both edges and the floor in the box, in line with the exit board, then saw outside.", font=f(25, False), fill=soft)

    # the room at the crossing: a cut straight up through the left pipe's middle line, where it passes over the low pipe
    y += 62
    d.text((60, y), "The room at the tightest crossing (left pipe over the low pipe), to scale", font=f(37), fill=ink)
    q, cx, cy = 14.0, 560, y + 470
    lo = np.array([K.pipe_at("right", 0), K.pipe_at("right", 70)]) - (0, 0, K.PIPE_ID / 2)
    dl = (lo[1] - lo[0])[:2] / np.linalg.norm((lo[1] - lo[0])[:2])
    ro, ri = HALF_W / 2, HALF_W / 2 - HALF_T
    s = np.linspace(26, 58, 2000)
    hi = np.array([K.pipe_at("left", v) for v in s]) - (0, 0, K.PIPE_ID / 2)
    rel = hi[:, :2] - lo[0][:2]
    along, off = rel @ dl, rel @ np.array([-dl[1], dl[0]])
    floor = lo[0][2] + (lo[1] - lo[0])[2] * along / np.linalg.norm((lo[1] - lo[0])[:2])
    z0, c0 = floor[np.argmin(abs(off))], np.interp(0, off[::1] if off[0] < off[-1] else off[::-1], np.arange(len(s)) if off[0] < off[-1] else np.arange(len(s))[::-1])
    run = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(hi[:, :2], axis=0), axis=1))])
    run -= np.interp(c0, np.arange(len(s)), run)
    P = lambda a, z: (cx + a * 4.6, cy - (z - z0) * 4.6)
    ins = abs(off) <= ro
    outer = [P(a, fl + ri - math.sqrt(ro * ro - o * o)) for a, o, fl in zip(run[ins], off[ins], floor[ins])]
    ins2 = abs(off) <= ri
    inner = [P(a, fl + ri - math.sqrt(ri * ri - o * o)) for a, o, fl in zip(run[ins2], off[ins2], floor[ins2])]
    d.polygon(outer + inner[::-1], fill=tuple(int(255 * v) for v in PCOL["right"]), outline=ink)
    keep = abs(run) < 105
    top = [P(a, z) for a, z in zip(run[keep], hi[keep, 2])]
    bot = [P(a, z - HALF_T) for a, z in zip(run[keep], hi[keep, 2])]
    d.polygon(top + bot[::-1], fill=tuple(int(255 * v) for v in PCOL["left"]), outline=ink)
    bx, by = P(0, z0 + 21.35)
    R = 21.35 * 4.6
    d.ellipse((bx - R, by - R, bx + R, by + R), fill=(250, 250, 250), outline=ink, width=3)
    d.text((bx, by), "ball 4.3", font=f(32), fill=ink, anchor="mm")
    under = lambda a: np.interp(a, run, hi[:, 2]) - HALF_T
    rims = [(run[ins][j], (floor[ins] + ri)[j]) for j in (0, -1)]
    rim_gap, ball_gap = min(under(a) - z for a, z in rims), under(0) - z0 - 42.7
    for a, z, g in [(a, z, under(a) - z) for a, z in rims] + [(0, z0 + 42.7, ball_gap)]:
        (px, p0), (_, p1) = P(a, z), P(a, under(a))
        d.line((px, p0, px, p1), fill=red, width=5)
        for v in (p0, p1):
            d.line((px - 12, v, px + 12, v), fill=red, width=5)
        d.text((px + 18, (p0 + p1) / 2), one(round(g)), font=f(34), fill=red, anchor="lm")
    d.text(P(-104, hi[keep, 2][0] + 9), "left pipe", font=f(29), fill=ink, anchor="lb")
    d.text((cx, cy + 40), "low pipe, its floor and two edges", font=f(29), fill=ink, anchor="mt")
    tx, ty = 1150, y + 66

    def para(s_, b=False, z=28, gap=14):
        nonlocal ty
        line = ""
        for w in s_.split() + [None]:
            if w is None or d.textlength(line + " " + w, font=f(z, b)) > W - 60 - tx:
                d.text((tx, ty), line, font=f(z, b), fill=ink)
                ty += int(z * 1.32)
                line = w or ""
            else:
                line = (line + " " + w).strip()
        ty += gap
    para("Saw", True, 34, 6)
    para("Write on each piece: its mouth, FRONT, and an arrow the way the ball rolls. For a slant, mark both edges open side up, turn the pipe over onto its edges, sight along a ruler from mark to mark, and saw straight down. File every end the ball meets.")
    para("Always add: a raised edge at the drop", True, 34, 6)
    para("Glue a spare bit, 6 long, to the outside of the low pipe's RIGHT edge, from its very front corner, standing 3 above it. The ball lands close to that edge, and if it goes over, it gets stuck in the box.")
    para("Check before any glue", True, 34, 6)
    para("1. Stands, from the box floor to the bottom of the seat: 7.0 at the front, 6.6 at the left pipe's bend, 6.7 at the middle pipe's.")
    para("2. A pencil slides between the pipes at both crossings, and a ball rolls down the low pipe without touching the others.")
    para("3. Still tight? Saw up to 1 off the low pipe's RIGHT edge only, from 24 to 35 and from 49 to 60 behind its front. Nowhere else: only there does a pipe above keep the ball in.")
    im = im.crop((0, 0, W, int(max(ty, cy + 90)) + 20))
    im.save(os.path.join(M.ROOT, "holes", "06-pipes", "pipe-cuts.png"), optimize=True)
    return im, rim_gap, ball_gap


def pipes_open():
    keep = ("Tunnel front", "Tunnel side", "Exit board", "Stop board", "Box floor")
    S = [K.of_piece(q) for q in M.HOLES[6]() if q.box == "Tunnel box" and q.kind in keep and not (q.kind == "Tunnel side" and q.o[1] < 0)]
    for t in S:
        t.letter = None
    return K.render(S + K.pipe_solids() + K.pipe_extras()[:5], 1800, az=-122, el=50, labels=False, max_h=1150)


def pipes_from_green():
    H = M.HOLES[6]()
    P = [q for q in H if q.box in ("Tunnel box", "Green 1") and q.kind not in ("Box floor", "Floor support", "Stop board") and not (q.box == "Green 1" and q.kind == "Side board")]
    S = [K.of_piece(q, rgb=(lambda c: c and paint.rgb(c))(paint.on_wood(6, q))) for q in P]
    for t in S:
        t.letter = None
    S.append(K.cover(next(q for q in P if q.box == "Green 1" and q.kind == "Deck"), K.GRASS, 10))
    S += K.curtain()
    return K.render(S, 1500, az=42, el=34, labels=False, max_h=950)


# ================================================================== pages ======================================
def page_bridge(D):
    D.head("7", "The bridge: San Francisco, in plywood", "Platform, bridge, platform. Nothing beside the bridge, no ribs, and nothing 3D printed.")
    D.image(K_PIC["bridge"], MX, LH - 78, LW - 2 * MX, 372)
    y = 128
    w = (LW - 2 * MX - 40) / 3
    for i, (t_, s) in enumerate((("How it plays", "Putt from the first platform, across a bridge 20 wide and 180 long, to the cup on the second. A ball that falls off runs onto the room's floor: 1 extra stroke, play it again."),
                                 ("What holds it up", "Seven supports, exactly as wide as the bridge, one every 30. The towers are fixed to two of them. At the venue you screw the bridge's ends to the platforms: alone, it tips over easily."),
                                 ("Colours", "Towers, supports, the bridge's edges and the ropes: Talk Of The Town red. The top of the bridge and both decks: light grey. The platforms' sides: blue."))):
        x = MX + i * (w + 20)
        D.text(x, y, t_, 12, True)
        D.wrap(x, y - 16, s, w, 10.5, 13.8)
    D.done()


def page_bridge_sizes(D):
    P = [p for p in M.HOLES[7]() if p.box == "Bridge"]
    D.head("7", "The bridge: sizes", "In cm. Left: from the side, between the two platforms. Right: from the tee.")
    k, x0, y0 = 0.255, MX + 40, 246
    X, Z = (lambda v: x0 + (v - 700) * k), (lambda v: y0 + v * k)
    c = D.c
    for a, b in ((600, 700), (2500, 2600)):                       # the ends of the platforms
        box(D, X(a), Z(0), (b - a) * k, 265 * k, BLUE)
    order = {"Bridge support": 0, "Tower bar": 1, "Bridge": 2, "Tower leg half": 3}
    for p in sorted(P, key=lambda p: order[p.kind]):
        (a, b), _, (e, f) = M.bbox(p)
        box(D, X(a), Z(e), (b - a) * k, (f - e) * k, GREY if p.kind == "Bridge" else RED)
    main, hang = K.bridge_ropes()
    c.setStrokeColorRGB(*RED)
    for lines, lw in ((main[:1], 2.2), (hang[:15], 0.8)):
        c.setLineWidth(lw)
        for ln in lines:
            for a, b in zip(ln, ln[1:]):
                c.line(X(a[0]), Z(a[2]), X(b[0]), Z(b[2]))
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(X(600) - 10, Z(0), X(2600) + 10, Z(0))
    top, t0, t1 = M.LEG_L, *M.TOWERS
    at = [700, *M.PIERS[1:-1], 2500]
    for a, b in zip(at, at[1:]):
        K.dim(D, X(a), Z(0) - 14, X(b), Z(0) - 14, cm(b - a), -1, 9)
    K.dim(D, X(700), Z(0) - 36, X(2500), Z(0) - 36, "180", -1, 9)
    K.dim(D, X(1450), Z(0), X(1450), Z(M.LEG), cm(M.LEG), 1, 9)
    K.dim(D, X(1600) + 14, Z(M.DECK), X(1600) + 14, Z(M.DECK + 100), "10", 1, 9)
    K.dim(D, X(t0) - M.LEG_W / 2 * k, Z(top) + 14, X(t0) + M.LEG_W / 2 * k, Z(top) + 14, cm(M.LEG_W), 1, 9)
    D.text(X(650), Z(285), "platform", 9, align="c")
    D.text(X(2550), Z(285), "platform", 9, align="c")
    # ---------------- from the tee
    fx = LW - MX - 210 * k - 70
    Y = lambda v: fx - v * k
    for p in P:
        if p.kind in ("Bridge support", "Bridge") or M.bbox(p)[0][0] < 1300:
            _, (a, b), (e, f) = M.bbox(p)
            box(D, Y(b), Z(e), (b - a) * k, (f - e) * k, GREY if p.kind == "Bridge" else RED)
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(Y(210), Z(0), Y(-210), Z(0))
    K.dim(D, Y(124), Z(0) - 14, Y(-124), Z(0) - 14, "24.8", -1, 9)
    K.dim(D, Y(100), Z(M.DECK) + 8, Y(-100), Z(M.DECK) + 8, "20", 1, 9)
    K.dim(D, Y(-124) + 52, Z(0), Y(-124) + 52, Z(top), cm(top), 1, 10)
    K.dim(D, Y(-124) + 22, Z(M.DECK), Y(-124) + 22, Z(top), cm(M.TOWER_H), 1, 9)
    for z in M.BARS:
        K.dim(D, Y(124) - 8, Z(z), Y(124) - 8, Z(z + 40), "", -1)
        D.text(Y(124) - 14, Z(z + 20) - 3, cm(z - M.DECK), 9, True, align="r")
    D.wrap(Y(124) - 86, Z(top) + 30, "Bottom of each bar, measured from the bridge", 92, 8.5, 10.5, grey=0.3)
    y = 172
    w = (LW - 2 * MX - 30) / 2
    D.text(MX, y, "The bridge's plywood pieces", 12, True)
    use = {"Bridge": "the part the ball rolls on", "Tower leg half": "glued in pairs: 4 legs", "Tower bar": "3 a tower", "Bridge support": "under the bridge, one every 30"}
    D.table(MX, y - 14, [130, 90, 150], [(f"{q} × {kind.lower()}", f"{cm(a)} × {cm(b)}", use[kind]) for L_, kind, q, a, b, p in M.table(M.collect()[7]) if kind in use], 10)
    D.text(MX + w + 30, y, "Good to know", 12, True)
    D.bullets(MX + w + 30, y - 18, ("Worked out on paper: pushing down 20 kg between two supports bends the bridge less than 1 mm. It isn't built or tested, so nobody stands on it.",
                                    "The bridge is light and only 25 wide, so alone a small knock tips it over. Screwed to both platforms, it should stand steady.",
                                    "Nothing catches a ball that falls. If too many do, screw boards 30 × 10 along the platforms' open edges, beside the bridge.",
                                    "It travels as one piece, lying on its side."), w - 10, 10, 13)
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
        ("30 hangers", f"3 to 4 mm thick. {total:.1f} m, plus the knots: about 15 m, so buy 20 m or a 30 m bundle", "Paracord (nylon or polyester), red. It knots easily and hardly stretches. Avoid elastic."),
        ("4 big screw eyes", "12 mm or more inside", "One on top of each leg. Drill a small hole first, 0.6 from one face, not in the glue line."),
        ("Can't find red?", "", "Buy white cotton rope and brush on the red paint you're already buying."),
        ("LED string, if you like", "two, about 3 m each, battery", "Wind one along each main rope.")], 10)
    y -= 26
    D.text(MX, y, "How to put them on", 13, True)
    y -= 18
    for i, s in enumerate(("Paint the bridge first, and let it dry.",
                           "Put a screw eye on top of each leg. Drill four 10 mm holes down through the bridge, one near each corner: 5 from the end, 1.5 from the edge.",
                           "Thread each main rope: up through one end hole, over both towers, down through the other. Knot one end under the bridge.",
                           "Pull until the lowest point hangs 10 above the bridge, then knot the other end. Don't pull it tight: that would bend the towers in.",
                           "Mark the bridge's edges every 10: 11 marks between the towers and 2 outside each.",
                           "Hangers, from the middle outwards: tie to the main rope, bring the cord round the bridge's edge and staple it underneath, with 10 mm staples. Just straight, not tight."), 1):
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
    box(D, ox - 110 * k, oy, 110 * k, 60 * k, [0.45 * v + 0.55 for v in RED])
    red = [v * 0.8 for v in RED]
    c.setStrokeColorRGB(*red)
    c.setLineWidth(2.6)
    pa = c.beginPath()
    pa.moveTo(ox - 26 * k, oy + 60 * k - 2.4)
    pa.lineTo(ox + 2, oy + 60 * k - 2.4)
    pa.lineTo(ox + 2, oy + 72 * k)
    pa.lineTo(ox + 12 * k, oy + 150)
    c.drawPath(pa, stroke=1, fill=0)
    c.setFillColorRGB(*red)
    c.circle(ox + 12 * k, oy + 152, 7, stroke=0, fill=1)
    c.setStrokeGray(0.1)
    c.setLineWidth(1.6)
    for d in (-20, -12):
        c.line(ox + d * k, oy + 60 * k - 5, ox + d * k, oy + 60 * k + 7)
    D.text(ox - 60 * k, oy + 63.5 * k, "bridge", 9.5, align="c")
    D.text(ox - 70 * k, oy + 24 * k, "support, further back", 9, align="c")
    note(D, ox - 16 * k, oy + 60 * k - 4, ox + 24, oy + 40, "staple underneath")
    note(D, ox + 7, oy + 118, ox + 34, oy + 112, "hanger")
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
                           "We paint both yellow (Deep Marigolds), faces and edges, then dark grey windows, wheels and a row of checks.",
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


def page_pipes(D):
    D.head("6", "The crossing pipes: how it plays", "The full version you approved on 17 Dec. Every pipe crosses another, and no mouth leads straight ahead. From above, lid off, in cm.")
    c, k, x0, y1 = D.c, 1.66, MX + 6, LH - 106
    X, Y = (lambda u: x0 + u * k), (lambda v: y1 - v * k)

    def poly(pts, rgb, stroke=True, alpha=1.0):
        pa = c.beginPath()
        for i, (u, v) in enumerate(pts):
            (pa.moveTo if i == 0 else pa.lineTo)(X(u), Y(v))
        pa.close()
        c.setFillColorRGB(*rgb, alpha=alpha)
        c.setStrokeGray(0.15)
        c.setLineWidth(1)
        c.drawPath(pa, stroke=int(stroke), fill=1)
        c.setFillAlpha(1)
    grass, brown = (0.55, 0.76, 0.45), paint.rgb("brown")
    poly([(0, 250), (0, 130), (60, 130), (60, 250)], (0.68, 0.84, 0.58))
    poly([(0, 30), (30, 0), (250, 0), (250, 60), (60, 60), (0, 60)], grass)
    poly([(0, 130), (0, 60), (60, 60), (60, 130)], (0.94, 0.90, 0.82))
    for t in K.funnel_wedges():
        poly([((300 - q[1]) / 10, 250 - q[0] / 10) if False else ((300 - q[1]) / 10, 130 + (1200 - q[0]) / 10) for q in t], brown)
    for n in ("right", "left", "middle"):
        a, b = K._MOUTH[n], K._EXIT[n]
        w = 5.5 * math.hypot(1, (b - a) / 70)
        poly([(a - w, 130), (a + w, 130), (b + w, 60), (b - w, 60)], PCOL[n], alpha=0.88)
    for q in M.HOLES[6]():
        if q.kind in ("Wall", "Kicker", "Bank", "Bank back"):
            poly([((300 - v[1]) / 10, (2500 - v[0]) / 10) for v in (q.at(0, 0), q.at(q.L, 0), q.at(q.L, 0, 12), q.at(0, 0, 12))], (0.25, 0.17, 0.13))
    poly([(58, 22), (80, 0), (58, 0)], brown)
    c.setFillGray(0.05)
    c.circle(X(190), Y(30), 5.4 * k, stroke=0, fill=1)
    c.setFillGray(1)
    c.setStrokeGray(0.1)
    c.circle(X(30), Y(222), 3.4 * k, stroke=1, fill=1)
    for col, pts in (("right", [(8, 60), (3, 50), (6, 40)]), ("left", [(32, 60), (38, 41), (25, 46)]), ("middle", [(52, 60), (65.5, 15.5), (108, 3), (146, 13)])):
        c.setStrokeColorRGB(*[v * 0.75 for v in PCOL[col]])
        c.setLineWidth(1.8)
        c.setDash(4, 3)
        for a, b in zip(pts, pts[1:]):
            c.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]))
        c.setDash()
        c.setFillColorRGB(*[v * 0.75 for v in PCOL[col]])
        c.circle(X(pts[-1][0]), Y(pts[-1][1]), 3.4, stroke=0, fill=1)
    D.text(X(190), Y(43), "cup", 10, True, align="c")
    D.text(X(30), Y(238), "tee", 10, True, align="c")
    for u, s_ in ((12, "left"), (30, "middle"), (48, "right")):
        D.text(X(u), Y(152), s_, 8.5, True, align="c")
    note(D, X(20), Y(34), X(6), Y(-6), "wall")
    note(D, X(40), Y(42), X(84), Y(47), "kicker")
    note(D, X(68), Y(8), X(92), Y(-6), "bank")
    note(D, X(60), Y(95), X(70), Y(95), "pipe box, hidden under the lid")
    x, w = MX + 250, LW - 2 * MX - 250
    y = LH - 106 - 112 * k
    D.text(x, y, "Where each mouth sends you", 13, True)
    y = D.table(x, y - 13, [104, w - 104], [
        ("Middle (red)", "Comes out on the right, off the bank and down the long leg toward the cup. The best one."),
        ("Left (blue)", "Comes out in the middle. The kicker turns it back against the wall. About 1 extra stroke."),
        ("Right (yellow)", "Drops down a level, runs back under the other two and comes out on the far left, behind the wall. No line to the cup: about 2 extra strokes."),
        ("Miss all three", "It bounces back. Play it from there.")], 10.5)
    y = D.bullets(x, y - 20, ("Nobody sees inside. The lid's stripes run straight on, which is a bluff, and a black felt curtain hides the exits.",
                              "The extra strokes are Claude's estimate. Test where the balls stop, then move the kicker and the bank before you screw them down."), w, 10.5, 13.8)
    D.done()


def page_pipes_box(D, gap):
    D.head("6", "The crossing pipes: inside the box", "In cm. The carpenter makes the box and the boards. Your printer makes the stands and the wedges. You saw the pipes.")
    D.image(K_PIC["pipes"], MX, LH - 76, 372, 262)
    c, k, x0, y0 = D.c, 0.42, MX + 404, LH - 298
    X, Z = (lambda v: x0 + (v - 1130) * k), (lambda v: y0 + v * k)
    D.text(x0, LH - 88, "From the side: the pipes' floors", 12, True)
    wood = (0.94, 0.90, 0.82)
    box(D, X(1130), Z(293), 70 * k, 12 * k, wood)
    box(D, X(1900), Z(153), 75 * k, 12 * k, wood)
    for a, b, e, f in ((1200, 1212, 0, 306), (1200, 1212, 414, 435), (1224, 1236, 0, 215), (1200, 1900, 435, 447), (1884, 1896, 0, 153), (1884, 1896, M.EXIT_Z, 435), (1280, 1292, 310, 430)):
        box(D, X(a), Z(e), (b - a) * k, (f - e) * k, wood)
    c.setLineWidth(3)
    c.setStrokeGray(0.55)
    c.line(X(1214), Z(M.FLOOR_TOP(1214)) - 2.4, X(1897), Z(M.FLOOR_TOP(1897)) - 2.4)
    for n, (pn, s) in K.STANDS.items():
        x, _, z = K.pipe_at(pn, s)
        box(D, X(x - 17), Z(M.FLOOR_TOP(x)), 34 * k, (z - 55 - M.FLOOR_TOP(x)) * k, (0.7, 0.72, 0.75))
    for n, q in K.PIPES.items():
        c.setStrokeColorRGB(*PCOL[n])
        c.setLineWidth(4)
        c.setLineJoin(1)
        pa = c.beginPath()
        for i, v in enumerate(q):
            (pa.moveTo if i == 0 else pa.lineTo)(X(v[0]), Z(v[2] - K.PIPE_ID / 2))
        c.drawPath(pa, stroke=1, fill=0)
    c.setStrokeGray(0.3)
    c.setLineWidth(1)
    c.line(X(1115), Z(0), X(1985), Z(0))
    c.setFillGray(0.2)
    c.rect(X(1270), Z(310), 10 * k, 120 * k, stroke=0, fill=1)
    note(D, X(1286), Z(400), X(1330), Z(402), "stop board V, foam on its front")
    D.text(X(1192), Z(258), "drops 7.5", 9.5, align="r")
    note(D, X(1600), Z(M.FLOOR_TOP(1600)) - 2.4, X(1500), Z(110), "box floor T")
    note(D, X(1230), Z(90), X(1262), Z(60), "floor support U")
    note(D, X(1890), Z(60), X(1800), Z(24), "cross piece Q", "r")
    y = LH - 348
    D.text(MX, y, "Cut the pipe", 12.5, True)
    y1 = D.table(MX, y - 12, [70, 300], [
        ("You have", "Half pipes 10 across and 98 long (27 Dec). You need three, one for each mouth. The saw marks are drawn on page 8."),
        ("Right", "One piece, 79 along each edge, both ends slanted the same way."),
        ("Left", "A 57 and a 21."),
        ("Middle", "A 36.5 and a 42.")], 10)
    y1 = D.wrap(MX, y1 - 16, "Slant the front ends so they sit flat against the front board: 3 shorter on one edge for the left and the middle, 5.7 for the right. The short edge is on the side the pipe leans toward. The stands are made for 11 pipe: yours sits at the same height, a little loose, so centre it and glue it.", 372, 10, 13)
    x = MX + 404
    D.text(x, y, "Where the printed stands go on the box floor", 12.5, True)
    rows = []
    for i, n in enumerate(("left front", "middle front", "left bend", "middle bend")):
        px, py, _ = K.pipe_at(*K.STANDS[n])
        rows.append((f"{i + 1} dot{'s' if i else ''}", n[0].upper() + n[1:], f"{(px - 1214) / 10:.1f}", f"{(300 - py) / 10:.1f}"))
    y2 = D.table(x, y - 14, [56, 92, 104, 100], rows, 10, ("", "Holds", "From its upper edge", "From its left edge"))
    y2 = D.wrap(x, y2 - 16, f"Measured to the middle of each stand. Two screws each, 1 above and 1 below the mark, heads sunk. Turn each stand so the pipe lies in its seat. On paper the pipes clear each other by about 1.5 where they cross, so put the stands exactly on their marks.", LW - MX - x, 10, 13)
    assert min(y1, y2) > 26, (y1, y2)
    D.done()


def page_pipe_cuts(D, im):
    D.image(im, MX, LH - 24, LW - 2 * MX, LH - 64)
    D.done()


def page_pipes_fit(D):
    D.head("6", "The crossing pipes: fit and test", "In cm. Allow most of a day. Do the box first, then the corner.")
    w = 372
    D.text(MX, LH - 92, "The box", 13, True)
    y = LH - 110
    steps_ = ("Lift off the lid and the box floor T.",
              "Stand the four wedges on the tee's grass, flat against the front board, and screw them on from inside the box, 4 × 30 screws: 33.5 up from the floor, at 1.5, 4.5, 18.5, 23.5, 36.5, 41.5, 55.5 and 58.5 from the left side.",
              "Screw the four stands onto T from underneath (page 6), two 4 × 30 screws in each, heads sunk. Drill first.",
              "Put T back, low end first: its top edge on U, its low edge on Q with about 0.8 of packing, so it meets the grass.",
              "Lay the right pipe on T. Its middle runs from 47.5 across at the top to 8 across at the bottom, measured from the left. Its far end comes in line with the exit board. Glue the raised edge on its right side at the drop (page 8). Don't glue it to T yet.",
              "Middle and left pipes: the first piece from the mouth to its bend, then the second piece. The two ends touch in the seat of the bend stand. Each pipe's floor must be level with the bottom of its mouth. Mark the far ends, edges and floor, in line with the exit board, take them out and saw. Do page 8's checks, then hot glue all three: the low one to T every 20, the others to their stands.",
              "Glue 1 cm of foam on the stop board V. It goes across the right mouth, its foam 5.8 behind the front board, its bottom edge 31 up from the floor, its left end 39 from the left side. Screw it through the box's right side, with a small angle bracket. It must not touch the middle pipe.",
              "Block the narrow gap at the far right of the exits with an offcut, so no ball wedges there. Leave the other gaps open.")
    for i, s in enumerate(steps_, 1):
        D.text(MX, y, str(i), 11, True)
        y = D.wrap(MX + 16, y, s, w - 16, 9.6, 12.0) - 2.6
    D.text(MX, y - 8, "Test, lid off: 20 balls into each mouth, soft and hard", 12.5, True)
    y = D.table(MX, y - 20, [128, w - 128], [
        ("A ball hops out", "Tape card along the pipe's sides there. Beside the low pipe a ball can get stuck, on either side: lift the lid for it."),
        ("The dropped ball bounces out", "Make the raised edge longer or taller, but clear of V and its foam. Add one on the left if needed."),
        ("A ball stops", "Level the box. Sand any edge that faces the ball."),
        ("The crossing won't work", "Take out V and the stands, and lay three pipes straight. No surprise, but it plays.")], 9.8)
    assert y > 26, y
    x = MX + 404
    D.text(x, LH - 92, "The corner", 13, True)
    D.image(K_PIC["green"], x, LH - 98, LW - MX - x, 196)
    y = LH - 312
    D.text(x, y, "Where they stand, on the grass", 12.5, True)
    y = D.table(x, y - 14, [96, 124, 138], [
        ("Wall W", "20, touching the box", "straight out, 36 long"),
        ("Kicker X", "34 and 46", "36 and 48"),
        ("Bank Y", "58 and 80", "22 and 0 (touching the rail)"),
        ("Bank back Z", "58", "from 22 to the rail")], 10, ("", "From the left rail", "From the far rail"))
    y -= 20
    for i, s in enumerate(("Stand them on the grass with something heavy on top. Trim the bank's ends to fit.",
                           "Putt 20 balls out of each exit. Nudge the kicker and the bank until each one behaves as on page 5.",
                           "Mark their places, drill down through the green, and screw up into them from below.",
                           "Staple the felt curtain behind the exit board. Rest the lid on and tape it, so you can still fetch a stuck ball."), 1):
        D.text(x, y, str(i), 11, True)
        y = D.wrap(x + 16, y, s, LW - MX - x - 16, 10, 12.9) - 3.5
    assert y > 26, y
    D.done()


K_PIC = {}


def main():
    gap = pipe_gap()
    assert gap > 5, gap
    taxi_sheet()
    K_PIC.update(bridge=bridge_picture(), taxi=taxi_picture(), pipes=pipes_open(), green=pipes_from_green())
    cuts, rim, ball = cuts_sheet()
    assert rim > 10 and ball > 15, (rim, ball)
    out = os.path.join(M.OUT, "MiniGolf-Bridge-and-Taxi-Plans.pdf")
    D = Land(out, "Mini golf: plans for the bridge, the taxis and the pipes", f"Mini golf  ·  bridge, taxi and pipe plans  ·  {K.ISSUE}  ·  sizes in cm")
    page_bridge(D)
    page_bridge_sizes(D)
    page_ropes(D)
    page_taxis(D)
    page_pipes(D)
    page_pipes_box(D, pipe_gap(HALF_W, HALF_T))
    page_pipes_fit(D)
    page_pipe_cuts(D, cuts)
    D.save()
    print(out, D.n, "pages; crossing pipes clear by", round(gap, 1), "mm")


if __name__ == "__main__":
    main()
