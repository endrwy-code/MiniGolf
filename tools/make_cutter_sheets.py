#!/usr/bin/env python3
"""Shop drawings for the panel-saw operator: one page per plywood sheet, in millimetres, the way a cutter reads them.

Usage:  python3 tools/make_cutter_sheets.py
Writes: for-the-carpenter/cutter-sheets/cutter-sheets.pdf   (cover page + one A4 page per sheet, print this)
        for-the-carpenter/cutter-sheets/00-order.png, sheet-A1.png ... sheet-B6.png   (the same pages as pictures)

Takes the layouts from tools/make_combined_cut_list.py (the combined order: holes 1-7 nested together, two batches),
so it always matches combined-order.md. Change a hole's tool, re-run make_combined_cut_list.py, then this.

Every page: the sheet to scale with each piece's mark (hole·part) and size, strip numbers and strip widths down the
left edge, the cutting sequence (rip strips -> cross-cut blocks -> rip/trim pieces), and the parts list.
First number of a size = along the 2440 edge (the grain), second = across it. Needs node + Playwright.
"""
import json, os, re, subprocess, sys, tempfile
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_combined_cut_list as C                                            # noqa: E402
from make_yard_sheets import ROOT, FONT, INK, INK2, INK3, PAPER, PRICES, t     # noqa: E402

OUT = os.path.join(ROOT, "for-the-carpenter", "cutter-sheets")
PW, PH = 1000, 1414                     # page (A4 portrait proportions), px
X0, Y0, S = 64, 200, 3.6                # sheet drawing origin and scale (px per cm)
KERF_MM = round(C.K * 10)


def mm(v):
    return f"{round(v * 10):d}"


def sz(l, h):
    return f"{mm(l)} × {mm(h)}"


def wrap(s, n):
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    return lines + ([cur] if cur else [])


def note_of(pc):
    if pc["kind"] == "strip":
        each = re.sub(r"× ([\d.]+)", lambda m: "× " + mm(float(m.group(1))), pc["name"].split("(")[-1].rstrip(")"))
        return f"then cut apart: {each}"
    if pc["kind"] == "blank":
        return "square ends, fitted at the build" if pc["key"] == "FW" else "shape: see the shapes pages"
    if pc["kind"] == "offcut":
        return "small piece"
    return ""


# ------------------------------------------------------------------ the cutting sequence, in words -------------
def block_text(sk, H):
    """One block of a strip: what comes out of it (sizes are on the drawing and in the parts list)."""
    its = sorted(sk["items"], key=lambda r: r[2])
    out = []
    for (pc, x, y, l, h) in its:
        s = C.label_of(pc)
        if len(its) > 1:
            s += f" ({mm(h)})"
        if sk["w"] - l > 0.5:
            s += f" trim to {mm(l)}"
        out.append(s)
    if len(its) == 1 and abs(its[0][4] - H) < 0.05:
        return out[0]
    if len(its) == 1:
        return f"rip to {mm(its[0][4])}, " + out[0]
    return "rip " + " + ".join(C.squash(out))


