#!/usr/bin/env python3
"""Cutter pages: every hole and every shape, straight lines only (18 Dec), so the cutter makes them all.

The team (18 Dec): the cutter is manual (panel saw, 3 mm cut, a hole saw for the cups) and curves are hard for him, so
the design has no curves: hole 1's island is an octagon, hole 5's formers are straight, its sign is a gable, hole 3's
taxis are straight-line shapes, hole 6's arches are rectangles. Circles are only cups and mouths (111 mm hole saw),
squares and slots are drill-and-jigsaw straight cuts. Positions come from each hole's tool, so they can't drift.
22 Dec: added what the pages missed (hole 5's side boards 2A and base 1A, hole 1's diagonals, hole 3's funnel walls, hole 7's D2 and D3)
and each hole's cut-now / wait tag (RELEASE in make_combined_cut_list.py).

Usage:  python3 tools/make_cutter_shapes.py
Writes: for-the-carpenter/cutter-sheets/shapes-and-holes.pdf  (A4 pages, sizes in mm, one block per piece)
Needs node and Playwright.
"""
import json, math, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT  # noqa: E402
import make_hole02_sheets as H2M   # noqa: E402
import make_hole03_sheet as H3M    # noqa: E402
import make_hole04_build as H4M    # noqa: E402
import make_hole05_build as H5M    # noqa: E402
import make_hole07_build as H7M    # noqa: E402
import make_combined_cut_list as C  # noqa: E402  (RELEASE: what may be cut now)

OUT = os.path.join(ROOT, "for-the-carpenter", "cutter-sheets", "shapes-and-holes.pdf")
mm = lambda cm: round(cm * 10)
mf = lambda cm: f"{round(cm * 10, 1):g}"      # keeps a half millimetre, as the cut list does
ISSUED = "22 Dec, issue 2"
CUP = 111                                   # hole saw for every cup and mouth (110 mm uPVC sleeve)
POLE = 21                                   # hole for hole 4's 20 mm aluminium tube (test-fit on an offcut)


def svg_piece(w, h, outline=None, circles=(), rects=(), cuts=(), texts=(), edges=("", "", "", ""), scale=None):
    """A piece drawn to scale, w x h in mm, origin top-left. cuts = red cut lines (x0, y0, x1, y1), texts = (x, y, label),
    edges = labels (top, right, bottom, left)."""
    S = scale or min(560 / w, 300 / h)
    W, H = w * S + 150, h * S + 70
    ox, oy = 75, 30
    P = lambda x, y: f"{ox + x * S:.1f},{oy + y * S:.1f}"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" font-family="Arial" font-size="12">']
    pts = outline or [(0, 0), (w, 0), (w, h), (0, h)]
    if outline:
        o.append(f'<rect x="{ox}" y="{oy}" width="{w*S:.1f}" height="{h*S:.1f}" fill="none" stroke="#bbb" stroke-dasharray="4 3"/>')
    o.append(f'<polygon points="{" ".join(P(*p) for p in pts)}" fill="#f3e3c6" stroke="#5a4326" stroke-width="1.6"/>')
    for (x, y, d) in circles:
        o.append(f'<circle cx="{ox + x*S:.1f}" cy="{oy + y*S:.1f}" r="{max(d/2*S, 2.5):.1f}" fill="#fff" stroke="#b42318" stroke-width="1.5"/>')
    for (x, y, rw, rh) in rects:
        o.append(f'<rect x="{ox + x*S:.1f}" y="{oy + y*S:.1f}" width="{max(rw*S,2):.1f}" height="{max(rh*S,2):.1f}" fill="#fff" stroke="#b42318" stroke-width="1.5"/>')
    for (x0, y0, x1, y1) in cuts:
        o.append(f'<line x1="{ox + x0*S:.1f}" y1="{oy + y0*S:.1f}" x2="{ox + x1*S:.1f}" y2="{oy + y1*S:.1f}" stroke="#b42318" stroke-width="2"/>')
    for (x, y, lab) in texts:
        o.append(f'<text x="{ox + x*S:.1f}" y="{oy + y*S + 4:.1f}" text-anchor="middle" font-weight="bold">{lab}</text>')
    top, right, bottom, left = edges
    o.append(f'<text x="{ox + w*S/2:.1f}" y="{oy - 9}" text-anchor="middle" fill="#555">{top} {w:g}</text>')
    o.append(f'<text x="{ox + w*S/2:.1f}" y="{oy + h*S + 20:.1f}" text-anchor="middle" fill="#555">{bottom}</text>')
    o.append(f'<text x="{ox - 8}" y="{oy + h*S/2:.1f}" text-anchor="end" fill="#555">{left}</text>')
    o.append(f'<text x="{ox - 8}" y="{oy + h*S/2 + 15:.1f}" text-anchor="end" fill="#555">{h:g}</text>')
    o.append(f'<text x="{ox + w*S + 8:.1f}" y="{oy + h*S/2:.1f}" fill="#555">{right}</text>')
    o.append("</svg>")
    return "".join(o)


