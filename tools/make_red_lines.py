#!/usr/bin/env python3
"""The walls a team member marked in red on the deck's pictures (30 Dec): holes 1, 3, 5, 7 and 8, one page each, with their lengths.

Usage:  python3 tools/make_red_lines.py
Writes: docs/MiniGolf-Red-Lines.pdf

Sizes in mm, as in the carpenter's copy of 23 Dec that the woodworker uses (the same walls as issue 3 in make_skeleton_model.py).
Every length is the inside face of the wall, so an end board shows 24 less than its cut size. Planned sizes, not taped.
Hole 8 has its new middle box (28 Dec). It fails if a length no longer matches the boards in make_skeleton_model.py.
"""
import math, os, sys

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M                                              # noqa: E402

OUT = os.path.join(M.ROOT, "docs", "MiniGolf-Red-Lines.pdf")
FONTS = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
pdfmetrics.registerFont(TTFont("R", FONTS % "Regular"))
pdfmetrics.registerFont(TTFont("B", FONTS % "Bold"))
W, H = A4
RED, INK, SOFT, FLOOR, WOOD, NEW, LINE = map(HexColor, ("#e0301e", "#1b1e24", "#5c6470", "#eef0f3", "#c9ced6", "#fff0c2", "#d5dae2"))
S = 0.168                                                                    # points per mm: one scale on every page (1:17)

BOARD = {(p.hole, p.kind): (p.L, p.W) for h in (1, 3, 5, 7, 8) for p in M.HOLES[h]()}
RAMP1 = math.hypot(750, M.RAIL - 112)                                        # hole 1's ramp side, along its slope
SLANT = math.hypot(300, 300)                                                 # the island's cut corners
UP5 = 1250 + 125                                                             # hole 5: up the ramp, then along the ball tray to the back board
COS5 = math.cos(math.radians(12))

