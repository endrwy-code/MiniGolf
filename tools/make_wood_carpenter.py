#!/usr/bin/env python3
"""Holes 3 and 8 in wood, for the carpenter: 3D drawings, dimensions and cut-outs, with almost no words (team, 25 Dec). All in mm.

Usage:  PYTHONPATH=/tmp/bpylib python3 tools/make_wood_carpenter.py          after make_wood_manuals.py, whose step pictures it reuses
        ... --pages                                                          only the pages again
Writes: for-the-carpenter/wood-version/Holes-3-and-8-Carpenter.pdf
Every size comes from wood_parts.py and make_skeleton_model.py, and the frames keep the letters of the carpenter's other sheets.
"""
import json, math, os, subprocess, sys, tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_skeleton_model as M      # noqa: E402
import make_skeleton_pack as K       # noqa: E402
import make_wood_manuals as B        # noqa: E402
import wood_pages as G               # noqa: E402
import wood_parts as W               # noqa: E402
import wood_pictures as X            # noqa: E402

G.UNIT, G.PLAIN = "mm", True
OUT = os.path.join(B.ROOT, "for-the-carpenter", "wood-version")
TMP = B.TMP
ISSUE = "25 Dec 2026"
L, P8, T = W.L, W.P8, W.T
TAN, BLUE = "#f3d9a8", "#cfe2f6"                             # 12 mm wood, 3 mm wood


# ================================================================== 3D views with measurements on them
def dims(*rows):
    """(from, to, push away by, text) -> labels that carry both ends of each measured line."""
    out = {}
    for i, (a, b, off, s) in enumerate(rows):
        a, b, off = (np.array(q, float) for q in (a, b, off))
        for k, q in (("a", a), ("b", b), ("c", a + off), ("d", b + off)):
            out[f"@{i}{k}@{s}"] = q.tolist()
    return out


