#!/usr/bin/env python3
"""The simple manuals (22 Dec), drawn from tools/make_skeleton_model.py: wood only for the carpenter, everything for the team.

Usage:  python3 tools/make_skeleton_pack.py
Writes, in for-the-carpenter/skeleton/:
  MiniGolf-Carpenter-Copy.pdf   wood only, mm: how every box goes together, then two pages a hole (cut, build)
  MiniGolf-Team-Copy.pdf        the same, plus a page a hole of what the team adds, in cm: the team's building manual
  MiniGolf-Extra-Boards.pdf     one page for a carpenter who already has earlier 24 Dec sheets
  MiniGolf-Woodcut-Sheets.pdf   only the cutting: what changed, then each hole's cut list, shapes and sheet layouts, in mm
  pictures/hole-NN-build.png, hole-NN-finished.png     the line drawings
Every picture is a render of the real 3D sizes, so a drawing can't disagree with the cut list. Needs numpy, Pillow, reportlab.
"""
import math, os, random, re, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M          # noqa: E402
import make_combined_cut_list as C       # noqa: E402  (its nesting: strips a panel saw can cut)
import paint                             # noqa: E402  (the team's colours, and what each goes on)

OUT = M.OUT
PIC = os.path.join(OUT, "pictures")
FD = "/usr/share/fonts/truetype/liberation/LiberationSans-"
pdfmetrics.registerFont(TTFont("R", FD + "Regular.ttf"))
pdfmetrics.registerFont(TTFont("B", FD + "Bold.ttf"))
PW, PH, MM = 595.28, 841.89, 72 / 25.4
MX = 40
SHEET_PRICE = 23.74
ISSUE = "24 Dec, issue 3"                     # printed on every page: raise it whenever a size or a letter changes


# ================================================================== the renderer ===============================
class Solid:
    """A flat shape pushed out along N: a board, or a team add-on."""

    def __init__(self, outline, o, U, V, N, t=12.0, cuts=(), rgb=None, letter=None):
        self.outline, self.o, self.U, self.V, self.N, self.t = outline, *(np.array(a, float) for a in (o, U, V, N)), t
        self.cuts, self.rgb, self.letter, self.thin = list(cuts), rgb, letter, False      # thin: a rope, drawn without a black outline


def of_piece(p, k=0.0, rgb=None, shift=(0, 0, 0)):
    o = [p.o[i] + k * p.push[i] + shift[i] for i in range(3)]
    return Solid(p.outline, o, p.U, p.V, p.N, M.T, [M.cut_poly(c) for c in p.cuts], rgb, p.letter)


WOOD = (0.97, 0.965, 0.95)


