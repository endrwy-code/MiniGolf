#!/usr/bin/env python3
"""Clean, general-use floor plan of the auditorium (A3 landscape): the room and its measurements only.

    python3 archive/tools/make_floorplan_clean.py [archive/floorplan/auditorium-dimensions.json] [floorplan]

Writes auditorium-plan-clean.svg, .png (2x) and .pdf (A3 landscape) into the output folder.
Reads every position from the geometry file, so re-run it after new measurements.

Not tied to any one activity: no golf zone, no legend, no notes. Estimates still carry "≈" and
are drawn dashed and grey, so nothing estimated reads as measured. No cables, power or network
details: those stay internal. The working plan with all the caveats is archive/tools/make_floorplan.py.
"""
import json
import os
import subprocess
import sys
import tempfile

GEOM = sys.argv[1] if len(sys.argv) > 1 else "archive/floorplan/auditorium-dimensions.json"
OUT = sys.argv[2] if len(sys.argv) > 2 else "floorplan"
UPDATED = "4 Dec 2026"

g = json.load(open(GEOM))
L = g["auditorium"]["length_x"]
D = g["auditorium"]["width_z"]
SF = g["stage"]["front_x"]
RW = g["runway"]
RX1 = RW["x"][1]
RZ0, RZ1 = RW["z"]
LF = g["lf_platform"]
SC = g["sound_console"]
BACK = g["auditorium"]["back_wall_from_stage_front"]

# ---- canvas: A3 landscape proportion -------------------------------------------------------
W, H = 2000, 1414
S = 32.0                      # px per metre
OX = (W - L * S) / 2          # the stage-end wall
OY = 322                      # the top wall


def X(m):
    return OX + m * S


def Z(m):
    return OY + m * S


# ---- palette --------------------------------------------------------------------------------
PAPER = "#FCFBF9"
FLOOR = "#EFECE6"
INK = "#1D232A"
INK2 = "#5B6470"
INK3 = "#979EA7"
WALL = "#1D232A"
STAGE = "#2B3A4A"
BRASS = "#B98B4E"
STAIRS = "#8D9BAA"
LFC = "#DDD5C8"
LF_EDGE = "#C5B9A6"
DIM = "#4A525C"
EXT = "#C9CED4"
FONT = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
DISPLAY = "'Inter Display', Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"

els = []


def add(s):
    els.append(s)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=14, fill=INK, anchor="start", weight=400, ls=0, extra=""):
    a = f' letter-spacing="{ls}"' if ls else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
        f'font-weight="{weight}"{a}{extra}>{esc(s)}</text>')


def rich(x, y, parts, size=15, anchor="middle", extra=""):
    """parts: list of (text, fill, weight)."""
    spans = "".join(f'<tspan fill="{f}" font-weight="{w}">{esc(t)}</tspan>' for t, f, w in parts)
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" xml:space="preserve"{extra}>{spans}</text>')


def tick(x, y, size=6, col=DIM):
    add(f'<line x1="{x - size:.1f}" y1="{y + size:.1f}" x2="{x + size:.1f}" y2="{y - size:.1f}" '
        f'stroke="{col}" stroke-width="1.4"/>')


def hdim(x0m, x1m, y, parts, estimated=False):
    a, b = X(x0m), X(x1m)
    dash = ' stroke-dasharray="5 4"' if estimated else ""
    col = INK3 if estimated else DIM
    add(f'<line x1="{a:.1f}" y1="{y}" x2="{b:.1f}" y2="{y}" stroke="{col}" stroke-width="1"{dash}/>')
    tick(a, y, col=col)
    tick(b, y, col=col)
    rich((a + b) / 2, y - 10, parts, size=16)


def vdim(xpx, z0m, z1m, label):
    a, b = Z(z0m), Z(z1m)
    add(f'<line x1="{xpx:.1f}" y1="{a:.1f}" x2="{xpx:.1f}" y2="{b:.1f}" stroke="{DIM}" stroke-width="1"/>')
    tick(xpx, a)
    tick(xpx, b)
    rich(xpx - 12, (a + b) / 2 + 5, [(label, INK, 600)], size=16, anchor="end")


# ---- floor ----------------------------------------------------------------------------------
add(f'<rect x="{X(0):.1f}" y="{Z(0):.1f}" width="{L * S:.1f}" height="{D * S:.1f}" fill="{FLOOR}"/>')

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
text(cx, cy + 7, "STAGE", 22, "#FFFFFF", "middle", 600, 7, extra=f' transform="rotate(-90 {cx:.1f} {cy + 7:.1f})"')
rich(X((SF + RX1) / 2), Z((RZ0 + RZ1) / 2) + 6,
     [("RUNWAY", "#FFFFFF", 600), ("     ", "#FFFFFF", 400),
      (f"{RW['length']:.2f} × {RW['width']:.1f} m", "#C3CDD8", 500)], size=16, extra=' letter-spacing="1"')

