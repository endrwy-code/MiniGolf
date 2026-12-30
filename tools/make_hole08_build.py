#!/usr/bin/env python3
"""Hole 8's build sheet at its new length, 360: where every piece goes, joining the three boxes, testing and fixing. 2 pages, in cm, for the team.

Usage:  python3 tools/make_hole08_build.py        needs manifold3d (tools/requirements-3d.txt), node, Playwright's Chromium and pdftoppm
Writes: holes/08-midnight-pinball/MiniGolf-Pinball-360.pdf, and layout.png (its first page as a picture)

Positions come from wood_parts.py (P8L), the cylinders' size from make_hole08_print.py. check() fails if any gap could trap a ball,
or if something stands on a joint or the cup.
"""
import base64, math, os, subprocess, sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_hole08_print as C       # noqa: E402
import make_new_wood as N           # noqa: E402
import paint                        # noqa: E402
import wood_parts as W              # noqa: E402

G, M, P = N.G, N.M, W.P8L
FOLDER = os.path.join(M.ROOT, "holes", "08-midnight-pinball")
OUT = os.path.join(FOLDER, "MiniGolf-Pinball-360.pdf")
ISSUE = "30 Dec 2026"
LEN, WIDE, RAMP, RL, RW = P["length"], 800.0, P["ramp"], W.P8["ramp"][1], W.P8["ramp"][2]
TEE, CUP, CUP_R, JOINTS = (200.0, 400.0), (LEN - 200, 400.0), 60.0, (1200.0, 2400.0)
WL, WOUT = W.P8["wedge_l"], 100.0
COL = ["#%02x%02x%02x" % rgb for _, rgb in C.COLOURS] * 2                        # 1 to 4, then the same again for 5 to 8
NAME = ["red", "orange", "light blue", "purple"] * 2
BLUE, FLOOR, YEL = paint.PAINT["blue"][2], "#e3e5e7", paint.PAINT["yellow"][2]


def c(mm):
    return f"{mm / 10:.1f}".rstrip("0").rstrip(".")


def wedge(x, side):
    e, tip = (0.0, WOUT) if side == "left" else (WIDE, WIDE - WOUT)
    return [(x - WL / 2, e), (x + WL / 2, e), (x, tip)]


