#!/usr/bin/env python3
"""Hole 9, pool with putters: a simple model of the play, to choose the rules and the 8 ball's spot before anyone builds it.

Usage:  python3 tools/hole09_pool_sim.py
Prints the average strokes for each version of the rules and each skill level.

It's a model, not a measurement. Assumptions (all estimates):
  - rolling drag 1.0 m/s^2 on 8 mm grass, 0.6 on flat carpet (docs/design-rules.md);
  - a rail gives back 60% of the speed towards it, and 90% along it (as in hole05_board_sim.py);
  - two golf balls: equal weight, 85% restitution, and each goes back to pure rolling at once (a ball knocked from rest keeps 5/7 of
    its speed; the ball that did the hitting keeps 2/7 of its old roll);
  - a ball drops into a pocket if it crosses it slower than the chord rule in hole05_board_sim.py allows;
  - players: the same spread in direction and speed as hole 5, plus a misjudged aim point on the other ball (4, 8 and 14 mm);
  - a player picks the easiest pocket each time. Real beginners often won't, so read the numbers as a best case.
"""
import math, random

R, G = 0.02135, 9.81
L, W = 2.40, 1.20                          # inside the rails
CUP, IN = 0.108 / 2, 0.07                  # pocket radius, and how far its middle is from each rail
POCKETS = [(IN, IN), (IN, W - IN), (1.2, IN), (1.2, W - IN), (L - IN, IN), (L - IN, W - IN)]
FACE = 2 ** 0.5 * IN - CUP                 # corner boards: their face just touches the pocket's edge
SKILL = {"good": (1.0, 0.06, 0.004), "average": (1.75, 0.10, 0.008), "beginner": (3.0, 0.15, 0.014)}
E_BALL, E_RAIL, DT = 0.85, 0.6, 0.003


def step_ball(b, mu):
    x, y, vx, vy = b
    s = math.hypot(vx, vy)
    if s < mu * DT:
        return [x, y, 0.0, 0.0]
    k = 1 - mu * DT / s
    vx, vy = vx * k, vy * k
    x, y = x + vx * DT, y + vy * DT
    if (x < R and vx < 0) or (x > L - R and vx > 0):
        vx, vy = -vx * E_RAIL, vy * 0.9
    if (y < R and vy < 0) or (y > W - R and vy > 0):
        vx, vy = vx * 0.9, -vy * E_RAIL
    for sx in (1, -1):                      # the four 45 degree corner boards
        for sy in (1, -1):
            cx, cy = (0 if sx > 0 else L), (0 if sy > 0 else W)
            nx, ny = sx / 2 ** 0.5, sy / 2 ** 0.5
            if (x - cx) * nx + (y - cy) * ny < FACE + R:
                vn = vx * nx + vy * ny
                if vn < 0:
                    tx, ty = vx - vn * nx, vy - vn * ny
                    vx, vy = 0.9 * tx - E_RAIL * vn * nx, 0.9 * ty - E_RAIL * vn * ny
    return [x, y, vx, vy]


def drops(b):
    s = math.hypot(b[2], b[3])
    for px, py in POCKETS:
        dx, dy = b[0] - px, b[1] - py
        d2 = dx * dx + dy * dy
        if d2 < CUP * CUP:
            if s < 0.05:
                return True
            m = (dx * b[2] + dy * b[3]) / s
            chord = 2 * math.sqrt(max(0.0, CUP * CUP - (d2 - m * m)))
            if s < max(0.0, (chord - R) / math.sqrt(2 * R / G)):
                return True
    return False


