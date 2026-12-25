#!/usr/bin/env python3
"""Hole 2: does a 16-inch wheel fit the slots as cut, and how the wheel and the grass go in. One A4 page for the team.

Usage:  python3 tools/make_hole02_fit.py               the plan's wheel (16 x 2.125, not measured)
        python3 tools/make_hole02_fit.py 41.0 5.2      a real wheel: across, tyre width (cm). Prints the verdict only
Writes: holes/02-bike-wheels/wheel-fit.svg and .png

The slots come from make_skeleton_model.py, so this fails if the wood is changed and the wheel no longer fits. Sizes in cm.
How it works: the wheel stands on something 6.5 high, so 10 of it is below the top of the deck. The deeper it sits, the wider
it is where it passes through the wood; standing on the floor (16.5 deep) it would be 40.5 wide there, and the slot is 37.
The guides, the foam and the way the grass is cut are Claude's proposal of 25 Dec.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_skeleton_model as M  # noqa: E402
from make_yard_sheets import t, dim, render, wrap_svg, ROOT, INK, INK2, INK3  # noqa: E402

DECK, UNDER = M.DECK / 10, M.LEG / 10             # top and underside of the deck, above the floor
UP = 6.5                                          # what the wheel stands on: a clay brick laid flat, about 21.5 x 10.2 x 6.5
BRICK_L, BRICK_W = 21.5, 10.2
WHEEL, TYRE = 41.3, 5.4                           # the plan's wheel, 16 x 2.125: 30.5 + 2 x 5.4. NOT measured
RIM_IN = 14.0                                     # hub to the inside of the rim: an ESTIMATE (the tyre's seat is 15.25)
GRASS = 1.0                                       # the 10 mm pile on the buying list
GUIDE_L, GUIDE_H = 28.0, 8.0                      # eight strips, all from sheet 4's two leftover strips (11.5 and 14.6 x 120)
FLAP = 18.0                                       # the middle of the grass cut, where only spokes pass
SPARE = 0.3                                       # the least room wanted at each end of the slot
UP_OK = (6.0, 7.0)                                # what else the wheel can stand on
HELD = DECK - (UP + TYRE / 2)                      # with guides the tyre is held from its widest point, low down, to the top of the deck
SMALL, BIG = 38.0, 42.0                           # the wheel to buy: smaller leaves holes at the slot's ends, bigger rubs the side board
# name on the tyre -> (across, tyre width). Across = the rim's standard seat + 2 x the tyre's width, so a real one can differ by a cm
TYRES = [("16 × 1.75 (47-305)", 39.9, 4.7), ("16 × 2.125, the plan", WHEEL, TYRE), ("16 × 2.125 marked 57-305", 41.9, 5.7),
         ("16 × 1 3/8 (37-349), folding bike", 42.3, 3.7), ("14 × 2.125", 36.2, 5.4), ("18 × 2.125", 46.3, 5.4)]


def slots():
    """(box, tee-side x, y from the player's left, width along the lane, length across), as the carpenter cuts them."""
    out = []
    for p in M.collect()[2]:
        for c in p.cuts:
            if c.get("what") == "wheel slot":
                out.append((p.box, (c["u"] - c["a"] / 2) / 10, (p.W - c["v"] - c["b"] / 2) / 10, c["a"] / 10, c["b"] / 10))
    return out


def width(D, z, up=UP):
    """How wide the wheel is, z above the floor."""
    d = up + D / 2 - z
    return 2 * math.sqrt(max(0.0, (D / 2) ** 2 - d * d))


def inner(D, z, r=RIM_IN):
    return 2 * math.sqrt(max(0.0, r * r - (UP + D / 2 - z) ** 2))


def verdict(D, w, sl, sw, rail):
    """(fits, spare at each end of the slot, words). rail = from the rail to the middle of a slot beside it."""
    end = (sl - width(D, DECK)) / 2
    if end < 0:
        return False, end, "no: too wide for the slot"
    if D / 2 > rail + end:
        return False, end, "no: it hits the side board"
    if end < SPARE or w > sw - 0.2:
        return False, end, "no: too tight"
    if D < SMALL:
        return False, end, "no: too small, gaps at the ends"
    if D > BIG:
        return True, end, "just: it rubs the side board"
    return True, end, "yes, if you let some air out" if w > sw - 0.5 else "yes"


def lean(h, w, sw):
    """How far a tyre w wide can lean in a gap sw wide and h deep, in degrees (as a flat plate)."""
    a = 0.0
    while w / math.cos(math.radians(a)) + h * math.tan(math.radians(a)) < sw:
        a += 0.1
    return a


def check():
    S = slots()
    assert len(S) == 4, S
    sw, sl = S[0][3], S[0][4]
    assert all(abs(s[3] - sw) < 0.01 and abs(s[4] - sl) < 0.01 for s in S)
    y = [s[2] for s in S]
    rail = min(y) + sl / 2
    assert all(min(v, M.HOLES[2]()[0].W / 10 - v - sl) >= min(y) - 0.01 for v in y)
    ok, end, words = verdict(WHEEL, TYRE, sl, sw, rail)
    assert ok, words
    assert width(WHEEL, DECK, 0) > sl                                # so it does need something under it
    for up in UP_OK:                                                 # the wheels to buy still fit on a lower or higher support
        assert all((sl - width(D, DECK, up)) / 2 >= SPARE for D in (SMALL, WHEEL, BIG)) and up < UNDER - GUIDE_H, up
    for box, x, _, _, _ in S:                                        # a brick with its long side along the slot misses the cross pieces
        assert all(x + sw / 2 + BRICK_W / 2 <= c or x + sw / 2 - BRICK_W / 2 >= c + 1.2 for c in (0, 59.4, 118.8)), box
    # the guides stay clear of the cross pieces (0, 59.4 and 118.8 in every box, 1.2 thick) and of the brick
    for box, x, _, _, _ in S:
        for g in (x - 1.2, x + sw):
            assert all(g + 1.2 <= c or g >= c + 1.2 for c in (0, 59.4, 118.8)), (box, g)
    assert UNDER - GUIDE_H > UP
    assert 4 * GUIDE_L + 3 * 0.4 <= 120 and GUIDE_H <= 11.5          # four from each of sheet 4's leftover strips
    return sl, sw, rail


# ------------------------------------------------------------------ the drawing
WOOD, WOOD_D, FAINT = "#e3c9a0", "#8b6b3d", "#f3e8d5"
TURF, TURF_D, TY, STEEL, BRICK, FOAM, FILL = "#6fb35a", "#3f7f32", "#2b2f36", "#8d949e", "#c4735a", "#f2d45c", "#a98cc9"


def rect(x0, y0, x1, y1, fill, stroke="none", w=1, extra=""):
    return f'<rect x="{min(x0, x1):.1f}" y="{min(y0, y1):.1f}" width="{abs(x1 - x0):.1f}" height="{abs(y1 - y0):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def line(x0, y0, x1, y1, col=INK2, w=1.2, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{w}" {extra}/>'


def note(x, y, s, px, py, size=14, anchor="start"):
    """A label at (x, y) with a line to the thing it names."""
    sx = x - 5 if anchor == "start" else x + 5
    return line(sx, y - 5, px, py, INK3) + f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{INK2}"/>' + t(x, y, s, size, INK, anchor)


def tufts(x0, x1, y, k):
    n = max(1, int((x1 - x0) / (0.32 * k)))
    return "".join(line(x0 + (i + 0.5) * (x1 - x0) / n, y, x0 + (i + 0.5) * (x1 - x0) / n + (2 if i % 2 else -2), y - GRASS * k, TURF_D, 1.3) for i in range(n))


def front(ox, floor, k, sl, rail):
    """The first wheel, seen from the tee, cut through the slot. x = cm from the rail."""
    X, Z = (lambda v: ox + v * k), (lambda v: floor - v * k)
    R, c, hub, end = WHEEL / 2, rail, UP + WHEEL / 2, 50.0
    s0, s1 = rail - sl / 2, rail + sl / 2
    b = [line(X(-6), floor, X(end + 1), floor, INK, 2.5)]
    b.append(rect(X(s0), Z(UNDER), X(s1), Z(DECK), FAINT, WOOD_D, 0.8))                            # the slot's far edge
    b.append(rect(X(c - BRICK_L / 2), Z(0), X(c + BRICK_L / 2), Z(UP), BRICK, "#7d4433"))
    b.append(rect(X(c - GUIDE_L / 2), Z(UNDER - GUIDE_H), X(c + GUIDE_L / 2), Z(UNDER), FAINT, WOOD_D, 1.2, 'stroke-dasharray="6 4"'))
    seat = R - TYRE / 2
    for i in range(20):
        a = math.pi * 2 * (i + 0.5) / 20
        b.append(line(X(c + 1.6 * math.cos(a + 0.9)), Z(hub + 1.6 * math.sin(a + 0.9)), X(c + RIM_IN * math.cos(a)), Z(hub + RIM_IN * math.sin(a)), STEEL, 1.4))
    b.append(f'<circle cx="{X(c):.1f}" cy="{Z(hub):.1f}" r="{seat * k:.1f}" fill="none" stroke="{TY}" stroke-width="{TYRE * k:.1f}"/>')
    b.append(f'<circle cx="{X(c):.1f}" cy="{Z(hub):.1f}" r="{(RIM_IN + 0.6) * k:.1f}" fill="none" stroke="{STEEL}" stroke-width="{1.2 * k:.1f}"/>')
    b.append(f'<circle cx="{X(c):.1f}" cy="{Z(hub):.1f}" r="{1.9 * k:.1f}" fill="{STEEL}" stroke="{INK2}"/>')
    # the grass flap in front of the spokes, on its foam
    pad = [(-8, DECK), (8, DECK)] + [(x, max(DECK - 3.2, hub - math.sqrt(RIM_IN ** 2 - x * x))) for x in range(8, -9, -1)]
    b.append(f'<polygon points="{" ".join(f"{X(c + x):.1f},{Z(z):.1f}" for x, z in pad)}" fill="{FOAM}" stroke="#b2962a" stroke-width="0.8" fill-opacity="0.9"/>')
    b.append(rect(X(c - FLAP / 2), Z(DECK), X(c + FLAP / 2), Z(DECK + 0.3), TURF) + tufts(X(c - FLAP / 2), X(c + FLAP / 2), Z(DECK), k))
    for x0, x1 in ((0, s0), (s1, end)):
        b.append(rect(X(x0), Z(UNDER), X(x1), Z(DECK), WOOD, WOOD_D))
        b.append(rect(X(x0), Z(DECK), X(x1), Z(DECK + 0.3), TURF) + tufts(X(x0), X(x1), Z(DECK), k))
    b.append(rect(X(-1.2), Z(0), X(0), Z(M.RAIL / 10), WOOD, WOOD_D))
    gap = [(0, DECK + GRASS)] + [(rail - width(WHEEL, z) / 2, z) for z in [DECK + GRASS + i * 0.5 for i in range(19)]] + [(0, DECK + GRASS + 9)]
    b.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Z(z):.1f}" for x, z in gap)}" fill="{FILL}" stroke="#6d5491"/>')
    b.append(dim(X(c - R), Z(UP + WHEEL) - 14, X(c + R), Z(UP + WHEEL) - 14, f"{WHEEL} across, a whole wheel, not cut", -14, INK2, size=15))
    half = width(WHEEL, DECK) / 2
    b.append(dim(X(c - half), floor + 22, X(c + half), floor + 22, f"{2 * half:.1f} wide where it goes through the wood", 13, INK2, size=14))
    b.append(dim(X(s0), floor + 56, X(s1), floor + 56, f"{sl:g} slot, so {(sl - 2 * half) / 2:.1f} spare at each end", 13, WOOD_D, size=14))
    for x in (c - half, c + half):
        b.append(line(X(x), Z(DECK), X(x), floor + 26, INK3, 0.8, 'stroke-dasharray="3 4"'))
    xr = X(end) + 26
    b.append(dim(xr, Z(0), xr, Z(UP), f"{UP:g}", 15, INK2, size=14, side=-1))
    b.append(dim(xr, Z(UP), xr, Z(DECK), f"{DECK - UP:g} hidden", 15, INK2, size=14, side=-1))
    b.append(dim(xr, Z(DECK), xr, Z(UP + WHEEL), f"{UP + WHEEL - DECK:.1f} showing", 15, INK2, size=14, side=-1))
    b.append(line(X(c + R - 6), Z(UP + WHEEL), xr, Z(UP + WHEEL), INK3, 0.8, 'stroke-dasharray="3 4"'))
    b.append(note(X(-2.2), Z(29.5), "Filler", X(0.7), Z(DECK + 6), anchor="end"))
    b.append(note(X(41.5), Z(4.2), "Brick", X(c + BRICK_L / 2 - 1), Z(3.6)))
    b.append(note(X(41.5), Z(9.8), "Guide", X(c + GUIDE_L / 2 - 1), Z(9.0)))
    return b


