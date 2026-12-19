"""Exploratory sensitivity to the finite launch panel on the original 32 media."""

import csv
import os
import sys
from pathlib import Path

import numpy as np

from selection import base, digest, write, xor

sys.path.insert(0, str(xor))
os.chdir(xor)
from score import load, score

x = load("main")
with open("scores.csv") as f:
    rows = {int(r["id"]): r for r in csv.DictReader(f)}
files = [Path(f"{j}_main.npy") for j in range(6)] + [
    Path(q) for q in ["score.py", "runner.py", "media.npz", "scores.csv"]
]
with (base / "launch.sha256").open("w") as f:
    for p in files:
        print(digest(p), " ../../round1093/compute/" + str(p), file=f)
out = []
for s, col, threshold in [
    (0.002, "acc", 0.9),
    (0.002, "acc", 0.8),
    (0.001, "halfNoise", 0.9),
    (0.0005, "lowNoise", 0.9),
]:
    a = np.array([score(u, s) for u in x[8:40]])
    y = a.mean(1)
    assert np.max(abs(y - [float(rows[i][col]) for i in range(8, 40)])) < 1e-12
    # One held-out scenario includes all four sign combinations in all 32 media.
    omit_test = (a.sum(1)[:, None] - a) / 31
    omit_train = np.array(
        [
            [score(np.delete(u, k, axis=0), s, 23).mean() for k in range(24)]
            for u in x[8:40]
        ]
    )
    for name, z in [("omit_test", omit_test), ("omit_train", omit_train)]:
        print(s, threshold, name)
        count = (z >= threshold).sum(axis=0)
        print("baseline", sum(y >= threshold), "range", count.min(), count.max())
        print(
            "always pass IDs",
            list(map(int, np.flatnonzero((z >= threshold).all(axis=1)) + 8)),
        )
        print(
            "some pass IDs",
            list(map(int, np.flatnonzero((z >= threshold).any(axis=1)) + 8)),
        )
        for i, r in enumerate(z):
            out.append(
                {
                    "noise": s,
                    "gate": threshold,
                    "panel": name,
                    "id": i + 8,
                    "acc": y[i],
                    "minimum": r.min(),
                    "maximum": r.max(),
                    "passcount": (r >= threshold).sum(),
                    "n": len(r),
                }
            )
write("launch.csv", out)
