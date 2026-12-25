#!/usr/bin/env python3
"""The pages of the two wooden manuals (used by make_wood_manuals.py): HTML with drawings to scale, printed to A4 PDF by Chromium."""
import base64, math, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M      # noqa: E402
import wood_parts as W               # noqa: E402

L, P8, T, t = W.L, W.P8, W.T, W.t
UNIT, PLAIN = "cm", False            # the carpenter's version: "mm", and drawings with numbers instead of words


def cm(mm):
    return f"{mm:.0f}" if UNIT == "mm" else f"{mm / 10:.1f}".rstrip("0").rstrip(".")


# ================================================================== drawings to scale
class Dr:
    """A drawing in mm, y up. `k` = millimetres of the real thing per millimetre on the page."""

    def __init__(self, x0, y0, x1, y1, k):
        self.b, self.k, self.o = (x0, y0, x1, y1), k, []

    def pt(self, x, y):
        return (x - self.b[0]) / self.k, (self.b[3] - y) / self.k

    def poly(self, P, fill="#f3e2c3", line="#1d2126", w=0.35, dash="", close=True):
        d = " ".join("%.2f,%.2f" % self.pt(*p) for p in P)
        self.o.append(f'<{"polygon" if close else "polyline"} points="{d}" fill="{fill if close else "none"}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')

    def rect(self, x, y, rw, rh, **k):
        self.poly([(x, y), (x + rw, y), (x + rw, y + rh), (x, y + rh)], **k)

    def circle(self, x, y, r, fill="#fff", line="#1d2126", w=0.35, dash=""):
        a, b = self.pt(x, y)
        self.o.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r / self.k:.2f}" fill="{fill}" stroke="{line}" stroke-width="{w}" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')

    def text(self, x, y, s, size=3.1, bold=False, at="middle", turn=0, col="#1d2126", dx=0, dy=0):
        a, b = self.pt(x, y)
        a, b = a + dx, b + dy
        self.o.append(f'<text x="{a:.2f}" y="{b + size * 0.35:.2f}" font-size="{size}" text-anchor="{at}" fill="{col}" {"font-weight=" + chr(34) + "700" + chr(34) if bold else ""} {f"transform={chr(34)}rotate({turn} {a:.2f} {b:.2f}){chr(34)}" if turn else ""}>{s}</text>')

    def dim(self, x0, y0, x1, y1, s, off=5, size=3.1, side=0, col="#1b5fa8"):
        """A measured line, `off` page-mm to its left as you go from the first point to the second."""
        a, b = self.pt(x0, y0), self.pt(x1, y1)
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        nx, ny = uy, -ux
        p, q = (a[0] + nx * off, a[1] + ny * off), (b[0] + nx * off, b[1] + ny * off)
        for u, v in ((a, p), (b, q)):
            g = 1 if off > 0 else -1
            self.o.append(f'<line x1="{u[0] + nx * g * 0.8:.2f}" y1="{u[1] + ny * g * 0.8:.2f}" x2="{v[0] + nx * g * 1:.2f}" y2="{v[1] + ny * g * 1:.2f}" stroke="{col}" stroke-width=".18"/>')
        self.o.append(f'<line x1="{p[0]:.2f}" y1="{p[1]:.2f}" x2="{q[0]:.2f}" y2="{q[1]:.2f}" stroke="{col}" stroke-width=".28" marker-start="url(#a)" marker-end="url(#a)"/>')
        cx, cy = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        deg = math.degrees(math.atan2(uy, ux))
        if deg > 90 or deg <= -90:
            deg += 180
        if n < len(s) * size * 0.56 + 2 and not side:
            side = 1
        if side:
            g = (1 if off > 0 else -1) * side
            cx, cy = cx + nx * g * size * 0.95, cy + ny * g * size * 0.95
        w = len(s) * size * 0.56 + 1
        self.o.append(f'<g transform="translate({cx:.2f} {cy:.2f}) rotate({deg:.1f})">' + ("" if side else f'<rect x="{-w / 2:.2f}" y="{-size * 0.6:.2f}" width="{w:.2f}" height="{size * 1.2:.2f}" fill="#fff"/>') +
                      f'<text font-size="{size}" text-anchor="middle" y="{size * 0.35:.2f}" fill="{col}" font-weight="600">{s}</text></g>')

    def svg(self):
        w, h = (self.b[2] - self.b[0]) / self.k, (self.b[3] - self.b[1]) / self.k
        return (f'<svg width="{w:.1f}mm" height="{h:.1f}mm" viewBox="0 0 {w:.2f} {h:.2f}"><defs><marker id="a" viewBox="0 0 6 6" refX="5.4" refY="3" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
                f'<path d="M0,.8 L6,3 L0,5.2 z" fill="#1b5fa8"/></marker></defs>{"".join(self.o)}</svg>')


def grain(d, x, y, ln=260, up=False, s="grain of the outside layer"):
    a, b = ((x, y - ln / 2), (x, y + ln / 2)) if up else ((x - ln / 2, y), (x + ln / 2, y))
    d.o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#b3261e" stroke-width=".5" marker-start="url(#a)" marker-end="url(#a)"/>' % (*d.pt(*a), *d.pt(*b)))


def sheet(items, own, mine, thin, tan="#f3d9a8", cut=None):
    d = Dr(-10, -20, 2450, 1310 if thin or not PLAIN else 1240, 13.6)
    d.rect(0, 0, 2440, 1220, fill="#f6f4ef", w=0.45)
    for c, x, y, w, h in own:
        d.rect(x, 1220 - y - h, w, h, fill="#e4e5e6", line="#a7abb0", w=0.25)
        d.text(x + w / 2, 1220 - y - h / 2, c, 3.2, col="#8a8f95")
    done = {}
    for c, x, y, w, h in items:
        code, spare = c.split()[0], "spare" in c
        on = code[0] == mine
        d.rect(x, 1220 - y - h, w, h, fill="#fff" if spare else tan if on or PLAIN else "#dbe6f2", w=0.25 if min(w, h) < 20 else 0.35, dash="1.4 1" if spare else "")
        done[code] = done.get(code, 0) + 1
        for P in (cut or {}).get(code, []):                       # what is sawn out of the piece: drawn along its long side, turned with it
            d.poly([(x + v, 1220 - y - u) if h > w else (x + u, 1220 - y - h + v) for u, v in P], line="#b3261e", w=0.3, close=False)
        cx, cy = x + w / 2, 1220 - y - h / 2
        if min(w, h) < 20:
            continue
        turn = -90 if h > w * 1.35 else 0
        room, deep = (h, w) if turn else (w, h)
        a, b = (cm(max(w, h)), cm(min(w, h)))
        one = f"{code}{' spare' if spare else ''}  {a} × {b}"
        size = min(3.5, deep / d.k * 0.72, room / d.k / (len(one) * 0.57))
        n0 = len(d.o)
        if deep / d.k > 9 and room / d.k > 12:
            d.text(cx, cy, code + (" spare" if spare else ""), min(5, room / d.k / 4), True, turn=turn, dy=0 if turn else -2.1, dx=-2.1 if turn else 0)
            d.text(cx, cy, f"{a} × {b}", min(3.2, room / d.k / 7), turn=turn, dy=0 if turn else 2.5, dx=2.5 if turn else 0)
        else:
            d.text(cx, cy, one if size > 1.7 else code, max(size, 1.9), True, turn=turn)
        if PLAIN:                                                 # the letters stay readable over the red cutting lines
            d.o[n0:] = [o.replace("<text ", f'<text paint-order="stroke" stroke="{"#fff" if spare else tan}" stroke-width="1" ', 1) for o in d.o[n0:]]
    if thin:
        d.text(2348, 1220 + 28, "L7", 3.4, True)
        d.text(2062, 640, "L8", 3.4, True, at="start")
        grain(d, 1220, 1262, 520)
        d.text(1220 - 290, 1262, "GRAIN" if PLAIN else "grain of the outside layer runs this way", 3.6 if PLAIN else 3.1, PLAIN, at="end", col="#b3261e")
    d.dim(0, 0, 2440, 0, "244", off=0.01, side=-1) if False else None
    return d.svg()


