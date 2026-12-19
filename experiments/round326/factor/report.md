# How many independent interaction channels survive at large width?

Four terms distinguish internal and spatial couplings of the source and receiver. Write their signed impulses as II, IS, SI, SS, with the source entry first. If emission and reception factor independently, their 2×2 matrix has rank one and D=II·SS/(IS·SI)−1 vanishes. A common retarded field and separate coupling factors imply this prediction for a single leading carrier. Different propagation modes need not share those factors.

The departure from rank one is small and measurable. In the axial data, RMS D fell from .00022593 at L=8 to .00005638 at 16 and .00001409 at 32. On the massless channel alone RMS D₀ was 9.95×10⁻⁹, 7.50×10⁻¹⁰ and 3.45×10⁻¹¹. Almost the entire measured D therefore disappears on removing the two gapped modes. This concerns the four formal contributions to one weak-response calculation. It does not count fundamental forces.

## Predicting the size and sign

At long wavelengths a gapped propagator with frequency squared αν contributes a local field proportional to the source density divided by ανL². Let J be the time integral of the transverse derivative of the overlap of the two translating densities. Relative to the retarded gradient U₀ of the massless field, the local impulse is J/(ανL²U₀). For each massive mode multiply by the difference between its internal and spatial emission ratios and the corresponding difference at reception, all relative to mode zero. The sum predicts D. See derivation.md and identity.md for the cancellation of single-vertex errors. The controlled continuum result in R334 derives the local term for straight translating profiles with disjoint initial-source and final-detector supports.

The axial L=8,16 measurements informed the hypothesis. All 40 L=32 records across the three studies were withheld, as were the oblique trajectories at every size. The analytic prediction had maximum fractional error .112% at L=32 on the axial mesh .5, .113% on mesh .25 and .103% for oblique motion. The two individual contributions at that dilation, inferred by removing one gapped mode at a time, had maximum errors below .125% and .115%. Across all 104 records there were no singular ratios or sign errors. The largest fractional error was 1.62% at L=8. The last quadrature difference was below 6.14×10⁻¹² relatively.

## What extrapolation can and cannot establish

A separate empirical prediction divides D(16) by four. Its RMS errors at L=32 were 7.70×10⁻⁹, 7.70×10⁻⁹ and 4.80×10⁻⁹ on axial, refined and oblique data, compared with 9.34×10⁻⁹, 9.39×10⁻⁹ and 1.30×10⁻⁸ for the local formula. The empirical extrapolation was more accurate at this dilation. The local calculation has the advantage of requiring no earlier measurements and identifying the physical quantity to vary. R330 changes the separation until J becomes exactly zero for the leading profiles.

For B=(blend/full)/S−1, dividing B(16) by four beat both zero and an unchanged residual by factors of 7.55, 7.55 and 16.58 in RMS. The corresponding gains for D were 1829, 1830 and 2849. These residuals are distinct. B includes changes to each vertex separately, whereas D cancels such changes at first order.

Across all groups RMS D₀ was at most 4.41×10⁻⁵ of RMS D. Its measured doubling exponents were 3.73 and 4.44 axial, 4.44 refined and 3.96 and 4.19 oblique. Such small quantities, down to 3.73×10⁻¹² RMS, need independent precision controls before assigning a limiting exponent. The matching studies share initial conditions, equations and much of their code. Counts describe deterministic measurements and numerical controls.

Run sh replay.sh for standard-library scoring against the archived forecasts and channel data. Use python3 -B predict.py in a copy to recompute the independent overlap quadratures. The machine-readable results retain both mode contributions, every trajectory, the per-group errors against each baseline and the input checks.
