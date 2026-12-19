"""Integrity checks on the dispersion and propagation comparisons."""

from pathlib import Path
import csv
import numpy as np

bands = np.load("bands.npz")
with open("dispersion.csv") as f:
    records = list(csv.DictReader(f))
assert len(records) == len(bands.files) == 50
for row in records:
    name = "_".join(row[k] for k in ["n", "varying", "kind", "r"])
    z = bands[name]
    assert z.shape == (125,) and np.all(z > 0)
    assert abs(max(abs(z / z[0] - 1)) - float(row["maxGap"])) < 1e-13
    assert float(row["residual"]) < 1e-10 and float(row["hermitian"]) < 1e-10
for v in range(2):
    for n in (4, 8, 16):

        def gaps(kind, n=n, v=v):
            return np.array(
                [
                    float(r["maxGap"])
                    for r in records
                    if r["kind"] == kind and int(r["n"]) == n and int(r["varying"]) == v
                ]
            )

        y = gaps("exchange")
        assert np.all(np.diff(y) < 0)
        print(
            n,
            v,
            "frozen,shuffle,disconnected",
            gaps("static"),
            gaps("shuffle"),
            gaps("disconnected"),
            "dynamic ppm",
            y * 1e6,
            "orders",
            np.log2(y[:-1] / y[1:]),
        )
assert float(Path("direct.log").read_text().splitlines()[-1].split()[-1]) < 1e-6
print("all valid")
