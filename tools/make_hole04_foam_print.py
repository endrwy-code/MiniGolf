#!/usr/bin/env python3
"""Hole 4, the Subway Car: the windows and doors as print-ready A1 sheets, full colour, real size, for a print shop.

Usage:  python3 tools/make_hole04_foam_print.py
Writes: holes/04-subway-car/foamboard-print/Subway-Foamboard-PRINT-A1.pdf   5 pages, each exactly A1, all vector: what the shop prints
        holes/04-subway-car/foamboard-print/Subway-Foamboard-GUIDE.pdf      4 A4 pages: check, print, cut, and where each piece goes
        holes/04-subway-car/foamboard-print/preview.png                     the finished train and the 5 sheets, one picture
        holes/04-subway-car/foamboard-print/one-of-each/                    one outside window, one inside window, one outside door: real size, no cut lines

Same sizes and places as the plain black and white version (make_hole04_foam.py, imported). What differs:
the door windows (H, J, M there) are printed on the doors, so 73 pieces instead of 104; the headlights are 7 cm squares,
no circles to cut; sheets 1-3 are all outside, 4-5 all inside. Sizes in cm, planned, not measured on the built car.
"""
import json, os, random, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, EST  # noqa: E402
import make_hole04_foam as F  # noqa: E402

OUT = os.path.join(ROOT, "holes", "04-subway-car", "foamboard-print")
A1, L, WALL, BENCH = F.A1, F.L, F.WALL, F.BENCH
GREY, BLUE = F.GREY, F.BLUE
FONT = "Inter, Helvetica, Arial, sans-serif"
CUT, FIRST = "#6d7686", "#e8590c"
LETTERS = json.load(open(os.path.join(ROOT, "tools", "hole04_letters.json"), encoding="utf-8"))   # outlines from the open font Inter

# letter: name, width, height, how many the train needs, height of its bottom edge above the room floor
P = {k: (n, F.P[k][1], F.P[k][2], F.P[k][3], F.P[k][5]) for k, n in (
    ("A", "door, outside"), ("B", "door, inside"), ("C", "front door"), ("D", "big window, outside"), ("E", "big window, inside"),
    ("F", "small window, outside"), ("G", "small window, inside"), ("K", "front window"))}
P["L"] = ("headlight", 7.0, 7.0, 2, 8.5)
SIGN = ("S", 54.0, 17.6)                                   # an extra, on board that would be thrown away

# sheet: title, then (letter, x, y, spare?) of each piece's top left corner
TOP, SIDE, GAP = 1.35, 1.0, 0.4


def row(letters, x, y, spare=""):
    out = []
    for i, k in enumerate(letters):
        out.append((k, x, y, k in spare))
        x += P[k][1]
    return out


