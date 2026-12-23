#!/usr/bin/env python3
"""The simple version (22 Dec; decks raised to 165 and holes 108 on 23 Dec): holes 1-8 as bare plywood skeletons, for a carpenter with little time. Sizes in mm.

Usage:  python3 tools/make_skeleton_model.py
Writes: for-the-carpenter/skeleton/skeleton-parts.json   every piece, its cut size, cut-outs and place in 3D
        for-the-carpenter/skeleton/skeleton-cut-list.csv the same cut list, for a spreadsheet

Every size lives here; make_skeleton_pack.py draws the manuals from it. The idea is ONE box, used everywhere:
  * side boards 265 high stand on the floor, so one board is both the leg and the rail (it was a rib, a rail and a plate);
  * cross pieces 153 high stand on the floor between them, so a load goes straight down to the floor, not into screws;
  * a 12 mm deck lies on the cross pieces: its top is 165 above the floor and 100 below the rail tops.
Hole 5 is the exception: its lane lies on the floor and its ramp already climbs to 272, so it keeps its heights.
There are no lengthwise ribs, end caps, splice plates, cleats, skins or boxes under the cups.

Axes in every hole: x along the way you play, y to the player's left, z up. All plywood is 12 mm.
The script fails if two pieces overlap, a deck has no support, a span is over 757, or a cup, slot or wheel hits a cross piece.
Hole 7's bridge is the other exception (the team, 23 Dec: a San Francisco bridge in plywood, nothing sticking out beside it): it hangs
on two ribs under its edges, and the ribs hang on two towers that stand on the floor.
"""
import csv, json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "for-the-carpenter", "skeleton")
T, LEG, RAIL = 12, 153, 265         # plywood, cross piece height, side board height (88 and 200 until 23 Dec)
DECK = LEG + T                      # 165: top of every deck (the team, 23 Dec; was 100)
MAX_SPAN = 757
CUP = 108                           # agreed with the carpenter, 23 Dec (was 111). 110 mm pipe no longer fits through it
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

NAMES = {1: "Statue of Liberty", 2: "Bike Wheels", 3: "Loop", 4: "Subway Car", 5: "Arcade Board", 6: "Pipes",
         7: "Bridge", 8: "Midnight Pinball"}
OLD_COUNT = {1: 23, 2: 46, 3: 30, 4: 95, 5: 52, 6: 60, 7: 27, 8: 27}      # pieces on the 22 Dec cut list (12 + 3.6 mm)


