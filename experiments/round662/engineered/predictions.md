# R662 • Weak-core preparation test

At equal perturbation norm the optimized boost is predicted to reach 1% depletion at **27.17M**, well ahead of seed 620 at **40.41M**. The cancellation test should delay onset beyond 40M. A 10% residual scenario gives **57.68M**, with much less confidence in the absolute delay. A larger enhancement tests the same mechanism at lower compute cost.

|R629 binary|Norm relative to seed 620|Leading launch magnitude|0.1% loss in M|1% loss in M|
|---|---:|---:|---:|---:|
|boost10.bin|10|2.016×10⁻⁴|12.97|17.71|
|boost.bin|1|2.021×10⁻⁵|22.43|27.17|
|seed620.bin|1|8.087×10⁻⁷|35.67|40.41|
|opposite.bin|.0674|1.214×10⁻⁷|43.47|48.21|
|zero.bin|0|6.068×10⁻⁸|46.32|51.06|
|minimum.bin|.0674|cancelled|52.94|57.68|
|cancel.bin|1|cancelled|52.94|57.68|

The norm measures 125 displacement coefficients and 125 velocity coefficients divided by .4, with envelope exp(−r²/288). All files use h=1 R800, dt=.05, the R629 operator, and the R494 weak unperturbed profile. The upper target of ±5% timing error for enhancement assumes the pole continues to grow linearly. Changes in carrier frequency or saturation can produce larger errors. A 10% error in a nonzero launch coefficient shifts the timing by about .4M. E100 oscillations can conceal earlier and smaller losses. The 1% threshold uses the median from t=5000…20000 as baseline.

For each candidate phase θ, maximizing the real component of exp(−iθ)(c₀+Ma) aligns a with the real part of exp(−iθ)M. Maximizing over θ gives the optimal boost for the fastest known even j=2 line. For cancellation, compute the minimum-norm real a imposing Ma=−c₀ on the five fastest modes, then add a random vector orthogonal to the constraint rows to use the full budget. All ten poles still contribute to the power estimate. The five slower modes would require increasing the budget to 17.5 times reference if included in the cancellation. A different signed phase for a small perturbation can have a large effect because the held launch includes the discrete stationary mismatch.

The forecast uses the [R641 calculation](../../round641/native/report.md) with ten outgoing modes. A tenfold residual uncertainty in the dominant launch shifts timing by about 9.47M. The cancellation scenarios assign an effective residual equal to 10% of the sum of the absolute unperturbed launch and the absolute perturbative correction. Tiny off-target excitations and nonlinear interactions can dominate the true residual.

Run `bash replay.sh` here to verify the saved forecast (`forecast.txt`) and regenerate the R629 input files from the stored coefficients. Set STATIC=1 to rebuild the projections first.

## Sensitivity of a fixed preparation

The one-mode recalculation (`sensitivitycheck.txt`) predicts that halving h shifts the boost time by less than .05%. Halving dt shifts it to 25.94M, and dt=.001 yields 25.70M. The cancellation is tuned to the stationary mismatch at dt=.05. At h=.5 with the same dt its projected amplitude remains below 1.5×10⁻¹¹. At dt=.025 it is 4.82×10⁻⁸, larger than the zero-seed amplitude 1.32×10⁻⁸ on that grid. Consequently the model predicts that the identical cancellation vector at dt=.025 could reach 1% at 49.63M, before the unperturbed 54.71M. The apparent cancellations extending beyond 85M in this sensitivity table use only the calculated residual of one mode and omit the uncertainty floor. They are not timing forecasts.
