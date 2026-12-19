# Why the revised interaction removes direct harmonic leakage

**Three laws generated almost identical integrated source strengths. Only the affine version prevented the source from contaminating the probe harmonic directly.** The remaining phase shift persisted when the source was projected onto its neutral field alone.

## Same prepared source, different laws

We repeated R119/delayed at ε = 1 with the original cubic interaction, the R118 bounded interaction on spatial edges with the logarithmic force, and that edge interaction with the affine increment of R119. All used an identical harmonic-1 source, a harmonic-2 probe injected at tick 320, and the same checkerboard, geometry, detector and coupling magnitude .001. The affine branch is only tested while all residuals remain within one unit of their local carrier values.

Use L for the positive spatial difference operator, P for the counter mean, D = I − L/C, S = DPu, w = u−Pu and v = w+S. The modified energy is −γ Σ b(Sᵢ) Mᵢ, with b(S) = S/√(1+S²) and Mᵢ the half-sum of weighted squared differences of v on edges from i. Writing Tᵢ = Σⱼ cᵢⱼ (bᵢ+bⱼ)(vᵢ−vⱼ), the extra acceleration is

γ { T − PT + DP[T + b′(S) M] }.

The difference in v includes the counter shift on each edge. A directional derivative check in mixed fields gave relative discrepancies below 5.24 × 10⁻¹⁰ at step 10⁻⁵. Reversing edges cancels T in the global sum. We projected the total extra acceleration during the 320 source-only updates onto the same positive temporal mode used in R109. The effective strengths were .048960963, .048960977 and .048960977 respectively. Neither edge variant differed from the cubic launch by more than 3.01 × 10⁻⁷ relative. At distance 40 the source-only aperture fields differed by less than .0024%.

## Exact separation of the charged harmonics

At a fixed neutral history the affine charged update is a linear wave equation with real, spatially varying weights cᵢⱼ[1−γ(bᵢ+bⱼ)]. Counter shifts act as phases on each harmonic. The counter average of the quadratic edge density contains a sum of squared differences for each harmonic separately, since products between distinct frequencies cancel. The mean equation can therefore depend on both waves, but neither wave can produce the other's harmonic directly.

This yields an independent continuous phase rotation for each pair of conjugate counter harmonics, even though the counter itself is finite. Each has a signed conserved charge and a local continuity equation. See symmetry.md for the derivation. In direct real-space CPU tests for five and nine counter values, the reduced harmonic update agreed within 5.84 × 10⁻¹⁸ in absolute value. Local continuity residuals stayed below 5.26 × 10⁻²⁰ and total charge drift below 8.68 × 10⁻¹⁹. Independent rotations changed the affine force covariance by at most 1.67 × 10⁻¹⁶, whereas the logarithmic law gave a discrepancy of at least 7.83 × 10⁻⁸ on the same mixed examples.

## Which signal survives?

At d = 40 the opposite-probe phase shifts were −5.1607 × 10⁻⁷ radians for the cubic reference, −5.1649 × 10⁻⁷ for the edge-log law and −4.9756 × 10⁻⁷ for the edge-affine law. Relative changes after matching the measured strength were +.082% and −3.59%. In the affine run retaining only the neutral part of the source at probe injection gave −4.9756 × 10⁻⁷. Retaining only the charged source gave −6.16 × 10⁻¹³. The remaining tiny response can include newly emitted neutral field. At zero coupling the affine paired phase magnitude was below 10⁻¹⁶ at all three distances, consistent with the linearity of the uncoupled residual law.

For d = 32, 40 and 48 the affine phase multiplied by distance gave −2.0008, −1.9902 and −1.9938 × 10⁻⁵. The edge-log values were −2.8150, −2.0660 and −1.9826 × 10⁻⁵. The latter failed the 25% distance criterion because of the nearest measurement. The affine measurements passed. Both edge variants failed the original absolute plane-clock accuracy target at d = 40. Relative discrepancies were 35.5% and 30.5% respectively. R122 tests whether a finite probe can explain the difference.

The axial intensity-centroid shifts in the affine run multiplied by d² were −1.789, −1.783 and −1.874 × 10⁻⁴. This is a finite-window displacement of an intensity distribution. It is distinct from the trajectory of a stable object and from the signed conserved-current centroid.

## Controls and replication

Both edge variants passed the other predeclared phase controls at d = 40. In order of edge-log and edge-affine, dividing each shift by the reference gave 0.99956 and 1 for the positive probe alone, 0.03914 and less than 3 × 10⁻¹¹ for zero coupling, 0.96335 and 1 for the even component after zero-coupling removal, 0.96086 and 0.999999 for neutral-only, and 0.03914 and 0.00000124 for charged-only. Source sign reversal gave ratios 0.92172 and 1. Four times the half-amplitude source signal gave 1.03914 and 1.00000023. Halving probe amplitude or increasing N from 800 to 1000 changed either phase by less than 10⁻⁷ relative. Earlier and later injections gave ratios 0.96683 and 1.07193 for edge-log and 1.00279 and 0.99926 for edge-affine. The numerical volume control covers this window only.

The edge-log directional phase slope has a 51.6% zero-coupling contribution. Its intensity displacement at 32 after d² scaling is 11.82 times that at 40. Consequently the central phase control alone would overstate that law's ability to isolate a gradient. In edge-affine both observables have zero-coupling contributions below 2 × 10⁻⁹ relative at d = 40.

Run `sh replay.sh` here with Python 3 and shasum. This verifies hashes and regenerates summaries from archived double-precision data, including the comparison with R119/delayed. Acquisition can be repeated on the configured CUDA host with `sh launch.sh main cubic`, and for edge and affine with each of main, off, reverse, large, sign, halfsource, halfprobe, early and late as first argument and the law as second. Fresh reductions can differ at roundoff. The archived logs and binary files represent a single deterministic parameter sweep.
