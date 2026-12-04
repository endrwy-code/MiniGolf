#!/usr/bin/env python3
"""Clean, general-use floor plan of the auditorium (A3 landscape).

    python3 tools/make_floorplan_clean.py [floorplan/auditorium-dimensions.json] [floorplan]

Writes auditorium-plan-clean.svg, .png (2x) and .pdf (A3 landscape) into the output folder.
Reads every position from the geometry file, so re-run it after new measurements.

The working plan with all the caveats is tools/make_floorplan.py; this one is the tidy version
for sharing. It still keeps measured and estimated values apart: estimates carry "≈", are drawn
dashed and set in a lighter grey. No cables, power or network details: those stay internal.
"""
import json
import os
import subprocess
import sys
import tempfile

GEOM = sys.argv[1] if len(sys.argv) > 1 else "floorplan/auditorium-dimensions.json"
OUT = sys.argv[2] if len(sys.argv) > 2 else "floorplan"
UPDATED = "4 Dec 2026"

g = json.load(open(GEOM))
L = g["auditorium"]["length_x"]
D = g["auditorium"]["width_z"]
SF = g["stage"]["front_x"]
RW = g["runway"]
RX1 = RW["x"][1]
RZ0, RZ1 = RW["z"]
GLX = g["golf_limit"]["x"]
LF = g["lf_platform"]
SC = g["sound_console"]
AREA = g["zones"][0]["areas_m2"]
BACK = g["auditorium"]["back_wall_from_stage_front"]

# ---- canvas: A3 landscape proportion -------------------------------------------------------
W, H = 2000, 1414
S = 30.0                      # px per metre
OX = (W - L * S) / 2          # room's stage-end wall
OY = 252                      # room's top wall


def X(m):
    return OX + m * S


def Z(m):
    return OY + m * S


# ---- palette --------------------------------------------------------------------------------
PAPER = "#FBFAF8"
INK = "#1D232A"
INK2 = "#5B6470"
INK3 = "#959CA6"
WALL = "#1D232A"
STAGE = "#2B3A4A"
GOLF = "#E3EDE6"
GOLF_INK = "#2E5E48"
OTHER = "#F2EEE7"
OTHER_INK = "#7D6A52"
BRASS = "#B98B4E"
STAIRS = "#8D9BAA"
LFC = "#E3DBCE"
LF_EDGE = "#CBBFAD"
DIM = "#4A525C"
EXT = "#C9CED4"
FONT = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
DISPLAY = "'Inter Display', Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"

els = []


def add(s):
    els.append(s)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=14, fill=INK, anchor="start", weight=400, ls=0, italic=False, extra=""):
    a = f' letter-spacing="{ls}"' if ls else ""
    a += ' font-style="italic"' if italic else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
        f'font-weight="{weight}"{a}{extra}>{esc(s)}</text>')


def rich(x, y, parts, size=15, anchor="middle", extra=""):
    """parts: list of (text, fill, weight)."""
    spans = "".join(f'<tspan fill="{f}" font-weight="{w}">{esc(t)}</tspan>' for t, f, w in parts)
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{extra}>{spans}</text>')


def tick(x, y, size=6):
    add(f'<line x1="{x - size:.1f}" y1="{y + size:.1f}" x2="{x + size:.1f}" y2="{y - size:.1f}" '
        f'stroke="{DIM}" stroke-width="1.4"/>')


def hdim(x0m, x1m, y, parts, estimated=False):
    a, b = X(x0m), X(x1m)
    dash = ' stroke-dasharray="5 4"' if estimated else ""
    col = INK3 if estimated else DIM
    add(f'<line x1="{a:.1f}" y1="{y}" x2="{b:.1f}" y2="{y}" stroke="{col}" stroke-width="1"{dash}/>')
    tick(a, y)
    tick(b, y)
    rich((a + b) / 2, y - 9, parts)


