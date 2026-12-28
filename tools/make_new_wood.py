#!/usr/bin/env python3
"""The last wood (team, 28 Dec): only the pieces of the final plan that aren't built yet, for the woodworker to cut and paint. Sizes in mm.

Usage:  python3 tools/make_new_wood.py                                   needs manifold3d (tools/requirements-3d.txt), node and Playwright's Chromium
        python3 tools/make_new_wood.py --to "NAME" --out FOLDER          a copy with a name on the front, for handing over. Keep it out of the repo
Writes: for-the-carpenter/new-wood/MiniGolf-Cut-List.pdf      the one to hand over: 7 pages, measurements only (team, 28 Dec)
        holes/08-midnight-pinball/middle-box.png               page 6 as a picture: hole 8's middle box (team, 28 Dec)
        holes/03-loop/how-the-loop-is-held.png                page 7 as a picture: the stools under the loop (team, 28 Dec)
        for-the-carpenter/new-wood/MiniGolf-New-Wood.pdf      the same pieces with how they go together: 10 pages, for the team
        docs/MiniGolf-Whats-Left.pdf                          the team's list, in cm: wood, prints, shopping, jobs

The loop and hole 8's cylinders are 3D printed, not wood (team, 28 Dec), so neither is here. Pieces are numbered, because the frames use letters.
Every size is in PARTS; the script fails if a piece doesn't fit its sheet, or bumps into the frames as they stand in the 28 Dec photos.
"""
import base64, io, math, os, subprocess, sys, tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_skeleton_model as M      # noqa: E402
import make_skeleton_pack as K       # noqa: E402
import paint                         # noqa: E402
import wood_pages as G               # noqa: E402
import wood_parts as W               # noqa: E402

G.UNIT, G.PLAIN = "mm", True
ROOT = os.path.dirname(HERE)
T, DECK, P8 = M.T, M.DECK, W.P8
ISSUE = "28 Dec 2026, issue 3"
TAN22 = math.tan(math.radians(22.5))

# ------------------------------------------------------------------ hole 1: the island's skirt
SKIRT_H = 160                                              # the island's top is 165 up; the 5 left at the floor is for the mat and an uneven floor
LONG, CORNER = 600.0, 300 * math.sqrt(2)                   # the island's sides
LONG_OUT, CORNER_OUT = LONG + 2 * T * TAN22, CORNER + 2 * T * TAN22      # their outside faces, both ends sawn at 22.5 deg
RAMP_OUT = CORNER - T + T * TAN22                          # beside the ramp: square at that end, 12 short, so it clears the ramp's side board
BRACE = (170, 100)                                         # from the skirt back to the island's frame
# ------------------------------------------------------------------ hole 3: the funnel, and the loop's opening
MOUTH_X, MOUTH_Y = 1480.0, (120.0, 10.0)                   # the printed loop's way in: 240 before the joint, clear of its base, 10 to 120 left of the middle
FUNNEL_X = 1050.0
OPEN = (460, 270)                                          # what the printed base needs: along the road, across it
SEEN = (540, 230)                                          # what the photo shows, about: the two halves were cut the other way round
STRIP = (270, 40)
# Two stools stand on the floor and carry the loop (team, 28 Dec: the loop isn't stable). Read off the team's photo from above: each half of the
# opening is 229 across and 264 to 269 along, the boards at the joint reach 23 back on the tee side and 12 on the cup side, and nothing else is under it.
TRAY, STOOL_H = (330, 270), M.LEG                          # a stool's top; its height: from the floor to the underside of the road
JOINT = (23, 12)                                           # where the boards at the joint end, on the tee side and on the cup side
# ------------------------------------------------------------------ hole 7
SUPPORTS = (1000, 1600, 2200)                              # middles; the full-width cross pieces already stand at 600 and 1200 along the bridge

PARTS = [  # number: hole, what, long, wide, how many, thickness, paint, note
    (1, 1, "Skirt, long side", round(LONG_OUT), SKIRT_H, 3, 12, "brown", "both ends 22.5°"),
    (2, 1, "Skirt, corner", round(CORNER_OUT), SKIRT_H, 2, 12, "brown", "both ends 22.5°"),
    (3, 1, "Skirt, corner by the ramp", round(RAMP_OUT), SKIRT_H, 2, 12, "brown", "one end 22.5°"),
    (4, 1, "Brace behind the skirt", *BRACE, 6, 12, None, ""),
    (5, 3, "Funnel board, left", 466, 100, 1, 12, "lightgrey", "one end tapered"),
    (6, 3, "Funnel board, right", 530, 100, 1, 12, "lightgrey", "one end tapered"),
    (7, 3, "Taxi half", 300, 100, 4, 12, "yellow", "taxi shape"),
    (8, 3, "Stool top, under the loop", *TRAY, 2, 12, None, ""),
    (9, 3, "End strip", *STRIP, 2, 12, "darkgrey", "trim to fit"),
    (10, 6, "Back panel", 600, 130, 1, 12, "brown", ""),
    (11, 6, "Stop board", 210, 120, 1, 12, "brown", ""),
    (12, 7, "Tower leg, half", M.LEG_L, M.LEG_W, 8, 12, "red", "glue in pairs"),
    (13, 7, "Tower bar", 200, 40, 6, 12, "red", ""),
    (14, 7, "Bridge support", 200, 153, 3, 12, "red", "check the height"),
    (15, 8, "Ramp rib", 560, 47, 3, 12, "blue", "straight cuts"),
    (16, 8, "Ramp block", 102, 30, 4, 12, None, ""),
    (17, 8, "Ramp cleat", 100, 30, 2, 12, None, ""),
    (18, 8, "Ramp top", 612, 240, 1, 3, "blue", "grain ACROSS. Cut 1 spare"),
    (19, 8, "Wedge board, long", 129, 68, 4, 12, "yellow", ""),
    (20, 8, "Wedge board, short", 117, 68, 4, 12, "yellow", ""),
    (21, 8, "Wedge lid", 142, 142, 2, 12, "yellow", "1 cut makes 2"),
]
MID = [                                                    # hole 8's middle box (team, 28 Dec): its own sheet
    (22, 8, "Deck", 1200, 800, 1, 12, "lightgrey", ""),
    (23, 8, "Side board", 1200, 265, 2, 12, "blue", ""),
    (24, 8, "Cross piece", 800, 153, 3, 12, None, ""),
]
STOOL = [
    (25, 3, "Stool leg", TRAY[0], STOOL_H - T, 4, 12, None, "check the height"),
    (26, 3, "Stool middle", TRAY[1] - 2 * T, STOOL_H - T, 2, 12, None, "check the height"),
]
MID_SHEET = [(22, 0, 0, 1200, 800), (23, 0, 804, 1200, 265), (23, 1204, 0, 1200, 265), (24, 1204, 269, 800, 153), (24, 1204, 426, 800, 153), (24, 1204, 583, 800, 153),
             (25, 1204, 740, 330, 141), (25, 1538, 740, 330, 141), (25, 1872, 740, 330, 141), (25, 1204, 885, 330, 141), (26, 1538, 885, 246, 141), (26, 1788, 885, 246, 141)]
BY = {p[0]: p for p in PARTS + MID + STOOL}
GAP = 4                                                    # between pieces: a 3 mm saw cut and a little


def layout():
    """Strips a table or track saw can rip, top to bottom: [(strip height, [(number, x, y, along x, along y)])]."""
    row = lambda x, y, *ps: [(n, x + sum(q[1] + GAP for q in ps[:i]), y, w, h) for i, (n, w, h) in enumerate(ps)]
    a, b, c = BY[1][3], BY[2][3], BY[3][3]
    out, y = [], 0

    def strip(h, items):
        nonlocal y
        out.append((y, h, [(n, x, y + dy, w, q) for n, x, dy, w, q in items]))
        y += h + GAP
    strip(160, row(0, 0, (1, a, 160), (1, a, 160), (1, a, 160), (2, b, 160)))
    strip(160, row(0, 0, (2, b, 160), (3, c, 160), (3, c, 160), (14, 200, 153), (14, 200, 153), (14, 200, 153), (11, 210, 120), (21, 142, 142)))
    x = 2 * (TRAY[0] + GAP)
    strip(292, row(0, 0, (8, *TRAY), (8, *TRAY)) + row(x, 0, *[(7, 300, 100)] * 4, (6, 530, 100)) + row(x, 104, (5, 466, 100), *[(4, *BRACE)] * 6) +
          row(x, 208, (9, *STRIP), (9, *STRIP), (13, 200, 40), (13, 200, 40)) + row(x, 252, *[(13, 200, 40)] * 4))
    for n in (3, 3, 2):
        strip(M.LEG_W, row(0, 0, *[(12, M.LEG_L, M.LEG_W)] * n))
    strip(47, row(0, 0, *[(15, 560, 47)] * 3, *[(16, 102, 30)] * 4, *[(17, 100, 30)] * 2))
    strip(142, row(0, 0, (10, 600, 130)) + row(604, 0, *[(19, 129, 68)] * 4) + row(604, 72, *[(20, 117, 68)] * 4) + row(604 + 4 * 133, 0, (21, 142, 142)))
    return out, 1220 - y


THIN = [(18, 0, 0, 240, 612), (18, 244, 0, 240, 612)]      # on the 3 mm piece, its grain running along x


# ================================================================== the frames as they stand, and the new pieces in place
def built7():
    """Hole 7 as it was built: the 23 Dec frame, with low side boards and full-width cross pieces beside and under the bridge (28 Dec photo)."""
    h, w = 7, 800
    P = M.std(h, "Tee box", 0, 700, w, (0, 688), (), side_name="Tee side board", deck_name="Tee deck") + [M.end(h, "Tee box", 0, w, True)]
    b = M.std(h, "Bridge box", 700, 1800, w, (0, 594, 1194, 1788), H=200, side_name="Long side board")
    P += [M.Piece(h, "Bridge box", "Bridge", 1800, 200, (700, -100, M.LEG), M.X, M.Y)] + b[1:]
    P += M.std(h, "Goal box", 2500, 1100, w, (0, 394, 1088), [M.hole_(550, 400)], side_name="Goal side board", deck_name="Goal deck")
    return P + [M.end(h, "Goal box", 3600, w, False)]


def built(h):
    if h == 7:
        return built7()
    if h == 8:
        return W.frame8()
    new = {3: ("Taxi half",), 6: ("Exit board", "Stop board")}.get(h, ())
    return [p for p in M.HOLES[h]() if p.kind not in new]


def prism(poly, z, height, n, rgb):
    """An upright board drawn from above: its outline on the floor, pushed up."""
    p = np.asarray(poly, float)
    if np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) < 0:
        p = p[::-1]
    s = K.Solid([tuple(q) for q in p], (0, 0, z), M.X, M.Y, M.Z, height, rgb=rgb, letter=str(n))
    s.n, s.top = n, s.o[2] + height
    return s


def upright(x0, y0, x1, y1, t, z, height, n):
    """An upright board from (x0, y0) to (x1, y1), t thick to its left."""
    d = np.array([x1 - x0, y1 - y0], float)
    d /= np.linalg.norm(d)
    v = np.array([-d[1], d[0]]) * t
    a, b = np.array([x0, y0], float), np.array([x1, y1], float)
    return prism([a, b, b + v, a + v], z, height, n, col(n))


def col(n):
    return paint.rgb(BY[n][7] or "wood")


