"""Exploratory common failing intervals across the four meshes."""

from pathlib import Path

import numpy as np

import score


def process():
    ref = score.ROOT / "round1140/wide/compact"
    spatial = score.ROOT / "round1147/wide/compact"
    joint = Path("compact")
    v = 0.5
    nominal = score.T * np.sqrt(1 - v * v)

    def age(r, m):
        def phase(d, key):
            field = np.load(d / (key + "-modes.npz"))["nominal"]
            wave = field[:, 5] + 1j * field[:, 6]
            ph = -np.unwrap(np.angle(wave))
            return ph - ph[0]

        return score.inverse(phase(r, "rest"), phase(m, "wide")) - nominal

    errors = np.array(
        [
            age(a, b)
            for a, b in [
                (score.BASE, score.FAST),
                (ref, ref),
                (spatial, spatial),
                (joint, joint),
            ]
        ]
    )
    s = np.sqrt(1 - v * v)
    step = int(np.ceil(1000 / s))
    worst = (-np.inf,)
    longest = (-np.inf,)
    total = 0
    counts = np.zeros(16, dtype="i8")
    signed_pos = signed_neg = 0
    for i in range(2000, 8001 - step):
        tau = nominal[i + step :] - nominal[i]
        d = 1e6 * (errors[:, i + step :] - errors[:, i, None]) / tau
        mask = np.abs(d) > 500
        bits = mask[0] * 1 + mask[1] * 2 + mask[2] * 4 + mask[3] * 8
        counts += np.bincount(bits, minlength=16)
        signed_pos += np.count_nonzero(np.min(d, axis=0) > 500)
        signed_neg += np.count_nonzero(np.max(d, axis=0) < -500)
        smallest = np.min(abs(d), axis=0)
        j = int(np.argmax(smallest))
        worst = max(worst, (float(smallest[j]), i, i + step + j, *map(float, d[:, j])))
        if mask[-1].any():
            j = int(np.flatnonzero(mask[-1])[-1])
            longest = max(
                longest, (float(tau[j]), i, i + step + j, *map(float, d[:, j]))
            )
        total += len(tau)
    assert counts.sum() == total == 11744281
    print("mask counts", list(map(int, counts)))
    print(
        "unanimous failures", counts[-1], "positive", signed_pos, "negative", signed_neg
    )
    print("largest common absolute violation", worst)
    print("longest joint-refinement failure", longest)
    score.table(
        "overlap.csv",
        [{"mask": format(k, "04b"), "count": n} for k, n in enumerate(counts)],
    )


if __name__ == "__main__":
    process()
