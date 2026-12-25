#!/usr/bin/env python3
"""The pages of the carpenter's version (used by make_wood_carpenter.py). Pictures and numbers; words only where a number can't say it."""
import base64, math, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M      # noqa: E402
import make_skeleton_pack as K       # noqa: E402
import wood_pages as G               # noqa: E402
import wood_parts as W               # noqa: E402

L, P8, T = W.L, W.P8, W.T
TAN, BLUE = "#f3d9a8", "#cfe2f6"                                # 12 mm wood, 3 mm wood
CSS = """
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:12pt/1.35 Inter,"Liberation Sans",sans-serif;color:#1d2126;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10mm 14mm 14mm;position:relative;overflow:hidden;break-after:page}
.top{display:flex;align-items:center;gap:5mm;margin-bottom:3mm;border-bottom:.6mm solid #1d2126;padding-bottom:2mm}
.top b{font:800 40pt/1 "Inter Display",Inter}.top span{font:750 22pt/1.1 "Inter Display",Inter}.top em{margin-left:auto;font:700 13pt Inter;font-style:normal}
h3{font:750 14pt/1.2 Inter;margin:3mm 0 1.5mm}h3 small{font-weight:500;font-size:12pt;color:#5a6067}
.foot{position:absolute;left:14mm;right:14mm;bottom:6mm;display:flex;justify-content:space-between;font-size:8pt;color:#6b7076}
.pic{position:relative;margin:0 auto}.pic img{display:block;width:100%}.pic svg{position:absolute;inset:0;width:100%;height:100%}
.pic i{position:absolute;transform:translate(-50%,-50%);min-width:7.4mm;height:7.4mm;border-radius:3.7mm;padding:0 1.6mm;background:#fff;border:.4mm solid #1d2126;font:700 10pt/6.5mm Inter;text-align:center;font-style:normal;white-space:nowrap}
.pic u{position:absolute;transform:translate(-50%,-50%);background:#fff;color:#1b5fa8;font:750 12pt/1 Inter;text-decoration:none;padding:.5mm 1.2mm;border-radius:1mm;white-space:nowrap}
.row{display:flex;gap:5mm;align-items:center;justify-content:space-between}.cap{text-align:center;font:650 11pt/1.3 Inter;margin-top:1mm}.cap b{font-size:13pt}
table{border-collapse:collapse;width:100%}td{padding:1.15mm 1.5mm;border-bottom:.2mm solid #c9ccd0;font:600 12.5pt/1.2 Inter;white-space:nowrap}
td.l{font-weight:800;width:15mm;text-align:center;border:.3mm solid #1d2126}td.n{text-align:right;font-weight:800}td.t{color:#5a6067;font-weight:500;font-size:11pt;text-align:right}
.wood{display:flex;gap:5mm;margin-top:3mm}.wood div{flex:1;border:.4mm solid #1d2126;border-radius:2mm;padding:2.2mm 3mm;font:600 12pt/1.3 Inter}.wood b{font:800 17pt/1.2 "Inter Display",Inter;display:block}
svg{display:block;margin:0 auto;font-family:Inter}
"""


def deck(p, letter, at, cross, k):
    """A frame's top board from above, the end nearest the tee on the left: its cut-outs, and where the cross pieces under it stand."""
    d = G.Dr(-14 * k / 2.2, -13 * k, p.L + 7 * k, p.W + 9 * k, k)
    d.rect(0, 0, p.L, p.W, fill=TAN)
    for x in at:
        d.rect(x, 0, T, p.W, fill="none", line="#8a6d3b", w=0.22, dash="1 .8")
        d.text(x + (T if x == at[0] else 0), -3.4 * k, str(x), 2.7, True, col="#8a6d3b")
    d.text(-4.2 * k, -3.4 * k, cross, 3, True, col="#8a6d3b")
    d.dim(0, p.W, p.L, p.W, str(p.L), off=5)
    d.dim(0, 0, 0, p.W, str(p.W), off=4)
    for c in p.cuts:
        u, v = c["u"], c["v"]                                    # v runs from the right-hand edge as you play: the bottom of this drawing
        if c["shape"] == "round":
            d.circle(u, v, c["d"] / 2, line="#b3261e", w=0.45)
            d.text(u, v + c["d"] / 2 + 2.6 * k, f'⌀{c["d"]}', 3.1, True, col="#b3261e")
            d.dim(0, 0, u, 0, str(round(u)), off=-9)
            d.dim(u, 0, u, v, str(round(v)), off=-3.2)
        else:
            a, b = c["a"], c["b"]
            d.rect(u - a / 2, v - b / 2, a, b, fill="#fff", line="#b3261e", w=0.45)
            left = u - a / 2 < 1
            x = a if left else p.L - a
            d.text(u, v, str(round(b)), 3.2, True, turn=-90, col="#1b5fa8")
            d.dim(u - a / 2, v + b / 2, u + a / 2, v + b / 2, str(round(a)), off=2.6)
            for y0, y1 in ((0, v - b / 2), (v + b / 2, p.W)):
                d.dim(x, y0, x, y1, str(round(y1 - y0)), off=2.6 if not left else -2.6)
    d.text(p.L * 0.3, p.W * 0.5, letter, 7, True)
    return d.svg()


