#!/usr/bin/env python3
"""Hole 3's build sheet: the loop that clicks together, the stools under it, and the funnel in front of it. 3 pages, in cm, for the team.

Usage:  python3 tools/make_hole03_build.py        needs manifold3d (tools/requirements-3d.txt), node and Playwright's Chromium
Writes: holes/03-loop/MiniGolf-Loop-and-Funnel.pdf

The loop is the real print (make_hole03_print.py) and the wood is what the woodworker cut (make_new_wood.py), so the sheet can't drift from either.
check() puts them together and fails if a board touches the loop, or if a ball that clears the funnel can still hit an edge of the loop's track.
"""
import math, os, sys
from concurrent.futures import ThreadPoolExecutor

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_hole03_print as L       # noqa: E402
import make_new_wood as N           # noqa: E402
import print_kit as pk              # noqa: E402

G, M, T, DECK, BY = N.G, N.M, N.T, N.DECK, N.BY
OUT = os.path.join(M.ROOT, "holes", "03-loop", "MiniGolf-Loop-and-Funnel.pdf")
ISSUE = "30 Dec 2026"
JX = 1720.0                                                # the joint between the two boxes, from the inside of the tee end
INSET = 2.0                                                # each board stands this far inside the track's wall, so no end of a lip faces the ball (Claude, 30 Dec)
MOUTH = (N.MOUTH_Y[0] - INSET, N.MOUTH_Y[1] + INSET)       # 118 and 12 left of the middle
TEE = (300.0, 60.0)
R = L.BALL / 2
RED, ROAD, WOOD, FUN = (207, 62, 67), (112, 116, 124), (172, 177, 181), (246, 178, 60)
PDF_RED, PDF_FUN = "#e9a5a8", "#f9cf86"


def c(mm):
    return f"{mm / 10:.1f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------ the parts, as solids: x from the inside of the tee end, y to the left, z from the floor
def boards(mouth=MOUTH):
    """The two funnel boards as cut, standing on the road: thin end at the side board, square end at the mouth."""
    out = []
    for n, y0, y1, s in ((5, 300, mouth[0], 1), (6, -300, mouth[1], -1)):
        a, b = np.array([N.FUNNEL_X, y0], float), np.array([N.MOUTH_X, y1], float)
        d = (b - a) / np.linalg.norm(b - a)
        a = b - d * BY[n][3]                                                       # the board is as long as it was cut
        o = np.array([-d[1], d[0]]) * s
        back = T / math.tan(math.atan2(abs(y1 - y0), N.MOUTH_X - N.FUNNEL_X))
        out.append([a, b, b + o * T, a + d * back + o * T])
    return out


def loop_parts():
    e, mid = L.P["phi"], (L.P["phi"] + 180) / 2
    B, Q1 = L.base_half(), L.arc(e, mid, ("plug", "socket"))
    Q2, Q3 = L.arc(mid, 180, ("plug", "plug")), L.arc(mid, 180, ("plug", "socket"))
    return [("base", B), ("1", Q1), ("2", Q2), ("3", L.turned(Q3)), ("4", L.turned(Q1)), ("base", L.turned(B))]


def road(open_=True):
    b = pk.box(700, 2500, -300, 300, DECK - T, DECK)
    return b - pk.box(JX - 230 - 37, JX + 230 + 37, -135, 135, 0, 400) if open_ else b


def strips():
    return [pk.box(x, x + 37, -135, 135, DECK - T, DECK) for x in (JX - 267, JX + 230)]


def upright(p):
    return pk.prism(L.ccw(p), DECK, DECK + 100)