def sheets():
    y1 = TOP + P["A"][2] + GAP
    h, b, e = P["D"][2], P["B"][2], P["E"][2]
    s1 = row("AAAAAAA", SIDE, TOP) + row("DDFK", SIDE, y1) + row("DDFK", SIDE, y1 + h)
    s2 = row("AAAAAAA", SIDE, TOP) + row("DDF", SIDE, y1) + row("DDF", SIDE, y1 + h)
    s2 += [("L", SIDE + 67 + 1, y1 + 1, False), ("L", SIDE + 67 + 1, y1 + h + 1, False)]
    xr = A1[0] - SIDE - P["D"][1]
    s3 = row("AAC", SIDE, TOP) + [("A", SIDE + 36.9, TOP, True)] + [("D", xr, 1.0 + i * h, False) for i in range(5)]
    s3 += [("D", SIDE, y1, False), ("D", SIDE, y1 + h, True), ("F", SIDE + 28, y1, True), ("L", SIDE + 28 + 13, y1, True), ("K", SIDE + 28, y1 + h, True)]
    y4 = TOP + 2 * b + GAP
    s4 = row("BBBBBBB", SIDE, TOP) + row("BBBBBBB", SIDE, TOP + b) + row("EEGG", SIDE, y4) + row("EEGG", SIDE, y4 + e)
    s4 += row("EE", SIDE, y4 + 2 * e) + [("G", SIDE + 55, y4 + 2 * e, True)]
    s5 = [("E", SIDE + (i % 2) * 27.5, TOP + (i // 2) * e, False) for i in range(8)]
    xb = SIDE + 55 + 2.4                                  # a gap wide enough to cut down
    s5 += row("BB", xb, TOP) + [("B", xb, TOP + b, True), ("B", xb + P["B"][1], TOP + b, True)]
    y5 = TOP + 4 * e + GAP
    s5 += [("S", SIDE, y5, False), ("E", SIDE + SIGN[1] + GAP, y5, True)]
    return [("OUTSIDE", s1), ("OUTSIDE", s2), ("OUTSIDE", s3), ("INSIDE", s4), ("INSIDE", s5)]


def size(k):
    return SIGN[1:] if k == "S" else P[k][1:3]


def first_cuts():
    """Per sheet, the cuts to make first, all in white gaps: (x1, y1, x2, y2). In this order every later cut is straight and safe."""
    y1, y4, y5 = TOP + P["A"][2] + GAP / 2, TOP + 2 * P["B"][2] + GAP / 2, TOP + 4 * P["E"][2] + GAP / 2
    x3, x5, xs = (SIDE + 48.6 + A1[0] - SIDE - 27.5) / 2, SIDE + 55 + 1.2, SIDE + SIGN[1] + GAP / 2
    return [[(0, y1, A1[0], y1)], [(0, y1, A1[0], y1)], [(x3, 0, x3, A1[1]), (0, y1, x3, y1)], [(0, y4, A1[0], y4)],
            [(0, y5, A1[0], y5), (x5, 0, x5, y5), (xs, y5, xs, A1[1])]]


def check():
    F.check()
    got = {k: 0 for k in P}
    for n, (side, items) in enumerate(sheets(), 1):
        for i, (k, x, y, spare) in enumerate(items):
            w, h = size(k)
            assert x >= 0.9 and y >= 0.9 and x + w <= A1[0] - 0.75 and y + h <= A1[1] - 0.75, f"sheet {n}: {k} too near the edge ({x + w:.2f}, {y + h:.2f})"
            for kk, a, b, _ in items[:i]:
                c, d = size(kk)
                assert x >= a + c - 1e-6 or a >= x + w - 1e-6 or y >= b + d - 1e-6 or b >= y + h - 1e-6, f"sheet {n}: {k} overlaps {kk}"
            for a, b, c, d in first_cuts()[n - 1]:
                assert c <= x + 1e-6 or a >= x + w - 1e-6 or d <= y + 1e-6 or b >= y + h - 1e-6, f"sheet {n}: a first cut goes through {k}"
            if k != "S":
                assert (k in "BEG") == (side == "INSIDE"), f"sheet {n}: {k} is on the wrong side's sheet"
                got[k] += not spare
    want = {k: v[3] for k, v in P.items()}
    assert got == want, f"printed {got}, want {want}"


# ------------------------------------------------------------------ the artwork, in cm, top left corner at 0, 0

def r(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" {extra}/>'


def tx(x, y, s, size, fill=INK, anchor="start", weight=500, gap=0.0):
    """Words drawn as shapes, not as a font, so no print shop's software can swap or drop them."""
    f = LETTERS["800" if weight >= 600 else "500"]
    k, at, out = size / f["em"], 0.0, []
    for c in s:
        adv, d = f["glyphs"][c]
        if d:
            out.append(f'<path transform="translate({at / k:.0f} 0)" d="{d}"/>')
        at += adv * k + gap
    x -= {"start": 0, "middle": .5, "end": 1}[anchor] * (at - gap)
    return f'<g transform="translate({x:.3f} {y:.3f}) scale({k:.6f} {-k:.6f})" fill="{fill}">{"".join(out)}</g>'


DEFS = """<defs>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f22"/><stop offset=".6" stop-color="#15234d"/><stop offset="1" stop-color="#33437c"/></linearGradient>
<linearGradient id="door" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#eceff2"/><stop offset=".18" stop-color="#ffffff"/><stop offset=".82" stop-color="#ffffff"/><stop offset="1" stop-color="#eceff2"/></linearGradient>
<radialGradient id="lamp"><stop offset="0" stop-color="#fffbe6"/><stop offset=".45" stop-color="#ffe27a"/><stop offset="1" stop-color="#f2b81f"/></radialGradient>
</defs>"""
_n = [0]


def glass(x, y, w, h, seed):
    """Night over New York: made-up towers, lit windows, a firework in every other one."""
    g, _n[0] = random.Random(seed), _n[0] + 1
    cid = f"g{_n[0]}"
    rx = min(0.9, h * 0.09)
    o = [f'<clipPath id="{cid}"><rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" rx="{rx:.2f}"/></clipPath><g clip-path="url(#{cid})">', r(x, y, w, h, "url(#night)")]
    for _ in range(int(w * 1.1)):                          # stars
        o.append(f'<circle cx="{x + g.random() * w:.2f}" cy="{y + g.random() * h * .45:.2f}" r="{g.choice((.03, .04, .055))}" fill="#dfe6ff"/>')
    if seed % 2 == 0:                                      # a firework
        cx, cy, rad = x + w * g.uniform(.25, .75), y + h * .3, min(h * .24, w * .3)
        col = g.choice(("#ffd45e", "#ff8d6b", "#8fd3ff"))
        rays = "".join(f'<line x1="0" y1="{-rad * .3:.2f}" x2="0" y2="{-rad * (1 if i % 2 else .72):.2f}" transform="rotate({i * 22.5})"/><circle cx="0" cy="{-rad * (1.13 if i % 2 else .85):.2f}" r=".05" fill="{col}" stroke="none" transform="rotate({i * 22.5})"/>' for i in range(16))
        o.append(f'<g transform="translate({cx:.2f} {cy:.2f})" stroke="{col}" stroke-width=".07" stroke-linecap="round">{rays}</g>')
    px, tall = x - g.random(), g.randrange(2, 5)           # far towers, then near ones; one of them has a spire
    while px < x + w:
        bw, bh = g.uniform(.9, 1.9), h * g.uniform(.25, .5)
        o.append(r(px, y + h - bh, bw, bh, "#1a2a58"))
        px += bw
    px, i = x - g.uniform(0, .8), 0
    while px < x + w:
        bw, bh = g.uniform(1.1, 2.1), h * g.uniform(.16, .42)
        if i % 6 == tall:
            bw, bh = 1.5, h * .5
            o += [r(px + .3, y + h - bh - .55, .9, .6, "#070b19"), r(px + .55, y + h - bh - 1, .4, .5, "#070b19"), r(px + .72, y + h - bh - 1.9, .06, 1, "#070b19")]
        o.append(r(px, y + h - bh, bw, bh, "#070b19"))
        for a in range(int((bw - .2) / .27)):              # lit windows, 1.2 x 1.7 mm on the board
            for b in range(int((bh - .15) / .34)):
                if g.random() < .5:
                    o.append(r(px + .16 + a * .27, y + h - bh + .17 + b * .34, .12, .17, g.choice(("#ffd98a", "#ffc65a", "#ffe9bd"))))
        px += bw + g.choice((0, 0, .12))
        i += 1
    k = min(w, h * 1.6)                                    # two streaks of reflected light
    for a, b in ((.52, .16), (.74, .05)):
        X0 = x + w * a
        o.append(f'<polygon points="{X0:.2f},{y:.2f} {X0 + k * b:.2f},{y:.2f} {X0 + k * b - h * .5:.2f},{y + h:.2f} {X0 - h * .5:.2f},{y + h:.2f}" fill="#fff" opacity=".09"/>')
    o.append("</g>")
    o.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" rx="{rx:.2f}" fill="none" stroke="#6b7384" stroke-width=".09"/>')
    return o


def pane(x, y, w, h, seed, rim=.7):
    """A window: black rubber all round, glass inside."""
    return [r(x, y, w, h, "#15171c")] + glass(x + rim, y + rim, w - 2 * rim, h - 2 * rim, seed)


def door(w, h, gw, gh, top, seed):
    """A white door with its window printed on. The same left and right, so any door goes anywhere."""
    o = [r(0, 0, w, h, "url(#door)"), f'<rect x=".45" y=".45" width="{w - .9:.2f}" height="{h - .9:.2f}" fill="none" stroke="#dde2e7" stroke-width=".22" rx=".5"/>']
    gx, gy = (w - gw) / 2, top
    o += [f'<rect x="{gx - .22:.2f}" y="{gy - .22:.2f}" width="{gw + .44:.2f}" height="{gh + .44:.2f}" rx=".95" fill="#c9cfd7"/>',
          f'<rect x="{gx:.2f}" y="{gy:.2f}" width="{gw:.2f}" height="{gh:.2f}" rx=".8" fill="#15171c"/>'] + glass(gx + .5, gy + .5, gw - 1, gh - 1, seed)
    if h > 20:                                             # a pressed panel and a ribbed kick plate
        py = gy + gh + 2.1
        o += [f'<rect x="{gx - .3:.2f}" y="{py:.2f}" width="{gw + .6:.2f}" height="{h - py - 7.2:.2f}" rx=".5" fill="none" stroke="#d3d8de" stroke-width=".12"/>', r(.56, h - 5.6, w - 1.12, 5.04, "#dde2e7")]
        o += [r(1, h - 5.1 + i * .62, w - 2, .12, "#b7bfc8") for i in range(6)]
    return o


def art(k, i):
    """Piece k, the i-th of its kind."""
    if k == "S":
        return sign()
    _, w, h, _, z = P[k]
    if k in "DEFG":
        return pane(0, 0, w, h, i + 40 * "DEFG".index(k))
    if k == "A":
        return door(w, h, 7, 11.5, 1.8, i + 200)
    if k == "B":
        return door(w, h, 7, 8.5, 2.2, i + 240)
    if k == "C":
        return door(w, h, 8, 11.5, 1.8, 281) + [tx(w / 2, 20.2, "1231", 2.2, BLUE, "middle", 800, 0.15), f'<rect x="{w - 1.6:.2f}" y="16.4" width=".5" height="2.6" rx=".25" fill="#7d8694"/>']
    if k == "K":
        s = "TIMES SQ" if i % 2 == 0 else "2027"
        return [r(0, 0, w, h, "#15171c"), r(.7, .7, w - 1.4, 2.7, "#05060a", 'rx=".3"'),
                tx(w / 2, 2.86, s, 2.2, "#ffb52e", "middle", 800, 0.12)] + glass(.7, 3.8, w - 1.4, h - 4.5, 290 + i % 2)
    if k == "L":
        return [r(0, 0, w, h, "#15171c"), '<circle cx="3.5" cy="3.5" r="2.95" fill="#c9cfd7"/><circle cx="3.5" cy="3.5" r="2.6" fill="url(#lamp)"/>',
                '<path d="M1.7 2.9 A2 2 0 0 1 3.1 1.6" fill="none" stroke="#fff" stroke-width=".25" stroke-linecap="round"/>']


def sign():
    """An extra: a sign for the hole, on board that would be thrown away. A clock at 11:59, no line bullet, no real logo."""
    _, w, h = SIGN
    ticks = "".join(f'<line x1="0" y1="-5.6" x2="0" y2="{-4.7 if i % 3 else -4.2}" transform="rotate({30 * i})" stroke="{INK}" stroke-width=".32"/>' for i in range(12))
    return [r(0, 0, w, h, BLUE), r(0, h - 1.5, w, 1.5, "#f2c230"),
            f'<g transform="translate(8.6 8.05)"><circle r="6.6" fill="#fff"/>{ticks}<line x1="0" y1="0" x2="-.05" y2="-3" stroke="{INK}" stroke-width=".7" stroke-linecap="round"/>'
            f'<line x1="0" y1="0" x2="-.47" y2="-4.4" stroke="#d2382c" stroke-width=".4" stroke-linecap="round"/><circle r=".5" fill="{INK}"/></g>',
            tx(17.6, 7.9, "SUBWAY CAR", 5.0, "#fff", weight=800), tx(17.7, 12.6, "The Countdown Line to Times Sq", 2.1, "#dbe5fa", weight=500),
            tx(17.7, 3.3, "HOLE 4", 1.7, "#f2c230", weight=800, gap=0.25), tx(w - 1.8, 3.3, "PAR 3", 1.7, "#f2c230", "end", 800, 0.25)]


def tag(k, spare):
    """The small letter in the bottom corner, so a cut piece can still be told apart."""
    if k == "S":
        return []
    _, w, h, *_ = P[k]
    return [tx(.4 if k in "DEFGKL" else .8, h - (.17 if k in "DEFGKL" else .75), k + (" spare" if spare else ""), .42, "#7f8796")]


# ------------------------------------------------------------------ the A1 sheets

def sheet_body(n, tags=True, big=False):
    side, items = sheets()[n]
    count, o = {}, [r(0, 0, *A1, "#fff")]
    for s, it in sheets()[:n]:
        for k, *_ in it:
            count[k] = count.get(k, 0) + 1
    for k, x, y, spare in items:
        w, h = size(k)
        o.append(f'<g transform="translate({x:.3f} {y:.3f})">' + "".join(art(k, count.get(k, 0)) + (tag(k, spare) if tags else [])) + "</g>")
        count[k] = count.get(k, 0) + 1
    for k, x, y, _ in items:                               # the lines to cut along, on top
        w, h = size(k)
        o.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="none" stroke="{CUT}" stroke-width=".035"/>')
    k = 5 if big else 1                                    # bigger in the guide's small pictures
    for i, (a, b, c, d) in enumerate(first_cuts()[n], 1):  # the first cuts: orange, dashed, numbered, only ever on white
        o.append(f'<line x1="{a:.3f}" y1="{b:.3f}" x2="{c:.3f}" y2="{d:.3f}" stroke="{FIRST}" stroke-width="{.07 * k}" stroke-dasharray="{.6 * k / 2 if big else .6} {.3 * k / 2 if big else .3}"/>')
        side_on, at = b == d, {(2, 1): 30, (4, 2): 2.6, (4, 3): 58.7}.get((n, i), 0)
        cx, cy = ((2, b) if side_on else (a, min(at, 57) + (4 if at < 9 else 0))) if big else ((.45, b - .55) if side_on else (a + .6, at))
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{.36 * k}" fill="{FIRST}"/>' + tx(cx, cy + .19 * k, str(i), .52 * k, "#fff", "middle", 800))
    bar = 40.0                                             # the header: which sheet, and a bar to check the scale
    o += [tx(SIDE, .98, f"SHEET {n + 1} OF 5  ·  {side}", .62, INK, weight=800, gap=.03), tx(SIDE + 14.5, .98, "Print at 100%, A1, no scaling. This bar is 10 cm:", .5, INK2),
          f'<path d="M{bar} .55 V1.05 M{bar + 10} .55 V1.05 M{bar} .8 H{bar + 10}" stroke="{INK}" stroke-width=".05" fill="none"/>']
    return "\n".join(o)


def svg(w, h, unit, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * unit:g}mm" height="{h * unit:g}mm" viewBox="0 0 {w} {h}" font-family="{FONT}" text-rendering="geometricPrecision">{DEFS}{body}</svg>')


# ------------------------------------------------------------------ the train, for the guide

def placed(inside):
    """The wall's pieces: letter, left edge. The door windows are printed on the doors."""
    return [(k, x) for k, x in F.wall(inside) if k in P]


def elevation(inside, letters=True):
    """A long wall, in cm; 0, 0 is the top left corner of the wall."""
    n, o = {}, [r(0, 0, L, WALL, GREY)]
    if inside:
        o += [r(0, WALL - BENCH, L, BENCH - 16.5, "#8f979e"), r(0, WALL - BENCH, L, 1.2, BLUE), r(0, WALL - 16.5, L, 16.5, "#e3e6e8")]
    else:
        o.append(r(0, WALL - 22.2, L, 3.2, BLUE))
    for k, x in placed(inside):
        _, w, h, _, z = P[k]
        n[k] = n.get(k, 0) + 1
        o.append(f'<g transform="translate({x:.3f} {WALL - z - h:.3f})">' + "".join(art(k, n[k])) + f'<rect width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width=".12"/></g>')
        if letters:
            cy = WALL - z - h + (h - 9 if k == "A" else h / 2 + (3.2 if k == "B" else 0))
            o.append(disc(x + w / 2, cy, k, 2.9 if k in "AB" else 3.4))
    o += [f'<line x1="{j}" y1="-2.5" x2="{j}" y2="{WALL + 2.5}" stroke="{EST}" stroke-width=".5" stroke-dasharray="2 1.4"/>' for j in (120, 240)]
    o.append(f'<rect width="{L}" height="{WALL}" fill="none" stroke="{INK}" stroke-width=".35"/>')
    return "".join(o)


def disc(x, y, k, rad):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rad}" fill="#f2c230" stroke="{INK}" stroke-width=".25"/>' + tx(x, y + rad * .47, k, rad * 1.35, INK, "middle", 800)


FRONT = (("C", 24.45), ("K", 5.2), ("K", 43.7), ("L", 8.45), ("L", 46.95))      # left edges on the 62.4 wide front


def front(letters=True):
    n, o = {}, [r(0, 0, 62.4, WALL, GREY), r(0, WALL - 22.2, 62.4, 3.2, BLUE)]
    for k, x in FRONT:
        _, w, h, _, z = P[k]
        o.append(f'<g transform="translate({x:.3f} {WALL - z - h:.3f})">' + "".join(art(k, n.get(k, 0))) + f'<rect width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width=".12"/></g>')
        n[k] = n.get(k, 0) + 1
        if letters:
            o.append(disc(x + w / 2 if k != "L" else x + w + 2.6, WALL - z - h + {"C": h - 9, "K": 7.6, "L": h / 2}[k], k, 2.2))
    return "".join(o) + f'<rect width="62.4" height="{WALL}" fill="none" stroke="{INK}" stroke-width=".3"/>'


# ------------------------------------------------------------------ the guide, A4 lying down

CSS = f"""@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font:10.5pt/1.42 {FONT};color:{INK}}}
svg{{flex:none}}.p{{width:297mm;height:209.8mm;padding:11mm 13mm 9mm;overflow:hidden;page-break-after:always;position:relative}}.p:last-child{{page-break-after:auto}}
h1{{font-size:21pt;line-height:1.1;margin:0 0 1.5mm;letter-spacing:-.01em}}h2{{font-size:12.5pt;margin:0 0 1.5mm}}p{{margin:0 0 2mm}}.sub{{color:{INK2};margin-bottom:5mm}}
.steps{{display:grid;grid-template-columns:repeat(4,1fr);gap:6mm}}.n{{display:inline-block;width:7mm;height:7mm;border-radius:50%;background:{BLUE};color:#fff;font-weight:800;text-align:center;line-height:7mm;margin-right:2mm}}
.steps ul{{margin:0;padding-left:4.2mm}}.steps li{{margin-bottom:1.3mm}}.msg{{border-left:1mm solid {BLUE};background:#eef2fa;padding:2.4mm 3.5mm}}
table{{border-collapse:collapse;font-size:9.6pt}}td,th{{text-align:left;padding:.75mm 3.5mm .75mm 0;border-bottom:.2mm solid #d6dae1;vertical-align:top}}th{{color:{INK2};font-weight:600}}b.k{{display:inline-block;min-width:5.6mm;height:5.6mm;border-radius:50%;background:#f2c230;text-align:center;line-height:5.6mm}}
.foot{{position:absolute;left:13mm;right:13mm;bottom:6mm;font-size:8pt;color:{INK3}}}.thumbs{{display:grid;grid-template-columns:repeat(3,82mm);gap:3mm 12mm}}.thumbs svg{{width:100%;height:auto;display:block;border:.25mm solid #aeb5c0}}.thumbs b{{font-size:9.5pt}}.thumbs span{{color:{INK2};font-size:8.8pt;display:block;line-height:1.3}}"""


def page_svg(w, h, body, mm):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{mm:g}mm" height="{mm * h / w:.2f}mm" viewBox="0 0 {w} {h}" font-family="{FONT}" style="display:block">{DEFS}{body}</svg>'


def contents(n):
    c, sp = {}, 0
    for k, _, _, spare in sheets()[n][1]:
        if spare:
            sp += 1
        elif k != "S":
            c[k] = c.get(k, 0) + 1
    s = ", ".join(f"{v} {k}" for k, v in sorted(c.items()))
    return s + (f" + {sp} spare{'s' if sp > 1 else ''}" if sp else "") + (" + hole sign" if n == 4 else "")


def joints_map(inside):
    """One end box and the middle box, big, with each piece's distance from the joint."""
    o, S = [], 1
    for x0, name, flip, X in ((120, "Middle box", False, 0), (240, "End box (the other end is its mirror)", False, 130)):
        ps = [(k, x) for k, x in placed(inside) if x0 <= x < x0 + 120]
        o.append(f'<g transform="translate({X} 9)"><svg x="0" y="0" width="120" height="{WALL if not inside else BENCH - 9}" viewBox="{x0} 0 120 {WALL if not inside else BENCH - 9}" overflow="hidden">{elevation(inside)}</svg>')
        H = WALL if not inside else BENCH - 9
        o += [f'<rect width="120" height="{H}" fill="none" stroke="{INK}" stroke-width=".4"/>', f'<line x1="0" y1="-3" x2="0" y2="{H + 4 + 3 * 4}" stroke="{EST}" stroke-width=".55" stroke-dasharray="2 1.3"/>', tx(0, -4.4, name, 3.9, INK, weight=800)]
        for k, x in ps:
            d = x - x0
            o += [f'<line x1="{d:.2f}" y1="{H}" x2="{d:.2f}" y2="{H + 3.2}" stroke="{EST}" stroke-width=".4"/>', tx(d + (.1 if d > 1 else .8), H + 6.9, f"{d + 1e-6:.1f}".rstrip("0").rstrip("."), 3.5, EST, "start" if d < 1 else "middle", 700)]
        o.append(tx(1, H + 12.4, "← cm from the joint (orange) to each piece's near edge", 3.1, INK2) + "</g>")
    return "".join(o)


def closeup():
    """A corner of sheet 1, blown up, with the lines named."""
    x0, y0, w, h = 7.7, 33.0, 21.5, 5.2
    y1 = first_cuts()[0][0][1]
    def call(x, y, x2, y2, s):
        return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width=".06"/><circle cx="{x2}" cy="{y2}" r=".13" fill="{INK}"/>' + tx(x + .15, y + .2, s, .62, INK, weight=800)
    b = f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="{x0} {y0} {w} {h}">{sheet_body(0)}</svg><rect width="{w}" height="{h}" fill="none" stroke="{INK3}" stroke-width=".06"/>'
    b += call(w + 1, 1, 12.7 - x0 + 11.7, 1, "2  cut: grey, where pieces meet") + call(w + 1, y1 - y0, w - .4, y1 - y0, "1  cut first: orange") + call(w + 1, h - .7, w - 1.6, 36.24 - y0 + .02, "artwork: don't cut")
    return page_svg(w + 13, h, b, 168)


def guide():
    foot = '<div class="foot">Hole 4, the Subway Car. Planned sizes in cm, not measured on the built car. 29 Dec 2026.</div>'
    th = "".join(f'<div>{page_svg(*A1, sheet_body(i, False, True), 82)}<b>Sheet {i + 1}: {sheets()[i][0].lower()}</b><span>{contents(i)}</span></div>' for i in range(5))
    p1 = f"""<div class="p"><h1>Subway car: print, cut, stick</h1><p class="sub">Five A1 foamboards, printed in full colour at real size. {sum(v[3] for v in P.values())} pieces to stick on, with a few spares.</p>
<div class="steps"><div><h2><span class="n">1</span>Measure first</h2><p>On the real train, before paying. Measure all three boxes, both sides, and use the smallest:</p><ul><li><b>Inside, bench top to wall top:</b> planned 15. Needs 14.5 or more.</li><li><b>Side wall of a box, length:</b> planned 120. Needs 119.8 or more.</li><li><b>Outside wall height:</b> planned 41.5. Needs 37 or more.</li></ul><p>If one is off, don't print: the file needs changing.</p><p><b>Then look at the joints.</b> The steel plates that join the boxes must sit in the bottom 6 of the outside wall. Any higher and they're under the doors: move them.</p></div>
<div><h2><span class="n">2</span>Print</h2><p>Send <b>Subway-Foamboard-PRINT-A1.pdf</b> with this message:</p><p class="msg">Please print this 5-page PDF in full colour on 5 pieces of A1 white foamboard, 5 mm, one side, matte. Print at 100%, no fit-to-page. Finished boards full A1, 84.1 × 59.4 cm. Please don't cut out the pieces.</p><p>When you collect, check the bar at the top of each sheet: 10 cm exactly.</p></div>
<div><h2><span class="n">3</span>Cut</h2><ul><li><b>First the orange dashed lines,</b> in the order of their numbers. They keep you from slicing into other pieces.</li><li><b>Then the thin grey lines where pieces meet,</b> long ones first. Lines inside a piece are artwork (page 2).</li><li>Steel ruler, new blade, three light passes.</li><li>Each piece has a tiny letter, bottom left.</li><li>Finish sheets 1 to 3 before 4 and 5: outside and inside windows look alike.</li></ul></div>
<div><h2><span class="n">4</span>Stick</h2><ul><li>Drill the cup-end box's two pole holes first, if they're still missing.</li><li>Blue stripe next, paint (let it dry) or tape: 3.2 wide, its top 19.3 below the wall's top, along both sides and the front. The doors cover it.</li><li>Foam mounting tape, about 40 m in all: all four edges on A and C, so shoes can't catch them; the top and bottom edges on the rest.</li><li>No spray or solvent glue: it melts the foam.</li></ul></div></div>
<h2 style="margin-top:6mm">When it's done</h2><div style="display:flex;gap:10mm;align-items:flex-start"><div>{page_svg(364, 47, '<g transform="translate(2 3)">' + elevation(False, False) + "</g>", 208)}</div><div>{page_svg(63.4, 42.5, '<g transform="translate(.5 .5)">' + front(False) + "</g>", 48)}</div></div>{foot}</div>"""

    pc = f"""<div class="p"><h1>Cutting</h1><p class="sub">Orange dashed lines first, in number order. They run through the white gaps and split the sheet into blocks, so the next cuts can't slice into other pieces.</p>
<div class="thumbs">{th}</div>
<div style="display:flex;gap:6mm;margin-top:3mm;align-items:center">{closeup()}<p style="width:92mm">Then cut the grey lines where pieces meet, long ones first. Everything with rounded corners is artwork: don't cut it.</p></div>{foot}</div>"""

    def rows(ks):
        out = ""
        for k in ks:
            nm, w, h, n, z = P[k]
            out += f"<tr><td><b class='k'>{k}</b></td><td nowrap>{nm[0].upper() + nm[1:]}</td><td>{w:g} × {h:g}</td><td>{n}</td><td><b>{WALL - z - h:g}</b></td></tr>"
        return "<table><tr><th></th><th>Piece</th><th nowrap>Wide × high</th><th nowrap>How many</th><th nowrap>Down from the wall's top</th></tr>" + out + "</table>"
    p2 = f"""<div class="p"><h1>Outside: sheets 1, 2 and 3</h1><p class="sub">Both long sides are the same. No piece crosses a joint (orange), so the train still comes apart.</p>
{page_svg(364, 47, '<g transform="translate(2 3)">' + elevation(False) + '</g>', 271)}
<div style="margin-top:4mm">{page_svg(252, 64, '<g transform="translate(1 0)">' + joints_map(False) + '</g>', 258)}</div>
<div style="display:flex;gap:9mm;margin-top:1mm;align-items:flex-start"><div>{rows("ADFCKL")}</div><div><h2>The front, at the cup end</h2>{page_svg(63.4, 42.5, '<g transform="translate(.5 .5)">' + front() + '</g>', 70)}</div>
<div style="font-size:9.5pt;width:42mm;padding-top:7mm"><p><b>C:</b> in the middle.<br><b>K:</b> 5.2 in from each side. TIMES SQ on the left, 2027 on the right.<br><b>L:</b> 8.5 in from each side.</p></div></div>{foot}</div>"""
    p3 = f"""<div class="p"><h1>Inside: sheets 4 and 5</h1><p class="sub">Both long sides are the same. Everything sits above the bench, so the ball never touches it.</p>
{page_svg(364, 47, '<g transform="translate(2 3)">' + elevation(True) + '</g>', 271)}
<div style="margin-top:5mm">{page_svg(252, 42, '<g transform="translate(1 0)">' + joints_map(True) + '</g>', 271)}</div>
<div style="display:flex;gap:14mm;margin-top:5mm;align-items:flex-start"><div>{rows("BEG")}<p style="margin-top:4mm;width:140mm">Measure down from the wall's top edge. The doors end 0.5 above the bench and the windows 3 above it.</p></div>
<div><h2>Extra: a sign for the hole</h2>{page_svg(SIGN[1], SIGN[2], "".join(sign()), 92)}<p style="margin-top:2mm;width:92mm">{SIGN[1]:g} × {SIGN[2]:g}, on sheet 5's leftover. Use it or bin it.</p></div></div>{foot}</div>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Subway car foamboard: guide</title><style>{CSS}</style></head><body>{p1}{pc}{p2}{p3}</body></html>'


def preview():
    o = [r(0, 0, 370, 268, "#fff"), tx(5, 12, "Hole 4, the Subway Car: printed foamboard", 7.5, INK, weight=800), tx(5, 23, "Outside, both long sides", 4.6, INK, weight=700),
         f'<g transform="translate(5 28)">{elevation(False)}</g>', tx(5, 80, "Inside, both long sides", 4.6, INK, weight=700), f'<g transform="translate(5 85)">{elevation(True)}</g>',
         tx(5, 137, "The five A1 sheets", 4.6, INK, weight=700), tx(281, 137, "The front, cup end", 4.6, INK, weight=700), f'<g transform="translate(281 142) scale(1.3)">{front()}</g>']
    for i in range(5):
        x, y = 5 + (i % 3) * 91, 146 + (i // 3) * 64
        o.append(tx(x, y - .8, f"Sheet {i + 1}: {sheets()[i][0].lower()}", 3.4, INK, weight=700) + f'<g transform="translate({x} {y + .8})"><g>{sheet_body(i, False)}</g><rect width="{A1[0]}" height="{A1[1]}" fill="none" stroke="{INK3}" stroke-width=".3"/></g>')
    return 370, 274, "".join(o)


def write():
    os.makedirs(OUT, exist_ok=True)
    a1 = ('<!doctype html><html><head><meta charset="utf-8"><title>Subway car foamboard, 5 x A1, print at 100%</title><style>@page{size:841mm 594mm;margin:0}body{margin:0}'
          '.s{width:841mm;height:593.9mm;overflow:hidden;page-break-after:always}.s:last-child{page-break-after:auto}svg{display:block}</style></head><body>'
          + "".join(f'<div class="s">{svg(*A1, 10, sheet_body(i))}</div>' for i in range(5)) + "</body></html>")
    w, h, body = preview()
    pre = f'<!doctype html><meta charset="utf-8"><style>body{{margin:0}}svg{{display:block}}</style>{page_svg(w, h, body, 370)}'
    with tempfile.TemporaryDirectory() as td:
        for n, s in (("a1", a1), ("guide", guide()), ("pre", pre)):
            open(os.path.join(td, n + ".html"), "w").write(s)
        js = os.path.join(td, "r.js")
        open(js, "w").write(f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1399,height:1036}},deviceScaleFactor:2}});
for(const [f,o] of [['a1',{json.dumps(os.path.join(OUT, 'Subway-Foamboard-PRINT-A1.pdf'))}],['guide',{json.dumps(os.path.join(OUT, 'Subway-Foamboard-GUIDE.pdf'))}]]){{await p.goto('file://{td}/'+f+'.html');
const over=await p.evaluate(()=>[...document.querySelectorAll('.p')].map(e=>e.scrollHeight-e.clientHeight));if(over.some(x=>x>0)){{console.error('a guide page is too full',over);process.exit(3)}}
await p.pdf({{path:o,preferCSSPageSize:true,printBackground:true}});}}
await p.goto('file://{td}/pre.html');await p.screenshot({{path:{json.dumps(os.path.join(OUT, 'preview.png'))}}});await b.close()}})()""")
        subprocess.run(["node", js], check=True)
    singles()
    print("wrote", OUT)


ONE_OF_EACH = (("window-outside", "D"), ("window-inside", "E"), ("door-outside", "A"))


def singles():
    """Each on its own page, exactly the size of the piece, as a PDF and as a 300 dpi picture."""
    folder = os.path.join(OUT, "one-of-each")
    os.makedirs(folder, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        steps = ""
        for name, k in ONE_OF_EACH:
            w, h = size(k)
            open(os.path.join(td, name + ".html"), "w").write(
                f'<!doctype html><meta charset="utf-8"><title>Subway car: {P[k][0]}, {w:g} x {h:g} cm</title><style>@page{{size:{w * 10 - .15:g}mm {h * 10 - .15:g}mm;margin:0}}html,body{{margin:0;height:{h * 10 - .4:g}mm;overflow:hidden}}html{{background:{"#eceff2" if k == "A" else "#15171c"}}}svg{{display:block}}</style>'      # the page is 0.15 mm under, so rounding leaves no white edge
                + svg(w, h, 10, "".join(art(k, 0))))
            steps += f"await p.goto('file://{td}/{name}.html');await p.pdf({{path:{json.dumps(os.path.join(folder, name + '.pdf'))},preferCSSPageSize:true,printBackground:true}});"
        subprocess.run(["node", "-"], input="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();" + steps + "await b.close()})()", text=True, check=True)
    for name, k in ONE_OF_EACH:
        w, h = (int(v / 2.54 * 300) - 4 for v in size(k))
        subprocess.run(["pdftoppm", "-r", "300", "-x", "0", "-y", "0", "-W", str(w), "-H", str(h), "-singlefile", "-png", os.path.join(folder, name + ".pdf"), os.path.join(folder, name)], check=True)


if __name__ == "__main__":
    check()
    print(sum(v[3] for v in P.values()), "pieces,", sum(s for _, it in sheets() for *_, s in it), "spares, 5 sheets")
    write()
