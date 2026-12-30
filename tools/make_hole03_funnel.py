#!/usr/bin/env python3
"""Hole 3's funnel on the standing tee box: the team's photo of 30 Dec, put right, and where each board goes, seen the way they see it. Two phone-sized pictures.

Usage:  python3 tools/make_hole03_funnel.py       needs what make_hole03_build.py needs, and scipy
Reads:  holes/03-loop/funnel-photo-30dec.jpg      (the photo from 480 down, so y here = the photo's y - 480)
Writes: holes/03-loop/funnel-1-swap.png, holes/03-loop/funnel-2-measure.png           if the loop is the original one: the boards swap sides
        holes/03-loop/mirrored-1-opening.png, holes/03-loop/mirrored-2-whole-hole.png    if the loop is printed mirrored: the boards stay

The box stands on its joint edge with the tee end up, so the player's LEFT is on the RIGHT of the picture. Sizes come from make_hole03_build.py.
"""
import base64, io, math, os, subprocess, sys, tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_hole03_build as B       # noqa: E402

G, JX, c = B.G, B.JX, B.c
HOLE = os.path.join(B.M.ROOT, "holes", "03-loop")
W0 = 1126
# ------------------------------------------------------------------ the photo: points read off it (px), and the camera worked out from them
FIT = [((-30, 0), (215, 1086)), ((30, 0), (882, 928)), ((-11.25, 0), (434, 1033)), ((11.25, 0), (690, 969)), ((-11.25, 26.4), (404, 749)), ((11.25, 26.4), (672, 700))]     # (across, before the joint) in cm
EDGES = [(-30, [(138, 720), (100, 540), (64, 360), (33, 210)]), (30, [(885, 520), (890, 100)])]           # the road's two long edges
NOW = {"L": [(43, 218), (404, 749)], "R": [(882, 117), (530, 720)]}                                    # where each board's ball side meets the road
UP = [(43, 218, 20, 243), (882, 117, 952, 120), (530, 720, 568, 783), (404, 749, 427, 842)]            # a point on the road, and the point 10 above it


def camera():
    from scipy.optimize import least_squares
    H = lambda q: np.append(q[:8], 1).reshape(3, 3)

    def to(h, X, Y):
        v = h @ np.array([X, Y, 1.0])
        return v[:2] / v[2]

    def off(q):
        h, r = H(q), []
        for (X, Y), p in FIT:
            r += list(to(h, X, Y) - p)
        for X, pts in EDGES:
            a, b = to(h, X, 0), to(h, X, 90)
            d = (b - a) / np.linalg.norm(b - a)
            r += [d[0] * (y - a[1]) - d[1] * (x - a[0]) for x, y in pts]
        return r
    A = []
    for (X, Y), (x, y) in FIT:
        A += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y, -x], [0, 0, 0, X, Y, 1, -y * X, -y * Y, -y]]
    A = np.array(A, float)
    s = np.abs(A).max(axis=0)
    q0 = np.linalg.svd(A / s)[2][-1] / s
    fit = least_squares(off, (q0 / q0[-1])[:8], x_scale=np.abs(q0 / q0[-1])[:8] + 1e-9, max_nfev=4000)
    h = H(fit.x)
    rows, rhs = [], []                                                        # the third direction, out from the road
    for x, y, u, v in UP:
        P = np.linalg.solve(h, [x, y, 1.0]); P /= P[2]
        w = h @ P
        rows += [[10, 0, -10 * u], [0, 10, -10 * v]]
        rhs += [u * w[2] - w[0], v * w[2] - w[1]]
    z = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
    return h, z, float(np.sqrt(np.mean(np.square(fit.fun))))


def px(cam, X, Y, Z=0.0):
    v = cam[0] @ np.array([X, Y, 1.0]) + Z * cam[1]
    return tuple(v[:2] / v[2])


def where(cam, x, y):
    v = np.linalg.solve(cam[0], [x, y, 1.0])
    return v[:2] / v[2]


