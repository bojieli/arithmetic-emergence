# A commuting control reproduces the generated delay

Large-scale arrival delays and inward tilt do not identify the microscopic commutator. A commuting rule with an independent internal selector reproduces both after matching one source eigenvalue and its leading mean bond energy. Changing the preparation or omitting the match produces distinguishable outcomes.

## What was changed

In R250 a rectangular loop of spatial steps acts on a five-state label. A unit square implements Z, and the average of the five Z powers projects onto the neutral sector. Removing the shift on every Y edge makes X,Y commute. Their commutator now acts trivially. The control supplies Z as a separate cyclic permutation and keeps the same projected interactions. This modification adds an independent sector choice. It cannot explain the original arithmetic of loops.

For the original cell profile χ normalized at the origin, the mean square M=.3006716654 and lowest eigenvalue λ=.2159182571 at refinement one. Replace χ by g(x)=√(2M) cos(θx) with θ=2π/5. At the reference spacing the short X coefficient is Kₓ=λ/(2−2cosθ)=.1562399186, and its fifth-step counterpart becomes 1+K₀−Kₓ. We scale Kₓ by d⁻² at refinement d and keep the coefficient sum fixed. This maintains the leading continuum speed while introducing finite-spacing anisotropy.

The cell average of Kₓ[(gₓ−gₓ₋₁)²+(gₓ−gₓ₊₁)²]/4 equals λM/2=.032460251. The first Fourier coefficient vanishes and the second is −cos(θ)λM/4. The mean is the key source in the smooth weak-field calculation. Higher coefficients still enter saturation. Keeping the original isotropic coefficient with the cosine instead increases the eigenvalue to .2887050574 and mean to .0434027152. A constant carrier √M has zero cell eigenvalue and only envelope gradients.

## Matched and unmatched results

The strict weak prediction gives center delay 109.994738 millionths compared with 109.994692 originally. Predicted inward tilts at offsets 8,16,24 differ by at most 1.03×10⁻⁶ relatively. The isotropic untuned cosine predicts 154.01955 millionths. The strict flat-carrier limit is zero.

The full finite simulation on side 120 gives 145.3724 and 117.4382 millionths for the matched commuting rule at d=1 and 2. The original values are 150.8951 and 118.4351. At d=2 the matched tilts are −1.541, −2.471, −2.543 microradians along X and −1.570, −2.503, −2.556 along Y. Maximum relative discrepancy across center and six tilts falls from 12.48% to 2.97%. The original d=2 threshold was 15%. The anisotropic differences matter for any precision claim.

Untuned delays increase to 205.427 and 164.770 millionths. Flat-carrier delays decrease from .03987 to .00766 millionths, the latter .00646% of the original. Its very small residual tilts point outward. The matched coarse vacuum and uniform raw controls agree with the scalar reference within 2.4×10⁻¹⁴ of the pulse amplitude. The uniform delay ratio differs by 7.92×10⁻¹¹.

The control tests one family of prepared sources and one neutral detector. It shows that the recorded response can track a cell eigenvalue and mean energy even when the spatial algebra changes. It leaves open whether another measurement can determine how the sector selector was implemented.

Run sh replay.sh for verification and python3 summary.py for the comparisons. The replay uses the saved microscopic records and weak-field arrays.