OCT = [(2250, -300), (2550, -600), (3150, -600), (3450, -300), (3450, 300), (3150, 600), (2550, 600), (2250, 300)]


def skirt(push=0.0):
    out = []
    for i, (a, b) in enumerate(zip(OCT, OCT[1:])):
        a, b = np.array(a, float), np.array(b, float)
        L = np.linalg.norm(b - a)
        d = (b - a) / L
        o = np.array([d[1], -d[0]])                        # outwards
        n = 1 if abs(L - LONG) < 1 else 3 if i in (0, 6) else 2
        s0, s1, u0, u1 = 0.0, L, -T * TAN22, L + T * TAN22 # inside face, outside face
        if i == 0:
            s0 = u0 = T
        if i == 6:
            s1 = u1 = L - T
        assert abs((u1 - u0) - BY[n][3]) < 0.6, (n, u1 - u0)
        out.append(prism([a + d * s0, a + d * s1, a + d * u1 + o * T, a + d * u0 + o * T] + o * push, 5, SKIRT_H, n, col(n)))
    for x in (2700, 3000):
        out += [upright(x, -600 - push * 0.5, x, -430 - push * 0.5, T, 50, 100, 4), upright(x, 430 + push * 0.5, x, 600 + push * 0.5, T, 50, 100, 4)]
    out += [upright(3280 + push * 0.5, y, 3450 + push * 0.5, y, T, 50, 100, 4) for y in (-160, 150)]
    return out


def funnel():
    out, size = [], []
    for n, y0, y1, s in ((5, 300, MOUTH_Y[0], 1), (6, -300, MOUTH_Y[1], -1)):
        a, b = np.array([FUNNEL_X, y0], float), np.array([MOUTH_X, y1])
        L = np.linalg.norm(b - a)
        d = (b - a) / L
        o = np.array([-d[1], d[0]]) * s                    # away from the ball
        back = T / math.tan(math.atan2(abs(y1 - y0), MOUTH_X - FUNNEL_X))      # the taper: how far back the rail end is planed
        out.append(prism([a, b, b + o * T, a + d * back + o * T], DECK, 100, n, col(n)))
        assert abs(BY[n][3] - L) < 0.5, (n, L)
        size.append((L, back))
    return out, size


def new_pieces(h):
    """The new boards in their places, as solids that carry their number."""
    def board(p, n):
        s = K.of_piece(p, rgb=col(n))
        s.letter, s.n = str(n), n
        return s
    if h == 1:
        return skirt()
    if h == 3:
        S = funnel()[0]
        S += [board(p, 7) for p in M.HOLES[3]() if p.kind == "Taxi half"]
        S += [prism([(x, -135), (x + 40, -135), (x + 40, 135), (x, 135)], DECK - T, T, 9, col(9)) for x in (1720 - 270, 1720 + 230)]
        return S + stools()
    if h == 6:
        return [board(p, {"Exit board": 10, "Stop board": 11}[p.kind]) for p in M.HOLES[6]() if p.kind in ("Exit board", "Stop board")]
    if h == 7:
        S = [board(p, 12 if "leg" in p.kind else 13) for p in M.HOLES[7]() if p.kind in ("Tower leg half", "Tower bar")]
        return S + [board(M.Piece(7, "Bridge", "Support", 200, M.LEG, (x - T / 2, -100, 0), M.Y, M.Z), 14) for x in SUPPORTS]
    S = ramp()
    for x, side in W.P8L["wedge"]:
        for k, m in W.wedge_parts(x, side).items():
            S.append(flat(m, {"lid": 21, "long board": 19, "short board": 20}[k]))
    return S


def stools(one=None):
    """The two stools, standing on the floor against the boards at the joint."""
    S, (w, ln) = [], TRAY
    for i, x in enumerate((1720 - JOINT[0] - ln, 1720 + JOINT[1])):
        if one is None or one == i:
            S.append(prism([(x, -w / 2), (x + ln, -w / 2), (x + ln, w / 2), (x, w / 2)], STOOL_H - T, T, 8, col(8)))
            S += [prism([(u, -w / 2), (u + T, -w / 2), (u + T, w / 2), (u, w / 2)], 0, STOOL_H - T, 25, col(25)) for u in (x, x + ln - T)]
            S.append(prism([(x + T, -T / 2), (x + ln - T, -T / 2), (x + ln - T, T / 2), (x + T, T / 2)], 0, STOOL_H - T, 26, col(26)))
    return S


def flat(m, n, move=(0, 0, 0)):
    """A straight-sided solid from wood_parts.py, as an outline pushed up."""
    b = m.bounding_box()
    p = np.array(m.slice((b[2] + b[5]) / 2).to_polygons()[0]) + np.array(move[:2])
    return prism(p, DECK + b[2] + move[2], b[5] - b[2], n, col(n))


def side_on(poly, y, t, n, move=(0, 0, 0)):
    """A board drawn from the side (x, z), t thick, its near face at y."""
    s = K.Solid([tuple(q) for q in poly], (move[0], y + t + move[1], DECK + move[2]), M.X, M.Z, (0, -1, 0), t, rgb=col(n), letter=str(n))
    s.n = n
    return s


def ramp(ex=0.0):
    x0, w, on = W.P8L["ramp"], P8["ramp"][2], (W.P8L["ramp"] - P8["ramp"][0], 0, 0)
    S = [side_on(W.rib_outline(), y, T, 15, (x0, ex * k, 0)) for k, y in zip((-1, 0, 1), (-w / 2, -T / 2, w / 2 - T))]
    parts = W.ramp_parts()
    S += [flat(m, 16, on) for k, m in parts.items() if "block" in k]
    if not ex:
        S += [flat(m, 17, on) for k, m in parts.items() if "cleat" in k]
    S.append(side_on(W.ramp_skin()[::-1] if area(W.ramp_skin()) < 0 else W.ramp_skin(), -w / 2, w, 18, (x0, 0, ex * 2.0)))
    return S


def area(p):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2


# ================================================================== checks
def solid(s):
    """An outline pushed along its normal, as a manifold."""
    import manifold3d as mf
    cs = mf.CrossSection([np.array(s.outline, float)] + [np.array(c, float) for c in s.cuts], mf.FillRule.EvenOdd)
    A = np.array([[s.U[i], s.V[i], s.N[i], s.o[i]] for i in range(3)], float)
    return cs.extrude(s.t).transform(A)


def check():
    W.check()
    strips, spare = layout()
    got, R = {}, []
    for y, h, items in strips:
        for n, x, yy, w, q in items:
            assert {w, q} == {BY[n][3], BY[n][4]} and x + w <= 2438 and yy + q <= y + h + 0.1, (n, x, yy, w, q)
            got[n] = got.get(n, 0) + 1
            R.append((n, x, yy, x + w, yy + q))
    assert got == {p[0]: p[5] for p in PARTS if p[6] == 12}, got
    for i, a in enumerate(R):
        for b in R[i + 1:]:
            assert a[1] >= b[3] + 3.9 or b[1] >= a[3] + 3.9 or a[2] >= b[4] + 3.9 or b[2] >= a[4] + 3.9, ("too close on the sheet", a, b)
    assert spare > 150
    for h in (1, 3, 6, 7, 8):                              # nothing new bumps into the frame, or into another new piece
        frame = [K.of_piece(p) for p in built(h)]
        if h == 3:                                         # the opening as it will be, and no cross pieces beside it (photo)
            for p, s in zip(built(3), frame):
                s.cuts = [M.cut_poly({**c, "a": 270, "b": 270, "u": 1585 if p.L > 1600 else 135}) if c["what"] == "loop notch" else M.cut_poly(c) for c in p.cuts]
            frame = [s for p, s in zip(built(3), frame) if not (p.kind == "Cross piece" and abs(p.o[0] - 1720) < 240)] + [plain([(a, -300), (b, -300), (b, 300), (a, 300)], 0, M.LEG, (1, 1, 1)) for a, b in ((1697, 1709), (1709, 1732))]
        new = new_pieces(h)
        F, N = [solid(s) for s in frame], [solid(s) for s in new]
        for i, m in enumerate(N):
            for j, f in enumerate(F):
                v = (m ^ f).volume()
                assert v < 400, (f"hole {h}: piece {new[i].n} runs into the frame", j, round(v))
            for j in range(i + 1, len(N)):
                v = (m ^ N[j]).volume()
                assert v < 400, (f"hole {h}: pieces {new[i].n} and {new[j].n} overlap", round(v))
    for i, a in enumerate(MID_SHEET):                      # the middle box: its sheet, and the same boards as the model's
        assert {a[3], a[4]} == {BY[a[0]][3], BY[a[0]][4]} and a[1] + a[3] <= 2438 and a[2] + a[4] <= 1218, a
        for b in MID_SHEET[i + 1:]:
            assert a[1] >= b[1] + b[3] + 3.9 or b[1] >= a[1] + a[3] + 3.9 or a[2] >= b[2] + b[4] + 3.9 or b[2] >= a[2] + a[4] + 3.9, (a, b)
    size = lambda L: sorted((max(p), min(p)) for p in L)
    assert size([(p.L, p.W) for p in W.frame8() if p.box == "Middle box"]) == size([(a[3], a[4]) for a in MID_SHEET if a[0] < 25]) and not M.check(8, W.frame8())
    count = {}
    for h in (1, 3, 6, 7, 8):
        for s in new_pieces(h):
            count[s.n] = count.get(s.n, 0) + 1
    want = {p[0]: p[5] * (2 if p[0] == 21 else 1) for p in PARTS + STOOL}
    assert count == want, (count, want)
    used = sum((r[3] - r[1]) * (r[4] - r[2]) for r in R) / (2440 * 1220)
    print(f"{sum(p[5] for p in PARTS)} pieces, one 12 mm sheet {used:.0%} used, {spare} mm spare along one side; nothing overlaps")


# ================================================================== pictures
def pale(rgb, k=0.62):
    return tuple(c + (1 - c) * k for c in rgb)


def picture(h, extra=(), drop=(), boxes=None, tag=None, **view):
    """The frame in pale paint, the new pieces in full colour with their numbers. tag(solid): whether this one gets its number."""
    S = []
    for p in built(h):
        if p.kind in drop or (boxes and p.box not in boxes):
            continue
        c = paint.on_wood(h, p)
        s = K.of_piece(p, rgb=pale(paint.rgb(c or "wood")))
        s.letter = None
        S.append(s)
    labels = view.pop("labels", True)
    new = view.pop("new", None) or new_pieces(h)
    for s in new:
        if tag and not tag(s):
            s.letter = None
    return K.render(S + list(extra) + new, only=True, labels=labels, **view)


def uri(im):
    b = io.BytesIO()
    im.convert("RGB").save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def img(im, mm):
    return f'<img src="{uri(im)}" style="width:{mm}mm;display:block;margin:0 auto">'


def plain(poly, z0, z1, rgb):
    s = prism(poly, z0, z1 - z0, 0, rgb)
    s.letter = None
    return s


def loop_ghost():
    red = pale(paint.rgb("red"), 0.45)
    ring = K.Solid(K.ngon(219, 48), (1720, 60, DECK + 212), M.X, M.Z, (0, -1, 0), 120, [K.ngon(211, 48)], red)
    ring.letter = None
    return [ring, plain([(1491, -134), (1949, -134), (1949, 134), (1491, 134)], DECK - T, DECK, red)]