def check(parts):
    whole = pk.union([m for _, m in parts]).translate((JX, 0, DECK))
    for p in boards():
        v = (upright(p) ^ whole).volume()
        assert v < 1, f"a funnel board touches the loop ({v:.0f} mm3)"
        assert max(q[1] for q in p) < 303 and min(q[1] for q in p) > -303, "a board doesn't fit between the sides"
    walls = pk.union([upright(p) for p in boards()] + [whole])
    for y in np.linspace(MOUTH[1] + R + 0.2, MOUTH[0] - R - 0.2, 9):                # a ball anywhere in the mouth, straight on into the loop
        for x in np.arange(N.MOUTH_X - 60, JX - 205, 3):                            # further in, the track narrows on purpose and steers the ball to its middle
            hit = (mf.Manifold.sphere(R, 48).translate((float(x), float(y), DECK + R + 0.5)) ^ walls).volume()
            assert hit < 1, f"the ball hits an edge at {x:.0f}, {y:.0f}: {hit:.1f} mm3"
    wide = pk.union([upright(p) for p in boards((N.MOUTH_Y[0] + 2, N.MOUTH_Y[1] - 2))] + [whole])        # and the mistake: boards 2 too wide
    y = N.MOUTH_Y[0] + 2 - R - 0.2
    caught = max((mf.Manifold.sphere(R, 48).translate((float(x), y, DECK + R + 0.5)) ^ wide).volume() for x in np.arange(N.MOUTH_X, JX - 200, 2))
    assert caught > 1, "a mouth that's too wide should catch the ball"
    aim = math.degrees(math.atan(((MOUTH[0] - MOUTH[1]) / 2 - R) / (N.MOUTH_X - TEE[0])))
    print(f"mouth {MOUTH[0] - MOUTH[1]:.0f} wide; straight in from the tee: within {(MOUTH[0] - MOUTH[1]) / 2 - R:.0f} mm, {aim:.1f} deg either side")
    return aim


# ------------------------------------------------------------------ pictures
def render(S, *a, **view):
    """The renderer is slow on long thin triangles: cut them up first."""
    return pk.render([(m.refine_to_length(24.0), rgb) for m, rgb in S], *a, **view)


def at(m, dz=0.0, dx=0.0):
    return m.translate((JX + dx, 0, DECK + dz))


def balls(*pts):
    return [(mf.Manifold.sphere(R, 48).translate((float(x), float(y), float(z))), (250, 250, 250)) for x, y, z in pts]


def picture_all(parts):
    sides = [pk.box(700, 2500, -312, -300, 0, 265), pk.box(700, 2500, 300, 312, DECK, 200)]
    S = [(road(), ROAD), (sides[0], WOOD), (sides[1], WOOD)] + [(m, (92, 96, 104)) for m in strips()]
    S += [(upright(p), FUN) for p in boards()]
    S += [(at(m), RED if i % 2 == 0 else (182, 52, 56)) for i, (_, m) in enumerate(parts)]
    return render(S + balls((930, 62, DECK + R), (2200, -65, DECK + R)), az=68, el=30, H=820)


def picture_apart(parts):
    """The six pieces pulled apart, each with its number: a wrong quarter clicks into the base too, and doesn't come out again."""
    move, (az, el, H) = ((60, 0, -60), (120, 0, 0), (60, 0, 90), (-60, 0, 90), (-120, 0, 0), (-60, 0, -60)), (40, 14, 700)
    S = [(m.translate(t), RED if i % 2 == 0 else (182, 52, 56)) for i, ((_, m), t) in enumerate(zip(parts, move))]
    im = render(S, az, el, H=H)
    a, e = math.radians(az), math.radians(el)                                      # the same view as pk.render, to find where each number goes
    V = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]]) @ np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    pts = np.concatenate([pk.arrays(m)[0] for m, _ in S]) @ V.T
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    k, mid = (H - 24) / (hi[2] - lo[2]), (lo + hi) / 2
    out = ""
    where = [(165, -100, 8), *(L.at(p, 0, 0) for p in (67.5, 142.5, 217.5, 292.5)), (-165, 100, 8)]
    for name, q, t in zip(("B", "1", "2", "3", "4", "B"), where, move):
        v = V @ (np.asarray(q, float) + t)
        out += f'<span style="left:{100 * (im.width / 2 + (v[0] - mid[0]) * k) / im.width:.1f}%;top:{100 * (H / 2 - (v[2] - mid[2]) * k) / H:.1f}%">{name}</span>'
    return im, out


