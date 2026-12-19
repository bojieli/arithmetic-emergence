import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "round718/mixing"))
from cell import G, I, M, mul, steps

h = 0.1
vals, V = np.linalg.eigh(M)
vals[np.abs(vals) < 1e-12] = 0
masses = np.unique(np.round(vals, 11))
basis = [V[:, abs(vals - k) < 1e-10] for k in masses]
eigvals = [vals[abs(vals - k) < 1e-10].mean() for k in masses]
neigh = np.array([[I[mul(g, step)] for g in G] for step in steps.values()])


def graph(z):
    return (4 * z - sum(z[:, i, :] for i in neigh)) / 8


def cell(n, vary=False):
    rng = np.random.default_rng([1178, n])
    c = basis[1]
    raw = (rng.normal(size=(n, 10)) + 1j * rng.normal(size=(n, 10))) @ c.T
    raw *= 0.45 / np.max(abs(raw), axis=1, keepdims=True)
    mean = rng.uniform(0.8, 1.1, size=(n, 1)) if vary else np.full((n, 1), 0.95)
    return np.broadcast_to(mean, (n, 125)).copy(), raw / 2


def shuffle(x):
    rng = np.random.default_rng([1178, len(x), 3])
    return np.array([rng.permutation(z) for z in x])


def disconnected(x):
    # Remove Y edges. X right multiplication cycles over x at fixed y,z.
    return np.broadcast_to(
        x.reshape(len(x), 5, 25).mean(1, keepdims=True), (len(x), 5, 25)
    ).reshape(x.shape)
