#!/usr/bin/env python3
"""Hole 7, the Bridge: how it looks and how it's made (a 3D view from behind the tee, a tower face, the build steps).

Usage:  python3 tools/make_hole07_look.py
Writes: holes/07-bridge/look.svg and .png

Sizes come from B7 in make_hole07_build.py (and H7 through it), so the view matches the cut list. The towers are
drawn as the plywood option (two faces 12 apart); the printed towers look the same. Uses the perspective camera from
make_hole05_build.py. x along the hole from the tee's back rail, y across (+ = left, facing the goal), z up (cm).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yard_sheets import ROOT, INK, INK2, INK3, GRASS, GRASS_D, WATER, WATER_D, t, dim, render, wrap_svg  # noqa: E402
from make_hole07_build import B7 as B  # noqa: E402
from make_hole07_sheet import H7  # noqa: E402
from make_hole05_build import Cam  # noqa: E402

RAIL, RAIL_L = "#a8743f", "#c99a62"
DECK, DECK_S = "#9aa3ad", "#7d8792"
STONE, STONE_S, STONE_D = "#cfc5b2", "#b3a88f", "#8f856e"
CABLE, LED = "#4a4f57", "#f6c443"

T = B["t"]
X0 = T + B["tee_l"]                   # bridge start
X1 = X0 + B["span"]                    # bridge end
XG = X1 + B["goal_l"] + T              # far end
SU = B["surf"]                         # 10.8
HW = B["deck_w"] / 2                   # 12.5
TW = B["deck_w"] / 2 + B["pier"]       # 20.5: half the tower's width
TD = B["tw_d"]                         # 12
TH = H7["tw_h"] * 100                  # 46 above the deck
AW, AH = H7["arch_w"] * 100, H7["arch_h"] * 100   # 10, 34
GAP = H7["pier_gap"] * 100             # 6: the middle pier stops this far above the deck
RW = B["river_w"] / 2                  # 65


def poly(c, P, fill, stroke=INK, sw=1.0, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in c.pts(P))}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def box(c, x0, x1, y0, y1, z0, z1, top, side, front, sw=0.8):
    """A box seen from behind the tee and to the right (-y side, low x side): far faces first, then near ones."""
    out = [poly(c, [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, INK3, sw),
           poly(c, [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], side, INK3, sw),
           poly(c, [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], front, INK3, sw)]
    return out


def arch_outline(yc, n=10):
    """A pointed (equilateral) arch, AW wide, AH tall from the deck, centred at y = yc: list of (y, z) round it."""
    r = AW
    spring = SU + AH - r * math.sqrt(3) / 2
    yl, yr = yc - AW / 2, yc + AW / 2
    pts = [(yl, SU), (yl, spring)]
    for i in range(1, n + 1):                  # left side: centred on the right springing point
        a = math.pi - math.radians(60) * i / n
        pts.append((yr + r * math.cos(a), spring + r * math.sin(a)))
    for i in range(1, n + 1):                  # right side: centred on the left springing point
        a = math.radians(60) - math.radians(60) * i / n
        pts.append((yl + r * math.cos(a), spring + r * math.sin(a)))
    pts.append((yr, SU))
    return pts


def tower_face(c, x, fill, stroke):
    """One tower face in the plane x, with its two arches as holes (even-odd), and the middle pier's gap."""
    outer = [(x, -TW, SU), (x, TW, SU), (x, TW, SU + TH), (x, -TW, SU + TH)]
    d = "M" + " L".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(outer)) + " Z"
    for yc in (-HW + AW / 2, HW - AW / 2):
        P = [(x, y, z) for y, z in arch_outline(yc)]
        d += " M" + " L".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(P)) + " Z"
    # the middle pier stops GAP above the deck: cut the gap under it
    mp = B["deck_w"] - 2 * AW                  # 5
    g = [(x, -mp / 2, SU), (x, mp / 2, SU), (x, mp / 2, SU + GAP), (x, -mp / 2, SU + GAP)]
    d += " M" + " L".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(g)) + " Z"
    return f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"/>'


