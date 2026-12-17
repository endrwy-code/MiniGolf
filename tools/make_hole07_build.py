#!/usr/bin/env python3
"""Hole 7, the Bridge (round 1 answered 17 Dec): how to build it, the parts and the cutting diagram.

Usage:  python3 tools/make_hole07_build.py
Writes: holes/07-bridge/build.svg and .png              from above and from the side, by part, with every height
        for-the-carpenter/hole-07-cutting.svg and .png  the parts packed onto 122 x 244 sheets of 12 mm plywood

Every size is in B7 below (cm). The layout (lengths, widths, cup, towers) comes from H7 in make_hole07_sheet.py
(round 1, in metres), so the two can't drift apart. x runs along the hole from the outside of the tee's back rail;
y across, 0 on the centre line; heights above the floor. PNGs need node and Playwright.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, WATER, WATER_D, PRICES, t, dim, render, wrap_svg  # noqa
from make_hole07_sheet import H7  # noqa: E402

DECK_C, STONE_C, RAIL = "#9aa3ad", "#c9bfae", "#a8743f"
cm = lambda m: round(m * 100, 1)

# ------------------------------------------------------------------ the design (cm) --------------------------
B7 = {
    "t": 1.2,                       # 12 mm plywood everywhere
    "top": cm(H7["top"]),           # 10: the platforms' plywood top above the floor (as hole 1's island)
    "grass": cm(H7["grass"]),       # 0.8: 8 mm event grass on the platforms
    "rail": 10,                     # rails 10 above the grass (design rules)
    "tee_l": cm(H7["tee_len"]), "tee_w": cm(H7["tee_w"]),       # 70 x 80 inside
    "span": cm(H7["span"]), "deck_w": cm(H7["deck_w"]),         # 180 x 25, painted plywood, no rails
    "goal_l": cm(H7["goal_len"]), "goal_w": cm(H7["goal_w"]),   # 110 x 100 inside
    "cup_after": cm(H7["cup_after"]),                           # 55 past the bridge's end
    "pier": cm(H7["pier"]),         # 8: each tower's outer pier stands beside the deck, on the platform
    "tw_d": cm(H7["tw_d"]),         # 12: tower depth along the hole
    "river_w": cm(H7["river_w"]),   # 130: blue felt on the floor
    "cup_pipe": 10, "cup_pad": 4.4,  # 10 cm of 110 mm uPVC on the floor, 4.4 foam: 10.8 - 4.4 = 6.4 deep below the grass
    "goal_ribs": (0.6, 30, 80, 109.4),   # rib centres from the goal's front edge: the cup (49.5–60.5) sits between 30 and 80
    "kerf": 0.4,
}
B = B7
B["surf"] = B["top"] + B["grass"]                 # 10.8: the playing surface; the bridge's painted top sits here
B["side_h"] = B["surf"] + B["rail"]               # 20.8: side boards stand on the floor and are the rails
B["rib_h"] = B["top"] - B["t"]                    # 8.8: platform ribs
B["deck_rib_h"] = B["surf"] - B["t"]              # 9.6: the bridge's two ribs, so its top is level with the grass top
B["front_rail_h"] = B["rail"] + B["grass"]        # 10.8: front rail pieces stand on the plywood top, beside the towers


def parts():
    """(id, part, length, width, qty, note). All 12 mm, all rectangles."""
    T, b = B["t"], B
    ft = (b["tee_w"] - b["deck_w"]) / 2 - b["pier"]       # 19.5: tee front rail, from the tower's pier to the side rail
    fg = (b["goal_w"] - b["deck_w"]) / 2 - b["pier"]      # 29.5
    return [
        ("T1", "tee platform top", b["tee_l"], b["tee_w"], 1, "8 mm grass on it"),
        ("T2", "tee side rails", b["tee_l"] + T, b["side_h"], 2, "stand on the floor; 10 above the grass"),
        ("T3", "tee back rail", b["tee_w"], b["side_h"], 1, "between the sides"),
        ("T4", "tee ribs", b["tee_w"], b["rib_h"], 3, "front edge, middle, back"),
        ("T5", "tee front rails", ft, b["front_rail_h"], 2, "on the top, from the tower to the side rail"),
        ("G1", "goal platform top", b["goal_l"], b["goal_w"], 1, "⌀11.1 cup hole at home, 55 from the front edge"),
        ("G2", "goal side rails", b["goal_l"] + T, b["side_h"], 2, "stand on the floor"),
        ("G3", "goal back rail", b["goal_w"], b["side_h"], 1, "between the sides"),
        ("G4", "goal ribs", b["goal_w"], b["rib_h"], 4, "at 0.6, 30, 80 and 109.4 from the front: clear of the cup"),
        ("G5", "goal front rails", fg, b["front_rail_h"], 2, "on the top, from the tower to the side rail"),
        ("D1", "bridge deck", b["span"], b["deck_w"], 1, "painted metallic grey; one piece, no joint"),
        ("D2", "bridge ribs", b["span"], b["deck_rib_h"], 2, "under its two edges, flush with them"),
        ("D3", "bridge spacers", b["deck_w"] - 2 * T, b["deck_rib_h"], 3, "between the ribs: keep it square"),
    ]


def pack():
    """First-fit shelves on 244 x 122 sheets, biggest parts first. Returns [[(id, label, x, y, w, h)], ...]."""
    k = B["kerf"]
    pieces = []
    for pid, name, L, Wd, q, _ in parts():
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
    b, T = B, B["t"]
    x_d0 = T + b["tee_l"]                 # where the bridge starts
    x_d1 = x_d0 + b["span"]
    x_g1 = x_d1 + b["goal_l"]
    L = x_g1 + T
    Wd, Hd = 1900, 1400
    S, ox, oy = 3.4, 110, 410
    X = lambda x: ox + x * S
    Y = lambda y: oy + y * S
    out = [t(40, 50, "Hole 7, the Bridge: how it's built (cm)", 30, INK, weight="bold"),
           t(40, 82, "As the team member chose on 17 Dec: a level Brooklyn Bridge with no walls, painted plywood, 20 wide, "
                     "printed towers, hole 1's water rule, rectangular platforms.", 16, INK2),
           t(40, 106, f"Three pieces, all 12 mm plywood: the tee platform (Brooklyn), the bridge, the goal platform (Manhattan). "
                      f"Platforms {b['top']} high with 8 mm grass ({b['surf']}); the bridge's painted top is level with the grass.", 16, INK2),
           t(40, 132, "1. From above", 18, INK, weight="bold")]
    hw, rw = b["deck_w"] / 2, b["river_w"] / 2
    # river and edging
    out.append(rect(X(x_d0), Y(-rw), b["span"] * S, b["river_w"] * S, WATER, WATER_D, 1))
    for yy in (-rw, rw):
        out.append(f'<line x1="{X(x_d0):.1f}" y1="{Y(yy):.1f}" x2="{X(x_d1):.1f}" y2="{Y(yy):.1f}" stroke="{GRASS_D}" stroke-width="4"/>')
    out.append(t(X(x_d0 + 30), Y(rw) - 10, "East River: blue felt on the floor; lawn edging 10 high along both sides", 12, WATER_D))
    # platforms
    for x0, l, w_, name in ((T, b["tee_l"], b["tee_w"], "Brooklyn: tee platform"), (x_d1, b["goal_l"], b["goal_w"], "Manhattan: goal platform")):
        out.append(rect(X(x0 - (T if x0 == T else 0)), Y(-w_ / 2 - T), (l + T) * S, (w_ + 2 * T) * S, RAIL, RAIL, 1))
        out.append(rect(X(x0), Y(-w_ / 2), l * S, w_ * S, GRASS, GRASS_D, 1))
        out.append(t(X(x0 + l / 2), Y(-w_ / 2) + 22, name, 13, INK, "middle", "bold"))
    # front rails and towers
    for xf, w_, side in ((x_d0, b["tee_w"], -1), (x_d1, b["goal_w"], 1)):
        for s_ in (-1, 1):
            y_in, y_out = s_ * (hw + b["pier"]), s_ * w_ / 2
            out.append(rect(X(xf - (T if side < 0 else 0)), Y(min(y_in, y_out)), T * S, abs(y_out - y_in) * S, RAIL, RAIL, 1))
            out.append(rect(X(xf - (b["tw_d"] if side < 0 else 0)), Y(min(s_ * hw, s_ * (hw + b["pier"]))), b["tw_d"] * S, b["pier"] * S, STONE_C, INK2, 1))
        out.append(rect(X(xf - (b["tw_d"] if side < 0 else 0)), Y(-hw - b["pier"]), b["tw_d"] * S, (b["deck_w"] + 2 * b["pier"]) * S, "none", INK2, 1, 'stroke-dasharray="4 3"'))
    out.append(t(X(x_d0 - 6), Y(-hw - b["pier"]) - 8, "tower (printed)", 12, INK2, "middle"))
    # bridge
    out.append(rect(X(x_d0), Y(-hw), b["span"] * S, b["deck_w"] * S, DECK_C, INK, 1.2))
    out.append(t(X((x_d0 + x_d1) / 2), Y(0) + 5, f"bridge: {b['span']:g} × {b['deck_w']:g}, painted plywood, no rails", 13, INK, "middle", "bold"))
    # tee, cup
    tx = T + cm(H7["tee_x"])
    out.append(f'<circle cx="{X(tx):.1f}" cy="{Y(0):.1f}" r="{2.2 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    out.append(t(X(tx), Y(0) + 26, "tee", 12, INK, "middle", "bold"))
    cx = x_d1 + b["cup_after"]
    out.append(f'<circle cx="{X(cx):.1f}" cy="{Y(0):.1f}" r="{5.55 * S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    out.append(t(X(cx), Y(0) + 40, "cup", 12, INK, "middle", "bold"))
    # dims
    out.append(dim(X(0), Y(-rw) - 42, X(L), Y(-rw) - 42, f"{L:.1f} overall", -12, INK2, size=12))
    for a_, e_, lab in ((0, x_d0, f"{x_d0:g}"), (x_d0, x_d1, f"{b['span']:g}"), (x_d1, L, f"{L - x_d1:g}")):
        out.append(dim(X(a_), Y(-rw) - 18, X(e_), Y(-rw) - 18, lab, -10, INK3, size=11))
    out.append(dim(X(L) + 26, Y(-b["goal_w"] / 2 - T), X(L) + 26, Y(b["goal_w"] / 2 + T), f"{b['goal_w'] + 2 * T:g}", 14, INK2, size=12))
    out.append(dim(X(0) - 26, Y(-b["tee_w"] / 2 - T), X(0) - 26, Y(b["tee_w"] / 2 + T), f"{b['tee_w'] + 2 * T:g}", 14, INK2, size=12, side=-1))
    out.append(t(X(cx), Y(b["goal_w"] / 2) + 26, f"cup {b['cup_after']:g} past the bridge, on the centre line", 12, INK2, "middle"))
    # ---------- side view ----------
    S2, base = 3.4, 890
    Z = lambda h: base - h * S2
    out.append(t(40, 660, "2. From the side (true scale), near rails removed", 18, INK, weight="bold"))
    out.append(f'<line x1="{X(-10):.1f}" y1="{Z(0):.1f}" x2="{X(L + 10):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    for x0, l in ((T, b["tee_l"]), (x_d1, b["goal_l"])):
        out.append(rect(X(x0), Z(b["top"]), l * S, b["top"] * S2, "#efe3cd", RAIL, 1))
        out.append(rect(X(x0), Z(b["surf"]), l * S, b["grass"] * S2, GRASS, GRASS_D, 0.6))
        out.append(f'<line x1="{X(x0):.1f}" y1="{Z(b["side_h"]):.1f}" x2="{X(x0 + l):.1f}" y2="{Z(b["side_h"]):.1f}" stroke="{RAIL}" stroke-width="3" stroke-dasharray="7 5"/>')
    out.append(rect(X(x_d0), Z(b["surf"]), b["span"] * S, b["t"] * S2, DECK_C, INK, 1))
    out.append(rect(X(x_d0), Z(b["deck_rib_h"]), b["span"] * S, b["deck_rib_h"] * S2, "#d8dde2", INK2, 1))
    out.append(t(X((x_d0 + x_d1) / 2), Z(b["deck_rib_h"]) - 30, f"bridge ribs {b['deck_rib_h']:g} high stand on the floor: no sag; paint them as the truss", 12, INK2, "middle"))
    tw_h = cm(H7["tw_h"])
    for xt in (x_d0 - b["tw_d"], x_d1):
        out.append(rect(X(xt), Z(b["surf"] + tw_h), b["tw_d"] * S, tw_h * S2, STONE_C, INK2, 1))
    out.append(t(X(x_d0 - b["tw_d"]) - 8, Z(b["surf"] + tw_h) + 14, f"towers {tw_h:g} above the deck", 12, INK2, "end"))
    for h_, lab in ((b["surf"], f"playing surface {b['surf']:g}"), (b["side_h"], f"rail tops {b['side_h']:g}")):
        out.append(t(X(L) + 14, Z(h_) + 4, lab, 12, INK2))
    # ---------- notes ----------
    ny = 960
    out.append(t(40, ny, "3. Building it", 18, INK, weight="bold"))
    used, nsh = areas()
    sheets = pack()
    notes = [
        "1. Shop: every part is a rectangle (cutting sheet). At home: the 111 mm cup hole in G1. Cut the bridge ribs last, to the measured height",
        "   of the finished grass top less the deck (12 mm ply is often 11.5).",
        f"2. Platforms: hollow boxes like hole 1's island. Side rails stand on the floor ({b['side_h']:g} high, 10 above the grass); ribs ({b['rib_h']:g}) between them.",
        "   Before the top goes on: screw the front rails (standing on the top's front edge) and the towers' bases up through the top. Then glue and screw",
        "   the top onto the ribs (pre-drill, 30 mm screws). Print threaded inserts into the towers' bases: people will lean on them.",
        f"3. Bridge: one 180 piece, no joint: two ribs ({b['deck_rib_h']:g}) under its edges and three spacers; its top level with the grass top ({b['surf']:g}).",
        "   Fix each end with two L-brackets on the ribs' outer (river) faces, screwed to the platform's front rib, painted to match. No step, no gap.",
        "4. Paint the bridge top metallic grey (two coats, sand lightly between) and the ribs' outsides as the steel truss.",
        "5. Grass: glue its edge at both bridge ends and trim it flush with the plywood, so no frayed edge lifts or turns the ball.",
        f"6. Cup: {b['cup_pipe']} cm of 110 mm uPVC on the floor under the hole, a {b['cup_pad']:g} cm foam pad inside: 6.4 deep below the grass.",
        "7. River: blue felt taped to the floor, 180 × 130; lawn edging 10 high along both sides with short returns, weighted, light tape on top.",
        "8. SET-UP: level the bridge across its width at three points with a spirit level, shim under the ribs, then roll balls down the centre line.",
        "   A 0.5° tilt drifts a ball about 10 cm over the crossing: off the edge of a 20 cm deck.",
        f"9. Transport: the bridge is {b['span']:g} × {b['deck_w']:g} × 10.8: an MPV or a car with the seats folded. Optional: the tape test at 20 (§3.2) to see it's not too hard.",
    ]
    for i, n_ in enumerate(notes):
        out.append(t(40, ny + 30 + i * 22, n_, 13.5, INK2))
    out.append(t(40, ny + 30 + len(notes) * 22 + 24,
                 f"Plywood: {len(sheets)} sheets of 12 mm (S${len(sheets) * PRICES['12']:.2f}); the parts use {nsh:.2f} sheets' worth. "
                 "Cutting: for-the-carpenter/hole-07-cutting.png.", 14, INK, weight="bold"))
    out.append(t(40, Hd - 20, "Claude's build from the round 1 answers; for the team to check. Heights above the floor.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 7: how it's built", out), Wd, Hd


def cutting_sheet():
    sheets = pack()
    sc = 3.0
    Wd = int(40 + 244 * sc + 60 + 720)
    Hd = int(190 + len(sheets) * (122 * sc + 52) + 60)
    n = len(sheets)
    b = [t(40, 56, "Hole 7, the Bridge: cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, f"{n} sheets of 12 mm plywood, 122 × 244 (S${n * PRICES['12']:.2f} at Sing Mah Hup Kee's prices). "
                   f"Saw allowance {B['kerf']} between parts.", 16, INK2),
         t(40, 114, "Every part is a rectangle: the shop can cut them all. At home: the cup hole in G1 (111 mm hole saw). "
                    "The bridge parts are 180 long: keep them whole.", 16, INK2)]
    cols = {"T": "#e3efd9", "G": "#d9e6f2", "D": "#e4e7ea"}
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
    for h_, dx in (("ID", 0), ("Part", 40), ("Size", 230), ("Qty", 340), ("Note", 380)):
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 6
    for pid, name, L, Wd_, q, note in parts():
        ty += 20
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 40, ty, name, 13, INK))
        b.append(t(tx + 230, ty, f"{L:g} × {Wd_:g}", 13, INK2))
        b.append(t(tx + 340, ty, f"{q}", 13, INK2))
        b.append(t(tx + 380, ty, note, 12, INK3))
    ty += 40
    b.append(t(tx, ty, "Also needed (not plywood)", 15, INK, weight="bold"))
    hw = ["10 cm of 110 mm uPVC (the cup sleeve) and a 4.4 cm foam pad; 111 mm hole saw (shared)",
          "One 1 × 2 m piece of 8 mm grass: goal 110 × 100 and tee 80 × 70 both come out of it",
          "Blue felt 180 × 130; about 4.4 m of 10 cm lawn edging",
          "Metallic grey paint for the bridge; stone grey for the towers",
          "4 small angle brackets, 30 mm screws, PVA glue; non-slip underlay under the platforms",
          "Two printed towers (about 16–24 h, 1.5–2 kg, estimate); cord and two battery LED strings"]
    for i, h_ in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, h_, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 7 cutting", b), Wd, Hd


cut_sheets = cutting_sheet


if __name__ == "__main__":
    used, nsh = areas()
    sheets = pack()
    print(f"parts: {used / 1e4:.2f} m² = {nsh:.2f} sheets; packed onto {len(sheets)} sheets")
    for i, s in enumerate(sheets):
        print(f"  sheet {i + 1}: " + ", ".join(p[0] for p in s))
    svg, w, h = build_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "07-bridge", "build"))
    svg, w, h = cutting_sheet()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "hole-07-cutting"))
