"""Exploratory check of sensitivity of both XOR panels simultaneously."""

import csv
import os
import sys

import numpy as np

from selection import base, write, xor

os.chdir(xor)
sys.path.insert(0, str(xor))
from score import fit, test

with (base / "alternate_joint.csv").open() as f:
    joint = {int(row["id"]): row for row in csv.DictReader(f)}

out = []
for j in range(4):
    traces = np.load(f"alt/{j}_main.npy")[:, :, :, 0, 16:]
    for k, x in enumerate(traces):
        i = 48 + 8 * j + k
        assert int(joint[i]["O"]) == 1
        # Refit after deleting one whole scenario, with all four sign pairs.
        # Evaluate on the original 32 and fresh 64 using the same refit.
        # Include intact train and test sets as the zero-deletion cases.
        fits = [fit(x[:24])] + [fit(np.delete(x[:24], q, 0)) for q in range(24)]
        values = np.array([test(x[24:], z) for z in fits])
        row = {"id": i}
        for p, v in [("fresh", values[:, :64]), ("old", values[:, 64:])]:
            assert abs(v[0].mean() - float(joint[i][p])) < 1e-12
            # Omitting the best-performing scenario minimizes mean score.
            worst = (v.sum(1) - v.max(1)) / (v.shape[1] - 1)
            row[p] = v[0].mean()
            row[p + "Worst"] = worst.min()
            row[p + "Train"] = int(worst.argmin()) - 1
            row[p + "Test"] = int(v[worst.argmin()].argmax())
        row["robust"] = int(min(row["oldWorst"], row["freshWorst"]) >= 0.9)
        out.append(row)
write("alternate_omit.csv", out)
print(
    "Both panels pass after any one training and any one test omission",
    [r["id"] for r in out if r["robust"]],
)
