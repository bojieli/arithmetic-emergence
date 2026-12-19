# Field calculation and audit

## Equation and readout

Use e=1/8, measured tick Δ=.025, K=.20890894205034952, k=K/64 and J=1+K−k. The bare Laplacian is (3/d)(kL₁+JL₅), as in the equal-total-weight comparison of [R110](../../round110/axes/report.md). The upper spectral bound C=12(1+K) is independent of d. Define r=1+.04[.2 log(84.79318771573914)−.8] and g=(1,r,r,1) repeated. With λ a bare eigenvalue and x=.04λ, the free scalar update for displacement u and rescaled momentum p is

    pₙ₊½ = pₙ₋½ − x gₙ² uₙ
    uₙ₊₁ = uₙ + pₙ₊½/(gₙ gₙ₊₁).

This is the derivative of the nonlinear update about zero displacement. The displacement impulse has unit amplitude on the measured counter after normalization. The largest cases use this derivative alone. Finite-strength tests are listed separately.

Let Yₙ=gₙuₙ. Then Yₙ₊₁+Yₙ₋₁=(Aₙ−x)Yₙ with Aₙ=1+gₙ₊₂/gₙ. Write A=1+r, B=1+1/r. The determinant of the four-step transfer is one. Multiplying its four factors gives half trace

    T(x)=1+[(A−x)²(B−x)²−(A+B−2x)²]/2.

On λ∈[0,C], |T|≤1 by the [R144 polynomial certificate](../../round144/dimension/methods.md). Set θ=arccos T. With p₋½=0 we have Y₋₁=Y₀=1. Since A₋₁₋ₙ=Aₙ, the recurrence gives Y₋₁₋ₙ=Yₙ. The two-component vector (Y₀,Y₋₁)=(1,1) evolves by the jth power Mʲ of the four-step matrix. The negative-time state is its component swap. The determinant-one identity Mʲ+M⁻ʲ=2cos(jθ)I gives (u₄ⱼ+u₄ⱼ₋₁)/2=cos(jθ) on each mode, since both g values are one. Linear superposition gives the corresponding spectral average at the source.

For the point source, the average uses the normalized spectrum by vertex transitivity. A cosine source in the counter gives the corresponding real character pair, since counter translation commutes with the linear dynamics. The diagonal return in each complex character is spatially uniform by translation with a compensating phase. Character conjugation gives equal returns. For a point launch the three real-channel records combine as (U₀+2U₁+2U₂)/5. Direct evolution of the actual single-counter impulse independently tests this relation.

## What a temporal filter measures

Expansion at λ=0 gives θ²=aλ+O(λ²), with a=.64[(1+1/r)/2]²(1+r²)/2. Periodizing a Gaussian in θ and taking its Fourier coefficients shows that the infinite j sum divided by its zero-angle value has multiplier

    Σₙ exp[−t(θ+2πn)²/a] / Σₙ exp[−t(2πn)²/a].

All sums over n here run over integers. The coefficients follow by integrating the Gaussian over the real line after combining the translated intervals. The truncation to j≤224 has absolute effect bounded by twice the omitted normalized mass, since |cos(jθ)|≤1. For t≤256 that bound is below 10⁻¹³ by the Gaussian tail integral. The implemented filter is the finite sum. At low λ its principal term is close to exp(−tλ), but the two observables need not be identical. No diffusion equation is integrated to obtain a field record or a decision. R207 return values enter only the post hoc comparison.

For a single smooth band with θ proportional to |p| near zero, the low-frequency integral scales as t^(−d/2) by p→p/√t. This requires many available low frequencies before finite-volume saturation and negligible contributions from the other bands. In a gapped sector an exponential factor can change the apparent exponent. In the entire finite graph the smallest eigenvalues eventually dominate. We make no asymptotic infinite-volume estimate from five observed slopes.

[estimate.py](estimate.py) reads the normalized traces alone. The two-scale decision uses log ratios for t=1 and 2. The error test bounds each R between its recorded value plus or minus 10⁻⁷. Subtract that error from the numerator and add it to the denominator for a lower bound, and reverse for an upper bound. The bounds are conservative because samples enter several filters. The launch normalization is known. Unknown gain error in the normalization is outside this test.

## Distinguishing a prior on degree from observed scaling

Let M₁,M₂ be the raw spectral moments of the bare Laplacian at the source. Two kicks for the two-slice launch yield

    M₁ = r(1−u₁)/.04
    M₂ = r[u₂−u₁+.04(1+r⁻²)M₁]/.04².

The first moment is 6(k+J) for every d. The variance equals the sum of squared couplings to distinct neighbors. If all directed links end at distinct spatial neighbors, M₂−M₁²=18(k²+J²)/d. A short or fifth step followed by its inverse restores the counter, so this holds for all four source profiles. The nominal estimate solves this equation for d. The equality depends on the imposed isotropic family. Unequal weights would instead measure an inverse participation ratio of those weights.