def vdim(xpx, z0m, z1m, label, side="left"):
    a, b = Z(z0m), Z(z1m)
    add(f'<line x1="{xpx:.1f}" y1="{a:.1f}" x2="{xpx:.1f}" y2="{b:.1f}" stroke="{DIM}" stroke-width="1"/>')
    tick(xpx, a)
    tick(xpx, b)
    tx = xpx - 11 if side == "left" else xpx + 11
    rich(tx, (a + b) / 2 + 5, [(label, INK, 600)], anchor="end" if side == "left" else "start")


# ---- floor zones ----------------------------------------------------------------------------
add(f'<rect x="{X(SF):.1f}" y="{Z(0):.1f}" width="{(GLX - SF) * S:.1f}" height="{D * S:.1f}" fill="{GOLF}"/>')
add(f'<rect x="{X(GLX):.1f}" y="{Z(0):.1f}" width="{(L - GLX) * S:.1f}" height="{D * S:.1f}" fill="{OTHER}"/>')

# faint 5 m grid, counted from the stage front and the top wall
add(f'<clipPath id="room"><rect x="{X(0):.1f}" y="{Z(0):.1f}" width="{L * S:.1f}" height="{D * S:.1f}"/></clipPath>')
grid = []
m = SF + 5
while m < L:
    grid.append(f'M{X(m):.1f} {Z(0):.1f}V{Z(D):.1f}')
    m += 5
m = 5
while m < D:
    grid.append(f'M{X(SF):.1f} {Z(m):.1f}H{X(L):.1f}')
    m += 5
add(f'<path d="{"".join(grid)}" stroke="{INK}" stroke-opacity="0.07" stroke-width="1" fill="none" clip-path="url(#room)"/>')

# ---- stage (with its curved front corners) and runway --------------------------------------
ct, cb = g["stage"]["corner_curves"]
p = [f"M{X(0):.1f} {Z(0):.1f}",
     f"H{X(SF + ct['out_from_front']):.1f}",
     f"A{ct['out_from_front'] * S:.1f} {ct['along_front'] * S:.1f} 0 0 1 {X(SF):.1f} {Z(ct['along_front']):.1f}",
     f"V{Z(D - cb['along_front']):.1f}",
     f"A{cb['out_from_front'] * S:.1f} {cb['along_front'] * S:.1f} 0 0 1 {X(SF + cb['out_from_front']):.1f} {Z(D):.1f}",
     f"H{X(0):.1f}Z"]
add(f'<path d="{"".join(p)}" fill="{STAGE}"/>')
add(f'<rect x="{X(SF) - 1:.1f}" y="{Z(RZ0):.1f}" width="{(RX1 - SF) * S + 1:.1f}" height="{(RZ1 - RZ0) * S:.1f}" fill="{STAGE}"/>')

cx, cy = X(SF / 2), Z(D / 2)
text(cx, cy, "STAGE", 20, "#FFFFFF", "middle", 600, 6, extra=f' transform="rotate(-90 {cx:.1f} {cy:.1f})"')
text(cx + 26, cy, "depth not measured", 12, "#FFFFFF", "middle", 400,
     extra=f' fill-opacity="0.6" transform="rotate(-90 {cx + 26:.1f} {cy:.1f})"')
rich(X((SF + RX1) / 2), Z((RZ0 + RZ1) / 2) + 5,
     [("RUNWAY", "#FFFFFF", 600), ("   raised, part of the stage   ·   ", "#AFBCCA", 400),
      (f"{RW['length']:.2f} × {RW['width']:.1f} m", "#FFFFFF", 600)], size=15, extra=' letter-spacing="0.4"')

