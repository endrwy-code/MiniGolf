#!/usr/bin/env python3
"""Hole 6, Pipes (round 3, answered 16 Dec): how to build it, the parts and the cutting diagram.

Usage:  python3 tools/make_hole06_build.py
Writes: holes/06-pipes/build.svg and .png              top view by module, the side view of the box, the heights
        for-the-carpenter/hole-06-cutting.svg and .png  the parts packed onto 122 x 244 sheets of 12 mm plywood

Every size is in H6 below (cm). The lane and the pipes come from LB in make_hole06_sheets.py (round 3), so the two
can't drift apart. Plan axes as there: origin at the L's outer corner, x along leg 2 (toward the cup), y along leg 1
(toward the tee). Heights are above the floor. PNGs need node and Playwright.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, PAPER, GRASS, GRASS_D, EST, PRICES, t, dim, render, wrap_svg  # noqa
from make_hole06_sheets import LB, height_at, clearance  # noqa: E402

RAIL = "#a8743f"
COLS = {"lucky": "#2f9e44", "middle": "#e8a33a", "unlucky": "#c0392b"}

# ------------------------------------------------------------------ the design (cm) --------------------------
H6 = {
    "t": 1.2,            # 12 mm plywood everywhere
    "green": 10,         # the green's surface above the floor: a hollow deck like holes 1 and 2, so the cup has depth
    "rail": 10,          # rails 10 above the playing surface (design rules)
    "kerf": 0.4,
    # modules: (id, name, x0, x1, y0, y1) of the playing surface they carry
    "modules": [
        ("D1", "tee deck", 0, 60, 160, 260),
        ("D2", "leg 1 deck", 0, 60, 60, 160),
        ("D3", "corner deck", 0, 90, 0, 60),
        ("BX", "pipe box", 90, 160, 0, 60),
        ("G1", "green, with the cup", 160, 245, 0, 60),
        ("G2", "green, far end", 245, 330, 0, 60),
    ],
    "grass": 0.8,        # 8 mm event grass on the decks and the green (hole 1's)
    "cup_pipe": 10,      # 10 cm of 110 mm uPVC standing on the floor under the green
    "cup_pad": 4.4,      # foam pad in it, so the cup is 10 + 0.8 - 4.4 = 6.4 deep below the grass (review, 16 Dec)
    "tray": {"side": 30, "rim": 8, "back": 20},   # inside 30 x 30, rim 8, a 20 tall back board; 1 cm foam inside
}
H6["deck"] = H6["green"] + LB["deck_h"]            # 24: the raised deck, level with the pipe mouths
H6["box_top"] = H6["green"] + LB["box_h"]          # 37
W = LB["w"]                                         # 60 inside


def parts():
    """(id, part, length, width, qty, where it's cut, note). All 12 mm. Lengths and widths in cm."""
    T, dk, gr, rl = H6["t"], H6["deck"], H6["green"], H6["rail"]
    side_d, rib_d = dk + rl, dk - T                 # 34, 22.8
    side_g, rib_g = gr + rl, gr - T                 # 20, 8.8
    bh = H6["box_top"]
    c = LB["chamfer"]
    wr = LB["routes"][1]                            # the Wrong way pipe
    tr = H6["tray"]
    return [
        ("1A", "tee deck sides", 100 + T, side_d, 2, "shop", "rails 10 above the deck"),
        ("1B", "tee deck back rail", W, side_d, 1, "shop", "between the sides"),
        ("1C", "tee deck top", W, 100, 1, "shop", ""),
        ("1D", "tee deck ribs", W, rib_d, 3, "shop", "at both ends and the middle"),
        ("2A", "leg 1 deck sides", 100, side_d, 2, "shop", ""),
        ("2C", "leg 1 deck top", W, 100, 1, "shop", ""),
        ("2D", "leg 1 deck ribs", W, rib_d, 3, "shop", "at both ends and the middle"),
        ("3A", "corner outer side (leg 2)", 90 - c, side_d, 1, "shop", ""),
        ("3B", "corner outer side (leg 1)", W - c, side_d, 1, "shop", ""),
        ("3C", "corner bank (45°)", 45, side_d, 1, "shop", "trim to fit at home (about 43.6–44.8)"),
        ("3D", "corner inner side", 90 - W - T, side_d, 1, "shop", "leg 2's first 30 inside the L, less 2A's thickness"),
        ("3E", "corner top", 90, W, 1, "shop", f"cut the {c} × {c} corner off at home"),
        ("3F", "corner ribs", W, rib_d, 3, "shop", "one under the box end, one at leg 1, one between"),
        ("4A", "box side walls", 70, bh, 2, "shop", "outer one: the Wrong Way slot, at home"),
        ("4B", "box front wall (mouths)", W, bh, 1, "shop", f"three ⌀11.1 holes, bottoms at {H6['deck']}, at home"),
        ("4C", "box far wall", W, bh - gr - 6, 1, "shop", "stops 6 above the green: balls roll out under it"),
        ("4D", "box floor", W, round(math.hypot(70 - T, LB["floor_hi"]), 1), 1, "shop", f"slopes {LB['floor_hi']} over {70 - T:g}; bevel both ends"),
        ("4E", "box lid", W + 2 * T, 70, 1, "shop", "subway sign painted on; screw down for the night"),
        ("4F", "cleats", W, 3, 4, "shop", "two under the floor, two flat under the lid"),
        ("5A", "green sides (cup end)", 85, side_g, 2, "shop", ""),
        ("5C", "green top (cup end)", W, 85, 1, "shop", "⌀11.1 cup hole, 111 mm hole saw, at home"),
        ("5D", "green ribs (cup end)", W, rib_g, 3, "shop", "keep the middle one clear of the cup"),
        ("6A", "green sides (far end)", 85 + T, side_g, 2, "shop", ""),
        ("6B", "green end rail", W, side_g, 1, "shop", "between the sides"),
        ("6C", "green top (far end)", W, 85, 1, "shop", ""),
        ("6D", "green ribs (far end)", W, rib_g, 3, "shop", ""),
        ("7A", "tray base", tr["side"] + 2 * T, tr["side"] + 2 * T, 1, "shop", "1 cm foam on it"),
        ("7B", "tray sides", tr["side"] + 2 * T, tr["rim"], 2, "shop", "along the box, and the outer side"),
        ("7C", "tray upstream rim", tr["side"], tr["rim"], 1, "shop", "between the sides"),
        ("7D", "tray back board", tr["side"], tr["back"], 1, "shop", "downstream end, between the sides: stops the ball"),
    ]


def pack():
    """First-fit shelves on 244 x 122 sheets, biggest parts first. Returns [[(id, label, x, y, w, h)], ...]."""
    k = H6["kerf"]
    pieces = []
    for pid, name, L, Wd, q, _, _ in parts():
        a, b_ = max(L, Wd), min(L, Wd)       # long side along the sheet
        for i in range(q):
            pieces.append((pid, f"{a:g} × {b_:g}", a, b_))
    pieces.sort(key=lambda p: (-p[3], -p[2]))
    sheets = []                              # each: {"shelves": [[y, h, x_used]], "items": []}
    for pid, lab, w, h in pieces:
        placed = False
        for sh in sheets:
            for shelf in sh["shelves"]:
                y, hh, xu = shelf
                if h <= hh + 1e-6 and xu + w <= 244 + 1e-6:
                    sh["items"].append((pid, lab, xu, y, w, h))
                    shelf[2] = xu + w + k
                    placed = True
                    break
            if placed:
                break
            used = sum(s[1] + k for s in sh["shelves"])
            if used + h <= 122 + 1e-6:
                sh["shelves"].append([used, h, w + k])
                sh["items"].append((pid, lab, 0, used, w, h))
                placed = True
                break
        if not placed:
            sheets.append({"shelves": [[0, h, w + k]], "items": [(pid, lab, 0, 0, w, h)]})
    return [s["items"] for s in sheets]


def areas():
    used = sum(L * Wd * q for _, _, L, Wd, q, _, _ in parts())
    return used, used / (122 * 244)


# ------------------------------------------------------------------ drawings ---------------------------------
def rect(x, y, w, h, fill, stroke=INK, sw=1.0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def build_sheet():
    Wd, Hd = 1900, 1500
    dk, gr, bt, T = H6["deck"], H6["green"], H6["box_top"], H6["t"]
    b = [t(40, 50, "Hole 6, Pipes: how it's built (cm)", 30, INK, weight="bold"),
         t(40, 82, "Round 3 as the team member chose it on 16 Dec: the raised deck, the box after the corner, three pipes "
                   "(Express, Local, Wrong Way), back to the tee from the Wrong Way, the subway theme.", 16, INK2),
         t(40, 106, f"Six modules, each small enough for a car. Plywood: all 12 mm. The green is a hollow deck {gr} high so "
                    f"the cup has depth; the raised deck is {LB['deck_h']} above that, {dk} off the floor.", 16, INK2)]
    # ---------- top view ----------
    S, ox, oy = 2.3, 110, 335
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    b.append(t(40, 150, "1. From above: the six modules", 18, INK, weight="bold"))
    c = LB["chamfer"]
    fills = {"D1": "#9fd08a", "D2": "#9fd08a", "D3": "#9fd08a", "BX": "#efe3cd", "G1": GRASS, "G2": GRASS}
    for mid, name, x0, x1, y0, y1 in H6["modules"]:
        if mid == "D3":
            pts = [(x0, c), (c, y0), (x1, y0), (x1, y1), (x0, y1)]
        else:
            pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        d = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts) + " Z"
        b.append(f'<path d="{d}" fill="{fills[mid]}" stroke="{RAIL}" stroke-width="5" stroke-linejoin="round"/>')
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        b.append(t(X(cx), Y(cy) - 4, mid, 17, INK, "middle", "bold"))
        b.append(t(X(cx), Y(cy) + 14, name, 12, INK, "middle"))
        b.append(t(X(cx), Y(cy) + 29, f"surface {dk if mid[0] == 'D' else (gr if mid[0] == 'G' else bt)}"
                   + (" (lid)" if mid == "BX" else ""), 11.5, INK2, "middle"))
    # pipes in the box (lid off), mouths, tray, cup, tee
    x0b = LB["box_x0"]
    for (name, out, kind, mu, (se, ue), prof) in sorted(LB["routes"], key=lambda r: r[2] == "closed"):
        b.append(f'<line x1="{X(x0b):.1f}" y1="{Y(mu):.1f}" x2="{X(x0b + se):.1f}" y2="{Y(ue):.1f}" stroke="{COLS[out]}" '
                 f'stroke-width="{11 * S:.1f}" stroke-opacity="0.75"/>')
    tx, ty_, tw, th = LB["tray"]
    b.append(rect(X(tx), Y(ty_), tw * S, th * S, "#f3d6d1", COLS["unlucky"], 2, 'rx="6"'))
    b.append(t(X(tx + tw) + 8, Y(ty_ + 10), "tray (7)", 12, COLS["unlucky"], weight="bold"))
    b.append(t(X(tx + tw) + 8, Y(ty_ + 10) + 15, "on the floor, screwed", 12, COLS["unlucky"]))
    b.append(t(X(tx + tw) + 8, Y(ty_ + 10) + 30, "to the box; back board", 12, COLS["unlucky"]))
    b.append(t(X(tx + tw) + 8, Y(ty_ + 10) + 45, "at the far end", 12, COLS["unlucky"]))
    b.append(rect(X(tx + tw), Y(ty_), 1.2 * S, tw * S, COLS["unlucky"], COLS["unlucky"], 1))
    cx_, cy_ = LB["cup"]
    b.append(f'<circle cx="{X(cx_):.1f}" cy="{Y(cy_):.1f}" r="{5.55 * S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx_), Y(cy_) + 26, "cup", 12, INK, "middle", "bold"))
    tx0, ty0 = LB["tee"]
    b.append(f'<circle cx="{X(tx0):.1f}" cy="{Y(ty0):.1f}" r="{4 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx0) + 16, Y(ty0) + 5, "tee", 12, INK, weight="bold"))
    # joints
    b.append(dim(X(0), Y(-62), X(330), Y(-62), "330 inside, 332.4 outside", -12, INK2, size=12))
    for xa, xb, lab in ((0, 90, "90"), (90, 160, "70"), (160, 245, "85"), (245, 330, "85")):
        b.append(dim(X(xa), Y(-46), X(xb), Y(-46), lab, -10, INK3, size=11))
    b.append(dim(X(-30), Y(0), X(-30), Y(260), "260 inside", 14, INK2, size=12, side=-1))
    for ya, yb, lab in ((0, 60, "60"), (60, 160, "100"), (160, 260, "100")):
        b.append(dim(X(-12), Y(ya), X(-12), Y(yb), lab, 10, INK3, size=11, side=-1))
    b.append(dim(X(0), Y(272), X(60), Y(272), "60", 12, INK2, size=11))
    # ---------- the heights, unfolded along the lane ----------
    S2, bx0, base = 1.55, 1000, 440
    Xs = lambda s: bx0 + s * S2
    Z = lambda h: base - h * S2 * 1.6
    b.append(t(980, 160, "2. The heights, unfolded along the lane (above the floor; heights drawn 1.6× taller)", 18, INK, weight="bold"))
    run = [("D1", 0, 100, dk), ("D2", 100, 200, dk), ("D3", 200, 290, dk), ("BX", 290, 360, None), ("G1", 360, 445, gr), ("G2", 445, 530, gr)]
    b.append(f'<line x1="{Xs(-10):.1f}" y1="{Z(0):.1f}" x2="{Xs(540):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    for mid, a_, e_, h in run:
        if h is None:
            b.append(rect(Xs(a_), Z(bt), (e_ - a_) * S2, (bt) * S2 * 1.6, "#efe3cd", RAIL, 2))
            b.append(f'<line x1="{Xs(a_):.1f}" y1="{Z(gr + LB["floor_hi"]):.1f}" x2="{Xs(e_):.1f}" y2="{Z(gr):.1f}" stroke="{RAIL}" stroke-width="2" stroke-dasharray="6 4"/>')
            b.append(t(Xs((a_ + e_) / 2), Z(bt) - 8, f"box {bt}", 12, INK, "middle", "bold"))
        else:
            b.append(rect(Xs(a_), Z(h), (e_ - a_) * S2, h * S2 * 1.6, "#9fd08a" if mid[0] == "D" else GRASS, RAIL, 1.5))
            b.append(f'<line x1="{Xs(a_):.1f}" y1="{Z(h + 10):.1f}" x2="{Xs(e_):.1f}" y2="{Z(h + 10):.1f}" stroke="{RAIL}" stroke-width="3"/>')
            b.append(t(Xs((a_ + e_) / 2), Z(h) + 16, f"{mid}: {h}", 12, INK, "middle", "bold"))
    b.append(t(Xs(50), Z(dk + 10) - 8, f"rail tops {dk + 10}", 11.5, RAIL, "middle"))
    b.append(t(Xs(487), Z(gr + 10) - 8, f"rail tops {gr + 10}", 11.5, RAIL, "middle"))
    b.append(t(Xs(0), Z(0) + 22, "tee end", 11.5, INK2))
    b.append(t(Xs(200), Z(0) + 22, "the corner (bank)", 11.5, INK2))
    b.append(t(Xs(530), Z(0) + 22, "far end", 11.5, INK2, "end"))
    # ---------- the box from the side ----------
    S3, sx, sb = 5.0, 1060, 860
    X3 = lambda s: sx + s * S3
    Z3 = lambda h: sb - h * S3
    b.append(t(980, 560, "3. The pipe box from the side (true scale, near wall removed)", 18, INK, weight="bold"))
    b.append(f'<line x1="{X3(-25):.1f}" y1="{Z3(0):.1f}" x2="{X3(100):.1f}" y2="{Z3(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(rect(X3(-25), Z3(dk), 25 * S3, dk * S3, "#9fd08a", GRASS_D, 1, 'fill-opacity="0.6"'))
    b.append(t(X3(-12.5), Z3(dk / 2), "D3", 13, INK, "middle", "bold"))
    b.append(rect(X3(70), Z3(gr), 30 * S3, gr * S3, GRASS, GRASS_D, 1, 'fill-opacity="0.8"'))
    b.append(t(X3(85), Z3(gr / 2) + 4, "G1", 13, INK, "middle", "bold"))
    b.append(rect(X3(-T), Z3(bt), T * S3, bt * S3, "#d8c39b", RAIL, 1))                     # front wall
    b.append(rect(X3(70), Z3(bt), T * S3, (bt - gr - 6) * S3, "#d8c39b", RAIL, 1))         # far wall
    b.append(rect(X3(-T), Z3(bt) - T * S3, (70 + 2 * T) * S3, T * S3, "#c9a46c", RAIL, 1))  # lid
    b.append(t(X3(35), Z3(bt) - 10, "lid (4E), lifts off", 12, INK, "middle"))
    gs = H6["grass"]
    b.append(f'<line x1="{X3(0):.1f}" y1="{Z3(gr + gs + LB["floor_hi"]):.1f}" x2="{X3(70):.1f}" y2="{Z3(gr + gs):.1f}" stroke="{RAIL}" stroke-width="4"/>')
    b.append(t(X3(30), Z3(gr) + 20, "box floor (4D), on cleats", 12, RAIL))
    for (name, out, kind, mu, (se, ue), prof) in LB["routes"]:
        pts = " ".join(f"{X3(a_):.1f},{Z3(h + gr):.1f}" for a_, h in prof)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{COLS[out]}" stroke-width="3.5"/>')
        if kind == "closed":
            top = " ".join(f"{X3(a_):.1f},{Z3(h + gr + 10.4):.1f}" for a_, h in prof)
            b.append(f'<polyline points="{top}" fill="none" stroke="{COLS[out]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    b.append(t(X3(70) + 8, Z3(bt - 4), "far wall (4C) stops", 12, INK2))
    b.append(t(X3(70) + 8, Z3(bt - 4) + 15, "6 above the green", 12, INK2))
    b.append(t(X3(-3), Z3(dk) - 50, "front wall (4B):", 12, INK2, "end"))
    b.append(t(X3(-3), Z3(dk) - 35, "the three mouths,", 12, INK2, "end"))
    b.append(t(X3(-3), Z3(dk) - 20, f"bottoms at {dk}", 12, INK2, "end"))
    wr = LB["routes"][1]
    b.append(t(X3(70) + 8, Z3(bt - 4) + 40, "Wrong Way (red) leaves", 11.5, COLS["unlucky"]))
    b.append(t(X3(70) + 8, Z3(bt - 4) + 55, "through the outer wall", 11.5, COLS["unlucky"]))
    b.append(t(X3(70) + 8, Z3(bt - 4) + 70, "into the tray", 11.5, COLS["unlucky"]))
    for h, lab in ((dk, f"{dk}"), (bt, f"{bt}"), (gr, f"{gr}")):
        b.append(t(X3(100) + 10, Z3(h) + 4, lab, 11.5, INK3))
    pairs, slopes = clearance([r[2:] for r in LB["routes"]])
    gap = min(g for (_, _, g, _) in pairs if g is not None)
    lines = [(COLS[o], f"{n}: {k}, falls " + " then ".join(f"{v:.0f}°" for v in sl)) for (n, o, k, *_), (sl, ln) in zip(LB["routes"], slopes)]
    for i, (col, ln) in enumerate(lines):
        b.append(f'<line x1="990" y1="{sb + 36 + i * 21 - 5}" x2="1014" y2="{sb + 36 + i * 21 - 5}" stroke="{col}" stroke-width="3.5"/>')
        b.append(t(1022, sb + 36 + i * 21, ln, 13, INK2))
    b.append(t(990, sb + 36 + 3 * 21 + 4, f"The closed pipe clears the Local channel by {gap:.1f} (0.5 needed). Pipe: about 1.6 m of 110 mm uPVC, cup included.", 12.5, INK))
    # ---------- build notes ----------
    ny = 1020
    b.append(t(40, ny, "4. Building it", 18, INK, weight="bold"))
    notes = [
        "1. Shop: every part is a rectangle (cutting sheet). At home: the corner off 3E, trim the bank (3C) to fit, the mouths, the cup hole and the Wrong Way slot.",
        f"2. Decks (D1–D3) and greens (G1, G2): each a hollow box like hole 2's. Side boards stand on the floor and are the rails, {H6['rail']} above the surface;",
        "   ribs stand on the floor between them; the top sits on the ribs, glued and screwed. Pre-drill every edge screw (30 mm).",
        f"3. Box (BX): stand the walls on the floor, screw the front and far walls between the sides; fix the floor on two cleats, {gr + H6['grass'] + LB['floor_hi']:.1f} high at the",
        f"   front and {gr + H6['grass']:.1f} at the back (level with the green's grass). Pipes on offcut cradles, glued; open channels end resting on the grass.",
        f"4. The mouths: 111 mm hole saw through 4B, hole bottoms at {dk}. Cut each pipe's end to its angle (the Wrong Way's is 28°) and butt it on the inside face.",
        "5. The Wrong Way leaves through the outer wall at a slant: hold the pipe in place, mark round it (about 19 × 11), then open the slot's downstream edge 2–3 cm.",
        f"6. The cup: 111 mm hole in 5C; {H6['cup_pipe']} cm of 110 mm uPVC stands on the floor under it, a {H6['cup_pad']} cm foam pad inside (6.4 deep below the grass).",
        "7. Joints: two M6 bolts through each pair of touching ribs (D1-D2, D2-D3, D3-box front, G1-G2); mending plates on the outside of the box-G1 joint.",
        "8. Grass: join pieces mid-module, never over a module joint. Lid: painted as the subway sign (made-up names, no real line symbols); lid cleats flat.",
        "9. Test with the lid off: 20 hard putts at the mouths, 20 balls down each pipe. Then screw the lid down for the night. Screw the tray to the box.",
    ]
    for i, n_ in enumerate(notes):
        b.append(t(40, ny + 30 + i * 22, n_, 13.5, INK2))
    used, nsh = areas()
    sheets = pack()
    b.append(t(40, ny + 30 + len(notes) * 22 + 24,
               f"Plywood: {len(sheets)} sheets of 12 mm (S${len(sheets) * PRICES['12']:.2f}); the parts use {nsh:.1f} sheets' worth, so about half of sheet 4 is spare. "
               "Cutting: for-the-carpenter/hole-06-cutting.png.", 14, INK, weight="bold"))
    b.append(t(40, Hd - 20, "Claude's build proposal from the round 3 design; heights and sizes are for the team to check. "
                             "The footprint is ≈ 332 × 262 outside, ≈ 332 × 298 with the tray.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 6: how it's built", b), Wd, Hd


def cutting_sheet():
    sheets = pack()
    sc = 3.0
    Wd = int(40 + 244 * sc + 60 + 760)
    Hd = int(170 + len(sheets) * (122 * sc + 52) + 40)
    n = len(sheets)
    b = [t(40, 56, "Hole 6, Pipes: cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, f"{n} sheets of 12 mm plywood, 122 × 244 (S${n * PRICES['12']:.2f} at Sing Mah Hup Kee's prices). "
                   f"Saw allowance {H6['kerf']} between parts.", 16, INK2),
         t(40, 114, "Every part is a rectangle: the shop can cut them all. At home: the corner off 3E, the bevels on 3C, "
                    "the three mouths (4B), the cup hole (5C) and the Wrong Way slot (4A). Cut 3C a little long and trim it.", 16, INK2)]
    cols = {"1": "#e3efd9", "2": "#e3efd9", "3": "#d3e8c4", "4": "#f3e3c9", "5": "#d9e6f2", "6": "#d9e6f2", "7": "#f3d6d1"}
    y0 = 140
    for i, items in enumerate(sheets):
        b.append(t(40, y0 + 18, f"12 mm sheet {i + 1}", 17, INK, weight="bold"))
        top = y0 + 30
        b.append(rect(40, top, 244 * sc, 122 * sc, "#fbfbfb", INK, 1.4))
        for pid, lab, x, y, w, h in items:
            b.append(rect(40 + x * sc, top + y * sc, w * sc, h * sc, cols[pid[0]], INK, 0.9))
            fs = 12.5 if h * sc > 30 else 10
            txt = f"{pid} {lab}" if w * sc > 100 else pid
            if h * sc > 11:
                b.append(t(40 + (x + w / 2) * sc, top + (y + h / 2) * sc + 4, txt, fs, INK, "middle", "bold" if w * sc > 100 else "normal"))
        y0 = top + 122 * sc + 22
    tx, ty = 40 + 244 * sc + 50, 160
    b.append(t(tx, ty, "Parts (all 12 mm)", 20, INK, weight="bold"))
    ty += 28
    for h_, dx in (("ID", 0), ("Part", 40), ("Size", 270), ("Qty", 380), ("Note", 420)):
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 6
    for pid, name, L, Wd_, q, _, note in parts():
        ty += 20
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 40, ty, name, 13, INK))
        b.append(t(tx + 270, ty, f"{L:g} × {Wd_:g}", 13, INK2))
        b.append(t(tx + 380, ty, f"{q}", 13, INK2))
        b.append(t(tx + 420, ty, note, 12, INK3))
    ty += 40
    b.append(t(tx, ty, "Also needed (not plywood)", 15, INK, weight="bold"))
    hw = ["110 mm uPVC drainage pipe, about 1.6 m: one 72 piece halved lengthways (Express and Local),",
          "  one 72 piece whole (Wrong Way), one 10 piece (the cup sleeve); cut the ends to fit",
          "111 mm hole saw (shared with holes 1, 2 and 5)",
          "≈ 3.1 m² of 8 mm grass, carpet tape; 1 cm EVA foam (tray) and a 4.4 cm foam pad (cup)",
          "Wood screws 30 mm (≈ 200), PVA glue; 8 M6 × 50 bolts with washers and nuts; 2 mending plates",
          "Paint for the lid's subway sign and the box; non-slip rug underlay under every module"]
    for i, h_ in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, h_, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 6 cutting", b), Wd, Hd


cut_sheets = cutting_sheet   # the name make_cut_list.py calls


if __name__ == "__main__":
    used, nsh = areas()
    sheets = pack()
    print(f"parts: {used / 1e4:.2f} m² = {nsh:.2f} sheets; packed onto {len(sheets)} sheets")
    for i, s in enumerate(sheets):
        print(f"  sheet {i + 1}: " + ", ".join(p[0] for p in s))
    svg, w, h = build_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "build"))
    svg, w, h = cutting_sheet()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "hole-06-cutting"))