# stairs and speaker stands, both sides of the runway
stand_x, stair_x = [], []
for it in g["runway_side_items"]["items"]:
    a, b = RX1 - it["from_tip"][1], RX1 - it["from_tip"][0]
    out = it["out"]
    (stair_x if it["type"] == "stairs" else stand_x).append((a, b))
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
out = g["runway_side_items"]["items"][0]["out"]
ly = Z(RZ0 - out) - 10
for a, b in stair_x:
    text(X((a + b) / 2), ly, "Stairs", 13, INK2, "middle", 500)
for a, b in stand_x:
    text(X((a + b) / 2), ly, "Speaker", 13, INK2, "middle", 500)
# the measured 0.515 m, called out once on the stand nearest the tip
a, b = min(stand_x, key=lambda ab: RX1 - ab[1])
bx = X(b) + 8
add(f'<line x1="{X(b):.1f}" y1="{Z(RZ1 + out):.1f}" x2="{bx + 4:.1f}" y2="{Z(RZ1 + out):.1f}" stroke="{DIM}" stroke-width="0.8"/>')
add(f'<line x1="{bx:.1f}" y1="{Z(RZ1):.1f}" x2="{bx:.1f}" y2="{Z(RZ1 + out):.1f}" stroke="{DIM}" stroke-width="1"/>')
tick(bx, Z(RZ1), 4)
tick(bx, Z(RZ1 + out), 4)
text(bx + 9, Z(RZ1 + out) + 5, f"{out:.3f} m", 14, INK, "start", 600)

# ---- LF platform and sound console ---------------------------------------------------------
lx0, lx1 = LF["x"]
lz0, lz1 = LF["z"]
add(f'<rect x="{X(lx0):.1f}" y="{Z(lz0):.1f}" width="{(lx1 - lx0) * S:.1f}" height="{(lz1 - lz0) * S:.1f}" '
    f'fill="{LFC}" stroke="{LF_EDGE}" stroke-width="1"/>')
text(X((lx0 + lx1) / 2), Z((lz0 + lz1) / 2) + 5, "LF platform", 13, INK2, "middle", 500)

