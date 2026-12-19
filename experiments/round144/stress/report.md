# Time derivatives and unequal scalar speeds do not remove the clock obstruction

The common massless denominator in [R130/exchange](../../round130/exchange/report.md) can be relaxed substantially. For regular positive reciprocal scalar waves with distinct speeds, a common dilute ground-state binding clock still forces the static response per energy to vanish as a massive probe approaches light speed. The bound weakens from Γ⁻² to order Γ⁻³ᐟ² in the worst case. A constrained tensor escapes by a different mechanism. Its static exchange is indefinite on source space even though its physical null-shell residue is positive.

The result applies to a continuous family of on-shell vertices and a translating field problem with positive stiffness. It does not require that every local action be Lorentz invariant. It does require regular leading couplings to a long-range field, the relativistic matter branch and a dilute ground-state clock of the kind derived in [R128/composite](../../round128/composite/report.md). A massless species with an independent microscopic coupling is not constrained by continuity from a massive one.

## 1. Time derivatives at a matter vertex

Set the matter speed to one. For a plane wave with frequency E and momentum p in a uniform weak external scalar Φ, define the source per action energy f=−∂Φ log E. A quadratic local action illustrates the distinction between differentiating at fixed velocity and fixed canonical momentum,

    2ℒ=(1+2aΦ) ψ̇² − (1−2bΦ)|∇ψ|² − (1−2dΦ)m²ψ².
    E²=[(1−2bΦ)p²+(1−2dΦ)m²]/(1+2aΦ).
    f(v)=a+bv²+d(1−v²),     v=p/E at Φ=0.

The Legendre transform has a kinetic coefficient 1/(1+2aΦ) multiplying canonical momentum squared. Differentiating it at fixed momentum and averaging over the wave gives the same f. The direct source ∂Φℒ on the free wave also agrees. This reciprocity holds for differentiable invertible velocity-momentum maps. A positive time-kinetic coefficient can by itself make f(1) nonzero. Demanding the uniform fractional response of the comoving phase E−vp imposes f(v)=f(0)(1−v²), because varying p at fixed v cancels in the Legendre derivative. Here it requires a+b=0. The radiation response then vanishes.

For a more general simple mode with quadratic symbol D(E,p,Φ), implicit differentiation gives f=D_Φ/(E D_E). For matrix symbols use the diagonal matrix elements on the normalized eigenvector. A time derivative on the matter wave brings in its carrier frequency. A derivative on the *mediator* instead brings its soft transfer frequency. A regular local vertex has a Taylor expansion in that transfer, so terms vanishing at zero cannot supply the leading 1/|q|² exchange between smooth sources. For example ζ Φ̇ ψ ψ̇ equals −ζ Φ̈ ψ²/2 up to a boundary term. Its relative difference-wave contribution ζ ω²/(2E₊E₋) vanishes quadratically. This power counting takes the long-distance limit at a fixed subluminal velocity first. It can fail for singular denominators or singular state normalization.

[Scalar checks](scalar.py) compared action sources with centered frequency and canonical energy derivatives for five coefficient triples and seven velocities through v=1, with errors below 10⁻⁸ (`kinetic.txt`). Transfer halving (`derivatives.txt`) gave the predicted factor four in the derivative example.

### The time-dependent microscopic carrier matters

A positive temporal action need not preserve a massless neutral branch. The critical checker has periodic soft profile eₙ=2(1,η,η,1)/(1+η) with η≈1.003522. In a four-tick cell the vacuum temporal part, including the on-site term, equals the weighted bond sum eₙeₙ₊₁|Δ(u/e)|², after summation by parts. A raw |Δu|² term alone is nonzero on this soft mode.

[lattice.py](lattice.py) changes the temporal coefficient by t=1+2γΦ, γ=.001, under a uniform control. It compares three local actions using the [R129 one/four stiffness](../../round129/active/report.md) D and bare spatial λ. It omits the subleading neutral J filter to isolate the effect. It uses the prescribed temporal cell, so this is an explicit change to the action.

* Multiplying only the raw kinetic difference changes the transfer entries x to 2+(x−2)/t. At smooth axial momentum one the neutral source divided by γ rises from 1.003 at ε=1 to 135.0 at ε=1/1024. At Φ=.1 the zero-mode four-step trace exceeds two by 1.98×10⁻⁸ even though t is positive. The apparent enhancement loses a regular stable massless limit.
* Multiplying the complete transformed temporal bond gives λ→λ/t. At ε=1/1024 the response per γ is 1.000000004 for both the neutral and first massive branch. This restores the radiation response and fails the comoving clock law.
* Multiplying the transformed bond and also the spatial stiffness outside D gives λ→λ−(t−1)D/t. At the same scale the massive response is .1515400 and the smooth neutral response 2.637×10⁻⁸. This recovers the scalar clock prediction at the expense of the radiation response.

