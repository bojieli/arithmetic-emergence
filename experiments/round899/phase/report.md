# Linear predictions for a source phase test

The R843 radial calculation evolves the isolated source and receiver nonlinearly and treats the receiver response to the incident field to first order. Cyclically permuting the source counter by 0 through 4 preserves the empty scalar and changes the phase of the other incident channels. The graph and stiffness permutation checks pass. These are prospective linearized M−W rates in ppm.

| Shift | 0–100 | 100–200 | 200–280 | 480–720 |
|---:|---:|---:|---:|---:|
| 0 | −10.922 | +2.049 | +30.009 | +34.800 |
| 1 | −10.282 | +5.708 | +28.529 | +32.695 |
| 2 | −12.108 | +4.553 | +27.059 | +34.579 |
| 3 | −9.794 | +2.770 | +30.906 | +33.639 |
| 4 | −11.713 | +6.823 | +26.078 | +33.296 |

The maximum absolute difference between the phase-averaged predicted age and the scalar-only prediction is .0703 microtime over the full history. The counter average projects onto the counter-invariant subspace, which can retain nonuniform label components. This is a numerical near-agreement. Predictions (`prediction.log`) and [nonlinear test](protocol.md).

## Nonlinear result

All eight shifted simulations finished. The 12 early changes relative to shift zero pass the frozen test. At R36 the RMS prediction error is 0.391 ppm and correlation is 0.99575. R28 and R42 give 0.406 and 0.385 ppm. The same scalar incident history permits measured second-window rates ranging from 1.94 to 5.98 ppm as source phase varies. These contrasts share a baseline and come from four shifts, so treating all twelve as independent replications would overstate the evidence. Scores (`latest.log`).

For a secondary check use the R902 isolated histories through 1080 for the phase derivative. This removes the endpoint bias without changing early slopes. The full one-way late predictions exceed measurements by 7.64–8.25 ppm across all five phases, mean 7.93 ppm. The scalar dipole response in R911 accounts for 7.06 ppm of this common error. Averaging shifts does not remove the late discrepancy. Extended calibration (`extended.log`).