def tower(c, x_near, x_far):
    """A tower between x_near (closer to the camera) and x_far: far face, outer side, top, near face."""
    out = [tower_face(c, x_far, STONE_S, STONE_D)]
    out.append(poly(c, [(x_near, -TW, SU), (x_far, -TW, SU), (x_far, -TW, SU + TH), (x_near, -TW, SU + TH)], STONE_S, STONE_D, 1.2))
    out.append(poly(c, [(x_near, -TW, SU + TH), (x_far, -TW, SU + TH), (x_far, TW, SU + TH), (x_near, TW, SU + TH)], "#ddd4c2", STONE_D, 1.2))
    # the arches' inner sides (the 12 cm reveal), seen through the near face
    for yc in (-HW + AW / 2, HW - AW / 2):
        yr = yc + AW / 2
        out.append(poly(c, [(x_near, yr, SU), (x_far, yr, SU), (x_far, yr, SU + AH - 8.7), (x_near, yr, SU + AH - 8.7)], STONE_D, STONE_D, 0.5))
    out.append(tower_face(c, x_near, STONE, STONE_D))
    # cornice line near the top
    out.append(poly(c, [(x_near, -TW - 1, SU + TH - 4), (x_near, TW + 1, SU + TH - 4), (x_near, TW + 1, SU + TH - 2), (x_near, -TW - 1, SU + TH - 2)], STONE_D, STONE_D, 0.5))
    return out


def platform(c, x0, x1, half_w, front_x, front_side):
    """A platform box with grass, side rails standing on the floor, and short front rails beside the tower."""
    out = []
    out += box(c, x0, x1, -half_w - T, half_w + T, 0, B["top"], "#e8d6b0", RAIL, RAIL)
    out.append(poly(c, [(x0, -half_w, SU), (x1, -half_w, SU), (x1, half_w, SU), (x0, half_w, SU)], GRASS, GRASS_D, 0.8))
    sh = B["side_h"]
    for y0, y1 in ((half_w, half_w + T), (-half_w - T, -half_w)):       # side rails (far one first)
        out += box(c, x0, x1, y0, y1, 0, sh, RAIL_L, RAIL, RAIL)
    back = x0 if front_side == "far" else x1 - T
    out += box(c, back, back + T, -half_w, half_w, 0, sh, RAIL_L, RAIL, RAIL)
    for s in (1, -1):                                                   # front rails, tower to side rail
        ya, yb = sorted((s * TW, s * half_w))
        fx = front_x - T if front_side == "far" else front_x
        out += box(c, fx, fx + T, ya, yb, B["top"], SU + B["rail"], RAIL_L, RAIL, RAIL)
    return out


def cable(x_a, x_b, y, z_top, z_mid, n=40):
    pts = []
    for i in range(n + 1):
        f = i / n
        x = x_a + (x_b - x_a) * f
        z = z_mid + (z_top - z_mid) * (2 * f - 1) ** 2
        pts.append((x, y, z))
    return pts


