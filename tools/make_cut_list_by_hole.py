#!/usr/bin/env python3
"""The cut list for a professional cutter (18 Dec): final piece sizes, hole by hole (1-8), no sheet layouts.

The team member: a professional cutter nests the sheets himself, so give him the finished pieces, split by hole,
in mm. Shapes and holes follow (make_cutter_shapes.py), and the colour-coded sheet layouts go at the back, just in case.

Usage:  python3 tools/make_combined_cut_list.py && python3 tools/make_colour_order.py && python3 tools/make_cutter_shapes.py \\
        && python3 tools/make_cut_list_by_hole.py
Writes: for-the-carpenter/cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf
Needs node, Playwright, pypdf and Pillow.
"""
import io, json, math, os, re, subprocess, sys, tempfile
from collections import OrderedDict
from PIL import Image
from pypdf import PdfReader, PdfWriter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_combined_cut_list as C          # noqa: E402
import make_hole08_build as H8M             # noqa: E402
from make_yard_sheets import ROOT, PRICES   # noqa: E402

D = os.path.join(ROOT, "for-the-carpenter", "cutter-sheets")
OUT = os.path.join(D, "MiniGolf-Cut-List-by-Hole.pdf")
SHAPES = os.path.join(D, "shapes-and-holes.pdf")
COLOUR = os.path.join(ROOT, "for-the-carpenter", "colour-coded-order.png")
NAMES = {1: "Statue of Liberty", 2: "Bike wheels", 3: "Loop", 4: "Subway Car", 5: "Arcade Board", 6: "Pipes", 7: "Bridge",
         8: "Midnight Pinball"}
DIAG = round(300 * math.sqrt(2))

# Final shapes (no curves, 18 Dec): what the finished piece is, where the piece isn't a plain rectangle.
SHAPE = {
    (1, "A1"): f"OCTAGON: trim to 1200 × 1200, corners off at 45° (300 along each edge); cup ⌀111. Shapes page",
    (1, "A8"): "blank: cut on the diagonal into the 2 ramp walls, 750 long, 112 tall at one end and 200 at the other",
    (1, "A9"): "blank: cut on the diagonal into 2 ramp ribs (right triangles, 750 × 88)",
    (1, "A10"): "blank: cut on the diagonal into 2 ramp ribs (right triangles, 750 × 88); 1 spare",
    (1, "Bd"): "OCTAGON 141 across the flats (corners 41 off at 45°): fits inside the 160 mm PVC bumper",
    (4, "CD"): "square 105 × 105: glued across the bottom end of the cup sleeve (it covers the bore)",
    (2, "A1"): "wheel slot W1; shapes page", (2, "A2"): "wheel slot W2; shapes page",
    (2, "B1"): "wheel slots W3, W4; shapes page", (2, "B2"): "cup ⌀111; shapes page",
    (3, "A1"): "notch 230 × 270; shapes page", (3, "A2"): "notch 230 × 270 and cup ⌀111; shapes page",
    (3, "TX"): "straight-line taxi shape; shapes page",
    (3, "FW1"): "ends cut to the funnel angle (holes/03-loop/plan.png)", (3, "FW2"): "ends cut to the funnel angle (holes/03-loop/plan.png)",
    (4, "F"): "pole holes ⌀21 and, in module 3, the cup ⌀111; shapes page",
    (4, "P"): "⌀21 hole through the centre of each 80 × 80 foot",
    (5, "2A"): "blank: cut on the diagonal into the 2 side boards, 1512 long, 116 → 375 tall (holes/05-arcade-board/plan.png)",
    (5, "2C"): "six SQUARE holes 121 × 121; shapes page",
    (5, "2D"): "STRAIGHT top: {lo} tall at one end, {hi} at the other; shapes page",
    (5, "2H"): "GABLE top: sides 800, peak 980 in the middle; shapes page",
    (6, "4B"): "three mouths ⌀111; shapes page", (6, "4C"): "three square openings 140 × 100; shapes page",
    (6, "6C"): "cup ⌀111; shapes page", (6, "5E"): "300 × 300 corner off at 45°; shapes page",
    (6, "5C"): "45° bevel, trimmed to fit at the build", (6, "7C"): "trimmed to fit at the build",
    (7, "G1"): "cup ⌀111, 550 from the bridge end, centred",
    (7, "D2"): "rip to the measured grass height (deck top level with the grass top)",
}


import make_hole05_build as H5M                                         # noqa: E402
_o = H5M.former_offsets()
SHAPE[(5, "2D")] = SHAPE[(5, "2D")].format(lo=round(_o[0][1] * 10), hi=round(_o[-1][1] * 10))


