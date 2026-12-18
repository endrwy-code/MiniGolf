#!/usr/bin/env python3
"""One combined plywood order for every hole with a cut list: all the pieces nested together, so the spare on one
hole's sheets is used by the others (Claude's proposal, 17 Dec; the per-hole diagrams stay as the build reference).

Usage:  python3 tools/make_combined_cut_list.py
Writes: for-the-carpenter/combined-cutting-A.svg/.png and -B.svg/.png (every sheet of each batch, every piece labelled hole·part)
        for-the-carpenter/combined-order.md              (the order, the strip-by-strip cutting list for the shop,
                                                           and what every piece does and where it goes)

The pieces come straight from each hole's tool (make_yard_sheets.py for hole 1, make_hole02_sheets.py,
make_hole03_sheet.py, make_hole04_build.py ... make_hole07_build.py), so change a size there, re-run that tool,
then re-run this one. Holes 8-10 have no cut list yet: add them to HOLES_IN, BATCHES and collect() when they do.

How the 12 mm sheets are nested: a seeded random search over "3-stage guillotine" layouts. Every layout can be
cut on a panel saw with edge-to-edge cuts only: (1) rip the sheet into strips along its 244 length, (2) cross-cut
each strip into blocks, (3) rip each block into pieces; a piece shorter than its block gets one short trim.
The 3.6 mm sheet is laid out by hand (LAYOUT_36) so the island band stays across the grain and bends.
Saw allowance 0.4 cm between pieces. PNGs need node and Playwright (pre-installed in cloud sessions).
"""
import math, os, random, sys
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_yard_sheets as Y          # noqa: E402
import make_hole02_sheets as H2M      # noqa: E402
import make_hole03_sheet as H3M       # noqa: E402
import make_hole04_build as H4M       # noqa: E402
import make_hole05_build as H5M       # noqa: E402
import make_hole06_build as H6M       # noqa: E402
import make_hole07_build as H7M       # noqa: E402
from make_yard_sheets import ROOT, INK, INK2, INK3, PAPER, EST, PRICES, t, render, wrap_svg  # noqa: E402

SX, SY, K = 244.0, 122.0, 0.4          # sheet (cm) and saw allowance
FIT_X, FIT_Y = 243.5, 121.6            # what the packer fills, so a sheet a few mm short still works; only a piece
                                       # designed as a full sheet width (hole 2's tops, the island) may take all 122
HOME = 25.0                            # a block whose pieces are all under this (cm) is cut at home, not at the shop
GROUP_MAX = 60.0                       # small pieces of one kind are joined into strips up to this long (cut apart at home);
                                       # longer strips cost batch A a sheet (they fill gaps worse), 17 Dec
SEED, RUNS = 7, 2500                    # the search is seeded: the same inputs always give the same layout
HOLES_IN = (1, 2, 3, 4, 5, 6, 7)
# Two cutting batches, each nested on its own (the total is still 15 sheets, 17 Dec): the holes built first, then the rest.
BATCHES = (("A", (1, 2, 5, 6), "Cut first: the holes built first (STATUS: holes 1, 2, 5 and 6 from 22 Dec)"),
           ("B", (3, 4, 7), "Cut second, once hole 3's loop has passed its test; the 8th hole joins this batch when it has a cut list"))
HOLE_NAME = {1: "Statue of Liberty", 2: "Bike wheels", 3: "Loop", 4: "Subway Car", 5: "Arcade Board",
             6: "Pipes", 7: "Bridge", 8: "Midnight Pinball"}
# One colour per hole, on every cutting drawing (18 Dec): eight clearly different hues, light enough for black labels.
# Paint the same colour on each piece's edge (or a sticker) as it comes off the saw, and sort into one pile per colour.
HOLE_FILL = {1: "#7fd3c8", 2: "#a9dd8c", 3: "#f59a92", 4: "#93b9f2", 5: "#fbbe72", 6: "#f5e15f", 7: "#c7a8ee", 8: "#f6a6d3"}
HOLE_EDGE = {1: "#17857a", 2: "#3f8a2a", 3: "#b8322b", 4: "#2f62b0", 5: "#c26a0c", 6: "#9c840c", 7: "#6b3fb0", 8: "#b5357e"}
HOLE_COLOUR = {1: "teal", 2: "green", 3: "red", 4: "blue", 5: "orange", 6: "yellow", 7: "purple", 8: "pink"}

