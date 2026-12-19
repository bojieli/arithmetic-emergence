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


def extract(tag, dt):
    d = HERE / "compact" if dt == 0.025 else FAST if tag == "wide" else BASE
    v = {"rest": 0, "axial": 0.3, "wide": 0.5}[tag]
    g = 1 / np.sqrt(1 - v * v)
    a = read(d / (tag + ".npz"))
    np.testing.assert_array_equal(a["params"], [8000, 1, dt, v, 1])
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
    np.testing.assert_allclose(E, energy(v), rtol=1e-10)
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
        "energy": E,
        "initppm": initppm,
        "relativeDiscreteError": E / energy(v) - 1,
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
    records = []
    intervals = []
    pairs = []
    convergence = []
    refs = {}
    for dt in [0.05, 0.025]:
        for tag in ["rest", "axial", "wide"]:
            try:
                phase, info = extract(tag, dt)
            except FileNotFoundError as exc:
                print("pending", exc)
                continue
            records.append(info)
            refs[dt, tag] = phase
    for tag, v in [("axial", 0.3), ("wide", 0.5)]:
        ages = {}
        for dt in [0.05, 0.025]:
            if (dt, "rest") not in refs or (dt, tag) not in refs:
                continue
            r, z = refs[dt, "rest"], refs[dt, tag]
            a = inverse(r, z)
            pairs.append(summarize(dt, v, r, z, a))
            ages[dt] = a
            for minimum, stride in [
                (1000, 1),
                (3000, 1),
                (1000, 10 if v == 0.3 else 2),
            ]:
                e = windows(a - T * np.sqrt(1 - v * v), v, minimum, stride)
                intervals.append(dict(v=v, dt=dt, **e))
                print("interval", intervals[-1])
        if len(ages) == 2:
            for minimum in [1000, 3000]:
                delta = windows(ages[0.025] - ages[0.05], v, minimum)
                convergence.append(dict(v=v, **delta))
                print("fine minus coarse", convergence[-1])
    table("trajectories.csv", records)
    table("pairs.csv", pairs)
    table("intervals.csv", intervals)
    table("differences.csv", convergence)
    with (HERE / "inputs.sha256").open("w") as f:
        for path in sorted(inputs):
            if path.is_file():
                print(
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                    " ../../" + str(path.relative_to(ROOT)),
                    file=f,
                )
    print("complete", len(records) == 6)


if __name__ == "__main__":
    process()
