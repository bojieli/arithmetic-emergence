"""Nominal phase timing on R1128/1132/1140 trajectory archives."""

import csv
import hashlib
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

from energy import energy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / "round1128" / "width" / "compact"
FAST = ROOT / "round1132" / "speed" / "compact"
T = np.arange(8001)
W = 70.0
M = np.sqrt((2 - 2 * np.cos(4 * np.pi / 5)) / 8)
A = 0.009208151015845567
J0 = A**2 * np.exp(-100 / W**2)
inputs = set()


def table(filename, rows):
    if rows:
        with (HERE / filename).open("w") as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0]))
            wr.writeheader()
            wr.writerows(rows)


def read(p):
    inputs.add(p)
    with np.load(p) as f:
        return {k: f[k] for k in f.files}


def fit(z):
    return np.polyfit(T[2000:], z[2000:], 1)[0]


def extract(tag, dt, h, d):
    v = {"rest": 0, "axial": 0.3, "wide": 0.5}[tag]
    g = 1 / np.sqrt(1 - v * v)
    a = read(d / (tag + ".npz"))
    np.testing.assert_array_equal(a["params"], [8000, h, dt, v, 1])
    x = read(d / (tag + "-modes.npz"))["nominal"]
    assert x.shape == (8001, 10) and np.isfinite(x).all()
    np.testing.assert_array_equal(a["nominal"], x[:, :5])
    q = x[:, 5] + 1j * x[:, 6]
    p = x[:, 7] + 1j * x[:, 8]
    phase = -np.unwrap(np.angle(q))
    phase -= phase[0]
    q0 = 0.5 * A * np.exp(-50 / W**2) * np.exp(1j * np.pi / 7)
    np.testing.assert_allclose([q[0], p[0]], [q0, -1j * M * g * q0], rtol=1e-12)
    E = float(a["total"])
    theory = (
        np.pi**1.5
        * W**3
        * A**2
        / g
        * (
            (2 * M * M * g * g + 1 / W**2 + (1 + v * v) * g * g / (2 * W**2)) / 4
            + A**2 * (1 - np.cos(8 * np.pi / 5)) / 256 / 2**1.5
        )
    )
    initppm = 1e6 * (E / theory - 1)
    np.testing.assert_allclose(E, energy(v, h), rtol=1e-10)
    energies = read(d / (tag + "-aperture.npz"))["E"]
    np.testing.assert_allclose(energies[0], a["energies"][:, 1], rtol=1e-12)
    e100, e70, e62 = np.median(energies[:, 60:], axis=1) / E
    j = -4 * np.imag(q.conj() * p) / M / J0
    late = j[6000::100]
    assert len(late) == 21
    hits = np.count_nonzero(late > 0.1)
    amp = abs(q) / abs(q[0])
    step = np.diff(phase)
    usable = step.min() > 0 and step.max() < np.pi and min(amp[2000:]) >= 0.05
    keep = hits >= 20 and e100 > 0.5
    row = {
        "tag": tag,
        "v": v,
        "dt": dt,
        "h": h,
        "energy": E,
        "initppm": initppm,
        "relativeDiscreteError": E / energy(v, h) - 1,
        "e100": e100,
        "e70": e70,
        "e62": e62,
        "jmin": late.min(),
        "jmedian": np.median(late),
        "hits": hits,
        "minstep": min(step),
        "maxstep": max(step),
        "minamp": min(amp[2000:]),
        "amplitudeCV": np.std(amp[6000:]) / np.mean(amp[6000:]),
        "usable": int(usable),
        "keep": int(keep),
    }
    print("trajectory", row, flush=True)
    return phase, row


def inverse(r, z):
    if min(np.diff(r)) <= 0:
        raise ValueError("nonmonotone rest phase")
    a = PchipInterpolator(r, T, extrapolate=False)(z)
    assert np.isfinite(a[2000:]).all()
    return a


def windows(age, v, minimum=1000, stride=1):
    # age is inferred elapsed time or the difference of two calibrated ages.
    # Subtract the nominal clock before calling when computing residuals.
    t = T[2000::stride]
    a = age[t]
    s = np.sqrt(1 - v * v)
    step = int(np.ceil(minimum / (s * stride)))
    total = low = high = 0
    squares = 0.0
    worst = (-1.0,)
    for i in range(len(a) - step):
        y = 1e6 * (a[i + step :] - a[i]) / (s * (t[i + step :] - t[i]))
        total += len(y)
        low += np.count_nonzero(y < -500)
        high += np.count_nonzero(y > 500)
        squares += np.sum(y * y)
        j = abs(y).argmax()
        worst = max(
            worst, (abs(float(y[j])), int(t[i]), int(t[i + step + j]), float(y[j]))
        )
    n = len(a) - step
    assert n * (n + 1) // 2 == total
    return {
        "minimum": minimum,
        "stride": stride,
        "worst": worst[0],
        "start": worst[1],
        "end": worst[2],
        "signed": worst[3],
        "low": low,
        "high": high,
        "count": total,
        "rms": np.sqrt(squares / total),
    }


