# R510 — Initial outgoing waves explain much of the phase dependence

At D220 change only the exterior of B at launch. Taper selected counter components of both field and velocity over physical radii 100–160. Preserve the counter mean. Read the left clock at t=900–1100 relative to its isolated reference, subtracting retarded scalar and measured-velocity terms as in R504. Entries are standard deviations in ppm of rest rate across five translations, followed by amplitudes of the first and second harmonics in translation index. These harmonics are distinct from temporal frequencies. Use h=2 dt=.1.

| Source B preparation | A spread | A first | A second | C spread | C first | C second |
|---|---:|---:|---:|---:|---:|---:|
| Original | 12.78 | 17.33 | 5.14 | 24.55 | 34.36 | 4.96 |
| Taper k=±1 | 4.43 | 3.52 | 5.19 | 3.81 | 2.15 | 4.94 |
| Taper k=±2 | 12.59 | 17.33 | 4.06 | 24.58 | 34.36 | 5.33 |
| Taper both | 3.82 | 3.52 | 4.09 | 4.05 | 2.15 | 5.31 |
| Taper k=±1 over 140–200 | 4.03 | 2.38 | 5.19 | 3.77 | 2.01 | 4.94 |

The k=±1 component carries B's outgoing second temporal harmonic. Its removal reduces the early maximum first translation coefficient in the relative complex carrier at A from 452 ppm to .0032 ppm and at C from 545 to .0018 ppm (t<150). Late first-harmonic amplitudes fall 80% and 94% respectively. The second harmonic in translation remains. The largest effect is sensitive to the initial radiation preparation. Each taper can send its own disturbances toward the clock. Neither this result nor R506 proves that unprepared objects will share exact timing.

Use sh collect.sh to recompute scores.txt on cloudml2. The solver and uncut data are linked from R504. Only the unmodified left clock is scored in this comparison. sep.py runs a separate test with strictly disjoint initial support of nonzero counter modes and new isolated reference clocks.

A's residual spread after k=±1 tapering is 4.426 ppm at h=2 dt=.05 and 4.434 at h=1.5 dt=.1. Untapered values are 13.978 and 12.770. The change survives both refinements. See scores.txt.

## Disjoint support of the initial counter fields

With both nonzero counter sectors tapered at r=70…100 for both clocks, phase information in the initial fields is separated by a gap of 20 at D=220. The neutral tails remain present. We measure the maximum fractional difference from the zero translation at the initial A center over five shifts. For D=220 and h=2,1.5,1 the 10⁻⁶ thresholds occur at t=146,140,133. For D=300 and h=2 this becomes t=252. The nominal continuum contact times from the support boundary are 120 and 200. At D220 the first floating-point differences at t=63–82 depend on the step. The pre-contact maximum is below 2×10⁻⁹. These are threshold tests, with no exact front speed established.

Using matching isolated tapered controls, at D220 h=2 dt=.1 the late left clock residual is +10.41±16.41 ppm and becomes +10.35±.86 when B is reversed. Spatial refinement to h=1 gives +10.28±16.42. At D300 the spread falls from 4.31 to .17 on reversal. Thus late phase dependence can develop even without any initial charged overlap. Cutting B's broad carrier at r=100 changes its later evolution. This is a different preparation from the radiation-only intervention. See separate.txt and checksep.sh. The point scalar prediction still uses the original neutral tail coefficient.

The cutoff scan in cuts.txt delays the 1 ppm first-harmonic threshold from t=5 without taper to 73, 257, 464, 643 and 838 as the taper start moves from 140 through 125, 100, 70 and 40. For the 70 case changing h from 2 to 1 retains the same t=643 threshold and changes the late spread from 3.936 to 3.937 ppm. These delayed responses depend on the initial field and detector threshold. R522 tests the signed exterior wave directly.
