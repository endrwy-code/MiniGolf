#!/usr/bin/env python3
"""Lays rectangles out on plywood sheets in strips a panel saw can cut. Used by make_skeleton_pack.py; draws nothing itself. Sizes in cm."""

SX, SY, K = 244.0, 122.0, 0.4          # sheet and saw allowance
FIT_X, FIT_Y = 243.5, 121.6            # what the packer fills, so a sheet a few mm short still works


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