The 66 tests (`lattice.txt`) compare the transfer derivative with the action evaluated on the exact four-tick Floquet vector. The largest absolute disagreement in these units is below 3×10⁻⁹. A homogeneous probe calculation by itself makes no claim about propagation through a spatial gradient.

## 2. Unequal scalar denominators

Normalize the static stiffness of each long-range scalar to one, absorbing its original coefficient into the real reciprocal vertex fᵢ(v). Put Σ fᵢ(0)²=1. A scalar with speed cᵢ has denominator |q|²−ω²/cᵢ². A source translating along z at speed v samples ω=vq_z. Assume cᵢ>v for each coupled channel. The static response of such a probe to a body at rest is

    K(0,v)=Σ fᵢ(0) fᵢ(v).

The translating packet is stationary in E−vP at fixed action. Multiply the binding functional by Γ=(1−v²)^(−1/2) to compare its phase with proper time, then use z′=Γ(z−vt) and normalize the envelope to preserve action. The relativistic carrier gives an isotropic quadratic kinetic energy in these coordinates. Its vertex per action is Γ fᵢ(v) in units of the resting energy. Each pair of vertices gives Γ², the phase rescaling contributes Γ and the momentum Jacobian contributes Γ. Thus the attractive kernel in these variables is

    Γ⁴ Σ fᵢ(v)² / [ |q′|² (1+aᵢ t²) ],
    t=q′_z/|q′|,       aᵢ=Γ² v²(1−1/cᵢ²).

For a radial resting minimizer the exact angular average of each factor is

    F(a)=∫₀¹ dt/(1+a t²)
        =atan(√a)/√a   for a>0,
        =1               for a=0,
        =atanh(√(−a))/√(−a)  for −1<a<0.

The moving minimizer can change shape. To bound its binding from below, use the radial rest minimizer as a trial and optimize over its common size. Let M be action and let T and V denote the positive kinetic and attractive magnitudes at rest. Under an inverse-length dilation s, the trial energy becomes s²T−sBV with B=Γ⁴Σ F(aᵢ) fᵢ(v)². At rest V=2T, so the minimum over s is B² times the negative resting energy. The true moving ground state is at least this strongly bound. For these degree-minus-one interactions the optimized energy scales exactly as −const M³ by amplitude and spatial rescaling. The magnitude ratio of the binding phase derivatives with respect to M is therefore the same as the energy ratio. This step depends on the dilute Hartree ground-state reduction. It does not automatically hold for excited branches or fixed finite nonlinear saturation.

Write R for the positive binding-phase ratio after the proper-time correction. Cauchy–Schwarz and monotonicity of F give

    R ≥ Γ⁸ [Σ F(aᵢ) fᵢ(v)²]² ≥ Γ⁸ F_min² |K(0,v)|⁴,
    F_min=atan(Γv)/(Γv).

The minimum angular factor already grants infinitely fast scalar response. For R=1,

    |K(0,v)| ≤ Γ⁻² / √F_min  ∼ √(2/π) Γ⁻³ᐟ².

A bounded clock error R≤1+δ multiplies the right side by (1+δ)^(1/4). If speeds are bounded by the matter speed, F≥1 whenever the channel is subsonic, recovering the original Γ⁻² bound. A fixed set of coupled fields required to stay subsonic for every v<1 and to propagate no faster than matter would have to share its speed.

At v=.68 the desired tensor strength 1+v² would require R≥35.596 even allowing infinite speeds, or 54.755 for a common cone. At .9 the corresponding bounds are 2422 and 8236. At .999 the most permissive static response compatible with a common clock is .00765, compared with 1.998 for tensor exchange. These are ratios of the *small binding contribution*, not multipliers of the full frequency.

An additional variational check stretches the radial trial longitudinally by b in the primed frame. Its kinetic factor is (2+b⁻²)/3 and its interaction factor is F((1+a)/b²−1)/b. The optimized bound for the infinite-speed v=.9 case increases from 2422 to 2502. Speed checks (`speeds.txt`) include angular quadrature, independent aspect optimization and subsonic examples with cᵢ<1.

## 3. Mixed kinetic forms and the actual escape conditions

