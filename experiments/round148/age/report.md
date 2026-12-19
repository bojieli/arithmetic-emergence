# A 1% clock test can miss an 18% error in time dilation

At the fastest launch in [R146](../../round146/focus/centroid.md), relativity predicts that 30 laboratory time units correspond to 29.201 along the measured path. The packet reads 29.376. This passes the 1% elapsed-time test. But the predicted **delay** is .799 and the observed delay is .624. The packet missed 22% of the effect being tested. With a wider momentum range the deficit settled near 18% across all four launches.

The measurements distinguish slowing from a clock that keeps laboratory time at the two higher wave numbers. They do not distinguish the exact square root from its leading small-speed approximation. A free continuum massive wave with the same initial spectrum reproduces the broad packet's discrepancy. This is a limitation of the proposed clock and readout. It provides no evidence against Lorentz invariance of the continuum wave equation.

## Which observation would falsify the claim?

Let t be laboratory time and βᵢ the speed, divided by c, from successive .1 displacements of the projected charge center. Define the accumulated path prediction τ, its leading approximation τ₂, and the predicted delay D by

    τ = Σ .1 √(1 − βᵢ²)
    τ₂ = Σ .1 (1 − βᵢ²/2)
    D = t − τ.

The phase is the accumulated negative argument change of the complex projected field along its measured center. To reproduce R146, invert the measured rest phase curve by linear interpolation. Call this indicated age A. The previous score was max |A − τ| / τ(30), taking the maximum from launch through 30. The additional signal score is (30 − A(30)) / D(30). One indicates full recovery of the predicted slowing, zero indicates none. These ratios are sensitive to small denominators. We therefore also report delays and phase differences directly.

For a hypothetical clock with A = t the previous score is D(30)/τ(30). At constant speed this falls below 1% whenever |β| < √(1 − 1/1.01²), approximately .1404. A pass can therefore occur with no slowing at all.

## The original four launches

Here k is an axial wave number, not a velocity. We reproduced all five archived ages, including rest, and signed endpoint errors to within 10⁻¹⁰. The moving results at the original cutoff are

* k = .05. Predicted delay .05240, observed .01485. The original score is .290%. No slowing would score .175%.
* k = .10. Predicted .20755, observed .16495. The score is .143%. No slowing would score .697%.
* k = .15. Predicted .45953, observed .37133. The score is .299%. No slowing would score 1.556%.
* k = .20. Predicted .79923, observed .62417. The score is .599%. No slowing would score 2.737%.

For the last two launches the observed ages themselves differ from laboratory time by a maximum of 1.238% and 2.081% of 30. A no-slowing interpretation therefore fails even if the 1% tolerance is applied to the measurements. At k = .20 the largest separation between τ and τ₂ is only .0111 time units, .038% of τ(30). The measured discrepancy of .1751 time units is about sixteen times this difference. No claim of resolving higher-order relativistic terms follows.

## Comparing angles without a fitted rate or a rest-clock inversion

If all preparations carry the same internal clock, their phase increments should agree at the same predicted age, even if that clock has a nonlinear relation between age and phase. For each proposed time rule we interpolate the accumulated angle directly at common predicted ages from 0 through 29 every .1. We compare all ten pairs among rest and four moving runs. We neither infer age from angle nor fit any phase slope or offset beyond subtracting each initial phase.

The root-mean-square pairwise discrepancy is .18328 radians at equal laboratory time, .03555 at equal relativistic age and .03327 at equal leading-order age. Removing all pairs involving rest or k = .10 gives .21504, .03713 and .03474 radians respectively. The small-speed expansion scores slightly better than the square root in both comparisons. These are deterministic correlated samples. The scores measure resolution and model mismatch. They do not imply independent observations or statistical significance.

For a deliberately flexible alternative, freeze the delay multiplier f at the k = .10 endpoint value, .794745, and use t − fD for all other launches. The largest absolute endpoint age discrepancy on the other three launches is below .090% of predicted age. Yet the phase discrepancy among those three held-out trajectories is .04109 radians, worse than the square root. An endpoint fit alone can obscure drift during propagation.

### Low-speed phase bias

