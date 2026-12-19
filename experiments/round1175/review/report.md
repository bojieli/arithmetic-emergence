# R1175 · Independent check of the two-mode exponent

**I found no counterexample under the [R1162 assumptions](../../round1162/winding/report.md).** The potentially delicate step is a term with zero total of the original injected labels, despite a nonzero sum of their signed Fourier representatives. An exact phase average isolates that term and gives its sign without counting repeated derivatives of the quartic vertex. A separate direct calculation using integer derivatives of the charge confirms the amplitude degree, initial time power and sign in all 234 cases tested.

I also wrote R1162. Here I used a separate derivation and implementation. It checks the continuous-time claim for the signed generator, positive spectrum off the vacuum, ωₖ≥ω₁, real positive launched Fourier amplitudes, and clockwise velocities. The amplitude ratios are fixed as A tends to zero.

## A stronger prediction near launch

Use N=2K+1, 1≤k≤K, L=⌊K/k⌋+1 and d=2L−[k divides K or k divides N]. Expand 2(J(t)−J(0)) in A. The first surviving degree is d, hence the fractional power is d−2. Write s for the first power of time **within** that degree. I obtain

| Condition | s |
|---|---:|
| d odd | d−1 |
| d even and either L odd or 2Lk−N equals k−1 or k+1 | d−2 |
| Other even d | d |

In imaginary time t=iτ the coefficient of Aᵈτˢ is strictly negative. In real time multiply by (−1)^(s/2). This is a statement about joint Taylor coefficients, with amplitude degree selected first. A higher degree could occur earlier in time.

## Rechecking which terms can enter

Treat each torque term as three or four nonvacuum factors at the surface, using their representatives in [−K,K] summing to N. Two factors cannot reach N. A factor with a raw sum different from its representative needs at least L leaves. If unwrapped words total zero, at least L leaves must also be available to balance the group that wrapped. Below degree 2L the only possibility is therefore a raw total N. Indeed a negative raw total −N would require two upward wraps. With at least three nonempty factors, no group has more than 2L−2 leaves and hence none can wrap twice. The full word has absolute sum at most 2Lk≤4K, excluding ±2N.

Since (2L−2)k≤2K, the first possible raw N occurs at 2L−1. The deficit (2L−1)k−N can only be zero or k−1 if realizable there. This gives the two divisibility conditions. In either case two groups of L−1 positive k labels each and one remaining positive label suffice. For k=1 only the pure word is required.

If degree 2L is needed, write K=(L−1)k+r with 1≤r<k. A word of length L crossing K in either direction has exclusively identical extremal labels, because replacing one k by 1 gives at most K. A balanced wrap must therefore contain L copies each of +k and −k. A word totaling N at degree 2L has deficit 2k−2r−1≤2k−3. Only one replacement is possible, a single +1 or −1 for a +k. These give the two possible deficits in the table. Thus a zero-total contribution uses **only the amplitude of mode k** and can be separated exactly.

## Independent treatment of the balanced contribution

Launch mode k alone with arbitrary phase ξ, and denote the real displacement at site j by U(ξ+2πkj/N,t). Such a common function U exists by uniqueness of the site equations under translations. Write U=Σₙ uₙ exp(inξ) at site zero. The Fourier index n here counts the launch phase. At other sites the corresponding signed internal index is [nk], reduced to [−K,K]. This works even when k and N have common factors. At a given degree in A only finitely many n occur, with uₙ=O(A^|n|) for n≠0.

Average J over ξ. Phase orthogonality kills every off-diagonal product between distinct n, including harmonics that share a site index. With Bₙ=−Im(conj(uₙ) ∂ₜuₙ) one gets

    average J = Σₙ₌₁^∞ [nk] Bₙ.

There is a second exact identity. The quantity Σₙ₌₁^∞ nk Bₙ is constant. Up to a constant factor this is the phase average of the site inner product of ∂ξ X and ∂ₜ X. Its time derivative is the phase average of the ξ derivative of kinetic energy minus potential energy, which vanishes by periodicity. No site-level continuous rotation symmetry is assumed.

At launch the two expressions agree. Their first possible difference occurs at n=L, where [Lk]−Lk=−N. All larger n cost more than 2L in the quadratic charge. At degree 2L the change of average J is exactly **−N times the leading B_L**. Averaging isolates balanced words of mode k alone, precisely the zero-total class above. This identifies the full coefficient, including all multiplicities.