A more general self-adjoint quadratic pencil at fixed spatial q has P(ω)=K−ωB−ω²A, with A positive and K the static spatial stiffness. Suppose both P(ω) and P(−ω) are positive on the translating shell. Then

    P(ω)+P(−ω)=2K−2ω²A ≤ 2K,
    P(ω)⁻¹ ≥ ½ K⁻¹.

This needs no simultaneous diagonalization. With K=|q|²I after constant field normalization and regular soft vertices, the preceding bound acquires at most a factor √2 on |K(0,v)|. It still vanishes. 40,000 matrix tests (`mixed.txt`) included odd mixed derivatives, noncommuting positive kinetic matrices and drift, with minimum inverse ratio .657 against the lower bound .5.

Positivity of the Hamiltonian in the rest frame alone is insufficient. A slower field cᵢ<v has a pole at |q_z|/|q|=cᵢ/v. In slow.txt (`slow.txt`) v=.9, cᵢ=.6 gave opposite response factors around ±3333 at angular offsets 10⁻⁴. A principal-value cancellation would omit the retarded radiation and the loss of positive traveling stiffness. A smooth isotropic source with a nonzero soft vertex generically excites that cone. Special states suppressing all resonant projections, singular transfer vertices or a different low-momentum dispersion would require a fresh analysis. Crossing the cone is a way the proof can fail, not evidence of a stable common clock.

## 4. A causal constrained tensor escapes the scalar inequality

Add an independent massless tensor and a conserved stress with the linear gauge operator derived in [R130/constraint](../../round130/constraint/report.md). Use flat infinite space and units where the trace-reversed field obeys (∂ₜ²−Δ)ḣ^{μν}=T^{μν}. On transverse spacelike transfers both rest and moving point stresses are conserved. After static normalization the contraction is

    K(u,v)=2(1−u·v)²−(1−|u|²)(1−|v|²).

It has K(0,v)=1+v² and K(v,v)=(1−v²)². The determinant of their two-source static Gram matrix is −4v². This is exactly where the positive scalar argument fails. At a nonzero null pole the independent radiative contraction is ½|Tₓₓ−Tᵧᵧ|²+2|Tₓᵧ|² by conservation. Exact rational checks (`exchange.txt`) evaluated the static determinant and checked the pole identity on 1000 conserved tensors. An indefinite static exchange need not assign negative kinetic energy to a propagating field.

To test a causal observable in this same linear theory choose W(t,r)=G(t)F(r), with G=[4t(1−t)]⁸ supported on [0,1] and F=[1−(r/.25)²]⁵ supported on r≤.25. Set

    T⁰⁰=(∂ₓ²−∂ᵧ²)W,    T⁰ˣ=−∂ₜ∂ₓW,    T⁰ʸ=∂ₜ∂ᵧW,
    Tˣˣ=−Tʸʸ=∂ₜ²W,

and all other independent components zero. The derivatives cancel in ∂_μT^{μν}. This prescribed stress has zero net energy and sign-changing local density. It is a causal transfer diagnostic, not material built from the original scalar.

Outside the source the retarded potential of W is U=A(t−r)/r, where

    A(s)=½∫₀^.25 ρ F(ρ) ∫_{s−ρ}^{s+ρ}G(u)du dρ.

The derivatives commute with the retarded inverse. After trace reversal the on-axis gauge-invariant difference of linear tides is

    R₀ₓ₀ₓ−R₀ᵧ₀ᵧ =
    −A⁽⁴⁾/r−2A⁽³⁾/r²−3A″/r³−3A′/r⁴−3A/r⁵.

This vanishes outside −.25≤t−r≤1.25 by support. Direct checks (`causal.txt`) compared this derivative formula with centered differences of U at radii 2,10,50,250. At retarded time .5 and radius 10, the absolute discrepancies fell from .001049 to .000263 to .0000656 for steps .01,.005,.0025. Radius times signal changed from −2.89805 at radius 2 to −2.9132414 at 250, approaching −2.9132424. The check uses the known retarded integral. It does not derive causality from the scalar graph.

**Interpretation.** Regular kinetic and time-derivative couplings can move weight between energy and scalar charge. Under the specified assumptions they cannot give the same dilute binding clock and a finite continuous light response. The constrained tensor demonstrates compatibility at the level of exchange, physical pole signs and a retarded linear observable. Its gauge redundancy, stress conservation and independent degrees of freedom remain extra assumptions. No nonlinear tensor completion or emergent gravity follows.

Run `sh replay.sh` here with Python 3. The [initial protocol](protocol.md) and [finite-action follow-up](lattice.md) are included with hashes.
