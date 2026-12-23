#!/usr/bin/env python3
"""Photographs every painted hole in the 3D viewer, puts them on one sheet, and checks the colours against the chart.

Usage:  python3 tools/make_3d_viewer.py && python3 tools/make_colour_sheet.py
Writes, in docs/colours/: hole-01.png ... hole-08.png, all-8.png, colours.png (the sheet) and README.md (the table, and how much paint)
It fails if any painted surface that faces up isn't exactly its colour on the chart. Needs node and Playwright.
"""
import base64, html, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M          # noqa: E402
import make_skeleton_pack as K           # noqa: E402
import paint                             # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "colours")
VIEWER = os.path.join(ROOT, "for-the-carpenter", "skeleton", "3d-viewer.html")
NAMES = {1: "Statue of Liberty", 2: "Bike Wheels", 3: "Loop", 4: "Subway Car", 5: "Arcade Board", 6: "Pipes", 7: "Bridge", 8: "Midnight Pinball"}
FACING_UP = {3: ["darkgrey", "white"], 4: ["lightgrey", "blue"], 6: ["blue", "red", "yellow"], 7: ["lightgrey"], 8: ["yellow", "lightgrey"]}

SHOOT = """
const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1500,height:950},deviceScaleFactor:2});p.setDefaultTimeout(90000);
const err=[];p.on('pageerror',e=>err.push(String(e)));
await p.goto('file://'+process.argv[2]);
await p.addStyleTag({content:'nav,footer,#key,#head,#pick,#tags{display:none!important}'});
for(let k=0;k<=8;k++){
  await p.evaluate(k=>{viewer.go(k);dispatchEvent(new Event('resize'))},k);
  await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
  await p.locator('#gl').screenshot({path:process.argv[3]+'/shot-'+k+'.png'});
}
await b.close();if(err.length){console.error(err.join('\\n'));process.exit(1)}})()
"""
PRINT = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1000},deviceScaleFactor:1});
await p.goto('file://'+process.argv[2]);await p.locator('body').screenshot({path:process.argv[3]});await b.close()})()
"""


def node(code, *args):
    subprocess.run(["node", "-", *args], input=code, text=True, check=True)


def ring(o):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(o, o[1:] + o[:1]))) / 2e6


def areas():
    """Square metres to paint in each colour, on the high side: upright boards count both faces whole, floors one."""
    stripe = 0.2 * 0.7 + 0.2 * 0.13                          # hole 6: each colour's share of the lid and the front
    A = dict(red=stripe, blue=stripe + 2 * 0.6 * 0.24, yellow=stripe + 4 * 0.05, lightgrey=4 * 0.55 * 0.1, white=2 * 0.5 * 0.05)
    by_rgb = {paint.rgb(k): k for k in paint.PAINT}
    for s in K.train_paint(M.HOLES[4]()):                    # hole 4's windows, doors, stripe and headlights
        w = sorted((s.t, *(max(q[i] for q in s.outline) - min(q[i] for q in s.outline) for i in (0, 1))))
        A[by_rgb[tuple(s.rgb)]] = A.get(by_rgb[tuple(s.rgb)], 0) + w[1] * w[2] / 1e6
    for h, P in M.collect().items():
        for p in P:
            c = paint.on_wood(h, p)
            if not c or c in paint.OWN or (h == 1 and p.kind in ("Lane base", "Island top")):
                continue
            a = ring(p.outline) - sum(ring(M.cut_poly(q)) for q in p.cuts)
            A[c] = A.get(c, 0) + a * (2 if abs(p.N[2]) < 0.5 else 1)
    return A


def readme():
    A = areas()
    rows = []
    for c, (n, code, hx) in paint.PAINT.items():
        where = "; ".join(f"**{h}** {w}" for h, K in paint.KEY.items() for k, how, w in K if k == c and how == "Paint")
        rows.append(f"| {n} | {code} | `{hx}` | {where} | {A[c]:.1f} | {max(0.1, A[c] * 2 / 10):.1f} |")
    other = "; ".join(f"hole {h}, {how[0].lower() if how[0] == "B" else how[0]}{how[1:]}: {w}" for h, K in paint.KEY.items() for k, how, w in K if how != "Paint" and k not in paint.OWN)
    text = f"""# The course colours (team, 23 Dec)

![The eight holes in our colours](colours.png)

Turn them round in 3D: [`3d-viewer.html`](../../for-the-carpenter/skeleton/3d-viewer.html) (download it, open it in a browser). All eight together: [`all-8.png`](all-8.png).

| Colour | Nippon Paint code | On screen | Goes on (hole number first) | m², at most | Litres, 2 coats (estimate) |
|---|---|---|---|---|---|
""" + "\n".join(rows) + f"""

