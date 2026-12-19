# A nonlinear field allows binding in two spatial dimensions

The attractive sign of the static interaction follows from the added potential in [round 107](../../round107/source/report.md). Keeping only linear neutral exchange gives the familiar dimension test in [the dilation study](../dilation/report.md). That approximation has an important limitation at large distances. The original logarithmic force gives the neutral field a positive quartic energy. Even an arbitrarily weak source can make this term essential far away.

**With the quartic term retained, a two-dimensional effective model has finite static field energy and a strict fixed-action minimum against dilations.** This is a counterexample to choosing three dimensions by those two requirements alone. It is a result for a reduced energy functional. We have no proof that a solution of the full discrete time rule follows this functional for a binding time.

## From the microscopic rule to the signs

Take the positive Laplacian L on the twisted five-counter graph with nearest coefficient κ = 0.20890894205034952, fifth coefficient one, both multiplied by 3/d. The x and y directions carry the twist. The checkerboard eigenvalue C = 12(1+κ) stays fixed. Space and time steps are h = 0.2. Write P for counter averaging, w = (I−P)u, S = (I−L/C)Pu. The modification is −γ Σ S w Lw, with γ = 0.001. Use the [standing clock](../../round107/lapse/report.md) at a lower charged band minimum and choose one magnetic cell and one temporal frequency sign.

Let U = (A,B,−B,−A) and then its negative, with A = 84.79318771573914 and B = 35.209983648649875. The background is σU with σ the spatial checker sign. For perturbations the force derivative is f′(U) = −0.8 + 0.2 ln |U|. A scalar temporal mode at spatial eigenvalue λ obeys

    pₙ₊₁ = [2 + h²(f′(Uₙ) − λ)] pₙ − pₙ₋₁.

Use the lower branch pₙ₊₄ = exp(−4ihω) pₙ with p₀=1. Its positive action factor is I = Im(conj(pₙ)pₙ₋₁)/h. It is constant by the recurrence. Let the charged wave be the real part of a slowly varying complex amplitude times p and a charged spatial mode of mean squared norm one. Then ρ = |ψ|² = I |amplitude|²/2 is the leading action density in continuum volume units. This normalization is a choice of units. No exact conserved action for arbitrary nonlinear data is assumed.

Use g = 2(1,η,η,1)/(1+η), where η = 1+h² f′(A). This is the nearly static temporal ground vector normalized to mean one on the tuned orbit. Brackets below denote four-sample averages. Differentiating the scalar recurrence against the Floquet mode, summing by parts and keeping the boundary phase terms gives

    ∂ω/∂λ = ⟨|p|²⟩/(2I).
    q = γ λ ⟨g |p|²⟩ / I.
    δω = −q Φ + O(Φ²).

Indeed the first-order stiffness change from S=Φg is −2γλΦg. The original term linear in Φ exchanges the two parity modes and has no diagonal matrix element on this isolated branch. Independently the neutral source from γ P(w Lw) projects on g to give +qρ. The neutral filter has unit gain at zero momentum. Thus the same q enters both equations, with attraction when the response is positive. The g normalization places G = ⟨g²⟩ in the gradient energy, not in q.

For angular harmonic r the rest spatial eigenvalue is (3/d)κ(4−z), where z is the largest root of

    Hᵣ(z) = z⁵ − 10z³ + [15−10 cos(2πr/5)]z = 4.

Under transverse physical momentum k, the right side becomes 2 cos kₓ + 2 cos kᵧ. The fifth steps add (3/d)|k|² at lowest order. Therefore the dispersion coefficients multiplying k² in the twist plane and along an untwisted axis are

    Kₓ = Kᵧ = (3/d)(1+κ/Hᵣ′(z)) ∂ω/∂λ,
    K_W = (3/d)(1+0.04κ) ∂ω/∂λ.

At d=2 and r=1, q = 0.000570033 and Kₓ = 1.322052. At d=3 and r=1, q = 0.000465178 and Kₓ = 1.078867, K_W = 1.086203. In both dimensions and both harmonics, q computed from the source agrees with opposite-bias frequency differences within 1.7 × 10⁻⁷ relative at biases 0.01, 0.02 and 0.04. Removing γ makes the odd response vanish. The quadratic frequency coefficient β estimated from the same parity-paired calculation at ±0.02 is positive in all four cases, ranging from 5.38 × 10⁻⁵ to 7.63 × 10⁻⁵. This part uses the local carrier through second order in Φ, as follows.

## The first nonlinear term in the neutral equation

At homogeneous bias expand the real field as σ(U+cΦ²) + gΦ + O(Φ³). For F(u)=u(−1+0.2 ln|u|), the nonlinear acceleration through third order at the checkerboard is 0.1 σ v²/U − v³/(30 U²), where v is the total perturbation. Write c=(c₀,c₁,−c₁,−c₀) and then reverse its sign. At second order,

    (C−25−f′(A)) c₀ + 25 c₁ = 0.1 g₀²/A
    25 c₀ + (C−75−f′(B)) c₁ = 0.1 g₁²/B.

