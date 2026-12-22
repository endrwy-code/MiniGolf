#!/usr/bin/env python3
"""Draw hole 3 (Loop), round 3: plywood taxis standing across the road (team member, 17 Dec).

Usage:  python3 tools/make_hole03_sheet.py
Writes: holes/03-loop/plan.svg and .png (from above, and the loop from the side),
        for-the-carpenter/hole-03-cutting.svg and .png (plywood cutting diagram, cm)

Every size lives in the H3 table below, in cm, and must match holes/03-loop/working-sheet.md section 2.
Decided by the team member: a street, painted wood, a solid-colour PETG loop ≈ 42, the lane 61 x 332, medium; taxis cut from
plywood, standing across the road ("maybe": round 3).
Settled by the team member on 17 Dec: the whole design as drawn, with two long modules (the seam under the loop).
Reuses the drawing helpers in make_yard_sheets.py. PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import (ROOT, INK, INK2, INK3, WOOD, EST, KERF, PRICES, t, dim, render, wrap_svg)  # noqa: E402

ROAD, ROAD_D, LINE_Y, PRINT, FOAM, NO, ROUTE = "#5b6068", "#3f444b", "#f2c230", "#d64541", "#f08a5d", "#c0392b", "#2f6fa8"
TAXI = "#f6c510"

# a = along the lane from the inside face of the tee-end rail; c = across, 0 on the centre line, + to the right from the tee
H3 = {
    "base_w": (122 - KERF) / 2,   # a sheet ripped down the middle: 60.85; the lane is 58.45 inside, rails on top
    "rail_t": 1.2, "rail_h": 10, "deck_h": 10,   # 10 cm deck like holes 1 and 2 (12 mm top on 8.8 ribs), for the cup
    "lane_l": 330.0,         # inside
    "tee_a": 30,
    "funnel_a": (105, 150),  # the funnel narrows the lane to the loop's mouth
    "loop_a": 150,           # the loop's entry
    "loop_d": 42.3,          # across the track floor: slide 6's "133" read as the length of the strip (133 / pi)
    "track_w": 11.0,         # slide 6: "11"
    "lip_h": 2.0,            # slide 6: "2", read as the lip on each side of the track
    "shift": 13.0,           # the track comes out this far to the side of where it went in (track + lips)
    "cup_a": 312, "cup_c": 17, "cup_d": 10.8,
    "joint_a": 172,          # the one module joint, under the loop's base plate
    # taxis: side profiles cut from two layers of 12 mm plywood (2.4 thick), 30 long x 10 tall, standing ACROSS the road,
    # each touching one rail: (name, a of its centre, which rail). T1's tee-side face carries felt: it's the brake.
    "taxi_l": 30.0, "taxi_w": 2.4, "taxi_h": 10.0,
    "taxis": [("T1", 245, "right"), ("T2", 295, "left")],
    "foam": 6,               # pool-noodle bumper on the end rail
    "ball_d": 4.27,
}
h = H3
h["lane_w"] = h["base_w"] - 2 * h["rail_t"]
h["base_l"] = h["lane_l"] + 2 * h["rail_t"]
h["entry_c"] = -h["shift"] / 2
h["exit_c"] = h["shift"] / 2
h["loop_len"] = h["loop_d"] + 2           # along the lane: the loop plus its walls (the slide's base: 44)


def loop_speed(d_cm):
    """Least speed into a loop (m/s) for a rolling ball, before losses: v^2 = 27/7 g (R - r)."""
    return math.sqrt(27 / 7 * 9.81 * (d_cm / 2 - h["ball_d"] / 2) / 100)


def top_view(x0, y0, s):
    L, W, rt = h["lane_l"], h["lane_w"], h["rail_t"]
    X = lambda a: x0 + a * s
    Y = lambda c: y0 + (c + W / 2) * s
    o = []
    band = 25
    for c0 in (-W / 2 - rt - band, W / 2 + rt):
        o.append(f'<rect x="{X(0):.1f}" y="{Y(c0):.1f}" width="{L*s:.1f}" height="{band*s:.1f}" fill="#f1f3f6"/>')
    o.append(t(X(L / 2), Y(-W / 2 - rt - band / 2) + 5, "players stand here, outside the rail", 13, INK3, "middle"))
    o.append(t(X(L / 2), Y(W / 2 + rt + band) - 10, "players stand here, outside the rail", 13, INK3, "middle"))
    o.append(f'<rect x="{X(-rt):.1f}" y="{Y(-W/2-rt):.1f}" width="{(L+2*rt)*s:.1f}" height="{(W+2*rt)*s:.1f}" fill="{WOOD}"/>')
    o.append(f'<rect x="{X(0):.1f}" y="{Y(-W/2):.1f}" width="{L*s:.1f}" height="{W*s:.1f}" fill="{ROAD}"/>')
    # road markings (paint): a crosswalk at the tee, a dashed centre line to the funnel and on after the loop
    for i in range(6):
        cy = -W / 2 + 3 + i * 9.4
        o.append(f'<rect x="{X(4):.1f}" y="{Y(cy):.1f}" width="{14*s:.1f}" height="{5*s:.1f}" fill="#ffffff" opacity="0.8"/>')
    o.append(t(X(11), Y(-W / 2) - 6, "crosswalk", 11, INK3, "middle"))
    o.append(f'<line x1="{X(45):.1f}" y1="{Y(0):.1f}" x2="{X(h["funnel_a"][0]-5):.1f}" y2="{Y(0):.1f}" stroke="{LINE_Y}" stroke-width="2.5" stroke-dasharray="12 10"/>')
    o.append(f'<line x1="{X(200):.1f}" y1="{Y(0):.1f}" x2="{X(L-10):.1f}" y2="{Y(0):.1f}" stroke="{LINE_Y}" stroke-width="2.5" stroke-dasharray="12 10" opacity="0.7"/>')
    ja = h["joint_a"]
    o.append(f'<line x1="{X(ja):.1f}" y1="{Y(-W/2):.1f}" x2="{X(ja):.1f}" y2="{Y(W/2):.1f}" stroke="#ffffff" stroke-opacity="0.6" stroke-dasharray="3 5"/>')
    # taxis
    for (nm, ca, side) in h["taxis"]:
        l, w = h["taxi_l"], h["taxi_w"]
        cc, ang = (W / 2 - l / 2 if side == "right" else -W / 2 + l / 2), 90
        o.append(f'<g transform="translate({X(ca):.1f},{Y(cc):.1f}) rotate({ang})">'
                 f'<rect x="{-l/2*s:.1f}" y="{-w/2*s:.1f}" width="{l*s:.1f}" height="{w*s:.1f}" rx="{2.5*s:.1f}" fill="{TAXI}" stroke="#8a6d00" stroke-width="1.5"/>'
                 f'<rect x="{-l/2*s+0.22*l*s:.1f}" y="{-w/2*s+1.3*s:.1f}" width="{0.45*l*s:.1f}" height="{(w-2.6)*s:.1f}" rx="{1.5*s:.1f}" fill="#2b2f36" opacity="0.75"/>'
                 f'<rect x="{-1.6*s:.1f}" y="{-1.8*s:.1f}" width="{3.2*s:.1f}" height="{3.6*s:.1f}" fill="#fff6c8" stroke="#8a6d00"/>'
                 f'</g>')
        o.append(t(X(ca) + 14, Y(cc) + 5, nm, 14, "#fff", "start", "bold"))
        if nm == "T1":
            o.append(f'<rect x="{X(ca-w/2-0.8):.1f}" y="{Y(cc-l/2):.1f}" width="{0.8*s:.1f}" height="{l*s:.1f}" fill="{FOAM}"/>')
            o.append(t(X(ca) - 6, Y(W / 2) + 16 + 4, "felt face: the brake", 11, INK2, "end"))
    # funnel walls
    f0, f1 = h["funnel_a"]
    mouth = h["track_w"] + 2 * 0.4
    for side in (-1, 1):
        cw = h["entry_c"] + side * mouth / 2
        o.append(f'<line x1="{X(f0):.1f}" y1="{Y(side*W/2):.1f}" x2="{X(f1):.1f}" y2="{Y(cw):.1f}" stroke="{WOOD}" stroke-width="{1.2*s+2:.1f}" stroke-linecap="round"/>')
    o.append(t(X(f0) - 4, Y(-W / 2) - 6, "funnel", 11, INK3, "start"))
    # the loop: entry track, the circle seen from above (a band), exit track
    la, ll = h["loop_a"], h["loop_len"]
    o.append(f'<rect x="{X(la):.1f}" y="{Y(-mouth/2-h["shift"]/2):.1f}" width="{ll*s:.1f}" height="{(mouth+h["shift"])*s:.1f}" fill="{PRINT}" stroke="{INK2}" stroke-width="1.5"/>')
    o.append(f'<line x1="{X(la):.1f}" y1="{Y(h["entry_c"]):.1f}" x2="{X(la+ll):.1f}" y2="{Y(h["exit_c"]):.1f}" stroke="{INK3}" stroke-dasharray="4 3"/>')
    o.append(t(X(la + ll / 2), Y(-W / 2) - 6, "THE LOOP (3D printed, one solid colour)", 12, INK, "middle", "bold"))
    # foam bumper on the end rail
    o.append(f'<rect x="{X(L-h["foam"]):.1f}" y="{Y(-W/2):.1f}" width="{h["foam"]*s:.1f}" height="{W*s:.1f}" rx="6" fill="{FOAM}"/>')
    o.append(t(X(L) + 14, Y(0) + 4, "foam bumper", 11, INK2, "start"))
    # tee and cup
    o.append(f'<rect x="{X(h["tee_a"])-12:.1f}" y="{Y(0)-12:.1f}" width="24" height="24" rx="4" fill="#3d8a33" stroke="#fff" stroke-width="1.5"/>')
    o.append(t(X(h["tee_a"]), Y(0) + 32, "tee", 13, INK, "middle", "bold"))
    o.append(f'<circle cx="{X(h["cup_a"]):.1f}" cy="{Y(h["cup_c"]):.1f}" r="{h["cup_d"]/2*s:.1f}" fill="#11151a" stroke="#fff" stroke-width="1.5"/>')
    o.append(t(X(h["cup_a"]) + 30, Y(h["cup_c"]) + 5, "cup", 13, "#fff", "start", "bold"))
    # the ball's line
    pts = [(h["tee_a"], 0), (f1, h["entry_c"])]
    o.append(f'<line x1="{X(pts[0][0]):.1f}" y1="{Y(0):.1f}" x2="{X(f1):.1f}" y2="{Y(h["entry_c"]):.1f}" stroke="{ROUTE}" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/>')
    o.append(f'<line x1="{X(la+ll):.1f}" y1="{Y(h["exit_c"]):.1f}" x2="{X(h["taxis"][0][1]-2):.1f}" y2="{Y(h["exit_c"]):.1f}" stroke="{ROUTE}" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/>')
    rx_, ry_ = h["taxis"][0][1] - 32, h["exit_c"]
    o.append(f'<circle cx="{X(rx_):.1f}" cy="{Y(ry_):.1f}" r="{h["ball_d"]/2*s+1:.1f}" fill="#fff" stroke="{ROUTE}" stroke-width="1.5"/>')
    o.append(t(X(rx_), Y(ry_) - 14, "stops ≈ 30 short of T1", 11, "#fff", "middle"))
    # second putt: round T2's near end into the cup
    g = (268, -13)                                   # where putt 2 stops, in the gap between the taxis
    o.append(f'<polyline points="{X(rx_):.1f},{Y(ry_):.1f} {X(g[0]):.1f},{Y(g[1]):.1f} {X(h["cup_a"]):.1f},{Y(h["cup_c"]):.1f}" fill="none" stroke="#8e44ad" stroke-width="2.2" stroke-dasharray="6 4"/>')
    o.append(f'<circle cx="{X(g[0]):.1f}" cy="{Y(g[1]):.1f}" r="{h["ball_d"]/2*s+1:.1f}" fill="#fff" stroke="#8e44ad" stroke-width="1.5"/>')
    o.append(t(X(238), Y(-22) - 2, "putt 2: past T1, into the gap", 11, "#e7d3f2", "middle", "bold"))
    o.append(t(X(281), Y(10), "putt 3: past T2", 11, "#e7d3f2", "middle", "bold"))
    # dimensions
    o.append(dim(X(-rt), Y(W / 2 + rt) + 32 * s, X(L + rt), Y(W / 2 + rt) + 32 * s,
                 f"≈ {h['base_l']:.0f} outside ({L:.0f} inside)", 14, EST))
    o.append(dim(X(L + rt) + 110, Y(-W / 2 - rt), X(L + rt) + 110, Y(W / 2 + rt), f"{h['base_w']:.0f} outside ({W:.1f} inside)", 16, EST, side=-1))
    marks = [("tee", h["tee_a"]), ("funnel", f0), ("loop", la), ("", la + ll), ("T1", 245), ("T2", 295), ("cup", h["cup_a"]), ("", L)]  # noqa
    for (n1, a1), (n2, a2) in zip(marks, marks[1:]):
        o.append(dim(X(a1), Y(W / 2 + rt) + 12 * s, X(a2), Y(W / 2 + rt) + 12 * s, f"{a2-a1:.0f}", 12, INK2, size=11))
    o.append(dim(X(0), Y(W / 2 + rt) + 12 * s, X(h["tee_a"]), Y(W / 2 + rt) + 12 * s, f"{h['tee_a']}", 12, INK2, size=11))
    o.append(t(X(-rt) - 10, Y(0) - 4, "TEE END", 13, INK2, "end", "bold"))
    return o


def side_view(x0, ybase, s):
    """The loop seen from the side: lane surface, the loop, the speeds."""
    D = h["loop_d"]
    R = D / 2
    o = []
    top = ybase - h["deck_h"] * s
    span = (D + 160) * s
    o.append(f'<rect x="{x0:.1f}" y="{top:.1f}" width="{span:.1f}" height="{h["deck_h"]*s:.1f}" fill="#f3e3c6" stroke="{WOOD}"/>')
    o.append(f'<line x1="{x0:.1f}" y1="{top:.1f}" x2="{x0+span:.1f}" y2="{top:.1f}" stroke="{ROAD_D}" stroke-width="4"/>')
    o.append(t(x0 + 10, top + h["deck_h"] * s / 2 + 4, "10 cm deck (as holes 1 and 2), its top painted as road", 11, INK3, "start"))
    cx = x0 + 80 * s + R * s
    cy = top - R * s
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R*s:.1f}" fill="none" stroke="{INK2}" stroke-width="{1.6*s:.1f}"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{(R+0.8)*s:.1f}" fill="none" stroke="#c7ced8" stroke-width="{0.6*s:.1f}"/>')
    # entry and exit run along the surface into the bottom of the loop
    o.append(f'<path d="M{cx-60*s:.1f},{top-0.8*s:.1f} L{cx:.1f},{top-0.8*s:.1f}" stroke="{INK2}" stroke-width="{1.6*s:.1f}"/>')
    br = h["ball_d"] / 2 * s
    for ang, lab in ((200, ""), (90, ""), (330, "")):
        a = math.radians(ang)
        bx, by = cx + (R - h["ball_d"] / 2) * s * math.cos(a), cy - (R - h["ball_d"] / 2) * s * math.sin(a)
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br:.1f}" fill="#fff" stroke="{ROUTE}" stroke-width="1.5"/>')
    o.append(f'<path d="M{cx-55*s:.1f},{top-br-14:.1f} L{cx-20*s:.1f},{top-br-14:.1f}" stroke="{ROUTE}" stroke-width="2" marker-end="url(#ar)"/>')
    o.append('<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="' + ROUTE + '"/></marker></defs>')
    o.append(dim(cx - R * s - 24, top, cx - R * s - 24, top - D * s, f"≈ {D:.0f} across", 14, EST, size=11))
    o.append(t(cx, cy + 5, "loop", 13, INK2, "middle"))
    lx = cx + R * s + 40
    v = loop_speed(D)
    lines = [
        (cy - R * s + 10, f"≈ {D:.0f} across: it prints in quarters, needs a firm (medium) putt, and stands", INK),
        (cy - R * s + 30, f"knee-high, ≈ 4× the rails. Track {h['track_w']:.0f} wide with {h['lip_h']:.0f} cm lips.", INK),
        (cy - R * s + 56, f"Least speed into it: {v:.1f} m/s (physics); plan on ≈ {v*1.2:.1f} m/s with losses.", INK),
        (cy - R * s + 76, "That's a firm putt: on carpet it would roll ≈ 8 m, on painted wood further.", INK),
        (cy - R * s + 102, f"A smaller loop is easier: ⌀ 30 needs ≈ {loop_speed(30)*1.2:.1f} m/s; ⌀ 60 needs ≈ {loop_speed(60)*1.2:.1f}.", INK2),
        (cy - R * s + 128, "Too soft: the ball drops back and rolls to the player. Play it again.", INK2),
        (cy - R * s + 148, "The loop sits in a notch over the module joint, its track floor flush with the painted road.", INK2),
        (cy - R * s + 168, "Printed in 4 quarters (each ≈ 23 × 23 × 15, inside the H2C's 30.5 × 32 bed) plus entry and exit.", INK2),
    ]
    for (yy, txt, col) in lines:
        o.append(t(lx, yy, txt, 12, col, "start"))
    return o


def sheet():
    w, H = 1650, 1290
    body = [
        t(50, 52, "Hole 3, Loop: round 3 (17 Dec): a painted New York street, a loop, and two plywood taxis across the road", 26, INK, "start", "bold"),
        t(50, 82, "Settled: street, painted wood, PETG loop ≈ 42, lane 61 × 332, medium. Claude's proposal: the taxis' places and the cup. cm.", 14, INK2),
        t(50, 104, "Taxis: side profiles in 2 × 12 mm plywood, 30 × 10, each touching one rail (no gaps that trap). The ball out of the loop always hits T1's felt face and dies; "
                   "the cup is at the very end, behind both taxis.", 14, INK2),
    ]
    body += top_view(170, 240, 4.0)
    body.append(t(50, 770, "The loop from the side (1.75× the scale of the plan above)", 17, INK, "start", "bold"))
    body += side_view(60, 1180, 7.0)
    body += [
        t(50, 1225, "How it plays: one firm, straight putt through the funnel and the loop; the ball runs into T1's felt and stops; then putt 2 past T1's end into the gap, "
                    "and putt 3 past T2's end to the cup at the far end. Par 3, medium. A 2 needs a lucky ≈ 41° bank off the left rail; no hole-in-one.", 13, INK2),
        t(50, 1255, "Details: holes/03-loop/working-sheet.md. Change a number in tools/make_hole03_sheet.py and re-run.", 13, INK3),
    ]
    return wrap_svg(w, H, "Hole 3 Loop: round 3", body), w, H


# =============================== cutting diagram =============================================
M1 = h["joint_a"] + h["rail_t"]                     # module 1 top: from the tee-end outer edge to the joint (173.2)
M2 = h["base_l"] - M1                               # module 2 top (159.2)


def cut_parts():
    """(sheet, parts): parts are (id, x, y, w, h, label) on a 244 (x) × 122 (y) sheet."""
    k, bw = KERF, h["base_w"]
    a = [("A1", 0, 0, M1, bw, "module 1 top (tee end)"),
         ("A2", 0, bw + k, M2, 122 - bw - k, "module 2 top (cup end)"),
         ("X1", M1 + k, 0, 2 * 30 + k, 2 * 10 + k, ""),
         ("–", M1 + k, 2 * 10 + 2 * k, 244 - M1 - k, bw - 2 * 10 - 2 * k, "spare"),
         ("–", M2 + k, bw + k, 244 - M2 - k, 122 - bw - k, "spare")]
    b = []
    y = 0
    for i in range(3):                                 # rib strips, 8.8: one module-1 rib + one module-2... keep strips whole
        b.append((f"B{i+1}", 0, y, M1, 8.8, "rib, module 1")); b.append(("cap", M1 + k, y, 244 - M1 - k, 8.8, f"end cap, trim to {h['lane_w']:.2f}"))
        y += 8.8 + k
    for i in range(3):
        b.append((f"B{i+4}", 0, y, M2, 8.8, "rib, module 2")); b.append(("cap/plate", M2 + k, y, 244 - M2 - k, 8.8, f"end cap {h['lane_w']:.2f} + splice plate 20"))
        y += 8.8 + k
    for i, (lab, ln) in enumerate((("side rail, module 1", M1), ("side rail, module 1", M1), ("side rail, module 2", M2), ("side rail, module 2", M2))):
        rest = f"end rail, trim to {h['lane_w']:.2f}" if ln == M1 else ("funnel wall ≈ 48" if i == 2 else "funnel wall ≈ 54")
        b.append((f"R{i+1}", 0, y, ln, 10, lab)); b.append(("–r", ln + k, y, 244 - ln - k, 10, rest))
        y += 10 + k
    b.append(("–", 0, y, 244, 122 - y, "spare: cleats for the loop base come from here"))
    return [("A", a), ("B", b)]


def cut_sheets():
    S = 3.4
    W_ = int(244 * S + 120 + 430)
    top0, gap = 150, 122 * S + 95
    H_ = int(top0 + 2 * gap + 20)
    price = PRICES["12"]
    b = [t(40, 44, "Hole 3, Loop: plywood cutting diagram (all sizes in cm)", 24, INK, weight="bold"),
         t(40, 70, f"Two 12 mm sheets (122 × 244 cm), S${2*price:.2f} at Sing Mah Hup Kee's prices. Saw cuts allow 0.3 cm. "
                   "Hatched or white = spare. Settled 17 Dec: cut it.", 14, INK2),
         t(40, 92, "The shop: rip sheet A down the middle and cross-cut the two tops; rip sheet B into six 8.8 strips and four 10 strips, "
                   "then cut each strip at the module length. The shop cuts the notch, the cup hole, the straight-line taxis and the trims (no curves, 18 Dec).", 14, INK2)]
    for si, (name, parts) in enumerate(cut_parts()):
        ox, oy = 60, top0 + si * gap
        X = lambda v: ox + v * S
        Y = lambda v: oy + v * S
        b.append(t(ox, oy - 14, f"Sheet {name}: 12 mm plywood, 122 × 244 cm (S${price:.2f} incl. GST)", 16, INK, weight="bold"))
        b.append(f'<defs><pattern id="h{si}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#e2e5eb" stroke-width="3"/></pattern></defs>')
        b.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{244*S}" height="{122*S}" fill="url(#h{si})" stroke="{INK}" stroke-width="2"/>')
        for (pid, x, y, w, hh, label) in parts:
            spare = label.startswith("spare")
            fill = "#ffffff" if spare else "#f3e3c6"
            b.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w*S:.1f}" height="{hh*S:.1f}" fill="{fill}" stroke="#8b6b3d" stroke-width="1.2"/>')
            if pid in ("A1", "A2"):
                b.append(t(X(x + w / 2), Y(y + hh / 2) - 8, pid, 18, INK, "middle", "bold"))
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 14, label, 13, INK, "middle"))
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 32, f"{w:.1f} × {hh:.1f}", 12, INK2, "middle"))
                nd = h["joint_a"] - (h["loop_a"] - 1)          # notch depth along the lane: loop start - 1 to the joint
                nw = 27
                if pid == "A1":
                    nx, ny = x + w - nd, y + (hh - nw) / 2
                else:
                    nx, ny = x, y + (hh - nw) / 2
                b.append(f'<rect x="{X(nx):.1f}" y="{Y(ny):.1f}" width="{nd*S:.1f}" height="{nw*S:.1f}" fill="#fff" stroke="#8b6b3d" stroke-dasharray="4 3"/>')
                b.append(t(X(nx + nd / 2), Y(ny + nw) + 14, f"notch {nd:.0f} × {nw}", 11, INK2, "middle"))
                if pid == "A2":
                    ca = h["cup_a"] - h["joint_a"]                # from module 2's joint edge
                    cc = h["base_w"] / 2 + h["cup_c"]             # from module 2's left edge
                    b.append(f'<circle cx="{X(x+ca):.1f}" cy="{Y(y+cc):.1f}" r="{5.55*S:.1f}" fill="#fff" stroke="#8b6b3d" stroke-dasharray="4 3"/>')
                    b.append(t(X(x + ca), Y(y + cc) - 24, "cup ⌀11.1", 11, INK2, "middle"))
            elif pid == "X1":
                for ii in range(2):
                    for jj in range(2):
                        b.append(f'<rect x="{X(x+ii*(30+KERF)):.1f}" y="{Y(y+jj*(10+KERF)):.1f}" width="{30*S:.1f}" height="{10*S:.1f}" fill="#f6c510" stroke="#8a6d00"/>')
                b.append(t(X(x + 30), Y(y) - 6, "taxi blanks 4 × (30 × 10)", 11, INK, "middle"))
            elif w > 40:
                txt = f"{pid}  {label}" if not pid.startswith("–") and pid not in ("cap", "cap/plate") else label
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 4, txt, 11 if hh >= 9 else 10, INK2 if spare else INK, "middle"))
            else:
                b.append(t(X(x + w / 2), Y(y + hh / 2) + 4, label.split(",")[0], 9, INK, "middle"))
        b.append(dim(X(0), Y(122) + 16, X(244), Y(122) + 16, "244", 12, INK2, size=11))
        b.append(dim(X(0) - 16, Y(0), X(0) - 16, Y(122), "122", 14, INK2, size=11, side=-1))
        nx_ = X(244) + 24
        if name == "A":
            lines = [f"A1, A2: the deck tops, {h['base_w']:.2f} wide (rip down the middle). Module 1 is", f"{M1:.1f} long (tee end to the joint), module 2",
                     f"{M2:.1f}. Measure the car: they're longer", "than the course's usual 122.", "",
                     "Notch: half the loop's base opening in each", "top, at the joint (the shop).",
                     "The printed base halves sit in it, flush.", "",
                     "Cup hole in A2: 111 mm hole saw, centre", f"{h['cup_a']-h['joint_a']:.0f} from the joint edge and {h['base_w']/2+h['cup_c']:.1f} from",
                     "the left edge (as seen from the tee).", "",
                     "Taxi blanks: four 30 × 10, glued in pairs", "(24 mm thick); straight-line taxi shapes (the shop)."]
        else:
            lines = ["B1–B3: ribs for module 1, B4–B6 for", "module 2: two at the edges, one down", "the middle (under the notch it carries",
                     "the loop's base).", f"Offcuts: four end caps {h['lane_w']:.2f} × 8.8 (the", "two ends and both sides of the joint),",
                     "and two splice plates 20 × 8.8.", f"Trim the middle ribs 2.4 short ({M1-2.4:.1f}, {M2-2.4:.1f})", "to fit between the caps.", "",
                     "R1–R4: side rails, on top of the long", f"edges. Offcuts: two end rails {h['lane_w']:.2f} × 10",
                     "and the funnel walls (≈ 48 and ≈ 54,", "fitted): cut 60 long, ends square, and", "trim them to the loop at the build.", "",
                     "Cleats under the notch edges: from", "the spare strip."]
        for i, ln in enumerate(lines):
            b.append(t(nx_, Y(0) + 14 + i * 17, ln, 12, INK2))
    return wrap_svg(W_, H_, "Hole 3 cutting diagram", b), W_, H_


if __name__ == "__main__":
    svg, w, H = sheet()
    render(svg, w, H, os.path.join(ROOT, "holes", "03-loop", "plan"))
    svg, w, H = cut_sheets()
    render(svg, w, H, os.path.join(ROOT, "for-the-carpenter", "hole-03-cutting"))
    print(f"lane {h['lane_w']:.1f} x {h['lane_l']:.0f} inside; loop {h['loop_d']:.1f}: "
          f"{loop_speed(h['loop_d']):.2f} m/s least, ≈ {loop_speed(h['loop_d'])*1.2:.2f} planned")
