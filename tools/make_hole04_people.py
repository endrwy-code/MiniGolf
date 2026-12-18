#!/usr/bin/env python3
"""Hole 4, the Subway Car, round 4 PROPOSAL (18 Dec, not decided): 3D-printed passengers as obstacles.

The team member (18 Dec): the six 20 mm poles are too thin, so the hole is too easy. Add printed people: sitting,
holding a pole, walking, standing. Claude's proposal: seven figures at about 1:5, placed so every gate is either
closed or 11 cm or more (2.5 balls), never a ball-trapping 3-9 cm slot.

Usage:  python3 tools/make_hole04_people.py
Writes: holes/04-subway-car/people-proposal.svg and .png

Coordinates as in make_hole04_build.py: x along the car from the tee-end wall, y across, 0 on the centre line,
+ to the LEFT looking from the tee. Footprints are what a ball meets (the bottom 4.3 cm): feet, legs, bags.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import INK, INK2, INK3, EST, t, render, wrap_svg  # noqa: E402
from make_hole04_build import B, seat_runs, FLOOR_C, SEAT_C, POLE_C, CAB_C  # noqa: E402

BALL = 4.27
HALF = B["aisle"] / 2          # 21: seat fronts and door boards
PERSON_C, BAG_C = "#e07a3f", "#7a4fa0"

# (id, kind, x0, x1, y0, y1, label). Ball-height footprint in cm. Standing riders touch their pole (no gap).
CAST = [
    ("R1", "stand", 72, 79, -9, -1, "holds pole 75"),
    ("S1", "sit",   70, 80, 13, 21, "seated, knees out"),
    ("R2", "stand", 107, 114, -8, 0, "holds pole 110"),
    ("W1", "walk",  133, 145, -3, 7, "walks, wheelie case"),
    ("S2", "sit",   158, 172, -21, -12, "manspreader"),
    ("R3", "stand", 197, 204, 0, 8, "holds pole 200"),
    ("D1", "stand", 245, 255, 13, 21, "stands in the doorway, bag at feet"),
]
HOURS = {"stand": (4, 6), "sit": (3, 4), "walk": (5, 7)}   # Claude's estimate, 0.6 mm nozzle, PETG, 3 walls


def blocks_at(x):
    """Solid y-intervals across the aisle at station x: poles and figures."""
    out = []
    for px, py in B["poles"]:
        if abs(x - px) <= B["pole_d"] / 2:
            out.append((py - B["pole_d"] / 2, py + B["pole_d"] / 2))
    for _, _, x0, x1, y0, y1, _ in CAST:
        if x0 <= x <= x1:
            out.append((y0, y1))
    return sorted(out)


def gaps_at(x):
    """Free widths across the aisle at x (merging touching blocks)."""
    edges, y = [], -HALF
    for a, b in blocks_at(x):
        if a > y:
            edges.append(round(a - y, 1))
        y = max(y, b)
    if HALF > y:
        edges.append(round(HALF - y, 1))
    return edges


def gate_report():
    rows, prev = [], None
    for x in range(int(B["tee_x"]), int(B["cup_x"])):
        g = tuple(gaps_at(x + 0.5))
        if len(blocks_at(x + 0.5)) and g != prev:
            rows.append((x, g))
        prev = g
    return rows


def sheet():
    S, OX, OY = 3.0, 70, 150                  # px per cm; car's inside top-left
    W, H = int(OX + B["L"] * S + 60), int(OY + B["W"] * S + 360)
    X = lambda x: OX + x * S
    Y = lambda y: OY + (B["W"] / 2 - y) * S   # + y (left of the tee) drawn at the top
    body = [t(30, 40, "Hole 4 Subway Car: passengers as obstacles (round 4 PROPOSAL, 18 Dec, not decided)", 22, INK, weight="bold"),
            t(30, 66, "Seen from above, tee on the left. Orange: what the ball meets (feet, legs, case), the size a ball sees. "
                      "Dashed: the figure above, seen from the top.", 14, INK2),
            t(30, 86, "Every gap is closed or 11 cm or more (a ball is 4.3). Positions are a starting point: try them with "
                      "cans or boxes in the play test, then screw the figures down.", 14, INK2)]
    body.append(f'<rect x="{X(0)}" y="{Y(B["W"]/2)}" width="{B["L"]*S}" height="{B["W"]*S}" fill="{FLOOR_C}" stroke="{INK}" stroke-width="2"/>')
    for sg in (1, -1):
        for x0, x1 in seat_runs():
            y0 = sg * HALF if sg > 0 else -B["W"] / 2
            body.append(f'<rect x="{X(x0)}" y="{Y(y0 + B["seat_d"]) if sg < 0 else Y(B["W"]/2)}" width="{(x1-x0)*S}" '
                        f'height="{B["seat_d"]*S}" fill="{SEAT_C}" opacity="0.85"/>')
        for d in B["doors"]:
            yy = Y(B["W"] / 2) if sg > 0 else Y(-HALF)
            body.append(f'<rect x="{X(d - B["door_w"]/2)}" y="{yy}" width="{B["door_w"]*S}" height="{B["seat_d"]*S}" fill="#d9c35a" opacity="0.7"/>')
    body.append(f'<rect x="{X(B["L"]-22)}" y="{Y(B["W"]/2)}" width="{22*S}" height="{B["W"]*S}" fill="none" stroke="{CAB_C}" stroke-dasharray="6 4"/>')
    # figures seen from above (head-and-shoulders outlines), then their ball-height footprints
    for fid, kind, x0, x1, y0, y1, label in CAST:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if kind == "sit":     # torso sits on the seat behind the knees
            ty = 21 + 4.5 if y0 > 0 else -21 - 4.5
            body.append(f'<ellipse cx="{X(cx)}" cy="{Y(ty)}" rx="{6*S}" ry="{4.5*S}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>')
            body.append(f'<circle cx="{X(cx)}" cy="{Y(ty)}" r="{2.3*S}" fill="#f2d4b8" stroke="{INK}"/>')
        else:
            body.append(f'<ellipse cx="{X(cx)}" cy="{Y(cy)}" rx="{4*S}" ry="{7*S}" fill="none" stroke="{INK}" stroke-dasharray="5 3"/>')
            body.append(f'<circle cx="{X(cx)}" cy="{Y(cy)}" r="{2.3*S}" fill="#f2d4b8" stroke="{INK}"/>')
        fill = BAG_C if kind == "walk" else PERSON_C
        body.append(f'<rect x="{X(x0)}" y="{Y(y1)}" width="{(x1-x0)*S}" height="{(y1-y0)*S}" fill="{fill}" opacity="0.75" stroke="{INK}"/>')
        ly = Y(y1) - 8 if cy > 0 else Y(y0) + 18
        body.append(t(X(cx), ly, fid, 13, INK, "middle", "bold"))
    for px, py in B["poles"]:
        body.append(f'<circle cx="{X(px)}" cy="{Y(py)}" r="{B["pole_d"]/2*S + 1}" fill="{POLE_C}" stroke="{INK}" stroke-width="1.5"/>')
    tx, cxp = B["tee_x"], B["cup_x"]
    body.append(f'<circle cx="{X(tx)}" cy="{Y(0)}" r="{BALL/2*S}" fill="#fff" stroke="{INK}"/>')
    body.append(t(X(tx), Y(0) + 26, "tee", 12, INK, "middle"))
    body.append(f'<circle cx="{X(cxp)}" cy="{Y(0)}" r="{5.4*S}" fill="#222"/>')
    body.append(t(X(cxp), Y(0) + 32, "cup", 12, INK, "middle"))
    for x in (0, 75, 110, 165, 200, 250, 290, 360):
        body.append(t(X(x), Y(-B["W"]/2) + 18, f"{x}", 11, INK3, "middle"))
    # the cast table and the gates
    y = Y(-B["W"]/2) + 56
    body.append(t(30, y, "The cast (about 1:5; heights above the car floor)", 15, INK, weight="bold"))
    lines = [
        "R1, R2, R3: standing riders, 30 tall (34 would be true 1:5, but the printer stops at 32.5), one hand clipped round a pole",
        "D1: stands in the doorway against the door board, a bag at their feet (30 tall)",
        "S1, S2: seated on the seat tops, about 22 tall, legs solid to the floor and touching the seat front (no pocket)",
        "W1: walking down the aisle with a wheelie case beside them; the case is the obstacle (10 × 4 × 13)",
        f"Printing: 4 × {HOURS['stand'][0]}–{HOURS['stand'][1]} h + 2 × {HOURS['sit'][0]}–{HOURS['sit'][1]} h + "
        f"{HOURS['walk'][0]}–{HOURS['walk'][1]} h ≈ {4*HOURS['stand'][0]+2*HOURS['sit'][0]+HOURS['walk'][0]}–"
        f"{4*HOURS['stand'][1]+2*HOURS['sit'][1]+HOURS['walk'][1]} printer-hours (estimate: low detail, PETG, 0.6 mm nozzle, 3 walls)",
        "Fixing: two M4 screws up through the car floor into printed inserts in the feet; standing riders also clip to their pole",
    ]
    for i, s in enumerate(lines):
        body.append(t(40, y + 24 + i * 21, "• " + s, 13, INK2))
    y += 24 + len(lines) * 21 + 20
    body.append(t(30, y, "Gaps across the aisle where something stands (cm; the aisle is 42)", 15, INK, weight="bold"))
    rows = gate_report()
    for i, (x, g) in enumerate(rows):
        c, r = i % 4, i // 4
        body.append(t(40 + c * 270, y + 24 + r * 20, f"at {x}: " + " + ".join(f"{v:g}" for v in g), 13, INK2))
    return wrap_svg(W, H, "Hole 4 passengers proposal", body), W, H


def check():
    bad = []
    for x, g in gate_report():
        for v in g:
            if 2.5 < v < 10.5:
                bad.append((x, v))
    return bad


if __name__ == "__main__":
    b = check()
    for x, g in gate_report():
        print(f"x={x}: gaps {g}")
    print("ball-trap slots (2.5-10.5 cm):", b or "none")
    svg, w, h = sheet()
    base = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "holes", "04-subway-car", "people-proposal")
    render(svg, w, h, base)
    print("wrote", base + ".png")
