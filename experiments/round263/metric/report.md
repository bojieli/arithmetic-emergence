# A free tensor with the exact neutral four-tick spectrum

An **added** tensor on the visible quotient can propagate two polarizations at the exact neutral four-tick frequency. It accepts the R250 staggered divergence without altering the source convention. At fixed positive resolution parameter ε its nonzero modes are stable. The metric used to raise indices is poorly conditioned near the fifth-step aliases, with worst condition asymptotic to 203.64006/ε². A flat periodic background also forbids the nonzero mean energy of the positive R250 source.

This is an engineered linear tensor theory. It gives neither a derivation of a tensor from the scalar nor a demonstration of universal gravity.

## Match to the source and the clock

Set h=.2ε for the visible spatial spacing and microscopic tick, H=4h for a tensor time step, and 0<ε≤1. Write p=(p₁,p₂,p₃) for spatial phase increments and ω for the signed four-tick time phase. Strip the common i from the staggered differences and include half-grid offsets in the Fourier phases. The covector is

    d₀ = 2 sin(ω/2)/H,       dᵢ = 2 sin(pᵢ/2)/h.

For R250/stress/core.py kernel arguments u,v use (ω,p)=u+v, with u₀ already carrying its sign. Do not fold phases modulo 2π unless updating the associated staggering signs. The tensor component μν is at offset (eμ+eν)/2 modulo integer translations and a divergence component ν at eν/2.

On the neutral quotient use κ=.20890894205034952, B=1+κ, k=κ ε², J=B−k and

    λ = 4 Σᵢ [k sin²(pᵢ/2) + J sin²(5pᵢ/2)],    0≤λ≤C=12B.
    η=1+[log(84.79318771573914)−4]/125,   m=2+η+1/η,  u=λ/25,
    f(λ)=.02(m−2−u)[2m−(m+2)u+u²],         z=1−λ f(λ).

This f is the polynomial inside R250 shape. Its third return value is √[f(1+z)], a different multiplier for the energy features. Multiplying the four transfer matrices with recurrence diagonals 1+η−u, 1+1/η−u, 1+1/η−u, 1+η−u gives half trace z.

Use the raised symbol

    D(p)=1+2cos p+2cos(2p),
    Gᵢ = [f(λ)/8] [k+J D(pᵢ)²],      g^{μν}=diag(−1,G₁,G₂,G₃).
    s = g^{μν}dμdν = −d₀² + Ω²,        Ω² = 2(1−z)/H².

The identity follows from D(p)sin(p/2)=sin(5p/2) and 2h²/H²=1/8. There is no division at p=0. The shell is cosω=z exactly. At p=0 each spatial entry reduces to the neutral acoustic speed squared from R258. Each raised entry is a finite spatial convolution. Its dependence on p is a design choice and cannot be interpreted as a single coordinate transformation.

## Gauge identity and physical polarizations

Let a_{μν} be a symmetric covariant perturbation and a=g^{μν}a_{μν}. Raise indices with the displayed symbol at each transfer. Define

    U^{μν}=a^{μν}−½g^{μν}a,      C^ν=dμ U^{μν},       d^μ=g^{μν}dν,
    E^{μν}=s U^{μν}−d^μ C^ν−d^ν C^μ+g^{μν}dα C^α.

Then dμ E^{μν}=0 identically. The variation δa_{μν}=dμ ξν+dν ξμ gives δC^ν=s ξ^ν and δE=0. A symmetric conserved contravariant T can source E=T. In the de Donder gauge C=0 the reduced wave is sU=T. Away from the pole the covariant solution is

    a_{μν}=[g_{μα}g_{νβ}T^{αβ}−½g_{μν}g_{αβ}T^{αβ}]/s,

where g with lower indices denotes the inverse. This last operation requires a spatial inverse even though E as an operator on a uses only finite convolutions.

For every ε>0, Gᵢ>0. At each nonzero null transfer a diagonal rescaling brings the symbol to the canonical Lorentz signature with spatial covector √Gᵢ dᵢ. In a null frame C=0 imposes four independent conditions. On the null shell E=0 implies C=0 by taking the trace and then using d≠0. Four independent gauge directions remain. Thus the physical count is 10−4−4=2. In this frame for conserved sources the numerator is ½|T̂¹¹−T̂²²|²+2|T̂¹²|² for propagation along axis 3. It is positive on the two transverse traceless components. Here T̂^{μν}=T^{μν}/√(|g^{μμ}g^{νν}|) with no summation before rotation. The two polarizations carry the positive wave sign with the chosen kinetic normalization. This construction does not give a positive norm to every unconstrained tensor component.

## Temporal stability and the mean

On the staggered time subgrid of each component the evolution is

    Uₙ₊₁ = 2z Uₙ − Uₙ₋₁ + H² Tₙ.

The same recurrence holds for C with source equal to the staggered divergence of T, since these translation-invariant operations commute. Vanishing initial constraints on both slices are required. A conserved source alone does not remove constraint errors.

The polynomial f is positive decreasing on [0,C], from .32000296617 to .13785865413. The derivative of 2λf with respect to u is 2(m−2u)(m−2−mu+u²), strictly positive there since both factors remain positive at C/25 and decrease. Thus

    −.999902717 < z(C) ≤ z(λ) < 1       for λ>0.

