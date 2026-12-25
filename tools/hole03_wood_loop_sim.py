#!/usr/bin/env python3
"""Does a golf ball get round the wooden loop? (25 Dec) A ball as a hard sphere that rolls, slips and bounces, in 3D.

Usage:  python3 tools/hole03_wood_loop_sim.py          500 sloppy putts at the loop as drawn, and with no fence (about a minute)
The loop's sizes come from wood_parts.py. Estimates, not measurements: friction, bounce and rolling drag are guesses, so they're
varied. What it settled: in a plain drum the ball always swings back sideways to the lane it came in on (the effect that lets
a putt climb out of a cup), so the slanting fence is what makes the loop work. A fence 12 high does as well as 20.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G, BALL_R, MASS = 9.81, 0.02135, 0.0459


def run(v0, y0, ang, fence=0.012, mu=0.35, e=0.5, drag=0.015, stiff=6e4, dt=4e-5, T=1.0):
    """v0 m/s, y0 m to the left of the middle, ang rad to the left. Metres, x along the road, z up from it. True = came out of the far side."""
    import wood_parts as W
    L = W.L
    R, half, lip = L["r"] / 1e3, L["w"] / 2e3, (L["r"] - L["lip_r"]) / 1e3
    wall, face, s1, cut = L["tongue_w"] / 1e3, L["face"] / 1e3, W.S1 / 1e3, L["notch"] / 1e3
    n, r, m = len(v0), BALL_R, MASS
    inertia = 0.4 * m * r * r
    p = np.stack([np.full(n, -0.45), y0, np.full(n, r)], 1)
    v = np.stack([v0 * np.cos(ang), v0 * np.sin(ang), 0 * v0], 1)
    w = np.stack([-v[:, 1] / r, v[:, 0] / r, 0 * v0], 1)
    ln = np.log(e)
    damp = -2 * ln / np.sqrt(np.pi ** 2 + ln ** 2) * np.sqrt(stiff * m)
    done, out, top = np.zeros(n, bool), np.zeros(n), np.zeros(n)
    ey, ez = np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
    one = np.ones((n, 1))
    for _ in range(int(T / dt)):
        F, Q = np.zeros((n, 3)), np.zeros((n, 3))
        F[:, 2] = -m * G

        def touch(depth, nx):
            if not (depth > 0).any():
                return
            N = np.where(depth > 0, np.maximum(stiff * depth - damp * (v * nx).sum(1), 0), 0)
            slip = v + np.cross(w, -r * nx)
            slip = slip - (slip * nx).sum(1)[:, None] * nx
            sp = np.linalg.norm(slip, axis=1) + 1e-9
            f = -np.minimum(mu * N, 25 * sp)[:, None] * slip / sp[:, None]
            F[:] += N[:, None] * nx + f
            spin = w - (w * nx).sum(1)[:, None] * nx
            Q[:] += np.cross(-r * nx, f) - (drag * r * N)[:, None] * spin / (np.linalg.norm(spin, axis=1) + 1e-9)[:, None]

        def edge(u, over, eu, en, on):
            """A board's edge: u = how far the ball's middle is from its face, over = how far above its top."""
            over = np.maximum(over, 0)
            d = np.hypot(u, over) + 1e-12
            touch(np.where(on & (u > 0), r - d, 0), (u / d)[:, None] * eu + (over / d)[:, None] * en)
        X, y, Z = p[:, 0], p[:, 1], p[:, 2] - R
        rad = np.hypot(X, Z) + 1e-12
        phi = np.arctan2(X, -Z) % (2 * np.pi)
        s, H = phi * R, R - rad
        er = np.stack([-X / rad, 0 * X, -Z / rad], 1)
        es = np.stack([-Z / rad, 0 * X, X / rad], 1)
        there = np.where(s < cut, y > 0, np.where(s > 2 * np.pi * R - cut, y < 0, np.abs(y) < half + 0.003)) & (rad < R)
        near, flat = (rad > 0.6 * R) & (rad < R), p[:, 2] < 0.08
        lane_in, lane_out = flat & (X < 0) & (X > -0.23) & (y > 0), flat & (X > 0) & (X < 0.23) & (y < 0)
        touch(r - p[:, 2], one * ez)
        touch(np.where(there, r - H, 0), er)
        edge(half - y, H - lip, -ey * one, er, near)
        edge(half + y, H - lip, ey * one, er, near)
        edge(wall - y, 0 * y, -ey * one, one * ez, lane_in)
        edge(wall + y, 0 * y, ey * one, one * ez, lane_out)
        if fence:
            k = -(wall + face) / s1
            c = 1 / np.sqrt(1 + k * k)
            slant = s < s1
            edge(np.where(slant, (wall + k * s - y) * c, -face - y), H - fence, np.where(slant[:, None], (k * es - ey) * c, -ey), er, near)
            edge(y - face, H - fence, ey * one, er, near & (s < cut) & (y > 0))
            edge(y - face, p[:, 2] - fence, ey * one, one * ez, lane_in)
            edge(-face - y, p[:, 2] - fence, -ey * one, one * ez, lane_out)
        v, w = v + F / m * dt, w + Q / inertia * dt
        p = p + v * dt
        top = np.maximum(top, p[:, 2])
        now = ~done & (p[:, 0] > 0.24) & flat & (top > 2 * R - 0.05)
        done |= now
        out = np.where(now, p[:, 1], out)
    return done & (out < 0), out


def trial(kw):
    name = kw.pop("name")
    rng = np.random.default_rng(1)
    n = 500
    v = rng.uniform(2.4, 4.4, n)
    good, out = run(v, 0.062 + rng.uniform(-0.026, 0.026, n), np.radians(rng.uniform(-2.5, 2.5, n)), **kw)
    b = [2.4, 2.6, 2.8, 3.0, 3.4, 4.4]
    return name, "   ".join(f"{a}-{c} m/s {100 * good[(v >= a) & (v < c)].mean():3.0f}%" for a, c in zip(b, b[1:])), (np.percentile(out[good], [2, 50, 98]) * 1000).round() if good.any() else ""


if __name__ == "__main__":
    jobs = [dict(name="as drawn"), dict(name="slippery, bouncy", mu=0.2, e=0.65), dict(name="grippy, slow", mu=0.5, e=0.4, drag=0.025), dict(name="no fence", fence=0)]
    with ProcessPoolExecutor(4) as ex:
        for name, line, out in ex.map(trial, jobs):
            print(f"{name:18} gets round: {line}   comes out at y = {out} mm")
