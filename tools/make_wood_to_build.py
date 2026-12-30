#!/usr/bin/env python3
"""The one file for the woodworker (team, 29 Dec): only the new wood, with everything that's already standing in grey. Sizes in mm.

The older cut list drew new pieces and standing boxes in the same paint colours, and the woodworker read it as "build the whole course again".
So here there are two colours and one rule: ORANGE = make it, GREY = already built, don't make it. RED marks a cut in something that's standing.

Usage:  python3 tools/make_wood_to_build.py                         needs the same things as make_new_wood.py
        python3 tools/make_wood_to_build.py --to "NAME" --out FOLDER  a copy with a name on the front. Keep it out of the repo
Writes: for-the-carpenter/new-wood/MiniGolf-Build-Only-These.pdf

Every size and piece number comes from make_new_wood.py. Which pieces are in: its WANTED, the team's list of 29 Dec, and hole 3's taxis (30 Dec).
"""
import base64, os, re, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_new_wood as N            # noqa: E402

G, K, M, W, T, BY = N.G, N.K, N.M, N.W, N.T, N.BY
ISSUE = N.ISSUE
ORANGE, GREY, RED = (0.965, 0.545, 0.12), (0.90, 0.905, 0.915), "#c4161c"
OR, GR = "#f68b1f", "#e3e5e8"
IN = [n for w in N.WANTED for n in w[2]]
PAINT = {"red": "red", "brown": "brown", "blue": "blue", "yellow": "yellow", "lightgrey": "light grey", "darkgrey": "dark grey"}

CSS = f"""<style>
.tag{{display:inline-block;font:800 13pt/1 Inter;padding:2mm 3mm;border-radius:1.5mm;color:#1d2126;white-space:nowrap}}.sec svg{{max-width:100%;height:auto}}.tag.o{{background:{OR}}}.tag.g{{background:#cfd3d8}}.tag.r{{background:{RED};color:#fff}}
.sec{{border:.9mm solid;border-radius:2.5mm;padding:3mm 4mm 3.2mm;margin-top:3mm}}.sec.o{{border-color:{OR}}}.sec.g{{border-color:#b4b9bf}}.sec.r{{border-color:{RED}}}
.sec .hd{{display:flex;align-items:center;gap:3mm;margin-bottom:2.4mm;font:650 11.5pt/1.25 Inter}}
.pc{{border-collapse:collapse;width:100%}}.pc td{{padding:1.05mm 1.6mm;border-bottom:.2mm solid #d5d8dc;font-size:11.5pt;line-height:1.2;vertical-align:middle}}.pc td.k{{width:10mm;text-align:center;font-weight:800;background:{OR};border:.3mm solid #1d2126}}
.pc td.z{{font-weight:750;white-space:nowrap;text-align:right}}.pc small{{color:#5a6067;font-size:9.5pt}}.pc th{{text-align:left;font-size:9.5pt;color:#5a6067;padding:0 1.6mm 1mm}}.pc tr.h td{{background:#f1f2f4;font-weight:750;font-size:11.5pt;padding:1.1mm 2mm}}
.st{{display:flex;gap:2.5mm;margin-bottom:1.7mm}}.st b.n{{font:800 15pt/1.05 Inter;width:6mm;flex:none}}.st p{{font-size:11pt;line-height:1.32}}
.pic{{position:relative}}.pic span{{position:absolute;font:750 9pt/1.15 Inter;color:#5a6067;background:#ffffffd9;padding:.6mm 1.4mm;border-radius:1mm;text-align:center}}.pic span.o{{color:#1d2126;background:{OR}}}
.it{{width:54.6mm;border:.7mm solid {OR};border-radius:2.5mm;padding:2mm 2.4mm;text-align:center}}.it b{{font:800 12.5pt/1.2 Inter;display:block}}.it p{{font-size:9.6pt;line-height:1.25;color:#4a5057}}.it .im{{height:30mm;display:flex;align-items:center;justify-content:center;overflow:hidden}}
</style>"""