def edge(ox, floor, k, sw):
    """The same wheel edge-on, cut through its middle. x = cm along the lane from the middle of the slot."""
    X, Z = (lambda v: ox + v * k), (lambda v: floor - v * k)
    h, top, e, hub = sw / 2, 27.0, 10.0, UP + WHEEL / 2
    b = [line(X(-e), floor, X(e), floor, INK, 2.5)]
    b.append(rect(X(-TYRE / 2), Z(UP + 2.7), X(TYRE / 2), Z(top), "#b9bdc4"))                              # the rest of the tyre, behind
    b.append(rect(X(-BRICK_W / 2), Z(0), X(BRICK_W / 2), Z(UP), BRICK, "#7d4433"))
    for s in (-1, 1):
        b.append(rect(X(s * h), Z(UNDER - GUIDE_H), X(s * (h + 1.2)), Z(UNDER), WOOD, WOOD_D))
        b.append(rect(X(s * h), Z(UNDER), X(s * e), Z(DECK), WOOD, WOOD_D))
        b.append(line(X(s * (h + 0.6)), Z(DECK), X(s * (h + 0.6)), Z(UNDER - 2.8), INK, 2.4) + line(X(s * (h + 0.3)), Z(DECK), X(s * (h + 0.9)), Z(DECK), INK, 3))
        b.append(rect(X(s * 0.45), Z(13.3), X(s * h), Z(DECK), FOAM, "#b2962a"))
        b.append(rect(X(s * 0.35), Z(DECK), X(s * e), Z(DECK + 0.3), TURF) + tufts(*sorted((X(s * 0.35), X(s * e))), Z(DECK), k))
    b.append(f'<circle cx="{X(0):.1f}" cy="{Z(UP + TYRE / 2):.1f}" r="{TYRE / 2 * k:.1f}" fill="{TY}"/>')
    b.append(rect(X(-1.4), Z(UP + TYRE - 0.5), X(1.4), Z(hub - RIM_IN), STEEL, INK2, 0.8))
    b.append(line(X(-0.1), Z(hub - RIM_IN), X(-1.1), Z(top), STEEL, 3) + line(X(0.1), Z(hub - RIM_IN), X(1.1), Z(top), STEEL, 3))
    b.append(rect(X(-e), Z(top) - 2, X(e), Z(top) + 1, "#fff"))
    b.append(dim(X(-h), Z(21.6), X(h), Z(21.6), "", 0, WOOD_D) + t(X(h) + 6, Z(21.6) + 5, f"slot {sw:g}", 14, WOOD_D))
    b.append(dim(X(-TYRE / 2), Z(24.2), X(TYRE / 2), Z(24.2), "", 0, INK2) + t(X(TYRE / 2) + 10, Z(24.2) + 5, f"tyre {TYRE}", 14, INK2))
    for s in (-1, 1):
        b.append(line(X(s * h), Z(21.6), X(s * h), Z(DECK + 1.1), WOOD_D, 0.8, 'stroke-dasharray="3 4"'))
    L = X(-e) - 4
    b.append(note(L, Z(20.4), "Grass flap", X(-1.8), Z(DECK + 0.6), anchor="end"))
    b.append(note(L, Z(14.0), "Foam, soft", X(-1.8), Z(15.0), anchor="end"))
    b.append(note(L, Z(9.6), "Guide, two screws", X(-h - 0.6), Z(9.6), anchor="end"))
    b.append(note(L, Z(3.4), "Brick, end on", X(-3.6), Z(3.4), anchor="end"))
    return b


