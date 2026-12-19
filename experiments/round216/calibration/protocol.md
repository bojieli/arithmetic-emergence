# R216. Can an early counter measurement estimate the clock response?

## Scope

R214's four-update response detects a counter shift, but is it useful for predicting a clock? This test fixes a homogeneous calibration and applies it without refitting to three-dimensional data. Generate the same charged source as R200 and at physical time 56 remove its charged part on both slices. Evolve the projected neutral field for four more steps. Compare probes of this common history in the linear limit. Counter feedback begins quadratically in the new probe. The intervention prevents direct leakage of the original charged packet. This conditional experiment omits coexisting charged matter.

Run d=1,2,3, L=104 with N=520,1040,1560. Sample the filtered neutral S over patches centered at W=0,12,24,36 and x=y=0. At each distance use the five sites x=−2,...,2 on the detector line. The projected field for d=1,L=120 is a size control. Use the homogeneous static Φ=0,±.0001 controls. Physical sizes and smooth source widths are those of R200, but here there is no neutral sheet. The d=3 test is held out from the two coarser measurements.

## Observations

At one site add the two cosines as in R214. Use a direct five-component calculation of the linear pulse through update four, conditioning on the actual generated S. Compare the readout D to the independent ordered rectangle sum to absolute tolerance 10⁻²⁵ with high-precision arithmetic. Use no fit to D on generated fields.

In a uniform frozen profile let p=γb, b=S/√(1+S²), D₀=4√5 h⁸ K⁴. The two side weights divided by K are 1−1.6p and −.4p. Thus D/D₀=[(1−1.6p)²+(.4p)²]². Invert on the small root, and predict a relative transverse RMS clock shift √(1−2p)−1. For the observed RMS shift, independently sum the signed X and Y unit and fourth link weights at the launch site, average them across the four ticks with the soft-mode weights eₜ², divide by 4K and take a square root relative to unity. This statistic represents the diagonal of a transverse squared-frequency operator on a five-cell torus with each link counted separately. At finite spacing it is a defined local observable. It requires a known time step or independent calibration to interpret as a frequency. It does not establish autonomous elapsed time.

Test whether ≥80% of the 60 primary sites agree in sign and within 10% of the measured RMS response, reporting all failures. Estimate the independent additive RMS noise per counter, in units of launch amplitude, giving a ten-sigma detection of D−D₀. Treat D₀ as exact and compare with noisy calibration. Test independent Gaussian errors of 10⁻¹⁶,10⁻¹⁴ and 10⁻¹² per component, with 2000 draws at each site, seed 216. Predict loss of usefulness with refinement since D₀ scales as d⁻⁸. The shift itself may also vary with resolution.

## Independent clock comparison

For each distance impose the centered five-by-five S patch periodically on a transverse probe with no longitudinal variation. Initialize each lowest resting charged mode in the vacuum positive-frequency state and propagate four ticks in this varying field. Project back onto the vacuum positive-frequency amplitude, and compare its phase shift divided by the vacuum phase with the same evolution in the inferred constant p from the five-site mean D. Check each r and all five translated modes. Include the mean and spread. Predict the mean shift within 10% in ≥80% of the 12 primary patches for each r. A changing field, spatial averaging, harmonics and initialization can prevent equality. The patch boundary is a prescribed approximation. These phase readings are separate from direct three-dimensional packet trajectories.
