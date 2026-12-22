#!/usr/bin/env python3
"""Hole 4's printed parts: seven smooth passengers, the seat covers, and the poles' caps and flanges. No supports.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_hole04_print.py

Writes for-the-printer/hole-04-subway/: one 3MF per plate, preview.png and summary.json. Where each passenger stands
and how big their feet are comes from CAST in make_hole04_people.py (the gates were checked against those footprints);
the car's sizes come from B4 in make_hole04_build.py. mm here, cm there.

The passengers are made of smooth blobs melted together (a signed distance field), so there's nothing small, sharp or
bumpy: long winter coats, scarves, plain rounded hats (never pointed: a pointed hat over a long coat reads as a
hood). Legs are solid to the floor, so a ball can't stick between feet.
Axes for each figure: x along the car (they face the tee, -x), y across it, z up from the car's floor.
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import print_kit as pk  # noqa: E402
from make_hole04_build import B, seat_runs  # noqa: E402
from make_hole04_people import CAST  # noqa: E402

P = {
    "pole_d": B["pole_d"] * 10,        # 20 mm tube
    "hand_hole": 22.0,                 # the pole slides down through the hand
    "seat_z": B["seat_h"] * 10,        # 100: the plywood seat tops
    "cover": (306.0, 67.0),            # one seat cover: 4 seats. Four fit on a plate; 2 cm of painted seat shows behind them
    "cover_t": (1.2, 3.6),             # its thickness in the seat's dip and on the rims
    "cap": (20.4, 14.0, 27.0),         # pole cap: bore, depth of the bore, outside
    "flange": (20.8, 56.0, 3.0),       # pole flange: bore, outside, thickness (3 or less, bevelled)
    "pitch": 1.2,                      # sculpting grid
}
SEAT_TOP = P["seat_z"] + P["cover_t"][1] + 0.4      # 104: where a seated passenger's coat rests


# ------------------------------------------------------------------ smooth sculpting: every f(X, Y, Z) is a distance
def su(a, b, k):
    """Melt two shapes together over about k mm."""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def cap(X, Y, Z, a, b, ra, rb=None):
    """A rounded stick from a to b, thickness from ra to rb."""
    rb = ra if rb is None else rb
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1)
    return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2) - (ra + (rb - ra) * t)


def egg(X, Y, Z, c, r):
    k = np.sqrt(((X - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((Z - c[2]) / r[2]) ** 2)
    return (k - 1) * min(r)


def pillow(X, Y, Z, x0, x1, y0, y1, z0, z1, r):
    """A box with every edge rounded by r."""
    q = [np.abs(V - (a + b) / 2) - ((b - a) / 2 - r) for V, a, b in ((X, x0, x1), (Y, y0, y1), (Z, z0, z1))]
    out = np.sqrt(sum(np.maximum(v, 0) ** 2 for v in q))
    return out + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r


def ring(X, Y, Z, c, R, r):
    return np.sqrt((np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2) - R) ** 2 + (Z - c[2]) ** 2) - r


def coat(X, Y, Z, c, stations, n=2.4):
    """A soft body through (z, half-depth in x, half-width in y) stations, rounded over at the top."""
    z, hx, hy = (np.array(v, float) for v in zip(*stations))
    zz = np.clip(Z, z[0], z[-1])
    from scipy.interpolate import PchipInterpolator
    ax, ay = PchipInterpolator(z, hx)(zz), PchipInterpolator(z, hy)(zz)
    k = ((np.abs(X - c[0]) / ax) ** n + (np.abs(Y - c[1]) / ay) ** n) ** (1 / n)
    d = (k - 1) * np.minimum(ax, ay)
    return np.maximum(d, Z - z[-1])


def boots(X, Y, Z, x0, x1, y0, y1, n=2, tall=44, r=17, along="y"):
    """n chunky boots side by side that together fill the footprint exactly, melted into one block with soft grooves."""
    out = None
    for i in range(n):
        if along == "y":
            w = (y1 - y0) / n
            b = pillow(X, Y, Z, x0, x1, y0 + i * w, y0 + (i + 1) * w, -30, tall, r)
        else:
            w = (x1 - x0) / n
            b = pillow(X, Y, Z, x0 + i * w, x0 + (i + 1) * w, y0, y1, -30, tall, r)
        out = b if out is None else su(out, b, 5)
    return out


def head(X, Y, Z, c, hat, face=(-1, 0)):
    """A smooth head with a small nose, and a hat. c is the head's centre."""
    x, y, z = c
    d = egg(X, Y, Z, c, (22, 21, 25))
    d = su(d, egg(X, Y, Z, (x + 21 * face[0], y + 21 * face[1], z - 2), (6, 6, 6)), 5)
    if hat == "headphones":
        ax, ay = abs(face[1]), abs(face[0])                       # the ears are square to the way they face
        side, front = (X - x) * ax + (Y - y) * ay, (X - x) * ay + (Y - y) * ax
        band = np.sqrt((np.sqrt(side ** 2 + (Z - z - 1) ** 2) - 25) ** 2 + front ** 2) - 4.5
        d = su(d, np.maximum(band, z - 2 - Z), 2)
        for s in (1, -1):                                         # each cup grows up out of the scarf, so it doesn't start in the air
            d = su(d, cap(X, Y, Z, (x + 17 * s * ax, y + 17 * s * ay, z - 27), (x + 21 * s * ax, y + 21 * s * ay, z + 1), 5, 11), 2)
    elif hat == "beanie":
        d = su(d, egg(X, Y, Z, (x, y, z + 9), (25, 24, 25)), 2)
        d = su(d, egg(X, Y, Z, (x, y, z + 38), (9, 9, 9)), 4)
    elif hat == "bun":
        d = su(d, egg(X, Y, Z, (x - 3 * face[0], y - 3 * face[1], z + 5), (24, 23, 25)), 3)
        d = su(d, egg(X, Y, Z, (x - 8 * face[0], y - 8 * face[1], z + 33), (12, 12, 11)), 5)
    elif hat == "beret":
        d = su(d, egg(X, Y, Z, (x - 3 * face[0], y - 3 * face[1], z + 19), (27, 27, 13)), 5)
    return d


