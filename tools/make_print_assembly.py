#!/usr/bin/env python3
"""The team's guide to putting the 3D prints together and gluing them into the course: 7 pages, cm, one job a page.

Usage:  python3 tools/make_print_assembly.py      needs tools/requirements-3d.txt plus lxml and networkx (trimesh's 3MF reader), node, Playwright's Chromium
Writes: for-the-printer/MiniGolf-Print-Assembly.pdf

The pictures are drawn from the same solids as the print files (make_hole01/03/04/08_print.py); places come from make_hole04_people.py and wood_parts.py.
"""
import base64, io, math, os, sys

import manifold3d as mf
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_hole01_print as S1      # noqa: E402
import make_hole03_print as L3      # noqa: E402
import make_hole04_print as P4      # noqa: E402
import make_hole08_build as H8      # noqa: E402
import make_new_wood as N           # noqa: E402
import print_kit as pk              # noqa: E402
from make_hole04_build import B     # noqa: E402
from make_hole04_people import CAST # noqa: E402

G, M = N.G, N.M
OUT = os.path.join(pk.OUT, "MiniGolf-Print-Assembly.pdf")
ISSUE = "31 Dec 2026"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
WHITE, STEEL, INK = (250, 250, 250), (190, 195, 202), (29, 33, 38)


# ------------------------------------------------------------------ pictures
class Pic:
    """A render whose points can be labelled: at() says where a point of the model lands."""

    def __init__(self, objs, az, el, W, H, scale, centre):
        self.im = pk.render(objs, az, el, H=H, W=W, scale=scale, centre=centre)
        a, e = math.radians(az), math.radians(el)
        Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        self.M = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]]) @ Rz
        self.c, self.s, self.d = self.M @ np.asarray(centre, float), scale, ImageDraw.Draw(self.im)

    def at(self, p):
        q = self.M @ np.asarray(p, float)
        return self.im.width / 2 + (q[0] - self.c[0]) * self.s, self.im.height / 2 - (q[2] - self.c[2]) * self.s

    def tag(self, p, s, dx=0, dy=0, r=24, col=INK):
        """A numbered dot, dx dy pixels off the point it names."""
        x, y = self.at(p)
        X, Y = x + dx, y + dy
        if dx or dy:
            self.d.line((x, y, X, Y), fill=col, width=4)
            self.d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col)
        self.d.ellipse((X - r, Y - r, X + r, Y + r), fill=col, outline="white", width=3)
        self.d.text((X, Y), s, font=ImageFont.truetype(BOLD, int(r * 1.15)), fill="white", anchor="mm")

    def word(self, p, s, dx=0, dy=0, size=26, col=INK, anchor="mm"):
        x, y = self.at(p)
        if dx or dy:
            self.d.line((x, y, x + dx, y + dy), fill=col, width=3)
        self.d.text((x + dx + (8 if anchor == "lm" else -8 if anchor == "rm" else 0), y + dy), s, font=ImageFont.truetype(BOLD, size), fill=col, anchor=anchor)

    def arrow(self, p, q, col=(27, 95, 168), w=7):
        a, b = np.array(self.at(p)), np.array(self.at(q))
        u = (b - a) / np.linalg.norm(b - a)
        n = np.array([-u[1], u[0]])
        self.d.line((*a, *(b - u * 14)), fill=col, width=w)
        self.d.polygon([tuple(b), tuple(b - u * 24 + n * 13), tuple(b - u * 24 - n * 13)], fill=col)

    def turn(self, c, r, a0, a1, col=(27, 95, 168), w=8):
        """A curved arrow lying flat, from angle a0 to a1 (degrees, anticlockwise from above)."""
        P = [self.at((c[0] + r * math.cos(t), c[1] + r * math.sin(t), c[2])) for t in np.radians(np.linspace(a0, a1, 40))]
        self.d.line(P[:-3], fill=col, width=w, joint="curve")
        a, b = np.array(P[-5]), np.array(P[-1])
        u = (b - a) / np.linalg.norm(b - a)
        n = np.array([-u[1], u[0]])
        self.d.polygon([tuple(b + u * 8), tuple(b - u * 20 + n * 15), tuple(b - u * 20 - n * 15)], fill=col)

    def html(self, mm, cap=""):
        b = io.BytesIO()
        self.im.save(b, "PNG")
        return f'<figure style="margin:0;width:{mm}mm"><img src="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" style="width:{mm}mm;display:block">' + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>"