def clean(im):
    """Paint the two boards out of the photo: the road's own colour, and the dark floor in the opening."""
    a = np.asarray(im).astype(float)
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    d.polygon([(36, 205), (6, 238), (6, 280), (410, 856), (436, 840), (404, 742), (60, 205)], fill=255)
    d.polygon([(878, 108), (972, 112), (968, 150), (590, 790), (560, 790), (522, 722)], fill=255)
    m = np.asarray(m.filter(ImageFilter.MaxFilter(5))) > 0
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    hole = np.zeros_like(m)
    q = Image.new("L", im.size, 0)
    ImageDraw.Draw(q).polygon([(404, 749), (672, 700), (690, 969), (434, 1033)], fill=255)
    hole = np.asarray(q) > 0
    q = Image.new("L", im.size, 0)
    ImageDraw.Draw(q).polygon([(0, 60), (893, 0), (886, 520), (882, 928), (215, 1086), (100, 540)], fill=255)
    road = (np.asarray(q) > 0) & ~hole
    f = lambda x, y: np.stack([np.ones_like(x), x, y, x * y, x * x, y * y], -1)
    X, Y = xx / 1000.0, yy / 1000.0
    ok = road & ~m & (np.random.default_rng(1).random(m.shape) < 0.05)
    k = np.linalg.lstsq(f(X[ok], Y[ok]), a[ok], rcond=None)[0]
    noise = np.random.default_rng(2).normal(0, 2.0, m.shape)[..., None]
    t = m & ~hole
    a[t] = (f(X, Y) @ k + noise)[t]
    a[m & hole] = (np.array([62, 52, 50]) + noise)[m & hole]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def side(p):
    """A corner of the plan (mm) as the photo sees it: across to the right, and before the joint (cm)."""
    return p[1] / 10, (JX - p[0]) / 10


def put(im, cam):
    """Draw both boards where they belong, and strip 9."""
    s = 3
    im = im.resize((im.width * s, im.height * s), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    P = lambda X, Y, Z=0.0: tuple(v * s for v in px(cam, X, Y, Z))
    d.polygon([P(-11.25, 23), P(11.25, 23), P(11.25, 26.4), P(-11.25, 26.4)], fill=(112, 113, 124), outline=(40, 42, 48))
    for q in B.boards():
        a, b, bo, ao = [side(v) for v in q]                                  # ball side: a (side board) to b (mouth); back: bo, ao
        d.polygon([P(*a), P(*b), P(*b, 10), P(*a, 10)], fill=(232, 228, 218), outline=(120, 110, 95))
        d.polygon([P(*b), P(*bo), P(*bo, 10), P(*b, 10)], fill=(196, 188, 172), outline=(120, 110, 95))
        d.polygon([P(*v, 10) for v in (a, b, bo, ao)], fill=(226, 190, 140), outline=(120, 90, 50))
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)


def uri(im, q=88):
    b = io.BytesIO()
    im.save(b, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def marked(im, marks, arrow, good, H=1130):
    """A photo with big labels on it."""
    col = "#17803d" if good else "#c4161c"
    out = f'<svg viewBox="0 0 {W0} {H}" style="width:100%;display:block"><image href="{uri(im)}" width="{W0}" height="{im.height}"/>'
    (x0, y0), (x1, y1) = arrow
    out += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#fff" stroke-width="26"/><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="16"/>'
    u = np.array([x1 - x0, y1 - y0], float); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]); t = np.array([x1, y1]) + u * 44
    out += f'<polygon points="{" ".join("%.0f,%.0f" % tuple(v) for v in (t, np.array([x1, y1]) + n * 38, np.array([x1, y1]) - n * 38))}" fill="{col}" stroke="#fff" stroke-width="6"/>'
    for x, y, s, size, c_ in marks:
        w = len(s) * size * 0.68 + 30
        out += f'<rect x="{x - w / 2:.0f}" y="{y - size * 0.72:.0f}" width="{w:.0f}" height="{size * 1.44:.0f}" rx="12" fill="{c_}"/><text x="{x}" y="{y + size * 0.35:.0f}" font-size="{size}" font-weight="800" fill="#fff" text-anchor="middle">{s}</text>'
    return out + "</svg>"