def section(inside):
    """The box cut across: the heights."""
    k = inside / 72
    d = G.Dr(-13 * k, -9 * k, inside + 24 + 13 * k, 265 + 4 * k, k)
    d.rect(-12, 0, 12, 265, fill=TAN), d.rect(inside, 0, 12, 265, fill=TAN)
    d.rect(0, 0, inside, 153, fill="#faf3e4"), d.rect(0, 153, inside, 12, fill=TAN)
    d.dim(-12, 0, -12, 265, "265", off=4.5)
    d.dim(inside * 0.3, 0, inside * 0.3, 153, "153", off=0.01)
    d.dim(inside * 0.7, 165, inside * 0.7, 265, "100", off=0.01)
    d.dim(0, 0, inside, 0, str(inside), off=-4.5)
    d.text(inside + 12 + 6 * k, 159, "12", 3.1, True, col="#1b5fa8")
    return d.svg()


def taxi():
    d = G.Dr(-45, -45, 345, 145, 4.4)
    d.poly(M.TAXI, fill=TAN)
    d.dim(0, 0, 300, 0, "300", off=-5)
    d.dim(90, 100, 210, 100, "120", off=5)
    d.dim(0, 50, 60, 50, "60", off=4), d.dim(240, 50, 300, 50, "60", off=4)
    d.dim(0, 0, 0, 50, "50", off=5)
    d.dim(300, 100, 300, 50, "50", off=5)
    d.text(150, 45, "G", 6, True)
    return d.svg()


def lid():
    d = G.Dr(-32, -30, 160, 165, 4.2)
    d.rect(0, 0, 142, 142, fill=TAN)
    d.poly([(0, 0), (142, 142)], line="#b3261e", w=0.5, close=False)
    d.dim(0, 0, 142, 0, "142", off=-4.5), d.dim(0, 0, 0, 142, "142", off=4.5)
    d.text(45, 100, "P6", 4.4, True), d.text(100, 40, "P6", 4.4, True)
    return d.svg()


def post():
    """The timber post, end to end: eight pieces."""
    d = G.Dr(-30, -75, 1385, 175, 8)
    d.rect(0, 0, 1350, 90, fill=TAN)
    for i in range(8):
        x = i * 162
        d.poly([(x + 158, 0), (x + 158, 90)], line="#b3261e", w=0.45, close=False)
        d.dim(x, 90, x + 158, 90, "158", off=5)
        d.text(x + 79, 45, str(i + 1), 4, True)
    d.dim(0, 0, 1350, 0, "1350", off=-5)
    return d.svg()


def cutouts():
    """What is sawn out of each piece, as lines on the sheet drawings: (along the long side, across), as the piece's own drawing shows it."""
    arc = lambda cx, cy, r, a0=0.0: [(cx + r * math.sin(a), cy - r * math.cos(a)) for a in [a0 + (2 * math.pi - 2 * a0) * i / 60 for i in range(61)]]
    w, h = L["side"]
    c, m, z = L["corner"], w / 2, L["cut_r"]
    tops = [[(0, h - c), (c, h)], [(w - c, h), (w, h - c)]]
    a0 = math.asin(L["open"] / z)
    mouth = arc(m, z, z, a0)
    s0, half = L["tongue"], L["w"] / 2
    rib = W.rib_outline()
    x0 = min(p[0] for p in rib)
    out = {"L1": tops + [[(m + L["open"], 0)] + mouth + [(m - L["open"], 0)]], "L4": tops + [arc(m, z, L["lip_r"])],
           "L5": [[(0, half + L["tongue_w"]), (s0, half + L["tongue_w"]), (s0, 2 * half)], [(0, half), (s0 + L["notch"], half), (s0 + L["notch"], 0)]],
           "P1": [[(x - x0, y) for x, y in rib[2:]]], "P6": [[(0, 0), (142, 142)]], "P9": [[(824 - u, v) for u, v in W.SKY]],
           "G": [M.TAXI[2:]]}
    return out


