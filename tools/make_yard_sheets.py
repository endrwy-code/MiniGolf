#!/usr/bin/env python3
"""Draw the new room (The Yard, TLR 1) to scale and the hole 1 sketch (Statue of Liberty island).

Usage:  python3 tools/make_yard_sheets.py
Writes: floorplan/yard/yard-plan.svg and .png
        holes/hole-01-plan.svg and .png

Every size lives in the tables below. Measured values come from the team's sketch of 15 Dec
(floorplan/yard/source-sketch-2026-12-15.png); estimated ones are marked and drawn dashed.
Change a number here and re-run; the hole 1 numbers must match holes/hole-01-liberty.md.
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

# ---- hole 1 (metres). x along the hole from the back rail; y across, 0 on the centre line ----
H1 = {
    "lane_w": 0.60, "rail_t": 0.03, "rail_h": 0.10,
    "tee_x": 0.30, "ramp_x0": 1.50, "ramp_x1": 2.25, "rise": 0.10,
    "island_d": 1.00, "moat_w": 0.20, "edge_t": 0.02,
    "cup_d": 0.108, "sleeve": 0.064,
    "ped": 0.19, "ped_h": 0.27, "fig_h": 0.45, "ped_at": (0.20, -0.25),  # pedestal centre from island centre
}
H1["island_cx"] = H1["ramp_x1"] + H1["island_d"] / 2
H1["outer_r"] = H1["island_d"] / 2 + H1["moat_w"]
H1["length"] = H1["island_cx"] + H1["outer_r"] + H1["edge_t"]
H1["width"] = 2 * (H1["outer_r"] + H1["edge_t"])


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
    b.append(f'<circle cx="{X(hx + H1["island_cx"])}" cy="{Y(hy)}" r="{H1["island_d"]/2*S}" fill="{GRASS}" stroke="{GRASS_D}"/>')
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


def hole1_sheet():
    h = H1
    S = 230
    W = int(h["length"] * S + 2 * 150 + 330)
    TOPY = 360                                   # centre line of the top view
    SIDEY = TOPY + 470                           # floor line of the side view
    H = SIDEY + 250
    OX = 150
    X = lambda m: OX + m * S
    Yt = lambda m: TOPY + m * S
    Ys = lambda m: SIDEY - m * S
    cx, r_i, r_o = h["island_cx"], h["island_d"] / 2, h["outer_r"]
    half, rt = h["lane_w"] / 2, h["rail_t"]
    b = [t(40, 44, "Hole 1, Statue of Liberty: a sketch with measurements (15 Dec)", 24, INK, weight="bold"),
         t(40, 70, "The team's idea: putt up a ramp onto Liberty Island; too soft rolls back to you, too hard drops "
                   "into the water. Players stand outside the hole. To scale; a proposal to argue with, not a decision.", 14, INK2),
         t(40, 110, "From above", 17, INK, weight="bold")]
    # moat and outer rail (drawn first; the ramp sits on top)
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{(r_o + h["edge_t"])*S}" fill="{WATER}" stroke="#555" stroke-width="{h["edge_t"]*S:.1f}"/>')
    for k in range(5):
        rr = (r_i + 0.04 + k * 0.035) * S
        b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{rr:.1f}" fill="none" stroke="#a9d2f2" stroke-width="1"/>')
    # lane (tee to ramp top), with rails
    lane_end = cx - math.sqrt(r_i**2 - half**2)
    b.append(f'<rect x="{X(0)}" y="{Yt(-half)}" width="{lane_end*S}" height="{h["lane_w"]*S}" fill="{GRASS}"/>')
    b.append(f'<rect x="{X(h["ramp_x0"])}" y="{Yt(-half)}" width="{(lane_end-h["ramp_x0"])*S}" height="{h["lane_w"]*S}" fill="#8cc777"/>')
    for k in range(7):
        xx = h["ramp_x0"] + 0.1 + k * 0.1
        if xx < h["ramp_x1"]:
            b.append(f'<line x1="{X(xx)}" y1="{Yt(-half)+8}" x2="{X(xx)}" y2="{Yt(half)-8}" stroke="{GRASS_D}" stroke-width="1" stroke-dasharray="2 4"/>')
    b.append(t(X((h["ramp_x0"]+h["ramp_x1"])/2), Yt(0)+5, "ramp ↑", 13, INK, "middle", "bold"))
    for s in (-1, 1):
        y0 = Yt(s * (half + rt/2))
        b.append(f'<line x1="{X(-rt)}" y1="{y0}" x2="{X(lane_end)}" y2="{y0}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    b.append(f'<line x1="{X(-rt/2)}" y1="{Yt(-half-rt)}" x2="{X(-rt/2)}" y2="{Yt(half+rt)}" stroke="{WOOD}" stroke-width="{rt*S:.1f}"/>')
    # island, cup, pedestal
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{r_i*S}" fill="{GRASS}" stroke="{GRASS_D}" stroke-width="2"/>')
    b.append(f'<circle cx="{X(cx)}" cy="{Yt(0)}" r="{h["cup_d"]/2*S}" fill="#222"/>')
    px_, py_ = h["ped_at"]
    p = h["ped"]
    b.append(f'<rect x="{X(cx+px_-p/2)}" y="{Yt(py_-p/2)}" width="{p*S}" height="{p*S}" fill="{STONE}" stroke="#8b8270"/>')
    b.append(f'<circle cx="{X(cx+px_)}" cy="{Yt(py_)}" r="{p*0.28*S}" fill="{STATUE}" stroke="#3f7366"/>')
    b.append(t(X(cx+px_), Yt(py_-p/2)-8, "statue", 12, INK, "middle", "bold"))
    # tee and ball
    b.append(f'<rect x="{X(h["tee_x"]-0.06)}" y="{Yt(-0.12)}" width="{0.12*S}" height="{0.24*S}" fill="#e8f3e2" stroke="{GRASS_D}" stroke-dasharray="3 2"/>')
    b.append(f'<circle cx="{X(h["tee_x"])}" cy="{Yt(0)}" r="{0.0214*S:.1f}" fill="#fff" stroke="#333"/>')
    b.append(t(X(h["tee_x"]), Yt(-half) - 14, "tee", 12, INK, "middle", "bold"))
    # play arrows
    b.append(f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{INK2}"/></marker></defs>')
    b.append(f'<line x1="{X(cx+0.12)}" y1="{Yt(0.03)}" x2="{X(cx+r_o-0.04)}" y2="{Yt(0.03)}" stroke="#c0392b" stroke-width="2" marker-end="url(#ar)"/>')
    b.append(t(X(cx+r_o+0.08), Yt(0.0)-6, "too hard:", 13, "#c0392b", weight="bold"))
    b.append(t(X(cx+r_o+0.08), Yt(0.0)+11, "into the water,", 13, "#c0392b"))
    b.append(t(X(cx+r_o+0.08), Yt(0.0)+28, "back to the tee", 13, "#c0392b"))
    b.append(f'<line x1="{X(h["ramp_x0"]+0.05)}" y1="{Yt(half+0.12)}" x2="{X(h["tee_x"]+0.25)}" y2="{Yt(half+0.12)}" stroke="{INK2}" stroke-width="1.5" marker-end="url(#ar)"/>')
    b.append(t(X((h["ramp_x0"]+h["tee_x"])/2+0.1), Yt(half+0.12)+18, "too soft: rolls back down to you", 13, INK2, "middle"))
    # dimensions (top view)
    yd = Yt(-r_o - h["edge_t"]) - 34
    b.append(dim(X(0), yd, X(h["length"]), yd, f"{h['length']:.2f} m overall", -12, INK, size=13))
    b.append(dim(X(h["tee_x"]), Yt(-half)+34, X(h["ramp_x0"]), Yt(-half)+34, f"{h['ramp_x0']-h['tee_x']:.2f} m", -12, INK2))
    b.append(dim(X(h["ramp_x0"]), Yt(-half)-20, X(h["ramp_x1"]), Yt(-half)-20, f"ramp {h['ramp_x1']-h['ramp_x0']:.2f} m", -11, INK2))
    b.append(dim(X(-rt) - 22, Yt(-half), X(-rt) - 22, Yt(half), f"{h['lane_w']:.2f} m", 12, INK2, side=-1))
    xr = X(cx + r_o + h["edge_t"]) + 26
    b.append(dim(xr + 150, Yt(-r_o - h["edge_t"]), xr + 150, Yt(r_o + h["edge_t"]), f"{h['width']:.2f} m overall", 13, INK, side=1))
    b.append(dim(X(cx - r_i), Yt(r_o) + 40, X(cx + r_i), Yt(r_o) + 40, f"island ⌀ {h['island_d']:.2f} m", 12, INK2))
    b.append(dim(X(cx + r_i), Yt(r_o) + 40, X(cx + r_o), Yt(r_o) + 40, f"{h['moat_w']*100:.0f} cm", 12, WATER_D))
    b.append(t(X(cx) + 12, Yt(0.08) + 4, "cup", 12, "#fff", weight="bold"))

    # ---- side view ----
    b.append(t(40, SIDEY - 235, "From the side (true scale, no stretching)", 17, INK, weight="bold"))
    b.append(f'<line x1="{X(-0.25)}" y1="{Ys(0)}" x2="{X(h["length"]+0.25)}" y2="{Ys(0)}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(X(-0.25), Ys(0) + 18, "floor", 12, INK2))
    # lane rails (behind)
    b.append(f'<rect x="{X(-rt)}" y="{Ys(h["rail_h"])}" width="{(lane_end+rt)*S}" height="{h["rail_h"]*S}" fill="#efe2cc" stroke="{WOOD}"/>')
    # ramp and island
    rx0, rx1, rise = h["ramp_x0"], h["ramp_x1"], h["rise"]
    b.append(f'<path d="M{X(rx0)},{Ys(0)} L{X(rx1)},{Ys(rise)} L{X(rx1)},{Ys(0)} Z" fill="#8cc777" stroke="{GRASS_D}" stroke-width="1.5"/>')
    b.append(f'<rect x="{X(rx1)}" y="{Ys(rise)}" width="{h["island_d"]*S}" height="{rise*S}" fill="#9ad08a" stroke="{GRASS_D}" stroke-width="1.5"/>')
    b.append(f'<rect x="{X(0)}" y="{Ys(0.012)}" width="{rx0*S}" height="{0.012*S}" fill="{GRASS}"/>')
    # water
    b.append(f'<rect x="{X(cx + r_i)}" y="{Ys(0.008)}" width="{h["moat_w"]*S}" height="{0.008*S}" fill="{WATER_D}"/>')
    b.append(f'<rect x="{X(cx + r_o)}" y="{Ys(h["rail_h"])}" width="{h["edge_t"]*S}" height="{h["rail_h"]*S}" fill="#555"/>')
    # cup sleeve
    b.append(f'<rect x="{X(cx - h["cup_d"]/2)}" y="{Ys(rise)}" width="{h["cup_d"]*S}" height="{h["sleeve"]*S}" fill="#333"/>')
    # pedestal and statue
    pcx = cx + h["ped_at"][0]
    b.append(f'<rect x="{X(pcx - p/2)}" y="{Ys(rise + h["ped_h"])}" width="{p*S}" height="{h["ped_h"]*S}" fill="{STONE}" stroke="#8b8270"/>')
    b += statue(X(pcx), Ys(rise + h["ped_h"]), S, h["fig_h"])
    top = rise + h["ped_h"] + h["fig_h"]
    b.append(t(X(pcx), Ys(rise + h["ped_h"]/2) + 4, "pedestal", 10, INK, "middle"))
    b.append(t(X(pcx) - 24, Ys(rise + h["ped_h"] + h["fig_h"]*0.45), "statue", 11, INK, "end"))
    # side-view dimensions
    b.append(dim(X(rx0) - 2, Ys(0) + 30, X(rx1), Ys(0) + 30, f"{rx1-rx0:.2f} m, rises {rise*100:.0f} cm (≈ {math.degrees(math.atan(rise/(rx1-rx0))):.1f}°)", 12, INK2))
    b.append(t(X(rx1) + 10, Ys(rise) - 8, "island 10 cm high", 11, INK2))
    b.append(dim(X(pcx) + 50, Ys(rise), X(pcx) + 50, Ys(rise + h["ped_h"]), f"{h['ped_h']*100:.0f} cm", 14, INK2, size=11, side=1))
    b.append(dim(X(pcx) + 50, Ys(rise + h["ped_h"]), X(pcx) + 50, Ys(top), f"{h['fig_h']*100:.0f} cm", 14, INK2, size=11, side=1))
    b.append(dim(X(h["length"]) + 90, Ys(0), X(h["length"]) + 90, Ys(top), f"≈ {top:.2f} m to the torch", 14, INK, size=12, side=-1))
    b.append(t(X(cx) + 2, Ys(0) + 40, "cup sleeve 64 mm", 11, INK2, "middle"))
    b.append(t(X(cx + r_i + h["moat_w"]/2), Ys(0) + 22, "water", 12, WATER_D, "middle", "bold"))
    b.append(t(X(cx + r_o) + 6, Ys(h["rail_h"]) - 6, "rail 10 cm", 11, INK2))
    b.append(t(X(0.2), Ys(h["rail_h"]) - 8, "lane rails 10 cm", 11, INK2))
    # numbers box
    ny = SIDEY + 80
    b.append(t(40, ny, "The numbers behind it", 15, INK, weight="bold"))
    notes = [
        "Speed window: from the tee it takes the same hit as a flat putt of about 3.1 m just to get up, and the ball stays on the island only up to about 4.1 m. "
        "So the shot is: stop a 3–4 m putt inside a 1 m window.",
        "Reach: players stand outside. The farthest a ball can sit from the outer rail is about 0.7 m (at the cup). Fine for adults; a stretch for small children.",
        "Statue: off the putting line, so a too-hard ball goes into the water instead of bouncing off her. Put her on the line and the pedestal becomes a backstop instead.",
        "Assumptions: carpet drag 0.6 m/s² (doc 14); short grass is slower, but the 1 m window stays about the same. Print time for a 45 cm figure ≈ 13–17 h on a fast printer (estimate).",
    ]
    for i, n in enumerate(notes):
        b.append(t(40, ny + 24 + i * 21, "•  " + n, 13, INK2))
    return wrap_svg(W, H, "Hole 1 sketch", b), W, H


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "floorplan", "yard"), exist_ok=True)
    svg, w, h = room_plan()
    render(svg, w, h, os.path.join(ROOT, "floorplan", "yard", "yard-plan"))
    svg, w, h = hole1_sheet()
    render(svg, w, h, os.path.join(ROOT, "holes", "hole-01-plan"))
    print(f"hole 1: {H1['length']:.2f} x {H1['width']:.2f} m")
