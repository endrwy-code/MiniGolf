#!/usr/bin/env python3
"""Hole 10: the quarter pipe's rib (former) template, as a drawing and as a full-size print on A4.

Usage:  python3 tools/make_hole10_template.py
Writes: holes/10-quarter-pipe/rib-template.svg and .png   the rib, dimensioned, with a table of heights to mark it out
        holes/10-quarter-pipe/rib-template-A4.pdf         the rib at full size on A4 pages (print at 100%, tape together)

The rib is 12 mm plywood standing on the floor. u runs from its back edge toward the lane, z up from the floor (cm).
The curve: centre on the rib's front edge, RF up; radius RF = 40 (finished) + 0.36 (skin) + 0.8 (grass). A solid strip
BACK wide stays behind the curve so the upright lip has wood to screw into. PNG and PDF need node and Playwright.
"""
import json, math, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, t, dim, render, wrap_svg  # noqa: E402

R_FIN, SKIN, GRASS = 40, 0.36, 0.8
DECK = 10                       # the lane's plywood top above the floor; the lane is skinned too, so the curve starts here
LIP = 10                        # upright lip above the curve
BACK = 6                        # solid wood behind the curve
RF = round(R_FIN + SKIN + GRASS, 2)           # 41.16
W = round(BACK + RF, 1)                       # 47.2
CZ = DECK + RF                                # 51.16: the curve's centre height (on the rib's front edge)
H = round(CZ + LIP, 1)                        # 61.2
OUT = os.path.join(ROOT, "holes", "10-quarter-pipe")


def outline(n=60):
    """The rib's outline (u, z), clockwise from the back bottom corner."""
    pts = [(0, 0), (W, 0), (W, DECK)]
    for i in range(1, n + 1):                 # from the foot (front, DECK) up to the top of the curve (u = BACK, z = CZ)
        a = math.pi / 2 * i / n
        pts.append((W - RF * math.sin(a), CZ - RF * math.cos(a)))
    pts += [(BACK, H), (0, H)]
    return pts


def height_at(d):
    """Height of the curve d cm back from the rib's front edge."""
    return CZ - math.sqrt(max(RF * RF - d * d, 0))