# ------------------------------------------------------------------ the drawing, turned the way the box stands
def drawing():
    d = G.Dr(-392, -112, 392, 806, 7.2)
    d.rect(-300, 0, 600, 770, fill="#d3d6da", w=0)
    for x in (-312, 300):
        d.rect(x, 0, 12, 770, fill="#8f959c", w=0.3)
    d.rect(-135, 0, 270, 264, fill="#fff", w=0.4)
    d.rect(-134, 0, 268, 229, fill=B.PDF_RED, line="#b3261e", w=0.4)
    d.rect(10, 0, 110, 229, fill="#fbe9ea", line="#b3261e", w=0.3)
    d.rect(-135, 230, 270, 34, fill="#8d9299", w=0.35)
    d.text(-70, 247, "strip 9", 3.4, True, col="#fff")
    d.poly([(0, 0), (0, 770)], line="#5a6067", w=0.3, dash="1.6 1.4", close=False)
    d.text(0, 610, "middle of the road", 3.1, turn=-90, col="#5a6067", dx=-2.6)
    for q, n, name in zip(B.boards(), ("5", "6"), ("SHORT", "LONG")):
        p = [(v[1], JX - v[0]) for v in q]
        d.poly(p, fill="#f6b23c", w=0.5)
        x = 166 if n == "5" else -118
        d.text(x, 580, name, 4.8, True), d.text(x, 545, c(B.BY[int(n)][3]) + " long", 3.6)
    y = 306
    for x in (B.MOUTH[1], B.MOUTH[0]):
        d.poly([(x, 242), (x, y + 34)], line="#c4161c", w=0.35, dash="1 1", close=False)
    d.poly([(65, 690), (65, 120)], line="#1b5fa8", w=1.0, close=False)
    d.poly([(48, 128), (82, 128), (65, 84)], fill="#1b5fa8", line="#1b5fa8", w=0.2)
    d.circle(65, 700, 24, w=0.5)
    m1, m2 = B.MOUTH[1], B.MOUTH[0]
    d.dim(-300, y + 22, m1, y + 22, c(300 + m1), off=0.01, size=5)
    d.dim(m1, y - 22, m2, y - 22, c(m2 - m1), off=0.01, size=5, col="#c4161c")
    d.dim(m2, y + 22, 300, y + 22, c(300 - m2), off=0.01, size=5)
    d.dim(-312, 0, -312, B.JX - B.N.FUNNEL_X, "67", off=5, size=5)
    d.dim(312, B.JX - B.N.FUNNEL_X, 312, 0, "67", off=5, size=5)
    d.dim(-162, 0, -162, 240, "24", off=0.01, size=5)
    d.dim(-300, 30, -135, 30, "16.5", off=0.01, size=4.4), d.dim(135, 30, 300, 30, "16.5", off=0.01, size=4.4)
    d.dim(-135, 0, 135, 0, "27", off=-4.4, size=5)
    d.dim(162, 0, 162, 230, "23", off=0.01, size=5)
    d.text(-64, 130, "LOOP", 5, True, col="#7a1c1c"), d.text(-64, 98, "sits here", 3.6, col="#7a1c1c")
    d.text(94, 190, "in", 4.2, True, col="#7a1c1c")
    d.text(0, 788, "TEE END, ball comes from here", 4.2, True, col="#1b5fa8")
    d.text(0, -88, "this edge meets the other box", 4.2, True)
    return d.svg()


