#!/usr/bin/env python3
"""The cut list for a professional cutter (18 Dec, corrected 22 Dec): final piece sizes, hole by hole (1-8). The one file to hand over.

The team member: a professional cutter nests the sheets himself, so give him the finished pieces, split by hole,
in mm. Shapes and holes follow (make_cutter_shapes.py), and the colour-coded sheet layouts go at the back:
the 12 mm pieces fill about 93% of the 17 sheets, so only a worked-out nesting is sure to fit. What may be cut now is RELEASE in
make_combined_cut_list.py.

Usage:  python3 tools/make_combined_cut_list.py && python3 tools/make_colour_order.py && python3 tools/make_cutter_shapes.py \\
        && python3 tools/make_cut_list_by_hole.py
Writes: for-the-carpenter/cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf
(change ISSUED here and in make_cutter_shapes.py, and the "what changed" box, when a new version goes to the cutter)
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
ISSUED = "22 Dec, issue 2"
SHEETS = {}                              # {hole: "A1, A3 …"}, filled from the layouts

# Final shapes (no curves, 18 Dec): what the finished piece is, where the piece isn't a plain rectangle.
SHAPE = {
    (1, "A1"): f"OCTAGON: trim to 1200 × 1200, corners off at 45° (300 along each edge); cup ⌀111. Shapes page",
    (1, "A8"): "one diagonal cut: 2 ramp walls, 112 tall at one end and 200 at the other; shapes page",
    (1, "A9"): "one diagonal cut: 2 ramp ribs (right triangles); shapes page",
    (1, "A10"): "one diagonal cut: 2 ramp ribs (1 spare); shapes page",
    (1, "Bd"): "OCTAGON 141 across the flats (corners 41 off at 45°): fits inside the 160 mm PVC bumper",
    (4, "CD"): "plain square (no disc)", (4, "S1"): "3 of the 4 come last, from the piece of B4 kept for 7·D2",
    (2, "A1"): "wheel slot W1: WAIT for the wheels; shapes page", (2, "A2"): "wheel slot W2: WAIT for the wheels; shapes page",
    (2, "B1"): "wheel slots W3, W4: WAIT for the wheels; shapes page", (2, "B2"): "cup ⌀111; shapes page",
    (3, "A1"): "notch 230 × 270 LATER, when the loop is printed; shapes page",
    (3, "A2"): "cup ⌀111 now; notch 230 × 270 LATER, when the loop is printed; shapes page",
    (3, "TX"): "straight-line taxi shape; shapes page",
    (3, "FW"): "cut right across the strip, ends square: we trim them at the build",
    (4, "F"): "pole holes ⌀21 and, in module 3, the cup ⌀111; shapes page",
    (4, "P"): "⌀21 hole through the centre of each 80 × 80 foot",
    (5, "2A"): "2 side boards from one blank: 116 tall, rising to 375 at 1380 along, then level. NOT one straight slope; shapes page",
    (5, "1A"): "two corner notches 40 × 12 at the ramp end; shapes page",
    (5, "2C"): "six SQUARE holes 121 × 121; shapes page",
    (5, "2D"): "STRAIGHT top: {lo} tall at one end, {hi} at the other; shapes page",
    (5, "2H"): "GABLE top: sides 800, peak 980 in the middle; shapes page",
    (6, "4B"): "three mouths ⌀111; shapes page", (6, "4C"): "three square openings 140 × 100; shapes page",
    (6, "6C"): "cup ⌀111; shapes page", (6, "5E"): "300 × 300 corner off at 45°; shapes page",
    (6, "5C"): "plain rectangle: we trim the ends at the build", (6, "7C"): "plain rectangle: we trim the ends at the build",
    (6, "7E"): "TRIANGLES; shapes page", (6, "7F"): "right TRIANGLES; shapes page",
    (7, "G1"): "cup ⌀111, 550 from the bridge end, centred",
    (7, "D2"): "cut LAST: we give you the height once the grass is measured. Keep B4's top two strips in one piece", (7, "D3"): "cut LAST, to exactly the same height as D2",
    (8, "D"): "a matched pair; no holes", (8, "N"): "a skyline shape, drawn after the mock-up", (8, "F"): "cut into the ramp's formers after the mock-up",
    (8, "W"): "cut into triangles after the mock-up", (8, "P"): "cut into small squares after the mock-up",
}


import make_hole05_build as H5M                                         # noqa: E402
import make_colour_order as CO                                          # noqa: E402
_o = H5M.former_offsets()
SHAPE[(5, "2D")] = SHAPE[(5, "2D")].format(lo=round(_o[0][1] * 10), hi=round(_o[-1][1] * 10))


def f(v):
    s = f"{v * 10:.1f}"
    return s[:-2] if s.endswith(".0") else s


def shape(hole, pid, name):
    for k in ((hole, pid), (hole, pid.rstrip("0123456789")), (hole, pid[:2]), (hole, pid[:1])):
        if k in SHAPE:
            return SHAPE[k]
    return "–"                                                          # a plain rectangle


def clean(name):
    """The part's name without sizes: the size column has them, in mm (some tool names carry cm)."""
    n = re.sub(r"\s*\((square|octagon|octagons|gable top|sloping top|turned|5 layers each|from the slide)\)", "", name)
    n = re.sub(r"\s*\d[\d.]*( × \d[\d.]*)+", "", n)
    n = re.sub(r",?\s*≈?\s*\d[\d.]* (high|long|tall)\b", "", n)
    return re.sub(r"\s*≈ \d+$| at x \d+$| blank$| blank \(nested pair\)$", "", n).strip()