def drawing():
    Wd, Hd = 1500, 1150
    S, ox, oy = 11.0, 140, 1020
    X = lambda u: ox + u * S
    Z = lambda z: oy - z * S
    b = [t(40, 46, "Hole 10: quarter-pipe rib (former) template, 12 mm plywood (cm)", 26, INK, weight="bold"),
         t(40, 74, f"Make 12, one every 33 along the lane (4 per 100 cm module). Finished curve radius {R_FIN} after the 3.6 mm skin and 8 mm grass. "
                   "Full-size print: rib-template-A4.pdf.", 14, INK2)]
    pts = outline()
    b.append('<polygon points="' + " ".join(f"{X(u):.1f},{Z(z):.1f}" for u, z in pts) + f'" fill="#e8d3ad" stroke="{INK}" stroke-width="2"/>')
    # finished surface (dashed)
    fin = [(W - R_FIN * math.sin(a), CZ - R_FIN * math.cos(a)) for a in [math.pi / 2 * i / 40 for i in range(41)]]
    b.append('<polyline points="' + " ".join(f"{X(u + 0):.1f},{Z(z + 0):.1f}" for u, z in [(W - (R_FIN) * math.sin(a), CZ - R_FIN * math.cos(a)) for a in [math.pi / 2 * i / 40 for i in range(41)]]) +
             '" fill="none" stroke="#3f7f32" stroke-width="2" stroke-dasharray="6 5"/>')
    b.append(t(X(W - 14), Z(DECK + 12), "finished surface (skin + grass), radius 40", 12, "#3f7f32", "end"))
    # compass centre and string
    b.append(f'<circle cx="{X(W):.1f}" cy="{Z(CZ):.1f}" r="6" fill="#c0392b"/>')
    b.append(f'<line x1="{X(W):.1f}" y1="{Z(CZ):.1f}" x2="{X(W - RF * math.sin(math.radians(40))):.1f}" y2="{Z(CZ - RF * math.cos(math.radians(40))):.1f}" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(t(X(W) + 12, Z(CZ) + 5, f"compass pin: on the front edge, {CZ:.1f} up", 13, "#c0392b", weight="bold"))
    b.append(t(X(W) + 12, Z(CZ) + 22, f"string {RF:.1f} (pin to pencil)", 13, "#c0392b"))
    # dims
    b.append(dim(X(0), Z(0) + 40, X(W), Z(0) + 40, f"{W:g}", 14, INK2, size=14))
    b.append(dim(X(0) - 40, Z(0), X(0) - 40, Z(H), f"{H:g}", 14, INK2, size=14, side=-1))
    b.append(dim(X(W) + 40, Z(0), X(W) + 40, Z(DECK), f"{DECK:g} (front edge)", 14, INK2, size=13))
    b.append(dim(X(0), Z(H) - 24, X(BACK), Z(H) - 24, f"{BACK:g}", -10, INK2, size=13))
    b.append(dim(X(BACK) + 18, Z(CZ), X(BACK) + 18, Z(H), f"lip {LIP:g}", 12, INK2, size=13))
    b.append(t(X(BACK / 2), Z(H / 2), "back: the 12 mm back wall screws on here", 12, INK2, "middle", extra=f'transform="rotate(-90 {X(BACK / 2):.1f} {Z(H / 2):.1f})"'))
    b.append(t(X(W * 0.62), Z(6), "stands on the floor", 12, INK3, "middle"))
    # offsets table
    tx, ty = 1010, 330
    b.append(t(tx, ty, "Or mark it without a string: the curve's height", 16, INK, weight="bold"))
    b.append(t(tx, ty + 22, "measured back from the front edge (cm). Join the marks with a bent batten.", 13, INK2))
    b.append(t(tx, ty + 52, "back from the front edge", 13, INK3, weight="bold"))
    b.append(t(tx + 230, ty + 52, "height above the floor", 13, INK3, weight="bold"))
    rows = [0, 5, 10, 15, 20, 25, 30, 33, 36, 38, 40, RF]
    for i, d in enumerate(rows):
        y = ty + 78 + i * 23
        b.append(t(tx, y, f"{d:g}", 14, INK2))
        b.append(t(tx + 230, y, f"{height_at(d):.1f}", 14, INK, weight="bold"))
    notes = ["Cut one with a jigsaw, check it against a straight edge and the table,",
             "then trace it for the other eleven. Sand the curve smooth: the skin",
             "takes the shape of every bump. Cut slowly near the top, where the",
             "curve turns upright."]
    for i, n_ in enumerate(notes):
        b.append(t(tx, ty + 78 + len(rows) * 23 + 24 + i * 20, n_, 13, INK2))
    return wrap_svg(Wd, Hd, "Hole 10 rib template", b), Wd, Hd


def a4_pages():
    """Full-size tiles: each A4 page shows a 180 x 260 mm window of the rib, with overlap marks."""
    tw, th = 18.0, 26.0                       # cm per tile
    cols, rows = math.ceil(W / tw), math.ceil(H / th)
    pts = outline(120)
    pages = []
    for r in range(rows):
        for c in range(cols):
            u0, z1 = c * tw, H - r * th          # tile's left edge, top edge (in rib coordinates)
            # page: 210 x 297 mm; tile drawn from (15, 18) mm; 1 cm = 10 mm
            X = lambda u: 15 + (u - u0) * 10
            Z = lambda z: 18 + (z1 - z) * 10
            poly = " ".join(f"{X(u):.2f},{Z(z):.2f}" for u, z in pts)
            body = [f'<rect x="15" y="18" width="{tw * 10}" height="{th * 10}" fill="none" stroke="#999" stroke-width="0.3" stroke-dasharray="2 2"/>',
                    f'<clipPath id="c"><rect x="15" y="18" width="{tw * 10}" height="{th * 10}"/></clipPath>',
                    f'<g clip-path="url(#c)"><polygon points="{poly}" fill="#f1e4c8" stroke="#000" stroke-width="0.6"/>',
                    f'<circle cx="{X(W):.2f}" cy="{Z(CZ):.2f}" r="1.5" fill="#c0392b"/></g>',
                    f'<text x="15" y="12" font-size="5" font-family="Helvetica,Arial">Hole 10 rib template, full size. Page row {r + 1} of {rows}, '
                    f'column {c + 1} of {cols}. Print at 100% (no scaling).</text>',
                    f'<text x="15" y="286" font-size="3.2" font-family="Helvetica,Arial">Line up the dashed page edges with the next pages. '
                    f'Rib {W:g} wide x {H:g} tall; red dot = compass pin ({CZ:.1f} up, string {RF:.1f}).</text>',
                    '<rect x="155" y="283" width="40" height="10" fill="none" stroke="#000" stroke-width="0.4"/>',
                    '<text x="155" y="281.5" font-size="3" font-family="Helvetica,Arial">check: this box is 40 x 10 mm</text>']
            pages.append('<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">' + "".join(body) + "</svg>")
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}html,body{margin:0}'
            'svg{display:block;page-break-after:always}</style></head><body>' + "".join(pages) + "</body></html>")
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "p.html")
        open(hp, "w").write(html)
        js = os.path.join(td, "r.js")
        out = os.path.join(OUT, "rib-template-A4.pdf")
        open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                            f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(out)},format:'A4',printBackground:true,"
                            "margin:{top:'0',right:'0',bottom:'0',left:'0'}});await b.close();})();")
        subprocess.run(["node", js], check=True)
    print("wrote", out, f"({len(pages)} pages, {cols} x {rows})")


if __name__ == "__main__":
    print(f"rib {W} wide x {H} tall; compass pin on the front edge {CZ:.2f} up, string {RF}")
    for d in (0, 10, 20, 30, 40, RF):
        print(f"  {d:5.1f} back from the front: {height_at(d):.1f} up")
    svg, w, h = drawing()
    render(svg, w, h, os.path.join(OUT, "rib-template"))
    a4_pages()
