#!/usr/bin/env python3
"""The Rev 10 cutter PDF for holes 1-8 (18 Dec): Rev 08 with batch B (B1-B6) replaced after hole 7's change, plus
the shapes-and-holes pages (no curves; the cutter cuts every hole and shape, nothing is cut at home).

Hole 7 changed on 18 Dec (no river: one width 82.4, two side boards S1 180 x 20.8, the goal platform 80 wide), so
batch B was re-nested by make_combined_cut_list.py and redrawn by make_cutter_sheets.py. Rev 08's other pages are
unchanged: its cover and A1-A10 (batch A didn't change), and B7, B8 and the hole 8 pages.

Usage:  python3 tools/make_combined_cut_list.py && python3 tools/make_cutter_sheets.py && python3 tools/make_cutter_shapes.py \
        && python3 tools/make_rev10_pdf.py
Writes: for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev10.pdf
Needs pypdf, node and Playwright.
"""
import json, os, subprocess, sys, tempfile
from pypdf import PdfReader, PdfWriter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT  # noqa: E402

D = os.path.join(ROOT, "for-the-carpenter", "cutter-sheets")
REV08, NEW, SHAPES, OUT = (os.path.join(D, n) for n in ("MiniGolf-1-8-Cutter-Rev08.pdf", "cutter-sheets.pdf", "shapes-and-holes.pdf",
                                                        "MiniGolf-1-8-Cutter-Rev10.pdf"))

NOTE = """<html><head><meta charset="utf-8"><style>
body{font-family:Arial,Helvetica,sans-serif;margin:48px;color:#1d2433} h1{font-size:26px;margin:0 0 6px}
h2{font-size:17px;margin:22px 0 6px} p,li{font-size:13.5px;line-height:1.5} .k{color:#b42318;font-weight:bold}
table{border-collapse:collapse;font-size:13px} td,th{border:1px solid #c9ced6;padding:4px 8px;text-align:left}
</style></head><body>
<h1>MINI GOLF / HOLES 1–8 · REV 10</h1><p><b>Read this page first.</b> Rev 10 = Rev 08 with sheets <b>B1–B6 replaced</b> (18 Dec), plus the <b>shapes and holes</b> pages that follow this one: <b>the cutter cuts every hole and shape too, and there are no curves.</b> Everything else is Rev 08 unchanged: the cover (page 1), A1–A10, B7–B8 and the hole 8 pages.</p>
<h2>Your saw: 3 mm</h2><p>The layouts allow 4 mm between pieces, so each cut leaves about 1 mm spare. Cut every piece to its written size; don't move the pieces closer together. Measure the sheets first: A1, A2, A3, A5, A6 and A10 need the full 1220 width.</p>
<h2>No curves (18 Dec)</h2><ul><li>Hole 1: the island top is an octagon (corners off at 45°), with seven flat skirt faces from the spare 3.6 mm sheet. Rev 08's bent band (C1–C4 on A10) isn't used: keep it as spare.</li><li>Hole 5: straight formers, a gable sign, square holes in the deck.</li><li>Hole 3: straight-line taxis. Hole 6: square openings in the far wall.</li><li>Round holes: cups and mouths (111 mm hole saw), hole 4's poles (21 mm).</li></ul>
<p class="k">Total unchanged: 17 × 12 mm + 2 × 3.6 mm (one spare), S$427.08. Batch B is still 6 sheets.</p>
<h2>Why B1–B6 changed: hole 7 (the bridge)</h2>
<ul><li>No river. The whole hole is one width, 824 mm outside, end to end.</li>
<li><b>New part 7·S1:</b> two side boards, 1800 × 208, between the platforms.</li>
<li>The goal platform narrows from 1000 to 800 inside: G1 1100 × 800, G3 800 × 208, G4 800 × 88, G5 220 × 108.</li>
<li>Unchanged: the bridge D1 1800 × 200, D2 1800 × 96 (rip it to the measured grass height, as Rev 08's B5 note says), D3, and the tee platform.</li></ul>
<h2>The B pages that follow</h2>
<p>B1–B6 come from the team's tool (<code>tools/make_cutter_sheets.py</code>). They are drawn in the original page style, in mm, with the same marks (hole·part).
Holes 3 and 4 were re-nested with hole 7, so <b>pieces moved between B1 and B6</b>. Cut from these pages, not Rev 08's B pages.</p>
<p><b>The spare 3.6 mm sheet is no longer uncut:</b> two 100 mm strips come off it for hole 1's skirt (shapes pages). The rest stays whole.</p>
<p>Rev 08's cover note on hole 3 (608 / 584) still applies: match those parts to the actual stock.</p>
</body></html>"""


def note_pdf(path):
    with tempfile.TemporaryDirectory() as td:
        html, js = os.path.join(td, "n.html"), os.path.join(td, "n.js")
        open(html, "w").write(NOTE)
        open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                            f"await p.goto('file://{html}');await p.pdf({{path:{json.dumps(path)},format:'A4'}});await b.close();}})();")
        subprocess.run(["node", js], check=True)


if __name__ == "__main__":
    old, new = PdfReader(REV08), PdfReader(NEW)
    with tempfile.TemporaryDirectory() as td:
        np = os.path.join(td, "note.pdf")
        note_pdf(np)
        w = PdfWriter()
        w.add_page(old.pages[0])
        for p in PdfReader(np).pages:
            w.add_page(p)
        for p in PdfReader(SHAPES).pages:           # shapes and holes, every hole but 8
            w.add_page(p)
        for i in range(1, 11):                       # A1-A10, unchanged
            w.add_page(old.pages[i])
        for i in range(11, 17):                      # B1-B6, new
            assert "SHEET B" in (new.pages[i].extract_text() or ""), i
            w.add_page(new.pages[i])
        for i in range(17, len(old.pages)):          # B7, B8, hole 8
            w.add_page(old.pages[i])
        with open(OUT, "wb") as f:
            w.write(f)
    print("wrote", OUT, len(PdfReader(OUT).pages), "pages")