# ------------------------------------------------------------------ drawings, to scale
def plan():
    """The funnel and the loop from above, with every size measured from the joint and from the left side board."""
    d = G.Dr(960, -362, 2050, 368, 7.5)
    d.rect(970, -312, 1070, 624, fill="#c3c7cb", w=0)
    d.rect(970, -300, 1070, 600, fill="#dadcdf", w=0.2)
    for y in (300, -312):
        d.rect(970, y, 1070, 12, fill="#acb1b5", w=0.25)
    for x in (JX - 267, JX + 230):
        d.rect(x, -135, 37, 270, fill="#b9bdc2", w=0.25)
    d.rect(JX - 229, -134, 458, 268, fill=PDF_RED, line="#b3261e", w=0.3)
    for y0, x0, x1 in ((10, JX - 229, JX), (-120, JX, JX + 229)):                   # the two lanes: in on the left, out on the right
        d.rect(x0, y0, x1 - x0, 110, fill="#f8dcdd", line="#b3261e", w=0.2)
    d.text(JX - 112, 62, "in →", 3.4, True, col="#7a1c1c"), d.text(JX + 112, -66, "out →", 3.4, True, col="#7a1c1c")
    d.text(JX + 112, 66, "loop's base", 3, col="#7a1c1c")
    d.text(JX - 248, -60, "strip 9", 2.7, turn=-90)
    d.poly([(JX, -325), (JX, 332)], line="#1d2126", w=0.35, dash="1.6 1", close=False)
    d.text(JX, 352, "the joint", 3.1, True)
    b5, b6 = boards()
    for p, n in ((b5, "5"), (b6, "6")):
        d.poly([tuple(q) for q in p], fill=PDF_FUN, w=0.35)
    d.text(1262, 252, "5", 5, True), d.text(1262, -190, "6", 5, True)
    d.poly([(985, 65), (JX - 160, 65)], line="#2f6fa8", w=0.45, dash="1 1.2", close=False)
    d.circle(1060, 65, R, w=0.35)
    d.text(1080, 105, "ball, from the tee", 2.9, at="middle", col="#2f6fa8")
    d.dim(N.FUNNEL_X, 300, JX, 300, c(JX - N.FUNNEL_X), off=4.6)
    d.dim(N.MOUTH_X, -300, JX, -300, c(JX - N.MOUTH_X), off=-4.6)
    x = N.MOUTH_X - 60
    d.dim(x, MOUTH[0], x, 300, c(300 - MOUTH[0]), off=0.01)
    d.dim(x, -300, x, MOUTH[1], c(300 + MOUTH[1]), off=0.01)
    d.dim(x, MOUTH[1], x, MOUTH[0], c(MOUTH[0] - MOUTH[1]), off=0.01, col="#b3261e")
    d.text(2020, 270, "left side board", 2.8, at="end", col="#5a6067"), d.text(2020, -272, "right side board", 2.8, at="end", col="#5a6067")
    return d.svg()


def corner(good):
    """The left corner of the mouth, close up: the ball meets the board first, never the end of the loop's lip."""
    y = N.MOUTH_Y[0] + (-INSET if good else INSET)
    d = G.Dr(1446, 62, 1520, 142, 1.75)
    d.rect(1444, 60, 78, 82, fill="#eceef0", w=0)
    d.rect(1491, 60, 31, 60, fill="#f8dcdd", w=0)
    d.rect(1491, 120, 31, 14, fill=PDF_RED, line="#b3261e", w=0.3)
    p = boards((y, 12.0))[0]
    a, b, bo, _ = p
    u = (b - a) / np.linalg.norm(b - a)
    d.poly([tuple(b - u * 34), tuple(b), tuple(bo), tuple(bo - u * 30)], fill=PDF_FUN, w=0.35)
    d.circle(1489 if good else 1491 - math.sqrt(R * R - (R - INSET) ** 2), y - R, R, w=0.4)       # rolling along the board's line: past the lip, or into its corner
    d.text(1507, 127, "lip", 2.6, col="#7a1c1c")
    d.text(1489 if good else 1482, y - R, "ball", 2.8)
    if not good:
        d.circle(1491, 120, 2.6, fill="none", line="#c4161c", w=0.7)
    return d.svg()