def seg(p, a, b):
    """Distance from a point to a line between two points."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def check():
    r, gaps = C.D / 2, []
    ramp = [(RAMP, 400 - RW / 2), (RAMP + RL, 400 - RW / 2), (RAMP + RL, 400 + RW / 2), (RAMP, 400 + RW / 2)]
    for i, p in enumerate(P["bump"], 1):
        gaps += [(min(p[1], WIDE - p[1]) - r, f"cylinder {i} to side board")]
        gaps += [(min(seg(p, *q) for q in zip(ramp, ramp[1:] + ramp[:1])) - r, f"cylinder {i} to ramp")]
        for x, s in P["wedge"]:
            w = wedge(x, s)
            gaps.append((min(seg(p, w[0], w[2]), seg(p, w[1], w[2])) - r, f"cylinder {i} to triangle {c(x)}"))
        assert math.dist(p, CUP) - r - CUP_R > 100, f"cylinder {i} crowds the cup"
        assert all(abs(p[0] - j) > r + 30 for j in JOINTS), f"cylinder {i} stands on a joint"
    gaps += [(math.dist(a, b) - C.D, f"cylinder {i} to {j}") for (i, a), (j, b) in combinations(enumerate(P["bump"], 1), 2)]
    gaps.append((400 - RW / 2, "ramp to side board"))
    least = min(gaps)
    assert least[0] > 90, f"too tight: {least}"
    assert all(RAMP > j + 100 or RAMP + RL < j - 100 for j in JOINTS), "the ramp is on a joint"
    clear = min(abs(p[1] - 400) - r for p in P["bump"])
    print(f"tightest gap {least[0]:.0f} mm ({least[1]}); the middle line passes every cylinder by {clear:.0f} mm, a ball needs {W.BALL / 2:.0f}")
    return least


def plan():
    """From above, tee at the bottom, so left on the page is the player's left."""
    k = 17.0
    d = G.Dr(-640, -80, 1470, LEN + 80, k)
    X = lambda along, across: (across, along)
    d.rect(-12, -12, WIDE + 24, LEN + 24, fill=BLUE, w=0.2)
    d.rect(0, 0, WIDE, LEN, fill=FLOOR, w=0.2)
    d.rect(0, JOINTS[0], WIDE, 1200, fill="#f4f5f6", w=0.2)
    for j in JOINTS:
        d.poly([(-12, j), (WIDE + 12, j)], line="#b3261e", w=0.45, dash="1.6 1", close=False)
        d.text(640, j, f"joint, {c(j)}", 2.7, col="#b3261e", dy=2.4)
    d.text(130, 2330, "new box", 2.9, True, col="#5a6067")
    d.poly([X(TEE[0], 400), X(RAMP, 400)], line="#8a9097", w=0.2, dash="1 1", close=False)
    d.poly([X(RAMP + RL, 400), X(CUP[0], 400)], line="#8a9097", w=0.2, dash="1 1", close=False)
    d.rect(400 - RW / 2, RAMP, RW, RL, fill=BLUE, w=0.3)
    d.text(400, RAMP + RL / 2, "ramp", 3.6, True, col="#fff")
    label = lambda along, left, s, col="#1d2126": (
        d.poly([(-12 if left else WIDE + 12, along), (-90 if left else WIDE + 90, along)], line="#9aa0a6", w=0.2, close=False),
        d.text(-110 if left else WIDE + 110, along, s, 3.1, True, at="end" if left else "start", col=col))
    for x, side in P["wedge"]:
        d.poly([X(*q) for q in wedge(x, side)], fill=YEL, w=0.3)
        label(x, side == "left", f"triangle: {c(x)} along")
    for i, (x, y) in enumerate(P["bump"]):
        d.circle(y, x, C.D / 2, fill=COL[i], w=0.3)
        d.text(y, x, str(i + 1), 3.8, True, col="#fff")
    d.circle(400, CUP[0], CUP_R, fill="#1d2126")
    d.text(400, CUP[0], "cup", 2.8, True, col="#fff")
    d.circle(400, TEE[0], W.BALL / 2, fill="#fff", w=0.3)
    d.text(400, TEE[0], "tee", 2.9, True, dy=3.4)
    label(CUP[0], True, f"cup: {c(CUP[0])} along")
    label(TEE[0], False, f"tee: {c(TEE[0])} along")
    label(RAMP + RL, True, f"ramp ends: {c(RAMP + RL)}")
    label(RAMP, True, f"ramp starts: {c(RAMP)}")
    d.dim(0, RAMP + 300, 400 - RW / 2, RAMP + 300, c(400 - RW / 2), off=0.01)
    d.dim(400 + RW / 2, RAMP + 300, WIDE, RAMP + 300, c(400 - RW / 2), off=0.01)
    return d.svg()


def table():
    rows = "".join(f'<tr><td class="k" style="background:{COL[i]};color:#fff">{i + 1}</td><td>{NAME[i]}</td><td class="n">{c(x)}</td><td class="n">{c(y)}</td></tr>' for i, (x, y) in enumerate(P["bump"]))
    return f'<table class="kit"><tr><th></th><th>Cylinder</th><th class="n">Along</th><th class="n">Across</th></tr>{rows}</table>'


CSS = """<style>
.kit{border-collapse:collapse;width:100%;font-size:10.8pt}.kit td,.kit th{border:.3mm solid #1d2126;padding:1mm 2mm;text-align:left;vertical-align:middle}
.kit .k{width:8mm;text-align:center;font-weight:800}.kit .n{text-align:right;font-weight:700}.kit th{background:#f0f1f2;font-weight:700}
.st{display:flex;gap:3mm;margin:0 0 2.4mm;align-items:flex-start}.st .n{font:800 17pt/1 Inter;min-width:8mm}.st p{margin:0;font-size:11.2pt;line-height:1.36}
.bx{border:.35mm solid #9aa0a6;border-radius:2mm;padding:2.5mm 3.5mm;font-size:10.8pt;line-height:1.38}.bx h3{margin:0 0 1mm}.bx p{margin:0 0 1.2mm}.bx p:last-child{margin:0}
.warn{border-color:#b3261e;background:#fdf0ef}
</style>"""


def steps(first, *items):
    return "".join(f'<div class="st"><b class="n">{first + i}</b><p>{s}</p></div>' for i, s in enumerate(items))