def cut(ox, oy, k, sl, sw):
    """The cut in the grass, from above. The dashed line is the slot in the wood under it."""
    X, Y, win = (lambda v: ox + v * k), (lambda v: oy + v * k), (sl - FLAP) / 2
    b = [rect(X(-4), Y(-4.6), X(sl + 4), Y(sw + 4.6), TURF, TURF_D, 1, 'fill-opacity="0.55"')]
    for x0 in (0, sl - win):
        b.append(rect(X(x0), Y(0), X(x0 + win), Y(sw), "#fff", INK, 2))
        b.append(t(X(x0 + win / 2), Y(sw / 2) - 2, "cut out:", 14, INK, "middle", "bold") + t(X(x0 + win / 2), Y(sw / 2) + 15, "the tyre", 14, INK, "middle"))
    b.append(rect(X(win), Y(0), X(sl - win), Y(sw), TURF, WOOD_D, 1.4, 'stroke-dasharray="6 4" fill-opacity="0.9"'))
    b.append(line(X(win), Y(sw / 2), X(sl - win), Y(sw / 2), INK, 3))
    for y, s in ((sw / 4, -1), (3 * sw / 4, 1)):
        b.append(t(X(sl / 2), Y(y) + 5, "flap: fold it back onto the lane", 14, "#10300a", "middle"))
    for x in (win + 1.2, sl - win - 1.2):
        for s, y in ((-1, 0.9), (1, sw - 0.9)):
            b.append(line(X(x), Y(y), X(x), Y(y + s * 2.6), "#10300a", 2) + f'<path d="M{X(x) - 5:.1f} {Y(y + s * 2.6) - s * 8:.1f} L{X(x):.1f} {Y(y + s * 2.6):.1f} L{X(x) + 5:.1f} {Y(y + s * 2.6) - s * 8:.1f}" fill="none" stroke="#10300a" stroke-width="2"/>')
    yb = Y(sw + 4.6) + 18
    for a, c_ in ((0, win), (win, sl - win), (sl - win, sl)):
        b.append(dim(X(a), yb, X(c_), yb, f"{c_ - a:g}", 13, INK2, size=14))
    b.append(dim(X(sl + 4) + 16, Y(0), X(sl + 4) + 16, Y(sw), f"{sw:g}", 14, INK2, size=14, side=-1))
    return b