# ================================================================== drawings to scale
def fillc(n, k=0.5):
    c = pale(col(n), k)
    return "#%02x%02x%02x" % tuple(round(255 * v) for v in c)


def dark(n):
    return "#1d2126"


def sheet_drawing():
    strips, spare = layout()
    d = G.Dr(-95, -100, 2450, 1290, 14.0)
    d.rect(0, 0, 2440, 1220, fill="#f6f4ef", w=0.45)
    for y, h, items in strips:
        for n, x, yy, w, q in items:
            d.rect(x, 1220 - yy - q, w, q, fill=fillc(n), w=0.25)
            cx, cy = x + w / 2, 1220 - yy - q / 2
            size = min(5, q / d.k * 0.62)
            if q >= 120 and w >= 200:
                d.text(cx, cy, str(n), 4.8, True, dy=-1.8)
                d.text(cx, cy, f"{w} × {q}", 2.7, dy=2.4)
            elif w >= 300:
                size = min(4.4, size)
                d.text(cx, cy, f"{n}", size, True, dx=-9 if w > 400 else -6.5)
                d.text(cx, cy, f"{w} × {q}", min(2.7, size), dx=5 if w > 400 else 2.6)
            else:
                d.text(cx, cy, str(n), size, True)
            if n == 21:
                d.poly([(x, 1220 - yy - q), (x + w, 1220 - yy)], line="#b3261e", w=0.35, close=False)
        d.text(-12, 1220 - y - h / 2, str(h), 2.9, True, at="end", col="#1b5fa8")
    d.text(1220, spare / 2, f"spare {spare - 1 - (spare - 1) % 5} × 2440: keep it for mistakes", 3.4, col="#6b7076")
    d.dim(0, 0, 2440, 0, "2440", off=-4)
    d.dim(2440, 1220, 2440, 0, "1220", off=0.01) if False else None
    return d.svg()


def thin_drawing():
    d = G.Dr(-20, -70, 520, 700, 9.0)
    for n, x, y, w, h in THIN:
        d.rect(x, 612 - y - h, w, h, fill=fillc(18) if x == 0 else "#fff", dash="" if x == 0 else "1.4 1", w=0.3)
        d.text(x + w / 2, 340, "18" if x == 0 else "spare", 4.6 if x == 0 else 3.4, True)
        G.grain(d, x + w / 2, 200, 170)
        d.text(x + w / 2, 235, "grain", 2.7, True, col="#b3261e")
    d.dim(0, 612, 240, 612, "240", off=4)
    d.dim(0, 0, 0, 612, "612", off=0.01) if False else None
    d.dim(488, 612, 488, 0, "612", off=2)
    return d.svg()


def bevel_drawing():
    """Two skirt boards meeting at a corner, from above."""
    d = G.Dr(-78, -46, 78, 34, 1.9)
    for s in (1, -1):
        a = math.radians(22.5)
        u, o = np.array([s * math.cos(a), -math.sin(a)]), np.array([s * math.sin(a), math.cos(a)])
        P = [np.zeros(2), u * 66, u * 66 + o * T, u * (-T * TAN22) + o * T]
        d.poly([tuple(q) for q in P], fill=fillc(1))
        d.poly([tuple(-o * 1.0), tuple(u * 66 - o * 1.0)], line="#8a6d3b", w=0.8, close=False)
    d.text(0, 25, "22.5° each", 3.4, True, col="#b3261e")
    d.text(0, -24, "island", 3.2, col="#8a6d3b")
    return d.svg()


def skirt_section():
    """The island's edge cut across: deck, skirt, brace, frame."""
    d = G.Dr(-92, -40, 300, 205, 5.7)
    d.poly([(-90, 0), (298, 0)], line="#1d2126", w=0.5, close=False)
    d.rect(0, 153, 290, 12, fill="#e8dcc8")
    d.rect(0, 165, 290, 14, fill="#a9cf97", w=0.2)
    d.rect(170, 0, 12, 153, fill="#e8dcc8")
    d.rect(-12, 5, 12, 160, fill=fillc(1, 0.3))
    d.rect(0, 50, 170, 100, fill=fillc(4))
    d.text(85, 100, "4", 6, True)
    d.text(-34, 70, "1 2 3", 3.8, True, turn=-90)
    d.text(240, 194, "grass", 3, col="#4F8737")
    d.text(236, 142, "island top", 3, col="#8a6d3b")
    d.text(196, 60, "frame", 3, col="#8a6d3b", at="start")
    d.dim(-12, 5, -12, 165, "160", off=10)
    d.dim(0, 50, 170, 50, "170", off=-3.2)
    for x, z in ((-12, 159), (-12, 120), (-12, 80)):
        d.poly([(x - 4, z), (x + 34, z)], line="#b3261e", w=0.5, close=False)
    d.text(-14, -22, "gap 5", 2.9, True, col="#1b5fa8")
    return d.svg()


def island_top(k=18.0):
    d = G.Dr(2130, -700, 3560, 640, k)
    d.poly([(2250, -312), (2150, -312), (2150, 312), (2250, 312)], fill="#eee7de", w=0.25)
    d.text(2200, 0, "ramp", 3.2, turn=-90, col="#8a6d3b")
    d.poly(OCT, fill="#e6f0e0", w=0.25)
    d.rect(2420, -430, 860, 860, fill="none", line="#8a6d3b", w=0.3, dash="1.4 1")
    for s in skirt():
        d.poly([tuple(q) for q in s.outline], fill=fillc(s.n, 0.15), w=0.25)
    for (a, b), n in zip(zip(OCT, OCT[1:]), (3, 1, 2, 1, 2, 1, 3)):
        a, b = np.array(a, float), np.array(b, float)
        v = (b - a) / np.linalg.norm(b - a)
        m = (a + b) / 2 + np.array([-v[1], v[0]]) * (62 if n == 1 else 52)
        d.circle(*m, 42, fill="#fff", w=0.3)
        d.text(*m, str(n), 3.8, True)
    d.text(2850, -120, "frame under the grass", 2.9, col="#8a6d3b")
    d.dim(2550, -612, 3150, -612, "600", off=-3.5)
    d.dim(3452, -300, 3152, -600, "424", off=3.5) if False else d.dim(3150, -612, 3462, -300, "424", off=-3.5)
    return d.svg()


def tower_front(k=10.4):
    d = G.Dr(-275, -116, 240, 790, k)
    d.poly([(-185, 0), (205, 0)], line="#1d2126", w=0.5, close=False)
    for s in (1, -1):
        for k in (0, 1):
            x = 100 + 12 * k if s > 0 else -112 - 12 * k
            d.rect(x, 0, 12, M.LEG_L, fill=fillc(12, 0.25), w=0.25)
    d.rect(-100, 0, 200, 153, fill=fillc(14, 0.45))
    d.rect(-100, 153, 200, 12, fill="#dfe2e4")
    d.text(0, 76, "14", 5, True)
    d.text(0, 184, "bridge", 3, col="#5a6067")
    for z in M.BARS:
        d.rect(-100, z, 200, 40, fill=fillc(13, 0.35))
        d.text(0, z + 20, "13", 4, True)
    d.text(150, 440, "12 + 12", 3.4, True, turn=-90)
    prev = 0
    for i, z in enumerate(M.BARS):
        d.dim(-124, 0, -124, z, str(z), off=2.8 + 4.2 * i)
    d.dim(124, M.LEG_L, 124, 0, str(M.LEG_L), off=9.5)
    d.dim(-100, 0, 100, 0, "200", off=-3.5)
    d.dim(-124, 0, 124, 0, "248", off=-8.2)
    return d.svg()


def bridge_side(k=15.2):
    d = G.Dr(545, -240, 2655, 765, k)
    d.poly([(560, 0), (2640, 0)], line="#1d2126", w=0.5, close=False)
    for x0, x1, s in ((560, 700, "tee"), (2500, 2640, "cup")):
        d.rect(x0, 0, x1 - x0, 265, fill="#c3cfe2", w=0.25)
        d.text((x0 + x1) / 2, 130, s, 3.2, col="#224b89")
    d.rect(700, 153, 1800, 12, fill="#dfe2e4", w=0.25)
    for x in (700, 1294, 1894, 2488):
        d.rect(x, 0, 12, 153, fill="#c3cfe2", w=0.25)
    for x in SUPPORTS:
        d.rect(x - 6, 0, 12, 153, fill=fillc(14, 0.1), w=0.25)
        d.dim(700, 0, x, 0, str(x - 700), off=-(3.5 + 4 * SUPPORTS.index(x)))
    for x in M.TOWERS:
        d.rect(x - 30, 0, 60, M.LEG_L, fill=fillc(12, 0.25), w=0.3)
        d.text(x, 460, "12", 4, True)
        for z in M.BARS:
            d.rect(x - 6, z, 12, 40, fill=fillc(13, 0.0), w=0.2)
    d.text(1600, 200, "14", 4, True)
    for x in (1300, 1900):
        d.text(x, 200, "there already", 2.8, col="#224b89")
    return d.svg()


def funnel_drawing():
    """Both boards from above, with the taper at the rail end."""
    size = funnel()[1]
    d = G.Dr(-35, -40, 575, 150, 3.45)
    for (L, back), n, y in zip(size, (5, 6), (85, 0)):
        d.text(-5, y + 5, "rail", 2.7, at="end", col="#5a6067"), d.text(L + 6, y + 5, "loop", 2.7, at="start", col="#5a6067"), d.text(L * 0.8, y - 7, "ball side", 2.7, col="#5a6067")
        d.poly([(0, y), (L, y), (L, y + T), (back, y + T)], fill=fillc(n, 0.1))
        d.text(L / 2, y + T + 11, f"{n}, from above. 100 high", 3.2, True)
        d.dim(0, y, L, y, f"{L:.0f}", off=-4)
        d.dim(0, y + T, back, y + T, f"{back:.0f}", off=3, side=1)
    return d.svg()


def road_plan():
    """Hole 3 from above: where the funnel, the loop and the taxis go, and the ball hole."""
    d = G.Dr(-70, -440, 3370, 640, 19.0)
    d.rect(-12, -312, 3324, 624, fill="#e7eaec", w=0.25)
    d.rect(0, -300, 3300, 600, fill="#c9ccd0", w=0.25)
    d.poly([(1720, -312), (1720, 312)], line="#1d2126", w=0.25, dash="1.4 1", close=False)
    d.rect(1491, -134, 458, 268, fill="#e9a5a8", line="#b3261e", w=0.3)
    d.text(1720, 0, "printed loop", 3.1, True, col="#7a1c1c")
    for s in funnel()[0]:
        d.poly([tuple(q) for q in s.outline], fill=fillc(5, 0.0), w=0.3)
    d.text(1190, 160, "5", 4.4, True)
    d.text(1190, -120, "6", 4.4, True)
    for x, y in M.TAXIS:
        d.rect(x, y, 24, 300, fill=fillc(7, 0.0), w=0.25)
        d.text(x + 70, y + 150, "7", 4.4, True)
    d.circle(3120, -170, 60, w=0.4, line="#b3261e")
    d.text(3120, -170, "120", 2.6, True, col="#b3261e")
    d.circle(300, 60, 21)
    d.text(300, 120, "tee", 2.9, col="#1d2126")
    d.dim(0, 300, FUNNEL_X, 300, f"{FUNNEL_X:.0f}", off=4)
    d.dim(MOUTH_X, 300, 1720, 300, f"{1720 - MOUTH_X:.0f}", off=4)
    d.dim(0, 300, M.TAXIS[0][0], 300, str(M.TAXIS[0][0]), off=9.5)
    d.dim(0, 300, M.TAXIS[1][0], 300, str(M.TAXIS[1][0]), off=14.5)
    d.dim(3120, -300, 3300, -300, "180", off=-4)
    d.dim(3300, -300, 3300, -170, "130", off=-4) if False else d.dim(3040, -300, 3040, -170, "130", off=0.01)
    d.text(-40, 0, "tee end", 2.9, turn=-90, col="#5a6067")
    return d.svg()