# ------------------------------------------------------------------ what each piece does and where it goes ------
# (hole, part id) -> text. Part ids are the ones on each hole's own cutting diagram.
DOES = {
    (1, "A1"): "The island's top: a ⌀120 circle with a straight 60 edge for the ramp, cut at home from the square. Grass on top; the cup hole 35 behind the centre",
    (1, "A2"): "Island rib, along the hole 15 off the centre line: holds the top 10 off the floor",
    (1, "A3"): "Island rib, along the hole 15 off the centre line: holds the top 10 off the floor",
    (1, "A4"): "Island rib, along the hole 45 off the centre line",
    (1, "A5"): "Island rib, along the hole 45 off the centre line",
    (1, "A6"): "Block between the two middle ribs, under the statue: the bumper's bottom disc screws into it",
    (1, "A7"): "The ramp's top (6.7°, lane to island); grass on it; its foot lies on the floor against the lane base",
    (1, "A8"): "Blank for the two ramp walls: cut on the diagonal at home into trapezoids 11.2 → 20 tall; they carry the lane rails up to the island",
    (1, "A9"): "Blank for two ramp ribs: cut on the diagonal at home into right triangles that stand on the floor under the ramp top",
    (1, "A10"): "Blank for two more ramp ribs (3 are used, 1 spare)",
    (1, "B1"): "The lane base: flat on the floor, the tee on it, grass on top",
    (1, "B3"): "Lane side rail, on the base's edge (10 high)",
    (1, "B4"): "Lane side rail, on the base's edge (10 high)",
    (1, "B5"): "Back rail across the tee end",
    (1, "C"): "Island band: bent round the island's edge (glued and stapled, joints on small blocks). Hides the ribs and stops a ball in the water rolling under the island",
    (1, "Bd"): "Bumper discs, octagons 14.1 across the flats (no curves): inside the 160 mm PVC bumper, one screwed to the island over the block, one on top for the statue",
    (2, "top"): "Module top: the lane's surface, one per module (122 × 121.85). Wheel slots (37 × 6) cut at home after measuring the wheels; the cup hole in module 4",
    (2, "R side"): "Side rail: on top of each module's long edges (two per module)",
    (2, "R end"): "End rail, trimmed to 119.6: across the tee end (module 1) and the far end (module 4)",
    (2, "P"): "Splice plate: screwed outside the side rails across each of the 3 module joints, keeping the modules in line",
    (2, "E"): "Edge rib: under each module's long edges (two per module); the rails sit above them",
    (2, "I"): "Inner rib: two per module, at the positions on hole 2's diagram, so no rib crosses a wheel. I1, I2, I7 and I8 trimmed to 120.6",
    (2, "K"): "End cap, trimmed to 119.6: closes the hollow under the tee end and the far end",
    (2, "G"): "Wheel guide: under the top, one each side of each wheel slot, 6 apart: keeps the wheel upright",
    (3, "A1"): "Module 1's top: the road from the tee to the loop, with the 23 × 27 notch for the loop's base at the joint end",
    (3, "A2"): "Module 2's top: the road from the loop to the end, the notch's other half and the cup hole",
    (3, "B"): "Rib under a top (edges and middle). The middle ones are trimmed 2.4 short to fit between the end caps",
    (3, "EC"): "End cap: across both ends and both sides of the joint, between the edge ribs",
    (3, "SP"): "Splice plate: across the joint, outside the rails",
    (3, "R"): "Side rail: on the long edges of each top",
    (3, "ER"): "End rail, trimmed to 58.45: across the tee end and the far end",
    (3, "FW"): "Funnel wall (≈ 48 and ≈ 54): the two angled walls that steer the ball into the loop's mouth; ends cut to the angle at home",
    (3, "TX"): "Taxi blank: glued in pairs (2.4 thick) and cut into the two taxi profiles at home; T1 (felt face) stops the ball after the loop",
    (3, "CL"): "Cleat under the notch's edges: the loop's printed base halves rest on them, flush with the road",
    (4, "F"): "Car floor deck, one per module: printed floor vinyl on top; the cup hole in module 3",
    (4, "W1"): "Side wall of an end module: stands on the room floor, 25 above the car floor, overlapping the end wall",
    (4, "W2"): "Side wall of the middle module",
    (4, "E"): "End wall (tee end and cab end), between the side walls",
    (4, "R"): "Rib across the car under each floor deck (4, 3 and 4 per module)",
    (4, "S1"): "Seat top, 17.5 long: printed seat covers go on it",
    (4, "S1f"): "Seat front or back, 17.5 long: under the seat top; the front is the rail",
    (4, "S2"): "Seat top, 65 long",
    (4, "S2f"): "Seat front or back, 65 long",
    (4, "S3"): "Seat top, 95 long",
    (4, "S3f"): "Seat front or back, 95 long",
    (4, "D1"): "Door board: closes a door gap in line with the seat fronts (door printed behind)",
    (4, "D2"): "Half door board: the same at the two doors that sit on a module joint",
    (4, "P"): "Pole foot: 5 layers glued under the deck round each pole, a 20 mm hole through; holds the aluminium pole upright",
    (4, "CD"): "Square 10.5 glued across the bottom end of the cup sleeve, covering its bore (1.3 foam on it inside)",
    (5, "1A"): "Run-up base: flat on the floor at the tee end; its last 4 is a tongue under the ramp skin",
    (5, "1B"): "Run-up rail: on the base's edges",
    (5, "1C"): "Back rail at the tee end",
    (5, "1D"): "Run-up skin (3.6): the smooth playing surface on the base",
    (5, "2A"): "Blank for the two ramp-box side boards: cut on the diagonal at home into a nested pair, 11.6 → 37.5 tall",
    (5, "2B"): "Cross rib: stands on the floor across the ramp box and holds the deck (four heights)",
    (5, "2C"): "Ramp deck (12°): on the ribs, with six oversize holes for the cups",
    (5, "2D"): "Curve former: its top edge is cut to the offsets on hole 5's plan; shapes the curve from the flat into the ramp",
    (5, "2F"): "Gutter floor at the top (felt on it): catches overhits",
    (5, "2G"): "Gutter cleat: holds the gutter floor to the side boards",
    (5, "2H"): "Sign blank: BOARDWALK ROLL, arched top cut at home; stands between the side boards",
    (5, "2J"): "Ramp skin (3.6): one piece over the formers and the deck; six ⌀11.1 holes",
    (5, "3A"): "Cup box side: four per box, a box under each of the six holes",
    (5, "3B"): "Cup box bottom (3.6), 1 cm foam inside",
    (6, "1A"): "Tee deck side: stands on the floor; its top is the rail, 10 above the grass on the 24 deck",
    (6, "1B"): "Tee deck back rail",
    (6, "1C"): "Tee deck top (the tee, 24 off the floor); grass on it",
    (6, "1D"): "Tee deck rib (22.8 tall)",
    (6, "4A"): "Pipe box side wall: the rails along the box",
    (6, "4B"): "Box front wall: the three ⌀11.1 mouths, bottoms at 24 (hole saw at home)",
    (6, "4C"): "Box far wall: arches 14 × 10 over the three exits, cut at home",
    (6, "4D"): "Box floor: slopes toward the far wall",
    (6, "4E"): "Box lid: lift off to test, 4 screws for the night; painted as the subway sign",
    (6, "4F"): "Cleats and pipe cradles (from offcuts)",
    (6, "4G"): "Stop board: 8 inside the right mouth, foam face",
    (6, "5A"): "Green outer side, leg 2 (from the corner bevel to the joint)",
    (6, "5B"): "Green outer side, leg 1 (beside the box's end)",
    (6, "5C"): "Green corner bevel (45°), trimmed to fit at home",
    (6, "5D"): "Green inner side, inside the L",
    (6, "5E"): "Green top, the corner module (the 30 × 30 corner cut off at home)",
    (6, "5F"): "Green rib, corner module",
    (6, "5G"): "Green rib at x 31 (stops at the rib along the box edge)",
    (6, "6A"): "Green side, leg 2",
    (6, "6B"): "Green end rail",
    (6, "6C"): "Green top, leg 2: the cup hole 190 along, 30 in",
    (6, "6D"): "Green rib, leg 2 (clear of the cup)",
    (6, "7A"): "The wall between exits 1 and 2: on the grass, screwed from below after the test",
    (6, "7B"): "The kicker (45°): turns exit 2 left",
    (6, "7C"): "The bank (45°) in leg 2's outer corner",
    (6, "7D"): "The bank's back (closes the triangle behind it)",
    (6, "7E"): "Funnel wedge layer between mouths (triangles, 4 layers glued, screwed to 4B)",
    (6, "7F"): "Funnel wedge layer at the rails (right triangles)",
    (6, "FT"): "False floor over the foam in the box (3.6): cut to fit between the channels, sloping 5° or more to an exit",
    (7, "T1"): "Tee platform top (Brooklyn): grass on it",
    (7, "T2"): "Tee side rail: stands on the floor, 10 above the grass",
    (7, "T3"): "Tee back rail",
    (7, "T4"): "Tee rib",
    (7, "T5"): "Tee front rail: on the top, from the tower to the side rail",
    (7, "G1"): "Goal platform top (Manhattan): the cup 55 from its front edge",
    (7, "G2"): "Goal side rail: stands on the floor",
    (7, "G3"): "Goal back rail",
    (7, "G4"): "Goal rib (clear of the cup)",
    (7, "G5"): "Goal front rail: on the top, from the tower to the side rail",
    (7, "D1"): "Bridge deck, 180 × 20, one piece: painted metallic grey; level with the grass",
    (7, "D2"): "Bridge rib under each edge: cut last, to the measured grass top less the deck",
    (7, "D3"): "Bridge spacer between the ribs: keeps it square",
}