def sheets(h, H):
    """The frame's own 12 mm sheets, as the carpenter's other pages lay them out."""
    out = []
    for s in K.nest(h, H[h]):
        out.append([(it[0]["id"], *(round(q * 10) for q in it[1:5])) for st in s.strips for sk in st["stacks"] for it in sk["items"]])
    return out


def deck_cuts(H, h):
    out = {}
    for p in H[h]:
        for c in p.cuts:
            u, v = c["u"], c["v"]
            if c["shape"] == "round":
                q = [(u + c["d"] / 2 * math.cos(i / 20 * math.pi), v + c["d"] / 2 * math.sin(i / 20 * math.pi)) for i in range(41)]
            else:
                a, b = c["a"] / 2, c["b"] / 2
                q = [(u - a, v - b), (u + a, v - b), (u + a, v + b), (u - a, v + b), (u - a, v - b)]
            if p.L < p.W:                                         # the sheet lays it along its long side
                q = [(y, p.L - x) for x, y in q]
            if q not in out.setdefault(p.letter, []):
                out[p.letter].append(q)
    return out


def build(made, out, issue):
    H = M.collect()
    uri = lambda f: "data:image/jpeg;base64," + base64.b64encode(open(f, "rb").read()).decode()

    def pic(name, width, tags=None, text=None):
        """The picture with its measured lines (labels '@..') and letter bubbles ({label: (dx, dy)} in % of the picture)."""
        f, lab, _ = made[name]
        rows, svg, tag = {}, "", ""
        for k, q in lab.items():
            if k[0] == "@":
                i, s = k[1:].split("@")
                rows.setdefault((i[:-1], s), {})[i[-1]] = (q[0] * 100, q[1] * 100)
        for (_, s), q in rows.items():
            ln = lambda a, b, w, ends="": f'<line x1="{a[0]:.2f}%" y1="{a[1]:.2f}%" x2="{b[0]:.2f}%" y2="{b[1]:.2f}%" stroke="#1b5fa8" stroke-width="{w}" {ends}/>'
            svg += ln(q["a"], q["c"], 0.7) + ln(q["b"], q["d"], 0.7) + ln(q["c"], q["d"], 1.5, 'marker-start="url(#m)" marker-end="url(#m)"')
            tag += f'<u style="left:{(q["c"][0] + q["d"][0]) / 2:.2f}%;top:{(q["c"][1] + q["d"][1]) / 2:.2f}%">{s}</u>'
        for k, (dx, dy) in (tags if tags is not None else {k: (0, 0) for k in lab if k[0] != "@"}).items():
            x, y = lab[k][0] * 100, lab[k][1] * 100
            if dx or dy:
                svg += f'<line x1="{x:.2f}%" y1="{y:.2f}%" x2="{x + dx:.2f}%" y2="{y + dy:.2f}%" stroke="#1d2126" stroke-width="1.3"/><circle cx="{x:.2f}%" cy="{y:.2f}%" r="2" fill="#1d2126"/>'
            tag += f'<i style="left:{x + dx:.2f}%;top:{y + dy:.2f}%">{(text or {}).get(k, k.strip())}</i>'
        mk = '<defs><marker id="m" viewBox="0 0 6 6" refX="5.4" refY="3" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,.6 L6,3 L0,5.4 z" fill="#1b5fa8"/></marker></defs>'
        return f'<div class="pic" style="width:{width}mm"><img src="{uri(f)}"><svg>{mk}{svg}</svg>{tag}</div>'

    top = lambda n, name, right="": f'<div class="top"><b>{n}</b><span>{name}</span><em>{right}</em></div>'
    row = lambda c, a, b, n, th, more="": f'<tr><td class="l" style="background:{TAN if th == 12 else BLUE}">{c}</td><td>{a:.0f} × {b:.0f}</td><td class="t">{th} mm</td><td class="n">× {n}{more}</td></tr>'
    frame = lambda h: "<table>" + "".join(row(a, l, w, q, 12) for a, _, q, l, w, _ in M.table(H[h])) + "</table>"
    parts = lambda rows: "<table>" + "".join(row(c, l, w, n, th, f' <small>+ {note.split("Cut ")[1].split()[0]}</small>' if "spare" in note else "") for c, _, l, w, n, th, note in rows) + "</table>"
    find = lambda h, c: next(p for p in H[h] if p.letter == c)
    cut = {**cutouts()}
    s3, s8 = sheets(3, H), sheets(8, H)
    assert len(s3) == len(s8) == 2
    P = []
    P.append(f"""{top("3", "Loop")}{pic("c3", 172)}<div style="height:3mm"></div>{top("8", "Pinball")}{pic("c8", 158)}<div style="height:4mm"></div>
<div class="wood"><div style="background:{TAN}">12 mm<b>× 4</b>2440 × 1220</div><div style="background:{BLUE}">3 mm<b>× 1</b>2440 × 1220</div><div>90 × 90<b>× 1</b>1350</div></div>""")
    P.append(f"""{top("3", "Loop: 2 boxes", "12 mm")}<div class="row"><div>{pic("road1", 116, {"A": (0, 0), "C ": (0, 0), "F": (-4, 13), "F ": (-3, 17), "F  ": (2, 21), "F   ": (6, 18), "E": (0, 0)})}{pic("road2", 116, {"B": (0, 0), "D ": (0, 0), "F": (-4, 13), "F ": (2, 19), "F  ": (3, 21), "F   ": (5, 17), "E": (6, -10)})}</div>
<div style="width:62mm">{frame(3)}</div></div>
<div class="row" style="margin-top:3mm;gap:0">{deck(find(3, "A"), "A", (0, 757, 1514, 1684), "F", 20.5)}{deck(find(3, "B"), "B", (24, 194, 884, 1568), "F", 20.5)}</div>
<div class="row" style="margin-top:3mm">{section(600)}<div>{taxi()}<div class="cap">G + G, glue</div></div></div>""")
    P.append(f"""{top("3", "Loop", "LOOSE: not fixed to the box")}<div class="row"><div>{pic("cl", 92)}</div><div style="width:78mm">{parts(W.CUT3)}</div></div>
{pic("clx", 142, {k: (0, 0) for k in ("L4", "L1", "L1 ", "L4 ", "L5 A", "L5 B", "L2", "L2 ", "L2  ", "3 × L6")})}
<div class="row" style="align-items:flex-end">{"".join(f'<div>{p}<div class="cap"><b>{i + 1}</b> {c}</div></div>' for i, (p, c) in enumerate(((pic("bend", 43, {}), "wet, rope, 1 night"), (pic("flat2", 43, {}), "glue"), (pic("close", 40, {}), "glue + screw"), (pic("fence", 43, {}), "glue L7, L8"))))}</div>""")
    P.append(f"""{top("3", "Loop: shapes")}<div class="row"><div><h3>L1 <small>12 mm × 2</small></h3>{G.side_drawing(False)}</div><div><h3>L4 <small>3 mm × 2</small></h3>{G.side_drawing(True)}</div></div>
<h3>L5 A <small>3 mm × 1, INSIDE face</small></h3>{G.skin_drawing("A")}<h3>L5 B <small>3 mm × 1, INSIDE face</small></h3>{G.skin_drawing("B")}""")
    P.append(f"""{top("8", "Pinball: 2 boxes", "12 mm")}<div class="row"><div>{pic("pin1", 112, {"A": (0, 0), "C ": (0, 0), "E": (-4, 14), "E ": (0, 12), "E  ": (4, 16), "D": (0, 0)})}</div><div style="width:64mm">{frame(8)}</div></div>
<div class="row" style="margin-top:4mm">{deck(find(8, "A"), "A", (0, 594, 1188), "E", 16.5)}{deck(find(8, "B"), "B", (0, 594, 1188), "E", 16.5)}</div><div style="margin-top:5mm">{section(800)}</div>""")
    p = {r[0]: r for r in W.CUT8}
    P.append(f"""{top("8", "Pinball: ramp, wedges", "LOOSE: not fixed")}<h3>Ramp × 1</h3><div class="row"><div>{pic("cr", 84)}</div><div>{pic("crx", 92)}</div></div>
{G.rib_drawing()}<div class="cap" style="margin-top:-2mm"><b>P1</b> × 3</div><div class="row" style="margin-top:1mm"><div style="width:86mm">{parts([p[c] for c in ("P1", "P2", "P3", "P8")])}</div><div>{pic("rampon", 78, {k: v for k, v in {"P3": (-4, 9), "P3 ": (5, 7)}.items() if k in made["rampon"][1]})}</div></div>
<h3>Wedge × 4</h3><div class="row"><div>{pic("cw", 58)}</div><div>{pic("cwx", 48)}</div><div style="width:66mm">{parts([p[c] for c in ("P4", "P5", "P6")])}</div></div>
""")
    P.append(f"""{top("8", "Pinball: bumpers, sign", "LOOSE: not fixed")}<h3>Bumper × 8</h3><div class="row"><div>{pic("cb", 42)}</div><div>{G.post_drawing()}</div><div>{lid()}<div class="cap">wedge lid: 1 cut = 2</div></div></div>{post()}
<h3>Sign × 1</h3><div class="row"><div style="position:relative">{pic("cs", 84)}<b style="position:absolute;right:0;top:2mm">BACK</b></div><div style="width:80mm">{parts([p[c] for c in ("P9", "P7")])}</div></div>{G.sign_drawing()}""")
    thick = [r for r in W.CUT3 + W.CUT8 if r[5] == 12]
    small = (thick[:3], thick[3:6], thick[6:])
    names = lambda n, th: f"<h3>Sheet {n} <small>{th} mm, 2440 × 1220</small></h3>"
    P.append(f"""{top("3", "Cut", "12 mm")}{names(1, 12)}{G.sheet(s3[0], [], "", False, TAN, {**cut, **deck_cuts(H, 3)})}{names(2, 12)}{G.sheet(s3[1], [], "", False, TAN, {**cut, **deck_cuts(H, 3)})}""")
    P.append(f"""{top("8", "Cut", "12 mm")}{names(1, 12)}{G.sheet(s8[0], [], "", False, TAN, {**cut, **deck_cuts(H, 8)})}{names(2, 12)}{G.sheet(s8[1] + list(W.THICK), [], "", False, TAN, {**cut, **deck_cuts(H, 8)})}<div class="row" style="align-items:flex-start;margin-top:3mm;gap:4mm">{"".join(f'<div style="width:58mm">{parts(q)}</div>' for q in small)}</div>""")
    P.append(f"""{top("3 + 8", "Cut", "3 mm")}{names(1, 3)}{G.sheet(W.THIN, [], "", True, BLUE, cut)}<div class="row" style="margin-top:4mm;align-items:flex-start"><div style="width:86mm">{parts([r for r in W.CUT3 + W.CUT8 if r[5] == 3][:3])}</div><div style="width:86mm">{parts([r for r in W.CUT3 + W.CUT8 if r[5] == 3][3:])}</div></div>""")
    body = "".join(f'<section class="page">{q}<div class="foot"><span>Mini golf · holes 3 and 8 · {issue} · mm</span><span>{i + 1} / {len(P)}</span></div></section>' for i, q in enumerate(P))
    pdf = os.path.join(out, "Holes-3-and-8-Carpenter.pdf")
    with tempfile.TemporaryDirectory() as td:
        page = os.path.join(td, "m.html")
        open(page, "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Mini golf: holes 3 and 8, for the carpenter</title><style>{CSS}</style>{body}</html>')
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});"
              f"await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);"
              "const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((q,i)=>{const f=q.querySelector('.foot').getBoundingClientRect().top,r=q.getBoundingClientRect().right-20;let m=0,w=0;"
              "q.querySelectorAll(':scope>*:not(.foot)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));q.querySelectorAll('svg,table,.pic').forEach(e=>w=Math.max(w,e.getBoundingClientRect().right));return [i+1,Math.round((f-m)/3.78),Math.round((r-w)/3.78)]}));"
              "console.log('page:mm to spare below:beside  '+over.map(o=>o.join(':')).join('  '));"
              f"await p.pdf({{path:'{pdf}',preferCSSPageSize:true,printBackground:true}});await b.close();if(over.some(o=>o[1]<0||o[2]<0)){{console.error('a page is too full');process.exit(3)}}}})()")
        r = subprocess.run(["node", "-"], input=js, text=True, capture_output=True)
        print(pdf, r.stdout.strip(), r.stderr.strip()[-600:])