def stander(X, Y, Z, w, dpt, hat, pole=False, cx=0.0, cy=0.0, feet=True, arm=1):
    """A standing commuter in a long coat; w across the car (y), dpt along it (x). pole: a hand round a pole at y = cy + 50."""
    hw = w / 2
    d = coat(X, Y, Z, (cx, cy), [(0, dpt / 2 - 4, hw - 5), (60, dpt / 2 - 5, hw - 7), (110, 27, 30), (145, 23, 27), (180, 22, 31),
                                 (198, 18, 29), (212, 12, 16), (224, 9, 11)])
    if feet:
        d = su(d, boots(X, Y, Z, cx - dpt / 2, cx + dpt / 2, cy - hw, cy + hw), 7)
    d = su(d, ring(X, Y, Z, (cx, cy, 211), 14, 9.5), 4)            # scarf: also fills in under the chin
    d = su(d, cap(X, Y, Z, (cx - 20, cy + 8, 205), (cx - 17, cy + 12, 128), 8, 9), 4)       # its loose end, running back into the coat
    d = su(d, head(X, Y, Z, (cx, cy, 240), hat), 3)
    # hands in pockets: each arm runs down into the coat, so nothing hangs in the air
    for s in (1, -1):
        if pole and s == arm:
            continue
        d = su(d, cap(X, Y, Z, (cx, cy + s * 27, 192), (cx - 4, cy + s * 34, 150), 10.5, 10), 7)
        d = su(d, cap(X, Y, Z, (cx - 4, cy + s * 34, 150), (cx - 16, cy + s * 22, 112), 10, 9), 7)
    if pole:
        yp = cy + arm * 50
        d = su(d, cap(X, Y, Z, (cx, cy + arm * 20, 140), (cx, cy + arm * 38, 184), 12, 11), 7)
        d = su(d, cap(X, Y, Z, (cx, cy + arm * 22, 190), (cx, cy + arm * 34, 188), 10.5, 11), 7)
        # the hand: a ring round the pole whose underside slants up from the arm at 45 deg, so each layer rests on the last
        out = arm * (Y - yp) + 17.5
        grip = np.maximum(np.sqrt((X - cx) ** 2 + (Y - yp) ** 2) - 17.5, np.maximum(Z - 224, (172 + out - Z) * 0.707))
        d = su(d, grip, 4)
    return d


