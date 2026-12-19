# Removing leading dispersion by allowing signed interactions

[Round 85](../../round85/dispersion/report.md) established a bound for nonnegative individual link weights. The wave equation only needs a nonnegative spatial quadratic form to avoid a negative spatial stiffness. Those two constraints differ. We asked whether the weaker one permits cancellation of the measured long-wave phase-speed error, retaining the same scalar force, alternating carrier, counter algebra and update in time.

## Constructing a local operator

Take the optimal positive spatial Laplacian L from round 85, whose eigenvalues lie in [0,15]. Replace it in the update by

    ν(L) = L + γL²(1−L/15)²(1−2L/15).

The additional term vanishes at 0 and 15 and changes sign under L→15−L. Thus the checkerboard remains an exact eigenstate with eigenvalue 15 and paired modes retain the pairing. With y=(λ/15)(1−λ/15) in [0,1/4], the derivative is

    ν′(λ)=1+30γ y(1−5y) ≥ 1−1.875γ

for nonnegative γ. The tested values satisfy this lower bound strictly above zero. The full spatial quadratic form remains nonnegative and the spectrum lies in [0,15]. This observation does not establish conservation or nonlinear stability of the complete time update.

Write H=I−L/7.5, the weighted neighbor average. The added term is (225γ/16)(H−2H³+H⁵). Hence one update uses paths of up to five links. All these paths have odd length. Some of the longest paths have a negative coefficient in the force −ν(L)u. No inverse operator or global solve is needed. The new spatial rule requires signed interactions even though its quadratic energy remains positive.

## A no-fit cancellation

For λ=Ck²−Bk⁴+O(k⁶),

    ν(λ)=Ck²−(B−γC²)k⁴+O(k⁶).

The earlier temporal calculation requires a quartic coefficient Bcrit≈0.00329017182911 to cancel the leading phase-speed deficit. With C=1.01 and B≈0.04096586345382 this prescribes γ*=(B−Bcrit)/C². We tested 0, γ* and 2γ*. The latter reverses the sign of the leading error. All constants were specified in the [protocol](protocol.md) before nonlinear runs. The coefficients approximate the exact cancellation to the recorded precision.

## Test

We evolved the nonlinear phase and parity reduction, using the separate carrier and perturbation representation from round 85. The spatial force was computed with successive real-space applications of L. The independent prediction applies the polynomial to the spatial eigenvalue in the linear Floquet trace. All 36 phase speeds on three rays and four wavelengths agreed with the linear predictions within 2.23 × 10⁻¹³ in model units.

When the wavelength doubled from 16 to 32 and from 32 to 64, the axial relative phase-speed deficit shrank by factors 3.998 and 3.999 without the correction. At γ* those ratios were 15.69 and 15.92. At 2γ* the deficit changed sign, with magnitude ratios 3.69 and 3.92. At wavelength 64 the original deficit of 1.798 × 10⁻⁴ decreased to 5.705 × 10⁻⁷ at γ*. The residual spread between the three directional phase speeds was about 1.29 × 10⁻⁹ for all three operators.

The improvement was designed using the symbol of the rule. The tests verify a conditional cancellation through a specified order in wavelength. They do not imply an exact relativistic dispersion relation, a common limiting speed for every excitation or a mechanism that selects these weights from the arithmetic.

## Replay

Use sh replay.sh with a C++17 compiler for both simulation and analysis. Running python3 run.py alone analyzes the recorded cosine projections. Compilers can differ in binary64 rounding, affecting byte-for-byte verification.