Projection of the third-order equation on the null vector g removes the unknown periodic correction of that order. The constant force needed to maintain the bias becomes J = bΦ³ + higher orders with

    b = ⟨g⁴/(30U²) − 0.2 g² c/U⟩ = 3.96334522 × 10⁻⁵.

This gives J ≈ 2.53654 × 10⁻⁹ at Φ = 0.04, consistent with the independent [periodic reference](../../round107/stability/report.md). The two contributions involve both the direct cubic term and the carrier's response to quadratic forcing. The sign is restoring in the free equation.

The candidate static energy after subtracting the rest frequency times the action is

    E = Σ Kᵢ ∫ |∂ᵢψ|² + u ∫ ρ²
        + (a/2) ∫ |∇Φ|² + (b/4) ∫ Φ⁴
        + β ∫ ρ Φ² − q ∫ ρ Φ,
    a = (3/d)(1+0.04κ) G.

The contact coefficient u stands for finite local charged interactions. We do not determine u here. The numerical test sets it to zero. The analytical result below allows either sign for any finite u at sufficiently small fixed action N = ∫ρ. This energy is a proposed static approximation to slow scalar envelopes on a chosen carrier. Eliminating a radiating field by instantaneous minimization, truncating the amplitude expansion and ignoring other bands are additional assumptions.

With b=β=0, eliminating Φ gives the attractive Hartree energy −q²⟨ρ,(−Δ)⁻¹ρ⟩/(2a). With b retained the equation is

    −a ΔΦ + b Φ³ + 2βρΦ = qρ.

At fixed nonzero action and width R, linear Poisson scaling gives Φ of order R^(2−d) in dimensions above two. Thus the cubic-to-source ratio scales as R^(6−2d). In three dimensions this correction can be small at weak action, but increasing R at fixed action alone does not remove it. In two dimensions a linear source with nonzero integral has no finite-energy decaying Poisson field. The positive cubic term changes the large-distance boundary problem. Outside a two-dimensional radial source the exact solution Φ = √(a/b)/r has finite gradient and quartic energy at infinity. A singular formula at the origin is unnecessary. For example Φ = √(a/b)/√(r²+R²) has smooth positive source qρ = 3a√(a/b)R²/(r²+R²)^(5/2) when β=0. This explicit example is a field solution for a prescribed density, not a stationary charged wave.

## A strictly stable dilation in two dimensions

Here Kₓ=Kᵧ=K>0, a,b>0, q>0 and β≥0. Put T=K∫|∇ψ|²+u∫ρ² and V=b∫Φ⁴/4. We show a minimum exists on the plane for ψ in H¹ with ∫ρ=N and Φ in L⁴ with square-integrable gradient. The static field need not be in L².

First, the two-dimensional interpolation bound ∫|ψ|⁴ ≤ c N ∫|∇ψ|² makes T positive and coercive for u negative at small enough N. For u≥0 this restriction is unnecessary. One proof integrates the two coordinate derivatives of |ψ|² separately from minus infinity and applies Cauchy–Schwarz to the product, giving c=2. Hölder and interpolation also give ∫ρ|Φ| ≤ c₁ N^(3/4) ∥∇ψ∥₂^(1/2) ∥Φ∥₄. The kinetic and quartic terms therefore bound the energy below and bound all three derivative and field norms along a minimizing sequence.

The infimum is strictly negative. Use a normalized smooth profile ψ_R=R⁻¹ψ(x/R) with mass N and a positive overlapping test field Φ_R=t R^(−2/3)F(x/R). The quartic and attractive energies scale as R^(−2/3) with combined negative coefficient for small t>0. The field gradient and mixed term scale as R^(−4/3), and T as R⁻².

A minimizing sequence may be taken radial and decreasing. To justify this with the mixed term, first truncate Φ to [0,q/(2β)] for β>0, or take its positive part for β=0. This reduces every field cost. On this interval qΦ−βΦ² increases, so simultaneous symmetric decreasing rearrangement of Φ and |ψ| increases the integral of ρ(qΦ−βΦ²) while leaving pure powers unchanged. The gradient costs cannot increase by the level-set form of the isoperimetric inequality and Cauchy–Schwarz. The radial sequence of ψ is compact in L^(8/3) by local H¹ compactness and the uniform tail bound |ψ(r)|² ≤ N/(πr²). The attractive integral converges by the resulting strong density convergence in L^(4/3) and weak L⁴ convergence of Φ. Strong L⁴ convergence of ψ follows in the same way using local compactness and the tail bound. The positive mixed term is lower semicontinuous by local almost-everywhere convergence and Fatou's inequality. Norms of gradients and the field quartic are weakly lower semicontinuous.

Finally, if part of the prescribed mass were lost in the weak limit, the limit would have mass M<N and energy at most the negative infimum. Thus M>0. Dilate both arguments x to x/√(N/M), without changing either amplitude. Both gradient energies are unchanged while all other terms multiply by N/M. Those other terms have strictly negative sum. This would yield a lower energy at the prescribed mass, a contradiction. The infimum is attained.

