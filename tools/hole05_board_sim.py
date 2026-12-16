#!/usr/bin/env python3
"""Hole 5, the Arcade Board: a simple putting model, to compare layouts and rules.

Usage:  python3 tools/hole05_board_sim.py
Prints the odds for each target and skill level, and the "one retry" rule.

It's a model, not a measurement. Assumptions (all estimates):
  - rolling drag 0.15 m/s^2 on varnished plywood (the 3D model's notes); gravity along the slope (5/7) g sin(angle);
  - a ball drops into a hole if it crosses it slower than (chord - r) / sqrt(2 r / g), r = ball radius;
  - the curved joint at the ramp's foot is smooth (no losses); rails return 60% of the sideways speed;
  - players: direction spread (1 SD) 1.0° good, 1.75° average, 3.0° beginner; speed spread 6%, 10%, 15%;
  - every player's average pace is exactly right. That is a best case: sensitivity() shows what a 10% bias does,
    and what happens if holes catch balls 24% faster than the simple rule (a published putting study gives about
    1.6 m/s for a centred ball in a real cup, against this rule's 1.3 m/s).
The layout comes from H5 in tools/make_hole05_build.py, so the drawings and the odds always match.
"""
import math, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

G, RB = 9.81, 0.02135
MU = 0.15
CAPTURE = 1.0   # multiplier on the capture speed (sensitivity only)
SKILL = {"good": (1.0, 0.06), "average": (1.75, 0.10), "beginner": (3.0, 0.15)}


def vcap(chord, angle):
    gn = G * math.cos(math.radians(angle))
    return CAPTURE * max(0.0, (chord - RB) / math.sqrt(2 * RB / gn))


def chord_len(px, py, vx, vy, cx, cy, R):
    sp = math.hypot(vx, vy)
    if sp < 1e-9:
        return 2 * R
    ux, uy = vx / sp, vy / sp
    dx, dy = px - cx, py - cy
    b = dx * ux + dy * uy
    disc = b * b - (dx * dx + dy * dy - R * R)
    return 2 * math.sqrt(disc) if disc > 0 else 0.0


def layout_from_h5():
    from make_hole05_build import H5
    holes = []
    for s, row in H5["rows"]:
        for y, d, lab in row:
            holes.append((s / 100, y / 100, d / 100, lab))
    return {"angle": H5["angle"], "approach": (H5["foot_x"] - H5["tee_x"]) / 100, "slope": H5["top_s"] / 100,
            "w": H5["w"] / 100, "holes": holes}


def simulate(lay, v, ang_deg, dt=0.001, rail_e=0.6):
    """Where one putt ends: '1', '2', '3', 'back' (returns to the player) or 'over' (gutter)."""
    th, A, L, W = lay["angle"], lay["approach"], lay["slope"], lay["w"]
    s5 = 5 / 7 * G * math.sin(math.radians(th))
    u = y = 0.0
    vu, vy = v * math.cos(math.radians(ang_deg)), v * math.sin(math.radians(ang_deg))
    inside, went_up, t = None, False, 0.0
    while t < 30:
        t += dt
        sp = math.hypot(vu, vy)
        on_ramp = u > A
        au = -(s5 if on_ramp else 0.0)
        ay = 0.0
        if sp > 1e-6:
            au -= MU * vu / sp
            ay = -MU * vy / sp
        elif not on_ramp:
            return "back"
        nvu, nvy = vu + au * dt, vy + ay * dt
        if not on_ramp and sp > 1e-6 and (nvu * vu + nvy * vy) <= 0:
            return "back"
        vu, vy = nvu, nvy
        u += vu * dt
        y += vy * dt
        went_up = went_up or u > A
        if went_up and u < A - 0.05 and vu < 0:
            return "back"
        if u - A > L:
            return "over"
        lim = W / 2 - RB
        if abs(y) > lim:
            y = math.copysign(lim, y)
            vy, vu = -vy * rail_e, vu * 0.9
        if on_ramp:
            s = u - A
            hit = next((k for k, (hs, hy, D, _) in enumerate(lay["holes"]) if (s - hs) ** 2 + (y - hy) ** 2 < (D / 2) ** 2), None)
            if hit is None:
                inside = None
            elif hit != inside:
                hs, hy, D, lab = lay["holes"][hit]
                if math.hypot(vu, vy) < vcap(chord_len(s, y, vu, vy, hs, hy, D / 2), th):
                    return lab
                inside = hit
            elif math.hypot(vu, vy) < 0.05:
                return lay["holes"][hit][3]
    return "back"


