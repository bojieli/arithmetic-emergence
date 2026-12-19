# How the discrete cycle controls the accuracy of a continuous symmetry

**With a single initial wave the exponent of fractional charge variation rose by two each time we added two sites.** Seeding the highest mode alongside it gave exponent one on all four cycles. Both results held when we replaced 35% of the contribution to the lowest squared mass by bonds to second neighbors.

| Internal sites | Predicted exponent | Measured nearest | Measured mixture | Halving factor nearest | Halving factor with both modes |
|---|---:|---:|---:|---:|---:|
| 5 | 3 | 3.00084 | 3.00055 | 8.005 | 2.00014 |
| 7 | 5 | 4.99864 | 4.99930 | 31.970 | 2.00004 |
| 9 | 7 | 6.99938 | 7.00165 | 127.945 | 2.00008 |
| 11 | 9 | 9.00273 | 8.99884 | 512.969 | 2.00033 |

The table uses A/16 and A/32 for A=.009208151015845567 and dt=.05. Each mode launches with a width-70 Gaussian and clockwise velocity set by its own mass. The two-mode tests use equal amplitudes. The statistic ε is the maximum absolute departure from initial internal rotation charge divided by that initial charge over the first 100 time units. The exponent is log₂ of the ratio of ε values before and after halving. All 48 exponent checks in the 128 trajectories (`data.log`) fell within .0067 of prediction, including dt=.025. The largest step sensitivity of the underlying peaks was .84%. The radial spatial grid remained fixed at h=1.

## What is being measured

The continuous field at each internal site obeys X_tt = ∇²X − X M(X²)/2. M is a cyclic Laplacian normalized to first eigenvalue (2−2cos(2π/5))/8. We use signed Fourier indices from −K to K with K=(N−1)/2. Define the unwrapped convolution Cⱼ as the sum of qₐ qᵦ for a+b=j in ordinary integers. Squaring on the cycle identifies Cⱼ with the same sampled frequency as Cⱼ₋ₙ. The resulting interference is the only part of the potential that changes under continuous phase rotation qₖ → exp(ikθ)qₖ.

For J=−∑ₖ₌₁ᴷ k ∫ Im(qₖ* ∂ₜqₖ), the torque is

    −(N/4) ∫ Σⱼ₌₁ᴷ λⱼ Im(Cⱼ Cₙ₋ⱼ),

where λⱼ are the eigenvalues of M. The common solid angle cancels. The charge uses adjacent time levels and the radial Laplacian is symmetric after multiplying each field deviation by radius. Summing the torque times dt therefore gives the change of this discrete charge. Direct adjacent-level subtraction agrees to within 7.75 × 10⁻¹⁴ in fractional units. Below that scale it is unreliable. The smallest peak of about 1.54 × 10⁻²⁸ is inferred from the torque alone. The solver computes all signed modes by convolution, avoiding projection of nearly cancelling order-one site values. Both five-site nearest-neighbor peaks at full A match [R1153](../../round1153/mixed/report.md) to better than 10⁻¹⁰ relative.

The [selection rule](protocol.md) gives the bound O(A^(N−2)) for a pure launch because the first product that wraps has at least N factors of A while J starts at order A². With both modes supplied directly, 1+K+K=N gives a cubic torque. [R1157](../../round1157/odd/report.md) establishes noncancellation for the homogeneous case and checks direct microscopic differences at high precision, including a [later eleven-site test](../../round1157/odd/eleven.md). The radial result is numerical. No long-time bound, continuum universality or microscopic quantization follows from it.

Run `sh run.sh` here with clang++ and Python 3. Score (`score.log`) · Article figure (`../../manuscripts/visuals/scaling/scaling.png`).