sx0, sx1 = SC["x"]
sz0, sz1 = SC["z"]
add(f'<rect x="{X(sx0):.1f}" y="{Z(sz0):.1f}" width="{(sx1 - sx0) * S:.1f}" height="{(sz1 - sz0) * S:.1f}" '
    f'fill="#FFFFFF" stroke="{STAGE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
mx, mz = X((sx0 + sx1) / 2), Z((sz0 + sz1) / 2)
text(mx, mz - 8, "Sound", 16, INK, "middle", 600)
text(mx, mz + 12, "console", 16, INK, "middle", 600)
text(mx, mz + 34, "≈ size", 13, INK3, "middle")

# ---- walls, with exits ----------------------------------------------------------------------
add(f'<rect x="{X(0):.1f}" y="{Z(0):.1f}" width="{L * S:.1f}" height="{D * S:.1f}" fill="none" '
    f'stroke="{WALL}" stroke-width="7" stroke-linejoin="miter"/>')


def gap_h(x0m, x1m, zm):          # opening in a top or bottom wall
    add(f'<rect x="{X(x0m):.1f}" y="{Z(zm) - 5:.1f}" width="{(x1m - x0m) * S:.1f}" height="10" fill="{PAPER}"/>')
    y_in = Z(zm) if zm == 0 else Z(zm) - 5
    add(f'<rect x="{X(x0m):.1f}" y="{y_in:.1f}" width="{(x1m - x0m) * S:.1f}" height="5" fill="{FLOOR}"/>')


def gap_v(z0m, z1m, xm):          # opening in the back wall
    add(f'<rect x="{X(xm) - 5:.1f}" y="{Z(z0m):.1f}" width="10" height="{(z1m - z0m) * S:.1f}" fill="{PAPER}"/>')
    add(f'<rect x="{X(xm) - 5:.1f}" y="{Z(z0m):.1f}" width="5" height="{(z1m - z0m) * S:.1f}" fill="{FLOOR}"/>')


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
        text(X((a + b) / 2), Z(0) - 16, "EXIT", 12, INK3, "middle", 600, 1.5)
    elif d["wall"] == "bottom":
        a, b = d["x"]
        gap_h(a, b, D)
        swing(b, D, 0, -(b - a), a, D, 1)
        text(X((a + b) / 2), Z(D) + 26, "EXIT", 12, INK3, "middle", 600, 1.5)
    elif d["wall"] == "back":
        a, b = d["z"]
        gap_v(a, b, L)
        if (a + b) / 2 < D / 2:
            swing(L, a, -(b - a), 0, L, b, 1)
        else:
            swing(L, b, -(b - a), 0, L, a, 0)
        text(X(L) + 14, Z((a + b) / 2) + 4, "EXIT", 12, INK3, "start", 600, 1.5)

# ---- dimensions -----------------------------------------------------------------------------
# across the room, just past the runway tip, ending at the LF platform's face
cpx = X((RX1 + lx0) / 2 + 0.6)
for zz in (RZ0, RZ1):
    add(f'<line x1="{X(RX1) + 4:.1f}" y1="{Z(zz):.1f}" x2="{cpx + 8:.1f}" y2="{Z(zz):.1f}" stroke="{DIM}" '
        f'stroke-width="0.8" stroke-dasharray="2 3"/>')
add(f'<line x1="{X(lx0) - 4:.1f}" y1="{Z(lz0):.1f}" x2="{cpx - 8:.1f}" y2="{Z(lz0):.1f}" stroke="{DIM}" '
    f'stroke-width="0.8" stroke-dasharray="2 3"/>')
vdim(cpx, 0, RZ0, f"{RZ0:.2f} m")
vdim(cpx, RZ0, RZ1, f"{RZ1 - RZ0:.1f} m")
vdim(cpx, RZ1, lz0, f"{lz0 - RZ1:.2f} m")
vdim(cpx, lz0, lz1, f"{lz1 - lz0:.1f} m")

# overall width, outside the stage end
wpx = X(0) - 52
for zz in (0, D):
    add(f'<line x1="{X(0) - 10:.1f}" y1="{Z(zz):.1f}" x2="{wpx - 8:.1f}" y2="{Z(zz):.1f}" stroke="{EXT}"/>')
add(f'<line x1="{wpx:.1f}" y1="{Z(0):.1f}" x2="{wpx:.1f}" y2="{Z(D):.1f}" stroke="{DIM}" stroke-width="1"/>')
tick(wpx, Z(0))
tick(wpx, Z(D))
ty = Z(D / 2)
text(wpx - 12, ty, f"{D:.1f} m", 16, INK, "middle", 600, extra=f' transform="rotate(-90 {wpx - 12:.1f} {ty:.1f})"')

# along the room, below it
r1, r2 = Z(D) + 70, Z(D) + 130
for xm, bottom in ((0, r1), (SF, r2), (RX1, r1), (L, r2)):
    add(f'<line x1="{X(xm):.1f}" y1="{Z(D) + 10:.1f}" x2="{X(xm):.1f}" y2="{bottom + 8:.1f}" stroke="{EXT}"/>')
add(f'<line x1="{X(RX1):.1f}" y1="{Z(RZ1):.1f}" x2="{X(RX1):.1f}" y2="{Z(D) - 4:.1f}" stroke="{DIM}" '
    f'stroke-width="0.8" stroke-dasharray="2 3"/>')
hdim(0, SF, r1, [("not measured", INK3, 400)], estimated=True)
hdim(SF, RX1, r1, [(f"{RW['length']:.2f} m", INK, 600), ("   stage front to runway tip", INK2, 400)])
hdim(RX1, BACK + SF, r1, [(f"≈ {BACK - RW['length']:.1f} m", INK3, 600), ("   runway tip to back wall", INK3, 400)],
     estimated=True)
hdim(SF, BACK + SF, r2, [(f"≈ {BACK:.0f} m", INK3, 600), ("   stage front to back wall", INK3, 400)], estimated=True)

# ---- title ----------------------------------------------------------------------------------
text(X(0), 166, "Auditorium floor plan", 42, INK, "start", 600, -0.4, extra=f' font-family="{DISPLAY}"')
rich(X(0), 206, [("Measurements in metres", INK2, 400), ("     ≈  estimated, not yet measured", INK3, 400)],
     size=17, anchor="start")
add(f'<line x1="{X(0):.1f}" y1="236" x2="{X(L):.1f}" y2="236" stroke="{INK}" stroke-opacity="0.12"/>')

# scale bar, top right
sb1 = X(L)
sb0 = sb1 - 10 * S
add(f'<rect x="{sb0:.1f}" y="158" width="{5 * S:.1f}" height="7" fill="{INK}"/>')
add(f'<rect x="{sb0 + 5 * S:.1f}" y="158" width="{5 * S:.1f}" height="7" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>')
for i, lab in ((0, "0"), (5, "5"), (10, "10 m")):
    text(sb0 + i * S, 186, lab, 12, INK2, "middle", 500)
text(sb1, 208, f"Updated {UPDATED}", 12, INK3, "end")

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
