#!/usr/bin/env python3
"""Draw the new room (The Yard, TLR 1) to scale and the hole 1 sketch (Statue of Liberty island).

Usage:  python3 tools/make_yard_sheets.py
Writes: venue/yard-plan.svg and .png
        holes/01-statue-of-liberty/plan.svg and .png (version 2: statue in the middle)
        holes/01-statue-of-liberty/plan-simple.svg and .png (the same top and side views, measurements only)
        for-the-carpenter/hole-01-cutting.svg and .png (plywood cutting diagram, cm)

Every size lives in the tables below. Measured values come from the team's sketch of 15 Dec
(venue/source-sketch-2026-12-15.png); estimated ones are marked and drawn dashed.
Change a number here and re-run; the hole 1 numbers must match holes/01-statue-of-liberty/working-sheet.md.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import json, math, os, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "Helvetica, Arial, sans-serif"
INK, INK2, INK3 = "#1d2433", "#4a5263", "#8a91a0"
PAPER, LINE = "#ffffff", "#c9ced8"
GRASS, GRASS_D = "#6fb35a", "#3f7f32"
WATER, WATER_D = "#7fb8e6", "#2f6fa8"
WOOD, STONE, STATUE = "#d9b98c", "#c8bfae", "#6fa898"
EST = "#b0552e"  # colour for estimates

# ---- the room (metres). x across the main room from the HeartTots wall; y from the stage-end wall ----
ROOM = {
    "main_w": 15.0,      # measured 15 Dec, wall to wall under the stage
    "depth": 14.0,       # ESTIMATE: the 6.7 m taped from the entrance wall is ~47% of the side on the sketch
    "ht_w": 4.5,         # measured: HeartTots Room width
    "side_taped": 6.7,   # measured part of the side, from the entrance wall up
    "mca_w": 6.45,       # measured: Media Control Area, its left edge to the right wall
    "mca_d": 3.0,        # measured: Media Control Area depth
}
# From the sketch (not measured): stage, doors, External Meeting Room. (x0, y0, x1, y1) in metres.
STAGE = [(0.38, 0.76, 13.55, 2.17), (5.90, 0.25, 8.00, 3.19)]
DOORS = [  # (x, y, orientation): wall doors, positions approximate
    (0.0, 4.98, "v", "double"), (0.0, 9.38, "v", ""), (0.0, 11.62, "v", ""),
    (3.2, 14.0, "h", "double"), (15.0, 0.5, "v", ""),
]
EXT_ROOM = (15.2, 10.8, 18.1, 13.7)

# ---- hole 1, version 2 (metres inside; drawings label in cm) ----
# x along the hole from the back rail; y across, 0 on the centre line. The statue stands in the middle
# of the island on a low round bumper; the cup is behind her. The island is a hollow plywood box.
H1 = {
    "lane_w": 0.60, "rail_t": 0.012, "rail_h": 0.10, "base_t": 0.012, "top_t": 0.012,
    "tee_x": 0.30, "ramp_x0": 1.50, "ramp_x1": 2.25, "rise": 0.10,   # island top 10 cm above the floor
    "island_d": 1.20, "dock": 0.60,                                    # straight edge where the ramp meets it
    "moat_w": 0.20, "edge_t": 0.02,
    "cup_d": 0.108, "sleeve": 0.064, "cup_at": 0.35,                   # cup centre behind the island centre
    "bump_d": 0.16, "bump_h": 0.10, "fig_h": 0.60,                     # bumper: 10 cm of 160 mm PVC pipe; no pedestal
    "statue_outline": "holes/01-statue-of-liberty/statue/kracken-60cm/silhouettes.json",   # the chosen print (15 Dec); drawn if present
    "ribs_y": (-0.45, -0.15, 0.15, 0.45),                              # ribs run along the hole
}
_r = H1["island_d"] / 2
H1["dock_off"] = (_r**2 - (H1["dock"] / 2) ** 2) ** 0.5               # the old circle's dock: the ribs were cut to it
H1["flat"], H1["corner"] = 0.60, 0.30                                  # 18 Dec, no curves: an octagon 120 across its flats,
H1["island_cx"] = H1["ramp_x1"] + H1["flat"]                           # corners 30 off; the ramp meets a 60 flat


def oct_pts(cx, cy=0.0):
    """The island's octagon (m), centre (cx, cy): 120 across the flats, sides 60 and 42.4."""
    f, c = H1["flat"], H1["flat"] - H1["corner"]
    return [(cx - f, cy - c), (cx - c, cy - f), (cx + c, cy - f), (cx + f, cy - c),
            (cx + f, cy + c), (cx + c, cy + f), (cx - c, cy + f), (cx - f, cy + c)]
H1["outer_r"] = _r + H1["moat_w"]
H1["length"] = H1["island_cx"] + H1["outer_r"] + H1["edge_t"]
H1["width"] = 2 * (H1["outer_r"] + H1["edge_t"])


def rib_len(y):
    """Length of an island rib at offset y: from the dock (or the circle) to the far edge."""
    half = (_r**2 - y**2) ** 0.5
    return half + min(half, H1["dock_off"])


def band_len():
    import math as _m
    return _r * (2 * _m.pi - 2 * _m.asin(H1["dock"] / 2 / _r))


def t(x, y, s, size=13, fill=INK, anchor="start", weight="normal", extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{s}</text>')


def dim(x0, y0, x1, y1, label, off=14, colour=INK2, dashed=False, size=12, side=1):
    """A dimension line with end ticks and a label."""
    da = ' stroke-dasharray="5 4"' if dashed else ""
    out = [f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" stroke-width="1.2"{da}/>']
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang) * 5, math.cos(ang) * 5
    for (x, y) in ((x0, y0), (x1, y1)):
        out.append(f'<line x1="{x-nx:.1f}" y1="{y-ny:.1f}" x2="{x+nx:.1f}" y2="{y+ny:.1f}" stroke="{colour}" stroke-width="1.2"/>')
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    deg = math.degrees(ang)
    if deg > 90 or deg < -90:
        deg += 180
    lx, ly = mx - math.sin(ang) * off * side, my + math.cos(ang) * off * side
    out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="{size}" fill="{colour}" text-anchor="middle" '
               f'dominant-baseline="middle" transform="rotate({deg:.1f} {lx:.1f} {ly:.1f})" '
               f'style="paint-order:stroke" stroke="{PAPER}" stroke-width="4">{label}</text>')
    return "\n".join(out)


