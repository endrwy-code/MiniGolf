#!/usr/bin/env python3
"""Hole 6, Pipes, round 4 (OK'd by the team member 17 Dec): how to build it, the parts and the cutting diagram.

Usage:  python3 tools/make_hole06_build.py
Writes: holes/06-pipes/build.svg and .png              top view by module, the box from the side, the heights
        holes/06-pipes/final.svg and .png              the simple picture: how it plays and the four fixes (17 Dec)
        for-the-carpenter/hole-06-cutting.svg and .png  the parts packed onto 122 x 244 sheets of 12 mm plywood

The lane, the box and the routes come from R4 in make_hole06_sheets.py (round 4). Plan axes as there: origin at the
L's outer corner, x along leg 2 (toward the cup), y along leg 1 (toward the tee). Heights above the floor. Round 3's
build (box after the corner) is superseded and lives in git history. PNGs need node and Playwright.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, PRICES, t, dim, render, wrap_svg  # noqa: E402
from make_hole06_sheets import R4, clearance  # noqa: E402

RAIL = "#a8743f"
COLS = {"lucky": "#2f9e44", "middle": "#e8a33a", "unlucky": "#c0392b"}

# ------------------------------------------------------------------ the design (cm) --------------------------
H6 = {
    "t": 1.2, "kerf": 0.4,
    "green": 10,          # the green's plywood top above the floor (hollow deck, so the cup has depth)
    "grass": 0.8,         # 8 mm grass on the tee deck and the green
    "rail": 10,           # rails 10 above the grass
    # modules: (id, name, x0, x1, y0, y1) of the playing surface they carry
    "modules": [
        ("D1", "tee deck", 0, 60, 130, 250),
        ("BX", "pipe box", 0, 60, 60, 130),
        ("G1", "green: the corner", 0, 125, 0, 60),
        ("G2", "green: leg 2, the cup", 125, 250, 0, 60),
    ],
    "g1_ribs_x": (31, 62, 93, 124.4),   # G1 ribs across leg 2 (centres, x); one more along y = 59.4 under the box edge
    "g2_ribs_x": (125.6, 160, 212, 248.8),  # G2 ribs: clear of the cup (x 184.5–195.5)
    "arch": (14, 10),     # square openings in the far wall over each exit (review fix 8; no curves, 18 Dec)
    "cup_pad": 4.4,       # foam pad in the 10 cm cup sleeve: 6.4 deep below the grass
    # the box floor, above the green's plywood: low enough that the low channel (exit 1) lies on it (review 17 Dec)
    "floor_front": 6.6, "floor_back": 0.8,
    "stop_s": 8,          # the stop board 8 inside the mouths' wall, its foam face at 7: a ball can't wedge (review)
    "stop_len": 21.5,     # from the right wall to 38.5 from the left rail: balls off the right wedge come in at ~40° (review of the fixes)
    # the four play fixes agreed 17 Dec (working-sheet §9.3); the wall's new length (36) is in R4
    "throat": 8.0,        # open in front of each mouth between the funnel wedges: a round mouth passes a ball within ±2.2 of its centre; 8.0 keeps ±1.9 (review)
    "wedge_d": 12,        # the wedges reach 12 from the mouths' wall toward the tee
    "wedge_h": 4.8,       # four layers of 12 mm offcut, glued (or printed); fixed to the box's front wall so they stay lined up with the mouths
}
H = H6
H["deck"] = H["green"] + R4["deck_h"]          # 24: the tee deck's plywood top, level with the mouths' inside bottoms
H["box_top"] = H["green"] + R4["box_h"]        # 37
H["side_d"] = H["deck"] + H["grass"] + H["rail"]   # 34.8
H["side_g"] = H["green"] + H["grass"] + H["rail"]  # 20.8
H["block_h"] = H["grass"] + H["rail"]          # 10.8: the wall, kicker and bank stand on the green's plywood
W = R4["w"]


def seglen(a, b):
    return round(math.hypot(b[0] - a[0], b[1] - a[1]), 1)


def wedges():
    """The funnel wedges on the tee deck, in front of the mouths' wall: plan triangles [(x, y)], left to right.
    One against each side rail and one between each pair of mouths, leaving H['throat'] open at each mouth."""
    yf = R4["box_y0"] + R4["box_len"]          # 130: the mouths' wall, the tee side
    d, g = H["wedge_d"], H["throat"] / 2
    e = [0] + [v for mu in sorted(r[3] for r in R4["routes"]) for v in (mu - g, mu + g)] + [W]
    return ([[(0, yf), (e[1], yf), (0, yf + d)]]
            + [[(a, yf), (b_, yf), ((a + b_) / 2, yf + d)] for a, b_ in ((e[2], e[3]), (e[4], e[5]))]
            + [[(e[6], yf), (W, yf), (W, yf + d)]])


def way_out():
    """Exit 1's way out of the corridor: from the wall's end square to the bevel (x + y = chamfer). (end, foot, gap)."""
    wx, wy = R4["wall"][2] - H["t"] / 2, R4["wall"][3]      # the board's corner on the corridor side
    k = (wx + wy - R4["chamfer"]) / 2
    return (wx, wy), (wx - k, wy - k), round(k * math.sqrt(2), 1)


def parts():
    """(id, part, length, width, qty, note). All 12 mm, all rectangles."""
    T, c = H["t"], R4["chamfer"]
    rib_d, rib_g = H["deck"] - T, H["green"] - T      # 22.8, 8.8
    wx0, wy0, wx1, wy1 = R4["wall"]
    kx0, ky0, kx1, ky1 = R4["kicker"]
    bank = R4["bank"]
    return [
        ("1A", "tee deck sides", 120 + T, H["side_d"], 2, "rails 10 above the grass"),
        ("1B", "tee deck back rail", W, H["side_d"], 1, "between the sides"),
        ("1C", "tee deck top", W, 120, 1, ""),
        ("1D", "tee deck ribs", W, rib_d, 3, "one at the box end, one middle, one at the back"),
        ("4A", "box side walls", 70, H["box_top"], 2, "the rails along the box"),
        ("4B", "box front wall (mouths)", W, H["box_top"], 1, "three ⌀11.1 holes, bottoms at 24 (the shop)"),
        ("4C", "box far wall", W, H["box_top"], 1, "full height; square openings 14 wide × 10 tall over the exits, from 10.8 up"),
        ("4D", "box floor", W, round(math.hypot(70 - 2 * T, H["floor_front"] - H["floor_back"]), 1), 1, "between the walls; slopes to the far wall, level with the grass there"),
        ("4E", "box lid", W + 2 * T, 70, 1, "lift-off to test; 4 screws for the night"),
        ("4F", "cleats and cradles", W, 3, 6, "from offcuts (not on the sheets): floor and lid cleats, pipe cradles"),
        ("4G", "stop board", H["stop_len"], 12, 1, "8 inside the right mouth, foam face at 7; from the right wall to 38.5 from the left"),
        ("5A", "green outer side (leg 2)", 125 - c, H["side_g"], 1, "from the corner's bevel to the module joint"),
        ("5B", "green outer side (leg 1)", W - c, H["side_g"], 1, "beside the box's end"),
        ("5C", "green corner bevel (45°)", 45, H["side_g"], 1, "trim to fit at the build (≈ 43.6–44.8)"),
        ("5D", "green inner side", 125 - W - T, H["side_g"], 1, "inside the L, from the box to the joint"),
        ("5E", "green top (corner)", 125, W, 1, f"the {c} × {c} corner cut off (the shop)"),
        ("5F", "green ribs (corner)", W, H["green"] - T, 4, "three across, one along under the box edge"),
        ("5G", "green rib at x 31", W - T, H["green"] - T, 1, "stops at the rib along the box edge"),
        ("6A", "green sides (leg 2)", 125 + T, H["side_g"], 2, ""),
        ("6B", "green end rail", W, H["side_g"], 1, "between the sides"),
        ("6C", "green top (leg 2)", 125, W, 1, "⌀11.1 cup hole (the shop), 190 along, 30 in"),
        ("6D", "green ribs (leg 2)", W, H["green"] - T, 4, "clear of the cup"),
        ("7A", "the wall", seglen((wx0, wy0), (wx1, wy1)), H["block_h"], 1, "between exits 1 and 2; stands on the grass; screwed up from below after the test"),
        ("7B", "the kicker", seglen((kx0, ky0), (kx1, ky1)), H["block_h"], 1, "45°, turns exit 2 left; on the grass; screwed from below after the test"),
        ("7C", "the bank", seglen(bank[0], bank[1]), H["block_h"], 1, "45° in leg 2's outer corner; ends trimmed; screwed from below after the test"),
        ("7D", "the bank's back", 22, H["block_h"], 1, "from offcuts (not on the sheets): closes the triangle behind the bank"),
        ("7E", "funnel wedges, between mouths", H["wedge_d"], round(wedges()[1][1][0] - wedges()[1][0][0], 1), 8,
         "from offcuts (not on the sheets): triangles, 2 wedges × 4 layers glued; screwed to 4B"),
        ("7F", "funnel wedges, at the rails", H["wedge_d"], round(wedges()[0][1][0], 1), 8,
         "from offcuts (not on the sheets): right triangles, 2 wedges × 4 layers; screwed to 4B"),
    ]


def pack():
    """First-fit shelves on 244 x 122 sheets, biggest parts first. Returns [[(id, label, x, y, w, h)], ...]."""
    k = H["kerf"]
    pieces = []
    for pid, name, L, Wd, q, note in parts():
        if note.startswith("from offcuts"):
            continue
        a, b_ = max(L, Wd), min(L, Wd)
        pieces += [(pid, f"{a:g} × {b_:g}", a, b_)] * q
    pieces.sort(key=lambda p: (-p[3], -p[2]))
    sheets = []
    for pid, lab, w, h in pieces:
        done = False
        for sh in sheets:
            for shelf in sh["shelves"]:
                y, hh, xu = shelf
                if h <= hh + 1e-6 and xu + w <= 244 + 1e-6:
                    sh["items"].append((pid, lab, xu, y, w, h))
                    shelf[2] = xu + w + k
                    done = True
                    break
            if done:
                break
            used = sum(s[1] + k for s in sh["shelves"])
            if used + h <= 122 + 1e-6:
                sh["shelves"].append([used, h, w + k])
                sh["items"].append((pid, lab, 0, used, w, h))
                done = True
                break
        if not done:
            sheets.append({"shelves": [[0, h, w + k]], "items": [(pid, lab, 0, 0, w, h)]})
    return [s["items"] for s in sheets]


def areas():
    used = sum(L * Wd * q for _, _, L, Wd, q, _ in parts())
    return used, used / (122 * 244)


def rect(x, y, w, h, fill, stroke=INK, sw=1.0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def build_sheet():
    Wd, Hd = 1900, 1500
    dk, gr, bt = H["deck"], H["green"], H["box_top"]
    c = R4["chamfer"]
    b = [t(40, 50, "Hole 6, Pipes, round 4: how it's built (cm)", 30, INK, weight="bold"),
         t(40, 82, "Round 4 and this build, OK'd by the team member on 17 Dec, with the four play fixes agreed the same day "
                   "(funnel wedges, a 36 wall, blocks fixed after the test, the drop tested). All 12 mm plywood.", 16, INK2),
         t(40, 106, f"Four modules, each small enough for a car. The green is a hollow deck {gr} high so the cup has depth; the tee deck is "
                    f"{R4['deck_h']} above it ({dk} off the floor), level with the pipe mouths; the box top is {bt}.", 16, INK2),
         t(40, 150, "1. From above: the four modules (the tee is at the bottom; you putt up leg 1)", 18, INK, weight="bold")]
    S, ox, oy = 2.5, 120, 240
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    fills = {"D1": "#9fd08a", "BX": "#efe3cd", "G1": GRASS, "G2": GRASS}
    for mid, name, x0, x1, y0, y1 in H["modules"]:
        pts = [(x0, c), (c, y0), (x1, y0), (x1, y1), (x0, y1)] if mid == "G1" else [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        d = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts) + " Z"
        b.append(f'<path d="{d}" fill="{fills[mid]}" stroke="{RAIL}" stroke-width="5" stroke-linejoin="round"/>')
        lx, ly = {"G1": (95, 40), "G2": (150, 28), "BX": (95, 95)}.get(mid, ((x0 + x1) / 2, (y0 + y1) / 2))
        lab_h = {"D1": dk, "BX": bt, "G1": gr, "G2": gr}[mid]
        b.append(t(X(lx), Y(ly) - 4, mid, 17, INK, "middle", "bold"))
        b.append(t(X(lx), Y(ly) + 13, name, 12, INK, "middle"))
        b.append(t(X(lx), Y(ly) + 28, f"{'top' if mid == 'BX' else 'plywood top'} {lab_h}", 11.5, INK2, "middle"))
    # routes in the box (lid off)
    yd = R4["box_y0"] + R4["box_len"]
    P = lambda s_, u: (X(u), Y(yd - s_))
    for (ex, out, kind, mu, (se, ue), prof) in sorted(R4["routes"], key=lambda r: r[0] != "1"):
        (x1, y1), (x2, y2) = P(0, mu), P(se, ue)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{COLS[out]}" stroke-width="{11 * S:.1f}" stroke-opacity="0.75"/>')
        b.append(t(x2, y2 - 6, f"exit {ex}", 11.5, INK, "middle", "bold"))
    # wall, kicker, bank, cup, tee
    for key, col in (("wall", "#333"), ("kicker", "#6b4b2a")):
        x0, y0, x1, y1 = R4[key]
        b.append(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="{col}" stroke-width="{1.2 * S + 3:.1f}"/>')
    b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in R4["bank"])}" fill="#6b4b2a"/>')
    for tri in wedges():
        b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in tri)}" fill="#6b4b2a"/>')
    b.append(t(X(64), Y(140), "funnel wedges (7E, 7F)", 11.5, "#6b4b2a", "start", "bold"))
    (ex_, ey_), (fx_, fy_), gap = way_out()
    b.append(f'<line x1="{X(ex_):.1f}" y1="{Y(ey_):.1f}" x2="{X(fx_):.1f}" y2="{Y(fy_):.1f}" stroke="#1f6fb2" stroke-width="2.5" stroke-dasharray="4 3"/>')
    b.append(t(X(fx_) - 4, Y(fy_) + 2, f"{gap:g}", 11.5, "#1f6fb2", "end", "bold"))
    b.append(t(X(22), Y(14), "wall (7A)", 11.5, INK, "start", "bold"))
    b.append(t(X(48), Y(52), "kicker (7B)", 11.5, "#6b4b2a", "start", "bold"))
    b.append(t(X(84), Y(10), "bank (7C)", 11.5, "#6b4b2a", "start", "bold"))
    cx, cy = R4["cup"]
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{5.55 * S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    b.append(t(X(cx), Y(cy) + 26, "cup", 12, INK, "middle", "bold"))
    tx0, ty0 = R4["tee"]
    b.append(f'<circle cx="{X(tx0):.1f}" cy="{Y(ty0):.1f}" r="{4 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx0) + 16, Y(ty0) + 5, "tee", 12, INK, weight="bold"))
    b.append(dim(X(0), Y(-20), X(250), Y(-20), "250 along the outside", -12, INK2, size=12))
    for xa, xb in ((0, 125), (125, 250)):
        b.append(dim(X(xa), Y(-8), X(xb), Y(-8), f"{xb - xa}", -9, INK3, size=11))
    b.append(dim(X(-24), Y(0), X(-24), Y(250), "250 along the outside", 14, INK2, size=12, side=-1))
    for ya, yb in ((0, 60), (60, 130), (130, 250)):
        b.append(dim(X(-10), Y(ya), X(-10), Y(yb), f"{yb - ya}", 9, INK3, size=11, side=-1))
    b.append(dim(X(0), Y(262), X(60), Y(262), "60", 12, INK2, size=11))
    # ---------- heights, unfolded ----------
    S2, bx0, base = 1.7, 900, 430
    Xs = lambda s: bx0 + s * S2
    Z = lambda h: base - h * S2 * 1.6
    b.append(t(880, 150, "2. The heights, unfolded from the tee to the far end (heights drawn 1.6× taller)", 18, INK, weight="bold"))
    run = [("D1", 0, 120, dk), ("BX", 120, 190, None), ("G1", 190, 280, gr), ("G2", 280, 470, gr)]
    b.append(f'<line x1="{Xs(-10):.1f}" y1="{Z(0):.1f}" x2="{Xs(480):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    for mid, a_, e_, h in run:
        if h is None:
            b.append(rect(Xs(a_), Z(bt), (e_ - a_) * S2, bt * S2 * 1.6, "#efe3cd", RAIL, 2))
            b.append(t(Xs((a_ + e_) / 2), Z(bt) - 8, f"box {bt}", 12, INK, "middle", "bold"))
        else:
            b.append(rect(Xs(a_), Z(h), (e_ - a_) * S2, h * S2 * 1.6, "#9fd08a" if mid == "D1" else GRASS, RAIL, 1.5))
            b.append(f'<line x1="{Xs(a_):.1f}" y1="{Z(h + H["grass"] + 10):.1f}" x2="{Xs(e_):.1f}" y2="{Z(h + H["grass"] + 10):.1f}" stroke="{RAIL}" stroke-width="3"/>')
            b.append(t(Xs((a_ + e_) / 2), Z(h) + 16, f"{mid}: {h}", 12, INK, "middle", "bold"))
    b.append(t(Xs(60), Z(H["side_d"]) - 8, f"rail tops {H['side_d']:g}", 11.5, RAIL, "middle"))
    b.append(t(Xs(380), Z(H["side_g"]) - 8, f"rail tops {H['side_g']:g}", 11.5, RAIL, "middle"))
    b.append(t(Xs(0), Z(0) + 22, "tee end", 11.5, INK2))
    b.append(t(Xs(470), Z(0) + 22, "far end (leg 2)", 11.5, INK2, "end"))
    # ---------- the box from the side ----------
    S3, sx, sb = 5.0, 980, 880
    X3 = lambda s: sx + s * S3
    Z3 = lambda h: sb - h * S3
    b.append(t(880, 540, "3. The pipe box from the side (true scale): mouths on the left, the corner on the right", 18, INK, weight="bold"))
    b.append(f'<line x1="{X3(-22):.1f}" y1="{Z3(0):.1f}" x2="{X3(100):.1f}" y2="{Z3(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    b.append(rect(X3(-22), Z3(dk), 22 * S3, dk * S3, "#9fd08a", GRASS_D, 1, 'fill-opacity="0.6"'))
    b.append(t(X3(-11), Z3(dk / 2), "D1", 13, INK, "middle", "bold"))
    b.append(rect(X3(70), Z3(gr), 30 * S3, gr * S3, GRASS, GRASS_D, 1, 'fill-opacity="0.8"'))
    b.append(t(X3(85), Z3(gr / 2) + 4, "G1", 13, INK, "middle", "bold"))
    b.append(rect(X3(-1.2), Z3(bt), 1.2 * S3, bt * S3, "#d8c39b", RAIL, 1))
    b.append(rect(X3(70), Z3(bt), 1.2 * S3, bt * S3, "#d8c39b", RAIL, 1))
    b.append(rect(X3(69.6), Z3(gr + 10.8), 2.0 * S3, 10 * S3, "#f6efe2", "none", 0))
    b.append(rect(X3(-1.2), Z3(bt) - 1.2 * S3, 72.4 * S3, 1.2 * S3, "#c9a46c", RAIL, 1))
    b.append(f'<line x1="{X3(1.2):.1f}" y1="{Z3(gr + H["floor_front"]):.1f}" x2="{X3(68.8):.1f}" y2="{Z3(gr + H["floor_back"]):.1f}" stroke="{RAIL}" stroke-width="4"/>')
    b.append(t(X3(28), Z3(gr) + 22, "box floor (4D) on cleats; foam fills round the channels", 12, RAIL, "middle"))
    for (ex, out, kind, mu, (se, ue), prof) in R4["routes"]:
        pts = " ".join(f"{X3(a_):.1f},{Z3(h + gr):.1f}" for a_, h in prof)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{COLS[out]}" stroke-width="3.5"/>')
    b.append(f'<line x1="{X3(H["stop_s"]):.1f}" y1="{Z3(dk + 0.5):.1f}" x2="{X3(H["stop_s"]):.1f}" y2="{Z3(dk + 11):.1f}" stroke="#1f6fb2" stroke-width="6"/>')
    b.append(t(X3(10), Z3(dk + 6), "stop board (4G), foam face", 12, "#1f6fb2"))
    b.append(t(X3(73), Z3(bt - 3), "far wall (4C), full height:", 12, INK2))
    b.append(t(X3(73), Z3(bt - 3) + 15, "square openings 14 × 10 at the exits", 12, INK2))
    b.append(t(X3(-3), Z3(dk) - 20, f"mouths, bottoms at {dk}", 12, INK2, "end"))
    pairs, slopes = clearance([r[2:] for r in R4["routes"]])
    gaps = [g for (_, _, g, _) in pairs if g is not None]
    names = {"1": "exit 1 (right mouth, drops to the low channel)", "2": "exit 2 (left mouth)", "3": "exit 3 (middle mouth)"}
    for i, ((ex, out, *_), (sl, ln)) in enumerate(zip(R4["routes"], slopes)):
        y = sb + 36 + i * 21
        b.append(f'<line x1="890" y1="{y - 5}" x2="914" y2="{y - 5}" stroke="{COLS[out]}" stroke-width="3.5"/>')
        b.append(t(922, y, f"{names[ex]}: falls " + " then ".join(f"{v:.0f}°" for v in sl), 13, INK2))
    b.append(t(890, sb + 36 + 3 * 21 + 4, f"Where the channels cross they clear by {min(gaps):.2f} (0.5 needed): pin them with cross-battens; test-fit before the lid.", 12.5, INK))
    # ---------- notes ----------
    ny = 1000
    b.append(t(40, ny, "4. Building it", 18, INK, weight="bold"))
    notes = [
        "1. Shop: every part is a rectangle (cutting sheet). At home: the corner off 5E, trim the bevel (5C) and the bank (7C), the three mouths and the cup hole",
        "   (111 mm hole saw), and the far wall's three square openings: the shop cuts them all.",
        f"2. Decks: hollow boxes as on the other holes. Side boards stand on the floor and are the rails (10 above the grass); ribs ({dk - 1.2:g} and {gr - 1.2:g}) between them;",
        "   the top on the ribs, glued and screwed (pre-drill, 30 mm screws). The wall, kicker and bank: taped down first, screwed later (step 8).",
        f"3. Box: walls on the floor, both end walls full height between the sides; the floor between them on cleats, top {gr + H['floor_front']:.1f} at the front, {gr + H['floor_back']:.1f} at the back.",
        "   The low channel (exit 1) lies on the floor all the way; the two upper channels sit on cradles, pinned with cross-battens. Round the left channel's bend;",
        "   mitre each end to the far wall's opening. Fill the voids round the channels with foam under a hard 3.6 mm top that slopes 5° or more toward an exit.",
        f"4. Stop board: 8 inside the right mouth (foam face at 7), {H['stop_len']:g} long from the right wall, on a block; the low channel runs to the front wall, capped there.",
        f"5. Cup: 111 mm hole in 6C; 10 cm of 110 mm uPVC on the floor under it, a {H['cup_pad']:g} cm foam pad inside (6.4 deep below the grass).",
        "6. Joints: two M6 bolts through touching ribs (D1-box front, G1-G2); mending plates outside the box-G1 joint. Glue the cup sleeve into 6C.",
        "7. Build the box and the tee deck first and test the pipes, lid off: 20 balls into each mouth, firm putts off each wedge too. Every ball must come out of its exit,"
        "   none stuck, none hopping out of the right mouth's pipe where it drops (if they do: raise that pipe's sides there with offcuts of pipe). Then 4 screws hold the lid."
        f"8. Then the green, with its grass: stand the wall, kicker and bank on the grass, weighted, and see where each exit's ball stops; move them if needed. Mark them,"
        "   drill 2-3 small pilot holes down through the green on each mark, stand G1 on its edge: one holds the block, one screws up through the holes."
        f"9. The fixes (17 Dec): funnel wedges (7E, 7F, {H['wedge_h']:g} tall) screwed to 4B, {H['throat']:g} open at each mouth; the wall {seglen(R4['wall'][:2], R4['wall'][2:]):g} long, way out {way_out()[2]:g}. Fall-back: channels that don't cross."
    ]
    for i, n_ in enumerate(notes):
        b.append(t(40, ny + 30 + i * 22, n_, 13.5, INK2))
    used, nsh = areas()
    sheets = pack()
    b.append(t(40, ny + 30 + len(notes) * 22 + 24,
               f"Plywood: {len(sheets)} sheets of 12 mm (S${len(sheets) * PRICES['12']:.2f}); the parts use {nsh:.2f} sheets' worth. "
               "Cutting: for-the-carpenter/hole-06-cutting.png.", 14, INK, weight="bold"))
    b.append(t(40, Hd - 20, "Claude's build from round 4, OK'd by the team member 17 Dec, with the four play fixes. The simple picture: holes/06-pipes/final.png. "
                            "Footprint ≈ 252 × 252 outside.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 6: how it's built", b), Wd, Hd


def cutting_sheet():
    sheets = pack()
    sc = 3.0
    Wd = int(40 + 244 * sc + 60 + 760)
    Hd = int(190 + len(sheets) * (122 * sc + 52) + 60)
    n = len(sheets)
    b = [t(40, 56, "Hole 6, Pipes (round 4): cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, f"{n} sheets of 12 mm plywood, 122 × 244 (S${n * PRICES['12']:.2f} at Sing Mah Hup Kee's prices). "
                   f"Saw allowance {H['kerf']} between parts.", 16, INK2),
         t(40, 114, "Every part is a rectangle. At home: the corner off 5E, the bevel (5C) and bank (7C) trimmed to fit, "
                    "the mouths (4B), the square openings (4C) and the cup hole (6C): the shop cuts them too.", 16, INK2)]
    cols = {"1": "#e3efd9", "4": "#f3e3c9", "5": "#d9e6f2", "6": "#d9e6f2", "7": "#e7ddd0"}
    y0 = 140
    for i, items in enumerate(sheets):
        b.append(t(40, y0 + 18, f"12 mm sheet {i + 1}", 17, INK, weight="bold"))
        top = y0 + 30
        b.append(rect(40, top, 244 * sc, 122 * sc, "#fbfbfb", INK, 1.4))
        for pid, lab, x, y, w, h in items:
            b.append(rect(40 + x * sc, top + y * sc, w * sc, h * sc, cols[pid[0]], INK, 0.9))
            txt = f"{pid} {lab}" if w * sc > 100 else pid
            if h * sc > 11:
                b.append(t(40 + (x + w / 2) * sc, top + (y + h / 2) * sc + 4, txt, 12.5 if h * sc > 30 else 10, INK, "middle",
                           "bold" if w * sc > 100 else "normal"))
        y0 = top + 122 * sc + 22
    tx, ty = 40 + 244 * sc + 50, 160
    b.append(t(tx, ty, "Parts (all 12 mm)", 20, INK, weight="bold"))
    ty += 28
    for h_, dx in (("ID", 0), ("Part", 40), ("Size", 270), ("Qty", 380), ("Note", 420)):
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 6
    for pid, name, L, Wd_, q, note in parts():
        ty += 20
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 40, ty, name, 13, INK))
        b.append(t(tx + 270, ty, f"{L:g} × {Wd_:g}", 13, INK2))
        b.append(t(tx + 380, ty, f"{q}", 13, INK2))
        b.append(t(tx + 420, ty, note, 12, INK3))
    ty += 40
    b.append(t(tx, ty, "Also needed (not plywood)", 15, INK, weight="bold"))
    hw = ["110 mm uPVC drainage pipe, about 1.8 m: pieces of about 81 and 74 cut lengthways give the three",
          "  channels (80.6, 73.4, 72.8), plus a 10 cm cup sleeve and spare for the mitres",
          "Nothing to cut at home: the shop cuts the holes and openings",
          "≈ 2.3 m² of 8 mm grass, carpet tape; foam to fill round the channels (with a 3.6 mm offcut top) and face the stop board",
          "a 4.4 cm foam pad (cup); 30 mm screws, PVA glue; 4 M6 × 50 bolts; 2 mending plates",
          "weights to hold the wall, kicker and bank for the test; spare pipe offcuts (to raise the drop's sides if balls hop out)",
          "Paint for the box and its lid (the names come later); non-slip underlay under the modules"]
    for i, h_ in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, h_, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 6 cutting", b), Wd, Hd


def final_sheet():
    """One simple picture of the settled hole for the team: what it is, how it plays, the four fixes (17 Dec)."""
    Wd, Hd = 1800, 1180
    S, ox, oy = 3.3, 150, 200
    X = lambda v: ox + v * S
    Y = lambda v: oy + v * S
    pts = lambda ps: " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)
    c, yd = R4["chamfer"], R4["box_y0"] + R4["box_len"]
    NAVY, BOXC, DECK, PURPLE, BROWN = "#1f3a93", "#efe3cd", "#9fd08a", "#7b3fa0", "#6b4b2a"
    b = [t(40, 52, "Hole 6, Pipes: the final plan", 30, INK, weight="bold"),
         t(40, 86, "Putt from the tee into one of three mouths. Inside the box the pipes cross, so each mouth drops the ball out "
                   "somewhere else round the corner. Sizes in cm.", 17, INK2),
         t(40, 110, "Settled 17 Dec: round 4, its build and the four fixes. How to build it: build.png and the cutting diagram.", 15, INK3),
         "<defs>" + "".join(
             f'<marker id="ah-{k}" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" refX="11" refY="6.5" orient="auto">'
             f'<path d="M0,0 L13,6.5 L0,13 z" fill="{col}"/></marker>' for k, col in COLS.items()) + "</defs>"]
    # ---- the hole from above ----
    b.append(f'<rect x="{X(0)}" y="{Y(yd)}" width="{60 * S}" height="{120 * S}" fill="{DECK}"/>')
    b.append(f'<polygon points="{pts([(0, c), (c, 0), (250, 0), (250, 60), (0, 60)])}" fill="{GRASS}"/>')
    b.append(f'<rect x="{X(0)}" y="{Y(60)}" width="{60 * S}" height="{70 * S}" fill="{BOXC}"/>')
    P = lambda s_, u: (u, yd - s_)
    for (ex, out, kind, mu, (se, ue), prof) in sorted(R4["routes"], key=lambda r: r[0] != "1"):
        (x1, y1), (x2, y2) = P(0, mu), P(se, ue)
        b.append(f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{COLS[out]}" '
                 f'stroke-width="{10.4 * S:.1f}" stroke-opacity="0.55"/>')
    b.append(f'<rect x="{X(0)}" y="{Y(60)}" width="{60 * S}" height="{70 * S}" fill="none" stroke="{RAIL}" stroke-width="3" stroke-dasharray="9 6"/>')
    b.append(f'<polygon points="{pts([(0, 250), (0, c), (c, 0), (250, 0), (250, 60), (60, 60), (60, 250)])}" fill="none" '
             f'stroke="{RAIL}" stroke-width="7" stroke-linejoin="round"/>')
    for x_ in (125,):
        b.append(f'<line x1="{X(x_)}" y1="{Y(0)}" x2="{X(x_)}" y2="{Y(60)}" stroke="{RAIL}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    # the drop in the right mouth, the wedges, the wall, kicker and bank
    r1 = next(r for r in R4["routes"] if r[0] == "1")
    fp = P(3, r1[3] + (r1[4][1] - r1[3]) * 3 / r1[4][0])      # where the right mouth's ball lands, just inside
    b.append(f'<circle cx="{X(fp[0]):.1f}" cy="{Y(fp[1]):.1f}" r="{3.2 * S:.1f}" fill="none" stroke="{NAVY}" stroke-width="2.5"/>')
    for tri in wedges():
        b.append(f'<polygon points="{pts(tri)}" fill="{BROWN}"/>')
    wx0, wy0, wx1, wy1 = R4["wall"]
    kx0, ky0, kx1, ky1 = R4["kicker"]
    b.append(f'<line x1="{X(wx0)}" y1="{Y(wy0)}" x2="{X(wx1)}" y2="{Y(wy1)}" stroke="#2b2b2b" stroke-width="{1.2 * S + 3:.1f}"/>')
    b.append(f'<line x1="{X(kx0)}" y1="{Y(ky0)}" x2="{X(kx1)}" y2="{Y(ky1)}" stroke="{BROWN}" stroke-width="{1.2 * S + 3:.1f}"/>')
    b.append(f'<polygon points="{pts(R4["bank"])}" fill="{BROWN}"/>')
    (ex_, ey_), (fx_, fy_), gap = way_out()
    b.append(f'<line x1="{X(ex_):.1f}" y1="{Y(ey_):.1f}" x2="{X(fx_):.1f}" y2="{Y(fy_):.1f}" stroke="{NAVY}" stroke-width="2.5"/>')
    # where each ball goes after its exit (expected, from the round 4 review; the 20-ball test confirms it)
    paths = {"lucky": [(52, 60), (65.7, 14.3), (107, 2.4), (150, 15)],
             "middle": [(32, 60), (37.8, 39.8), (22.9, 44.1), (29, 48)],
             "unlucky": [(8, 60), (2.4, 49.7), (7, 41)]}
    zones = {"lucky": (90, 6, 244, 54), "middle": (22, 39, 41, 57), "unlucky": (2, 29, 18.5, 53)}   # where each exit's ball should stop (review)
    for out, (x0, y0, x1, y1) in zones.items():
        b.append(f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(x1 - x0) * S:.1f}" height="{(y1 - y0) * S:.1f}" rx="10" '
                 f'fill="{COLS[out]}" fill-opacity="0.22" stroke="{COLS[out]}" stroke-width="2" stroke-dasharray="3 3"/>')
    def short(ps, by=3.4):   # stop the line short of the ball at its end, so the arrowhead shows
        (xa, ya), (xb, yb) = ps[-2], ps[-1]
        k = by / math.hypot(xb - xa, yb - ya)
        return ps[:-1] + [(xb - (xb - xa) * k, yb - (yb - ya) * k)]
    for out, ps in paths.items():
        b.append(f'<polyline points="{pts(short(ps))}" fill="none" stroke="{COLS[out]}" stroke-width="3.2" stroke-dasharray="8 5" '
                 f'marker-end="url(#ah-{out})"/>')
    b.append(f'<polyline points="{pts([(13, 40), (13, 20.8), (44, 20.8)])}" fill="none" stroke="{COLS["unlucky"]}" stroke-width="2" '
             f'stroke-dasharray="2 4" marker-end="url(#ah-unlucky)"/>')
    cx, cy = R4["cup"]
    b.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{5.4 * S:.1f}" fill="#111"/>')
    b.append(t(X(cx), Y(cy) + 34, "cup", 15, INK, "middle", "bold"))
    tx0, ty0 = R4["tee"]
    b.append(f'<circle cx="{X(tx0):.1f}" cy="{Y(ty0):.1f}" r="{4 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(tx0), Y(ty0) + 36, "tee", 15, INK, "middle", "bold"))
    for mu, name in zip((12, 30, 48), ("left", "middle", "right")):
        b.append(t(X(mu), Y(yd + 19), name, 12.5, INK, "middle", "bold"))
    b.append(t(X(30), Y(yd + 25) + 4, "mouths", 12, INK2, "middle"))
    # labels outside the lane
    lx = X(64)
    b.append(t(lx, Y(190), "tee deck", 15, INK, weight="bold"))
    b.append(t(lx, Y(190) + 18, f"{H['deck']} off the floor", 13, INK2))
    b.append(t(lx, Y(90), "pipe box (lid off here)", 15, INK, weight="bold"))
    b.append(t(lx, Y(90) + 18, f"{H['box_top']} tall; the right mouth's pipe", 13, INK2))
    b.append(t(lx, Y(90) + 34, "runs under the other two", 13, INK2))
    b.append(t(X(190), Y(60) + 26, f"green, {H['green']} off the floor", 14, INK2, "middle"))
    for name, (lx_, (px_, py_)) in {"wall": (20, (20, 23.5)), "kicker": (47, (41, 41.5)), "bank": (69, (65, 8))}.items():
        b.append(f'<line x1="{X(lx_)}" y1="{Y(-3.5)}" x2="{X(px_)}" y2="{Y(py_)}" stroke="{INK3}" stroke-width="1.2"/>')
        b.append(t(X(lx_), Y(-5), name, 14, INK if name == "wall" else BROWN, "middle", "bold"))
    b.append(dim(X(0), Y(-16), X(250), Y(-16), "250 along the outside", -12, INK2, size=12))
    b.append(dim(X(-18), Y(0), X(-18), Y(250), "250 along the outside", 14, INK2, size=12, side=-1))
    b.append(dim(X(0), Y(258), X(60), Y(258), "60 wide", 12, INK2, size=12))
    # numbered fixes
    def badge(n_, x, y, tox=None, toy=None):
        if tox is not None:
            b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tox:.1f}" y2="{toy:.1f}" stroke="{NAVY}" stroke-width="1.8"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{NAVY}"/>')
        b.append(t(x, y + 5.5, str(n_), 16, "#fff", "middle", "bold"))
    badge(1, X(76), Y(140), X(57), Y(133))
    badge(2, X(3), Y(4), X((ex_ + fx_) / 2) - 2, Y((ey_ + fy_) / 2) - 2)
    badge(3, X(86), Y(-8.6))
    badge(4, X(76), Y(116), X(fp[0]) + 3.2 * S, Y(fp[1]))
    # ---- right column: how it plays, the fixes, sizes, heights ----
    rx = 1050
    y = 175
    b.append(t(rx, y, "How it plays", 21, INK, weight="bold"))
    rows = [("lucky", "Middle mouth → exit 3: the best", ["The bank turns it down leg 2 toward the cup."]),
            ("middle", "Left mouth → exit 2: in between", ["The kicker turns it back against the wall, and often", "blocks the cup: about one extra stroke."]),
            ("unlucky", "Right mouth → exit 1: the worst", ["It drops into the corner behind the wall, with no line to", "the cup. Putt straight up off the angled rail to get out,", "then round the bank: about two extra strokes."]),
            (None, "Miss all three", ["The ball bounces back to you: play it from there."])]
    y += 34
    for out, head, lines in rows:
        col = COLS[out] if out else INK3
        b.append(f'<rect x="{rx}" y="{y - 14}" width="22" height="16" rx="3" fill="{col}"/>')
        b.append(t(rx + 34, y, head, 16, col if out else INK, weight="bold"))
        for i, ln in enumerate(lines):
            b.append(t(rx + 34, y + 21 + i * 19, ln, 14.5, INK2))
        y += 21 + len(lines) * 19 + 16
    b.append(t(rx, y, "Shaded areas: where each exit's ball should stop. Worked out", 13.5, INK3))
    b.append(t(rx, y + 18, "on paper (exit 3 depends on how hard you putt); the test confirms it.", 13.5, INK3))
    y += 60
    b.append(t(rx, y, "The four fixes (agreed 17 Dec)", 21, INK, weight="bold"))
    fixes = [("Wedges in front of the mouths", ["A funnel: a putt a little off line still goes in. Hit", "a wedge's point and it bounces back: putt again."]),
             (f"A shorter wall: {seglen(R4['wall'][:2], R4['wall'][2:]):g}, not 40", [f"The way out of the corner is {gap:g} wide, more than", "twice the ball (4.3)."]),
             ("Wall, kicker and bank fixed after the test", ["Stand them on the grass, weighted; putt balls from each", "exit; move them if needed; then screw them from underneath."]),
             ("Check the drop in the right mouth", ["The ball drops about 7 cm onto the pipe. If balls hop out", "in the pipe test, raise the pipe's sides there with offcuts."])]
    y += 34
    for i, (head, lines) in enumerate(fixes):
        b.append(f'<circle cx="{rx + 11}" cy="{y - 6}" r="13" fill="{NAVY}"/>')
        b.append(t(rx + 11, y - 0.5, str(i + 1), 14, "#fff", "middle", "bold"))
        b.append(t(rx + 34, y, head, 16, INK, weight="bold"))
        for j, ln in enumerate(lines):
            b.append(t(rx + 34, y + 21 + j * 19, ln, 14.5, INK2))
        y += 21 + len(lines) * 19 + 14
    y += 22
    b.append(t(rx, y, "Sizes and parts", 21, INK, weight="bold"))
    sizes = ["An L, 60 wide, 250 × 250 along the outside, in four pieces that fit a car:",
             "the tee deck, the pipe box and the green in two (measure the boot: 126 long).",
             f"Off the floor: tee deck {H['deck']}, box {H['box_top']}, green {H['green']}; rails 10 above the grass.",
             f"3 sheets of 12 mm plywood (S${len(pack()) * PRICES['12']:.2f}), about 1.8 m of 110 mm uPVC pipe,",
             "about 2.3 m² of grass."]
    for i, ln in enumerate(sizes):
        b.append(t(rx, y + 28 + i * 20, ln, 14.5, INK2))
    # build order, under the plan
    by = Y(258) + 62
    b.append(t(40, by, "Build order: the pipe box and the tee deck first, then test the pipes; then the green with its grass, and test where balls stop.", 15.5, INK, weight="bold"))
    b.append(t(40, by + 22, "If the crossing pipes won't behave, the fall-back is three pipes that don't cross: still a choice of mouths, without the surprise.", 14.5, INK2))
    b.append(t(40, Hd - 18, "Drawn by Claude from round 4 and its build, OK'd by the team member 17 Dec, with the four fixes. "
                            "Numbers from tools/make_hole06_build.py.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 6: the final plan", b), Wd, Hd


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
    svg, w, h = final_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "06-pipes", "final"))
    print(f"wall {seglen(R4['wall'][:2], R4['wall'][2:]):g} long; way out {way_out()[2]:g}; wedges: "
          + "; ".join(", ".join(f"({x:g}, {y:g})" for x, y in w_) for w_ in wedges()))
