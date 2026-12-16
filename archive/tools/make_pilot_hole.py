#!/usr/bin/env python3
"""Build sheets for the pilot hole: hole 8, Hot Dog Cart, built to doc 22's standard (docs 23 and 24).

    python3 archive/tools/make_pilot_hole.py        # archive/pilot/hole8-build-sheets.html, -sheet-1.png, -sheet-2.png, .pdf
                                            # and archive/pilot/hole8-cutlist.csv

Sheet 1: plan (1:20), long section through the cart opening (1:20), two half cross-sections (1:5)
and the cart seen from the tee (1:10). Sheet 2: how the four 12 mm plywood sheets, the 3 mm sheet and
the two 2"x2" lengths are cut, the parts list, the shopping list and the print list.

Geometry in mm: x along the lane from the tee end (x 0 = the tee-end edge of M1's plywood top), z across
from the left rail's inside face (as you face the cup), y up from the floor. Heights are final heights,
with the module standing on its 3 mm EVA pads. archive/pilot/hole8-step-by-step.md is the build procedure and
uses the same numbers; change both together. PNG and PDF need Node with Playwright (as the other drawing
scripts); the HTML opens in any browser.
"""
import csv
import math
import os
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "pilot")

# ---------- the hole ----------
L1, L2 = 2440, 1215          # full module, half module (1215, not 1220: two come out of one strip)
LT = L1 + L2                 # 3655
W = 900                      # lane, inside the rails
RUB, RIB, PLY, CARPET = 3, 55, 12, 4
R0 = RUB                     # rib bottom = rail bottom = upright bottom: the build reference
DECK = RUB + RIB + PLY       # 70: plywood top
SURF = DECK + CARPET         # 74: carpet top
RAIL_TOP = R0 + 171          # 174 = 100 above the carpet
CAP_W, CAP_T = 60, 12
TEE = (300, 450)
JTEE = (1100, 300)
CUP = (3410, 450)
CART_X = 1600                # back of the 3 mm face; frame strips 1600-1612; uprights 1612-1657
OPEN = (190, 410, 120)       # opening z0, z1, height
KINK = 3100                  # where the bank boards turn into the channel walls
CH = (350, 550)              # channel walls (play faces)
BOARD_H = 104                # bank boards stand on the plywood, so 104 reaches 100 above the carpet
LONG_RIBS = [(0, 12), (12, 24), (294, 306), (594, 606), (876, 888), (888, 900)]
M1_CROSS = [(0, 24), (807, 819), (1621, 1633), (2416, 2440)]
M2_CROSS = [(0, 24), (600, 612), (1191, 1215)]
UPR = 45                     # planed 2"x2" uprights, ~45 x 45
UP_Z = (-69, -24)            # left upright: outside the 12 mm foot plate on the rail; the right one mirrors
UP_X = (1612, 1657)
FOOT = (1484, 1784)          # cart foot plates on the rails' outside faces, 150 high
SIGN_X = (100, 145)          # sign post on the left rail, foot plate x 0-250
CART_TOP = 900               # above the carpet
BODY_TOP = 650

INK, GREY, LIGHT = "#1d1d1d", "#8a8a8a", "#d8d8d8"
CARPET_C, RAIL_C, CAP_C, LID_C = "#7cbf72", "#3d3d3d", "#ffffff", "#e9c58f"
BOARD_C, CART_C, PRINT_C, TIMBER_C = "#c8a165", "#f4f0e6", "#4a90d9", "#d9b98a"
KERF = 4


def bank_len():
    return math.hypot(KINK - L1, CH[0])


# ---------- cut list: sheets of 12 mm plywood, ripped across the 1220 into strips ----------
# each strip: (width, [(length, part id), ...]); kerf 4 mm (a yard's panel saw)
B1L = round(bank_len())
SHEETS = [
    ("P1", "Deck sheet for module M1", [
        (900, [(2440, "D1")]),
        (55, [(2392, "R1")]), (55, [(2392, "R1")]), (55, [(2392, "R1")]), (55, [(2392, "R1")]), (55, [(2392, "R1")]),
    ]),
    ("P2", "Deck sheet for module M2, and the lid blank", [
        (900, [(1215, "D2"), (1215, "LID")]),
        (55, [(2392, "R1")]),
        (55, [(1167, "R2"), (1167, "R2")]), (55, [(1167, "R2"), (1167, "R2")]), (55, [(1167, "R2"), (1167, "R2")]),
        (55, [(900, "E"), (900, "E"), (270, "X1"), (270, "X1")]),
    ]),
    ("P3", "Rails, bank boards, cart strips", [
        (171, [(2440, "RL1")]), (171, [(2440, "RL1")]), (171, [(1215, "RL2"), (1215, "RL2")]),
        (171, [(924, "RE"), (924, "TF")]),
        (104, [(B1L, "B1"), (B1L, "B1"), (B1L, "B1")]),
        (104, [(B1L, "B1"), (LT - KINK, "B2"), (LT - KINK, "B2"), (LT - KINK, "B2")]),
        (104, [(LT - KINK, "B2"), (326, "LS"), (326, "LS"), (210, "LS"), (210, "LS"), (300, "SP"), (300, "SP")]),
        (45, [(900, "T"), (900, "T"), (120, "FO"), (120, "FO")]),
        (45, [(1038, "FC"), (1038, "FC")]),
        (45, [(1038, "FC"), (1038, "FC")]),
    ]),
    ("P4", "Caps, ribs, ledgers, plates, jig J1", [
        (60, [(2290, "C1")]), (60, [(2290, "C1")]), (60, [(1065, "C2"), (1065, "C2")]),
        (60, [(1020, "CE"), (300, "CB"), (300, "CB")]),
        (55, [(900, "E"), (900, "E"), (270, "X1"), (270, "X1")]),
        (55, [(900, "E"), (900, "E"), (270, "X1"), (270, "X1")]),
        (55, [(900, "E"), (900, "E"), (288, "X2"), (288, "X2")]),
        (55, [(288, "X2")]),
        (55, [(2440, "J1")]),
        (30, [(1160, "LG"), (1160, "LG")]), (30, [(320, "LG"), (320, "LG")]),
        (45, [(145, "FB"), (445, "FB")]),
        (150, [(300, "FP"), (300, "FP"), (250, "FP")]),
        (317, [(440, "SB")]),
    ]),
]