def taxi_drawing():
    d = G.Dr(-50, -36, 350, 134, 3.6)
    d.poly(M.TAXI, fill=fillc(7, 0.2))
    d.text(150, 45, "7", 6, True)
    d.dim(0, 0, 300, 0, "300", off=-4.5), d.dim(90, 100, 210, 100, "120", off=4)
    d.dim(0, 50, 60, 50, "60", off=4), d.dim(240, 50, 300, 50, "60", off=4)
    d.dim(0, 0, 0, 50, "50", off=5), d.dim(300, 100, 300, 50, "50", off=5)
    return d.svg()


def opening_drawing():
    """The loop's opening from above: what to saw off and what to fill."""
    d = G.Dr(-420, -330, 420, 345, 9.2)
    d.rect(-400, -300, 800, 600, fill="#d9dcdf", w=0.25)
    ln = TRAY[1]
    d.rect(-JOINT[0] - ln, -165, ln, 330, fill="none", line="#8a6d3b", w=0.45, dash="1.6 1")
    d.rect(JOINT[1], -165, ln, 330, fill="none", line="#8a6d3b", w=0.45, dash="1.6 1")
    d.rect(-270, -135, 540, 270, fill="#fff", w=0.4)
    for y in (-135, 115):
        d.rect(-270, y, 540, 20, fill="#f2b8b5", line="#b3261e", w=0.3)
    for x in (-270, 230):
        d.rect(x, -135, 40, 270, fill=fillc(9, 0.15), w=0.3)
        d.text(x + 20, 0, "9", 4.2, True, col="#fff")
    d.poly([(0, -300), (0, 300)], line="#1d2126", w=0.3, dash="1.4 1", close=False)
    for x in (-110, 125):
        d.text(x, 0, "8", 4.6, True, col="#8a6d3b")
        d.text(x, -32, "stool, under", 2.7, col="#8a6d3b")
    d.text(0, 88, "saw off the red", 3, True, col="#b3261e")
    d.dim(-230, 165, 230, 165, "460", off=4)
    d.dim(-JOINT[0] - ln, -165, -JOINT[0], -165, str(ln), off=-3.5, col="#8a6d3b"), d.dim(JOINT[1] + ln, 165, JOINT[1] + ln, -165, "330", off=4, col="#8a6d3b")
    d.dim(-400, 135, -400, 300, "165", off=-6)
    d.dim(-400, -135, -400, 135, "270", off=-6)
    d.dim(-400, -300, -400, -135, "165", off=-6)
    d.text(330, 262, "road", 3.2, col="#5a6067")
    return d.svg()


def opening_section(k=4.0):
    """The road cut along its middle: the loop's base sits on two stools, and they stand on the floor."""
    d = G.Dr(-350, -8, 350, 200, k)
    wood = "#ecd9b0"
    d.poly([(-350, 0), (350, 0)], line="#1d2126", w=0.6, close=False)
    for a, b in ((-350, -267), (267, 350)):
        d.rect(a, 153, b - a, 12, fill="#c9ccd0", w=0.25)
    for a in (-267, 230):
        d.rect(a, 153, 37, 12, fill=fillc(9, 0.1), w=0.25)
        d.text(a + 18, 177, "9", 3.6, True)
    d.rect(-229, 153, 458, 11.4, fill="#e9a5a8", w=0.25)
    d.text(0, 178, "the loop's base, level with the road", 3, True, col="#7a1c1c")
    for a, b in ((-23, -11), (-11, 1), (1, 12)):
        d.rect(a, 0, b - a, 153, fill="#d8d2c6", w=0.2)
    for x in (-JOINT[0] - TRAY[1], JOINT[1]):
        d.rect(x, 141, TRAY[1], 12, fill=wood, w=0.25)
        d.rect(x, 0, 12, 141, fill=wood, w=0.25), d.rect(x + TRAY[1] - 12, 0, 12, 141, fill=wood, w=0.25)
        d.rect(x + 12, 0, TRAY[1] - 24, 141, fill="#f6ecd4", w=0.2)
        d.text(x + TRAY[1] / 2, 127, "8", 3.6, True), d.text(x + TRAY[1] / 2, 66, "26", 3.6, True)
        d.text(x + 24, 66, "25", 3.4, True), d.text(x + TRAY[1] - 24, 66, "25", 3.4, True)
    d.dim(320, 153, 320, 0, "153", off=0.01)
    return d.svg()


def panel_drawing(k=9.0):
    """The pipe box from the green: the back panel and the open slot under it."""
    d = G.Dr(-400, -15, 415, 510, k)
    d.rect(-312, 0, 12, 435, fill="#c9b5ab"), d.rect(300, 0, 12, 435, fill="#c9b5ab")
    for c, a, b in (("yellow", -312, -100), ("red", -100, 100), ("blue", 100, 312)):
        d.rect(a, 435, b - a, 12, fill=paint.PAINT[c][2], w=0.2)
    d.rect(-300, 0, 600, 153, fill="#efe6d6", w=0.25)
    d.rect(-300, 153, 600, 26, fill="#a9cf97", w=0.2)
    d.rect(-300, 179, 600, 126, fill="#3a3530", w=0.25)
    d.text(0, 242, "stays open: the pipes come out here", 3.3, True, col="#fff")
    d.rect(-300, 305, 600, 130, fill=fillc(10, 0.1))
    d.text(0, 370, "10", 6.5, True, col="#fff")
    d.dim(-312, 0, -312, 305, "305", off=5)
    d.dim(312, 435, 312, 305, "130", off=5)
    d.dim(-300, 447, 300, 447, "600: measure between the sides", off=4)
    d.text(0, 70, "green", 3.2, col="#8a6d3b")
    d.dim(-300, 0, 300, 0, "", off=-4) if False else None
    return d.svg()


def stop_drawing(k=11.4):
    """Inside the pipe box from above: where the stop board stands."""
    d = G.Dr(1130, -430, 1930, 325, k)
    d.rect(1200, -312, 700, 624, fill="#efe6d6", w=0.3)
    d.rect(1200, -300, 12, 600, fill="#b99c8d", w=0.25)
    for y, s in ((180, "left"), (0, "middle"), (-180, "right")):
        d.rect(1196, y - 54, 20, 108, fill="#fff", w=0.25)
        d.text(1160, y, s, 2.8, turn=-90, col="#5a6067")
    d.rect(1280, -300, 12, 210, fill=fillc(11, 0.0), w=0.3)
    d.rect(1270, -300, 10, 210, fill="#3a3a40", w=0.2)
    d.text(1330, -195, "11", 4.6, True)
    d.rect(1884, -300, 12, 600, fill=fillc(10, 0.1), w=0.25)
    d.text(1850, 0, "10", 4.6, True)
    d.dim(1212, -312, 1280, -312, "68", off=-4, side=1)
    d.dim(1400, -300, 1400, -90, "210", off=0.01)
    d.text(1560, 200, "from above, lid off", 3, col="#5a6067"), d.text(1560, 160, "tee on the left, green on the right", 2.7, col="#5a6067")
    return d.svg()


def pinball_plan():
    n, r = W.P8L["length"], W.P8L["ramp"]
    d = G.Dr(-60, -640, n + 70, 640, 20.6)
    d.rect(-12, -412, n + 24, 824, fill="#c3cfe2", w=0.25)
    d.rect(0, -400, n, 800, fill="#dfe2e4", w=0.25)
    for x in (1200, 2400):
        d.poly([(x, -400), (x, 400)], line="#1d2126", w=0.25, dash="1.4 1", close=False)
    d.text(1800, -340, "new middle box", 3, True, col="#5a6067")
    d.rect(r, -120, 600, 240, fill=fillc(18, 0.1), w=0.3)
    d.text(r + 300, 0, "ramp", 4.4, True, col="#fff")
    for x, y in W.P8L["bump"]:
        d.circle(x, 400 - y, 55, fill="#fff", line="#8a8f95", w=0.25, dash="1 .7")
    for (x, side) in W.P8L["wedge"]:
        s = 1 if side == "left" else -1
        d.poly([(x - 100, 400 * s), (x + 100, 400 * s), (x, 300 * s)], fill=fillc(21, 0.0), w=0.3)
        d.dim(0, 400 * s, x, 400 * s, f"{x:.0f}", off=(3.6 if x in (300, 850) else 8.0) * s, side=0)
    d.circle(n - 200, 0, 60, fill="#1d2126")
    d.circle(200, 0, 21)
    d.dim(0, -30, r, -30, f"{r:.0f}", off=0.01)
    d.dim(r - 160, 120, r - 160, 400, "280", off=0.01)
    d.text(200, 62, "tee", 2.9)
    return d.svg()


def wedge_top():
    d = G.Dr(-125, -124, 125, 16, 2.7)
    d.poly([(-100, 0), (100, 0), (0, -100)], fill=fillc(21, 0.75), dash="1.2 .8")
    p = W.wedge_parts(0, "left")
    for k, c in (("long board", 19), ("short board", 20)):
        q = [(a, b - 400) for a, b in p[k].slice(20).to_polygons()[0]]
        d.poly(q, fill=fillc(c, 0.2))
        d.text((min(a for a, _ in q) + max(a for a, _ in q)) / 2, (min(b for _, b in q) + max(b for _, b in q)) / 2, str(c), 3.2, True)
    d.text(0, -30, "21 on top", 3.2, True)
    d.poly([(-122, 0), (122, 0)], line="#224b89", w=1, close=False)
    d.text(-100, 9, "rail", 2.8, col="#224b89")
    return d.svg()


def poles_drawing():
    """Hole 4 from above: the six pole holes."""
    d = G.Dr(-60, -420, 3660, 440, 20.4)
    d.rect(-12, -312, 3624, 624, fill="#e7eaec", w=0.25)
    d.rect(0, -300, 3600, 600, fill="#dfe2e4", w=0.25)
    for y in (210, -300):
        d.rect(0, y, 3600, 90, fill="#b9c6da", w=0.2)
    for x in (1200, 2400):
        d.poly([(x, -312), (x, 312)], line="#1d2126", w=0.25, dash="1.4 1", close=False)
    P = [p for p in M.HOLES[4]() if p.kind.startswith("Deck")]
    holes = sorted((p.o[0] + c["u"], p.o[1] + c["v"]) for p in P for c in p.cuts if c["what"] == "pole hole")
    for i, (x, y) in enumerate(holes):
        d.circle(x, y, 17, fill="#b3261e", line="#b3261e")
        d.dim(0, 300, x, 300, f"{x:.0f}", off=(3 + 3.6 * i)) if False else None
        d.text(x, y + 62, f"{x:.0f}", 3, True, col="#1b5fa8")
        d.text(x, y - 62, "middle" if abs(y) < 1 else f"{abs(y):.0f} to the {'left' if y > 0 else 'right'}", 2.5, True, col="#1b5fa8")
    d.circle(3300, 0, 60, fill="#1d2126")
    d.text(-38, 0, "tee end", 2.9, turn=-90, col="#5a6067")
    return d.svg(), holes


