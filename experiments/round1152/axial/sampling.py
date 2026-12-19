"""Supplemental interpolation control. Compare integer samples and 8/12/16-point interpolation."""

from pathlib import Path

import numpy as np


def evaluate(tag, v):
    path = Path(tag + ".bin")
    if not path.exists():
        return
    a = np.memmap(path, mode="r", dtype="<f8")
    x = a[1 + 81 * 321 * 1441 :].reshape(8001, 961, 10)
    t = np.arange(8001)
    cell = t * v / 0.5
    delta = cell - np.floor(cell + 0.5)
    direct = x[:, 480, 5:7]
    nominal = np.load("compact/" + tag + "-modes.npz")["nominal"][:, 5:7]
    np.testing.assert_array_equal(direct[delta == 0], nominal[delta == 0])
    print(tag, "exact cells", sum(delta == 0), flush=True)
    out = {}
    for n in (8, 12, 16):
        nodes = np.arange(1 - n // 2, n // 2 + 1)
        offsets = np.floor(delta).astype(int)
        f = delta - offsets
        w = np.column_stack(
            [
                np.prod([(f - l) / (j - l) for l in nodes if l != j], axis=0)
                for j in nodes
            ]
        )
        val = np.einsum(
            "ij,ijk->ik", w, x[t[:, None], 480 + offsets[:, None] + nodes, 5:7]
        )
        if n == 8:
            np.testing.assert_allclose(val, nominal, rtol=0, atol=1e-14)
        out["q" + str(n)] = val[:, 0] + 1j * val[:, 1]
    np.savez_compressed("compact/" + tag + "-sampling.npz", **out)


for line in Path("plan").read_text().splitlines():
    fields = line.split()
    evaluate(fields[1], float(fields[5]))