def grey(svg):
    """A drawing from make_new_wood.py with everything that's standing turned grey, so only the new pieces keep a colour."""
    for c in ("yellow", "red", "blue"):                    # the lid's stripes
        svg = re.sub(f'(<polygon[^>]*)fill="{N.paint.PAINT[c][2]}"', rf'\1fill="{GR}"', svg, flags=re.I)
    svg = re.sub(r'<polygon[^>]*fill="#3a3a40"[^>]*/>', "", svg)      # the team's foam on the stop board: not wood
    svg = re.sub(r'fill="#fff"([^>]*>(?:10|stays open: the pipes come out here)<)', r'fill="#1d2126"\1', svg)
    for a, b in {"#c3cfe2": GR, "#dfe2e4": GR, "#efe6d6": "#eef0f2", "#c9b5ab": "#cfd3d8", "#b99c8d": "#cfd3d8", "#a9cf97": "#dcdfe3", "#3a3530": "#ffffff", "#c9ccd0": "#d5d8dc",
                 "#e9a5a8": "#dcdfe3", "#7a1c1c": "#5a6067", "#224b89": "#5a6067", "#8a6d3b": "#5a6067", "#d8d2c6": "#cfd3d8", "#ecd9b0": "#fac58f", "#f6ecd4": "#fde3c8", "#f3e2c3": "#fac58f", "#f2e3c6": "#fac58f"}.items():
        svg = re.sub(a, b, svg, flags=re.I)
    for a, b in {">rail<": ">side<", ">tee<": ">start<", ">tee on the left, green on the right<": ">start on the left<", ">green<": ">already built<", ">there already<": ">already built<", ">stays open: the pipes come out here<": ">stays open<", ">the loop's base, level with the road<": ">the loop's base: 3D printed, not wood<"}.items():
        svg = svg.replace(a, b)
    return svg


def small(svg, k):
    """The whole drawing k times its size, its numbers with it."""
    return re.sub(r'<svg width="([\d.]+)mm" height="([\d.]+)mm"', lambda m: f'<svg width="{float(m[1]) * k:.1f}mm" height="{float(m[2]) * k:.1f}mm"', svg, count=1)


def seen(h, boxes=None, drop=(), show=None, tag=None, **view):
    """The standing boxes in grey, the new pieces in orange with their numbers."""
    S = []
    for p in N.built(h):
        if p.kind in drop or (boxes and p.box not in boxes):
            continue
        s = K.of_piece(p, rgb=GREY)
        s.letter = None
        S.append(s)
    new = [s for s in N.new_pieces(h) if s.n in IN and (show is None or s.n in show)]
    for s in new:
        if tag and not tag(s):
            s.letter = None
    return K.render(S + new, only=True, **view)


def box(gap=0.0, lift=0.0, side=0.0, only_new=False, deck=True, numbers=True, **view):
    """Hole 8's new box in orange, between the two that are standing in grey."""
    S, num = [], {"Deck": 22, "Side board": 23, "Cross piece": 24}
    for p in W.frame8(gap):
        new = p.box == "Middle box"
        if (only_new and not new) or (new and p.kind == "Deck" and not deck):
            continue
        shift = (0, 0, 0)
        if new and p.kind == "Deck":
            shift = (0, 0, lift)
        elif new and p.kind == "Side board":
            shift = (0, side * (1 if p.o[1] > 0 else -1), 0)
        s = K.of_piece(p, rgb=ORANGE if new else GREY, shift=shift)
        s.letter = str(num[p.kind]) if new and numbers else None
        S.append(s)
    return K.render(S, only=True, **view)


def alone(S, lift=(), numbers=True, **view):
    for s in S:
        s.o = s.o + np.array([0, 0, dict(lift).get(s.n, 0.0)])
        if not numbers:
            s.letter = None
    return K.render(S, only=True, **view)


def tower(numbers=True, **view):
    S = [s for s in N.new_pieces(7) if s.n in (12, 13) and s.o[0] < 1500]
    return alone(S, numbers=numbers, **view)


def triangle(numbers=True, lift=0, **view):
    x, side = W.P8L["wedge"][0]
    return alone([N.flat(m, {"lid": 21, "long board": 19, "short board": 20}[k]) for k, m in W.wedge_parts(x, side).items()], {21: lift}, numbers, **view)


def taxi(apart=0, **view):
    S = [s for s in N.new_pieces(3) if s.n == 7][:2]
    S[0].o = S[0].o + np.array([-apart, 0, 0.0])
    return alone(S, **view)


def slab(n, **view):
    return alone([N.prism([(0, 0), (BY[n][3], 0), (BY[n][3], T), (0, T)], 0, BY[n][4], n, ORANGE)], numbers=False, **view)


# ------------------------------------------------------------------ bits of a page
def top(hole, name, make, page=None):
    return f'<div class="top"><b>{hole}</b><span>{name}</span><em><span class="tag o" style="font:800 13pt/1 Inter">MAKE {make}</span></em></div>'


def sec(kind, tag, text, body):
    return f'<div class="sec {kind}"><div class="hd"><span class="tag {kind}">{tag}</span><span>{text}</span></div>{body}</div>'


