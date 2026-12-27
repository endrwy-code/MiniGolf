#!/usr/bin/env python3
"""Hole 8's eight pinball cylinders (team, 23 Dec: 3D printed), two on a plate, so each plate is one colour (27 Dec). No supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole08_print.py

Writes for-the-printer/hole-08-cylinders/: two 3MFs (two a plate, or four if they're all one colour), the same as STL (27 Dec: one, and two a plate), preview.png and summary.json. Sizes in mm. The size is the one the drawings
use: 110 across, 158 tall, standing on the painted deck. 110 mm drainage pipe does the same job, so this is the first print to
drop if printer time runs out: hole 6's pipe comes in lengths long enough for these too.
"""
import os, sys

import manifold3d as mf
import numpy as np
import trimesh

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402

D, H = 110.0, 158.0
COLOURS = [("red", (207, 62, 67)), ("orange", (242, 140, 41)), ("light-blue", (51, 168, 224)), ("purple", (153, 89, 204))]
SCREWS = [(0, 0)] + [(35 * np.cos(a), 35 * np.sin(a)) for a in np.radians((90, 210, 330))]      # up through the deck: the middle one first


def cylinder():
    """Round top edge, a small bevel at the foot, and four pilot holes underneath for 4 x 30 screws."""
    r, f = D / 2, 5.0
    a = np.linspace(0, np.pi / 2, 13)
    prof = [(0, 0), (r - 0.8, 0), (r, 0.8)] + [(r - f + f * np.cos(t), H - f + f * np.sin(t)) for t in a] + [(0, H)]
    m = mf.CrossSection([prof], mf.FillRule.NonZero).revolve(128)
    for x, y in SCREWS:
        m -= pk.cyl(x, y, -1, 20, pk.SCREW_D) + pk.cyl(x, y, -1, 0.8, pk.SCREW_D + 1.6)
    return m


def stl(path, solids):
    """The same solids as a binary STL, for a slicer that can't take the 3MF. An STL carries no units: it's in mm."""
    ms = [m.to_mesh() for m in solids]
    trimesh.util.concatenate([trimesh.Trimesh(np.array(q.vert_properties)[:, :3], np.array(q.tri_verts), process=False) for q in ms]).export(path)


def main():
    folder = os.path.join(pk.OUT, "hole-08-cylinders")
    c = cylinder()
    objs = [(f"cylinder-{n}", c.translate(((i % 2) * (D + 14), (i // 2) * (D + 14), 0))) for i, (n, _) in enumerate(COLOURS)]
    plates = [pk.plate(folder, "hole-08-cylinders.3mf", objs, "Hole 8: four pinball cylinders (print this plate TWICE)", copies=2, plastic="PLA", nozzle="0.6",
                       walls=3, infill=8, extra={"fill_pattern": "lightning"}),
              pk.plate(folder, "hole-08-cylinders-2-per-plate.3mf", [(f"cylinder-{i + 1}", c.translate((i * (D + 14), 0, 0))) for i in range(2)],
                       "Hole 8: two pinball cylinders, one colour (print this plate FOUR times)", copies=4, plastic="PLA", nozzle="0.6", walls=3, infill=8, extra={"fill_pattern": "lightning"})]
    stl(os.path.join(folder, "hole-08-cylinder-single.stl"), [c])
    stl(os.path.join(folder, "hole-08-cylinders-2-per-plate.stl"), [c.translate((i * (D + 14), 0, 0)) for i in range(2)])
    pk.save_summary(folder, plates, size_mm=dict(across=D, tall=H))
    s = plates[1]["slice"]
    ball = mf.Manifold.sphere(21.35, 48).translate((-60, -70, 21.35))
    tiles = [(pk.render([(c.translate((i * (D + 14), 0, 0)), COLOURS[0][1]) for i in range(2)] + [(ball, (250, 250, 250))], 25, 25, H=420), "One plate: two, in one colour. White: the golf ball"),
             (pk.render([(c.rotate((-65, 0, 0)), COLOURS[0][1])], 20, 10, H=420), "Underneath: four screw holes")]
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 8, the pinball cylinders: print file",
             [f"Eight, {D / 10:g} across and {H / 10:g} tall. " + (f"Two a plate, four plates, one colour each: {s['hours']} h and {s['grams']} g a plate (test slice)." if s else ""),
              "Or cut them from the leftover 110 mm pipe: same size, no printing."], tiles, cols=2)


if __name__ == "__main__":
    main()
