# Unknown initial drift can hide a clock response in the difference channel

With zero initial drift, even the full set of axial frequencies admits a certified small ambiguity for the linearized detector. With unknown initial drift, two freely evolving profiles can differ in the target P by over 5×10⁻⁶ while the complete history of the counter difference D lies well inside one specified noise unit. The receiver also has access to a second observable, the sum of the two cosine returns. This test deliberately isolates what D alone can establish.

## Controlled change

As in R230, the probe starts with both counter cosines, repeats every five transverse sites and has zero axial momentum. A single receiver at W=0 records D after every update through physical time four. The target P is the weighted time-average of the local filtered interaction. In the linear regime, the associated RMS frequency shift is −P. The neutral field now starts at displacement a(W), with increment u(W)/(20d). The sum of the absolute cosine coefficients of a and u is bounded by .003 per state. Trials use the original m=0,…,20d−3 band and all m=0,…,260d. Frequencies beyond that are redundant on the discrete real cosine basis.

## Bounds from the linearized law

Define s=√(8/5)×10⁻⁸. The R230 calibration used independent raw counter noise of 10⁻⁸ relative to the pulse, including an independent vacuum record. For a pair of histories differing by at most s in detector Euclidean norm and zero initial drift, a recalculated linear estimator certifies |ΔP| below 1.10×10⁻⁷ at all three resolutions on both frequency sets. Keeping the original R230 weights without retraining gives at worst 2.30×10⁻⁷ on the enlarged frequency band.

With drift, the recalculated upper bounds range from 1.09×10⁻⁵ to 2.35×10⁻⁵. These weak bounds do not by themselves establish a failure. We used the component of the target gradient left unexplained by each linear estimator to choose two opposite disturbances, then evolved them independently under the nonlinear neutral equation. The infinitesimal charge probe feels the resulting field through every transverse and axial link.

## Direct finite examples

In the original band, at d=1,2,3 the P differences are 7.275, 7.057 and 6.504 in units of 10⁻⁶. Detector distances are .1257s, .01472s and .003575s respectively. In the full band the differences are 5.714, 5.335 and 5.209 in the same units, at distances .008392s, .001121s and .000921s. Every tested drift pair crossed the prespecified ambiguity threshold. In the six zero-drift examples, P differences remained below 5.41×10⁻⁸. Direct integration and tangent predictions of these differences agreed within 2×10⁻⁶ relative.

These deliberately selected pairs establish poor worst-case accuracy for D alone in this expanded class at the chosen noise level. The distance criterion compares the complete deterministic signals in units of the noise of a single detector coordinate. It does not describe the population frequency of such preparations. The exact statements about local uniqueness in R230 and the finite-error statements here are distinct.

Run `sh replay.sh` with Python 3 to verify the archived choices, generate the integer interval certificate and check all example scores. Set `FINITE=1` with NumPy installed to rerun the nonlinear examples in a temporary directory. The certificate refers to the linearized law only.