def solid(f, lo, hi, foot):
    """The finished figure: cut flat at the floor, and kept inside its footprint (x0, x1, y0, y1) at ball height."""
    x0, x1, y0, y1 = foot

    def g(X, Y, Z):
        out = np.maximum(np.maximum(x0 - X, X - x1), np.maximum(y0 - Y, Y - y1)) - np.maximum(Z - 48, 0)
        return np.maximum(np.maximum(f(X, Y, Z), out), -Z)
    m = pk.from_sdf(g, lo, hi, P["pitch"], tol=0.05)
    m = m.trim_by_plane((0, 0, 1), 0.6).translate((0, 0, -0.6))
    return max(m.decompose(), key=lambda q: q.volume())


def screw_holes(m, spots, depth=24):
    for x, y in spots:
        m -= pk.cyl(x, y, -1, depth, pk.SCREW_D)
    return m


# ------------------------------------------------------------------ the cast
def foot_of(fid):
    c = next(c for c in CAST if c[0] == fid)
    return (c[3] - c[2]) * 10, (c[5] - c[4]) * 10                   # along the car, across it


def rider(fid, hat, arm):
    """R1-R3: one hand round a pole. arm: which side the pole is on (+1 = +y)."""
    dpt, w = foot_of(fid)
    m = solid(lambda X, Y, Z: stander(X, Y, Z, w, dpt, hat, pole=True, arm=arm), (-45, -75, 0), (45, 75, 302),
              (-dpt / 2, dpt / 2, -w / 2, w / 2))
    m -= pk.cyl(0, arm * 50, 120, 320, P["hand_hole"])
    m = max(m.decompose(), key=lambda q: q.volume())
    # clear of the pole's 8 x 8 foot block under the floor, which reaches to 10 mm from the figure's middle
    return screw_holes(m, [(-20, -arm * 15), (20, -arm * 15)])


def walker():
    """W1: walking with a wheelie case; the case is most of what the ball meets."""
    L, w = foot_of("W1")                                           # 120 x 100
    cy = w / 2 - 30

    def f(X, Y, Z):
        d = stander(X, Y, Z, 60, 80, "bun", cx=-L / 2 + 42, cy=cy)
        d = su(d, boots(X, Y, Z, -L / 2, L / 2, cy - 30, cy + 30, n=2, along="x"), 7)          # one foot in front of the other
        case = pillow(X, Y, Z, -L / 2 + 6, L / 2, -w / 2, cy - 27, -30, 132, 9)
        case = case + 1.8 * np.exp(-((Z - 108) / 4.0) ** 2)        # one soft groove: the lid
        d = su(d, case, 5)
        return su(d, cap(X, Y, Z, (-L / 2 + 40, -w / 2 + 22, 122), (-L / 2 + 40, cy - 30, 156), 8, 9), 6)   # hand to handle
    return screw_holes(solid(f, (-L / 2 - 4, -w / 2 - 4, 0), (L / 2 + 4, w / 2 + 14, 302), (-L / 2, L / 2, -w / 2, w / 2)), [(-35, cy), (35, -w / 2 + 20)])


