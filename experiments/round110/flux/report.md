# An inverse-square gradient can come from four spatial directions

At distances 160 and 320 lattice sites the measured power of the axial gradient was 2.00083 in three large dimensions. With a fourth cycle of 100 sites it was 2.00231. With all four large it was 3.00217. The exponent identifies the directions accessible at the measurement scale, subject to assumptions about the source.

## Calculation

The neutral time sequence (1,a,a,1) in the [threshold study](../marginal/report.md) is an exact positive eigenvector of the linearized four-tick equation. A forcing proportional to this sequence and a solution with the same time dependence reduce the problem to

    (L + μ) Φ = point source − spatial mean,     μ = C*−C.

The right side removes the constant mode. The original tuned neutral sector has μ ≈ 4.21 × 10⁻¹⁵ in the decimal calculation. Each d-dimensional comparison uses per-axis weight w=(C*−μ)/[4d(1+κ)]. The detuning controls have positive μ. These are periodic particular solutions with externally prescribed sources. Neither dynamic formation nor universal attraction is inferred.

Measure F(r) = [Φ(r−1)−Φ(r+1)]/2. The exponent is log₂[F(r)/F(2r)]. Each spatial mode has eigenvalue w times the sum over axes of

    ℓ(q) = 4κ sin²(q/2) + 4 sin²(5q/2).

Use the integral of exp[−t(λ+μ)] over positive t to invert each nonzero eigenvalue. Each axial summand for the force carries sin(q) sin(qr), so the constant mode vanishes identically. The remaining directions give products of averaged heat factors. This factorization evaluates very large periodic graphs without simulating every site. No distance exponent is fitted. We used log-spaced quadrature, with mesh 1/12 and 1/24 from log t = −14 to 23 after absorbing w into t. Independent direct Fourier enumeration on four small graphs agreed within 6.8 × 10⁻¹⁰ relative.

## Controls and limitations

For extended periods 24,000 the exponents from r=160 were 1.00079, 2.00083, 3.00217 and 4.00450 for d=2,3,4,5. The corresponding gradient amplitudes at 160 agreed within .42% with 1/[area of unit (d−1)-sphere × w(25+κ) r^(d−1)]. Across all settings and r=160,320 the largest relative force change on doubling quadrature resolution was 4.8 × 10⁻⁷. Increasing the extended period from 12,000 to 24,000 changed those forces by up to .168%. At 6,000 the maximum deviation from the largest box was .841%.

With a fourth period of 400 sites the exponents from r=80,160,320 were 2.9333, 2.6209 and 2.1103. A fourth period of 20 gave 2.00083 at r=160. With the source spread evenly along the 100-site cycle, all nonconstant fourth-direction modes vanish. Multiplying that gradient by 75 (cycle length times the ratio of weights) matched the ordinary three-dimensional gradient to 1.1 × 10⁻¹¹ relative across all six radii. At exact criticality the rescaled equality follows algebraically. At the nominal detuning the tiny residual depends on μ. Known source strength and link calibration can reveal the amplitude change.

In three dimensions with μ=.001 the exponent at r=160 rose to 2.868. With μ=.0001 it was 2.148. Scale, geometry and tuning all matter for this inference. Run python3 run.py and python3 check.py with C++17. Each row in results.json contains the six gradients and five doubling exponents. Ratios on the final high-resolution run use the unscreened continuum reference, divided by the fourth period for compact cases.