# ================================================================== the pages
CSS = """
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:11.5pt/1.4 Inter,"Liberation Sans",sans-serif;color:#1d2126;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:11mm 14mm 14mm;position:relative;overflow:hidden;break-after:page}
.top{display:flex;align-items:center;gap:5mm;margin-bottom:3.5mm;border-bottom:.6mm solid #1d2126;padding-bottom:2mm}
.top b{font:800 34pt/1 "Inter Display",Inter}.top span{font:750 20pt/1.12 "Inter Display",Inter}.top em{margin-left:auto;font:650 11pt/1.3 Inter;text-align:right;color:#5a6067}
h1{font:800 30pt/1.1 "Inter Display",Inter;margin-bottom:1.5mm}h3{font:750 13.5pt/1.25 Inter;margin:4mm 0 1.5mm}h3:first-child{margin-top:0}
.lead{font-size:13pt;line-height:1.4}.foot{position:absolute;left:14mm;right:14mm;bottom:6mm;display:flex;justify-content:space-between;font-size:8pt;color:#6b7076}
.row{display:flex;gap:6mm;align-items:flex-start;justify-content:space-between}.row.c{align-items:center}
table{border-collapse:collapse;width:100%}td,th{padding:1.1mm 1.6mm;border-bottom:.2mm solid #c9ccd0;font-size:11pt;line-height:1.3;text-align:left;vertical-align:top}th{font-weight:650;color:#5a6067;font-size:9.5pt}
td.l{font-weight:800;width:11mm;text-align:center;border:.3mm solid #1d2126;vertical-align:middle}td.s,td.n{white-space:nowrap;font-weight:650}td.n{text-align:right;font-weight:800}td small{color:#5a6067;font-size:9.5pt}
ol{padding-left:6mm}ol li,ul li{margin:.9mm 0}ul{padding-left:5mm}
.box{border:.4mm solid #1d2126;border-radius:2mm;padding:2.6mm 3.5mm;margin-top:3.5mm}.warn{border-color:#b3261e;background:#fdf1f0}.box h3{margin:0 0 1mm}
.wood{display:flex;gap:4mm;margin:3.5mm 0}.wood div{flex:1;border:.4mm solid #1d2126;border-radius:2mm;padding:2.4mm 3mm;font-size:11pt}.wood b{font:800 15pt/1.25 "Inter Display",Inter;display:block}
.sw{display:inline-block;width:4.6mm;height:4.6mm;border:.25mm solid #1d2126;border-radius:1mm;vertical-align:-1mm;margin-right:1.5mm}.cap{text-align:center;font-size:10pt;color:#5a6067;margin-top:1mm}
svg{display:block;margin:0 auto;font-family:Inter}
.parts td{font-size:10.4pt;line-height:1.22;padding:.75mm 1.2mm;vertical-align:middle}.parts td.l{width:9mm}.parts td small{font-size:9pt}
.team td{font-size:9.6pt;line-height:1.32}.team{table-layout:fixed}.cut td,.cut th{font-size:9.8pt;line-height:1.15;padding:.62mm 1.3mm;vertical-align:middle}.cut td.l{width:9mm}.cut td.n{text-align:right}.cut .sw{width:3.4mm;height:3.4mm;vertical-align:-.5mm}
"""
HOLE = {1: "Statue of Liberty", 2: "Bike Wheels", 3: "Loop", 4: "Subway Car", 5: "Boardwalk Roll", 6: "Pipes", 7: "Bridge", 8: "Midnight Pinball"}


def sw(c):
    return f'<span class="sw" style="background:{paint.PAINT[c][2]}"></span>' if c else ""


def paint_name(c):
    return f"{sw(c)}{paint.PAINT[c][0]}, {paint.PAINT[c][1]}"


def rows(ns, colour=False):
    out = ""
    for n in ns:
        _, h, what, a, b, q, th, c, note = BY[n]
        note = note.replace("Cut 1 spare", "").strip(" .")
        note = ". ".join(q_ for q_ in (note, "3 mm thick. Cut 1 spare" if th == 3 else "") if q_)
        out += (f'<tr><td class="l" style="background:{fillc(n)}">{n}</td><td>{what}{f"<br><small>{note}</small>" if note else ""}</td><td class="s">{a} × {b}</td>'
                f'<td class="n">× {q}</td></tr>')
    return f'<table class="parts">{out}</table>'


def li(*items, tag="ol"):
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"


def top(n, name, right=""):
    return f'<div class="top"><b>{n}</b><span>{name}</span><em>{right}</em></div>'