def render(svg, w, h, base):
    open(base + ".svg", "w").write(svg)
    with tempfile.TemporaryDirectory() as td:
        html = os.path.join(td, "p.html")
        open(html, "w").write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0}'
                              'svg{display:block}</style></head><body>' + svg + '</body></html>')
        js = os.path.join(td, "r.js")
        open(js, "w").write(
            "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
            f"const p=await b.newPage({{viewport:{{width:{w},height:{h}}},deviceScaleFactor:2}});"
            f"await p.goto('file://{html}');"
            f"await p.screenshot({{path:{json.dumps(base + '.png')},fullPage:true}});await b.close();}})();")
        subprocess.run(["node", js], check=True)
    print("wrote", base + ".svg", "and .png")


def wrap_svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}"><title>{title}</title><rect width="{w}" height="{h}" fill="{PAPER}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


# =============================== the room =====================================================
# 22 Dec: the carpenter builds the simple version (make_skeleton_model.py). Drawings of the version before it say so.
EARLIER = "  ·  earlier version (before 22 Dec): don't cut from this"


def room_plan():
    S, OX, OY = 46, 60 + 4.5 * 46, 160           # px per metre; origin = top of the HeartTots wall
    X = lambda m: OX + m * S
    Y = lambda m: OY + m * S
    R, D = ROOM, ROOM["depth"]
    W, H = int(X(18.6) + 40), int(Y(D + 3.0) + 230)
    b = [t(40, 46, "The new room: The Yard (TLR 1), to scale", 24, INK, weight="bold"),
         t(40, 72, "From the team's sketch with tape measurements, 15 Dec. Solid and black = measured. "
                   "Dashed and orange = estimated from the sketch; tape it to confirm.", 14, INK2),
         t(40, 92, "1 m grid. The entrance (bottom) isn't used; golf goes in the main room and the HeartTots Room.", 14, INK2)]
    # grid
    for i in range(int(-R["ht_w"]), int(R["main_w"]) + 1):
        b.append(f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(D)}" stroke="#eef0f4" stroke-width="1"/>')
    for j in range(0, int(D) + 1):
        b.append(f'<line x1="{X(-R["ht_w"])}" y1="{Y(j)}" x2="{X(R["main_w"])}" y2="{Y(j)}" stroke="#eef0f4" stroke-width="1"/>')
    # entrance corridor (not used)
    b.append(f'<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="10" stroke="#d7dbe3" stroke-width="3"/></pattern></defs>')
    b.append(f'<rect x="{X(-R["ht_w"])}" y="{Y(D)}" width="{(R["ht_w"]+R["main_w"]+3.1)*S}" height="{2.6*S}" fill="url(#hatch)"/>')
    b.append(t(X(6.0), Y(D + 1.45), "Entrance: not used for golf", 15, INK2, "middle"))
    # rooms
    b.append(f'<rect x="{X(-R["ht_w"])}" y="{Y(0)}" width="{R["ht_w"]*S}" height="{D*S}" fill="#f3f5f8" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{R["main_w"]*S}" height="{D*S}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    b.append(t(X(-2.25), Y(1.0), "HeartTots Room", 15, INK, "middle", "bold"))
    b.append(t(X(-2.25), Y(1.45), "(briefing room, option 1)", 12, INK2, "middle"))
    b.append(t(X(-2.25), Y(1.95), f"≈ {R['ht_w']*D:.0f} m²", 13, EST, "middle"))
    b.append(t(X(10.6), Y(7.3), "Main room", 18, INK, "middle", "bold"))
    b.append(t(X(10.6), Y(7.85), f"≈ {R['main_w']*D:.0f} m² before the stage and media area", 13, EST, "middle"))
    # stage (from the sketch)
    for (x0, y0, x1, y1) in STAGE:
        b.append(f'<rect x="{X(x0)}" y="{Y(y0)}" width="{(x1-x0)*S}" height="{(y1-y0)*S}" fill="#dcdfe5" stroke="{EST}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    b.append(t(X(6.95), Y(1.6), "Stage", 15, INK, "middle", "bold"))
    b.append(t(X(10.8), Y(1.6), "size from the sketch, not measured", 12, EST, "middle"))
    # media control area
    mx0 = R["main_w"] - R["mca_w"]
    b.append(f'<rect x="{X(mx0)}" y="{Y(D-R["mca_d"])}" width="{R["mca_w"]*S}" height="{R["mca_d"]*S}" fill="#5f6672"/>')
    b.append(t(X(mx0 + R["mca_w"]/2), Y(D - R["mca_d"]/2) + 5, "Media Control Area", 15, "#fff", "middle", "bold"))
    b.append(dim(X(mx0), Y(D-R["mca_d"]) - 14, X(R["main_w"]), Y(D-R["mca_d"]) - 14, "6.45 m", -12, INK))
    b.append(dim(X(mx0) - 14, Y(D-R["mca_d"]), X(mx0) - 14, Y(D), "3 m", 12, INK, side=1))
    # external meeting room (not measured)
    ex0, ey0, ex1, ey1 = EXT_ROOM
    b.append(f'<rect x="{X(ex0)}" y="{Y(ey0)}" width="{(ex1-ex0)*S}" height="{(ey1-ey0)*S}" fill="#f3f5f8" stroke="{EST}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    b.append(t(X((ex0+ex1)/2), Y(ey0) + 22, "External", 13, INK, "middle", "bold"))
    b.append(t(X((ex0+ex1)/2), Y(ey0) + 38, "Meeting Room", 13, INK, "middle", "bold"))
    b.append(t(X((ex0+ex1)/2), Y(ey0) + 56, "not measured", 11, EST, "middle"))
    b.append(t(X((ex0+ex1)/2), Y(ey0) + 70, "used for golf?", 11, EST, "middle"))
    # doors
    for (x, y, o, kind) in DOORS:
        half = (0.8 if kind == "double" else 0.45) * S
        if o == "v":
            b.append(f'<line x1="{X(x)}" y1="{Y(y)-half}" x2="{X(x)}" y2="{Y(y)+half}" stroke="{PAPER}" stroke-width="6"/>')
            b.append(f'<line x1="{X(x)}" y1="{Y(y)-half}" x2="{X(x)}" y2="{Y(y)+half}" stroke="{EST}" stroke-width="2" stroke-dasharray="3 3"/>')
        else:
            b.append(f'<line x1="{X(x)-half}" y1="{Y(y)}" x2="{X(x)+half}" y2="{Y(y)}" stroke="{PAPER}" stroke-width="6"/>')
            b.append(f'<line x1="{X(x)-half}" y1="{Y(y)}" x2="{X(x)+half}" y2="{Y(y)}" stroke="{EST}" stroke-width="2" stroke-dasharray="3 3"/>')
    # dimensions
    b.append(dim(X(0), Y(0) - 22, X(R["main_w"]), Y(0) - 22, "15 m (measured, wall to wall)", -12, INK, size=13))
    b.append(dim(X(-R["ht_w"]), Y(D) + 18, X(0), Y(D) + 18, "4.5 m", 13, INK, size=13))
    b.append(dim(X(-R["ht_w"]) - 26, Y(0), X(-R["ht_w"]) - 26, Y(D), f"≈ {D:.0f} m (estimated, 13–15)", 13, EST, True, 13, side=-1))
    b.append(dim(X(-0.45), Y(D - R["side_taped"]), X(-0.45), Y(D), "6.7 m taped", 12, INK, size=12, side=-1))
    # hole 1 footprint for scale
    hx, hy = 10.3, 4.2
    L, Wd, lw = H1["length"], H1["width"], H1["lane_w"] + 2 * H1["rail_t"]
    b.append(f'<rect x="{X(hx)}" y="{Y(hy - lw/2)}" width="{(H1["island_cx"]-H1["outer_r"]+0.15)*S}" height="{lw*S}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    b.append(f'<circle cx="{X(hx + H1["island_cx"])}" cy="{Y(hy)}" r="{(H1["outer_r"]+H1["edge_t"])*S}" fill="{WATER}" stroke="{WATER_D}"/>')
    b.append(f'<polygon points="{" ".join(f"{X(hx + x):.1f},{Y(hy + y):.1f}" for x, y in oct_pts(H1["island_cx"]))}" fill="{GRASS}" stroke="{GRASS_D}"/>')
    b.append(t(X(hx + L/2), Y(hy + Wd/2) + 18, f"Hole 1 as sketched: {L:.2f} × {Wd:.2f} m", 13, INK, "middle", "bold"))
    b.append(t(X(hx + L/2), Y(hy + Wd/2) + 34, "position roughly as on the deck; not a layout", 11, INK2, "middle"))
    # legend
    ly = Y(D + 3.0) + 40
    b.append(t(40, ly, "Reading it", 15, INK, weight="bold"))
    rows = [
        "Measured by the team (15 Dec): main room 15 m across; HeartTots Room 4.5 m wide; 6.7 m of the side, taped from the entrance wall; media area 6.45 × 3 m.",
        "Estimated: the side the tape didn't reach. On the sketch the taped 6.7 m is about 47% of the whole side, so the side is ≈ 14 m (the sketch's width-to-depth shape gives ≈ 13 m).",
        "Stage, doors (dashed gaps) and the External Meeting Room are placed from the sketch, which isn't to scale (the HeartTots Room is drawn too narrow): don't plan to the centimetre near them.",
        "Floor for golf, if nothing else shares these rooms: ≈ 270 m² in all, ≈ 150–170 m² after the stage, the media area, clear paths to every door and a strip in front of the stage.",
    ]
    for i, r in enumerate(rows):
        b.append(t(40, ly + 24 + i * 21, "•  " + r, 13, INK2))
    return wrap_svg(W, H, "The Yard (TLR 1) to scale", b), W, H


# =============================== hole 1 ======================================================
def load_outline():
    """The chosen statue's outlines (from tools/make_statue.py), or None to fall back on a simple shape."""
    p = os.path.join(ROOT, H1["statue_outline"])
    return json.load(open(p)) if os.path.exists(p) else None


def outline_path(polys, fx, fy, fill, stroke):
    d = " ".join("M" + " L".join(f"{fx(a, b):.1f},{fy(a, b):.1f}" for a, b in poly) + " Z" for poly in polys)
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="0.8" fill-rule="evenodd"/>'


def statue_side(x, base_y, S, h, sil):
    """The statue from the side, base centre at (x, base_y) px, facing the tee (left)."""
    if not sil:
        return statue(x, base_y, S, h)
    k = S / 1000.0
    fx, fy = (lambda a, b: x + a * k), (lambda a, b: base_y - b * k)
    return [outline_path(sil["side"]["statue"], fx, fy, STATUE, "#3f7366"),
            outline_path(sil["side"]["flame"], fx, fy, "#f2b632", "#b98410")]


def statue_top(x, y, S, sil):
    """The statue from above, base centre at (x, y) px, turned to face the tee (left). Seen from above, she faces
    down the page in model axes (x right, y up); a quarter turn clockwise makes that left: page x = model y,
    page y (down) = model x. The side view (statue_side) is then seen from the bottom edge of the plan."""
    k = S / 1000.0
    fx, fy = (lambda a, b: x + b * k), (lambda a, b: y + a * k)
    return [outline_path(sil["top"]["statue"], fx, fy, STATUE, "#3f7366"),
            outline_path(sil["top"]["flame"], fx, fy, "#f2b632", "#b98410")]


def statue(x, base_y, S, h):
    """A simple statue silhouette standing on (x, base_y), h metres tall, in side view (px)."""
    hp = h * S
    w = hp * 0.22
    body = (f'M{x-w/2:.1f},{base_y:.1f} L{x+w/2:.1f},{base_y:.1f} L{x+w*0.32:.1f},{base_y-hp*0.62:.1f} '
            f'L{x+w*0.18:.1f},{base_y-hp*0.70:.1f} L{x-w*0.18:.1f},{base_y-hp*0.70:.1f} L{x-w*0.36:.1f},{base_y-hp*0.62:.1f} Z')
    out = [f'<path d="{body}" fill="{STATUE}" stroke="#3f7366" stroke-width="1"/>',
           f'<circle cx="{x:.1f}" cy="{base_y-hp*0.75:.1f}" r="{w*0.2:.1f}" fill="{STATUE}" stroke="#3f7366"/>',
           f'<line x1="{x+w*0.2:.1f}" y1="{base_y-hp*0.66:.1f}" x2="{x+w*0.36:.1f}" y2="{base_y-hp*0.96:.1f}" stroke="{STATUE}" stroke-width="{w*0.16:.1f}" stroke-linecap="round"/>',
           f'<path d="M{x+w*0.36:.1f},{base_y-hp*0.96:.1f} l-4,-2 l4,-10 l4,10 z" fill="#f2b632"/>']
    for k in range(-2, 3):
        out.append(f'<line x1="{x+k*w*0.09:.1f}" y1="{base_y-hp*0.79:.1f}" x2="{x+k*w*0.16:.1f}" y2="{base_y-hp*0.86:.1f}" stroke="{STATUE}" stroke-width="2"/>')
    return out


def cm(m):
    return f"{m*100:.0f} cm"


def hole1_sheet():
    h = H1
    S = 210
    W = int(h["length"] * S + 150 + 420)
    TOPY = 360
    SIDEY = TOPY + 450
    H = SIDEY + 290
    OX = 150
    X = lambda m: OX + m * S
    Yt = lambda m: TOPY + m * S
    Ys = lambda m: SIDEY - m * S
    cx, r_i, r_o = h["island_cx"], h["island_d"] / 2, h["outer_r"]
    half, rt = h["lane_w"] / 2, max(h["rail_t"], 0.016)
    xd = cx - h["flat"]
    cupx = cx + h["cup_at"]
    b = [t(40, 44, "Hole 1, Statue of Liberty, version 2 (round 4): statue in the middle, cup behind her (15 Dec)", 24, INK, weight="bold"),
         t(40, 70, "Putt up the ramp onto Liberty Island, then go round the statue to the cup without falling into the water. "
                   "Players stand outside. To scale; sizes in cm; a proposal, not a decision.", 14, INK2),
         t(40, 108, "From above", 17, INK, weight="bold")]
    # water and outer rail
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{(r_o + h["edge_t"])*S}" fill="{WATER}" stroke="#555" stroke-width="{h["edge_t"]*S:.1f}"/>')
    for k in range(5):
        rr = (r_i + 0.03 + k * 0.035) * S
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{rr:.1f}" fill="none" stroke="#a9d2f2" stroke-width="1"/>')
    # lane and ramp
    b.append(f'<rect x="{X(0)}" y="{Yt(-half)}" width="{h["ramp_x1"]*S}" height="{h["lane_w"]*S}" fill="{GRASS}"/>')
    b.append(f'<rect x="{X(h["ramp_x0"])}" y="{Yt(-half)}" width="{(h["ramp_x1"]-h["ramp_x0"])*S}" height="{h["lane_w"]*S}" fill="#8cc777"/>')
    for k in range(7):
        xx = h["ramp_x0"] + 0.1 + k * 0.1
        if xx < h["ramp_x1"]:
            b.append(f'<line x1="{X(xx)}" y1="{Yt(-half)+8}" x2="{X(xx)}" y2="{Yt(half)-8}" stroke="{GRASS_D}" stroke-width="1" stroke-dasharray="2 4"/>')
    b.append(t(X((h["ramp_x0"]+h["ramp_x1"])/2), Yt(0)+5, "ramp ↑", 13, INK, "middle", "bold"))
    for sgn in (-1, 1):
        y0 = Yt(sgn * (half + rt/2))
        b.append(f'<line x1="{X(-rt)}" y1="{y0}" x2="{X(h["ramp_x1"])}" y2="{y0}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    b.append(f'<line x1="{X(-rt/2)}" y1="{Yt(-half-rt)}" x2="{X(-rt/2)}" y2="{Yt(half+rt)}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    # island with its straight dock
    b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Yt(y):.1f}" for x, y in oct_pts(cx))}" fill="{GRASS}" stroke="{GRASS_D}" stroke-width="2"/>')
    for y in h["ribs_y"]:
        L = rib_len(y)
        x_back = cx + L / 2                                   # ribs centred under the octagon
        b.append(f'<line x1="{X(x_back - L)}" y1="{Yt(y)}" x2="{X(x_back)}" y2="{Yt(y)}" stroke="#2d5e23" stroke-width="1" stroke-dasharray="6 5" opacity="0.6"/>')
    b.append(t(X(cx - 0.42), Yt(0.30) + 4, "ribs underneath (dashed)", 11, "#2d5e23"))
    # statue bumper, cup, suggested line
    sil = load_outline()
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["bump_d"]/2*S}" fill="{STONE}" stroke="#8b8270" stroke-width="2"/>')
    if sil:
        b += statue_top(X(cx), Yt(0), S, sil)
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["bump_d"]/2*S}" fill="none" stroke="#8b8270" stroke-width="1.2" stroke-dasharray="4 3"/>')
    else:
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["bump_d"]*0.28*S}" fill="{STATUE}" stroke="#3f7366"/>')
    b.append(t(X(cx), Yt(-h["bump_d"]/2) - 12, "statue", 12, INK, "middle", "bold"))
    b.append(f'<circle cx="{X(cupx)}" cy="{Yt(0)}" r="{h["cup_d"]/2*S}" fill="#222"/>')
    b.append(t(X(cupx), Yt(h["cup_d"]/2) + 16, "cup", 12, INK, "middle", "bold"))
    b.append(f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7a3fa0"/></marker></defs>')
    p1 = (cx - 0.30, -0.26)
    b.append(f'<path d="M{X(h["tee_x"])},{Yt(0)} L{X(xd - 0.05)},{Yt(-0.04)} L{X(p1[0])},{Yt(p1[1])}" fill="none" stroke="#7a3fa0" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#ar)"/>')
    b.append(f'<path d="M{X(p1[0])},{Yt(p1[1])} L{X(cupx - 0.06)},{Yt(-0.02)}" fill="none" stroke="#7a3fa0" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#ar)"/>')
    b.append(t(X(1.0), Yt(-half) - 44, "a typical par 3: 1 up the ramp, 1 round her, 1 in", 13, "#7a3fa0", "middle", "bold"))
    b.append(t(X(cx + r_o + 0.08), Yt(-0.06), "water on every side:", 13, "#c0392b", weight="bold"))
    b.append(t(X(cx + r_o + 0.08), Yt(-0.06) + 17, "too hard, or off line,", 13, "#c0392b"))
    b.append(t(X(cx + r_o + 0.08), Yt(-0.06) + 34, "and you're in", 13, "#c0392b"))
    # tee
    b.append(f'<rect x="{X(h["tee_x"]-0.06)}" y="{Yt(-0.12)}" width="{0.12*S}" height="{0.24*S}" fill="#e8f3e2" stroke="{GRASS_D}" stroke-dasharray="3 2"/>')
    b.append(f'<circle cx="{X(h["tee_x"])}" cy="{Yt(0)}" r="{0.0214*S:.1f}" fill="#fff" stroke="#333"/>')
    b.append(t(X(h["tee_x"]), Yt(half) + 22, "tee", 12, INK, "middle", "bold"))
    # dimensions (cm)
    yd = Yt(-r_o - h["edge_t"]) - 30
    b.append(dim(X(0), yd, X(h["length"]), yd, f"{cm(h['length'])} overall", -12, INK, size=13))
    b.append(dim(X(h["tee_x"]), Yt(half) + 40, X(h["ramp_x0"]), Yt(half) + 40, cm(h["ramp_x0"] - h["tee_x"]), 12, INK2))
    b.append(dim(X(h["ramp_x0"]), Yt(half) + 40, X(h["ramp_x1"]), Yt(half) + 40, "ramp " + cm(h["ramp_x1"] - h["ramp_x0"]), 12, INK2))
    b.append(dim(X(-rt) - 22, Yt(-half), X(-rt) - 22, Yt(half), cm(h["lane_w"]), 12, INK2, side=-1))
    xr = X(cx + r_o + h["edge_t"]) + 175
    b.append(dim(xr, Yt(-r_o - h["edge_t"]), xr, Yt(r_o + h["edge_t"]), f"{cm(h['width'])} overall", 13, INK, side=1))
    yb = Yt(r_o + h["edge_t"]) + 30
    b.append(dim(X(cx - r_i), yb, X(cx + r_i), yb, f"island {cm(h['island_d'])} (octagon)", 12, INK2))
    b.append(dim(X(cx + r_i), yb, X(cx + r_o), yb, cm(h["moat_w"]), 12, WATER_D))
    b.append(dim(X(cx), Yt(0.17), X(cupx), Yt(0.17), cm(h["cup_at"]), 10, INK2, size=11))
    b.append(t(X(xd) + 6, Yt(-h["dock"]/2) + 15, "60 flat side meets the ramp", 11, INK2))
    # ---- side view ----
    b.append(t(40, SIDEY - 190, "From the side (true scale; dashed = hidden parts)", 17, INK, weight="bold"))
    b.append(f'<line x1="{X(-0.25)}" y1="{Ys(0)}" x2="{X(h["length"]+0.25)}" y2="{Ys(0)}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(-0.25), Ys(0) + 18, "floor", 12, INK2))
    bt = h["base_t"]
    b.append(f'<rect x="{X(0)}" y="{Ys(bt)}" width="{h["ramp_x0"]*S}" height="{bt*S}" fill="{WOOD}" stroke="#a88b5c"/>')
    b.append(f'<rect x="{X(-rt)}" y="{Ys(bt + h["rail_h"])}" width="{(h["ramp_x0"]+rt)*S}" height="{h["rail_h"]*S}" fill="#efe2cc" stroke="{WOOD}"/>')
    rx0, rx1, rise = h["ramp_x0"], h["ramp_x1"], h["rise"]
    tt = h["top_t"]
    b.append(f'<path d="M{X(rx0)},{Ys(bt+h["rail_h"])} L{X(rx1)},{Ys(rise+h["rail_h"])} L{X(rx1)},{Ys(0)} L{X(rx0)},{Ys(0)} Z" fill="none" stroke="{WOOD}" stroke-dasharray="5 4"/>')
    b.append(f'<path d="M{X(rx0)},{Ys(0)} L{X(rx1)},{Ys(rise-tt)} L{X(rx1)},{Ys(0)} Z" fill="none" stroke="#2d5e23" stroke-dasharray="5 4"/>')
    b.append(f'<path d="M{X(rx0)},{Ys(0)} L{X(rx0)},{Ys(bt)} L{X(rx1)},{Ys(rise)} L{X(rx1)},{Ys(rise-tt)} Z" fill="#8cc777" stroke="{GRASS_D}" stroke-width="1.5"/>')
    ix1 = cx + r_i
    b.append(f'<rect x="{X(rx1)}" y="{Ys(rise)}" width="{(ix1-rx1)*S}" height="{h["top_t"]*S}" fill="#9ad08a" stroke="{GRASS_D}"/>')
    b.append(f'<rect x="{X(rx1)}" y="{Ys(rise - h["top_t"])}" width="{(ix1-rx1)*S}" height="{(rise-h["top_t"])*S}" fill="none" stroke="#2d5e23" stroke-dasharray="5 4"/>')
    b.append(f'<rect x="{X(ix1)-2}" y="{Ys(rise)}" width="3" height="{rise*S}" fill="#7d6a52"/>')
    b.append(f'<rect x="{X(cx + r_i)}" y="{Ys(0.008)}" width="{h["moat_w"]*S}" height="{0.008*S}" fill="{WATER_D}"/>')
    b.append(f'<rect x="{X(cx + r_o)}" y="{Ys(h["rail_h"])}" width="{h["edge_t"]*S}" height="{h["rail_h"]*S}" fill="#555"/>')
    b.append(f'<rect x="{X(cupx - h["cup_d"]/2)}" y="{Ys(rise)}" width="{h["cup_d"]*S}" height="{h["sleeve"]*S}" fill="#333"/>')
    b.append(f'<rect x="{X(cx - h["bump_d"]/2)}" y="{Ys(rise + h["bump_h"])}" width="{h["bump_d"]*S}" height="{h["bump_h"]*S}" fill="{STONE}" stroke="#8b8270"/>')
    b += statue_side(X(cx), Ys(rise + h["bump_h"]), S, h["fig_h"], sil)
    top = rise + h["bump_h"] + h["fig_h"]
    b.append(dim(X(rx0), Ys(0) + 32, X(rx1), Ys(0) + 32, f"75 cm, rises {(rise - bt)*100:.1f} cm (≈ {math.degrees(math.atan((rise-bt)/(rx1-rx0))):.1f}°)", 12, INK2))
    b.append(dim(X(cx) + 40, Ys(rise), X(cx) + 40, Ys(rise + h["bump_h"]), cm(h["bump_h"]), 14, INK2, size=11, side=1))
    b.append(dim(X(cx) + 40, Ys(rise + h["bump_h"]), X(cx) + 40, Ys(top), cm(h["fig_h"]), 14, INK2, size=11, side=1))
    b.append(dim(X(h["length"]) + 80, Ys(0), X(h["length"]) + 80, Ys(top), f"≈ {cm(top)} to the torch", 14, INK, size=12, side=-1))
    b.append(t(X(cx) - 52, Ys(rise + h["bump_h"]/2) + 4, "bumper", 11, INK, "end"))
    b.append(t(X(rx1) + 8, Ys(0) + 38, "island: 10 cm high, hollow", 11, INK2))
    b.append(t(X(cupx), Ys(0) + 20, "cup", 11, INK2, "middle"))
    b.append(t(X(cx + r_i + h["moat_w"]/2), Ys(0) + 20, "water", 12, WATER_D, "middle", "bold"))
    b.append(t(X(0.2), Ys(bt + h["rail_h"]) - 8, "lane rails 10 cm above the base", 11, INK2))
    b.append(t(X(rx0) - 4, Ys(bt + h["rail_h"]) - 26, "ramp stands on the floor, no base under it:", 11, INK2))
    b.append(t(X(rx0) - 4, Ys(bt + h["rail_h"]) - 12, "its surface starts level with the lane", 11, INK2))
    ny = SIDEY + 75
    b.append(t(40, ny, "How it's built and played", 15, INK, weight="bold"))
    notes = [
        "Hollow island, an octagon (18 Dec: no curves): a 12 mm top on four 12 mm ribs 8.8 cm tall, and seven flat 3.6 mm skirt faces round the edge so a ball can't roll in underneath. Nobody stands on it.",
        "No tall pedestal: the statue stands on 10 cm of 160 mm PVC pipe, so the ball hits something solid and bounces predictably, not the print.",
        f"The ramp stands on the floor and butts against the lane base, so there's no step; it rises 8.8 cm (about 6.7°), so a weak putt rolls back. The island is an octagon {cm(h['island_d'])} across its flats, corners 30 off.",
        "Water: 1 penalty stroke, replay from where you just played. Reach from outside: at most about 70 cm (a ball beside the statue). Stroke cap still to choose.",
    ]
    for i, n in enumerate(notes):
        b.append(t(40, ny + 24 + i * 21, "•  " + n, 13, INK2))
    return wrap_svg(W, H, "Hole 1 version 2", b), W, H


# ---- hole 1, the same two views with measurements only (cm) ----
def hole1_simple():
    h = H1
    S = 250
    OX, TOPY = 120, 70 + (h["outer_r"] + h["edge_t"]) * S + 40
    W = int(OX + h["length"] * S + 150)
    SIDEY = TOPY + (h["outer_r"] + h["edge_t"]) * S + 330
    H = int(SIDEY + 90)
    X = lambda m: OX + m * S
    Yt = lambda m: TOPY + m * S
    Ys = lambda m: SIDEY - m * S
    cx, r_i, r_o, e = h["island_cx"], h["island_d"] / 2, h["outer_r"], h["edge_t"]
    half, rt = h["lane_w"] / 2, max(h["rail_t"], 0.016)
    xd, cupx = cx - h["flat"], cx + h["cup_at"]
    rx0, rx1, rise, bt, tt = h["ramp_x0"], h["ramp_x1"], h["rise"], h["base_t"], h["top_t"]
    sil = load_outline()
    n = lambda m: f"{m*100:.1f}".rstrip("0").rstrip(".")          # cm, no unit
    b = [t(30, 36, "Hole 1  ·  cm" + EARLIER, 18, INK, weight="bold"),
         t(30, TOPY - (r_o + e) * S - 52, "TOP", 12, INK3, weight="bold"),
         t(30, SIDEY - 250, "SIDE", 12, INK3, weight="bold")]
    # ---- top ----
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{(r_o + e)*S}" fill="{WATER}" stroke="#555" stroke-width="{e*S:.1f}"/>')
    for k in range(4):
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{(r_i + 0.035 + k*0.045)*S:.1f}" fill="none" stroke="#a9d2f2" stroke-width="1"/>')
    b.append(f'<rect x="{X(0)}" y="{Yt(-half)}" width="{rx1*S}" height="{h["lane_w"]*S}" fill="{GRASS}"/>')
    b.append(f'<rect x="{X(rx0)}" y="{Yt(-half)}" width="{(rx1-rx0)*S}" height="{h["lane_w"]*S}" fill="#8cc777"/>')
    for k in range(3):                                                 # uphill chevrons
        xx = X(rx0 + 0.2 + k * 0.17)
        b.append(f'<path d="M{xx-8},{Yt(-0.07)} L{xx+6},{Yt(0)} L{xx-8},{Yt(0.07)}" fill="none" stroke="{GRASS_D}" stroke-width="3" stroke-linejoin="round"/>')
    for sgn in (-1, 1):
        y0 = Yt(sgn * (half + rt / 2))
        b.append(f'<line x1="{X(-rt)}" y1="{y0}" x2="{X(rx1)}" y2="{y0}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    b.append(f'<line x1="{X(-rt/2)}" y1="{Yt(-half-rt)}" x2="{X(-rt/2)}" y2="{Yt(half+rt)}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Yt(y):.1f}" for x, y in oct_pts(cx))}" fill="{GRASS}" stroke="{GRASS_D}" stroke-width="2"/>')
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["bump_d"]/2*S}" fill="{STONE}" stroke="#8b8270" stroke-width="2"/>')
    if sil:
        b += statue_top(X(cx), Yt(0), S, sil)
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["bump_d"]/2*S}" fill="none" stroke="#8b8270" stroke-width="1.2" stroke-dasharray="4 3"/>')
    b.append(f'<circle cx="{X(cupx)}" cy="{Yt(0)}" r="{h["cup_d"]/2*S}" fill="#222"/>')
    b.append(f'<rect x="{X(h["tee_x"]-0.06)}" y="{Yt(-0.12)}" width="{0.12*S}" height="{0.24*S}" fill="#e8f3e2" stroke="{GRASS_D}" stroke-dasharray="3 2"/>')
    b.append(f'<circle cx="{X(h["tee_x"])}" cy="{Yt(0)}" r="{0.0214*S:.1f}" fill="#fff" stroke="#333"/>')
    yd = Yt(-r_o - e) - 26
    b.append(dim(X(0), yd, X(h["length"]), yd, n(h["length"]), -13, INK, size=15))
    xr = X(h["length"]) + 40
    b.append(dim(xr, Yt(-r_o - e), xr, Yt(r_o + e), n(h["width"]), 16, INK, size=15, side=-1))
    b.append(dim(X(-rt) - 26, Yt(-half), X(-rt) - 26, Yt(half), n(h["lane_w"]), 14, INK2, size=14, side=-1))
    yc = Yt(half) + 34
    b.append(dim(X(0), yc, X(h["tee_x"]), yc, n(h["tee_x"]), 13, INK2, size=14))
    b.append(dim(X(h["tee_x"]), yc, X(rx0), yc, n(rx0 - h["tee_x"]), 13, INK2, size=14))
    b.append(dim(X(rx0), yc, X(rx1), yc, n(rx1 - rx0), 13, INK2, size=14))
    yb = Yt(r_o + e) + 26
    b.append(dim(X(cx - r_i), yb, X(cx + r_i), yb, n(h["island_d"]) + " octagon", 13, INK2, size=14))
    b.append(dim(X(cx + r_i), yb, X(cx + r_o), yb, n(h["moat_w"]), 13, WATER_D, size=14))
    b.append(dim(X(cx), Yt(0.20), X(cupx), Yt(0.20), n(h["cup_at"]), 12, INK, size=13))
    b.append(dim(X(cx - h["bump_d"]/2), Yt(-0.20), X(cx + h["bump_d"]/2), Yt(-0.20), "⌀ " + n(h["bump_d"]), -12, INK, size=13))
    # ---- side ----
    b.append(f'<line x1="{X(-0.2)}" y1="{Ys(0)}" x2="{X(h["length"]+0.15)}" y2="{Ys(0)}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{X(0)}" y="{Ys(bt)}" width="{rx0*S}" height="{bt*S}" fill="{WOOD}" stroke="#a88b5c"/>')
    b.append(f'<rect x="{X(-rt)}" y="{Ys(bt + h["rail_h"])}" width="{(rx0+rt)*S}" height="{h["rail_h"]*S}" fill="#efe2cc" stroke="{WOOD}"/>')
    b.append(f'<path d="M{X(rx0)},{Ys(bt+h["rail_h"])} L{X(rx1)},{Ys(rise+h["rail_h"])} L{X(rx1)},{Ys(0)} L{X(rx0)},{Ys(0)} Z" fill="#efe2cc" fill-opacity="0.5" stroke="{WOOD}"/>')
    b.append(f'<path d="M{X(rx0)},{Ys(0)} L{X(rx0)},{Ys(bt)} L{X(rx1)},{Ys(rise)} L{X(rx1)},{Ys(rise-tt)} Z" fill="#8cc777" stroke="{GRASS_D}" stroke-width="1.5"/>')
    ix1 = cx + r_i
    b.append(f'<rect x="{X(rx1)}" y="{Ys(rise)}" width="{(ix1-rx1)*S}" height="{rise*S}" fill="#f3ecdf" stroke="#a88b5c"/>')
    b.append(f'<rect x="{X(rx1)}" y="{Ys(rise)}" width="{(ix1-rx1)*S}" height="{tt*S}" fill="#9ad08a" stroke="{GRASS_D}"/>')
    b.append(f'<rect x="{X(cx + r_i)}" y="{Ys(0.008)}" width="{h["moat_w"]*S}" height="{0.008*S}" fill="{WATER_D}"/>')
    b.append(f'<rect x="{X(cx + r_o)}" y="{Ys(h["rail_h"])}" width="{e*S}" height="{h["rail_h"]*S}" fill="#555"/>')
    b.append(f'<rect x="{X(cupx - h["cup_d"]/2)}" y="{Ys(rise)}" width="{h["cup_d"]*S}" height="{h["sleeve"]*S}" fill="#333"/>')
    b.append(f'<rect x="{X(cx - h["bump_d"]/2)}" y="{Ys(rise + h["bump_h"])}" width="{h["bump_d"]*S}" height="{h["bump_h"]*S}" fill="{STONE}" stroke="#8b8270"/>')
    b += statue_side(X(cx), Ys(rise + h["bump_h"]), S, h["fig_h"], sil)
    fig = (sil["height_mm"] / 1000) if sil else h["fig_h"]
    top = rise + h["bump_h"] + fig
    b.append(dim(X(rx0), Ys(0) + 30, X(rx1), Ys(0) + 30, f"{n(rx1 - rx0)}  ·  {math.degrees(math.atan((rise-bt)/(rx1-rx0))):.1f}°", 13, INK2, size=14))
    b.append(dim(X(-rt) - 26, Ys(bt), X(-rt) - 26, Ys(bt + h["rail_h"]), n(h["rail_h"]), 13, INK2, size=13, side=-1))
    xv = X(cx + r_i) + 18
    b.append(dim(xv, Ys(0), xv, Ys(rise), n(rise), -13, INK2, size=13, side=1))
    b.append(dim(xv, Ys(rise), xv, Ys(rise + h["bump_h"]), n(h["bump_h"]), -13, INK2, size=13, side=1))
    b.append(dim(xv, Ys(rise + h["bump_h"]), xv, Ys(top), n(round(fig, 2)), -13, INK2, size=13, side=1))
    xo = X(h["length"]) + 40
    b.append(dim(xo, Ys(0), xo, Ys(top), n(round(top, 2)), 16, INK, size=15, side=-1))
    return wrap_svg(W, H, "Hole 1, measurements only", b), W, H


