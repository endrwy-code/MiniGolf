#!/usr/bin/env python3
"""Render the pilot hole's 3D-printed parts to STL, estimate filament and time, and draw a preview sheet.

    python3 archive/tools/make_pilot_prints.py              # STLs into archive/pilot/print/stl/, parts list archive/pilot/print/parts.csv
    python3 archive/tools/make_pilot_prints.py --previews   # also archive/pilot/print/preview.png (Linux needs xvfb-run)

Needs OpenSCAD (free, openscad.org); set OPENSCAD to its path if it isn't on PATH. The parts are
defined in archive/pilot/print/pilot-parts.scad; what each is for and how many to print is in
archive/docs/23-pilot-hole.md. Edit the .scad file (carpet thickness, clearance) and re-run.

Filament and time are rough: solid volume from the STL, shells about 1.2 mm thick plus 15% infill,
PLA at 1.24 g/cm3, about 15 g an hour on an ordinary printer (a fast printer does about twice that).
Your slicer's estimate replaces these.
"""
import csv
import math
import os
import shutil
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDIR = os.path.join(ROOT, "pilot", "print")
SCAD = os.path.join(PDIR, "pilot-parts.scad")
OUT = os.path.join(PDIR, "stl")

# part, what it is, kind, qty for the pilot, qty for all ten holes, material, note
PARTS = [
    ("strip_gauge_55",  "Strip gauge 55 (ribs)",            "jig",    1, 1,  "PLA", "go / no-go, ±0.5 mm"),
    ("strip_gauge_60",  "Strip gauge 60 (caps)",            "jig",    1, 1,  "PLA", ""),
    ("strip_gauge_104", "Strip gauge 104 (bank boards)",    "jig",    1, 1,  "PLA", ""),
    ("strip_gauge_171", "Strip gauge 171 (rails)",          "jig",    1, 1,  "PLA", ""),
    ("strip_gauge_45",  "Strip gauge 45 (tee rail, frames)", "jig",   1, 1,  "PLA", ""),
    ("dowel_guide_L",   "Dowel drill guide, left",          "jig",    1, 2,  "PETG", "print a spare after about 40 holes"),
    ("dowel_guide_R",   "Dowel drill guide, right",         "jig",    1, 2,  "PETG", ""),
    ("mitre_square_14", "Mitre check square 14°",           "jig",    1, 1,  "PLA", "22.5° and 45° later, for holes 5 and 2"),
    ("stimp_ramp",      "DIY Stimp ramp",                   "jig",    1, 1,  "PLA", "same ramp for every speed test"),
    ("cup_bridge",      "Cup depth gauge: bridge",          "jig",    1, 1,  "PLA", ""),
    ("cup_rod",         "Cup depth gauge: rod",             "jig",    1, 1,  "PLA", ""),
    ("tee_knife_ring",  "Knife ring for tee inserts",       "jig",    1, 1,  "PLA", ""),
    ("tee_insert",      "Tee insert, adult",                "course", 1, 10, "PETG", "set `carpet` first"),
    ("tee_insert_J",    "Tee insert, junior (J)",           "course", 1, 10, "PETG", ""),
    ("rail_end_boot",   "Rail end boot",                    "course", 2, 30, "PETG", "white"),
    ("corner_cover",    "Corner cover",                     "course", 2, 20, "PETG", "white"),
    ("clock_1159",      "11:59 clock",                      "course", 1, 10, "PLA", "black, change to white at 3 mm"),
    ("number_badge_8",  "Hole-number badge (8)",            "course", 1, 10, "PLA", "one per hole; change n"),
    ("squeeze_bottle",  "Squeeze bottle (mustard, ketchup)", "decor", 2, 2,  "PLA", "vase mode, one wall"),
]


def openscad():
    exe = os.environ.get("OPENSCAD") or shutil.which("openscad")
    if not exe:
        sys.exit("OpenSCAD not found: install it (openscad.org) or set OPENSCAD to its path")
    return exe


def read_ascii_stl(path):
    tris, cur = [], []
    with open(path) as f:
        for line in f:
            t = line.split()
            if t and t[0] == "vertex":
                cur.append(tuple(float(v) for v in t[1:4]))
                if len(cur) == 3:
                    tris.append(cur)
                    cur = []
    return tris