def saw(im, cam, mid):
    """The photo with the mirrored loop's opening on it: its way in lines up with the middle of the gap the boards leave."""
    s, a, b = 3, mid - 7, mid + 20                                             # the way in is 6.5 from the base's middle, and the opening is 27 wide
    big = im.resize((im.width * s, im.height * s), Image.LANCZOS).convert("RGBA")
    o = Image.new("RGBA", big.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    P = lambda X, Y: tuple(v * s for v in px(cam, X, Y))
    q = lambda x0, x1, y0, y1: [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
    d.polygon(q(a, b, 0, 23), fill=(233, 150, 155, 235))
    d.polygon(q(mid - 5.5, mid + 5.5, 0, 23), fill=(252, 236, 237, 255))
    d.polygon(q(-11.25, 11.25, 23, 26.4), fill=(98, 102, 112, 255))
    for v in (q(a, b, 0, 23), q(-11.25, 11.25, 23, 26.4)):
        d.line(v + v[:1], fill=(196, 22, 28, 255), width=5 * s)
    big = Image.alpha_composite(big, o)
    boards = Image.new("L", im.size, 0)                                        # the boards stand in front of what's drawn on the road
    m = ImageDraw.Draw(boards)
    m.polygon([(43, 218), (404, 749), (427, 842), (413, 850), (14, 262), (14, 243)], fill=255), m.polygon([(882, 117), (955, 120), (962, 130), (580, 784), (566, 781), (530, 720)], fill=255)
    out = big.convert("RGB").resize(im.size, Image.LANCZOS)
    out.paste(im, (0, 0), boards)
    return out


def whole_hole():
    """The mirrored hole from above, the way the player sees it: tee at the bottom."""
    d = G.Dr(-1130, -150, 1130, 3440, 21.0)
    for x in (-312, 300):
        d.rect(x, -12, 12, 3324, fill="#8f959c", w=0.25)
    d.rect(-300, 0, 600, 3300, fill="#d3d6da", w=0.25)
    for y in (-12, 3300):
        d.rect(-312, y, 624, 12, fill="#8f959c", w=0.25)
    d.rect(-134, 1491, 268, 458, fill=B.PDF_RED, line="#b3261e", w=0.35)
    d.rect(10, 1491, 110, 229, fill="#fbe9ea", line="#b3261e", w=0.25), d.rect(-120, 1720, 110, 229, fill="#fbe9ea", line="#b3261e", w=0.25)
    d.poly([(-312, 1720), (312, 1720)], line="#1d2126", w=0.35, dash="1.6 1.2", close=False)
    for q in B.boards():
        d.poly([(v[1], v[0]) for v in q], fill="#f6b23c", w=0.4)
    for x, y in B.M.TAXIS:
        d.rect(y, x, 300, 24, fill="#f6c510", w=0.4)
    d.circle(-170, 3120, 60, fill="#22262b", w=0.4)
    line = lambda pts: d.poly(pts, line="#1b5fa8", w=0.9, close=False)
    line([(65, 330), (65, 1700)]), line([(-65, 1740), (-65, 2150)])
    for x, y in ((65, 1700), (-65, 2150)):
        d.poly([(x - 26, y - 50), (x + 26, y - 50), (x, y + 10)], fill="#1b5fa8", line="#1b5fa8", w=0.2)
    d.circle(60, 300, 30, w=0.45)

    def tag(right, y, head, *more):
        x, at = (350, "start") if right else (-350, "end")
        d.text(x, y, head, 4.6, True, at=at)
        for i, t in enumerate(more):
            d.text(x, y - 18 - 84 * (i + 1), t, 3.6, at=at)
    tag(True, 360, "Tee", "6 RIGHT of middle", "30 from this end")
    tag(True, 1330, "Your funnel", "stays as it is")
    tag(True, 1660, "Loop", "in on the RIGHT"), tag(False, 1950, "Loop", "out on the LEFT")
    tag(False, 2560, "Taxi 1", "touches LEFT side", "245 from tee end", "felt on this face")
    tag(True, 3060, "Taxi 2", "touches RIGHT side", "295 from tee end")
    tag(False, 3240, "Cup hole", "12 across, middle is", "18 from far end,", "13 from LEFT side")
    d.text(0, -90, "you stand here", 4.2, True, col="#1b5fa8"), d.text(0, 3385, "far end", 4.2, True, col="#1b5fa8")
    return d.svg()


CSS = """*{box-sizing:border-box;margin:0}body{width:1080px;font:30px/1.32 Inter;color:#1d2126;background:#fff;padding:34px}
h1{font:800 54px/1.08 "Inter Display",Inter;margin-bottom:12px}h2{font:800 34px/1.15 Inter;margin:0 0 8px}.two{display:flex;gap:20px}.two>div{flex:1}
.bad{color:#c4161c}.good{color:#17803d}.st{display:flex;gap:16px;margin-top:13px}.st b.n{font:800 40px/1 Inter;width:36px;flex:none}svg text{font-family:Inter}.draw svg{width:100%;height:auto;display:block}
.note{color:#5a6067;font-size:25px;margin-top:12px}"""


def shoot(jobs):
    with tempfile.TemporaryDirectory() as td:
        js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:800}});"
        for i, (html, out) in enumerate(jobs):
            f = os.path.join(td, f"{i}.html")
            open(f, "w", encoding="utf-8").write(f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}</style>{html}')
            js += f"await p.goto('file://{f}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:{out!r},fullPage:true}});"
        subprocess.run(["node", "-"], input=js + "await b.close()})()", text=True, check=True)


def steps(*s):
    return "".join(f'<div class="st"><b class="n">{i + 1}</b><p>{t}</p></div>' for i, t in enumerate(s))