def render(solids, width=1500, az=-122, el=32, labels=True, only=None, ss=2, line=2.0, max_h=None):
    """Orthographic line art. az = where the viewer stands (degrees from +x), el = how high."""
    a, e = math.radians(az), math.radians(el)
    d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])      # towards the viewer
    r = np.array([-math.sin(a), math.cos(a), 0.0])
    u = np.cross(d, r)
    light = np.array([-0.35, -0.55, 0.9])
    light /= np.linalg.norm(light)
    faces = []                                     # (solid index, face index, ring, holes, normal)
    for si, s in enumerate(solids):
        ring = [s.o + p[0] * s.U + p[1] * s.V for p in s.outline]
        cuts = [[s.o + p[0] * s.U + p[1] * s.V for p in c] for c in s.cuts]
        up = s.t * s.N
        faces.append((si, 0, [p + up for p in ring], [[p + up for p in c] for c in cuts], s.N))
        faces.append((si, 1, ring, cuts, -s.N))
        for k, (loop, inner) in enumerate([(ring, False)] + [(c, True) for c in cuts]):
            cen = sum(loop) / len(loop)
            for j in range(len(loop)):
                p, q = loop[j], loop[(j + 1) % len(loop)]
                n = np.cross(q - p, s.N)
                L = np.linalg.norm(n)
                if L < 1e-9:
                    continue
                n /= L
                if (np.dot(n, (p + q) / 2 - cen) < 0) != inner and len(loop) < 60 and _convex(loop, s.N):
                    n = -n
                many = len(loop) > 12
                faces.append((si, 2 + 100 * k + (0 if many else j), [p, q, q + up, p + up], [], n))
    pts = np.array([p for f in faces for p in f[2]])
    X, Y = pts @ r, pts @ u
    pad = 36 * ss
    sc = (width * ss - 2 * pad) / (X.max() - X.min())
    if max_h and (Y.max() - Y.min()) * sc + 2 * pad > max_h * ss:
        sc = (max_h * ss - 2 * pad) / (Y.max() - Y.min())
    W, H = int((X.max() - X.min()) * sc + 2 * pad), int((Y.max() - Y.min()) * sc + 2 * pad)
    x0, y1 = X.min(), Y.max()

    def scr(p):
        return ((p @ r - x0) * sc + pad, (y1 - p @ u) * sc + pad)
    depth = np.full((H, W), -1e9)
    ids = np.zeros((H, W), np.int32)
    col = np.ones((H, W, 3), np.float32)
    for si, fi, ring, cuts, n in faces:
        nd = float(np.dot(n, d))
        if nd <= 1e-6:
            continue
        P2 = [scr(p) for p in ring]
        xs, ys = [q[0] for q in P2], [q[1] for q in P2]
        bx0, by0 = max(0, int(min(xs)) - 1), max(0, int(min(ys)) - 1)
        bx1, by1 = min(W, int(max(xs)) + 2), min(H, int(max(ys)) + 2)
        im = Image.new("1", (bx1 - bx0, by1 - by0))
        dr = ImageDraw.Draw(im)
        dr.polygon([(x - bx0, y - by0) for x, y in P2], fill=1)
        for c in cuts:
            dr.polygon([(x - bx0, y - by0) for x, y in map(scr, c)], fill=0)
        m = np.array(im)
        yy, xx = np.mgrid[by0:by1, bx0:bx1]
        a_, b_ = (xx - pad) / sc + x0, y1 - (yy - pad) / sc
        c0 = float(np.dot(n, ring[0]))
        z = (c0 - a_ * float(np.dot(n, r)) - b_ * float(np.dot(n, u))) / nd            # distance towards the viewer
        z = np.clip(z, min(float(p @ d) for p in ring), max(float(p @ d) for p in ring))
        win = m & (z > depth[by0:by1, bx0:bx1] + 0.05)
        depth[by0:by1, bx0:bx1][win] = z[win]
        ids[by0:by1, bx0:bx1][win] = (si + 1) * 1000 + fi
        base = np.array(solids[si].rgb or WOOD)
        col[by0:by1, bx0:bx1][win] = np.clip(base * (0.70 + 0.32 * max(0.0, float(np.dot(n, light)))), 0, 1)
    edge = np.zeros((H, W), bool)
    edge[:, 1:] |= ids[:, 1:] != ids[:, :-1]
    edge[1:] |= ids[1:] != ids[:-1]
    im = Image.fromarray((col * 255).astype(np.uint8))
    e_im = Image.fromarray((edge * 255).astype(np.uint8))
    from PIL import ImageFilter
    k = int(line * ss) // 2 * 2 + 1
    e_im = e_im.filter(ImageFilter.MaxFilter(max(3, k)))
    ropes = [i + 1 for i, s in enumerate(solids) if s.thin]
    own = im.copy() if ropes else None
    im.paste((25, 25, 25), mask=e_im)
    if ropes:
        im.paste(own, mask=Image.fromarray((np.isin(ids // 1000, ropes) * 255).astype(np.uint8)))
    im = im.resize((W // ss, H // ss), Image.LANCZOS)
    if labels:
        _labels(im, ids[::ss * 2, ::ss * 2] // 1000, solids, only)
    return im


def _convex(loop, N):
    s = [np.dot(np.cross(loop[i] - loop[i - 1], loop[(i + 1) % len(loop)] - loop[i]), N) for i in range(len(loop))]
    return all(x >= -1e-6 for x in s) or all(x <= 1e-6 for x in s)


def _labels(im, who, solids, only):
    """A letter on every board that shows enough of itself, at the middle of its biggest visible patch (who is 1/2 scale)."""
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype(FD + "Bold.ttf", 30)
    placed, done = [], set()
    cand = []
    for si, s in enumerate(solids):
        if not s.letter:
            continue
        m = who == si + 1
        if m.sum() < 60:
            continue
        # erode until almost nothing is left: the last survivors are the middle of the widest part
        keep, r = m, 0
        while True:
            n = keep.copy()
            n[1:] &= keep[:-1]
            n[:-1] &= keep[1:]
            n[:, 1:] &= keep[:, :-1]
            n[:, :-1] &= keep[:, 1:]
            if not n.any():
                break
            keep, r = n, r + 1
        ys, xs = np.nonzero(keep)
        cand.append((r, si, s.letter, xs * 2, ys * 2))
    cand.sort(key=lambda c: -c[0])
    for r, si, L, xs, ys in cand:
        mid = np.argsort(np.abs(xs - np.median(xs)) + np.abs(ys - np.median(ys)))
        for i in mid[:: max(1, len(mid) // 60)]:
            x, y = float(xs[i]), float(ys[i])
            if all((x - a) ** 2 + (y - b) ** 2 > 48 ** 2 for a, b in placed):
                break
        else:
            if L in done:
                continue
        placed.append((x, y))
        done.add(L)
        dr.ellipse((x - 21, y - 21, x + 21, y + 21), fill="white", outline=(25, 25, 25), width=3)
        dr.text((x, y - 1), L, font=f, fill=(25, 25, 25), anchor="mm")
    missing = {s.letter for s in solids if s.letter} - done
    if missing and only is None:
        raise SystemExit(f"no room to label {missing}")


# ================================================================== what the team adds, as simple shapes =======
GRASS, STEEL = paint.rgb("grass"), (0.6, 0.6, 0.62)


def ngon(r, n=32, cx=0.0, cy=0.0, a0=0.0):
    return [(cx + r * math.cos(a0 + 2 * math.pi * i / n), cy + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]


def block(x0, x1, y0, y1, z0, z1, rgb):
    return Solid([(0, 0), (x1 - x0, 0), (x1 - x0, y1 - y0), (0, y1 - y0)], (x0, y0, z0), M.X, M.Y, M.Z, z1 - z0, rgb=rgb)


def post(x, y, z0, z1, d, rgb, n=24):
    return Solid(ngon(d / 2, n), (x, y, z0), M.X, M.Y, M.Z, z1 - z0, rgb=rgb)


DZ = M.DECK - 100                    # the add-ons below were placed for a deck 100 high; they rise with it


def cover(p, rgb, t=8):
    """Grass (or road, or vinyl) lying on a deck."""
    s = of_piece(p, rgb=rgb)
    s.o = s.o + 12 * s.N
    s.t, s.letter, s.fixed, s.on = t, None, True, p
    return s


def person(x, y, z, rgb, sit=False):
    h = 170 if sit else 280
    return [block(x - 32, x + 32, y - 28, y + 28, z, z + h * 0.8, rgb), post(x, y, z + h * 0.8, z + h, 44, (0.93, 0.78, 0.65), 16)]


def named(s, name, stand_in=False, skin=None):
    """name: shown when you tap it in 3D. stand_in: a plain shape for a printed part. skin: paint on this board, not a thing of its own."""
    s.name, s.stand_in, s.skin = name, stand_in, skin
    if skin is not None:
        s.fixed = True
    return s


def rope(pts, r, rgb, name):
    """A rope through the points, as short straight rods."""
    out = []
    for a, b in zip(pts, pts[1:]):
        d = np.subtract(b, a).astype(float)
        L = np.linalg.norm(d)
        d /= L
        U = np.cross(d, (0.0, 1.0, 0.0))
        U = U / np.linalg.norm(U)
        out.append(named(Solid(ngon(r, 8), a, U, np.cross(d, U), d, L, rgb=rgb), name))
        out[-1].fixed = out[-1].thin = True
    return out


def bridge_ropes(gap=100):
    """Hole 7's ropes, as lines of points: (main ropes, hangers). Every rope starts and ends on the bridge box, so it travels in one piece."""
    x0, x1 = M.TOWERS
    top, low, eye, knot = M.DECK + M.TOWER_H + 6, M.DECK + 100, M.DECK, M.DECK - 6      # leg tops, lowest point, the holes in the bridge for the main ropes, its edge for the hangers
    a0, a1, mid, half = 750, 2450, (x0 + x1) / 2, (x1 - x0) / 2
    span = lambda x: low + (top - low) * ((x - mid) / half) ** 2
    back = lambda x: eye + (top - eye) * ((x - a0) / (x0 - a0) if x < mid else (a1 - x) / (a1 - x1))
    main, hang = [], []
    for y in (112, -112):
        in_ = math.copysign(85, y)
        main.append([(a0, in_, eye), (x0, y, top)] + [(x, y, span(x)) for x in np.linspace(x0, x1, 25)[1:]] + [(a1, in_, eye)])
        side_ = [a0 + (x0 - a0) * k / 3 for k in (1, 2)]
        for x in side_ + list(np.arange(x0 + gap, x1 - 1, gap)) + [2 * mid - x for x in side_[::-1]]:
            hang.append([(x, y, span(x) if x0 < x < x1 else back(x)), (x, math.copysign(101, y), knot)])
    return main, hang


def taxi_paint(P):
    """Windows, wheels and a row of checks, painted on both faces of each taxi."""
    dark, light = paint.rgb("darkgrey"), paint.rgb("lightgrey")
    halves, out = [p for p in P if p.kind == "Taxi half"], []
    shapes = [([(76, 56), (97, 92), (145, 92), (145, 56)], dark, "Taxi window"), ([(155, 56), (155, 92), (203, 92), (224, 56)], dark, "Taxi window")]
    shapes += [([(82 + 20 * i, 38), (92 + 20 * i, 38), (92 + 20 * i, 47), (82 + 20 * i, 47)], dark, "Checks") for i in range(7)]
    shapes += [(ngon(r, 28, u, 21), c, "Wheel") for u in (52, 248) for r, c in ((20, dark), (8, light))]
    for near, far in zip(halves[::2], halves[1::2]):
        for p, x in ((near, near.o[0] - 1.2), (far, far.o[0] + M.T)):
            for o, c, n in shapes:
                hub = n == "Wheel" and c == light
                s = Solid(o, (x - (0.6 if hub and p is near else 0), p.o[1], p.o[2]), M.Y, M.Z, M.X, 1.8 if hub else 1.2, rgb=c)
                out.append(named(s, n, skin=p))
    return out


# ------------------------------------------------------------------ hole 6: the three crossing half pipes (round 4, the team, 17 Dec; back since 24 Dec)
# Round 4's routes, cm: s along the box from the mouths, u across from the left rail, h the pipe's floor above the green's plywood.
# Left and middle run on top, 5 degrees to a bend, then steeper; the right mouth's ball drops onto the third, which crosses under both.
PIPE_OD, PIPE_ID = 110, 103.6                        # "4-inch" uPVC drainage pipe, about 3.2 wall (docs/shopping-list.md), sawn in half lengthways
BENDS = {"left": 54, "middle": 34}                   # middle was 28: at 34 its stand clears the low pipe, and it clears the low pipe by more
_MOUTH, _EXIT = {"left": 12, "middle": 30, "right": 48}, {"left": 32, "middle": 52, "right": 8}
_run = lambda n: math.hypot(70, _EXIT[n] - _MOUTH[n]) / 70


def pipe_h(n, s):
    if n == "right":
        return 6.5 - (s - 5) * 5.4 / 65
    k = BENDS[n]
    hk = 14 - k * _run(n) * math.tan(math.radians(5))
    return 14 - s * _run(n) * math.tan(math.radians(5)) if s <= k else hk - (hk - 1.1) * (s - k) / (70 - k)


def pipe_at(n, s):
    """The middle of the full pipe at s, in the model's mm."""
    return (1200 + 10 * s, 300 - 10 * (_MOUTH[n] + (_EXIT[n] - _MOUTH[n]) * s / 70), M.DECK + 10 * pipe_h(n, s) + PIPE_ID / 2)


PIPES = {n: [pipe_at(n, s) for s in [1.2] + ([BENDS[n]] if n in BENDS else []) + [69.6]] for n in ("left", "middle", "right")}
PIPE_COL = {"left": "blue", "middle": "red", "right": "yellow"}      # the colour round each mouth; the pipes themselves stay unpainted
STANDS = {"left front": ("left", 5.5), "middle front": ("middle", 5.5), "left bend": ("left", 54), "middle bend": ("middle", 34)}     # printed, on the box floor


def half_pipe(a, b, col, name, ro=PIPE_OD / 2, ri=PIPE_ID / 2):
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b - a)
    d = (b - a) / L
    U = np.cross((0, 0, 1.0), d)
    U /= np.linalg.norm(U)
    arc = [math.pi + math.pi * k / 16 for k in range(17)]
    o = [(ro * math.cos(t), ro * math.sin(t)) for t in arc] + [(ri * math.cos(t), ri * math.sin(t)) for t in arc[::-1]]
    s = named(Solid(o, a, U, np.cross(d, U), d, L, rgb=col), name)
    s.fixed = True
    return s


def pipe_solids():
    return [half_pipe(a, b, paint.rgb(PIPE_COL[n]), f"Half pipe from the {n} mouth") for n, p in PIPES.items() for a, b in zip(p, p[1:])]


def funnel_wedges():
    """Round 4's funnel on the tee, printed: 8 open at each mouth, so a putt a little off line still goes in. Plan triangles in mm, on the grass."""
    tri = lambda y0, y1, tip: [(1200, 300 - 10 * y0), (1080, 300 - 10 * tip), (1200, 300 - 10 * y1)]
    return [tri(0, 8, 0), tri(16, 26, 21), tri(34, 44, 39), tri(52, 60, 60)]


def pipe_extras():
    """The foam on the stop board, the printed stands (as plain blocks here) and the funnel wedges."""
    v = next(p for p in M.HOLES[6]() if p.kind == "Stop board")
    out = [named(block(v.o[0] - 10, v.o[0], v.o[1], v.o[1] + v.L, v.o[2], v.o[2] + v.W, (0.2, 0.2, 0.22)), "Foam on the stop board")]
    for n, (pipe, s) in STANDS.items():
        x, y, z = pipe_at(pipe, s)
        out.append(named(block(x - 17, x + 17, y - 29, y + 29, M.FLOOR_TOP(x), z - PIPE_OD / 2 - 1, (0.45, 0.47, 0.5)), "Pipe stand, 3D printed", True))
    for t in funnel_wedges():
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(t, t[1:] + t[:1]))
        out.append(named(Solid(t if area > 0 else t[::-1], (0, 0, M.DECK + 150), M.X, M.Y, M.Z, 40, rgb=paint.rgb("brown")), "Funnel wedge, 3D printed", True))
    for s in out:
        s.fixed = True
    return out


def curtain():
    out = [named(block(1897, 1899, -300 + 30 * i + 1, -300 + 30 * i + 29, 180, M.EXIT_Z + 12, (0.1, 0.1, 0.11)), "Felt curtain") for i in range(20)]
    for s in out:
        s.fixed = True
    return out


def train_paint(P):
    """Hole 4's windows, doors, stripe and front, painted on the plain walls: thin patches, each on its own board."""
    dark, white, blue, yel = (paint.rgb(k) for k in ("darkgrey", "white", "blue", "yellow"))
    out, doors = [], (300, 1200, 2400, 3300)
    lights = ((20, 160), (440, 1060), (1340, 2260), (2540, 3160), (3440, 3580))              # the wall between the doors: windows
    for i in (1, 2, 3):
        lo, hi = 1200 * (i - 1), 1200 * i
        for s in (1, -1):
            wall = next(p for p in P if p.box == f"Box {i}" and p.kind == "Side wall" and p.o[1] * s > 0)

            def patch(a, b, z0, z1, rgb, name, inside, lift=0.0):
                a, b = max(a, lo), min(b, hi)
                if b - a > 1:
                    y = sorted((s * (300 - 1.5 - lift), s * 300) if inside else (s * 312, s * (312 + 1.5 + lift)))
                    out.append(named(block(a, b, *y, z0, z1, rgb), name, skin=wall))
            for a, b in lights:
                patch(a - 15, b + 15, 190, 222, blue, "Blue stripe", False)
                n = max(1, round((b - a) / 300))
                w = (b - a) / n
                for k in range(n):
                    patch(a + k * w + 10, a + (k + 1) * w - 10, 262, 378, dark, "Window", False)
                    patch(a + k * w + 10, a + (k + 1) * w - 10, 292, 385, dark, "Window", True)
            for d in doors:
                for a, b in ((d - 120, d - 3), (d + 3, d + 120)):
                    patch(a, b, 60, 398, white, "Door", False)
                    patch(a, b, 268, 400, white, "Door", True)
                    patch(a + 24, b - 24, 250, 372, dark, "Door window", False, 0.7)
                    patch(a + 24, b - 24, 300, 385, dark, "Door window", True, 0.7)
    front = max((p for p in P if p.kind == "End wall"), key=lambda p: p.o[0])
    x = front.o[0] + 12
    face = lambda y0, y1, z0, z1, rgb, name, lift=0.0: out.append(named(block(x, x + 1.5 + lift, y0, y1, z0, z1, rgb), name, skin=front))
    face(-312, -100, 190, 222, blue, "Blue stripe")
    face(100, 312, 190, 222, blue, "Blue stripe")
    face(-90, 90, 60, 398, white, "Cab door")
    face(-60, 60, 255, 370, dark, "Cab window", 0.7)
    for y in (-205, 205):
        face(y - 70, y + 70, 262, 378, dark, "Cab window")
        out.append(named(Solid(ngon(32, 32), (x, y, 130), M.Y, M.Z, M.X, 1.5, rgb=yel), "Headlight", skin=front))
    return out


def dressed(h, P):
    """The hole painted (tools/paint.py) and with the team's add-ons in place: a picture for the team, not a part list."""
    RED, BLUE, YEL, WHITE, TEAL = *(paint.rgb(k) for k in ("red", "blue", "yellow", "white")), (0.45, 0.72, 0.65)
    S = []
    for p in P:
        coat = paint.on_wood(h, p)
        S.append(of_piece(p, rgb=coat and paint.rgb(coat)))
        S[-1].letter = None
    kind = lambda k: next(p for p in P if p.kind == k)
    decks = [p for p in P if p.N[2] > 0.9 and ("eck" in p.kind or p.kind in ("Ramp", "Island top", "Lane base", "Bridge"))]
    if h in paint.TURF:
        for p in decks:
            c = named(cover(p, GRASS), "Grass")
            if p.kind == "Lane base":
                c.outline = [(12, 12), (1500, 12), (1500, 612), (12, 612)]
            S.append(c)
    if h == 1:
        cx = 2250 + 600
        S.append(named(Solid(ngon(820, 8, a0=math.pi / 8), (cx, 0, -3), M.X, M.Y, M.Z, 3, rgb=BLUE), "Blue mat"))
        S[-1].fixed = True
        S.append(named(post(cx, 0, 108, 200, 160, (0.75, 0.75, 0.72)), "Pipe under the statue"))
        S += [named(s, "Statue", True) for s in (
            block(cx - 60, cx + 60, -60, 60, 200, 300, TEAL), post(cx, 0, 300, 610, 110, TEAL), post(cx, 0, 610, 690, 70, TEAL),
            post(cx, 0, 690, 706, 110, TEAL, 7), block(cx - 14, cx + 14, -76, -48, 520, 760, TEAL), post(cx, -62, 760, 800, 46, YEL, 10))]
    if h == 2:
        for x, y in ((1132, 389), (1944, 0), (2725, -389), (3525, 389)):
            S.append(named(Solid(ngon(205, 48), (x - 27, y, 205), M.Y, M.Z, M.X, 54, [ngon(168, 48)], (0.16, 0.16, 0.18)), "Bike wheel"))
            S.append(named(Solid(ngon(24, 16), (x - 40, y, 205), M.Y, M.Z, M.X, 80, rgb=STEEL), "Bike wheel"))
            for k in range(8):
                a = math.pi * k / 4
                c, s = math.cos(a), math.sin(a)
                S.append(named(Solid([(20, -2.5), (170, -2.5), (170, 2.5), (20, 2.5)], (x - 3, y, 205), (0, c, s), (0, -s, c), M.X, 6, rgb=STEEL), "Bike wheel"))
    if h == 3:
        S += taxi_paint(P)
        for x in (150, 800):                                 # two dashes down the middle of the road, up to the loop (team's sketch)
            S.append(named(block(x, x + 500, -25, 25, M.DECK, M.DECK + 1, WHITE), "Road marking", skin=kind("Deck, box 1")))
        S += [named(s, "Loop", True) for s in (
            Solid(ngon(226, 48), (1720, 65 - 60, 100 + 212), M.X, M.Z, (0, -1, 0), 110, [ngon(208, 48)], RED), block(1491, 1949, -134, 134, 100, 112, RED))]
        for s in (1, -1):
            v = np.array([450, -s * 235 + (65 if s > 0 else 65), 0.0])
            v[1] = (65 + s * 60) - s * 300
            L = np.linalg.norm(v)
            v /= L
            S.append(named(Solid([(0, 0), (L, 0), (L, 100), (0, 100)], (1050, s * 300, 100), tuple(v), M.Z, tuple(np.cross(v, M.Z)), 12,
                                 rgb=paint.rgb("lightgrey")), "Funnel board"))
    if h == 4:
        S += train_paint(P)
        for x, l in ((750, 300), (1100, 390), (1650, 390), (2000, 210), (2500, 390), (2900, 300)):
            S.append(named(post(x, 300 - l, 0, 350, 20, (0.8, 0.82, 0.85), 12), "Pole, metal tube"))
        ORA, PUR = (0.93, 0.55, 0.25), (0.55, 0.38, 0.7)
        for x, y, c, sit in ((750, -45, ORA, 0), (1100, -45, BLUE, 0), (2000, 45, ORA, 0), (1400, 40, PUR, 0), (2400, 165, (0.4, 0.62, 0.4), 0),
                             (750, 160, RED, 1), (1650, -160, PUR, 1)):
            S += [named(s, "Passenger", True) for s in person(x, y, 101, c, sit)]
    if h == 5:
        S.append(named(cover(kind("Ball tray"), (0.25, 0.27, 0.33), 6), "Felt in the ball tray"))
    if h == 6:                                               # one colour a tunnel: down the front round its mouth, and along the lid
        S += pipe_solids() + pipe_extras() + curtain()
        front, lid, up = kind("Tunnel front"), kind("Lid"), M.DECK - 100
        z0, z1, z2 = 240 + up, 370 + up, 382 + up            # the tee deck, the top of the sides, the top of the lid
        for key, y0, y1, mouth in (("blue", 100, 312, 180), ("red", -100, 100, 0), ("yellow", -312, -100, -180)):
            c, n, m = paint.rgb(key), f"{key.capitalize()} tunnel", 340 + up       # beside the tee's rails (up to m) only 600 is free
            a, b = max(y0, -300), min(y1, 300)
            face = [(a, z0), (b, z0), (b, m), (y1, m), (y1, z1), (y0, z1), (y0, m), (a, m)]
            S += [named(Solid(face, (1198.5, 0, 0), M.Y, M.Z, M.X, 1.5, [ngon(54, 40, mouth, 295 + up)], c), n, skin=front),
                  named(block(1198.5, 1200, y0, y1, z1, z2, c), n, skin=lid), named(block(1198.5, 1900, y0, y1, z2, z2 + 1, c), n, skin=lid)]
    if h == 7:
        main, hang = bridge_ropes()
        for line in main:
            S += rope(line, 5, RED, "Main rope")
        for line in hang:
            S += rope(line, 2, RED, "Hanger")
    if h == 8:
        cols = [RED, (0.95, 0.55, 0.16), (0.2, 0.66, 0.88), (0.6, 0.35, 0.8)] * 2
        for (x, y), c in zip([(440, 250), (530, 600), (720, 155), (790, 520), (1610, 280), (1680, 645), (1870, 200), (1960, 550)], cols):
            S.append(named(post(x, 400 - y, 100, 258, 110, c, 48), "Cylinder, 3D printed"))
        hump = [(600 * i / 24, 25 * (1 - math.cos(2 * math.pi * i / 24))) for i in range(25)][::-1]
        S.append(named(Solid(hump, (900, 120, 100), M.X, M.Z, (0, -1, 0), 240, rgb=BLUE), "Centre ramp"))
        for x, y in ((300, 0), (1550, 0), (850, 800), (2100, 800)):
            s = -1 if y == 0 else 1
            S.append(named(Solid([(0, 0), (200, 0), (100, s * 100)] if s > 0 else [(0, 0), (100, -100), (200, 0)], (x - 100, 400 - y, 100), M.X, M.Y, M.Z, 84,
                                 rgb=YEL), "Wedge"))
        sky = [(0, 0), (824, 0), (824, 330), (740, 330), (740, 420), (650, 420), (650, 300), (560, 300), (560, 470), (500, 540), (440, 470), (440, 350),
               (330, 350), (330, 450), (240, 450), (240, 300), (120, 300), (120, 390), (0, 390)]
        S.append(named(Solid(sky, (2412, -412, 0), M.Y, M.Z, M.X, 10, rgb=(0.16, 0.2, 0.36)), "Skyline sign"))
    for s in S[len(P):]:
        if not getattr(s, "fixed", False):
            s.o = s.o + np.array([0.0, 0.0, DZ])
    return S


# ================================================================== sheet layouts, hole by hole ================
BLANKS = {(1, "Ramp side"): (750, 112 + M.RAIL + 3), (5, "Ramp side"): (1360, 487)}      # two from one blank, one slanted cut


def cut_pieces(h, P):
    out, done = [], {}
    for p in P:
        L, W, two = max(p.L, p.W), min(p.L, p.W), ""
        if (h, p.kind) in BLANKS:
            done[p.letter] = done.get(p.letter, 0) + 1
            if done[p.letter] % 2 == 0:
                continue
            L, W = BLANKS[h, p.kind]
            two = " ×2"
        out.append(dict(L=L / 10, W=W / 10, rot=L <= 1220, hole=h, id=p.letter + two, cut=(L, W)))
    return out




def nest(h, P):
    rng, best = random.Random(5), None
    for _ in range(700):
        sh = C._pack(cut_pieces(h, P), rng, rng.choice((0, 0.05, 0.15, 0.3, 0.6)), rng.choice((0.0, 0.3, 0.6, 0.8, 1.0)))
        strips = sum(len(s.strips) for s in sh)
        blocks = sum(len(st["stacks"]) for s in sh for st in s.strips)
        score = (len(sh), round(min(C.used(s) for s in sh) / 1500), strips + blocks)
        if best is None or score < best[0]:
            best = (score, sh)
    sh = sorted(best[1], key=lambda s: -C.used(s))
    n = sum(len(sk["items"]) for s in sh for st in s.strips for sk in st["stacks"])
    assert n == len(cut_pieces(h, P))
    return sh


# ================================================================== words ======================================
SIZE = {1: "3450 × 1200 × 265", 2: "4824 × 1224 × 265", 3: "3324 × 624 × 265", 4: "3624 × 624 × 415", 5: "2540 × 824 × 980", 6: "L-shape, 2524 × 2424 × 447",
        7: "3624 × 824 × 753", 8: "2424 × 824 × 265"}
IS = {1: "A flat lane, a ramp and an eight-sided island", 2: "Four square boxes in a row", 3: "Two long boxes in a row", 4: "Three boxes in a row, with walls and benches",
      5: "A flat lane and a ramp with six ball holes", 6: "A high box, a pipe box and two low boxes round a corner", 7: "Two platforms with a free-standing bridge between them",
      8: "Two boxes in a row"}
VIEW = {1: dict(), 2: dict(), 3: dict(), 4: dict(el=40), 5: dict(az=-128), 6: dict(az=-140, el=36), 7: dict(), 8: dict()}
# [Piece name] becomes that piece's letter, looked up in the model, so the words can't drift from the cut list.
STEPS = {
    1: ["Lane: screw both [Lane side board] and [Lane end board] on top of the edges of [Lane base], from underneath: glue, and one screw every 150. Sink the screw heads: this board lies flat on the floor.",
        "Ramp: stand [Low ramp support] 370 from the low end and [High ramp support] 736 from the low end, between the two sides [Ramp side]. Lay the ramp [Ramp] on them, its low edge on the floor. Screw down, then through the sides into the ends of both supports and the edges of the ramp.",
        "Island: make a frame from two [Island long piece] with three [Island cross piece] between them, one at each end and one in the middle. Centre the top [Island top] on it, so it sticks out 170 on every side. Screw down.",
        "Leave the lane, the ramp and the island as three separate parts."],
    2: ["Make four boxes the standard way: three [Cross piece] under each deck, one [Side board] on each side.",
        "In order from the tee: decks [Deck, box 1], [Deck, box 2], [Deck, box 3], [Deck, box 4]. Turn each one so its TEE END faces the tee.",
        "Screw one [End board] across the tee end of the first box and one across the far end of the last.",
        "Leave the four boxes separate."],
    3: ["First box: deck [Deck, box 1], sides [Side board, box 1]. The near faces of its four [Cross piece] are 0, 757, 1514 and 1684 from the tee end.",
        "Second box: deck [Deck, box 2], sides [Side board, box 2]. The near faces of its four [Cross piece] are 24, 194, 884 and 1568 from the notched end.",
        "Two cross pieces sit close together at each notch, on purpose. They hold a part we fit.",
        "Screw one [End board] across the two outer ends, not at the notches. Leave the two boxes separate, and keep the two pieces you cut out of the notches for us.",
        "Taxis: glue the four [Taxi half] face to face in pairs, edges level. That makes two taxis, 24 thick. Leave them loose: we paint them and put them on the road."],
    4: ["Make three boxes the standard way: three [Cross piece] under each deck, one [Side wall] on each side. Decks in order from the tee: [Deck, box 1], [Deck, box 2], [Deck, box 3].",
        "Benches, one along each wall: one [Bench front] stands on the deck, its aisle side 90 from the wall. Screw it on from underneath before the deck goes in. Lay one [Bench top] on it, against the wall. Screw down into the front, and through the wall into the top.",
        "Screw one [End wall] across the tee end of the first box and one across the far end of the last.",
        "Leave the three boxes separate."],
    5: ["Lane: screw both [Lane side board] and [Lane end board] on top of the edges of [Lane base], from underneath: glue, and one screw every 150, heads sunk.",
        "Ramp: between the two sides [Ramp side], stand [Low ramp support] 537 from the low end and [High ramp support] 1208 from the low end. Screw through the sides into their ends.",
        "Lay the ramp [Ramp] on them, its low edge on the floor. Screw down, and through the sides into its edges.",
        "Ball tray [Ball tray]: level, behind the top of the ramp, its top face 192 above the floor. Screw through the sides.",
        "Back board [Back board]: upright between the sides at the far end. Screw through the sides. Leave the lane and the ramp separate."],
    6: ["High box: deck [Deck] on three [Tall cross piece], one [Tee side board] on each side, [Tee end board] across the tee end. The deck's top is 305 up.",
        "Pipe box: front [Tunnel front] between the two sides [Tunnel side], its holes 360 up. One [Cross piece] 4 in from the low end. [Exit board] upright above it, level with the tops of the sides, its bottom edge 305 up from the floor. [Floor support] 12 behind the front. Screw through the sides into the ends of all four. Lay the box floor [Box floor] on [Floor support] and [Cross piece], no screws: we take it out to fit the pipes, and pack its low end up 8. The lid [Lid] just rests on top, no screws.",
        "Low boxes, the standard way: decks [Deck] and [Deck, green 2] on three [Cross piece] each. [Side board] goes along the outside of both and the inside of the second; [Short side board] inside the first, flush with the end that meets the second box, which leaves 612 open for the pipe box: screw it to the last [Cross piece] and into the deck's edge. [Corner end board] at the corner, [End board] at the far end.",
        "Leave [Stop board], [Wall], [Kicker], [Bank] and [Bank back] loose: we fit them.",
        "[Angled board] stands on the first low deck at 45° across the corner, touching both sides 300 from the corner. Screw it on from underneath before the deck goes in. Leave the four parts separate."],
    7: ["First box: deck [Tee deck] on two [Cross piece], one [Tee side board] on each side, [End board] across the back.",
        "The bridge, on a bench, upside down: stand the seven [Bridge support] across [Bridge], exactly as wide as it is. One flush with each end, the other five with their middles 300, 600, 900, 1200 and 1500 from one end. Glue, and 2 screws into each through the bridge.",
        "The towers: glue the [Tower leg half] face to face in pairs: four legs, 24 thick. Two stand tight against the bridge's edges at the support 300 from one end, two at the support 300 from the other end, their feet level with the bottom of the supports. Glue, three 50 screws through each leg into the end of its [Bridge support], and one into the edge of the bridge. Three [Tower bar] between each pair of legs, their bottom edges 180, 350 and 490 above the bridge's top: glue, and one 50 screw through each leg into each end.",
        "Last box: deck [Goal deck] on three [Cross piece], near faces 0, 394 and 1088 from the bridge end, clear of the cup hole. One [Goal side board] on each side, [End board] across the back.",
        "Leave the three parts separate."],
    8: ["Make two boxes the standard way: three [Cross piece] under each deck, one [Side board] on each side.",
        "First box: deck [Deck, box 1]. Last box: deck [Deck, box 2], turned so the cup hole is near the far end.",
        "Screw one [End board] across the tee end of the first box and the far end of the last.",
        "Leave the two boxes separate."],
}


def steps(h, P):
    L = {p.kind: p.letter for p in P}
    return [re.sub(r"\[([^\]]+)\]", lambda m: L[m.group(1)], s) for s in STEPS[h]]


# team page: (what, size in cm, how) ; then notes
ADD = {
    1: [("Statue, 3D printed", "60 tall", "On a 10 piece of 160 mm pipe in the middle of the island. Screw into the cross piece under it."),
        ("Grass", "lane 60 × 150, ramp 60 × 77, island 120 × 120", "One strip over the lane-to-ramp joint."),
        ("Blue mat and lawn edging", "a ring 20 wide", "On the floor round the island: water, +1."),
        ("Cup", "plastic tub, about 12 across, 6 deep", "Taped or stapled under the hole, felt in the bottom, as on hole 5. The holes are now 108, so 110 mm pipe no longer fits through."),
        ("4 flat steel plates", "about 10 long", "Lane to ramp: on the outside of the side boards. Ramp to island: on top, bent to the slope, under the grass.")],
    2: [("4 bike wheels, 16 inch", "38–42 across, tyre at most 5.5", "Stand each on something 6.5 high under the slot (a clay brick laid flat is about 6.5: measure it), long side along the slot. On the floor they would jam in the slot, now the deck is higher. Suggested: two guides, 28 × 8, under each slot, from sheet 4's leftover. Every step: holes/02-bike-wheels/wheel-fit.png."),
        ("3 printed fillers", "as already designed", "Between wheel and rail on wheels 1, 3 and 4. Measure the real wheels before printing."),
        ("Grass", "120 × 480", "Lay it before the wheels, over the slots. Cut an opening for the tyre at each end of a slot and a slit between them. Fold the two flaps back, drop the wheel in, pack foam beside the spokes, fold the flaps down."),
        ("Cup; 6 flat steel plates", "", "Plates: outside, one each side of every joint.")],
    3: [("Loop, 3D printed", "42 across", "Its two base halves drop into the notch and screw into the two cross pieces under it (30 and 200 mm from the joint)."),
        ("Place and paint the 2 taxis", "30 × 10, 2.4 thick", "The carpenter cuts and glues them. Yellow, with dark grey windows, wheels and checks. First at 245 from the tee end by the right rail, with felt on its tee side; second at 295 by the left rail (73 and 123 from the second box's notched end). Screw up from under the deck, 0.6 from one face, not into the glue line."),
        ("2 funnel boards", "60 × 10, trim to fit", "From the rails at 105 to the loop's mouth at 150."),
        ("Road paint, felt, foam at the end", "", "As before."),
        ("Cup; 2 flat steel plates", "", "")],
    4: [("Windows, doors, stripe and front", "windows about 29 × 12, doors 24 wide", "Painted, not printed: no print shop needed over Christmas. Mask with tape. Doors at 30, 120, 240 and 330 from the tee end, inside and outside. Two yellow headlights at the cup end."),
        ("6 poles, 20 mm tube", "41.5 long", "Through the holes, down to the floor."),
        ("6 wood blocks", "about 9 × 9 × 7 or taller, a 21 mm hole", "Cut from a fence post. Screw one under the deck at each pole: 12 mm of plywood alone won't hold a pole that gets knocked."),
        ("7 printed passengers", "", "Set their places in the play test, then screw down."),
        ("Printed seat covers", "", "Blue. The first to drop if time is short: the benches are painted blue anyway."),
        ("Cup; 4 flat steel plates", "", "")],
    5: [("6 plastic tubs", "about 12 across, at most 7 deep, narrower at the bottom", "One under each ball hole, taped or stapled to the underside: a takeaway tub works. They replace 30 small box pieces."),
        ("Scores 1–6, paint, sign lettering", "", "Top hole 1, then 2 to 6 as on hole 5's plan."),
        ("Varnish on the lane and ramp", "2 or 3 coats, clear", "They stay bare wood on show: better face up, no pencil marks. Sand the holes' edges and the joint at the ramp's foot."),
        ("Felt in the ball tray; 2 steel plates", "", "")],
    6: [("3 crossing half pipes", "110 mm drainage pipe, 1.7 m, sawn in half lengthways", "How to cut, fit and test them: pages 5 to 7 of the bridge, taxi and pipe plans."),
        ("4 stands and 4 wedges", "3D printed, about 5 hours", "Stands hold the two upper pipes. Wedges funnel the ball into the mouths."),
        ("Stop board [V], wall [W], kicker [X], bank [Y] and [Z]", "the carpenter cuts them", "[V] goes in the box, with 1 cm of foam. The rest stand on the grass in the corner: test first, then screw."),
        ("Grass", "60 × 120, 60 × 240", "The tee and the green. None inside the box."),
        ("Stripes on the lid and front", "about 20 wide each", "Straight along the lid from each mouth. A bluff: no pipe goes straight."),
        ("Black felt curtain", "60 × 15, cut into strips 3 wide", "Stapled behind the exit board, down to just above the grass."),
        ("Cup; 5 flat steel plates, 1 angle bracket", "", "The bracket goes in the inside corner, where the green meets the pipe box."),
        ],
    7: [("Paint, no grass", "both decks and the bridge", "All one level, so the ball meets no step. Paint is faster than grass: try it in the play test."),
        ("2 main ropes, 30 hangers, 4 screw eyes", "8 m of 8 mm rope, 20 m of 3 to 4 mm cord", "How to hang them: page 3 of the bridge, taxi and pipe plans. LED string along the ropes if you like."),
        ("Join the three parts", "8 screws, 4 × 20", "Do this first at the venue: alone, the bridge tips over easily. Screw each end support to the platform behind it, 4 an end, from under the bridge. Double-sided tape under the tower feet."),
        ("Rules (Claude's suggestion)", "", "Ball falls off: 1 extra stroke, play it again. Ball stops on the bridge: back to its start, no extra stroke, because the ropes block a putter."),
        ("Cup", "", "")],
    8: [("8 cylinders, 3D printed", "11 across, 15.8 tall", "Not modelled yet; 110 mm pipe does the same job. Find their places with loose posts first; the frame no longer waits for that."),
        ("Centre ramp", "60 × 24, 5 high", "Lifts off."),
        ("4 yellow wedges", "20 × 10 × 8", ""),
        ("Skyline sign", "82 × 30 or taller", "Foam board is enough: nothing hits it."),
        ("Paint, no grass", "the whole lane", "Balls run much further on paint than on grass. Mix fine sand into the last coat for grip, and level the lane at set-up."),
        ("Cup; 2 flat steel plates", "", "")],
}
CHANGED = {
    1: ["No long ribs under the island, no thin skirt round it, no triangular ribs under the ramp. Three plain supports do it.",
        "The island's edge now overhangs its frame by 17. Nobody stands on it; close the shadow gap with felt if you like."],
    2: ["Side boards now go from the floor to the rail top in one piece, so the ribs, end caps and joining plates are gone.",
        "Each box is 120 × 120 (it was 122 × 121.8), so the lane is 5 cm shorter. The wheels keep their places in each box.",
        "The slots are cut now, 37 × 6. So buy wheels that fit the slot, instead of cutting the slot to fit the wheels."],
    3: ["The notch is cut now, because the printed base is already made to fit it. If the loop fails its test, the cut-out pieces go back in: ask the carpenter to keep them.",
        "The four cleats are gone: two cross pieces sit where the loop's screws come down.",
        "24 Dec: the carpenter now cuts the taxis too, four boards."],
    4: ["One long bench each side replaces 30 seat pieces and 12 door boards. The aisle is the same 42, so it plays the same.",
        "The doors are now painted on the wall above the bench. Leave the seat covers off for 25 at each door (centres 30, 120, 240 and 330 from the tee end) and it still reads as seats with doors between."],
    5: ["The ramp is one 12 mm board. No thin skin, no curve pieces, no cup boxes.",
        "The ball meets the ramp at one 12° fold. It may hop a few millimetres at a firm putt (estimate): try it.",
        "The side boards slope in one straight cut, so the rail is about 7.5 above the ramp at the top and 10 at the bottom."],
    6: ["24 Dec: the full crossing pipes are back, as the team approved on 17 Dec. All three cross. Left comes out in the middle, middle on the right, right on the far left.",
        "The right mouth's ball drops 7.5 and runs back under the other two. The wall, kicker and bank are back too, so the exits aren't equal.",
        "It's the fiddliest box on the course: allow most of a day. On paper only, so test 20 balls down each pipe before the lid goes on."],
    7: ["24 Dec: a San Francisco bridge in plywood. Platform, bridge, platform: it stands on seven supports exactly as wide as itself, one every 30. No ribs, and no side boards beside it.",
        "The towers are plywood, so don't print them: that saves about 32 hours. The bridge is one piece, 180 × 25 × 75 high: lay it on its side in the lorry.",
        "A ball that falls now runs onto the room's floor, because no side boards catch it. If too many fall beside the bridge, screw four boards, 30 × 10, along the platforms' open edges."],
    8: ["Three cross pieces a box instead of five.",
        "The bumpers, ramp and wedges are all ours, so the frame can be built now without waiting for the mock-up. Only the cup hole is fixed, 20 from the far end."],
}


# ================================================================== PDF helpers ================================
class Doc:
    def __init__(self, path, title, foot):
        self.c = canvas.Canvas(path, pagesize=(PW, PH), invariant=1, pageCompression=1)
        self.c.setTitle(title)
        self.foot, self.n, self.cache = foot, 0, {}

    def text(self, x, y, s, size=10, bold=False, grey=0.0, align="l"):
        c = self.c
        c.setFillGray(grey)
        c.setFont("B" if bold else "R", size)
        {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[align](x, y, s)

    def wrap(self, x, y, s, w, size=10, lead=None, bold=False, grey=0.0):
        """Draws s in a column w wide from the top line y; returns the y under it."""
        lead, line = lead or size * 1.32, ""
        for word in s.split():
            if line and pdfmetrics.stringWidth(line + " " + word, "B" if bold else "R", size) > w:
                self.text(x, y, line, size, bold, grey)
                y, line = y - lead, word
            else:
                line = (line + " " + word).strip()
        self.text(x, y, line, size, bold, grey)
        return y - lead

    def image(self, im, x, y_top, w, h):
        """Fits im in the box, centred across, hung from the top; returns the bottom y."""
        k = min(w / im.width, h / im.height)
        rd = self.cache.setdefault(id(im), ImageReader(im))
        self.c.drawImage(rd, x + (w - im.width * k) / 2, y_top - im.height * k, im.width * k, im.height * k)
        return y_top - im.height * k

    def head(self, big, title, sub):
        self.text(MX, PH - 78, big, 50, True)
        x = MX + (pdfmetrics.stringWidth(big, "B", 50) + 14 if big else 0)
        self.text(x, PH - 58, title, 21, True)
        self.text(x, PH - 77, sub, 10.5, grey=0.3)

    def done(self):
        self.n += 1
        self.text(MX, 22, self.foot, 8, grey=0.45)
        self.text(PW - MX, 22, str(self.n), 8, grey=0.45, align="r")
        self.c.showPage()

    def save(self):
        self.c.save()


def table_rows(h, P):
    for L_, kind, q, a, b, p in M.table(P):
        shape = M.shape_text(h, p)
        if (h, kind) in BLANKS:
            bl = BLANKS[h, kind]
            shape = f"{'both from one' if q == 2 else 'two from each'} {bl[0]} × {bl[1]} piece, 1 slanted cut"
        yield L_, kind, q, a, b, shape, p


def sheet_draw(D, sh, x, y, w, title):
    c, k = D.c, w / 2440
    D.text(x, y + 1220 * k + 4, title, 8.5, True)
    c.setFillGray(0.9)
    c.setStrokeGray(0.2)
    c.setLineWidth(0.7)
    c.rect(x, y, w, 1220 * k, stroke=1, fill=1)
    for st in sh.strips:
        for sk in st["stacks"]:
            for pc, px, py, l, h_ in sk["items"]:
                bx, by, bw, bh = x + px * 10 * k, y + (1220 - (py + h_) * 10) * k, l * 10 * k, h_ * 10 * k
                c.setFillGray(1)
                c.rect(bx, by, bw, bh, stroke=1, fill=1)
                a, b = (pc["cut"] if abs(l * 10 - pc["cut"][0]) < 1 else pc["cut"][::-1])
                lab, size = f"{pc['id']}   {a} × {b}", 7.5
                turn = bh > bw * 1.6
                room, deep = (bh, bw) if turn else (bw, bh)
                size = min(7.5, deep * 0.85, 7.5 * (room - 3) / pdfmetrics.stringWidth(lab, "B", 7.5))
                if size < 4:                                 # too small for its size: the letter alone, the table has the rest
                    lab = pc["id"]
                    size = min(7.5, deep * 0.85, 7.5 * (room - 2) / pdfmetrics.stringWidth(lab, "B", 7.5))
                c.setFillGray(0)
                c.setFont("B", size)
                c.saveState()
                c.translate(bx + bw / 2, by + bh / 2)
                if turn:
                    c.rotate(90)
                c.drawCentredString(0, -size * 0.35, lab)
                c.restoreState()


def shape_draw(D, h, p, x, y_top, w, tall=118):
    """One shaped piece from above, to scale, with every cut-out measured from the marked corner. Returns the bottom y."""
    c = D.c
    pts, cuts, name, start, W = p.outline, p.cuts, f"{p.letter}   {p.kind}", "TEE END", p.W
    L = p.L
    flip = h != 6                                      # decks: v runs from the right edge; draw the left edge at the top
    if p.kind in ("Tunnel front", "Back board", "Ramp side"):
        flip, start = False, "BOTTOM"
    if h == 3 and "2" in p.kind:
        start = "NOTCHED END"
    if h == 7 or (h == 6 and p.kind.startswith("Deck")):
        start = "BRIDGE END" if h == 7 else "CORNER END"
    if p.kind in ("Island top",):
        start = "RAMP SIDE"
    if p.kind == "Ramp":
        start = "LOW END"
    left = (lambda v: W - v) if flip else (lambda v: v)
    k = min(w / L, tall / W)
    ox = x
    y = y_top
    D.text(x, y - 9, name, 10, True)
    if w > 130:
        D.text(x + pdfmetrics.stringWidth(name, "B", 10) + 8, y - 9, f"{L} × {W}", 10)
    y -= 26
    # draw with 'from left edge' running down the page
    down = p.kind not in ("Tunnel front", "Back board", "Ramp side")
    sy = (lambda v: y - left(v) * k) if down else (lambda v: y - (W - v) * k)
    path = c.beginPath()
    for i, (u, v) in enumerate(pts):
        (path.moveTo if i == 0 else path.lineTo)(ox + u * k, sy(v))
    path.close()
    c.setLineWidth(1.1)
    c.setStrokeGray(0)
    c.setFillGray(0.96)
    c.drawPath(path, stroke=1, fill=1)
    c.setLineWidth(0.9)
    for i, q in enumerate(cuts, 1):
        c.setFillGray(0.78)
        cx, cy = ox + q["u"] * k, sy(q["v"])
        if q["shape"] == "round":
            c.circle(cx, cy, max(2.2, q["d"] / 2 * k), stroke=1, fill=1)
        else:
            c.rect(cx - q["a"] / 2 * k, cy - q["b"] / 2 * k, q["a"] * k, q["b"] * k, stroke=1, fill=1)
        if len(cuts) > 1 or True:
            tx, ty = cx, cy - 3
            if q["shape"] == "round" and q["d"] * k < 9:
                tx, ty = cx + 8, cy - 3
            if q["shape"] != "round" and q["a"] * k < 9:
                tx = cx + (8 if q["u"] < L * 0.85 else -8)
            D.text(tx, ty, str(i), 8, True, align="c")
    yb = y - W * k
    if down:
        D.text(ox, y + 3, "● left edge (as you play)", 7, grey=0.2)
        c.saveState()
        c.translate(ox - 4, y - W * k / 2)
        c.rotate(90)
        D.text(0, 0, start, 6.5, True, align="c")
        c.restoreState()
    yb -= 11
    lines = []
    if p.kind == "Island top":
        lines.append("Mark 300 from each corner on both edges, cut straight across: 4 cuts.")
    many = sum(q["shape"] == "round" for q in cuts) > 1 and p.kind != "Tunnel front"
    if many:
        lines.append(f"Hole centres: from the {start.lower()} / from the left edge")
    for i, q in enumerate(cuts, 1):
        fl = left(q["v"])
        if many and q["shape"] == "round":
            lines.append(f"{i}:  Ø{q['d']}   {q['u']:g} / {fl:g}")
        elif q["shape"] == "round":
            what = f"{i}: Ø{q['d']}"
            if p.kind == "Tunnel front":
                lines.append(f"{what}, centre {q['u']:g} from one side, {q['v']:g} up from the bottom")
            else:
                lines.append(f"{what}, centre {q['u']:g} from the {start.lower()}, {fl:g} from the left edge")
        elif "notch" in q["what"]:
            lines.append(f"{i}: notch {q['a']:g} × {q['b']:g} in this end, {W / 2 - q['b'] / 2:g} from each side" if q["u"] < L / 2 else
                         f"{i}: notch {q['a']:g} × {q['b']:g} in the far end, {W / 2 - q['b'] / 2:g} from each side")
        else:
            lines += [f"{i}:  slot {q['a']:g} × {q['b']:g}", f"    {q['u'] - q['a'] / 2:g} to {q['u'] + q['a'] / 2:g} from the tee end",
                      f"    {fl - q['b'] / 2:g} to {fl + q['b'] / 2:g} from the left edge"]
    for s in lines:
        yb = D.wrap(x, yb, s, w + 4, 8, 10)
    return yb


def slanted_draw(D, h, p, x, y_top, w):
    """The two ramp sides cut from one blank."""
    c = D.c
    BL, BW = BLANKS[h, p.kind]
    lo, hi = 112, p.W
    k = min(w / BL, 100 / BW)
    D.text(x, y_top - 9, f"{p.letter}   {p.kind}", 10, True)
    D.text(x + 78, y_top - 9, f"2 from {BL} × {BW}", 10)
    y = y_top - 18 - BW * k
    c.setLineWidth(1.1)
    c.setStrokeGray(0)
    c.setFillGray(0.96)
    c.rect(x, y, BL * k, BW * k, stroke=1, fill=1)
    c.line(x, y + (lo + 1.5) * k, x + BL * k, y + (hi + 1.5) * k)
    D.text(x + 4, y + lo * k / 2 - 3, f"{lo}", 8, True)
    D.text(x + BL * k - 4, y + hi * k / 2 - 3, f"{hi}", 8, True, align="r")
    D.text(x + 4, y + (lo + (BW - lo) / 2) * k - 3, f"{hi}", 8, True)
    D.text(x + BL * k - 4, y + (hi + (BW - hi) / 2) * k - 3, f"{lo}", 8, True, align="r")
    return D.wrap(x, y - 11, f"One straight cut, end to end, makes both. Each is {BL} long, {lo} tall at the low end and {hi} at the high end.", w, 8, 10)


def back_draw(D, p, x, y_top, w):
    c, k = D.c, 100 / 980
    D.text(x, y_top - 9, f"{p.letter}   {p.kind}", 10, True)
    D.text(x + 80, y_top - 9, "980 × 800", 10)
    y = y_top - 18 - 980 * k
    path = c.beginPath()
    for i, (u, v) in enumerate(((0, 0), (800, 0), (800, 800), (400, 980), (0, 800))):
        (path.moveTo if i == 0 else path.lineTo)(x + u * k, y + v * k)
    path.close()
    c.setLineWidth(1.1)
    c.setFillGray(0.96)
    c.drawPath(path, stroke=1, fill=1)
    D.text(x + 400 * k, y + 3, "800 wide", 8, True, align="c")
    D.text(x + 4, y + 380 * k, "800", 8, True)
    D.text(x + 400 * k, y + 850 * k, "980", 8, True, align="c")
    return D.wrap(x, y - 11, "Two slanted cuts from the middle of the top. Sides 800 tall, point 980.", w, 8, 10)


def dim(D, x0, y0, x1, y1, s, off=0, size=8):
    """A measuring line with end ticks and its number beside it (level or upright)."""
    c = D.c
    c.setLineWidth(0.5)
    c.setStrokeGray(0.25)
    c.line(x0, y0, x1, y1)
    if abs(y1 - y0) < abs(x1 - x0):
        c.line(x0, y0 - 2.5, x0, y0 + 2.5)
        c.line(x1, y1 - 2.5, x1, y1 + 2.5)
        D.text((x0 + x1) / 2, y0 + (3 if off >= 0 else -size - 1), s, size, True, align="c")
    else:
        c.line(x0 - 2.5, y0, x0 + 2.5, y0)
        c.line(x1 - 2.5, y1, x1 + 2.5, y1)
        D.text(x0 + (4 if off >= 0 else -4), (y0 + y1) / 2 - size * 0.35, s, size, True, align="l" if off >= 0 else "r")


def outline(D, pts, x, y, k, fill=0.96):
    path = D.c.beginPath()
    for i, (u, v) in enumerate(pts):
        (path.moveTo if i == 0 else path.lineTo)(x + u * k, y + v * k)
    path.close()
    D.c.setLineWidth(1.1)
    D.c.setStrokeGray(0)
    D.c.setFillGray(fill)
    D.c.drawPath(path, stroke=1, fill=1)


def taxi_draw(D, p, x, y_top, w):
    k = min(w - 26, 200) / 300
    D.text(x, y_top - 9, f"{p.letter}   {p.kind}", 10, True)
    D.text(x + 74, y_top - 9, "300 × 100", 10)
    y = y_top - 34 - 100 * k
    outline(D, M.TAXI, x, y, k)
    dim(D, x + 90 * k, y + 100 * k + 5, x + 210 * k, y + 100 * k + 5, "120")
    dim(D, x, y - 9, x + 300 * k, y - 9, "300", -1)
    dim(D, x + 300 * k + 7, y, x + 300 * k + 7, y + 50 * k, "50")
    dim(D, x + 300 * k + 7, y + 50 * k, x + 300 * k + 7, y + 100 * k, "50")
    for a, b, s in ((0, 60, "60"), (60, 90, "30"), (210, 240, "30"), (240, 300, "60")):
        dim(D, x + a * k, y + 12, x + b * k, y + 12, s, size=7)
    return D.wrap(x, y - 30, "Straight cuts only: two square steps, two slopes. The same on both sides. Glue two and two.", w, 8, 10)


# ================================================================== the pages ==================================
def page_cut(D, h, P, sheets):
    D.head(str(h), f"{M.NAMES[h]}: cut", f"{len(P)} pieces  ·  {len(sheets)} sheets of 12 mm plywood  ·  finished {SIZE[h]} mm")
    y = PH - 106
    c = D.c
    cols = (MX, MX + 26, MX + 150, MX + 205, MX + 300)
    for x, s in zip(cols, ("", "Piece", "How many", "Size, mm", "Shape or hole")):
        D.text(x, y, s, 8.5, grey=0.35)
    y -= 5
    rows = list(table_rows(h, P))
    rh = 14 if len(rows) > 11 else 17
    for L_, kind, q, a, b, shape, p in rows:
        c.setStrokeGray(0.8)
        c.setLineWidth(0.5)
        c.line(MX, y, PW - MX, y)
        y -= rh
        D.text(cols[0], y + rh / 2 - 4.2, L_, 13 if rh > 15 else 11.5, True)
        D.text(cols[1], y + rh / 2 - 3.8, kind, 10)
        D.text(cols[2] + 12, y + rh / 2 - 3.8, str(q), 11, True)
        D.text(cols[3], y + rh / 2 - 3.8, f"{a} × {b}", 11, True)
        D.text(cols[4], y + rh / 2 - 3.8, shape or "plain", 9, grey=0.0 if shape else 0.55)
    y -= 22
    own = {"Back board": back_draw, "Taxi half": taxi_draw, }
    shaped = [p for *_, s, p in rows if s and p.kind not in (*own, "Ramp side")]
    extra = [p for *_, p in rows if p.kind in (*own, "Ramp side")]
    if shaped or extra:
        D.text(MX, y, "Pieces with a shape or a hole", 12, True)
        y -= 8
        n = len(shaped) + len(extra)
        per = max(1, min(4, n))
        gap = 26 if per < 4 else 20
        w = (PW - 2 * MX - 10 - gap * (per - 1)) / per
        x, low = MX + 10, y
        for i, p in enumerate(shaped + extra):
            if i and i % per == 0:
                x, y = MX + 10, low - 4
            f = own[p.kind](D, p, x, y, w) if p.kind in own else slanted_draw(D, h, p, x, y, w) if p.kind == "Ramp side" else shape_draw(D, h, p, x, y, min(w, 300), 72 if h == 6 else 118)
            low = min(low, f)
            x += w + gap
        y = low - 14
    if h == 7:                                           # many small pieces: a page of their own, twice the size
        D.done()
        D.head(str(h), f"{M.NAMES[h]}: sheets", f"One way to lay out the {len(sheets)} sheets. 2440 × 1220 each, grey = left over. Your own layout is fine.")
        for i, sh in enumerate(sheets):
            sheet_draw(D, sh, MX, PH - 120 - (i + 1) * ((PW - 2 * MX) / 2 + 26) + 18, PW - 2 * MX, f"Sheet {i + 1}")
        D.done()
        return
    w = (PW - 2 * MX - 20) / 2
    rowsn = (len(sheets) + 1) // 2
    need = rowsn * (w / 2 + 18) + 18
    if y - need < 32:                                    # shrink to what is left, or start a new page
        w2 = 2 * ((y - 32 - 18) / rowsn - 18)
        if w2 < 200:
            D.done()
            D.head(str(h), f"{M.NAMES[h]}: sheets", f"{len(sheets)} sheets of 12 mm plywood")
            y = PH - 116
        else:
            w = min(w, w2)
    D.text(MX, y, "One way to lay out the sheets", 12, True)
    D.text(MX + 178, y, "2440 × 1220 each, grey = left over. Your own layout is fine.", 8.5, grey=0.35)
    y -= 14
    for i, sh in enumerate(sheets):
        x = MX + (i % 2) * (w + 20)
        yy = y - (i // 2 + 1) * (w / 2 + 18) + 6
        sheet_draw(D, sh, x, yy, w, f"Sheet {i + 1}")
    D.done()


def page_build(D, h, P, pics):
    D.head(str(h), f"{M.NAMES[h]}: build", IS[h])
    y = D.image(pics["build"], MX - 10, PH - 96, PW - 2 * MX + 20, 330) - 8
    if h in (2, 4):
        D.text(PW / 2, y - 2, f"One box shown. Make {4 if h == 2 else 3}: only the holes in the deck are different.", 9.5, grey=0.25, align="c")
        y -= 14
    y -= 14
    for i, s in enumerate(steps(h, P), 1):
        D.text(MX, y, str(i), 15, True)
        y = D.wrap(MX + 24, y + 1, s, PW - 2 * MX - 24, 11, 14.2) - 5
    y -= 2
    D.text(MX, y, "Finished", 12, True)
    D.image(pics["finished"], MX, y - 4, PW - 2 * MX, max(90, y - 44))
    D.done()


def page_method(D, pics):
    D.head("", "Every box goes together the same way", "Learn this once: holes 2, 3, 4, 6, 7 and 8 are all made of this box.")
    x2, w = PW / 2 + 6, PW / 2 - MX - 6
    y0 = PH - 106
    cap = [f"Stand the cross pieces ({M.LEG} high) on the floor: one flush with each end, one in the middle, unless the hole's page gives positions. Screw the side boards ({M.RAIL} high) to their ends, 2 screws each.",
           "Drop the deck in between the sides, onto the cross pieces. Screw down, one screw about every 200.",
           "Screw through each side board into the edge of the deck, one screw about every 300.",
           "Only at the first and last box of a hole: screw an end board across the open end."]
    for i in range(4):
        x = MX if i % 2 == 0 else x2
        y = y0 - (i // 2) * 238
        D.text(x, y - 14, str(i + 1), 26, True)
        D.image(pics["m%d" % (i + 1)], x + 20, y, w - 20, 158)
        D.wrap(x, y - 178, cap[i], w - 6, 10, 13)
    y = y0 - 486
    c, k = D.c, 0.34
    # the cross-section with the three heights
    sx, sy = MX + 34, y - 118
    D.text(MX, y, "The three heights", 12, True)
    c.setLineWidth(1.1)
    c.setStrokeGray(0)
    for a, b, w_, h_ in ((0, 0, 12, M.RAIL), (12, 0, 300, M.LEG), (12, M.LEG, 300, 12), (312, 0, 12, M.RAIL)):
        c.setFillGray(0.93)
        c.rect(sx + a * k, sy + b * k, w_ * k, h_ * k, stroke=1, fill=1)
    c.line(sx - 26, sy, sx + 324 * k + 60, sy)
    for x, a, b, s in ((sx - 10, 0, M.RAIL, str(M.RAIL)), (sx + 324 * k + 12, 0, M.LEG, str(M.LEG)), (sx + 324 * k + 12, M.DECK, M.RAIL, str(M.RAIL - M.DECK))):
        c.setLineWidth(0.6)
        c.line(x, sy + a * k, x, sy + b * k)
        c.line(x - 3, sy + a * k, x + 3, sy + a * k)
        c.line(x - 3, sy + b * k, x + 3, sy + b * k)
        D.text(x - 5 if x < sx else x + 5, sy + (a + b) / 2 * k - 3, s, 9, True, align="r" if x < sx else "l")
    tx = MX + 270
    D.text(tx, y, "Please note", 12, True)
    yy = y - 17
    for s in ("Screws 3.5 or 4 × 40. Drill 2.5 pilot holes first, through the deck too: near an edge it splits. Aim for the middle of the 12 mm edge. Add wood glue.",
              "Sink every screw head on top of a deck. A ball rolls over it.",
              "Decks must meet level where two boxes join. A 1 mm step is fine, 3 mm is not.",
              "Don't join the boxes to each other: they travel separately. We join them at the venue.",
              "The round ball holes are 108. Anything from 108 to 111 is fine."):
        D.text(tx, yy, "•", 10)
        yy = D.wrap(tx + 10, yy, s, PW - MX - tx - 10, 9.5, 12.2) - 2.5
    D.done()


def page_cover(D, H, S, pics, team=False):
    n, sh = sum(len(P) for P in H.values()), sum(len(s) for s in S.values())
    D.text(MX, PH - 62, "Mini golf: 8 wooden frames", 27, True)
    D.text(MX, PH - 82, f"Wood only: cut the pieces, screw them together. {ISSUE}, 2026, decks 165 high. All sizes in mm.", 11, grey=0.25)
    gw, gh = (PW - 2 * MX - 14) / 2, 118
    y = PH - 100
    for i, h in enumerate(H):
        x, yy = MX + (i % 2) * (gw + 14), y - (i // 2) * (gh + 24)
        D.text(x, yy - 14, str(h), 17, True)
        D.text(x + 17, yy - 14, M.NAMES[h], 11, True)
        D.text(x + gw, yy - 14, f"{len(H[h])} pieces, {len(S[h])} sheets", 9, grey=0.25, align="r")
        D.image(pics[h]["finished"], x, yy - 20, gw, gh - 6)
    y -= 4 * (gh + 24) + 10
    cw = (PW - 2 * MX - 20) / 2
    for x, t_, ls in ((MX, "What we need from you", (f"{n} pieces from {sh} sheets of 12 mm plywood, 2440 × 1220. No other thickness.",
                                                     "Almost all plain rectangles. No curves. 16 round holes of 108 mm and 6 of 21 mm.",
                                                     "Each hole has its own sheets, so different people can each take a hole.",
                                                     "Mark each piece with its hole and letter, for example 2-A. Same letter = same piece.")),
                      (MX + cw + 20, "What you can ignore", ("No statue, wheels, loop, poles, ropes, bumpers, ramps for the pinball, signs, paint or grass. We fit all of that ourselves.",
                                                            "Some decks have slots and holes for those things. Please cut them.",
                                                            f"Use only pages marked {ISSUE}. Holes 3, 6 and 7 have new pieces since 23 Dec. Nothing already cut from earlier decks-165 pages is wrong.",
                                                            "Please leave us the leftover plywood."))):
        D.text(x, y, t_, 12.5, True)
        yy = y - 17
        for s in ls:
            D.text(x, yy, "•", 10)
            yy = D.wrap(x + 10, yy, s, cw - 10, 10, 12.8) - 3
    D.done()


def page_sheets_front(D, H, S):
    """Page 1 of the woodcut sheets: the order, what changed, and how to read the rest."""
    n, sh = sum(len(P) for P in H.values()), sum(len(s) for s in S.values())
    D.text(MX, PH - 62, "Mini golf: woodcut sheets", 27, True)
    D.text(MX, PH - 82, f"{ISSUE}, 2026. Everything to cut for the 8 holes. All sizes in mm. Decks 165 high.", 11, grey=0.25)
    y = PH - 118
    y = D.wrap(MX, y, f"{n} pieces from {sh} sheets of 12 mm plywood, 2440 × 1220. No other thickness.", PW - 2 * MX, 13, 17, True) - 8
    c, X = D.c, (MX, MX + 150, MX + 205, MX + 260)
    for x, s in zip(X, ("Hole", "Pieces", "Sheets", "Since the 23 Dec pages")):
        D.text(x, y, s, 8.5, grey=0.35)
    news = {3: "4 more boards, for the two taxis", 6: "S to Z are new. E and L aren't needed any more",
            7: "New bridge: L, N and P. Side boards D are gone"}
    y -= 5
    for h in H:
        c.setStrokeGray(0.8)
        c.line(MX, y, PW - MX, y)
        y -= 21
        for x, s, b in zip(X, (f"{h}  {M.NAMES[h]}", len(H[h]), len(S[h]), news.get(h, "No change")), (1, 0, 0, h in news)):
            D.text(x, y + 6, str(s), 10.5, bool(b), 0.0 if h in news or x != X[3] else 0.45)
    c.line(MX, y, PW - MX, y)
    y -= 21
    for x, s in zip(X, ("All", n, sh)):
        D.text(x, y + 6, str(s), 10.5, True)
    y -= 26
    D.text(MX, y, "Before you cut", 13, True)
    y -= 18
    for s in (f"Use only pages marked {ISSUE}.",
              "Already cut from earlier pages that say decks 165 high? All of it is still right, and no letter moved. From the 23 Dec pages, you still need hole 3's G, hole 6's S to Z and hole 7's L, N and P. From earlier 24 Dec pages, use our one-page Extra Boards sheet instead of this set.",
              "Spare if you've cut them: hole 6's E and L; hole 7's D, J, K and M, four of its H and two of its N.",
              "Sizes are finished sizes. The layouts allow for a 3 mm saw cut.",
              "Mark each piece with its hole and letter, for example 7-A. Same letter = same piece.",
              "Each hole has its own sheets, so different people can each take a hole. Your own layout is fine too.",
              "Straight cuts, except 16 round ball holes of 108 (anything from 108 to 111 is fine) and 6 pole holes of 21.",
              "Please keep the leftover plywood, and hole 3's two notch pieces, for us.",
              "How the pieces go together is in the carpenter's copy, the same issue."):
        D.text(MX, y, "•", 11)
        y = D.wrap(MX + 12, y, s, PW - 2 * MX - 12, 11, 14.5) - 4
    D.done()


def page_team_front(D, H, S):
    n, sh = sum(len(P) for P in H.values()), sum(len(s) for s in S.values())
    old = sum(M.OLD_COUNT.values())
    D.text(MX, PH - 62, "Mini golf: the team's copy", 27, True)
    D.text(MX, PH - 82, f"The building manual, all of it. Not for the carpenter. {ISSUE}, 2026. Team pages in cm, the carpenter's in mm.", 10.5, grey=0.25)
    y = PH - 116
    y = D.wrap(MX, y, f"The carpenter now builds {n} pieces instead of {old}, from one thickness of plywood instead of two. They get the wooden shape only. Everything that makes it a hole is ours.", PW - 2 * MX, 12, 16) - 8
    c = D.c
    X = (MX, MX + 150, MX + 215, MX + 280, MX + 345)
    for x, s in zip(X, ("Hole", "Pieces before", "Pieces now", "Sheets", "What we add")):
        D.text(x, y, s, 8.5, grey=0.35)
    brief = {1: "statue, grass, felt, cup", 2: "wheels, fillers, grass, cup", 3: "loop, funnel, paint, cup", 4: "poles, passengers, paint, cup", 5: "tubs under the holes, paint",
             6: "crossing pipes, stands, wedges, felt, grass, cup", 7: "ropes, paint, cup", 8: "cylinders, ramp, wedges, sign, cup"}
    y -= 5
    for h in H:
        c.setStrokeGray(0.8)
        c.line(MX, y, PW - MX, y)
        y -= 18
        for x, s, b in zip(X, (f"{h}  {M.NAMES[h]}", M.OLD_COUNT[h], len(H[h]), len(S[h]), brief[h]), (1, 0, 1, 0, 0)):
            D.text(x, y + 5, str(s), 10, bool(b))
    c.line(MX, y, PW - MX, y)
    y -= 18
    for x, s in zip(X, ("All", old, n, sh)):
        D.text(x, y + 5, str(s), 10, True)
    y -= 26
    for t_, ls in (("Why it still stands up", (
            "One side board now does three jobs: leg, rail and joining plate. It stands on the floor.",
            "The cross pieces stand on the floor too, so weight goes straight down into the floor and not into the screws. They're at most 76 apart, and 30 under hole 7's bridge.",
            "It's made for balls and leaning, not for standing on (worked out on paper, not load-tested). Keep the rule that nobody steps on a hole.")),
                   ("Before the carpenter starts", (
            "Has anyone already cut from an older list? If so, stop and compare first: most sizes changed.",
            f"Wood: {sh} sheets, S${sh * SHEET_PRICE:.2f} at Sing Mah Hup Kee's 15 Dec price. Mixing all the holes together would need about 16, but then one person has to do the lot.",
            "Tell the carpenter which holes are theirs if you split the work. If time runs out, hole 6 has the most different sizes and hole 8 the fewest.",
            "Buy hole 2's wheels to fit the slots: 38–42 across, tyre at most 5.5 wide.",
            "Grass: one 5 m length off a 2 m wide roll, plus the seven rolls bought, covers holes 1, 2 and 6 (docs/grass-cutting.png). Holes 7 and 8 are painted.")),
                   ("On the night before", (
            "Join boxes with flat steel plates, about 10 long, 4 short screws each, on the outside of the side boards. At most 12 mm long screws: longer ones come through.",
            "Every cup is the same: a plastic tub about 12 across and 6 deep, taped or stapled under the hole, felt in the bottom.",
            "Leftover plywood covers our own small boards: hole 3's funnel, hole 8's wedges."))):
        D.text(MX, y, t_, 12.5, True)
        y -= 16
        for s in ls:
            D.text(MX, y, "•", 10)
            y = D.wrap(MX + 10, y, s, PW - 2 * MX - 10, 10, 13) - 2.5
        y -= 9
    D.done()


OLD_SHEET = 568                      # how much of hole 7's sheet 3 its own parts took on the earlier 24 Dec pages


def page_extra(D, H):
    """One page for a carpenter who already has earlier 24 Dec sheets: the boards added since, out of what was left of hole 7's sheet 3."""
    D.text(MX, PH - 58, "Extra boards, holes 7 and 6", 25, True)
    D.text(MX, PH - 77, f"{ISSUE}. In mm. Only if you already have our earlier 24 Dec sheets. What you cut from them is still right.", 9.8, grey=0.25)
    six = {p.letter: p for p in H[6] if p.kind in M.LATER}
    pier = [p for p in H[7] if p.kind == "Bridge support"]
    k, x0, y0 = (PW - 2 * MX) / 2440, MX, PH - 106
    c = D.c
    D.text(x0, y0 + 5, "Cut them from what's left of hole 7's sheet 3 (yes, use the piece we asked you to keep)", 10, True)
    c.setStrokeGray(0.2)
    c.setLineWidth(0.7)
    c.setFillGray(0.93)
    c.rect(x0, y0 - 1220 * k, 2440 * k, 1220 * k, stroke=1, fill=1)
    c.setFillGray(0.78)
    c.rect(x0, y0 - OLD_SHEET * k, 2440 * k, OLD_SHEET * k, stroke=1, fill=1)
    D.text(x0 + 1220 * k, y0 - OLD_SHEET / 2 * k - 3, "already used: hole 7's bridge parts", 10, align="c")
    top, g, T, q = OLD_SHEET + 3, 3, six["T"], pier[0]
    spots = [("T", T, 0, 0), ("U", six["U"], T.L + g, 0), ("W", six["W"], T.L + g, 218), ("Z", six["Z"], T.L + 363 + g, 218), ("Y", six["Y"], T.L + g, 311),
             ("X", six["X"], T.L + 314 + g, 311), ("V", six["V"], T.L + g, 404)] + [("P", q, T.L + 606 + i % 5 * 203, i // 5 * 156) for i in range(len(pier))]
    assert {n for n, *_ in spots} == {*six, "P"}
    done = []
    for l, p, px, py in spots:
        a = (px, top + py, px + p.L, top + py + p.W)
        assert a[2] <= 2440 and a[3] <= 1220 and all(a[0] >= r[2] + g - 0.01 or r[0] >= a[2] + g - 0.01 or a[1] >= r[3] + g - 0.01 or r[1] >= a[3] + g - 0.01 for r in done), (l, a)
        done.append(a)
        c.setFillGray(1)
        c.rect(x0 + a[0] * k, y0 - a[3] * k, p.L * k, p.W * k, stroke=1, fill=1)
        D.text(x0 + (a[0] + a[2]) / 2 * k, y0 - (a[1] + a[3]) / 2 * k - 3, l if l == "P" else f"{l}  {p.L} × {p.W}" if l != "X" else f"X {p.L}×{p.W}", 9 if l in "TUP" else 6.6 if l != "X" else 5.4, True, align="c")
    y = y0 - 1220 * k - 24

    def rows(y, items):
        for l, name, n, size, use in items:
            c.setStrokeGray(0.8)
            c.setLineWidth(0.5)
            c.line(MX, y, PW - MX, y)
            y -= 18
            for x, t_, z, bold in ((MX, l, 13, True), (MX + 30, name, 10.5, False), (MX + 130, str(n), 11, True), (MX + 160, size, 11.5, True), (MX + 245, use, 9.8, False)):
                D.text(x, y + 5, t_, z, bold)
        return y

    def notes(y, items):
        for t_ in items:
            D.text(MX, y, "•", 10.5)
            y = D.wrap(MX + 12, y, t_, PW - 2 * MX - 12, 10.5, 13.6) - 3
        return y
    D.text(MX, y, "Hole 7, the bridge: for everyone with earlier 24 Dec sheets", 12.5, True)
    y = rows(y - 9, [("P", "Bridge support", len(pier), f"{q.L} × {q.W}", "under the bridge, exactly as wide as it is")]) - 16
    y = notes(y, ("Not needed any more: the long side boards D, and J, K and M. Only 5 of the H and 6 of the N are used.",
                  "Is a D (1800 × 200) already cut? All seven P come out of one D."))
    y -= 14
    D.text(MX, y, "Hole 6, the pipes: only if your sheets don't say \"issue 2\"", 12.5, True)
    use = {"Box floor": "slopes under the pipes; no screws, we take it out", "Floor support": "12 behind the front board, screwed through the sides"}
    y = rows(y - 9, [(l, p.kind, 1, f"{p.L} × {p.W}", use.get(p.kind, "loose, for us")) for l, p in sorted(six.items())]) - 16
    y = notes(y, ("E (698 × 600) and L (600 × 284) aren't needed any more. Already cut? Trim them instead: E down to T, and L down to U.",
                  "If you also build the boxes: in the pipe box, U goes where L was and T goes where E was."))
    assert y > 30, y
    D.done()


def page_team(D, h, P, pics):
    D.head(str(h), f"{M.NAMES[h]}: what we add", "Team page, in cm. The carpenter's two pages for this hole come next.")
    y = D.image(pics["dressed"], MX, PH - 92, PW - 2 * MX, 270) - 24
    D.text(MX, y, "We fit these ourselves", 12.5, True)
    y -= 8
    c = D.c
    for what, size, how in [("Colours", "", paint.words(h) + ".")] + ADD[h]:
        what, how = (re.sub(r"\[([A-Z])\]", r"\1", t_) for t_ in (what, how))
        c.setStrokeGray(0.8)
        c.setLineWidth(0.5)
        c.line(MX, y, PW - MX, y)
        y0 = y - 13
        a = D.wrap(MX, y0, what, 135, 10, 12.5, True)
        b = D.wrap(MX + 145, y0, size, 110, 10, 12.5) if size else y0
        e = D.wrap(*((MX + 145, y0, how, PW - MX * 2 - 145) if what == "Colours" else (MX + 265, y0, how, PW - MX * 2 - 265)), 10, 12.5) if how else y0
        y = min(a, b, e) + 5
    y -= 26
    D.text(MX, y, f"What changed ({M.OLD_COUNT[h]} pieces to {len(P)})", 12.5, True)
    y -= 17
    for s in CHANGED[h]:
        D.text(MX, y, "•", 10)
        y = D.wrap(MX + 10, y, s, PW - 2 * MX - 10, 10, 13) - 3
    assert y > 34, (h, y)
    D.done()


# ================================================================== go =========================================
GAPS = {1: {"Lane": -330, "Ramp": 0, "Island": 330}, 3: {"Box 1": -200, "Box 2": 200, "Taxis": 200}, 5: {"Lane": -260, "Ramp box": 120},
        7: {"Tee box": -300, "Bridge": 0, "Goal box": 300}, 8: {"Box 1": -200, "Box 2": 200}}


def one(job):
    """Render one picture (its own process: 28 of them take a while)."""
    h, what = job
    P = M.HOLES[h]()
    letters = {id(p): q.letter for p, q in zip(P, M.collect()[h])}
    for p in P:
        p.letter = letters[id(p)]
    v = VIEW[h]
    if what == "build":
        if h in (2, 4):
            ex = [of_piece(p, 1.0) for p in P if p.box == "Box 1"]
        elif h == 6:
            sh = {"Tee box": (-620, 0, 0), "Tunnel box": (0, 0, 0), "Green 1": (620, 0, 0), "Green 2": (620, -620, 0)}
            ex = [of_piece(p, 1.0, shift=sh[p.box]) for p in P]
        else:
            ex = [of_piece(p, 1.0, shift=(GAPS[h][p.box], 0, 0)) for p in P]
        return job, render(ex, 1700, max_h=1050, **v).convert("L")
    if what == "finished":
        return job, render([of_piece(p) for p in P], 1500, max_h=900, labels=False, **v).convert("L")
    if what == "dressed":
        return job, render(dressed(h, P), 1500, max_h=850, labels=False, **v)
    P = [p for p in P if p.box == "Box 1"]                       # m1-m4: the standard box, step by step
    pick = lambda k: [p for p in P if p.kind.startswith(k)]
    cr, sd, dk, en = pick("Cross"), pick("Side"), pick("Deck"), pick("End")
    fixed, moving, k = {"m1": (cr, sd, 0.6), "m2": (cr + sd, dk, 0.9), "m3": (cr + sd + dk, [], 0), "m4": (cr + sd + dk, en, 0.9)}[what]
    return job, render([of_piece(p) for p in fixed] + [of_piece(p, k) for p in moving], 900, labels=False, max_h=640).convert("L")


def pictures(H):
    os.makedirs(PIC, exist_ok=True)
    jobs = [(h, w) for h in H for w in ("build", "finished", "dressed")] + [(8, f"m{i}") for i in range(1, 5)]
    out = {h: {} for h in H}
    out["method"] = {}
    with ProcessPoolExecutor() as ex:
        for (h, w), im in ex.map(one, jobs):
            out["method" if w[0] == "m" else h][w] = im
            if w in ("build", "finished"):
                im.save(os.path.join(PIC, f"hole-{h:02d}-{w}.png"), optimize=True)
    return out


def overview(H, S, pics):
    """Every hole finished, on one sheet, with its main sizes in cm: pictures/overview.png."""
    cm = lambda v: f"{v / 10:.1f}".rstrip("0").rstrip(".")
    note = {1: "Island 16.5 high. Lane on the floor, ramp 75 long", 2: "Deck 16.5 high. Lane 120 wide, wheel slots 37 × 6",
            3: "Deck 16.5 high. Road 60 wide, loop about 42 across", 4: "Floor 16.5 high. Aisle 42 wide, walls 25 above the floor",
            5: "Heights not changed: lane on the floor, ramp climbs to 27", 6: "Green 16.5 high, tee 30.5 high. Lane 60 wide",
            7: "Decks and bridge 16.5 high. Bridge 180 × 20, towers 59 above it", 8: "Deck 16.5 high. Lane 80 wide"}
    f = lambda z, b=False: ImageFont.truetype(FD + ("Bold.ttf" if b else "Regular.ttf"), z)
    cw, ch = 1150, 830
    im = Image.new("RGB", (2 * cw + 60, 4 * ch + 190), "white")
    dr = ImageDraw.Draw(im)
    dr.text((50, 36), f"The plans, {ISSUE}: decks 16.5 high, ball holes 10.8 across", font=f(54, True), fill=(20, 25, 40))
    dr.text((50, 108), "All sizes in cm. Rails are 10 above the deck. The colours, statue, wheels and so on are what the team adds.", font=f(31), fill=(80, 85, 100))
    for i, h in enumerate(H):
        x, y = 50 + (i % 2) * cw, 175 + (i // 2) * ch
        dr.line((x, y, x + cw - 60, y), fill=(190, 195, 205), width=2)
        dr.text((x, y + 16), f"{h}  {M.NAMES[h]}", font=f(42, True), fill=(20, 25, 40))
        P = H[h]
        ext = [max(b[k][1] for b in map(M.bbox, P)) - min(b[k][0] for b in map(M.bbox, P)) for k in range(3)]
        dr.text((x, y + 70), f"Outside {cm(ext[0])} long × {cm(ext[1])} wide × {cm(ext[2])} high  ·  {len(P)} pieces, {len(S[h])} sheets", font=f(29), fill=(50, 55, 70))
        dr.text((x, y + 108), note[h], font=f(29), fill=(50, 55, 70))
        pic = pics[h]["dressed"].copy()
        pic.thumbnail((cw - 70, ch - 175), Image.LANCZOS)
        im.paste(pic, (x + (cw - 60 - pic.width) // 2, y + 152 + (ch - 170 - pic.height) // 2))
    im.save(os.path.join(PIC, "overview.png"), optimize=True)


def main():
    H = M.collect()
    for h, P in H.items():
        assert not M.check(h, P)
    with ProcessPoolExecutor() as ex:
        S = dict(zip(H, ex.map(nest, H.keys(), H.values())))
    pics = pictures(H)
    print({h: len(s) for h, s in S.items()}, sum(len(s) for s in S.values()))
    overview(H, S, pics)
    A = Doc(os.path.join(OUT, "MiniGolf-Carpenter-Copy.pdf"), "Mini golf: 8 wooden frames (carpenter's copy)", f"Mini golf  ·  carpenter's copy  ·  {ISSUE}, decks 165 high  ·  all sizes in mm")
    page_cover(A, H, S, pics)
    page_method(A, pics["method"])
    for h, P in H.items():
        page_cut(A, h, P, S[h])
        page_build(A, h, P, pics[h])
    A.save()
    B = Doc(os.path.join(OUT, "MiniGolf-Team-Copy.pdf"), "Mini golf: the team's copy", f"Mini golf  ·  team's copy, not for the carpenter  ·  {ISSUE}, decks 16.5 high")
    page_team_front(B, H, S)
    page_method(B, pics["method"])
    for h, P in H.items():
        page_team(B, h, P, pics[h])
        page_cut(B, h, P, S[h])
        page_build(B, h, P, pics[h])
    B.save()
    W = Doc(os.path.join(OUT, "MiniGolf-Woodcut-Sheets.pdf"), "Mini golf: woodcut sheets", f"Mini golf  ·  woodcut sheets  ·  {ISSUE}, decks 165 high  ·  all sizes in mm")
    page_sheets_front(W, H, S)
    for h, P in H.items():
        page_cut(W, h, P, S[h])
    W.save()
    X = Doc(os.path.join(OUT, "MiniGolf-Extra-Boards.pdf"), "Mini golf: extra boards, holes 7 and 6", f"Mini golf  ·  extra boards  ·  {ISSUE}, decks 165 high  ·  all sizes in mm")
    page_extra(X, H)
    X.save()
    print("pages", A.n, B.n, W.n, X.n)


if __name__ == "__main__":
    main()
