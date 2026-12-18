#!/usr/bin/env python3
"""One plywood cutting sheet for every hole so far: an order summary on top, then each hole's cutting diagram.
Usage:  python3 tools/make_cut_list.py
Writes: for-the-carpenter/all-holes.svg and .png
The diagrams come from tools/make_yard_sheets.py (hole 1), tools/make_hole02_sheets.py (hole 2), tools/make_hole04_build.py (hole 4),
tools/make_hole05_build.py (hole 5), tools/make_hole06_build.py (hole 6), tools/make_hole07_build.py (hole 7) and tools/make_hole08_build.py (hole 8): change a size
there, re-run those and then this. The text version is for-the-carpenter/README.md; keep the two in step.
PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_yard_sheets as Y          # noqa: E402
import make_hole02_sheets as H2M      # noqa: E402
import make_hole03_sheet as H3M       # noqa: E402
import make_hole04_build as H4M       # noqa: E402
import make_hole05_build as H5M       # noqa: E402
import make_hole06_build as H6M       # noqa: E402
import make_hole07_build as H7M       # noqa: E402
import make_hole08_build as H8M       # noqa: E402

from make_yard_sheets import ROOT, INK, INK2, EST, PRICES, t, render, wrap_svg  # noqa: E402

# (hole, status, sheets of 12 mm, sheets of 3.6 mm, the hole's cutting-diagram builder, id prefix for its patterns)
HOLES = [
    ("Hole 1, Statue of Liberty", "settled 16 Dec: cut it", 2, 1, Y.cut_sheets, "p1"),
    ("Hole 2, Bike wheels", "settled 16 Dec: cut it (measure the wheels before cutting the slots)", 4, 0, H2M.cut_sheets, "p2"),
    ("Hole 3, Loop", "settled 17 Dec: cut it (measure the car: tops 173 and 159 long)", 2, 0, H3M.cut_sheets, "p3"),
    ("Hole 4, the Subway Car", "settled 17 Dec: cut it", len(H4M.pack()), 0,
     H4M.cutting_sheet, "p4"),
    ("Hole 5, the Arcade Board", "settled 17 Dec: cut it", 2, 1,
     H5M.cutting_sheet, "p5"),
    ("Hole 6, Pipes", "build OK'd 17 Dec, with the four play fixes: cut it", len(H6M.pack()), 0,
     H6M.cutting_sheet, "p6"),
    ("Hole 7, the Bridge", "build OK'd 17 Dec, bridge 20 wide: cut it", len(H7M.pack()), 0,
     H7M.cutting_sheet, "p7"),
    ("Hole 8, Midnight Pinball", "chosen 18 Dec, Rev 08 sheets B7 + B8: cut after the full-size mock-up", len(H8M.pack()), 0,
     H8M.cutting_sheet, "p8"),
]


def nest(svg, x, y, prefix, hole_label):
    """Put one hole's whole diagram inside the sheet at (x, y), with its pattern ids made unique."""
    svg = svg.replace('id="h', f'id="{prefix}').replace('url(#h', f'url(#{prefix}')
    svg = svg.replace(">Sheet ", f">{hole_label} · sheet ")
    svg = svg.replace(">12 mm sheet", f">{hole_label} · 12 mm sheet").replace(">3.6 mm sheet", f">{hole_label} · 3.6 mm sheet")
    return svg.replace("<svg ", f'<svg x="{x}" y="{y}" ', 1)


def cut_list():
    n12 = sum(h[2] for h in HOLES)
    n36 = sum(h[3] for h in HOLES)
    total = n12 * PRICES["12"] + n36 * PRICES["3.6"]
    head = [
        t(40, 50, "Plywood cut list: every hole so far (16 Dec). All sizes in cm", 28, INK, weight="bold"),
        t(40, 84, f"Buy: {n12} sheets of 12 mm and {n36} of 3.6 mm plywood, each 122 × 244 cm: S${total:.2f} incl. GST at "
                  "Sing Mah Hup Kee's prices (1078 Eunos Ave 6).", 16, INK),
        t(40, 108, "The shop makes the straight cuts (squares, strips, pieces across the sheet). At home: the island circle, "
                   "the diagonals, arcs, short trims and the cup holes. Saw cuts allow 0.3–0.4 cm.", 15, INK2),
    ]
    y = 140
    for i, (name, status, a, b, _, _) in enumerate(HOLES):
        mat = f"{a} × 12 mm" + (f" + {b} × 3.6 mm" if b else "")
        cost = a * PRICES["12"] + b * PRICES["3.6"]
        head.append(t(40, y + i * 24, f"• {name}: {mat} (S${cost:.2f}); {status}.", 15, INK if "cut it" in status else EST))
    y0 = y + len(HOLES) * 24 + 20
    body, w, oy = list(head), 0, y0
    for (name, status, a, b, build, prefix) in HOLES:
        svg, sw, sh = build()
        body.append(f'<line x1="30" y1="{oy+4}" x2="{sw+20}" y2="{oy+4}" stroke="{INK2}" stroke-width="3"/>')
        body.append(nest(svg, 0, oy + 10, prefix, name.split(",")[0]))
        oy += sh + 30
        w = max(w, sw)
    return wrap_svg(w + 20, oy, "Plywood cut list, all holes", body), w + 20, oy


if __name__ == "__main__":
    svg, w, h = cut_list()
    render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", "all-holes"))
