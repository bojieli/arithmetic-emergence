# R363. Speed bounds and local propagation

## Law and scalar reduction

At Q=0 the R362 continuous tangent equation is ü=−Hu, with H the sum of three one-axis operators. In a Bloch cell let Uᵢ=exp(ipᵢ)Rᵢ with Rᵢ⁵=I. The cell matrices need not commute. With real interpolation weights wⱼ define

    h(p) = 4sin²(5p/2)/25 + β Σⱼ 4wⱼ sin²((1−5j)p/2).

The axis operator is obtained by evaluating h at the spectral angles of Uᵢ. For L3 the nodes j=−1,0,1 have weights (−.08,.96,.12), for L7 use the seven weights in [R362](../../round362/fall/methods.md). Set β=1 unless otherwise noted. The unit-edge control uses h(p)=4sin²(p/2) instead. Each h is nonnegative, vanishing only at multiples of 2π for the positive β cases considered here. This follows from the contraction |f|≤1 and the simultaneous vanishing condition for the fifth hop and the primitive term. The uniform nonzero background of R362 rescales all linear speeds by exp(tanh Q).

For neutral modes ω(p)²=Σ h(pᵢ). Hence |∇ω|² is the weighted average of h′²/(4h) with weights h(pᵢ)/ω². The maximum over all momenta equals the one-axis supremum v*. A coordinate axis achieves it, as do directions with equal nonzero components by using identical momenta on those components.

## Why charged modes cannot expand the cone

For a unit vector n let s(n) be the supremum of n·∇ω for neutral waves. Take any normalized cell vector v. On each axis use the probability distribution of that axis's unitary eigenangles in state v. Form the mathematical product of the three distributions. It is only a device for summing one-axis expectations. No joint measurement of noncommuting shifts is assumed. Let random θᵢ have these distributions. Then

    ⟨v,Hv⟩ = E[Σ h(θᵢ)],
    ⟨v,∂ₙHv⟩ = E[Σ nᵢ h′(θᵢ)].

The second quantity has magnitude at most 2s(n) E√(Σ h(θᵢ)) ≤ 2s(n)√⟨v,Hv⟩. The same inequality holds for either sign by reflection. Applying the eigenvalue derivative formula to a normalized eigenvector bounds each directional group velocity by s(n). At a crossing, first-order splittings come from restricting the derivative to the eigenspace, where the inequality still holds. All nonzero counter characters have a positive gap by compactness, since a common invariant vector of the primitive X and Y shifts would contradict their nontrivial commutator. In the neutral sector one may unfold the momenta into the entire zone. Thus s(n) is the exact support function of the closed convex hull of all linear group velocities.

## Rational speed certificates

Set x=cos p, A(x)=h(p) and Q(x)=A(x)/(1−x). The latter polynomial is positive including at x=1. Then

    v² = (1+x) A′(x)² / [4Q(x)].

speed.py builds A from the Chebyshev recurrence for cos(jp) using exact fractions. It searches for candidate maxima numerically, then verifies a rational lower bound by evaluating the squared ratio at one rational x. For an upper speed u it certifies positivity of 4u²Q−(1+x)A′² over [−1,1]. It maps to [0,1], changes to the Bernstein basis and bisects rationally by de Casteljau subdivision until every coefficient on each segment is positive. Bernstein weights are nonnegative and sum to one. This is a full-interval proof, independent of the grid search for the witness. The brackets (`speed.txt`) have width 4×10⁻¹⁰. The unit law has exact v*=1 at the long-wave limit. For L3 and L7 candidate maximizing axial momenta are 0.477629 and 0.572112 radians per site.

For a strict anisotropy check, support.py uses the same interval proof to verify two alternatives on every subinterval. Either the one-axis speed is at most u, or h lies between h₋ and h₊. The triples (u,h₋,h₊) are (1.5,.23,.54) for L3 and (2.165,.35,.81) for L7. For a neutral wave write wᵢ=√hᵢ/ω and take n in the first octant. Then n·∇ω≤v* n·w. If ||w−n||≥.05, this is at most v*(1−1/800). Otherwise for normalized n proportional to (2,1,0) or (4,2,1), w₁/w₂>(2n₂−.05)/(n₂+.05)>82/49. This exceeds √(h₊/h₋) for both laws. At least one of those axes must have speed ≤u, with nᵢwᵢ≥.43×.38. Therefore the directional support is bounded by the larger of v*(1−1/800) and v*−.43×.38(v*−u). This is strictly less than the axial maximum. For example, for L3 the upper bound is 1.501279, and for L7 it is 2.170427. The numerical support tests (`support.txt`) find actual projections of 1.470686 and 2.092400 along the normalized (2,1,0) direction. The optimization gives feasible values, not certified exact directional maxima. A normal projection bounds a planar front and need not equal the speed of a ray parallel to that normal.

## From group speed to a front

The following argument is for localized initial data in the infinite free graph. For each spatial direction n, continue the Fourier symbol to p+iδ n for small δ>0. Finite hopping range makes the matrix symbol entire. The first-order-in-time generator is the block matrix with rows (0,I) and (−H,0). Its eigenvalues have real parts bounded in magnitude by |Im√z| for eigenvalues z of H at shifted momentum.

