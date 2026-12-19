# R360. Reading the square increment through one scalar per detector

## Result

A local device can pool all five channel values into one real number. Two such numbers, one at each receiver, suffice to test whether f(x+1)−f(x) is a constant nonzero residue modulo five. The experiment requires a known link strength ρ, a controlled point impulse and the specified update. Each device must still sense all five components internally. It needs neither a label ordering nor a common calibration across devices.

At tick four, for the receiver at (±1,1,0), let Sⱼ be the sum of jth powers of deviations from the mean of its five readings. Measure

    Q = 30 S₃²/S₂³,     C = (1−Q)/(12.5 ρ⁴).

Reject a zero denominator. Require .023 < C < .040 at both sites. This replaces five separate output channels per site with one pooled statistic. Variance alone cannot work under independent unknown gains. Both an affine example and a nonaffine example such as 01001 have strictly positive variance at both sites. Scaling their gains matches both variances exactly. The same argument applies to any single homogeneous statistic of nonzero degree with matching sign. It does not apply to a degree-zero ratio.

## Model and assumptions

See point.cpp for the actual update, bounds.md for its finite-time estimates and parent.md for the earlier hidden-link study. Those companion notes describe the previous experiment and its own decision rules. Here the two initial slices contain amplitude A at one site on one label, with 0<|A|≤.1. The periodic cubic side N≥10 is divisible by five. Each positive y step adds f(x) to the label, a positive x step leaves it fixed, and the square increment is their order-dependent difference. The label gauge sets f(0)=0. At each site accept arbitrary label permutation, nonzero signed gain g, common additive offset and component errors ≤.025 |gA|ρ⁴. The link is ρ=.04 K₀/d² with K₀=.20890894205034952 and d≥1. If ρ is unknown, the ambiguity demonstrated in parent.md for these two sites still applies.

## Why asymmetry is sufficient

The first two transverse routes carry the same weight and reach labels 0 and f(±1). A zero incident increment gives only one dominant component. In that case Q>1 by the concentrated-vector bound in proof.py, which forces rejection. If both incident increments are nonzero the symmetry argument in parent.md makes the base pair equal. Four additional contributions of order ρ⁴ determine whether the three smaller components are sufficiently dispersed. For this derivation remove the gain, offset and signed amplitude, which leave Q unchanged, and orient the two dominant entries upward.

Let Dρ² be the difference between the upper-pair mean and lower-triple mean, including measurement error. Subtract each group's own mean and divide residuals by ρ⁴. Denote their squared sums by Vₕ and Vₗ and their combined cubed sum by T. For ε=ρ²/D define

    x = (5/6)(Vₕ+Vₗ) ε²,
    y = (7.5 Vₕ−5 Vₗ) ε² + (25/6) T ε³.

Expanding the two centered power sums gives the exact identity Q=(1+y)²/(1+x)³. The first signal is quadratic in the within-group differences. In particular

    | C − (Vₗ−Vₕ)/D² | < .000023.

To check the remainder, bound each residual in absolute value by 4.2. In the numerator use 3x−2y+3x²+x³−y², bounding the cubic correction to y separately. The error from replacing the denominator by one is bounded using (1+x)³−1. proof.py applies these bounds using rational arithmetic.

## Refining the finite-step bounds

The original rough bounds need tightening. For the linear mean propagation write the first three effective operators as diagonal constants plus a common nonnegative off-diagonal O of row sum ≤.291. The equal predecessor gives first constant in [.705,.715], and the next two are in [1.705,1.715]. Call these constants b₀,b₁,b₂. At tick three the homogeneous product is

    (b₂+O)(b₁+O)(b₀+O) − (b₂+O) − (b₀+O).

Bound the four polynomial coefficients separately before taking absolute row sums. Add absolute nonlinear remainders from bounds.md, propagated by at most 2.004²+1, 2.004 and 1 respectively. The resulting tick-three mean is below .050. The analogous second-step product minus identity puts tick two below .060. The link correction consequently has magnitude below .004 throughout. Each of the four additional contributions in units ρ⁴ is now in [.98402,1.01610].

For two nearest transverse steps, paired non-transverse off-diagonal moves must cancel the displacement. The first has absolute row sum below .291 and at most two choices can close it, each ≤.049. A negative contribution requires a W shift of four, whose return coefficient has magnitude ≤.0008ρ. Keeping the same union bound for a non-nearest transverse substitution as in bounds.md yields 9.1935 < D < 9.8250 after including all remaining terms and errors.

For each receiver the three smaller entries have sorted path counts among 011,012,013,022,111,112. Each count represents a sum of that many contributions in the interval above. The missing counts land on the dominant pair. Pairwise differences of each sum incur at most .05 error. Within any group of size k, the squared deviations sum to the sum of all pairwise squared differences divided by k. The exact bounds in proof.py then give

* Counts 022 imply .02537 < C < .03428.
* Counts 013 imply C > .04434.
* All other counts imply C < .02120.

For example, 012 must place one contribution on a high label, which increases Vₕ and lowers C. Both sites show 022 exactly for the four normalized nonzero affine rules, as shown in parent.md. A further absolute error up to .0225ρ⁴ in reported Q preserves the decision.

## Precision check on archived waveforms

This was a new sensor analysis of the same 11,514 simulations as R358. It adds one seeded gain, offset, permutation and error realization per waveform. The decision interval was fixed before rescoring. Decimal arithmetic with 64 digits had zero errors on both versions. Direct binary64 evaluation failed every target at d≥8. Even rounding a high-precision Q to 16 decimal places caused 294 false acceptances among the 3,774 alternatives at d=8 on each version.

The arithmetic can be rearranged locally. stable.py separates entries by the overall mean, rejects the single-dominant case, then uses the exact group formula above. It evaluates the expanded numerator after removing ρ⁴ before transmission. This binary64 version had zero errors on both sets. It uses the five readings internally and transmits C. It cannot restore the information from Q after Q has already been rounded. Very large offsets that erase component differences, a fixed noise floor, or insufficient resolution at larger d can still invalidate recovery. These results do not infer a five-state algebra from arbitrary scalar time series.

Run sh replay.sh for the rational bounds and scores. FULL=1 sh replay.sh reruns the C++17 simulator. In summary.txt the columns after the initial list of target ranges are method, d, perturbation indicator, target count, alternative count, false rejections and false acceptances.
