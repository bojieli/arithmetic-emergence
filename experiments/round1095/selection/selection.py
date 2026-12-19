"""Local read-only source datasets. Outputs are regenerated inside R1095 only."""

import csv
import hashlib
import math
import statistics as st
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
root = base.parents[1]
mem = root / "round1091/memory"
matter = root / "round1092/persistence"
xor = root / "round1093/compute"
obs = root / "round1094/observer"
inputs = set()


def read(p):
    inputs.add(p)
    with p.open() as f:
        return list(csv.DictReader(f))


def write(name, rows):
    if not rows:
        return
    with (base / name).open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def fmt(x):
    return "undefined" if x is None else f"{x:.5f}"


def mean(x):
    return st.mean(x) if len(x) else None


def dp(rows):
    counts = Counter(r["d"] for r in rows)
    return [counts[d] for d in range(1, 6)]


def dimensions():
    print("R1091, parameter frequencies in 5 radial dimensions")
    groups = ["peak", "rms", "narrow", "random"]
    out = []
    for name, p in [("R800", mem / "scores.csv"), ("R3200", mem / "extra/scores.csv")]:
        if not p.exists():
            continue
        points = {}
        for row in read(p):
            if row["window"] != "30000":
                continue
            k = (row["mode"], int(row["d"]), row["floor"])
            b = int(row["b"])
            assert b in (-1, 1) and b not in points.setdefault(k, {})
            assert all(
                math.isfinite(float(row[x]))
                for x in ["median_j", "p05_j", "median_intensity", "E0", "Etot"]
            )
            assert sum(int(row[x]) for x in ["correct", "opposite", "erase"]) == 101
            points[k][b] = row
        records = []
        for (m, d, cut), pair in points.items():
            if len(pair) != 2:
                continue
            can = all(int(r["write"]) for r in pair.values())
            rec = can and all(
                int(r["correct"]) >= 96 and int(r["opposite"]) == 0
                for r in pair.values()
            )
            records.append({"mode": m, "d": d, "floor": cut, "can": can, "rec": rec})

        def select(models, cut="fixed", writable=False, records=records, name=name):
            pool = [r for r in records if r["mode"] in models and r["floor"] == cut]
            if len(pool) != 5 * len(models):
                print("incomplete", name, models, cut, len(pool))
                return
            if writable:
                pool = [r for r in pool if r["can"]]
            passed = [r for r in pool if r["rec"]]
            prior = mean([int(r["d"] == 3) for r in pool])
            post = mean([int(r["d"] == 3) for r in passed])
            rows = [[r for r in pool if r["mode"] == m] for m in models]
            total = sum(mean([int(r["rec"]) for r in u]) or 0 for u in rows)
            weighted = (
                sum(mean([int(r["rec"] and r["d"] == 3) for r in u]) or 0 for u in rows)
                / total
                if total
                else None
            )
            weightedPrior = mean(
                [mean([int(r["d"] == 3) for r in u]) for u in rows if u]
            )
            out.append(
                {
                    "domain": name,
                    "models": "+".join(models),
                    "cut": cut,
                    "writable": int(writable),
                    "before": len(pool),
                    "selected": len(passed),
                    "counts": " ".join(map(str, dp(passed))),
                    "prior": prior,
                    "post": post,
                    "modePrior": weightedPrior,
                    "modePost": weighted,
                }
            )
            print(
                name,
                "+".join(models),
                cut,
                "writable" if writable else "all",
                "selected",
                len(passed),
                "of",
                len(pool),
                "by d",
                dp(passed),
                "p3",
                fmt(prior),
                fmt(post),
                "balanced prep",
                fmt(weightedPrior),
                fmt(weighted),
            )

        modes = groups if name == "R800" else groups[:3]
        for k in ["fixed", "low", "high", "relative", "sign"]:
            select(modes, k)
        for m in (
            modes
            + (["norm", "wide", "space", "time"] if name == "R800" else [])
            + ["linear"]
        ):
            select([m])
        if name == "R800":
            for m in modes:
                select([g for g in groups if g != m])
            for writable in [False, True]:
                select(groups + ["norm"], writable=writable)
    write("dimensions.csv", out)


