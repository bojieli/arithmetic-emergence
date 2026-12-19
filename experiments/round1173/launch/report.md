# Better phase precision can still give worse timing

At nominal speed .5 and grid spacing .5, fitting 135 phase samples per clock instead of four reduced the first-order sensitivity of the inferred velocity to bounded phase errors by a factor of 7.8. The estimated speed moved from .499678 to .499490, farther from the launch speed. The maximum error of the higher frequency clock increased from 492.28 to 505.78 ppm. The clocks still agreed with each other to 495.28 ppm. Agreement of two clocks and accuracy relative to the detector path are different tests.

The [initial prediction](protocol.md) required every individual and pair comparison to stay below 500 ppm after updating the speed at time 8. That prediction failed. We also predicted a failure if the detector waited until time 8 before moving. That prediction failed in the opposite direction. All four cases passed. A longer wait until 16 produced much larger discrepancies at speed .5. Changing when the observer leaves changes which part of each wave it samples.

| Speed | Spacing | Original four samples | Update at 8 | Wait until 8 | Wait until 16 |
|---|---:|---:|---:|---:|---:|
| 0.5 | 0.5 | 481.95 | 495.28 | 378.47 | 1172.82 |
| 0.3 | 0.5 | 169.57 | 176.57 | 130.39 | 130.20 |
| 0.5 | 0.6667 | 431.13 | 444.48 | 384.02 | 1131.62 |
| 0.3 | 0.6667 | 163.38 | 170.31 | 127.01 | 126.81 |

Table entries are peak pair discrepancies in ppm. These are alternate analyses of the R1169 trajectories, not new field evolutions. The controller fits a phase plane c+kx−ωt to samples within its backward signal cone, with an eight-unit spatial cap around its earlier position. It uses the mean of the two k/ω ratios. Speed sensitivity is the sum of absolute partial derivatives with respect to the selected phases at fixed sampling positions. This measures amplification of small bounded perturbations. It does not account for bias from a phase profile that is not a plane, or changing sample selection. No noise was injected. The measurements come from separate fields and assume a common coordinate system.

The data (`results.log`) give speed, spacing, measurement duration (0 for baseline), wait flag, inferred speed, sensitivity, sample count per signal, average of peak phase fit residuals, then individual L, W and pair peak errors in ppm. A failure of the archive coverage check is labeled unusable. Use the R408 Python environment to run `python run.py`. [Original detector](../../round1169/observer/report.md).