def make(body, text="Orange is new. Cut it and build it."):
    return sec("o", "MAKE THIS", text, body)


def there(body, text="Everything grey is <b>already standing.</b> Don't build it again."):
    return sec("g", "WHERE IT GOES", text, body)


def cut(body, text):
    return sec("r", "ONE CUT", text, body)


def pieces(*ns, note={}):
    t = ""
    names = {**{k: v for w in N.WANTED for k, v in w[3].items()}, 17: "Holding strip"}
    for n in ns:
        _, _, what, a, b, q, th, c, _ = BY[n]
        extra = [note[n]] if n in note else []
        t += (f'<tr><td class="k">{n}</td><td>{names.get(n, what)}{f"<br><small>{extra[0]}</small>" if extra else ""}</td><td class="z">{a} × {b}</td><td class="z">× {q}{" + 1" if n == 18 else ""}</td></tr>')
    return f'<table class="pc">{t}</table>'


def steps(*s, start=1):
    return "".join(f'<div class="st"><b class="n">{i}</b><p>{t}</p></div>' for i, t in enumerate(s, start))


def pic(im, mm, *labels):
    """labels: (left %, top %, words, 'o' for new)."""
    return f'<div class="pic" style="width:{mm}mm;margin:0 auto">{N.img(im, mm)}' + "".join(f'<span class="{c}" style="left:{x}%;top:{y}%">{s}</span>' for x, y, s, c in labels) + "</div>"


# ------------------------------------------------------------------ drawings
def road(taxis=False):
    """Hole 3 from above: only 5 and 6 are new, or the taxis."""
    d = G.Dr(-70, -350, 3370, 580 if taxis else 470, 19.4)
    d.rect(-12, -312, 3324, 624, fill="#cfd3d8", w=0.25)
    d.rect(0, -300, 3300, 600, fill=GR, w=0.25)
    d.poly([(1720, -312), (1720, 312)], line="#1d2126", w=0.25, dash="1.4 1", close=False)
    d.rect(1491, -134, 458, 268, fill="#f4f5f6", w=0.25, dash="1.4 1")
    d.text(1720, 25, "loop goes here", 2.8, True, col="#5a6067"), d.text(1720, -45, "printed, not wood", 2.5, col="#5a6067")
    for s in N.funnel()[0]:
        d.poly([tuple(q) for q in s.outline], fill="#fbd3a8" if taxis else OR, w=0.35)
    d.text(1190, 160, "5", 5, True), d.text(1190, -120, "6", 5, True)
    d.text(560, -210, "already built", 3.2, True, col="#5a6067")
    if taxis:
        for x, y in M.TAXIS:
            d.rect(x, y, 2 * T, 300, fill=OR, w=0.35)
            d.text(x + 85, y + 150, "7", 5, True)
        d.dim(0, 300, M.TAXIS[0][0], 300, str(M.TAXIS[0][0]), off=4), d.dim(0, 300, M.TAXIS[1][0], 300, str(M.TAXIS[1][0]), off=9)
    else:
        d.text(2450, 0, "already built", 3.2, True, col="#5a6067")
    d.circle(3120, -170, 60, w=0.6, line="#5a6067" if taxis else RED)
    d.circle(300, 0, 21), d.text(300, 62, "start", 2.9)
    if taxis:
        return d.svg()
    d.dim(0, 300, N.FUNNEL_X, 300, f"{N.FUNNEL_X:.0f}", off=4), d.dim(N.MOUTH_X, 300, 1720, 300, f"{1720 - N.MOUTH_X:.0f}", off=4)
    return d.svg()


def end_hole():
    d = G.Dr(2560, -350, 3420, 335, 14)
    d.rect(2600, -312, 712, 624, fill="#cfd3d8", w=0.25), d.rect(2600, -300, 700, 600, fill=GR, w=0.25)
    d.rect(2580, -330, 22, 660, fill="#fff", line="#fff")
    d.circle(3120, -170, 60, w=0.7, line=RED)
    d.text(3120, -170, "120", 3.2, True, col=RED)
    d.text(2790, 60, "already built", 3.2, True, col="#5a6067")
    d.dim(3120, -60, 3300, -60, "180", off=0.01), d.dim(2990, -300, 2990, -170, "130", off=0.01)
    return d.svg()


