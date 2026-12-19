"""Joint refinement analysis for R1152. Shared measurement code from R1150."""

import hashlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "round1150/wide"))
import score

score.HERE = HERE
from score import T, extract, inverse, read, summarize, table, windows


def process():
    records = []
    pairs = []
    stats = []
    changes = []
    sens = []
    data = {}
    v = 0.3
    tau = T * np.sqrt(1 - v * v)
    for k, (h, dt, ref, mov) in enumerate(
        [
            (1, 0.05, "round1128/width", "round1128/width"),
            (1, 0.025, "round1140/wide", "round1140/wide"),
            (0.5, 0.05, "round1138/spatial", "round1138/spatial"),
            (0.5, 0.025, "round1150/wide", "round1152/axial"),
        ]
    ):
        ref = ROOT / ref / "compact"
        mov = ROOT / mov / "compact"
        if not (ref / "rest.npz").exists() or not (mov / "axial.npz").exists():
            continue
        u, rs = extract("rest", dt, h, ref)
        z, ms = extract("axial", dt, h, mov)
        a = inverse(u, z)
        records.extend([rs, ms])
        pairs.append(dict(h=h, **summarize(dt, v, u, z, a)))
        data[k] = a - tau
        for minimum, stride in [(1000, 1), (3000, 1), (1000, int(10 * h))]:
            stats.append(dict(h=h, dt=dt, **windows(data[k], v, minimum, stride)))
        if k == 3:
            for n, q in read(mov / "axial-sampling.npz").items():
                phase = -np.unwrap(np.angle(q))
                phase -= phase[0]
                b = inverse(u, phase)
                delta = windows(b - a, v)
                sens.append(
                    {
                        "width": n,
                        "maxphase": max(abs(z - phase)),
                        "worst": windows(b - tau, v)["worst"],
                        "maxchange": delta["worst"],
                        "rmschange": delta["rms"],
                    }
                )
            # Exact same rest signal and grid for the two speed tests.
            z5, fs = extract("wide", dt, h, ref)
            records.append(fs)
            a5 = inverse(u, z5)
            pairs.append(dict(h=h, **summarize(dt, 0.5, u, z5, a5)))
            for minimum in [1000, 3000]:
                stats.append(
                    dict(h=h, dt=dt, **windows(a5 - T * np.sqrt(0.75), 0.5, minimum))
                )
                stats[-1]["speed"] = 0.5
    for rec in stats:
        rec.setdefault("speed", 0.3)
    for label, coef in [
        ("time_h1", [-1, 1, 0, 0]),
        ("time_h05", [0, 0, -1, 1]),
        ("space_dt05", [-1, 0, 1, 0]),
        ("space_dt025", [0, -1, 0, 1]),
        ("joint", [-1, 0, 0, 1]),
        ("mixed", [1, -1, -1, 1]),
    ]:
        keys = [i for i, w in enumerate(coef) if w]
        if not all(i in data for i in keys):
            continue
        e = sum(coef[i] * data[i] for i in keys)
        for minimum in [1000, 3000]:
            changes.append(dict(label=label, **windows(e, v, minimum)))
    for name, rows in [
        ("trajectories", records),
        ("pairs", pairs),
        ("intervals", stats),
        ("changes", changes),
        ("sampling", sens),
    ]:
        table(name + ".csv", rows)
    with (HERE / "inputs.sha256").open("w") as f:
        for path in sorted(score.inputs):
            print(
                hashlib.sha256(path.read_bytes()).hexdigest(),
                " ../../" + str(path.relative_to(ROOT)),
                file=f,
            )
    print("complete", len(records) == 9)


if __name__ == "__main__":
    process()