def block(title, svg, lines):
    li = "".join(f"<li>{s}</li>" for s in lines)
    return f'<div class="pc"><h3>{title}</h3>{svg}<ul>{li}</ul></div>'


# ------------------------------------------------------------------ the pieces, hole by hole -----------------
def hole1():
    s = 1200
    c = 300                                                   # corner leg: sides 600, diagonals 424
    octa = [(c, 0), (s - c, 0), (s, c), (s, s - c), (s - c, s), (c, s), (0, s - c), (0, c)]
    diag = round(c * math.sqrt(2))
    out = [block("1·A1 island top (12 mm): an OCTAGON, not a circle",
                 svg_piece(s, s, octa, circles=[(s / 2, s / 2 + 350, CUP)], edges=("ramp edge", "", "far edge", ""), scale=0.25),
                 ["Trim the 1220 × 1220 square to <b>1200 × 1200</b>. Cut each corner off at 45°: <b>300 along each edge</b>. "
                  f"Sides: four of 600, four of {diag}.",
                  "One 600 side is the <b>ramp edge</b> (the ramp is 600 wide inside).",
                  f"Cup: ⌀{CUP}, centre <b>950 from the ramp edge</b> (350 past the middle), 600 from each side. The statue stands in the middle.",
                  "The island's ribs stay plain rectangles, as listed."]),
           block("Island skirt (3.6 mm, from the SPARE 3.6 sheet): 7 flat faces instead of the bent band",
                 svg_piece(2440, 220, outline=None, rects=[(0, 0, 600, 100), (603, 0, 600, 100), (1206, 0, 600, 100), (1809, 0, diag, 100),
                                                           (0, 120, diag, 100), (diag + 3, 120, diag, 100), (2 * diag + 6, 120, diag, 100)],
                           edges=("spare 3.6 mm sheet, first 220 of its width:", "", "", ""), scale=0.23),
                 ["Rip two strips <b>100 wide</b> along the 2440 length of the spare 3.6 mm sheet.",
                  f"Strip 1: <b>3 × 600</b> and <b>1 × {diag}</b>. Strip 2: <b>3 × {diag}</b>. All 100 tall.",
                  "They cover the seven sides that aren't the ramp edge. The rest of the spare sheet (≈ 1000 × 2440) stays whole: it still covers a "
                  "replacement for hole 5's ramp skin.",
                  "The strips marked C1–C4 on sheet A10 are no longer needed: leave them as spares."]),
           block("1·Bd bumper discs (12 mm, 2 pieces): OCTAGONS",
                 svg_piece(155, 155, [(41, 7), (114, 7), (148, 41), (148, 114), (114, 148), (41, 148), (7, 114), (7, 41)], scale=1.0),
                 ["From a 155 × 155 square: trim to <b>141 × 141</b>, then cut each corner off at 45°, <b>41 along each edge</b>. "
                  "It fits inside the 160 mm PVC bumper pipe."]),
           block("1·A8 the two ramp walls (12 mm, from one 750 × 312 blank)",
                 svg_piece(750, 312, cuts=[(0, 200, 750, 112)], texts=[(560, 60, "wall 1"), (190, 255, "wall 2"), (35, 100, "200"), (35, 256, "112"), (715, 56, "112"), (715, 212, "200")],
                           scale=0.5),
                 ["One straight cut: from <b>200 down the left end</b> to <b>112 down the right end</b>. Two equal walls, 200 tall at one end and 112 at the other.",
                  "Run the saw down the middle of the line, so both lose the same 1–2 mm."]),
           block("1·A9 and 1·A10 ramp ribs (12 mm, each 750 × 88)",
                 svg_piece(750, 88, cuts=[(0, 88, 750, 0)], scale=0.6),
                 ["One cut from corner to corner in each: four right triangles, 750 × 88. We use three, one is spare.",
                  "Saw down the middle of the line here too. All four must come out the same."])]
    return "Hole 1 · Statue of Liberty", out