def ball(x, y, z=0):
    return mf.Manifold.sphere(21.35, 48).translate((x, y, z + 21.35)), WHITE


def file_pic(rel, mm, cap=""):
    b = base64.b64encode(open(os.path.join(M.ROOT, rel), "rb").read()).decode()
    return f'<figure style="margin:0;width:{mm}mm"><img src="data:image/png;base64,{b}" style="width:{mm}mm;display:block">' + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>"


CSS = H8.CSS + """<style>figcaption{font-size:9.6pt;color:#4a5262;margin-top:1mm;line-height:1.3}
.row2{display:flex;gap:5mm;align-items:flex-start}.st{margin-bottom:2mm}.st p{font-size:10.9pt;line-height:1.34}.st .n{font-size:15pt;min-width:7mm}
h3{margin:3mm 0 1.5mm}.kit{font-size:10.2pt}</style>"""
steps = H8.steps
box = lambda title, body, warn=False: f'<div class="bx{" warn" if warn else ""}"><h3>{title}</h3>{body}</div>'


# ------------------------------------------------------------------ hole 1
def statue_pics():
    b, (low, up, tip, (wx, wy, H)) = S1.base(), S1.statue()
    flame = S1.load(S1.ST.format("3-flame"))
    top = up.bounding_box()[5]
    hole = lambda cs: min((p for p in cs.to_polygons() if 10 < abs(mf.CrossSection([p[::-1]], mf.FillRule.NonZero).area() or mf.CrossSection([p]).area()) < 22), key=len).mean(0)
    flame = flame.translate((*(hole(up.slice(top - 3)) - hole(flame.slice(3))), top))
    t = tip.rotate((180, 0, 0))                                   # it's printed upside down: turn it back and find where it meets the tablet
    t = t.translate((0, 0, -t.bounding_box()[5]))
    under, face = up.slice(0.3), t.slice(-0.3)
    bb, fb = up.bounding_box(), face.bounds()
    spots = [(float((under ^ face.translate((dx, dy))).area()), dx, dy) for dx in range(-8, 9, 2) for dy in np.arange(bb[1] - fb[1], bb[4] - fb[3] + 1, 2)]
    best = max(spots)
    t = t.translate((best[1], best[2], 0))
    green, dark, gold = (112, 168, 150), (84, 136, 120), (240, 190, 60)
    BH = S1.BASE_H
    g1, g2, g3 = 75, 165, 215                                     # how far each piece is lifted
    objs = [(b, dark), (low.translate((0, 0, BH + g1)), green), (up.translate((0, 0, BH + H + g2)), green), (t.translate((0, 0, BH + H + g2 - 34)), (225, 130, 70)), (flame.translate((0, 0, BH + H + g3)), gold)]
    p = Pic(objs, 25, 12, 760, 1500, 1.62, (5, -10, 425))
    p.tag((78, 0, 30), "A", 70, 0)
    p.tag((70, -20, BH + g1 + 90), "B", 90, 0)
    p.tag((-50, -40, BH + H + g2 + 110), "C", -110, 0)
    p.tag((95, t.bounding_box()[1] + 10, BH + H + g2 - 40), "D", 60, 70)
    p.tag((-47, -67, BH + H + g3 + top + 22), "E", 110, 0)
    p.turn((*S1.FOOT_AT, BH + 42), 62, 200, 330)
    p.turn((wx, wy, BH + H + g2 - 48), 56, 200, 330)
    whole = [(b, dark), (low.translate((0, 0, BH)), green), (up.translate((0, 0, BH + H)), green), (t.translate((0, 0, BH + H)), green), (flame.translate((0, 0, BH + H)), gold), ball(-20, -125)]
    q = Pic(whole, 25, 12, 480, 1050, 1.52, (5, -10, 325))
    return p, q


