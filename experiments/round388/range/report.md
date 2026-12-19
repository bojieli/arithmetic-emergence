# How changing the background affects range

For each wave number k on an axis, set v=4 sin²(5k/2). The neutral eigenvalue per axis is

    L(k) = Σ aⱼ[1−cos(dⱼk)]/(4×78125) + v/25 + v²/300.

The periodic resolvent is 1/(μ²+Σ L). Integrate its exponential representation over positive time with a log-spaced trapezoidal rule. The three spatial Fourier sums factorize. A central difference on one axis removes the constant mode. The source multiplier per axis is exp(−σ²k²/2). All nonzero sampled axial eigenvalues were positive.

At 160 sites the zero-mass response is 0.99979 times 1/(4πD²) on a periodic length of 4096. At μ=1/256 the response drops to 87.04% and 87.17% of the massless result for widths 8 and 16. At μ=1/32 it is 4.17% and 4.58%. At μ=1/4 and above, the magnitude at 160 is below the reporting floor. Halving the log step changes normalized gradients by less than 4×10⁻¹⁶ and doubling the length from 2048 to 4096 changes them by at most 0.00618 over all distances. These differences are convergence diagnostics. No positive mass in this discrete scan meets the 90% range requirement. Infinitesimal positive masses can pass that condition at finite distance, so a general exclusion would be unwarranted.
