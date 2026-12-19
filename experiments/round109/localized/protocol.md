# Can an unforced localized charged wave generate and sustain a radial field?

R107 established the total source and first visible harmonic in small volumes. This test measures the spatial response in large volumes. It uses the same modified equation, full cubic backreaction and eight-tick checkerboard as R107/source. No static source, compensator, damping or imposed neutral perturbation enters any run.

## Three evolutions per launch

1. Propagate the unforced, linear charged tangent a and a separate scalar predictor φ initialized with two zero slices. Use δ² for the second time difference divided by .2², L for the positive lattice operator, P for the mean over the five counters and D = I − L/[12(1+K)]. The prediction is

   δ²φ = (f′ₙ − L) φ + .001 D P(a La).

2. Propagate the full nonlinear log residual at γ = 0.
3. Propagate the identical residual with γ = .001 and the full R107 cubic gradient. Compare the neutral contrast P(uγ − u₀) with φ. This subtraction isolates the added coupling and is not a single-run observable. Also report the full field with and without coupling.

Use R107/source's zero-momentum lower magnetic-cell mode with amplitude .075, harmonic 1, centered on the origin. Initialize both time slices with its Floquet phase and a Gaussian in physical radius r with width s, tapered from 2.5s to exact zero by 3s with half a cosine. This is a standing carrier inside a dispersible finite envelope. It is not a bound-state ansatz.

## Predefined launches and boundary tests

* Strict path control. Use s = 2 in N = 600 and 700 at 48 updates and radii 4, 6 and 8. Every cubic update has graph reach at most 10 sites. The nearest input image is separated by at least 600 − 30 − 46 = 524 sites from the farthest stencil used in these profiles. Require identical or machine-level agreement (<10⁻¹¹ absolute) between both boxes and <1% normalized Euclidean error for the paired field and derivative against the retarded prediction.
* Main test. Use s = 10 in N = 700 and 800, with 320 updates. Evaluate the eight-frame windows ending at steps 240, 280 and 320 (physical times 48, 56 and 64) at radii 24, 28 and 32. Evaluate temporal traces and other radii as diagnostics. For this launch, a signal moving at unit speed cannot return from the nearest copy by the last scored window. The exact stencil cone is wider. Require <.1% inter-volume Euclidean profile discrepancy, treating it as an empirical convergence check. Only the short path control establishes strict causal independence.
* If time allows, test harmonic 2 in N = 700 and compare amplitude .0375 with the main run there. Expect an approximate factor of four in source and paired field, within 1%. Use a blank and/or small-box R107 reference for implementation verification.

## Field, source and stability criteria

At each positive and negative axis apply the separable [1,2,1]/4 filter in three spatial dimensions after counter averaging. Project the last eight readings on the R107 neutral temporal vector e = (1, 1+.04 f′₀, 1+.04 f′₀, 1), dividing by the sum of e². Take the inward gradient magnitude as the signed difference of the filtered profiles at r−1 and r+1 divided by two. Use identical filters for the independent retarded predictor. Require <1% root sum of squared errors divided by root sum of squared predictions for potential and gradient separately across all primary axes, radii and times. No fitted scale or baseline. Test the no-coupling field separately.

Use the R107 charged quadratic energy and log the charged amplitude RMS radius, contained fraction of squared charged amplitude and integrated positive source at every tick. Define the effective source strength up to a given probe tick by

   J = .001 × .2³ Σₙ eₙ Σᵢ aᵢ(La)ᵢ / (5 Σₙ eₙ²).

The inner sum uses all five counter copies. Compare the field to J/(4π c² r) and derivative to J/[4π c² (r²−1)], with c² = .2²(25+K). These are independent static point-source benchmarks. Their assumptions include small source extent and negligible retardation. Expect at least one of the three main windows to have <15% RMS relative error in the point gradient. To call this a sustained point-source regime require <10% RMS relative discrepancy at every window for both field and derivative, ≥95% squared charged amplitude inside the smallest primary radius throughout, and RMS radius growth ≤10%. A passing finite window still cannot prove asymptotic confinement. Distinguish a transient radial response from a persistent localized source, and either from universal gravitational coupling.