def steps_12(sh):
    """[(heading, [lines])] for a 12 mm sheet."""
    st0 = sh.strips[0]
    full = len(sh.strips) == 1 and st0["h"] >= C.FIT_Y
    steps = []
    if full:
        shop = [sk for sk in st0["stacks"] if not C.is_home(sk)]
        steps.append(("1. CROSS-CUT the sheet (stop from the left end), no rip first:",
                      [" | ".join(mm(sk["w"]) for sk in shop)]))
        lines = []
        for i, sk in enumerate(shop):
            lines.append(f"Block {i + 1} ({mm(sk['w'])}): " + block_text(sk, st0["h"]))
        rest = C.SX - st0["x_used"]
        if rest > 0.5:
            lines.append(f"Rest ({mm(rest - C.K)} × 1220): offcut, keep")
        steps.append(("2. Each block:", lines))
        return steps
    rips = [mm(st["h"]) for st in sh.strips]
    tail = C.SY - sh.y_used - C.K
    if sh.name == "B4":                                 # C.HOLD: S1 and S2 (7·D2, D3) stay in one piece until the grass is measured
        steps.append(("1. RIP the sheet lengthwise into strips (fence from the BOTTOM edge, in this order):",
                      [" | ".join(f"S{j + 1} {rips[j]}" for j in range(len(rips) - 1, 1, -1)),
                       f"Stop there. Keep the top piece (about 210) whole. LATER, at the height we give you: S1 and S2, drawn at {rips[0]}."]))
    else:
        steps.append(("1. RIP the sheet lengthwise into strips (fence from the top edge, in this order):",
                      [" | ".join(f"S{j + 1} {r}" for j, r in enumerate(rips))
                       + (f"   (last {mm(tail)} = offcut, keep)" if tail > 0.5 else "")]))
    lines = []
    for j, st in enumerate(sh.strips):
        shop = [sk for sk in st["stacks"] if not C.is_home(sk)]
        home = [sk for sk in st["stacks"] if C.is_home(sk)]
        parts = [f"{mm(sk['w'])} → " + block_text(sk, st["h"]) for sk in shop]
        if home:
            small = C.squash([C.label_of(pc) for sk in home for (pc, *_r) in sk["items"]])
            parts.append(f"rest from {mm(home[0]['x'])}: small pieces, cut last ({', '.join(small)})")
        elif C.SX - st["x_used"] - C.K > 0.5:
            parts.append("rest: offcut")
        lines.append(f"S{j + 1} ({mm(st['h'])}):  " + ("LATER: " if sh.name == "B4" and j < 2 else "") + "  ·  ".join(parts))
    steps.append(("2. CROSS-CUT each strip (stop from the left end), then rip / trim each block:", lines))
    return steps


def pieces_12(sh):
    rows = OrderedDict()
    for st in sh.strips:
        for sk in st["stacks"]:
            for (pc, x, y, l, h) in sk["items"]:
                k = (C.label_of(pc), sz(l, h), note_of(pc) or ("small piece" if C.is_home(sk) else ""))
                rows[k] = rows.get(k, 0) + 1
    return [(lab, s, q, n) for (lab, s, n), q in rows.items()]


def items_12(sh):
    return [(pc["hole"], C.label_of(pc), x, y, l, h) for st in sh.strips for sk in st["stacks"] for (pc, x, y, l, h) in sk["items"]]


# ------------------------------------------------------------------ the 3.6 mm sheet (laid out by hand) ---------
def steps_36(lay):
    P = {(h, pid, n): (x, y, w, hh) for (h, pid, n, x, y, w, hh) in lay}
    g = lambda pid: next(v for (h, p, n), v in P.items() if p == pid)
    skin = g("2J")
    run = g("1D")
    c1 = g("C1")
    c3 = g("C3")
    bx = g("3B")
    ft = [v for (h, p, n), v in P.items() if p == "FT"]
    x_run_end = run[0] + run[2]
    return [("1. CROSS-CUT the sheet (stop from the left end):",
             [f"{mm(skin[2])} | {mm(run[2])} | rest {mm(C.SX - x_run_end - C.K)}"]),
            ("2. Each block:",
             [f"Block 1 ({mm(skin[2])}): rip {mm(skin[3])} → 5·2J ramp skin {sz(skin[2], skin[3])}. "
              f"From the {mm(C.SY - skin[3] - C.K)} left over: cross-cut 2 × {mm(c3[2])} → 1·C3, 1·C4 {sz(c3[2], c3[3])}, not needed: spare; "
              f"then rip {mm(bx[3])} and cross-cut 6 × {mm(bx[2])} → 5·3B box bottoms; the rest → 6·FT {sz(ft[0][2], ft[0][3])}",
              f"Block 2 ({mm(run[2])}): cut at {mm(run[3])} → 5·1D run-up skin {sz(run[2], run[3])}; rest → 6·FT {sz(ft[1][2], ft[1][3])}",
              f"Block 3 (rest): cross-cut 2 × {mm(c1[2])} → 1·C1, 1·C2 {sz(c1[2], c1[3])}, not needed: spare"])]