def does(hole, pid):
    for key in ((hole, pid), (hole, pid.rstrip("0123456789")), (hole, pid[:2]), (hole, pid[:1])):
        if key in DOES:
            return DOES[key]
    return ""


# ------------------------------------------------------------------ collect every piece from the hole tools ------
def collect():
    """Every plywood piece: dict(hole, id, name, th ('12' or '3.6'), L, W, q, kind, key). kind: rect, blank, offcut."""
    P = []

    def add(hole, pid, name, th, L, W, q=1, kind="rect", key=None):
        P.append(dict(hole=hole, id=pid, name=name, th=th, L=round(float(L), 2), W=round(float(W), 2), q=int(q),
                      kind=kind, key=key or pid))
    # hole 1
    sheets, rib, rw, rr, w0, w1 = Y.cut_parts()
    for _, thick, parts in sheets:
        th = "12" if thick == "12 mm" else "3.6"
        for (pid, x, y, w, hh, label, shape) in parts:
            if th == "3.6":
                continue                                   # the band is laid out by hand on the 3.6 mm sheet
            name = {"island": "island top (octagon)", "walls": "ramp walls blank",
                    "tri": "ramp ribs blank"}.get(shape, label)
            add(1, pid, name, th, w, hh, 1, "blank" if shape in ("island", "walls", "tri") else "rect")
    add(1, "Bd", "bumper discs (octagons)", "12", 15.5, 15.5, 2, "offcut")
    # hole 2
    for _, parts in H2M.cut_parts():
        for (pid, x, y, w, hh, label) in parts:
            if pid == "–" or label.startswith("spare"):
                continue
            key = {"A": "top", "B": "top", "P": "P", "E": "E", "I": "I", "K": "K", "G": "G"}[pid[0]] if pid[0] != "R" else \
                ("R side" if label.startswith("side") else "R end")
            name = {"top": label, "R side": "side rail", "R end": "end rail (trim to 119.6)", "P": "splice plate",
                    "E": "edge rib", "I": label, "K": "end cap (trim to 119.6)", "G": "wheel guide"}[key]
            add(2, pid, name, "12", w, hh, 1, "rect", key)
    # hole 3
    lw = H3M.h["lane_w"]
    n = Counter()

    def nid(base):
        n[base] += 1
        return f"{base}{n[base]}"
    for _, parts in H3M.cut_parts():
        for (pid, x, y, w, hh, label) in parts:
            if pid == "–" or label.startswith("spare"):
                continue
            if pid == "X1":
                for _ in range(4):
                    add(3, nid("TX"), "taxi blank", "12", 30, 10, 1, "blank", "TX")
            elif pid in ("cap", "cap/plate"):
                # hole 3's sheet B has room for 6 end caps and 3 plates in its offcuts; the hole needs 4 and 2 (README)
                if n["EC"] < 4:
                    add(3, nid("EC"), "end cap", "12", lw, 8.8, 1, "rect", "EC")
                if pid == "cap/plate" and n["SP"] < 2:
                    add(3, nid("SP"), "splice plate", "12", 20, 8.8, 1, "rect", "SP")
            elif pid == "–r":
                if label.startswith("end rail"):
                    add(3, nid("ER"), "end rail (trim to 58.45)", "12", lw, 10, 1, "rect", "ER")
                else:
                    ln = 48 if "48" in label else 54
                    add(3, nid("FW"), f"funnel wall ≈ {ln}", "12", ln, 10, 1, "blank", "FW")
            else:
                add(3, pid, label, "12", w, hh, 1, "rect", pid[0] if pid[0] in "BR" else pid)
    for _ in range(4):
        add(3, nid("CL"), "cleat under the notch", "12", 27, 4, 1, "rect", "CL")
    # hole 4
    for pid, name, L, Wd, q, note in H4M.parts():
        add(4, pid, name, "12", L, Wd, q)
    add(4, "CD", "cup bottom (square)", "12", 10.5, 10.5, 1, "offcut")
    # hole 5
    g = H5M.G5
    for pid, name, th, L, W, q, note in H5M.parts():
        th = "12" if th == 12 else "3.6"
        if th == "3.6":
            continue                                       # laid out by hand on the 3.6 mm sheet
        if pid == "2A":
            _, Hp = H5M.layout_sheets()
            add(5, pid, "side boards blank (nested pair)", th, round(g["x_end"] - g["xc0"], 1), round(Hp, 1), 1, "blank")
        elif pid == "2B":
            for h_ in g["rib_h"]:
                add(5, pid, f"cross rib, {h_:.1f} high", th, 80, round(h_, 1))
        elif pid == "3A":
            for ln, q_ in sorted(Counter(round(s_, 1) for s_ in H5M.box_sides()).items()):
                add(5, pid, f"cup box side, {ln:g} long", th, ln, H5M.H5["box_side"], q_)
        elif pid == "2H":
            add(5, pid, "sign blank (arch at home)", th, H5M.H5["sign_h"], H5M.H5["w"], 1, "blank")
        elif pid == "2D":
            add(5, pid, "curve former (top edge at home)", th, L, W, q, "blank")
        else:
            add(5, pid, name, th, L, W, q)
    # hole 6
    for pid, name, L, Wd, q, note in H6M.parts():
        add(6, pid, name, "12", L, Wd, q, "offcut" if note.startswith("from offcuts") else "rect")
    # hole 7
    for pid, name, L, Wd, q, note in H7M.parts():
        add(7, pid, name, "12", L, Wd, q)
    return [p for p in P if p["hole"] in HOLES_IN]


