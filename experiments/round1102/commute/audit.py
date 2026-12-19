"""Independent graph and partition checks on the product group."""

import itertools
from pathlib import Path

import numpy as np

from solve import H, S, word

Q = np.arange(125).reshape(25, 5)
X, Y = [np.roll(Q, -1, axis=k).ravel() for k in range(2)]
assert np.array_equal(X[Y], Y[X])
M = (
    4 * np.eye(125) - sum(np.eye(125)[p] for q in (X, Y) for p in (q, np.argsort(q)))
) / 8
f = np.linalg.eigvalsh(M)
q = np.arange(125)
x, y = np.divmod(q, 5)
theory = (2 - np.cos(2 * np.pi * x / 25) - np.cos(2 * np.pi * y / 5)) / 4
assert np.max(abs(f - np.sort(theory))) < 1e-13
print(
    "Lowest nonzero mass",
    np.sqrt(f[1]),
    "carrier degeneracy",
    sum(abs(f - theory[1]) < 1e-12),
)
print("Harmonic coefficient", H, "arithmetic", S.mean())


# Direct stack simulation. Match all actual periods in solve.py to this independent sequence.
def bit(m):
    return m.bit_count() % 2


p = 0
count = [0] * 125
seq = []
check = [[], []]
for j in range(50000):
    if p == 0 and count[p] % 4 == 0 and count[p]:
        check[1 - bit(count[p] // 4 - 1)].append(j)
    seq.append(p)
    k = count[p]
    count[p] += 1
    p = int((X if bit(k) else Y)[p])
for n in [500, 1000, 2000, 4000, 8000]:
    w, start = word(n)
    assert [5 * a + b for a, b in w] == seq[start : start + n]
    assert any(start in c and start + n in c for c in check)
    print("Matched actual walk segment", start, start + n)
for state, indices in enumerate(check):
    sections = {}
    for i, j in itertools.pairwise(indices):
        z = seq[i:j]
        assert np.array_equal(z, sections.setdefault(j - i, z))
        assert all(np.bincount(z) == (j - i) // 125)
    assert set(sections) == {500, 1000, 1500}
    suffix = 0
    while all(q[-1 - suffix] == sections[500][-1 - suffix] for q in sections.values()):
        suffix += 1
    cuts = np.loadtxt(
        Path("../../round1099/commute") / ("g0-cuts" + str(state)), max_rows=125
    )
    assert min(cuts[:, 1]) >= 0 and max(cuts[:, 1]) <= suffix
    print("Bit", state, "common suffix", suffix, "largest cut", int(max(cuts[:, 1])))