# stairs and speaker stands, both sides of the runway
for it in g["runway_side_items"]["items"]:
    a, b = RX1 - it["from_tip"][1], RX1 - it["from_tip"][0]
    out = it["out"]
    for z0 in (RZ0 - out, RZ1):
        if it["type"] == "stairs":
            add(f'<rect x="{X(a):.1f}" y="{Z(z0):.1f}" width="{(b - a) * S:.1f}" height="{out * S:.1f}" fill="{STAIRS}"/>')
            tread, t = [], a + 0.35
            while t < b - 0.05:
                tread.append(f'M{X(t):.1f} {Z(z0):.1f}v{out * S:.1f}')
                t += 0.35
            add(f'<path d="{"".join(tread)}" stroke="#FFFFFF" stroke-opacity="0.75" stroke-width="1"/>')
        else:
            add(f'<rect x="{X(a):.1f}" y="{Z(z0):.1f}" width="{(b - a) * S:.1f}" height="{out * S:.1f}" fill="{BRASS}"/>')

# ---- LF platform and sound console ---------------------------------------------------------
lx0, lx1 = LF["x"]
lz0, lz1 = LF["z"]
add(f'<rect x="{X(lx0):.1f}" y="{Z(lz0):.1f}" width="{(lx1 - lx0) * S:.1f}" height="{(lz1 - lz0) * S:.1f}" '
    f'fill="{LFC}" stroke="{LF_EDGE}" stroke-width="1"/>')
text(X((lx0 + lx1) / 2), Z((lz0 + lz1) / 2) + 4, "LF platform", 12, INK2, "middle", 500)

