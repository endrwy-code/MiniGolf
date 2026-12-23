#!/usr/bin/env python3
"""Every hole's current drawings in one PDF, for printing or sharing.

Usage:  python3 tools/make_all_drawings.py
Writes: docs/all-drawings.pdf (A3 landscape: a contents page, then one drawing a page)

DRAWINGS below lists, hole by hole, the drawings that are current (superseded rounds are left out). Update it when a hole
gets a new drawing, re-run the hole's tool first, then this. Needs node, Playwright and Pillow.
"""
import base64, io, json, os, subprocess, sys, tempfile, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT  # noqa: E402
from PIL import Image  # noqa: E402

# (hole, drawing title, path from the repo root, status note)
DRAWINGS = [
    ("Course", "Floor plan (Claude's proposal)", "venue/floor-plan.png", "Proposal 17 Dec, not decided"),
    ("1 Statue of Liberty", "The plan (simple)", "holes/01-statue-of-liberty/plan-simple.png", "Settled 16 Dec"),
    ("1 Statue of Liberty", "The plan (full)", "holes/01-statue-of-liberty/plan.png", "Settled 16 Dec"),
    ("1 Statue of Liberty", "Cutting diagram", "for-the-carpenter/hole-01-cutting.png", "Cut now"),
    ("2 Bike wheels", "The plan", "holes/02-bike-wheels/plan.png", "Settled 16 Dec"),
    ("2 Bike wheels", "Cutting diagram", "for-the-carpenter/hole-02-cutting.png", "Cut now (slots after measuring the wheels)"),
    ("3 Loop", "The plan", "holes/03-loop/plan.png", "Settled 17 Dec; test the loop and the paint first"),
    ("3 Loop", "Cutting diagram", "for-the-carpenter/hole-03-cutting.png", "Settled 17 Dec"),
    ("4 Subway Car", "The plan", "holes/04-subway-car/plan.png", "Settled 17 Dec; passengers added 18 Dec"),
    ("4 Subway Car", "Passengers: 7 printed figures as obstacles", "holes/04-subway-car/people-proposal.png", "18 Dec; positions set in the play test"),
    ("4 Subway Car", "Cutting diagram", "for-the-carpenter/hole-04-cutting.png", "Settled 17 Dec"),
    ("5 Arcade Board", "How it looks and plays", "holes/05-arcade-board/look.png", "Settled 17 Dec"),
    ("5 Arcade Board", "The plan, every size", "holes/05-arcade-board/plan.png", "Settled 17 Dec"),
    ("5 Arcade Board", "Cutting diagram", "for-the-carpenter/hole-05-cutting.png", "Cut now"),
    ("6 Pipes", "Round 4: the box before the corner", "holes/06-pipes/round4.png", "Round 4 OK'd 17 Dec"),
    ("6 Pipes", "The final plan: how it plays and the four fixes", "holes/06-pipes/final.png", "Settled 17 Dec"),
    ("6 Pipes", "Round 4: how it's built", "holes/06-pipes/build.png", "Build OK'd 17 Dec, with the four play fixes"),
    ("6 Pipes", "Cutting diagram (round 4)", "for-the-carpenter/hole-06-cutting.png", "Cut it"),
    ("7 Bridge", "How it looks and how to make it", "holes/07-bridge/look.png", "18 Dec: no river, one width 82.4"),
    ("7 Bridge", "How it's built", "holes/07-bridge/build.png", "18 Dec: no river, one width 82.4, side boards"),
    ("7 Bridge", "The plan", "holes/07-bridge/plan.png", "18 Dec: bridge 20 wide, no river"),
    ("7 Bridge", "Cutting diagram", "for-the-carpenter/hole-07-cutting.png", "18 Dec: 2 sheets, side boards S1 added"),
    ("8 Midnight Pinball", "How it looks", "holes/08-midnight-pinball/look.png", "Chosen 18 Dec (Rev 08); mock-up first"),
    ("8 Midnight Pinball", "How it plays", "holes/08-midnight-pinball/plan.png", "Chosen 18 Dec (Rev 08); mock-up first"),
    ("8 Midnight Pinball", "How it's built", "holes/08-midnight-pinball/build.png", "Chosen 18 Dec (Rev 08); mock-up first"),
    ("8 Midnight Pinball", "Cutting diagram (B7, B8)", "for-the-carpenter/hole-08-cutting.png", "Cut after the mock-up"),
    ("Holes 1–8", "The whole plywood order, colour-coded by hole", "for-the-carpenter/colour-coded-order.png", "Proposal 18 Dec, to OK"),
    ("9 Corner Pocket", "How it looks and the rules", "holes/09-corner-pocket/look.png", "Proposal 23 Dec, not decided"),
    ("9 Corner Pocket", "The plan", "holes/09-corner-pocket/plan.png", "Proposal 23 Dec, not decided"),
    ("9 Corner Pocket", "Cutting diagram", "for-the-carpenter/hole-09-cutting.png", "Proposal: don't cut yet"),
    ("10 Quarter pipe", "Round 1: Claude's reading", "holes/10-quarter-pipe/plan.png", "Round 1: keep or drop still open"),
    ("10 Quarter pipe", "Rib template", "holes/10-quarter-pipe/rib-template.png", "Full size on A4: holes/10-quarter-pipe/rib-template-A4.pdf"),
]
# The carpenter builds the simple version (22 Dec). Every earlier plan and cutting diagram of holes 1-8 says so on its own page.
DRAWINGS = [(h, d, p, "EARLIER VERSION, before 22 Dec: don't cut from this") if h[0] in "1234567H" or "cutting" in p and h[0] == "8" else (h, d, p, s)
            for h, d, p, s in DRAWINGS]
