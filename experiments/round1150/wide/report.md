# R1150 | Do the same clock intervals fail on four grids?

**Yes. At nominal speed .5, 7,322 identical endpoint pairs exceed +500 ppm on every tested grid.** The jointly refined run gives a worst inverse clock error of +1385.53 ppm despite retaining 62.56% of launch energy in the late radius-100 measurement and passing every chirality check. Requiring longer intervals changes the verdict. The worst discrepancy over at least 3000 nominal proper units moves from 534.61 to 493.83 ppm on halving dt at h=.5. The latter result is too close to threshold for any continuum claim.

## What was measured?

Use [the protocol](protocol.md) for the second harmonic W70 pulse. The [solver](overtone.cu) and reductions are identical to [R1147](../../round1147/wide/report.md), with the time step halved. Both new runs use an undamped cylindrical domain of radius 4800 and axial extent ±7000, contracted axial launch at .5 or matched rest, and t=0…8000. The observer samples q₂ on ρ=10, z=vt. At h=.5 all integer-time samples land exactly on lattice sites. Convert moving phase to age by inverse monotone cubic interpolation of the corresponding rest phase. Compare elapsed ages with (j−i)√.75 for each integer pair in 2000…8000 with nominal proper duration ≥1000. The criterion requires every absolute error ≤500 ppm. Overlapping pairs share measurements.

## Four matched comparisons

| Key | h | dt | Worst ppm | Endpoint pair | RMS ppm | Failing pairs of 11,744,281 | Worst ppm for ≥3000 |
|---|---:|---:|---:|---|---:|---:|---:|
| 0 | 1 | .05 | 855.60 | 2393–3548 | 147.32 | 67,703 | 442.63 |
| 1 | 1 | .025 | 785.28 | 2394–3646 | 145.26 | 66,429 | 424.74 |
| 2 | .5 | .05 | 1503.78 | 2391–3600 | 151.04 | 88,406 | 534.61 |
| 3 | .5 | .025 | 1385.53 | 2392–3606 | 137.36 | 63,574 | 493.83 |

The first two keys use [R1132](../../round1132/speed/protocol.md) with the R1128 rest record, and [R1140](../../round1140/wide/report.md). Their stationary walls are ±6000. Substituting the ±6000 [R1138](../../round1138/spatial/protocol.md) rest reference into key 2 changed no inferred duration in this test. The short rows (`intervals.csv`) record this separate boundary check.

The aligned intervals (`aligned.csv`) show that each primary maximum still fails when evaluated at the same endpoints on every other grid. For 2394–3646, which starts and ends exactly on lattice sites on all grids, errors in key order are +841.46, +785.28, +1150.51 and +1111.41 ppm. An exploratory intersection analysis (`overlap.log`) counted 7,322 shared failures, all positive. In the mask table (`overlap.csv`) each bit marks failure above 500 ppm in magnitude, with key 0 the least significant bit. On key 3 the longest failure is 2918.51 nominal proper units over 2392–5762. A whole-window endpoint comparison gives +63.46 ppm, and a matched-age phase slope +70.30 ppm. The same-lab phase slope gives +1320.52 ppm. These estimators (`pairs.csv`) measure different effects of evolving frequency.

## How large is the numerical sensitivity?

For the same interval on each mesh, label its signed error e₀ through e₃ in key order. The mixed term is (e₃−e₂)−(e₁−e₀). The contrasts (`changes.csv`) use every primary endpoint pair. All entries below are ppm.

| Change | Maximum absolute signed change | RMS change | Difference of separate maxima |
|---|---:|---:|---:|
| Halve dt at h=1 | 135.97 | 12.44 | −70.33 |
| Halve dt at h=.5 | 215.07 | 21.12 | −118.25 |
| Halve h at dt=.05 | 784.16 | 113.33 | +648.17 |
| Halve h at dt=.025 | 746.96 | 109.66 | +600.25 |
| Halve both | 717.21 | 106.08 | +529.92 |
| Mixed term | 112.61 | 15.95 | −47.92 |

The largest mixed term occurs on 6063–7520. The maximizing interval moves, so the difference of separately maximized errors underestimates changes at particular endpoints. The size of these shifts precludes a precise estimate of the continuum extreme from the four grids alone.

Both new records (`trajectories.csv`) have increasing phase, minimum scored amplitudes above the .05 floor, 21 of 21 late chirality hits, and median E100 fractions of .59965 at rest and .62555 in motion. Their initial discrete energies (`check_launch.log`) agree with independent stencil sums within 2 × 10⁻¹² relative error. The results concern a prepared axially symmetric continuum model, fixed receiver path, one internal harmonic, one width, and finite time. They say nothing directly about alternative detector choices or an autonomous universal clock.

## Replay

Run `./replay.sh` here with the project Python environment. It compares solver and reduction files, checks the remote hashes (`returned.sha256`) of the compact records, recomputes the scores and enumerates all shared failures. The launch (`launch.log`) and monitor (`monitor.log`) show the preflight and completion of both jobs on cloudml2. Raw outputs were left in /dev/shm/r1150 for as long as the machine retains them.
