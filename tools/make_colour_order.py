#!/usr/bin/env python3
"""The whole plywood order for holes 1-8 on one page, every piece coloured by its hole (one colour per hole).

Usage:  python3 tools/make_colour_order.py
Writes: for-the-carpenter/colour-coded-order.svg and .png   all 19 sheets (A1-A10, the spare, B1-B8) to scale,
                                                             the colour key and how many pieces each hole has
        for-the-carpenter/colour-coded-order.md              the same counts as a table

Layouts come from make_combined_cut_list.py (holes 1-7: A1-A9, A10 in 3.6 mm, B1-B6; the same seeded layouts as
combined-order.md and the cutter sheets) and make_hole08_build.py (hole 8: B7, B8, as Rev 08). Colours are
HOLE_FILL / HOLE_EDGE in make_combined_cut_list.py, shared with every other cutting drawing.
Run make_combined_cut_list.py first if a hole's sizes change. PNGs need node and Playwright.
"""
import math, os, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_combined_cut_list as C  # noqa: E402
import make_hole08_build as H8M  # noqa: E402
from make_yard_sheets import ROOT, INK, INK2, INK3, PRICES, t, render, wrap_svg  # noqa: E402

OUT = os.path.join(ROOT, "for-the-carpenter", "colour-coded-order")


def sheets():
    """[(name, thickness, batch, items[(hole, label, x, y, w, h)], spare_rects)] in cutting order, plus the hole-8 parts."""
    parts = C.collect()
    p12 = [p for p in parts if p["th"] == "12"]
    out = []
    for (bn, holes, _) in C.BATCHES:
        shs = C.pack_12(C.expand([p for p in p12 if p["hole"] in holes]))
        for i, sh in enumerate(shs):
            items = [(pc["hole"], C.label_of(pc), x, y, l, h) for st in sh.strips for sk in st["stacks"] for (pc, x, y, l, h) in sk["items"]]
            out.append((f"{bn}{i + 1}", "12 mm", bn, items, C.spares(sh)))
        if bn == "A":
            lay = C.layout_36()
            out.append((f"A{len(shs) + 1}", "3.6 mm", "A", [(h, f"{h}·{pid}", x, y, w, hh) for (h, pid, _, x, y, w, hh) in lay], []))
            out.append(("spare", "3.6 mm", "A", [], []))
    for name, lay in (("B7", H8M.B7_LAYOUT), ("B8", H8M.B8_LAYOUT)):
        out.append((name, "12 mm", "B", [(8, f"8·{pid}", x, y, w, h) for (pid, _, x, y, w, h, _) in lay], []))
    return out, parts


def counts(shs, parts):
    """Per hole: finished parts in 12 mm and 3.6 mm (as each hole's own cut list counts them: a blank is one part),
    the pieces the shop hands over (a labelled strip of small parts is one), and the sheets the hole is on."""
    c = {h: Counter() for h in range(1, 9)}
    for p in parts:
        if p["th"] == "12":
            c[p["hole"]]["p12"] += p["q"]
    for (h, *_r) in C.layout_36():
        c[h]["p36"] += 1
    for (_, _, _, _, q, _) in H8M.parts():
        c[8]["p12"] += q
    on = {h: [] for h in range(1, 9)}
    for (name, th, _, items, _) in shs:
        for (h, *_r) in items:
            c[h]["saw12" if th == "12 mm" else "saw36"] += 1
            if name not in on[h]:
                on[h].append(name)
    return c, on


