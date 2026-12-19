# R1117 · A moving Gaussian from the evolving rest history

**A tilted Cauchy slice removes more than 99% of the early scalar discrepancy.** It also restores a fast phase oscillation that was almost absent after simply contracting the Gaussian. The worst long-interval errors at speeds .2 and .3 fall from 13.53 and 29.44 to 7.15 and 16.51 ppm. A small laboratory slope difference conceals large differences in the initial field and its oscillations.

## Preparation and checks

Use the [frozen protocol](protocol.md) and [R1115 rest table](../../round1115/cauchy/report.md) in the same isolated cylinder as [R1109](../../round1109/isolation/protocol.md) at .2 and [R1114](../../round1114/transfer/protocol.md) at .3. For each lab point on the initial slice take Z=γz, T=−vZ and R=√(ρ²+Z²). Evaluate the rest deviation u and velocity γ[u_T−v(Z/R)u_R] at that point. Include all five fields. The [reader](tilt.h) differentiates an eight-point interpolation per coordinate. The underlying rest evolution uses h=.5 dt=.025 RK4 through 182. Cylinder evolutions use h=1 dt=.1 to 8000, ρ_max=4800, axial boundaries ±5600 or ±6000 respectively, no damping, positive chirality. The observer follows ρ=10, z=vt. The axial control uses the same v, transverse width and peak amplitude and contracts the axial width to W/γ while adding carrier phase and advection. The exact continuum boost maps the observer to rest at age t/γ. The prescribed model and detector make this an imposed covariance test.

For the tilted prescription, independent volume integration (`continuum.log`) of the sampled fields with finite differences for spatial derivatives gives E=14.288651972 and 14.675948485. Errors in E/(γE₀) and P/(γvE₀) are below .0003 ppm at both quadrature resolutions. The lattice energy quadrature is substantially less accurate. Raw reduction checks (`remote.log`) using Neville interpolation and separate ring sums agree with the archived ten-channel readings within 5.61×10⁻¹⁶ and with E100 within 9.24×10⁻¹⁴. Both simulations reached 8000. All six compact files passed SHA-256 verification.

## Measured clocks

Use the [same phase receiver](score.py) as R1114, with each speed paired with its own isolated rest reference. The lab column is γ times the moving-to-rest phase slope ratio minus one over lab t=2000–8000. Matched compares to rest evaluated at nominal age. Inverse maps moving phase through monotone cubic interpolation of the rest record, then compares its increments with nominal proper intervals. Worst errors search all integer endpoint pairs separated by at least the stated proper duration. All rate entries are ppm.

| Speed, launch | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 | E100 fraction |
|---|---:|---:|---:|---:|---:|---:|
| .2 axial | +13.98 | +5.59 | +5.32 | 13.53 | 7.99 | .82851 |
| .2 tilted | +13.88 | +5.49 | +5.62 | 7.15 | 6.03 | .82847 |
| .3 axial | +47.86 | +13.38 | +14.27 | 29.44 | 18.13 | .82991 |
| .3 tilted | +47.65 | +13.16 | +13.60 | 16.51 | 14.27 | .82981 |

Full results (`latest.log`). Both tilted maxima are positive, at 4727–5755 and 4855–5911. The independent verification (`audit.log`) uses pairwise phase increments and running extrema on candidate residuals and reproduces each maximum within 10⁻⁷ ppm. All four records pass 21/21 late chirality checks. Timing and retention thresholds pass. The whole inverse error at .2 increases slightly.

At equal nominal age the RMS mean-field discrepancy from launch through 400 decreases from 55.951 to .275 millionths of vacuum at .2 and from 125.929 to .640 at .3. Late scalar RMS errors drop from 102.24 to 5.36 and 228.31 to 13.45 respectively. Late RMS phase discrepancies divided by m remain .0280 and .0655 time units.

## Fast phase and dispersion

A [second prediction](beat.md) was registered during the run before reading tilted field histories. On samples 2100–7899 the proper-frequency band 1.5m–2.5m of adjacent phase rate divided by m has RMS 551.47 ppm at rest. It is .00384 and .000077 ppm in the two axial controls and 694.39 and 692.78 ppm with the full tilt. Both spectral thresholds pass. In the carrier-only approximation a finite-width packet contains a backward branch that travels away from the moving observer. Boosting the full rest history carries both branches. The measured magnitude still differs from the discrete rest reference.

A [post-score calculation](dispersion.py) substitutes k=γvm and the fourth-order spatial symbol K²=4sin²(k/2)[1+sin²(k/2)/3] into the centered-step free frequency Ω(k)=2 asin(dt√(m²+K²)/2)/dt. The ratio γ[Ω(k)−vk]/Ω(0) minus one gives +6.11 and +14.78 ppm, within .62 and 1.63 ppm of the matched slopes. A free-wave estimate cannot account for nonlinear evolution or changing envelopes. A matched time-step study is needed. This isolated comparison gives no selection principle for the initial data, and assumes spatial symmetry, a homogeneous principal law and a supplied trajectory.

Run `sh replay.sh` here to reproduce the local checks using the archived controls, R1115 table and compact records. The original [GPU source](tilt.cu) and host-specific deployment scripts are included for provenance. The raw streams were reduced on the compute host and their hashes recorded. Replaying the scores needs only the compact files.