# ------------------------------------------------------------------ the 3.6 mm sheet, by hand -------------------
def layout_36():
    """[(hole, id, name, x, y, w, h)] on one 244 × 122 sheet. The band pieces run across the sheet (across the grain)."""
    h5 = H5M.H5
    g = H5M.G5
    skin_l = round(g["arc_len"] + g["deck_len"] + h5["skin_extra"], 1)       # 141.7
    run_l = round(g["xc0"] - h5["t"], 1)                                     # 101.0
    w = h5["w"]                                                              # 80
    band_total = Y.band_len() * 100                                          # 314
    box = round(11.1 + 2 * h5["box_gap"] + 2 * h5["t"], 1)                   # 14.5
    out = [(5, "2J", "ramp skin", 0, 0, skin_l, w),
           (5, "1D", "run-up skin (turned)", skin_l + K, 0, w, run_l)]
    xb = skin_l + K + w + K                                                  # the band's two full strips
    out += [(1, "C1", "island band", xb, 0, 10, SY), (1, "C2", "island band", xb + 10 + K, 0, 10, SY)]
    short = SY - w - K                                                       # 41.6: the rest of the band, in two
    out += [(1, "C3", "island band (short)", 0, w + K, 10, short), (1, "C4", "island band (short)", 10 + K, w + K, 10, short)]
    x0 = 2 * (10 + K)
    for i in range(6):
        out.append((5, "3B", "cup box bottom", x0 + i * (box + K), w + K, box, box))
    yb = w + K + box + K
    out.append((6, "FT", "false floor over the foam (piece 1)", x0, yb, skin_l - x0, SY - yb))
    out.append((6, "FT", "false floor over the foam (piece 2)", skin_l + K, run_l + K, w, SY - run_l - K))
    assert xb + 2 * 10 + K <= SX + 1e-6 and 2 * SY + 2 * short >= band_total
    return out


# ------------------------------------------------------------------ the 12 mm nesting ---------------------------
def expand(parts, group=True):
    """One dict per piece to cut. Small pieces of the same kind (all under HOME cm) are joined into strips of up to
    GROUP_MAX long: the shop cuts the strip, and it's cut into its pieces at home (e.g. 7 pole feet = one 8 × 58.4 strip)."""
    out, small = [], OrderedDict()
    for p in parts:
        L, W = max(p["L"], p["W"]), min(p["L"], p["W"])
        for i in range(p["q"]):
            pc = dict(p, L=L, W=W, rot=L <= SY + 1e-9, n=i + 1, members=[p["id"]], n_in=1)
            if group and L < HOME:
                small.setdefault((p["hole"], p["key"], W), []).append(pc)
            else:
                out.append(pc)
    for (hole, key, W), pcs in small.items():
        if len(pcs) == 1:
            out += pcs
            continue
        pcs.sort(key=lambda q: -q["L"])
        chunk = []
        for pc in pcs + [None]:
            if pc is not None and (not chunk or sum(q["L"] + K for q in chunk) + pc["L"] <= GROUP_MAX):
                chunk.append(pc)
                continue
            if len(chunk) == 1:
                out.append(chunk[0])
            else:
                lens = Counter(fmt(q["L"]) for q in chunk)
                first = chunk[0]
                ids = [q["id"] for q in chunk]
                gid = f"{ids[0]}×{len(chunk)}" if len(set(ids)) == 1 else f"{ids[0]}–{ids[-1]}"
                out.append(dict(first, id=gid, L=round(sum(q["L"] for q in chunk) + K * (len(chunk) - 1), 1),
                                W=W, rot=True, kind="strip", members=[q["id"] for q in chunk], n_in=len(chunk),
                                name=f"{first['name']}: a strip of {len(chunk)} (" + ", ".join(f"{n_} × {l_}" for l_, n_ in lens.items()) + ")"))
            chunk = [pc] if pc is not None else []
    return out


class Sheet:
    def __init__(self):
        self.strips, self.y_used = [], 0.0

    def y_next(self):
        return self.y_used + (K if self.strips else 0.0)


def _options(sheets, orients):
    opts = []
    for (l, h) in orients:
        if l > FIT_X + 1e-9 or h > SY + 1e-9:
            continue
        for si, sh in enumerate(sheets):
            for ti, st in enumerate(sh.strips):
                if h > st["h"] + 1e-9:
                    continue
                for ki, sk in enumerate(st["stacks"]):
                    if l <= sk["w"] + 1e-9 and sk["h_used"] + K + h <= min(st["h"], FIT_Y) + 1e-9:
                        opts.append(((sk["w"] - l) * h, "stack", si, ti, ki, l, h))
                xn = st["x_used"] + (K if st["stacks"] else 0.0)
                if xn + l <= FIT_X + 1e-9:
                    opts.append(((st["h"] - h) * l * 0.55 + 0.01, "newstack", si, ti, None, l, h))
            if sh.y_next() + h <= FIT_Y + 1e-9:
                opts.append((h * 3.0 + 50.0, "newstrip", si, None, None, l, h))
    return opts


def _pack(pieces, rng, noise, rot_bias):
    prep = []
    for pc in pieces:
        if pc["rot"]:
            flat, stand = (pc["L"], pc["W"]), (pc["W"], pc["L"])
            prep.append((pc, [flat, stand] if rng.random() < rot_bias else [stand, flat]))
        else:
            prep.append((pc, [(pc["L"], pc["W"])]))
    prep.sort(key=lambda t_: -(t_[1][0][1] * (1 + noise * (rng.random() - 0.5))) - 0.002 * t_[1][0][0])
    sheets = []
    for pc, orients in prep:
        opts = _options(sheets, orients)
        if not opts:
            sh = Sheet()
            sheets.append(sh)
            l, h = next(o for o in orients if o[0] <= FIT_X and o[1] <= SY)
            sh.strips.append(dict(y=0.0, h=h, x_used=l, stacks=[dict(x=0.0, w=l, h_used=h, items=[(pc, 0.0, 0.0, l, h)])]))
            sh.y_used = h
            continue
        opts.sort(key=lambda o: (o[0], o[2]))
        pick = opts[0] if rng.random() < 0.85 or len(opts) == 1 else opts[min(len(opts) - 1, rng.randrange(3))]
        _, kind, si, ti, ki, l, h = pick
        sh = sheets[si]
        if kind == "stack":
            st = sh.strips[ti]
            sk = st["stacks"][ki]
            sk["items"].append((pc, sk["x"], st["y"] + sk["h_used"] + K, l, h))
            sk["h_used"] += K + h
        elif kind == "newstack":
            st = sh.strips[ti]
            x = st["x_used"] + (K if st["stacks"] else 0.0)
            st["stacks"].append(dict(x=x, w=l, h_used=h, items=[(pc, x, st["y"], l, h)]))
            st["x_used"] = x + l
        else:
            y = sh.y_next()
            sh.strips.append(dict(y=y, h=h, x_used=l, stacks=[dict(x=0.0, w=l, h_used=h, items=[(pc, 0.0, y, l, h)])]))
            sh.y_used = y + h
    return sheets


