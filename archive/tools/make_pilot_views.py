#!/usr/bin/env python3
"""Render pictures of the pilot hole's simple 3D model (archive/pilot/hole8-model.scad) into one sheet.

    python3 archive/tools/make_pilot_views.py      # writes archive/pilot/hole8-3d-views.png

Needs OpenSCAD (set OPENSCAD if it isn't on PATH); on Linux without a display it uses xvfb-run.
The model is for picturing the hole, not for building it: the sizes come from
archive/pilot/hole8-step-by-step.md, and the build sheets are the drawings to work from.
"""
import os
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAD = os.path.join(ROOT, "pilot", "hole8-model.scad")
OUT = os.path.join(ROOT, "pilot", "hole8-3d-views.png")

# (view, camera eye x,y,z, centre x,y,z, caption)
VIEWS = [
    ("hole", (-1900, -1600, 2100, 1900, 520, 250), "1  From behind the tee: the low tee rail and tee marks, the cart across the lane with its opening, the funnel beyond"),
    ("hole", (5900, -1500, 2000, 2500, 450, 250), "2  From the cup end: the channel and cup, the bun lids, the cart's frame from behind"),
    ("hole", (3300, -1500, 1500, 1640, 450, 380), "3  The cart from the cup side: four frame strips, two uprights, foot plates on the rails"),
    ("hole", (1830, -260, 7600, 1830, 450, 0), "4  From above: tee (blue), junior tee in line with the opening, funnel to the cup"),
    ("deck", (-1700, -2100, 1900, 1250, 450, 60), "5  How a deck module is built: ribs (doubled at the edges and ends), EVA pads, the top glued and screwed along the rib lines (red), rail on the side"),
]


def main():
    exe = os.environ.get("OPENSCAD") or shutil.which("openscad")
    if not exe:
        sys.exit("OpenSCAD not found")
    xvfb = shutil.which("xvfb-run") if sys.platform.startswith("linux") else None
    tmp = os.path.join(ROOT, "pilot", ".views")
    os.makedirs(tmp, exist_ok=True)
    tiles = []
    for i, (view, cam, caption) in enumerate(VIEWS):
        png = os.path.join(tmp, f"v{i}.png")
        cmd = ([xvfb, "-a"] if xvfb else []) + [
            exe, "-q", "-D", f'view="{view}"', "--camera=" + ",".join(str(c) for c in cam),
            "--imgsize=1500,950", "--colorscheme=Tomorrow", "--projection=p", "-o", png, SCAD]
        subprocess.run(cmd, check=True, capture_output=True)
        tiles.append((Image.open(png).convert("RGB"), caption))
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    tw, th, cap = 1500, 950, 50
    cols = 2
    rows = (len(tiles) + 1 + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + cap) + 80), "white")
    d = ImageDraw.Draw(sheet)
    d.text((24, 20), "Hole 8, Hot Dog Cart: the pilot hole in 3D (a picture to understand it; build from the step-by-step file and build sheets)",
           fill="#222", font=big)
    for i, (im, caption) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + cap) + 80
        sheet.paste(im, (x, y))
        d.text((x + 20, y + th + 8), caption, fill="#222", font=font)
    # legend in the last cell
    i = len(tiles)
    x, y = (i % cols) * tw + 60, (i // cols) * (th + cap) + 140
    legend = [((0.42, 0.72, 0.38), "Green needle-punch carpet, laid inside the rails"),
              ((0.91, 0.81, 0.64), "12 mm plywood deck (bare under the lids)"),
              ((0.24, 0.24, 0.24), "Charcoal rails, 100 above the carpet; foot plates"),
              ((0.97, 0.97, 0.97), "White caps and the low tee rail"),
              ((0.89, 0.70, 0.42), "Bun-brown bank boards, channel walls and lids"),
              ((0.85, 0.72, 0.54), "2\"x2\" uprights, sign post and cart frame strips"),
              ((0.29, 0.56, 0.85), "3D-printed tee inserts and number badge"),
              ((0.05, 0.05, 0.05), "The cup: 110 mm pipe, rim just below the carpet")]
    d.text((x, y - 50), "Colours", fill="#222", font=big)
    for j, (c, t) in enumerate(legend):
        yy = y + j * 62
        d.rectangle([x, yy, x + 44, yy + 44], fill=tuple(int(v * 255) for v in c), outline="#555")
        d.text((x + 64, yy + 6), t, fill="#222", font=font)
    d.text((x, y + len(legend) * 62 + 30), "Hole: 3655 x 900 inside the rails · cart 900 high · cup 245 from the end",
           fill="#555", font=font)
    sheet.save(OUT)
    shutil.rmtree(tmp)
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
