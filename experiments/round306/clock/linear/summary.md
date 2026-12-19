# Why the measured delay changes under mesh refinement

For smooth boosted packets, a large part of the finite-lattice error comes from the chosen acoustic coefficient. Finite-volume errors still affect the measurement after correcting that coefficient.

The unmodified long-hop weight J=1+κ−k holds the all-axis alternating symbol fixed, with k=κ/d². It also reduces the neutral long-wave squared speed by the fraction 24κ/[25(1+κ)d²]. The shift is about 1.04%, .461% and .259% at d=4,6,8. A constant correction J=1+κ−k/25 restores the neutral long-wave coefficient but changes the spectral maximum. R340 adds a momentum-dependent correction instead, preserving the bound. See acoustic.md and tapered.md for the intervention and proof. The tests use linear propagation, a prescribed canonical scale, a positive-frequency preparation and the centered local receiver. The detector receives the laboratory axis and stationary series. The labels are used only to make the preparations and to summarize the output.

## Paired comparisons

Use the six velocities .125, .20, −.20, .275, .35 and .425 in each of four (d,L) pairs (4,36), (6,36), (6,26) and (8,26). The three physical spacings and two periods are not a full factorial design. Each moving launch has a stationary counterpart with the same law. Absolute error here means |R−1| in the ratio of measured delay to the proper-time prediction for that observer. Each label contributes 99 noninitial durations.

| Free comparison | Boost mean absolute error | Relative passes / 2376 |
|---|---:|---:|
| A. Original lattice | .011863 | 1793 |
| B. Constant correction | .007166 | 1818 |
| C. Continuum torus | .005386 | 1834 |
| D. Continuum torus, original finite-d acoustic speed | .008988 | 1823 |
| E. Original lattice, acoustic-speed receiver | .006706 | 1822 |
| F. R340 frequency-dependent correction | .007167 | 1818 |

The difference R_A−R_B is positive, .001681–.010580 for boosts. It exceeds R_B−R_C on all 24 boost labels. Consequently its share (R_A−R_B)/(R_A−R_C) ranges from 57.28% to 81.53%. This is the signed share of the **same-volume lattice versus continuum discrepancy**. The speed-only surrogate R_D−R_C predicts R_A−R_B within .000142. It is therefore a quantitatively useful explanation in these trials, though a full symbol change is not a pure sound-speed adjustment. The launch branch, clock and inferred line all respond.

For 7/24 boosts the continuum torus residual |R_C−1| already exceeds the constant correction |R_A−R_B|. Two labels even have |R_A−1| smaller than the size of the correction because different errors partially cancel. In the held-out .125 case at d6 L36, for example, R_A=1.000331 gives only 57/99 successful durations while R_C=.993170 gives 59. A precise terminal ratio alone is weak evidence for the clock law.

In the boosted comparisons, R340 differs from the constant correction by at most 9.45×10⁻⁶ in R, falling below 4.2×10⁻⁸ at d8 L26. The maximum for translations is 2.35×10⁻⁶. No endpoint decision or count of relative checks changes between these two versions. Every variant passes all 24 boosted terminal timing tests and rejects all 24 translated terminal tests. Feedback, nonlinear stability, confinement and energy transport are outside this CPU test.

## Replay

Use the portable directory to recompute the six comparisons with Python, a LAPACK library and a C++17 compiler. Its archive includes both spectral codes and a reference checksum. The enclosing study also compares the original free predictions to independently propagated nonlinear observations. Recompute that distinct forecast with `python3 recheck.py` and `python3 validate.py` in this directory after assembling the full R306 observation records. The original forecast hashes cover file names and settings as of the forecast time, including which cases were known.