def hole2():
    h = H2M.H2
    ML, rt = H2M.MOD_L, h["rail_t"]
    names = {0: "2·A1 module 1 top", 1: "2·A2 module 2 top", 2: "2·B1 module 3 top", 3: "2·B2 module 4 top (cup end)"}
    out = []
    for m in range(4):
        rects, lines = [], []
        for (nm, wa, pos) in h["wheels"]:
            la = wa + rt - m * ML
            if 0 < la < ML:
                c0, c1 = H2M.wheel_span(pos, h["slot_l"])
                x0, y0 = mm(la - h["slot_w"] / 2), mm(c0 + rt)
                rects.append((x0, y0, mm(h["slot_w"]), mm(h["slot_l"])))
                lines.append(f"{nm} wheel slot <b>{mm(h['slot_w'])} × {mm(h['slot_l'])}</b>: from <b>{x0}</b> to <b>{x0 + mm(h['slot_w'])}</b> "
                             f"from the tee-side edge, and <b>{y0}</b> to <b>{y0 + mm(h['slot_l'])}</b> from the left edge (looking from the tee). "
                             "Drill the corners, cut the straight sides.")
        circ = []
        if m == 3:
            circ = [(mm(ML) - 462, 610, CUP)]
            lines.append(f"Cup ⌀{CUP}: centre <b>462 from the far end</b>, <b>610 from each long edge</b>.")
        if any("wheel slot" in ln for ln in lines):
            lines.append("<b>Wait with the slots:</b> we measure the real wheels first. 60 wide suits a 54 mm tyre; the plain rectangle can be cut now.")
        if not lines:
            continue
        out.append(block(names[m] + f" (12 mm, 1220 × {mf(ML)})",
                         svg_piece(ML * 10, 1220, circles=circ, rects=rects, edges=("", "far end →", "", "← tee side"), scale=0.24),
                         lines))
    return "Hole 2 · Bike wheels", out


