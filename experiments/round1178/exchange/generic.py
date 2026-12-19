"""Direct propagation with independently disordered, multifrequency bond contrasts."""

import csv

import numpy as np

from model import basis, eigvals, h, neigh


def profile(n, mode):
    # Uniform mean per bond, but no prescribed position ordering or loading of eigenmodes.
    rng = np.random.default_rng(117801 + n)
    co = rng.normal(size=(n, 125))
    si = rng.normal(size=(n, 125))
    if mode == "connected":
        parts = basis[1:]
        freq = np.sqrt(np.asarray(eigvals[1:]) / eigvals[1])
    else:
        # Component projection preserving X-only orbits. Keep zero-mode constants.
        w, U = np.linalg.eigh(
            (2 * np.eye(125) - np.eye(125)[neigh[0]] - np.eye(125)[neigh[1]]) / 8
        )
        parts = [U[:, abs(w - k) < 1e-10] for k in np.unique(w.round(10))]
        freq = np.sqrt(
            np.maximum(
                0, [np.mean(w[abs(w - k) < 1e-10]) for k in np.unique(w.round(10))]
            )
            / eigvals[1]
        )
        freq[0] = 0
    co -= co.mean(1, keepdims=True)
    si -= si.mean(1, keepdims=True)
    # Same initial q and q_s/r for both tests except removed zero-mode velocity.
    cos = np.array([(co @ p) @ p.T for p in parts])
    sin = np.array(
        [((si @ p) @ p.T) / f if f else np.zeros_like(si) for f, p in zip(freq, parts)]
    )
    bound = np.max(np.sum(np.hypot(cos, sin), axis=0), axis=1, keepdims=True)
    return cos, sin, freq, bound


def probe(n=32):
    allm = [profile(n, kind) for kind in ["connected", "disconnected"]]
    factor = 0.55 / np.maximum(allm[0][-1], allm[1][-1])
    initial = []
    for a, b, w, _ in allm:
        a *= factor
        b *= factor
        initial.append(a.sum(0))
    np.testing.assert_allclose(initial[0], initial[1], atol=1e-13)
    ones = np.ones((n, 125))

    def osc(t, kind):
        if kind == "uniform":
            return 0.95 * ones
        if kind == "frozen":
            return 0.95 + initial[0]
        a, b, w, _ = allm[int(kind == "disconnected")]
        return (
            0.95
            + np.einsum("i,ijk->jk", np.cos(w * t), a)
            + np.einsum("i,ijk->jk", np.sin(w * t), b)
        )

    # Initial data span the neutral and a massive state, at wavelength equal to ring length.
    f = np.cos(2 * np.pi * np.arange(n) / n)[:, None]
    x0 = f * (1 + np.sqrt(125) * basis[1][:, 0])[None, :]

    # Leapfrog integrates in scaled time through 1/4 spatial transit scale.
    def solve(kind, r, ratio=1):
        dt = 1 / (ratio * r * 8)
        steps = round(8 / dt)
        x = x0.copy()
        p = np.zeros_like(x)
        for j in range(steps + 1):
            coeff = osc(j * dt * r, kind)
            flux = coeff * (np.roll(x, -1, 0) - x)
            acc = (
                flux
                - np.roll(flux, 1, 0)
                - h * h * (4 * x - sum(x[:, a] for a in neigh)) / 8
            )
            p += dt * (0.5 if j in [0, steps] else 1.0) * acc
            if j < steps:
                x += dt * p
        return x, p

    def norm(z):
        u, v = z
        return np.sqrt(
            np.mean(
                v * v
                + 0.95 * (u - np.roll(u, 1, 0)) ** 2
                + h * h * sum((u - u[:, i]) ** 2 for i in neigh) / 16
            )
        )

    ref = solve("uniform", 64, 2)

    def delta(z):
        return norm((z[0] - ref[0], z[1] - ref[1])) / norm(ref)

    with open("generic.csv", "w") as fp:
        wr = csv.writer(fp)
        wr.writerow(["kind", "r", "ratio", "fieldError", "energyNormError"])
        for kind in ["uniform", "frozen", "connected", "disconnected"]:
            for r in [64] if kind in ("uniform", "frozen") else [8, 16, 32, 64]:
                for ratio in [1, 2] if r == 64 and kind == "connected" else [1]:
                    z = solve(kind, r, ratio)
                    row = [
                        kind,
                        r,
                        ratio,
                        np.linalg.norm(z[0] - ref[0]) / np.linalg.norm(x0),
                        delta(z),
                    ]
                    wr.writerow(row)
                    print(*row, flush=True)


if __name__ == "__main__":
    probe()