On a gapped sector take a normalized right eigenvector at the complex momentum. Writing E=⟨v,H(p)v⟩ on the real axis, Taylor expansion gives Re z=E+O(δ²), Im z=δ⟨v,∂ₙHv⟩+O(δ³) uniformly. The product-measure bound then gives |Im√z|≤δ[s(n)+O(δ²)] where E stays strictly positive. This covers charged bands even at degeneracy and neutral modes away from zero.

Near the neutral zero H(p)=|p|²+O(|p|⁴). For any a>1, in a sufficiently small neighborhood and for sufficiently small δ,

    Re z ≥ H(p)−a²δ²,     |Im z| ≤ 2aδ√H(p).

The first bound follows from the second derivative. For the second, the leading term is 2δ n·p and the remainder is O(δ |p| (|p|²+δ²)) by evenness. These inequalities imply |Im√z|≤aδ by squaring the formula for the imaginary part of the square root. Since s(n)≥1, the entire spectrum obeys an upper bound δ[s(n)+ε/2] for any chosen ε>0 with small enough δ.

Complex contour shift in the spatial Fourier integral contributes exp(−δ n·x). The finite cell dimensions allow a polynomial-in-time prefactor uniform in momentum for the matrix exponential, by triangularizing unitarily and integrating off-diagonal factors. At n·x≥[s(n)+ε]t the response is therefore exponentially small with time. This applies to the velocity and displacement propagators without dividing by a vanishing real frequency. The charged X cell has period five, so the contour can equivalently be shifted in the folded zone with its periodic gauge factors. The sharpness of the convex support follows from neutral packets in open momentum regions with group projections arbitrarily close to s(n). It is not necessary for every point inside the convex hull to have a stationary ray.

For comparison, exact support fails. For a neutral velocity impulse the velocity kernel has the series Σₖ(−1)ᵏ t^(2k) Hᵏ/(2k)!. At axial distance kR where R is the largest nonzero axial hop, the leading contribution uses k successive maximal hops, and is nonzero. Thus for every proposed strict finite bound there are arbitrarily early nonzero tails. This observation is consistent with exponential suppression and applies equally to the reweighted law.

## Changing the primitive weight

For a real contracting f and β=1, at p=π/5 one has h≥4/25+2−2cos(π/5)>(π/5)². A speed above one somewhere follows by the mean-value theorem if h(0)=0. The small-angle expansion for L3 is h=p²+(6β−25/12)p⁴+O(p⁶), so β>25/72 already causes overshoot arbitrarily close to zero. For L7 the common quartic term is −25/12. Its overshoot is away from zero.

To certify speed ≤1, tune.py factors (1−x) out of 4Q−(1+x)A′², which vanishes at x=1. For L3 at β=25/72 a second such factor is removed and the remaining polynomial is strictly positive by rational Bernstein subdivision. For L7 the corresponding quotient is positive at β=.300846, while an exact rational witness gives a negative value at β=.300848. At every fixed p the pass condition 4h−h′²≥0 is concave in β and holds at β=0 by the pure fifth-step formula. Thus these tests bracket the upper threshold for the full interval of acceptable positive weights. At β=1/4 both laws pass independently. The neutral modes with momentum approaching zero in any direction attain the limiting speed one, proving isotropy of this reweighted support function. The primitive term supplies every charged zero-momentum gap squared, so changing β from one to one-quarter halves all of those frequencies. The curvature term comes from the fifth step and is unchanged.

## Numerical propagation and sampling

Run `sh replay.sh` to transfer the scripts and execute them on cloudml CPU. Output hashes are checked on retrieval. wave.txt (`wave.txt`) reports normalized squared velocity, not a spatial partition of total field energy. For the line calculation the displacement starts at zero and the initial velocity is a delta, a Gaussian exp[−x²/(4σ²)] of σ=16, or a real cosine at the peak momentum inside a Gaussian of σ=64. Multiply its discrete Fourier transform by cos(t√h) and invert on periods 131072 and 262144. No continuum time discretization is involved.

The line columns after law, profile and time are RMS |x|/t and fractions beyond 1.02, 1.25, v*−.05 and v*+.05. The limit rows give the corresponding spectral integrals of group speed with weight |v̂_initial|², approximated by grid averages. The limiting measure follows by Fourier transforming the rescaled spatial distribution. A test exp(iξx/t) pairs the two Fourier factors at momenta separated by ξ/t. The same-frequency terms tend to cos(ξω′); the opposite-frequency terms dephase after integration for a nonconstant analytic branch with isolated stationary momenta. The common factor ½ cancels on normalization. For even absolute-speed observables this yields the stated measure. The thermodynamic limit precedes long time. Period comparison includes the discrete spectral estimates and all displayed time rows. The maximum difference was 5.21×10⁻⁵.

For a 3D point impulse the limiting weight is uniform over the unfolded momentum torus. Scrambled Sobol samples of 2¹⁷ and 2²⁰ points in the reflection-reduced zone give the sampled maximum, RMS and fractions above 1, 1.02, 1.25, 1.5. Differences between estimates of the fractions above 1.02 were less than .00015. These are numerical estimates, not enclosure bounds. The charged rows use 2¹⁵ sampled momenta in a five-element X cell with Y folded by magnetic periodicity. Derivatives are evaluated in each eigenstate. The displayed gaps are adjacent squared-frequency gaps at the sampled momenta only. tune.txt (`tune.txt`) gives the additional exact polynomial checks and β=1/4 line impulse tests. Near-machine-zero numerical weights are diagnostics rather than proof of vanishing response.