def putt_speed(lay, s_target, y_target):
    s5 = 5 / 7 * G * math.sin(math.radians(lay["angle"]))
    return math.sqrt(2 * (s5 + MU) * s_target + 2 * MU * math.hypot(lay["approach"], y_target))


def targets(lay):
    """The hole a player aims at for each score: the biggest one, then the one on the left."""
    tg = {}
    for hs, hy, D, lab in sorted(lay["holes"], key=lambda h: (-h[2], h[1])):
        tg.setdefault(lab, (hs, hy, D))
    return tg


def one_putt(lay, rng, skill, target, bias=0.0):
    sa, sv = SKILL[skill]
    hs, hy, D = targets(lay)[target]
    aim = math.degrees(math.atan2(hy, lay["approach"] + hs))
    v0 = putt_speed(lay, hs + D / 2 + 0.08, hy) * (1 + bias)
    return simulate(lay, v0 * rng.gauss(1, sv), aim + rng.gauss(0, sa))


def odds(lay, n=2000, seed=11):
    rng = random.Random(seed)
    out = {}
    for target in sorted(targets(lay)):
        for sk in SKILL:
            cnt = {}
            for _ in range(n):
                o = one_putt(lay, rng, sk, target)
                cnt[o] = cnt.get(o, 0) + 1
            out[(target, sk)] = {k: v / n for k, v in cnt.items()}
    return out


def retry_rule(lay, n=2000, seed=5, cap=7):
    """Everyone goes for the ace. Each hole's label is its score. A miss means one more putt, +1; two misses score cap."""
    rng = random.Random(seed)
    out = {}
    for sk in SKILL:
        tot = putts = 0
        dist = {k: 0 for k in range(1, cap + 1)}
        for _ in range(n):
            o, p = one_putt(lay, rng, sk, "1"), 1
            if o.isdigit():
                s = int(o)
            else:
                o2, p = one_putt(lay, rng, sk, "1"), 2
                s = min(cap, int(o2) + 1) if o2.isdigit() else cap
            tot += s
            putts += p
            dist[s] += 1
        out[sk] = (tot / n, putts / n, {k: v / n for k, v in dist.items()})
    return out


def sensitivity(lay, n=1200, seed=3):
    """Ace and miss odds going for the ace, over pace bias -10/0/+10% and capture speed x1.0/x1.24."""
    global CAPTURE
    out = {sk: {"ace": [], "miss": []} for sk in SKILL}
    for cap in (1.0, 1.24):
        CAPTURE = cap
        for bias in (-0.10, 0.0, 0.10):
            rng = random.Random(seed)
            for sk in SKILL:
                c = {}
                for _ in range(n):
                    o = one_putt(lay, rng, sk, "1", bias)
                    c[o] = c.get(o, 0) + 1
                out[sk]["ace"].append(c.get("1", 0) / n)
                out[sk]["miss"].append((c.get("back", 0) + c.get("over", 0)) / n)
    CAPTURE = 1.0
    return {sk: (min(v["ace"]), max(v["ace"]), min(v["miss"]), max(v["miss"])) for sk, v in out.items()}


if __name__ == "__main__":
    lay = layout_from_h5()
    for (target, sk), d in odds(lay).items():
        print(f"aim {target} {sk:8s} " + "  ".join(f"{k}:{v * 100:3.0f}%" for k, v in sorted(d.items())))
    print("One retry, everyone going for the ace:")
    for sk, (avg, putts, dist) in retry_rule(lay).items():
        print(f"  {sk:8s} avg {avg:.2f} strokes, {putts:.2f} putts; " + ", ".join(f"{k}:{v * 100:.0f}%" for k, v in dist.items()))
    print("Sensitivity (pace bias ±10%, capture x1.0-1.24), going for the ace:")
    for sk, (a0, a1, m0, m1) in sensitivity(lay).items():
        print(f"  {sk:8s} ace {a0 * 100:.0f}-{a1 * 100:.0f}%, misses {m0 * 100:.0f}-{m1 * 100:.0f}%")
    for lab, (hs, hy, D) in sorted(targets(lay).items()):
        v = putt_speed(lay, hs + D / 2 + 0.08, hy)
        print(f"aim {lab}: {v:.2f} m/s from the putter; on carpet the same putt rolls {v * v / 1.2:.1f} m")