These bounds follow by endpoint substitution using 4.00001235899841<m<4.00001235899842 as rationally enclosed in R258/speed/proof.py. The two roots have unit modulus and are distinct for every nonzero mode. For one component the exact free invariant is

    I = |Uₙ|²+|Uₙ₋₁|²−2z Re(Uₙ* Uₙ₋₁)
      = (1+z)|Uₙ−Uₙ₋₁|²/2 + (1−z)|Uₙ+Uₙ₋₁|²/2.

After division by H² the difference term has coefficient at least 4.8641×10⁻⁵ and the squared midpoint term coefficient Ω². This gives uniform stability in a derivative-weighted energy norm, with no uniform bound on the constant displacement. For raw two-slice amplitudes the invariant has condition (1+|z|)/(1−|z|), about 20,557.49 at the high edge and unbounded at the low edge. A unit first displacement from zero gives sin(nω)/sinω and can amplify to 71.69 at the upper edge. This is transient amplitude relative to displacement data, not an exponentially growing solution.

For positive ε only p=0 modulo 2π gives λ=0. The repeated free root permits constant and linear solutions. The polarization count does not apply there. At zero spatial momentum, the full gauge equation has identically vanishing time row, so the spatial mean of T^{0ν} must vanish. For example a conserved uniform T⁰⁰=1 in the reduced recurrence from rest gives U⁰⁰ₙ=H²n(n+1)/2 and C⁰ₙ₊₁/₂=H(n+1). It cannot satisfy the full equation. Removing the mean, adding a compensating sector or changing the background would change the problem.

## The loss of conditioning is real

At fixed ε the spatial condition has exact supremum

    sup cond₂(diag G) = (k+25J)/k.

The common f cancels. One zero axis and a distinct p=2π/5 axis achieve the ratio. For the four-dimensional raised metric the condition uses absolute values including the temporal entry 1. Its supremum satisfies

    sup cond₂(g) ∼ 8/[κ f(8B) ε²] = 203.64006…/ε².

Indeed the full supremum is the maximum of the spatial ratio, sup Gᵢ, 1/inf Gᵢ and 1. To minimize Gᵢ at small k take one alias and both remaining angles π. This attains Gᵢ/k→f(8B)/8. Any minimizing sequence must approach a root of D on that coordinate since f is bounded below. Its contribution to λ tends to zero, and the other two contribute at most 8B. Decrease of f proves the matching lower limit. The reciprocal coefficient dominates the spatial ratio asymptotic coefficient 25B/κ.

Even allowing nondiagonal positive spatial matrices with the same fixed temporal entry and no time-space terms cannot restore uniform conditioning. At p=(2π/5,0,0) the required spatial Rayleigh quotient is exactly f(λ)k/8. Thus at least one eigenvalue tends to zero relative to the time entry. Substituting a fifth difference for the source divergence would require revising the R250 conservation law.

The inverse Gᵢ has a complex pole near 2π/5 where D(p)=±i√(k/J). Its imaginary distance is

    ρ = [2sin(π/5)/5]√(κ/B) ε + O(ε²) ≈ .0977373 ε.

This follows from the simple zero of D. The polynomial f stays nonzero nearby. Hence the inverse cannot have an exponential decay length shorter than 1/ρ in steps, asymptotically 2.0463 in these physical length units. For a conserved null test at p=(2π/5,2π/5,0), take T spatially t⊗t with t=(1,−1,0)/√2 and no time components. The numerator is 1/(2G₁²), reaching 1.922×10¹² at ε=1/128. This is a stress of fixed raw size. Actual microscopic sources may suppress its overlap. At exactly k=0 the diagonal metric has singular directions and the unscaled fifth-step operator has 125 zero momenta. The physical h=0 formula is undefined. Extrapolating the rank count by directly setting ε=0 is invalid.

## Numerical checks

Run `sh replay.sh` here. Python 3 uses R250/stress/core.py and its eigensolver, plus R130/constraint/scan.py for rank and operator evaluation, all read-only. BLAS threads are limited to one. Output hashes are specific to the numerical platform.

On a 20³ grid for each of five resolutions the 7,999 nonzero modes each gave two polarizations after canonical rescaling. The largest error in the factorization and transfer checks was 3.56×10⁻¹⁵. At ε=1/128 the grid reaches condition 3.33645×10⁶. Across 1,575 R250 stress pairs the covectors agreed exactly, the largest normalized divergence was below 2.63×10⁻¹⁵ and the largest relative error reinserting the reconstructed solution in E=T was below 2.17×10⁻¹². Using the single-tick denominator instead of H gave normalized errors up to .632. Every tested diagonal pair had positive uniform energy.

The time test evolved 1,024 blocks with oblique, edge and alias momenta. In dimensionless units the peak constraint H C under conserved forcing was below 9.86×10⁻¹⁰. A 0.1% change to the source time-time entry produced constraint errors up to 2.41. A separate 10,000-block homogeneous recurrence gave invariant drifts below 3×10⁻¹². These checks establish linear consistency and expose the alias and mean problems. They do not implement a gravitational backreaction.