def hole3():
    h = H3M.H3
    nd, nw = h["joint_a"] - (h["loop_a"] - 1), 27
    w = h["base_w"]
    out = []
    for pid, L, name in (("3·A1", H3M.M1, "module 1 top (tee end)"), ("3·A2", H3M.M2, "module 2 top (cup end)")):
        y0 = (w - nw) / 2
        if pid == "3·A1":
            r = [(mm(L - nd), mm(y0), mm(nd), mm(nw))]
            lines = [f"Notch <b>{mm(nd)} × {mm(nw)}</b> at the joint end (the far end), centred across: {mm(y0)} from each long edge."]
            circ = []
        else:
            r = [(0, mm(y0), mm(nd), mm(nw))]
            ca, cc = h["cup_a"] - h["joint_a"], w / 2 + h["cup_c"]
            circ = [(mm(ca), mm(cc), CUP)]
            lines = [f"Notch <b>{mm(nd)} × {mm(nw)}</b> at the joint end (the tee-side end), centred across: {mm(y0)} from each long edge.",
                     f"Cup ⌀{CUP}: centre <b>{mm(ca)} from the joint end</b>, <b>{mm(w - cc)} from the right-hand long edge</b> (looking from the tee)."]
        lines.append("<b>LATER: the notch.</b> The loop is printed and tested first, because its base has to fit here. Cut the rectangle"
                     + (" and the cup hole" if circ else "") + " now; we tell you when to cut the notch.")
        out.append(block(f"{pid} {name} (12 mm, {mf(L)} × {mf(w)})",
                         svg_piece(mm(L), w * 10, circles=circ, rects=r, edges=("", "→ cup end", "", "tee end"), scale=0.22), lines))
    taxi = [(0, 100), (0, 50), (60, 50), (90, 0), (210, 0), (240, 50), (300, 50), (300, 100)]
    out.append(block("3·TX1–TX4 taxi blanks (12 mm, 300 × 100): straight-line taxis",
                     svg_piece(300, 100, taxi, edges=("", "", "road", ""), scale=0.55),
                     ["Body: the full 300 × 50 at the bottom (solid down to the road, no gap). Cabin: 120 long on top at 90–210, "
                      "with straight 30 × 50 slopes front and back (from 60 to 90, and 210 to 240).",
                      "Cut all four the same. We glue them in pairs (24 thick)."]))
    out.append(block("3·FW1 and 3·FW2 funnel walls (12 mm, 600 × 100 each): leave the ends square",
                     svg_piece(600, 100, scale=0.3),
                     ["Cut them <b>right across their strip (about 600)</b>, not to 480 and 540 as on earlier lists. "
                      "We mark the angled ends against the real loop and trim them at the build."]))
    return "Hole 3 · Loop", out


def hole4():
    b = H4M.B
    out = []
    for k in range(3):
        x0 = 120 * k
        poles = [(x - x0, y) for (x, y) in b["poles"] if x0 <= x < x0 + 120]
        circ = [(mm(px), mm(b["W"] / 2 - py), POLE) for px, py in poles]
        lines = [f"Pole hole ⌀{POLE}: <b>{mm(px)} from the tee-side end</b>, <b>{mm(b['W']/2 - py)} from the left edge</b> (looking toward the cab)"
                 for px, py in poles]
        if x0 <= b["cup_x"] < x0 + 120:
            circ.append((mm(b["cup_x"] - x0), mm(b["W"] / 2), CUP))
            lines.append(f"Cup ⌀{CUP}: centre <b>{mm(b['cup_x'] - x0)} from the tee-side end</b>, centred across (300 from each edge).")
        out.append(block(f"4·F floor deck, module {k + 1} (12 mm, 1200 × 600)",
                         svg_piece(1200, 600, circles=circ, edges=("", "→ cab", "", "tee side"), scale=0.4), lines))
    out.append(block("4·P pole feet (12 mm, 80 × 80, 30 pieces)", svg_piece(80, 80, circles=[(40, 40, POLE)], scale=1.5),
                     [f"A ⌀{POLE} hole through the centre of every one (5 per pole, glued in a stack under the deck).",
                      f"Test-fit {POLE} mm on an offcut with the real 20 mm tube first: snug, not loose."]))
    out.append(block("4·CD cup bottom (12 mm, 105 × 105)", svg_piece(105, 105, scale=1.2),
                     ["A plain square: we glue it across the bottom end of the cup sleeve. No disc to cut."]))
    return "Hole 4 · Subway Car", out