def views():
    H = M.collect()
    P3, P_8 = H[3], H[8]
    lp, new = W.loop_parts(), "new"
    fence = [((v, f), new) for _, _, v, f in W.fence_layers()]
    at = (W.X0, 0, W.ROAD)
    V = {}
    V["c3"] = dict(parts=[(B.piece(p), new) for p in P3] + [(B.solid(m, at), new) for m in lp.values()] + [((v + np.array(at), f), k) for (v, f), k in fence] +
                   [(B.solid(m, (0, 0, W.ROAD)), new) for m in W.funnel()], az=-125, el=30, size=(1700, 960), fill=0.9,
                   labels=dims(((-12, -312, 0), (3312, -312, 0), (0, -190, 0), "3324"), ((-12, 312, 0), (-12, -312, 0), (-190, 0, 0), "624"),
                               ((3312, -312, 0), (3312, -312, 265), (110, -40, 0), "265")) | {"L3": (1290, 185, 250), "L3 ": (1290, -185, 250), "G": (2462, -150, 250), "G ": (2962, 150, 250)})
    lo = {**lp}
    V["cl"] = dict(parts=[(m, new) for m in lo.values()] + fence, az=-128, el=24, size=(1200, 1050), fill=0.8,
                   labels=dims(((-228, -134, -12), (228, -134, -12), (0, -60, 0), "456"), ((-228, 134, -12), (-228, -134, -12), (-60, 0, 0), "268"), ((228, -134, -12), (228, -134, 437), (60, -20, 0), "449")))
    mv = {"side left": (0, 210, 0), "lip left": (0, 330, 0), "side right": (0, -210, 0), "lip right": (0, -330, 0), "skin A": (130, 0, 0), "skin B": (-130, 0, 0),
          "tie top": (0, 0, 110), "tie far": (300, 0, 0), "tie near": (-300, 0, 0), "base 1": (0, 0, -190), "base 2": (0, 0, -160), "base 3": (0, 0, -130)}
    V["clx"] = dict(parts=[(B.solid(m, mv[k]), new) for k, m in lp.items()], az=-124, el=26, size=(1500, 1150), fill=0.94,
                    labels={"L4": (-190, -455, 60), "L1": (-190, -332, 330), "L1 ": (-190, 320, 330), "L4 ": (-190, 455, 330), "L5 A": (300, 60, 330), "L5 B": (-300, -70, 330), "L2": (0, -60, 529),
                            "L2 ": (-517, -60, 202), "L2  ": (517, -60, 202), "3 × L6": (-228, -100, -170)})
    pk = [B.piece(p) for p in P_8]
    up = lambda m: B.solid(m, (0, 0, W.ROAD))
    V["c8"] = dict(parts=[(m, new) for m in pk] + [(up(m), new) for m in W.ramp_parts().values()] + [(up(m), new) for q in P8["wedge"] for m in W.wedge_parts(*q).values()] +
                   [(up(W.bumper(*q)), new) for q in P8["bump"]] + [(up(m), new) for m in W.sign_parts().values()], az=-124, el=33, size=(1700, 1020), fill=0.9,
                   labels=dims(((-12, -412, 0), (2412, -412, 0), (0, -170, 0), "2424"), ((-12, 412, 0), (-12, -412, 0), (-170, 0, 0), "824"),
                               ((-12, 412, 0), (-12, 412, 265), (-80, 90, 0), "265"), ((2415, -412, 0), (2415, -412, 605), (120, -60, 0), "605")))
    rp = {k: m.translate((-900, 0, 0)) for k, m in W.ramp_parts().items() if "cleat" not in k}
    V["cr"] = dict(parts=[(m, new) for m in rp.values()], az=-120, el=27, size=(1200, 700), fill=0.78,
                   labels=dims(((0, -120, 0), (600, -120, 0), (0, -50, 0), "600"), ((0, 120, 0), (0, -120, 0), (-50, 0, 0), "240"), ((600, -120, 0), (600, -120, 50), (40, -10, 0), "50")))
    ex = {"rib 1": (0, -75, 0), "rib 3": (0, 75, 0), "skin": (0, 0, 165)}
    V["crx"] = dict(parts=[(B.solid(m, ex.get(k, (0, 0, 0))), new) for k, m in rp.items()], az=-118, el=26, size=(1300, 850), fill=0.94,
                    labels={"P8": (300, 0, 215), "P1": (120, -189, 15), "P1 ": (480, 0, 15), "P1  ": (480, 189, 15), "P2": (268, -60, 38), "P2 ": (344, 60, 38)})
    wp = {k: m.translate((0, -400, 0)) for k, m in W.wedge_parts(0, "left").items()}
    V["cw"] = dict(parts=[(m, new) for m in wp.values()], az=-112, el=32, size=(1000, 760), fill=0.72,
                   labels=dims(((-100, 0, 80), (100, 0, 80), (0, 22, 0), "200"), ((100, 0, 0), (100, 0, 80), (22, 0, 0), "80"), ((0, 0, 80), (0, -100, 80), (0, 0, 0), "100")))
    V["cwx"] = dict(parts=[(B.solid(m, (0, 0, 70) if k == "lid" else (12, -4, 0) if k == "long board" else (-12, -4, 0)), new) for k, m in wp.items()], az=-112, el=32, size=(1000, 860), fill=0.86,
                    labels={"P6": (0, -40, 150), "P4": (66, -62, 34), "P5": (-66, -62, 34)})
    V["cb"] = dict(parts=[(W.mf.CrossSection([np.array(W.octagon(90))], W.mf.FillRule.NonZero).extrude(158), new)], az=-112.5, el=24, size=(700, 900), fill=0.7,
                   labels=dims(((45, -19, 0), (45, -19, 158), (32, -13, 0), "158"), ((-45, 0, 158), (45, 0, 158), (0, 0, 0), "90")))
    sg = {k: m.translate((-2412, 0, W.ROAD - P8["sign_z"])) for k, m in W.sign_parts().items()}
    V["cs"] = dict(parts=[(m, new) for m in sg.values()], az=38, el=16, size=(1200, 850), fill=0.78,
                   labels={**dims(((3, 412, 0), (3, -412, 0), (60, 0, 0), "824"), ((3, -412, 0), (3, -412, 400), (30, -50, 0), "400")), "P9": (3, 300, 90), "P7": (15, 88, 200), "P7 ": (15, -137, 200)})
    return V


def main():
    a = sys.argv[1:]
    W.check()
    os.makedirs(OUT, exist_ok=True)
    f = os.path.join(TMP, "carpenter.json")
    if "--pages" not in a:
        only = [q for q in a if not q.startswith("--")]
        got = X.draw({k: v for k, v in views().items() if not only or k in only}, TMP, "--draft" in a)
        old = json.load(open(f)) if only and os.path.exists(f) else {}
        json.dump({**old, **got}, open(f, "w"))
    import wood_carpenter_pages
    wood_carpenter_pages.build({**json.load(open(os.path.join(TMP, "made.json"))), **json.load(open(f))}, OUT, ISSUE)


if __name__ == "__main__":
    main()