# side = which way the number goes: L, R, T or B. Lines: (x0, y0, x1, y1, side, number, small print)
# x runs from the tee, y to the player's left.
PAGES = {
    1: dict(name="Statue of Liberty", size="3450 long × 1200 wide", top=3450,
            floor=[[(12, -300), (2250, -300), (2250, 300), (12, 300)],
                   [(2250, -300), (2550, -600), (3150, -600), (3450, -300), (3450, 300), (3150, 600), (2550, 600), (2250, 300)]],
            joins=[(1500, 300), (2250, 300)], cup=(3200, 0), tee=300, words=[(800, "lane"), (1875, "ramp"), (2750, "island")],
            red=[(12, -300, 12, 300, "B", 600, "624 outside")] +
                [(12, 300 * s, 1500, 300 * s, d, 1488, "") for s, d in ((1, "L"), (-1, "R"))] +
                [(1500, 300 * s, 2250, 300 * s, d, RAMP1, "up the slope") for s, d in ((1, "L"), (-1, "R"))] +
                [(2250, 300 * s, 2550, 600 * s, d, SLANT, "") for s, d in ((1, "L"), (-1, "R"))] +
                [(2550, 600 * s, 3150, 600 * s, d, 600, "") for s, d in ((1, "L"), (-1, "R"))] +
                [(3150, 600 * s, 3450, 300 * s, d, SLANT, "") for s, d in ((1, "L"), (-1, "R"))] +
                [(3450, -300, 3450, 300, "T", 600, "")],
            table=[("Tee end", 600, 1), ("Lane side", 1488, 2), ("Ramp side, up the slope", RAMP1, 2), ("Island, straight edge", 600, 3), ("Island, slanted edge", SLANT, 4)],
            high=[("Lane and ramp wall", "100 high"), ("Island edge", "no wall, 12 thick")]),
    3: dict(name="Loop", size="3324 long × 624 wide", top=3300,
            floor=[[(0, -300), (3300, -300), (3300, 300), (0, 300)]], joins=[(1720, 300)], cup=(3120, -170), tee=300, words=[(900, "box 1"), (2500, "box 2")],
            grey=[[(1490, -135), (1950, -135), (1950, 135), (1490, 135)]], greyword=(1835, "loop"),
            red=[(0, -300, 0, 300, "B", 600, "624 outside"), (3300, -300, 3300, 300, "T", 600, "624 outside")] +
                [(a, 300 * s, b, 300 * s, d, b - a, "") for a, b in ((0, 1720), (1720, 3300)) for s, d in ((1, "L"), (-1, "R"))],
            table=[("Tee end and far end", 600, 2), ("Side, box 1", 1720, 2), ("Side, box 2", 1580, 2)], note=("One whole side", "1720 + 1580 = 3300"),
            high=[("Wall", "100 high")]),
    5: dict(name="Boardwalk Roll", size="“Arcade Board” · 2540 long × 824 wide", top=2540,
            floor=[[(12, -400), (2528, -400), (2528, 400), (12, 400)]], joins=[(1180, 400)], tee=300, words=[(700, "lane")],
            wood=[[(2528, -400), (2540, -400), (2540, 400), (2528, 400)]], over=(2540, "back board"),
            thin=[(1180 + 1250 * COS5, 400)],
            cups=[(1180 + u * COS5, 400 - v) for u, v in ((1160, 380), (1010, 550), (890, 240), (720, 620), (650, 105), (460, 350))],
            red=[(12, -400, 12, 400, "B", 800, "824 outside")] +
                [(12, 400 * s, 1180, 400 * s, d, 1168, "") for s, d in ((1, "L"), (-1, "R"))] +
                [(1180, 400 * s, 2528, 400 * s, d, UP5, "up the slope") for s, d in ((1, "L"), (-1, "R"))],
            table=[("Tee end", 800, 1), ("Lane side", 1168, 2), ("Ramp side, up the slope", UP5, 2)],
            note=("Ramp side", "1250 ramp + 125 ball tray"),
            high=[("Lane wall", "100 high"), ("Ramp wall", "100, down to 74 at the top")]),
    7: dict(name="Bridge", size="3624 long × 824 wide", top=3600,
            floor=[[(0, -400), (700, -400), (700, 400), (0, 400)], [(700, -100), (2500, -100), (2500, 100), (700, 100)], [(2500, -400), (3600, -400), (3600, 400), (2500, 400)]],
            wood=[[(700, y), (2500, y), (2500, y + 12), (700, y + 12)] for y in (-412, 400)], woodcol=WOOD,
            joins=[], cup=(3050, 0), tee=250, words=[(450, "tee box"), (2700, "goal box"), (1600, "bridge")],
            red=[(0, -400, 0, 400, "B", 800, "824 outside"), (3600, -400, 3600, 400, "T", 800, "824 outside")] +
                [(a, 400 * s, b, 400 * s, d, b - a, "") for a, b in ((0, 700), (2500, 3600)) for s, d in ((1, "L"), (-1, "R"))],
            table=[("Tee end and far end", 800, 2), ("Tee box side", 700, 2), ("Goal box side", 1100, 2)],
            high=[("Wall", "100 high")]),
    8: dict(name="Midnight Pinball", size="3624 long × 824 wide (was 2424)", top=3600,
            floor=[[(0, -400), (3600, -400), (3600, 400), (0, 400)]], new=[[(1200, -400), (2400, -400), (2400, 400), (1200, 400)]],
            joins=[(1200, 400), (2400, 400)], cup=(3400, 0), tee=200, words=[(700, "box 1"), (1800, "NEW BOX"), (2950, "box 2")],
            red=[(0, -400, 0, 400, "B", 800, "824 outside"), (3600, -400, 3600, 400, "T", 800, "824 outside")] +
                [(a, 400 * s, a + 1200, 400 * s, d, 1200, "new" if a == 1200 else "") for a in (0, 1200, 2400) for s, d in ((1, "L"), (-1, "R"))],
            table=[("Tee end and far end", 800, 2), ("Side, boxes 1 and 2", 1200, 4), ("Side, new box", 1200, 2)], note=("One whole side", "3 × 1200 = 3600"),
            high=[("Wall", "100 high")],
            extra=("The new box", "1200 long × 824 wide × 265 high", [("Floor", "1200 × 800", 1), ("Side board", "1200 × 265", 2), ("Cross piece", "800 × 153", 3)])),
}


