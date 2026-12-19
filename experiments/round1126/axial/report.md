# R1126 · Axial clock at half the limiting speed

**The largest inverse age error is 35.58 ppm. All 11,744,281 eligible intervals pass both the predicted 150 ppm bound and the 500 ppm criterion.** The lab phase-slope difference is +163.93 ppm. Evaluating the rest phase at corresponding ages reduces the difference to +7.03 ppm.

## Preparation and forecasts

Use the R1123 cylindrical solver with endcaps moved from ±6000 to ±7000. With h=1, dt=.05 and v=.5, set γ=1/√.75, carrier k=γmv, temporal phase rate γm and longitudinal width 70/γ, preserving the rest peak. Include advection of the contracted envelope. [R1115](../../round1115/cauchy/report.md) shows why this prescription differs from a tilted interacting history. The [protocol](protocol.md) specifies continuum travel bounds for this experiment and its R1123 reference. Gaussian tails and lattice propagation preclude a strict finite-domain identity.

The detector follows ρ=10, z=.5t. Fit phase on t=2000–8000. Lab compares to the same time range at rest with the expected factor 1/γ removed. Matched compares to the reference interpolated at t/γ. Inverse maps each measured phase to equivalent rest age by monotone cubic interpolation. Worst errors use all integer endpoint pairs spanning at least the stated nominal proper interval, with no trimming. The overlapping intervals describe deterministic solutions.

| Metric, ppm | [Secondary forecast](transfer.md) | R1123 reference (`reference.log`) | Difference |
|---|---:|---:|---:|
| Lab slope | +162.17 | +163.93 | +1.76 |
| Matched slope | +5.27 | +7.03 | +1.76 |
| Whole inverse | +2.83 | +4.93 | +2.10 |
| Worst ≥1000 | 46.19 | 35.58 | −10.61 |
| Worst ≥3000 | 15.20 | 14.39 | −.81 |

The secondary forecast used the prior .3 axial record, free dispersion, v² scaling of the residual at equal proper ages and R1116 rest. It was frozen during integration before retrieval. All four tests with assigned tolerances pass. The predicted critical interval 5845–7335 gives +35.40 ppm. The actual maximum occurs at 5845–7379. Maximum forecast error over individual windows is 14.06 ppm. The forecast phase divided by m misses by .0361 RMS over the evaluation window. The measured maximum absolute age difference from t/γ is .0591 over 0–8000. The coincidence of critical starting times could partly reflect the shared reference.

## Field and detector checks

The moving late E100 fraction is .82346 versus .82477 at rest. Both pass all 21 currents. The minimum late fundamental magnitude in motion is 1.295 times launch. Its fast proper-rate band RMS at 1.5m–2.5m is .00154 ppm against 657.93 at rest. Suppression of this beat is a launch effect in this family, as seen in [R1117](../../round1117/tilt/report.md). It coexists with accurate long-interval timing.

The [retarded calculation](scalar.py) repeats the R1115 integral with upper radius increased to 800. It predicts a minimum −.00089775 at t=51, then +.00055464 at t=136. The measurement gives −.00089724 and +.00054970 at the same times. Relative RMS error over 0–400 is .973%, below 10%. Quadrupling radial resolution and doubling angular nodes changes the prediction by less than 8×10⁻¹⁰. Late scalar RMS difference from equal-age rest is .000417 and fundamental relative RMS difference is .0255. An early source calculation cannot determine the whole nonlinear response.

The detector sensitivity (`track.log`) estimates speeds .500614, .500214 and .500571 using intensity centroid, intensity peak and energy centroid. Changing only the Lorentz factor to the intensity speed gives +573.76 ppm lab. Moving the detector without changing the speed gives −246.90 ppm. Changing both gives +162.76 ppm. Phase and velocity must describe the same path. With centered quadratic velocity smoothing over 201, 501 and 1001 reads and proper-time integration of both measured paths, matched slopes are +5.69, +5.38 and +4.27 ppm and worst inverse errors 19.38, 24.24 and 48.17 ppm. These are offline sensitivities. Centering uses future samples and the search aperture follows a supplied trajectory.

## Verification and replay

Remote audit (`remote.log`) agrees with nominal interpolation within 2.8×10⁻¹⁷ and E100 within 8.4×10⁻¹⁴. A second inverse search via pairwise phase accumulation and running extrema matches within 4.1×10⁻⁹ ppm. The R1116 reference (`score.log`) differs from R1123 by at most 2.51×10⁻¹⁵ in the shared nominal readings. Its effect on any eligible inverse interval is below 4×10⁻⁸ ppm. Run `sh replay.sh` here to check hashes and rescore. Reproduce the forecast with `python transfer.py` using NumPy and SciPy.

This is a single axisymmetric trajectory in a prescribed homogeneous five-field sector with known unit speed. The calculation probes a finite-width preparation under a fixed law. It does not recover that law, select the preparation dynamically, or demonstrate transfer beyond the measured range.