def pinball():
    n, r = W.P8L["length"], W.P8L["ramp"]
    d = G.Dr(-60, -600, n + 60, 610, 21.4)
    for a, b, new in ((-12, 1200, 0), (1200, 2400, 1), (2400, n + 12, 0)):
        d.rect(a, -412, b - a, 824, fill="#fbd3a8" if new else "#cfd3d8", w=0.25)
        d.rect(max(a, 0), -400, min(b, n) - max(a, 0), 800, fill="#fde9d3" if new else GR, w=0.25)
        d.text((max(a, 0) + min(b, n)) / 2 - (0 if new else 170), -340, "the new box, page 9" if new else "already built", 3, True, col="#1d2126" if new else "#5a6067")
    d.rect(r, -120, 600, 240, fill=OR, w=0.35)
    d.text(r + 300, 0, "ramp", 4.4, True)
    for x, y in W.P8L["bump"]:
        d.circle(x, 400 - y, 55, fill="#fff", line="#9aa0a6", w=0.25, dash="1 .7")
    for x, side in W.P8L["wedge"]:
        s = 1 if side == "left" else -1
        d.poly([(x - 100, 400 * s), (x + 100, 400 * s), (x, 300 * s)], fill=OR, w=0.35)
        d.dim(0, 400 * s, x, 400 * s, f"{x:.0f}", off=(3.4 if x in (300, 850) else 7.4) * s, side=0)
    d.circle(n - 200, 0, 60, fill="#8a9097"), d.circle(200, 0, 21), d.text(200, 62, "start", 2.9)
    d.dim(0, -30, r, -30, f"{r:.0f}", off=0.01), d.dim(r - 160, 120, r - 160, 400, "280", off=0.01)
    return d.svg()


