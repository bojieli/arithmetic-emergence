"""Numerical sensitivity to interpolation of the nominal path."""

import numpy as np

from score import HERE, T, inverse, table, windows


def phase(tag, n):
    x = np.load(HERE / "compact" / (tag + "-sampling.npz"))["q" + str(n)]
    p = -np.unwrap(np.angle(x))
    return p - p[0]


rows = []
for tag, v in [("axial", 0.3), ("wide", 0.5)]:
    base = inverse(phase("rest", 8), phase(tag, 8))
    for n in [12, 16]:
        z = phase(tag, n)
        a = inverse(phase("rest", n), z)
        delta = windows(a - base, v)
        result = windows(a - T * np.sqrt(1 - v * v), v)
        row = {
            "v": v,
            "n": n,
            "maxphase": max(abs(z - phase(tag, 8))),
            "worst": result["worst"],
            "start": result["start"],
            "end": result["end"],
            "delta": delta["worst"],
            "rmsDelta": delta["rms"],
        }
        rows.append(row)
        print(row)
table("sampling.csv", rows)