def shot(balls, vx, vy, mu):
    """balls[0] is the player's. Returns (balls left where they stopped or None if pocketed)."""
    B = [None if b is None else [b[0], b[1], 0.0, 0.0] for b in balls]
    B[0][2:] = [vx, vy]
    for _ in range(6000):
        live = [i for i, b in enumerate(B) if b]
        if all(B[i][2] == 0 and B[i][3] == 0 for i in live):
            break
        for i in live:
            if B[i][2] or B[i][3]:
                B[i] = step_ball(B[i], mu)
                if drops(B[i]):
                    B[i] = None
        live = [i for i, b in enumerate(B) if b]
        for ai in range(len(live)):
            for bi in range(ai + 1, len(live)):
                p, q = B[live[ai]], B[live[bi]]
                dx, dy = q[0] - p[0], q[1] - p[1]
                d = math.hypot(dx, dy)
                if 0 < d < 2 * R:
                    nx, ny = dx / d, dy / d
                    vn = (p[2] - q[2]) * nx + (p[3] - q[3]) * ny
                    if vn > 0:
                        j = vn * (1 + E_BALL) / 2
                        for b, k in ((p, -j), (q, j)):
                            b[2], b[3] = b[2] + 5 / 7 * k * nx, b[3] + 5 / 7 * k * ny
                    o = (2 * R - d) / 2
                    p[0], p[1], q[0], q[1] = p[0] - o * nx, p[1] - o * ny, q[0] + o * nx, q[1] + o * ny
    return [b and (b[0], b[1]) for b in B]


def choose(balls, mu):
    """The easiest pot: (how forgiving, aim point, speed). Falls back to hitting the nearest ball gently."""
    cx, cy = balls[0]
    best = None
    for i, o in enumerate(balls[1:], 1):
        if not o:
            continue
        for px, py in POCKETS:
            D = math.hypot(px - o[0], py - o[1])
            ux, uy = (px - o[0]) / D, (py - o[1]) / D
            gx, gy = o[0] - 2 * R * ux, o[1] - 2 * R * uy            # where the player's ball must be when it hits
            d = math.hypot(gx - cx, gy - cy)
            if d < 1e-3 or not (R < gx < L - R and R < gy < W - R):
                continue
            c = ((gx - cx) * ux + (gy - cy) * uy) / d
            if c < 0.35:
                continue
            blocked = any(b and k != i and seg((cx, cy), (gx, gy), b) < 2 * R or b and k != i and seg(o, (px, py), b) < 2 * R
                          for k, b in enumerate(balls[1:], 1))
            if blocked:
                continue
            ease = (0.045 / D) / (max(d, 0.05) / (2 * R * c))
            v_obj = math.sqrt(2 * mu * (D + 0.15)) / (5 / 7 * (1 + E_BALL) / 2)
            v = math.sqrt((v_obj / c) ** 2 + 2 * mu * d)
            if best is None or ease > best[0]:
                best = (ease, (gx, gy), v)
    if best is None:
        o = min((b for b in balls[1:] if b), key=lambda b: math.hypot(b[0] - cx, b[1] - cy))
        best = (0, o, math.sqrt(2 * mu * (math.hypot(o[0] - cx, o[1] - cy) + 0.8)))
    return best


def seg(a, b, p):
    vx, vy = b[0] - a[0], b[1] - a[1]
    k = max(0, min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy or 1)))
    return math.hypot(p[0] - a[0] - k * vx, p[1] - a[1] - k * vy)


def putt(balls, tgt, v, rng, skill):
    sa, sv, sg = SKILL[skill]
    cx, cy = balls[0]
    a = math.atan2(tgt[1] - cy, tgt[0] - cx)
    e = rng.gauss(0, sg)
    a = math.atan2(tgt[1] + e * math.cos(a) - cy, tgt[0] - e * math.sin(a) - cx) + math.radians(rng.gauss(0, sa))
    v = min(v, 3.0) * max(0.3, rng.gauss(1, sv))
    return v * math.cos(a), v * math.sin(a)


def play(start, tee, rng, skill, mu, cap=6):
    """One player's score: strokes until any object ball drops. Your own ball in a pocket: +1, back to the tee."""
    balls, n = [tee] + list(start), 0
    while n < cap:
        _, tgt, v = choose(balls, mu)
        n += 1
        after = shot(balls, *putt(balls, tgt, v, rng, skill), mu)
        if any(a is None and b for a, b in zip(after[1:], balls[1:])):
            return n + (after[0] is None)                 # potted (and +1 if yours followed it in)
        if after[0] is None:
            n += 1
            after[0] = tee
        balls = after
    return cap


TEE_X, TEE_Y = 0.60, (0.25, 0.42, 0.60, 0.78, 0.95)      # the tee line: put your ball down anywhere on it


