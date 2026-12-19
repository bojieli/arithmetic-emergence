# Constrained bound states with a nonzero far flux exist above three dimensions

Consider d≥4 and p=3 or 5 on all of ℝᵈ. The natural finite-energy space is ψ∈H¹, real φ∈Ḣ¹∩L^(p+1). Here Ḣ¹ denotes the homogeneous gradient space embedded in L^(2d/(d−2)). Define

    M=∫|ψ|²,      T=∫|∇ψ|²,        G=½∫|∇φ|²,
    P=∫|φ|^(p+1)/(p+1),           V=∫φ|ψ|²,
    E=T+G+P−V,    I(M)=inf E at prescribed M>0.

Take finite mixed integrals when defining the energy. Smooth compactly supported trials suffice to prove every unboundedness statement below.

**The conclusion is affirmative for 4≤d<2p and sufficiently large M.** This includes d=4,5 for a quartic scalar potential and d=4,…,9 for a sextic. Negative-energy minimizers are compact modulo translations in the energy topology. Each positive radially decreasing minimizer has a finite strictly positive asymptotic field flux. These facts rule out a unique selection of three dimensions by these criteria alone. They concern this constrained continuum energy. Other lattice sectors, time evolution and creation of such states require additional arguments.

## 1. Coercivity and a positive finite threshold

Write q=2+2/p. If d<2p, then 2<q<2+4/d. Young's inequality and interpolation between L² and the Sobolev exponent give

    |V| ≤ P/2 + C ‖ψ‖_q^q
        ≤ P/2 + C M^a T^b,
    a=1+1/p−d/(2p),     b=d/(2p)<1.

Consequently I(M)>−∞, bounded-energy sequences of bounded mass have bounded T+G+P, and taking φ=0 with ψ spread over larger balls gives I(M)≤0. A negative trial exists for large M. Take ψ=√M f with f smooth and compactly supported of unit L² norm. Fix a compactly supported φ larger than ∫|∇f|² throughout the support of f. Its finite G+P is independent of M, while T−V is strictly negative and linear in M.

To see why small mass cannot bind, put H=T+G+P. If E≤0, then

    H/2 ≤ C M^a H^b,     H ≤ C′ M^(a/(1−b)).

A second estimate uses s=2d/(d−2), r=max(s,d/2). Write 1/r=θ/s+(1−θ)/(p+1), taking θ=1 if r=s. For d<2p this is admissible. Interpolating φ and using Hölder with ψ in L^(2r/(r−1)) gives

    |V| ≤ C M^(1−δ) H^(δ+α),
    δ=d/(2r),         α=θ/2+(1−θ)/(p+1).

When d=4, δ=α=1/2 so E≤0 needs M bounded below. When d>4, δ+α>1 and δ≤1. Thus H cannot approach zero on a nonpositive-energy sequence of bounded positive mass. This contradicts the first estimate if M approaches zero. The same lower barrier applies to sufficiently small H at bounded mass in d>4, namely E≥H/2.

Let M₀=inf{M:I(M)<0}. It is strictly positive and finite. Scaling ψ alone to larger mass preserves strict negativity because G+P is fixed. A strictly negative trial remains negative under sufficiently small downward scaling. Thus I=0 up to and including M₀, and I<0 above. There is no attaining pair at a smaller mass since rescaling a zero-energy pair to slightly larger mass would yield strict negativity. Indeed G+P>0 for any nontrivial zero-energy pair.

## 2. Attainment, including the endpoint

Replace ψ by its absolute value and φ by its positive part, then take simultaneous symmetric decreasing rearrangements. The gradient norms do not increase, the power norms are preserved after the positive-part step and the mixed integral cannot decrease. For M>M₀ minimize in this radial class. Along a weakly convergent subsequence ψ converges strongly in L^q. One direct proof uses local Rellich compactness and the radial decreasing estimate |ψ(r)|²≤M/|B_r| to bound the L^q tail uniformly. The mixed integral converges by weak L^(p+1) convergence of φ and strong L^((p+1)/p) convergence of |ψ|². Hence E of the limit is at most I(M)<0. A loss of mass is impossible. Increasing the amplitude of ψ alone to restore the missing mass strictly decreases the energy. This proves attainment.

