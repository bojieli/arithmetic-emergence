import csv
import subprocess
import sys

import numpy as np

S = (
    np.random.default_rng(718).permutation(np.repeat([81, 169, 324, 484, 841], 25))
    / 400
)
H = 1 / np.mean(1 / S)
K = 2 * np.pi / 8


def word(n):
    v = np.zeros((25, 5), dtype=int)
    a = b = 0
    stream = []
    states = {}
    for j in range(1000000):
        if a == b == 0 and v[0, 0] % 4 == 0:
            state = (v - v[0, 0]).tobytes()
            if states.get(j - n) == state:
                w = stream[-n:]
                assert np.all(np.bincount([5 * x + y for x, y in w]) == n // 125)
                return w, j - n
            states[j] = state
        stream.append((a, b))
        even = int(v[a, b]).bit_count() % 2 == 0
        v[a, b] += 1
        if even:
            b = (b + 1) % 5
        else:
            a = (a + 1) % 25
    raise ValueError(n)


def init(n):
    q = np.arange(5)[:, None] * 2 * np.pi / 5
    x = np.arange(n) * 2 * np.pi / n
    a = x + q
    b = 2 * x - 2 * q
    u = 1 + 0.45 * np.cos(a) + 0.18 * np.cos(b)
    v = 0.26 * np.sin(a) + 0.1 * np.cos(2 * x)
    dx = K * (-0.45 * np.sin(a) - 0.36 * np.sin(b))
    dv = K * (0.26 * np.cos(a) - 0.2 * np.sin(2 * x))
    return u, v, dx, dv


def micro(n, ratio):
    w, start = word(n)
    a, b = np.asarray(w).T
    x, y = np.divmod(np.arange(125)[:, None], 5)
    d = S[5 * ((x + a) % 25) + (y + b) % 5]
    h = 8 / n
    chi = np.cumsum(H / d - 1, axis=1)
    assert np.max(abs(chi[:, -1])) < 1e-9
    chi = np.roll(chi, 1, axis=1)
    chi -= chi.mean(1, keepdims=True)
    u, v, dx, dv = init(n)
    u = np.tile(u, (25, 1)) + h * chi * np.tile(dx, (25, 1))
    v = np.tile(v, (25, 1)) + h * chi * np.tile(dv, (25, 1))
    nt = n * ratio // 8
    assert n * ratio % 8 == 0
    out = subprocess.check_output(
        [sys.argv[1], str(n), str(nt)], input=d.tobytes() + u.tobytes() + v.tobytes()
    )
    val = np.frombuffer(out, "d").reshape(2, 25, 5, n)
    assert np.isfinite(val).all()
    return val, start, np.max(abs(chi))


def ref(n=64, nt=256, stiffness=H, linear=False):
    state = np.stack(init(n)[:2])
    mult = -stiffness * (K * np.fft.rfftfreq(n) * n) ** 2

    def rhs(s):
        u, v = s
        z = u if linear else u * u
        force = (2 * z - np.roll(z, 1, 0) - np.roll(z, -1, 0)) / 8
        if not linear:
            force *= u * 0.5
        return np.stack([v, np.fft.irfft(np.fft.rfft(u) * mult) - force])

    dt = 1 / nt
    for _ in range(nt):
        a = rhs(state)
        b = rhs(state + dt * a * 0.5)
        c = rhs(state + dt * b * 0.5)
        d = rhs(state + dt * c)
        state += dt * (a + 2 * b + 2 * c + d) / 6
    return state


def interpolate(s, n):
    return np.fft.irfft(np.fft.rfft(s, norm="forward"), n=n, norm="forward")[
        :, None, :, :
    ]


def rms(s):
    return np.sqrt(np.mean(abs(s) ** 2))


if __name__ == "__main__":
    print("speed", np.sqrt(H), "mass", np.sqrt((1 - np.cos(2 * np.pi / 5)) / 4))
    exact = ref(128, 512)
    arithmetic = ref(stiffness=S.mean())
    lin = ref(linear=True)
    print(
        "reference check",
        rms(exact[:, :, ::2] - ref()),
        "nonlinear signal",
        rms(exact[:, :, ::2] - lin),
        "neutral rms",
        rms(exact[0].mean(0) - 1),
    )
    with open("scores.csv", "w") as f:
        wr = None
        for n in [500, 1000, 2000, 4000, 8000]:
            for ratio in [4, 2] if n == 8000 else [2]:
                val, start, bound = micro(n, ratio)
                target = interpolate(exact, n)
                err = val - target
                carrier = np.fft.rfft(err[0], axis=1, norm="forward")
                row = {
                    "n": n,
                    "ratio": ratio,
                    "start": start,
                    "bound": bound,
                    "field": rms(err[0]),
                    "velocity": rms(err[1]),
                    "joint": rms(err),
                    "neutral": rms(carrier[:, 0]),
                    "carrier": rms(carrier[:, 1]),
                    "second": rms(carrier[:, 2]),
                    "arithmetic": rms(val - interpolate(arithmetic, n)),
                    "linear": rms(val - interpolate(lin, n)),
                    "maxfield": np.max(abs(val[0])),
                }
                if wr is None:
                    wr = csv.DictWriter(f, fieldnames=row.keys())
                    wr.writeheader()
                wr.writerow(row)
                f.flush()
                print(n, ratio, *[float(r) for r in list(row.values())[2:]], flush=True)