def table(x, y, sl, sw, rail):
    cols = [0, 262, 340, 470, 540]
    b = [t(x + c, y, s, 13, INK2, weight="bold") for c, s in zip(cols, ("On the tyre's side", "Across", "Wide at the wood", "Tyre", f"Fits a {sl:g} × {sw:g} slot?"))]
    for i, (name, D, w) in enumerate(TYRES):
        yy = y + 25 * (i + 1)
        ok, end, words = verdict(D, w, sl, sw, rail)
        b.append(line(x, yy - 17, x + 730, yy - 17, "#d5d9e0", 1))
        b += [t(x + c, yy, s, 14, INK if c != cols[4] else ("#2d6b22" if ok else "#a3341f"), weight="bold" if "plan" in name or c == cols[4] else "normal")
              for c, s in zip(cols, (name, f"{D:.1f}", f"{width(D, DECK):.1f}", f"{w:g}", words))]
    return b


def page(sl, sw, rail):
    lean0, lean1 = lean(M.T / 10, TYRE, sw), lean(HELD, TYRE, sw)
    w, h = 1240, 1754
    b = [t(50, 56, "Hole 2: putting in the wheels and the grass", 32, INK, weight="bold"),
         t(50, 86, "All in cm. No wheel is cut, and the carpenter's slots don't change. Drawn for a 16 × 2.125 wheel: PLAN SIZES, nobody has measured a real one yet.", 15, INK2),
         t(50, 128, "From the tee: a wheel beside the rail, cut through its slot", 18, INK, weight="bold"),
         t(880, 128, "The same wheel, edge on", 18, INK, weight="bold")]
    b += front(120, 700, 11.0, sl, rail)
    b += edge(1040, 700, 16.0, sw)
    b += [t(790, 754, f"Without guides only {M.T / 10:g} of wood holds it: it could lean", 14, INK2),
          t(790, 773, f"about {lean0:.0f}°. With guides about {lean1:.0f}°, and the foam", 14, INK2), t(790, 792, "takes up the rest (worked out, not tested).", 14, INK2)]
    b += [t(50, 836, "Cutting the grass, from above: the slot in the wood is your template", 18, INK, weight="bold")]
    b += cut(110, 916, 13.6, sl, sw)
    b += [t(760, 878, "Why fold the flaps back, not push them down:", 15, INK, weight="bold"),
          t(760, 900, f"the tyre is {TYRE} and the slot {sw:g}, so grass folded", 15, INK), t(760, 920, "down into the slot would jam the wheel.", 15, INK),
          t(760, 952, "Why the flaps matter:", 15, INK, weight="bold"), t(760, 974, "without them the slot is open beside the spokes,", 15, INK),
          t(760, 994, "and a ball stops in it.", 15, INK),
          t(760, 1026, f"Cut each end opening 8 long first, then trim it to the", 15, INK), t(760, 1046, f"real tyre: the {(sl - FLAP) / 2:g} comes from a guess at the rim.", 15, INK)]
    y = 1126
    b.append(t(50, y, "At the workshop", 18, INK, weight="bold"))
    shop = ["1  Measure a real wheel: 38 to 42 across, tyre 5.5 at most (5.8 with some air let out), and 36 at most across at 10 up from the floor.",
            f"2  Cut 8 guides, {GUIDE_L:g} × {GUIDE_H:g}, from hole 2's leftover. Stand each box on its side. Hold a guide under the deck along each long side of every slot,",
            "    0.1 back from its edge. Drill first, then two 4 × 40 screws down through the deck into it, heads sunk. (Any 12 mm offcut will do.)",
            "3  Try every wheel in its slot, on a brick: about 31 should show. Lift them out to travel.",
            "4  With a wheel in place, measure the gap from the tyre to the side board at hub height. Give Claude that, the width across and the tyre's width:",
            "    it re-makes the file for the three fillers. Print them (about 2 hours)."]
    b += [t(50, y + 25 + 21 * i, s, 15, INK) for i, s in enumerate(shop)]
    y += 170
    b.append(t(50, y, "At the venue", 18, INK, weight="bold"))
    venue = ["5  Set the boxes down. Two people tip each one, a third slides a brick under each slot (6.5 high; 6 to 7 is fine), its long side along the slot.",
             "    Turned the other way it hits a cross piece and the box can't sit down. Look down each slot, nudge the brick to the middle, then join the boxes.",
             "6  Roll the grass over the whole lane, slots too. Carpet tape under it all round every slot, 0.5 back from the edge so a tyre can't catch it.",
             "7  Feel for the slot. Cut the middle line first, then cut out the two ends. Fold the two flaps back onto the lane and hold them with tape.",
             "8  Drop the wheel in until it sits on the brick. Squash soft foam, about 16 × 3 × 3, down each side of the spokes, level with the wood, until it stands straight.",
             "9  Fold the flaps down onto the foam, up to the spokes, and stick them with carpet tape.",
             "10  Wheels 1, 3 and 4: fix each filler with two 4 × 30 screws through the side board. Push a ball at the spokes: if it sticks, weave in black zip ties.",
             "11  Shake each wheel, then putt 10 balls at it. None should stop in the slot or go through."]
    b += [t(50, y + 25 + 21 * i, s, 15, INK) for i, s in enumerate(venue)]
    y += 212
    b.append(t(50, y, "Will our wheel fit? Read the size on the tyre's side", 18, INK, weight="bold"))
    b += table(50, y + 28, sl, sw, rail)
    b += [t(820, y + 53 + 22 * i, s, 14, INK2) for i, s in enumerate((
        "Worked out from the size on the tyre (the rim's", "standard seat plus two tyres). Real tyres can differ", "by about 1 cm (estimate), so measure.",
        "Front wheels are best: no cog or brake arm. Keep the", "tyre on, firm enough to hold its shape."))]
    b.append(t(50, h - 40, "Guides, foam and grass cut: Claude's proposal, 25 Dec, for the team to OK. Sizes: tools/make_hole02_fit.py.", 13, INK3))
    return wrap_svg(w, h, "Hole 2: putting in the wheels and the grass", b), w, h


