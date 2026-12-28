#!/usr/bin/env python3
"""Holes 3 and 8 without a 3D printer (team, 25 Dec): every wooden part, its size and its place. Sizes in mm.

make_wood_manuals.py draws both manuals from this file. The frames stay exactly as in make_skeleton_model.py; run this file
to check that the loop fits the road's notch, the bumpers miss the cross pieces, and every piece fits its sheet.

The loop's own axes: x along the road from the joint, y to the player's left, z up from the ROAD (not the floor).
It is one drum, 404 across inside. Two identical thin skins make the drum, two side boards hold them round, and a fence
glued inside leads the ball from the left lane to the right one: without it the ball swings back to where it came in
(tools/hole03_wood_loop_sim.py).
"""
import math, os, sys

import manifold3d as mf
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M      # noqa: E402
import make_skeleton_pack as K       # noqa: E402

T, t = 12.0, 3.0                     # the two plywoods
BALL = 42.7
L = dict(r=202.0,                    # inside of the drum
         cut_r=205.0,                # the circle sawn in both side boards: the skin's outside
         lip_r=180.0,                # the circle in the thin lips
         side=(456.0, 440.0),        # a side board: along the road, and up
         corner=110.0,               # its two top corners, cut at 45 deg
         open=65.0,                  # the arch runs out through the bottom edge this far each side of the middle
         w=244.0, tongue=228.0, tongue_w=110.0, notch=160.0,      # a skin: width; its flat tongue; how far up the curve the cut-out goes
         face=14.0,                  # the straight fences: their face, from the middle
         fence=T, base=(456.0, 268.0), tie=(220.0, 60.0))
HALF = math.pi * (L["r"] + t / 2)    # half the drum, along the middle of the skin
SKIN = L["tongue"] + HALF
S1 = math.radians(314.6) * L["r"]    # where the slanting fence meets the straight one, along the inside
X0 = 1720.0                          # the road's joint: the middle of the loop, from the tee end
ROAD = float(M.DECK)

P8 = dict(bump=[(440, 250), (530, 600), (720, 155), (790, 520), (1610, 280), (1680, 645), (1870, 200), (1960, 550)],     # from the tee end, from the left rail
          bump_col=["red", "yellow", "blue", "white", "blue", "white", "red", "yellow"], bump_w=90.0, bump_h=158.0,
          wedge=[(300, "left"), (1550, "left"), (850, "right"), (2100, "right")], wedge_l=200.0, wedge_h=80.0, wa=129.0, wb=117.0,
          ramp=(900.0, 600.0, 240.0), rise=50.0, rib=560.0, flat=100.0, ease=34.0, sign=(824.0, 400.0), sign_z=205.0)


# Hole 8 longer (team, 28 Dec): a third box, the same as the other two, between them. What stood on the last box moves with it; the ramp
# goes to the middle of the new box. make_skeleton_model.py keeps the two-box frame the 24 Dec sheets were cut from.
GROW = 1200.0
P8L = dict(length=3600.0, ramp=P8["ramp"][0] + GROW / 2, bump=[(x + (GROW if x > 1200 else 0), y) for x, y in P8["bump"]],
           wedge=[(x + (GROW if x > 1200 else 0), s) for x, s in P8["wedge"]])


def frame8(gap=0.0):
    """Hole 8's frame with the middle box. gap: pull the three boxes apart along the lane, for a picture."""
    P = []
    for i, box_ in enumerate(("Box 1", "Middle box", "Box 2")):
        P += M.std(8, box_, i * (1200 + gap), 1200, 800, (0, 594, 1188), [M.hole_(1000, 400)] if i == 2 else ())
    return P + [M.end(8, "Box 1", 0, 800, True), M.end(8, "Box 2", 3600 + 2 * gap, 800, False)]