def hole5():
    g, h5 = H5M.G5, H5M.H5
    fl = g["former_len"]
    offs = H5M.former_offsets()
    lo, hi = offs[0][1], offs[-1][1]
    kink = round(math.degrees(math.atan2(hi - lo, fl)))
    # 1A: the base's last 40 is a tongue, narrower than the base by the two side boards
    bl, bw, tg = mm(g["xc0"] + h5["tongue"]), mm(g["outer_w"]), mm(h5["tongue"])
    nt = round((bw - mm(g["w"])) / 2)
    out = [block(f"5·1A run-up base (12 mm, {bl} × {bw}): two corner notches",
                 svg_piece(bl, bw, rects=[(bl - tg, 0, tg, nt), (bl - tg, bw - nt, tg, nt)], edges=("", "ramp end", "", "tee end"), scale=0.3)
                 + svg_piece(200, 100, rects=[(200 - tg, 0, tg, nt)], texts=[(200 - tg - 34, 8, f"{tg} × {nt}")],
                             edges=("one corner, enlarged:", "", "", ""), scale=1.1).replace("enlarged: 200<", "enlarged<").replace(">100<", "><"),
                 [f"At the ramp end only, notch <b>both corners: {tg} along × {nt} in</b>. That leaves a tongue {bw - 2 * nt} wide and {tg} long."])]
    # 2A: two side boards nested in one blank
    pr = [(mm(x - g["xc0"]), mm(z)) for x, z in H5M.side_profile()]
    L, h1, xf, h0 = pr[1][0], pr[2][1], pr[3][0], pr[4][1]
    Hp = mm(H5M.layout_sheets()[1])
    up = round(h0 + (h1 - h0) * L / xf)                               # where the slope's line meets the far end
    assert Hp - h0 - up >= 3, "5·2A: no room for the saw between the two boards"
    out.append(block(f"5·2A the two ramp side boards (12 mm, from one {L} × {Hp} blank)",
                     svg_piece(L, Hp, cuts=[(0, Hp - h0, L, Hp - up), (xf, Hp - h1, L, Hp - h1), (0, h1, L - xf, h1)],
                               texts=[(L * 0.72, Hp * 0.72, "board 1"), (L * 0.28, Hp * 0.28, "board 2")],
                               edges=("", f"{up} up", "", f"{h0} up"), scale=0.36),
                     [f"Cut 1, end to end: from <b>{h0} up the left end</b> to <b>{up} up the right end</b>. It gives two equal boards, one upside down. "
                      "The blank has 4 spare for the saw: keep it above the line.",
                      f"Cut 2, on each board: trim the tall end level at <b>{h1}</b>, for the last <b>{L - xf}</b>.",
                      f"Each finished board: {L} long, <b>{h0}</b> tall at the low end, rising straight to <b>{h1}</b> at <b>{xf}</b> along, then level to the end.",
                      f"<b>Not</b> one straight slope from {h0} to {h1} over the whole {L}, as the 18 Dec list read: that is "
                      f"{round(h1 - (h0 + (h1 - h0) * xf / L))} too low at the {xf} mark."]))
    out += [block(f"5·2D formers (12 mm, 6 pieces): STRAIGHT top, not curved",
                 svg_piece(mm(fl), mm(g["former_h"]), [(0, mm(g["former_h"] - lo)), (mm(fl), 0), (mm(fl), mm(g["former_h"])), (0, mm(g["former_h"]))],
                           edges=("", "high end", "floor", "low end"), scale=1.5),
                 [f"Each {mm(fl)} long: <b>{mm(lo)} tall at the low end</b>, <b>{mm(hi)} at the high end</b>, one straight cut between.",
                  f"All six the same. The skin bends over them by itself: flat, then about {kink}°, then the ramp's 12°."])]
    sw, sh, arch = h5["w"], h5["sign_h"], h5["sign_arch"]
    out.append(block(f"5·2H sign (12 mm, {mm(sw)} × {mm(sh)}): a GABLE top, not an arch",
                     svg_piece(mm(sw), mm(sh), [(0, mm(arch)), (mm(sw) / 2, 0), (mm(sw), mm(arch)), (mm(sw), mm(sh)), (0, mm(sh))], scale=0.3),
                     [f"Sides <b>{mm(sh - arch)}</b> tall, the peak <b>{mm(sh)}</b> in the middle: two straight cuts from the top corners' "
                      f"{mm(arch)} marks to the centre of the top edge."]))
    deck_rects, skin_circ, lines_d, lines_s = [], [], [], []
    sq = mm(11.1 + 2 * h5["box_gap"])                                  # 121: the cup box's inside
    for s, y, d, lab in H5M.holes():
        along_d, along_s, across = mm(s - g["s_c"]), mm(H5M.skin_pos(s)), mm(g["w"] / 2 - y)
        deck_rects.append((along_d - sq / 2, across - sq / 2, sq, sq))
        skin_circ.append((along_s, across, mm(d)))
        lines_d.append(f"Hole {lab}: square {sq} × {sq}, centre <b>{along_d}</b> up from the lower edge, <b>{across}</b> from the left edge")
        lines_s.append(f"Hole {lab}: ⌀{mm(d)}, centre <b>{along_s}</b> up from the lower edge, <b>{across}</b> from the left edge")
    dl, sl = mm(g["deck_len"]), mm(g["arc_len"] + g["deck_len"] + h5["skin_extra"])
    out.append(block(f"5·2C ramp deck (12 mm, {dl} × {mm(g['w'])}): six SQUARE holes",
                     svg_piece(dl, mm(g["w"]), rects=deck_rects, edges=("", "sign end", "", "lower edge"), scale=0.42),
                     lines_d + ["Left = on your left facing the sign. Squares, so they're straight cuts: the cup boxes are square inside."]))
    out.append(block(f"5·2J ramp skin (3.6 mm, {sl} × {mm(g['w'])}): six round holes",
                     svg_piece(sl, mm(g["w"]), circles=skin_circ, edges=("", "top", "", "lower edge"), scale=0.36),
                     lines_s + [f"All with the {CUP} mm hole saw. The lower edge is the one over the formers."]))
    return "Hole 5 · Arcade Board", out