# part id: (name, section W x T, where it goes, note)
PARTS = {
    "D1": ("Deck top, M1", "900 x 12", "M1", "factory edges; no cut along"),
    "D2": ("Deck top, M2", "900 x 12", "M2", "cup hole: 111 hole saw, centre 970 from M2's joint end, 450 from the left edge"),
    "LID": ("Lid blank: both lids are cut from it", "900 x 12", "M2 lids", "draw the funnel full size on it; the two outside pieces are the lids"),
    "R1": ("Long rib, M1", "55 x 12", "M1", "6: edges doubled"),
    "R2": ("Long rib, M2", "55 x 12", "M2", "6: edges doubled"),
    "E": ("End rib", "55 x 12", "M1, M2", "8: every module end doubled"),
    "X1": ("Cross rib piece, outer bay", "55 x 12", "M1, M2", "6"),
    "X2": ("Cross rib piece, middle bay", "55 x 12", "M1, M2", "3"),
    "RL1": ("Side rail, M1", "171 x 12", "M1", "charcoal"),
    "RL2": ("Side rail, M2", "171 x 12", "M2", "charcoal"),
    "RE": ("End rail", "171 x 12", "M2 far end", "laps over the side rails' ends"),
    "TF": ("Tee-end fascia (rip the 171 down to 67)", "67 x 12", "M1 tee end", "laps over the side rails' ends"),
    "B1": ("Bank board layer", "104 x 12", "funnel", "4 = 2 boards x 2 layers glued; rail end scribed, 14° mitre at the kink"),
    "B2": ("Channel wall layer", "104 x 12", "channel", "4 = 2 walls x 2 layers; 14° mitre at the kink, square at the end"),
    "LS": ("Lid support", "104 x 12", "under the lids", "stands on the plywood, square to the rail"),
    "SP": ("Splice plate", "104 x 12", "rail joint, outside", "bottom flush with the rail bottom"),
    "T": ("Low tee rail layer", "45 x 12", "M1 tee end", "2 glued = 24 x 45, top rounded, white"),
    "FO": ("Cart opening side", "45 x 12", "cart frame", "lines the opening"),
    "FC": ("Cart cross member", "45 x 12", "cart frame", "4, across the uprights"),
    "FB": ("Cart bottom member", "45 x 12", "cart frame", "on edge, either side of the opening"),
    "C1": ("Cap, M1 side", "60 x 12", "M1", "white; stops 150 short of the joint; notched for the cart (and sign, left)"),
    "C2": ("Cap, M2 side", "60 x 12", "M2", "starts 150 from the joint"),
    "CE": ("Cap, far end", "60 x 12", "M2", "butts the side caps"),
    "CB": ("Bridging cap", "60 x 12", "rail joint", "screwed on at install"),
    "J1": ("Rib story stick (jig J1)", "55 x 12", "jig", "every rib position marked"),
    "LG": ("Ledger under the lid edges", "30 x 12", "M2", "cut to fit; top flush with the rail top"),
    "FP": ("Foot plate (cart 2 x 300, sign 1 x 250)", "150 x 12", "rails, outside", "the cart and sign post screw to the rails through these"),
    "SB": ("Sign backing", "317 x 12", "sign post", "the A3 print is glued on it"),
}

OTHER = [
    ("THIN", "3 mm plywood, 2440 x 1220", "cart face 1038 x 900 (one piece: body, opening, notches, hot dog on top); two 120 x 120 cup bases; rest spare"),
    ("TIMBER", "Planed 2\"x2\" (about 45 x 45), two 8 ft lengths", "cart uprights 2 x 970 (one length); sign post 1300 (the other)"),
    ("CUP", "110 mm uPVC pipe, 70 long", "cup sleeve on a 120 x 120 square of 3 mm plywood; 10 mm EVA disc inside"),
]


