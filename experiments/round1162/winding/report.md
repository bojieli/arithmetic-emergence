# R1162 · Charge scaling for a pair of internal harmonics

The two injected labels determine the power of the fractional charge change. For **odd N=2K+1** with the first harmonic and harmonic k excited, set

    L = floor(K/k)+1
    p = 2L−2 − [k divides K or k divides N].

The bracket is one when either condition holds, zero otherwise. For clockwise launches with positive real initial displacements in Fourier space, the maximum fractional change on a fixed nonzero time interval scales as **Θ(Aᵖ)** as A tends to zero. The case k=1 denotes a pure first harmonic. The model and assumptions matter. In particular this result uses the signed Fourier generator and the polynomial potential below.

For example, on 15 sites the mixed launches k=5 and 6 give p=1 and 2. Three copies of 5 sum to 15. For k=6, the two inputs −6 and −6 generate mode 3 modulo 15. The torque can then involve 6+6+3=15. The four original inputs sum to zero. Looking only for sums of injected labels equal to 15 misses this leading contribution.

## Model and statement

Use the [R1157](../../round1157/odd/report.md) unit vacuum with real site variables X, Fourier coordinates q indexed from −K to K, and

    Ẍ = −X ⊙ M(X²)/2,     V = ⟨X²,M(X²)⟩/8,
    J = −Σₘ₌₁ᴷ m Im(conj(qₘ) q̇ₘ).

The brackets denote an average over internal sites. M is real symmetric circulant with eigenvalues λ₀=0 and λₘ=ωₘ²>0 otherwise. Assume ωₖ≥ω₁, as for the nearest-neighbor graph. Set q₀=1 with zero velocity. Launch q₁ and, if k>1, qₖ at fixed positive multiples of A, with q̇ₘ=−iωₘqₘ for these positive modes. Include their conjugates and no other perturbations. Then J(0) is a positive constant times A². The claim concerns ε=max |J(t)/J(0)−1| in continuous time, at fixed N, k and T>0.

## Counting the signed modes

For any injected set define c(j) as the shortest word length in its signed labels whose sum equals j modulo N. The empty word gives c(0)=0. Analytic dependence on small A on a fixed time interval and the convolution force imply qⱼ=O(A^c(j)). Each factor at degree a comes from a word of length a. This also follows by iterating the integral form of the acceleration. The signed rotation derivative of V keeps only quartets totaling ±N, since all potential terms sum to zero modulo N and 4K<2N. Hamilton's equations make J̇ proportional to this derivative. Hence a lower bound on the fractional power is

    min { c(i)+c(j)+c(l)+c(m) : i+j+l+m=N } − 2.

Only this bound is claimed for arbitrary sets. The following argument proves equality for {1,k}. The [enumeration](costs.py) and [formula](verify.py) agree for all 434 choices with odd N from 5 through 59.

### Which words can wrap?

Write d for total word length before dividing by the initial charge, and S for the raw signed sum of all launch labels in a +N quartet. L is the first length capable of passing K. We only need d≤2L since the quartet

    (0,(L−1)k,k,N−Lk)

uses at most 2L inputs, with the last mode produced from L negative k labels. At this budget |S|≤2Lk≤4K<2N. In particular a raw sum of two full cycles cannot give a competing route. The following cases exhaust S.

* S=0 requires at least one group of leaves whose raw sum is below −K to fold upward. Its complement must then sum above K. Each needs at least L leaves. Thus d≥2L.
* S=−N needs two upward folds. The +N quartet has at least three nonzero signed indices because 2K<N. At most 2L−2 leaves are therefore available to any one group, giving magnitude at most 2K. A group can fold at most once. Two separate folds would exhaust the leaves in just two groups.
* S=N requires d≥2L−1 since (2L−2)k≤2K. At d=2L−1 the deficit from taking all +k is at most k−1. Thus only all +k or one +1 and the rest +k are possible for k>1. These are precisely k dividing N or K. They are realized by (0,(L−1)k,(L−1)k,k) and (0,K,K,1), respectively. For k=1 the pure +1 word has length N.

This proves d=p+2 at the level of costs. If the odd degree is unavailable, k does not divide K and at d=2L the deficit 2Lk−N is at most 2k−3. Therefore S=N can only use +k labels except possibly one ±1. With S=0 the unique folded group has L copies of −k since replacing even one gives magnitude at most (L−1)k+1≤K. Its complement must use L copies of +k. Internal folding is allowed throughout this count. A shortest word cannot contain a nonempty subword summing to zero modulo N, since deleting it would lower the quartet cost.

## Why the allowed degree survives

Continue short-time Taylor series to t=iτ. Acceleration now has a positive sign. Fourier convolution weights in both V and acceleration are nonnegative multiples of λ. For the nonlinear part of the acceleration, two or three nonvacuum factors with nonzero output can always be combined with positive total weight. For two factors use a zero-label vacuum and one nonzero label in the pair acted on by M. For three, all three pair sums could vanish modulo N only if all labels were zero, by oddness. Positive-weight trees therefore exist for the shortest words. The charge derivative takes the difference of the +N and −N potential contributions up to a nonzero constant. Reversal τ→−τ exchanges these contributions. It suffices to find a nonzero odd coefficient in the +N contribution at the minimal degree.