def main():
    sl, sw, rail = check()
    a = [float(v) for v in sys.argv[1:3]]
    if len(a) == 2:
        ok, end, words = verdict(*a, sl, sw, rail)
        print(f"{a[0]} across, tyre {a[1]}: {words}. {width(a[0], DECK):.1f} wide at the wood, slot {sl:g} × {sw:g}, {end:.1f} spare at each end, "
              f"{rail - a[0] / 2:.1f} from the side board at hub height, {UP + a[0] - DECK:.1f} showing")
        return
    render(*page(sl, sw, rail), os.path.join(ROOT, "holes", "02-bike-wheels", "wheel-fit"))
    for name, D, w in TYRES:
        print(name, "|", *verdict(D, w, sl, sw, rail))
    big = max(d / 10 for d in range(360, 460) if verdict(d / 10, 5.0, sl, sw, rail)[0])
    print(f"slot {sl:g} x {sw:g}; biggest wheel that fits {big}; lean without guides {lean(M.T / 10, TYRE, sw):.1f}, with {lean(HELD, TYRE, sw):.1f}; "
          f"grass openings {inner(WHEEL, DECK) / 2:.1f} to {width(WHEEL, DECK + GRASS) / 2:.1f} from the middle")


if __name__ == "__main__":
    main()
