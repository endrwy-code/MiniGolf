#!/usr/bin/env python3
"""The Rev 10 cutter PDF for holes 1-8 (18 Dec): Rev 08 with batch B (B1-B6) replaced after hole 7's change, plus
the shapes-and-holes pages (no curves; the cutter cuts every hole and shape).

Hole 7 changed on 18 Dec (no river: one width 82.4, two side boards S1 180 x 20.8, the goal platform 80 wide), so
batch B was re-nested by make_combined_cut_list.py and redrawn by make_cutter_sheets.py. Rev 08's other pages are
unchanged: its cover and A1-A10 (batch A didn't change), and B7, B8 and the hole 8 pages.
22 Dec: the note page lists that day's corrections and points to MiniGolf-Cut-List-by-Hole.pdf, the one file to hand over.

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
body{font-family:Arial,Helvetica,sans-serif;margin:44px;color:#1d2433} h1{font-size:25px;margin:0 0 6px}
h2{font-size:16px;margin:18px 0 4px} p,li{font-size:13px;line-height:1.45} .k{color:#b42318;font-weight:bold} .box{border:2px solid #b42318;padding:8px 10px}
</style></head><body>
<h1>MINI GOLF / HOLES 1–8 · REV 10, corrected 22 Dec, issue 2</h1>
<p class="box"><b>Work from MiniGolf-Cut-List-by-Hole.pdf (22 Dec, issue 2).</b> This file is only the sheet-by-sheet detail behind it: the cutting steps for each sheet. If the two ever differ, the list is right.</p>
<h2>Cut now, and wait</h2>
<ul><li><b>Cut now: A1–A10 and B1–B6</b> (holes 1–7), and hole 1's skirt faces from the spare 3.6 mm sheet.</li>
<li><b>Later, on those sheets:</b> hole 2's wheel slots, the loop's notch in 3·A1 and 3·A2, and 7·D2 and D3. On B4, rip S3–S13 first, measuring from the bottom edge, and keep S1 and S2 in one piece.</li>
<li class="k">Wait for our go-ahead: B7–B8 (hole 8), rectangles too.</li></ul>
<h2>What these pages are</h2>
<ul><li>Page 1 (the old cover), A1–A10, B7, B8 and the hole 8 pages are from Rev 08. <b>B1–B6 are new</b>, and so are the shapes and holes pages that follow this one. Pieces moved between B1 and B6: don't use Rev 08's B pages.</li>
<li><b>Where a Rev 08 page says "home" or "we cut it", please cut it too:</b> every shape is on the shapes pages, all straight lines.</li>
<li>Rev 08's cover calls the second 3.6 mm sheet a spare: two 100 mm strips now come off it for hole 1's skirt. The bent band C1–C4 on A10 isn't needed: leave it as spare.</li></ul>
<h2>Corrected on 22 Dec</h2>
<ul><li><b>5·2A side boards (sheet A7):</b> 116 tall at the low end, rising straight to 375 at 1380 along, then level. Not one slope over the whole length.</li>
<li><b>5·1A run-up base (sheet A5):</b> two corner notches, 40 × 12, at the ramp end.</li>
<li><b>3·FW1, FW2:</b> about 600 long with square ends, not 480 and 540.</li>
<li><b>7·D2 and D3:</b> cut last, all five to the one height we give you.</li></ul>
<h2>Your saw and the sheets</h2>
<p>The layouts allow 4 mm between pieces and your cut is 3, so each leaves about 1 mm spare. Cut every piece to its written size; don't move the pieces closer together. Measure the sheets first: A1, A2, A3, A5, A6 and A10 need the full 1220 width. Rev 08's cover note on hole 3 (608 / 584) still applies: match those parts to the actual stock.</p>
<p><b>Total unchanged:</b> 17 × 12 mm + 2 × 3.6 mm, S$427.08.</p>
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