def svg_rect(x, y, w, h, fill="none", stroke=INK, sw=0.25, extra=""):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def svg_line(x1, y1, x2, y2, stroke=INK, sw=0.25, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def svg_poly(pts, fill="none", stroke=INK, sw=0.25, extra=""):
    p = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def svg_text(x, y, s, size=2.6, anchor="start", weight="normal", fill=INK, rot=0):
    r = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{r}>{s}</text>'


def dim_h(x1, x2, y, label, size=2.2, tick=1.2):
    out = [svg_line(x1, y, x2, y, sw=0.15), svg_line(x1, y - tick, x1, y + tick, sw=0.15),
           svg_line(x2, y - tick, x2, y + tick, sw=0.15)]
    out.append(svg_text((x1 + x2) / 2, y - 0.8, label, size, "middle"))
    return "".join(out)


def dim_v(x, y1, y2, label, size=2.2, tick=1.2, left=True):
    out = [svg_line(x, y1, x, y2, sw=0.15), svg_line(x - tick, y1, x + tick, y1, sw=0.15),
           svg_line(x - tick, y2, x + tick, y2, sw=0.15)]
    tx = x - 1.0 if left else x + 1.0
    out.append(svg_text(tx, (y1 + y2) / 2, label, size, "middle", rot=-90))
    return "".join(out)


# ---------- sheet 1 drawings ----------
def plan(ox, oy, s=1 / 20):
    """Plan at 1:20. (ox, oy) = the inside face of the left rail at the tee end."""
    X = lambda x: ox + x * s
    Z = lambda z: oy + z * s
    o = [svg_text(ox, oy - 14, "PLAN  1:20", 3.4, weight="bold"),
         svg_text(ox + 26, oy - 14, "Hidden ribs dashed. Lids hatched. Blue: 3D-printed parts.", 2.3, fill=GREY)]
    # plywood (lid zones stay bare) and carpet
    o.append(svg_rect(X(0), Z(0), L1 * s, W * s, "#e8cfa4", INK, 0.3))
    o.append(svg_rect(X(L1), Z(0), L2 * s, W * s, "#e8cfa4", INK, 0.3))
    o.append(svg_rect(X(24), Z(0), (L1 - 24) * s, W * s, CARPET_C, "none"))
    funnel = [(L1, 0), (KINK, CH[0]), (LT, CH[0]), (LT, CH[1]), (KINK, CH[1]), (L1, W)]
    o.append(svg_poly([(X(x), Z(z)) for x, z in funnel], CARPET_C, "none"))
    # ribs (hidden)
    for x0, x1, crosses in ((0, L1, M1_CROSS), (L1, LT, M2_CROSS)):
        for z0, z1 in LONG_RIBS[2:4]:
            o.append(svg_line(X(x0 + 24), Z((z0 + z1) / 2), X(x1 - 24), Z((z0 + z1) / 2), GREY, 0.15, "1,0.8"))
        for c0, c1 in crosses:
            o.append(svg_line(X(x0 + (c0 + c1) / 2), Z(24), X(x0 + (c0 + c1) / 2), Z(W - 24), GREY, 0.15, "1,0.8"))
    # lids
    o.append('<pattern id="hatch" patternUnits="userSpaceOnUse" width="1.6" height="1.6" patternTransform="rotate(45)">'
             f'<rect width="1.6" height="1.6" fill="{LID_C}"/><line x1="0" y1="0" x2="0" y2="1.6" stroke="#b08a50" stroke-width="0.25"/></pattern>')
    for lid in ([(L1 + 60, 0), (LT, 0), (LT, CH[0]), (KINK, CH[0]), (L1 + 60, 32)],
                [(L1 + 60, W), (LT, W), (LT, CH[1]), (KINK, CH[1]), (L1 + 60, W - 32)]):
        o.append(svg_poly([(X(x), Z(z)) for x, z in lid], "url(#hatch)", INK, 0.2))
    # bank boards and channel walls (play faces)
    for zf, za in ((0, CH[0]), (W, CH[1])):
        o.append(svg_line(X(L1), Z(zf), X(KINK), Z(za), INK, 0.6))
        o.append(svg_line(X(KINK), Z(za), X(LT), Z(za), INK, 0.6))
    for zl, zr in ((0, 326), (W - 326, W)):
        o.append(svg_line(X(3380), Z(zl), X(3380), Z(zr), GREY, 0.3, "1,0.8"))
    for zl, zr in ((0, 210), (W - 210, W)):
        o.append(svg_line(X(2900), Z(zl), X(2900), Z(zr), GREY, 0.3, "1,0.8"))
    # rails, fascia, caps (with notches), tee rail
    for z0 in (-12, W):
        o.append(svg_rect(X(0), Z(z0), LT * s, 12 * s, RAIL_C, INK, 0.1))
    o.append(svg_rect(X(LT), Z(-12), 12 * s, (W + 24) * s, RAIL_C, INK, 0.1))
    o.append(svg_rect(X(-12), Z(-12), 12 * s, (W + 24) * s, RAIL_C, INK, 0.1))
    for z0 in (-CAP_W, W):
        o.append(svg_rect(X(0), Z(z0), LT * s, CAP_W * s, CAP_C, INK, 0.2))
    o.append(svg_rect(X(LT), Z(-CAP_W), CAP_W * s, (W + 2 * CAP_W) * s, CAP_C, INK, 0.2))
    for xx in (L1 - 150, L1 + 150):
        for z0 in (-CAP_W, W):
            o.append(svg_line(X(xx), Z(z0), X(xx), Z(z0 + CAP_W), INK, 0.2))
    o.append(svg_text(X(L1), Z(-CAP_W) - 1, "bridging cap 300", 1.9, "middle"))
    o.append(svg_rect(X(0), Z(0), 24 * s, W * s, "#ffffff", INK, 0.25))
    o.append(svg_text(X(0) - 1.5, Z(W / 2), "tee rail", 1.8, "middle", rot=-90))
    # joint
    o.append(svg_line(X(L1), Z(-CAP_W - 4), X(L1), Z(W + CAP_W + 4), INK, 0.25, "3,1,0.6,1"))
    for zd in (150, 750):
        o.append(f'<circle cx="{X(L1):.2f}" cy="{Z(zd):.2f}" r="0.6" fill="{INK}"/>')
    # cart: face + frame across, uprights and foot plates outside the rails
    o.append(svg_rect(X(CART_X - 3), Z(UP_Z[0]), 15 * s, (W - 2 * UP_Z[0]) * s, CART_C, INK, 0.3))
    o.append(svg_rect(X(CART_X - 3), Z(OPEN[0]), 15 * s, (OPEN[1] - OPEN[0]) * s, CARPET_C, INK, 0.15))
    for z0, z1 in (UP_Z, (W - UP_Z[1], W - UP_Z[0])):
        o.append(svg_rect(X(UP_X[0]), Z(z0), UPR * s, UPR * s, TIMBER_C, INK, 0.2))
    for z0 in (-24, W + 12):
        o.append(svg_rect(X(FOOT[0]), Z(z0), (FOOT[1] - FOOT[0]) * s, 12 * s, RAIL_C, INK, 0.1, 'opacity="0.6"'))
    # sign post and its foot plate
    o.append(svg_rect(X(SIGN_X[0]), Z(UP_Z[0]), UPR * s, UPR * s, TIMBER_C, INK, 0.2))
    o.append(svg_rect(X(0), Z(-24), 250 * s, 12 * s, RAIL_C, INK, 0.1, 'opacity="0.6"'))
    # cup and tees
    o.append(f'<circle cx="{X(CUP[0]):.2f}" cy="{Z(CUP[1]):.2f}" r="{55 * s:.2f}" fill="#111" stroke="{INK}" stroke-width="0.2"/>')
    for (tx, tz), lab in ((TEE, "T"), (JTEE, "J")):
        o.append(f'<circle cx="{X(tx):.2f}" cy="{Z(tz):.2f}" r="{35 * s:.2f}" fill="{PRINT_C}"/>')
        o.append(svg_text(X(tx), Z(tz) + 4.2, lab, 2.2, "middle", "bold"))
    for z0 in (-CAP_W, W):
        o.append(svg_rect(X(0) - 0.5, Z(z0), 1.3, CAP_W * s, PRINT_C, "none"))
        o.append(svg_rect(X(LT) - 4.5, Z(z0) - 0.1, 7.5, CAP_W * s + 0.2, PRINT_C, "none", extra='opacity="0.75"'))
    # labels
    o.append(svg_text(X(1300), Z(W) + 6.5, "M1  full module 2440 x 900", 2.4, "middle"))
    o.append(svg_text(X(L1 + L2 / 2), Z(W) + 6.5, "M2  half module 1215", 2.4, "middle"))
    o.append(svg_text(X(CART_X) - 1, Z(UP_Z[0]) - 1, "cart", 2.2, "end"))
    o.append(svg_text(X(CUP[0]), Z(CUP[1]) - 3.6, "cup", 2.0, "middle", fill="#fff"))
    o.append(svg_text(X(3200), Z(W / 2) + 0.8, "channel 200", 1.8, "middle"))
    o.append(svg_text(X(SIGN_X[0]) + 3, Z(UP_Z[0]) - 1, "sign post", 2.0))
    # dimensions along x (below)
    yb = Z(W + CAP_W) + 12
    marks = [0, TEE[0], JTEE[0], CART_X, L1, KINK, CUP[0], LT]
    for a, b in zip(marks, marks[1:]):
        o.append(dim_h(X(a), X(b), yb, f"{b - a}", 1.9))
    o.append(dim_h(X(0), X(LT), yb + 6, f"{LT} from the tee rail's outer face to the end rail's inner face", 2.2))
    o.append(svg_text(X(0), yb + 11, "Marks from the tee rail's outer face: tee 300 · junior tee 1100 · cart face 1600 · joint 2440 · "
                      "funnel turns 3100 · cup 3410 · end 3655", 2.0, fill=GREY))
    xr = X(LT + CAP_W) + 6
    o.append(svg_text(xr, Z(0) - 2.5, "cart", 1.8, "middle", fill=GREY))
    for a, b in zip([0, OPEN[0], OPEN[1]], [OPEN[0], OPEN[1], W]):
        o.append(dim_v(xr, Z(a), Z(b), f"{b - a}", 1.8, left=False))
    xr2 = xr + 7
    o.append(svg_text(xr2, Z(0) - 2.5, "cup", 1.8, "middle", fill=GREY))
    for a, b in zip([0, CH[0], CH[1]], [CH[0], CH[1], W]):
        o.append(dim_v(xr2, Z(a), Z(b), f"{b - a}", 1.8, left=False))
    return "".join(o)


def long_section(ox, oy, s=1 / 20):
    """Long section A-A along z 300 (through the cart opening). oy = floor line."""
    X = lambda x: ox + x * s
    Y = lambda y: oy - y * s
    top = SURF + CART_TOP
    o = [svg_text(ox, oy - 58, "A–A  LONG SECTION ALONG z 300 (THROUGH THE CART OPENING)  1:20", 3.0, weight="bold")]
    o.append(svg_line(ox - 6, oy, X(LT) + 10, oy, INK, 0.35))
    o.append(svg_rect(X(0), Y(SURF), LT * s, SURF * s, LIGHT, INK, 0.2))
    o.append(svg_line(X(24), Y(SURF), X(LT), Y(SURF), "#3f8a35", 0.5))
    o.append(svg_line(X(0), Y(RAIL_TOP), X(LT), Y(RAIL_TOP), GREY, 0.2))
    o.append(svg_rect(X(0), Y(RAIL_TOP + 12), LT * s, 12 * s, "none", GREY, 0.15))
    o.append(svg_rect(X(LT), Y(RAIL_TOP + 12), 12 * s, (RAIL_TOP + 12 - R0) * s, RAIL_C, INK, 0.1))
    o.append(svg_rect(X(0), Y(DECK + 45), 24 * s, 45 * s, "#ffffff", INK, 0.2))
    o.append(svg_rect(X(-12), Y(DECK), 12 * s, (DECK - R0) * s, RAIL_C, INK, 0.1))
    o.append(svg_rect(X(CART_X - 3), Y(top), 15 * s, (top - SURF - 1 - OPEN[2]) * s, CART_C, INK, 0.3))
    o.append(svg_text(X(CART_X) + 2, Y(top - 60), "cart: 3 mm face on a 12 x 45 frame", 2.0))
    o.append(svg_text(X(CART_X) + 2, Y(top - 140), "and two 2\"x2\" uprights outside the rails", 2.0))
    o.append(svg_text(X(CART_X) + 2, Y(SURF + OPEN[2] + 20), "opening 220 wide x 120 high", 2.0))
    o.append(svg_rect(X(UP_X[0]), Y(R0 + 970), UPR * s, 970 * s, "none", GREY, 0.2, 'stroke-dasharray="1,0.8"'))
    o.append(svg_rect(X(KINK), Y(RAIL_TOP + 12), (LT - KINK) * s, 12 * s, LID_C, INK, 0.15))
    o.append(svg_text(X(KINK) + 1, Y(RAIL_TOP + 12) - 1.2, "lid (beyond the channel)", 1.9))
    o.append(svg_rect(X(CUP[0] - 55), Y(SURF - 1), 110 * s, (SURF - 1 - R0) * s, "#555", INK, 0.1, 'opacity="0.55"'))
    o.append(svg_text(X(CUP[0]), oy + 4, "cup (on z 450, beyond)", 1.9, "middle"))
    o.append(dim_v(X(LT) + 8, Y(0), Y(SURF), "74", 1.8, left=False))
    o.append(dim_v(X(LT) + 13, Y(SURF), Y(RAIL_TOP + 12), "112", 1.8, left=False))
    o.append(dim_v(X(CART_X) - 4, Y(SURF), Y(top), "900", 1.8))
    o.append(svg_text(X(0), oy + 4, "tee end", 1.9))
    return "".join(o)


def half_section(ox, oy, title, cup=False, labels=True, s=1 / 5):
    """Half cross-section, centreline (z 450) on the right, left rail on the left. oy = floor."""
    zc = 450
    Xz = lambda z: ox + (z - (-CAP_W - 20)) * s
    Y = lambda y: oy - y * s
    o = [svg_text(ox, oy - 52, title, 3.0, weight="bold")]
    o.append(svg_line(ox - 2, oy, Xz(zc) + 3, oy, INK, 0.35))
    o.append(svg_line(Xz(zc), Y(-10), Xz(zc), Y(240), GREY, 0.15, "4,1,0.6,1"))
    o.append(svg_text(Xz(zc) + 1, Y(232), "℄ lane", 2.0, fill=GREY))
    for z0, z1 in LONG_RIBS[:3]:
        o.append(svg_rect(Xz(z0), Y(RUB), (z1 - z0) * s, RUB * s, "#222"))
        o.append(svg_rect(Xz(z0), Y(RUB + RIB), (z1 - z0) * s, RIB * s, "#e2c79a", INK, 0.15))
    o.append(svg_rect(Xz(0), Y(DECK), zc * s, PLY * s, "#e8cfa4", INK, 0.2))
    c0 = CH[0] if cup else 0
    o.append(svg_rect(Xz(c0), Y(SURF), (zc - c0) * s, CARPET * s, CARPET_C, INK, 0.15))
    o.append(svg_rect(Xz(-12), Y(RAIL_TOP), 12 * s, (RAIL_TOP - R0) * s, RAIL_C, INK, 0.15))
    o.append(svg_rect(Xz(-CAP_W), Y(RAIL_TOP + 12), CAP_W * s, 12 * s, CAP_C, INK, 0.3))
    o.append(svg_line(Xz(-14), Y(33), Xz(18), Y(33), "#666", 0.5))
    o.append(svg_text(Xz(30), Y(33) + 4.4, "rail glued + 3.5 x 40 at 200 into the doubled rib; rail bottom = rib bottom", 1.8))
    if labels:
        o.append(svg_text(ox + 11, Y(120), "rail 12 x 171", 2.0, "end"))
        o.append(svg_text(ox + 11, Y(120) + 3, "charcoal", 2.0, "end"))
        o.append(svg_text(ox + 1, Y(194), "cap 12 x 60 white", 2.0, "end"))
        o.append(svg_text(Xz(30), Y(DECK) - 3.2, "carpet laid inside the rails, taped, knife-trimmed to the rail", 2.0))
    o.append(svg_text(Xz(30), Y(RUB + 20), "ribs 55, edge doubled", 2.0))
    o.append(svg_text(Xz(30), oy + 3.6, "3 mm EVA pads under the ribs; the rail stays 3 off the floor", 1.9, fill=GREY))
    if cup:
        r = 55
        o.append(svg_rect(Xz(zc - r), Y(SURF - 1), 3.2 * s, (SURF - 1 - RUB) * s, "#f4f4f4", INK, 0.2))
        o.append(svg_rect(Xz(zc - r - 5), Y(RUB), (r + 5) * s, RUB * s, "#8b6b45", INK, 0.1))
        o.append(svg_rect(Xz(zc - r + 3.2), Y(RUB + 10), (r - 3.2) * s, 10 * s, "#f2d24b", INK, 0.1))
        o.append(dim_v(Xz(zc) - 3, Y(SURF), Y(RUB + 10), "61", 1.8))
        o.append(svg_text(Xz(zc - r) - 1, Y(40), "110 uPVC", 1.9, "end"))
        o.append(svg_text(Xz(zc - r) - 1, Y(40) + 2.6, "sleeve 70", 1.9, "end"))
        o.append(svg_rect(Xz(CH[0] - 24), Y(DECK + BOARD_H), 24 * s, BOARD_H * s, BOARD_C, INK, 0.2))
        o.append(svg_rect(Xz(0), Y(RAIL_TOP + 12), CH[0] * s, 12 * s, LID_C, INK, 0.25))
        o.append(svg_rect(Xz(0), Y(RAIL_TOP), 12 * s, 30 * s, BOARD_C, INK, 0.15))
        o.append(svg_rect(Xz(140), Y(DECK + BOARD_H), 12 * s, BOARD_H * s, "none", GREY, 0.2, 'stroke-dasharray="1,0.8"'))
        o.append(svg_text(Xz(CH[0] - 12), Y(RAIL_TOP + 12) - 1.6, "lid 12 (bun), flush with the cap", 1.9, "middle"))
        o.append(svg_text(Xz(CH[0] + 4), Y(SURF + 50), "channel wall", 1.9))
        o.append(svg_text(Xz(CH[0] + 4), Y(SURF + 50) + 2.6, "24 x 104", 1.9))
        o.append(svg_text(Xz(160), Y(SURF + 40), "support", 1.8, fill=GREY))
        o.append(svg_text(Xz(14), Y(RAIL_TOP - 18), "ledger 12 x 30", 1.7))
        o.append(svg_text(Xz(30), Y(DECK) - 1.2, "bare plywood under the lid", 1.7, fill=GREY))
    if labels:
        xd = ox - 20
        o.append(dim_v(xd, Y(0), Y(SURF), "74", 1.8))
        o.append(dim_v(xd, Y(SURF), Y(RAIL_TOP), "100", 1.8))
        o.append(dim_v(xd, Y(RAIL_TOP), Y(RAIL_TOP + 12), "12", 1.6))
    return "".join(o)


def cart_elevation(ox, oy, s=1 / 10):
    """The cart from the tee, 1:10. oy = floor; ox = left rail's inside face (z 0)."""
    Xz = lambda z: ox + z * s
    Y = lambda y: oy - y * s
    U0 = R0
    top = U0 + 972
    o = [svg_text(Xz(UP_Z[0]) - 14, Y(top) - 14, "THE CART FROM THE TEE  1:10", 3.0, weight="bold"),
         svg_text(Xz(UP_Z[0]) - 14, Y(top) - 9.5, "Heights from U0 = the bottom of the uprights = the rail bottom. Frame strips FC at U0 + 192, 450, 677 and 900.", 2.0, fill=GREY)]
    o.append(svg_line(Xz(-200), oy, Xz(W + 200), oy, INK, 0.35))
    o.append(svg_rect(Xz(0), Y(SURF), W * s, (SURF - R0) * s, LIGHT, INK, 0.2))
    for z0 in (-12, W):
        o.append(svg_rect(Xz(z0), Y(RAIL_TOP), 12 * s, (RAIL_TOP - R0) * s, RAIL_C, INK, 0.1))
    for z0 in (-CAP_W, W):
        o.append(svg_rect(Xz(z0), Y(RAIL_TOP + 12), CAP_W * s, 12 * s, CAP_C, INK, 0.2))
    # uprights and foot plates (seen below the face)
    for z0 in (UP_Z[0], W - UP_Z[1]):
        o.append(svg_rect(Xz(z0), Y(U0 + 970), UPR * s, 970 * s, TIMBER_C, INK, 0.25))
    # face: one piece, notches over rails and caps, opening, hot dog on top
    zl, zr = UP_Z[0], W - UP_Z[0]
    face = [(zl, U0 + 192), (0, U0 + 192), (0, U0 + 72), (OPEN[0], U0 + 72), (OPEN[0], U0 + 192), (OPEN[1], U0 + 192),
            (OPEN[1], U0 + 72), (W, U0 + 72), (W, U0 + 192), (zr, U0 + 192), (zr, U0 + 722), (zl, U0 + 722)]
    o.append(svg_poly([(Xz(z), Y(y)) for z, y in face], CART_C, INK, 0.35))
    # the hot dog above the body (bun and sausage), part of the same 3 mm piece
    bun = f'<rect x="{Xz(-30):.2f}" y="{Y(U0 + 880):.2f}" width="{960 * s:.2f}" height="{160 * s:.2f}" rx="{80 * s:.2f}" fill="#e3b26b" stroke="{INK}" stroke-width="0.3"/>'
    saus = f'<rect x="{Xz(-60):.2f}" y="{Y(U0 + 960):.2f}" width="{1020 * s:.2f}" height="{90 * s:.2f}" rx="{45 * s:.2f}" fill="#c0503a" stroke="{INK}" stroke-width="0.3"/>'
    o += [saus, bun]
    o.append(svg_text(Xz(W / 2), Y(U0 + 800) + 1, "hot dog: part of the face, cut to the art lead's outline, max 1038 wide, top at U0 + 972", 1.9, "middle"))
    o.append(svg_text(Xz(W / 2), Y(U0 + 520), "HOT DOGS", 5, "middle", "bold", "#c0392b"))
    o.append(svg_text(Xz(W / 2), Y(U0 + 420), "pun sign: RELISH THE MOMENT", 2.6, "middle"))
    o.append(svg_text(Xz(W / 2), Y(U0 + 330), "printed squeeze bottles and the 11:59 clock here", 2.1, "middle", fill=PRINT_C))
    # frame strips (dashed, behind)
    for y0 in (192, 450, 677, 900):
        o.append(svg_rect(Xz(zl), Y(U0 + y0 + 45), (zr - zl) * s, 45 * s, "none", GREY, 0.2, 'stroke-dasharray="1,0.8"'))
    o.append(svg_text(Xz(UP_Z[0]) - 2, Y(U0 + 600), "2\"x2\" upright", 2.0, "end"))
    o.append(svg_text(Xz(UP_Z[0]) - 2, Y(U0 + 600) + 2.6, "970 long", 2.0, "end"))
    o.append(svg_text(Xz(UP_Z[0]) - 2, Y(U0 + 90), "foot plate behind,", 2.0, "end"))
    o.append(svg_text(Xz(UP_Z[0]) - 2, Y(U0 + 90) + 2.6, "screwed to the rail", 2.0, "end"))
    o.append(dim_h(Xz(OPEN[0]), Xz(OPEN[1]), Y(SURF) + 5.5, "220", 1.9))
    o.append(dim_h(Xz(0), Xz(OPEN[0]), Y(SURF) + 5.5, "190", 1.9))
    o.append(dim_v(Xz(OPEN[1]) + 3, Y(U0 + 72), Y(U0 + 192), "120", 1.8, left=False))
    o.append(dim_h(Xz(zl), Xz(zr), Y(U0 + 722) + 4, "1038 over the uprights", 2.0))
    return "".join(o)


def notes_box(x, y, w):
    lines = [
        ("bold", "HOW IT PLAYS"),
        ("", "Putt through the 220 opening under the cart. Two bank boards (about 28°) funnel the"),
        ("", "ball into a 200 channel; the cup is 245 from the end, so a firm ball comes back over it."),
        ("", "A miss bounces back off the cart. Par 2. Junior tee J is in line with the opening."),
        ("bold", "STANDARD (DOC 22)"),
        ("", "Floor 0 · pads 3 · ribs 55 · top 12 · carpet 4 = surface 74. Every wall 100 above the"),
        ("", "carpet, caps 12 on top. Ribs ±0.5 mm. Every gap a ball can reach is 0 or at least 250."),
        ("", "Nothing screws into the venue floor. No screw tip comes through a play face."),
        ("bold", "CHANGED FROM DOC 22 ON THE PILOT (THE STEP-BY-STEP FILE SAYS WHY)"),
        ("", "Half module 1215. Carpet laid inside the rails, not wrapped (a wrap tilts the rail)."),
        ("", "Bank boards 104 on bare plywood. Cup rim flush, on a 3 mm plywood base."),
        ("", "EVA pads at rib crossings. Cart 900 high, on foot plates screwed to the rails."),
        ("bold", "HOW TO BUILD IT"),
        ("", "archive/pilot/hole8-step-by-step.md: every step, in order, with the checks and the tests."),
    ]
    o = [svg_rect(x, y, w, 7 + 4.2 * len(lines), "#fafafa", GREY, 0.2)]
    yy = y + 5
    for wt, t in lines:
        o.append(svg_text(x + 3, yy, t, 2.35 if wt else 2.2, weight="bold" if wt else "normal"))
        yy += 4.2
    return "".join(o)


def sheet1():
    body = [title_block("Hole 8 · Hot Dog Cart · “Relish the Moment” — pilot build sheet 1 of 2: drawings")]
    body.append(plan(34, 42))
    body.append(long_section(34, 196))
    body.append(cart_elevation(312, 168))
    body.append(half_section(46, 288, "B–B  M1, HALF SECTION  1:5"))
    body.append(half_section(172, 288, "C–C  M2 THROUGH THE CUP, HALF  1:5 (rail and cap as B–B)", cup=True, labels=False))
    body.append(notes_box(294, 222, 118))
    return body


def title_block(t):
    return (svg_text(12, 12, t, 4.6, weight="bold") +
            svg_text(12, 18, "Doc 23, archive/pilot/hole8-step-by-step.md and doc 22's build standard. Sizes in mm. Design intent for a volunteer "
                     "build, not engineered: the pilot checks it. Generated by archive/tools/make_pilot_hole.py.", 2.4, fill=GREY) +
            svg_line(12, 21, 408, 21, INK, 0.3))


TYPE_C = {"D": "#e8cfa4", "LID": LID_C, "R": "#d9b98a", "E": "#d9b98a", "X": "#d9b98a", "RL": "#6b6b6b", "RE": "#6b6b6b",
          "TF": "#6b6b6b", "B": BOARD_C, "LS": BOARD_C, "SP": BOARD_C, "T": "#ffffff", "F": "#9fb8d0", "FP": "#6b6b6b",
          "C": "#ffffff", "SB": "#eeeeee", "J1": "#f6e27a", "LG": BOARD_C}


def color_for(pid):
    for k in sorted(TYPE_C, key=len, reverse=True):
        if pid.startswith(k):
            return TYPE_C[k]
    return "#eee"


def draw_sheet(ox, oy, sheet, s=1 / 25):
    sid, desc, strips = sheet
    o = [svg_text(ox, oy - 2, f"{sid}  12 mm plywood 2440 x 1220 — {desc}", 2.6, weight="bold")]
    o.append(svg_rect(ox, oy, 2440 * s, 1220 * s, "#f3f3f3", INK, 0.3))
    y = 0
    for w, pieces in strips:
        x = 0
        for ln, pid in pieces:
            fill = color_for(pid)
            o.append(svg_rect(ox + x * s, oy + y * s, ln * s, w * s, fill, INK, 0.12))
            if w * s >= 1.6:
                fs = min(2.0, w * s * 0.8)
                lab = pid if ln * s < 14 or w * s < 3.5 else f"{pid} {ln}"
                o.append(svg_text(ox + (x + ln / 2) * s, oy + (y + w / 2) * s + fs * 0.35, lab, fs, "middle",
                                  fill="#fff" if fill in ("#6b6b6b",) else INK))
            x += ln + KERF
        o.append(svg_text(ox + 2440 * s + 1, oy + (y + w / 2) * s + 0.6, f"{w}", 1.6, fill=GREY))
        y += w + KERF
    used = y
    if 1220 - used > 60:
        o.append(svg_text(ox + 1220 * s, oy + (used + (1220 - used) / 2) * s + 1, f"spare, about {1220 - used} x 2440", 2.2, "middle", fill=GREY))
    return "".join(o)


def cutlist_rows():
    rows = {}
    for sid, _, strips in SHEETS:
        for w, pieces in strips:
            for ln, pid in pieces:
                key = (pid, ln)
                r = rows.setdefault(key, dict(id=pid, part=PARTS[pid][0], section=PARTS[pid][1], length=ln, qty=0,
                                               sheets=set(), goes=PARTS[pid][2], note=PARTS[pid][3]))
                r["qty"] += 1
                r["sheets"].add(sid)
    out = []
    for r in rows.values():
        r["sheets"] = " ".join(sorted(r["sheets"]))
        out.append(r)
    order = list(PARTS)
    out.sort(key=lambda r: (order.index(r["id"]), -r["length"]))
    return out


def parts_table(x, y):
    rows = cutlist_rows()
    o = [svg_text(x, y, "PARTS FROM THE 12 MM SHEETS", 3.0, weight="bold")]
    cols = [(0, "ID"), (11, "Part"), (64, "Section"), (82, "Length"), (95, "Qty"), (103, "Sheet")]
    yy = y + 5
    for cx, h in cols:
        o.append(svg_text(x + cx, yy, h, 2.2, weight="bold"))
    yy += 1.2
    o.append(svg_line(x, yy, x + 118, yy, INK, 0.2))
    for r in rows:
        yy += 3.55
        o.append(svg_rect(x, yy - 2.4, 8.5, 3.1, color_for(r["id"]), GREY, 0.1))
        vals = [r["id"], r["part"][:44], r["section"], str(r["length"]), str(r["qty"]), r["sheets"]]
        for (cx, _), v in zip(cols, vals):
            o.append(svg_text(x + cx + (0.6 if cx == 0 else 0), yy, v, 2.05,
                              fill="#fff" if cx == 0 and color_for(r["id"]) == "#6b6b6b" else INK))
    yy += 6
    o.append(svg_text(x, yy, "NOT FROM THE 12 MM SHEETS", 3.0, weight="bold"))
    for pid, what, use in OTHER:
        yy += 4.3
        o.append(svg_text(x, yy, what, 2.15, weight="bold"))
        yy += 3.4
        o.append(svg_text(x + 3, yy, use, 2.05))
    return "".join(o), yy


def shopping(x, y):
    items = [
        ("12 mm plywood 2440 x 1220 (commercial or WBP)", "4 sheets", "144–220", "found S$36 (one listing, 28 Nov); up to S$55 est."),
        ("Yard rips them to the widths above (~40 cuts)", "ask", "0–200", "estimate; worth up to ~S$150"),
        ("3 mm plywood 2440 x 1220", "1 sheet", "10–20", "estimate"),
        ("Planed kapur 2\"x2\", 8 ft", "2", "40", "found S$20 each (doc 22)"),
        ("Green needle-punch carpet, 2 m wide", "3 m", "15–40", "estimate; full 30 m roll for the course S$150–300"),
        ("110 mm uPVC pipe (4-inch drainage)", "≥ 0.3 m", "10–30", "estimate; ask for an offcut"),
        ("Hole saw 111 mm (or 110) with arbor", "1", "35–60", "estimate"),
        ("EVA foam 3 mm and 10 mm", "0.5 m each", "13", "found (Carousell, 3 mm S$4.50, 10 mm S$8)"),
        ("PVA glue 2 x 1 kg; construction adhesive + gun; contact glue", "lot", "35–50", "estimate"),
        ("Screws 3.5x20, 3.5x30, 3.5x40, 4.0x45, 3.5x70", "a box each", "45", "found S$9 a box (doc 22)"),
        ("10 mm hardwood dowels; staples 10 mm; carpet tape 2 rolls", "lot", "30", "estimate"),
        ("Paint: 5 L charcoal, 5 L white (Vinilex 5000); 1 L tan, yellow, red", "lot", "190–220", "found S$73 per 5 L"),
        ("Rollers, brushes, masking tape, sandpaper, filler", "lot", "40", "estimate"),
        ("PPE: glasses, ear defenders, dust masks, gloves", "lot", "40", "estimate"),
        ("Filament: 1 kg white PETG, 1 kg PLA", "2 kg", "30–140", "found S$14–16 resale to S$56–70 retail"),
        ("A3 sign print, laminated", "1", "6", "estimate"),
    ]
    o = [svg_text(x, y, "SHOPPING FOR THE PILOT, IN SINGAPORE (S$, prices to confirm; where to buy: step-by-step file, part B)", 3.0, weight="bold")]
    yy = y + 1.5
    for a, q, p, n in items:
        yy += 3.55
        o.append(svg_text(x, yy, a, 2.05))
        o.append(svg_text(x + 92, yy, q, 2.05))
        o.append(svg_text(x + 124, yy, p, 2.05, "end", "bold"))
        o.append(svg_text(x + 127, yy, n, 1.9, fill=GREY))
    yy += 4.8
    o.append(svg_text(x, yy, "About S$680–1,200 in all, typically about S$850. About half carries on to the other nine holes "
                      "(paint, carpet, pipe, hole saw, glue, PPE).", 2.15, weight="bold"))
    yy += 3.6
    o.append(svg_text(x, yy, "Borrow: table saw, mitre saw, jigsaw, 3–4 cordless drills, random-orbit sander, 8 clamps, "
                      "2 m straightedge, staple gun, a 3D printer.", 2.1))
    return "".join(o)


def sheet2():
    body = [title_block("Hole 8 · Hot Dog Cart — pilot build sheet 2 of 2: cutting and buying")]
    gx, gy, dx, dy = 14, 30, 112, 60
    for i, sh in enumerate(SHEETS):
        body.append(draw_sheet(gx + (i % 2) * dx, gy + (i // 2) * dy, sh))
    body.append(svg_text(14, 150, "Strip widths to give the yard, per sheet, top to bottom as drawn. Rip every strip of one width in one go "
                         "and check it with the printed strip gauge. Kerf allowed: 4 mm.", 2.2))
    body.append(svg_text(14, 154, "Then cross-cut the lengths and pencil each piece's ID on it. TF is ripped from a 171 piece down to 67. "
                         "LID: draw the funnel full size on it and cut along the lines.", 2.2))
    body.append(shopping(14, 163))
    tbl, yy = parts_table(240, 32)
    body.append(tbl)
    body.append(print_table(240, yy + 9))
    return body


def print_table(x, y):
    path = os.path.join(OUT, "print", "parts.csv")
    if not os.path.exists(path):
        return ""
    rows = list(csv.DictReader(open(path)))
    o = [svg_text(x, y, "3D PRINTS FOR THE PILOT (archive/pilot/print/, made by archive/tools/make_pilot_prints.py)", 2.8, weight="bold")]
    yy = y + 1
    for r in rows:
        if int(r["qty_pilot"]) == 0:
            continue
        yy += 3.3
        o.append(svg_rect(x, yy - 2.3, 2.6, 2.6, PRINT_C if r["kind"] != "jig" else "#9aa8b5", "none"))
        o.append(svg_text(x + 4, yy, f"{r['qty_pilot']} x {r['what']}", 1.95))
        o.append(svg_text(x + 72, yy, r["material"], 1.95))
        o.append(svg_text(x + 84, yy, f"~{r['hours_each']} h each", 1.95, fill=GREY))
    tg = sum(int(r["grams_each"]) * int(r["qty_pilot"]) for r in rows)
    th = sum(float(r["hours_each"]) * int(r["qty_pilot"]) for r in rows)
    yy += 4.4
    o.append(svg_text(x, yy, f"About {tg / 1000:.1f} kg and {th:.0f} printer-hours on an ordinary printer; jigs first, tonight.", 2.05, weight="bold"))
    return "".join(o)


def page(body):
    return ('<section class="page"><svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297" '
            'font-family="DejaVu Sans, Arial, sans-serif">' + "".join(body) + "</svg></section>")


def main():
    os.makedirs(OUT, exist_ok=True)
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Hole 8 pilot build sheets</title><style>"
            "@page{size:420mm 297mm;margin:0}body{margin:0;background:#888}.page{width:420mm;height:297mm;background:#fff;"
            "margin:0 auto 8mm;page-break-after:always;overflow:hidden}@media print{body{background:#fff}.page{margin:0}}"
            "</style></head><body>" + page(sheet1()) + page(sheet2()) + "</body></html>")
    hpath = os.path.join(OUT, "hole8-build-sheets.html")
    with open(hpath, "w") as f:
        f.write(html)
    with open(os.path.join(OUT, "hole8-cutlist.csv"), "w", newline="") as f:
        rows = cutlist_rows()
        w = csv.DictWriter(f, fieldnames=["id", "part", "section", "length", "qty", "sheets", "goes", "note"])
        w.writeheader()
        w.writerows(rows)
    js = (
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const p=await b.newPage({viewport:{width:1587,height:1123},deviceScaleFactor:2.1});"
        f"await p.goto('file://{hpath}');await p.emulateMedia({{media:'print'}});"
        "const els=await p.$$('section.page');"
        f"for(let i=0;i<els.length;i++){{await els[i].screenshot({{path:'{OUT}/hole8-sheet-'+(i+1)+'.png'}});}}"
        f"await p.pdf({{path:'{OUT}/hole8-build-sheets.pdf',width:'420mm',height:'297mm',printBackground:true}});"
        "await b.close();})();")
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    try:
        subprocess.run(["node", f.name], check=True)
        print("wrote archive/pilot/hole8-build-sheets.html, .pdf, hole8-sheet-1.png, hole8-sheet-2.png, hole8-cutlist.csv")
    except (OSError, subprocess.CalledProcessError) as e:
        print("wrote the HTML and CSV; PNG/PDF need Node + Playwright:", e)
    finally:
        os.remove(f.name)


if __name__ == "__main__":
    main()