def pieces_36(lay):
    rows = OrderedDict()
    for (h, pid, n, x, y, w, hh) in lay:
        note = {"C": "not needed (old band): spare", "FT": "false floor"}.get(pid[0] if pid[0] == "C" else pid, "")
        k = (f"{h}·{pid}", sz(w, hh), note)
        rows[k] = rows.get(k, 0) + 1
    return [(lab, s, q, n) for (lab, s, n), q in rows.items()]


# ------------------------------------------------------------------ drawing ------------------------------------
def draw(b, items, sh=None, offcuts=(), uid="p"):
    X = lambda v: X0 + v * S
    Y = lambda v: Y0 + v * S
    b.append(f'<defs><pattern id="hz{uid}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<line x1="0" y1="0" x2="0" y2="8" stroke="#d5d9e0" stroke-width="2.5"/></pattern></defs>')
    b.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{C.SX * S}" height="{C.SY * S}" fill="url(#hz{uid})" stroke="{INK}" stroke-width="2.2"/>')
    for (fx, fy, fw, fh) in offcuts:
        lab = f"offcut {sz(fw, fh)} keep"
        if fh * S > 13 and fw * S > 5.0 * len(lab) + 8:
            b.append(t(X(fx + fw / 2), Y(fy + fh / 2) + 4, lab, 9.5, INK3, "middle"))
        elif fh * S > 13 and fw * S > 40:
            b.append(t(X(fx + fw / 2), Y(fy + fh / 2) + 4, "offcut", 9.5, INK3, "middle"))
    for (hole, lab, x, y, w, h) in items:
        b.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w * S:.1f}" height="{h * S:.1f}" fill="{C.HOLE_FILL[hole]}" '
                 f'stroke="{INK}" stroke-width="1"/>')
        wp, hp, cx, cy = w * S, h * S, X(x + w / 2), Y(y + h / 2)
        s = sz(w, h)
        if wp >= 80 and hp >= 34:
            b.append(t(cx, cy - 2, lab, 14, INK, "middle", "bold"))
            b.append(t(cx, cy + 14, s, 12.5, INK, "middle"))
        elif wp >= 120 and hp >= 13:
            b.append(t(cx, cy + 4, f"{lab}   {s}", 10.5, INK, "middle", "bold"))
        elif wp >= 62 and hp >= 13:
            b.append(t(cx, cy + 4, lab, 10.5, INK, "middle", "bold"))
        elif hp >= 110 and wp >= 13:
            b.append(t(cx, cy, f"{lab}   {s}", 10.5, INK, "middle", "bold", f'transform="rotate(-90 {cx:.1f} {cy:.1f})" dominant-baseline="middle"'))
        elif hp >= 44 and wp >= 11:
            b.append(t(cx, cy, lab, 9.5, INK, "middle", "bold", f'transform="rotate(-90 {cx:.1f} {cy:.1f})" dominant-baseline="middle"'))
        elif wp >= 26 and hp >= 10:
            b.append(t(cx, cy + 3, lab, 7.5, INK, "middle"))
    # overall sizes + grain
    b.append(t(X(C.SX / 2), Y(0) - 26, "2440", 13, INK, "middle", "bold"))
    b.append(f'<line x1="{X(0)}" y1="{Y(0) - 18}" x2="{X(C.SX)}" y2="{Y(0) - 18}" stroke="{INK}" stroke-width="1"/>')
    for xx in (X(0), X(C.SX)):
        b.append(f'<line x1="{xx}" y1="{Y(0) - 24}" x2="{xx}" y2="{Y(0) - 12}" stroke="{INK}" stroke-width="1"/>')
    ax = X(C.SX) + 22
    b.append(f'<line x1="{ax}" y1="{Y(0)}" x2="{ax}" y2="{Y(C.SY)}" stroke="{INK}" stroke-width="1"/>')
    b.append(t(ax + 6, Y(C.SY / 2), "1220", 13, INK, "middle", "bold", f'transform="rotate(90 {ax + 6} {Y(C.SY / 2)})"'))
    gy = Y(C.SY) + 48
    b.append(f'<defs><marker id="ar{uid}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{INK2}"/></marker></defs>')
    b.append(f'<line x1="{X(70)}" y1="{gy}" x2="{X(174)}" y2="{gy}" stroke="{INK2}" stroke-width="1.5" '
             f'marker-start="url(#ar{uid})" marker-end="url(#ar{uid})"/>')
    b.append(t(X(C.SX / 2), gy + 17, "GRAIN (face veneer) runs along the 2440", 11.5, INK2, "middle"))
    # strips: numbers and widths down the left edge
    if sh is not None and not (len(sh.strips) == 1 and sh.strips[0]["h"] >= C.FIT_Y):
        for j, st in enumerate(sh.strips):
            y0, y1 = Y(st["y"]), Y(st["y"] + st["h"])
            b.append(f'<line x1="{X0 - 8}" y1="{y0 + 1}" x2="{X0 - 8}" y2="{y1 - 1}" stroke="{INK}" stroke-width="1"/>')
            for yy in (y0 + 1, y1 - 1):
                b.append(f'<line x1="{X0 - 12}" y1="{yy}" x2="{X0 - 4}" y2="{yy}" stroke="{INK}" stroke-width="1"/>')
            ym = (y0 + y1) / 2
            big = y1 - y0 >= 40
            b.append(t(X0 - 15, ym + (-3 if big else 4), f"S{j + 1}", 11, INK, "end", "bold"))
            if big:
                b.append(t(X0 - 15, ym + 11, mm(st["h"]), 11, INK, "end"))
            else:
                b.append(t(X0 - 38, ym + 4, mm(st["h"]), 9.5, INK2, "end"))
    elif sh is not None:                                # one full-height strip: show the cross-cut chain on top
        st = sh.strips[0]
        for sk in st["stacks"]:
            if C.is_home(sk):
                continue
            x0, x1 = X(sk["x"]), X(sk["x"] + sk["w"])
            b.append(f'<line x1="{x0 + 1}" y1="{Y(C.SY) + 14}" x2="{x1 - 1}" y2="{Y(C.SY) + 14}" stroke="{INK2}" stroke-width="1"/>')
            for xx in (x0 + 1, x1 - 1):
                b.append(f'<line x1="{xx}" y1="{Y(C.SY) + 9}" x2="{xx}" y2="{Y(C.SY) + 19}" stroke="{INK2}" stroke-width="1"/>')
            if x1 - x0 > 22:
                b.append(t((x0 + x1) / 2, Y(C.SY) + 30, mm(sk["w"]), 11, INK2, "middle", "bold"))