def write_binary_stl(path, tris):
    with open(path, "wb") as f:
        f.write(b"pilot part (OpenSCAD)".ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for a, b, c in tris:
            f.write(struct.pack("<3f", 0, 0, 0))
            for v in (a, b, c):
                f.write(struct.pack("<3f", *v))
            f.write(b"\0\0")


def measure(tris):
    vol = area = 0.0
    lo = [1e9] * 3
    hi = [-1e9] * 3
    for a, b, c in tris:
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0
        u = [b[i] - a[i] for i in range(3)]
        w = [c[i] - a[i] for i in range(3)]
        cr = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        area += 0.5 * math.sqrt(sum(x * x for x in cr))
        for v in (a, b, c):
            for i in range(3):
                lo[i] = min(lo[i], v[i])
                hi[i] = max(hi[i], v[i])
    return abs(vol) / 1000.0, area / 100.0, [hi[i] - lo[i] for i in range(3)]   # cm3, cm2, mm


def estimate(part, vol, area):
    if part == "squeeze_bottle":                       # vase mode: one 0.45 mm wall
        grams = area * 0.045 * 1.24
    else:
        shell = min(vol, area * 0.12)
        grams = 1.24 * (shell + 0.15 * (vol - shell))
    return grams, grams / 15.0


def render_previews(names):
    from PIL import Image, ImageDraw, ImageFont
    xvfb = shutil.which("xvfb-run")
    tmp = os.path.join(PDIR, ".previews")
    os.makedirs(tmp, exist_ok=True)
    tiles = []
    for part, label in names:
        png = os.path.join(tmp, part + ".png")
        cmd = ([xvfb, "-a"] if xvfb and sys.platform.startswith("linux") else []) + [
            openscad(), "-q", "-D", f'part="{part}"', "--render", "--autocenter", "--viewall",
            "--imgsize=420,320", "--colorscheme=Tomorrow", "--camera=0,0,0,55,0,25,0", "-o", png, SCAD]
        subprocess.run(cmd, check=True, capture_output=True)
        tiles.append((Image.open(png).convert("RGB"), label))
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    cols = 5
    rows = math.ceil(len(tiles) / cols)
    tw, th = 420, 350
    sheet = Image.new("RGB", (cols * tw, rows * th + 50), "white")
    d = ImageDraw.Draw(sheet)
    d.text((14, 12), "Pilot hole 8: 3D-printed jigs and parts (archive/pilot/print/pilot-parts.scad, doc 23). Not to scale.",
           fill="#222", font=font)
    for i, (im, label) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * th + 50
        sheet.paste(im, (x, y))
        d.text((x + 12, y + 322), label, fill="#222", font=font)
    sheet.save(os.path.join(PDIR, "preview.png"))
    shutil.rmtree(tmp)


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for part, label, kind, q_pilot, q_all, mat, note in PARTS:
        tmp = os.path.join(OUT, part + ".ascii.stl")
        subprocess.run([openscad(), "-q", "-D", f'part="{part}"', "-o", tmp, SCAD], check=True)
        tris = read_ascii_stl(tmp)
        os.remove(tmp)
        write_binary_stl(os.path.join(OUT, part + ".stl"), tris)
        vol, area, size = measure(tris)
        grams, hours = estimate(part, vol, area)
        rows.append(dict(part=part, what=label, kind=kind, qty_pilot=q_pilot, qty_all_ten=q_all, material=mat,
                         size_mm=" x ".join(f"{s:.0f}" for s in size), grams_each=round(grams),
                         hours_each=round(hours, 1), note=note))
        print(f"{part:17s} {rows[-1]['size_mm']:>15s} mm  ~{grams:4.0f} g  ~{hours:4.1f} h")
    with open(os.path.join(PDIR, "parts.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for key, name in (("qty_pilot", "pilot"), ("qty_all_ten", "all ten holes")):
        g = sum(r["grams_each"] * r[key] for r in rows)
        h = sum(r["hours_each"] * r[key] for r in rows)
        print(f"{name}: about {g / 1000:.1f} kg of filament, {h:.0f} printer-hours (ordinary printer)")
    if "--previews" in sys.argv:
        render_previews([(p[0], p[1]) for p in PARTS])
        print("wrote archive/pilot/print/preview.png")


if __name__ == "__main__":
    main()
