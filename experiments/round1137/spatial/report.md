# R1137 | Spatial refinement of the k1 axial clock

**At fixed dt=.05 halving the spacing changed every eligible interval error by less than .636 ppm.** The worst nominal inverse error moved from −17.710 to −17.612 ppm on the same endpoints. The independent free-wave model underestimated the spatial effect. Choice of detector had a much larger influence.

## Measurement

The [protocol](protocol.md) holds [R1123](../../round1123/timestep/report.md) fixed except for h. The [CUDA source](transfer.cu) changes only its host allocation limit from 7.6 to 24 decimal GB. Repeat the [isolated k1 Gaussian launch](../../round1114/transfer/methods.md) in a cylinder of radius 4800 and axial half-length 6000. The moving packet has contracted axial width 70√.91 and v=.3. At transverse radius 10 and z=vt, invert its unwrapped k1 phase on the measured rest phase with monotone cubic Hermite interpolation. Compare elapsed age with Δt√.91 over 12,263,628 integer pairs inside 2000…8000 of nominal proper duration ≥1000. Use the analogous 4,079,796 intervals for ≥3000.

All rates below are signed ppm. Lab and matched slopes compare regressions on the same lab interval and at corresponding proper ages, respectively. Whole means the inverse endpoint rate on 2000…8000. Peaks maximize magnitude. The [free prediction](prediction.md) adds the R1116 spectral discretization change to each measured coarse trajectory before calibration.

| Case | Lab | Matched | Whole | Peak ≥1000 | Peak ≥3000 |
|---|---:|---:|---:|---:|---:|
| R1123 h1 | 38.077 | 3.241 | 3.626 | −17.710 | 7.683 |
| Free transfer | 38.227 | 3.391 | 3.776 | −17.558 | 7.834 |
| R1137 h.5 | 38.405 | 3.567 | 3.947 | −17.612 | 8.087 |

Peak intervals remained 6399–7449 and 3710–6869. Largest signed spatial change was +.635 ppm at 5973–7022 against a predicted +.160 there. The maximum forecast error was .476 ppm. The slope changed by +.328 ppm. Both launches passed all 21 late current reads with median E100 fractions .82474 at rest and .82977 in motion. All primary targets passed. Results (`results.log`), forecast test (`forecast_replay.log`).

## Interpretation

* **Path dependence.** Replacing z=vt with the instantaneous k1 intensity centroid gave −206.34 ppm peak on h.5 against −205.68 on h1. Tracking the intensity maximum gave −865.28 against −864.55. These supplementary measurements change the path but retain the original nominal proper-time divisor. They show why nominal path agreement cannot establish autonomous trajectory recovery. The [first scoring pass](prescore.py) left a roundoff-sized initial phase offset for these extra paths. Inverse interpolation then rejected t=0. [Final scoring](score.py) subtracts each auxiliary initial phase as on the nominal path.
* **Independent rest solution.** Comparing the cylindrical clock with the [R1121 spherical quiet simulation](../../round1121/plateau/report.md) gives maximum phase discrepancies of 1.07×10⁻⁵ and 6.60×10⁻⁷ rad at h1 and h.5. The L² discrepancy has apparent order 4.02. Substituting that rest calibration changed eligible rates by at most .00868 and .000535 ppm. The moving clock has no corresponding spherical reduction. Check (`restcheck.log`).
* **Conditional joint estimate.** Combining [R1135](../../round1135/confirm/report.md) and R1123 with the measured spatial shift under additive dt² and h⁴ errors gives a whole residual +.427 ppm, matched slope +.212, and peak −19.651 at 6400–7449. Assuming h² gives +.513, +.299 and −19.625. The [mixed perturbation](joint.md) vanishes on all these observed grid pairs and shifts the conditional whole estimate between +.085 and +.770 for the two illustrative coefficients ±1. This range is not a bound. The subsequent [R1155 comparison](../../round1155/joint/report.md) tests the missing h=.5, dt=.025 combination with wider axial walls. Calculations (`joint.log`).

## Verification and replay

Cloudml3 devices 1 and 6 each had 143167 MiB free and /dev/shm had 877 GiB available. The [index check](check.py) gives 230433601 points, maximum signed field offset 1152168004 and 20893273768 explicit CUDA bytes. The trace uses 64-bit offsets. Both files contained exactly 914856416 bytes and the maximum time recorded was 8000. Independent launch reconstruction (`launch_check.log`) gave energy maps within 1.3×10⁻¹⁵ of peak and totals within 1.3×10⁻¹² relative. Raw verification (`audit.log`) gave absolute errors below 10⁻¹⁵ across all ten interpolated coefficients and 3.5×10⁻¹³ on the three energy apertures. Phase and Fourier checks (`validation.log`) passed. These numerical checks leave the original finite-domain and preparation assumptions in place.

Run `bash replay.sh` and `bash extras.sh` in this directory. Inputs are the compact records and the archived references (`references.sha256`). To reproduce the original simulation use plan (`plan`) columns three onward with [transfer.cu](transfer.cu) compiled as in [launch.sh](launch.sh) and write the binary output under each tag. Run reduce.py and centroid.py on the plan, then audit.py and launch_check.py alongside the binaries. Original deployment paths are unique to this run.
