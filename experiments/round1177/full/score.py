import csv

import numpy as np

from reference import A0, m


def write(name, rows):
    with open(name, "w") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def load(file):
    values = np.loadtxt(file, delimiter=",", skiprows=1).reshape(-1, 251, 10)
    assert np.isfinite(values).all()
    return values


def measure(J):
    e = J / J[0] - 1
    return {
        "lo": min(e),
        "hi": max(e),
        "end": e[-1],
        "peak": max(abs(e)),
        "time": np.argmax(abs(e)) * 0.128,
    }


if __name__ == "__main__":
    out = []
    traces = {}
    references = []
    tests = []
    data = np.concatenate(
        [load(f) for f in ("1.csv", "2.csv", "fine/1.csv", "fine/2.csv")]
    )
    assert len(data) == 138
    for vals in data:
        phase, n, ratio, uni, j = map(int, vals[0, :5])
        key = phase, n, ratio, uni, j
        assert key not in traces
        np.testing.assert_array_equal(vals[:, 6], np.arange(251))
        J = vals[:, 7]
        m0 = m * vals[0, 8] / 2
        dr = J[0] / m0 - 1
        assert abs(dr) < 1.0e-5
        row = dict(
            phase=phase,
            n=n,
            ratio=ratio,
            uniform=uni,
            j=j,
            A=vals[0, 5],
            initial=J[0],
            launch_offset=dr,
            **measure(J),
            leak=np.sqrt(max(vals[:, 9]) / vals[0, 8]),
        )
        out.append(row)
        traces[key] = J / J[0] - 1
    write("results.csv", out)
    for r in out:
        if r["ratio"] != 4:
            continue
        key = r["phase"], r["n"], 2, r["uniform"], r["j"]
        prev = traces[key]
        cur = traces[r["phase"], r["n"], 4, r["uniform"], r["j"]]
        tests.append(
            {
                "phase": r["phase"],
                "n": r["n"],
                "j": r["j"],
                "base": max(abs(prev)),
                "fine": max(abs(cur)),
                "difference": max(abs(prev - cur)),
            }
        )
    write("time.csv", tests)
    refs = np.load("reference.npz")
    for k in refs.files:
        for i, y in enumerate(refs[k].T):
            j = i - 6
            ref = measure(y)
            extra = {}
            if k != "constant":
                z = traces[0, 2000, 2, 1, j]
                extra["uniform_difference"] = max(abs(z - (y / y[0] - 1)))
            references.append(
                dict(
                    case=k,
                    j=j,
                    **ref,
                    uniform_difference=extra.get("uniform_difference"),
                )
            )
    write("reference.csv", references)
    lookup = {
        (r["phase"], r["n"], r["j"]): r
        for r in out
        if r["ratio"] == 2 and not r["uniform"]
    }
    cross = []
    baseline = [r for r in references if r["case"] == "fine" and r["j"] != -6]
    for phase in [0, 1]:
        for n in [1000, 2000, 4000, 8000, 16000, 32000, 64000]:
            linear = lookup[phase, n, -6]
            low = lookup[phase, n, -5]
            nominal = lookup[phase, n, 0]
            lo = max(r["j"] for r in baseline if r["peak"] < linear["peak"])
            hi = min(r["j"] for r in baseline if r["peak"] >= linear["peak"])
            cross.append(
                {
                    "phase": phase,
                    "n": n,
                    "linear": linear["peak"],
                    "small": low["peak"],
                    "smallMaxDiff": max(
                        abs(traces[phase, n, 2, 0, -5] - traces[phase, n, 2, 0, -6])
                    ),
                    "nominal": nominal["peak"],
                    "lo_A": A0 * 2**lo,
                    "hi_A": A0 * 2**hi,
                    "leak": linear["leak"],
                }
            )
    write("cross.csv", cross)
    print("max offset", max(abs(r["launch_offset"]) for r in out))
    print(
        "max relative difference linear low",
        max(r["smallMaxDiff"] / r["linear"] for r in cross),
    )
    print("max uniform leakage", max(r["leak"] for r in out if r["uniform"]))
    print("max half-step difference", max(r["difference"] for r in tests))