def f(v):
    s = f"{v * 10:.1f}"
    return s[:-2] if s.endswith(".0") else s


def shape(hole, pid, name):
    for k in ((hole, pid), (hole, pid.rstrip("0123456789")), (hole, pid[:2]), (hole, pid[:1])):
        if k in SHAPE:
            return SHAPE[k]
    n = C.does(hole, pid)
    if re.search(r"at home|circle|arch|curve|jigsaw|hole saw", n, re.I):
        n = re.sub(r"\s*\(a blank: shaped at home\)", "", n)
        n = re.sub(r",?\s*cut at home", "", n).replace(" at home", "")
    return n


def rows():
    """{hole: [(ids, part, th, L, W, qty, note)]}: identical pieces merged."""
    out = OrderedDict((h, OrderedDict()) for h in range(1, 9))
    for p in C.collect():
        name = re.sub(r"\s*\((square; circle at home|arch at home|top edge at home|octagon|octagons|⌀≈10.3)\)", "", p["name"])
        a, b = max(p["L"], p["W"]), min(p["L"], p["W"])
        key = (re.sub(r"\d+$", "", p["id"]) if p["kind"] == "rect" else p["id"], name, "12", a, b)
        r = out[p["hole"]].setdefault(key, [[], name, "12", a, b, 0, shape(p["hole"], p["id"], name)])
        r[0].append(p["id"])
        r[5] += p["q"]
    for (h, pid, name, x, y, w, hh) in C.layout_36():
        if (h, pid[:1]) == (1, "C"):
            continue                                                    # the bent band: replaced by the skirt faces
        a, b = max(w, hh), min(w, hh)
        key = (pid, name, "3.6", a, b)
        nm = "cup box bottom" if pid == "3B" else name
        r = out[h].setdefault(key, [[], nm, "3.6", a, b, 0, "holes: shapes page (2J)" if pid == "2J" else ""])
        r[0].append(pid)
        r[5] += 1
    out[1][("SK60",)] = [["SK1–SK3"], "island skirt faces", "3.6", 60.0, 10.0, 3, "from the spare 3.6 sheet; replace the bent band"]
    out[1][("SK42",)] = [["SK4–SK7"], "island skirt faces", "3.6", DIAG / 10, 10.0, 4, "from the spare 3.6 sheet"]
    for pid, name, L, W, q, note in H8M.parts():
        a, b = max(L, W), min(L, W)
        out[8][(pid,)] = [[pid], name, "12", a, b, q, re.sub(r"home: ", "after the mock-up: ", note)]
    res = OrderedDict()
    for h, d in out.items():
        lst = []
        for r in d.values():
            ids = r[0]
            u = list(dict.fromkeys(ids))
            lab = u[0] if len(u) == 1 else (", ".join(u) if len(u) <= 4 else f"{u[0]}–{u[-1]}")
            lst.append((lab, r[1], r[2], r[3], r[4], r[5], r[6]))
        fixed = []
        for r in lst:                                                   # finished sizes: apply the trims the tools note
            m = re.search(r"trim to ([\d.]+)", r[1])
            if m:
                r = (r[0], re.sub(r",?\s*\(?trim to [\d.]+\)?", "", r[1]), r[2], float(m.group(1)), r[4], r[5], "")
            if h == 3 and r[1].startswith("rib, module") and r[5] == 3:     # the middle rib of each module is 24 shorter
                fixed.append((r[0], r[1] + " (edges)", r[2], r[3], r[4], 2, "under the top's two long edges"))
                r = (r[0], r[1] + " (middle)", r[2], round(r[3] - 2.4, 1), r[4], 1, "fits between the end caps")
            fixed.append(r)
        lst = fixed
        lst.sort(key=lambda r: (r[2] != "12", -r[3] * r[4]))
        res[h] = lst
    return res