def main():
    shs, parts = sheets()
    c, on = counts(shs, parts)
    n12 = sum(1 for s in shs if s[1] == "12 mm")
    n36 = sum(1 for s in shs if s[1] == "3.6 mm")
    cost = n12 * PRICES["12"] + n36 * PRICES["3.6"]
    assert (n12, n36) == (17, 2), (n12, n36)
    S, cols = 2.25, 4
    cw, rh = C.SX * S + 46, C.SY * S + 74
    top = 560
    rows = math.ceil(len(shs) / cols)
    W, H = int(40 + cols * cw), int(top + rows * rh + 40)
    b = [t(40, 52, "The whole plywood order, holes 1–8, colour-coded by hole (18 Dec). Sizes in cm", 30, INK, weight="bold"),
         t(40, 88, f"Buy {n12} sheets of 12 mm and {n36} of 3.6 mm (one an uncut spare), each 244 × 122: S${cost:.2f} incl. GST at "
                   "Sing Mah Hup Kee's prices. Every piece is filled in its hole's colour.", 17, INK),
         t(40, 114, "Batch A (holes 1, 2, 5, 6) is cut first; batch B (holes 3, 4, 7) after hole 3's loop test, and B7–B8 (hole 8) after its mock-up. "
                    "Hatched = spare: keep it.", 15, INK2),
         t(40, 136, "Same layouts as combined-order.md, the cutter sheets and the Rev 08 PDF (B7, B8). As each piece comes off the saw, "
                    "write hole·part on it and put a dab of its colour on an edge.", 15, INK2)]
    # the key and the counts
    y0 = 178
    heads = (("Colour", 0), ("Hole", 120), ("12 mm parts", 420), ("3.6 mm parts", 545), ("Pieces off the saw", 680), ("On sheets", 860))
    for h_, dx in heads:
        b.append(t(40 + dx, y0, h_, 14, INK3, weight="bold"))
    tot = Counter()
    for i, h in enumerate(range(1, 9)):
        y = y0 + 32 + i * 31
        b.append(f'<rect x="40" y="{y - 18}" width="100" height="24" rx="3" fill="{C.HOLE_FILL[h]}" stroke="{C.HOLE_EDGE[h]}" stroke-width="2"/>')
        b.append(t(90, y - 1, C.HOLE_COLOUR[h], 13, INK, "middle", "bold"))
        b.append(t(160, y, f"Hole {h}, {C.HOLE_NAME[h]}", 16, INK, weight="bold"))
        b.append(t(460, y, str(c[h]["p12"]), 16, INK, "middle"))
        b.append(t(585, y, str(c[h]["p36"]) if c[h]["p36"] else "–", 16, INK, "middle"))
        saw = c[h]["saw12"] + c[h]["saw36"]
        b.append(t(760, y, str(saw), 16, INK, "middle"))
        b.append(t(900, y, ", ".join(on[h]), 14, INK2))
        tot.update({k: c[h][k] for k in ("p12", "p36", "saw12", "saw36")})
    y = y0 + 32 + 8 * 31 + 6
    b.append(f'<line x1="40" y1="{y - 20}" x2="1500" y2="{y - 20}" stroke="{INK3}"/>')
    b.append(t(160, y, "All eight holes", 16, INK, weight="bold"))
    b.append(t(460, y, str(tot["p12"]), 16, INK, "middle", "bold"))
    b.append(t(585, y, str(tot["p36"]), 16, INK, "middle", "bold"))
    b.append(t(760, y, str(tot["saw12"] + tot["saw36"]), 16, INK, "middle", "bold"))
    b.append(t(900, y, f"{n12} × 12 mm + {n36} × 3.6 mm sheets", 14, INK, weight="bold"))
    nx = 1580
    notes = ["Parts: as on each hole's own cut list. A blank (the island,",
             "a ramp blank, hole 8's wedge and plug blanks) is one part;",
             "it becomes several pieces at home.",
             "Pieces off the saw: what the shop hands over. Small parts",
             "of one kind come as one labelled strip, cut apart at home.",
             "The spare 3.6 mm sheet is for a failed bend on hole 1's",
             "band or hole 5's skins. No spare 12 mm sheet is bought."]
    b.append(t(nx, y0, "How to read the counts", 14, INK3, weight="bold"))
    for i, s_ in enumerate(notes):
        b.append(t(nx, y0 + 28 + i * 22, s_, 13.5, INK2))
    # the sheets
    for i, (name, th, bn, items, spare_rects) in enumerate(shs):
        r, k = divmod(i, cols)
        ox, oy = 40 + k * cw, top + r * rh
        hs = sorted({h for (h, *_r) in items})
        if name == "spare":
            b.append(t(ox, oy - 30, "Spare · 3.6 mm", 17, INK, weight="bold"))
            b.append(t(ox, oy - 11, "uncut: keep it whole", 12.5, INK2))
            b.append(f'<rect x="{ox}" y="{oy}" width="{C.SX * S}" height="{C.SY * S}" fill="#f4f5f7" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
            b.append(t(ox + C.SX * S / 2, oy + C.SY * S / 2 + 5, "spare 3.6 mm sheet, uncut", 14, INK3, "middle"))
            continue
        used = sum(w * h for (_, _, _, _, w, h) in items) / (C.SX * C.SY) * 100
        sub = "holes " + ", ".join(map(str, hs)) + f" · {len(items)} pieces · {used:.0f}% used"
        C.draw_sheet(b, ox, oy, S, f"{name} · {th}" + (" · batch " + bn), sub, items, spare_rects, f"cc{i}")
        # a coloured tab per hole on the sheet, so the mix shows at a glance
        for j, h in enumerate(hs):
            b.append(f'<rect x="{ox + C.SX * S - 22 - j * 24:.1f}" y="{oy - 44}" width="20" height="14" rx="2" fill="{C.HOLE_FILL[h]}" '
                     f'stroke="{C.HOLE_EDGE[h]}" stroke-width="1.5"/>')
            b.append(t(ox + C.SX * S - 12 - j * 24, oy - 33, str(h), 10, INK, "middle", "bold"))
    b.append(t(40, H - 14, "Claude's drawing, from tools/make_colour_order.py (18 Dec). Holes 1–7 are the 17 Dec combined proposal; hole 8 is Rev 08. "
                           "Not ordered or cut until STATUS.md says so.", 12, INK3))
    render(wrap_svg(W, H, "Plywood order, colour-coded", b), W, H, OUT)
    # the markdown table
    L = ["# The plywood order, colour-coded by hole (18 Dec)", "",
         "Made by `tools/make_colour_order.py`; the picture is `colour-coded-order.png`. Sizes in cm.", "",
         f"**Buy {n12} sheets of 12 mm and {n36} sheets of 3.6 mm (one an uncut spare), each 244 × 122: S${cost:.2f}** "
         "incl. GST at Sing Mah Hup Kee's prices. No other thickness is needed.", "",
         "| Colour | Hole | 12 mm parts | 3.6 mm parts | Pieces off the saw | On sheets |", "|---|---|---|---|---|---|"]
    for h in range(1, 9):
        L.append(f"| {C.HOLE_COLOUR[h]} | {h} {C.HOLE_NAME[h]} | {c[h]['p12']} | {c[h]['p36'] or '–'} | "
                 f"{c[h]['saw12'] + c[h]['saw36']} | {', '.join(on[h])} |")
    L.append(f"| | **All eight holes** | **{tot['p12']}** | **{tot['p36']}** | **{tot['saw12'] + tot['saw36']}** | "
             f"**{n12} × 12 mm + {n36} × 3.6 mm** |")
    L += ["", "| Sheet | Thickness | Batch | Holes on it | Pieces |", "|---|---|---|---|---|"]
    for (name, th, bn, items, _) in shs:
        hs = sorted({h for (h, *_r) in items})
        L.append(f"| {name} | {th} | {bn} | " + (", ".join(f"{h} ({C.HOLE_COLOUR[h]})" for h in hs) or "spare, uncut") + f" | {len(items)} |")
    L += ["", "- **Parts** are counted as on each hole's own cut list: a blank (hole 1's island, hole 5's ramp blanks, hole 8's ramp, "
          "wedge and plug blanks) is one part and becomes several pieces at home.",
          "- **Pieces off the saw** is what the shop hands over: small parts of one kind come as one labelled strip, cut apart at home.",
          "- Mark each piece with its hole·part in pencil and a dab of its hole's colour on an edge, then sort into one pile per colour.", ""]
    open(OUT + ".md", "w").write("\n".join(L))
    print(f"{n12} x 12 mm + {n36} x 3.6 mm, S${cost:.2f}; parts 12 mm {tot['p12']}, 3.6 mm {tot['p36']}; off the saw {tot['saw12'] + tot['saw36']}")
    for h in range(1, 9):
        print(f"  hole {h} ({C.HOLE_COLOUR[h]}): {c[h]['p12']} + {c[h]['p36']} parts; {c[h]['saw12'] + c[h]['saw36']} pieces; sheets {on[h]}")


if __name__ == "__main__":
    main()