COMBINED = ("for-the-carpenter/combined-cutting-A.png", "for-the-carpenter/combined-cutting-B.png")   # tall: split by combined_pages()
NOT_STARTED = "Hole 8 is Midnight Pinball (chosen 18 Dec); hole 9 is a proposal."
OUT = os.path.join(ROOT, "docs", "all-drawings.pdf")


def img_data(path, max_w=2600, crop=None):
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    if crop:                                   # (top, bottom) as fractions of the height: a tall drawing over several pages
        im = im.crop((0, round(crop[0] * im.height), im.width, round(crop[1] * im.height)))
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def combined_pages():
    """The combined cutting plan, one picture per batch, as page entries: the header and 2 rows of sheets, then 3 rows a page.
    Layout constants as in tools/make_combined_cut_list.py (rendered at 2 px per unit)."""
    top, row_h, tail, title = 290, 122 * 3.7 + 92, 30, 45
    out = []
    for path in COMBINED:
        batch = path.rsplit("-", 1)[1][0]
        h = Image.open(os.path.join(ROOT, path)).height / 2
        rows = round((h - top - tail) / row_h)
        cuts, r = [0.0], 2
        while r < rows:
            cuts.append((top + r * row_h - title) / h)
            r += 3
        cuts.append(1.0)
        n = len(cuts) - 1
        out += [("Holes 1–7", f"Combined plywood order (proposal), batch {batch}, part {i + 1} of {n}", path, "EARLIER VERSION: don't cut from this",
                 (cuts[i], cuts[i + 1])) for i in range(n)]
    return out


def main():
    global DRAWINGS
    DRAWINGS = DRAWINGS + combined_pages()
    today = datetime.date.today().strftime("%-d %b %Y")
    rows = "".join(f"<tr><td>{i + 2}</td><td>{e[0]}</td><td>{e[1]}</td><td>{e[3]}</td></tr>" for i, e in enumerate(DRAWINGS))
    pages = [f"""<section class="cover"><h1>Countdown party mini golf: every drawing</h1>
<p class="sub">Compiled {today} from <code>main</code>. Holes 1–8, the ideas for 9 and 10, the floor plan and the combined wood order. {NOT_STARTED}
Sizes in cm. <b>To cut or build, use only <code>for-the-carpenter/skeleton/print/Mini-Golf-Carpenter.pdf</code></b> (the simple version, 22 Dec). The drawings here show how each hole looks and plays, and most have the earlier sizes.</p>
<table><tr><th>Page</th><th>Hole</th><th>Drawing</th><th>Status</th></tr>{rows}</table></section>"""]
    for i, e in enumerate(DRAWINGS):
        h, d, p, s = e[:4]
        crop = e[4] if len(e) > 4 else None
        who = h if h[0] in "CH" else f"Hole {h}"
        pages.append(f"""<section><div class="head"><b>{who}</b> · {d} <span>{s} · page {i + 2} · {p}</span></div>
<div class="img"><img src="{img_data(p, crop=crop)}"></div></section>""")
    css = """@page{size:A3 landscape;margin:10mm}html,body{margin:0;font-family:Helvetica,Arial,sans-serif;color:#1d2330}
section{height:276mm;page-break-after:always;display:flex;flex-direction:column}section:last-child{page-break-after:auto}
.head{font-size:13pt;padding:0 0 3mm;border-bottom:1px solid #ccd;margin-bottom:3mm}.head span{float:right;color:#667;font-size:10pt}
.img{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}.img img{max-width:100%;max-height:100%;object-fit:contain}
.cover h1{font-size:28pt;margin:10mm 0 4mm}.sub{font-size:13pt;color:#445;max-width:340mm}
table{border-collapse:collapse;font-size:12pt;margin-top:8mm}td,th{border-bottom:1px solid #dde;padding:2.2mm 5mm;text-align:left}th{color:#667}"""
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(pages)}</body></html>"
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "p.html")
        open(hp, "w").write(html)
        js = os.path.join(td, "r.js")
        open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
                            f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(OUT)},preferCSSPageSize:true,printBackground:true}});"
                            "await b.close();})();")
        subprocess.run(["node", js], check=True)
    print("wrote", OUT, f"({len(DRAWINGS) + 1} pages, {os.path.getsize(OUT) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
