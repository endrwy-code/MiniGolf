#!/usr/bin/env python3
"""Supplier sheet for the simplified lanes of doc 22 (English and Chinese), for a factory price.

The ten holes of the 3D model (iteration 1, doc 14) simplified as doc 22 does for a ~S$3k budget:
straight 900 mm lanes, 45-degree corners only, a few raised parts and 1:5 ramps. Each lane is drawn to
scale in plan (mm), with a side view where the surface changes height. Inner obstacles are drawn
orange and dashed: the factory prices them separately, or we make them. Like the doc 17 sheet it shows
nothing about the venue, the organiser or the budget.

    python3 archive/tools/make_supplier_sheet_diy.py     # writes archive/docs/22-lane-sheet-for-suppliers.png and .pdf

Geometry: archive/docs/22-diy-3k-build.md section 3 ("Each hole in more detail"). x runs along the lane from
the tee end, z across from the left rail, both in mm. Edit the HOLES table, not the drawing code.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "22-lane-sheet-for-suppliers.png")
FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"   # Latin and Chinese glyphs

COL = {"green": "#3f9142", "charcoal": "#3d3d3d", "blue": "#2f6fb5", "red": "#b8312f"}
RAISED = {"green": "#6fbf6f", "charcoal": "#6a6a6a", "blue": "#2f6fb5", "red": "#d9645f"}
OBST = "#e07b00"
S = 0.19            # plan: px per mm
VS = 0.95           # side view: px per mm of height (5x the plan scale)

def rect(x0, z0, x1, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# Each hole: n, short name (EN, ZH), outline polygon, colour, zones [(polygon, colour key, label)],
# ramps [(x0, x1, z0, z1, h0, h1)], tees [(x, z, label)], cup (x, z), obstacles [polygon or ("line", pts)],
# profile [(x, h)] for the side view (None if flat), tee-end edges [(p, q)] that get a low rail, notes (EN, ZH).
HOLES = [
    dict(n=10, en="Stoops", zh="台阶", L=4880, W=900, colour="green",
         outline=rect(0, 0, 4880, 900),
         zones=[(rect(0, 0, 1220, 900), "+100"), ([(1220, 0), (2276, 0), (2604, 900), (1220, 900)], "+40")],
         ramps=[], tees=[(300, 450, "T")], cup=(3750, 750), obst=[],
         profile=[(0, 100), (1220, 100), (1220, 40), (2440, 40), (2440, 0), (4880, 0)],
         lowrail=[((0, 0), (0, 900))],
         notes=("Tee landing +100, step +40 (its front edge 20° skewed), green at base level. Rounded step edges. Rail tops level along the lane, 100 above the landing.",
                "发球台+100，台阶+40（前沿斜20°），果岭为基准面。台阶边缘倒圆。围栏顶部全程水平，高出发球台100。")),
    dict(n=9, en="Pizza", zh="披萨", L=4880, W=900, colour="green",
         outline=rect(0, 0, 4880, 900),
         zones=[(rect(2740, 0, 4730, 900), "+60")],
         ramps=[(2440, 2740, 0, 900, 0, 60)], tees=[(300, 450, "T")], cup=(3800, 450), obst=[],
         circle=((3800, 450), 380),
         profile=[(0, 0), (2440, 0), (2740, 60), (4730, 60), (4730, 0), (4880, 0)],
         lowrail=[((0, 0), (0, 900))],
         notes=("1:5 ramp up 60, raised green +60, then a 150 slot across the back at base level (a ball that falls in stays). The Ø760 circle is painted by us.",
                "1:5坡道升60，抬高果岭+60，末端横向150宽凹槽为基准面（球落入后出不来）。直径760圆形由我们自己画。")),
    dict(n=8, en="Hot dog cart", zh="热狗车", L=3660, W=900, colour="green",
         outline=rect(0, 0, 3660, 900),
         zones=[([(2440, 0), (3660, 0), (3660, 350), (3100, 350)], "lid"), ([(2440, 900), (3100, 550), (3660, 550), (3660, 900)], "lid")],
         ramps=[], tees=[(300, 450, "T")], cup=(3410, 450),
         obst=[rect(1600, 0, 1624, 190), rect(1600, 410, 1624, 900),
               ("line", [(2440, 0), (3100, 350), (3660, 350)]), ("line", [(2440, 900), (3100, 550), (3660, 550)])],
         profile=None, lowrail=[((0, 0), (0, 900))],
         notes=("Wall across at 1600 with one 220 × 120 opening (centre 300 from the left rail). Two bank boards funnel to a 200-wide channel; the corners behind them are covered.",
                "1600处横墙，留一个220 × 120开口（中心距左围栏300）。两块斜板汇入200宽通道，斜板后的三角区加盖板。")),
    dict(n=7, en="Bridge", zh="桥", L=3660, W=900, colour="green",
         outline=rect(0, 0, 3660, 900),
         zones=[(rect(1520, 0, 2140, 900), "+60")],
         ramps=[(1220, 1520, 0, 900, 0, 60), (2140, 2440, 0, 900, 60, 0)],
         tees=[(300, 450, "T"), (3360, 450, "T")], cup=(1830, 450), obst=[],
         profile=[(0, 0), (1220, 0), (1520, 60), (2140, 60), (2440, 0), (3660, 0)],
         lowrail=[((0, 0), (0, 900)), ((3660, 0), (3660, 900))],
         notes=("A hill in the middle: 1:5 up 60, a 620 plateau with the cup, 1:5 down. A tee at each end (low rails at both ends).",
                "中间为小坡：1:5升60，620平台（球洞在中间），1:5降。两端各有发球台（两端均为低围栏）。")),
    dict(n=6, en="Liberty Island", zh="自由岛", L=3660, W=900, colour="blue",
         outline=rect(0, 0, 3660, 900),
         zones=[(rect(1400, 300, 2440, 600), "+60"), (rect(2440, 0, 3660, 900), "+60 green")],
         ramps=[(1100, 1400, 300, 600, 0, 60), (2140, 2440, 0, 300, 0, 60), (2140, 2440, 600, 900, 0, 60)],
         tees=[(300, 450, "T")], cup=(3200, 450), obst=[],
         profile=[(0, 0), (1100, 0), (1400, 60), (3660, 60)],
         lowrail=[((0, 0), (0, 900))],
         notes=("Blue base (0–2440) with a 300-wide raised path (+60) up the middle, open edges, no rail. The side channels end in 1:5 ramps up to the green island (+60).",
                "蓝色基准面（0–2440），中间一条300宽抬高小路（+60），两侧敞开无围栏。两侧通道末端为1:5坡道，上到绿色岛（+60）。")),
    dict(n=5, en="Park (Z)", zh="公园（Z形）", L=4560, W=1800, colour="green",
         outline=[(0, 0), (3340, 0), (3340, 900), (4560, 900), (4560, 1800), (2440, 1800), (2440, 900), (0, 900)],
         zones=[([(2890, 0), (3340, 0), (3340, 450)], "lid"), ([(2440, 1350), (2440, 1800), (2890, 1800)], "lid")],
         ramps=[], tees=[(300, 450, "T")], cup=(4100, 1350),
         obst=[], banks=[((2890, 0), (3340, 450)), ((2440, 1350), (2890, 1800))],
         profile=None, lowrail=[((0, 0), (0, 900))],
         notes=("Z shape, flat. Two 45° bank rails (450 legs) across the outer corners, same height as the rails; the corners behind are covered.",
                "Z形，平面。两个外角各有一条45°库边围栏（直角边450），与围栏同高；角后区域加盖板。")),
    dict(n=4, en="Gridlock", zh="堵车", L=3660, W=900, colour="charcoal",
         outline=rect(0, 0, 3660, 900),
         zones=[], ramps=[], tees=[(300, 450, "T")], cup=(3200, 450),
         obst=[rect(900, 0, 1050, 300), rect(900, 600, 1050, 900), rect(1500, 300, 1650, 600),
               rect(2100, 0, 2250, 300), rect(2100, 600, 2250, 900), ("rot", (2750, 450), 150, 300, 30)],
         profile=None, lowrail=[((0, 0), (0, 900))],
         notes=("Flat, charcoal. Six blocks 150 × 300 × 100 high, one turned 30°. Every gap is 0 or at least 250.",
                "平面，炭灰色。六个方块150 × 300，高100，其中一个转30°。所有间隙为0或不小于250。")),
    dict(n=3, en="Subway", zh="地铁", L=3660, W=900, colour="charcoal",
         outline=rect(0, 0, 3660, 900),
         zones=[(rect(2440, 0, 3660, 900), "green")],
         ramps=[], tees=[(300, 450, "T")], cup=(3100, 700),
         obst=[rect(1800, 0, 1824, 85), rect(1800, 215, 1824, 355), rect(1800, 485, 1824, 655), rect(1800, 745, 1824, 900),
               ("box", rect(1824, 40, 2400, 860))],
         profile=None, lowrail=[((0, 0), (0, 900))],
         notes=("Flat. Wall across at 1800 with three openings 100 high (130, 130 and 90 wide), then a 576-long tunnel box with a lift-off lid. Charcoal lane, green end.",
                "平面。1800处横墙，三个开口高100（宽130、130、90），后接576长隧道盒（盖板可掀开）。前段炭灰色，末段绿色。")),
    dict(n=2, en="Grand Central", zh="中央车站", L=2440, W=1800, colour="green",
         outline=[(500, 0), (1940, 0), (2440, 500), (2440, 1300), (1940, 1800), (500, 1800), (0, 1300), (0, 500)],
         zones=[], ramps=[], tees=[(400, 750, "T")], cup=(2040, 750),
         obst=[("oct", (1220, 750), 150)],
         profile=None, lowrail=[((0, 500), (0, 1300))],
         notes=("Flat octagon, 45° corners with 500 legs. Hard, true rails: this hole is all bank shots. A 300-wide octagonal block in the middle.",
                "平面八边形，45°切角（直角边500）。围栏要硬、要直：本洞全靠打库边。中间一个300宽八角形方块。")),
    dict(n=1, en="Times Square", zh="时代广场", L=4880, W=900, colour="red",
         outline=rect(0, 0, 4880, 900),
         zones=[(rect(2740, 0, 3540, 900), "+60"), (rect(3840, 0, 4880, 900), "+120")],
         ramps=[(2440, 2740, 0, 900, 0, 60), (3540, 3840, 0, 900, 60, 120)],
         tees=[(300, 450, "T"), (3100, 450, "J")], cup=(4400, 450), obst=[],
         profile=[(0, 0), (2440, 0), (2740, 60), (3540, 60), (3840, 120), (4880, 120)],
         lowrail=[((0, 0), (0, 900))],
         notes=("Red. Two steps: 1:5 up to +60, an 800 flat (junior tee J), 1:5 up to +120, then the top green. Rail tops level, 100 above the top green.",
                "红色。两级：1:5升到+60，800平段（儿童发球点J），1:5升到+120，然后是顶部果岭。围栏顶部水平，高出顶部果岭100。")),
]


def area_mm2(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2


def perimeter(poly):
    return sum(math.dist(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly)))


def main():
    f = lambda s: ImageFont.truetype(FONT, s)
    title, h2, body, small, tiny = f(44), f(28), f(23), f(20), f(17)
    WI = 2480
    img = Image.new("RGB", (WI, 4200), "white")
    d = ImageDraw.Draw(img)

    total = sum(area_mm2(h["outline"]) for h in HOLES) / 1e6
    rails = sum(perimeter(h["outline"]) - sum(math.dist(p, q) for p, q in h["lowrail"]) for h in HOLES) / 1000 \
        + sum(math.dist(*b) for h in HOLES for b in h.get("banks", [])) / 1000
    low = sum(math.dist(p, q) for h in HOLES for p, q in h["lowrail"]) / 1000

    y = 36
    d.text((50, y), "10 mini golf lanes, simplified: please quote   ·   10条迷你高尔夫球道（简化版）：请报价", font=title, fill="black"); y += 64
    d.text((50, y), f"All sizes in mm. Plans drawn to scale. Lane area ≈ {total:.1f} m² in total; rails ≈ {rails:.0f} m (100 high) plus ≈ {low:.0f} m of low tee rail.", font=body, fill="#222"); y += 32
    d.text((50, y), f"单位：毫米。平面图按比例绘制。球道面积合计约 {total:.1f} 平方米；围栏约 {rails:.0f} 米（高100），另有低围栏约 {low:.0f} 米。", font=body, fill="#222"); y += 46

    spec = [
        ("Every lane is 900 wide inside the rails. Lengths and shapes as drawn.", "所有球道围栏内宽900。长度和形状见图。"),
        ("Base: a low modular deck, about 50–80 high (your standard height is fine), in sections no longer than about 2.4 m that two people can carry and that join level. Rubber feet; nothing is fixed to the floor (smooth indoor floor).",
         "底座：低矮拼接式平台，高约50–80（可用贵司标准高度），每段不超过约2.4米，两人可搬，拼接后平整。底部橡胶垫，不固定在地面（室内光滑地面）。"),
        ("Surface: short putting carpet or putting turf, flat and fast. Colours as drawn: green, charcoal, blue, red.", "表面：短绒推杆地毯或果岭草，平整、速度快。颜色见图：绿、炭灰、蓝、红。"),
        ("Rails: solid and straight; the ball must bounce off them (bank shots). Top 100 above the playing surface, white top edge. A low rail (about 45 high) at the tee end, so players step in.",
         "围栏：结实、笔直，球撞上要能反弹（打库边）。高出球面100，顶边白色。发球端为低围栏（高约45），方便进出。"),
        ("Raised parts: heights above the base surface as marked (+40, +60, +100, +120). Ramps 1:5. Rounded edges.", "抬高部分：高出基准面的高度见图（+40、+60、+100、+120）。坡道1:5。边缘倒圆。"),
        ("Cups: Ø108, flush with the surface, 60–68 deep, soft bottom. 10 cups and 10 flags.", "球洞杯：直径108，与球面齐平，深60–68，杯底软垫。10个球洞杯和10支旗杆。"),
        ("Orange dashed = inner obstacles (walls, blocks, tunnel box): please price them separately; we may make them ourselves. Props, signs and lighting are not included.",
         "橙色虚线 = 球道内障碍（隔墙、方块、隧道盒）：请单独报价，我们也可能自己做。道具、招牌和灯光不在报价范围内。"),
    ]
    for i, (en, zh) in enumerate(spec, 1):
        d.text((50, y), f"{i}.", font=small, fill="black")
        d.text((80, y), en, font=small, fill="#111"); d.text((80, y + 26), zh, font=small, fill="#333"); y += 58
    y += 10

    # legend
    lx = 50
    def sw(col, label):
        nonlocal lx
        d.rectangle([lx, y, lx + 30, y + 22], fill=col, outline="black"); d.text((lx + 38, y - 1), label, font=small, fill="black")
        lx += 50 + d.textlength(label, font=small) + 20
    for k, (en, zh) in {"green": ("green", "绿"), "charcoal": ("charcoal", "炭灰"), "blue": ("blue", "蓝"), "red": ("red", "红")}.items():
        sw(COL[k], f"{en} {zh}")
    sw(RAISED["green"], "raised +mm 抬高")
    d.line([lx, y + 11, lx + 40, y + 11], fill="black", width=6); d.text((lx + 50, y - 1), "rail 围栏", font=small, fill="black"); lx += 170
    for k in range(0, 40, 10): d.line([lx + k, y + 11, lx + k + 5, y + 11], fill="black", width=3)
    d.text((lx + 50, y - 1), "low tee rail 低围栏", font=small, fill="black"); lx += 260
    d.ellipse([lx, y + 2, lx + 18, y + 20], fill="black"); d.text((lx + 26, y - 1), "cup 球洞", font=small, fill="black"); lx += 140
    d.rectangle([lx, y + 1, lx + 20, y + 21], fill="white", outline="black", width=2); d.text((lx + 5, y), "T", font=tiny, fill="black"); d.text((lx + 28, y - 1), "tee 发球点", font=small, fill="black"); lx += 170
    for k in range(0, 40, 12): d.line([lx + k, y + 11, lx + k + 6, y + 11], fill=OBST, width=4)
    d.text((lx + 50, y - 1), "obstacle 障碍（单独报价）", font=small, fill="black")
    y += 50

    def hatch_ramp(ox, oy, r):
        x0, x1, z0, z1, h0, h1 = r
        X0, X1, Z0, Z1 = ox + x0 * S, ox + x1 * S, oy + z0 * S, oy + z1 * S
        w, hh = int(round(X1 - X0)), int(round(Z1 - Z0))
        tile = Image.new("RGB", (w, hh), "#d8d0b0"); td = ImageDraw.Draw(tile)   # hatching kept inside the ramp
        for k in range(-w, hh + w, 9):
            td.line([0, k + w, w, k], fill="#9a8f6a", width=1)
        img.paste(tile, (int(round(X0)), int(round(Z0))))
        d.rectangle([X0, Z0, X1, Z1], outline="black")
        up = h1 > h0
        a, b = (X0 + 6, X1 - 6) if up else (X1 - 6, X0 + 6)
        cz = (Z0 + Z1) / 2
        d.line([a, cz, b, cz], fill="black", width=3)
        d.polygon([(b, cz), (b - (9 if up else -9), cz - 6), (b - (9 if up else -9), cz + 6)], fill="black")

    def draw(h, ox, oy):
        P = lambda pts: [(ox + x * S, oy + z * S) for x, z in pts]
        d.polygon(P(h["outline"]), fill=COL[h["colour"]])
        for poly, lab in h["zones"]:
            if lab == "lid":
                d.polygon(P(poly), fill="#bdbdbd", outline="#777")
                continue
            colr = COL["green"] if lab in ("green", "+60 green") else RAISED[h["colour"]]
            d.polygon(P(poly), fill=colr, outline="black")
            if lab not in ("green",):
                xs, zs = [p[0] for p in poly], [p[1] for p in poly]
                t = lab.replace(" green", "")
                d.text((ox + min(xs) * S + 8, oy + min(zs) * S + 4), t, font=small, fill="white")   # top-left of the zone, clear of tees and cups
        for r in h["ramps"]:
            hatch_ramp(ox, oy, r)
        if h.get("circle"):
            (cx, cz), rr = h["circle"]
            for a in range(0, 360, 12):
                a0, a1 = math.radians(a), math.radians(a + 6)
                d.arc([ox + (cx - rr) * S, oy + (cz - rr) * S, ox + (cx + rr) * S, oy + (cz + rr) * S], a, a + 6, fill="white", width=2)
        # rails: the outline, then the low tee rails drawn over it as dashes on white
        pts = P(h["outline"]) + [P(h["outline"])[0]]
        d.line(pts, fill="black", width=6, joint="curve")
        for p, q in h["lowrail"]:
            (a0, b0), (a1, b1) = P([p, q])
            d.line([a0, b0, a1, b1], fill="white", width=7)
            n = max(1, int(math.dist((a0, b0), (a1, b1)) // 10))
            for k in range(0, n, 2):
                t0, t1 = k / n, min(1, (k + 1) / n)
                d.line([a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0, a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1], fill="black", width=4)
        for p, q in h.get("banks", []):
            d.line(P([p, q]), fill="black", width=6)
        for ob in h["obst"]:
            if isinstance(ob, tuple) and ob[0] == "line":
                pp = P(ob[1])
                for i in range(len(pp) - 1):
                    (a0, b0), (a1, b1) = pp[i], pp[i + 1]
                    n = max(1, int(math.dist(pp[i], pp[i + 1]) // 8))
                    for k in range(0, n, 2):
                        t0, t1 = k / n, min(1, (k + 1) / n)
                        d.line([a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0, a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1], fill=OBST, width=5)
                continue
            if isinstance(ob, tuple) and ob[0] == "box":
                poly = P(ob[1]) + [P(ob[1])[0]]
                for i in range(len(poly) - 1):
                    (a0, b0), (a1, b1) = poly[i], poly[i + 1]
                    n = max(1, int(math.dist(poly[i], poly[i + 1]) // 8))
                    for k in range(0, n, 2):
                        t0, t1 = k / n, min(1, (k + 1) / n)
                        d.line([a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0, a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1], fill=OBST, width=3)
                bx = [p[0] for p in ob[1]]; bz = [p[1] for p in ob[1]]
                d.text((ox + min(bx) * S + 6, oy + min(bz) * S + 4), "tunnel box 隧道盒", font=tiny, fill="white")
                continue
            if isinstance(ob, tuple) and ob[0] == "rot":
                (cx, cz), w, l, ang = ob[1], ob[2], ob[3], math.radians(ob[4])
                cs = [(-w / 2, -l / 2), (w / 2, -l / 2), (w / 2, l / 2), (-w / 2, l / 2)]
                poly = [(cx + u * math.cos(ang) - v * math.sin(ang), cz + u * math.sin(ang) + v * math.cos(ang)) for u, v in cs]
            elif isinstance(ob, tuple) and ob[0] == "oct":
                (cx, cz), r = ob[1], ob[2]
                poly = [(cx + r * math.cos(math.radians(22.5 + 45 * k)) / math.cos(math.radians(22.5)), cz + r * math.sin(math.radians(22.5 + 45 * k)) / math.cos(math.radians(22.5))) for k in range(8)]
            else:
                poly = ob
            d.polygon(P(poly), fill=OBST, outline="#7a4300")
        for x, z, lab in h["tees"]:
            X, Z = ox + x * S, oy + z * S
            d.rectangle([X - 11, Z - 11, X + 11, Z + 11], fill="white", outline="black", width=2)
            d.text((X - 6, Z - 11), lab, font=tiny, fill="black")
        cx, cz = h["cup"]
        X, Z, r = ox + cx * S, oy + cz * S, max(9, 54 * S)
        d.ellipse([X - r, Z - r, X + r, Z + r], fill="black", outline="white", width=2)
        # dimensions
        L, Wd = h["L"], h["W"]
        by = oy + Wd * S + 14
        d.line([ox, by, ox + L * S, by], fill="#444", width=2)
        for xx in (ox, ox + L * S): d.line([xx, by - 7, xx, by + 7], fill="#444", width=2)
        d.text((ox + L * S / 2 - 30, by + 4), f"{L}", font=small, fill="black")
        rx = ox + L * S + 14
        d.line([rx, oy, rx, oy + Wd * S], fill="#444", width=2)
        for zz in (oy, oy + Wd * S): d.line([rx - 7, zz, rx + 7, zz], fill="#444", width=2)
        d.text((rx + 8, oy + Wd * S / 2 - 12), f"{Wd}", font=small, fill="black")
        bottom = by + 34
        if h["profile"]:
            top = max(hh for _, hh in h["profile"])
            base = bottom + (top + 100) * VS + 34
            pts = [(ox + x * S, base - hh * VS) for x, hh in h["profile"]]
            d.polygon(pts + [(ox + L * S, base + 20), (ox, base + 20)], fill="#cfcfcf", outline="black")
            d.line([ox, base - (top + 100) * VS, ox + L * S, base - (top + 100) * VS], fill="black", width=4)
            d.text((ox + L * S + 12, base - (top + 100) * VS - 12), "rail top 围栏顶", font=tiny, fill="#555")
            seen = set()
            for x, hh in h["profile"]:
                if hh and hh not in seen:
                    seen.add(hh)
                    d.text((ox + x * S + 6, base - hh * VS - 26), f"+{hh}", font=tiny, fill="black")
            d.text((ox, base + 24), "side view, heights ×5   侧视图，高度放大5倍", font=tiny, fill="#555")
            bottom = base + 50
        return bottom

    cols = [(50, [10, 9, 8, 7, 6]), (1290, [5, 4, 3, 2, 1])]
    byn = {h["n"]: h for h in HOLES}
    y0, ymax = y + 10, 0
    for x0, nums in cols:
        yy = y0
        for n in nums:
            h = byn[n]
            d.text((x0, yy), f"Lane {n} · 第{n}道   {h['en']} · {h['zh']}   {h['L']} × {h['W']}", font=h2, fill="black")
            bot = draw(h, x0, yy + 44)
            en, zh = h["notes"]
            ty = bot + 2
            for line in wrap(d, en, small, 1150):
                d.text((x0, ty), line, font=small, fill="#222"); ty += 25
            for line in wrap(d, zh, small, 1150, cjk=True):
                d.text((x0, ty), line, font=small, fill="#444"); ty += 25
            yy = ty + 34
        ymax = max(ymax, yy)

    # scale bar and the quote request
    y = ymax + 6
    d.line([50, y, 50 + 1000 * S, y], fill="black", width=4)
    for k in range(0, 1001, 500): d.line([50 + k * S, y - 9, 50 + k * S, y + 9], fill="black", width=3)
    d.text((50 + 1000 * S + 14, y - 14), "1000 mm (plans)   平面图比例", font=small, fill="black")
    y += 40
    d.text((50, y), "Please quote   ·   请报价", font=h2, fill="black"); y += 42
    asks = [
        ("A. Complete lanes as drawn (base, surface, rails, cups, raised parts and ramps): price per lane and in total.", "A. 按图整套球道（底座、表面、围栏、球洞杯、抬高部分和坡道）：每条单价和总价。"),
        ("B. The same, but every lane flat (no raised parts or ramps).", "B. 同上，但全部为平面（不做抬高和坡道）。"),
        ("C. Surface material only, cut to these shapes.", "C. 只要表面材料，按图裁切。"),
        ("For each: gross weight, number of boxes and volume; production time; air and sea freight to Singapore; a fire-retardant test report (e.g. GB 8624 B1).",
         "每项请提供：毛重、箱数和体积；生产周期；空运和海运到新加坡的运费；阻燃检测报告（例如GB 8624 B1级）。"),
        ("Needed in Singapore by 10 December 2026. For quotation only.", "2026年12月10日前送到新加坡。仅供报价。"),
    ]
    for en, zh in asks:
        for line in wrap(d, en, small, 2350):
            d.text((50, y), line, font=small, fill="#111"); y += 26
        for line in wrap(d, zh, small, 2350, cjk=True):
            d.text((50, y), line, font=small, fill="#333"); y += 26
        y += 8

    img = img.crop((0, 0, WI, y + 30))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, optimize=True)
    img.save(OUT[:-4] + ".pdf", resolution=200)
    print(f"wrote {os.path.relpath(OUT, ROOT)} and .pdf  ({total:.1f} m² of lanes, {rails:.0f} m of rail, {low:.0f} m of low tee rail)")


def wrap(d, text, font, width, cjk=False):
    out, line = [], ""
    tokens = list(text) if cjk else text.split(" ")
    for t in tokens:
        cand = (line + t) if cjk else (line + " " + t if line else t)
        if d.textlength(cand, font=font) > width and line:
            out.append(line); line = t
        else:
            line = cand
    if line:
        out.append(line)
    return out


if __name__ == "__main__":
    main()