def board_drawing():
    d = G.Dr(-125, -34, 590, 136, 7.6)
    for n, y in ((5, 78), (6, 0)):
        ln = BY[n][3]
        back = N.funnel()[1][n - 5][1]
        d.poly([(0, y), (ln, y), (ln, y + T), (back, y + T)], fill=PDF_FUN, w=0.3)
        d.text(ln / 2, y + 30, f"{n}, {'left' if n == 5 else 'right'}: from above, {c(100)} high", 3, True)
        d.dim(0, y, ln, y, c(ln), off=-3.6)
        d.text(-6, y + 6, "side board", 2.6, at="end", col="#5a6067"), d.text(ln + 6, y + 6, "loop", 2.6, at="start", col="#5a6067")
    return d.svg()


def opening():
    d = G.Dr(1335, -305, 2110, 305, 9.7)
    d.rect(1340, -300, 760, 600, fill="#dadcdf", w=0.25)
    for x in (JX - N.JOINT[0] - 270, JX + N.JOINT[1]):
        d.rect(x, -165, 270, 330, fill="none", line="#8a6d3b", w=0.5, dash="1.6 1")
    d.rect(JX - 267, -135, 534, 270, fill="#fff", w=0.3)
    for y in (-135, 114.5):
        d.rect(JX - 267, y, 534, 20.5, fill="#f2b8b5", line="#b3261e", w=0.3)
    for x in (JX - 267, JX + 230):
        d.rect(x, -135, 37, 270, fill="#8d9299", w=0.3)
        d.text(x + 18, 0, "9", 4, True, col="#fff")
    d.poly([(JX, -300), (JX, 300)], line="#1d2126", w=0.3, dash="1.4 1", close=False)
    d.text(JX, 85, "saw off the red", 2.9, True, col="#b3261e")
    d.text(JX, -80, "dashed: stools, under", 2.7, col="#8a6d3b")
    d.dim(JX - 230, 0, JX + 230, 0, "46", off=0.01)
    d.dim(2060, -135, 2060, 135, "27", off=0.01), d.dim(2060, 135, 2060, 300, "16.5", off=0.01), d.dim(2060, -300, 2060, -135, "16.5", off=0.01)
    return d.svg()


def section():
    """Cut along the road: the base sits on two stools, and the stools on the floor."""
    return N.opening_section(7.4).replace(">153<", ">15.3<")


# ------------------------------------------------------------------ the pages
CSS = """<style>
.st{display:flex;gap:2.6mm;margin-bottom:2.1mm}.st b.n{font:800 16pt/1.02 "Inter Display",Inter;width:7.4mm;flex:none}.st p{font-size:10.8pt;line-height:1.33}
.kit td{font-size:10.4pt;padding:.95mm 1.4mm;line-height:1.22;vertical-align:middle}.kit td.k{width:10.5mm;white-space:nowrap;text-align:center;font-weight:800;border:.3mm solid #1d2126}
.ok{color:#1c7a3d}.no{color:#c4161c}h3{margin:3.5mm 0 1.6mm}
.nm{position:relative}.nm span{position:absolute;transform:translate(-50%,-50%);width:6mm;height:6mm;border-radius:50%;border:.3mm solid #1d2126;background:#fff;font:800 11pt/5.4mm Inter;text-align:center}
</style>"""


def steps(first, *items):
    return "".join(f'<div class="st"><b class="n">{first + i}</b><p>{s}</p></div>' for i, s in enumerate(items))


def kit(rows):
    return '<table class="kit">' + "".join(f'<tr><td class="k" style="background:{bg}">{k}</td><td>{a}</td><td class="s">{b}</td><td class="n">{q}</td></tr>' for k, a, b, q, bg in rows) + "</table>"


def pictures(parts):
    """Both pictures at once: each takes about 10 seconds."""
    with ThreadPoolExecutor(2) as pool:
        return [j.result() for j in (pool.submit(picture_all, parts), pool.submit(picture_apart, parts))]


