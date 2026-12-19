import itertools
import math

from selection import success, weighted

ids = list(range(4))
w = [1, 2, 2, 3]
gaps = [(0.00, 0.01), (0.01, 0.04), (0.03, 0.06), (0.05, 0.08)]
for mask in itertools.product((0, 1), repeat=4):
    r = weighted(ids, dict(enumerate(w)), mask, gaps)
    assert r["priorCommon"] == 0.125 and r["priorSplit"] == 0.375
    if not any(mask):
        assert r["shiftLo"] == r["shiftHi"] == r["postCommon"] is None
        continue
    values = []
    for v in itertools.product(*gaps):

        def mu(m, v=v):
            return sum(w[i] * v[i] for i in ids if m[i]) / sum(
                w[i] for i in ids if m[i]
            )

        values.append(mu(mask) - mu([1] * len(ids)))
    for key, f in [("shiftLo", min), ("shiftHi", max)]:
        assert math.isclose(r[key], f(values), abs_tol=1e-14)
sample = {"order": 0.95, "graph": 0.95, "classok": 1, "speed": 0}
assert success(sample)
for k in ["graph", "order", "classok"]:
    assert not success(dict(sample, **{k: 0}))
print(
    "Checked all 16 selections × 16 gap corners and O threshold independence from speed."
)
r = weighted(ids, dict.fromkeys(ids, 1), [1, 0.5, 0.5, 0], gaps)
assert math.isclose(r["postCommon"], 0.5)
assert math.isclose(r["postLo"], 0.01)
