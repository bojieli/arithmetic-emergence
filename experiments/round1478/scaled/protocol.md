# Correction to the detector amplitude normalization

R1477 used W=20 at radius 10. R1434 coupling.cu actually sets scale=√(B/.95) and G/r=.0512 exp(−r²/(2 W² scale²)). The unscaled profile caused a systematic underestimate. The original R1477 predictions and files are retained. Use the R1434 low-noise estimate of B from the same 1200 prefix. Multiply the R1477 estimate by exp[.125(.95/B−1)]. This factor follows from the launch equation, without fitting an amplitude multiplier. Never use true B, amplitude or later samples in the estimator. Missing or nonpositive estimates fail.

Apply the same comparison, thresholds and baselines as R1477. No rounding to tested strengths. Verify equality to direct division by the inferred profile and retain the original estimate and B for audit. This is a retrospective correction on the intermediate grid after inspecting the failed amplitude estimates. The predictions remain prospective on the two extrapolation grids.