def pack(to):
    n12 = sum(p[5] for p in PARTS if p[6] == 12)
    P = []
    over = [(7, "Two red towers, three supports under the bridge", 3), (1, "A skirt from the island's edge down to the floor", 4), (8, "The ramp, and four yellow wedges", "5, 6"),
            (3, "Funnel boards, two taxis, stools under the loop", "7, 8"), (6, "The back panel over the pipes, and a stop board", 9)]
    body = "".join(f'<tr><td class="l">{h}</td><td><b>{HOLE[h]}</b><br>{w}</td><td class="n">{sum(p[5] for p in PARTS if p[1] == h)}</td><td>'
                   + "<br>".join(f"{sw(c)}{paint.PAINT[c][0]}" for c in dict.fromkeys(p[7] for p in PARTS if p[1] == h and p[7])) + f'</td><td class="n">{pg}</td></tr>' for h, w, pg in over)
    P.append(f"""<h1>New wood: the last pieces</h1><p class="lead">For {to}, to cut and paint. <b>All sizes are in mm.</b> The standing boxes only get a few holes and cuts, on pages 3, 6, 7 and 8.</p>
<div class="wood"><div style="background:#f6ead0">12 mm plywood<b>1 sheet</b>2440 × 1220</div><div style="background:#dbe8f6">3 mm plywood, bends easily<b>1 piece</b>at least 490 × 620</div><div>Solid wood, any offcut<b>6 blocks</b>about 90 × 90 × 70 (page 6)</div></div>
<table><tr><th></th><th>Hole</th><th>Pieces</th><th>Paint</th><th>Page</th></tr>{body}<tr><td class="l">4</td><td><b>{HOLE[4]}</b><br>Holes to drill for the six poles</td><td></td><td></td><td class="n">6</td></tr></table>
<div class="row" style="margin-top:4mm"><div style="flex:1.25"><h3>Do it in this order</h3>{li("<b>Measure the real boxes first.</b> These sizes come from the plan. Where a page says <i>measure</i>, trust the box, not the paper.",
 "<b>Drill and saw the standing boxes</b> (pages 3, 6, 7 and 8) before any more paint goes on.", "<b>Cut</b> (page 2). Pencil the number on every piece.", "<b>Fit everything dry,</b> no glue.", "<b>Glue</b> what is made of two or more pieces: tower legs, taxis, ramp, wedges.", "<b>Sand, prime, paint</b> (page 10), then fix it on.")}</div>
<div style="flex:1"><div class="box" style="margin-top:0"><h3>Already cut some of these?</h3><p>They were on the 24 Dec sheets too. If you have them, don't cut them again:</p><p>Hole 3: <b>G</b> is 7 here.<br>Hole 6: <b>S</b> is 10, <b>V</b> is 11.<br>Hole 7: <b>L</b> is 12, <b>N</b> is 13, <b>P</b> is 14.</p></div></div></div>
<p style="margin-top:3.5mm"><b>Fixings, about:</b> screws 4 × 20 (20), 4 × 30 (50), 4 × 40 (30), 4 × 50 (40), small nails for the ramp, one small angle bracket, wood glue, filler, primer.</p>
<p style="margin-top:2mm"><b>Hole 8's new middle box</b> has its own 12 mm sheet: page 6 of the cut list. Hole 3's stool legs (25, 26) come off it too.</p>
<p style="margin-top:2mm"><b>Not in here:</b> the loop, hole 8's eight round cylinders, the statue and the train's passengers. Those are 3D printed.</p>""")

    half = [p[0] for p in PARTS]
    P.append(f"""{top("Cut", "One sheet of 12 mm", f"{n12} pieces<br>allows 4 between pieces")}{sheet_drawing()}
<p class="cap">Blue numbers: rip these strips first, from the top. The colour is the paint it gets.</p>
{li("<b>160 and 60:</b> cut across. Trim 14 to 153, 11 to 120, 21 to 142.", "<b>292:</b> cut the two 8s off first, trim to 270. Rip the rest into 100, 100, 40 and 40, then cut across.", "<b>47:</b> cut the three 15s off. Rip the end to 30 <b>while it is still one long piece,</b> then cut 16 and 17 off it.", "<b>142:</b> cut 10 and 21 off, trim 10 to 130. Rip the rest into 68 and 68, then cut across.", tag="ul")}
<div class="row" style="margin-top:3mm;gap:5mm"><div style="flex:1">{rows(half[:10])}</div><div style="flex:1">{rows(half[10:])}</div></div>""")

    P.append(f"""{top(7, "The red towers and supports", "Bridge")}<div class="row c"><div>{img(picture(7, boxes=("Bridge box",), tag=lambda s: s.n == 14 or s.o[2] > 500 or (s.n == 12 and s.o[1] < -110), az=-122, el=22, width=850), 90)}</div><div style="width:66mm">{rows((12, 13, 14))}</div></div>
<div class="row" style="margin-top:2mm"><div style="flex:0 0 auto">{tower_front()}<p class="cap">One tower, from the front</p></div><div style="flex:1">
{li("<b>Measure:</b> the bridge's width (plan 200) and the height from the floor to its underside (plan 153). Cut 13 and 14 to what you find.",
    "Glue 12 in pairs: four legs, 24 thick.", "Three supports 14 under the bridge, middles at <b>300, 900 and 1500</b> from the tee platform. Two 4 × 40 screws down into each. Sink the heads, fill, touch in grey: the ball rolls there.",
    "Two legs tight against the bridge's edges at 300, two at 1500, feet on the floor. In each: three 4 × 50 screws into the end of 14, one into the bridge's edge. No room for the drill? Lift the bridge out and do it on the bench.",
    "Three bars 13 between each pair of legs: glue, and two 4 × 50 screws through the leg into each end, or it can turn. <b>Drill every screw first:</b> thin edges split.", "For the rope, before painting: four 10 mm holes down through the bridge, 50 from each end and 15 from each edge.")}
<p style="margin-top:2mm"><b>Paint red:</b> 12, 13, 14 and the bridge's two long edges. The top of the bridge stays grey. The rope goes on after the paint: that's ours.</p></div></div>
<div style="height:2.5mm"></div>{bridge_side()}<p class="cap">From the side. Blue is there already, red is new.</p>""")

    P.append(f"""{top(1, "A skirt round the island", "Statue of Liberty")}<div class="row c"><div>{img(picture(1, new=skirt(90), boxes=("Island", "Ramp"), az=-58, el=32, width=850), 92)}</div><div style="width:66mm">{rows((1, 2, 3, 4))}</div></div>
<div class="row" style="margin-top:3mm"><div>{island_top()}<p class="cap">From above. No board on the ramp's side.</p></div><div style="flex:1"><h3>The corners</h3>{bevel_drawing()}<p class="cap">From above. The size in the list is the <b>outside</b> face, the long one.</p></div></div>
<div class="row" style="margin-top:3mm"><div>{skirt_section()}<p class="cap">The island's edge, cut across</p></div><div style="flex:1">
{li("<b>Measure the seven sides of the island first</b> (plan: 600 and 424). Outside faces are 10 longer than that; the two by the ramp, 7 shorter.",
    "<b>Braces first,</b> with the island on its side: once the skirt is on you can't reach them. Two braces 4 for each long side, about 150 in from its ends, glued and screwed to the frame, reaching to the island's edge. Glue a scrap 28 thick on the frame's four corners, for the corner boards to rest on.",
    "Saw the skirt's ends at 22.5°. On 3, the end by the ramp is square and stops 12 before the corner.", "Skirt on: top edge <b>level with the wood, not the grass.</b> It must not stick up, balls roll off here. 4 × 30 screws, drilled first: every 150 into the island's edge, <b>6 down from the top,</b> and two into each brace.",
    "Fill the corners and the screw heads, sand, paint brown.")}</div></div>""")

    P.append(f"""{top(8, "The ramp", "Midnight Pinball")}<div class="row c"><div>{img(K.render(ramp(80), only=True, az=-118, el=24, width=950), 104)}</div><div style="width:72mm">{rows((15, 16, 17, 18))}</div></div>
<div class="box" style="background:#eef4fb;border-color:#1b5fa8"><h3>It looks curved, but nothing special is needed</h3><p>Ordinary <b>3 mm plywood</b> bends over this by hand: no steam, no soaking, no saw slots. The one rule is the <b>grain runs across the ramp,</b> the short way. The ribs are all straight cuts.</p></div>
{G.rib_drawing()}<p class="cap">15, three the same. Clamp them together and saw the two slopes. Then plane off the two top corners (34 each way), so the top bends without a crease.</p>
{li("Join the three ribs with the four blocks 16, under the flat top. 240 wide in all, and flat on the table.", "Glue 18 on from the middle outwards, with small nails into all three ribs. Weigh both slopes down until it's dry.",
    "18 runs 20 past the ribs at each end. <b>Sand its ends to nothing from above,</b> so a ball rolls on without a click.", "Punch the nails in, fill, sand, paint blue.", "<b>Leave the ramp loose.</b> The cleats 17 go on the deck just inside its side, one screw through the rib into each. We fix them after a test.")}""")

    drawing, holes = poles_drawing()
    P.append(f"""{top(8, "Four yellow wedges", "Midnight Pinball")}<div class="row c"><div>{wedge_top()}<p class="cap">From above. 80 high in all</p></div><div style="width:84mm">{rows((19, 20, 21))}
<p style="margin-top:2mm">Glue and screw 19 across the end of 20, a square corner. Lid 21 on top. Round the point a little, paint yellow, and leave them <b>loose.</b></p></div></div>
{pinball_plan()}<p class="cap">Where the ramp and the wedges go, from above. White circles: the printed cylinders, not wood. We place it all after a test.</p>
<div class="top" style="margin-top:7mm"><b>4</b><span>Drill for the six poles</span><em>Subway Car</em></div>{drawing}
<div class="row" style="margin-top:1mm"><div style="flex:1"><p><b>Six holes, 21 mm,</b> through the floor. Along: from the inside of the tee end wall. Across: from the middle, as you play. Some may be there already: in the photo the last box has none.</p></div>
<div style="flex:1"><p><b>Six blocks,</b> solid wood, about 90 × 90 × 70, with a 21 mm hole down through the middle. Glue one under each hole, three 4 × 40 screws down through the floor. It holds the pole upright.</p></div></div>""")

    P.append(support())

    P.append(f"""{top(3, "Funnel, taxis and the ball hole", "Loop")}{road_plan()}<p class="cap">From above. The tee is at the left. The red hole is the one to cut: <b>120 across, 180 from the end board, 130 from the right-hand board as you play</b> (the bottom one here).</p>
<div class="row" style="margin-top:3mm"><div style="flex:1">{li("Cut the ball hole. Look underneath first: no cross piece may be in the way.", "<b>5 and 6</b> stand on the road. Plane the rail end thin, as drawn, so no ball sits behind the edge. Light grey. Leave them <b>loose:</b> we screw them down once the loop is in.", "<b>7:</b> glue two and two, 24 thick. Yellow. The windows and wheels are ours to paint.")}</div><div style="width:82mm">{rows((5, 6, 7))}</div></div>
<div style="margin-top:4mm">{funnel_drawing()}</div><div style="margin-top:3mm">{taxi_drawing()}</div>""")

    P.append(f"""{top(6, "The back panel and the stop board", "Pipes")}<div class="row c"><div>{img(picture(6, boxes=("Tunnel box", "Green 1"), drop=("Lid", "Side board", "Corner end board", "Angled board"), az=28, el=36, width=760), 80)}<p class="cap">The pipe box with its lid off, from the green. The tee is behind it</p></div><div style="width:66mm">{rows((10, 11))}</div></div>
<div class="row" style="margin-top:4mm"><div>{panel_drawing()}<p class="cap">The open end of the pipe box, seen from the green</p></div><div style="flex:1">
{li("<b>Measure between the two sides</b> (plan 600) and cut 10 to fit.", "It goes in the <b>open end, where the balls come out,</b> at the top: level with the tops of the sides, flush with their ends. Two 4 × 40 screws through each side.", "<b>Leave the slot under it open,</b> the full width. No posts, no separate holes: a stray ball would get stuck behind a post.", "We hang black felt behind it, so nobody sees the pipes.")}
<p style="margin-top:2.5mm"><b>Also paint the bare edges</b> of the two sides at this open end: they show raw wood in the photo.</p></div></div>
<div class="row" style="margin-top:4mm"><div>{stop_drawing()}</div><div style="flex:1"><h3 style="margin-top:4mm">The stop board, inside the box</h3>{li("11 stands behind the <b>right-hand mouth as you putt in from the tee</b> (looking in from the green, it's on your left), 68 from the board with the three round holes.", "One end touches the box's right side. Its top edge is 5 below the top of the side.", "Two 4 × 40 screws through the side into its end, and a small angle bracket behind it. Brace the free end to the holed board with a 68 long scrap, near the top, clear of both mouths.", "We glue 10 mm foam on the face toward the tee. A hard putt hits the foam and drops into the low pipe.")}</div></div>""")

    by = {}
    for p in PARTS:
        if p[7]:
            by.setdefault(p[7], []).append(p)
    order = ("red", "brown", "blue", "yellow", "lightgrey", "darkgrey")
    new = "".join(f'<tr><td class="s">{paint_name(c)}</td><td>' + "; ".join(f"hole {h}: <b>{', '.join(str(p[0]) for p in by[c] if p[1] == h)}</b>" for h in dict.fromkeys(p[1] for p in by[c])) + "</td></tr>" for c in order)
    touch = [(1, "brown", "The black edge of the island goes behind the new skirt. Nothing else seen."), (2, "brown", "Top edges of the side boards: chipped to bare wood all along."),
             (3, "darkgrey", "Top edges of the boards, bare spots at the tee end, the joint, the edges of the opening. The side boards are dark grey too, not the plan's light grey: match what's there."),
             (4, "lightgrey", "Outside walls are streaky; top edges chipped. Blue benches: the line against the grey is wavy, so mask it with tape."),
             (5, "red", "Fill the cracks, sand, touch in the pencil marks, one more coat (red, and light grey on the ramp)."),
             (6, "brown", "The bare side edges at the pipe box's open end, and the chipped tops of the loose boards on the grass."),
             (7, "blue", "Outside boards are patchy: one more coat. The bridge's edges turn red."),
             (8, "blue", "Joint between the two boxes: bare wood and a small step. Fill it, sand it level, light grey. Dark marks near the hole: light grey.")]
    P.append(f"""{top("Paint", "New pieces, then touch-ups", "Nippon Paint")}<h3>1. The new pieces</h3><table>{new}</table>
<p style="margin-top:2mm">Sand, prime, two coats, all faces and edges that show. Red and yellow may need a third. <b>4, 8, 16, 17, 25 and 26 stay bare.</b> Glue before you paint: glue doesn't hold on paint.</p>
<h3>2. Touch-ups on the standing boxes</h3><p>Seen in the photos of 28 Dec, so look at the rest too.</p>
<table>{"".join(f'<tr><td class="l">{h}</td><td style="width:34mm"><b>{HOLE[h]}</b></td><td>{sw(c)}{s}</td></tr>' for h, c, s in touch)}</table>
<div class="box"><h3>Before anyone plays on it</h3><p>Let the last coat dry overnight. Run a hand along every edge a player leans on: no splinters, no screw points, no raised heads on the floors.</p></div>""")
    return P, "for our woodworker"


def skirt_drawing():
    """The three skirt boards from above: the long face is the outside one."""
    d = G.Dr(-46, -28, 690, 188, 4.05)
    e = T * TAN22
    for y, n, L, square in ((140, 1, LONG_OUT, False), (70, 2, CORNER_OUT, False), (0, 3, RAMP_OUT, True)):
        top_ = L if square else L - e
        d.poly([(0, y), (L, y), (top_, y + T), (e, y + T)], fill=fillc(n, 0.15))
        d.dim(0, y, L, y, f"{L:.0f}", off=-3.4)
        d.dim(e, y + T, top_, y + T, f"{top_ - e:.0f}", off=3.4)
        d.text(L + 46, y + 5, str(n), 4.8, True, at="start")
        d.text(-6, y + 5, "22.5°", 2.7, True, at="end", col="#b3261e")
        d.text(L, y + 5, "90°" if square else "22.5°", 2.7, True, at="start", col="#b3261e", dx=1)
    return d.svg()


def lid_drawing():
    d = G.Dr(-40, -36, 170, 160, 4.0)
    d.rect(0, 0, 142, 142, fill=fillc(21, 0.2))
    d.poly([(0, 0), (142, 142)], line="#b3261e", w=0.5, close=False)
    d.dim(0, 0, 142, 0, "142", off=-4), d.dim(0, 0, 0, 142, "142", off=4)
    d.text(45, 100, "21", 4.4, True), d.text(100, 42, "21", 4.4, True)
    return d.svg()