def rows():
    """{hole: [(ids, part, th, L, W, qty, note)]}: identical pieces merged."""
    out = OrderedDict((h, OrderedDict()) for h in range(1, 9))
    for p in C.collect():
        name = p["name"]
        a, b = max(p.get("leave") or p["L"], p["W"]), min(p["L"], p["W"])
        key = (re.sub(r"\d+$", "", p["id"]) if p["kind"] == "rect" or p["key"] in ("TX", "FW") else p["id"], "" if p["key"] == "FW" else name, "12", a, b)
        r = out[p["hole"]].setdefault(key, [[], name, "12", a, b, 0, shape(p["hole"], p["id"], name)])
        r[0].append(p["id"])
        r[5] += p["q"]
    for (h, pid, name, x, y, w, hh) in C.layout_36():
        if (h, pid[:1]) == (1, "C"):
            continue                                                    # the bent band: replaced by the skirt faces
        a, b = max(w, hh), min(w, hh)
        key = (pid, name, "3.6", a, b)
        nm = "cup box bottom" if pid == "3B" else name
        r = out[h].setdefault(key, [[], nm, "3.6", a, b, 0, "six round holes ⌀111; shapes page" if pid == "2J" else "–"])
        r[0].append(pid)
        r[5] += 1
    out[1][("SK60",)] = [["SK1–SK3"], "island skirt faces", "3.6", 60.0, 10.0, 3, "from the spare 3.6 mm sheet; shapes page"]
    out[1][("SK42",)] = [["SK4–SK7"], "island skirt faces", "3.6", DIAG / 10, 10.0, 4, "from the spare 3.6 mm sheet; shapes page"]
    for pid, name, L, W, q, note in H8M.parts():
        a, b = max(L, W), min(L, W)
        out[8][(pid,)] = [[pid], name, "12", a, b, q, shape(8, pid, name)]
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
                r = (r[0], re.sub(r",?\s*\(?trim to [\d.]+\)?", "", r[1]), r[2], float(m.group(1)), r[4], r[5], "–")
            if h == 3 and r[1].startswith("rib, module") and r[5] == 3:     # the middle rib of each module is 24 shorter
                fixed.append((r[0], clean(r[1]) + " (edges)", r[2], r[3], r[4], 2, "–"))
                r = (r[0], r[1] + " (middle)", r[2], round(r[3] - 2.4, 1), r[4], 1, "24 shorter than the other two")
            fixed.append((r[0], clean(r[1])) + tuple(r[2:]))
        lst = fixed
        lst.sort(key=lambda r: (r[2] != "12", -r[3] * r[4]))
        res[h] = lst
    return res


