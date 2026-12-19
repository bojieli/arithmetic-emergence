import csv

import numpy as np

from model import basis, cell, disconnected, eigvals, graph, h, shuffle


def diff(x):
    return np.roll(x, -1, axis=0) - x


def adj(x):
    return np.roll(x, 1, axis=0) - x


def spatial(B, x):
    return adj(B[:, :, None] * diff(x))


def run(B, b=None, r=0, K=3, blocks=None):
    n = len(B)
    if blocks is None:
        blocks = list(zip(eigvals, basis))
    dynamic = b is not None
    if not dynamic:
        K = 0
    # Precondition with the constant-coefficient longitudinal operator.
    lam = 4 * np.sin(np.pi * np.arange(n) / n) ** 2
    lam[0] = np.inf

    def pre(x):
        if x.dtype.kind == "c":
            return np.fft.ifft(np.fft.fft(x, axis=0) / lam[:, None, None], axis=0)
        return np.fft.irfft(
            np.fft.rfft(x, axis=0) / lam[: n // 2 + 1, None, None], n=n, axis=0
        )

    def cross(k, x):
        if not k:
            return B[:, :, None] * x
        return (b if k == 1 else b.conj())[:, :, None] * x

    allvals = []
    residual = 0
    hermitian = 0
    for mu, f in blocks:
        dim = f.shape[1]
        dtype = complex if dynamic else float
        refs = {
            k: adj(cross(k, f[None, :, :]))
            if abs(k) <= 1
            else np.zeros((n, 125, dim), dtype=dtype)
            for k in range(-K, K + 1)
        }

        def main(x, mu=mu):
            return spatial(B, x) + h * h * (graph(x) - mu * x)

        def solve(y, main=main):
            x = np.zeros_like(y)
            z = pre(y)
            p = z.copy()
            res = y.copy()
            red = lambda a, b: np.einsum("ijk,ijk->k", a.conj(), b).real
            rr = red(res, z)
            for _ in range(60):
                if np.max(rr) < 1e-26:
                    break
                w = main(p)
                alpha = rr / np.maximum(red(p, w), 1e-90)
                x += p * alpha
                res -= w * alpha
                z = pre(res)
                r2 = red(res, z)
                p = z + p * (r2 / np.maximum(rr, 1e-90))
                rr = r2
            return x

        if not dynamic:
            x = {0: solve(refs[0])}
            residual = max(residual, np.max(abs(main(x[0]) - refs[0])))
        else:
            # Block Jacobi updates with the static elliptic solve in temporal mode 0.
            x = {k: np.zeros(z.shape, dtype=complex) for k, z in refs.items()}
            zero = np.zeros_like(x[0])

            def rhs(k, refs=refs, x=x, zero=zero):
                return refs[k] - adj(
                    cross(1, diff(x.get(k - 1, zero)))
                    + cross(-1, diff(x.get(k + 1, zero)))
                )

            def freq(k, mu=mu):
                return (np.sqrt(mu) * h + k * r) ** 2

            for it in range(45):
                x[0] = solve(rhs(0))
                worst = 0
                y = {}
                for k in x:
                    if not k:
                        continue
                    defect = (
                        spatial(B, x[k]) + h * h * graph(x[k]) - freq(k) * x[k] - rhs(k)
                    )
                    y[k] = x[k] + defect / freq(k)
                    worst = max(worst, np.max(abs(defect)))
                if worst < 2e-12:
                    break
                x.update(y)
            else:
                raise ValueError((n, r, worst))
            residual = max(residual, worst, np.max(abs(main(x[0]) - rhs(0))))
        D = (
            f.T @ (B.mean(0)[:, None] * f)
            - sum(
                np.einsum("ijk,ijl->kl", refs[k].conj(), x[k]) for k in x if abs(k) <= 1
            )
            / n
        )
        hermitian = max(hermitian, np.max(abs(D - D.T.conj())))
        allvals.extend(np.sqrt(np.linalg.eigvalsh((D + D.conj().T) / 2)))
    assert residual < 1e-10 and hermitian < 1e-10
    return np.array(allvals), residual, hermitian


def process():
    values = {}
    with open("dispersion.csv", "w") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "n",
                "varying",
                "kind",
                "r",
                "K",
                "expected",
                "neutral",
                "minimum",
                "maximum",
                "maxGap",
                "targetError",
                "residual",
                "hermitian",
            ]
        )
        for n in (4, 8, 16):
            for varying in (0, 1):
                B, b = cell(n, varying)
                expected = 1 / np.sqrt((1 / B).mean())
                frozen = B + 2 * b.real
                options = [
                    ("static", frozen, None, 0, 0),
                    ("shuffle", shuffle(frozen), None, 0, 0),
                    ("disconnected", disconnected(frozen), None, 0, 0),
                    ("mean", B, None, 0, 0),
                ]
                options += [("exchange", B, b, r, 3) for r in [8, 16, 32, 64]]
                if n == 8 and not varying:
                    options += [
                        ("deep", B, b, 8, 5),
                        ("phase", B, b * np.exp(0.721j), 8, 3),
                    ]
                for name, x, y, r, K in options:
                    z, res, asym = run(x, y, r, K)
                    key = f"{n}_{varying}_{name}_{r}"
                    values[key] = z
                    report = [
                        n,
                        varying,
                        name,
                        r,
                        K,
                        expected,
                        z[0],
                        min(z),
                        max(z),
                        max(abs(z / z[0] - 1)),
                        max(abs(z / expected - 1)),
                        res,
                        asym,
                    ]
                    print(*report, flush=True)
                    w.writerow(report)
                    f.flush()
    np.savez_compressed("bands.npz", **values)
    for name in ["deep", "phase"]:
        print(name, max(abs(values[f"8_0_{name}_8"] - values["8_0_exchange_8"])))


if __name__ == "__main__":
    process()