For its sign let u_L at order Aᴸ and t=iτ be aτⁿ(1+bτ+…), with a,b positive. All leaves have positive label, and the positive convolution and integration argument below gives these signs. The opposite harmonic is obtained by τ→−τ. Then twice the leading B_L is the Wronskian

    u_L(−τ) ∂τu_L(τ) − u_L(τ) ∂τ[u_L(−τ)] = 2a²b τ^(2n) + …

The response uses binary and ternary vertices, each costing two time powers. The fewest vertices for L leaves is ⌈(L−1)/2⌉=⌊L/2⌋, attained by ternary vertices and one binary vertex if needed. Every proper group of positive k inputs is within K, and the last output is nonzero. Thus n=2⌊L/2⌋ and the first balanced power in the charge is 4⌊L/2⌋. This is d−2 for odd L and d for even L.

## Vertex and sign audit for the other words

In the R1162 equation Ẍ=−X M(X²)/2 the imaginary-time cubic vertex has weight proportional after symmetrizing to λₐ₊ᵦ+λᵦ₊𝒸+λ𝒸₊ₐ. A binary vertex inserts a zero-label vacuum. All three sums cannot be zero modulo odd N unless all inputs vanish. A quartet with a nonzero surface label similarly has a positive symmetrized potential coefficient. Repeated equal labels change positive multiplicities only. This check would fail with additional spectral zeros. Generated vacuum perturbations cannot enter the minimal degree, since their nonempty zero-sum words can be deleted.

For positive k leaves the first odd relative coefficient b is at least 2ωₖ/3. For a new vertex, child ratios add and double integration multiplies their sum by (m+1)/(m+3), where m is the even source power. At m=0 at least two leaves enter, giving the claimed bound. Otherwise m≥2 and at least two children each contribute 2ωₖ/3 before the factor of at least 3/5. A single exceptional −1 leaf contributes at worst −ω₁ along its path. Two other surface factors each contribute at least 2ωₖ/3. Their combined sign is positive because ωₖ≥ω₁. These are the only negative launch leaves possible in the raw N class. Writing V₊ for the +N potential terms, the imaginary-time derivative of 2J is −N(V₊(τ)−V₊(−τ)). Thus every earliest raw N contribution to the change has negative sign, matching the balanced class.

With d leaves and at most four surface factors, the minimum number of internal vertices is bounded below by ⌈(d−4)/2⌉. The first odd torque power adds one to twice this vertex count, and integrating adds another one. For odd d the predicted minimum d−1 is attained using groups of sizes L−1,L−1,1 if L is even. If L is odd, split one L−1 into L−2 and 1. In both cases the exceptional leaf, if present, is the initial singleton. For even d with even L and a raw N word, sizes L−1,L−1,1,1 attain d−2. Place the ±1 in a singleton. For even d with odd L the balanced class already attains d−2. This proves the time table and excludes a cancellation at the first time order.

## Direct exact verification

The [integer solver](jet.py) evolves derivatives at τ=0 of the full convolution, retaining ordinary amplitude powers through d. It takes derivatives through d+2 of the adjacent Fourier factors in the direct angular charge 2J=Σⱼ j q₋ⱼ∂τqⱼ over all signed indices. No torque expression enters the verification. Frequencies are even integers so λ/2 is integral. Binomial Leibniz products and unbounded Python integers give exact derivatives. This avoids rounding and any timestep choice.

The [protocol](protocol.md) specifies the sign and degree check. The implementation also included the time prediction before the scan. For every odd N=3 to 25 and all k, I tested flat frequencies, a scrambled spectrum with ω₁=2 and a larger mixed amplitude, and a spectrum with ω₁=ωₖ=2 and remaining positive frequencies 2^(j+4). The first degree, time order and negative sign agreed in all 234 rows. Counts for s=d−1, d−2 and d were 123, 48 and 63. See the exact derivatives (`check.csv`) and replay output (`replay.log`). Run `sh replay.sh` with standard Python 3.

A [separate boundary test](beyond.py) shows the importance of the spectral hypothesis for this sign argument. For N=11, k=4 and frequencies (ω₁,4,4,2,4), the order-four amplitude coefficient of ∂τ²(2J) is −704, −352, 0, 352, 704 as ω₁ takes 2,4,6,8,10. At ω₁=6 the direct quartic term has temporal frequency 3ω₄−ω₁=0. The next time derivative of order four is −143616. This cancels the first time coefficient outside the stated domain while leaving the amplitude exponent unchanged. I found no basis here for extending the time table to general spectra or phases.