def doorway():
    """D1: leaning in the doorway, a shopping bag at their feet."""
    L, w = foot_of("D1")                                           # 100 x 80

    def f(X, Y, Z):
        d = stander(X, Y, Z, w, 62, "beret", cx=-L / 2 + 31)
        bag = pillow(X, Y, Z, -L / 2 + 56, L / 2, -w / 2, w / 2, -30, 86, 10)
        return su(d, bag, 5)
    return screw_holes(solid(f, (-L / 2 - 4, -w / 2 - 6, 0), (L / 2 + 4, w / 2 + 6, 302), (-L / 2, L / 2, -w / 2, w / 2)), [(-28, 0), (30, 0)])


def sitter(fid, hat, bag):
    """S1, S2: two pieces, each with a flat bottom. The legs stand on the floor against the seat front (y = 0 here, the
    aisle toward -y); the body sits on the seat behind them. Returns (legs, body)."""
    L, w = foot_of(fid)
    h, knee = SEAT_TOP, L / 2 - 25

    def legs(X, Y, Z):
        d = boots(X, Y, Z, -L / 2, L / 2, -w, 0, n=2 if not bag else 3, tall=46, along="x")
        for s in (1, -1):                                          # shins, the same size on top as the knees above
            d = su(d, cap(X, Y, Z, (s * knee, -26, -40), (s * knee, -26, h + 40), 24.5), 8)
        if bag:                                                    # a backpack between the feet closes the gap
            d = su(d, pillow(X, Y, Z, -26, 26, -w + 8, -2, -30, 92, 15), 6)
        return np.maximum(np.maximum(d, Z - (h + 0.6)), Y)

    def body(X, Y, Z):                                             # z = 0 is the top of the seat cover
        d = None
        for s in (1, -1):
            t = su(cap(X, Y, Z, (s * 17, 48, 16), (s * knee, -24, 17), 21, 22),
                   cap(X, Y, Z, (s * knee, -26, -30), (s * knee, -26, 14), 24.5), 6)
            d = t if d is None else su(d, t, 8)
        d = su(d, coat(X, Y, Z, (0, 52), [(-5, 36, 27), (25, 33, 25), (60, 29, 22), (84, 31, 21), (98, 28, 17), (110, 16, 12), (122, 11, 9)]), 10)
        d = su(d, ring(X, Y, Z, (0, 52, 109), 14, 9.5), 4)
        d = su(d, head(X, Y, Z, (0, 50, 138), hat, face=(0, -1)), 3)
        for s in (1, -1):                                          # arms down to hands on the lap, elbows resting on the coat
            d = su(d, cap(X, Y, Z, (s * 26, 42, 6), (s * 33, 40, 54), 17, 10), 6)
            d = su(d, cap(X, Y, Z, (s * 28, 52, 90), (s * 34, 40, 56), 10, 10), 7)
            d = su(d, cap(X, Y, Z, (s * 34, 40, 56), (s * 14, 4, 40), 10, 10), 7)
        # a book, or a parcel on the lap that the hands rest on
        d = su(d, pillow(X, Y, Z, -15, 15, -8, 6, 20, 62, 5) if not bag else pillow(X, Y, Z, -27, 27, 0, 36, -30, 50, 7), 3)
        return np.maximum(d, Y - 84)                               # the wall is 90 behind the seat front
    a = solid(legs, (-L / 2 - 4, -w - 4, 0), (L / 2 + 4, 4, h + 4), (-L / 2, L / 2, -w, 0))
    a = a.trim_by_plane((0, 0, -1), -h)
    b = solid(body, (-L / 2 - 4, -56, 0), (L / 2 + 4, 88, 200), (-999, 999, -999, 999))
    for x in (-knee, knee):                          # two 8 mm dowels lock the body onto the knees
        a -= pk.cyl(x, -26, h - 20, h + 1, 8.4)
        b -= pk.cyl(x, -26, -1, 20, 8.4)
    return screw_holes(a, [(-L / 4, -30), (L / 4, -30)]), b