def used(sh):
    return sum(l * h for st in sh.strips for sk in st["stacks"] for (_, _, _, l, h) in sk["items"])


def spares(sh):
    """The leftover rectangles a layout leaves (each one comes off as its own piece)."""
    fr = []
    yn = sh.y_next()
    if SY - yn > 0.5:
        fr.append((0.0, yn, SX, SY - yn))
    for st in sh.strips:
        xn = st["x_used"] + K
        if SX - xn > 0.5:
            fr.append((xn, st["y"], SX - xn, st["h"]))
        for sk in st["stacks"]:
            top = st["y"] + sk["h_used"] + K
            if st["y"] + st["h"] - top > 0.5:
                fr.append((sk["x"], top, sk["w"], st["y"] + st["h"] - top))
            for (pc, x, y, l, h) in sk["items"]:
                if sk["w"] - l - K > 0.5:
                    fr.append((x + l + K, y, sk["w"] - l - K, h))
    return fr


def holes_on(sh):
    return sorted({pc["hole"] for st in sh.strips for sk in st["stacks"] for (pc, *_r) in sk["items"]})


def pack_12(pieces):
    rng = random.Random(SEED)
    best, bs = None, None
    for _ in range(RUNS):
        sh = _pack(pieces, rng, rng.choice((0.0, 0.05, 0.15, 0.3, 0.6)), rng.choice((0.6, 0.75, 0.9, 1.0)))
        big = max((w * h for s in sh for (_, _, w, h) in spares(s)), default=0)
        score = (len(sh), -round(big / 200), round(used(sh[-1])), sum(len(holes_on(s)) for s in sh))
        if bs is None or score < bs:
            best, bs = sh, score
    # put the fullest sheets first and the one with the big spare last; in each strip the shop's blocks first, home's last
    best.sort(key=lambda s: -used(s))
    for sh in best:
        shop_first(sh)
    return best


def is_home(sk):
    """A block of small pieces only: the shop hands it over uncut, it's cut at home."""
    return all(max(l, h) < HOME for (_, _, _, l, h) in sk["items"])


def shop_first(sh):
    """Reorder each strip's blocks so the shop's are first (left) and the small ones form one remainder at the end."""
    for st in sh.strips:
        order = [sk for sk in st["stacks"] if not is_home(sk)] + [sk for sk in st["stacks"] if is_home(sk)]
        x = 0.0
        for sk in order:
            dx = x - sk["x"]
            sk["x"] = x
            sk["items"] = [(pc, ix + dx, iy, l, h) for (pc, ix, iy, l, h) in sk["items"]]
            x += sk["w"] + K
        st["stacks"] = order


def _inside(sk, st):
    """Cuts inside one block: rips between its pieces, one off the waste above, one trim per short piece."""
    return (len(sk["items"]) - 1 + (1 if min(st["h"], FIT_Y) - sk["h_used"] > 0.5 and st["h"] - sk["h_used"] > 0.5 else 0)
            + sum(1 for (_, _, _, l, h) in sk["items"] if sk["w"] - l > 0.5))


def cut_counts(sheets):
    """(shop, home): the shop rips the strips, cross-cuts its blocks and cuts their pieces; small blocks go home uncut."""
    shop = home = 0
    for sh in sheets:
        shop += len(sh.strips) - (0 if SY - sh.y_used > 0.5 else 1)
        for st in sh.strips:
            sb = [sk for sk in st["stacks"] if not is_home(sk)]
            hb = [sk for sk in st["stacks"] if is_home(sk)]
            end_spare = SX - st["x_used"] > 0.5
            shop += len(sb) - (0 if (hb or end_spare) else 1) + sum(_inside(sk, st) for sk in sb)
            home += (len(hb) - (0 if end_spare else 1) if hb else 0) + sum(_inside(sk, st) for sk in hb)
            home += sum(pc.get("n_in", 1) - 1 for sk in st["stacks"] for (pc, *_r) in sk["items"])
    return shop, home


def cuts(sheets):
    return sum(cut_counts(sheets))


def shop_cuts(sheets):
    return cut_counts(sheets)[0]


# ------------------------------------------------------------------ drawing --------------------------------------
def fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def first_cuts(sh):
    """The first cuts on a sheet, in words: rips into strips, or (one full-height strip) cross-cuts into blocks."""
    if len(sh.strips) == 1 and sh.strips[0]["h"] >= FIT_Y:
        st = sh.strips[0]
        sb = [fmt(sk["w"]) for sk in st["stacks"] if not is_home(sk)]
        return ("No rip: cross-cut the sheet into blocks " + " | ".join(sb) + ", left to right"
                + (" (the rest goes home)" if len(sb) < len(st["stacks"]) else ""))
    return "Rip into strips " + " | ".join(fmt(st["h"]) for st in sh.strips) + ", from the top edge"


def squash(items):
    """Collapse runs of the same piece: ['4·P 8 × 8', '4·P 8 × 8'] -> ['4·P 8 × 8 ×2']."""
    out = []
    for it in items:
        if out and out[-1][0] == it:
            out[-1][1] += 1
        else:
            out.append([it, 1])
    return [f"{it} ×{n}" if n > 1 else it for it, n in out]


def label_of(pc):
    return f"{pc['hole']}·{pc['id']}"