def short(to):
    """Measurements only: what to cut, its shape, where it goes."""
    name = {None: "–", **{k: f"{sw(k)}{v[0]}" for k, v in paint.PAINT.items()}}
    line = ""
    for n, h, what, a, b, q, th, c, note in PARTS:
        line += (f'<tr><td class="l" style="background:{fillc(n)}">{n}</td><td>{what}</td><td class="n">{h}</td><td class="n">{a}</td><td class="n">{b}</td><td class="n">{th}</td><td class="n">{q}{" + 1" if n == 18 else ""}</td>'
                 f'<td>{name[c]}</td><td>{"grain along the 240" if n == 18 else note}</td></tr>')
    P = [f"""{top("Cut list", "", f"for {to}<br>all in mm")}<table class="cut"><tr><th>No.</th><th>Piece</th><th>Hole</th><th>Length</th><th>Width</th><th>Thick</th><th>Qty</th><th>Paint</th><th>Shape</th></tr>{line}</table>
<p style="margin:2.5mm 0 1mm;font-size:10.5pt"><b>Material:</b> 12 mm plywood, 1 sheet 2440 × 1220. 3 mm plywood, 490 × 620. Solid wood, 6 blocks 90 × 90 × 70 with a 21 hole through the 70. <b>Pages 6 and 7 need one more 12 mm sheet.</b></p>{sheet_drawing()}
<p class="cap" style="margin-top:0">12 mm sheet. Blue: rip widths. 4 between pieces.</p>"""]
    P.append(f"""{top("Shapes", "", "all in mm")}<div class="row"><div><h3>1, 2, 3: skirt, from above. 160 high</h3>{skirt_drawing()}<p class="cap">Long face outside</p></div></div>
<h3>5, 6: funnel</h3>{funnel_drawing()}
<div class="row"><div><h3>7: taxi half</h3>{taxi_drawing()}</div><div><h3>21: one cut, two lids</h3>{lid_drawing()}</div></div>
<h3>15: ramp rib</h3>{G.rib_drawing()}<p class="cap">Straight cuts. Dashed corners planed off: 34 each way</p>
<p style="margin-top:2mm">All other pieces are plain rectangles.</p>""")
    P.append(f"""{top("Holes", "to cut in the standing boxes", "all in mm")}<h3>Hole 3: one ⌀ 120</h3>{road_plan()}<p class="cap">To its middle: 180 from the end board, 130 from the right-hand board as you play. 5, 6 and 7 go where drawn</p>
<h3>Hole 3: loop opening, 270 across × 460 along</h3><div class="row c"><div>{opening_drawing()}</div><div style="flex:1;font-size:11pt">{li("About 230 × 534 now, read off a photo.", "Saw 20 off each side, 12 deep.", "8 + 25 + 26: two stools under it, page 7.", "9 into each end, 230 open each side of the joint.", "The boards at the joint: 12 below the road, or plane them.", tag="ul")}</div></div>
<h3>Hole 4: six ⌀ 21</h3>{poles_drawing()[0]}<p class="cap">From the inside of the tee end wall, and from the middle, left and right as you play. One solid block under each</p>
<h3>Hole 7: four ⌀ 10 in the bridge</h3><p style="font-size:11pt">50 from each end, 15 from each edge.</p>""")
    P.append(f"""{top("Where", "the pieces go", "all in mm")}<h3>Hole 7: towers and supports</h3><div class="row c"><div>{tower_front(11.2)}</div><div>{bridge_side(17.2)}</div></div>
<h3>Hole 1: skirt</h3><div class="row c"><div>{island_top(20.5)}</div><div>{skirt_section()}<p class="cap">Top level with the wood. Measure all seven sides first</p></div></div>
<h3>Hole 6: back panel and stop board</h3><div class="row c"><div>{panel_drawing(9.8)}<p class="cap">The end where the balls come out</p></div><div>{stop_drawing(12.4)}<p class="cap">11: top edge 5 below the box's sides</p></div></div>""")
    P.append(f"""{top("Hole 8", "triangles and ramp", "all in mm")}<h3>Triangle × 4: 19 + 20 + 21</h3><div class="row c"><div>{wedge_top()}<p class="cap">From above</p></div><div style="width:84mm">{rows((19, 20, 21))}<p style="margin-top:2mm;font-size:11pt">Finished: <b>200 along the rail, 100 out, 80 high.</b> 19 across the end of 20, lid 21 on top. Yellow.</p></div></div>
<h3>Ramp × 1: 15 + 16 + 18</h3><div class="row c"><div>{img(K.render(ramp(80), only=True, az=-118, el=24, width=850), 88)}</div><div style="width:84mm">{rows((15, 16, 17, 18))}<p style="margin-top:2mm;font-size:11pt">Finished: <b>600 long, 240 wide, 50 high.</b> Blue. 17 holds it to the deck.</p></div></div>
<h3>Where they go, from above</h3>{pinball_plan()}<p class="cap">To the middle of each triangle, and to the start of the ramp. White circles: printed, not wood. Leave all of it loose. The middle box is on the next page</p>""")
    P.append(middle())
    P.append(support())
    return P


def mid_picture(gap=0.0, lift=0.0, side=0.0, only_new=False, deck=True, **view):
    """Hole 8 with its middle box: the old boxes pale, the new one in full colour with its numbers."""
    S, num = [], {"Deck": 22, "Side board": 23, "Cross piece": 24}
    for p in W.frame8(gap):
        new = p.box == "Middle box"
        if (only_new and not new) or (new and p.kind == "Deck" and not deck):
            continue
        c = paint.rgb(paint.on_wood(8, p) or "wood")
        s = K.of_piece(p, rgb=c if new else pale(c, 0.7), shift=(0, 0, lift if p.kind == "Deck" and new else 0) if p.kind != "Side board" or not new else (0, side * (1 if p.o[1] > 0 else -1), 0))
        s.letter = str(num[p.kind]) if new and not view.get("plain") else None
        S.append(s)
    view.pop("plain", None)
    return K.render(S, only=True, **view)


def mid_sheet():
    d = G.Dr(-20, -125, 2460, 1230, 26.5)
    d.rect(0, 0, 2440, 1220, fill="#f6f4ef", w=0.4)
    for n, x, y, w, h in MID_SHEET:
        d.rect(x, 1220 - y - h, w, h, fill=fillc(n), w=0.3)
        small = w < 400
        d.text(x + w / 2, 1220 - y - h / 2, f"{n}", 3 if small else 4.4, True, dx=0 if small else -11, dy=-1.1 if small else 0)
        d.text(x + w / 2, 1220 - y - h / 2, f"{w} × {h}", 1.9 if small else 3, dx=0 if small else 4, dy=1.5 if small else 0)
    d.dim(0, 0, 2440, 0, "2440", off=-2.6)
    return d.svg()


def mid_section():
    """The box cut across: the three heights."""
    d = G.Dr(-120, -75, 930, 285, 12.6)
    d.rect(-12, 0, 12, 265, fill=fillc(23, 0.2)), d.rect(800, 0, 12, 265, fill=fillc(23, 0.2))
    d.rect(0, 0, 800, 153, fill=fillc(24, 0.6)), d.rect(0, 153, 800, 12, fill=fillc(22, 0.0))
    d.text(400, 76, "24", 4.4, True), d.text(400, 195, "22", 4.4, True)
    d.dim(-12, 0, -12, 265, "265", off=4)
    d.dim(812, 165, 812, 0, "165", off=4)
    d.dim(0, 0, 800, 0, "800", off=-3.4)
    return d.svg()


def middle():
    """Hole 8's middle box, on one page: pieces, how it goes together, how it goes in."""
    step = lambda n, im, text: f'<div style="width:88mm"><div style="display:flex;gap:2mm;align-items:flex-start"><b style="font:800 22pt/1 Inter Display,Inter">{n}</b><p style="font-size:10.4pt;line-height:1.3">{text}</p></div>{im}</div>'
    return f"""{top("Hole 8", "a middle box, to make it longer", "all in mm")}<div>{img(mid_picture(az=-118, el=30, width=1500, line=1.6), 132)}</div>
<p class="cap" style="font-size:11pt;color:#1d2126">2400 long inside now, <b>3600 with the new box</b> (3624 outside). New box: the bright one.</p>
<div class="row c" style="margin-top:2mm"><div style="width:72mm">{rows((22, 23, 24))}<p style="font-size:10.4pt;margin-top:1.5mm">One more sheet, 12 mm, 2440 × 1220. 25 and 26: hole 3, next page.</p></div><div>{mid_sheet()}</div></div>
<div class="row" style="margin-top:3mm">{step(1, img(mid_picture(only_new=True, deck=False, side=230, az=-125, el=30, width=760), 62), "Stand the three 24 on the floor, near faces <b>0, 594 and 1188</b> from one end. Screw a 23 to each side, 2 screws into every end.")}{step(2, img(mid_picture(only_new=True, lift=300, az=-125, el=30, width=760), 58), "Drop 22 in, on top of the 24s. Screw down every 200, heads sunk, and through the sides every 300.")}</div>
<div class="row" style="margin-top:2mm">{step(3, img(mid_picture(gap=650, plain=True, az=-118, el=34, width=900), 80), "Cut along the painted joint with a knife. Undo what holds the two old boxes. Pull them apart and slide the new one in.")}{step(4, mid_section(), "Push tight. The floors must be <b>level:</b> card under the low corners. One steel plate outside each joint, 4 in all. Fill, sand, paint.")}</div>
<p style="font-size:10.4pt;margin-top:2mm"><b>Measure an old box first</b> and match it: 800 inside, 265 high, floor 165 up. Screws 4 × 40, drilled first, with glue. 23 blue, 22 the same grey.</p>"""


def support():
    """Hole 3: the two stools under the loop, on one page: the marked photo, what to cut, how it goes together."""
    photo = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(M.ROOT, "holes", "03-loop", "opening-photo-marked.jpg"), "rb").read()).decode()
    grey = pale(paint.rgb("darkgrey"), 0.35)
    road = [plain([(1050, -300), (1720, -300), (1720, -135), (1490, -135), (1490, 135), (1720, 135), (1720, 300), (1050, 300)], 153, 165, grey),
            plain([(1720, -300), (2390, -300), (2390, 300), (1720, 300), (1720, 135), (1950, 135), (1950, -135), (1720, -135)], 153, 165, grey)]
    up, down = loop_ghost(), stools()
    for q in up:
        q.o = q.o + np.array([0, 0, 190.0])
    for q in down:
        q.o = q.o + np.array([0, 0, -330.0])
        q.rgb = pale(paint.rgb("yellow"), 0.25)
    layers = K.render(up + road + down, only=True, az=-118, el=24, width=900)
    one = stools(0)
    for q in one:
        q.o = q.o + np.array([0, 0, 90.0 if q.n == 8 else 0])
        q.rgb = pale(paint.rgb("yellow"), 0.25)
    step = lambda n, t: f'<div style="display:flex;gap:2.5mm;margin-bottom:2mm"><b style="font:800 18pt/1 Inter Display,Inter;width:6mm">{n}</b><p style="font-size:10.6pt;line-height:1.32">{t}</p></div>'
    return f"""{top("Hole 3", "a support under the loop", "all in mm")}<div class="row"><div><img src="{photo}" style="width:92mm;display:block"><p class="cap">The two boxes, from above</p></div>
<div style="width:84mm">{img(layers, 80)}<p class="cap" style="margin-bottom:2mm">Loop, road, two stools</p>{rows((8, 25, 26, 9))}</div></div>
<div class="row" style="margin-top:1mm"><div style="width:104mm">{step(1, "<b>Saw the red off,</b> 12 deep, until the opening is 270 across: 165 left on each side.")}{step(2, "<b>Make two stools:</b> 8 on two 25s, a 26 between them. Glue, 4 × 40 screws, drilled first. Height in all: floor to the <b>underside</b> of the road. Plan 153, measure it.")}{step(3, "Stand the stools on the floor and <b>lower the boxes over them,</b> tight to the boards at the joint. Push the boxes shut. Three 4 × 20 screws down through the road into each side of 8.")}{step(4, "Strip 9 into each end, cut to the gap (about 37), so <b>460</b> stays open. Drop the loop's base in and screw it down into the stools.")}</div>
<div style="width:72mm">{img(K.render(one, only=True, az=-62, el=26, width=700), 64)}<p class="cap">One stool: 330 × 270, 153 high</p></div></div>
<div style="margin-top:1mm">{opening_section(4.6)}</div><p class="cap">Cut along the road. The weight goes straight to the floor</p>"""