# ---- the cutting diagram (cm) ----
SHEET = (244.0, 122.0)    # 8 x 4 ft, as sold
KERF = 0.3
PRICES = {"12": 23.74, "3.6": 11.75}   # Sing Mah Hup Kee price list, team's screenshot 15 Dec, incl. GST


def cut_parts():
    """Parts per sheet, in cm: (id, x, y, w, h, label, shape). The sheet is 244 wide (x) and 122 tall (y)."""
    rib = [round(rib_len(y) * 100) for y in H1["ribs_y"]]           # 79, 110, 110, 79
    k = KERF
    rw = (H1["rise"] - H1["top_t"]) * 100                            # island rib height 8.8
    rr = (H1["rise"] - H1["top_t"]) * 100                            # ramp rib height 8.8 (it stands on the floor)
    w0 = (H1["base_t"] + H1["rail_h"]) * 100                         # ramp wall at its foot: 11.2, level with the lane rails
    w1 = (H1["rise"] + H1["rail_h"]) * 100                           # ramp wall at the island: 20
    a = [("A1", 0, 0, 122, 122, "island top: octagon 120 across the flats", "island")]
    y = 0
    for i, L in enumerate(sorted(rib, reverse=True)):
        a.append((f"A{i+2}", 122 + k, y, L, rw, f"rib {L} × {rw:.1f}", "rect"))
        y += rw + k
    a.append(("A6", 122 + k + 80, 2 * (rw + k), 28.8, rw, "block 28.8 × 8.8", "rect"))
    y_r = y
    a.append(("A7", 122 + k, y_r, 76, 60, "ramp top 76 × 60", "rect"))
    a.append(("A8", 122 + k + 76 + k, y_r, w0 + w1, 75, "2 ramp walls", "walls"))
    a.append(("A9", 122 + k, y_r + 60 + k, 75, rr, "2 ramp ribs", "tri"))
    a.append(("A10", 122 + k, y_r + 60 + 2 * k + rr, 75, rr, "2 ramp ribs (1 spare)", "tri"))
    bb = [("B1", 0, 0, 150, 62.4, "lane base 150 × 62.4", "rect"),
          ("B3", 0, 62.4 + k, 148.8, 10, "side rail 148.8 × 10", "rect"),
          ("B4", 0, 72.4 + 2 * k, 148.8, 10, "side rail 148.8 × 10", "rect"),
          ("B5", 150 + k, 62.4 + k, 62.4, 10, "back rail 62.4 × 10", "rect")]
    d = round(H1["corner"] * 100 * math.sqrt(2), 1)                    # 42.4: the octagon's diagonal sides
    c = [(f"SK{i+1}", i * (60 + k), 0, 60, 10, "skirt 60 × 10", "rect") for i in range(3)]          # 18 Dec: flat faces, no band
    c += [(f"SK{i+4}", 3 * (60 + k) + i * (d + k) if i == 0 else (i - 1) * (d + k), 0 if i == 0 else 10 + k, d, 10, f"skirt {d:g} × 10", "rect")
          for i in range(4)]
    return [("A", "12 mm", a), ("B", "12 mm", bb), ("C", "3.6 mm", c)], rib, rw, rr, w0, w1


