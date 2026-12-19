"""R1095 per-medium paired observer and XOR checks. Run after replay.sh."""

from csv import DictReader

from draw import BG, N, R, T, box, dot, gray, here, line, save, soft, start, text

data = here.parents[2] / "round1095" / "selection" / "joined.csv"
with data.open() as f:
    rows = sorted(
        (r for r in DictReader(f) if 8 <= int(r["id"]) < 40), key=lambda r: int(r["id"])
    )
assert [int(r["id"]) for r in rows] == list(range(8, 40))
assert all(int(r["O"]) == int(r["Oplus"]) == 1 for r in rows)
assert all((float(r["acc"]) >= 0.90) == bool(int(r["X"])) for r in rows)
assert all(not int(r["XO"]) for r in rows)

start(1180, "Must wave speeds agree?", "Two tests on the same 32 simulated media")
box(44, 198, 980, 346, soft)
text(512, 240, "32 of 32 passed local inference", 41, T)
text(512, 299, "Find the middle frame, internal links and force law.", 34, N, "normal")
text(44, 403, "Which also reached 90% accuracy on XOR?", 41, N, "bold", "lm")
text(44, 464, "One dot per medium", 34, gray, "normal", "lm")
for x, yes, label in [(502, True, "Pass"), (729, False, "Fail")]:
    dot(x, 464, 15, T if yes else gray)
    if not yes:
        dot(x, 464, 11, BG)
    text(x + 31, 464, label, 34, gray, "normal", "lm")
line(44, 512, 980, 512)
text(48, 562, "Wave speed gap", 36, N, "bold", "lm")
for x, label in [(512, "Full noise"), (830, "Half noise")]:
    text(x, 562, label, 36)
totals = [0, 0]
for j, (family, group) in enumerate(
    [
        ("balanced", "Balanced"),
        ("unbiased", "Unbiased"),
        ("slab", "Slab"),
        ("cycle", "Short cycles"),
    ]
):
    y = 653 + j * 104
    g = [r for r in rows if r["family"] == family]
    assert len(g) == 8
    # Round gap bounds outwards so the labels remain true of all IDs.
    l = min(float(r["gaplo"]) for r in g) * 100
    u = max(float(r["gaphi"]) for r in g) * 100
    if j == 0:
        assert u < 1
        label = "Below 1%"
    elif j == 3:
        assert 10 < l < u < 14
        label = "10–14%"
    else:
        assert 2 < l < u < 5
        label = "2–5%"
    text(48, y - 20, label, 37, N, "bold", "lm")
    text(48, y + 21, group, 31, gray, "normal", "lm")
    for k, (x, col) in enumerate([(512, "acc"), (830, "halfNoise")]):
        for t, r in enumerate(g):
            passed = float(r[col]) >= 0.9 and bool(int(r["O"]))
            totals[k] += int(passed)
            xx = x + (t - 3.5) * 37
            dot(xx, y, 15, T if passed else gray)
            if not passed:
                dot(xx, y, 11, BG)
    line(44, y + 53, 980, y + 53)
assert totals == [0, 13]
text(48, 1060, "Both tests", 37, N, "bold", "lm")
for x, n in zip([512, 830], totals):
    text(x, 1060, f"{n} of 32", 42, T if n else R)
text(
    512, 1132, "The XOR detector was refitted at each noise level.", 35, gray, "normal"
)
save("observer")