def hole6():
    out = [block("6·4B box front wall (12 mm, 600 × 370): three mouths",
                 svg_piece(600, 370, circles=[(u, 370 - 240 - 55.5, CUP) for u in (120, 300, 480)], edges=("top", "", "bottom", ""), scale=0.6),
                 [f"Three ⌀{CUP}: centres <b>120, 300 and 480</b> along, <b>295</b> up from the bottom edge (the holes' bottoms at 240)."]),
           block("6·4C box far wall (12 mm, 600 × 370): three SQUARE openings",
                 svg_piece(600, 370, rects=[(u - 70, 370 - 208, 140, 100) for u in (80, 320, 520)], edges=("top", "end B", "bottom", "end A"), scale=0.6),
                 ["Three openings <b>140 wide × 100 tall</b>, from <b>108 to 208</b> up from the bottom edge, centred at <b>80, 320 and 520</b> from end A.",
                  "The openings are <b>not</b> symmetric. Write <b>A</b> on end A as soon as it's cut (turning the board over is fine, swapping its ends isn't)."]),
           block("6·6C green top, leg 2 (12 mm, 1250 × 600): the cup",
                 svg_piece(1250, 600, circles=[(650, 300, CUP)], edges=("", "far end", "", "corner end"), scale=0.4),
                 [f"Cup ⌀{CUP}: centre <b>650 from the corner end</b>, centred across (300 from each edge)."]),
           block("6·5E green top, corner (12 mm, 1250 × 600): corner off",
                 svg_piece(1250, 600, [(0, 0), (1250, 0), (1250, 600), (300, 600), (0, 300)], scale=0.4),
                 ["Cut a <b>300 × 300</b> triangle off <b>one</b> corner: one straight 45° cut. Any corner: we turn the board to suit.",
                  "6·5C and 6·7C stay plain rectangles: we trim their ends to fit at the build."]),
           block("6·7E and 6·7F funnel wedges (12 mm): triangles",
                 svg_piece(120, 100, [(0, 0), (120, 50), (0, 100)], edges=("", "point", "", "base"), scale=1.0)
                 + svg_piece(120, 80, [(0, 0), (120, 80), (0, 80)], edges=("", "", "straight side", "base"), scale=1.0),
                 ["<b>7E</b> (8 pieces, left): from 120 × 100, two straight cuts from the middle of one 100 end to the two far corners.",
                  "<b>7F</b> (8 pieces, right): from 120 × 80, one cut from corner to corner.",
                  "Small: cut them last. We glue them in stacks of four, so all eight of a kind must match."])]
    return "Hole 6 · Pipes", out


