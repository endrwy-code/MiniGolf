#!/usr/bin/env python3
"""Checks every 3D print file against the team's Bambu Lab H2C and packs them, in printing order, into one zip.

    pip install -r tools/requirements-3d.txt ; apt-get install prusa-slicer
    python3 tools/make_print_zip.py OUTPUT_FOLDER

Reads each finished 3MF back from disk (not the tool that made it) and stops if anything in it: isn't in mm, isn't one closed solid,
floats, touches its neighbour, is bigger than one nozzle can reach, sits outside the strip both nozzles reach, starts in mid-air
where no support is planned, or doesn't slice with a 0.6 and a 0.4 mm hotend. Then it writes MiniGolf-3D-Prints.zip with START-HERE.pdf.
The slicer is PrusaSlicer with H2C-like limits (print_kit.py): not Bambu Studio, so its hours and grams are estimates.
"""
import io, math, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET

import manifold3d as mf
import numpy as np
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_pack as K          # noqa: E402  (its fonts and text helpers)
import print_kit as pk                  # noqa: E402

ONE, REACH, DEEP, TALL = 305.0, (25.0, 325.0), 320.0, 325.0        # H2C, one nozzle; the strip both reach; depth; height (docs/printer-h2c.md)
ST = "holes/01-statue-of-liberty/statue/kracken-60cm/liberty-kracken-60cm-"
FP = "for-the-printer/"
RED, GREEN, YEL, GREY, BLUE = (207, 62, 67), (112, 168, 150), (242, 191, 61), (120, 126, 134), (34, 75, 137)
LIGHT = {"fill_pattern": "lightning"}
# (file, times, plastic, colour in words, picture colour, walls, infill, brim, supports, extra, settings in words, what it is)
L3, H4 = FP + "hole-03-loop/hole-03-loop-", FP + "hole-04-subway/hole-04-subway-"
PLATES = [                                                              # hole 6 is half built and waits for its stands, so they go first (27 Dec)
    (FP + "hole-06-pipes/hole-06-pipe-stands-and-wedges.3mf", 1, "PLA", "grey", GREY, 2, 10, 0, False, LIGHT, "2 walls, 10% lightning", "Pipes: stands and wedges"),
    (L3 + "1-base.3mf", 2, "PETG", "red", RED, 2, 8, 0, False, None, "2 walls, 8% gyroid", "Loop: a base half"),
    (L3 + "2-quarters.3mf", 1, "PETG", "red", RED, 2, 8, 4, False, None, "2 walls, 8% gyroid, brim 4 mm", "Loop: all four quarters"),
    (L3 + "3-pins.3mf", 1, "PETG", "red", RED, 3, 30, 0, False, None, "3 walls, 30%", "Loop: joining pins, one spare"),
    (ST + "1-bottom.3mf", 1, "PLA", "pale green", GREEN, 2, 10, 0, False, None, "2 walls, 10% gyroid", "Statue: plinth to hips"),
    (ST + "2-top.3mf", 1, "PLA", "pale green", GREEN, 3, 10, 6, True, None, "3 walls, 10% gyroid, brim, TREE SUPPORTS ON", "Statue: hips to torch"),
    (ST + "3-flame.3mf", 1, "PLA", "yellow", YEL, 2, 15, 8, False, None, "2 walls, 15%, brim 8 mm", "Statue: the flame"),
    (ST + "4-pins.3mf", 1, "PLA", "yellow", YEL, 3, 30, 5, False, None, "3 walls, 30%, brim 5 mm", "Statue: dowels and pins"),
    (FP + "hole-01-base/hole-01-statue-base.3mf", 1, "PLA", "pale green", GREEN, 3, 15, 0, False, None, "3 walls, 15%", "Statue: the base under her"),
    (H4 + "1-pole-caps-and-flanges.3mf", 1, "PLA", "grey", GREY, 3, 20, 0, False, None, "3 walls, 20%", "Train: pole caps, flanges"),
    (H4 + "2-riders.3mf", 1, "PLA", "blue", BLUE, 2, 10, 4, False, LIGHT, "2 walls, 10% lightning, brim 4 mm", "Train: three riders"),
    (H4 + "3-seated.3mf", 1, "PLA", "yellow", YEL, 2, 10, 4, False, LIGHT, "2 walls, 10% lightning, brim 4 mm", "Train: two seated people"),
    (H4 + "4-walker-and-doorway.3mf", 1, "PLA", "yellow", YEL, 2, 10, 4, False, LIGHT, "2 walls, 10% lightning, brim 4 mm", "Train: walker, one by the door"),
    (H4 + "5-seat-covers.3mf", 3, "PLA", "blue", BLUE, 2, 12, 0, False, None, "2 walls, 12% gyroid", "Train: seat covers"),
    (H4 + "6-seat-covers-last.3mf", 1, "PLA", "blue", BLUE, 2, 12, 0, False, None, "2 walls, 12% gyroid", "Train: the last seat covers"),
    (FP + "hole-08-cylinders/hole-08-cylinders-2-per-plate.3mf", 4, "PLA", "one colour each", (242, 140, 41), 3, 8, 0, False, LIGHT, "3 walls, 8% lightning", "Pinball: two cylinders"),
]
WAIT = FP + "hole-02-wheels/hole-02-wheel-fillers-WAIT-measure-the-wheels.3mf"
AIR_OK = {"3-seated": 200, "pipe-stands": 110, "loop-1-base": 30, "3-flame": 10, "1-bottom": 6}      # mm2: roofs of screw and dowel holes (7 across at most), and edges half a mm wide
MUST, LAST = range(0, 13), range(13, 16)              # the plates that matter, and the ones to drop first