def look():
    Wd, Hd = 2000, 1250
    c = Cam(eye=(-230, -175, 200), target=(190, 0, 14), f=1420, cx=650, cy=560)
    b = [t(40, 50, "Hole 7, the Bridge: how it looks and how it's made", 30, INK, weight="bold"),
         t(40, 84, f"From behind the tee. To scale: {XG:.1f} long, bridge {B['span']:g} × {B['deck_w']:g}, towers {TH:g} above the bridge. "
                   "All plywood: the towers are drawn as the no-printer option (two 12 mm faces).", 16, INK2)]
    b.append(f'<rect x="30" y="110" width="1240" height="1100" rx="10" fill="#f6f7f9" stroke="#dde1e8"/>')
    # floor river and edging
    b.append(poly(c, [(X0, -RW, 0), (X1, -RW, 0), (X1, RW, 0), (X0, RW, 0)], "#7a828e", "#4a5263", 1))
    for i in range(0):
        yy = -RW + 2 * RW * i / 6
        b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts([(X0 + 10, yy, 0.1), (X1 - 10, yy + 3, 0.1)]))}" fill="none" stroke="#a9d1f0" stroke-width="1.5" stroke-dasharray="14 10"/>')
    b += box(c, X0, X1, RW, RW + 1.2, 0, B["side_h"], "#c9955a", "#8a5a2b", "#8a5a2b")   # far side board S1
    # far platform (goal), its tower
    b += platform(c, X1, XG, B["goal_w"] / 2, X1, "near")
    cx_ = X1 + B["cup_after"]
    b.append(f'<ellipse cx="{c.p((cx_, 0, SU + 0.05))[0]:.1f}" cy="{c.p((cx_, 0, SU + 0.05))[1]:.1f}" rx="13" ry="6" fill="#111"/>')
    # bridge: the river-side rib (near, -y) shows; the deck on top
    b += box(c, X0, X1, -HW, HW, 0, SU - T, DECK, DECK_S, DECK_S)
    rib = [(X0, -HW, 0), (X1, -HW, 0), (X1, -HW, SU - T), (X0, -HW, SU - T)]
    b.append(poly(c, rib, "#8b95a1", INK3, 0.8))
    for i in range(12):                                                       # truss painted on the rib
        xa = X0 + B["span"] * i / 12
        xb = X0 + B["span"] * (i + 1) / 12
        za, zb = (0.8, SU - T - 0.8) if i % 2 == 0 else (SU - T - 0.8, 0.8)
        b.append(f'<line x1="{c.p((xa, -HW - 0.05, za))[0]:.1f}" y1="{c.p((xa, -HW - 0.05, za))[1]:.1f}" x2="{c.p((xb, -HW - 0.05, zb))[0]:.1f}" y2="{c.p((xb, -HW - 0.05, zb))[1]:.1f}" stroke="#5b6570" stroke-width="1.2"/>')
    b.append(poly(c, [(X0, -HW, SU), (X1, -HW, SU), (X1, HW, SU), (X0, HW, SU)], DECK, INK3, 1))
    b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts([(X0 + 4, 0, SU + 0.05), (X1 - 4, 0, SU + 0.05)]))}" fill="none" stroke="#c3cad2" stroke-width="1.5" stroke-dasharray="10 9"/>')
    b += tower(c, X1, X1 + TD)
    # cables, suspenders, the cord, the LEDs (far side first)
    for side in (1, -1):
        y_c = side * (HW + 4)
        top = cable(X0 - TD / 2, X1 + TD / 2, y_c, SU + TH - 3, SU + 13)
        cord_z = SU + H7["rod_h"] * 100
        b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts([(X0, side * (HW + 3), cord_z), (X1, side * (HW + 3), cord_z)]))}" fill="none" stroke="{CABLE}" stroke-width="1.2"/>')
        for i in range(2, 39, 2):
            x, y, z = top[i]
            if z > cord_z + 0.5:
                b.append(f'<line x1="{c.p((x, y, z))[0]:.1f}" y1="{c.p((x, y, z))[1]:.1f}" x2="{c.p((x, side * (HW + 3), cord_z))[0]:.1f}" y2="{c.p((x, side * (HW + 3), cord_z))[1]:.1f}" stroke="{CABLE}" stroke-width="0.9"/>')
        b.append(f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in c.pts(top))}" fill="none" stroke="{CABLE}" stroke-width="2.6"/>')
        for i in range(0, 41, 2):
            u, v = c.p(top[i])
            b.append(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="2.6" fill="{LED}" stroke="#d99a00" stroke-width="0.6"/>')
    # near platform (tee) and its tower
    b += platform(c, 0, X0, B["tee_w"] / 2, X0, "far")
    b += tower(c, X0 - TD, X0)
    b += box(c, X0, X1, -RW - 1.2, -RW, 0, B["side_h"], "#c9955a", "#8a5a2b", "#8a5a2b")   # near side board S1
    tx = T + H7["tee_x"] * 100
    u, v = c.p((tx, 0, SU + 2.1))
    b.append(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    # numbered callouts
    marks = [
        ((20, -30, SU), (-40, 10), "tee platform: a hollow plywood box like hole 1's island, grass on top (10.8)"),
        ((X0 + 60, -HW, 5), (-10, 50), f"the bridge: a {B['span']:g} × {B['deck_w']:g} deck on two ribs standing on the floor; paint the ribs as the truss"),
        ((X0 - TD / 2, -TW, SU + TH), (-50, -30), "a tower: two 12 mm plywood faces with pointed arches, 10 cm spacer blocks between"),
        ((X0 + 90, -HW - 4, SU + 15), (40, -60), "cables: cord tower top to tower top; strings down to a taut cord 8 above the bridge"),
        ((X0 + 140, -RW + 20, 0), (50, 40), f"no river (18 Dec): the floor between two side boards {B['span']:g} × {B['side_h']:g}, in line with the rails; one width 82.4"),
        ((XG - 30, 30, SU), (40, -30), "goal platform with the cup, 55 past the bridge; rails 10 above the grass"),
    ]
    for i, (P, (dx, dy), _) in enumerate(marks):
        X, Y = c.p(P)
        b.append(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{X + dx:.1f}" y2="{Y + dy:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="3" fill="{INK}"/>')
        b.append(f'<circle cx="{X + dx:.1f}" cy="{Y + dy:.1f}" r="13" fill="{INK}"/>')
        b.append(t(X + dx, Y + dy + 5, str(i + 1), 14, "#fff", "middle", "bold"))
    for i, (_, _, txt) in enumerate(marks):
        y = 1050 + i * 25
        b.append(f'<circle cx="62" cy="{y - 5}" r="10" fill="{INK}"/>')
        b.append(t(62, y, str(i + 1), 12, "#fff", "middle", "bold"))
        b.append(t(80, y, txt, 15, INK))
    # ---------- the tower face, dimensioned ----------
    px, py, S = 1330, 150, 7.2
    b.append(t(px, py, "A tower face, from the front (cm)", 20, INK, weight="bold"))
    ox, oz = px + 60, py + 66 + TH * S                  # (y = -TW, z = SU) at (ox, oz)
    Y = lambda y: ox + (y + TW) * S
    Z = lambda z: oz - (z - SU) * S
    d = f"M{Y(-TW):.1f},{Z(SU):.1f} L{Y(TW):.1f},{Z(SU):.1f} L{Y(TW):.1f},{Z(SU + TH):.1f} L{Y(-TW):.1f},{Z(SU + TH):.1f} Z"
    for yc in (-HW + AW / 2, HW - AW / 2):
        d += " M" + " L".join(f"{Y(y):.1f},{Z(z):.1f}" for y, z in arch_outline(yc)) + " Z"
    mp = B["deck_w"] - 2 * AW
    d += f" M{Y(-mp / 2):.1f},{Z(SU):.1f} L{Y(mp / 2):.1f},{Z(SU):.1f} L{Y(mp / 2):.1f},{Z(SU + GAP):.1f} L{Y(-mp / 2):.1f},{Z(SU + GAP):.1f} Z"
    b.append(f'<path d="{d}" fill="{STONE}" fill-rule="evenodd" stroke="{STONE_D}" stroke-width="2"/>')
    b.append(f'<rect x="{Y(-HW):.1f}" y="{Z(SU) - 2:.1f}" width="{B["deck_w"] * S:.1f}" height="6" fill="{DECK}"/>')
    b.append(dim(Y(-TW), Z(SU + TH) - 22, Y(TW), Z(SU + TH) - 22, f"{2 * TW:g}", -10, INK2, size=13))
    b.append(dim(Y(TW) + 26, Z(SU), Y(TW) + 26, Z(SU + TH), f"{TH:g} above the bridge", 14, INK2, size=13))
    b.append(dim(Y(-HW), Z(SU) + 22, Y(-HW + AW), Z(SU) + 22, f"arch {AW:g}", 12, INK2, size=12))
    b.append(dim(Y(-TW), Z(SU) + 50, Y(-HW), Z(SU) + 50, f"{B['pier']:g}", 12, INK2, size=12))
    b.append(dim(Y(-TW) - 26, Z(SU), Y(-TW) - 26, Z(SU + AH), f"{AH:g}", 14, INK2, size=12, side=-1))
    b.append(t(Y(0), Z(SU + GAP) - 8, f"pier stops {GAP:g} up", 12, INK, "middle"))
    b.append(t(Y(0), Z(SU) + 82, f"middle pier {mp:g} wide; the bridge (grey) passes under both arches", 13, INK2, "middle"))
    # ---------- how to make it ----------
    sy = oz + 120
    b.append(t(px, sy, "Making a tower from plywood", 20, INK, weight="bold"))
    steps_t = [
        f"Cut two faces, {2 * TW:g} × {TH:g}, from 12 mm plywood.",
        f"Arches: pin a string at one bottom corner of the arch,",
        f"swing {AW:g} cm up from the other corner; repeat from the",
        "other side. Where they cross is the point. Jigsaw them out.",
        "Glue the faces 12 apart with 10 cm spacer blocks;",
        "paint stone grey; a strip of moulding is the cornice.",
        "Screw it down through the platform top from below.",
    ]
    for i, s_ in enumerate(steps_t):
        b.append(t(px, sy + 30 + i * 23, s_, 15, INK2))
    sy2 = sy + 30 + len(steps_t) * 23 + 30
    b.append(t(px, sy2, "Building order", 20, INK, weight="bold"))
    order = [
        "1. Platforms: side rails and ribs on the floor, then the",
        "   front rails and towers screwed up through the top,",
        "   then the top on the ribs; grass glued, edges flush.",
        "2. Bridge: deck on its two ribs and three spacers; paint.",
        "3. Set up: bridge between the platforms, side boards",
        "   either side, level the bridge across (shims), L-brackets.",
        "4. Cables, strings and the cord; LED strings last.",
    ]
    for i, s_ in enumerate(order):
        b.append(t(px, sy2 + 30 + i * 23, s_, 15, INK2))
    b.append(t(40, Hd - 14, "Claude's drawing from the hole 7 build (holes/07-bridge/build.png); sizes in cm. Printed towers would look the same.", 12, INK3))
    return wrap_svg(Wd, Hd, "Hole 7: how it looks", b), Wd, Hd


if __name__ == "__main__":
    svg, w, h = look()
    render(svg, w, h, os.path.join(ROOT, "holes", "07-bridge", "look"))
