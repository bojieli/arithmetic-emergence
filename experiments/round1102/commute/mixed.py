"""Additional full-group nonlinear test. An x harmonic breaks axis invariance."""

import csv
import subprocess
import sys

import numpy as np

from solve import H, K, S, init, rms, word


def data(n):
    u, v, dx, dv = (np.tile(z, (25, 1)) for z in init(n))
    p = (np.arange(125) // 5)[:, None] * (2 * np.pi / 25)
    x = np.arange(n) * 2 * np.pi / n
    u += 0.14 * np.cos(p + x)
    dx -= 0.14 * K * np.sin(p + x)
    v += 0.13 * np.cos(5 * p - 2 * x)
    dv += 0.26 * K * np.sin(5 * p - 2 * x)
    return u, v, dx, dv


def continuum(n, nt):
    s = np.stack(data(n)[:2]).reshape(2, 25, 5, n)
    symbol = -H * (K * np.fft.rfftfreq(n) * n) ** 2

    def rhs(x):
        u, v = x
        z = u**2
        f = (
            (4 * z - sum(np.roll(z, j, axis=i) for i in (0, 1) for j in (-1, 1)))
            * u
            / 16
        )
        return np.array([v, np.fft.irfft(np.fft.rfft(u) * symbol) - f])

    for _ in range(nt):
        a = rhs(s)
        b = rhs(s + a / (2 * nt))
        c = rhs(s + b / (2 * nt))
        d = rhs(s + c / nt)
        s += (a + 2 * b + 2 * c + d) / (6 * nt)
    return s.reshape(2, 125, n)


def run(n, coarse):
    w, _ = word(n)
    a, b = np.asarray(w).T
    x, y = np.divmod(np.arange(125)[:, None], 5)
    stiffness = S[5 * ((x + a) % 25) + (y + b) % 5]
    chi = np.roll(np.cumsum(H / stiffness - 1, axis=1), 1, axis=1)
    chi -= chi.mean(1, keepdims=True)
    u, v, dx, dv = data(n)
    u += 8 / n * chi * dx
    v += 8 / n * chi * dv
    raw = subprocess.check_output(
        [sys.argv[1], str(n), str(n // 4)],
        input=stiffness.tobytes() + u.tobytes() + v.tobytes(),
    )
    lattice = np.frombuffer(raw, "d").reshape(2, 125, n)
    target = np.fft.irfft(np.fft.rfft(coarse, norm="forward"), n=n, norm="forward")
    err = lattice - target
    return [n, rms(err[0]), rms(err[1]), rms(err), np.max(abs(lattice[0]))]


if __name__ == "__main__":
    coarse = continuum(64, 256)
    print("mixed reference check", rms(coarse - continuum(128, 512)[:, :, ::2]))
    with open("mixed.csv", "w") as f:
        out = csv.writer(f)
        out.writerow(["n", "field", "velocity", "joint", "maxfield"])
        for n in [500, 1000, 2000, 4000, 8000]:
            row = run(n, coarse)
            out.writerow(row)
            print(*row, flush=True)