def check():
    b = lambda h, k: BOARD[(h, k)][0]
    want = [(b(1, "Lane side board"), 1488), (b(1, "Lane end board"), 624), (b(1, "Ramp side"), 750), (b(1, "Island top"), 1200),
            (b(3, "Side board, box 1"), 1720), (b(3, "Side board, box 2"), 1580), (b(3, "End board"), 624),
            (b(5, "Lane side board"), 1168), (b(5, "Lane end board"), 824), (b(5, "Ramp"), 1250), (BOARD[(5, "Ball tray")][1], 125),
            (b(7, "Tee side board"), 700), (b(7, "Goal side board"), 1100), (b(7, "End board"), 824), (b(8, "Side board"), 1200), (b(8, "End board"), 824)]
    assert all(p == q for p, q in want), want
    for h, p in PAGES.items():                                               # the table must add up to the lines that are drawn
        assert abs(sum(r[5] for r in p["red"]) - total(p)) < 0.01, h


def total(p):
    return sum(v * n for _, v, n in p["table"])


def num(v):
    return f"{v:.0f}"


def poly(c, pts, fill, stroke=None):
    q = c.beginPath()
    q.moveTo(*pts[0])
    for a in pts[1:]:
        q.lineTo(*a)
    q.close()
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.setLineWidth(0.8)
    c.drawPath(q, fill=1, stroke=1 if stroke else 0)


