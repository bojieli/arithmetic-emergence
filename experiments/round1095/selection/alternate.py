"""Repeat native observer on the R1093 alternating media."""

import csv
import subprocess
import sys

import numpy as np

from selection import base, obs, success, write, xor

sys.path.insert(0, str(obs))
from decode import infer


def reference(d, g, coef, off):
    # Independent calculation on the entire line, including wraparound.
    i = np.arange(4000)
    x = np.zeros((4000, 125))
    v = x.copy()
    for p in coef.transpose(1, 0, 2):
        a = i[:, None] * (2 * np.pi / 4000) * p[None, :, 0]
        s, c = np.sin(a), np.cos(a)
        x += c * p[:, 1] + s * p[:, 2]
        v += c * p[:, 3] + s * p[:, 4]
    out = []
    right = d[i % 2]
    for j in range(34):
        if j >= 31:
            out.append(x[1999 + off : 2002 + off].copy())
        if j == 33:
            break
        f = x * (2 + x)
        force = (4 * f - sum(f[:, k] for k in g.T)) * (1 + x) / 16
        flux = right * (np.roll(x, -1, 0) - x)
        acc = (flux - np.roll(flux, 1, 0)) * 2500 - force
        x, v = (x + 0.01 * v + 0.00005 * acc if not j else 2 * x - v + 0.0001 * acc), x
    return np.stack(out)


def run(d, g, i):
    rng = np.random.default_rng(1094000 + i)
    off = int(rng.integers(2))
    raw = subprocess.check_output(
        [sys.argv[1], str(109400 + i), str(off), "320"],
        input=g.astype("i").tobytes() + d.astype("d").tobytes(),
    )
    vals = np.frombuffer(raw, "d")
    coef = vals[:3750].reshape(125, 6, 5)
    x = vals[3750:].reshape(320, 3, 3, 125)
    assert np.max(abs(x)) < 4
    audit = float(np.max(abs(x[0] - reference(d, g, coef, off))))
    assert audit < 1e-11, audit
    p = rng.permutation(125)
    target = np.argsort(p)[g[p]]
    speed = np.sqrt(d[off, p])
    z = x[:, :, :, p]
    rng = np.random.default_rng(1900000 + i)
    sh = rng.random((320, 3)).argsort(1)
    truth = np.where(sh == 1)[1]
    noisy = z[np.arange(320)[:, None], sh]
    noisy += rng.uniform(-1e-7, 1e-7, noisy.shape)
    mid, lin, graph, vel, res, loss = infer(noisy, 0.01)
    u = {
        "id": i,
        "offset": off,
        "audit": audit,
        "order": np.mean(truth[256:] == mid[256:]),
        "graph": np.mean(np.all(np.sort(graph) == np.sort(target), axis=1)),
        "classok": int(lin == 0),
        "speed": np.mean(abs(vel / speed - 1) < 0.01),
        "nrmse": res,
    }
    u.update(O=int(success(u)), Oplus=int(success(u) and u["speed"] >= 0.95))
    return u


def load(p):
    with p.open() as f:
        rows = list(csv.DictReader(f))
    a = {int(r["id"]): r for r in rows}
    assert len(rows) == len(a) and set(a) == set(range(48, 80))
    return a


def join():
    a = load(base / "alternate_observer.csv")
    x = load(xor / "altscores.csv")
    g = load(xor / "altspeed.csv")
    for i, r in a.items():
        assert float(g[i]["gaplo"]) >= 0.05
        gate = int(min(float(x[i]["acc"]), float(x[i]["old"])) >= 0.9)
        assert gate == int(x[i]["gate"])
        r.update(
            gaplo=g[i]["gaplo"],
            gaphi=g[i]["gaphi"],
            fresh=x[i]["acc"],
            old=x[i]["old"],
            gate=gate,
            joint=int(r["O"]) * gate,
        )
    write("alternate_joint.csv", list(a.values()))
    print("max discrepancy", max(float(r["audit"]) for r in a.values()))
    for k in ["O", "Oplus", "gate", "joint"]:
        z = [i for i in a if int(a[i][k])]
        print(k, len(z), z)


if __name__ == "__main__":
    if sys.argv[1] != "join":
        alt = np.load(xor / "alt.npz")
        assert np.array_equal(alt["ids"], np.load(obs / "media.npz")["ids"])
        out = []
        for i, d in enumerate(alt["media"].reshape(32, 2, 125)):
            out.append(run(d, alt["ids"], 48 + i))
            print(out[-1], flush=True)
        write("alternate_observer.csv", out)
    join()