def pages(least):
    pic = base64.b64encode(open(os.path.join(M.ROOT, "docs", "colours", "hole-08.png"), "rb").read()).decode()
    one = f"""{CSS}{N.top("Hole 8", "Midnight Pinball, 360 long", "all in cm")}
<div style="display:flex;gap:4mm;align-items:flex-start"><div style="flex:none">{plan()}</div><div style="flex:1">
<h3 style="margin-top:0">Where the cylinders go</h3>{table()}
<p style="font-size:10.2pt;line-height:1.38;margin:2mm 0"><b>Along:</b> from the inside of the tee end.<br><b>Across:</b> from the side board on your <b>left</b>, standing at the tee and looking at the cup.<br>Both to the <b>middle</b> of the piece.</p>
<div class="bx"><p><b>Lane inside:</b> {c(LEN)} × {c(WIDE)}</p><p><b>Cylinder:</b> {c(C.D)} across, {c(C.H)} tall</p><p><b>Ramp:</b> {c(RL)} × {c(RW)}, {c(W.P8["rise"])} high, in the middle of the lane</p><p><b>Triangle:</b> {c(WL)} along the side, {c(WOUT)} out, {c(W.P8["wedge_h"])} high</p><p><b>Cup:</b> {c(2 * CUP_R)} across, in the middle</p></div>
<div class="bx warn" style="margin-top:3mm"><p><b>A starting guess, not play-tested.</b> Nothing is fixed until page 2 is done.</p><p>Moving a piece? The tightest gap here is {c(least[0])} (a ball is 4.3). Keep to that.</p></div></div></div>"""
    two = f"""{N.top("Hole 8", "join it, test it, fix it", "all in cm")}
<div style="text-align:center"><img src="data:image/png;base64,{pic}" style="width:128mm;border-radius:2mm"></div>
<h3>Join the three boxes</h3>{steps(1,
        "<b>Tape an old box before the new one is cut:</b> 80 inside, 26.5 high, floor 16.5 up. The new box must match what you measure, not this sheet.",
        "<b>Cut the painted joint with a knife,</b> undo what holds the two old boxes, pull them apart, slide the new box in. The box with the cup hole goes at the far end.",
        "<b>Get the floors level with each other:</b> card under the low corners. Slide a ruler over each joint: a lip over 0.2 stops a slow ball. Then a steel plate outside each joint, both sides, 4 in all, with <b>screws 1.2 or shorter.</b> Fill, sand, paint.",
        "<b>Stand it level.</b> Put a ball down in a few places: it must not roll off by itself. Fit the cup under the floor, not hung by its rim.")}
<h3>Test it with everything loose</h3>{steps(5,
        "<b>Mark the places from page 1 in pencil</b> and stand everything there. Cylinders not printed yet? Use cans.",
        "<b>20 balls, soft and firm:</b> over the ramp, then down each side. Look for a ball that sticks or flies out, a click at the ramp's ends, and a place where the putter doesn't fit. Move things, then draw round each one.")}
<h3>Fix it, last of all</h3>{steps(7,
        "<b>Cylinders:</b> sand the paint off to the wood inside each pencil ring, gel superglue under the foot, press for a minute. No screws: ignore the holes underneath. Push one to test it before doing the rest.",
        "<b>Ramp:</b> its two holding strips go on the floor just inside its sides, then a screw through the rib into each. <b>Triangles:</b> glue them down on sanded wood too.")}
<div class="bx" style="margin-top:1mm"><h3>If the cylinders aren't ready</h3><p>They take about 17 h on one printer: 4 plates of 4.3 h, one colour each. Instead: 15.8 lengths of 11 drainage pipe, about 130 in all, or full cans. Without them it's just a straight putt.</p></div>"""
    return [one, two]


def main():
    N.check()
    bad = N.write(pages(check()), f"hole 8, 360 long · {ISSUE} · cm", "Mini golf: hole 8, Midnight Pinball at 360", OUT)
    subprocess.run(["pdftoppm", "-r", "130", "-f", "1", "-l", "1", "-singlefile", "-png", OUT, os.path.join(FOLDER, "layout")], check=True, stderr=subprocess.DEVNULL)
    sys.exit(bad)


if __name__ == "__main__":
    main()