At k = .05 the rest-minus-moving angle after 30 units is .01349 radians. The rest curve evaluated at the predicted age implies .04763 radians. The discrepancy of .03414 radians is comparable to the whole predicted signal. Reversing each of the four momenta changes the phase trajectory by less than 2 × 10⁻¹⁴ radians on the original grid. The bias is even under velocity reversal. Averaging the two directions cannot cancel it.

Increasing the momentum cutoff at fixed period changes the result substantially. At k = .05, M = 24, 36 and 48 give observed fractions .2833, .7975 and .8184. The M = 48 raw lag is .03984 radians against .04868. At k = .20 the fractions are .7810, .8230 and .8244. At L = 120, M = 48 the four fractions lie between .8184 and .8244. At L = 180, M = 72 they lie between .8183 and .8222. Both use component cutoff 2πM/L ≈ 2.513. Absolute endpoint values still depend on the box. For example, at .20 the predicted delays change from .8172 to .7496.

These tests vary the retained Fourier modes and period, with microscopic spacing and timestep held fixed. The original truncation was part of the launch. Adding more modes changes the prepared packet. The results concern the sensitivity to that preparation. They are not a proof of a continuum limit.

## A free wave reproduces the discrepancy

The microscopic simulation uses the original three-dimensional separable Gaussian launch with intensity momentum deviation s = .40, phase parameter μ = .75 and initial canonical ratio P/U = −.90i. It follows all five transverse magnetic bands. The axial path comes from the first circular moment of the projected signed charge. This is an external global measurement. The launch uses a prescribed focusing phase and displacement. We do not assume a Lorentz-transformed rest profile.

We replaced the microscopic band evolution with a single continuum massive oscillator at every retained momentum p. Its frequency is Ω = √(m² + c²|p|²), where m and c are the same limiting gap and speed used in the launch. The equations are U′ = H P and P′ = −Ω² U/H with H from the microscopic temporal cell. We retained the same initial spectrum and canonical ratio. The transfer through .1 uses analytic sine and cosine. Each field supplies its own measured center and rest phase. No extra delay coefficient is fitted.

On the original momentum grid this comparator gives .7777 of the predicted delay at .20, compared with .7810 microscopically. Its measured delay is .62440 against .62417. At .05 the two fractions are .28333 and .28331. The continuum calculation also gives .03625 radians of pairwise mismatch at equal relativistic age. The broad wave is therefore sufficient to reproduce the main bias. For a localized superposition the angle of a sum of waves can evolve differently from the phase of a single carrier following its group trajectory.

A separate one-frequency-sign control uses Ω = m + c²|p|²/(2m) and P/U = −iΩ/H. Its rest phase is nonmonotone, including a backwards increment of .114 radians, so a unique rest-age inversion is unavailable. This quadratic **dispersion** model is physically distinct from using the small-speed expansion of the **clock law** on the measured microscopic paths.

Narrowing s to .20 gave fractions .9751–.9796 at the original cutoff. The paths and predicted delays changed as well. This test concerns timing only and does not promise equal spatial concentration. Widening s to .60 caused the original 1% test to fail at .05 and .10 on that truncated grid. At .20, changing the canonical coefficient to .54 or 1.20 gave fractions .7275 and .7740. Selecting the exact positive-frequency eigenvector of the microscopic four-tick transfer gave .8311. An improved launch should be judged jointly on concentration and the recovered fraction of the delay.

## Reproduction

Run `sh replay.sh` with Python 3, C++17 and system LAPACK. It regenerates the solver and compares twelve trace files and all scores (`results.json`) byte for byte. `sh replay.sh --score` uses saved traces. The [protocol](protocol.md) specifies the initial comparisons and the [refinement](refinement.md) adds the two higher-cutoff tests after inspecting the low-speed discrepancy. Digest (`digest.log`) lists pairwise results and the four endpoint records for each case. Each endpoint row gives k, predicted delay, indicated delay, recovered fraction, original score, no-slowing score against τ, measured discrepancy against laboratory time, raw lag, predicted lag, signed age error, relative τ₂ separation and the signed held-coefficient delay residual divided by τ. Missing scores are marked −99 only in the digest.