**Raw sum N.** Each launch factor has a positive constant term. Its next coefficient divided by that constant is +ωₘ or −ωₘ according to the sign of its label. For any particular generated tree write its leading terms as aτⁿ(1+rτ+…), with positive a and even n. Multiplication adds the r values. Integrating an acceleration twice multiplies r by (n+1)/(n+3), using the source power n. Linear propagation corrections enter two orders later. These rules can be applied at each nonlinear vertex by including the linear dynamics in the propagator.

For a tree of +k inputs only, r≥2ωₖ/3 by induction. For a source made entirely of leaves the sum is at least 2ωₖ before multiplying by 1/3. Otherwise n≥2 and the product factor is at least 3/5, which preserves the bound for two or more children. A tree containing a single −1 and otherwise +k has r≥−ω₁. There are at least three nonzero factors at the surface because 2K<N. At least two use only +k. Consequently every such potential tree has r≥4ωₖ/3−ω₁>0. A sole +1 instead of −1 also works, and the pure k=1 case is all positive. The earliest even power among these trees thus has a strictly positive following odd coefficient.

**Raw sum zero.** Write h=N−Lk. Let u be the order-L response of mode −h from L positive k inputs alone. Then

    u″=λₕu+F,     u(0)=u′(0)=0,

where F is the nonlinear source from partitions of those L inputs. Every proper group has label at most K. The +N potential terms in this class are exactly F(τ)u(−τ) up to a positive normalization. Indeed the folded group h from negative inputs is unique and occurs once. Removing it by differentiating V with respect to qₕ leaves the source of q₋ₕ. All nonlinear partitions of the L positive inputs participate, and the linear term would have only two nonzero surface factors. The sign-reversed response u(−τ) follows from the real aligned launch.

Write F=aτⁿ(1+rτ+…) with n even and a,r positive, using the positive-input argument above. The leading factor in u has order n+2, with next coefficient ratio r(n+1)/(n+3). Thus the product F(τ)u(−τ) has first odd relative coefficient **2r/(n+3)>0**. A zero sum of injected labels does not remove the time asymmetry between the forcing and the generated response.

Both classes have the same sign at their first odd coefficient. The earliest such coefficient survives, establishing a nonzero degree-d torque function of time. Integrating and dividing by J(0) proves the stated fixed-window exponent. This proof concerns the leading time series at fixed amplitude degree. It does not assume all later torque contributions share a sign.

A spatially coupled finite grid admits the same argument for a total charge when its spatial operator is self-adjoint in the charge inner product, kills constants and acts identically on internal modes. For a common nonnegative launch profile, the leading short-time tree coefficients at a site gain that profile to power d. Spatial propagation enters two orders later at each vertex. The first odd term survives summation with positive weights. A truncated measurement region or nonconservative boundary can add flux terms and requires a separate check.

## Independent numerical check

The [protocol](protocol.md) froze all 35 powers before the high-precision site runs. The noncancellation proof followed the numerical checks. The [solver](direct.py) evolves real sites by leapfrog and uses consecutive site vectors to measure J directly via an antisymmetric sine kernel, with a separate Fourier check every 20 steps. No torque sum is used. The nearest-neighbor graph has ω₁²=(5−√5)/16. Initial cosines have equal amplitudes .009208151015845567 divided by 2ʲ. Through T=100 the measured power is log₂(εⱼ/εⱼ₊₁).

| N | Predicted p in increasing k order | Upper bound on absolute error at j=9, dt=.05 |
|---:|:---|---:|
| 11 | 9, 4, 2, 2, 1 | .000191 |
| 13 | 11, 5, 3, 2, 2, 1 | .000732 |
| 15 | 13, 6, 3, 2, 1, 2, 1 | .001950 |
| 17 | 15, 7, 4, 3, 2, 2, 2, 1 | .003292 |
| 19 | 17, 8, 5, 4, 2, 2, 2, 2, 1 | .000674 |

All 104 trajectories passed the registered checks. Eight cases also used j=13,14 and half dt. The largest absolute refined power error was .000063. Peak magnitudes changed by up to 2.69% on halving dt. For N=19 and pure first mode, ε at j=14 was 7.1671×10⁻⁸⁸ and increasing precision from 140 to 170 digits changed it by 6.42×10⁻⁴⁴ relative. The measured powers were 17.0000074 and 17.0000073 at the two time steps. The [radial tests](../../round1163/launch/report.md) use a separate spatial implementation.

Use `sh replay.sh` with standard Python 3. See the quartets (`costs.log`), high-precision extrema (`direct.csv`), scores (`score.log`) and replay output (`replay.log`). Fixed-time scaling leaves open stability, long-time accumulated error and behavior under arbitrary extra harmonics, phase choices or graph spectra.
