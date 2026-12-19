# What can an input identical at every position reveal?

**Result.** A wave prepared uniformly in spatial coordinates can reveal an unoriented modular product through the mean field. One factor is a parameter of the graph. The other is the wave prepared around its internal counter. This is a measurement of the propagation rule. It does not recover the two independent smooth senders lost in the other test.

## Setup

Use m counter values, long step m and a shift qx of the counter on each y step. Prepare u = β cos(2πrz/m) at every position, β=.2. There is no initial neutral wave. The dynamics preserve u = A(x) + d(x) cos(2πrz/m) up to the common four-tick background. In this coordinate choice the input has no spatial variation. A y edge still changes its value. A specific internal phase reference, a known launch time and a uniform mean over all sites are required.

Let k = qr mod m and Dᵢ = 2K[1−cos(2πki/m)], K = .20890894205034952. The two opposite y edges produce exactly this factor. Write L for K times the positive cycle Laplacian and H=L+diag(D). The initial state and every update depend on q,r only through D, provided the counter wave has zero mean and mean square one half. The mean therefore cannot distinguish k and −k. For k=0 the uniform state gives no neutral response.

## Why the sixth power of time?

Use the bounded finite-time averaged equations derived in R293. Let e run over 1,η,η,1 as in uniform.cpp, Z be the mean of 1/(eᵢ eᵢ₊₁), and λ, μ, ν be Z times the mean of e², e³ and e⁵ respectively. Use brackets for the spatial mean. At first order in coupling g the charged amplitude is β cos(t√(λH))1. Summing neutral forces cancels the divergence terms. With M = ⟨A⟩,

    M'' = g μ ⟨d H d⟩/2 + O(g³).

The first two moments ⟨D⟩ and ⟨D²⟩ are the same for all nonzero k of order above two. The next moment is ⟨D L D⟩ + ⟨D³⟩. The first term measures correlations across neighboring positions. The second measures the distribution of individual values. Multiplying out cos² and integrating twice places this moment at t⁶.

For the finite-g coefficient, with products of vectors taken site by site,

    A = g μ β² D t²/4 + O(t⁴)
    d = β[1 − λD t²/2 + (λ² H D + g² μ² β² D²)t⁴/24] + O(t⁶)
    M'' = g μ [⟨d H d⟩/2 + ⟨A L A⟩] − 3g ν β² ⟨D A²⟩/4 + O(t⁶).

The last term comes from expanding the derivative of the saturating interaction. Thus for the difference from k=1 at the same m, with m>3,

    ΔM/t⁶ = a Δ⟨D L D⟩ + c Δ⟨D³⟩ + O(t²)
    a = g μ β² λ²/180 + g³ μ³ β⁴/480
    c = g μ β² [λ²/3 + g² μ²(β²/12 − 3νβ⁴/(32μ))]/60
    Δ⟨D L D⟩ = 4K³[cos(2π/m) − cos(2πk/m)]
    Δ⟨D³⟩ = −2K³ if 3k = 0 mod m, otherwise zero.

The exception follows from 4 cos³ x = 3 cos x + cos 3x. At order three the last cosine is identically one. Here the order is the least positive number of repetitions of k that returns to zero.

## Failed forecast and test on new counter sizes

The original protocol omitted the cubic moment difference. At time .2 it misclassified 24 of 212 nonzero pairs across m=5,7,9,11. All failures had m=9 and k=±3. The issue was identified during analysis. The corrected formula recovered every class up to sign, including in direct time stepping at n=256 and 1024. At time .8 the corrected short-time decoder still missed 20 cases at m=11.

We then fixed the new formula before running sizes 15,21 and 27. With q=1, all 60 nonzero r labels were decoded up to sign at time .2 in the averaged equation. Those are 30 distinct classes within their respective sizes. The largest relative error in nonzero contrasts was below .73%. The original formula missed six labels. The entire spread within each size was only about 3 × 10⁻¹¹. No noise tolerance is inferred. The reference is the k=1 response, which requires calibration or prediction. For the larger sizes only the averaged equation was used for the decoder. Full real-site tests at n=1 for m=5,9,15 independently checked the reduction at time .8 to 3.33 × 10⁻¹⁷.

## A controlled near-degeneracy

At m=12 compare k=4 to k=3. The neighbor term increases by 2K³ and the cubic term decreases by 2K³. Their leading coefficients agree at first order in g. Only a g³t⁶ term remains at sixth order. With g=.032 and t=.1 the actual difference exceeded this term by a factor of 54.2. Extrapolating the ratio to zero time from .1,.2,.4, canceling t² and t⁴ bias, gave 1.00385. At g=.25 and .5 this gave 1.000119 and .999998. The smallest signals require care with floating-point cancellation.

A subsequent calculation explains why the sixth-order forecast alone performs poorly. The two fourth moments ⟨(H D)²⟩ are 108K⁴ and 112K⁴ respectively. The cos² series therefore adds g μ β² λ³ K⁴ t⁸/630 at first order in g. At .1 this accounts for the residual to .16% and at .2 to .66%. The order of the limits in weak coupling and short time matters for which term dominates.

Run sh replay.sh for both studies. The two numerical time integrators share the reduced force. full.cpp instead applies the original site rule. Protocol hashes document the saved versions and do not certify timing externally.