# ------------------------------------------------------------------ seat covers, caps and flanges
def seat_cover(seats):
    """A thin moulded bench: shallow dips with soft rims. Made as a height map, flat underneath, to glue on the plywood."""
    Lx, Wy = P["cover"]
    Lx = Lx / 4 * seats - (0 if seats == 4 else 2.5)
    lo, hi = P["cover_t"]
    nx, ny = int(Lx / 1.5) + 1, int(Wy / 1.5) + 1
    x, y = np.linspace(0, Lx, nx), np.linspace(0, Wy, ny)
    X, Y = np.meshgrid(x, y, indexing="ij")
    pitch = Lx / seats
    u = ((X % pitch) - pitch / 2) / (pitch / 2 - 3.0)
    u[np.isclose(X, Lx)] = 1.09
    v = (Y - Wy / 2) / (Wy / 2 - 3.0)
    k = (np.abs(u) ** 4 + np.abs(v) ** 4) ** 0.25
    Z = lo + (hi - lo) * np.clip((k - 0.80) / 0.20, 0, 1) ** 2 * (3 - 2 * np.clip((k - 0.80) / 0.20, 0, 1))
    edge = np.minimum(np.minimum(X, Lx - X), np.minimum(Y, Wy - Y))
    Z = np.minimum(Z, 1.0 + 0.9 * edge + 0.6)                      # soften the outside edge
    top = np.stack([X, Y, Z], -1).reshape(-1, 3)
    bot = np.stack([X, Y, 0 * Z], -1).reshape(-1, 3)
    n = nx * ny
    i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing="ij")
    a = (i * ny + j).ravel(); b = a + ny; c = b + 1; d = a + 1
    F = [np.stack([a, b, c], 1), np.stack([a, c, d], 1), np.stack([a, c, b], 1) + n, np.stack([a, d, c], 1) + n]
    rim = np.concatenate([np.arange(nx) * ny, (nx - 1) * ny + np.arange(1, ny), (np.arange(nx - 2, -1, -1)) * ny + ny - 1, np.arange(ny - 2, 0, -1)])
    r2 = np.roll(rim, -1)
    F += [np.stack([rim, rim + n, r2 + n], 1), np.stack([rim, r2 + n, r2], 1)]
    m = mf.Manifold(mf.Mesh(vert_properties=np.concatenate([top, bot]).astype(np.float32), tri_verts=np.concatenate(F).astype(np.uint32)))
    assert m.status() == mf.Error.NoError and m.volume() > 0, (m.status(), m.volume())
    return m.simplify(0.02)


def pole_cap():
    """Printed upside down (its smooth top on the bed); push it onto the tube."""
    bore, dep, od = P["cap"]
    h = dep + 4
    m = pk.cyl(0, 0, 0, 4, od - 8, od) + pk.cyl(0, 0, 4 - 0.01, h, od)
    return m - pk.cyl(0, 0, 4, h + 1, bore) - pk.cyl(0, 0, h - 1, h + 0.01, bore, bore + 2)


def flange():
    bore, od, t = P["flange"]
    return pk.cyl(0, 0, 0, 0.6, od) + pk.cyl(0, 0, 0.6 - 0.001, t, od, od - 2 * (t - 0.6) * 3.2) - pk.cyl(0, 0, -1, 10, bore)


def check_feet(name, m, L, w, off=(0, 0)):
    """The part a ball meets (its middle, 21 mm up) must fill the footprint the slalom was checked against, and not leave it."""
    b = m.slice(21.35).bounds()
    got = (b[2] - b[0], b[3] - b[1])
    assert abs(got[0] - L) < 2.5 and abs(got[1] - w) < 2.5, f"{name}: feet {got[0]:.0f} x {got[1]:.0f}, wanted {L:.0f} x {w:.0f}"


