# Can the tuned carrier source its own long-range mode?

**Yes, through phase-matched waves. Energy alone cannot set the source.** In the unforced rule, a pair of coherent perturbations produces an ordinary low-frequency source at second order. Its sign reverses under a symmetry preserving the checkerboard and all even energy measurements. This excludes any universal nonzero source proportional to energy for this signed mode. The exact stationary quadratic resonance also requires much finer momentum spacing than the 150³ experiment provides.

## Symmetry first

Use the [four-tick tuned branch](../../round72/topband/report.md) with dt = .2, κ = .20890894205035, C = 12(1+κ), σ = (−1)^(x+y+w) and background σU. The repeating half-cycle U is (A,B,−B,−A), followed by its negative. Here A = 84.7931877157 and B = 35.2099836486. The periodic temporal ground eigenvector at zero spatial eigenvalue is e = (1,r,r,1), r = 1.00352172165. The normalization is e₀ = 1.

Combine one spatial translation with sign inversion of both field slices. This leaves the background fixed. It maps any ordinary uniform response to its negative and translates then negates a spatially varying response. Energy translates without that sign. The statement holds exactly for the unforced nonlinear rule. In the neutral sector any visible translation suffices. On the full right-edge graph one uses a left translation preserving the edge permutations. Thus for every localized perturbation there is an equally energetic partner whose ordinary signed source is reversed up to translation. The same applies to a moving packet. An ensemble invariant under this symmetry has zero mean signed uniform response, although its variance need not vanish.

This argument concerns the linear signed channel that exhibited the static pole. It leaves open interactions of selected objects carrying correlated signs or different composite observables. No external drive or sign-breaking term is used.

## How an intrinsic source appears

Writing u = σU + v, the nonlinear remainder after subtracting the tangent update is

    R = .1 σ v²/U − v³/(30 U²) + O(v⁴).

The ordinary source is measured as the time average of e times the spatial mean of R. This is directly dynamical. With w the spatial mean of v and W_n = e_n w_(n+1) − e_(n+1) w_n, the recurrence gives W_n − W_(n−1) = dt² e_n mean(R_n). A constant source at zero momentum causes secular response. It does not produce a bounded static field in finite volume.

There are two simultaneous selection rules at second order.

1. Spatial averaging inserts σ between the perturbations. Because σ L σ = C I − L, only complementary eigenvalues λ and C−λ can pair. A single traveling low mode or an incoherent sum has no persistent uniform quadratic source.
2. U changes sign every four ticks while e repeats. With θ(λ) in [0,π] the Floquet phase per four ticks, a static contribution requires θ(λ) + θ(C−λ) = π. A difference of phases cannot reach π since the upper edge at C has θ(C) < π. This reasoning assumes bounded Floquet waves and excludes an initially excited secular solution.

Equivalently the sum of the two four-tick transfer traces vanishes. A trace is quartic in λ with positive leading coefficient. The symmetric sum is a convex quadratic in λ(C−λ). It is positive at λ = 0 and negative at λ = C/2. Therefore there is exactly one root in [0,C/2]. Numerically λ* = .00030570929739. The two phases are .01398770758 and 3.12760494601.

The 150³ graph cannot realize this pair. Nonconstant neutral modes have λ ≥ 4κ sin²(π/150) > .000366. A nontrivial counter Fourier character makes at least two unit translations X,Y commute up to a nontrivial fifth root ζ. On a unit vector f,

    2 sin(π/5) ≤ ‖(XY−YX)f‖ ≤ 2(‖(X−I)f‖+‖(Y−I)f‖).

Thus the short-step contribution alone gives λ ≥ κ sin²(π/5)/2 > .036. The finite-volume exclusion concerns an exactly static spatial mean at quadratic order. Finite beats and higher-order processes are separate.

## Size and phase of the response

On an infinite neutral axis write λ(k) = 4 sin²(5k/2) + 4κ sin²(k/2) with k in radians per microscopic site. The resonant low wave has k = .00348243277 or 1804.25 sites per wavelength. The complementary high wave has the full checkerboard factor and momentum offset −k. For normalized four-tick waveforms a,b starting at one, take the real disturbance

    ε Re[a_n exp(ik w)] + ε σ Re[b_n exp(−ik w + iφ)].

Its projected source divided by ε² is Re[K exp(iφ)] at resonance, where K = mean over four ticks of .1 e_n a_n b_n/U_n. The value K = .0008163363 − .0005474669 i gives maximum magnitude .00098291654. Randomizing the relative phase cancels the expectation. With phase mismatch Δ the complex average over M blocks is multiplied by the geometric sum M⁻¹ Σ exp(i j Δ), j = 0,…,M−1.

The resonance is not confined to the forbidden uniform forcing of a finite box. On the infinite axis vary the high offset to −k′ and solve the same temporal matching condition for k. The stationary output has small momentum q = k−k′. For k′ = .99 or 1.01 times the original resonance, λ(q) ≈ 3.02 × 10⁻⁸ and |K| ≈ .000983. The projected response in a linear periodic particular solution then scales as K/[λ(q) mean(e²)]. This calculation prescribes the leading perturbative waves. It cannot be extrapolated at fixed amplitude to arbitrarily small q because backreaction then matters.

## Direct unforced checks

The full neutral equation reduces exactly to two transverse parities times an even W ring when fields depend on x,y only through their combined parity. The simulation evolves the deviation through the exact logarithmic remainder using log1p. Subtracting the background analytically avoids loss of precision. The diagnostic energy uses gradient and potential on the current slice and a backward difference velocity. It is an initial matching statistic, with no assumption of exact energy conservation by the integrator.

* On 1,804 sites at ε = .001 after eight blocks the maximum-phase source coefficient is .00098291735079, compared with the finite-window prediction .00098291735110. A phase change of π reverses it. A shift of π/2 gives −6.68 × 10⁻⁹. Individual-wave controls at ε = .01 have magnitudes below 4 × 10⁻¹⁸. The peak-phase error decreases by about 100 per tenfold amplitude reduction from .1 to .001.
* On 150 sites the predicted phase mismatch is .14856 per block. The measured coefficient changes from .00087384 after eight blocks to −.00005915 after forty and −.00003253 after two hundred. The first-order waves predict these values to within 3 × 10⁻¹². Long finite beats can imitate a steady source over a short observation.
* For standing superpositions, opposite phases give ±.00194795 over eight blocks. This is a finite-window result containing additional beats. For windowed waves on a 16,236-site ring use nine wavelengths and an envelope [(1+cos(2πw/N))/2]⁸. Its Fourier support excludes a direct initial uniform component. Opposite symmetry partners have initial per-site energies 52913.468517374 and 52913.468517375, and coefficients ±.000137551247. The background dominates the total energy. Equality follows exactly by symmetry. The mean motion is ±2.89527 × 10⁻⁷ at the end of the run.
* The paired waves have group speed magnitudes 1.00414 and .00818 in physical units. Their envelopes separate. A plane-wave resonance does not imply a stationary localized self-sustaining source. The packet is localized only axially, and no autonomous bound object is demonstrated.

Run `shasum -a 256 -c preregister.sha256` and `python3 run.py` here. The standard-library script saves results.json with all settings and a Wronskian check. Small nonzero momentum and the expanded nine-wavelength packet are follow-up controls. The sign obstruction holds beyond these particular initial conditions.