def cut_sheets():
    sheets, rib, rw, rr, w0, w1 = cut_parts()
    S = 3.4
    W = int(244 * S + 120 + 360)
    top0, gap = 130, 122 * S + 95
    H = int(top0 + 3 * gap + 40)
    b = [t(40, 44, "Hole 1, version 2 with the ramp fix: plywood cutting diagram (all sizes in cm)", 24, INK, weight="bold"),
         t(40, 70, "Three 4 × 8 ft sheets (122 × 244 cm). Saw cuts allow 0.3 cm. Hatched = spare for the next holes. "
                   "No curves (18 Dec): every cut is straight, and the shop cuts them all.", 14, INK2)]
    for si, (name, thick, parts) in enumerate(sheets):
        ox, oy = 60, top0 + si * gap
        X = lambda v: ox + v * S
        Y = lambda v: oy + v * S
        price = PRICES["12" if thick == "12 mm" else "3.6"]
        b.append(t(ox, oy - 14, f"Sheet {name}: {thick} plywood, 122 × 244 cm (S${price:.2f} incl. GST)", 16, INK, weight="bold"))
        b.append(f'<defs><pattern id="h{si}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#e2e5eb" stroke-width="3"/></pattern></defs>')
        b.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{244*S}" height="{122*S}" fill="url(#h{si})" stroke="{INK}" stroke-width="2"/>')
        for (pid, x, y, w, hh, label, shape) in parts:
            fill = "#f3e3c6" if thick == "12 mm" else "#f6ecdc"
            b.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w*S:.1f}" height="{hh*S:.1f}" fill="{fill}" stroke="#8b6b3d" stroke-width="1.2"/>')
            if shape == "island":
                cxp, cyp = x + 61, y + 61
                pts = " ".join(f"{X(cxp + 100 * (px - 0)):.1f},{Y(cyp + 100 * py):.1f}" for px, py in oct_pts(0.0))
                b.append(f'<polygon points="{pts}" fill="#fbf4e6" stroke="#8b6b3d" stroke-dasharray="6 4"/>')
                b.append(t(X(cxp), Y(cyp) - 6, pid, 16, INK, "middle", "bold"))
                b.append(t(X(cxp), Y(cyp) + 14, "island top: octagon", 13, INK, "middle"))
                b.append(t(X(cxp), Y(cyp) + 30, "120 × 120, corners 30 off at 45°", 11, INK2, "middle"))
                b.append(t(X(cxp), Y(cyp) + 45, "(straight cuts, the shop)", 11, INK2, "middle"))
                continue
            if shape == "walls":
                b.append(f'<line x1="{X(x + w0):.1f}" y1="{Y(y):.1f}" x2="{X(x + w1):.1f}" y2="{Y(y + hh):.1f}" stroke="#8b6b3d" stroke-dasharray="5 3"/>')
                b.append(t(X(x + w/2), Y(y + hh/2) - 8, pid, 12, INK, "middle", "bold"))
                b.append(t(X(x + w/2), Y(y + hh/2) + 8, "walls", 10, INK2, "middle"))
                b.append(t(X(x + w/2), Y(y + hh/2) + 21, "75 long,", 10, INK2, "middle"))
                b.append(t(X(x + w/2), Y(y + hh/2) + 34, f"{w0:.1f} → {w1:.0f}", 10, INK2, "middle"))
                continue
            if shape == "tri":
                b.append(f'<line x1="{X(x):.1f}" y1="{Y(y + hh):.1f}" x2="{X(x + w):.1f}" y2="{Y(y):.1f}" stroke="#8b6b3d" stroke-dasharray="5 3"/>')
            if w * S > 60 and hh * S > 22:
                b.append(t(X(x + w/2), Y(y + hh/2) + 5, f"{pid}  {label}", 11 if hh * S < 40 else 13, INK, "middle"))
            elif hh * S > 60:
                b.append(t(X(x + w/2), Y(y + hh/2), pid, 10, INK, "middle", extra=f'transform="rotate(-90 {X(x + w/2):.1f} {Y(y + hh/2):.1f})"'))
        b.append(dim(X(0), Y(122) + 16, X(244), Y(122) + 16, "244", 12, INK2, size=11))
        b.append(dim(X(0) - 16, Y(0), X(0) - 16, Y(122), "122", 14, INK2, size=11, side=-1))
        # notes beside each sheet
        nx = X(244) + 24
        if name == "A":
            lines = ["A1: the island's top: trim to", "120 × 120, then cut each corner off", "at 45°, 30 along each edge (octagon).",
                     f"A2–A5: ribs, {rw:.1f} tall, cut to", f"{', '.join(str(r) for r in sorted(rib, reverse=True))} long.",
                     "A6: block under the statue.", "A7: the ramp's top (76 × 60).",
                     "A8: two ramp walls, cut on the", f"diagonal ({w0:.1f} → {w1:.0f} tall, 75 long).", "A9–A10: three ramp ribs: right",
                     f"triangles 75 × {rr:.1f} (cut diagonally).", "The ramp stands on the floor.", "Spare: 2 discs for the bumper pipe,", "blocks, joins."]
        elif name == "B":
            lines = ["B1: the lane base. The ramp has", "no base: it stands on the floor", "and butts against B1's end.",
                     "B3–B5: rails, 10 tall, on top", "of the base; the back rail runs", "across the end, the side rails", "butt against it.", "",
                     "Spare ≈ 55% of the sheet: a", "94 × 62 piece and a 244 × 39", "strip, for the next holes."]
        else:
            n = len(parts)
            lines = ["SK1–SK7: flat skirt faces round", "the octagon, 10 tall: three 60 long", "and four 42.4 (the diagonals).",
                     "In the combined order they come", "from the spare 3.6 mm sheet.", "", "Spare: most of the sheet."]
        for i, ln in enumerate(lines):
            b.append(t(nx, Y(0) + 14 + i * 17, ln, 12, INK2))
    return wrap_svg(W, H, "Hole 1 cutting diagram", b), W, H


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "venue"), exist_ok=True)
    svg, w, h = room_plan()
    render(svg, w, h, os.path.join(ROOT, "venue", "yard-plan"))
    svg, w, h = hole1_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "01-statue-of-liberty", "plan"))
    svg, w, h = hole1_simple()
    render(svg, w, h, os.path.join(ROOT, "holes", "01-statue-of-liberty", "plan-simple"))
    svg, w, h = cut_sheets()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "hole-01-cutting"))
    print(f"hole 1: {H1['length']*100:.0f} x {H1['width']*100:.0f} cm; ribs "
          + ", ".join(f"{rib_len(y)*100:.0f}" for y in H1["ribs_y"]) + f" cm; band {band_len()*100:.0f} cm")