def side_drawing(lip):
    r, (w, h), c = (L["lip_r"] if lip else L["cut_r"]), L["side"], L["corner"]
    d = Dr(-318, -112, 318, 495, 7.1)
    d.poly([(-w / 2, 0), (w / 2, 0), (w / 2, h - c), (w / 2 - c, h), (-w / 2 + c, h), (-w / 2, h - c)])
    zc = L["cut_r"]
    if lip:
        d.circle(0, zc, r)
    else:
        o = L["open"]
        z = zc - math.sqrt(r * r - o * o)
        a0 = math.asin(o / r)
        pts = [(r * math.sin(a), zc - r * math.cos(a)) for a in [a0 + (2 * math.pi - 2 * a0) * i / 90 for i in range(91)]]
        d.poly([(o, -3), (o, z)] + pts + [(-o, z), (-o, -3)], fill="#fff", w=0.35)
        d.poly([(-o + 1, 0), (o - 1, 0)], line="#fff", w=0.8, close=False)
        d.dim(-o, 0, o, 0, cm(2 * o), off=-5)
    d.o.append('<path d="M%.2f,%.2f h4 M%.2f,%.2f v4" stroke="#1d2126" stroke-width=".3"/>' % (d.pt(0, zc)[0] - 2, d.pt(0, zc)[1], d.pt(0, zc)[0], d.pt(0, zc)[1] - 2))
    if PLAIN and not lip:
        d.text(0, zc - 75, "KEEP", 4.2, True, col="#8a6d3b")       # the disc: the skins are bent round it
    k = r * math.sqrt(0.5)
    d.dim(0, zc, k, zc + k, f"R {cm(r)}" if PLAIN else f"radius {cm(r)}", off=0.01)
    d.dim(-w / 2, 0, -w / 2, zc, f"{cm(zc)}", off=5)
    d.dim(w / 2, h - c, w / 2, 0, cm(h - c), off=5)
    d.dim(-w / 2 + c, h, w / 2 - c, h, cm(w - 2 * c), off=4.5)
    d.dim(w / 2, 0, -w / 2, 0, cm(w), off=5 if lip else 10.5) if False else d.dim(-w / 2, 0, w / 2, 0, cm(w), off=-(5 if lip else 10.5))
    d.poly([(-w / 2, h - c), (-w / 2, h), (-w / 2 + c, h)], line="#1b5fa8", w=0.22, dash="1 .8", close=False)
    d.text(-w / 2 - 14, h - c / 2, cm(c), 3.1, col="#1b5fa8", at="end", bold=True)
    d.text(-w / 2 + c / 2, h + 22, cm(c), 3.1, col="#1b5fa8", bold=True)
    return d.svg()


def skin_drawing(which):
    """One skin seen from the ball's side, flat: its flat tongue at the left, the cut-out at the bottom."""
    s0, half, w = -L["tongue"], W.HALF, L["w"] / 2
    d = Dr(s0 - 58, -166, half + 84, 166, 5.6) if PLAIN else Dr(s0 - 62, -205, half + 62, 205, 5.35)
    out = [(s0, 0), (L["notch"], 0), (L["notch"], -w), (half, -w), (half, w), (0, w), (0, L["tongue_w"]), (s0, L["tongue_w"])]
    d.poly(out)
    d.poly([(s0, w), (half, w)], line="#9aa0a6", w=0.2, dash="1 1", close=False)
    a, b, e = w - T, L["face"], T
    band = lambda P: d.poly(P, fill="#ffc933", w=0.25)
    band([(s0, b), (W.S1 * 0 + (2 * math.pi * L["r"] - W.S1), b), (2 * math.pi * L["r"] - W.S1, b - e), (s0, b - e)])
    sl = (a + b) / W.S1
    if which == "A":
        y1 = a - sl * half
        band([(0, a), (half, y1), (half, y1 + e), (0, a + e)])
        d.dim(half, y1, half, w, cm(w - y1), off=-5)
        d.dim(0, a, 0, w, cm(T), off=0.01, side=1) if False else None
        d.text(118, w - 24 - 12, "", 3)
    else:
        s1 = 2 * math.pi * L["r"] - W.S1
        y1 = -(a - sl * half)
        band([(s1, b), (half, y1), (half, y1 - e), (s1, b - e)])
        d.dim(half, y1, half, w, cm(w - y1), off=-5)
    d.dim(s0, w, 0, w, cm(L["tongue"]), off=5)
    d.dim(0, w, half, w, cm(872 + s0) + " (trim)" if PLAIN else f"{cm(half)}: trim to fit", off=5)
    d.dim(s0, -w, L["notch"], -w, cm(L["notch"] - s0), off=-5)
    d.dim(L["notch"], -w, half, -w, cm(872 + s0 - L["notch"]) + ("" if PLAIN else " as cut"), off=-5)
    d.dim(half, w, half, -w, cm(2 * w), off=11.5) if False else d.dim(L["notch"], 0, L["notch"], -w, cm(w), off=5)
    d.dim(s0, 0, s0, L["tongue_w"], cm(L["tongue_w"]), off=5)
    if PLAIN:
        d.text(330, -70 if which == "A" else 70, which, 9, True, col="#8a6d3b")
        d.text(s0 + 90, 26, "L8", 3.2, True)
        d.text(330, 92 if which == "A" else -96, "L7", 3.2, True)
        grain(d, 545, -58 if which == "A" else 62, 100, up=True)
        d.text(520, -58 if which == "A" else 62, "GRAIN", 3, True, turn=-90, col="#b3261e")
        d.dim(half, w, half, -w, cm(2 * w), off=12)
    else:
        d.text(-115, 62, "tongue: stays flat", 3.1)
        d.text(400, -88 if which == "A" else 70, "curve", 3.1)
        d.text(s0 + 80, -62, "cut away", 3.1, col="#8a8f95")
    return d.svg()


def road_plan():
    d = Dr(-45, -385, 3345, 385, 18.4)
    d.rect(-12, -312, 3324, 624, fill="#d7d9dc")
    d.rect(0, -300, 3300, 600, fill="#6b6f78", w=0.25)
    for x in (150, 800):
        d.rect(x, 62 - 25, 500, 50, fill="#fff", line="#fff", w=0)
    d.poly([(1720, -300), (1720, 300)], line="#cfd2d6", w=0.2, close=False)
    b = L["base"]
    d.rect(W.X0 - b[0] / 2, -b[1] / 2, b[0], b[1], fill="#cf3e43", w=0.25)
    for s in (1, -1):
        d.rect(W.X0 - 230, s * 116 - 7.5, 460, 15, fill="#a82f34", w=0.2)
    e = L["face"]
    for x0, y in ((W.X0 - 230, e - T), (W.X0, -e)):
        d.rect(x0, y, 230, T, fill="#ffc933", w=0.15)
    for m in W.funnel():
        q = m.slice(5).to_polygons()[0]
        d.poly([tuple(p) for p in q], fill="#c8ccd0", w=0.25)
    for x, y in M.TAXIS:
        d.rect(x, y, 24, 300, fill="#ffba00", w=0.25)
    d.rect(2443, -300, 7, 300, fill="#73b3e0", w=0.1)
    d.rect(3266, -280, 34, 560, fill="#73b3e0", w=0.2)
    d.circle(3120, -170, 54, fill="#17191c")
    d.circle(300, 62, 27, fill="#fff", w=0.45)
    p = W.ball_path(200)
    d.poly([(300, 62), (W.X0, 62)], line="#fff", w=0.5, dash="1.6 1.2", close=False)
    d.poly([(W.X0, -56), (2440, -62)], line="#fff", w=0.5, dash="1.6 1.2", close=False)
    for x, s, off in ((300, "tee 30", 4), (1050, "105", 9), (W.X0, "172 joint", 14), (2450, "245 taxi 1", 19), (2950, "295 taxi 2", 24), (3120, "312 cup", 29)):
        pass
    return d.svg()


def pin_plan():
    d = Dr(-60, -470, 2470, 470, 14.2)
    d.rect(-12, -412, 2424, 824, fill="#224b89")
    d.rect(0, -400, 2400, 800, fill="#c3c7ca", w=0.25)
    for x in (0, 594, 1188, 1200, 1794, 2388):
        d.poly([(x, -400), (x, 400)], line="#959ba1", w=0.18, dash="1 1", close=False)
        d.poly([(x + 12, -400), (x + 12, 400)], line="#959ba1", w=0.18, dash="1 1", close=False)
    x0, ln, w = P8["ramp"]
    d.rect(x0, -w / 2, ln, w, fill="#2f5fa6")
    for x in (x0 + 250, x0 + 350):
        d.poly([(x, -w / 2), (x, w / 2)], line="#fff", w=0.2, close=False)
    d.text(x0 + 300, 0, "ramp", 3.4, True, col="#fff")
    for x, side in P8["wedge"]:
        s = 1 if side == "left" else -1
        d.poly([(x - 100, s * 400), (x + 100, s * 400), (x, s * 300)], fill="#ffba00")
    col = dict(red="#cf3e43", yellow="#ffba00", blue="#224b89", white="#fff")
    for i, ((x, y), c) in enumerate(zip(P8["bump"], P8["bump_col"])):
        d.poly([(x + a, 400 - y + b) for a, b in W.octagon(P8["bump_w"])], fill=col[c])
        d.text(x, 400 - y, str(i + 1), 3.8, True, col="#1d2126" if c in ("yellow", "white") else "#fff")
    d.circle(2200, 0, 54, fill="#17191c")
    d.text(2200, 85, "cup", 3, True)
    d.circle(200, 0, 21, fill="#fff")
    d.text(200, 52, "tee", 3, True)
    d.text(-34, 0, "TEE END", 3, True, turn=-90)
    d.text(1200, 440, "left rail, as you play", 3)
    d.text(1200, -440, "right rail", 3)
    return d.svg()