def page(c, h, i, n):
    p = PAGES[h]
    c.setFillColor(INK)
    c.setFont("B", 46)
    c.drawString(40, H - 74, str(h))
    c.setFont("B", 24)
    c.drawString(80, H - 58, p["name"])
    c.setFont("R", 13)
    c.setFillColor(SOFT)
    c.drawString(80, H - 76, p["size"])
    c.drawRightString(W - 40, H - 58, "all in mm")
    cx, y0 = 178, 84                                                         # the lane's middle, and its tee end
    P = lambda x, y: (cx - y * S, y0 + x * S)                                # up the page = the way you play; the player's left = left
    for q in p["floor"]:
        poly(c, [P(*a) for a in q], FLOOR, LINE)
    for q in p.get("new", ()):
        poly(c, [P(*a) for a in q], NEW)
    for q in p.get("wood", ()):
        poly(c, [P(*a) for a in q], p.get("woodcol", INK))
    for q in p.get("grey", ()):
        poly(c, [P(*a) for a in q], WOOD)
    c.setStrokeColor(SOFT)
    for k, dash in (("joins", (5, 4)), ("thin", (1.5, 3))):
        c.setLineWidth(1)
        c.setDash(*dash)
        for x, w in p.get(k, ()):
            c.line(*P(x, w), *P(x, -w))
    c.setDash()
    for x, y in p.get("cups", [p["cup"]] if "cup" in p else []):
        c.setFillColor(INK)
        c.circle(*P(x, y), 54 * S, stroke=0, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.setStrokeColor(INK)
    c.circle(*P(p["tee"], 0), 5, stroke=1, fill=1)
    for x, s in p["words"] + ([p["greyword"]] if "greyword" in p else []):
        px, py = P(x, 0)
        narrow = s == "bridge"
        c.saveState()
        c.translate(px, py)
        if narrow:
            c.rotate(90)
        c.setFillColor(INK if s == "NEW BOX" else SOFT)
        c.setFont("B" if s == "NEW BOX" else "R", 11)
        c.drawCentredString(0, -4, s)
        c.restoreState()
    if "over" in p:
        c.setFont("R", 11)
        c.setFillColor(SOFT)
        c.drawCentredString(P(p["over"][0], 0)[0], P(p["over"][0], 0)[1] + 8, p["over"][1])
    c.setStrokeColor(RED)
    c.setLineWidth(5)
    c.setLineCap(1)
    for x0_, y0_, x1, y1, *_ in p["red"]:
        c.line(*P(x0_, y0_), *P(x1, y1))
    c.setStrokeColor(HexColor("#ffffff"))                                    # a white tick where one length stops and the next starts
    c.setLineWidth(1.6)
    c.setLineCap(0)
    ends = [(r[2], r[3]) for r in p["red"]] + [(r[0], r[1]) for r in p["red"]]
    for x, y in {e for e in ends if ends.count(e) > 1}:
        a, b = P(x, y)
        straight = sum(1 for r in p["red"] if r[1] == r[3] == y and x in (r[0], r[2])) == 2
        if straight:
            c.line(a - 4, b, a + 4, b)
    for x0_, y0_, x1, y1, d, v, small in p["red"]:
        a, b = P((x0_ + x1) / 2, (y0_ + y1) / 2)
        dx, dy, al = {"L": (-10, -6, "r"), "R": (10, -6, "l"), "T": (0, 10, "c"), "B": (0, -22, "c")}[d]
        if d in "LR" and x0_ != x1 and y0_ != y1:
            dx, dy = dx * 0.7, (4 if x0_ > 2700 else -14)
        put = {"c": c.drawCentredString, "r": c.drawRightString, "l": c.drawString}[al]
        c.setFont("B", 18)
        c.setFillColor(RED)
        put(a + dx, b + dy, num(v))
        if small:
            c.setFont("R", 9.5)
            c.setFillColor(SOFT)
            put(a + dx, b + dy + (17 if d == "T" else -11), small)
    # the list on the right
    x, xr, y = 352, W - 40, H - 150
    c.setFont("B", 14)
    c.setFillColor(RED)
    c.drawString(x, y, "Red lines")
    y -= 10

    def row(a, m, r, bold=True):
        nonlocal y
        c.setStrokeColor(LINE)
        c.setLineWidth(0.8)
        c.line(x, y, xr, y)
        y -= 19
        c.setFillColor(INK)
        c.setFont("R", 11.5)
        c.drawString(x, y, a)
        c.setFont("B" if bold else "R", 13 if bold else 11.5)
        c.drawRightString(xr - (30 if r else 0), y, m)
        if r:
            c.setFont("R", 11.5)
            c.drawRightString(xr, y, r)
        y -= 9
    for a, v, k in p["table"]:
        row(a, num(v), f"× {k}")
    c.setStrokeColor(INK)
    c.setLineWidth(1.4)
    c.line(x, y, xr, y)
    y -= 26
    c.setFillColor(RED)
    c.setFont("B", 14)
    c.drawString(x, y, "Total")
    c.setFont("B", 20)
    c.drawRightString(xr, y, f"{total(p) / 1000:.2f} m")
    y -= 34
    for a, m in ([p["note"]] if "note" in p else []) + p["high"]:
        row(a, m, "", bold=False)
    if "extra" in p:
        a, size, rows = p["extra"]
        y -= 34
        poly(c, [(x - 10, y + 22), (xr + 10, y + 22), (xr + 10, y - 118), (x - 10, y - 118)], NEW)
        c.setFillColor(INK)
        c.setFont("B", 14)
        c.drawString(x, y, a)
        y -= 17
        c.setFont("R", 11.5)
        c.drawString(x, y, size)
        y -= 10
        for s, m, k in rows:
            row(s, m, f"× {k}")
    c.setFont("R", 8.5)
    c.setFillColor(SOFT)
    c.drawString(40, 26, "Sizes from the carpenter's copy, 23 Dec" + (", and the extra wood list, 30 Dec" if h == 8 else "") + ". Inside of the walls. Planned, not taped.")
    c.drawRightString(W - 40, 26, f"{i} / {n}")
    c.showPage()


def main():
    check()
    c = canvas.Canvas(OUT, pagesize=A4, invariant=1)
    c.setTitle("Mini golf: the red lines, in mm")
    for i, h in enumerate(PAGES, 1):
        page(c, h, i, len(PAGES))
    c.save()
    for h, p in PAGES.items():
        print(h, p["name"], num(total(p)))
    print("all", num(sum(total(p) for p in PAGES.values())))


if __name__ == "__main__":
    main()