def text_lists(b, steps, pieces, y):
    """The cutting sequence (left column) and the parts list (right column), from y down. Returns the bottom."""
    lx, rx, cw = 40, 560, 500
    yl = y
    b.append(t(lx, yl, "CUTTING SEQUENCE", 14, INK, weight="bold"))
    yl += 22
    for head, lines in steps:
        for ln in wrap(head, 74):
            b.append(t(lx, yl, ln, 12, INK, weight="bold"))
            yl += 16
        for item in lines:
            if isinstance(item, tuple):
                h2, subs = item
                for ln in wrap(h2, 72):
                    b.append(t(lx + 8, yl, ln, 12, INK, weight="bold"))
                    yl += 15.5
                for s in subs:
                    for k, ln in enumerate(wrap(s, 76)):
                        b.append(t(lx + 22 if k == 0 else lx + 34, yl, ("• " if k == 0 else "") + ln, 11, INK))
                        yl += 14
                yl += 3
            else:
                for k, ln in enumerate(wrap(item, 80)):
                    m = re.match(r"^(S\d+ \(\d+\):|Block \d+ \(\d+\):)\s*(.*)$", ln) if k == 0 else None
                    if m:
                        b.append(t(lx + 8, yl, m.group(1), 11.5, INK, weight="bold"))
                        b.append(t(lx + 8 + 6.4 * len(m.group(1)) + 6, yl, m.group(2), 11.5, INK))
                    else:
                        b.append(t(lx + 8 if k == 0 else lx + 24, yl, ln, 11.5, INK))
                    yl += 15
                yl += 3
        yl += 6
    yr = y
    b.append(t(rx, yr, "PARTS LIST  (mm)", 14, INK, weight="bold"))
    yr += 20
    cols = (rx, rx + 92, rx + 190, rx + 222)
    for c, h in zip(cols, ("Mark", "Size", "Qty", "Note")):
        b.append(t(c, yr, h, 11, INK2, weight="bold"))
    b.append(f'<line x1="{rx}" y1="{yr + 5}" x2="{rx + 420}" y2="{yr + 5}" stroke="{INK3}"/>')
    yr += 19
    for (lab, s, q, n) in pieces:
        b.append(t(cols[0], yr, lab, 11.5, INK, weight="bold"))
        b.append(t(cols[1], yr, s, 11.5, INK))
        b.append(t(cols[2] + 10, yr, str(q), 11.5, INK, "end"))
        nl = wrap(n, 32) or [""]
        for k, ln in enumerate(nl):
            b.append(t(cols[3], yr + 13 * k, ln, 10, INK2))
        b.append(f'<line x1="{rx}" y1="{yr + 13 * (len(nl) - 1) + 5}" x2="{rx + 420}" y2="{yr + 13 * (len(nl) - 1) + 5}" stroke="#e6e8ee"/>')
        yr += 13 * (len(nl) - 1) + 17
    b.append(t(rx, yr + 8, f"Pieces on this sheet: {sum(q for (_, _, q, _) in pieces)}", 11, INK2))
    return max(yl, yr + 20)