# ------------------------------------------------------------------ read a file back and check it
def read(path):
    """[(name, solid where it really sits on the bed)] from the 3MF itself."""
    ns = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}
    root = ET.fromstring(zipfile.ZipFile(path).read("3D/3dmodel.model"))
    assert root.get("unit") == "millimeter", path
    obj = {}
    for o in root.findall(".//m:object", ns):
        v = np.array([[float(p.get(k)) for k in "xyz"] for p in o.iterfind(".//m:vertex", ns)], np.float32)
        f = np.array([[int(t.get(k)) for k in ("v1", "v2", "v3")] for t in o.iterfind(".//m:triangle", ns)], np.uint32)
        obj[o.get("id")] = (o.get("name"), v, f)
    out = []
    for it in root.findall(".//m:build/m:item", ns):
        name, v, f = obj[it.get("objectid")]
        t = [float(x) for x in (it.get("transform") or "1 0 0 0 1 0 0 0 1 0 0 0").split()]
        w = (v @ np.array(t[:9]).reshape(3, 3) + t[9:]).astype(np.float32)
        mesh = mf.Mesh(w, f)
        mesh.merge()
        m = mf.Manifold(mesh)
        assert m.status() == mf.Error.NoError and m.volume() > 0, f"{path}: {name} isn't a closed solid ({m.status()})"
        out.append((name, m))
    return out


def check(row):
    path, supports = os.path.join(pk.ROOT, row[0]), row[8]
    parts, tag = read(path), os.path.basename(path)
    lo = np.min([m.bounding_box()[:3] for _, m in parts], axis=0)
    hi = np.max([m.bounding_box()[3:] for _, m in parts], axis=0)
    size = hi - lo
    assert size[0] <= ONE and size[1] <= DEEP and size[2] <= TALL, (tag, size, "is bigger than the printer")
    assert lo[0] >= REACH[0] and hi[0] <= REACH[1] and lo[1] >= 0 and hi[1] <= DEEP, (tag, lo, hi, "is outside what both nozzles reach")
    air = 0
    for i, (n, m) in enumerate(parts):
        assert len(m.decompose()) == 1, (tag, n, "has loose bodies")
        assert abs(m.bounding_box()[2]) < 0.05, (tag, n, "floats or sinks", m.bounding_box()[2])
        assert pk.contact(m) > 0.05, (tag, n, "has nothing to stand on")
        if not supports:
            air += sum(a for _, a in pk.in_the_air(m))
        for o, b in parts[i + 1:]:
            assert m.min_gap(b, 2.0) > 1.4, (tag, n, o, "touch")
    ok = next((v for k, v in AIR_OK.items() if k in tag), 0)
    assert air <= ok, (tag, "prints in mid-air", air)
    return dict(parts=parts, size=size, air=air)


