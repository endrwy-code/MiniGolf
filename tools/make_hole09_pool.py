#!/usr/bin/env python3
"""Hole 9, Corner Pocket: pool with putters, on the simple version's standard boxes. A PROPOSAL (23 Dec), not decided.

Usage:  python3 tools/make_hole09_pool.py
Writes: holes/09-corner-pocket/look.png             the finished table and the rules in pictures
        holes/09-corner-pocket/plan.svg and .png    every measurement, in cm
        for-the-carpenter/hole-09-cutting.svg and .png   the sheets, in cm
        for-the-carpenter/hole-09-carpenter.pdf     three pages in mm, same style as the carpenter's copy

The boxes, the checks and the page layouts come from make_skeleton_model.py and make_skeleton_pack.py. Hole 9 is kept out of
their HOLES on purpose, so the carpenter's 163-piece copy doesn't change unless the team says yes. The balls' spots come from
hole09_pool_sim.py, so the drawing and the odds always match.
"""
import math, os, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hole09_pool_sim as SIM            # noqa: E402
import make_skeleton_model as M          # noqa: E402
import make_skeleton_pack as K           # noqa: E402
import make_simple_plans as S            # noqa: E402
from make_yard_sheets import t, dim, render, wrap_svg, ROOT, INK, INK2, GRASS, WOOD  # noqa: E402