def pages(parts, aim):
    im, top = N.img, N.top
    whole, (apart, numbers) = pictures(parts)
    fun, sto, dk = PDF_FUN, "#ecd9b0", "#b9bdc2"
    P = [f"""{CSS}{top("Hole 3", "the loop and its funnel", "all in cm")}
{im(whole, 126)}<p class="cap">Seen from the tee side. In on the left, round, out on the right</p>
<div class="row" style="margin-top:3mm"><div style="flex:1.12"><h3>The parts</h3>{kit([
        ("B", "Loop: base halves, red PLA<br><small>two of the same print, plate 1</small>", "22.9 × 26.8", "× 2", PDF_RED),
        ("1–4", "Loop: ring quarters, red PETG<br><small>plate 2 = 1 and 2, plate 3 = 3 and 4</small>", "ring 42 inside", "× 4", PDF_RED),
        ("8", "Stool under the loop<br><small>made of 8, 25 and 26</small>", "33 × 27, 15.3 high", "× 2", sto),
        ("9", "End strip, trimmed to the gap", "27 × 4", "× 2", dk),
        ("5", "Funnel board, left", "46.6 × 10", "× 1", fun),
        ("6", "Funnel board, right", "53 × 10", "× 1", fun)])}</div>
<div style="flex:1"><h3>Have ready</h3><ul style="font-size:10.8pt;line-height:1.35">
<li>Saw, sandpaper, straight edge, tape measure, pencil</li><li>4 × 20 mm wood screws, about 20</li><li>Gel superglue</li><li>4 small steel angle brackets, with screws <b>1.2 or shorter</b></li><li>Thin card, to raise the base if it's low</li><li>Strong tape, 20 balls</li></ul>
<h3>Order</h3><p style="font-size:10.8pt;line-height:1.4"><b>1–4</b> loop on the floor · <b>5–8</b> stools and opening · <b>9–10</b> loop in · <b>11–13</b> funnel · <b>14</b> test. Only then brackets, and last the glue.</p></div></div>
<div class="box warn" style="margin-top:4mm"><h3>Printing decides the day</h3><p style="font-size:10.8pt">Test bits 0a and 0b first (0.8 h each), then plate 1 <b>twice</b> (5.3 h each), plates 2 and 3 (7.1 h each). <b>One printer: about 26 h. Two: about 15 h</b> (base on one, ring on the other). <b>Four: about 8 h.</b> Doors open Thursday 5:30 pm; with 3 h to build and test, two printers must start by about <b>11:30 pm on Wednesday</b>, and one is too late unless it's already running. Estimates for a 0.6 nozzle; a 0.4 takes about 1.6 times as long. Steps 5–8, 11 and 12 don't have to wait for the loop.</p></div>"""]
    P.append(f"""{top("Loop", "click it, then set it in", "all in cm")}
<div class="row"><div style="width:62mm"><div class="nm">{im(apart, 60)}{numbers}</div><p class="cap">Seen from the right-hand side. The tee is to the left</p></div><div style="flex:1">{steps(1,
        "<b>Write its number on each part</b> as it comes off the plate (Bambu Studio lists the names). 1 and 4 are the same part. 2 has clips at both ends. The one left is 3. <b>A wrong quarter clicks into the base too, and doesn't come out again.</b>",
        "<b>Clean the sockets, then click the two sides.</b> 1 down into a base half, 2 onto 1. 4 into the other half, 3 onto 4. Each ring joint's barbs show in its windows.",
        "<b>Join them on a flat floor.</b> Push the halves together along the road: base and top click at once. No glue.",
        "<b>Fingertip along the track:</b> sand anything that sticks <b>up</b> (small dips are meant). <b>Test on the floor:</b> in on the left, out on the right, 10 soft, 10 firm, 10 hard. It needs a firm putt (simulated: 3 m/s).")}</div></div>
<p style="font-size:10.4pt;color:#5a6067;margin:1mm 0 2mm"><b>5 to 8 are on the woodworker's sheet too</b> (page 4 of theirs): look first at what's done.</p>
<div class="row"><div style="flex:1">{steps(5,
        "<b>Widen the opening to 27.</b> Saw about 2 off each long side, until 16.5 of road is left on each side. Only the road board, 1.2 deep.",
        "<b>The boards at the joint</b> must end 1.2 below the top of the road. Higher? Plane them.",
        "<b>Stools on the floor, boxes lowered over them,</b> tight to the joint boards. Push the boxes shut. From above, three 4 × 20 mm screws into each side of each stool, 1.5 from the opening's edge. Sink the heads.",
        "<b>Strip 9 into each end,</b> cut (to about 3.7) so that <b>23 stays open on each side of the joint.</b> Two screws into the stool, heads sunk. <b>Flush with the road:</b> the ball rolls over it.")}</div>
<div style="width:81mm">{opening()}<p class="cap">The opening from above. Its size now is read off a photo: measure it</p></div></div>
{steps(9, "<b>Set the loop in,</b> holding it by the base. Either way round is right: turned half round, it's the same. Lay a straight edge along the way in, from the road to the joint: all level, never higher than the road. The base is a hair thinner than the road, so expect thin card under it.",
        "<b>Leave it loose for now. Glue comes last,</b> after the test in step 14, and only where the hole will be played: glued, it ties the two boxes together. Then: lift it out, sand the stool tops, gel superglue under the four outer corners (and on both sides of any card), press for a minute. Keep glue 4 away from the middle joint, where the clips are.")}
<div style="margin-top:1mm">{section()}</div><p class="cap">Cut along the road: the weight goes straight to the floor</p>""")
    P.append(f"""{top("Funnel", "two boards, set to the real loop", "all in cm")}
{plan()}<p class="cap">Tee to the left. <b>Box stood up on its joint edge? Then the gap is on the right as you face it</b></p>
<div class="row" style="margin-top:2mm"><div style="flex:1">{steps(11,
        f"<b>Mark the side boards</b> {c(JX - N.FUNNEL_X)} before the joint, both sides (about {c(N.FUNNEL_X)} from the inside of the tee end). Mark the road {c(JX - N.MOUTH_X)} before the joint: {c(300 - MOUTH[0])} from the left side board, {c(300 + MOUTH[1])} from the right.",
        "<b>Stand 5 on the left, 6 on the right.</b> Thin end against the side board, square end at the road mark, longer face to the ball.",
        f"<b>Now trust the loop, not the marks.</b> Lay a ruler along the <b>top edge</b> of each wall of its way in. Each board ends <b>{c(INSET)} inside</b> that wall: a mouth of {c(MOUTH[0] - MOUTH[1])}, never wider than the track's 11. Too long? Trim the square end.")}</div>
<div style="width:89mm"><div class="row" style="gap:3mm"><div>{corner(True)}<p class="cap ok"><b>Right:</b> the board covers the lip</p></div><div>{corner(False)}<p class="cap no"><b>Wrong:</b> the ball hits the lip's end</p></div></div></div></div>
{steps(14, f"<b>Tape the boards from behind and test:</b> 20 balls, tee 30 along and <b>6 left of the middle</b>, in line with the loop's way in. Only a putt within about {aim:.1f}° goes in without touching a board. Balls that hit a board and come back are normal. Balls that click or veer at the mouth are not: move or sand that end.",
        "<b>Then fix them:</b> two small angle brackets behind each board, on the side the ball never touches: one about 8 from the loop end, one about 12 from the thin end. Never into strip 9 or the loop. Screws 1.2 or shorter, or they come through.")}
<div class="row c" style="margin-top:1mm"><div style="flex:none;width:94mm">{board_drawing()}<p class="cap">Thin ends planed back 2.9 on 5, 1.7 on 6</p></div>
<div style="flex:1;margin-top:0" class="box"><h3>If the loop isn't ready</h3><p style="font-size:10.4pt;line-height:1.32">Claude's idea. Cut now: a 1.2 board, <b>26.8 × 45.8.</b> It drops into the opening, two 4 × 20 mm screws into each stool, heads sunk. Funnel by the marks in step 11: a straight putt through it, past the taxis.</p></div></div>""")
    return P


def main():
    N.check()
    parts = loop_parts()
    aim = check(parts)
    sys.exit(N.write(pages(parts, aim), f"hole 3, loop and funnel · {ISSUE} · cm", "Mini golf: hole 3, loop and funnel", OUT))


if __name__ == "__main__":
    main()