Now rescale the minimizing charged wave to ψ_L(x)=L⁻¹ψ(x/L) at fixed mass and re-solve for the optimal field. In the original spatial coordinates write its pulled-back field as ξ. Then

    E(L) = T/L² + inf_ξ [G₀(ξ) + L² V(ξ)],

where G₀ is the field gradient, mixed and attractive energy in these coordinates. It is convex because β≥0. Holding ξ=Φ gives a differentiable upper bound with a minimum at L=1, hence T=V. Using the supporting plane of G₀ at Φ and stationarity G₀′(Φ)=−V′(Φ), minimize the resulting scalar quartic pointwise. The minimizer of L² ξ⁴/4 − Φ³ξ is ξ=L^(−2/3)Φ. This gives the global inequality

    E(L) − E(1) ≥ T(L⁻²−1) + 3V(1−L^(−2/3))
                = T (x−1)² (x+2),     x=L^(−2/3).

It is strictly positive for every L≠1. The lower quadratic curvature with respect to log L is at least 8T/3, whether or not a second derivative of the relaxed energy is assumed beforehand. The same inequality applies to a width-stationary fixed shape. This is energetic stability under dilation. No dynamical stability theorem for the underlying wave follows.

## Numerical checks

For r=1 in d=2 take ρ=N exp(−r²/R²)/(πR²), so T=KN/R² at u=0. We minimized the field in s=ln(r/R) and solved T=V by bisection. The left boundary at s=−12 is reflecting. The right boundary at 18 or 24 uses Φ_s=−Φ, consistent with the far tail. We discretized the gradient by linear elements, the other integrals by trapezoids and solved the convex field equation by Newton iteration. The curvature from the field Hessian was checked by differences after re-solving at nearby widths. This is a radial continuum calculation. It does not simulate the microscopic field out to the indicated radii.

* With β retained and N=1 the optimum is R≈12,451 model length units, peak Φ≈0.00034055, energy −9.1147 × 10⁻⁸ and curvature divided by T about 3.994.
* At N=0.01 the corresponding values are R≈124,369, peak Φ≈4.7863 × 10⁻⁶, energy −1.3049 × 10⁻¹¹ and curvature divided by T about 4.000.
* Removing β changes the width by less than 0.01% in both cases. Changing the log mesh from 0.02 to 0.01 changes the screened energy by at most 3.10 × 10⁻⁶ relative at the larger cutoff. Changing the cutoff from 18 to 24 at spacing 0.01 changes that energy by less than 6 × 10⁻¹¹ relative. The 0.001 log-width difference check agrees with the Hessian curvature within 4 × 10⁻⁷ relative on the finest meshes.
* With b=β=0 and fixed trial width, extending the outer boundary instead increases the central potential by about 0.000360 for each six-unit increase in log radius at N=1. The energy continues to decrease. This is the expected dependence on the external cutoff for an uncompensated linear field. The numerical boundary in this control only fixes the additive constant at a finite radius.

## What could invalidate the reduction?

The force is expanded about nonzero samples of a periodic background. There is no theorem that the one-band description stays valid on a dispersion time. The magnetic cell has equivalent centers related by translations. Their interactions, the unknown contact coefficient, lattice radiation and feedback on the carrier are absent from the radial test. Projected action can transfer to other bands. The filter and finite bandwidth also modify the source at short distances.

At the selected momenta, the second harmonic from the logarithmic term has counter index 2r, checker-reversed spatial eigenvalue and reversed sign under temporal half-period closure. The third has index 3r and the original parity. We evaluated the difference between the four-step trace and the target trace at all five cell roots for each harmonic. Absolute mismatches exceed 0.32 in both dimensions and bands. The nonzero microscopic neutral harmonics at zero temporal frequency also miss exact resonance. The checker partner of the zero spatial mode is closer, with trace distance only 0.00019457 from −2. This check excludes a few exact resonances at zero packet momentum. It does not control all higher-order or near resonances. The [neutral collision](../../round107/stability/report.md) occurs at a nonzero wave number and survives the added interaction. A spatially slowly varying potential can therefore affect the propagation of other waves even if its static field energy is finite.

The calculation assumes a continuously adjustable, weak, essentially static neutral field and exact critical tuning. Retardation, finite mean drift and detuning can spoil the approximation. The field of a charged wave does not by itself generate the assumed background. Requiring finite *unscreened* energy from the start would exclude this counterexample by assumption. Deriving that requirement from the microscopic force is precisely the unresolved step.

## Replay

The [protocol](protocol.md) records the tests. Run `python3 cell.py`, `python3 run.py`, then `shasum -a 256 -c protocol.sha256 replay.sha256`. Python 3.10 or newer and a C++17 compiler suffice. The byte comparison is machine dependent. cell.json includes the temporal checks and resonance mismatches, and results.json contains every radial mesh, cutoff and comparison. The finite-interval Robin boundary contributes the endpoint gradient term in radial.cpp.