def draw_sheet(b, ox, oy, S, title, sub, items, spare_rects, hatch_id):
    """items: [(hole, label, x, y, w, h)] in sheet cm."""
    X = lambda v: ox + v * S
    Yp = lambda v: oy + v * S
    b.append(t(ox, oy - 30, title, 17, INK, weight="bold"))
    b.append(t(ox, oy - 11, sub, 12.5, INK2))
    b.append(f'<defs><pattern id="{hatch_id}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="9" stroke="#e2e5eb" stroke-width="3"/></pattern></defs>')
    b.append(f'<rect x="{X(0)}" y="{Yp(0)}" width="{SX*S}" height="{SY*S}" fill="url(#{hatch_id})" stroke="{INK}" stroke-width="2"/>')
    for (fx, fy, fw, fh) in spare_rects:
        if fw * fh > 300:
            b.append(f'<rect x="{X(fx):.1f}" y="{Yp(fy):.1f}" width="{fw*S:.1f}" height="{fh*S:.1f}" fill="#ffffff" '
                     f'stroke="#9aa1ad" stroke-dasharray="4 3"/>')
            if fw * S > 70 and fh * S > 16:
                b.append(t(X(fx + fw / 2), Yp(fy + fh / 2) + 4, f"spare {fmt(fw)} × {fmt(fh)}", 10.5, INK3, "middle"))
    for (hole, lab, x, y, w, h) in items:
        b.append(f'<rect x="{X(x):.1f}" y="{Yp(y):.1f}" width="{w*S:.1f}" height="{h*S:.1f}" fill="{HOLE_FILL[hole]}" '
                 f'stroke="{HOLE_EDGE[hole]}" stroke-width="1.2"/>')
        wp, hp = w * S, h * S
        size = f"{fmt(max(w, h))} × {fmt(min(w, h))}"
        if wp >= 74 and hp >= 26:
            fs = 12.5 if hp >= 34 else 10.5
            b.append(t(X(x + w / 2), Yp(y + h / 2) - (2 if hp >= 34 else -3), lab, fs, INK, "middle", "bold"))
            if hp >= 34:
                b.append(t(X(x + w / 2), Yp(y + h / 2) + 12, size, 10.5, INK2, "middle"))
        elif wp >= 52 and hp >= 14:
            b.append(t(X(x + w / 2), Yp(y + h / 2) + 3.5, f"{lab}  {size}" if wp >= 110 else lab, 9, INK, "middle"))
        elif hp >= 52 and wp >= 14:
            cx, cy = X(x + w / 2), Yp(y + h / 2)
            b.append(t(cx, cy + 3, f"{lab}  {size}" if hp >= 110 else lab, 9, INK, "middle",
                       extra=f'transform="rotate(-90 {cx:.1f} {cy:.1f})"'))
        elif wp >= 24 and hp >= 10:
            b.append(t(X(x + w / 2), Yp(y + h / 2) + 3, lab, 7.5, INK, "middle"))
    return b


def batch_svg(batch, holes, when, sheets, lay36):
    """One batch's picture: its 12 mm sheets (and, for batch A, the 3.6 mm sheet), two to a row."""
    S = 3.7
    col_w, row_h = SX * S + 70, SY * S + 92
    cols, top = 2, 290
    n = len(sheets) + (1 if lay36 else 0)
    rows = math.ceil(n / cols)
    W, H = int(40 + cols * col_w), int(top + rows * row_h + 30)
    n12 = len(sheets)
    cost = n12 * PRICES["12"] + (2 * PRICES["3.6"] if lay36 else 0)
    thin = f" and 2 of 3.6 mm (sheet {batch}{n12 + 1} and a spare)" if lay36 else ""
    b = [t(40, 46, f"Combined plywood order, batch {batch}: holes {', '.join(map(str, holes))} (Claude's proposal, 17 Dec). Sizes in cm", 26, INK, weight="bold"),
         t(40, 78, f"{when}. Batch {batch}: {n12} sheets of 12 mm{thin}, 122 × 244, S${cost:.2f} incl. GST at Sing Mah Hup Kee's prices. "
                   "Both batches: 15 × 12 mm + 2 × 3.6 mm (one spare), S$379.60, instead of 18 + 2 (S$450.82) cut hole by hole.", 15, INK),
         t(40, 102, "Every layout is cut with edge-to-edge cuts only: (1) rip the sheet into strips along its length, (2) cross-cut each strip "
                    "into blocks, (3) rip each block into pieces, (4) trim a short piece. Saw allowance 0.4.", 14, INK2),
         t(40, 124, "Label every piece with its hole·part (e.g. 2·E3) in pencil as it comes off the saw, then sort into one pile per hole. "
                    "Part ids are the ones on each hole's own cutting diagram. Hatched / dashed = spare, keep it.", 14, INK2),
         t(40, 146, "Circles, diagonals, arches, curves, slots, notches and cup holes are cut at home from the blanks shown. "
                    "The strip-by-strip list: for-the-carpenter/combined-order.md.", 14, INK2)]
    lx = 40
    for h in holes:
        b.append(f'<rect x="{lx}" y="168" width="22" height="16" fill="{HOLE_FILL[h]}" stroke="{HOLE_EDGE[h]}"/>')
        b.append(t(lx + 28, 181, f"Hole {h} {HOLE_NAME[h]}", 13.5, INK))
        lx += 52 + 8.2 * len(f"Hole {h} {HOLE_NAME[h]}")
    if lay36:
        b.append(t(40, 212, f"Sheets {batch}1–{batch}{n12}: 12 mm.  Sheet {batch}{n12 + 1}: 3.6 mm (the island band stays across the grain "
                            "so it bends round the island).", 14, INK2))
    for i, sh in enumerate(sheets):
        r, c = divmod(i, cols)
        ox, oy = 40 + c * col_w, top + r * row_h
        items = [(pc["hole"], label_of(pc), x, y, l, h) for st in sh.strips for sk in st["stacks"] for (pc, x, y, l, h) in sk["items"]]
        hs = ", ".join(str(h) for h in holes_on(sh))
        draw_sheet(b, ox, oy, S, f"Sheet {sh.name} · 12 mm · holes {hs} · {used(sh)/(SX*SY)*100:.0f}% used",
                   first_cuts(sh), items, spares(sh), f"hz{batch}{i}")
    if lay36:
        r, c = divmod(n12, cols)
        ox, oy = 40 + c * col_w, top + r * row_h
        items = [(h, f"{h}·{pid}", x, y, w, hh) for (h, pid, name, x, y, w, hh) in lay36]
        draw_sheet(b, ox, oy, S, f"Sheet {batch}{n12 + 1} · 3.6 mm · holes 1, 5, 6 · all of it used",
                   "Cross-cut at 222.1 | 232.5, then as drawn; band pieces C1–C4 run across the grain", items, [], f"hz{batch}36")
    return wrap_svg(W, H, f"Combined plywood cutting plan, batch {batch}", b), W, H


# ------------------------------------------------------------------ the markdown order --------------------------
def sheet_md(sh):
    L = [f"### Sheet {sh.name} · 12 mm · holes {', '.join(str(h) for h in holes_on(sh))} · {used(sh)/(SX*SY)*100:.0f}% used", "",
         f"- {first_cuts(sh)}."]

    def block(sk):
        its = [f"{label_of(pc)} {fmt(max(l, h))} × {fmt(min(l, h))}" for (pc, x, y, l, h) in sk["items"]]
        return its[0] if len(its) == 1 else f"({fmt(sk['w'])} block → " + "; ".join(squash(its)) + ")"
    full = len(sh.strips) == 1 and sh.strips[0]["h"] >= FIT_Y
    for j, st in enumerate(sh.strips):
        sb = [sk for sk in st["stacks"] if not is_home(sk)]
        hb = [sk for sk in st["stacks"] if is_home(sk)]
        head = "The sheet" if full else f"Strip {j+1}, **{fmt(st['h'])} wide**"
        txt = []
        if sb:
            txt.append(("" if full else "cross-cut " + " | ".join(fmt(sk["w"]) for sk in sb) + " → ") + " · ".join(squash([block(sk) for sk in sb])))
        if hb:
            small = squash([f"{label_of(pc)} {fmt(max(l, h))} × {fmt(min(l, h))}" for sk in hb for (pc, x, y, l, h) in sk["items"]])
            txt.append(f"**home:** the rest of the strip from {fmt(hb[0]['x'])} on, uncut, labelled: " + ", ".join(small))
        L.append(f"- {head}: " + "; ".join(txt))
    big = [f"{fmt(w)} × {fmt(h)}" for (_, _, w, h) in sorted(spares(sh), key=lambda r: -r[2] * r[3]) if w * h >= 300][:4]
    if big:
        L.append(f"- Spare: {', '.join(big)}")
    return L + [""]