def island():
    d = G.Dr(-640, -1080, 640, 640, 19.5)
    c = 300
    P = [(-600, -600 + c), (-600 + c, -600), (600 - c, -600), (600, -600 + c), (600, 600 - c), (600 - c, 600), (-600 + c, 600), (-600, 600 - c)]
    d.poly(P, fill="#cfe5c4")
    d.poly([(-300, -1040), (300, -1040), (300, -600), (-300, -600)], fill="#b9d8ab")
    d.text(0, -830, "ramp", 3.4, True)
    d.circle(0, 0, 81, fill="#f3e2c3", dash="1.2 .8")
    d.circle(0, 0, 80, fill="#54887a")
    d.text(0, 0, "her", 3, True, col="#fff")
    d.circle(0, 350, 60, fill="#1d2126")
    d.text(0, 350, "cup", 2.9, True, col="#fff")
    d.dim(110, 350, 110, 0, "35", off=0.01)
    d.dim(-600, 0, -80, 0, "52", off=0.01)
    d.poly([(0, -300), (0, -120)], line="#1b5fa8", w=.8, close=False)
    d.poly([(0, -120), (-26, -175), (26, -175)], fill="#1b5fa8", line="#1b5fa8")
    d.text(0, -345, "ball comes this way; she faces it", 2.9, True, col="#1b5fa8")
    return d.svg()


def page_statue():
    p, q = statue_pics()
    return f"""{N.top("Hole 1", "Statue of Liberty", "5 pieces, no screws")}
<div class="row2"><div style="flex:none">{p.html(66)}<table class="kit" style="margin-top:2mm;width:66mm">
<tr><td class="k">A</td><td>Base, 16 across, 7 high</td></tr><tr><td class="k">B</td><td>Lower half</td></tr><tr><td class="k">C</td><td>Upper half</td></tr><tr><td class="k">D</td><td>Corner of her tablet (orange here)</td></tr><tr><td class="k">E</td><td>Flame and its small pin</td></tr></table></div>
<div style="flex:1"><h3 style="margin-top:0">Put her together</h3>{steps(1,
    "<b>Clean up.</b> Break the supports off C. Scrape strings and blobs out of the sockets under B and C.",
    "<b>Try it dry first.</b> Hold B turned about 50° clockwise, drop it over the plug on A, then turn it <b>anticlockwise (seen from above)</b> until it stops hard. Same for C on B.",
    "<b>C goes on B three ways, but only one is right:</b> her robe's folds run straight across the joint. Wrong? Turn it back, lift, and try a third of a turn round. Then pencil a line across the joint.",
    "<b>Take it apart, glue, repeat.</b> A few drops of gel superglue on each plug, drop, twist to the line. You only have a few seconds.",
    "<b>D:</b> superglue its flat side under the cut corner of her tablet. <b>E:</b> pin in the torch, a drop of glue, flame on top.")}
<h3>Fix her on the island</h3><div class="row2"><div style="flex:none">{island()}</div><div style="width:32mm;font-size:10.2pt;line-height:1.33">Middle of the island: 60 from each edge. The cup's middle is 35 straight behind hers.<br><br>{q.html(29)}</div></div></div></div>
{steps(6,
    "<b>Draw round the base, then cut a circle of grass 16.2 across</b> out of the middle. Superglue doesn't hold on grass. Sand the wood.",
    "<b>Gel superglue all over the base's underside,</b> set it down with her face to the ramp, and press for a minute. Leave it an hour, then hit it with a few firm balls.",
    "<b>Put up the credit sign</b> (the licence needs it): “Statue model: ‘The Statue of Liberty’ by The Kracken (Printables), CC BY 4.0, adapted for printing.”")}
{box("Base not printed?", "<p>Stack wooden circles 16 across to about 7 high, glue and screw them together, paint, and superglue her hem on top (Claude's idea, not tried).</p>")}"""