def covers_needed():
    """(full, half) covers: a 95 run takes three of the 31s, a 65 run two, a 17.5 run one half."""
    full = half = 0
    for x0, x1 in seat_runs():
        n = int((x1 - x0) * 10 // P["cover"][0])
        full += 2 * n
        half += 2 if n == 0 else 0
    return full, half


def main():
    folder = os.path.join(pk.OUT, "hole-04-subway")
    # which side of each rider the pole is on: from the layout
    side = {c[0]: (1 if min(((px - (c[2] + c[3]) / 2) ** 2 + (py - (c[4] + c[5]) / 2) ** 2, py) for px, py in B["poles"])[1] > (c[4] + c[5]) / 2 else -1)
            for c in CAST if c[1] == "stand" and c[0].startswith("R")}
    r1, r2, r3 = rider("R1", "headphones", side["R1"]), rider("R2", "beanie", side["R2"]), rider("R3", "beret", side["R3"])
    w1, d1 = walker(), doorway()
    s1l, s1b = sitter("S1", "bun", False)
    s2l, s2b = sitter("S2", "headphones", True)
    for n, m in (("R1", r1), ("R2", r2), ("R3", r3), ("W1", w1), ("D1", d1), ("S1", s1l), ("S2", s2l)):
        check_feet(n, m, *foot_of(n))
    full, half = covers_needed()
    assert (full, half) == (14, 4), (full, half)

    def row(parts, gap=12, across=1):
        """Lay parts out left to right, wrapping after `across`."""
        out, x, y, h = [], 0.0, 0.0, 0.0
        for i, (n, m) in enumerate(parts):
            if i and i % across == 0:
                x, y, h = 0.0, y + h + gap, 0.0
            b = m.bounding_box()
            out.append((n, m.translate((x - b[0], y - b[1], -b[2]))))
            x += b[3] - b[0] + gap
            h = max(h, b[4] - b[1])
        return out
    body = dict(plastic="PLA", nozzle="0.6", walls=2, infill=10, brim=4, extra={"fill_pattern": "lightning"})
    cov = [(f"seat-cover-{i+1}", seat_cover(4).rotate((0, 0, 90))) for i in range(4)]
    mix = [("seat-cover-1", seat_cover(4).rotate((0, 0, 90))), ("seat-cover-2", seat_cover(4).rotate((0, 0, 90)))]
    halves = [(f"half-cover-{i+1}", seat_cover(2).rotate((0, 0, 90))) for i in range(4)]
    mixed = row(mix, gap=4, across=2)
    for i, (n, m) in enumerate(halves):
        b = m.bounding_box()
        mixed.append((n, m.translate((2 * (P["cover"][1] + 4) + (i % 2) * (P["cover"][1] + 4) - b[0], (i // 2) * (P["cover"][0] / 2 + 2.5) - b[1], 0))))
    plates = [
        pk.plate(folder, "hole-04-subway-1-pole-caps-and-flanges.3mf", row([(f"cap-{i+1}", pole_cap()) for i in range(6)] + [(f"flange-{i+1}", flange()) for i in range(6)], gap=8, across=4),
                 "Hole 4: six pole caps and six flanges", plastic="PLA", nozzle="0.6", walls=3, infill=20),
        pk.plate(folder, "hole-04-subway-2-riders.3mf", row([("R1", r1), ("R2", r2), ("R3", r3)], across=3), "Hole 4: the three riders who hold the poles", **body),
        pk.plate(folder, "hole-04-subway-3-seated.3mf", row([("S2-legs", s2l), ("S1-legs", s1l), ("S2-body", s2b), ("S1-body", s1b)], across=2), "Hole 4: the two seated passengers", air_ok=200, **body),
        pk.plate(folder, "hole-04-subway-4-walker-and-doorway.3mf", row([("W1", w1), ("D1", d1)], across=2), "Hole 4: the walker with a case, and the one in the doorway", **body),
        pk.plate(folder, "hole-04-subway-5-seat-covers.3mf", row(cov, gap=4, across=4), "Hole 4: four seat covers (print this plate THREE times)", copies=3, plastic="PLA", nozzle="0.6", walls=2, infill=12),
        pk.plate(folder, "hole-04-subway-6-seat-covers-last.3mf", mixed, "Hole 4: the last two seat covers and the four half ones", plastic="PLA", nozzle="0.6", walls=2, infill=12),
    ]
    pk.save_summary(folder, plates, seat_covers=dict(full=full, half=half), cast=[dict(id=c[0], what=c[6]) for c in CAST])
    preview(folder, dict(R1=r1, R2=r2, R3=r3, W1=w1, D1=d1), (s1l, s1b), (s2l, s2b), side, plates)


def preview(folder, standers, s1, s2, side, plates):
    col = dict(R1=(224, 122, 63), R2=(78, 121, 167), R3=(176, 122, 161), W1=(89, 161, 79), D1=(237, 201, 72), S1=(225, 87, 89), S2=(118, 183, 178))
    pole = pk.cyl(0, 0, 0, 250, 20)
    grey = (205, 208, 212)
    ball = mf.Manifold.sphere(21.35, 48)
    tiles = []
    for n, m in standers.items():
        objs = [(m, col[n])]
        if n in side:
            objs += [(pole.translate((0, side[n] * 50, 0)), grey), (pole_cap().rotate((180, 0, 0)).translate((0, side[n] * 50, 255)), (120, 126, 134))]
        objs.append((ball.translate((-85, -20, 21.35)), (250, 250, 250)))
        cap_ = {"R1": "R1: headphones, at pole 75", "R2": "R2: beanie, at pole 110", "R3": "R3: beret, at pole 200", "W1": "W1: walking, with a\nwheelie case, at 140", "D1": "D1: beret and shopping bag,\nin the doorway at 250"}[n]
        tiles.append((pk.render(objs, 60, 12, scale=1.35, H=470, W=290, centre=(0, 0, 150)), cap_))
    bench = pk.box(-190, 190, 0, 90, 0, 100)
    for n, (a, b), t in (("S1", s1, "S1: seated with a book"), ("S2", s2, "S2: the manspreader, a parcel on their\nlap and a backpack between the feet")):
        objs = [(a, col[n]), (b.translate((0, 0, SEAT_TOP)), col[n]), (bench, (222, 206, 170)), (seat_cover(4).translate((-155, 0, 100)), (58, 110, 180))]
        tiles.append((pk.render(objs, 25, 20, scale=1.15, H=470, W=430, centre=(0, 20, 120)), t))
    tiles.append((pk.render([(seat_cover(4), (58, 110, 180))] + [(m.translate((90 + 70 * i, -60, 0)), (120, 126, 134)) for i, m in enumerate((flange(), pole_cap()))], 20, 45, H=300, W=520, scale=1.4), "Seat cover (four seats), pole flange and pole cap"))
    s = [p["slice"] for p in plates]
    tot = "" if not all(s) else (f"Test slice: passengers {sum(p['slice']['hours'] for p in plates[1:4]):.0f} h, seat covers {sum(p['slice']['hours']*p['copies'] for p in plates[4:]):.0f} h, "
                                 f"caps and flanges {plates[0]['slice']['hours']:.1f} h; {sum(p['slice']['grams']*p['copies'] for p in plates)/1000:.1f} kg of PLA in all (0.6 mm hotend). ")
    pk.sheet(os.path.join(folder, "preview.png"), "Hole 4, the subway car: print files",
             ["Smooth passengers about 1:5 (28 cm standing). White: the golf ball. Everything prints without supports.", tot + "Bambu Studio's own slice is the real number."], tiles, cols=5)


if __name__ == "__main__":
    main()