def clocks():
    print("R1092, localization filter on timing")
    if not (matter / "pairs.csv").exists():
        print("pending")
        return
    arr = [
        r
        for r in read(matter / "pairs.csv")
        if float(r["h"]) == 1.25 and float(r["dt"]) == 0.05
    ]
    arr.sort(key=lambda r: (r["case"], r["family"]))
    # Upstream pairs.csv grows as finer-grid checks finish. Hash only the
    # complete nominal records used here and archive these unchanged rows.
    write("clock_inputs.csv", arr)
    inputs.discard(matter / "pairs.csv")
    inputs.add(base / "clock_inputs.csv")
    for r in arr:
        assert int(r["loc_pass"]) == (float(r["loc_min"]) >= 0.8)
        for tol, k in [(500, "time_pass"), (100, "time100")]:
            assert int(r[k]) == (bool(int(r["usable"])) and abs(float(r["ppm"])) <= tol)
        print(
            r["case"],
            r["family"],
            "loc usable pass500 pass100",
            *[r[k] for k in ["loc_pass", "usable", "time_pass", "time100"]],
        )
    primary = [r for r in arr if r["case"] in "ACDE"]
    fam = sorted({r["family"] for r in primary})
    assert len({(r["case"], r["family"]) for r in primary}) == len(primary)
    boosts = [r for r in arr if r["case"] == "B"]
    if len(boosts) == 3:
        print(
            "Boost control",
            {
                k: sum(int(r[k]) for r in boosts)
                for k in ["loc_pass", "time_pass", "time100"]
            },
        )
    if len(primary) != 12:
        print("pending", len(primary), "/12")
        return
    assert len(fam) == 3
    assert {(r["case"], r["family"]) for r in primary} == {
        (c, f) for c in "ACDE" for f in fam
    }
    out = []
    for tol, k in [(500, "time_pass"), (100, "time100")]:
        for f in ["all"] + fam:
            a = [r for r in primary if r["family"] != f]
            b = [r for r in a if int(r["loc_pass"])]
            prior = mean([int(r[k]) for r in a])
            post = mean([int(r[k]) for r in b])
            deltas = [
                mean([int(r[k]) for r in b if r["family"] == g])
                - mean([int(r[k]) for r in a if r["family"] == g])
                for g in fam
                if any(r["family"] == g for r in b)
            ]
            out.append(
                {
                    "tol": tol,
                    "omit": f,
                    "before": len(a),
                    "selected": len(b),
                    "prior": prior,
                    "post": post,
                    "usableAll": sum(int(r["usable"]) for r in a),
                    "usableLocalized": sum(int(r["usable"]) for r in b),
                    "passBoth": sum(int(r[k]) for r in b),
                    "passTimeOnly": sum(int(r[k]) for r in a if not int(r["loc_pass"])),
                    "conditionedShift": mean(deltas),
                    "includedFamilies": len(deltas),
                }
            )
            print(out[-1])
    write("clock.csv", out)


def weighted(inds, w, passed, gaps):
    n = sum(w.values())
    w = {i: w[i] / n for i in inds}
    p = sum(w[i] * passed[i] for i in inds)

    def masks(lo, hi):
        return (float(hi <= 0.01), float(lo >= 0.05), lo, hi)

    def summary(w):
        return [sum(w[i] * masks(*gaps[i])[k] for i in inds) for k in range(4)]

    common, split, lo, hi = summary(w)
    y = {
        "priorCommon": common,
        "priorSplit": split,
        "priorLo": lo,
        "priorHi": hi,
        "selectedMass": p,
    }
    if p:
        v = {i: w[i] * passed[i] / p for i in inds}
        c, s, l, h = summary(v)
        low = sum(min((v[i] - w[i]) * x for x in gaps[i]) for i in inds)
        high = sum(max((v[i] - w[i]) * x for x in gaps[i]) for i in inds)
        assert low <= high + 1e-14
    else:
        c = s = l = h = low = high = None
    y.update(postCommon=c, postSplit=s, postLo=l, postHi=h, shiftLo=low, shiftHi=high)
    return y