When 4<d<2p, take decreasing masses approaching M₀ and the negative-energy radial minimizers just obtained. They are uniformly bounded in energy norm. The positive lower bound on H gives V≥H≥c>0. The same compactness argument yields a nonzero limit of mass at most M₀ and energy at most zero. The smaller masses have no nonpositive-energy pair, so the entire mass remains and the limit attains zero energy.

At d=4 the threshold is unattained. For any pair write ψ_R(x)=R^(−d/2) ψ(x/R), φ_R(x)=R^(−2) φ(x/R). Then

    R² E_R=T−V+R^(d−4)G+R^(d−2p)P.

A zero-energy pair at d=4 would give negative energy at every R>1 because P>0. Equivalently the exact threshold there is

    M₀=inf 4 T_f G / (∫φ |f|²)²,

over unit-mass f and φ with positive mixed integral. Optimize the amplitude of φ in T−V+G and send R to infinity to remove P. This characterization uses no trial-shape restriction.

## 3. Compactness and its stability implications

For M>M₀ the compactness statement holds for arbitrary minimizing sequences. First, I(m)/m>I(M)/M for 0<m<M. For I(m)=0 this is immediate. If I(m)<0, rescale the minimizer at m to M. Its new energy is (M/m)I(m)−(M/m−1)(G+P). In particular strict binding holds,

    I(m)+I(M−m)>I(M).

Let a bounded minimizing sequence have M>M₀. It cannot vanish on all translated unit cubes. Indeed interpolation and the local H¹ Sobolev estimate on identical cubes give

    ∫|ψ|^(2+4/d) ≤ C (sup_Q ∫_Q |ψ|²)^(2/d) ‖ψ‖²_H¹.

Vanishing would force ψ→0 in L^q, then V→0, contradicting negative energy. Translate to obtain a nonzero local weak limit with mass m>0. Rellich compactness on bounded sets gives almost-everywhere convergence after a subsequence. Subtracting the weak limit splits the mass, quadratic terms and energy up to o(1). To verify the nonlinear splitting, expand the even power p+1. Each proper power of a bounded residual tending to zero almost everywhere converges weakly to zero in the corresponding dual-paired L^r space. For V, the squared wave residual tends weakly to zero in L^(q/2), and the cross product of the limit wave and residual tends strongly to zero there by local compactness and a tail cutoff.

If 0<m<M, the residual can be normalized to mass M−m with o(1) change in energy. Splitting contradicts strict binding. Thus all mass remains, the residual mixed integral vanishes by interpolation, and all its positive energy norms vanish. This proves strong compactness modulo translations. The conclusion is unchanged for masses tending to M by preliminary normalization.

At the attained threshold in d>4, diffuse minimizing sequences also exist. However sequences with E→0 and H bounded away from zero are compact modulo translations. The preceding splitting still works because the nonzero weak limit would have strictly positive energy at any smaller mass, and the residual has nonnegative limiting energy. The small-H barrier in section 1 separates these minimizers from diffuse sequences.

These are static constrained minima. If a global continuous evolution in this topology conserves M and E, the set of minimizers at M>M₀ is orbitally stable as a set. Otherwise a sequence starting closer and closer and later escaping a fixed neighborhood would give a minimizing sequence contradicting compactness. At the attained threshold the same argument uses continuity of H and the barrier to exclude escape to diffuse states. No such global flow, control of additional kinetic terms or exact lattice conservation is assumed here. No uniqueness or stability of a particular member follows.

## 4. The remaining dimensions

For d≥2p, optimizing the local density over φ≥0 gives

    E ≥ T+G−p/(p+1) ∫|ψ|^(2+2/p).

At d=2p let C_* be the sharp constant in ∫|ψ|^(2+2/p)≤C_* M^(1/p) T. It is finite by Sobolev interpolation and positive by any nonzero compact smooth test. For M≤[(p+1)/(p C_*)]^p, I=0 and the bound E≥G forbids attainment. Indeed G=0 implies φ=0 and T>0.