def rib_drawing():
    d = Dr(-25, -48, 625, 98, 3.55)
    P = W.rib_outline()
    d.poly(P)
    m, f, h = P8["ramp"][1] / 2, P8["flat"] / 2, P8["rise"] - t
    for s in (-1, 1):
        a = [p for p in P if (p[0] - m) * s > 0 and p[1] > h * 0.6]
        k = sorted(a, key=lambda p: abs(p[0] - m))
        d.poly([(k[0][0], h), (m + s * f, h), k[1]], fill="#fff", line="#8a8f95", w=0.2, dash=".8 .8")
    d.dim(20, 0, 580, 0, cm(560), off=-5)
    d.dim(m - f, h, m + f, h, cm(100), off=5)
    d.dim(20, h, m - f, h, cm(230), off=5)
    d.dim(m + f, h, 580, h, cm(230), off=5)
    d.dim(m, 0, m, h, cm(h), off=0.01)
    d.text(6, 14, cm(4), 3, col="#1b5fa8")
    if PLAIN:
        for s in (-1, 1):                                        # the two top corners planed off
            d.text(m + s * (f - 17), h - 9, "34", 2.6, True, col="#b3261e")
            d.text(m + s * (f + 19), h - 14, "34", 2.6, True, col="#b3261e")
            d.poly([(m + s * f, h - 2), (m + s * f, h - 16)], line="#b3261e", w=0.25, close=False)
    return d.svg()


def wedge_drawing():
    d = Dr(-135, -128, 135, 22, 2.55)
    lid = [(-100, 0), (100, 0), (0, -100)]
    d.poly(lid, fill="#fbf1de", dash="1.2 .8")
    p = W.wedge_parts(0, "left")
    for k, c in (("long board", "P4"), ("short board", "P5")):
        q = [tuple(a) for a in p[k].slice(20).to_polygons()[0]]
        q = [(a, b - 400) for a, b in q]
        d.poly(q)
        d.text(sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q), c, 3.2, True, turn=-45 if c == "P4" else 45)
    d.poly([(-130, 0), (130, 0)], line="#224b89", w=1, close=False)
    d.text(0, 10, "" if PLAIN else "rail", 3.1, col="#224b89")
    d.dim(-100, 0, 100, 0, "20", off=-0.01) if False else None
    d.text(0, -30, "P6" if PLAIN else "lid P6 on top", 3.1, PLAIN)
    d.dim(0, -100, 100, 0, cm(141), off=-6)
    d.dim(-100, 0, 0, -100, cm(141), off=-6)
    return d.svg()


def sign_drawing():
    d = Dr(-55, -55, 880, 440, 6.0) if PLAIN else Dr(-55, -45, 880, 440, 5.1)
    pts = [(824 - u, v) for u, v in W.SKY]                    # as the player sees it: the model's right end is on the left
    d.poly(pts)
    d.poly([(0, 60), (824, 60)], line="#1b5fa8", w=0.25, dash="1.2 .8", close=False)
    if PLAIN:
        d.dim(824, 60, 824, 0, cm(60), off=5)
        for y, u in zip((95, 130), sorted((824 - u - 60 for u in W.BATTENS))):
            d.dim(0, y, u, y, cm(u), off=0.01)
            d.text(u + 30, 180, "P7", 3.4, True, col="#b3261e")
        d.text(700, 30, "FRONT", 3.6, True, col="#8a6d3b")
    else:
        d.text(412, 30, "this 6 cm goes behind the end board", 3.1, col="#1b5fa8")
    for u in W.BATTENS:
        d.rect(824 - u - 60, 0, 60, 300, fill="none", line="#b3261e", w=0.25, dash="1 .8")
    xs = sorted({824 - u for u, _ in W.SKY})
    hs = {}
    for (u0, v0), (u1, v1) in zip(W.SKY, W.SKY[1:] + W.SKY[:1]):
        if v0 == v1 and v0 > 0:
            hs[(824 - max(u0, u1), 824 - min(u0, u1))] = v0
    for (a, b), v in hs.items():
        d.text((a + b) / 2, v + 14, cm(v), 3, True, col="#1b5fa8")
    d.text(824 - 500, 414, cm(400), 3, True, col="#1b5fa8")
    prev = 0
    for x in xs[1:]:
        if x in (824 - 500,):
            continue
        d.dim(prev, 0, x, 0, cm(x - prev), off=-5, size=2.8)
        prev = x
    return d.svg()


def post_drawing():
    d = Dr(-75, -62, 75, 62, 1.9)
    d.rect(-45, -45, 90, 90, fill="#fff", dash="1.2 .8", line="#8a8f95")
    d.poly(W.octagon(90))
    d.dim(-45, 45, 45, 45, cm(90), off=5)
    b = 45 * math.tan(math.pi / 8)
    d.dim(b, -45, 45, -45, cm(26), off=-5)
    d.dim(45, -45, 45, -b, cm(26), off=-5)
    return d.svg()


# ================================================================== page pieces
CSS = """
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:11.7pt/1.42 Inter,"Liberation Sans",sans-serif;color:#1d2126;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:13mm 14mm 15mm;position:relative;overflow:hidden;break-after:page}
h1{font:800 31pt/1.04 "Inter Display",Inter;letter-spacing:-.02em}h2{font:750 19pt/1.12 "Inter Display",Inter;letter-spacing:-.012em;margin-bottom:2.2mm}h3{font:700 12.6pt/1.25 Inter;margin:4mm 0 1.2mm}
p{margin-bottom:1.8mm}.lead{font-size:12.6pt;max-width:176mm;margin-bottom:3.6mm}
ul,ol{padding-left:5mm}li{margin-bottom:1.1mm}li::marker{font-weight:700;color:var(--k)}
.foot{position:absolute;left:14mm;right:14mm;bottom:7mm;display:flex;justify-content:space-between;font-size:7.8pt;color:#6b7076}
.step{display:flex;gap:3.2mm;align-items:flex-start;margin-bottom:2mm}.step>b{flex:none;min-width:10.5mm;height:10.5mm;padding:0 2mm;border-radius:5.3mm;background:var(--k);color:var(--kt);font:800 15pt/10.5mm "Inter Display",Inter;text-align:center}
.step h2{margin:0;padding-top:1.2mm;font-size:18pt}
.pic{position:relative;margin:0 auto 1.5mm}.pic img{display:block;width:100%}.pic i{position:absolute;transform:translate(-50%,-50%);min-width:7.4mm;height:7.4mm;border-radius:3.7mm;padding:0 1.7mm;background:#fff;border:.4mm solid #1d2126;font:700 9.4pt/6.5mm Inter;text-align:center;font-style:normal;white-space:nowrap}
.pic svg{position:absolute;inset:0;width:100%;height:100%}
.two{display:grid;grid-template-columns:1fr 1fr;gap:4mm 7mm}.w4{display:grid;grid-template-columns:1.25fr 1fr;gap:6mm;align-items:start}
table{border-collapse:collapse;width:100%;font-size:10.8pt;line-height:1.32}th{text-align:left;font-weight:650;color:#5a6067;font-size:9.4pt;padding:0 2mm 1mm 0;border-bottom:.35mm solid #1d2126}td{padding:1.25mm 2mm 1.25mm 0;border-bottom:.2mm solid #d3d6d9;vertical-align:top}td b{white-space:nowrap}
.box{border:.4mm solid #1d2126;border-radius:2.4mm;padding:3mm 4mm 2.2mm;margin:2.5mm 0}.warn{background:#fff4d6;border-color:#d79a00}.box h3{margin-top:0}
.cap{font-size:9.8pt;color:#5a6067;text-align:center;margin:.5mm 0 2mm}svg{display:block;margin:0 auto;font-family:Inter}
.cover{padding:0}.cover img{display:block;width:210mm;height:131mm;object-fit:cover}.cover .in{padding:9mm 14mm}.cover h1{font-size:40pt}.tag{font:700 11pt Inter;color:var(--c)}
.chip{display:inline-block;width:3.6mm;height:3.6mm;border-radius:1mm;border:.2mm solid #8a8f95;vertical-align:-.5mm;margin-right:1.2mm}
"""