def panels(data, checks):
    out = []
    for rangeName, ids in [("primitive", list(range(8, 40))), ("all", list(range(48)))]:
        fam = {i: data[i]["family"] for i in ids}
        groups = sorted(set(fam.values()))
        assert all(sum(g == f for f in fam.values()) == 8 for g in groups)
        gaps = {i: (float(data[i]["gaplo"]), float(data[i]["gaphi"])) for i in ids}
        assert all(
            0 <= l <= h + 1e-14 and math.isfinite(l + h) for l, h in gaps.values()
        )
        for task, check in checks.items():
            passed = {i: bool(check(data[i])) for i in ids}
            selected = [i for i in ids if passed[i]]

            def run(
                label,
                subset,
                w,
                flags=passed,
                gaps=gaps,
                task=task,
                rangeName=rangeName,
            ):
                r = weighted(subset, w, flags, gaps)
                if all("gap_check" in data[i] for i in subset):
                    pts = {i: (data[i]["gap_check"],) * 2 for i in subset}
                    exact = weighted(subset, w, flags, pts)
                    shift = exact["shiftLo"]
                    if shift is not None:
                        assert r["shiftLo"] - 1e-8 <= shift <= r["shiftHi"] + 1e-8
                    r.update(shiftCheck=shift)
                out.append(dict(panel=rangeName, task=task, prior=label, **r))
                return r

            main = run("equal", ids, {i: 1 for i in ids})
            sens = [main]
            good = []
            for g in groups:
                s = [i for i in ids if fam[i] == g]
                if any(passed[i] for i in s):
                    good.append(g)
                run("only_" + g, s, {i: 1 for i in s})
                sens.append(
                    run(
                        "half_" + g,
                        ids,
                        {i: len(groups) - 1 if fam[i] == g else 1 for i in ids},
                    )
                )
                keep = [i for i in ids if fam[i] != g]
                sens.append(run("omit_" + g, keep, {i: 1 for i in keep}))
            if good:
                keep = [i for i in ids if fam[i] in good]
                size = Counter(fam[i] for i in selected)
                adj = run(
                    "matched",
                    keep,
                    {i: 1 for i in keep},
                    {i: int(passed[i]) / size[fam[i]] for i in keep},
                )
                # Matched standardization uses family-normalized weights, not a new selection rate.
                out[-1]["selectedMass"] = None
            else:
                adj = {"shiftLo": None, "shiftHi": None}
            sign = (
                "empty"
                if any(x["shiftLo"] is None for x in sens)
                else "negative"
                if all(x["shiftHi"] < -1e-12 for x in sens)
                else "positive"
                if all(x["shiftLo"] > 1e-12 for x in sens)
                else "not robust"
            )
            print(
                rangeName,
                task,
                "selected",
                len(selected),
                "common",
                fmt(main["priorCommon"]),
                fmt(main["postCommon"]),
                "split",
                fmt(main["priorSplit"]),
                fmt(main["postSplit"]),
                "shift",
                fmt(main["shiftLo"]),
                fmt(main["shiftHi"]),
                sign,
                "matched",
                good,
                fmt(adj["shiftLo"]),
                fmt(adj["shiftHi"]),
            )
            print("IDs", selected, "split", [i for i in selected if gaps[i][0] >= 0.05])
    write("selection.csv", out)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def complete(p, accept=lambda row: True):
    rows = {}
    if p.exists():
        for r in read(p):
            if not accept(r):
                continue
            i = int(r["id"])
            assert i not in rows and i in range(48)
            rows[i] = r
    if len(rows) != 48:
        print(p.relative_to(root), "pending", len(rows), "/48")
        return {}
    return rows


def success(r):
    return r["order"] >= 0.95 and r["graph"] >= 0.95 and r["classok"] == 1