# ------------------------------------------------------------------ shapes
def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def slab(poly, y0, y1, holes=()):
    """A flat shape drawn in (x, z), standing between y0 and y1."""
    cs = mf.CrossSection([np.asarray(poly, float)], mf.FillRule.NonZero)
    if cs.area() == 0:
        cs = mf.CrossSection([np.asarray(poly, float)[::-1]], mf.FillRule.NonZero)
    for h in holes:
        c = mf.CrossSection([np.asarray(h, float)], mf.FillRule.NonZero)
        cs -= c if c.area() else mf.CrossSection([np.asarray(h, float)[::-1]], mf.FillRule.NonZero)
    return cs.extrude(y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def ring(r, a0, a1, step=2.0):
    """Points round the drum; 0 deg is the bottom, 90 the far side."""
    n = max(2, int(abs(a1 - a0) / step) + 1)
    return [(r * math.sin(a), L["r"] - r * math.cos(a)) for a in np.radians(np.linspace(a0, a1, n))]


def side_outline():
    w, h, c = L["side"][0] / 2, L["side"][1] - t, L["corner"]
    return [(-w, -t), (w, -t), (w, h - c), (w - c, h), (-(w - c), h), (-w, h - c)]


def half_turn(m):
    return m.rotate((0, 0, 180))


def loop_parts():
    """{name: solid}, all in the loop's own axes. 'left' is the player's left."""
    out, r, w = {}, L["r"], L["w"] / 2
    o = L["open"]
    arch = [p for p in ring(L["cut_r"], 0, 360) if not (abs(p[0]) < o and p[1] < r)]
    zc = r - math.sqrt(L["cut_r"] ** 2 - o ** 2)
    arch = [(o, -t - 5), (o, zc)] + arch + [(-o, zc), (-o, -t - 5)]
    out["side left"] = slab(side_outline(), w - T, w, [arch])
    out["side right"] = half_turn(out["side left"])
    out["lip left"] = slab(side_outline(), w, w + t, [ring(L["lip_r"], 0, 358)])
    out["lip right"] = half_turn(out["lip left"])
    b = L["base"]
    for i in range(3):
        out[f"base {i + 1}"] = box(-b[0] / 2, b[0] / 2, -b[1] / 2, b[1] / 2, -4 * t + i * t, -3 * t + i * t)
    q, tw = L["tie"][0] / 2, L["tie"][1] / 2
    out["tie top"] = box(-tw, tw, -q, q, r + L["cut_r"], r + L["cut_r"] + T)
    out["tie far"] = box(L["cut_r"], L["cut_r"] + T, -q, q, r - tw, r + tw)
    out["tie near"] = box(-L["cut_r"] - T, -L["cut_r"], -q, q, r - tw, r + tw)
    a = math.degrees(L["notch"] / (r + t / 2))
    arc = lambda a0, a1: ring(r, a0, a1) + ring(r + t, a1, a0)
    skin = box(-L["tongue"], 0.01, 0, L["tongue_w"], -t, 0) + slab(arc(0, a + 0.01), 0, w) + slab(arc(a, 180), -w, w)
    out["skin A"], out["skin B"] = skin, half_turn(skin)
    return out


def fence_layers():
    """The slanting fence and the two straight ones, layer by layer: (vertices, triangles). Four strips of thin ply, 12 wide."""
    y0, y1, wide, out = L["w"] / 2 - T, -L["face"], L["fence"], []

    def sweep(S, face, body, n0, n1):
        """S: distances along the inside; face/body: y of the strip's two edges."""
        ph = S / L["r"]
        def at(y, n):
            flat, turn = S < 0, S > 2 * math.pi * L["r"]
            x = np.where(flat, S, np.where(turn, S - 2 * math.pi * L["r"], (L["r"] - n) * np.sin(ph)))
            z = np.where(flat | turn, n, L["r"] - (L["r"] - n) * np.cos(ph))
            return np.stack([x, y, z], 1)
        R = np.stack([at(face, n0), at(face, n1), at(body, n1), at(body, n0)], 1)
        v, m = R.reshape(-1, 3), len(S)
        i, j = np.meshgrid(np.arange(m - 1), np.arange(4), indexing="ij")
        a, b = (i * 4 + j).ravel(), (i * 4 + (j + 1) % 4).ravel()
        f = np.concatenate([np.stack([a, b, b + 4], 1), np.stack([a, b + 4, a + 4], 1), [[0, 2, 1], [0, 3, 2]], np.array([[0, 1, 2], [0, 2, 3]]) + (m - 1) * 4])
        return v, f
    full = 2 * math.pi * L["r"]
    k = wide / math.cos(math.atan2(y0 - y1, S1))
    for i in range(4):
        S = np.linspace(0, S1, 150)
        y = y0 + (y1 - y0) * S / S1
        out.append(("slant", i) + sweep(S, y, y + k, i * t, (i + 1) * t))
        S = np.concatenate([np.linspace(S1, full, 22), [full + 0.01, full + L["tongue"]]])
        out.append(("exit", i) + sweep(S, 0 * S - L["face"], 0 * S - L["face"] + wide, i * t, (i + 1) * t))
        S = np.concatenate([[-L["tongue"], -0.01], np.linspace(0, full - S1, 22)])
        out.append(("entry", i) + sweep(S, 0 * S + L["face"], 0 * S + L["face"] - wide, i * t, (i + 1) * t))
    return out


def ball_path(n=260):
    """Where the ball's middle goes, near enough for an arrow."""
    r, c = BALL / 2, L["r"] - BALL / 2
    s = np.linspace(-620, 2 * math.pi * L["r"] + 560, n)
    ph = np.clip(s / L["r"], 0, 2 * math.pi)
    x = np.where(s < 0, s, np.where(ph >= 2 * math.pi, s - 2 * math.pi * L["r"], c * np.sin(ph)))
    z = L["r"] - c * np.cos(ph)
    u = np.clip(s / (2 * math.pi * L["r"]), 0, 1)
    return np.stack([x, 62 - 118 * u, z], 1)


def funnel():
    """The two boards that lead into the loop (road axes: x from the tee end, y to the left, z from the road)."""
    out = []
    for (xa, ya), (xb, yb), s in (((1050, 300), (X0 - 232, L["tongue_w"]), 1), ((1050, -300), (X0 - 232, L["face"]), -1)):
        d = np.array([xb - xa, yb - ya], float)
        d /= np.linalg.norm(d)
        n = np.array([-d[1], d[0]]) * s
        p = [(xa, ya), (xb, yb), (xb, yb + s * T / abs(d[0])), (xa + T * abs(d[0]) / abs(d[1]) * 1.0, ya)]
        p = [(xa, ya), (xb, yb), tuple(np.array([xb, yb]) + n * T), (xa + T / abs(d[1]), ya)]
        cs = mf.CrossSection([np.array(p, float)], mf.FillRule.NonZero)
        cs = cs if cs.area() else mf.CrossSection([np.array(p[::-1], float)], mf.FillRule.NonZero)
        out.append(cs.extrude(100))
    return out


# ------------------------------------------------------------------ hole 8 (its own axes: x from the tee end, y to the left, z from the deck)
def octagon(w):
    a = w / 2
    b = a * math.tan(math.pi / 8)
    return [(a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b), (-b, -a), (b, -a)]


def bumper(x, y):
    return mf.CrossSection([np.array(octagon(P8["bump_w"]))], mf.FillRule.NonZero).extrude(P8["bump_h"]).translate((x, 400 - y, 0))


def rib_outline():
    """One ramp rib in (x, z), x from the ramp's foot."""
    a, f, h = (P8["ramp"][1] - P8["rib"]) / 2, P8["flat"] / 2, P8["rise"] - t
    m = P8["ramp"][1] / 2
    lift = h * a / (m - f)
    k, d = P8["ease"], math.atan2(h, m - f)
    dx, dz = k * math.cos(d), k * math.sin(d)
    return [(a, 0), (2 * m - a, 0), (2 * m - a, lift), (m + f + dx, h - dz), (m + f - k, h), (m - f + k, h), (m - f - dx, h - dz), (a, lift)]


def ramp_skin():
    """The thin skin over the ribs, eased over the two folds (the ribs' top corners are planed off, so it never creases)."""
    m, f, h, k = P8["ramp"][1] / 2, P8["flat"] / 2, P8["rise"] - t, P8["ease"]
    d = math.atan2(h, m - f)
    pts = [(0.0, 0.0)]
    for x, d0, d1 in ((m - f, d, 0.0), (m + f, 0.0, -d)):
        a, c = (x - k * math.cos(d0), h - k * math.sin(d0)), (x + k * math.cos(d1), h + k * math.sin(d1))
        pts += [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * x + u * u * c[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * h + u * u * c[1]) for u in np.linspace(0, 1, 9)]
    pts.append((2 * m, 0.0))
    top = [(x, z + t) for x, z in pts]
    top[0], top[-1] = (0, 0.4), (2 * m, 0.4)                     # sanded to a feather edge
    return pts + top[::-1]


def ramp_parts():
    x0, ln, w = P8["ramp"]
    out = {f"rib {i + 1}": slab(rib_outline(), y, y + T).translate((x0, 0, 0)) for i, y in enumerate((-w / 2, -T / 2, w / 2 - T))}
    n = 0
    for k, x in enumerate((x0 + 262, x0 + 326)):
        for y0, y1, dx in ((-w / 2 + T, -T / 2, 0), (T / 2, w / 2 - T, 16)):
            n += 1
            out[f"block {n}"] = box(x + dx, x + dx + T, y0, y1, 8, 38)
    out["skin"] = slab(ramp_skin(), -w / 2, w / 2).translate((x0, 0, 0))
    for k, x in enumerate((x0 + 130, x0 + 370)):
        out[f"cleat {k + 1}"] = box(x, x + 100, -w / 2 + T + 1, -w / 2 + T + 31, 0, T)
    return out


def wedge_parts(x, side):
    """Two boards at a right angle, and a lid. Points into the lane from one rail."""
    s, W, H = (1 if side == "left" else -1), P8["wedge_l"], P8["wedge_h"]
    d = W / 2
    lid = mf.CrossSection([np.array([(-d, 0), (0, -d), (d, 0)], float)], mf.FillRule.NonZero)
    lid = lid if lid.area() else mf.CrossSection([np.array([(d, 0), (0, -d), (-d, 0)], float)], mf.FillRule.NonZero)
    q = math.sqrt(0.5)
    def board(ln, sx, start):
        b = mf.CrossSection([np.array([(start, 0), (start + ln, 0), (start + ln, T), (start, T)], float)], mf.FillRule.NonZero)
        return b.rotate(45).translate((0, -d)) if sx > 0 else b.mirror((1, 0)).rotate(-45).translate((0, -d))
    out = {"lid": lid.extrude(T).translate((0, 0, H - T)), "long board": board(P8["wa"], 1, 0).extrude(H - T), "short board": board(P8["wb"], -1, T).extrude(H - T)}
    return {k: (m if s > 0 else m.rotate((0, 0, 180))).translate((x, s * 400, 0)) for k, m in out.items()}


SKY = [(0, 0), (824, 0), (824, 190), (740, 190), (740, 280), (650, 280), (650, 160), (560, 160), (560, 330), (500, 400), (440, 330), (440, 210),
       (330, 210), (330, 310), (240, 310), (240, 160), (120, 160), (120, 250), (0, 250)]


BATTENS = (245.0, 470.0)              # each batten's edge, from the sign's right end as the player sees it


def sign_parts():
    """The skyline, screwed to the outside of the far end board; its foot is 205 above the floor."""
    z0 = P8["sign_z"] - ROAD
    turn = lambda m: m.rotate((0, 0, 90)).translate((2412 + t, 0, 0))
    s = slab([(u - 412, v) for u, v in SKY], 0, t)
    out = {"sign": s.rotate((0, 0, 90)).translate((2412 + t, 0, z0))}
    for i, u in enumerate(BATTENS):                               # behind the two tallest towers, so they don't show
        out[f"batten {i + 1}"] = box(2412 + t, 2412 + t + T, u - 412, u - 352, z0, z0 + 300)
    return out


# ------------------------------------------------------------------ the pieces to cut
# code: (what, length, width, how many, thickness, note)
CUT3 = [("L1", "Side board of the loop", 456, 440, 2, 12, "round arch, two corners"), ("L2", "Tie", 220, 60, 3, 12, ""),
        ("L3", "Funnel board", 600, 100, 2, 12, "trimmed to fit later"),
        ("L4", "Lip", 456, 440, 2, 3, "round hole and two corners"), ("L5", "Skin", 872, 244, 2, 3, "one corner cut out. Cut 2 spares"),
        ("L6", "Base layer", 456, 268, 3, 3, ""), ("L7", "Fence strip, long", 1121, 12, 4, 3, "trimmed to fit. Cut 2 spares"), ("L8", "Fence strip, short", 390, 12, 8, 3, "Cut 2 spares")]
CUT8 = [("P1", "Ramp rib", 560, 47, 3, 12, "straight cuts"), ("P2", "Ramp block", 102, 30, 4, 12, ""), ("P3", "Ramp cleat", 100, 30, 2, 12, ""),
        ("P4", "Wedge board, long", 129, 68, 4, 12, ""), ("P5", "Wedge board, short", 117, 68, 4, 12, ""), ("P6", "Wedge lid", 142, 142, 2, 12, "each cut corner to corner: 4 lids"),
        ("P7", "Sign batten", 300, 60, 2, 12, ""), ("P8", "Ramp skin", 612, 240, 1, 3, "Cut 1 spare"), ("P9", "Skyline sign", 824, 400, 1, 3, "straight cuts")]
# hand-made layouts: (code, x, y, along x, along y)
THIN = [("L5", 0, 0, 244, 872), ("L5", 248, 0, 244, 872), ("L5 spare", 496, 0, 244, 872), ("L5 spare", 744, 0, 244, 872), ("L6", 0, 876, 456, 268), ("L6", 460, 876, 456, 268),
        ("L4", 992, 0, 456, 440), ("L4", 992, 444, 456, 440), ("L6", 992, 888, 456, 268), ("P9", 1456, 0, 824, 400), ("P8", 1456, 404, 240, 612), ("P8 spare", 1700, 404, 240, 612)] + \
       [("L7" if i < 4 else "L7 spare", 2300 + 16 * i, 0, 12, 1121) for i in range(6)] + [("L8" if i < 8 else "L8 spare", 1970 + 16 * (i // 2), 404 + 394 * (i % 2), 12, 390) for i in range(10)]
THICK = [("L1", 1905, 0, 456, 440), ("L1", 1905, 444, 456, 440), ("P1", 2369, 0, 47, 560), ("P1", 2369, 564, 47, 560), ("P7", 1905, 888, 300, 60), ("P7", 1905, 952, 300, 60),
         ("P6", 1905, 1016, 142, 142), ("P6", 2051, 1016, 142, 142),
         ("L3", 1097, 318, 600, 100), ("L3", 1097, 422, 600, 100), ("P1", 1097, 526, 560, 47)] + [("L2", 1097 + 224 * i, 580, 220, 60) for i in range(3)] + \
        [("P4", 1097 + 133 * i, 644, 129, 68) for i in range(4)] + [("P5", 1097 + 121 * i, 716, 117, 68) for i in range(4)] + \
        [("P2", 1097 + 106 * i, 788, 102, 30) for i in range(4)] + [("P3", 1097 + 104 * i, 822, 100, 30) for i in range(2)]


def used_already():
    """What hole 8's own pieces take on its second sheet: (letter, x, y, w, h) in mm."""
    P = M.collect()[8]
    sh = K.nest(8, P)[1]
    return [(it[0]["id"], *(round(q * 10) for q in it[1:5])) for st in sh.strips for sk in st["stacks"] for it in sk["items"]]


def check():
    p, bad = loop_parts(), []
    names = list(p)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = (p[a] ^ p[b]).volume()
            if v > 60:
                bad.append(f"{a} and {b} overlap by {v:.0f} mm3")
    b = sum((p[k] for k in names[1:]), p[names[0]]).bounding_box()
    assert -228.1 <= b[0] and b[3] <= 228.1 and -135 < b[1] and b[4] < 135 and abs(b[2] + 12) < 0.01, b       # the notch is 460 x 270, 12 deep
    a = math.degrees(L["notch"] / (L["r"] + t / 2))
    room = L["r"] - (L["r"] + t) * math.cos(math.radians(a))
    assert room > BALL + 10, room                                                                          # the ball rolls in under the cut-out
    assert SKIN < 872 and 872 <= 1220
    lane = L["tongue_w"] - L["face"]
    assert lane > 2 * BALL
    P = M.collect()
    for h, sites in ((8, [(x, 400 - y) for x, y in P8["bump"]]),):
        for q in P[h]:
            if "ross" in q.kind:
                x = q.o[0]
                for sx, _ in sites:
                    assert not (x - 25 < sx < x + 37), ("a bumper's screws would hit a cross piece", sx, x)
    for name, S, own in (("3 mm", THIN, []), ("12 mm", THICK, used_already())):
        R = [(c, x, y, x + w, y + h) for c, x, y, w, h in S + own]
        for i, u in enumerate(R):
            assert u[3] <= 2440 and u[4] <= 1220, (name, u)
            for v in R[i + 1:]:
                assert u[1] >= v[3] + 2.9 or v[1] >= u[3] + 2.9 or u[2] >= v[4] + 2.9 or v[2] >= u[4] + 2.9, (name, u, v)
        for code, _, l, w, n, th, _ in CUT3 + CUT8:
            if (th == 3) == (name == "3 mm"):
                got = [r for r in S if r[0] == code]
                assert len(got) == n and all({r[3], r[4]} == {l, w} for r in got), (name, code, len(got), n)
    for group in (ramp_parts(), *({**wedge_parts(*q)} for q in P8["wedge"]), {str(q): bumper(*q) for q in P8["bump"]}, sign_parts()):
        k = list(group)
        bad += [f"{u} and {v} overlap" for i, u in enumerate(k) for v in k[i + 1:] if (group[u] ^ group[v]).volume() > 60]
    assert not bad, bad
    print(f"loop: skin {SKIN:.0f} long before trimming, {lane:.0f} lane, {room:.0f} high under the cut-out, box {[round(q) for q in b]}")
    print("everything fits: one 3 mm sheet (with spares), and the offcut of hole 8's second 12 mm sheet")


if __name__ == "__main__":
    check()