# ------------------------------------------------------------------ hole 3
def loop_pics():
    e, mid = L3.P["phi"], (L3.P["phi"] + 180) / 2
    flip = lambda m: m.mirror((0, 1, 0))
    b, q1, q2, q3 = L3.base_half(), L3.arc(e, mid, ("plug", "socket")), L3.arc(mid, 180, ("plug", "plug")), L3.arc(mid, 180, ("plug", "socket"))
    t = L3.turned
    red, dark = (214, 69, 65), (165, 46, 45)
    # the half the ball meets first is the one whose lane carries it in: base half 1 (tee side), with quarters 4 and 3 going up behind it
    A = [("B", flip(b), (75, 0, -70), dark), ("1", flip(q1), (150, 0, 10), red), ("2", flip(q2), (75, 0, 110), dark),
         ("3", flip(t(q3)), (-75, 0, 110), red), ("4", flip(t(q1)), (-150, 0, 10), dark), ("B", flip(t(b)), (-75, 0, -70), red)]
    p = Pic([(m.translate(o), c) for _, m, o, c in A], 35, 16, 1000, 1000, 1.32, (0, 0, 225))
    for n, m, o, _ in A:
        bb = np.array(m.translate(o).bounding_box())
        mm = (bb[:3] + bb[3:]) / 2
        out = {"1": (215, 0, 160), "2": (110, 0, 385), "3": (-110, 0, 385), "4": (-215, 0, 160)}
        sx = 1 if o[0] > 0 else -1
        at = np.array(o) + {"1": np.array((195, 0, 160)), "4": np.array((-195, 0, 160)), "2": np.array((115, 0, 385)), "3": np.array((-115, 0, 385)), "B": np.array((sx * 190, sx * 60, 14))}[n]
        p.tag(at, n, r=26)
    Y = L3.Y0
    whole = [(m, c) for _, m, _, c in A] + [ball(-275, -Y)]
    q = Pic(whole, 55, 24, 860, 920, 1.36, (0, 0, 165))
    blue = (27, 95, 168)
    q.arrow((-390, -Y, 5), (-300, -Y, 15))
    q.word((-390, -Y, 5), "in on the RIGHT", 30, 18, size=30, col=blue, anchor="lm")
    return p, q


def page_loop():
    p, q = loop_pics()
    one = f"""{N.top("Hole 3", "the loop: click it together", "6 pieces, no tools")}
{box("Read first", "<p><b>On 30 Dec nothing of the loop was printed, and one printer needs about 26 h.</b> No loop tonight? Go to the box on the next page. Print only files with <b>MIRRORED</b> in the name: pieces of the old loop don't fit these.</p>", True)}
<div class="row2" style="margin-top:3mm"><div style="flex:none">{p.html(94, "Pulled apart. B: the two base halves, the same part. Colours only tell the pieces apart.")}</div><div style="flex:none">{q.html(84, "Together, seen from the tee end. It comes out behind, on the LEFT.")}</div></div>
{steps(1,
    "<b>Write its number on each piece as it comes off the printer.</b> The names are in the file. Quarters 1 and 4 are the same part. Quarter 2 has clips at <b>both</b> ends. The one left is quarter 3.",
    "<b>Clean every socket:</b> no strings, no blobs.",
    "<b>First side:</b> push quarter 1 straight down into one base half (B) until it <b>clicks,</b> then quarter 2 on top of it. Look twice before you push: a foot in the base never comes out again.",
    "<b>Second side:</b> quarter 4 into the other base half, then quarter 3 on top of it. Each ring joint is right when its barbs show in its little windows.",
    "<b>Join the sides:</b> both halves on a flat floor, push them together along the road. The base and the top click at the same time. No glue.",
    "<b>Fingertip along the whole track.</b> Joints dip a hair on purpose. Sand anything that sticks <b>up.</b>",
    "<b>Test it on the floor:</b> ball in on the <b>right,</b> out on the <b>left.</b> 10 soft, 10 firm, 10 hard. It should need a firm putt.")}
{box("Wrong ring joint?", "<p>Press the barbs in through the windows with a flat screwdriver and pull. The two feet in the base have no windows.</p>")}"""
    two = f"""{N.top("Hole 3", "the loop: set it in the road", "all in cm")}
<div class="row2"><div style="flex:none">{file_pic("holes/03-loop/mirrored-2-whole-hole.png", 88)}</div><div style="flex:1">{steps(8,
    "<b>The opening must be 27 across × 46 along,</b> half in each box, 23 each side of the joint. It was about 23 wide on 30 Dec: saw it wider. The loop's way in lines up with the gap between your two funnel boards.",
    "<b>Two stools under it,</b> 33 × 27 and 15.3 high, one each side of the joint. They carry the loop, not the road.",
    "<b>Set the loop in.</b> Lay a ruler from the road on to the loop, both ends. The loop must be <b>level with the road or a hair under, never above.</b> Low? Card underneath. High? Sand or plane the stool.",
    "<b>Fill the gap at each end</b> (about 3.7) with a strip of wood, level with the road.",
    "<b>20 balls from the tee,</b> which is 6 right of the middle. Move the funnel boards to the loop, not the loop to the boards.",
    "<b>Glue last,</b> where it will be played: sand the stool tops, gel superglue under the outer corners of the base, press for a minute. <b>No glue near the middle joint</b> (the clips are there) and none on the ring: superglue hardly holds PETG.")}</div></div>
<div style="margin-top:3mm">{box("No loop tonight", "<p><b>Close the road with a board, 1.2 thick, screwed to the stools and level with the road,</b> and play it as a putt through the funnel and past the taxis (Claude's idea, not confirmed).</p><p>Opening not sawn wider yet: leave it, and cut the board to the hole as it is (about 22.9 × 53.4, read off a photo: measure yours). Already sawn: 26.8 × 45.8, plus the two end strips. The felt then goes on taxi 2, on the side facing the tee.</p>")}</div>
<p style="font-size:9.6pt;color:#4a5262;margin-top:2mm">More detail: MiniGolf-Loop-and-Funnel.pdf. That one shows the loop before it was mirrored, so swap left and right in it.</p>"""
    return [one, two]