def slices(row):
    path = os.path.join(pk.ROOT, row[0])
    f = lambda nozzle, walls: pk.slice_plate(path, row[2], nozzle, walls, row[6], row[8], row[7], row[9])
    return f("0.6", row[5]), f("0.4", row[5] + 1)


# ------------------------------------------------------------------ the pages
def pages(rows, info, cut):
    """START-HERE.pdf: the order, the settings, and what each plate looks like on the bed."""
    buf, PW, PH, MX = io.BytesIO(), 841.89, 595.28, 36
    D = K.Doc(buf, "Mini golf: 3D prints, start here", "")
    c = D.c
    c.setPageSize((PW, PH))
    foot = lambda n: (D.text(MX, 18, "Mini golf  ·  3D prints  ·  27 Dec  ·  internal to the team", 8, grey=0.45), D.text(PW - MX, 18, str(n), 8, grey=0.45, align="r"), c.showPage(), c.setPageSize((PW, PH)))
    hrs = lambda k, i: rows[i][1] * cut[i][k]["hours"]
    tot = lambda k, I: sum(hrs(k, i) for i in I)
    D.text(MX, PH - 46, "Mini golf: 3D prints, in order", 24, True)
    D.text(MX, PH - 64, "For the Bambu Lab H2C. Each file is one plate, already laid out. Print from the top of the list.", 11, grey=0.25)
    cols = [MX, MX + 26, MX + 190, MX + 236, MX + 330, MX + 548, MX + 650, MX + 712]
    y = PH - 88
    for x, s in zip(cols, ("", "What it is", "Print", "Plastic, colour", "Settings in Bambu Studio", "Plate, mm", "Hours, 0.6", "Hours, 0.4")):
        D.text(x, y, s, 8.5, grey=0.35)
    y -= 5
    for i, r in enumerate(rows):
        if i == LAST[0]:
            y -= 17
            D.text(MX, y + 4, "If there's time (drop these first)", 10, True)
        c.setStrokeGray(0.8)
        c.setLineWidth(0.5)
        c.line(MX, y, PW - MX, y)
        y -= 18
        w, d, h = (round(float(v)) for v in info[i]["size"])
        for x, s, b in zip(cols, (i + 1, r[11], f"{r[1]}×", f"{r[2]}, {r[3]}", r[10], f"{w} × {d} × {h}", f"{hrs(0, i):.1f}", f"{hrs(1, i):.1f}"), (1, 1, r[1] > 1, 0, 0, 0, 1, 0)):
            D.text(x, y + 5.5, str(s), 9.5 if len(str(s)) < 44 else 8.3, bool(b))
    c.line(MX, y, PW - MX, y)
    gr = lambda pl, I: sum(rows[i][1] * cut[i][0]["grams"] for i in I if rows[i][2] == pl) / 1000
    y -= 18
    D.text(MX + 26, y, f"Plates 1 to 12: {tot(0, MUST):.0f} hours with the 0.6 mm hotend, {tot(1, MUST):.0f} with the 0.4. All 15: {tot(0, range(15)):.0f} or {tot(1, range(15)):.0f}.  "
           f"Plastic for all: {gr('PETG', range(15)):.1f} kg PETG, {gr('PLA', range(15)):.1f} kg PLA.", 10, True)
    y -= 24
    w = (PW - 2 * MX - 30) / 2
    left = ("Don't print the bridge towers: they're plywood now. Delete old statue files; these are the smooth ones.",
            "Not in the list: hole 2's wheel fillers (folder WAIT). Measure the real wheels first, then Claude re-makes the file.",
            "Skip the pinball cylinders if you make the wooden bumpers. Skip the loop if the wooden loop passes its test (15 of 20 balls round).")
    right = ("Profile: Bambu's standard one for your hotend (0.30 mm layers for the 0.6), then the settings above. With a 0.4, add one wall.",
             "\"Not from Bambu Lab, load geometry only?\" Yes. \"Convert units?\" No. Never scale, mirror, tip over or \"repair\" a part.",
             "Supports off, except plate 6: tree supports, and not \"on build plate only\".")
    for x, ls in ((MX, left), (MX + w + 30, right)):
        yy = y
        for s in ls:
            D.text(x, yy, "•", 9.5)
            yy = D.wrap(x + 10, yy, s, w - 10, 9.5, 12.2) - 2
        assert yy > 26, yy
    foot(1)
    D.text(MX, PH - 46, "What each plate should look like", 24, True)
    D.text(MX, PH - 64, "Pictures made from the files in this zip. If yours looks different after opening it, stop and ask.", 11, grey=0.25)
    cw, ch = (PW - 2 * MX) / 5, 158
    for i, r in enumerate(rows):
        x, yt = MX + (i % 5) * cw, PH - 78 - (i // 5) * ch
        im = pk.render([(m, r[4]) for _, m in info[i]["parts"]], 30, 32, H=330, W=400)
        D.image(im, x + 4, yt, cw - 8, 112)
        D.text(x + cw / 2, yt - 124, f"{i + 1}  {r[11]}" + (f"  ({r[1]}×)" if r[1] > 1 else ""), 8.8, True, align="c")
    foot(2)
    D.text(MX, PH - 46, "What was checked", 24, True)
    D.text(MX, PH - 64, "Every file in this zip was opened again and checked on 27 Dec, by computer.", 11, grey=0.25)
    y = PH - 94
    yy = y
    D.text(MX, yy, "Will the printer take them?", 13, True)
    yy -= 18
    big = max(range(len(rows)), key=lambda i: info[i]["size"][1])
    tall = max(range(len(rows)), key=lambda i: info[i]["size"][2])
    for s in (f"Yes. The H2C prints up to 305 × 320 × 325 mm with one nozzle. The widest plate here is {max(q['size'][0] for q in info):.0f}, the deepest {info[big]['size'][1]:.0f} (plate {big + 1}) and the tallest {info[tall]['size'][2]:.0f} (plate {tall + 1}).",
              "Every plate sits where either nozzle should reach. That's worked out from Bambu's spec sheet, not tried: if Bambu Studio says \"outside the printable area\", move the whole plate a few mm.",
              "Every file slices without errors or warnings for a 0.6 and a 0.4 mm hotend. The slicer used was PrusaSlicer with H2C-like limits, not Bambu Studio, so Bambu's own hours are the real ones.",
              "Every part is one closed solid, stands flat on the bed and doesn't touch its neighbour. Nothing starts in mid-air: the only gaps to cross are the tops of screw and dowel holes, 7 mm at most.",
              "PLA and PETG only. The H2C prints both with the plate it comes with."):
        D.text(MX, yy, "•", 10.5)
        yy = D.wrap(MX + 11, yy, s, w - 11, 10.5, 13.8) - 4
    D.text(MX, yy - 8, "Will the time fit?", 13, True)
    yy -= 26
    for s in (f"Not before the play test. From Sunday evening, 27 Dec, there are about 39 hours to Tuesday morning and 72 to Wednesday evening. Plates 1 to 12 take {tot(0, MUST):.0f} hours with the 0.6 mm hotend.",
              f"With only a 0.4 they take {tot(1, MUST):.0f} hours, which doesn't fit before the party. The loop is {sum(hrs(0, i) for i in (1, 2, 3)):.0f} hours of it (0.6): if the wooden loop works, leave plates 2 to 4 out.",
              "One colour at a time: the files carry no colour, so the spool you load is the colour you get. Each file name says which."):
        D.text(MX, yy, "•", 10.5)
        yy = D.wrap(MX + 11, yy, s, w - 11, 10.5, 13.8) - 4
    x, yy = MX + w + 30, y
    D.text(x, yy, "Do they still fit the wood? (sizes changed on 23 and 24 Dec)", 13, True)
    yy -= 18
    for s in ("Loop: its base is 22.9 × 26.8 for a notch of 23 × 27, 1.14 thick for a 1.2 deck, and its screws land on the two cross pieces under it (3 and 20 from the joint).",
              "Train: all six poles are where the riders' hands expect them. The bench is 10 above the floor, as the seated people and seat covers need. The caps and flanges fit a 20 mm tube.",
              "Statue: she stands on the 160 mm pipe, on a round plywood disc that fits inside its top (about 15 across, from leftovers). Her screw holes match the drill template in her folder.",
              "Pipe stands and wedges: made from the same numbers as hole 6's pipes and box, for the crossing pipes that came back on 24 Dec.",
              "Cylinders: 11 across and 15.8 tall, as in hole 8's drawings, with four screw holes underneath.",
              "The higher decks don't change any print."):
        D.text(x, yy, "•", 10.5)
        yy = D.wrap(x + 11, yy, s, w - 11, 10.5, 13.8) - 4
    D.text(x, yy - 8, "Not checked", 13, True)
    yy -= 26
    for s in ("No print has been reported yet. When the loop is done, putt a ball through it before fixing it: it needs a firm putt, about 3 m/s by simulation.",
              "Which hotend is on your printer. Tell Claude if it's not the 0.6.",
              "Bambu Studio itself. Send back its hours, grams and any warnings."):
        D.text(x, yy, "•", 10.5)
        yy = D.wrap(x + 11, yy, s, w - 11, 10.5, 13.8) - 4
    foot(3)
    D.save()
    return buf.getvalue()


def main():
    out = sys.argv[1]
    with ThreadPoolExecutor(3) as ex:
        info, cut = list(ex.map(check, PLATES)), list(ex.map(slices, PLATES))
    for r, q, (a, b) in zip(PLATES, info, cut):
        assert a and b and a["hours"] and (r[8] or not a["support_moves"]), r[0]
        assert not a["warnings"] and not b["warnings"], (r[0], a["warnings"], b["warnings"])
        print(f"{os.path.basename(r[0]):45s} {len(q['parts'])} parts  {[round(float(v)) for v in q['size']]} mm  0.6: {a['hours']} h {a['grams']} g  0.4: {b['hours']} h  x{r[1]}  air {q['air']}  {a['warnings'] or ''} {b['warnings'] or ''}")
    os.makedirs(out, exist_ok=True)
    pdf = pages(PLATES, info, cut)
    open(os.path.join(out, "START-HERE.pdf"), "wb").write(pdf)
    path = os.path.join(out, "MiniGolf-3D-Prints.zip")
    st = os.path.join(pk.ROOT, "holes/01-statue-of-liberty/statue")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("START-HERE.pdf", pdf)
        for i, r in enumerate(PLATES):
            name = os.path.basename(r[0])[:-4] + (f"-PRINT-{r[1]}-TIMES" if r[1] > 1 else "") + ".3mf"
            z.write(os.path.join(pk.ROOT, r[0]), f"{'1-print-these-first' if i in MUST else '2-if-there-is-time'}/{i + 1:02d}-{r[3].upper().replace(' ', '-')}-{r[2]}-{name}")
        z.write(os.path.join(pk.ROOT, WAIT), "3-WAIT-measure-the-wheels-first/" + os.path.basename(WAIT))
        for f, n in ((f"{st}/HANDOFF-printing-kracken-60cm.md", "statue-instructions.md"), (f"{st}/kracken-60cm/drill-template.pdf", "statue-drill-template.pdf"), (f"{st}/kracken-60cm/preview.png", "statue.png"),
                     (f"{pk.OUT}/hole-03-loop/preview.png", "loop.png"), (f"{pk.OUT}/hole-04-subway/preview.png", "train.png"), (f"{pk.OUT}/hole-08-cylinders/preview.png", "cylinders.png"),
                     (f"{pk.OUT}/hole-06-pipes/preview.png", "pipe-stands-and-wedges.png"),
                     (f"{pk.OUT}/README.md", "putting-them-together.md")):
            z.write(f, "how-to-put-them-together/" + n)
    assert zipfile.ZipFile(path).testzip() is None
    print(path, round(os.path.getsize(path) / 1e6, 1), "MB,", len(zipfile.ZipFile(path).namelist()), "files")


if __name__ == "__main__":
    main()