When s axes have coincident positive and negative fifth neighbors, their weights add before squaring. For the periods tested here the resulting variance is (3/d)²[2d(k²+J²)+2sJ²]. In the ordinary L=10 graph s=d−1. In the sheared graph the two W destinations differ by L in x, so s=d−2. This explains the biased estimates. In particular the nominal estimate on the sheared L=10 three-axis graph is just above 2.25. Finite perturbations can cross a threshold. The record in results.txt (`results.txt`) uses unrounded values for decisions.

## Computation and independent checks

[basis.py](basis.py) uses the [R207 magnetic decomposition](../../round207/growth/methods.md) with counter harmonic 0, 1 or 2 and exact reflection multiplicities. [linear.cpp](linear.cpp) combines the planar eigenvalues with line spectra and W parity shifts for the two wraps. It collects the local spectral measure on a grid λ=C(1−cos ξ)/2 using 16-node Lagrange interpolation in ξ, reflecting at both endpoints. On this grid it explicitly applies every kick and drift and sums the displacements. The observer only receives the result at the source.

For the cosine moments there is an interpolation bound independent of the number of graph vertices. Each cos(jθ) is a degree ≤4j polynomial in λ and a trigonometric polynomial in ξ bounded by one. Its cosine coefficients are bounded by two by integration, so its sixteenth derivative has magnitude ≤2·896¹⁷. For grid spacing h=π/16384, with eight interpolation nodes to either side, the error is at most 2·896¹⁷ h¹⁶(8!)²/16! <8.1×10⁻¹⁴ in exact arithmetic. Nonnegative spectral averaging and the normalized filter preserve the bound. This argument bounds the paired moments. verification.json (`verification.json`) separately compares entire scalar histories at 8,192 and 16,384 intervals for L=10,20 and d=3 L=320. Maximum discrepancy was below 1.7×10⁻¹⁴. The independent full L=10 linear graph loops agreed within 3.6×10⁻¹⁴. These are floating-point checks, not interval arithmetic.

[direct.cpp](direct.cpp) uses the graph and nonlinear update directly from [R207/echo](../../round207/echo/cover.cpp) with its old main removed during compilation. The initial update index is four for a full kick, zero for the original half kick. Checker phases match exactly. Two amplitudes .01 and .47, γ=.032, both wraps and all four source types give 16 finite-strength histories for the symmetric launch. The nonlinear impulse need not equal a sum of independently evolved counter modes. We evolve it explicitly.

In the [larger neutral check](large.md), counter independence and ordinary-wrap reflection symmetry in each spatial coordinate permit exact reduction to (L+1)(L/2+1)² spatial sites. [neutral.cpp](neutral.cpp) keeps both links at a reflecting boundary and the full nonlinear filtered force. At L=10 all three tested neutral histories agree with unreduced runs within 4×10⁻¹⁵ through 160 ticks. At L=80 the free folded trajectory agrees with the spectral one within 2.2×10⁻¹⁵. For t≤8 the 40-moment filter changed the free early exponents by less than 10⁻⁹. This shorter experiment makes no assertion about later nonlinear motion.

## Correcting the R207 launch convention

After observing the half-kick mismatch we specified a [change of basis](conversion.md). The original centered launch gives Y₀=1, Y₁=r−x/2. Thus

    xY₀=2rY₀−2Y₁
    xYₙ=AₙYₙ−Yₙ₋₁−Yₙ₊₁   for n≥1.

These identities define multiplication by x on polynomial coefficient vectors in the Y basis. Starting from 1 and T(x), generate Cⱼ₊₁=2T(x)Cⱼ−Cⱼ₋₁. The coefficients of Cⱼ express cos(jθ) as a linear combination of the measured Y₀,…,Y₄ⱼ. Multiply coefficients by the known g factors to operate on observed u. [convert.py](convert.py) combines the coefficients with the fixed Gaussian weights before reading a trace. The maximum absolute coefficient sum was below 1.004 on the tested windows. Hence this change of basis is well conditioned for these filters even though generic recovery of high polynomial moments can be ill conditioned. The exact relation requires linear dynamics. Agreement at the two nonzero strengths is empirical.

## Files and replay

Run `./replay.sh` with C++17, Python 3 and system LAPACK. key.txt (`key.txt`) rows are L,d,wrap,counter,amplitude. Counter −1 means a point impulse and amplitude zero denotes the linear derivative. Each matching row of records.txt (`records.txt`) contains samples from 0 through 896. The randomized order keeps the labels separate from inference. estimates.json (`estimates.json`) preserves this order. large.txt (`large.txt`) columns are L,strength,half-kick flag,maximum reference difference if applicable,decision and the early slopes. In conversion.json (`conversion.json`) arrays contain the maximum difference of filtered responses from the two-slice launch and the two corrected early slopes. The protocol hashes check local files and do not constitute independent registration.
