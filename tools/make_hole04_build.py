#!/usr/bin/env python3
"""Hole 4, the Subway Car (round 3, 17 Dec): the plan, how it's built, and the cutting diagram.

Round 3, after the adversarial review (17 Dec): door boards, 20 mm poles, the bank line, cup, joints fixed.

Usage:  python3 tools/make_hole04_build.py
Writes: holes/04-subway-car/plan.svg and .png             from above and from the side, every size
        for-the-carpenter/hole-04-cutting.svg and .png    the parts packed onto 122 x 244 sheets of 12 mm plywood

Every size is in B4 below (cm). x runs along the car from the inside face of the tee-end wall; y across, 0 on the
centre line, + to the left looking from the tee; heights above the room floor. PNGs need node and Playwright.

Proportion: an R160 car is 18.35 m x 2.98 m (6.2 : 1), an R142 15.65 x 2.68 (5.8 : 1) (Wikipedia, checked 17 Dec).
60 x 360 inside is 6 : 1, about 1:5 scale.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, EST, PRICES, t, dim, render, wrap_svg  # noqa: E402

FLOOR_C, BODY_C, SEAT_C, POLE_C, CAB_C = "#9ea3a8", "#c7ccd1", "#2f6db5", "#d8d8d8", "#555b66"

# ------------------------------------------------------------------ the design (cm) --------------------------
B4 = {
    "t": 1.2,                    # 12 mm plywood everywhere
    "W": 60.0,                   # inside width, wall to wall (about 1:5 of a real car's 2.98 m)
    "mods": (120.0, 120.0, 120.0),   # inside length of each module: 360 in all (6 : 1)
    "top": 10.0,                 # the floor deck's top above the room floor (room for the cup below)
    "wall": 25.0,                # walls stand this far above the car floor (both low, team 17 Dec)
    "seat_d": 9.0, "seat_h": 10.0,   # seat blocks: 9 deep, 10 tall above the car floor (= the rails)
    "door_w": 25.0,              # door gaps in the seat rows (real doors ≈ 1.27 m)
    "doors": (30.0, 120.0, 240.0, 330.0),   # door centres, both sides: the module joints fall in doors
    "tee_x": 22.0,               # the tee spot, on the centre line
    "cup_x": 330.0,              # the cup, on the centre line, 30 from the cab wall (team: far at the end)
    "poles": ((75, 0), (110, -9), (165, -9), (200, 9), (250, -9), (290, 0)),   # (x, y): the slalom (110 at -9 opens one bank line)
    "pole_d": 2.0,               # 20 mm aluminium tube (review: 12 mm dowel snaps, and reads as random, not as gates)
    "ribs": ((0.6, 45, 90, 119.4), (0.6, 60, 119.4), (0.6, 30, 70, 119.4)),   # rib centres in each module
    "cup_pipe": 8.6, "cup_pad": 2.2,  # 8.6 cm of 110 mm uPVC in the hole, 1.2 ply square across its bottom end (9.8 of the 10 there is), 2.2 foam: 6.4 deep (22 Dec; 9 + 1.2 didn't fit)
    "kerf": 0.4,
}
B = B4
B["L"] = sum(B["mods"])                       # 360 inside
B["wall_h"] = B["top"] + B["wall"]           # 35: walls stand on the room floor
B["rib_h"] = B["top"] - B["t"]               # 8.8
B["aisle"] = B["W"] - 2 * B["seat_d"]        # 42 between the seat fronts
B["shaft_min"] = B["wall"] / 2.75             # a 70° putter shaft clears the wall when the ball is this far in


def seat_runs():
    """(x0, x1) of each run of seats along one side, between the doors and the end walls."""
    edges = [0.0]
    for d in B["doors"]:
        edges += [d - B["door_w"] / 2, d + B["door_w"] / 2]
    edges.append(B["L"])
    return [(edges[i], edges[i + 1]) for i in range(0, len(edges), 2) if edges[i + 1] - edges[i] > 1]


def joints():
    out, x = [], 0.0
    for m in B["mods"][:-1]:
        x += m
        out.append(x)
    return out


def door_boards():
    """(full boards, half boards): a door that straddles a module joint gets two half boards a side."""
    full = half = 0
    for d in B["doors"]:
        if any(abs(d - j) < B["door_w"] / 2 for j in joints()):
            half += 4
        else:
            full += 2
    return full, half


def parts():
    """(id, part, length, width, qty, note). All 12 mm, all rectangles."""
    b, T = B, B["t"]
    out = [("F", "floor decks", 120.0, b["W"], 3, "one per module; printed floor vinyl on top; cup hole in module 3"),
           ("W1", "side walls, end modules", 120.0 + T, b["wall_h"], 4, "stand on the room floor; overlap the end wall"),
           ("W2", "side walls, middle module", 120.0, b["wall_h"], 2, "stand on the room floor"),
           ("E", "end walls (tee end, cab end)", b["W"], b["wall_h"], 2, "between the side walls"),
           ("R", "ribs", b["W"], b["rib_h"], sum(len(r) for r in b["ribs"]), "across, under each deck"),
           ]
    runs = {}
    for x0, x1 in seat_runs():
        runs[round(x1 - x0, 1)] = runs.get(round(x1 - x0, 1), 0) + 2
    for i, (ln, q) in enumerate(sorted(runs.items())):
        out.append((f"S{i+1}", f"seat block, {ln:g} long", ln, b["seat_d"], q, "top; front and back boards below"))
        out.append((f"S{i+1}f", f"seat front + back, {ln:g} long", ln, b["seat_h"] - T, 2 * q, "the front is the rail"))
    full, half = door_boards()
    out.append(("D1", "door boards (rail across a door)", b["door_w"], b["seat_h"], full, "in line with the seat fronts; door printed behind"))
    out.append(("D2", "door boards, split at a joint", b["door_w"] / 2, b["seat_h"], half, "one each side of the module joint"))
    out.append(("P", "pole feet (5 layers each)", 8.0, 8.0, 5 * len(b["poles"]), "under the deck: 20 mm hole through; screw to the deck"))
    return out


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


def bank_x():
    """Where a mirror bounce off the left seat front joins the tee to the cup (both on the centre line)."""
    return (B["tee_x"] + B["cup_x"]) / 2


def checks():
    """Gaps a ball must pass, and reach. Returns lines of text."""
    b, r = B, 4.27 / 2
    out = []
    half = b["aisle"] / 2
    for x, y in b["poles"]:
        edge = half                       # door boards keep the aisle 42 everywhere
        g1, g2 = edge - abs(y) - b["pole_d"] / 2, edge + abs(y) - b["pole_d"] / 2
        out.append(f"pole at {x:g}: gaps {min(g1, g2):.1f} and {max(g1, g2):.1f} (ball 4.3)")
    # straight line tee -> cup blocked?
    blocked = [x for x, y in b["poles"] if abs(y) < r + b["pole_d"] / 2]
    out.append(f"straight tee-to-cup line blocked by the poles at {', '.join(f'{x:g}' for x in blocked)}")
    return out


def plan_sheet():
    b, T = B, B["t"]
    Wd, Hd = 1900, 1480
    S, ox, oy = 4.2, 130, 330
    X = lambda x: ox + x * S
    Y = lambda y: oy - y * S
    L, hw = b["L"], b["W"] / 2
    out = [t(40, 50, "Hole 4, the Subway Car: plan and build (cm)", 30, INK, weight="bold"),
           t(40, 82, "The team member's idea (17 Dec): an open-top NYC subway car seen from above, played from outside. Both walls low; "
                     "cup at the far end by the cab; printed floor; print, don't paint, the detail.", 16, INK2),
           t(40, 106, f"Claude's round 3 drawing, settled: {b['W']:g} × {L:g} inside (6 : 1, like a real car, about 1:5), "
                      f"three modules of 120, a slalom of {len(b['poles'])} poles. OK'd by the team member, 17 Dec. "
                      "18 Dec: + 7 printed passengers (orange; holes/04-subway-car/people-proposal.png).", 16, EST),
           t(40, 140, "1. From above", 18, INK, weight="bold")]
    # body (walls)
    out.append(rect(X(-T), Y(hw + T), (L + 2 * T) * S, (b["W"] + 2 * T) * S, BODY_C, INK, 1.4))
    out.append(rect(X(0), Y(hw), L * S, b["W"] * S, FLOOR_C, INK2, 1))
    # module joints
    xj = 0
    for m in b["mods"][:-1]:
        xj += m
        out.append(f'<line x1="{X(xj):.1f}" y1="{Y(hw + T) - 14:.1f}" x2="{X(xj):.1f}" y2="{Y(-hw - T) + 14:.1f}" '
                   f'stroke="{EST}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        out.append(t(X(xj), Y(-hw - T) + 30, "joint", 12, EST, "middle"))
    # seats
    for x0, x1 in seat_runs():
        for s_ in (1, -1):
            yy = s_ * hw if s_ > 0 else -hw + b["seat_d"]
            out.append(rect(X(x0), Y(yy), (x1 - x0) * S, b["seat_d"] * S, SEAT_C, INK, 1))
            n = max(1, round((x1 - x0) / 9))
            for k in range(1, n):
                xs = x0 + k * (x1 - x0) / n
                out.append(f'<line x1="{X(xs):.1f}" y1="{Y(yy):.1f}" x2="{X(xs):.1f}" y2="{Y(yy - b["seat_d"]):.1f}" stroke="#ffffff" stroke-width="1" opacity="0.6"/>')
    # doors
    for d in b["doors"]:
        for s_ in (1, -1):
            yw = s_ * (hw + T / 2)
            out.append(f'<line x1="{X(d - b["door_w"] / 2):.1f}" y1="{Y(yw):.1f}" x2="{X(d + b["door_w"] / 2):.1f}" y2="{Y(yw):.1f}" '
                       f'stroke="#f2c14e" stroke-width="5"/>')
    out.append(t(X(b["doors"][1]), Y(hw + T) - 8, "doors (printed on the walls; the wall is unbroken)", 12, INK2, "middle"))
    # door boards (rails across the doors)
    for d in b["doors"]:
        for s_ in (1, -1):
            yy = s_ * (hw - b["seat_d"]) + (T if s_ > 0 else 0)
            out.append(rect(X(d - b["door_w"] / 2), Y(yy), b["door_w"] * S, T * S, "#f2c14e", INK, 0.8))
    # foam strip on the cab wall
    out.append(rect(X(L - 1), Y(hw - b["seat_d"]), 1 * S, b["aisle"] * S, "#e07a5f", INK, 0.8))
    out.append(t(X(L), Y(-hw - T) + 30, "cab end ▸", 13, INK, "end", "bold"))
    out.append(t(X(-T), Y(-hw - T) + 30, "◂ tee end", 13, INK, "start", "bold"))
    # poles
    from make_hole04_people import CAST          # the 3D-printed passengers (18 Dec): their ball-height footprints
    for fid, kind, x0, x1, y0, y1, _ in CAST:
        out.append(rect(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, "#7a4fa0" if kind == "walk" else "#e07a3f", INK, 1))
        out.append(t(X((x0 + x1) / 2), Y((y0 + y1) / 2) + 4, fid, 10, "#fff", "middle", "bold"))
    for x, y in b["poles"]:
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{max(3, b["pole_d"] / 2 * S):.1f}" fill="{POLE_C}" stroke="{INK}" stroke-width="1.5"/>')
        out.append(t(X(x), Y(y) - 9, f"{x:g}", 10, INK2, "middle"))
    # tee and cup
    out.append(f'<circle cx="{X(b["tee_x"]):.1f}" cy="{Y(0):.1f}" r="{2.2 * S:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    out.append(t(X(b["tee_x"]), Y(0) + 4, "tee", 10, INK, "middle", "bold"))
    out.append(f'<circle cx="{X(b["cup_x"]):.1f}" cy="{Y(0):.1f}" r="{5.55 * S:.1f}" fill="#111" stroke="#fff" stroke-width="2"/>')
    out.append(t(X(b["cup_x"]), Y(0) + 4, "cup", 10, "#fff", "middle", "bold"))
    # one sample line: bank off a seat front
    out.append(f'<polyline points="{X(b["tee_x"]):.1f},{Y(0):.1f} {X(bank_x()):.1f},{Y(b["aisle"] / 2 - 2.2):.1f} '
               f'{X(b["cup_x"]):.1f},{Y(0):.1f}" fill="none" stroke="{EST}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    out.append(t(X(L / 2), Y(-hw - T) + 52, f"Dashed: the one bank ace, off the left seat front at about {bank_x():.0f} (mirror bounce; a real rail kicks steeper, so find it in the test). "
                 "Most players thread a gap, then putt again: par 3.", 12, EST, "middle"))
    # dims
    out.append(dim(X(-T), Y(hw + T) - 44, X(L + T), Y(hw + T) - 44, f"{L + 2 * T:g} outside, {L:g} inside", -12, INK2, size=12))
    xa = 0
    for i, m in enumerate(b["mods"]):
        out.append(dim(X(xa), Y(hw + T) - 22, X(xa + m), Y(hw + T) - 22, f"module {i + 1}: {m:g}", -10, INK3, size=11))
        xa += m
    out.append(dim(X(L + T) + 24, Y(hw), X(L + T) + 24, Y(-hw), f"{b['W']:g} inside", 16, INK2, size=12))
    out.append(dim(X(-T) - 30, Y(hw - b["seat_d"]), X(-T) - 30, Y(-hw + b["seat_d"]), f"aisle {b['aisle']:g}", 14, INK2, size=11, side=-1))
    out.append(t(X(b["cup_x"]) - 70, Y(-hw - T) + 30, f"cup {L - b['cup_x']:g} from the cab wall", 12, INK2, "end"))
    # ---------- side view ----------
    S2, base = 4.2, 760
    Z = lambda h: base - h * S2
    out.append(t(40, 560, "2. From the side (true scale): what a player sees from outside", 18, INK, weight="bold"))
    out.append(f'<line x1="{X(-10):.1f}" y1="{Z(0):.1f}" x2="{X(L + 10):.1f}" y2="{Z(0):.1f}" stroke="{INK}" stroke-width="2"/>')
    out.append(rect(X(-T), Z(b["wall_h"]), (L + 2 * T) * S, b["wall_h"] * S2, BODY_C, INK, 1.4))
    out.append(rect(X(-T), Z(b["top"]), (L + 2 * T) * S, b["top"] * S2, "#6a6f78", INK, 1))
    for x0, x1 in seat_runs():           # window band over each seat run
        if x1 - x0 > 30:
            out.append(rect(X(x0 + 4), Z(b["wall_h"] - 1.5), (x1 - x0 - 8) * S, 8 * S2, "#9fc3e0", INK2, 0.8))
    for d in b["doors"]:
        out.append(rect(X(d - b["door_w"] / 2), Z(b["wall_h"] - 1), b["door_w"] * S, (b["wall"] - 1) * S2, "#e6e8eb", INK2, 0.8))
        out.append(f'<line x1="{X(d):.1f}" y1="{Z(b["wall_h"] - 1):.1f}" x2="{X(d):.1f}" y2="{Z(b["top"]):.1f}" stroke="{INK2}"/>')
    for xb in (45, 120, 240, 315):       # bogies printed on the bottom band
        for dx in (-8, 8):
            out.append(f'<circle cx="{X(xb + dx):.1f}" cy="{Z(3.5):.1f}" r="{3.2 * S2:.1f}" fill="#33363c" stroke="#111"/>')
    out.append(t(X(L / 2), Z(b["top"]) + 24, "bottom 10: printed wheels and running gear (the hidden deck)", 12, "#ffffff", "middle"))
    out.append(t(X(L / 2), Z(b["wall_h"]) - 10, "outer walls: printed car body, windows and doors (made-up line, no real logos)", 12, INK2, "middle"))
    for h_, lab in ((b["top"], f"car floor {b['top']:g}"), (b["top"] + b["seat_h"], f"seat tops {b['top'] + b['seat_h']:g}"),
                    (b["wall_h"], f"wall tops {b['wall_h']:g} ({b['wall']:g} above the car floor)")):
        out.append(t(X(L + T) + 14, Z(h_) + 4, lab, 12, INK2))
    # ---------- notes ----------
    ny = 830
    out.append(t(40, ny, "3. How it plays and how it's built", 18, INK, weight="bold"))
    used, nsh = areas()
    sheets = pack()
    ck = checks()
    notes = [
        f"Play: tee on the centre line {b['tee_x']:g} from the tee wall; cup on the centre line by the cab. Poles on the centre line at 75 and 290 block the straight putt;",
        "   the four between sit 9 off the centre (110, 165 and 250 right, 200 left): thread the gaps, or try the bank ace off the left seats. Stand along either long side.",
        f"Reach: a 70° putter shaft clears a {b['wall']:g} wall when the ball is {b['shaft_min']:.1f} or more inside it. A ball against a seat front or door board is 11 in: fine.",
        "   No touching rule (team, 17 Dec): a ball against a pole or an end wall is played as it lies.",
        "Gaps (all well over a ball): " + "; ".join(ck[:3]) + ";",
        "   " + "; ".join(ck[3:6]) + ". " + ck[6] + ".",
        f"Modules: three boxes, {b['mods'][0] + T:g}, {b['mods'][1]:g} and {b['mods'][2] + T:g} long × {b['W'] + 2 * T:g} wide × {b['wall_h']:g} tall. Joints fall in doorways, so no seat crosses one.",
        "   Bolt the modules through the touching ribs (2 × M8 each joint) and clip the wall tops together (one M8 or a hook-and-eye near the top of each wall joint).",
        "   Level them with shims; the floor vinyl is cut at each joint: press the edges flat, no step.",
        f"Decks: 12 mm top on ribs {b['rib_h']:g} tall between the side walls; the walls stand on the room floor. Glue and screw (pre-drill, 30 mm screws).",
        f"Seats: boxes of 12 mm (top {b['seat_d']:g} deep, front and back boards), {b['seat_h']:g} tall: the fronts are the rails. Screw down through the deck from below,",
        "   and the back boards to the wall every 15 (the seats brace the low walls). Door boards (yellow) run the rail across every door: no pockets. Printed seat covers on top.",
        f"Poles: {len(b['poles'])} × 20 mm aluminium tube, {b['wall_h']:g} long, standing on the room floor through a 20 mm hole in the deck and a 5-layer foot block (6 tall)",
        "   glued and screwed under it: 7.2 of grip. Push-fit, so they come out for transport. Printed base flange (3 mm or less, chamfered) and cap.",
        f"Cup: {b['cup_pipe']} cm of 110 mm uPVC glued into the 111 mm hole, top flush with the deck, a 10.5 ply square (CD) glued across its bottom end, {b['cup_pad']:g} foam inside: {b['cup_pipe'] - b['cup_pad']:.1f} deep.",
        "   It ends 0.2 off the room floor, so measure first; it travels with module 3. A 1 cm foam or rubber strip, 5 tall, along the cab wall (red) stops overhits bouncing back.",
        "Print (vinyl, matte laminate; course rule): car floor (anti-slip floor-graphic laminate), outer walls, inner walls above the seats, both ends.",
        "   About 8 m² in all (estimate). Sand and seal the plywood first; wrap or paint the edges. The floor plays fast: test the pace and the roll on an offcut.",
    ]
    for i, n_ in enumerate(notes):
        out.append(t(40, ny + 30 + i * 22, n_, 13.5, INK2))
    out.append(t(40, ny + 30 + len(notes) * 22 + 24,
                 f"Plywood: {len(sheets)} sheets of 12 mm (S${len(sheets) * PRICES['12']:.2f}); the parts use {nsh:.2f} sheets' worth. "
                 "Cutting: for-the-carpenter/hole-04-cutting.png.", 14, INK, weight="bold"))
    # ---------- end-on cross-section with a player ----------
    S3, gx, gy = 2.4, 1510, 1330          # px per cm; x of the car's centre line; y of the room floor
    XS = lambda y: gx + y * S3            # y across the car (cm), + to the right here
    ZS = lambda h: gy - h * S3
    out.append(t(1180, 850, "4. End-on: a 170 cm player putting (true scale)", 18, INK, weight="bold"))
    out.append(f'<line x1="{XS(-hw - 110):.1f}" y1="{gy}" x2="{XS(hw + 40):.1f}" y2="{gy}" stroke="{INK}" stroke-width="2"/>')
    for s_ in (-1, 1):                    # walls
        out.append(rect(XS(s_ * hw - (T if s_ < 0 else 0)), ZS(b["wall_h"]), T * S3, b["wall_h"] * S3, BODY_C, INK, 1))
    out.append(rect(XS(-hw), ZS(b["top"]), b["W"] * S3, T * S3, FLOOR_C, INK, 1))
    out.append(rect(XS(-hw), ZS(b["top"] - T), b["W"] * S3, (b["top"] - T) * S3, "#efe3cd", INK3, 0.6))
    for s_ in (-1, 1):                    # seats
        x0 = s_ * hw if s_ < 0 else hw - b["seat_d"]
        out.append(rect(XS(x0), ZS(b["top"] + b["seat_h"]), b["seat_d"] * S3, b["seat_h"] * S3, SEAT_C, INK, 1))
    out.append(rect(XS(9 - 1), ZS(b["wall_h"]), 2 * S3, b["wall"] * S3, POLE_C, INK, 1))     # a pole, 9 off centre
    bx = -hw + b["seat_d"] + 2.135                  # ball against the near seat front
    out.append(f'<circle cx="{XS(bx):.1f}" cy="{ZS(b["top"] + 2.135):.1f}" r="{2.135 * S3:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    # player: hands at 80, shaft at 70° to the ball
    hx = bx - (80 - b["top"] - 2) / 2.75
    out.append(f'<line x1="{XS(bx - 3):.1f}" y1="{ZS(b["top"] + 1):.1f}" x2="{XS(hx):.1f}" y2="{ZS(80):.1f}" stroke="#333" stroke-width="3"/>')
    fx, sh, hd = hx - 22, (hx - 8, 140), (hx - 4, 158)
    P = lambda x, h: f"{XS(x):.1f},{ZS(h):.1f}"
    for a_, e_ in (((fx - 8, 0), (fx - 2, 85)), ((fx + 8, 0), (fx + 2, 85)), ((fx, 85), sh), (sh, (hx, 80))):
        out.append(f'<line x1="{XS(a_[0]):.1f}" y1="{ZS(a_[1]):.1f}" x2="{XS(e_[0]):.1f}" y2="{ZS(e_[1]):.1f}" stroke="#555" stroke-width="4" stroke-linecap="round"/>')
    out.append(f'<circle cx="{XS(hd[0]):.1f}" cy="{ZS(hd[1]):.1f}" r="{11 * S3:.1f}" fill="none" stroke="#555" stroke-width="3"/>')
    # dims
    out.append(dim(XS(hw + T) + 18, ZS(0), XS(hw + T) + 18, ZS(b["wall_h"]), f"{b['wall_h']:g}", 12, INK2, size=11))
    out.append(dim(XS(hw + T) + 52, ZS(b["top"]), XS(hw + T) + 52, ZS(b["wall_h"]), f"{b['wall']:g}", 12, INK2, size=11))
    out.append(dim(XS(-hw), ZS(b["wall_h"]) - 16, XS(hw), ZS(b["wall_h"]) - 16, f"{b['W']:g}", -10, INK2, size=11))
    out.append(dim(XS(-hw + b["seat_d"]), ZS(b["top"] + b["seat_h"]) - 8, XS(hw - b["seat_d"]), ZS(b["top"] + b["seat_h"]) - 8, f"aisle {b['aisle']:g}", -9, INK3, size=10))
    out.append(dim(XS(-hw - 110) + 6, ZS(0), XS(-hw - 110) + 6, ZS(170), "170", 12, INK3, size=11, side=-1))
    out.append(t(XS(-hw - 100), ZS(80) + 4, "hands ≈ 80", 11, INK3))
    out.append(t(XS(bx) - 20, gy + 20, "ball against the seat: 11 in from the wall", 11, INK2))
    out.append(t(XS(9), ZS(b["wall_h"]) - 6, "pole", 11, INK2, "middle"))
    out.append(t(40, Hd - 20, "Claude's drawing from the round 2 answers, reviewed, OK'd 17 Dec. Heights above the room floor.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 4: plan and build", out), Wd, Hd


def cutting_sheet():
    sheets = pack()
    sc = 3.0
    Wd = int(40 + 244 * sc + 60 + 760)
    Hd = int(190 + max(len(sheets) * (122 * sc + 52), 620) + 60)
    n = len(sheets)
    b = [t(40, 56, "Hole 4, the Subway Car: cutting diagram and parts (cm)", 30, INK, weight="bold"),
         t(40, 90, f"{n} sheets of 12 mm plywood, 122 × 244 (S${n * PRICES['12']:.2f} at Sing Mah Hup Kee's prices). "
                   f"Saw allowance {B['kerf']} between parts.", 16, INK2),
         t(40, 114, "Settled 17 Dec: cut it. Every part is a rectangle. At home: the cup hole and the 6 pole holes (20 mm).", 16, EST)]
    cols = {"F": "#e4e7ea", "W": "#d9e6f2", "E": "#d9e6f2", "R": "#efe3cd", "S": "#dbe5f5", "P": "#f2e6d9", "D": "#f6e3a8"}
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
    for h_, dx in (("ID", 0), ("Part", 40), ("Size", 250), ("Qty", 360), ("Note", 400)):
        b.append(t(tx + dx, ty, h_, 13, INK3, weight="bold"))
    ty += 6
    for pid, name, L, Wd_, q, note in parts():
        ty += 20
        b.append(t(tx, ty, pid, 13, INK, weight="bold"))
        b.append(t(tx + 40, ty, name, 13, INK))
        b.append(t(tx + 250, ty, f"{L:g} × {Wd_:g}", 13, INK2))
        b.append(t(tx + 360, ty, f"{q}", 13, INK2))
        b.append(t(tx + 400, ty, note, 12, INK3))
    ty += 40
    b.append(t(tx, ty, "Also needed (not plywood)", 15, INK, weight="bold"))
    hw = ["8.6 cm of 110 mm uPVC (cup sleeve), the ply square CD and 2.2 cm foam; 111 mm hole saw (shared)",
          f"{len(B['poles'])} × 20 mm aluminium tube, {B['wall_h']:g} long; 20 mm spade or Forstner bit",
          "1 cm foam or rubber strip, 42 × 5, for the cab wall",
          "Printed vinyl, matte laminate, ≈ 8 m² (floor with anti-slip laminate): price not checked",
          "3D prints: seat covers ≈ 15–20 h, pole flanges and caps ≈ 2 h (estimates)",
          "8 × M8 bolts, washers, wing nuts (4 at the ribs, 4 at the wall tops); 30 mm screws, PVA glue",
          "Non-slip underlay under the modules"]
    for i, h_ in enumerate(hw):
        b.append(t(tx, ty + 22 + i * 19, h_, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 4 cutting", b), Wd, Hd


cut_sheets = cutting_sheet


if __name__ == "__main__":
    used, nsh = areas()
    sheets = pack()
    print(f"parts: {used / 1e4:.2f} m² = {nsh:.2f} sheets; packed onto {len(sheets)} sheets")
    for i, s in enumerate(sheets):
        print(f"  sheet {i + 1}: " + ", ".join(p[0] for p in s))
    print("seat runs:", seat_runs())
    for c in checks():
        print(" ", c)
    svg, w, h = plan_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "04-subway-car", "plan"))
    svg, w, h = cutting_sheet()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "hole-04-cutting"))
