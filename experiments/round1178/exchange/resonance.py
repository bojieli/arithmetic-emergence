"""Finite rate obstruction in a spatially constant, internally varying exchange state."""

import numpy as np
from scipy.integrate import solve_ivp

from model import M, basis

B = 0.95
a = basis[1][:, 0].copy()
a *= 0.15 / max(abs(a))
r = 4 * np.sqrt(B)


def test(h, rtol):
    n = 125

    def rhs(t, z):
        u, v = z.reshape(2, n, 2 * n)
        return np.stack(
            [v, -4 * (B + a * np.cos(r * t))[:, None] * u - h * h * (M @ u)]
        ).ravel()

    out = solve_ivp(
        rhs,
        (0, 2 * np.pi / r),
        np.eye(2 * n).ravel(),
        method="DOP853",
        rtol=rtol,
        atol=rtol * 1e-2,
    )
    assert out.success
    z = np.linalg.eigvals(out.y[:, -1].reshape(2 * n, 2 * n))
    return max(abs(z)), max(abs(z)) * min(abs(z))


for h in [0, 0.1, 0.01]:
    print(h, *test(h, 1e-9), *test(h, 1e-11))