- **Grass, not paint:** holes {', '.join(map(str, paint.TURF[:-1]))} and {paint.TURF[-1]} (cutting plan: [`grass-cutting.png`](../grass-cutting.png)). The models show a typical turf green: with a photo of the team's rolls Claude can match it.
- **Bare wood, not paint:** hole 5's lane and ramp, about 2 m², with 2 or 3 coats of clear varnish (≈ 1 L). It stays on show, so keep the better face up, and no pencil marks or filler on it. The model shows a typical plywood; the real colour depends on the sheets.
- **Not paint, but the same colours:** {other}.
- **Litres are an estimate:** areas come from the model, on the high side (both faces of every upright board), at an assumed 10 m² a litre a coat. Read the tin. Bare plywood drinks the first coat, so prime it first: about {sum(A.values()) / 10:.0f} litres of primer for everything. Bright red and yellow often need a third coat.
- **The screen colours were read off the team's pictures of the colour chart.** A screen only comes close, so check a real chip in the shop before the tins are mixed.
- **To change a colour:** edit `tools/paint.py`, then run `make_skeleton_pack.py`, `make_3d_viewer.py`, `make_colour_sheet.py` (it writes this page) and `make_poster.py` (the studio pictures in `docs/poster/`; needs Blender), all in `tools/`.
"""
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write(text)


def trim(im, pad=60):
    """Crop to the model (the background is one flat colour)."""
    from PIL import Image, ImageChops
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    x0, y0, x1, y1 = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 6 else 0).getbbox()
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def main():
    from PIL import Image
    os.makedirs(OUT, exist_ok=True)
    pics = {}
    with tempfile.TemporaryDirectory() as tmp:
        node(SHOOT, VIEWER, tmp)
        for k in range(9):
            im = Image.open(os.path.join(tmp, f"shot-{k}.png")).convert("RGB")
            seen = {c: n for n, c in im.getcolors(1 << 24)}
            for key in FACING_UP.get(k, []):
                want = tuple(int(paint.PAINT[key][2][i:i + 2], 16) for i in (1, 3, 5))
                assert seen.get(want, 0) > 150, f"hole {k}: {key} {want} isn't on screen exactly ({seen.get(want, 0)} pixels)"
            pics[k] = os.path.join(OUT, f"hole-0{k}.png" if k else "all-8.png")
            trim(im).save(pics[k], optimize=True)
        print("colours match the chart exactly:", ", ".join(f"hole {k} {'/'.join(v)}" for k, v in FACING_UP.items()))
        uri = lambda f: "data:image/png;base64," + base64.b64encode(open(f, "rb").read()).decode()
        sw = lambda c: f'<i style="background:{paint.css(c)}"></i>'
        cards = "".join(
            f'<section><img src="{uri(pics[h])}"><h2>{h}&ensp;{NAMES[h]}</h2><ul>' +
            "".join(f"<li>{sw(c)}<span><b>{html.escape(paint.PAINT[c][0] if how == 'Paint' else how)}</b> {html.escape(where)}</span></li>" for c, how, where in paint.KEY[h]) +
            "</ul></section>" for h in NAMES)
        chips = "".join(f'<div>{sw(c)}<b>{n}</b><small>{code}{'' if c in paint.OWN else '<br>' + hx}</small></div>' for c in (*paint.PAINT, *paint.OWN) for n, code, hx in [paint.swatch(c)])
        doc = f"""<!DOCTYPE html><meta charset="utf-8"><style>
body{{margin:0;padding:44px 48px;width:1700px;box-sizing:border-box;background:#fff;color:#1c2321;font:17px/1.35 "Liberation Sans",Arial,sans-serif}}
h1{{font-size:36px;margin:0 0 4px}}p{{margin:0 0 22px;color:#4c5753}}
.chips{{display:grid;grid-template-columns:repeat(9,1fr);gap:14px;margin-bottom:30px}}.chips i{{display:block;height:74px;border-radius:7px;border:1px solid #b9c1bd;margin-bottom:7px}}
.chips b,.chips small{{display:block}}.chips small{{color:#4c5753;font-size:14.5px}}
main{{display:grid;grid-template-columns:repeat(2,1fr);gap:26px}}section{{border:1px solid #cfd6d2;border-radius:10px;overflow:hidden}}
section img{{display:block;width:100%;height:440px;object-fit:contain;background:#e9eeeb}}h2{{font-size:23px;margin:14px 20px 6px}}
ul{{list-style:none;margin:0;padding:0 20px 18px;display:grid;grid-template-columns:1fr 1fr;gap:7px 18px}}li{{display:flex;gap:9px;font-size:16px}}
li i{{flex:none;width:22px;height:22px;border-radius:4px;border:1px solid #b9c1bd}}</style>
<h1>The eight holes in our colours</h1><p>From the 3D models, 23 Dec. Swatches are read off the Nippon Paint chart pictures; check a real chip in the shop.</p>
<div class="chips">{chips}</div><main>{cards}</main>"""
        page = os.path.join(tmp, "sheet.html")
        open(page, "w", encoding="utf-8").write(doc)
        node(PRINT, page, os.path.join(OUT, "colours.png"))
    readme()
    print("wrote", OUT, sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