# ------------------------------------------------------------------ hole 4
COL4 = dict(R1=(224, 122, 63), R2=(78, 121, 167), R3=(176, 122, 161), W1=(89, 161, 79), D1=(222, 184, 50), S1=(225, 87, 89), S2=(90, 165, 160))
WHO = dict(R1="Rider, headphones", R2="Rider, woolly hat", R3="Rider, beret", W1="Walker with a case", D1="Stands in the doorway, bag", S1="Seated, book", S2="Seated, backpack")
HEX = lambda c: "#%02x%02x%02x" % c


def subway_pics():
    arm = {"R1": 1, "R2": -1, "R3": 1}
    for f, a in arm.items():                                      # the pole really is on that side in the layout
        cst = next(c_ for c_ in CAST if c_[0] == f)
        assert any(abs((cst[2] + cst[3]) / 2 - px) < 1.1 and abs((cst[4] + cst[5]) / 2 + a * 5 - py) < .1 for px, py in B["poles"]), f
    hats = {"R1": "headphones", "R2": "beanie", "R3": "beret"}
    fig = {f: P4.rider(f, hats[f], arm[f]) for f in arm}
    fig["W1"], fig["D1"] = P4.walker(), P4.doorway()
    seat = {"S1": P4.sitter("S1", "bun", False), "S2": P4.sitter("S2", "headphones", True)}
    cap = P4.pole_cap().rotate((180, 0, 0))
    grey = (110, 116, 124)
    floor = pk.box(-110, 110, -120, 160, -12, 0)
    r = fig["R1"]
    p = Pic([(floor - pk.cyl(0, 50, -20, 5, 21), (205, 208, 212)), (r, COL4["R1"]), (pk.cyl(0, 50, 120, 415, 20).translate((0, 0, 60)), STEEL), (cap.translate((0, 50, 545)), grey)], 60, 14, 520, 1000, 1.45, (0, 20, 265))
    p.arrow((0, 50, 172), (0, 50, 40))
    p.tag((0, 50, 420), "1", 75, 0)
    p.tag((0, 0, 20), "2", 130, 40)
    p.tag((0, 50, 540), "3", 75, 0)
    legs, body = seat["S1"]
    bench = pk.box(-150, 150, 0, 90, 0, 100)
    k = 24.0
    kx = P4.foot_of("S1")[0] / 2 - 25
    dow = [(pk.cyl(x, -26, 0, 39, 8).translate((0, 0, P4.SEAT_TOP + 8)), (200, 160, 95)) for x in (-kx, kx)]
    s = Pic([(pk.box(-150, 150, -120, 90, -12, 0), (205, 208, 212)), (bench, (58, 110, 180)), (legs, COL4["S1"]), (body.translate((0, 0, P4.SEAT_TOP + 85)), COL4["S1"])] + dow, 25, 18, 700, 860, 1.75, (0, 0, 165))
    s.tag((0, -70, 25), "4", -150, 30)
    s.tag((kx, -26, P4.SEAT_TOP + 28), "5", 130, 10)
    s.tag((20, 40, P4.SEAT_TOP + 85 + 60), "6", 130, 0)
    row = []
    for f in ("R1", "R2", "R3", "W1", "D1"):
        row.append((f, Pic([(fig[f], COL4[f])], 60, 12, 250, 480, 1.45, (0, 0, 150))))
    for f in ("S1", "S2"):
        a, b = seat[f]
        row.append((f, Pic([(a, COL4[f]), (b.translate((0, 0, P4.SEAT_TOP)), COL4[f])], 25, 14, 250, 480, 1.45, (0, 0, 150))))
    return p, s, row


