# R1203 | Two tilted nonlinear clocks on a compensated lattice

**The two indicated ages converge toward the same proper time when the moving data are taken from the actual nonlinear solution.** At h=1/32, the maximum differential rate over 45,753 intervals is .971 ppm. For two rigidly translated carriers of the same width, the differential rate reaches 2077 ppm. These are prepared, finite-time clocks. The test supplies the speed, nominal observation path and rest calibration.

## Launch

Use the one-dimensional [R1201 model](../../round1201/slow/report.md), five-cycle D=(shift−I)/√8, M=DᵀD, B=.95, c=√B, Ωh=.8. The slow continuum equation is Xₜₜ=B Xₓₓ−f(X), where f(X)=X⊙M(X²)/2. At rest, X−1 and Xₜ are A exp(−x²/(2W²)) times cos(2πkj/5) and mₖ sin(2πkj/5) on label j. Here W=12, A=.009208151015845567, and mₖ²=(2−2cos(2πk/5))/8. Use k=1 and k=2 separately.

At v=c/√5 and γ=√1.25, prepare two moving launches. The tilted data use the nonlinear continuum rest solution U at x′=γx, t′=−γvx/B=−x/(2c). Set X=U(x′,t′), Xₜ=γ(Uₜ′−vUₓ′). Negative rest times follow from label reflection, since reversing j reverses the original velocity. The transformation is exact for the continuum equation. Its numerical evaluation uses a larger rest box [−320,320], eighth-order spatial differences, RK4 at spacing .125 and step .0125, and eight-point interpolation of the space-time data. The resulting initial field and velocity at x=±160 are below 6×10⁻²⁴ in magnitude relative to vacuum. This suppresses the seam error in the periodic simulation.

The rigid control uses width W/γ, phase 2πkj/5+γvmₖx/B and velocity equal to the envelope times γmₖ times sine plus vγ²x/W² times displacement. This transformation would apply to a rest packet with an unchanging envelope and a single frequency. The actual initial Gaussian evolves and generates additional components, so the corresponding launch data away from x=0 are different.

## Measurements

On [−160,160), use g=GX, the forward physical gradient, F=D(g²)/2 and y=z+F. Set y=p=0 separately on every launch. Evolve the full R1201 dynamics for X, Xₜ, y and p by RK4 with dt=h/8. The code stores y in the array named z. The stress is Bg+g⊙Dᵀy and the site force remains nonlinear. Read the chosen harmonic every .125 at x=0 and x=vt by eight-point interpolation through T=60. Invert unwrapped positive phase on the rest clock with monotone piecewise cubic Hermite interpolation. For every pair of sampled times with Δτ=Δt/γ≥20, measure 10⁶(Δage/Δτ−1). Peak retains the sign at largest magnitude. Subtract the two age histories before taking the differential peak.

| h | Tilt k1 peak | Tilt k2 peak | Tilt k2−k1 peak | Rigid k1 peak | Rigid k2 peak | Rigid k2−k1 peak |
|---|---:|---:|---:|---:|---:|---:|
| 1/2 | −237.61 | −441.94 | −238.58 | −2091.96 | −995.27 | −2263.88 |
| 1/4 | −59.37 | −110.47 | −59.33 | −1947.69 | −687.13 | −2123.35 |
| 1/8 | −14.85 | −27.60 | −14.85 | −1911.79 | −610.42 | −2088.23 |
| 1/16 | −3.72 | −6.89 | −3.75 | −1902.82 | −591.26 | −2079.45 |
| 1/32 | −.948 | −1.740 | −.971 | −1900.58 | −586.47 | −2077.25 |

