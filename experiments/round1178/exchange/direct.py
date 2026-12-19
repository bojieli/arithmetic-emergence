"""Independent Floquet calculation by evolving a basis through a full period."""

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp

from dispersion import run
from model import M, cell, h, vals


def phases(n, r, theta, steps):
    # Time unit h. Allocate both displacement and scaled velocity.
    B, b = cell(n)
    sp.eye(n * 125, dtype=complex, format="csr")
    shift = np.exp(1j * theta) * np.roll(np.eye(n), -1, axis=0) - np.eye(n)
    D = sp.kron(shift, sp.eye(125), format="csr")
    A = D.conj().T.tocsr()
    L = sp.kron(sp.eye(n), sp.csr_matrix(M * h * h), format="csr")
    state = np.eye(250 * n, dtype=complex)
    # Build monodromy with three time-symmetric substeps per fourth-order composition.
    x, p = state[: 125 * n], state[125 * n :]
    t = 0.0
    a = 1 / (2 - 2 ** (1 / 3))
    for _ in range(steps):
        for c in (a, 1 - 2 * a, a):
            dt = c * 2 * np.pi / (r * steps)
            x += 0.5 * dt * p
            t += 0.5 * dt
            stiffness = (B + 2 * (b * np.exp(1j * r * t)).real).ravel()
            p -= dt * (L @ x + A @ (stiffness[:, None] * (D @ x)))
            x += 0.5 * dt * p
            t += 0.5 * dt
    z = la.eigvals(state, overwrite_a=True, check_finite=False)
    w = np.angle(z) * r / (2 * np.pi)
    assert np.max(abs(abs(z) - 1)) < 1e-8 and sum(w > 0) == 125 * n
    return np.sort(w[w > 0])[:125]


if __name__ == "__main__":
    n = 4
    r = 8
    B, b = cell(n)
    target = run(B, b, r, 3)[0]
    print("target", target.min(), target.max(), target[0])
    for steps in (16, 32):
        speed = []
        for theta in [0.01, 0.005]:
            z = phases(n, r, theta, steps)
            v = np.sqrt((z * z - vals * h * h) / theta**2)
            print(
                "direct",
                steps,
                theta,
                v.min(),
                v.max(),
                v[0],
                "max error",
                max(abs(v - target)),
                flush=True,
            )
            speed.append(v)
        rich = (4 * speed[1] - speed[0]) / 3
        print("k extrapolated", steps, max(abs(rich - target)), flush=True)