def header(b, title, sub, hol):
    b.append(f'<rect x="0" y="0" width="{PW}" height="78" fill="{INK}"/>')
    b.append(t(40, 36, title, 24, "#ffffff", weight="bold"))
    b.append(t(40, 62, sub, 13, "#dfe3ea"))
    b.append(t(PW - 40, 36, "ALL SIZES IN MM", 15, "#ffffff", "end", "bold"))
    b.append(t(PW - 40, 60, f"Kerf {KERF_MM} mm  ·  sheet 2440 × 1220", 12, "#dfe3ea", "end"))
    x, y = 40, 96
    for h in hol:
        lab = f"Hole {h}: {C.HOLE_NAME[h]}"
        if x + 22 + 6.4 * len(lab) > PW - 30:
            x, y = 40, y + 18
        b.append(f'<rect x="{x}" y="{y}" width="16" height="12" fill="{C.HOLE_FILL[h]}" stroke="{INK}" stroke-width=".8"/>')
        b.append(t(x + 22, y + 11, lab, 11.5, INK2))
        x += 34 + 6.4 * len(lab)


def page(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}" font-family="{FONT}">'
            f'<rect width="{PW}" height="{PH}" fill="{PAPER}"/>' + "\n".join(body) + "</svg>")


def sheet_page(name, thick, batch, n, total, holes, items, steps, pieces, sh=None, offcuts=()):
    b = []
    header(b, f"SHEET {name}   ·   {thick} PLYWOOD", f"Page {n} of {total}  ·  batch {batch}  ·  1 sheet  ·  "
           "label every piece with its mark in pencil as it comes off the saw", holes)
    b.append(t(40, 132, "Mark = hole·part (e.g. 2·E3). Size = along the 2440 × across it. Hatched = offcut: keep every offcut. "
                        "Strips S1, S2 … count from the top edge.", 11.5, INK2))
    if name in C.HOLD:
        b.append(t(40, 150, C.HOLD[name], 12.5, "#b42318", weight="bold"))
    draw(b, items, sh, offcuts, name)
    bottom = text_lists(b, steps, pieces, Y0 + C.SY * S + 92)
    if bottom > PH - 20:
        print(f"  warning: sheet {name} runs to {bottom:.0f} px (page {PH})")
    return page(b)


