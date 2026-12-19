# R1052 · Slowing the drive at fixed accumulated shift

**Longer exposure does not imply a constant time lag.** The independent R1039 calculation predicted lower corrected RMS on all four R1047 clocks, including a rise in the *raw* .414 error. It underestimated several corrected errors. A separate numerical-dispersion prediction explains much of the observed shift between integrator steps. The extended .414 model retains a low-frequency radial resonance even at width 11520. Static scaling alone misses this response.

## Held-out comparison

[Protocol](protocol.md). The primary solver uses R486 isolated profiles through four carrier harmonics, h=.5, radius 500, the R1039 outgoing sideband equations and complex frequency inversion. The forcing is a sin⁶ lobe of duration D, peak .0031655 × 360/D and signed integral ±.35611875. The estimate concerns the odd error, half the difference of the two signed histories. E is raw phase age less t + ∫b, H integrates the change in scalar-normalized k2 norm at matched isolated phase. The corrected error is E + .046H. Scores are RMS over the full active interval, in millionths of one simulation time unit. “Late” means the signed mean 209–289 after the end. No time shifts or gains were fitted.

The primary forecasts (`freeze.sha256`) preceded inspection of R1047 data or results. The old R1044 values were visible in scoring code. The forecast is stationary and translates the pulse to onset 380 for numerical evaluation. Consequently it cannot distinguish R1044 versus R1047 at the same width. Measured .414 corrected RMS changed from 78.08 to 61.33 at D=1440 merely by delaying the launch relative to isolation. This is larger than the measured benefit of doubling its width. An array length mismatch in the first comparison was fixed in paired.py by restricting differences to the common record. All forecast arrays stayed frozen.

| Profile | D | Raw predicted / odd measured | Corrected predicted / odd measured | Corrected late predicted / odd measured | Corrected even RMS |
|---|---:|---:|---:|---:|---:|
| W |1440|456.1 / 459.4|97.8 / 103.9|−62.3 / −51.0|0.94|
| W |2880|280.2 / 273.5|19.4 / 27.0|−14.2 / +2.2|0.42|
| M |1440|421.2 / 416.9|136.2 / 140.0|+140.9 / +167.3|1.43|
| M |2880|47.8 / 39.9|18.2 / 25.2|−9.2 / +15.1|0.50|
| P |1440|626.9 / 619.3|29.9 / 31.7|+14.2 / +49.2|8.43|
| P |2880|72.7 / 64.2|10.6 / 27.4|−21.9 / +7.8|8.44|
| .414 |1440|147.1 / 159.4|74.2 / 61.3|+96.4 / +108.1|0.22|
| .414 |2880|161.2 / 172.2|52.0 / 52.7|+85.3 / +103.0|0.09|

The even RMS is the RMS of the half sum. The pooled signed RMS is the quadrature sum of odd and even, e.g. 28.69 for P at D=2880. No even component is predicted by a linear solve. The RMS error of the predicted corrected *waveform* reaches 24.4 for P, even where scalar scores look close. Full comparison (`comparison.txt`).

## Separating numerical gain and dynamical response

For a constant change λ in the scalar background, the cubic continuum equation maps F to λF(λt,λr). At the center its phase age scales and p stays fixed. An infinitesimal affine background has a conformal extension. With v = ∂tF, S = F + r∂rF and B′=b, the variation Bv + bS + b′r²v/2 satisfies the linearized equation for b″=0. Thus a pulse leaves the nominal B shift through this order. Its duration or dwell time is a separate variable. A literal lag τ would give age error −τb at first derivative order. These symmetry terms do not give such a lag.

The discrete time integrator and the finite harmonic approximation need not obey these identities. For example the original P resolvent on the imaginary axis at Ω=i/128000 gives δp=.001676 and excess rate −.000130. At twice that frequency both decrease rather than growing as Ω². The tiny-frequency limit is ill conditioned in a pinned, radiating, discretely sampled profile. Extrapolating a constant physical residual from it would be unjustified.

As a diagnostic [subtract the symmetry response analytically](normalize.py). Put X=F−1, add the exact free-wave difference sinc(Ωr)−1 to the conformal variation for unit b=exp(−iΩt), and solve for the remaining field. With T the force derivative on F and e the scalar unit vector, the source for the residual equation before multiplying by r is

    Ω² [X + r∂rX + r²∂t²F] − iΩ³ r²v/2 − [sinc(Ωr)−1] T e.

