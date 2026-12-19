# A second receiver still works with separately fitted launches

The R341 result survived an additional uncertainty. Each rule can now choose its own launch spectrum, so a decoder no longer needs to know the true W profile or to enforce identical profiles between hypotheses. Within each rule a single W profile still governs all its measured harmonics at both sites.

For signed spectra of total variation at most two, considering all 168 alternatives and harmonic assignments, the numerical bounds on the smallest maximum discrepancy are 16.837 to 20.441 millionths using the two charged pairs. Adding the neutral channel gives 17.905 to 20.441 millionths. Both exceed the two-millionth midpoint ambiguity threshold. Thus the neutral measurement is unnecessary at this error level and under these assumptions. The overlapping bounds do not justify a claim of strict improvement. For nonnegative spectra the corresponding bounds are 16.837 to 23.043 and 17.905 to 23.074 millionths. The lower estimates use half-unit samples from 0 to 32. The upper estimates cover every real time on the interval.

In contrast a single receiver still admits R341's common-profile examples. Even the neutral observation cannot separate two such examples because it agrees exactly when profiles are equal. The new comparison continues to assume synchronized time, known relative receiver gain, known W separation 8, zero initial velocity, a prepared transverse grating and profiles even about the same origin. Both receiver outputs are normalized by the initial origin value. Their amplitudes are permitted to exceed one when the total variation is greater than one.

## Why independent profiles change the problem

Let A(k),B(k) be the measured vectors for each rule at one frequency. At the origin each component has the cell spectral form

    ∫cos(t√(c²k²+μλ)) dM(λ).

At the displaced receiver multiply this expression by cos(8k). Each probability spectral measure M is computed from the cell Laplacian at the specified harmonic. We take c²=α(1+K₀), μ=αK₀. For a vector w of weights with absolute sum ≤1 let

    L(D)=(1+V)min D /2 − (V−1)max D /2.

Every signed spectrum here has integral one, variation ≤V, and hence is a difference of two positive spectra with masses (1+V)/2 and (V−1)/2, allowing overlapping masses. With the same profile on both sides the weighted lower bound was L(wᵀ(A−B)). With independent profiles each integral needs its own worst case. The new lower bound is

    L(wᵀA) + L(−wᵀB).

A separate w is allowed for each alternative and harmonic assignment. We first fit weights at trial frequencies by a linear program, then evaluate their inequality over the entire interval 0≤k≤2. We bound the minimum across comparisons. Allowing higher variation or dropping a channel can only reduce the true minimum. We therefore reuse valid bounds in the appropriate direction across nested tests. The raw and strengthened numerical results appear separately in scores.txt. The threshold search stops early on many comparisons, so raw bounds can be loose.

## Numerical checks

For each comparison use degree-12 Lobatto interpolation and Bernstein coefficient bounds on intervals of length .04. The order-m derivative bound for one column in k is (1+4μT²)(cT+8)ᵐ with T=32, from the cosine shift representation in R338 and the product rule. Multiply by 2V for the two signed integrals. The nodal product bound 2⁻²³ on the unit interval gives a remainder at most 2V(1+4μT²)(.04(cT+8))¹³ 2⁻²³/13!. Upper witnesses use frequencies spaced by .025 and time interpolation on intervals .125 with factor 2V and derivative scale √(4c²+8μ). All estimates include these analytic remainders. Floating point arithmetic is not interval certified.

Separate complex 25-site Taylor propagation agrees with spectral calculation to within 3×10⁻¹⁴ on every witness frequency and time grid. Direct checks of the three weakest dual scores per panel also use 60 additional frequencies. In the V=2 example including neutral, 01234 and 01214 use profiles of relative mean gradient energy 3.624 and 3.646, with peak magnitudes approximately 1.465 and 1.237. The larger of their differences across all three harmonics is at most 20.441 millionths, which also bounds the discrepancy when neutral is removed.

Use sh replay.sh for standard-library score checks. FULL=1 sh replay.sh reruns numerical optimizations and both direct propagation checks using NumPy and SciPy.