def joined():
    print("R1093/94, shared native medium")
    a, b = xor / "media.npz", obs / "media.npz"
    inputs.update([a, b])
    assert (
        digest(a)
        == digest(b)
        == "c6568fe59f01c63c7fcd495eb0a7e8abb09dd8c7a10ae60fc4ffb6f7a58bd6e1"
    )
    data = complete(xor / "speed.csv")
    assert data
    exact = complete(xor / "exact.csv")
    if exact:
        for i, r in exact.items():
            a = float(r["gap"])
            assert float(data[i]["gaplo"]) - 1e-8 <= a <= float(data[i]["gaphi"]) + 1e-8
            data[i]["gap_check"] = a
    x = complete(xor / "scores.csv")
    o = complete(
        obs / "scores.csv",
        lambda r: (
            r["law"] == "native"
            and float(r["noise"]) == 1e-7
            and int(r["channels"]) == 125
            and int(r["step"]) == 1
            and int(r["train"]) == 256
        ),
    )
    checks = {}
    if x:
        by_scene = read(xor / "scenarios.csv")
        assert len(by_scene) == 48 * 32
        for i, r in x.items():
            assert data[i]["family"] == r["family"]
            a = float(r["acc"])
            scenarios = {
                int(s["scene"]): float(s["acc"]) for s in by_scene if int(s["id"]) == i
            }
            assert set(scenarios) == set(range(24, 56))
            assert all(0 <= v <= 1 for v in scenarios.values())
            assert abs(mean(list(scenarios.values())) - a) < 1e-12
            data[i].update(acc=a, X=int(a >= 0.90))
            for metric in ["halfNoise", "lowNoise", "doubleNoise", "shared"]:
                data[i][metric] = float(r[metric])
                assert 0 <= data[i][metric] <= 1
        checks.update(
            X=lambda r: r["X"],
            X80=lambda r: r["acc"] >= 0.8,
            X95=lambda r: r["acc"] >= 0.95,
        )
    if o:
        for i, r in o.items():
            u = {k: float(r[k]) for k in ["order", "speed", "graph", "classok"]}
            assert all(0 <= v <= 1 for v in u.values()) and u["classok"] in (0.0, 1.0)
            u.update(O=int(success(u)), Oplus=int(success(u) and u["speed"] >= 0.95))
            assert r["family"] == data[i]["family"] and u["Oplus"] == int(r["pass"])
            data[i].update(u)
        checks.update(O=lambda r: r["O"], Oplus=lambda r: r["Oplus"])
    if x and o:
        for r in data.values():
            r.update(XO=r["X"] * r["O"])
        checks.update(
            XO=lambda r: r["XO"],
            XOplus=lambda r: r["X"] * r["Oplus"],
            X80O=lambda r: r["O"] and r["acc"] >= 0.8,
            X95O=lambda r: r["O"] and r["acc"] >= 0.95,
        )
    if x:
        # Exploratory joint sensitivities with the alternate R1093 readouts.
        for metric in ["halfNoise", "lowNoise", "doubleNoise", "shared"]:
            checks[metric] = lambda r, key=metric: r[key] >= 0.9
            if o:
                checks[metric + "O"] = lambda r, key=metric: r[key] >= 0.9 and r["O"]
    if o and (obs / "controls.csv").exists():
        # Exploratory access constraints. No law substitution or speed information.
        for name, settings in [
            ("sparseTime", (1e-7, 4, 125, 256)),
            ("fewTrials", (1e-7, 1, 125, 32)),
            ("fewChannels", (1e-7, 1, 32, 256)),
            ("observerNoise", (1e-5, 1, 125, 256)),
        ]:
            subset = complete(
                obs / "controls.csv",
                lambda r, settings=settings: (
                    r["law"] == "native"
                    and tuple(
                        float(r[k]) for k in ("noise", "step", "channels", "train")
                    )
                    == settings
                ),
            )
            if not subset:
                continue
            for i, r in subset.items():
                assert data[i]["family"] == r["family"]
                data[i][name] = int(
                    success({k: float(r[k]) for k in ["graph", "classok", "order"]})
                )
            checks[name] = lambda r, key=name: r[key]
            if x:
                checks[name + "Half"] = lambda r, key=name: (
                    r[key] and r["halfNoise"] >= 0.9
                )
    if checks:
        write("joined.csv", [data[i] for i in range(48)])
        panels(data, checks)


def fine_memory():
    p = mem / "fine/scores.csv"
    if not p.exists():
        print("fine memory pending")
        return
    rows = read(p) + read(mem / "final/scores.csv")
    assert all(
        math.isfinite(float(row[x]))
        for row in rows
        for x in ["median_j", "p05_j", "median_intensity", "E0", "Etot"]
    )
    d1 = [
        row
        for row in rows
        if row["d"] == "1" and row["floor"] == "fixed" and row["window"] == "30000"
    ]
    assert len(d1) == 2
    print("Large-domain d1 late counts", [int(row["correct"]) for row in d1])
    selected = [
        r
        for r in rows
        if r["window"] == "30000" and r["floor"] == "fixed" and r["d"] != "1"
    ]
    for mode in ["peak", "rms", "narrow"]:
        counts = []
        for d in range(2, 6):
            pair = [r for r in selected if r["mode"] == mode and int(r["d"]) == d]
            if len(pair) != 2:
                counts.append(None)
                continue
            assert {r["b"] for r in pair} == {"-1", "1"}
            counts.append(
                int(
                    all(
                        int(r["write"])
                        and int(r["correct"]) >= 96
                        and not int(r["opposite"])
                        for r in pair
                    )
                )
            )
        print("Follow-up h=.5, dt=.05, R3200 memory in d2–5", mode, counts)


if __name__ == "__main__":
    for name in [
        "dimensions.csv",
        "clock.csv",
        "clock_inputs.csv",
        "joined.csv",
        "selection.csv",
    ]:
        file = base / name
        if file.exists():
            file.unlink()
    dimensions()
    fine_memory()
    clocks()
    joined()
    with (base / "inputs.sha256").open("w") as f:
        for p in sorted(inputs):
            reference = (
                p.name if p.parent == base else "../../" + str(p.relative_to(root))
            )
            print(digest(p), " " + reference, file=f)