The first four meshes were in the [protocol](protocol.md). The [extension](extend.md) adds h=1/32 and the analysis below. At the finest mesh, final tilted age errors were −.00004015 and −.00008485 time units, giving whole rates −.748 and −1.581 ppm. Maximum phase discrepancies were 1.693×10⁻⁵ and 5.734×10⁻⁵ radians. Estimated orders on the final two mesh pairs are 2.000 to three decimals for phase and 1.974–2.003 for peak rates. Rigid peak orders on the last pair fell below .012. Rates (`rates.csv`), pair differences (`pairs.csv`), orders (`results.log`).

## Where the discrepancy comes from

The centered second difference contributes B h² Uₓₓₓₓ/12 to the acceleration. To estimate the coefficient without fitting the measurements, solve for a smooth correction W to X≈U+h²W. Here W denotes a field, distinct from the launch width. Put g=Uₓ, F=D(g²)/2, A(g)w=D(g⊙w), R=.8. The [supplemental tangent calculation](tangent.cpp) uses

    Wₜₜ = B Wₓₓ − f′(U)W + B Uₓₓₓₓ/12 + ∂ₓ[A(g)ᵀ Fₜₜ]/R²
    W(0)=0,     Wₜ(0)=∂ₓ[A(g)ᵀ Fₜ(0)]/R².

The terms involving F follow formally from yₜₜ+Ω²y=Fₜₜ and yₜ(0)=Fₜ(0). The particular solution gives Fₜₜ/Ω². Integrating the leading free oscillation Fₜ(0) sin(Ωt)/Ω once gives a slow initial velocity impulse plus a fast cosine. The latter contributes higher order to displacement. This is a formal leading correction tested numerically, beyond the order bound in R1201.

For complex carrier q and its correction δq, phase changes by −Im(δq/q). Subtract the rest correction at t/γ from the moving correction at t, then divide by the rest phase rate to predict the age discrepancy. To limit calibration error, this secondary comparison uses ordinary cubic splines. At h=1/32 the predicted peaks are −.92733 and −1.72650 ppm against measured −.92732 and −1.72612 ppm. Across all intervals the largest errors are .00055 and .00103 ppm or less. Using the primary monotone interpolation instead can shift interval rates by .040 ppm.

Switching off only the additional stress gives a separate check of the F terms. On the finest grid the measured exchange contributions to interval rates peak at −.00004355 and −.00010485 ppm against predicted −.00004347 and −.00010439. The leading spatial stencil error dominates this test. An exchange contribution need not remain small for other gradients, exchange frequencies or amplitudes. Prediction results (`predict.log`), controls (`controls.csv`).

## Verification and limits

All phase increments stayed positive and below π. Across the tested trajectories amplitude stayed above .858 of launch, at least .995 of the measured energy stayed inside radius 36 about the nominal center, and maximum relative total energy drift was below 1.5×10⁻⁷. At h=1/32 maximum |y| for the tilted launches reached 2.56×10⁻⁸ and 6.74×10⁻⁸. The fields (`fields.csv`) use energy averaged over five labels.

Halving the RK4 step at h=1/8 changed eligible rates by less than .00010 ppm. Changing the rest launch solver from spacing .25 and step .025 to .125 and .0125 changed launch displacements by at most 1.3×10⁻¹¹ and eligible rates by less than .000008 ppm. At common times the independent [R1202](../../round1202/edgeclock) rigid k1 phase agreed within 2×10⁻¹¹ rad at h=1/32. Rest and moving energy normalizations differ from R1202 by exactly the expected factor of five within roundoff. The initial interpolation implementation omitted part of the one-sided time stencil near zero. All reported trajectories were regenerated with the full stencil.

This demonstrates finite-time convergence for two observed carrier phases in a smooth launch class. It does not explain how a packet would acquire a tilted preparation, whether its time reading survives long-term radiation, or whether the microscopic dynamics respect exact boost symmetry. The tied time step, interpolation floor and two numerical reference grids limit any continuum error estimate.

Run `bash replay.sh full` to regenerate the small CPU records or `bash replay.sh` to rescore. [Main implementation](tilt.cpp) · [Scoring](score.py) · [Tangent comparison](predict.py).