def order_md(parts, batches, lay36, thin_name):
    all12 = [sh for (_, _, _, shs) in batches for sh in shs]
    n12 = len(all12)
    cost = n12 * PRICES["12"] + PRICES["3.6"]
    sheet_of = {}
    for sh in all12:
        for st in sh.strips:
            for sk in st["stacks"]:
                for (pc, *_r) in sk["items"]:
                    for mid in pc.get("members", [pc["id"]]):
                        sheet_of.setdefault((pc["hole"], mid), []).append(sh.name)
    for (h, pid, *_r) in lay36:
        sheet_of.setdefault((h, pid), []).append(thin_name)
    area12 = sum(p["L"] * p["W"] for p in expand(parts)) / (SX * SY)
    spare = sum(SX * SY - used(s) for s in all12) / (SX * SY)
    L = [
        "# The combined plywood order (Claude's proposal, 17 Dec; not yet OK'd by the team)",
        "",
        "Made by `tools/make_combined_cut_list.py` from each hole's own tool. Pictures: `combined-cutting-A.png` (batch A) and "
        "`combined-cutting-B.png` (batch B). All sizes in cm.",
        "",
        "## The order",
        "",
        "| | Cut each hole on its own sheets (the per-hole diagrams) | Combined (this plan) |",
        "|---|---|---|",
        f"| 12 mm sheets | 18 | **{n12}** ({' + '.join(f'{len(shs)} in batch {b}' for (b, _, _, shs) in batches)}) |",
        f"| 3.6 mm sheets | 2 | **2**: every 3.6 mm part is on sheet {thin_name}; the second is a spare (see below) |",
        f"| Cost at Sing Mah Hup Kee's prices (incl. GST) | S$450.82 | **S${cost + PRICES['3.6']:.2f}** (S${450.82 - cost - PRICES['3.6']:.2f} less); "
        f"S${cost:.2f} without the spare 3.6 mm sheet |",
        f"| Weight to carry (≈ 20–25 kg a 12 mm sheet, estimate) | ≈ 370–460 kg | ≈ {n12*20 + 6:.0f}–{n12*25 + 8:.0f} kg |",
        "",
    ]
    for (b, holes, when, shs) in batches:
        c = len(shs) * PRICES["12"] + (2 * PRICES["3.6"] if b == thin_name[0] else 0)
        extra = f" + 2 × 3.6 mm ({thin_name} and the spare)" if b == thin_name[0] else ""
        L.append(f"- **Batch {b}, holes {', '.join(map(str, holes))}:** {len(shs)} × 12 mm{extra}, S${c:.2f}. {when}.")
    L += [
        "- **Why two batches:** each hole's pieces are spread over several sheets, so a hole can only be built once all its sheets are cut. "
        "Packed in two groups it still takes 15 sheets, so the holes built first come first, and hole 3's wood can wait for its loop "
        "test. The 8th hole joins batch B once it has a cut list (about one more sheet with batch B's spare, estimate).",
        f"- **Why {n12} and not fewer:** the pieces add up to {area12:.1f} sheets of 12 mm by area, and the saw cuts between them take about "
        "another quarter of a sheet (each cut is 0.4 wide), so 14 sheets can't hold them: 15 is the minimum (checked by an independent "
        "review, 17 Dec).",
        "- **Why each hole wasted wood on its own:** every hole's parts end part-way into its last sheet (hole 1's second sheet is 55% spare, "
        "hole 2's fourth half spare, holes 3 and 7 a third to a half). Nested together, those gaps take other holes' pieces.",
        f"- **What's left over:** the dashed rectangles on the pictures, about {spare:.1f} sheets in all, most of it on each batch's last "
        "sheet. Keep every piece over about 10 × 30: the 8th hole, signs and fixes come from it.",
        "- **3.6 mm:** one sheet carries hole 5's two skins and six box bottoms, hole 1's band and hole 6's false floor. The band is cut in four "
        "pieces (122, 122, 41.6, 41.6; it needs 314) instead of three, so it fits. **Buy a second 3.6 mm sheet anyway (S$11.75):** that one sheet "
        "holds two holes' one-piece skins, so a mis-cut or a band that won't bend would otherwise mean another trip to Eunos; unused, it "
        "makes the hole signs.",
        "",
        "## How to cut it",
        "",
        "1. **Measure one sheet first** (length, width, thickness). Plywood sold as 12 mm is often 11–11.5. The plan leaves 0.5 spare along "
        "every strip and 0.4 across the sheet, so sheets down to 243.5 × 121.6 work. The exceptions are by design: hole 2's tops, and the "
        "rails and ribs cut across the full sheet beside them (121.85 long, the sheet's width less the saw cut), and the island's 122 square. "
        "On a narrower sheet they just come out a few mm shorter: trim each of hole 2's modules' rails and ribs to its own top at assembly.",
        "2. **Grain (the island band):** on most sheets the face grain runs along the 244 length. The band pieces (3.6 mm, C1–C4) are drawn "
        "standing across the sheet, so their grain runs up the band's 10 cm height: that way 3.6 mm plywood is several times more flexible "
        "round the island's 60 radius (APA's minimum radii for 6 mm plywood are about 60 cm across the grain and 150 along it; scaled to "
        "3.6 mm, about 35 and 85, estimate; the source's wording of which way is \"across\" wasn't checked). At 0.30% surface strain it "
        "should bend either way: **the test decides.** Before cutting the rest, bend band piece C1 (122 long) until its ends are about 102 "
        "apart with its middle 28.5 out from the line between them: that's the island's 60 radius. If it cracks, or the sheet's grain runs "
        "the short way, cut the band along the sheet instead, on the spare 3.6 mm sheet: two 10 strips the full 244 long (244 + 70 of band).",
        "3. **Label as you cut, and keep every offcut:** write hole·part (for example 2·E3, 6·4B) on every piece in pencil as it comes off the "
        "saw, and keep one pile (or bag, for small pieces) per hole; tick each piece off in the table at the end. The hole's own cutting "
        "diagram and README say where each part goes. Ask the shop not to bin any offcut: small parts of several holes sit among them.",
        f"4. **Shop or home:** about {cuts(all12)} saw cuts in all. The shop makes about {shop_cuts(all12)}: the rips, and every piece 25 cm "
        f"or longer. Small pieces of one kind come off as one labelled strip (4·P×7 = a strip of 7 pole feet, 8 × 58.4; 5·3A×4 = 4 cup-box "
        f"sides), and the odd small piece left at a strip's end goes home with it; cutting them apart is about {cut_counts(all12)[1]} cuts at "
        "home with a hand or mitre saw. Many panel-saw shops won't cut pieces under about 15 cm anyway. Ask the price per cut.",
        "5. **At home, as before:** circles (island, discs), diagonals (ramp walls and ribs, hole 5's side boards), arches (hole 5's sign, "
        "hole 6's far wall), curves (hole 5's formers), slots (hole 2's wheels, after measuring them), notches and every cup hole.",
        "",
        "## The cutting list, sheet by sheet",
        "",
        "Strips are ripped along the sheet's 244 length, in order from one long edge. Inside a strip: cross-cut at the widths given, left "
        "to right, then rip each block into the pieces listed with it (a block's pieces are listed top to bottom). A ×n right after a part "
        "(4·P×7, 5·3A×4) means one strip holding n of those small pieces end to end with saw cuts between: the shop cuts the strip, home "
        "cuts it apart. A ×n at the end of an entry means n of the same in a row. **home:** the end of a strip with odd small pieces goes "
        "home uncut, labelled with what's in it.",
        "",
    ]
    for (b, holes, when, shs) in batches:
        L += [f"## Batch {b}: holes {', '.join(map(str, holes))}", "", f"{when}.", ""]
        for sh in shs:
            L += sheet_md(sh)
        if b == thin_name[0]:
            L += [f"### Sheet {thin_name} · 3.6 mm · holes 1, 5, 6", "",
                  "- Cross-cut at 222.1: the right part (21.9 wide) rips into band pieces 1·C1 and 1·C2 (10 × 122 each, across the grain).",
                  "- Left part: cross-cut at 141.7. Its left block: rip off 5·2J ramp skin 141.7 × 80; from the 41.6 left over, cut band pieces "
                  "1·C3 and 1·C4 (10 × 41.6, across the grain), then six 5·3B box bottoms 14.5 × 14.5, and 6·FT (false floor) from the rest.",
                  "- The middle block (80 wide): 5·1D run-up skin 80 × 101 (turned), and 6·FT's second piece 80 × 20.6.", ""]
    L += ["## Every piece: what it does and where it goes", "",
          "Grouped by hole. Qty is pieces to cut; Sheet is where they are in this plan (A = batch A, B = batch B).", ""]
    rows = OrderedDict()
    for p in parts:
        rows.setdefault((p["hole"], p["key"], p["name"], p["L"], p["W"], p["kind"], "12"), []).append(p)
    for (h, pid, name, x, y, w, hh) in lay36:
        key = (h, pid.rstrip("0123456789"), name.split(" (")[0], round(max(w, hh), 1), round(min(w, hh), 1), "rect", "3.6")
        rows.setdefault(key, []).append(dict(hole=h, id=pid, q=1))
    cur = None
    order = lambda nm: (nm[0], int(nm[1:]))                                   # noqa: E731
    for key in sorted(rows, key=lambda k: (k[0], k[6] != "12")):
        ps = rows[key]
        h, k, name, Lc, Wc, kind, th = key
        if h != cur:
            cur = h
            L += ["", f"### Hole {h}, {HOLE_NAME[h]}", "", "| ✓ | Part | Size | Qty | mm | What it does, where it goes | Sheet |", "|---|---|---|---|---|---|---|"]
        ids = [p["id"] for p in ps]
        idtxt = ids[0] if len(set(ids)) == 1 else f"{ids[0]}–{ids[-1]}"
        shs = sorted({s_ for p in ps for s_ in sheet_of.get((h, p["id"]), [])}, key=order)
        note = does(h, ps[0]["id"]) or does(h, k)
        if kind == "blank":
            note = note + " (a blank: shaped at home)" if note else "A blank: shaped at home"
        if kind == "offcut":
            note += " (small: from any offcut)"
        L.append(f"| ☐ | {h}·{idtxt} {name} | {fmt(max(Lc, Wc))} × {fmt(min(Lc, Wc))} | {sum(p['q'] for p in ps)} | {th} | {note} | "
                 f"{', '.join(shs) if shs else 'offcut'} |")
    L.append("")
    return "\n".join(L)