sx0, sx1 = SC["x"]
sz0, sz1 = SC["z"]
add(f'<rect x="{X(sx0):.1f}" y="{Z(sz0):.1f}" width="{(sx1 - sx0) * S:.1f}" height="{(sz1 - sz0) * S:.1f}" '
    f'fill="#FFFFFF" stroke="{STAGE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
mx, mz = X((sx0 + sx1) / 2), Z((sz0 + sz1) / 2)
text(mx, mz - 8, "Sound", 15, INK, "middle", 600)
text(mx, mz + 11, "console", 15, INK, "middle", 600)
text(mx, mz + 32, "approx. size", 12, INK3, "middle")

# ---- golf limit -----------------------------------------------------------------------------
add(f'<line x1="{X(GLX):.1f}" y1="{Z(0):.1f}" x2="{X(GLX):.1f}" y2="{Z(D):.1f}" stroke="{GOLF_INK}" '
    f'stroke-width="2.5" stroke-dasharray="10 6"/>')
text(X(GLX), Z(0) - 16, "GOLF LIMIT", 12, GOLF_INK, "middle", 700, 1.6)

# ---- zone labels ----------------------------------------------------------------------------
gx = X((SF + RX1) / 2)
for zc, area in ((RZ0 / 2 + 0.3, AREA["beside_runway_top"]), ((RZ1 + D) / 2, AREA["beside_runway_bottom"])):
    text(gx, Z(zc), "MINI GOLF ZONE", 20, GOLF_INK, "middle", 600, 3)
    text(gx, Z(zc) + 26, f"{area:.0f} m² beside the runway", 14, GOLF_INK, "middle", 400, extra=' fill-opacity="0.8"')
ox = X((GLX + sx0) / 2)
text(ox, Z(5.2), "OTHER ACTIVITIES", 20, OTHER_INK, "middle", 600, 3)
text(ox, Z(5.2) + 26, "≈ 470 m², estimated", 14, INK3, "middle")

# ---- walls, with exits ----------------------------------------------------------------------
add(f'<rect x="{X(0):.1f}" y="{Z(0):.1f}" width="{L * S:.1f}" height="{D * S:.1f}" fill="none" '
    f'stroke="{WALL}" stroke-width="7" stroke-linejoin="miter"/>')


def gap_h(x0m, x1m, zm):          # opening in a top or bottom wall
    add(f'<rect x="{X(x0m):.1f}" y="{Z(zm) - 5:.1f}" width="{(x1m - x0m) * S:.1f}" height="10" fill="{PAPER}"/>')
    inside = OTHER if x0m >= GLX else GOLF
    y_in = Z(zm) if zm == 0 else Z(zm) - 5
    add(f'<rect x="{X(x0m):.1f}" y="{y_in:.1f}" width="{(x1m - x0m) * S:.1f}" height="5" fill="{inside}"/>')


def gap_v(z0m, z1m, xm):          # opening in the back wall
    add(f'<rect x="{X(xm) - 5:.1f}" y="{Z(z0m):.1f}" width="10" height="{(z1m - z0m) * S:.1f}" fill="{PAPER}"/>')
    add(f'<rect x="{X(xm) - 5:.1f}" y="{Z(z0m):.1f}" width="5" height="{(z1m - z0m) * S:.1f}" fill="{OTHER}"/>')


def swing(hx, hz, leaf_dx, leaf_dz, fx, fz, sweep):
    r = (abs(leaf_dx) + abs(leaf_dz)) * S
    add(f'<path d="M{X(hx):.1f} {Z(hz):.1f}l{leaf_dx * S:.1f} {leaf_dz * S:.1f}" stroke="{INK2}" stroke-width="1.4"/>')
    add(f'<path d="M{X(fx):.1f} {Z(fz):.1f}A{r:.1f} {r:.1f} 0 0 {sweep} {X(hx + leaf_dx):.1f} {Z(hz + leaf_dz):.1f}" '
        f'stroke="{INK3}" stroke-width="1" stroke-dasharray="3 3" fill="none"/>')


for d in g["doors"]:
    if d["wall"] == "top":
        a, b = d["x"]
        gap_h(a, b, 0)
        swing(a, 0, 0, b - a, b, 0, 1)
        text(X((a + b) / 2), Z(0) - 16, "EXIT", 11, INK3, "middle", 600, 1.4)
    elif d["wall"] == "bottom":
        a, b = d["x"]
        gap_h(a, b, D)
        swing(b, D, 0, -(b - a), a, D, 1)
        text(X((a + b) / 2), Z(D) + 24, "EXIT", 11, INK3, "middle", 600, 1.4)
    elif d["wall"] == "back":
        a, b = d["z"]
        gap_v(a, b, L)
        if (a + b) / 2 < D / 2:
            swing(L, a, -(b - a), 0, L, b, 1)
        else:
            swing(L, b, -(b - a), 0, L, a, 0)
        text(X(L) + 14, Z((a + b) / 2) + 4, "EXIT", 11, INK3, "start", 600, 1.4)

# ---- dimensions -----------------------------------------------------------------------------
# across the room, in the strip between the runway tip and the golf limit
cxm = GLX - 1.2
cpx = X(cxm)
for zz in (RZ0, RZ1):
    add(f'<line x1="{X(RX1) + 4:.1f}" y1="{Z(zz):.1f}" x2="{cpx + 8:.1f}" y2="{Z(zz):.1f}" stroke="{DIM}" '
        f'stroke-width="0.8" stroke-dasharray="2 3"/>')
add(f'<line x1="{X(lx0):.1f}" y1="{Z(lz0):.1f}" x2="{cpx - 8:.1f}" y2="{Z(lz0):.1f}" stroke="{DIM}" '
    f'stroke-width="0.8" stroke-dasharray="2 3"/>')
vdim(cpx, 0, RZ0, f"{RZ0:.2f} m")
vdim(cpx, RZ0, RZ1, f"{RZ1 - RZ0:.1f} m")
vdim(cpx, RZ1, lz0, f"{lz0 - RZ1:.2f} m")
vdim(cpx, lz0, lz1, f"{lz1 - lz0:.1f} m")

# overall width, outside the stage end
wpx = X(0) - 52
add(f'<line x1="{X(0) - 10:.1f}" y1="{Z(0):.1f}" x2="{wpx - 8:.1f}" y2="{Z(0):.1f}" stroke="{EXT}"/>')
add(f'<line x1="{X(0) - 10:.1f}" y1="{Z(D):.1f}" x2="{wpx - 8:.1f}" y2="{Z(D):.1f}" stroke="{EXT}"/>')
add(f'<line x1="{wpx:.1f}" y1="{Z(0):.1f}" x2="{wpx:.1f}" y2="{Z(D):.1f}" stroke="{DIM}" stroke-width="1"/>')
tick(wpx, Z(0))
tick(wpx, Z(D))
ty = Z(D / 2)
rich(wpx - 12, ty, [(f"{D:.1f} m", INK, 600), ("  wide", INK2, 400)], anchor="middle",
     extra=f' transform="rotate(-90 {wpx - 12:.1f} {ty:.1f})"')

# along the room, below it
r1, r2, r3 = Z(D) + 62, Z(D) + 118, Z(D) + 174
for xm, bottom in ((0, r1), (SF, r3), (RX1, r1), (GLX, r2), (L, r3)):
    add(f'<line x1="{X(xm):.1f}" y1="{Z(D) + 10:.1f}" x2="{X(xm):.1f}" y2="{bottom + 8:.1f}" stroke="{EXT}"/>')
add(f'<line x1="{X(RX1):.1f}" y1="{Z(RZ1):.1f}" x2="{X(RX1):.1f}" y2="{Z(D) - 4:.1f}" stroke="{DIM}" '
    f'stroke-width="0.8" stroke-dasharray="2 3"/>')
hdim(0, SF, r1, [("not measured", INK3, 400)], estimated=True)
hdim(SF, RX1, r1, [(f"{RW['length']:.2f} m", INK, 600), ("  ·  stage front to runway tip", INK2, 400)])
hdim(RX1, GLX, r1, [(f"{GLX - RX1:.2f} m", INK, 600)])
hdim(GLX, L, r1, [(f"≈ {L - GLX:.0f} m", INK3, 600), ("  ·  estimated", INK3, 400)], estimated=True)
hdim(SF, GLX, r2, [(f"{GLX - SF:.0f} m", INK, 600), ("  ·  stage front to golf limit", INK2, 400)])
hdim(SF, L, r3, [(f"≈ {BACK:.0f} m", INK3, 600), ("  ·  stage front to back wall, estimated", INK3, 400)],
     estimated=True)

# ---- title block ----------------------------------------------------------------------------
text(X(0), 96, "Auditorium floor plan", 40, INK, "start", 600, -0.4, extra=f' font-family="{DISPLAY}"')
text(X(0), 134, "Simplified plan for the countdown party  ·  measurements in metres  ·  stage on the left", 17, INK2)
add(f'<line x1="{X(0):.1f}" y1="166" x2="{X(L):.1f}" y2="166" stroke="{INK}" stroke-opacity="0.12"/>')

# scale bar, top right
sb1 = X(L)
sb0 = sb1 - 10 * S
add(f'<rect x="{sb0:.1f}" y="92" width="{5 * S:.1f}" height="7" fill="{INK}"/>')
add(f'<rect x="{sb0 + 5 * S:.1f}" y="92" width="{5 * S:.1f}" height="7" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>')
for i, lab in ((0, "0"), (5, "5"), (10, "10 m")):
    text(sb0 + i * S, 120, lab, 12, INK2, "middle" if i < 10 else "middle", 500)
text(sb1, 142, f"Updated {UPDATED}", 12, INK3, "end")

# ---- legend ---------------------------------------------------------------------------------
LY = r3 + 74
add(f'<line x1="{X(0):.1f}" y1="{LY - 32:.1f}" x2="{X(L):.1f}" y2="{LY - 32:.1f}" stroke="{INK}" stroke-opacity="0.12"/>')


def tw(s, size=14):
    return len(s) * size * 0.56


lx = X(0)
items = [
    ("Stage and runway (raised)", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" rx="2" fill="{STAGE}"/>'),
    ("Mini golf zone", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" rx="2" fill="{GOLF}" stroke="{GOLF_INK}" stroke-opacity="0.35"/>'),
    ("Other activities", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" rx="2" fill="{OTHER}" stroke="{OTHER_INK}" stroke-opacity="0.35"/>'),
    ("Golf limit", f'<line x1="{{x}}" y1="{{ym}}" x2="{{x24}}" y2="{{ym}}" stroke="{GOLF_INK}" stroke-width="2.5" stroke-dasharray="7 4"/>'),
    ("Speaker stand, 0.515 m out", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" rx="2" fill="{BRASS}"/>'),
    ("Stairs", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" rx="2" fill="{STAIRS}"/>'
               f'<path d="M{{x8}} {{y}}v14M{{x16}} {{y}}v14" stroke="#FFFFFF" stroke-opacity="0.75"/>'),
    ("Exit, approximate", f'<path d="M{{x}} {{y14}}h3M{{x21}} {{y14}}h3" stroke="{WALL}" stroke-width="3"/>'
                          f'<path d="M{{x3}} {{y14}}v-18" stroke="{INK2}" stroke-width="1.4"/>'
                          f'<path d="M{{x21}} {{y14}}A18 18 0 0 0 {{x3}} {{ym4}}" stroke="{INK3}" stroke-dasharray="3 3" fill="none"/>'),
    ("5 m grid", f'<rect x="{{x}}" y="{{y}}" width="24" height="14" fill="{PAPER}" stroke="{INK}" stroke-opacity="0.18"/>'
                 f'<path d="M{{x12}} {{y}}v14M{{x}} {{ym}}h24" stroke="{INK}" stroke-opacity="0.18"/>'),
]
for label, sw in items:
    y = LY - 11
    add(sw.format(x=f"{lx:.1f}", y=f"{y:.1f}", ym=f"{y + 7:.1f}", y14=f"{y + 14:.1f}", y1=f"{y + 1:.1f}", ym4=f"{y - 4:.1f}", x3=f"{lx + 3:.1f}", x21=f"{lx + 21:.1f}",
                  x4=f"{lx + 4:.1f}", x8=f"{lx + 8:.1f}", x12=f"{lx + 12:.1f}", x16=f"{lx + 16:.1f}",
                  x17=f"{lx + 17:.1f}", x24=f"{lx + 24:.1f}"))
    text(lx + 34, LY + 1, label, 14, INK2)
    lx += 34 + tw(label) + 34

FY = LY + 44
rich(X(0), FY, [("Measured with a tape by the team on 18 Nov 2026.", INK2, 400),
                ("  Figures marked ≈ are estimates; dashed lines are estimated or not measured.", INK3, 400)],
     size=13, anchor="start")
rich(X(0), FY + 22, [("Not yet measured: stage depth, the console's size, the LF platform's length, "
                      "and where the stairs, speaker stands and exits sit. Check on site before building to them.",
                      INK3, 400)], size=13, anchor="start")

# ---- write ----------------------------------------------------------------------------------
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
       f'font-family="{FONT}" style="font-variant-numeric: tabular-nums">\n'
       f'<title>Auditorium floor plan</title>\n'
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>\n' + "\n".join(els) + "\n</svg>\n")
os.makedirs(OUT, exist_ok=True)
base = os.path.join(OUT, "auditorium-plan-clean")
open(base + ".svg", "w").write(svg)

with tempfile.TemporaryDirectory() as td:
    html = os.path.join(td, "page.html")
    open(html, "w").write(
        '<!doctype html><html><head><meta charset="utf-8"><style>'
        '@page{size:420mm 297mm;margin:0}html,body{margin:0;width:100%;height:100%;background:' + PAPER + '}'
        'svg{display:block;width:100%;height:100%}</style></head><body>' + svg + '</body></html>')
    js = os.path.join(td, "r.js")
    open(js, "w").write(
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:2}});"
        f"await p.goto('file://{html}');await p.evaluate(()=>document.fonts.ready);"
        f"await p.screenshot({{path:{json.dumps(os.path.abspath(base + '.png'))}}});"
        f"await p.pdf({{path:{json.dumps(os.path.abspath(base + '.pdf'))},width:'420mm',height:'297mm',printBackground:true}});"
        "await b.close();})();")
    subprocess.run(["node", js], check=True)
print(f"wrote {base}.svg, .png, .pdf")