This follows by applying the linearized equation, including the free wave operator on the added difference. The source vanishes to first order in Ω and the removed terms give exactly the nominal center clock change. The same outgoing approximation is used on the remainder. This explicitly imposes continuum identities on a truncated problem. Radiation tails, the omitted harmonics, the unforced transient, the finite outer boundary and the interpolation grid remain limitations. “Continuum” in extended.txt denotes this approximation without time discretization.

A second, independent effect comes from the leapfrog dispersion relation of one free carrier. Its numerical frequency is 2 asin(ω dt/2)/dt. The logarithmic derivative with respect to an instantaneous scalar rescaling of ω minus one is

    g = x / [sqrt(1−x²) asin(x)] − 1 ≈ (ω dt)²/12,   x=ω dt/2.

Add gB to the calculated age error. This predicts a width-independent late offset near 18–20 microtime at dt=.0625 and fixed area, even if every transient has passed. It is an approximation to the coupled equations. This secondary analysis was motivated by R1047 discrepancies. The step prediction (`step.sha256`) preceded inspection of the R1051 sign pairs.

| Profile | Predicted Δg ppm | Measured projection ppm | Corrected curve change RMS | RMS after removing ΔgB |
|---|---:|---:|---:|---:|
| W |−31.84|−29.52|6.91|0.55|
| M |−29.93|−26.28|6.15|0.86|
| P |−29.93|−36.28|8.58|1.94|
| .414 |−32.95|−32.50|7.61|0.12|

Step test (`step.txt`) uses the odd difference dt=.04 minus .0625 at width 2880. The projection coefficient ⟨Δerror,B⟩/⟨B,B⟩ is diagnostic only. No fitted coefficient is subtracted. Including both adjustments, the R1047 corrected waveform discrepancies at 1440 / 2880 become 1.97 / 2.16, 1.29 / 1.73, 12.61 / 12.38 and 6.08 / 5.58. The larger P error is consistent in scale with the independently reported [R1050 calibration sensitivity](../../round1050/interpolation/report.md). Agreement of a step difference is insufficient to establish continuum convergence.

## Longer-duration forecasts

All numbers here are model extrapolations. Within each cell the widths are 5760 / 11520. The last column gives signed corrected late mean. Responses use the extended .414 orbit approximation.

| Profile | Frozen corrected RMS | Symmetry-adjusted RMS | With dt=.0625 RMS | With dt=.0625 late |
|---|---:|---:|---:|---:|
| W |4.16 / 2.17|4.17 / 1.18|13.93 / 11.95|+17.22 / +17.74|
| M |5.74 / 5.42|4.37 / 1.05|14.14 / 12.33|+18.08 / +18.03|
| P |7.02 / 6.90|3.29 / 0.56|13.04 / 12.10|+21.50 / +18.05|
| .414 |29.64 / 13.30|29.66 / 13.28|40.08 / 16.03|+5.13 / +7.02|

The two step-free columns differ because of the imposed static and affine identities. The active RMS of gB alone is about 12 for these fixed-area lobes at dt=.0625. It cancels to first order in pairwise comparisons when the carriers match and vanishes after a zero-area drive. Forecasts below past waveform discrepancies should be treated as resolution estimates, especially on P.

## Slow limit of the .414 model

The real-axis scan (`pole.txt`) locates a zero of Re(1/δp) near Ω=.00068320, period about 9197. A large radial response there has excess-rate to Δp ratio about −.05169. This is a resonance of the truncated solver. Its linewidth and lifetime are not established. The normalized spectral weights (`weight.txt`) of the driving pulse at that frequency are .894, .634, .140 and .000009 at widths 5760, 11520, 23040 and 46080. Consequently even the 11520 drive excites it substantially. A fixed area and a large dwell time do not ensure a slow drive on that scale.

On the imaginary axis (`dc.txt`) at Ω=i/128000 the symmetry-adjusted coefficients for .414 are approximately −35995 for Δp/s² and 1668 for excess rate/s², s=−iΩ. Halving s from 1/64000 changes these values by less than .05%. If this localized response persists, E≈1668 b′ and H≈−35995 b′ after integration. The .046 term nearly cancels this leading derivative, leaving about 12 b′. At fixed area b′ scales as D⁻². This is conditional on a regular slow expansion. The W low-frequency coefficients vary sharply and change sign in the tested range, so no common asymptotic coefficient is inferred.