def main():
    photo = Image.open(os.path.join(HOLE, "funnel-photo-30dec.jpg")).convert("RGB")
    h, z, rms = camera()
    cam = (h, z)
    now = {k: [where(cam, *p) for p in v] for k, v in NOW.items()}
    gap = now["R"][1][0] - now["L"][1][0]
    print(f"photo fit {rms:.1f} px. Now: gap {gap:.1f}, from {now['L'][1][0]:.1f} to {now['R'][1][0]:.1f} across; ends {now['L'][1][1]:.1f} and {now['R'][1][1]:.1f}, tops {now['L'][0][1]:.1f} and {now['R'][0][1]:.1f} before the joint")
    done = put(clean(photo), cam)
    red, green, blue = "#c4161c", "#17803d", "#1b5fa8"
    mid = [px(cam, (now["L"][1][0] + now["R"][1][0]) / 2, y) for y in (58, 33)]
    ok = [px(cam, 6.5, y) for y in (58, 33)]
    one = f"""<h1>Swap the two boards</h1><p style="margin-bottom:16px">The gap is about the right size, but it's on the <b>wrong side.</b> The loop's way in is on the <b>player's left.</b> With the box standing like this, that's the <b>right</b> side of your photo.</p>
<div class="two"><div><h2 class="bad">✗ Now</h2>{marked(photo, [(200, 330, "SHORT", 44, red), (790, 330, "LONG", 44, red), (470, 60, "tee end", 40, blue)], mid, False)}</div>
<div><h2 class="good">✓ Like this</h2>{marked(done, [(170, 330, "LONG", 44, green), (850, 330, "SHORT", 44, green), (470, 60, "tee end", 40, blue)], ok, True)}</div></div>
<p class="note">Right: your photo with the boards drawn in where they belong. The arrow is the ball.</p>
<p style="margin-top:14px"><b>Quick check:</b> stand at the tee end and look towards the loop. The gap must be on <b>your left.</b></p>"""
    two = f"""<h1>Where each board goes</h1><p style="margin-bottom:6px">Box standing as in your photo. All in cm.</p><div class="draw">{drawing()}</div>
{steps("<b>Check it's the tee box:</b> the longer one, about 173. The other is about 159.",
       "<b>Boards off. Make room for the loop:</b> saw about 2 off each side of the opening until it's <b>27 wide</b> (in your photo it's still about 23). Strip 9 goes across its top, so <b>23</b> stays open below it.",
       "<b>Swap the boards and turn each upside down:</b> the edge that sticks out now goes onto the road. The slanted end then lies flat on the side board.",
       "<b>Top ends 67 up</b> from the bottom edge. <b>Bottom ends 24 up,</b> standing on strip 9.",
       "<b>Gap 10.6:</b> cut a card that wide and set it between the ends. From your photo's left side board: 31.2, then the gap, then 18.2.",
       "<b>Tape only.</b> Fix them after the loop is in and 20 balls have gone through.")}"""
    mid = (now["L"][1][0] + now["R"][1][0]) / 2
    left = 30 + mid                                                            # the gap's middle, from the photo's left side board
    cut = saw(photo, cam, mid)
    lab = lambda X, Y, s, size, col: (*px(cam, X, Y), s, size, col)
    three = f"""<h1>Mirrored loop: your boards stay</h1><p style="margin-bottom:14px">On this box, only the opening changes. The loop's way in (pale) must line up with the gap between your boards.</p>
<div>{marked(cut, [(470, 60, "tee end", 40, blue), lab((mid - 37) / 2, 7, f"{left - 7:.0f}", 40, red), lab((mid + 50) / 2, 7, f"{40 - left:.0f}", 40, red), lab(mid + 13, 3.2, "27 wide", 36, red), lab(mid + 13, 11, "23 deep", 36, red), lab(4.6, 24.6, "strip 9", 26, "#3a3f47")], [px(cam, mid, y) for y in (52, 14)], True)}</div>
{steps(f"<b>Measure from the left side board to the middle of the gap.</b> From the photo it's about {left:.0f}. Call it M.",
       f"<b>Draw the new opening along the bottom edge:</b> it starts at <b>M − 7</b> (about {left - 7:.0f}) and ends at <b>M + 20</b> (about {left + 20:.0f}). That's 27 wide.",
       "<b>Saw it 23 deep,</b> measured up from the bottom edge. Only the road board, 1.2 thick. Leave the part above 23 as it is.",
       "<b>Fill what's left at the top</b> with strip 9, cut to fit (about 22.5 × 3.5), level with the road. The ball rolls over it.",
       "<b>Other box:</b> push the boxes together, carry both lines across the joint, and saw 23 deep there too. Fill the rest the same way.",
       "<b>Check with the real loop in:</b> a ruler along each wall of its way in must not touch a board's end. Each board stays a little inside.")}
<p class="note">Sizes read off your photo can be half a cm out: trust your tape measure.</p>"""
    four = f"""<h1>Mirrored: where everything goes</h1><p style="margin-bottom:6px">Seen from the tee, looking down the hole. All in cm.</p><div class="draw">{whole_hole()}</div>"""
    shoot([(three, os.path.join(HOLE, "mirrored-1-opening.png")), (four, os.path.join(HOLE, "mirrored-2-whole-hole.png")), (one, os.path.join(HOLE, "funnel-1-swap.png")), (two, os.path.join(HOLE, "funnel-2-measure.png"))])


if __name__ == "__main__":
    main()