def html(res):
    css = """@page{size:A4;margin:11mm} body{font-family:Arial,Helvetica,sans-serif;color:#1d2433}
    h1{font-size:21px;margin:0 0 6px} h2{font-size:17px;margin:0 0 6px;page-break-before:always} h2.first{page-break-before:auto}
    table{border-collapse:collapse;width:100%;font-size:11px} td,th{border:1px solid #c9ced6;padding:3px 5px;text-align:left;vertical-align:top}
    th{background:#eef0f3} td.n{text-align:right;white-space:nowrap} tr.thin td{background:#f6f2ff} p,li{font-size:12.5px;line-height:1.45}
    .tot td{font-weight:bold;background:#eef0f3}"""
    n12 = sum(r[5] for h in res for r in res[h] if r[2] == "12")
    n36 = sum(r[5] for h in res for r in res[h] if r[2] == "3.6")
    summ = "".join(f"<tr><td>{h}</td><td>{NAMES[h]}</td><td class='n'>{sum(r[5] for r in res[h] if r[2] == '12')}</td>"
                   f"<td class='n'>{sum(r[5] for r in res[h] if r[2] == '3.6') or '–'}</td></tr>" for h in res)
    b = [f"""<h1>MINI GOLF · CUT LIST BY HOLE (holes 1–8) · 18 Dec · all sizes in mm</h1>
<p><b>Plywood: 17 sheets of 12 mm and 2 of 3.6 mm, 2440 × 1220</b> (S${17 * PRICES['12'] + 2 * PRICES['3.6']:.2f}).
Our own nesting fits every piece on these with a 4 mm saw allowance (the colour-coded layouts at the back), so with your 3 mm blade
they fit, whatever order you cut in.</p>
<ul><li><b>Sizes are finished sizes</b>, length × width, in mm. The first number is the longer side; keep the face grain along it where you can.</li>
<li><b>No curves anywhere.</b> Round holes are only the cups and mouths (111 mm hole saw) and hole 4's pole holes (21 mm). Everything else is straight cuts.
Pieces with a hole or a shape say so in the last column; the <b>shapes and holes pages</b> after the lists give every position.</li>
<li><b>Mark every piece</b> with its hole number and part (for example <b>4·F</b>), and keep each hole's pieces together.</li>
<li><b>Hole 8:</b> cut its rectangles; its holes and shapes wait for the full-size mock-up.</li>
<li><b>Measure the real sheets first:</b> if the 12 mm is really 11.5, tell us before cutting the rails and ribs.</li></ul>
<table><tr><th>Hole</th><th></th><th>12 mm pieces</th><th>3.6 mm pieces</th></tr>{summ}
<tr class="tot"><td></td><td>All</td><td class="n">{n12}</td><td class="n">{n36}</td></tr></table>"""]
    for i, (h, lst) in enumerate(res.items()):
        trs = "".join(f"<tr class='{'thin' if r[2] == '3.6' else ''}'><td>{h}·{r[0]}</td><td>{r[1]}</td><td class='n'>{r[2]}</td>"
                      f"<td class='n'><b>{f(r[3])} × {f(r[4])}</b></td><td class='n'>{r[5]}</td><td>{r[6]}</td></tr>" for r in lst)
        q12, q36 = sum(r[5] for r in lst if r[2] == "12"), sum(r[5] for r in lst if r[2] == "3.6")
        b.append(f"<h2>Hole {h} · {NAMES[h]}  ({q12} × 12 mm{f', {q36} × 3.6 mm' if q36 else ''})</h2>"
                 f"<table><tr><th>Mark</th><th>Part</th><th>mm thick</th><th>Finished size (mm)</th><th>Qty</th><th>Shape or hole</th></tr>{trs}</table>")
    return f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(b)}</body></html>'


def to_pdf(html_s, path):
    with tempfile.TemporaryDirectory() as td:
        hp, js = os.path.join(td, "p.html"), os.path.join(td, "p.js")
        open(hp, "w").write(html_s)
        open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                            f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(path)},format:'A4',printBackground:true}});await b.close();}})();")
        subprocess.run(["node", js], check=True)


def colour_pages(path):
    """The colour-coded order picture, split into A4-landscape slices."""
    im = Image.open(COLOUR).convert("RGB")
    w = im.width
    h = round(w * 210 / 297)
    pages, y = [], 0
    while y < im.height:
        sl = Image.new("RGB", (w, h), "white")
        sl.paste(im.crop((0, y, w, min(y + h, im.height))), (0, 0))
        pages.append(sl)
        y += h
    pages[0].save(path, "PDF", resolution=w / 11.69, save_all=True, append_images=pages[1:])


if __name__ == "__main__":
    res = rows()
    with tempfile.TemporaryDirectory() as td:
        a, c = os.path.join(td, "list.pdf"), os.path.join(td, "colour.pdf")
        to_pdf(html(res), a)
        colour_pages(c)
        w = PdfWriter()
        for p in (a, SHAPES, c):
            for pg in PdfReader(p).pages:
                w.add_page(pg)
        with open(OUT, "wb") as fh:
            w.write(fh)
    for h, lst in res.items():
        print(h, sum(r[5] for r in lst if r[2] == "12"), sum(r[5] for r in lst if r[2] == "3.6"))
    print("wrote", OUT, len(PdfReader(OUT).pages), "pages")