def cover(batches, lay_name, n12, total):
    b = []
    header(b, "PLYWOOD CUTTING LIST", f"Mini golf, holes 1–7  ·  {total - 1} sheet drawings follow  ·  combined order "
           "(every hole nested together)", [1, 2, 3, 4, 5, 6, 7])
    y = 170
    b.append(t(40, y, "ORDER", 20, INK, weight="bold"))
    rows = [("Thickness", "Size", "Sheets", "Used for"),
            ("12 mm", "2440 × 1220", f"{n12}", "A1–A9 (batch A) + B1–B6 (batch B)"),
            ("3.6 mm", "2440 × 1220", "2", f"{lay_name} + the skirt sheet (hole 1's 7 skirt faces; the rest is spare)")]
    y += 30
    for i, r in enumerate(rows):
        for c, v in zip((40, 160, 320, 420), r):
            b.append(t(c, y, v, 17 if i else 13, INK if i else INK2, weight="bold" if (i and c < 400) else "normal"))
        b.append(f'<line x1="40" y1="{y + 9}" x2="960" y2="{y + 9}" stroke="#e6e8ee"/>')
        y += 32
    cost = n12 * PRICES["12"] + 2 * PRICES["3.6"]
    b.append(t(40, y + 4, f"About S${cost:.2f} incl. GST at Sing Mah Hup Kee's list prices (12 mm S${PRICES['12']}, 3.6 mm S${PRICES['3.6']}).",
               12.5, INK2))
    y += 50
    b.append(t(40, y, "BATCHES", 20, INK, weight="bold"))
    y += 28
    for (bn, holes, when, shs) in batches:
        extra = f" + {lay_name} (3.6 mm)" if any(h in holes for h in (1, 5, 6)) else ""
        b.append(t(40, y, f"Batch {bn}: sheets {bn}1–{bn}{len(shs)} (12 mm){extra}  ·  holes {', '.join(map(str, holes))}", 14, INK, weight="bold"))
        y += 20
        for ln in wrap(when + ".", 120):
            b.append(t(56, y, ln, 12.5, INK2))
            y += 17
        y += 8
    y += 16
    b.append(t(40, y, "NOTES FOR THE CUTTER", 20, INK, weight="bold"))
    y += 28
    notes = [
        "All sizes in millimetres. Every size is the finished piece; the saw kerf (4 mm) is already allowed between pieces.",
        "Measure one sheet first. The plan fills 2435 × 1216, so sheets a few mm short are fine. Exceptions that need "
        "the full 1220 width: hole 2's four 1220 × 1218 tops and the 1220 × 1220 island square (1·A1). If the sheets are "
        "under 1219 wide, call us before cutting those.",
        "Plywood sold as 12 mm is often 11–11.5 mm. Tell us the real thickness: the height of 7·D2 and D3 depends on it.",
        "Every cut runs edge to edge (guillotine): 1) rip the sheet into strips along the 2440, 2) cross-cut each strip "
        "into blocks, 3) rip or trim each block into its pieces. Strips S1, S2 … are taken from the top edge as drawn.",
        "Size = length along the 2440 (grain) × width across it. On 3.6 mm sheet A10 the strips 1·C1–C4 are no longer needed: spares.",
        "Write the mark (e.g. 2·E3) on every piece in pencil as it comes off the saw.",
        "Keep every offcut, and don't bin small pieces: some parts are cut from them later.",
        "A mark like 4·P×7 is one strip holding 7 small pieces: cut the strip first, then cut it apart. The mm sizes are in the parts list.",
        "Pieces marked \"shape\" are cut as the rectangle shown first; their shapes, holes and positions are on the shapes-and-holes pages.",
    ]
    for n in notes:
        for k, ln in enumerate(wrap(n, 118)):
            b.append(t(56 if k else 40, y, ("• " if k == 0 else "") + ln, 12.5, INK))
            y += 17
        y += 5
    y += 16
    b.append(t(40, y, "SHEETS", 20, INK, weight="bold"))
    y += 26
    return b, y


