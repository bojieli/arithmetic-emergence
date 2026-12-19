# Does the clock difference survive a weaker field?

**The difference is present in the linear response of a nonlinear clock.** The discrepancy scales almost proportionally with the applied field. Its absolute size tends to zero as the external disturbance vanishes. The response coefficients still differ.

[The graph comparison](../../round1127/similarity/report.md) matches all scales, including the external pulse and detector in each carrier's own units. Here the only additional change is the amplitude of the applied field. For each input take half the difference of the two signed responses, then subtract light from heavy. Express each result in ppm of time after normalization to the original .001 field. A peak is the signed rate with the largest magnitude over the integer intervals spanning at least 1000 units within 5000–8000.

| Applied amplitude | Fast transition peak | Slow transition peak |
|---|---:|---:|
| .001 | −4.0885 | +2.3030 |
| .0005 | −4.0887 | +2.3043 |
| .00025 | −4.0891 | +2.3049 |
| Infinitesimal response, monotone inverse | −4.1010 | +2.3119 |
| Infinitesimal response, cubic spline inverse | −4.0894 | +2.3053 |

The original contrast predicts the two weaker cases within .007 ppm on **every** eligible interval after normalization. This passes the [frozen limits](protocol.md). Unnormalized peak magnitudes at .00025 are about 1.02 and .58 ppm.

## First variation

Differentiate the complete discrete radial dynamics around the quiet, evolving clock. If the nonlinear force is −X K(X²)/2 then its directional derivative is −Y K(X²)/2 − X K(XY). The neutral incident perturbation supplies the initial Y and its velocity. The first variation of the unwrapped phase is −Im(δq/q), with the launch offset removed. Multiply by the derivative of the quiet inverse calibration at the measured phase. The stored quiet complex readings agreed with the independent run to within 7 × 10⁻¹³.

Changing the phase interpolation reduces the weak-input discrepancy from the tangent solution from about .017 ppm to at most .00234 ppm at .00025. This [secondary check](interpolation.md) addresses sensitivity to the derivative at the sample knots. A display bug originally printed the ending index relative to 5000. The corrected scorer recomputes each extreme rate from both reported absolute endpoints and checks their duration. The numerical rates were unaffected.

The calculations assume a spherical smooth model at h=1 and dt=.05, with a prescribed central input and calibrated quiet twins. The graphs have identical fundamental responses around a neutral vacuum. A quiet rotating object provides a nonlinear background with additional modes. Its response need not have the vacuum degeneracy.

Run `sh run.sh`, `sh tangent.sh`, then `sh verify.sh` here with the R1121 and R1127 references. Primary measurements (`score.log`) · Cubic interpolation (`spline.log`) · [Tangent solver](tangent.cpp).