For larger mass at d=2p choose ψ with the optimized density exceeding T, and approximate the local optimizer φ=|ψ|^(2/p) by smooth compact fields. This uses density in the defining quotient and continuity of the local terms. For d>2p any positive mass admits a smooth trial with V>P. Concentrate via ψ_λ=λ^(d/2)ψ(λx), φ_λ=λ^(d/p)φ(λx). Then

    E_λ=λ²T+λ^(2+2d/p−d)G+λ^(d/p)(P−V).

The gradient exponent is strictly below d/p. At criticality the sum T+P−V was chosen negative. Above criticality d/p>2. In both cases I=−∞. Thus d=2p has no hidden finite negative-energy branch.

## 5. A nonzero unscreened far flux

For any radial decreasing minimizer the Euler equations are

    −Δψ+ωψ=φψ,       −Δφ+φ^p=ψ²,
    ωM=V−T>0.

The identities follow by constrained variation and testing against ψ. On every annulus away from the origin the radial equations have classical representatives by the one-dimensional Sobolev estimate and the equations. Let σ be the area of the unit sphere in ℝᵈ and set

    F(r)=−σ r^(d−1) φ′(r)=∫_{B_r} (ψ²−φ^p).

The integral identity has no point source at the origin by the weak equation, or by finite gradient energy. Monotonicity gives 0≤F≤M, and decay of φ at infinity gives φ(r)≤M r^(2−d)/[σ(d−2)]. Since p(d−2)>d for every case here, φ^p is integrable at infinity and F has a finite limit F∞.

If F∞=0, put K(r)=sup_{s≥r}F(s). For all s≥r the same potential estimate holds with M replaced by K(r). Thus

    0≤F(s)≤∫_{|x|>s} φ^p ≤ C K(r)^p r^{d−p(d−2)}.

After taking the supremum, bounded K must vanish for sufficiently large r, since the exponent is negative. Then φ and ψ vanish outside a ball, impossible by uniqueness of the radial ODE at positive radii. Hence

    0<F∞=M−∫φ^p<M,
    φ(r)∼F∞ r^(2−d)/[σ(d−2)],     −φ′(r)∼F∞ r^(1−d)/σ.

The flux is positive with a renormalized strength. The force has the dimension-dependent exponent d−1. Only d=3 gives an inverse square. The associated far gradient energy is finite.

**The field space matters in d=4.** This r⁻² tail is outside L². Imposing φ∈H¹ as an additional requirement keeps the infimum by smooth cutoff approximation but forbids a minimizer in d=4. Any such minimizer could be rearranged into an L² radial minimizer, contradicting the tail. In d>4 the radial tail does lie in L².

## 6. Independent two-parameter stability check

For a minimizer of E≤0 let x=log R and multiply the scaled φ_R by exp(y). Write m=d−4, n=2p−d. The restricted energy is

    e^(−2x)[T−e^y V+e^(mx+2y)G+e^(−nx+(p+1)y)P].

Stationarity at zero gives V=2G+(p+1)P, 2E=mG−nP and 2T=(d−2)G+dP. Its Hessian has entries

    Hxx=m(m−2)G+n(n+2)P,
    Hxy=2mG−(p+1)nP,
    Hyy=2G+p(p+1)P.

Set z=G/P. The determinant divided by P² is a concave quadratic with leading coefficient −2m(m+2) and constant (p+1)nd>0. For m>0 only 0≤z≤n/m is required, and the other endpoint is positive for all six such pairs. For m=0 the affine slope is positive for both p. Thus this two-dimensional Hessian is strictly positive definite throughout the full nonpositive-energy regime. The check does not presume that an arbitrary infinite-dimensional perturbation reduces to a dilation.

Run `sh replay.sh` in this directory. [Exact rational checks](check.py) evaluate the interpolation powers and both Hessian endpoints for all eight subcritical pairs, differentiating the original four monomials. Output (`results.txt`) and the [protocol](protocol.md) are included. This computation checks the algebra. The existence, compactness and flux conclusions follow from the infinite-domain arguments above.