def main():
    os.makedirs(OUT, exist_ok=True)
    parts = C.collect()
    p12 = [p for p in parts if p["th"] == "12"]
    lay = C.layout_36()
    batches = []
    for (bn, holes, when) in C.BATCHES:
        shs = C.pack_12(C.expand([p for p in p12 if p["hole"] in holes]))
        for i, sh in enumerate(shs):
            sh.name = f"{bn}{i + 1}"
        batches.append((bn, holes, when, shs))
    thin_b = next(bn for (bn, holes, _, _) in batches if {1, 5, 6} <= set(holes))
    n12 = sum(len(shs) for (_, _, _, shs) in batches)
    total = n12 + 2                                     # cover + sheets + the 3.6 mm sheet
    lay_name = f"{thin_b}{len(next(shs for (bn, _, _, shs) in batches if bn == thin_b)) + 1}"
    pages = []
    cb, cy = cover(batches, lay_name, n12, total)
    order = []                                          # (name, svg)
    n = 2
    for (bn, holes, when, shs) in batches:
        for sh in shs:
            pcs = pieces_12(sh)
            order.append((f"sheet-{sh.name}", sheet_page(sh.name, "12 mm", bn, n, total, C.holes_on(sh), items_12(sh),
                                                         steps_12(sh), pcs, sh, C.spares(sh)), sh.name, "12 mm", C.holes_on(sh), sum(q for (_, _, q, _) in pcs)))
            n += 1
        if bn == thin_b:
            items = [(h, f"{h}·{pid}", x, y, w, hh) for (h, pid, nm, x, y, w, hh) in lay]
            pcs = pieces_36(lay)
            order.append((f"sheet-{lay_name}", sheet_page(lay_name, "3.6 mm", bn, n, total, [1, 5, 6], items, steps_36(lay), pcs),
                          lay_name, "3.6 mm", [1, 5, 6], sum(q for (_, _, q, _) in pcs)))
            n += 1
    # cover: the sheet index
    for c, h in zip((40, 120, 220, 400), ("Sheet", "Thickness", "Holes", "Pieces")):
        cb.append(t(c, cy, h, 12, INK2, weight="bold"))
    cy += 18
    for (_, _, nm, th, hs, np_) in order:
        for c, v in zip((40, 120, 220, 400), (nm, th, ", ".join(map(str, hs)), str(np_))):
            cb.append(t(c, cy, v, 12.5, INK, weight="bold" if c == 40 else "normal"))
        cy += 16.5
    cb.append(t(40, cy + 10, "+ the second 3.6 mm sheet: hole 1's 7 skirt faces (shapes-and-holes pages); the rest is spare.", 12.5, INK))
    pages.append(("00-order", page(cb)))
    pages += [(fn, svg) for (fn, svg, *_r) in order]
    # render: one PNG per page + one PDF
    with tempfile.TemporaryDirectory() as td:
        html = os.path.join(td, "p.html")
        open(html, "w").write('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}'
                              'html,body{margin:0}.pg{width:210mm;height:296.9mm;page-break-after:always;overflow:hidden}'
                              '.pg svg{width:100%;height:100%;display:block}</style></head><body>'
                              + "".join(f'<div class="pg" id="{fn}">{svg}</div>' for fn, svg in pages) + "</body></html>")
        js = os.path.join(td, "r.js")
        open(js, "w").write(
            "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
            f"const p=await b.newPage({{viewport:{{width:{PW},height:{PH}}},deviceScaleFactor:1.6}});"
            f"await p.goto('file://{html}');"
            f"await p.pdf({{path:{json.dumps(os.path.join(OUT, 'cutter-sheets.pdf'))},format:'A4',printBackground:true}});"
            f"for (const id of {json.dumps([fn for fn, _ in pages])}) {{"
            "  await p.evaluate(i=>{for(const d of document.querySelectorAll('.pg'))d.style.display=d.id===i?'block':'none';"
            f"    const d=document.getElementById(i);d.style.width='{PW}px';d.style.height='{PH}px';}},id);"
            f"  await p.screenshot({{path:{json.dumps(OUT)}+'/'+id+'.png',clip:{{x:0,y:0,width:{PW},height:{PH}}}}});}}"
            "await b.close();})();")
        subprocess.run(["node", js], check=True)
    print(f"12 mm: {n12} sheets, 3.6 mm: 2 (1 + 1 spare). Wrote {len(pages)} pages to {os.path.relpath(OUT, ROOT)}/")


if __name__ == "__main__":
    main()
