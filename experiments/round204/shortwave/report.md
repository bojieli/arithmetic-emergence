# Frequency distinguishes a speed change from a density response

The same localized charged emitter can alter both a wave's propagation operator and its scattering from matter. Varying the carrier frequency at fixed envelope and geometry separates the two. The finite-spacing derivative term approaches the travel time predicted by the ray integral per unit coupling weight K. A density-dependent term decreases almost exactly as the inverse square of wave number. The direct coefficient multiplies K=K₀ε², which vanishes in the actual smooth limit.

## Experimental design

Keep the R198 point receiver on the axis at W=20. The neutral sender at W=−20 has width 3 and starts at rest 40 units after the charge is released. Multiply the tapered Gaussian by cos(kξ), where ξ is the signed axial distance from its center. Use the same macroscopic speed c=1.09950905 in every trial. Compute the response coefficients to order γ² in the weak continuum expansion. The values below use γ=.032 and the same derivative projection over ±5 as R198. These are calculations of scattering with real waveforms. There is no direct measurement of high-frequency microscopic modes at a fixed finite spacing.

## A direct derivative term

R202 gives the leading derivative interaction on the smooth background S. Per unit K the forcing is −8h²α₃ [S ΔU + U ΔS + ∇S·∇U] with h=.2. Its principal part changes c² by −8γ² K h² α₃ S. For an individual ray ending at time t the corresponding delay per K is

    τ(t) = (4γ² h² α₃/c²) ∫₀ᵗ S(|20−c(t−s)|,40+s) ds.

Project −τ(t) U_t onto the same timing estimator as the simulated correction. This retains the different rays sampled by an extended envelope. For k=8 the calculated timing coefficient was 14.618877 versus the projected ray prediction 14.619004 in units of 10⁻⁶. At k=16 the corresponding values were 14.618986 and 14.619019. The derivative interaction per unit K survives as a finite coefficient even though its contribution goes to zero when K does.

## A density term

The saturation interaction gives □J=−P U, where P=3α₅ |X|² Σ|m̂_j|² B_j is a localized potential determined by the charged source and the neutral background. Its timing shifts at k=4,8,16 were −.00018222, −.000045789 and −.000011462 in units of 10⁻⁶. These initial comparisons prompted a separate coefficient prediction before testing k=32.

For a right-moving carrier A(ξ)cos(kξ), ξ=W+20−ct, the leading contribution from □ acting on A(ξ)f sin(kξ) is −2ck A cos(kξ) times (∂_t+c∂_W)f. Integrating along the ray gives the local response J≈U_t ∫P ds/(2c² k²). It therefore produces a negative projected phase delay for positive P. This phase displacement cannot be interpreted as the group delay of the envelope or a signal-front advance.

The held-out k=32 test gave k² times the shift equal to −.00293509 in units of 10⁻⁶, differing from the projected integral by .0106%. The scaled coefficient changed by .0316% from 16 to 32. Doubling the radial resolution while increasing the angular order changed the k=32 coefficient by .000389%. This is a high-frequency asymptotic test in the continuum expansion. The limits of large carrier wave number and fixed microscopic spacing cannot be interchanged without a separate dispersion analysis.

## Coupling through matter and numerical checks

The induced charged response Z requires solving a second wave problem before the final retarded integral. The combined matter shifts Z+J for k=0,.5,1,2,4 were −.022753, +.011504, +.001290, −.000384 and −.000141 in units of 10⁻⁶. The last magnitude is .62% of the k=0 reference, passing the 20% target. The moderate-frequency sign depends on the pulse and the cancellation of two components. At k=0 the .1 mesh gives −.023149, consistent with R198's −.023134 at the same spacing, with slightly different angular integration and time differentiation.

The original .2 to .1 mesh change in the feedback term reached 21.18% of the finer k=0 magnitude. The .1 to .05 comparison still gave 5.58%. Both failed the 2% precision target. Recentring the intermediate solver's cylinder on the detector reproduced the .1 coefficient within 6×10⁻¹⁶ of this scale. A further .025 mesh brought the largest change to 1.42%. Doubling the feedback angular samples at k=0,4 changed the shifts by less than .29% on the same scale. This absolute precision criterion is weaker than determining every small individual coefficient to 2% relative accuracy. The reported k=4 combined value changes by about 22% relative to itself on the last refinement. Its suppression relative to k=0 is more secure than its exact value.

The direct and density terms used the analytic incident derivatives on each smooth taper segment and a radial numerical background. The source angle was transformed to a sender coordinate with breakpoints at every taper junction. Relative to the respective k=0 timing scales the final mesh changes were below .0011% for D and .0020% for J. The estimator was verified with a synthetic timing and amplitude perturbation.

Run `sh replay.sh` here to check stored trajectories and score all tests including the k=32 prediction. Raw acquisition in a separate copy uses `sh integral.sh`, `sh feedback.sh`, `sh additional.sh`, `sh reduce.sh`, then `(cd ray && sh run.sh)` with Clang and C++17. The scripts use Python 3.10 or newer for scoring.
