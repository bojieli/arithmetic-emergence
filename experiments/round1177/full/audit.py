"""Reference CPU replay in direct H5 ordering with complete DFT."""

import sys

import numpy as np

from reference import A0, envelope, m

sys.path.insert(0, "../../round718/mixing")
from cell import G, I, M, b, mul, steps

# Independent sample of the actual zero-stack walk, indexed by packed labels.
p = 0
counts = [0] * 125
emitted = []
for _ in range(2660):
    emitted.append(p)
    x, y, z = G[p]
    q = (
        ((x + 1) % 5, y, (z + y) % 5)
        if counts[p].bit_count() % 2
        else (x, (y + 1) % 5, z)
    )
    counts[p] += 1
    p = I[q]
stiff = np.array([[b[I[mul(G[o], g)]] for o in emitted[1660:]] for g in G])
left = np.array([I[mul(steps["X"], g)] for g in G])
assert np.all(M[left, :][:, left] == M)
order = np.array(
    [[I[(x, y, (w + x * y) % 5)] for x in range(5)] for y in range(5) for w in range(5)]
)
assert np.array_equal(left[order], np.roll(order, -1, 1))
h = 0.064
dt = 0.032
local = np.arange(1000) * h
theta = 2 * np.pi * (np.arange(125) // 25)[:, None] / 5
for offset in (0, 1):
    data = np.loadtxt(f"{offset + 1}.csv", delimiter=",", skiprows=1)
    for j, A in [(-6, 0), (0, A0)]:
        v = envelope(local - 32 - offset * 64 * np.sqrt(2) / 13)
        u = v * np.cos(theta)
        vel = v * m * np.sin(theta)
        rows = data[(data[:, 1] == 1000) & (data[:, 4] == j)]
        errors = []
        old = None
        for step in range(17):
            flux = stiff * (np.roll(u, -1, 1) - u)
            acc = (flux - np.roll(flux, 1, 1)) / h**2 - (1 + A * u) * (
                M @ (u * (2 + A * u))
            ) / 2
            nxt = (
                u + dt * vel + dt**2 / 2 * acc
                if step == 0
                else 2 * u - old + dt**2 * acc
            )
            if step % 4 == 0:
                f = np.fft.rfft(u[order], axis=1, norm="forward")
                p = np.fft.rfft(((nxt - u) / dt)[order], axis=1, norm="forward")
                charge = (
                    -np.imag(
                        np.mean(f[:, 1].conj() * p[:, 1] + 2 * f[:, 2].conj() * p[:, 2])
                    )
                    * 64
                )
                leak = 64 * np.mean(np.var(u.reshape(5, 25, -1), axis=1))
                errors.append(
                    abs(rows[step // 4, 7:] - [charge, 64 * np.mean(u**2), leak])
                )
            old, u = u, nxt
        print(offset, j, np.max(errors, axis=0))
        assert np.max(errors) < 1.0e-11