def car():
    """The aisle from above, tee at the left. y in CAST is + to the player's left, which is up on the page here."""
    d = G.Dr(-150, -470, 3750, 470, 21.5)
    d.rect(-12, -312, 3624, 624, fill="#dfe2e5")
    for y in (-300, 210):
        for x0, x1 in P4.seat_runs():
            d.rect(x0 * 10, y, (x1 - x0) * 10, 90, fill="#a9c1e6", w=.2)
    d.rect(0, -210, 3600, 420, fill="#f4f5f6", w=.2)
    d.circle(220, 0, 21, fill="#fff"); d.text(220, -70, "tee", 3, True)
    d.circle(B["cup_x"] * 10, 0, 60, fill="#1d2126"); d.text(B["cup_x"] * 10, 0, "cup", 2.6, True, col="#fff")
    for f, _, x0, x1, y0, y1, _ in CAST:
        d.rect(x0 * 10, y0 * 10, (x1 - x0) * 10, (y1 - y0) * 10, fill=HEX(COL4[f]), w=.25)
    for px, py in B["poles"]:
        d.circle(px * 10, py * 10, 16, fill="#1d2126")
    for f, _, x0, x1, y0, y1, _ in CAST:
        up = y1 > 10 or f == "R3"
        x, y = (x0 + x1) * 5, 385 if up else -385
        d.poly([(x, y - (45 if up else -45)), (x, (y1 if up else y0) * 10)], line="#6a717a", w=.2, close=False)
        d.text(x, y, f, 3.6, True, col=HEX(tuple(int(v * .75) for v in COL4[f])))
    d.text(3000, 385, "player's LEFT", 2.9, col="#1b5fa8"); d.text(3000, -385, "player's RIGHT", 2.9, col="#1b5fa8")
    return d.svg()


def span(a, b):
    s = lambda v: f"{abs(v):g}"
    if a >= 0:
        return f"{s(a)} to {s(b)} left"
    if b <= 0:
        return f"{s(b)} to {s(a)} right"
    return f"{s(a)} right to {s(b)} left"


