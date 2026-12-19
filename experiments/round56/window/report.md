# Intermediate writing radii improve late capture

A writer transfers the first internal harmonic of an independently calibrated moving pilot to a neutral carrier after time 60. The writing radius specifies the ball within which the writer changes the current and preceding field slices. Each test compares opposite signs on the carrier with the identical changes to an otherwise empty field. The sign reader gets the moving pilot's phase and the programmed phase rotation. This is controlled preparation of one bit.

The previous radius-four trial showed a temporary dip in concentration. A radius-eight preparation also moved on the blank background, making one early twofold control comparison impossible. The follow-up chose intermediate radii five and six after seeing those results. It fixed the directions, two phases and late observation times in protocol.md before running this sweep. The full model, measurement equations and earlier results are in ../write/report.md.

## Movement beyond the written region

Use periodic sides of 100, 30 and 100 physical units. Along W, X and the X–W diagonal, test zero phase and π/4 rotation for each intermediate radius. At each of +96, +108 and +120 the moving detector lay 31.83 to 40.58 units from the original writing center. The radius-five detector was disjoint from both the original write and the two stationary and reflected control apertures.

The internal contrast sums squared field and centered velocity differences between the two signs after removing the residue mean. Compare its fraction inside the moving detector and its absolute value to those of the same write on the blank. Every condition required correct signs in the moving detector with signed projection above .25, moving share at least .5, absolute local contrast at least .25 times initial total and more than twice that in the blank, and moving share greater than twice each spatial control and the corresponding blank fraction.

| Writing radius | Late cases passing | Minimum moving share | Maximum blank share | Minimum local contrast / blank | Minimum sign margin |
|---|---:|---:|---:|---:|---:|
| 5 | 6/6 | 71.12% | 2.11% | 62.48 | .634 |
| 6 | 6/6 | 78.60% | 1.43% | 97.72 | .694 |
| 8, original phase only | 3/3 | 83.88% | 1.81% | 85.46 | .939 |

At radius five, the moving ball held between 1.22 and 1.46 times the initial whole-grid contrast. This nonconserved diagnostic can grow as the packet evolves. For example, when traveling along W at zero phase, the two initial totals were 0.6028 on the carrier and 0.6120 on blank. At +120 the moving ball held 0.7365 and 0.00259 respectively. The neutral component contributed at most 0.043% of total sign contrast in the late radius-five samples. Different writing radii change the initial contrast. The matched comparisons are within a fixed radius, phase and direction.

## Earlier checks and time sampling

Of the readings every 12 time units after the moving detector cleared the written region and other apertures, radius five passed 48/48 and radius six passed 44/48. All four radius-six failures occurred at +36 in X and diagonal motion. The fraction ratio against blank was between 1.917 and 1.990 despite absolute local ratios above 3.29. Radius eight passed 21/21 eligible readings. Its +36 measurement overlaps the original support and is excluded by the new separation rule. The previous radius-eight failure at that time remains in the original report.

These deterministic observations reuse the same bits and are spaced 12 time units apart. The full 48/48 result motivated a denser replay in ../../round57/radius5. Denser observations can reveal failures between these checks. The writer and matched reference are essential parts of the procedure. This experiment does not demonstrate that a product computed from the earlier impulse pair gets stored by itself.

## Reproduction

Run the following in this directory against the recorded histories. The input format and script functions are shared with ../write. Extended case numbers 0–4 correspond to R5 phase zero, R5 phase π/4, R6 phase zero, R6 phase π/4 and R8 phase zero.

    shasum -a 256 -c protocol.sha256
    python3 run.py
    python3 compare.py

Results are in results.json and matched.json with summary table matched.md. For fresh histories run python3 launch.py first on authorized cloudml GPU 0 with CUDA 13.1.