def main():
    parts = collect()
    p12 = [p for p in parts if p["th"] == "12"]
    lay36 = layout_36()
    batches = []
    for (b, holes, when) in BATCHES:
        shs = pack_12(expand([p for p in p12 if p["hole"] in holes]))
        for i, sh in enumerate(shs):
            sh.name = f"{b}{i + 1}"
        batches.append((b, holes, when, shs))
    thin_b = next(b for (b, holes, _, _) in batches if {1, 5, 6} <= set(holes))
    thin_name = f"{thin_b}{len(next(shs for (b, _, _, shs) in batches if b == thin_b)) + 1}"
    for (b, holes, when, shs) in batches:
        svg, w, h = batch_svg(b, holes, when, shs, lay36 if b == thin_b else None)
        render(svg, w, h, os.path.join(ROOT, "for-the-carpenter", f"combined-cutting-{b}"))
    open(os.path.join(ROOT, "for-the-carpenter", "combined-order.md"), "w").write(order_md(p12, batches, lay36, thin_name))
    all12 = [sh for (_, _, _, shs) in batches for sh in shs]
    pieces = expand(p12)
    print(f"12 mm: {len(pieces)} pieces, {sum(p['L']*p['W'] for p in pieces)/(SX*SY):.2f} sheets of area -> {len(all12)} sheets; "
          f"cuts {cuts(all12)}: shop {shop_cuts(all12)}, home {cut_counts(all12)[1]}; 3.6 mm: sheet {thin_name}")
    for sh in all12:
        sp = max(spares(sh), key=lambda r: r[2] * r[3], default=None)
        print(f"  sheet {sh.name}: {used(sh)/(SX*SY)*100:5.1f}% used, holes {holes_on(sh)}"
              + (f", biggest spare {sp[2]:.0f} × {sp[3]:.0f}" if sp else ""))
    print("wrote for-the-carpenter/combined-order.md")


if __name__ == "__main__":
    main()
