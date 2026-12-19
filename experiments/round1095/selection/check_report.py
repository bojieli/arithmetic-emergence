"""Check the named outcomes used in the text and mobile figure."""

import csv
import re

from selection import base


def load(name):
    with (base / name).open() as f:
        return list(csv.DictReader(f))


rows = [r for r in load("joined.csv") if 8 <= int(r["id"]) < 40]
assert len(rows) == 32
for epsilon, name, expected in [
    (0.9, "acc", [0, 0, 0]),
    (0.8, "acc", [0, 0, 5]),
    (0.95, "acc", [0, 0, 0]),
    (0.9, "halfNoise", [5, 0, 8]),
    (0.9, "lowNoise", [8, 12, 8]),
]:
    valid = [r for r in rows if int(r["O"]) and float(r[name]) >= epsilon]
    small = sum(float(r["gaphi"]) <= 0.01 for r in valid)
    large = sum(float(r["gaplo"]) >= 0.05 for r in valid)
    assert [small, len(valid) - small - large, large] == expected
assert sum(int(r["fewTrials"]) for r in rows) == 6
assert sum(int(r["fewTrials"]) for r in rows if float(r["halfNoise"]) >= 0.9) == 5
assert sum(int(r["sparseTime"]) for r in rows) == 0

clock = [r for r in load("clock.csv") if r["omit"] == "all"]
assert len(clock) == 2
for r, counts in zip(clock, [[9, 10, 9, 8, 1], [9, 10, 9, 4, 0]]):
    assert [
        int(r[k])
        for k in [
            "selected",
            "usableAll",
            "usableLocalized",
            "passBoth",
            "passTimeOnly",
        ]
    ] == counts
pairs = {(r["case"], r["family"]): r for r in load("clock_inputs.csv")}
assert abs(float(pairs["D", "pure"]["ppm"]) - 734) < 0.5
assert abs(float(pairs["C", "weak"]["ppm"]) - 337) < 0.5
assert abs(float(pairs["D", "pure"]["age_ppm"]) - 89) < 0.5
assert all(int(r["loc_pass"]) == (r["case"] != "C") for r in pairs.values())
for p in re.findall(r"\]\(([^)]+)\)", (base / "report.md").read_text()):
    assert (base / p).exists(), p
print("Checked the linked report files, main score table, timing counts and examples.")
alt = load("alternate_joint.csv")
assert len(alt) == 32 and all(int(r["Oplus"]) for r in alt)
assert [int(r["id"]) for r in alt if int(r["joint"])] == [50, 55, 56, 57, 62, 67, 74]
assert [int(r["id"]) for r in load("alternate_omit.csv") if int(r["robust"])] == [
    55,
    67,
]
print("Checked exploratory observer and XOR results.")