def left():
    """The team's list, in cm."""
    T_ = [
        (1, "Skirt round the island: 7 boards, 6 braces", "Statue, ≈ 17 h. Not in any photo", "Blue mat, ≈ 170 × 170. 10 cm of 16 cm PVC pipe for under her", "–"),
        (2, "–", "3 fillers, ≈ 2 h, after a tyred wheel is measured", "4 tyres and 4 tubes. 4 bricks, 6 to 7 high", "Decide how the wheels are held upright (below). Humps, if you still want them"),
        (3, "<b>Widen the loop's opening, two stools under it.</b> Cut the ball hole. Funnel boards, 2 taxis", "<b>Loop, ≈ 26 h</b>", "Pool noodle for the end, a strip of felt for the first taxi", "White road markings"),
        (4, "Drill 6 pole holes, make 6 blocks", "Passengers ≈ 16 h, caps ≈ 1 h: in progress", "Foamboard: A1, 3 black, 3 white. Mounting tape. 20 mm aluminium tube, 2.6 m", "Cut and stick windows and doors; cut 6 poles, 41.5 each"),
        (5, "–", "–", "Felt for the ball tray", "Paint the numbers 1 to 6 and the sign"),
        (6, "Back panel, stop board", "<b>4 pipe stands, 4 wedges, ≈ 4.5 h:</b> the pipes can't be fixed without them", "Black felt 60 × 15, foam 1 cm thick", "Cut the 3 half pipes (<i>pipe-cuts.png</i>), fit, then 20 balls down each"),
        (7, "2 towers, 3 supports", "–", "8 mm rope, 8 m. 3–4 mm cord, 20 m. 4 screw eyes. Staples", "Rope and hangers, after the paint"),
        (8, "<b>Middle box, 120 long.</b> Ramp, 4 wedges", "<b>8 cylinders, ≈ 17 h</b>", "–", "Place the cylinders by testing. Sign: not made by anyone yet"),
    ]
    t = "".join(f'<tr><td class="l">{h}</td><td><b>{HOLE[h]}</b></td><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for h, a, b, c, d in T_)
    P = [f"""<h1>What's left</h1><p class="lead">From the team's photos and list of 28 Dec, checked against the final plan. Sizes in cm. Hours are test slices, not real prints.</p>
<table class="team" style="margin-top:3mm"><tr><th style="width:9mm"></th><th style="width:21mm">Hole</th><th style="width:36mm">Wood (cut and paint)</th><th style="width:35mm">3D print</th><th style="width:40mm">Buy</th><th>Do ourselves</th></tr>{t}</table>
""",
         f"""{top("Next", "Tonight, and until Thursday")}<div class="row"><div style="flex:1"><div class="box warn" style="margin-top:0"><h3>Tonight</h3>{li("<b>Hole 3's opening is about 23 across, and the loop needs 27.</b> The woodworker widens it and makes two stools to hold the loop: cut list, page 7.",
      "<b>Say which prints are finished.</b> If none are, the list above is ≈ 81 h, and one printer has under 70 h until doors open on Thursday at 5:30 pm. Pipe stands first, then the loop. A second printer would solve it.", tag="ul")}</div></div>
<div style="flex:1"><div class="box" style="margin-top:0"><h3>Every hole</h3>{li("<b>13 cups:</b> one a hole, six on hole 5.", "Paint touch-ups (page 10 of the wood pack).", "20 test balls on each hole before anything loose gets fixed.", "Putters, balls, scorecards: nobody has reported buying them.", "A lorry, and the time you can get into The Yard: both still open on the status page.", tag="ul")}</div></div></div>
<h3>An order that works (a proposal, not decided)</h3>{li("<b>Tonight:</b> pipe stands on the printer, then the loop.", "<b>Tue 29:</b> buy the wood, cups, tyres and rope. Drill and saw the standing boxes, cut the new wood, fit it dry, prime.", "<b>Wed 30:</b> paint, fix, touch up. Fit the pipes. Test every hole that's ready.", "<b>Thu 31:</b> last coat is dry. Rope, cups, signs, move, set up. Doors at 5:30 pm.")}
<h3>Four things for the team to decide</h3>{li("<b>Hole 2's wheels.</b> A tyred wheel won't stand by itself. The proposal of 25 Dec was two small boards under each slot, 28 × 8. Not agreed, so they aren't in the wood pack; eight fit on its spare strip.", "<b>Hole 8's sign.</b> It's in the plan and nobody is making it. Foamboard would do.", "<b>Hole 6's back panel is a strip, not three holes.</b> A post between holes can trap a stray ball. The slot under it stays open and felt hides the pipes.", "<b>Hole 3's side boards were painted dark grey;</b> the plan said light. The wood pack keeps the funnel light grey, as planned. Say so if you want it dark to match.")}""",
         f"""{top("Buy", "One shopping list", "cm")}<table class="team">
<tr><th style="width:33mm">What</th><th style="width:56mm">How much</th><th>Watch out for</th></tr>
<tr><td><b>12 mm plywood</b></td><td>2 sheets, S$47.48 *</td><td>One for the small pieces, one for hole 8's middle box</td></tr>
<tr><td><b>3 mm plywood</b></td><td>1 sheet, S$10.79 *, or an offcut 49 × 62</td><td>It must bend easily by hand. Only for hole 8's ramp</td></tr>
<tr><td><b>Cups</b></td><td>13</td><td>Stiff plastic, one solid colour, <b>wider than the 12 hole: 12.5 to 14 across, 5 to 7 deep.</b> Hang each one under the deck on a strap with a screw each side, not by its rim: a rim on top makes a hump the ball has to climb. Buy one and try it first. Check that hole 5's lowest hole has room</td></tr>
<tr><td><b>Tyres and tubes</b></td><td>4 of each</td><td><b>Take a wheel to the bike shop.</b> In the photo the rim looks about 30 to 32 across, which fits 16 × 1.75 to 16 × 2.125. No wider: the slots are 6 wide</td></tr>
<tr><td><b>Bricks</b></td><td>4, laid flat, 6 to 7 high</td><td>With tyres the wheels are about 40 across and jam in the 37 slots, unless something lifts them about 6.5 off the floor</td></tr>
<tr><td><b>Rope, hole 7</b></td><td>8 m of 8 mm; 20 m of 3–4 mm; 4 screw eyes, 1.2 inside; 1 cm staples</td><td>Soft braided, red, or white and painted. Not stiff plastic rope</td></tr>
<tr><td><b>Foamboard, hole 4</b></td><td>A1, 5 mm: 3 black, 3 white</td><td>Measure the real walls before cutting. Mounting tape, not spray glue: it melts the foam</td></tr>
<tr><td><b>Aluminium tube, hole 4</b></td><td>20 mm across, 2.6 m</td><td>Six poles, 41.5 each</td></tr>
<tr><td><b>Hole 6</b></td><td>Black felt 60 × 15; foam 1 thick, 21 × 12</td><td></td></tr>
<tr><td><b>Hole 1</b></td><td>Blue mat ≈ 170 × 170; 10 of 16 cm PVC pipe</td><td>Wait for the skirt before cutting the mat</td></tr>
<tr><td><b>Holes 3 and 5</b></td><td>1 pool noodle; dark felt, 30 × 10 and 80 × 13</td><td>The noodle stops the ball at hole 3's end; the felt goes on the first taxi and in hole 5's ball tray</td></tr>
<tr><td><b>For the printed parts</b></td><td>9 sets of M4 × 20 bolts, nuts and washers; 8 mm dowel, 30 long; 5-minute epoxy; superglue</td><td>The bolts are the loop's. The rest is for the statue and the seated passengers</td></tr>
<tr><td><b>Joining the boxes</b></td><td>About 30 flat steel plates, 10 long; 1.2 screws</td><td>Skip if they're joined already</td></tr>
<tr><td><b>To play with</b></td><td>Putters, balls, scorecards, pencils</td><td>Not reported as bought. 10 people play at once</td></tr>
<tr><td><b>Fixing</b></td><td>Screws 4 × 20, 4 × 30, 4 × 40, 4 × 50; small nails; 1 small angle bracket; wood glue; filler; primer; sandpaper; masking tape</td><td>Check what paint is left before buying more</td></tr></table>
<p class="cap" style="text-align:left">* Sing Mah Hup Kee's price list of 15 Dec. Nothing else here is priced, and no shop's stock is confirmed.</p>"""]
    return P


def write(pages, foot, title, pdf):
    body = "".join(f'<section class="page">{q}<div class="foot"><span>Mini golf · {foot}</span><span>{i + 1} / {len(pages)}</span></div></section>' for i, q in enumerate(pages))
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        page = os.path.join(td, "m.html")
        open(page, "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>{body}</html>')
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});"
              f"await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);"
              "const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((q,i)=>{const f=q.querySelector('.foot').getBoundingClientRect().top,r=q.getBoundingClientRect().right-50;let m=0,w=0;"
              "q.querySelectorAll(':scope>*:not(.foot)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));q.querySelectorAll('svg,table,img').forEach(e=>w=Math.max(w,e.getBoundingClientRect().right));return [i+1,Math.round((f-m)/3.78),Math.round((r-w)/3.78)]}));"
              "console.log('page:mm to spare below:beside  '+over.map(o=>o.join(':')).join('  '));"
              f"await p.pdf({{path:{pdf!r},preferCSSPageSize:true,printBackground:true}});await b.close();if(over.some(o=>o[1]<0||o[2]<-1)){{console.error('a page is too full');process.exit(3)}}}})()")
        r = subprocess.run(["node", "-"], input=js, text=True, capture_output=True)
        print(pdf, r.stdout.strip(), r.stderr.strip()[-600:])
        return r.returncode


def main():
    a = sys.argv[1:]
    get = lambda k, d: a[a.index(k) + 1] if k in a else d
    check()
    out = get("--out", None)
    pages, _ = pack(get("--to", "our woodworker"))
    bad0 = write(short(get("--to", "our woodworker")), f"cut list · {ISSUE} · mm", "Mini golf: cut list", os.path.join(out or os.path.join(M.ROOT, "for-the-carpenter", "new-wood"), "MiniGolf-Cut-List.pdf"))
    if not out:
        subprocess.run(["pdftoppm", "-r", "170", "-f", "6", "-l", "6", "-singlefile", "-png", os.path.join(M.ROOT, "for-the-carpenter", "new-wood", "MiniGolf-Cut-List.pdf"), os.path.join(M.ROOT, "holes", "08-midnight-pinball", "middle-box")], check=True, stderr=subprocess.DEVNULL)
        subprocess.run(["pdftoppm", "-r", "170", "-f", "7", "-l", "7", "-singlefile", "-png", os.path.join(M.ROOT, "for-the-carpenter", "new-wood", "MiniGolf-Cut-List.pdf"), os.path.join(M.ROOT, "holes", "03-loop", "how-the-loop-is-held")], check=True, stderr=subprocess.DEVNULL)
    bad = write(pages, f"new wood · {ISSUE} · mm", "Mini golf: new wood", os.path.join(out or os.path.join(M.ROOT, "for-the-carpenter", "new-wood"), "MiniGolf-New-Wood.pdf"))
    bad |= write(left(), f"what's left · {ISSUE} · cm", "Mini golf: what's left", os.path.join(out or os.path.join(M.ROOT, "docs"), "MiniGolf-Whats-Left.pdf"))
    sys.exit(bad | bad0)


if __name__ == "__main__":
    main()