Long contours (`lag.txt`) for .414, with no numerical time-step gain, give the following illustration.

| D | Raw RMS | Corrected RMS | Raw late | Corrected late |
|---:|---:|---:|---:|---:|
|11520|91.86|13.28|−107.16|−12.84|
|23040|24.60|2.11|−7.69|−0.86|
|46080|2.711|0.0501|−0.0025|−0.00022|
|92160|0.620|0.0058|−0.00004|−0.00001|

Regressing E on −b and b′ as a diagnostic gives an apparent lag −.829 at 11520 with 91% relative RMS unexplained, and about 0.000002 at 92160 with 2% unexplained and derivative coefficient 1710. This supports a crossover within the model. Long-range forecasts rely on stationarity far beyond validation. The very small corrected values are particularly sensitive to the near cancellation. Repeating D=11520 with twice the contour period changed raw and corrected RMS by .028 and .003 microtime. This tests numerical inversion only.

## Lookup sensitivity and prospective records

To isolate interpolation effects use the archived R486 periodic orbit at the origin, synthesize exactly retimed samples F(t±B) at the original integer cadence, and deploy the same inverse phase lookup and feature integration. This synthetic clock has **zero physical error** relative to nominal age before interpolation. Its observed artifacts (`alias.txt`) for corrected P odd/even RMS are 12.30 / 8.49 at width 1440 and 12.29 / 8.49 at 2880. This accounts for the magnitude of the actual 8.43 / 8.44 even RMS. Adding the signed interpolation artifacts to the numerical-dispersion and symmetry model lowers P odd waveform discrepancies from 12.61 / 12.38 to 4.15 / 4.60. Even residuals are 2.75 / 2.61. For W, M and .414 the predicted odd lookup RMS is only .076, .742 and .001.

Prospective arrays (`future.sha256`) add this interpolation estimate to the forecasts for onset 380, without changing the primary R1061 prediction. They were frozen after learning of the R1061 protocol and before viewing any R1061 observations. Predicted corrected odd RMS at 5760 / 11520 is 13.93 / 11.95 W, 14.16 / 12.36 M, 17.93 / 17.26 P and 40.08 / 16.03 for .414. The files future_PROFILE_WIDTH.npz contain columns raw and corrected in microtime, indexed from t=0, for the odd and even parts. The even array predicts interpolation effects alone. Extrapolation of the periodic phase over long times can be inaccurate for a radiating and imperfectly prepared clock.

## Balanced lobes and dwell

R1053 places opposite consecutive sin⁶ lobes inside the same active duration, each with magnitude .35611875 in integrated drive. Total shift is zero. The constant gain term cancels after the second lobe. A finite response to each lobe persists. Primary narrow-pulse frequency truncation in extended.txt was inadequate, changing M corrected RMS by 204 at width 720 when reducing bins. Before inspecting balanced exposures, a separate higher-bandwidth calculation (`balance.sha256`) used the earlier R1039 6400 contour for 720 and 1440 and retained the symmetry-adjusted 12800 contour at 2880. The following are corrected odd active RMS, prediction / observation.

| Profile | 720 | 1440 | 2880 | Late odd at 2880 |
|---|---:|---:|---:|---:|
| W |566 / 563|262 / 261|130 / 128|+133 / +153|
| M |768 / 763|302 / 302|137 / 136|+30 / +34|
| P |472 / 475|155 / 156|60 / 63|−115 / −115|
| .414 |182 / 171|164 / 161|121 / 126|−67 / −66|

This comparison (`balance.txt`) supports dependence on the time course. For .414 the decline is slower and its corrected 2880 error remains above half its 720 value. Neither zero net area nor slow traversal alone guarantees small accumulated error. The model addresses specified center waveforms in spherical geometry. It does not infer the waiting time of a distant emitter, emission physics, a unique propagation delay, or time from event order alone.

## Replay

Run `sh replay.sh` in this folder with the R417 Python environment and the archived local inputs. It verifies the frozen hashes and repeats the comparisons. To recompute frequency tables use `sh replay.sh regenerate` in a copy of this folder. FFT damping products are 8.32, with the primary contour periods 12800 and 25600, 65 bins, secondary 49 bins. Long .414 diagnostics use periods 51200 and 204800 with 37 bins. Future checks (`checkfuture.txt`) predict six-pair pooled corrected RMS 22.98 at 5760. `validate.py` scores the forecast against R1061 when both signed histories are available.