def html(res):
    css = """@page{size:A4;margin:11mm} body{font-family:Arial,Helvetica,sans-serif;color:#1d2433}
    h1{font-size:21px;margin:0 0 6px} h2{font-size:17px;margin:0 0 6px;page-break-before:always} h2.first{page-break-before:auto}
    table{border-collapse:collapse;width:100%;font-size:11px} td,th{border:1px solid #c9ced6;padding:3px 5px;text-align:left;vertical-align:top}
    th{background:#eef0f3} td.n{text-align:right;white-space:nowrap} tr.thin td{background:#f6f2ff} p,li{font-size:12.5px;line-height:1.45}
    .tot td{font-weight:bold;background:#eef0f3}
    h3{font-size:14px;margin:12px 0 4px} .box{border:2px solid #b42318;padding:6px 8px} ol,ul{margin:4px 0}
    .now{color:#1f7a3d} .wait{color:#b42318} .why{font-size:12px;font-weight:bold;margin:0 0 6px}"""
    n12 = sum(r[5] for h in res for r in res[h] if r[2] == "12")
    n36 = sum(r[5] for h in res for r in res[h] if r[2] == "3.6")
    parts12 = [p for p in C.collect() if p["th"] == "12"]
    fill = (sum(p["L"] * p["W"] * p["q"] for p in parts12) + sum(p[2] * p[3] * p[4] for p in H8M.parts())) / (17 * C.SX * C.SY)
    tag = lambda h: "CUT NOW" if C.RELEASE[h][0] == "now" else "WAIT"
    cls = lambda h: C.RELEASE[h][0]
    summ = "".join(f"<tr><td>{h}</td><td>{NAMES[h]}</td><td><b class='{cls(h)}'>{tag(h)}</b> {C.RELEASE[h][1]}</td><td>{SHEETS[h]}</td>"
                   f"<td class='n'>{sum(r[5] for r in res[h] if r[2] == '12')}</td>"
                   f"<td class='n'>{sum(r[5] for r in res[h] if r[2] == '3.6') or '–'}</td></tr>"
                   for h in sorted(res, key=lambda h: (cls(h) != "now", h)))
    b = [f"""<h1>MINI GOLF · CUT LIST BY HOLE · {ISSUED} · all sizes in mm</h1>
<p class="box"><b>This replaces the lists dated 18 Dec and 22 Dec.</b> New in issue 2: holes 3, 4 and 7 can be cut now. No size has changed since the first 22 Dec list. If you have cut from the 18 Dec one, please check the five changes below first.</p>
<h3>Cut now, and wait</h3>
<table><tr><th>Hole</th><th></th><th>When</th><th>On sheets</th><th>12 mm pieces</th><th>3.6 mm pieces</th></tr>{summ}
<tr class="tot"><td></td><td>All</td><td></td><td></td><td class="n">{n12}</td><td class="n">{n36}</td></tr></table>
<p><b>WAIT means don't cut any of it yet,</b> rectangles included. We'll tell you when.</p>
<h3>On the holes you cut now, three things come later</h3>
<ol><li><b>Hole 2's wheel slots:</b> after we've measured the real wheels. Cut the tops now.</li>
<li><b>Hole 3's loop notch (3·A1, 3·A2):</b> after the loop is printed and tested. Cut the rectangles and the cup hole now.</li>
<li><b>Hole 7's D2 and D3:</b> after we've measured the grass. They are the top two strips of sheet B4: rip its other strips first, measuring from the
opposite long edge, and keep the last piece (about 210 wide) whole.</li></ol>
<h3>What changed since 18 Dec</h3>
<ol><li><b>5·2A side boards:</b> not one straight slope. 116 tall at the low end, rising to 375 at 1380 along, then level to the end. If they're already cut
as a straight 116 → 375, keep them and tell us.</li>
<li><b>5·1A run-up base:</b> two corner notches, 40 × 12, were missing.</li>
<li><b>3·FW1, FW2 funnel walls:</b> cut 600 long with square ends. No angles.</li>
<li><b>7·D3 spacers:</b> cut last, to the same height as D2.</li>
<li><b>Hole 8:</b> nothing yet, not even the rectangles.</li></ol>
<h3>How to use this list</h3>
<ul><li><b>Plywood: 17 sheets of 12 mm and 2 of 3.6 mm, 2440 × 1220</b> (S${17 * PRICES['12'] + 2 * PRICES['3.6']:.2f}). Nest them your own way if you like, but it's tight:
the 12 mm pieces fill about {fill * 100:.0f}% of the sheets. <b>The layouts at the back are sure to fit</b> (4 mm allowed per cut; your blade takes 3), so plan any other nesting on paper before cutting.</li>
<li><b>Sizes are finished sizes</b>, length × width. Some pieces (the end caps, end rails and inner ribs of holes 2 and 3) are drawn a little longer
on the layouts: trim them to this list. Keep the face grain along the longer side where the layout allows.</li>
<li><b>Last column:</b> "–" is a plain rectangle. Anything with a hole or a shape says so, and the <b>shapes and holes pages</b> after the lists give every position.
No curves anywhere: round holes are only cups and mouths (111 mm hole saw) and hole 4's pole holes (21 mm).</li>
<li><b>Mark every piece</b> with its hole and part (for example <b>4·F</b>), keep each hole's pieces together, and keep every offcut.</li>
<li><b>Measure the real sheets first.</b> If the 12 mm is really 11.5, or a sheet is under 2440 × 1220, tell us before cutting.</li></ul>"""]
    for i, (h, lst) in enumerate(res.items()):
        trs = "".join(f"<tr class='{'thin' if r[2] == '3.6' else ''}'><td>{h}·{r[0]}</td><td>{r[1]}</td><td class='n'>{r[2]}</td>"
                      f"<td class='n'><b>{f(r[3])} × {f(r[4])}</b></td><td class='n'>{r[5]}</td><td>{r[6]}</td></tr>" for r in lst)
        q12, q36 = sum(r[5] for r in lst if r[2] == "12"), sum(r[5] for r in lst if r[2] == "3.6")
        b.append(f"<h2>Hole {h} · {NAMES[h]}  ({q12} × 12 mm{f', {q36} × 3.6 mm' if q36 else ''})</h2>"
                 f"<p class='why {cls(h)}'>{tag(h)}{': ' + C.RELEASE[h][1] if C.RELEASE[h][1] else ''}. On sheets {SHEETS[h]}.</p>"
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
    """The colour-coded order: its key, then the sheet layouts four to a page, so the labels can be read."""
    im = Image.open(COLOUR).convert("RGB")
    k, (key, boxes) = im.width / CO.SIZE[0], CO.boxes()
    crop = lambda bx: im.crop(tuple(round(v * k) for v in bx))
    PWd, PHt, M = 3300, 2333, 80                                         # A4 landscape at about 282 dpi
    pages = []

    def place(pg, c, x, y, w, h):
        r = min(w / c.width, h / c.height)
        pg.paste(c.resize((round(c.width * r), round(c.height * r)), Image.LANCZOS), (round(x), round(y)))
    pg = Image.new("RGB", (PWd, PHt), "white")
    tb, nt = key
    r = (PWd - 2 * M) / (tb[2] - tb[0])
    place(pg, crop(tb), M, M, PWd - 2 * M, PHt)
    place(pg, crop(nt), M + 20 * r, 2 * M + (tb[3] - tb[1]) * r, (nt[2] - nt[0]) * r, PHt)
    pages.append(pg)
    cw, ch = (PWd - 3 * M) / 2, (PHt - 3 * M) / 2
    for i in range(0, len(boxes), 4):
        pg = Image.new("RGB", (PWd, PHt), "white")
        for j, bx in enumerate(boxes[i:i + 4]):
            place(pg, crop(bx), M + (j % 2) * (cw + M), M + (j // 2) * (ch + M), cw, ch)
        pages.append(pg)
    pages[0].save(path, "PDF", resolution=PWd / 11.69, save_all=True, append_images=pages[1:])


if __name__ == "__main__":
    res = rows()
    shs, parts = CO.sheets()
    on = CO.counts(shs, parts)[1]
    SHEETS.update({h: ", ".join("3.6 mm spare" if n == "spare" else n for n in on[h]) for h in on})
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