def summarize(dt, v, r, z, a):
    s = np.sqrt(1 - v * v)
    tau = T * s
    result = {
        "dt": dt,
        "v": v,
        "sameLab": 1e6 * (fit(z) / fit(r) / s - 1),
        "ageSlope": 1e6 * (fit(z) / fit(np.interp(tau, T, r)) - 1),
        "endpoint": 1e6 * ((a[-1] - a[2000]) / (tau[-1] - tau[2000]) - 1),
    }
    print("pair", result)
    return result


def process():
    dirs = [
        (1.0, 0.05, BASE, FAST),
        (1.0, 0.025, *[ROOT / "round1140/wide/compact"] * 2),
        (0.5, 0.05, *[ROOT / "round1147/wide/compact"] * 2),
        (0.5, 0.025, *[HERE / "compact"] * 2),
    ]
    entries = []
    pairs = []
    intervals = []
    changes = []
    extrema = []
    errors = {}
    peaks = {}
    v = 0.5
    all_intervals = [1000, 3000]

    def differ(key, inputs, weights):
        if not all(k in errors for k in inputs):
            return
        diff = sum(w * errors[k] for k, w in zip(inputs, weights, strict=True))
        for minimum in all_intervals:
            d = windows(diff, v, minimum)
            maximumDifference = sum(
                w * peaks[k, minimum]["worst"]
                for k, w in zip(inputs, weights, strict=True)
            )
            changes.append(dict(test=key, changeOfMax=maximumDifference, **d))
            print("contrast", changes[-1])

    def register(key, r, z):
        a = inverse(r, z)
        errors[key] = a - T * np.sqrt(1 - v * v)
        for minimum in all_intervals:
            peaks[key, minimum] = windows(errors[key], v, minimum)
            intervals.append(dict(key=key, **peaks[key, minimum]))
            print("interval", intervals[-1])
        return a

    for k, (h, dt, r, d) in enumerate(dirs):
        if not all(
            (folder / (tag + "-modes.npz")).exists()
            for tag, folder in [("rest", r), ("wide", d)]
        ):
            continue
        u, s = extract("rest", dt, h, r)
        z, m = extract("wide", dt, h, d)
        entries.extend([s, m])
        a = register(k, u, z)
        pairs.append(dict(h=h, **summarize(dt, v, u, z, a)))
        if k == 2 and (ROOT / "round1138/spatial/compact/rest-modes.npz").exists():
            b, _ = extract("rest", dt, h, ROOT / "round1138/spatial/compact")
            print("reference max phase difference", max(abs(u - b)))
            register("short", b, z)
    differ("time_h1", [1, 0], [1, -1])
    differ("time_h05", [3, 2], [1, -1])
    differ("space_dt05", [2, 0], [1, -1])
    differ("space_dt025", [3, 1], [1, -1])
    differ("joint", [3, 0], [1, -1])
    differ("mixed", [3, 2, 1, 0], [1, -1, -1, 1])
    differ("wall_6000_minus_7000", ["short", 2], [1, -1])
    for (k, minimum), record in peaks.items():
        i, j = record["start"], record["end"]
        span = (j - i) * np.sqrt(1 - v * v)
        extrema.append(
            dict(
                key=k,
                minimum=minimum,
                start=i,
                end=j,
                **{str(q): 1e6 * (a[j] - a[i]) / span for q, a in errors.items()},
            )
        )
    for fname, data in [
        ("trajectories", entries),
        ("pairs", pairs),
        ("intervals", intervals),
        ("changes", changes),
        ("aligned", extrema),
    ]:
        table(fname + ".csv", data)
    with (HERE / "inputs.sha256").open("w") as f:
        for path in sorted(inputs):
            print(
                hashlib.sha256(path.read_bytes()).hexdigest(),
                " ../../" + str(path.relative_to(ROOT)),
                file=f,
            )
    print("complete", len(entries) == 8)


if __name__ == "__main__":
    process()
