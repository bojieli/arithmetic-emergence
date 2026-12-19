# A conditional selection of three extended directions

## Scope

Take the canonical R372 rule with a single twisted plane and d−2 commuting directions. Consider a weak, slow packet in one gapped mode with a massless neutral response. Work in an infinite lattice with a finite-energy static field approaching the prescribed vacuum and a source of one sign. Assume the packet keeps its action N on the time scale used to compare energies. Compare to separated infinitesimal waves at fixed N. Require negative excess energy to be possible for arbitrarily small N. These are additional physical requirements. The microscopic model does not guarantee them.

For a low-momentum normalized envelope ψ, the moving cost comes from expanding √(m²+|k|²) around the gap m. The local gap m(1+S) couples density ρ=|ψ|² to the mean S. To leading order this gives

    E−mN = A/(2m) + m〈ρ,S〉 + 〈S,L S〉/2
    N = Σ |ψ|²,   A = 〈ψ,Lψ〉.

Here L is the exact neutral lattice operator. Using L also for the envelope kinetic cost defines a lattice comparison matching the long-wave expansion. It is not the full magnetic band. The proof applies as well to an envelope kinetic symbol bounded below by a positive multiple of |k|² throughout the allowed Fourier support, with a quadratic upper bound near zero for the broad trials. Eliminating S gives

    E−mN = [A − m³ B]/(2m),   B = ∫ |ρ̂(k)|² / L(k) dk/(2π)ᵈ.

This functional has no added mass or potential for S. The conclusions need not hold for a screened interaction, a zero-total source, or a different kinetic dispersion.

## The signed operator is positive

For one axis set x=cos k. Exact polynomial division gives

    M(k)=(1−x)⁴ P(x)/312500,
    G(k)=v/25+v²/300,  v=4 sin²(5k/2).

positive.py converts P into Bernstein coefficients on [−1,0] and [0,1] using rational arithmetic. Every coefficient lies in [9184,115500000]. Since the basis is nonnegative and sums to one, P is positive. Although G vanishes at nonzero multiples of 2π/5, M there is positive. At k=0 the total is k²+O(k⁶). Continuity on the compact zone gives c |k|² ≤ L(k) ≤ C |k|² with c>0 for the sum over axes. The same positivity argument applies to a function of any single unitary shift by resolving that shift into its eigenphases. No simultaneous diagonalization of the twisted axes is needed for positivity.

## Why the lower bound is strict

For every nonzero finite-action packet ρ is summable and ρ̂(0)=N>0. Near zero the integral defining B is comparable to ∫₀^δ r^(d−3) dr. It diverges for d≤2. For d>2 boundedness of ρ̂ ensures finiteness over the whole zone. Removing the constant mode of a finite simulation can hide this obstruction.

## Why the upper bound applies to arbitrary shapes

Let r(k) be the Euclidean length of the shortest representative on the momentum torus. Use normalized Haar measure throughout. In the convolution ρ̂(k)=∫ ψ̂(p) conjugate(ψ̂(p−k)) dp, at least one of r(p) and r(p−k) is ≥r(k)/2. Split into those two regions and apply Cauchy–Schwarz separately. Then

    |ρ̂(k)|² ≤ 4N ∫_{r(p)≥r(k)/2} |ψ̂(p)|² dp.

All terms are nonnegative. Exchange integrations to obtain

    B ≤ (4N/c) ∫ |ψ̂(p)|² [∫_{r(k)≤2r(p)} r(k)⁻² dk] dp
      ≤ C_d N ∫ |ψ̂(p)|² r(p)^(d−2) dp.

The inner integral is bounded by the Euclidean ball integral for d>2. On the compact zone, r^(d−2) ≤ (π√d)^(d−4) r² for d≥4. Thus B ≤ K_d N A independently of packet shape. For N<1/(m³ K_d) the attraction cannot beat the kinetic term. This is a sufficient smallness bound, not a sharp critical action. It includes d=4 without a logarithmic loss.

## Why three passes the comparison

In three dimensions, sample a smooth broad Gaussian of width R and normalize to N. Its A scales as N/R². The Fourier transform of its density remains at least N/2 in a ball of radius c₀/R for sufficiently large R, by the bounded first absolute moment divided by NR. Integrating on this ball gives B ≥ c₁ N²/R. Consequently for every N>0 there are sufficiently broad negative trials. This shows energetically favorable trials. It proves neither attainment of a minimum nor lifetime or spontaneous formation.

The result selects three within this comparison. The number of axes is still specified at construction. R184 studied a different dispersion and source. R111 gives an important counterexample to the lower bound if a neutral potential is added. No inference here rules out three extended dimensions plus compact ones.

## Numerical checks

binding.py integrates a Gaussian density against the neutral lattice Green function using an exponential integral and separable quadrature. The dimensionless comparison is m³N against A_unit/B_unit. Increasing width from 12 to 192 divides this ratio by about 16 in three dimensions, leaves it near 158 in four and multiplies it by about 16 in five. The continuum Gaussian Fourier profile is used on the zone with exponentially small tails omitted. Quadrature orders 128 and 192 agree within 10⁻⁹ relative. This check illustrates the shape-independent estimate.

spectral.py takes the Gaussian time average of the velocity after a neutral impulse. A mode of squared frequency L contributes exp(−s L). For d equivalent axes the response is the dth power of the single-axis integral. Direct time integration in finite 2D and 3D boxes agrees with the separable prediction within 1.3×10⁻¹² relative. On length 4096 at s=256 the inferred dimension of three axes is 3.00119. Compactifying one to 24 gives 2.00079. A source and detector taking a nearest-neighbor difference give 5.00280 in the same three-axis space. The estimator is gain invariant but requires the spatial coupling to be known. On length 60 the inferred 3D value falls to 0.926 at late times. Finite size can obscure dimension.