def add(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


class Piece:
    """A flat board: outline (u, v) from corner o along unit vectors U and V, 12 thick along N = U x V."""

    def __init__(self, hole, box, kind, L, W, o, U, V, outline=None, cuts=(), push=(0, 0, 0), note=""):
        self.hole, self.box, self.kind, self.L, self.W = hole, box, kind, L, W
        self.o, self.U, self.V, self.N = o, U, V, cross3(U, V)
        self.outline = outline or [(0, 0), (L, 0), (L, W), (0, W)]
        self.cuts, self.push, self.note, self.letter = list(cuts), push, note, "?"

    def at(self, u, v, n=0.0):
        return tuple(self.o[i] + u * self.U[i] + v * self.V[i] + n * self.N[i] for i in range(3))

    def local(self, p):
        d = tuple(p[i] - self.o[i] for i in range(3))
        return tuple(sum(d[i] * A[i] for i in range(3)) for A in (self.U, self.V, self.N))

    def inside(self, p, eps=0.6):
        u, v, n = self.local(p)
        if not (eps < n < T - eps) or not in_poly(self.outline, u, v):
            return False
        return not any(in_poly(cut_poly(c), u, v) for c in self.cuts)


def in_poly(poly, x, y):
    ok = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            ok = not ok
    return ok


def cut_poly(c, n=40):
    if c["shape"] == "round":
        return [(c["u"] + c["d"] / 2 * math.cos(2 * math.pi * i / n), c["v"] + c["d"] / 2 * math.sin(2 * math.pi * i / n))
                for i in range(n)]
    u, v, a, b = c["u"], c["v"], c["a"] / 2, c["b"] / 2
    return [(u - a, v - b), (u + a, v - b), (u + a, v + b), (u - a, v + b)]


def hole_(u, v, d=CUP, what="cup"):
    return dict(shape="round", u=u, v=v, d=d, what=what)


def slot(u0, u1, v0, v1, what):
    return dict(shape="square", u=(u0 + u1) / 2, v=(v0 + v1) / 2, a=u1 - u0, b=v1 - v0, what=what)


# ------------------------------------------------------------------ the standard box ----------------------------
def deck(h, box, x0, L, W, cuts=(), z=DECK, name="Deck"):
    """W is centred on y = 0. Cuts are given as (u from the tee end, v from the LEFT edge as you play)."""
    return Piece(h, box, name, L, W, (x0, -W / 2, z - T), X, Y,
                 cuts=[dict(c, v=W - c["v"]) for c in cuts], push=(0, 0, 330))


def crosspiece(h, box, x, W, H=LEG, name="Cross piece", z=0):
    """Across the lane, standing on the floor; x is its tee-side face."""
    return Piece(h, box, name, W, H, (x, -W / 2, z), Y, Z)


def side(h, box, x0, L, W, s, H=RAIL, name="Side board", outline=None):
    """s = +1 the player's left, -1 the right. Outside the deck, on the floor."""
    if s > 0:                                       # N = U x V must point along the thickness: U = -x here
        return Piece(h, box, name, L, H, (x0 + L, W / 2, 0), (-1, 0, 0), Z, push=(0, 260, 0),
                     outline=[(L - u, v) for u, v in reversed(outline)] if outline else None)
    return Piece(h, box, name, L, H, (x0, -W / 2, 0), X, Z, push=(0, -260, 0), outline=outline)


def end(h, box, x, W, at_tee, H=RAIL, name="End board", push=230):
    """Covers the ends of both side boards. x is the face that touches the deck."""
    return Piece(h, box, name, W + 2 * T, H, (x - T if at_tee else x, -W / 2 - T, 0), Y, Z,
                 push=(-push if at_tee else push, 0, 0))


def std(h, box, x0, L, W, crosses, cuts=(), H=RAIL, z=DECK, side_name="Side board", cross_name="Cross piece", deck_name="Deck"):
    return [deck(h, box, x0, L, W, cuts, z, deck_name)] + [side(h, box, x0, L, W, s, H, side_name) for s in (1, -1)] + \
           [crosspiece(h, box, x0 + c, W, z - T, cross_name) for c in crosses]


def tilted(h, box, name, L, W, x0, z0, ang, cuts=()):
    """A ramp: its top face starts at (x0, z0) and rises at ang radians along +x (falls if ang < 0)."""
    c, s = math.cos(ang), math.sin(ang)
    return Piece(h, box, name, L, W, (x0 + T * s, -W / 2, z0 - T * c), (c, 0, s), Y,
                 cuts=[dict(k, v=W - k["v"]) for k in cuts], push=(0, 0, 330))


TAXI = [(0, 0), (300, 0), (300, 50), (240, 50), (210, 100), (90, 100), (60, 50), (0, 50)]      # straight lines only
TAXIS = ((2450, -300), (2950, 0))                                                              # tee-side face, right end: by the right rail, then the left
# hole 6: the board that hides where the balls come out, with a felt curtain under it. One plain strip across the top: posts between
# three openings could hold a ball (review, 24 Dec). It clears the half pipes underneath.
EXIT_Z = 305
FLOOR_FALL = 5.4 / 65                                         # how the box floor falls, per mm along the box: under the low half pipe all the way
FLOOR_TOP = lambda x: DECK + 61.8 - (x - 1250) * FLOOR_FALL   # its top face: 3 under the inside of that pipe
# hole 7: the San Francisco bridge
TOWERS, TOWER_H, LEG_W, RIB = (1000, 2200), 600, 60, 60       # where the towers stand, how far above the deck, how deep a leg and a rib are
BARS = (LEG - RIB - 40, DECK + 180, DECK + 350, DECK + 490)   # the bottom of each crossbar: one under the ribs, three above the deck


# ------------------------------------------------------------------ the eight holes -----------------------------
def hole1():
    h, P = 1, []
    P += [Piece(h, "Lane", "Lane base", 1500, 624, (0, -312, 0), X, Y),
          Piece(h, "Lane", "Lane end board", 624, 100, (0, -312, T), Y, Z, push=(-160, 0, 160))]
    for s in (1, -1):
        p = side(h, "Lane", 12, 1488, 600, s, 100, "Lane side board")
        p.o = add(p.o, (0, 0, T))
        p.push = (0, s * 200, 160)
        P.append(p)
    a = math.atan2(DECK - T, 750)                                 # 11.5 deg: the same 750 run, up to the higher island
    under = lambda x: math.floor(T + x * math.tan(a) - T / math.cos(a))       # the ramp's underside, x from its low end
    r = tilted(h, "Ramp", "Ramp", 762, 600, 1500, T, a)
    P += [r, crosspiece(h, "Ramp", 1500 + 370, 600, under(370), "Low ramp support"),
          crosspiece(h, "Ramp", 1500 + 736, 600, under(736), "High ramp support")]
    P += [side(h, "Ramp", 1500, 750, 600, s, RAIL, "Ramp side", [(0, 0), (750, 0), (750, RAIL), (0, 112)]) for s in (1, -1)]
    x0, c = 2250, 300
    octo = [(c, 0), (1200 - c, 0), (1200, c), (1200, 1200 - c), (1200 - c, 1200), (c, 1200), (0, 1200 - c), (0, c)]
    top = deck(h, "Island", x0, 1200, 1200, [hole_(950, 600)], name="Island top")
    top.outline = octo
    P.append(top)
    P += [crosspiece(h, "Island", x0 + d, 836, name="Island cross piece") for d in (170, 594, 1018)]
    for s in (1, -1):
        p = side(h, "Island", x0 + 170, 860, 836, s, LEG, "Island long piece")
        p.push = (0, s * 200, 0)
        P.append(p)
    return P


def hole2():
    W = 1200
    wheel = {1: [slot(1102, 1162, 26, 396, "wheel slot")], 2: [slot(714, 774, 415, 785, "wheel slot")],
             3: [slot(295, 355, 804, 1174, "wheel slot"), slot(1095, 1155, 26, 396, "wheel slot")], 4: [hole_(738, 600)]}
    P = []
    for i in range(1, 5):
        P += std(2, f"Box {i}", 1200 * (i - 1), 1200, W, (0, 594, 1188), wheel[i], deck_name=f"Deck, box {i}")
    return P + [end(2, "Box 1", 0, W, True), end(2, "Box 4", 4800, W, False)]


def hole3():
    W, L1, L2 = 600, 1720, 1580
    n1, n2 = slot(L1 - 230, L1, 165, 435, "loop notch"), slot(0, 230, 165, 435, "loop notch")
    P = std(3, "Box 1", 0, L1, W, (0, 757, L1 - 206, L1 - 36), [n1], deck_name="Deck, box 1", side_name="Side board, box 1")
    P += std(3, "Box 2", L1, L2, W, (24, 194, 884, L2 - T), [n2, hole_(1400, 470)], deck_name="Deck, box 2",
             side_name="Side board, box 2")
    P += [end(3, "Box 1", 0, W, True), end(3, "Box 2", L1 + L2, W, False)]
    for x, y in TAXIS:                                            # two boards glued face to face make one taxi, standing across the road
        P += [Piece(3, "Taxis", "Taxi half", 300, 100, (x + k * T, y, DECK), Y, Z, outline=TAXI, push=(k * 60 - 30, 0, 330)) for k in (0, 1)]
    return P


def hole4():
    W, H = 600, DECK + 250                                       # the walls still stand 250 above the floor of the car
    poles = {1: [(750, 300), (1100, 390)], 2: [(450, 390), (800, 210)], 3: [(100, 390), (500, 300)]}
    P = []
    for i in range(1, 4):
        cuts = [hole_(u, v, 21, "pole hole") for u, v in poles[i]] + ([hole_(900, 300)] if i == 3 else [])
        x0 = 1200 * (i - 1)
        P += std(4, f"Box {i}", x0, 1200, W, (0, 594, 1188), cuts, H, side_name="Side wall", deck_name=f"Deck, box {i}")
        for s in (1, -1):
            yo = 300 - 90 if s > 0 else -300                       # bench 90 deep against each wall
            P.append(Piece(4, f"Box {i}", "Bench top", 1200, 90, (x0, yo, DECK + 88), X, Y, push=(0, 0, 640)))
            yf = 300 - 90 if s > 0 else -300 + 90 - T
            P.append(Piece(4, f"Box {i}", "Bench front", 1200, 88, (x0, yf + T, DECK), X, Z, push=(0, 0, 480)))
    return P + [end(4, "Box 1", 0, W, True, H, "End wall"), end(4, "Box 3", 3600, W, False, H, "End wall")]


def hole5():
    h, W, P = 5, 800, []
    P += [Piece(h, "Lane", "Lane base", 1180, 824, (0, -412, 0), X, Y),
          Piece(h, "Lane", "Lane end board", 824, 100, (0, -412, T), Y, Z, push=(-160, 0, 160))]
    for s in (1, -1):
        p = side(h, "Lane", 12, 1168, W, s, 100, "Lane side board")
        p.o = add(p.o, (0, 0, T))
        p.push = (0, s * 200, 160)
        P.append(p)
    a = math.radians(12)
    cups = [(1160, 380, 1), (1010, 550, 2), (890, 240, 3), (720, 620, 4), (650, 105, 5), (460, 350, 6)]
    P.append(tilted(h, "Ramp box", "Ramp", 1250, W, 1180, T, a, [hole_(u, v, what=f"hole {n}") for u, v, n in cups]))
    P += [crosspiece(h, "Ramp box", 1180 + 537, W, 113, "Low ramp support"),
          crosspiece(h, "Ramp box", 1180 + 1208, W, 256, "High ramp support")]
    P += [side(h, "Ramp box", 1180, 1360, W, s, 372, "Ramp side", [(0, 0), (1360, 0), (1360, 372), (0, 112)]) for s in (1, -1)]
    P.append(Piece(h, "Ramp box", "Ball tray", 800, 125, (1180 + 1222 + 125, -400, 180), Y, (-1, 0, 0), push=(60, 0, 420)))
    P.append(Piece(h, "Ramp box", "Back board", 980, 800, (1180 + 1348 + T, -400, 0), Z, Y, push=(360, 0, 0),
                   outline=[(0, 0), (800, 0), (980, 400), (800, 800), (0, 800)]))
    return P


def hole6():
    """x = along the tee leg, then the green turns to the player's RIGHT (-y)."""
    h, W, P = 6, 600, []
    up = DECK - 100                                               # the whole hole rises together, so it plays the same
    P += std(h, "Tee box", 0, 1200, W, (0, 594, 1188), (), 340 + up, 240 + up, "Tee side board", "Tall cross piece")
    P.append(end(h, "Tee box", 0, W, True, 340 + up, "Tee end board"))
    bx = "Tunnel box"
    P += [side(h, bx, 1200, 700, W, s, 370 + up, "Tunnel side") for s in (1, -1)]
    P.append(Piece(h, bx, "Tunnel front", 600, 370 + up, (1200, -300, 0), Y, Z, push=(-190, 0, 0),
                   cuts=[hole_(v, 295 + up, what="tunnel mouth") for v in (120, 300, 480)]))
    # the box floor, 2 short at each side so it lifts out: the right mouth's half pipe lies on it under the other two, and a ball that hops out of a pipe rolls down it to the green
    P += [tilted(h, bx, "Box floor", 685, W - 4, 1214, FLOOR_TOP(1214), -math.atan(FLOOR_FALL)), crosspiece(h, bx, 1212 + 12, W, 215, "Floor support"),
          crosspiece(h, bx, 1900 - 16, W, LEG)]
    P.append(Piece(h, bx, "Stop board", 210, 120, (1280, -300, DECK + 145), Y, Z, push=(0, -600, 0)))      # a hard putt into the right mouth hits its foam and drops
    P.append(Piece(h, bx, "Lid", 700, 624, (1200, -312, 370 + up), X, Y, push=(0, 0, 640)))
    P.append(Piece(h, bx, "Exit board", 600, 370 + up - EXIT_Z, (1884, -300, EXIT_Z), Y, Z, push=(330, 0, 0)))
    # the green: two standard decks lying across; long side along -y. u runs from the corner (y = +300) to the far end.
    x0 = 1900
    for i, cuts in ((1, ()), (2, [hole_(700, 300)])):
        y0 = 300 - 1200 * (i - 1)
        P.append(Piece(h, f"Green {i}", f"Deck" if i == 1 else "Deck, green 2", 1200, W, (x0 + W, y0, LEG), (0, -1, 0), (-1, 0, 0),
                       cuts=[dict(c, v=c["v"]) for c in cuts], push=(0, 0, 330)))
        P[-1].N = (0, 0, 1)
        for d in (0, 594, 1188):
            P.append(Piece(h, f"Green {i}", "Cross piece", W, LEG, (x0 + W, y0 - d - T, 0), (-1, 0, 0), Z))
            P[-1].N = (0, 1, 0)
        P.append(Piece(h, f"Green {i}", "Side board", 1200, RAIL, (x0 + W, y0 - 1200, 0), Y, Z, push=(260, 0, 0)))
    P.append(Piece(h, "Green 2", "Side board", 1200, RAIL, (x0 - T, -2100, 0), Y, Z, push=(-260, 0, 0)))
    P.append(Piece(h, "Green 1", "Short side board", 588, RAIL, (x0 - T, -900, 0), Y, Z, push=(-260, 0, 0)))
    P.append(Piece(h, "Green 1", "Corner end board", 612, RAIL, (x0 + 612, 300, 0), (-1, 0, 0), Z, push=(0, 260, 0)))
    P[-1].N = (0, 1, 0)
    P.append(Piece(h, "Green 2", "End board", 624, RAIL, (x0 - T, -2100 - T, 0), X, Z, push=(0, -260, 0)))
    P[-1].N = (0, 1, 0)
    r = math.sqrt(0.5)                                            # the 45 deg corner board, standing on the deck
    P.append(Piece(h, "Green 1", "Angled board", 424, 100, (x0 + W - 300, 300, DECK), (r, -r, 0), Z, push=(0, 0, 560)))
    g, up2 = DECK + 10, (0, 0, 480)                               # the obstacles stand on the grass, level with the rails (round 4, the team, 17 Dec)
    P += [Piece(h, "Green 1", "Wall", 360, 90, (x0, 106, g), X, Z, push=up2),
          Piece(h, "Green 1", "Kicker", 170, 90, (2015.8, -155.8, g), (r, r, 0), Z, push=up2),
          Piece(h, "Green 1", "Bank", 311, 90, (2280, -280, g), (r, -r, 0), Z, push=up2),
          Piece(h, "Green 1", "Bank back", 220, 90, (2280, -268, g), X, Z, push=up2)]
    return P


def hole7():
    h, W, P = 7, 800, []
    P += std(h, "Tee box", 0, 700, W, (0, 688), (), side_name="Tee side board", deck_name="Tee deck")
    P.append(end(h, "Tee box", 0, W, True))
    bx, x0, L = "Bridge box", 700, 1800
    P.append(Piece(h, bx, "Bridge", L, 200, (x0, -100, LEG), X, Y, push=(0, 0, 30)))
    P += [side(h, bx, x0, L, W, s, 200, "Long side board") for s in (1, -1)]       # 200 is enough: they only catch a ball that fell
    P += [crosspiece(h, bx, x, W) for x in (x0, x0 + L - T)]
    P += [Piece(h, bx, "Bridge rib", L - 30, RIB, (x0 + 15, y, LEG - RIB), X, Z) for y in (100, -100 + T)]       # flush with the bridge's edges; 3 short of the end cross pieces, so it drops in
    for x in (TOWERS[0], (TOWERS[0] + TOWERS[1]) / 2, TOWERS[1]):                  # flat on the floor: they hold the long sides, out of sight
        P.append(Piece(h, bx, "Floor strip", W, 100, (x + 50, -W / 2, 0), Y, (-1, 0, 0)))
        P += [Piece(h, bx, "Corner block", 100, 100, (x + s * T / 2, s * W / 2, T), (0, -s, 0), Z, outline=[(0, 0), (100, 0), (0, 100)]) for s in (1, -1)]
    for x in TOWERS:                                                               # a leg is two strips glued face to face, against the bridge's edge
        for y, out in ((100, 1), (100 + T, 1.6), (-100 - T, -1), (-100 - 2 * T, -1.6)):
            P.append(Piece(h, bx, "Tower leg half", DECK - T + TOWER_H, LEG_W, (x - LEG_W / 2, y, T), Z, X, push=(0, out * 90, 0)))
        P += [Piece(h, bx, "Tower bar", 200, 40, (x - T / 2, -100, z), Y, Z) for z in BARS]
    P += std(h, "Goal box", 2500, 1100, W, (0, 394, 1088), [hole_(550, 400)], side_name="Goal side board", deck_name="Goal deck")
    P.append(end(h, "Goal box", 3600, W, False))
    return P


def hole8():
    P = []
    for i in (1, 2):
        P += std(8, f"Box {i}", 1200 * (i - 1), 1200, 800, (0, 594, 1188), [hole_(1000, 400)] if i == 2 else (),
                 deck_name=f"Deck, box {i}")
    return P + [end(8, "Box 1", 0, 800, True), end(8, "Box 2", 2400, 800, False)]


HOLES = {1: hole1, 2: hole2, 3: hole3, 4: hole4, 5: hole5, 6: hole6, 7: hole7, 8: hole8}


# ------------------------------------------------------------------ checks -------------------------------------
def samples(p):
    """Points inside the board: a 20 mm grid near the surfaces, enough to catch a 2 mm clash at an edge."""
    us = [q[0] for q in p.outline]
    vs = [q[1] for q in p.outline]

    def line(a, b):
        n = max(2, int((b - a) / 24))
        return [a + 1.0, b - 1.0] + [a + (b - a) * i / n for i in range(1, n)]
    for u in line(min(us), max(us)):
        for v in line(min(vs), max(vs)):
            if in_poly(p.outline, u, v) and not any(in_poly(cut_poly(c), u, v) for c in p.cuts):
                for n in (1.0, 6.0, 11.0):
                    yield p.at(u, v, n)


def bbox(p):
    c = [p.at(u, v, n) for u, v in p.outline for n in (0, T)]
    return [(min(q[i] for q in c), max(q[i] for q in c)) for i in range(3)]


def check_bridge(P, br):
    """The ribs touch the bridge's underside and its edges, and each tower's legs touch both ribs and stand on a floor strip."""
    of = lambda k: [bbox(q) for q in P if q.kind == k]
    ribs, legs, strips, bars, b = of("Bridge rib"), of("Tower leg half"), of("Floor strip"), of("Tower bar"), bbox(br)
    ok = lambda u, v: abs(u - v) < 0.5
    bad = [] if len(ribs) == 2 and all(ok(r[2][1], b[2][0]) for r in ribs) and ok(ribs[0][1][1], b[1][1]) and ok(ribs[1][1][0], b[1][0]) else ["the ribs don't meet the bridge"]
    for x in TOWERS:
        mine = [g for g in legs if g[0][0] < x < g[0][1]]
        if not (len(mine) == 4 and any(ok(g[1][0], ribs[0][1][1]) for g in mine) and any(ok(g[1][1], ribs[1][1][0]) for g in mine)):
            bad.append(f"the tower at {x} doesn't touch both ribs")
        if not all(ok(g[2][0], T) for g in mine) or not any(s[0][0] < x - LEG_W / 2 and s[0][1] > x + LEG_W / 2 for s in strips):
            bad.append(f"the tower at {x} doesn't stand on its floor strip")
        if not any(ok(a[2][1], ribs[0][2][0]) for a in bars if a[0][0] < x < a[0][1]):
            bad.append(f"no crossbar under the ribs at {x}")
    return bad


def check(h, P):
    bad, bb = [], [bbox(p) for p in P]
    for i, p in enumerate(P):
        if bb[i][2][0] < -0.5:
            bad.append(f"{p.kind} goes {bb[i][2][0]:.1f} below the floor")
        near = [q for j, q in enumerate(P) if j != i and all(bb[i][k][0] < bb[j][k][1] - 0.7 and bb[j][k][0] < bb[i][k][1] - 0.7
                                                             for k in range(3))]
        if near:
            for pt in samples(p):
                hit = next((q for q in near if q.inside(pt)), None)
                if hit:
                    bad.append(f"{p.box} {p.kind} overlaps {hit.box} {hit.kind} near ({pt[0]:.0f}, {pt[1]:.0f}, {pt[2]:.0f})")
                    break
    stand = [(p, b) for p, b in zip(P, bb) if b[2][0] < 0.5 and b[2][1] - b[2][0] > 30]
    for i, p in enumerate(P):
        if abs(p.N[2]) < 0.9 or bb[i][2][0] < 1 or p.kind in ("Lid", "Ball tray", "Bench top"):
            continue
        if p.kind == "Box floor":                                # its low end sits on 8 of packing, so it meets the grass
            tops = {q.kind: (b[2][1], p.local((sum(b[0]) / 2, 0, b[2][1]))[2]) for q, b in stand if q.box == p.box}
            bad += [f"the box floor misses its {k}" for k, lo in (("Floor support", -1.5), ("Cross piece", -9.5)) if not lo < tops[k][1] < 0.6]
            continue
        if (h, p.kind) == (7, "Bridge"):
            bad += check_bridge(P, p)
            continue
        # what holds it up: standing pieces whose top edge is within 3 of its underside, inside its outline
        L = p.L
        at = [] if h != 1 or p.kind != "Island top" else []
        for q, b in stand:
            c = tuple((b[k][0] + b[k][1]) / 2 for k in range(2))
            u, v, n = p.local((c[0], c[1], b[2][1]))
            long_ = abs(sum(q.U[k] * p.V[k] for k in range(3))) > 0.9
            if long_ and -13 < u < L + 13 and -4 < n < 1.5:
                at.append(u)
        if p.kind == "Ramp":
            at.append(0)                                         # its low edge lies on the floor
        at = sorted(at)
        if not at:
            bad.append(f"{p.box} {p.kind} has nothing under it")
            continue
        spans = [at[0]] + [b - a for a, b in zip(at, at[1:])] + [L - at[-1]]
        if max(spans[1:-1] or [0]) > MAX_SPAN + 0.5 or spans[0] > 180 or spans[-1] > 190:
            bad.append(f"{p.box} {p.kind}: supports at {[round(a) for a in at]} of {L}")
        for c in p.cuts:
            if c["what"] in ("loop notch",):
                continue                                          # the printed base rests on, and screws to, those cross pieces
            half = c["d"] / 2 if c["shape"] == "round" else c["a"] / 2
            for a in at:
                if a > 0 and abs(a - c["u"]) < half + T / 2 + 2:
                    bad.append(f"{p.box} {p.kind}: the {c['what']} at {c['u']} is over the cross piece at {a:.0f}")
    return bad


# ------------------------------------------------------------------ letters: same letter = same piece -----------
LETTERS, GONE = "ABCDEFGHJKLMNPQRSTUVWXYZ", {6: "EL"}       # letters of pieces that aren't needed any more are never used again
LATE = ("Taxi half", "Exit board", "Bridge rib", "Floor strip", "Tower leg half", "Corner block", "Tower bar")      # added 24 Dec: last, so no older letter moved
LATER = ("Box floor", "Floor support", "Stop board", "Wall", "Kicker", "Bank", "Bank back")            # and hole 6's crossing pipes, the same day


def key(p):
    return (p.kind, round(p.L), round(p.W), json.dumps(p.cuts, sort_keys=True))


def collect():
    out = {}
    for h, f in HOLES.items():
        P = f()
        order = []
        for p in sorted(P, key=lambda p: (LATER.index(p.kind) + 2 if p.kind in LATER else p.kind in LATE, -round(p.L * p.W / 100))):    # A is the biggest piece; ties stay in building order
            if key(p) not in order:
                order.append(key(p))
        for p in P:
            p.letter = [c for c in LETTERS if c not in GONE.get(h, "")][order.index(key(p))]
        out[h] = P
    return out


def table(P):
    """[(letter, kind, qty, L, W, piece)] in letter order; L is the longer side."""
    rows = {}
    for p in P:
        rows.setdefault(p.letter, []).append(p)
    return [(k, v[0].kind, len(v), max(v[0].L, v[0].W), min(v[0].L, v[0].W), v[0]) for k, v in sorted(rows.items())]


SHAPE = {(1, "Island top"): "cut the 4 corners off, 1 cup hole", (1, "Ramp side"): "1 slanted cut", (5, "Ramp side"): "1 slanted cut",
         (5, "Back board"): "2 slanted cuts (pointed top)", (3, "Taxi half"): "taxi shape, straight cuts",
         (7, "Corner block"): "triangle: cut a square corner to corner"}


def shape_text(h, p):
    if (h, p.kind) in SHAPE:
        return SHAPE[h, p.kind]
    n = {}
    for c in p.cuts:
        w = "ball hole" if c["what"].startswith("hole ") else c["what"]
        n[w] = n.get(w, 0) + 1
    return ", ".join(f"{q} {w}{'s' if q > 1 else ''}" for w, q in n.items())


def main():
    os.makedirs(OUT, exist_ok=True)
    H, bad = collect(), []
    for h, P in H.items():
        bad += [f"hole {h}: {b}" for b in check(h, P)]
    if bad:
        raise SystemExit("\n".join(bad))
    js = {"units": "mm", "plywood_thickness": T, "axes": "x = the way you play, y = to the player's left, z = up; origin on the floor "
          "at the middle of the deck's tee end", "how_to_read": "each piece is a flat board: point(u,v,n) = origin + u*U + v*V + n*N, "
          "outline in (u,v), n from 0 to 12", "holes": []}
    with open(os.path.join(OUT, "skeleton-cut-list.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hole", "name", "letter", "piece", "qty", "length_mm", "width_mm", "thickness_mm", "shape or hole"])
        for h, P in H.items():
            for L_, kind, q, a, b, p in table(P):
                w.writerow([h, NAMES[h], L_, kind, q, a, b, T, shape_text(h, p)])
    r = lambda t: [round(float(v), 3) for v in t]
    for h, P in H.items():
        js["holes"].append({"hole": h, "name": NAMES[h], "pieces": [
            {"letter": p.letter, "piece": p.kind, "box": p.box, "cut_size": [max(p.L, p.W), min(p.L, p.W)], "origin": r(p.o), "U": r(p.U),
             "V": r(p.V), "N": r(p.N), "outline": [r(q) for q in p.outline], "cutouts": p.cuts} for p in P]})
    # one line per piece: readable, and small enough to paste
    txt = json.dumps(js, indent=None, separators=(",", ":")).replace('{"letter"', '\n {"letter"').replace('{"hole"', '\n{"hole"')
    open(os.path.join(OUT, "skeleton-parts.json"), "w").write(txt + "\n")
    tot = 0
    for h, P in H.items():
        tot += len(P)
        print(f"hole {h}: {len(P)} pieces, {len(table(P))} sizes (was {OLD_COUNT[h]})")
    print("total", tot, "was", sum(OLD_COUNT.values()), "area sheets", round(sum(p.L * p.W for P in H.values() for p in P) / 1220 / 2440, 2))


if __name__ == "__main__":
    main()
