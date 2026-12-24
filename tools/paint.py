#!/usr/bin/env python3
"""The course colours (team, 23 Dec): the six Nippon Paint colours they chose, white, bare wood and grass, and what each one goes on.

Every 3D model and team picture takes its colours from here: change a line, then run tools/make_skeleton_pack.py,
tools/make_3d_viewer.py, tools/make_colour_sheet.py and tools/make_poster.py (that one needs Blender). The hex values were read off the team's pictures of the colour
chart; a screen only comes close to real paint, so check a real chip in the shop.
"""
PAINT = {                                          # key: (name, code, colour on the chart)
    "red": ("Talk Of The Town", "NP AC 2070 A", "#CF3E43"),
    "yellow": ("Deep Marigolds", "NP AC 2054 A", "#FFBA00"),
    "darkgrey": ("Puritan Black", "NP N 1982 D", "#636770"),
    "blue": ("Tremont Blue", "NP PB 1519 A", "#224B89"),
    "brown": ("Wooden Door", "NP N 3136 A", "#6D4B3F"),
    "lightgrey": ("Jumbo Elephant", "NP N 3107 P", "#ACB1B5"),
    "white": ("White", "no chip chosen", "#FFFFFF"),
}
GRASS = ("Grass", "artificial turf, not paint", "#4F8737")      # a typical turf green, not matched: there's no photo of the team's rolls yet
WOOD = ("Bare wood", "plywood with clear varnish, not paint", "#DEBD8C")      # typical plywood: the real colour depends on the sheets bought
OWN = dict(wood=WOOD, grass=GRASS)                          # materials that aren't paint
BORDER = {1: "brown", 2: "brown", 3: "lightgrey", 4: "lightgrey", 5: "red", 6: "brown", 7: "blue", 8: "blue"}
FLOOR = {3: "darkgrey", 4: "lightgrey", 5: "wood", 7: "lightgrey", 8: "lightgrey"}          # floors; the other holes have grass
TURF = (1, 2, 6)

# What to show beside each hole: (colour, painted or not, where)
KEY = {
    1: [("brown", "Paint", "side boards, ramp sides, island edge and frame"), ("grass", "Grass", "lane, ramp and island"),
        ("blue", "Bought mat", "on the floor round the island")],
    2: [("brown", "Paint", "side and end boards"), ("grass", "Grass", "the whole lane")],
    3: [("lightgrey", "Paint", "side and end boards, funnel boards"), ("darkgrey", "Paint", "the road"), ("white", "Paint", "road markings"),
        ("yellow", "Paint", "both taxis"), ("red", "3D print", "the loop, in the nearest red filament")],
    4: [("lightgrey", "Paint", "floor, walls and bench fronts"), ("blue", "Paint", "seats and the stripe"), ("darkgrey", "Paint", "windows"),
        ("white", "Paint", "doors"), ("yellow", "Paint", "two headlights")],
    5: [("red", "Paint", "side boards and back board"), ("wood", "Bare wood", "lane and ramp, with clear varnish")],
    6: [("brown", "Paint", "side and end boards, angled board, wall, kicker, bank, wedges"), ("grass", "Grass", "tee and green"), ("blue", "Paint", "left tunnel"),
        ("red", "Paint", "middle tunnel"), ("yellow", "Paint", "right tunnel")],
    7: [("red", "Paint", "both towers, the bridge's edges and its supports"), ("blue", "Paint", "both platforms' sides and ends, the open end too"), ("lightgrey", "Paint", "both decks and the top of the bridge"),
        ("red", "Rope", "the main ropes and the hangers")],
    8: [("blue", "Paint", "side and end boards, centre ramp"), ("lightgrey", "Paint", "the whole lane"), ("yellow", "Paint", "four wedges")],
}


def swatch(key):
    """(name, code, colour); grass and bare wood sit beside the paints but aren't paint."""
    return OWN[key] if key in OWN else PAINT[key]


def css(key):
    """What to fill a swatch with on a page: the flat paint, a tuft of grass or a bit of grain."""
    if key == "wood":
        return "repeating-linear-gradient(2deg,#0000 0 4px,#a9824a55 4px 5px,#0000 5px 9px,#fff3 9px 10px)," + WOOD[2]
    if key != "grass":
        return PAINT[key][2]
    return ("repeating-linear-gradient(78deg,#0000 0 2px,#7db04c88 2px 3px,#0000 3px 6px),repeating-linear-gradient(101deg,#0000 0 3px,#2f5f2499 3px 4px,#0000 4px 7px),"
            + GRASS[2])


def rgb(key):
    h = swatch(key)[2]
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def on_wood(h, p):
    """The paint on one plywood piece (a make_skeleton_model.Piece), or None if it ends up out of sight and stays bare."""
    k = p.kind
    if k == "Bench top":
        return "blue"
    if k == "Ball tray":
        return None                                # its felt covers it
    if h in FLOOR and (k.lower().startswith(("deck", "tee deck", "goal deck")) or k in ("Ramp", "Lane base", "Bridge")):
        return FLOOR[h]
    if h == 1 and k in ("Lane base", "Island top", "Island cross piece", "Island long piece"):
        return BORDER[h]                           # their edges show under the grass
    if k == "Taxi half":
        return "yellow"
    if h == 7 and p.box == "Bridge":               # San Francisco red (team, 23 Dec); its top is a floor, above
        return "red"
    if h == 7 and k == "Cross piece" and round(p.o[0]) in (688, 2500):
        return BORDER[h]                           # the platforms' open ends, either side of the bridge
    if "ross piece" in k or "support" in k or "eck" in k or k in ("Ramp", "Box floor", "Stop board"):
        return None
    return BORDER[h]


def words(h):
    """One line for a document: 'Wooden Door NP N 3136 A: side boards ...'"""
    return "; ".join(f"{PAINT[c][0]} ({PAINT[c][1]}): {where}" if how == "Paint" else f"{how}: {where}" for c, how, where in KEY[h])