def page_subway():
    p, s, row = subway_pics()
    one = f"""{N.top("Hole 4", "passengers: put them together", "7 figures, 6 poles")}
<div class="row2"><div style="flex:none">{p.html(56)}</div><div style="flex:1"><h3 style="margin-top:0">The three who hold a pole (R1, R2, R3)</h3>{steps(1,
    "<b>Pole first.</b> Stand the rider next to the pole hole in the floor, slide the pole down <b>through the hand,</b> through the floor, on to its block. The hand has only 0.1 to spare, so a rider glued first may miss the hole.",
    "<b>Then the feet.</b> Pencil round the boots, lift, sand the paint off inside the line, gel superglue, set down, press for a minute.",
    "<b>Cap last:</b> a drop of glue inside, push it on.")}
<p style="font-size:10.4pt;line-height:1.35"><b>The other three poles</b> (165, 250 and 290 along): pole in its hole, slide the flat ring down to the floor, glue the ring, cap on top. Riders' poles get no ring: the boots cover it.</p>
{box("No poles yet?", "<p>Stand the riders loose and play-test. Don't glue them until their pole is through the hand. Pole holes in the floor weren't drilled when last reported (30 Dec).</p>", True)}</div></div>
<div class="row2" style="margin-top:3mm"><div style="flex:none">{s.html(72)}</div><div style="flex:1"><h3 style="margin-top:0">The two who sit (S1, S2)</h3>{steps(4,
    "<b>Legs</b> stand on the aisle floor with their flat back tight against the bench front.",
    "<b>Two pieces of 0.8 dowel, 3.9 long,</b> into the holes on top of the knees.",
    "<b>Body</b> on the dowels and on the seat. Try it dry, then superglue the knees and the seat. <b>No printed seat covers? Pack 0.4 of card under the body,</b> or it rocks.")}
<h3>The walker and the one in the doorway (W1, D1)</h3><p style="font-size:10.9pt;line-height:1.34">One piece each: sand, glue, press.</p>
<h3>Seat covers, if you printed them</h3><p style="font-size:10.4pt;line-height:1.35">Glue them flat on the painted bench, flush with its front edge: three on each 95 run, two on each 65, one half cover on each 17.5. Do this <b>before</b> S1 and S2.</p></div></div>
<p style="font-size:9.8pt;color:#4a5262;margin-top:2mm">Ignore the screw holes under the feet: the team glues everything.</p>"""
    order = sorted(CAST, key=lambda c_: c_[2])
    pole = {"R1": "75, middle", "R2": "110, 9 right", "R3": "200, 9 left"}
    rows = "".join(f'<tr><td class="k" style="background:{HEX(COL4[f])};color:#fff">{f}</td><td>{WHO[f]}</td><td class="n">{x0} to {x1}</td><td class="n">{span(y0, y1)}</td><td>{pole.get(f, "")}</td></tr>' for f, _, x0, x1, y0, y1, _ in order)
    figs = "".join(f'<div style="text-align:center">{q.html(24)}<b style="font-size:11pt">{f}</b></div>' for f, q in row)
    two = f"""{N.top("Hole 4", "passengers: where they stand", "all in cm")}
<div style="display:flex;justify-content:space-between">{figs}</div>
<div style="margin:3mm 0 1mm">{car()}</div>
<table class="kit"><tr><th></th><th>Who</th><th class="n">Along, from the tee end</th><th class="n">Across, from the middle</th><th>Their pole</th></tr>{rows}</table>
<p style="font-size:10.4pt;line-height:1.38;margin:2mm 0"><b>Along:</b> from the inside of the wall at the tee end. <b>Across:</b> from the middle line, left and right as you stand at the tee looking at the cup. The numbers are where the feet and bags start and end. All of them face the tee, except S1 and S2, who face the aisle.</p>
{steps(7,
    "<b>Stand everyone loose first,</b> then 20 balls, soft and firm. Cans for anyone still printing.",
    "<b>A ball sticks, or it's too hard? Move the figure, not the pole.</b> Leave a gap of <b>11 or more, or none at all.</b> Between 3 and 9 a ball jams.",
    "<b>Pencil round each foot, then glue</b> as on the page before. Push one hard to test it before you do the rest: they get knocked by putters.")}"""
    return [one, two]


# ------------------------------------------------------------------ hole 8, and the front page
def page_cylinders():
    cyl = pk.cyl(0, 0, 0, H8.C.H - 5, H8.C.D) + pk.cyl(0, 0, H8.C.H - 5.01, H8.C.H, H8.C.D, H8.C.D - 10)
    p = Pic([(cyl.translate((x, y, 0)), rgb) for (x, y), (_, rgb) in zip(((-150, 60), (0, 60), (150, 60), (300, 60)), H8.C.COLOURS)] + [ball(-30, -60)], 12, 22, 900, 420, 1.45, (75, 30, 70))
    return f"""{N.top("Hole 8", "eight pinball cylinders", "all in cm")}
<div style="display:flex;gap:4mm;align-items:flex-start"><div style="flex:none">{H8.plan()}</div><div style="flex:1">{p.html(54, "Two of each colour, one piece each: nothing to put together. 11 across, 15.8 tall.")}
<h3>Middle of each cylinder</h3>{H8.table()}<p style="font-size:10pt;line-height:1.36;margin:1.5mm 0"><b>Along:</b> from the inside of the tee end. <b>Across:</b> from the side board on your left, standing at the tee.</p>
{steps(1, "<b>Stand them loose</b> on the marks. 20 balls, soft and firm. Gaps stay 10 or more.",
        "<b>Pencil round each one.</b> Sand the paint off to the wood inside the ring.",
        "<b>Gel superglue under the foot,</b> press for a minute. Push the first one hard before you do the rest. No screws: ignore the holes.")}
{box("Not enough printed?", "<p>15.8 lengths of 11 drainage pipe, or full cans.</p>")}</div></div>"""