def build(made, folder, out, issue):
    uri = lambda f: "data:image/jpeg;base64," + base64.b64encode(open(f, "rb").read()).decode()

    def pic(name, width, tags=None, text=None):
        """tags: {label: (dx, dy)} in % of the picture, from the point it names to its bubble."""
        f, lab, _ = made[name]
        tags = {k: (0, 0) for k in lab} if tags is None else tags
        svg, tag = "", ""
        for k, (dx, dy) in tags.items():
            x, y = lab[k][0] * 100, lab[k][1] * 100
            if dx or dy:
                svg += f'<line x1="{x:.2f}%" y1="{y:.2f}%" x2="{x + dx:.2f}%" y2="{y + dy:.2f}%" stroke="#1d2126" stroke-width="1.3"/><circle cx="{x:.2f}%" cy="{y:.2f}%" r="2" fill="#1d2126"/>'
            tag += f'<i style="left:{x + dx:.2f}%;top:{y + dy:.2f}%">{(text or {}).get(k, k.strip())}</i>'
        return f'<div class="pic" style="width:{width}mm"><img src="{uri(f)}"><svg>{svg}</svg>{tag}</div>'
    step = lambda n, title: f'<div class="step"><b>{n}</b><h2>{title}</h2></div>'
    li = lambda *a, tag="ul": f"<{tag}>" + "".join(f"<li>{q}</li>" for q in a) + f"</{tag}>"

    def cuts(rows):
        return "<table><tr><th></th><th>Piece</th><th>Size, cm</th><th>How many</th><th>Notes</th></tr>" + "".join(
            f"<tr><td><b>{c}</b></td><td>{w}</td><td>{cm(l)} × {cm(b)}</td><td>{n}</td><td>{note}</td></tr>" for c, w, l, b, n, _, note in rows) + "</table>"

    def frame(h):
        return "<table><tr><th></th><th>Piece</th><th>Size, cm</th><th>How many</th></tr>" + "".join(
            f"<tr><td><b>{a}</b></td><td>{k}</td><td>{cm(l)} × {cm(w)}</td><td>{q}</td></tr>" for a, k, q, l, w, _ in M.table(M.collect()[h])) + "</table>"
    own = W.used_already()
    thick = [r for r in W.THICK]
    kinds = lambda rows, th: [r for r in rows if r[5] == th]

    # ============================================================== hole 3
    lane = L["tongue_w"] - L["face"]
    P3 = []
    P3.append(("cover", f"""<img src="{uri(os.path.join(folder, 'cover3.jpg'))}"><div class="in"><div class="tag">HOLE 3 · BUILDING MANUAL · NO 3D PRINTING</div><h1>The Loop, in wood</h1>
<p class="lead" style="margin-top:3mm">A real loop-the-loop, {cm(2 * L['r'])} cm across inside, made from thin plywood bent round between two side boards. It drops into the same notch in the road as the printed loop, so the rest of the hole doesn't change.</p>
<div class="two"><div><h3>Do it in this order</h3>{li("<b>First the loop,</b> pages 4 to 13. It's the only risky part, and the bent wood needs a night to dry.", "<b>Then the road,</b> page 8: two plain boxes. Someone else can build them meanwhile.", "<b>Then test, before any paint</b> (page 13).")}</div>
<div class="box warn" style="margin-top:4mm"><h3>Keep the printed loop as a spare</h3><p>This loop works in a computer simulation, but nobody has built it yet. The printed one takes about 26 hours, so <b>start that print now</b>. Whichever loop works goes in: both fit the same notch.</p></div></div></div>"""))
    P3.append(("", f"""<h2>How it works</h2><p class="lead">The ball comes in on the left lane, climbs, goes over the top and leaves on the right lane. The near side board is left out here so you can see inside.</p>
{pic("how", 168, dict([("in", (4, -9)), ("out", (-9, 6)), ("fence", (-17, -4)), ("lane", (17, -3))]), {"in": "ball in", "out": "ball out", "fence": "the fence", "lane": "lane in"})}
<div class="two"><div><h3>The yellow fence does the real work</h3><p>A ball in a plain drum always swings back sideways to the lane it came in on, and drops there. A thin fence glued inside, on a slant, walks it across to the way out.</p>
<p>We simulated 500 balls, all lined up with the way in within a couple of degrees. Without the fence, <b>none</b> got through at a normal speed. With it, about <b>95 in 100</b> did, from 2.8 metres a second up. Real balls will do worse.</p></div>
<div><h3>How hard, and where from?</h3><p>About as hard as a putt that would roll 7 to 8 metres on carpet: the same as for the printed loop. Softer balls climb part way and roll back, to be played again.</p><p><b>The tee is 6 left of the middle,</b> straight in front of the way in. From the middle, a straight putt hits the funnel.</p>
<h3>What makes or breaks it</h3>{li("The thin wood must bend without cracking (step 2).", "No step where the road meets the loop: you mustn't feel it with a fingernail.", "The drum is smooth and round inside, joint included.")}</div></div>"""))
    P3.append(("", f"""<h2>What to get</h2><div class="w4"><div><table><tr><th>Buy</th><th>How much</th></tr>
<tr><td><b>3 mm plywood, 122 × 244</b><br>Bends easily by hand, no lumps or gaps at the edges. S$10.79 on Sing Mah Hup Kee's list of 15 Dec; phone first, it's Christmas week</td><td>1 sheet, enough for holes 3 <b>and</b> 8</td></tr>
<tr><td><b>12 mm plywood</b></td><td>none: the offcut of hole 8's second sheet (page 5)</td></tr>
<tr><td><b>Wood glue</b> (white PVA), and a tube of superglue</td><td>500 ml; 1</td></tr>
<tr><td><b>Screws</b> 4 × 40, for the road boxes</td><td>about 105</td></tr>
<tr><td><b>Screws</b> 4 × 30</td><td>30</td></tr>
<tr><td><b>Screws</b> 4 × 25 (base into the side boards)</td><td>8</td></tr>
<tr><td><b>Screws</b> 3 × 12, flat heads that sink in</td><td>12</td></tr>
<tr><td>Rope or washing line, masking tape, sandpaper 80 and 180, wood filler, some thin card</td><td>5 m of rope; 1 of each</td></tr>
<tr><td>Pool noodle; felt; a plastic tub about 12 across, 6 deep</td><td>1 of each</td></tr>
<tr><td>Primer, the paints on page 15, clear satin varnish</td><td>see <i>docs/colours</i></td></tr>
<tr><td>2 flat steel plates, about 10 long, with 12 mm screws</td><td>2</td></tr></table></div>
<div><h3 style="margin-top:0">Tools</h3>{li("Jigsaw with a <b>fine</b> blade", "Drill: 1.5, 2.5, 4 and 10 mm bits, a countersink bit", "6 clamps, and heavy books", "Sander or sanding block", "Hammer and a nail, ruler, square, long straight edge", "An old kettle and towels, for wetting the wood")}
<h3>Who cuts what</h3><p>The wood shop makes every <b>straight</b> cut. You make the <b>four round cuts</b> with the jigsaw: two pairs, clamped together, so only two passes.</p>
<h3>Time (a guess)</h3><p>Two people: 2 hours to shape and wet the wood, a night to dry, 3 hours to put the loop together, then glue time. The road boxes: 2 hours.</p>
<h3>Stay safe</h3><p>Eye protection and a dust mask to saw and sand. Gloves for hot water. Superglue sticks skin and hurts eyes.</p>
<div class="box"><h3>Before every screw</h3><p>Drill a 2.5 hole first, or the 12 mm edge splits (1.5 for the small 3 × 12 screws). Sink every head below the surface a ball rolls on.</p></div></div></div>"""))
    P3.append(("", f"""<h2>Cut 1: the 3 mm sheet</h2><p class="lead">Give this page to the wood shop. Orange is hole 3, blue is hole 8, dashed is a spare. Sizes in cm, 4 mm left for the saw between pieces.</p>
{sheet(W.THIN, [], "L", True)}
<div class="box warn"><h3>The one thing they must get right</h3><p>The long side of each <b>L5</b> and <b>P8</b> goes <b>across</b> the sheet, as drawn. The grain you see on the sheet then runs along the short side, and the piece bends easily. Cut the other way round, it snaps.</p></div>
{cuts(kinds(W.CUT3, 3))}"""))
    P3.append(("", f"""<h2>Cut 2: the 12 mm pieces</h2><p class="lead">All of them fit in what's left of <b>hole 8's second sheet</b>. Grey is hole 8's own frame, already on the carpenter's list. No new 12 mm sheet to buy.</p>
{sheet(thick, own, "L", False)}<div style="height:3mm"></div>{cuts(kinds(W.CUT3, 12))}
<h3>The road itself, from the carpenter's hole 3 pages (nothing changes)</h3>{frame(3)}"""))
    P3.append(("", f"""<h2>Shape the side boards and lips</h2><p class="lead">Sizes in cm. Both circles have their middle in the same place: {cm(L['side'][0] / 2)} from each side and {cm(L['cut_r'])} up. <b>Measure the notch in the road first:</b> it should be 46 long. Shorter? Take the same off these boards and L6.</p>
<div class="two" style="gap:2mm"><div>{side_drawing(False)}<p class="cap"><b>L1, side board, 12 mm.</b> Cut 2</p></div><div>{side_drawing(True)}<p class="cap"><b>L4, lip, 3 mm.</b> Cut 2</p></div></div>
{li("Saw the two top corners off all four boards: mark 11 along each edge and join the marks.", f"Clamp the two L1 boards together. Hammer a small nail in at the middle, tie a string and a pencil to it, and draw the {cm(L['cut_r'])} circle. Check it is {cm(2 * L['cut_r'])} across.", "Start the jigsaw from the bottom edge: straight up at 6.5 each side of the middle, then round. Go slowly and stay on the <b>inside</b> of the line. <b>Keep the two discs that fall out:</b> you bend the skins round them.", "Sand the two boards while they're still clamped, until the circle is smooth to your hand.", f"Do the same with the two L4 lips and the smaller {cm(L['lip_r'])} circle. Drill a 10 mm hole inside the line to start the blade.", tag="ol")}
<div class="box"><h3>At the sides the board is only 2.3 wide</h3><p>Handle L1 gently until its lip is glued on: together they're strong. If your wood shop has a router with a circle guide, ask them to do these: it's 10 minutes' work for them.</p></div>"""))
    P3.append(("", f"""<h2>Shape the two skins</h2><p class="lead">The skins are two identical boards. Lay them flat with the good side up: that's the side the ball runs on. Both have their tongue at the left and the cut-out at the bottom.</p>
{skin_drawing("A")}<p class="cap"><b>L5, skin A: the way in</b></p>{skin_drawing("B")}<p class="cap"><b>L5, skin B: the way out</b></p>
{li("Saw out the corner, and the 1.2 strip along the top of the tongue.", "<b>Now, while they're flat, draw the yellow fence lines in pencil.</b> They're easy to draw now and very hard later. The two skins have different slanted lines, so write A and B on them.", f"On both, the straight fence starts 0.2 from the cut-out's edge. It is 1.2 wide, so the ball's side of it is {cm(L['face'])} from that edge.", f"On A the slanted fence leaves the tongue's corner, 1.2 below the top edge. On B it leaves the end of the straight fence. They meet where the skins join: {cm(L['w'] / 2 - (L['w'] / 2 - T - (L['w'] / 2 - T + L['face']) / W.S1 * W.HALF))} from A's top edge, {cm(L['w'] / 2 + (L['w'] / 2 - T - (L['w'] / 2 - T + L['face']) / W.S1 * W.HALF))} from B's.", "Leave the right-hand ends a few mm long. You trim them in step 5.", tag="ol")}"""))
    P3.append(("", f"""{step(1, "Build the two road boxes")}<p>The carpenter's standard box: stand the cross pieces <b>F</b> on the floor, screw the side boards to their ends, drop the deck in on top. Glue, and a 4 × 40 screw about every 20.</p>
{pic("road1", 140, {"A": (0, 0), "C ": (0, 0), "F": (-4, 13), "F ": (-3, 17), "F  ": (2, 21), "F   ": (6, 18), "E": (0, 0)})}
<p class="cap"><b>First box</b> (tee end). Near faces of the four F pieces, from the tee end: <b>0 · 75.7 · 151.4 · 168.4</b></p>
{pic("road2", 140, {"B": (0, 0), "D ": (0, 0), "F": (-4, 13), "F ": (2, 19), "F  ": (3, 21), "F   ": (5, 17), "E": (6, -10)})}
<p class="cap"><b>Second box</b> (cup end). Near faces of the four F pieces, from the notched end: <b>2.4 · 19.4 · 88.4 · 156.8</b></p>
{li("Two F pieces sit close together under each notch, on purpose: they carry the loop.", "One end board <b>E</b> goes on each outer end. Leave the notched ends open, and don't join the boxes: they travel apart.", "Keep the two pieces cut out of the notches. If the loop ever fails, they go back in.", "Glue the four taxi halves <b>G</b> face to face in pairs.")}"""))
    P3.append(("", f"""{step(2, "Bend the skins, and leave them overnight")}<div class="w4"><div>{pic("bend", 98, {"disc": (-13, 10), "rope": (12, -9), "tongue": (8, 11)}, {"disc": "the two discs", "rope": "rope", "tongue": "tongue"})}</div><div>
{li("Make a drum: saw the stubs off the two discs from L1 and screw three equal scraps between them, about 18 long.", "<b>Try a spare first.</b> Wrap it in towels soaked in hot water for half an hour. Bend it slowly round the drum, good side in.", "No crack, or only hairlines outside? Wrap the two real skins round the drum together, just as they'll sit in the loop.", "Pull rope tight round them in three places. Weigh both tongues down flat. Leave it to dry overnight.", tag="ol")}</div></div>
<div class="box warn"><h3>If it cracks</h3><p>Check that the grain on the outside runs <b>across</b> the strip, not along it. Then soak longer, or ask for "bending" or "flexible" plywood. Ordinary 3 mm plywood is near its limit at this size. If nothing goes round the drum, stop here and use the printed loop. <b>Don't just tie the ends with string:</b> that makes a bow, tighter in the middle, and it cracks.</p></div>
{step(3, "Glue a lip to each side board")}{pic("panels", 160, {"L1": (-3, 12), "L4": (-4, 9), "L1 ": (-6, 12), "L4 ": (4, 12)})}
{li("The bottom and side edges line up. The lip sticks 2.5 into the circle all the way round: it keeps the ball in. Round its inside edge with sandpaper.", "<b>Make a left one and a right one.</b> Stand the two L1 boards up facing each other: the lips go on the outsides.", "Wood glue, clamps all round, wipe the inside corner clean. One hour.")}"""))
    P3.append(("", f"""{step(4, "Stand the three ties on the left side board")}<div class="w4"><div>{pic("flat1", 96, {"L2": (-10, 3), "L2 ": (2, 14), "L2  ": (-6, 12)})}</div><div>
{li("Lay the left board on the table, lip down.", "The ties <b>L2</b> stand on end, just outside the circle and touching it: one at the top, one at each side, level with the circle's middle.", "Glue, and two 4 × 30 screws each, from underneath through the lip and the board.", "Check with a square that they stand upright.")}</div></div>
{step(5, "Stand the skins inside")}<div class="w4"><div>{pic("flat2", 96, {"A": (-7, 16), "B": (6, 16), "join": (12, 13)}, {"A": "skin A", "B": "skin B", "join": "they meet here"})}</div><div>
{li("Run glue round the circle's edge and in the corner by the lip.", "Good side inside. Skin A's tongue lies <b>low</b>, against this side board. Turn skin B round, so its tongue is <b>high</b>. They stand on the lip and press outward.", "The corner where tongue meets curve goes at the <b>middle of the board's bottom edge</b>, the tongue's outside level with that edge.", "They meet at the middle of the top tie. Trim the ends a little at a time until they just touch, with the skins tight against the circle all round.", "Screw both ends to the top tie from inside: four 3 × 12 screws each, within 1.5 of the join. Sink, fill, and sand until you can't feel it.", tag="ol")}</div></div>"""))
    P3.append(("", f"""{step(6, "Close it with the right side board")}<div class="w4"><div>{pic("close", 88, {"L1 + L4": (-7, 9)})}</div><div>
{li("Glue on the ends of the three ties, round the circle's edge and in the lip corner. Lower the board over the skins, lip up. A second pair of hands helps to feed the skins into the circle.", "Two 4 × 30 screws into each tie.", "Look from outside, between the two boards: the skins should touch both circles all the way round. Push them out from inside where they don't, and wedge a stick across until the glue is dry.")}</div></div>
{step(7, "Stand it on its base")}<div class="w4"><div>{pic("base", 88, {"L6": (-13, 0)}, {"L6": "3 × L6"})}</div><div>
{li("Glue the three <b>L6</b> layers into one board, 0.9 thick. Weigh it down flat for an hour.", "Stand the drum in the middle of it: 0.9 of base shows along each long side.", "From below, four 4 × 25 screws up into each side board: 1.8 in from the long edge, at 10 and 18 from the middle. Sink the heads.", "Glue both tongues flat to the base: lay a 10 × 22 offcut on each, with something heavy on it. Two 3 × 12 screws in each, 6 from the middle, stop the curve lifting them. <b>Base and tongue together are as thick as the road.</b>", tag="ol")}</div></div>"""))
    P3.append(("", f"""{step(8, "Glue in the fence")}<p>The fence is four thin strips, glued flat one on top of another. Each one bends easily along the drum; together they make a kerb 1.2 high.</p>
{pic("fence", 128, {"L7": (-17, -3), "L8": (14, 8), "L8 ": (-15, 10)}, {"L7": "L7, slanted", "L8": "L8, way out", "L8 ": "L8, way in"})}
{li("Start with one long <b>L7</b> on the slanted pencil line, from the corner of the way in, over the top, to the way out. Wood glue, and masking tape across it every 5. A drop of superglue every 20 holds it while the glue dries.", "Add one <b>L8</b> on each straight line: the way in and the way out. They run from the tongue's end up to where the skin's cut-out stops.", "When it holds (30 minutes), glue the next layer on top. Four layers. Bend each one in fresh, don't glue them together first.", "Sand the <b>ball's side</b> smooth. <b>Sand the slanted fence's first 5 to a point</b> against the lip, so a ball slides along it and never meets a blunt end. Round the side board's corner beside the way out too.", tag="ol")}
<div class="box"><h3>Check before you go on</h3><p>Roll a ball slowly in and out by hand. The lanes are {cm(lane)} wide on the tongues and 7.8 where the slanted fence sets off. It must not catch anywhere. On the way in, the ball passes under the edge of the other skin: at least 5.5 high, sanded smooth.</p></div>
<p><b>The strips keep breaking?</b> They're weak until glued: handle them wet. Or glue a 12 mm rope along the same lines. We only tried a few balls on that in the simulation.</p>"""))
    P3.append(("", f"""{step(9, "Drop it into the road and test it")}<div class="w4"><div>{pic("drop", 92, {"notch": (-19, 12), "F": (-15, 20)}, {"notch": "the notch", "F": "F"})}</div><div>
{li("Push the two boxes together, end to end, on a flat floor.", "Lower the loop into the notch, <b>way in on the left</b> as you putt.", "<b>It must be level with the road.</b> Too low: slide card under the base. Too high: sand the base underneath.", "Four 4 × 30 screws down through the tongues into the F pieces: 3 in from the front and back edges, at 3 and 8 from the middle. It's tight: use a short hand screwdriver.", "Tape the two funnel boards in place (step 10).", "<b>Now putt 20 balls,</b> firm and straight, from a spot 30 from the tee end and <b>6 left of the middle</b>. Do it before any paint.", tag="ol")}
<p><b>15 of 20 round is a pass.</b> Don't count balls that hit the funnel.</p></div></div>
<table><tr><th>What happens</th><th>Why</th><th>Do this</th></tr>
<tr><td>Climbs part way and rolls back</td><td>Too soft, or a step at the way in</td><td>Hit harder. If firm putts do it too, run a fingernail over the join and sand or fill it</td></tr>
<tr><td>Falls off the top</td><td>Slows at the join up there, or the drum is out of round</td><td>Sand the join. Push the skin out against the circle and glue a scrap block behind it</td></tr>
<tr><td>Climbs over the fence</td><td>The fence is too low there, or loose</td><td>Glue on a fifth strip</td></tr>
<tr><td>Hits something on the way in</td><td>The other skin's edge, or the fence's end</td><td>Sand the edge round. Trim the skin until there's 5.5 of height</td></tr>
<tr><td>Comes out, but bounces back in</td><td>Taxi 1 is too hard</td><td>Thicker felt on taxi 1's tee side</td></tr></table>
<div class="box warn" style="margin-top:4mm"><p><b>Fewer than 10 of 20 after an evening's fixing?</b> Use the printed loop. It drops into the same notch.</p></div>"""))
    P3.append(("", f"""{step(10, "Fit the rest of the street")}{pic("street", 172, {"loop": (0, -7), "L3": (-10, -8), "L3 ": (-3, 12), "taxi 1": (0, 12), "taxi 2": (-4, -9), "foam": (6, 10)})}
{road_plan()}<p class="cap">From above. The ball goes in 6 left of the middle and comes out about 6 right of it, into taxi 1.</p>
<table><tr><th>What</th><th>From the tee end</th><th>Across</th><th>How</th></tr>
<tr><td><b>Tee</b></td><td>30</td><td><b>6 left of the middle</b></td><td>Painted spot, straight in front of the way in</td></tr>
<tr><td><b>Funnel boards L3</b></td><td>105 at the rails, 149 at the loop</td><td>ending at the loop's two walls of the way in, {cm(lane)} apart</td><td>Hold in place, mark both ends, trim. Screw up from under the deck, two each</td></tr>
<tr><td><b>Taxi 1</b></td><td>245</td><td>against the right rail</td><td>Felt on its tee side. Two screws from under the deck, 0.6 from one face, not into the glue line</td></tr>
<tr><td><b>Taxi 2</b></td><td>295</td><td>against the left rail</td><td>The same</td></tr>
<tr><td><b>Foam</b></td><td>330, the end board</td><td>all along</td><td>Half a pool noodle, glued</td></tr>
<tr><td><b>Cup</b></td><td>312</td><td>17 right of the middle</td><td>Tape the tub under the hole, felt inside</td></tr></table>"""))
    sw = lambda c: f'<span class="chip" style="background:{c}"></span>'
    P3.append(("", f"""{step(11, "Paint, once it works")}<table><tr><th>What</th><th>Colour</th></tr>
<tr><td>The loop, inside and out</td><td>{sw("#cf3e43")}Talk Of The Town, NP AC 2070 A. Thin coats inside: thick paint makes ridges</td></tr>
<tr><td>The fence</td><td>{sw("#ffba00")}Deep Marigolds, NP AC 2054 A (a suggestion: players see where the ball goes)</td></tr>
<tr><td>The road, and the loop's two tongues</td><td>{sw("#636770")}Puritan Black, NP N 1982 D, with fine sand in the last coat. <b>No sand on the loop or its tongues</b></td></tr>
<tr><td>Two dashes before the loop</td><td>{sw("#fff")}White, 50 × 5, starting at 15 and 80 from the tee end. <b>Paint them 6 left of the middle,</b> pointing into the loop (the first sketch had them in the middle)</td></tr>
<tr><td>Side boards, end boards, funnel</td><td>{sw("#acb1b5")}Jumbo Elephant, NP N 3107 P</td></tr>
<tr><td>Taxis</td><td>{sw("#ffba00")}Deep Marigolds, with dark grey windows and wheels</td></tr></table>
{li("Prime the wood first. Sand lightly with 180 between coats.", "Finish the inside of the loop with clear satin varnish: smooth is fast.", "Test 10 balls again when it's dry. Paint can change the speed.")}
<h3>On the night</h3>{li("Carry it as three parts: two boxes and the loop. Take the loop's four screws out first.", "Join the boxes with a flat steel plate on each side, on the outside.", "Drop the loop in, check it's level with the road, put its four screws in.", "Putt five balls. Have a spare tube of superglue and the masking tape with you.", tag="ol")}
<div class="box"><h3>Rules for players</h3><p>One firm, straight putt. If the ball rolls back, play it again from where it stops. Nobody puts a hand in the loop while a ball is moving, and watchers stand clear of its two open sides.</p></div>
<h3>How sure are we?</h3><p>Sizes: checked by computer against the road, and no two parts clash. How the ball runs: simulated, with guessed friction and bounce. How far your plywood bends: <b>not known until you try the spare.</b> Nothing here has been built yet, so tell Claude what happens and the manual gets better.</p>"""))

    # ============================================================== hole 8
    P = []
    P.append(("cover", f"""<img src="{uri(os.path.join(folder, 'cover8.jpg'))}"><div class="in"><div class="tag">HOLE 8 · BUILDING MANUAL · NO 3D PRINTING</div><h1>Midnight Pinball, in wood</h1>
<p class="lead" style="margin-top:3mm">Eight bumpers, a ramp, four wedges and a skyline, all wood and all straight cuts. The frame is the carpenter's, unchanged.</p>
<div class="two"><div><h3>Do it in this order</h3>{li("<b>The frame</b> (page 6): two plain boxes. Prime the lane and give it a first coat straight away.", "<b>The parts</b> (pages 7 to 9): ramp, wedges, bumpers and sign. Three people can each take one.", "<b>Lay everything out loose and putt</b> (page 10) before you screw anything down.", "<b>Then paint, then fix</b> (page 11).")}</div>
<div class="box"><h3>What's different from the printed plan</h3><p>The bumpers have <b>eight flat sides</b> and are 9 across (they were round, 11 across). A ball comes off a flat side a little less predictably, which suits pinball.</p><p>The ramp is two straight slopes instead of a wave, still 5 high.</p></div></div></div>"""))
    P.append(("", f"""<h2>What to get</h2><div class="w4"><div><table><tr><th>Buy</th><th>How much</th></tr>
<tr><td><b>Timber post, 9 × 9</b>, planed, dry and straight<br>For the bumpers. Hole 4 needs one too, for its six pole blocks: one 1.8 m post does both. Cut hole 4's 45 off <b>first</b>, while it's still square</td><td>1.35 m at least</td></tr>
<tr><td><b>3 mm plywood, 122 × 244</b></td><td>the same sheet as hole 3's loop</td></tr>
<tr><td><b>12 mm plywood</b></td><td>none: the offcut of this hole's own second sheet</td></tr>
<tr><td><b>Wood glue</b></td><td>shared with hole 3</td></tr>
<tr><td><b>Screws</b> 4 × 40, for the frame and the wedges</td><td>about 125</td></tr>
<tr><td><b>Screws</b> 5 × 60, for the bumpers</td><td>16</td></tr>
<tr><td><b>Screws</b> 3.5 × 30 (ramp), 3.5 × 25 (sign), 3.5 × 20 (cleats)</td><td>16 + 6 + 4, and 2 washers</td></tr>
<tr><td>Small nails, 15 mm; double-sided tape; sandpaper; filler; thin card</td><td>1 pack of each</td></tr>
<tr><td>Primer, and the paints on page 11</td><td>see <i>docs/colours</i></td></tr>
<tr><td>A plastic tub about 12 across, 6 deep, and felt</td><td>1</td></tr>
<tr><td>2 flat steel plates, about 10 long, with 12 mm screws</td><td>2</td></tr></table></div>
<div><h3 style="margin-top:0">Tools</h3>{li("Hand saw or mitre saw", "Jigsaw, for the sign", "Drill: 2.5, 3 and 5 mm bits, a countersink bit", "Clamps, hammer, sander, plane or coarse sandpaper", "Spirit level")}
<h3>Ask the wood shop for</h3>{li("every straight cut on the next two pages", "the post's <b>four corners sawn off at 45°</b> along its whole length, before it's cut up", "then the post cut into <b>eight pieces of 15.8</b>")}
<h3>Time (a guess)</h3><p>Two people: 2 hours for the frame, 4 for the parts, an hour to try the layout, then paint.</p><h3>Stay safe</h3><p>Eye protection and a dust mask to saw and sand.</p></div></div>
<div class="box warn"><h3>No post to be found?</h3><p>We couldn't confirm any shop has one this week. Make each bumper as a square tube of 12 mm plywood: two boards 9 × 14.6, two boards 6.6 × 14.6 between them, and a 9 × 9 lid. Turn it so a corner faces the tee. The 9-wide boards fit in the rest of this hole's second sheet, the others in hole 3's. <b>They're hollow,</b> so fix them with 4 × 40 screws at 3.9 from the middle, into the walls. The leftover 110 mm pipe from hole 6 also works, but isn't wood.</p></div>"""))
    P.append(("", f"""<h2>Cut these</h2><p class="lead">Give this page to the wood shop. Orange is hole 8's, blue is hole 3's loop, grey is this hole's own frame. Sizes in cm, 4 mm left for the saw.</p>
<h3 style="margin-top:0">12 mm: the rest of this hole's second sheet</h3>{sheet(thick, own, "P", False)}
{cuts(kinds(W.CUT8, 12))}<p style="margin-top:3mm">Plus the timber post for the bumpers: corners off, then eight pieces of 15.8.</p>"""))
    P.append(("", f"""<h2>Cut these: the 3 mm sheet</h2><p class="lead">One sheet does both holes. Order it once.</p>{sheet(W.THIN, [], "P", True)}
{cuts(kinds(W.CUT8, 3))}<div class="box warn"><h3>The one thing they must get right</h3><p>The long side of <b>P8</b> goes <b>across</b> the sheet, as drawn. The grain you see on the sheet then runs along its short side, and it bends over the ramp easily. The same goes for hole 3's L5.</p></div>"""))
    P.append(("", f"""<h2>Shape these</h2><h3 style="margin-top:0">P1, ramp rib: three the same, 12 mm</h3>{rib_drawing()}
<p>Straight cuts only. Clamp all three together, saw the two slopes, then plane off the two top corners (dashed): 3.4 along each way. The thin skin then bends over without a crease.</p>
<h3>P9, skyline sign, 3 mm, as the player sees it</h3>{sign_drawing()}<p class="cap">Blue numbers above the roofs are heights. Red dashes: the two battens P7, behind, starting 29.4 and 51.9 from the left end.</p>
<div class="two"><div><h3>P4, P5, P6: a wedge, from above</h3>{wedge_drawing()}<p class="cap">P4 is 12.9 long, P5 is 11.7. Both 6.8 high.</p></div><div><h3>A bumper, end on</h3>{post_drawing()}<p class="cap">Mark 2.6 from every corner</p></div></div>"""))
    P.append(("", f"""{step(1, "Build the two boxes")}<p>Both are the carpenter's standard box. Stand the three cross pieces <b>E</b> on the floor, screw the side boards <b>C</b> to their ends, drop the deck in on top. Glue, and a 4 × 40 screw about every 20.</p>
{pic("pin1", 150, {"A": (0, 0), "C ": (0, 0), "E": (-4, 14), "E ": (0, 12), "E  ": (4, 16), "D": (0, 0)})}
<p class="cap">The first box, from the tee end. Near faces of the three E pieces, from the tee end: <b>0 · 59.4 · 118.8</b></p>
{li("The second box is the same with deck <b>B</b>. Turn it so the cup hole is near the far end.", "One end board <b>D</b> goes on each outer end. Leave the two inner ends open, and don't join the boxes: they travel apart.", "Sink every screw head on the decks, fill and sand. Balls roll on this.")}
<h3>Pieces, from the carpenter's hole 8 pages (nothing changes)</h3>{frame(8)}
<div class="box"><h3>Rolling on paint, not grass</h3><p>The ball rolls straight on the painted deck, so any bump shows. Where the two decks meet, a 1 mm step is fine and 3 mm isn't: put card under the lower box.</p></div>"""))
    P.append(("", f"""{step(2, "Build the ramp")}{pic("ramp", 146, {"P8": (0, 0), "P1": (-6, 9), "P1 ": (-5, -9), "P1  ": (9, 4), "P2": (-12, -6), "P2 ": (9, -8), "P3": (4, 10), "P3 ": (7, 9)})}
{li("Take <b>one</b> rib <b>P1</b>, the middle one. Fix all four blocks <b>P2</b> to it, under the flat top, two on each side: glue, and one 3.5 × 30 screw through the rib into each block's end. The two on the second side sit 1.6 further along, so you can reach the screws.", "Then add the two outer ribs the same way. It's 24 across, and stands flat on the table.", "Glue the skin <b>P8</b> on, its grain running across the ramp. Start at the middle, nail it down with small nails, and work outward. Weigh the two slopes down until it's dry.", "The skin runs 2 past the ribs at both ends. <b>Sand its last 3 from above to a feather edge,</b> until a ball rolls on without a click.", "Punch the nails in, fill and sand.", tag="ol")}
<div class="w4"><div>{pic("rampon", 100, {"P3": (-6, 11), "P3 ": (7, 9), "joint": (9, 8)}, {"joint": "where the boxes meet"})}</div><div><h3>So it lifts off</h3><p>Two cleats <b>P3</b> sit on the decks, just inside the ramp's right side. The ramp drops over them, and one screw through its side into each cleat holds it. Those two come out when the boxes are carried. <b>Fix the cleats in step 7,</b> after the layout is settled.</p></div></div>"""))
    P.append(("", f"""{step(3, "Build the four wedges")}<div class="w4"><div>{pic("wedge", 100, {"P6": (-13, -3), "P4": (12, 7), "P5": (-13, 7), "rail": (0, 0)}, {"rail": "rail"})}</div><div>
{li("Glue and screw <b>P4</b> across the end of <b>P5</b>, a square corner. Two 4 × 40 screws.", "Lid <b>P6</b> on top, its corner over theirs. Four screws, heads sunk.", "Sand the point round, so a ball can't chip it.", "<b>Later, in step 7:</b> two 4 × 40 screws from <b>outside</b>, through the side board into the lid's long edge, 23.9 above the floor.", tag="ol")}<p>The two boards stop about 1 short of the rail. That's right: a ball can't get in there.</p></div></div>
{step(4, "Make the eight bumpers")}<div class="w4"><div>{pic("post", 100, {"1": (-3, -8), "2": (-2, 10), "3": (0, 0)})}</div><div>
{li("The square post, 9 × 9.", "Four corners sawn off along the whole length, 2.6 from each corner: eight equal sides.", "Cut into eight pieces, 15.8 long. The bottom must be square, or it leans.", tag="ol")}<p>Sand the edges a little round. Keep them numbered 1 to 8.</p></div></div>"""))
    P.append(("", f"""{step(5, "Make the skyline sign")}<div class="w4"><div>{pic("sign", 112, {"P9": (9, -9), "P7": (-13, 9), "P7 ": (-12, 14), "D": (6, 9)}, {"D": "end board D"})}<p class="cap">Seen from behind, outside the hole</p></div><div>
{li("Saw the outline (page 5). Straight cuts: a jigsaw, or a fine hand saw.", "Glue the two battens <b>P7</b> upright on the back, behind the two tallest towers, level with the bottom edge.", "Hold it against the <b>outside</b> of the far end board, its bottom edge 20.5 above the floor: 6 of it is behind the board.", "Two 3.5 × 25 screws through each batten into the end board, and one with a washer near each end of the sign.", tag="ol")}</div></div>
<h3>Paint it before you fix it</h3>{li("Dark navy, or the rails' blue mixed with a little dark grey.", "Yellow windows: cut a hole 1.5 × 2 in a piece of card and dab through it.", "MIDNIGHT PINBALL in white, about 5 high, just above the end board. Cut-out letters or a stencil are quicker than a brush.", "It comes off with its six screws for the trip.")}
<div class="box"><h3>Why 3 mm is enough</h3><p>Nothing hits the sign: it's behind the end board. The battens stop it flapping.</p></div>"""))
    rows = "".join(f"<tr><td><b>{i + 1}</b></td><td>{c}</td><td>{cm(x)}</td><td>{cm(y)}</td></tr>" for i, ((x, y), c) in enumerate(zip(P8["bump"], P8["bump_col"])))
    P.append(("", f"""{step(6, "Lay it all out loose on the painted lane, and putt")}{pin_plan()}<p class="cap">From above, to scale. Dashed lines: the cross pieces under the decks.</p>
<div class="two"><div><table><tr><th>Bumper</th><th>Colour</th><th>From the tee end</th><th>From the left rail</th></tr>{rows}</table><p class="cap" style="text-align:left">In cm, to the bumper's middle, from the inside of the boards.</p></div>
<div><table><tr><th>Wedge, by the</th><th>From the tee end</th></tr>{"".join(f"<tr><td>{s} rail</td><td>{cm(x - 100)} to {cm(x + 100)}</td></tr>" for x, s in P8["wedge"])}
<tr><td><b>Ramp</b>, in the middle</td><td>90 to 150; 28 from each rail</td></tr><tr><td><b>Tee</b>, in the middle</td><td>20</td></tr></table>
<h3>Stick everything down with double-sided tape</h3>{li("20 balls each: soft down the middle, firm down the middle, left of the ramp, right of the ramp.", "Move whatever spoils the fun. That's the point of doing it now.")}</div></div>
<table><tr><th>What happens</th><th>Do this</th></tr>
<tr><td>A ball gets stuck between two things</td><td>Every gap must be over 6 wide, or shut</td></tr>
<tr><td>A straight putt always goes in</td><td>Move bumper 5 or 8 a little toward the middle line</td></tr>
<tr><td>Balls fly over the ramp</td><td>Fine if they land on the far slope. If they clear it, move the tee closer</td></tr>
<tr><td>Balls never stop, or drift to one side</td><td>Check with the spirit level: 2 in a metre is enough to roll a ball. Sand in the paint slows it</td></tr></table>"""))
    P.append(("", f"""{step(7, "Paint the parts, then screw everything down")}<table><tr><th>What</th><th>Colour</th></tr>
<tr><td>Side and end boards, ramp</td><td>{sw("#224b89")}Tremont Blue, NP PB 1519 A</td></tr>
<tr><td>The lane</td><td>{sw("#acb1b5")}Jumbo Elephant, NP N 3107 P, with fine sand in the last coat. Try it on an offcut first</td></tr>
<tr><td>Wedges</td><td>{sw("#ffba00")}Deep Marigolds, NP AC 2054 A</td></tr>
<tr><td>Bumpers</td><td>Two each of {sw("#cf3e43")}red (Talk Of The Town), {sw("#ffba00")}yellow, {sw("#224b89")}blue and {sw("#fff")}white. <b>All from tins you already need.</b> The orange, purple and light blue of the printed ones would be three more tins</td></tr></table>
<div class="w4" style="margin-top:4mm"><div>{pic("fix", 84, {"deck": (-2, 16), "screws": (17, 6)}, {"deck": "deck", "screws": "2 screws, 5 × 60"})}</div><div><h3>Fix the bumpers from underneath</h3>
{li("Draw round each bumper, then lift it off. <b>Leave its bottom bare,</b> and scrape the paint off inside the line, so the glue grips wood.", "Drill two 5 mm holes through the deck inside each outline, 2.2 either side of the middle.", "Tip the box on its side. Hold the bumper in place while someone drives two <b>5 × 60</b> screws up into it. Drill 3 mm into the bumper first, and glue it.", "If you moved one: keep its middle at least 4 from any cross piece, or the screws won't fit.", tag="ol")}</div></div>
<h3>The rest</h3><p><b>Cleats:</b> 103 to 113 and 127 to 137 from the tee end, 29.3 from the right rail, two 3.5 × 20 screws each. <b>Wedges:</b> from outside, step 3. <b>Cup:</b> tape the tub under the hole, felt inside.</p>"""))
    P.append(("", f"""<h2>On the night</h2>{li("Carry it as two boxes, with the ramp and the sign off.", "Push the boxes together. Card under the low corners until the spirit level is happy <b>both ways</b>.", "One flat steel plate on each side, on the outside. Then the ramp and its two screws, then the sign.", "Putt ten balls, and shake each bumper to check it's tight.", tag="ol")}
<h3>How to play it</h3><p>Putt from the tee, 20 from the end board. Go over the ramp or round either side. Every stroke counts, and hitting a bumper costs nothing. If the ball stops against one, play it from there.</p>
<div class="box"><h3>Watch out for</h3><p>Balls come back fast on paint, so players stand at the side, not in line with the lane. Nobody leans on the sign or steps on the deck.</p></div>
<h3>How sure are we?</h3><p>Sizes: checked by computer against the frame, and every piece fits its sheet. Where the bumpers go: a guess, so step 6 decides. How the ball runs on paint: an estimate. Nothing here has been built yet, so tell Claude what you change.</p>"""))
    colours = {3: ("#ffba00", "#1d2126", "#a36f00"), 8: ("#224b89", "#fff", "#224b89")}
    for h, name, pages in ((3, "Hole-3-Loop-in-wood", P3), (8, "Hole-8-Pinball-in-wood", P)):
        k, kt, c = colours[h]
        body = "".join(f'<section class="page {cls}">{txt}<div class="foot"><span>Hole {h} in wood · team manual · {issue}, 2026 · all sizes in cm</span><span>{i + 1}</span></div></section>' for i, (cls, txt) in enumerate(pages))
        doc = f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Hole {h} in wood</title><style>{CSS}:root{{--k:{k};--kt:{kt};--c:{c}}}</style>{body}</html>'
        with tempfile.TemporaryDirectory() as td:
            page = os.path.join(td, "m.html")
            open(page, "w", encoding="utf-8").write(doc)
            pdf = os.path.join(out, name + ".pdf")
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});"
                  f"await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);"
                  "const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((q,i)=>{const f=q.querySelector('.foot').getBoundingClientRect().top;let m=0;q.querySelectorAll(':scope>*:not(.foot)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));return [i+1,Math.round((f-m)/3.78)]}));"
                  "console.log('mm to spare on each page: '+over.map(o=>o.join(':')).join('  '));"
                  f"await p.pdf({{path:'{pdf}',preferCSSPageSize:true,printBackground:true}});await b.close();if(over.some(o=>o[1]<0)){{console.error('a page is too full');process.exit(3)}}}})()")
            r = subprocess.run(["node", "-"], input=js, text=True, capture_output=True)
            print(name, r.stdout.strip(), r.stderr.strip()[-600:])