def respot(start, table, own):
    """Put potted numbered balls back on their spots (or just beside, if another ball is on the spot)."""
    for i, b in enumerate(table):
        if b is None:
            x, y = start[i]
            tries = [(x + a * 0.05, y + c * 0.05) for a, c in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1))]
            busy = [q for q in table + own if q]
            table[i] = next((q for q in tries if all(math.hypot(q[0] - o[0], q[1] - o[1]) > 2.1 * R for o in busy)), (x, y))


def group(start, rng, skills, mu, cap, back=True):
    """Four players share the table, taking turns, each with their own ball. Pot any numbered ball and you're done.
    Your ball in a pocket: +1. Anyone else's ball in a pocket: it goes back on the tee line, no stroke.
    back: a potted numbered ball goes straight back on its spot, so the last player has as many balls to aim at as the first."""
    table, mine, score, done = list(start), [None] * len(skills), [0] * len(skills), [False] * len(skills)
    while not all(done):
        for i, sk in enumerate(skills):
            if done[i]:
                continue
            others = [m for j, m in enumerate(mine) if j != i and m and not done[j]]
            opts = [mine[i]] if mine[i] else [(TEE_X, y) for y in TEE_Y if all(math.hypot(TEE_X - o[0], y - o[1]) > 2.2 * R for o in others + [b for b in table if b])]
            opts = opts or [(TEE_X - 0.1, 0.5)]
            me = max(opts, key=lambda p: choose([p] + table, mu)[0])
            _, tgt, v = choose([me] + table, mu)
            after = shot([me] + table + others, *putt([me], tgt, v, rng, sk), mu)
            score[i] += 1 + (after[0] is None)
            n = len(table)
            done[i] = any(a is None and b for a, b in zip(after[1:n + 1], table)) or score[i] >= cap
            table, mine[i], k = after[1:n + 1], after[0], 0
            for j in range(len(mine)):
                if j != i and mine[j] and not done[j]:
                    mine[j], k = after[n + 1 + k], k + 1
            if back:
                respot(start, table, [m for j, m in enumerate(mine) if m and not done[j]])
            if not any(table):
                table = list(start)                        # all gone before everyone is done: put them back
    return [min(cap, s) for s in score]


def odds(job):
    """(name, balls, back, drag, games, cap) -> the name and, per skill, (average strokes, share in 1, share at the cap,
    [average strokes of whoever goes 1st, 2nd, 3rd, 4th])."""
    name, start, back, mu, n, cap = job
    row = []
    for sk in SKILL:
        rng = random.Random(9)
        games = [group(start, rng, [sk] * 4, mu, cap, back) for _ in range(n)]
        s = [x for g in games for x in g]
        row.append((sum(s) / len(s), s.count(1) / len(s), s.count(cap) / len(s), [sum(g[i] for g in games) / n for i in range(4)]))
    return name, row


SPOTS = [(2.00, 1.03), (2.00, 0.17), (1.01, 0.965), (1.01, 0.235), (1.60, 0.60)]     # the design: 4 near pockets, the 8 in the middle


def layouts():
    """The versions compared. x from the tee end, y from the right rail, in metres."""
    d = 2 * R * 1.01
    pack = [(1.7 + a * d * .866, .6 + b * d) for a, b in ((0, 0), (1, -.5), (1, .5), (2, -.5), (2, .5))]
    near = [(2.15, 1.075), (2.15, .125), (1.08, .965), (1.08, .235), (1.60, .60)]
    return {"five on spots, potted ball goes back (design)": (SPOTS, True),
            "five on spots, potted ball stays out": (SPOTS, False),
            "closer to the pockets, goes back": (near, True),
            "five in a tight pack, goes back": (pack, True)}


def main(n=100, cap=6):
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(f"{w}: {k}", v, back, mu, n, cap) for mu, w in ((1.0, "grass"), (0.6, "carpet")) for k, (v, back) in layouts().items()]
    print(f"Groups of four sharing the table, {4 * n} players a cell, stroke cap {cap}. Brackets: whoever goes 1st, 2nd, 3rd, 4th")
    with ProcessPoolExecutor() as ex:
        for name, row in ex.map(odds, jobs):
            print(name)
            for sk, (a, o, c, by) in zip(SKILL, row):
                print(f"    {sk:9s} {a:.1f} avg  {o * 100:3.0f}% in 1  {c * 100:3.0f}% score {cap}   [" + " ".join(f"{b:.1f}" for b in by) + "]", flush=True)


if __name__ == "__main__":
    main()