def front():
    rows = [("1", "Statue of Liberty", "5 pieces, twist and lock", "The island's wood, through a hole in the grass", "2"),
            ("3", "Loop", "6 pieces, click together", "The two stools under the road", "3 and 4"),
            ("4", "Subway passengers, pole caps and rings, seat covers", "S1 and S2 in two halves; the rest in one", "The aisle floor and the benches", "5 and 6"),
            ("8", "Pinball cylinders", "8, one piece each", "The painted lane", "7")]
    t = "".join(f'<tr><td class="k">{a}</td><td><b>{b_}</b></td><td>{c_}</td><td>{d_}</td><td class="n">{e_}</td></tr>' for a, b_, c_, d_, e_ in rows)
    return f"""{CSS}{N.top("3D prints", "put them together and stick them in", "sizes in cm")}
<p style="font-size:12pt;line-height:1.4;margin:0 0 3mm">One job a page. No screws anywhere: the joints twist or click, and superglue holds the prints to the wood.</p>
<table class="kit"><tr><th>Hole</th><th>What</th><th>Pieces</th><th>Glue it to</th><th class="n">Page</th></tr>{t}</table>
<h3 style="margin-top:6mm">Gluing any print down</h3>{steps(1,
    "<b>Put it together, stand it loose, play 20 balls.</b> Nothing gets glued until it plays well.",
    "<b>Pencil round it</b> and lift it off.",
    "<b>Sand the paint off to bare wood</b> inside the line. Glue on paint only holds as well as the paint does. Grass: cut it away, then sand. Wipe the dust off.",
    "<b>Sand the print's underside lightly</b> too, and wipe it.",
    "<b>Gel superglue in lines, about 2 apart,</b> with a ring near the edge. Set it down in one go and press for a full minute.",
    "<b>Wait an hour before anyone hits it,</b> longer if you can. Then push it hard sideways. It comes off? Sand deeper and use more glue.")}
<div class="row2" style="margin-top:5mm"><div style="flex:1">{box("Have ready", "<p>Gel superglue, several tubes</p><p>Coarse sandpaper and a block</p><p>Pencil, ruler, sharp knife, cloth</p><p>0.8 dowel, 4 pieces of 3.9 (hole 4)</p><p>Card, to pack under things that sit low</p>")}</div>
<div style="flex:1">{box("Careful", "<p>Gloves on, window open. Skin stuck? Warm soapy water, don't pull.</p><p>Keep superglue off grass, foamboard and the loop's clips.</p><p>PLA glues well. PETG (the loop's ring) hardly does.</p>", True)}</div></div>
<div style="margin-top:5mm">{box("Not in this guide", "<p><b>Hole 6's stands and wedges:</b> your pipes are already fixed, so you need them only if a pipe sags. They were made for screws: ask Claude before printing. <b>Hole 2's fillers:</b> not made; they wait for the real wheel sizes.</p>")}</div>
<p style="font-size:9.6pt;color:#4a5262;margin-top:4mm">Places on holes 4 and 8 are starting guesses, not play-tested. Nobody has tried the glue on your painted wood yet, so test one piece first.</p>"""


def main():
    N.check()
    H8.check()
    pages = [front(), page_statue(), *page_loop(), *page_subway(), page_cylinders()]
    sys.exit(N.write(pages, f"putting the 3D prints together · {ISSUE} · cm", "Mini golf: putting the 3D prints together", OUT))


if __name__ == "__main__":
    main()