HERE = os.path.join(ROOT, "holes", "09-corner-pocket")
WOODS = os.path.join(ROOT, "for-the-carpenter")
H, L1, L2, W, IN = 9, 1320, 1080, 1200, 70          # mm. The joint is at 1320, not half way, so no pocket sits on it
L = L1 + L2
FELT, RAIL_C, CORNER_C = (0.16, 0.52, 0.36), (0.93, 0.45, 0.13), (0.98, 0.79, 0.2)
SPOTS = [(round(x * 1000), round(y * 1000)) for x, y in SIM.SPOTS]      # y from the right rail
TEE_X = round(SIM.TEE_X * 1000)
POCKETS = [(x, y) for x in (IN, L // 2, L - IN) for y in (IN, W - IN)]
assert abs(SIM.L * 1000 - L) < 1 and abs(SIM.W * 1000 - W) < 1 and abs(SIM.IN * 1000 - IN) < 0.1 and abs(SIM.CUP * 2000 - M.CUP) < 0.1

M.NAMES[H] = "Corner Pocket (proposal)"
K.SIZE[H] = f"{L + 2 * M.T} × {W + 2 * M.T} × {M.RAIL}"
K.IS[H] = "Two boxes in a row, with six holes"
K.VIEW[H] = dict(el=42)
K.GAPS[H] = {"Box 1": -200, "Box 2": 200}
K.STEPS[H] = [
    "First, screw one [Corner board] upright across each of the four outer corners of the decks. Mark 46 along both edges from the corner: the board's two back edges sit on those marks, and its face just touches the hole. Glue, and 2 screws from underneath, 12 either side of its middle.",
    f"First box: deck [Deck, box 1], one [Side board, box 1] on each side. The near faces of its three [Cross piece] are 0, 654 and {L1 - M.T} from the tee end.",
    f"Second box: deck [Deck, box 2], one [Side board, box 2] on each side, its two holes at the far end. The near faces of its three [Cross piece] are 0, 534 and {L2 - M.T} from the joint.",
    "Screw one [End board] across each outer end. Leave the two boxes separate.",
    "NO SCREWS into the edge of a deck within 50 of a hole's centre: there is only 16 of wood there, and the screw would stick out into the hole. On this hole cut the holes 108, not bigger."]


def corner(box, x, y, sx, sy):
    """A 64 x 100 board across a corner. Its face touches the pocket's edge; its back edges touch both rails."""
    r = math.sqrt(0.5)
    face = IN / r - M.CUP / 2                                  # from the corner, along the diagonal
    n = (sx * r, sy * r, 0)                                    # out of the corner, towards the table
    u = (n[1], -n[0], 0)                                       # so that u x z = -n ... checked below
    if M.cross3(u, M.Z) != n:
        u = tuple(-q for q in u)
    o = tuple((x, y, M.DECK)[i] + (face - M.T) * n[i] - 32 * u[i] for i in range(3))
    return M.Piece(H, box, "Corner board", 64, 100, o, u, M.Z, push=(0, 0, 520))


def pieces():
    cut = lambda x0, x1: [M.hole_(x - x0, W - y, what="pocket") for x, y in POCKETS if x0 < x < x1]
    P = M.std(H, "Box 1", 0, L1, W, (0, 654, L1 - M.T), cut(0, L1), deck_name="Deck, box 1", side_name="Side board, box 1")
    P += M.std(H, "Box 2", L1, L2, W, (0, 534, L2 - M.T), cut(L1, L), deck_name="Deck, box 2", side_name="Side board, box 2")
    P += [M.end(H, "Box 1", 0, W, True), M.end(H, "Box 2", L, W, False)]
    P += [corner("Box 1" if x == 0 else "Box 2", x, y, 1 if x == 0 else -1, 1 if y < 0 else -1) for x in (0, L) for y in (-W / 2, W / 2)]
    order = []
    for p in sorted(P, key=lambda p: -round(p.L * p.W / 100)):
        if M.key(p) not in order:
            order.append(M.key(p))
    for p in P:
        p.letter = "ABCDEFGHJKLMN"[order.index(M.key(p))]
    bad = M.check(H, P)
    if bad:
        raise SystemExit("\n".join(bad))
    return P


# ------------------------------------------------------------------ how it looks
BALLS = [(1, (0.96, 0.96, 0.94)), (2, (0.96, 0.96, 0.94)), (3, (0.96, 0.96, 0.94)), (4, (0.96, 0.96, 0.94)), (8, (0.08, 0.08, 0.09))]
OWN = [(0.93, 0.28, 0.25), (0.25, 0.45, 0.85), (0.98, 0.80, 0.2), (0.62, 0.35, 0.78)]       # each player's own colour


def dressed(P):
    out = []
    for p in P:
        flat = abs(p.N[2]) > 0.5
        out.append(K.of_piece(p, rgb=None if flat else CORNER_C if p.kind == "Corner board" else RAIL_C))
        out[-1].letter = None
        if flat:
            out.append(K.cover(p, FELT, 4))
    out += [K.post(x, y - W / 2, 36, M.DECK - 3, M.CUP - 0.5, (0.05, 0.05, 0.05)) for x, y in POCKETS]
    out.append(K.block(TEE_X - 6, TEE_X + 6, -W / 2 + 1, W / 2 - 1, M.DECK + 4, M.DECK + 5, (0.95, 0.95, 0.95)))
    return out


def look(P):
    width, az, el, ss, max_h = 1900, -122, 42, 2, 1150
    solids = dressed(P)
    im = K.render(solids, width, az=az, el=el, labels=False, ss=ss, max_h=max_h, line=1.5)
    # the same projection as K.render, to put round balls on its picture
    a, e = math.radians(az), math.radians(el)
    d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    r = np.array([-math.sin(a), math.cos(a), 0.0])
    u = np.cross(d, r)
    pts = np.array([s.o + q[0] * s.U + q[1] * s.V + k * s.t * s.N for s in solids for q in s.outline for k in (0, 1)])
    X, Y = pts @ r, pts @ u
    pad = 36 * ss
    sc = (width * ss - 2 * pad) / (X.max() - X.min())
    if (Y.max() - Y.min()) * sc + 2 * pad > max_h * ss:
        sc = (max_h * ss - 2 * pad) / (Y.max() - Y.min())
    scr = lambda p: (((p @ r - X.min()) * sc + pad) / ss, ((Y.max() - p @ u) * sc + pad) / ss)
    R = 21.35 * sc / ss
    k = 3
    big = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    dr = ImageDraw.Draw(big)
    font = lambda s, bold=True: ImageFont.truetype(K.FD + ("Bold.ttf" if bold else "Regular.ttf"), s)
    todo = [(x, y - W / 2, c, str(n)) for (x, y), (n, c) in zip(SPOTS, BALLS)]
    todo += [(TEE_X, y, c, "") for y, c in zip((-330, -120, 120, 330), OWN)]
    for x, y, c, s in sorted(todo, key=lambda b: np.dot((b[0], b[1], M.DECK + 25), d)):
        cx, cy = (q * k for q in scr(np.array([x, y, M.DECK + 4 + 21.35])))
        rr = R * k
        sx, sy = (q * k for q in scr(np.array([x + 9, y - 9, M.DECK + 4.0])))
        dr.ellipse((sx - rr, sy - rr * 0.67, sx + rr, sy + rr * 0.67), fill=(24, 78, 54))
        for i in range(14):                                   # shading: lighter towards the top left
            f, q = 1 - i / 14, 0.78 + 0.22 * i / 14
            rgb = tuple(int(255 * min(1, v * q + (0.10 if i > 11 else 0))) for v in c)
            ox = -rr * 0.25 * (1 - f)
            dr.ellipse((cx + ox - rr * f, cy + ox - rr * f, cx + ox + rr * f, cy + ox + rr * f), fill=rgb, outline=(25, 25, 25) if i == 0 else None, width=4)
        if s:
            q = rr * 0.56
            dr.ellipse((cx - q, cy - q, cx + q, cy + q), fill=(255, 255, 255), outline=(25, 25, 25), width=2)
            dr.text((cx, cy), s, font=font(int(rr * 0.85)), fill=(20, 20, 20), anchor="mm")
    im = big.resize(im.size, Image.LANCZOS)
    page = Image.new("RGB", (im.width, im.height + 400), "white")
    page.paste(im, (0, 105))
    dr = ImageDraw.Draw(page)
    dr.text((40, 30), "Hole 9 (proposal): Corner Pocket, pool with putters", font=font(40), fill=(25, 30, 45))
    rules = ["1.  Put your own coloured ball anywhere on the white line. The four of you take turns.",
             "2.  Knock any numbered ball into any pocket. That finishes the hole for you.",
             "3.  Your score is the putts you took. Your own ball in a pocket: +1, and carry on from the line.",
             "4.  A potted numbered ball goes straight back on its spot. Take your own ball off when you're done.",
             "5.  Knock someone else's coloured ball in and it goes back on the line, no penalty."]
    for i, s in enumerate(rules):
        dr.text((40, im.height + 125 + i * 48), s, font=font(31, False), fill=(25, 30, 45))
    page.save(os.path.join(HERE, "look.png"), optimize=True)
    print("wrote", os.path.join(HERE, "look.png"))


# ------------------------------------------------------------------ measurements, cm
def plan():
    T, c = 1.2, lambda y: W / 20 - y / 10                      # y from the right rail (mm) -> the frame's y, + = right
    X = lambda x: x / 10 + T
    f = S.Frame("Hole 9 (proposal), Corner Pocket  ·  cm", L / 10 + 2 * T, W / 10 + 2 * T, 4.0, M.RAIL / 10)
    f.H += 60
    f.rect(0, -61.2, 242.4, 61.2, "#ee7421")
    f.rect(T, -60, 242.4 - T, 60, "#3c9468")
    f.b.append(f'<line x1="{f.X(X(L1)):.1f}" y1="{f.Y(-61.2) - 6:.1f}" x2="{f.X(X(L1)):.1f}" y2="{f.Y(61.2) + 6:.1f}" stroke="{INK}" stroke-dasharray="6 5"/>')
    f.b.append(f'<line x1="{f.X(X(TEE_X)):.1f}" y1="{f.Y(-60):.1f}" x2="{f.X(X(TEE_X)):.1f}" y2="{f.Y(60):.1f}" stroke="#fff" stroke-width="4"/>')
    face = IN * math.sqrt(2) / 10 - M.CUP / 20
    for x, sx in ((0, 1), (L, -1)):
        for sy in (1, -1):
            q = math.sqrt(0.5)
            P4 = []
            for a, b in ((face, 3.1), (face, -3.1), (face - 1.2, -3.1), (face - 1.2, 3.1)):
                px, py = sx * (a + b) * q, sy * (a - b) * q
                P4.append(f"{f.X(X(x) + px):.1f},{f.Y(-sy * 60 + py):.1f}")
            f.b.append(f'<polygon points="{" ".join(P4)}" fill="#f5c61a" stroke="#8a6d00"/>')
    for x, y in POCKETS:
        f.circle(X(x), c(y), M.CUP / 10, "#151515")
    # two example shots: the two easy ones, into the side pockets
    line = lambda x0, y0, x1, y1, col: f.b.append(f'<line x1="{f.X(X(x0)):.1f}" y1="{f.Y(c(y0)):.1f}" x2="{f.X(X(x1)):.1f}" y2="{f.Y(c(y1)):.1f}" stroke="{col}" stroke-width="2.5" stroke-dasharray="9 6"/>')
    line(TEE_X, 600, *SPOTS[2], "#fff")
    line(*SPOTS[2], L / 2, W - IN, "#ffe27a")
    line(TEE_X, 600, *SPOTS[3], "#fff")
    line(*SPOTS[3], L / 2, IN, "#ffe27a")
    for (x, y), (n, _) in zip(SPOTS, BALLS):
        f.circle(X(x), c(y), 4.27, "#111" if n == 8 else "#fff", "#111", 1.5)
        f.b.append(t(f.X(X(x)), f.Y(c(y)) + 4.5, str(n), 12, "#fff" if n == 8 else INK, "middle", "bold"))
    f.tee(X(TEE_X))
    lab = lambda x, y, s, col="#fff", a="start": f.b.append(t(f.X(X(x)), f.Y(c(y)), s, 14, col, a, "bold"))
    lab(TEE_X - 22, 875, "tee line: start anywhere on it", a="end")
    lab(1340, 1130, "joint", a="start")
    lab(180, 200, f"6 pockets ⌀ {S.n(M.CUP / 10)},")
    lab(180, 155, "centres 7 from the rails")
    f.overall()
    f.chain([0, X(IN), X(TEE_X), X(SPOTS[2][0]), X(L / 2), X(L1), X(SPOTS[4][0]), X(SPOTS[0][0]), X(L - IN), 242.4], 61.2)
    xl = f.X(0) - 26
    ys = [-60, c(SPOTS[0][1]), c(SPOTS[2][1]), 0, c(SPOTS[3][1]), c(SPOTS[1][1]), 60]
    for a, b in zip(ys, ys[1:]):
        f.b.append(dim(xl, f.Y(b), xl, f.Y(a), S.n(b - a), 13, INK2, size=13, side=-1))
    f.floor()
    f.srect(0, 0, 242.4, M.RAIL / 10, "#fbe3d2", "#ee7421")
    dk = M.DECK / 10
    f.srect(T, 0, 242.4 - T, dk, S.PALE_WOOD, "#a88b5c")
    f.srect(T, dk, 242.4 - T, dk + 0.4, "#3c9468")
    for x in (IN, L / 2, L - IN):
        f.srect(X(x) - 5.5, 0, X(x) + 5.5, dk + 0.4, "#333")
        f.srect(X(x) - 5.5, 0, X(x) + 5.5, dk - 6.4, "#c9b38a")
    for x in (0, 654, L1 - 12, L1, L1 + 534, L - 12):
        f.srect(X(x), 0, X(x) + 1.2, M.LEG / 10, WOOD, "#7a5a2c")
    for z0, z1 in ((0, dk), (dk, M.RAIL / 10)):
        f.b.append(dim(xl, f.Z(z0), xl, f.Z(z1), S.n(z1 - z0), 13, INK2, size=13, side=-1))
    f.b.append(t(f.X(0), f.Z(0) + 34, "Pockets: 15 of 110 mm pipe standing on the floor under each hole, filled with foam to 6.4 below the deck. Yellow: corner boards 6.4 × 10, so no ball hides behind a pocket.", 14, INK2))
    f.b.append(t(f.X(0), f.Z(0) + 56, "Dashed: the two easiest shots. Cross pieces shown in the side view. Play odds are from a model, not a test.", 14, INK2))
    svg, w, h = f.svg("Hole 9, Corner Pocket, measurements")
    render(svg, w, h, os.path.join(HERE, "plan"))


def cutting(P, sheets):
    k, b = 4.0, [t(40, 44, "Hole 9 (proposal), Corner Pocket: the cut, in cm", 22, INK, weight="bold"),
            t(40, 70, "12 mm plywood, 122 × 244. DON'T CUT until the team says yes. Saw cut 0.3.", 16, INK2)]
    y = 90
    for i, sh in enumerate(sheets):
        b.append(t(40, y + 14, f"Sheet {i + 1}", 16, INK, weight="bold"))
        y += 24
        b.append(f'<rect x="40" y="{y}" width="{244 * k}" height="{122 * k}" fill="#e4e4e4" stroke="{INK}"/>')
        for st in sh.strips:
            for sk in st["stacks"]:
                for pc, px, py, l, h in sk["items"]:
                    x0, y0 = 40 + px * k, y + py * k
                    b.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{l * k:.1f}" height="{h * k:.1f}" fill="#f7ecd6" stroke="{INK}"/>')
                    s = f"{pc['id']}  {S.n(l)} × {S.n(h)}"
                    p = next(q for q in P if q.letter == pc["id"])
                    turned = abs(l * 10 - p.L) > 1
                    for c in p.cuts:
                        u, v = (c["v"], c["u"]) if turned else (c["u"], c["v"])
                        b.append(f'<circle cx="{x0 + u / 10 * k:.1f}" cy="{y0 + (h - v / 10) * k:.1f}" r="{c["d"] / 20 * k:.1f}" fill="#fff" stroke="{INK}"/>')
                    if l < 12:
                        b.append(t(x0 + l * k / 2, y0 + h * k / 2 + 5, pc["id"], 13, INK, "middle", "bold"))
                    else:
                        b.append(t(x0 + l * k / 2, y0 + h * k / 2 + 5, s, 15, INK, "middle", "bold"))
        y += 122 * k + 22
    for L_, kind, q, a, c, p in M.table(P):
        b.append(t(40, y + 14, f"{L_}   {q} ×   {S.n(a / 10)} × {S.n(c / 10)}   {kind}{'; ' + M.shape_text(H, p) + ', ⌀ 10.8, centres 7 from the edges' if p.cuts else ''}", 16, INK))
        y += 24
    render(wrap_svg(1060, int(y + 20), "Hole 9, cutting", b), 1060, int(y + 20), os.path.join(WOODS, "hole-09-cutting"))


def main():
    os.makedirs(HERE, exist_ok=True)
    P = pieces()
    sheets = K.nest(H, P)
    print(len(P), "pieces,", len(sheets), "sheets, S$", round(len(sheets) * K.SHEET_PRICE, 2))
    look(P)
    plan()
    cutting(P, sheets)
    pics = {"build": K.render([K.of_piece(p, 1.0, shift=(K.GAPS[H][p.box], 0, 0)) for p in P], 1700, max_h=1050, **K.VIEW[H]).convert("L"),
            "finished": K.render([K.of_piece(p) for p in P], 1500, max_h=900, labels=False, **K.VIEW[H]).convert("L")}
    D = K.Doc(os.path.join(WOODS, "hole-09-carpenter.pdf"), "Mini golf: hole 9 (proposal)",
              "Mini golf  ·  hole 9, PROPOSAL: don't cut until the team says yes  ·  23 Dec  ·  all sizes in mm")
    K.page_cut(D, H, P, sheets)
    K.page_build(D, H, P, pics)
    K.page_method(D, {f"m{i}": K.one((8, f"m{i}"))[1] for i in range(1, 5)})
    D.save()


if __name__ == "__main__":
    main()