def hole7():
    b = H7M.B
    return "Hole 7 · Bridge", [block(f"7·G1 goal platform top (12 mm, {mm(b['goal_l'])} × {mm(b['goal_w'])})",
                                     svg_piece(mm(b["goal_l"]), mm(b["goal_w"]), circles=[(mm(b["cup_after"]), mm(b["goal_w"] / 2), CUP)],
                                               edges=("", "back", "", "bridge end"), scale=0.4),
                                     [f"Cup ⌀{CUP}: centre <b>{mm(b['cup_after'])} from the bridge end</b>, centred across "
                                      f"({mm(b['goal_w']/2)} from each side).",
                                      ]),
                               block("7·D2 (2 pieces) and 7·D3 (3 pieces): cut last, at the height we give you",
                                     svg_piece(1800, 96, edges=("", "", "", "D2"), scale=0.3) + svg_piece(176, 96, edges=("", "", "", "D3"), scale=0.3),
                                     ["Don't rip these five until we give you <b>one height</b> (about 96): we measure the real grass first.",
                                      "Rip <b>all five to that same height</b>: if D3 is taller than D2, the bridge rocks on it.",
                                      "<b>On sheet B4 they are the top two strips.</b> Rip all the other strips first, measuring from the opposite long edge, and keep "
                                      "what is left (about 210 wide, full length) in one piece. Three of hole 4's S1 come out of it too."])]


def page_html(sections):
    css = """@page{size:A4;margin:12mm} body{font-family:Arial,Helvetica,sans-serif;color:#1d2433}
    h1{font-size:20px;margin:0 0 4px} h2{font-size:17px;margin:14px 0 4px;border-bottom:2px solid #1d2433;page-break-before:always}
    h2.first{page-break-before:auto} h3{font-size:13.5px;margin:10px 0 2px} .pc{page-break-inside:avoid;margin-bottom:6px}
    li{font-size:12px;line-height:1.4} p{font-size:12.5px} .k{color:#b42318;font-weight:bold}
    h2 span{font-size:12px;padding:2px 7px;border-radius:4px;color:#fff;margin-left:8px;vertical-align:2px} .now{background:#1f7a3d} .wait{background:#b42318}"""
    body = ['<h1>MINI GOLF · SHAPES AND HOLES · ' + ISSUED + ' · all sizes in mm</h1>',
            '<p><b>Every shape and hole for you to cut is on these pages.</b> No curves anywhere: every shape is straight lines. '
            f'Round holes are only cups and mouths, all with a <b>{CUP} mm hole saw</b>, and hole 4\'s pole holes (<b>{POLE} mm</b>). '
            'Squares and slots: drill the corners, then cut the straight sides. Red = cut out. Positions are to the <b>centre</b> of a hole.</p>'
            '<p class="k">Hole 8 isn\'t here: it waits for its full-size mock-up. Lines that say LATER: wait for us, but cut the rest of the piece now.</p>']
    for i, (title, blocks) in enumerate(sections):
        st, why = C.RELEASE[int(title.split()[1])]
        tag = "CUT NOW" + (f" ({why})" if why else "") if st == "now" else f"WAIT for our go-ahead ({why})"
        body.append(f'<h2 class="{"first" if i == 0 else ""}">{title} <span class="{st}">{tag}</span></h2>' + "".join(blocks))
    return f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(body)}</body></html>'


def write_pdf(html, path):
    with tempfile.TemporaryDirectory() as td:
        hp, js = os.path.join(td, "p.html"), os.path.join(td, "p.js")
        open(hp, "w").write(html)
        open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                            f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(path)},format:'A4',printBackground:true}});await b.close();}})();")
        subprocess.run(["node", js], check=True)


if __name__ == "__main__":
    secs = [hole1(), hole2(), hole3(), hole4(), hole5(), hole6(), hole7()]
    write_pdf(page_html(secs), OUT)
    print("wrote", OUT)