# ------------------------------------------------------------------ the pages
def pages(to):
    N.check()
    N.col = lambda n: ORANGE                               # from here on new wood is orange, whatever it gets painted
    full = N.layout
    N.layout = lambda: ([(y, h, [i for i in items if i[0] in IN]) for y, h, items in full()[0]], full()[1])
    n12 = sum(BY[n][5] for n in IN if BY[n][6] == 12)
    P = []
    stool = lambda **k: alone([s for s in N.stools(0)], **k)
    item = lambda im, mm, q, name, where: f'<div class="it"><div class="im">{N.img(im, min(48, mm * 1.22))}</div><b>{q} × {name}</b><p>{where}</p></div>'
    funnel = [s for s in N.funnel()[0]]
    items = [item(stool(numbers=False, az=-62, el=26, width=420), 28, 2, "stool", "hole 3, page 4<br>and 2 end strips"),
             item(alone(funnel, numbers=False, az=-100, el=28, width=420, max_h=230), 40, 2, "guide board", "hole 3, page 5"),
             item(taxi(numbers=False, az=-155, el=20, width=420), 40, 2, "taxi", "hole 3, page 6"),
             item(slab(10, az=-70, el=20, width=420), 44, 1, "back panel", "hole 6, page 7<br>and 1 stop board"),
             item(tower(numbers=False, az=-128, el=16, width=300, max_h=420), 10.5, 2, "tower", "hole 7, page 8"),
             item(slab(14, az=-60, el=22, width=420), 27, 3, "bridge support", "hole 7, page 8"),
             item(box(only_new=True, numbers=False, az=-125, el=30, width=420), 38, 1, "box", "hole 8, page 9"),
             item(alone(N.ramp(), numbers=False, az=-118, el=24, width=420), 42, 1, "ramp", "hole 8, page 10"),
             item(triangle(numbers=False, az=-110, el=38, width=420), 32, 4, "triangle", "hole 8, page 11")]
    holes = "".join(f'<td style="text-align:center;font-weight:750;font-size:11pt;padding:1.5mm;border:.3mm solid #b4b9bf;background:#fff">{h}</td>' for h in range(1, 9))
    P.append(f"""{CSS}<h1 style="font-size:32pt">Only build the orange pieces</h1><p class="lead">New wood for the mini golf. For {to}. All sizes in mm.</p>
<div class="sec g" style="background:#eceef0;margin-top:4mm"><div class="hd" style="margin-bottom:1.5mm"><span class="tag g" style="background:#1d2126;color:#fff">DON'T BUILD</span><span style="font:800 15pt/1.2 Inter">The course is already built. Don't build it again.</span></div>
<div class="row c"><table style="width:78mm"><tr><td style="border:0;font-size:10.5pt;padding:0 2mm 0 0">Holes</td>{holes}</tr></table><p style="font-size:11.5pt;flex:1">All eight are standing. Holes 1, 2, 4 and 5 need no new wood. In the drawings, what's standing is <b>grey.</b></p></div></div>
<div class="sec o"><div class="hd"><span class="tag o">BUILD ONLY THIS</span><span style="font:800 15pt/1.2 Inter">New pieces for holes 3, 6, 7 and 8</span></div>
<div style="display:flex;flex-wrap:wrap;gap:2.4mm">{"".join(items)}</div></div>
<div class="row" style="margin-top:4mm;gap:5mm"><div style="flex:1"><h3>In this file</h3><table class="pc"><tr><td class="k">&nbsp;</td><td><b>Orange: make it</b></td></tr><tr><td class="k" style="background:{GR}">&nbsp;</td><td><b>Grey: already built,</b> don't make it</td></tr><tr><td class="k" style="background:{RED}">&nbsp;</td><td><b>Red: a small cut</b> in a standing box, pages 4, 5 and 8</td></tr></table></div>
<div style="flex:1.12"><h3>Throw away the older papers</h3><p style="font-size:11pt">This replaces them. The numbers are the same as in the 28 Dec list. <b>New since issue 5: 7,</b> two taxis for hole 3. <b>Dropped:</b> 1 to 4 (hole 1's skirt). <b>Wait, don't make yet:</b> hole 4's pole holes and blocks.</p></div></div>""")

    t = ""
    finish = {4: ("Hole 3", "2 stools and 2 end strips"), 5: ("Hole 3", "2 guide boards"), 6: ("Hole 3", "2 taxis"), 7: ("Hole 6", "1 back panel, 1 stop board"), 8: ("Hole 7", "2 towers, 3 bridge supports"), 9: ("Hole 8", "1 box"), 10: ("Hole 8", "1 ramp"), 11: ("Hole 8", "4 triangles")}
    names = {**{k: v for w in N.WANTED for k, v in w[3].items()}, 17: "Holding strip"}
    say = {5: "one end tapered, page 5", 6: "one end tapered, page 5", 7: "glue in pairs. Shape on page 6", 12: "glue in pairs: 4 legs", 15: "sloped, page 10", 18: "<b>3 mm.</b> Grain along the 240", 21: "cut corner to corner: 4 lids"}
    for (pg, (h, what)), w in zip(finish.items(), N.WANTED):
        t += f'<tr class="h"><td colspan="6">{h}: {what} <span style="font-weight:500;color:#5a6067">(page {pg})</span></td></tr>'
        for n in w[2]:
            _, _, name, a, b, q, _, c, _ = BY[n]
            t += f'<tr><td class="k">{n}</td><td>{names.get(n, name)}</td><td class="z">{a} × {b}</td><td class="z">{q}{" + 1 spare" if n == 18 else ""}</td><td>{PAINT.get(c, "no paint")}</td><td><small style="font-size:10pt;color:#1d2126">{say.get(n, "")}</small></td></tr>'
    P.append(f"""<div class="top"><b>Cut list</b><span>only the new wood</span><em>all in mm</em></div>
<style>.cl td{{padding:.5mm 1.6mm;font-size:11.2pt;line-height:1.15}}.cl tr.h td{{padding:.6mm 2mm}}</style>
<p style="margin-bottom:2mm"><b>These {n12 + BY[18][5]} pieces, 1 spare, and nothing else.</b> All 12 mm plywood, except 18 (3 mm). Write the number on each piece.</p>
<table class="pc cl"><tr><th></th><th>Piece</th><th style="text-align:right">Size</th><th style="text-align:right">How many</th><th>Paint</th><th></th></tr>{t}</table>
<p style="margin-top:3mm"><b>Wood to buy:</b> 12 mm plywood, 2 sheets of 2440 × 1220. 3 mm plywood that bends easily, 1 piece of 490 × 620, with its <b>grain along the 490.</b></p>
<p style="margin-top:1.5mm"><b>Also:</b> screws 4 × 20, 4 × 40 and 4 × 50, small nails, 1 small angle bracket, 4 flat steel plates about 100 long with 12 mm screws, wood glue, filler, primer.</p>
<p style="margin-top:1.5mm"><b>Paint:</b> glue first. Then sand, primer, two coats.</p>
<p style="margin-top:1.5mm"><b>Cut some already, from the 24 Dec sheets?</b> Don't cut them again: G is 7, S is 10, V is 11, L is 12, N is 13, P is 14.</p>""")

    chk = [("Hole 3", "Ground to the underside of the road", 153, "25, 26: 141 = this less 12"), ("Hole 6", "Between the pipe box's two sides", 600, "10: this long"), ("Hole 7", "Width of the bridge", 200, "13, 14: this long"),
           ("Hole 7", "Ground to the underside of the bridge", 153, "14: this high"), ("Hole 8", "Inside width of a standing box", 800, "22: this wide. 24: this long"), ("Hole 8", "Height of its sides", 265, "23: this high"),
           ("Hole 8", "Ground to the top of its floor", 165, "24: 153 = this less 12")]
    c = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="z">{v}</td><td>{w}</td></tr>' for a, b, v, w in chk)
    P.append(f"""<div class="top"><b>Before you cut</b><span></span><em>all in mm</em></div>
{sec("g", "MEASURE FIRST", "on the boxes that are standing. If one is different, change the new piece to match.", f'<table class="pc"><tr><th></th><th>Measure</th><th style="text-align:right">Should be</th><th>Then cut</th></tr>{c}</table>')}
<h3 style="margin-top:5mm">Sheet 1, 12 mm: the small pieces</h3>{small(N.sheet_drawing(), 0.86)}<h3 style="margin-top:3mm">Sheet 2, 12 mm: hole 8's box, and hole 3's stool legs</h3>{N.mid_sheet()}
<p class="cap">Blue at the side: rip widths. 4 left between pieces for the saw. White is spare.<br>The small ones: 9 is 270 × 40, 13 is 200 × 40, 16 is 102 × 30, 17 is 100 × 30. 18 comes off the 3 mm piece.</p>""")

    photo = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(M.ROOT, "holes", "03-loop", "opening-photo-marked.jpg"), "rb").read()).decode()
    P.append(f"""{top("Hole 3", "stools under the loop", "2 + 2")}
{make(f'<div class="row c"><div style="width:56mm">{pic(stool(lift={8: 90.0}, az=-62, el=26, width=700), 48)}<p class="cap">One stool: 330 × 270, 153 high</p></div><div style="flex:1">{pieces(8, 25, 26, 9, note={9: "dark grey"})}<div style="margin-top:2.5mm">{steps("8 on top of two 25s, a 26 between them. Glue and 4 × 40 screws, drilled first. <b>Make two.</b>")}</div></div></div>')}
{sec("r", "ONE CUT", "in the road that's standing: make the opening 270 wide. Don't make a new road.", f'<div class="row"><img src="{photo}" style="width:68mm;display:block"><div style="flex:1">{steps("Saw off the <b>red</b> strips, the whole length of the opening, until it is <b>270</b> across: 165 of road left on each side. <b>Only the road board, 12 deep.</b>", "The boards at the joint must end 12 below the top of the road. If they are higher, plane them down.", "Stand the two stools on the floor and lower the boxes over them, where the <b>yellow</b> dashes are. Push the boxes shut.", "Three 4 × 20 screws down through the road into each side of 8.", "Put a <b>new</b> 9 into each end (dark in the photo), cut to the gap, about 37. 460 stays open.", start=2)}<p style="font-size:10pt;color:#5a6067">Photo: your two standing boxes, from above. The loop is 3D printed, not wood.</p></div></div>')}
{there(grey(N.opening_section(6.2)) + '<p class="cap">From the side: the stools stand on the floor, under the road</p>')}""")

    P.append(f"""{top("Hole 3", "guide boards", "2")}
{make(f'{grey(N.funnel_drawing())}<div class="row" style="margin-top:2mm"><div style="width:80mm">{pieces(5, 6)}</div><div style="flex:1">{steps("Cut two plain boards, 100 high.", "Plane one end thin, as drawn: 29 back on 5, 17 back on 6.", "Paint light grey.")}</div></div>')}
{there(road() + '<div style="margin-top:2mm">' + steps("Stand 5 and 6 on the road, thin ends against the side boards. They steer the ball into the loop.", "<b>Leave them loose.</b> We screw them down when the loop is in.", start=4) + '</div>')}
{cut(f'<div class="row c"><div>{end_hole()}</div><div style="flex:1;font-size:11.5pt"><p><b>One round hole, 120 across,</b> through the floor at the far end.</p><p style="margin-top:2mm">Its middle is <b>180</b> from the end board and <b>130</b> from the right-hand board, looking from the start.</p><p style="margin-top:2mm">Look underneath first: no cross piece in the way.</p></div></div>', "in the box that's standing. Skip it if the hole is there already.")}""")

    P.append(f"""{top("Hole 3", "taxis", "2")}
{make(f'<div class="row c"><div>{N.taxi_drawing()}<p class="cap">7: cut four the same</p></div><div style="width:70mm">{N.img(taxi(apart=70, az=-155, el=20, width=600), 66)}<p class="cap">Two boards make one taxi</p></div></div><div class="row" style="margin-top:3mm"><div style="width:76mm">{pieces(7)}</div><div style="flex:1">'
      + steps("Cut four boards, 300 × 100. Cut the two top corners out of each, as drawn. All straight cuts.", "Glue them in pairs, 24 thick. <b>That makes two taxis.</b>", "Sand and paint yellow. We paint the windows and wheels.") + "</div></div>")}
{there(road(taxis=True) + '<p class="cap" style="margin-bottom:2.5mm">Hole 3 from above. Sizes from the inside of the start end to the front of each taxi</p><div class="row c"><div>' + pic(seen(3, boxes=("Box 2",), show=(7,), az=-160, el=44, width=900), 54, (26, 64, "already built", "")) + '</div><div style="flex:1">'
       + steps("The taxis stand on the road, across it, after the loop.", "The first is <b>2450</b> from the start end and touches the <b>right-hand</b> side board.", "The second is <b>2950</b> from the start end and touches the <b>left-hand</b> side board.", "<b>Leave them loose.</b> We fix them after a test.", start=4) + "</div></div>")}""")

    P.append(f"""{top("Hole 6", "back panel and stop board", "1 + 1")}
{make(f'<div class="row c"><div style="width:84mm">{pieces(10, 11)}</div><div style="flex:1;font-size:11pt"><p>Two plain boards. Paint them brown. <b>Measure between the box\'s two sides first</b> and cut 10 to fit.</p></div></div>')}
{there(f'<div class="row c"><div>{pic(seen(6, boxes=("Tunnel box", "Green 1"), drop=("Lid", "Side board", "Corner end board", "Angled board"), az=28, el=36, width=800), 84, (8, 72, "already built", ""))}<p class="cap">The pipe box with its lid off</p></div><div>{grey(N.panel_drawing(9.8))}<p class="cap">The end where the balls come out</p></div></div><div class="row c" style="margin-top:3mm"><div>{grey(N.stop_drawing(11.4))}<p class="cap">The pipe box from above, lid off</p></div><div style="flex:1">'
       + steps("<b>10</b> goes across the top of the open end, level with the tops of the two sides. Two 4 × 40 screws through each side.", "Leave the slot under it <b>open:</b> the balls come out there.",
               "<b>11</b> hangs near the top, inside the box, 68 behind the right-hand round hole as you look from the start. Its top edge is 5 below the top of the box's side. <b>Leave the gap under it open:</b> a ball drops through there.", "Two 4 × 40 screws through the box's side into its end, and a small angle bracket behind it. Join its other end to the board with the round holes: a scrap of wood 68 long, near the top, clear of the holes.") + "</div></div>")}""")

    P.append(f"""{top("Hole 7", "towers and supports", "2 + 3")}
{make(f'<div class="row c"><div>{small(grey(N.tower_front()), 0.82)}<p class="cap">One tower, from the front. Grey: the bridge, already built</p></div><div style="flex:1">{pieces(12, 13, 14, note={12: "half a leg"})}<div style="margin-top:3mm">{steps("Glue 12 in pairs: <b>four legs,</b> 24 thick.", "Three bars 13 between two legs: glue, and two 4 × 50 screws into each end. Drill first. <b>Make two towers.</b>", "14 is a plain board. <b>Make three.</b>", "Paint them all red.")}</div></div></div>')}
{there(f'<div class="row c"><div>{pic(seen(7, boxes=("Bridge box", "Bridge"), tag=lambda s: s.n == 14 or s.o[2] > 500 or (s.n == 12 and s.o[1] < -110), az=-122, el=22, width=850), 80, (2, 4, "Grey bridge and side boards:<br>already built", ""))}</div><div style="flex:1">'
       + steps("14 goes <b>under</b> the bridge, middles at 300, 900 and 1500 from the start box. Two 4 × 40 screws down into each. Sink the heads, fill, paint grey: the ball rolls there.", "The towers stand on the floor, tight to the bridge, at 300 and 1500. Four 4 × 50 screws through each leg: three into 14, one into the bridge's edge. Paint the bridge's two long edges red.", start=5) + f'</div></div><div style="margin-top:2mm">{small(grey(N.bridge_side()), 0.74)}</div><p class="cap">From the side</p>')}
{sec("r", "SMALL HOLES", "in the bridge that's standing, for our rope", '<p style="font-size:11.5pt"><b>Four holes, 10 across,</b> down through the bridge: 50 from each end, 15 from each edge.</p>')}""")

    P.append(f"""{top("Hole 8", "one more box, to make it longer", "1")}
{make(f'<div class="row c"><div style="width:76mm">{pieces(22, 23, 24)}<p style="font-size:10.8pt;margin-top:2mm"><b>Make one box,</b> as wide and as high as the two that are standing, but <b>open at both ends: no end wall, no hole.</b> Measure an old one first. Sides blue, floor light grey.</p></div><div>{grey(N.mid_section())}<p class="cap">The new box, seen from its end</p></div></div><div class="row" style="margin-top:3mm"><div style="width:84mm">{N.img(box(only_new=True, deck=False, side=230, az=-125, el=30, width=760), 60)}{steps("Stand the three 24s on the floor: one at each end, one in the middle. From one end of the box to the front of each: <b>0, 594, 1188.</b> Glue and screw a 23 to each side, two 4 × 40 screws into every end.")}</div><div style="width:84mm">{N.img(box(only_new=True, lift=300, az=-125, el=30, width=760), 57)}{steps("Drop 22 in on top. Screw down every 200, heads sunk, and through the sides every 300.", start=2)}</div></div>')}
{there(pic(box(gap=0, az=-118, el=30, width=1500, line=1.6), 124, (8, 47, "already built", ""), (76, 8, "already built", ""), (55, 72, "NEW", "o")) + '<div class="row" style="margin-top:1mm"><div style="flex:1">' + steps("Cut the painted joint with a knife. Take out the screws or plates that hold the two old boxes together. Pull them apart.", start=3) + '</div><div style="flex:1.3">' + steps("Slide the new box in, push tight. The floors must be level: put card under the low corners. A steel plate outside each joint, 4 in all. Fill, sand, paint.", start=4) + "</div></div>")}""")

    P.append(f"""{top("Hole 8", "the ramp", "1")}
{make(f'<div class="row c"><div style="width:90mm">{N.img(K.render(N.ramp(80), only=True, az=-118, el=24, width=900), 88)}</div><div style="flex:1">{pieces(15, 16, 17, 18, note={18: "3 mm plywood. Cut 1 spare"})}</div></div><h3 style="margin-top:4mm">15: cut three the same</h3>{grey(G.rib_drawing())}<p class="cap">Two straight slopes, then plane off the two top corners (dashed), 34 each way</p><div style="margin-top:3mm">'
      + steps("Join the three 15s with the four 16s, under the flat top: glue and small nails. 240 wide in all.", "Bend 18 over the top by hand and glue it, with small nails into all three 15s. Its <b>grain runs across the ramp,</b> along the 240, or it cracks.",
              "18 sticks out 20 at each end. Sand those ends thin <b>from the top,</b> so a ball rolls on without a bump.", "Fill, sand, paint blue. Finished: 600 long, 240 wide, 50 high.") + "</div>")}
{sec("g", "WHERE IT GOES", "In the middle of the new box: see the next page.", '<p style="font-size:11.5pt"><b>Leave the ramp loose.</b> The two 17s hold it to the floor later: we fix them after a test. Keep them with the ramp.</p>')}""")

    P.append(f"""{top("Hole 8", "the triangles", "4")}
{make(f'<div class="row c"><div style="width:58mm">{N.img(triangle(lift=70, az=-110, el=38, width=600), 56)}</div><div style="flex:1">{pieces(19, 20, 21, note={21: "cut corner to corner: 4 lids"})}</div></div><div class="row c" style="margin-top:2mm"><div>{grey(N.wedge_top())}<p class="cap">One triangle, from above</p></div><div style="flex:1">'
      + steps("Glue and screw 19 across the end of 20, a square corner.", "Lid 21 on top. Round the point a little.", "Paint yellow. <b>Make four.</b> Finished: 200 along the side board, 100 out, 80 high.") + "</div></div>")}
{there(pinball() + '<p class="cap" style="margin-bottom:2mm">Hole 8 from above. To the middle of each triangle, and to the start of the ramp</p><p style="font-size:11.5pt"><b>Leave the ramp and the triangles loose.</b> We place them after a test. The white circles are 3D printed: not wood, not for you to make.</p>', "Grey is <b>already standing.</b> Orange is new.")}""")
    return P


def main():
    a = sys.argv[1:]
    get = lambda k, d: a[a.index(k) + 1] if k in a else d
    out = get("--out", os.path.join(M.ROOT, "for-the-carpenter", "new-wood"))
    sys.exit(N.write(pages(get("--to", "our woodworker")), f"build only the orange pieces · {ISSUE} · mm", "Mini golf: build only these", os.path.join(out, "MiniGolf-Build-Only-These.pdf")))


if __name__ == "__main__":
    main()
