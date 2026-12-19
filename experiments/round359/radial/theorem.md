# Which dimensions support weak binding with a measurable scalar tail?

Consider only D=2,3,4,5, radial fields in infinite Euclidean space, and the reduced wave–Schrödinger model defined here. The statement concerns these equations, with a prescribed spatial dimension. It does not imply that those equations, their scalar interaction or their dimension follow from the microscopic dynamics.

## Claim

Fix a positive finite reference length L, unit radial action and a positive scalar sixth-power energy with coefficient 1/6. Vary the matter–scalar coupling g>0. In this family **D=3 is the only tested dimension admitting radial ground states for every g>0 with nonzero limiting scalar flux**. In D=2 the ground states exist for all positive couplings, but finite scalar energy forces that flux to vanish. In D=4,5 sufficiently weak coupling precludes a bound ground state or a regular stationary solution. At sufficiently strong coupling both can admit bound ground states with nonzero scalar flux.

The minimizing sets below are stable as sets against radial fixed-action perturbations, conditional on global evolution with energy and action conservation. The proof does not establish uniqueness, asymptotic relaxation, nonspherical stability or stability of a moving wave. It neither proves formation from the simulated shells nor requires a simulation.

## Definitions and estimates

Let C=L^(3−D), J=C r^(D−1), dν=J dr and Δ_J f=(J f′)′/J. The surface-area constant of a unit sphere is omitted. The equations and energy at action ∫|ψ|² dν=1 are

    i ψ_t = −Δ_J ψ − g φ ψ,        φ_tt = Δ_J φ + g |ψ|² − φ⁵,
    E = T + H + V − M + ½∫φ_t² dν,
    T = ∫|ψ′|² dν,   H = ½∫φ′² dν,   V = ⅙∫φ⁶ dν,   M = g∫φ |ψ|² dν.

Use radial ψ∈H¹, real φ∈L⁶ with gradient in L², and φ_t∈L². All norms use dν. A radial ground state minimizes E at unit action in these spaces. It has φ_t=0.

The following bounds hold in this range of dimensions. Write q=|ψ|². Integrating (|ψ|²)′ outward from r and using monotonicity of J gives

    q(r) ≤ 2√T / J(r).

Integrating J′q by parts and applying Cauchy–Schwarz gives ∫q/r dν ≤ 2√T/(D−1). Both estimates follow first for smooth functions and extend by density. With p=(D−1)/5<1, on any measurable set B,

    ∫_B q^(6/5) dν ≤ (2√T/C)^(1/5) (∫_B q dν)^(1−p) (2√T/(D−1))^p.

On the whole domain this is a constant times T^(D/10). On r>R one can instead use (2√T/C)^(1/5) R^(−p). By Hölder and Young the energy controls T, H, V and ∫φ_t² on every upper sublevel at fixed action. Indeed, |M|≤V/2 + const·g^(6/5) T^(D/10) and D/10<1.

## Negative infimum gives a radial minimizer and stability of the set

For a minimizing sequence, the bounded fields have weakly convergent subsequences. On finite annuli the matter sequence is compact in L^(12/5) by one-dimensional H¹ compactness. The preceding estimates control the tails at infinity and the origin uniformly, since ∫₀^ε q dν ≤ ε·2√T/(D−1). Hence the matter converges strongly in L^(12/5), and M converges by pairing q with weak L⁶ convergence of φ.

Suppose the infimum is negative. The limit has action m≤1 and energy no larger than the infimum by lower semicontinuity. Its negative energy requires m>0 and T−M<0. If m<1, replacing ψ by ψ/√m strictly decreases the energy at fixed φ and violates the infimum. Thus m=1 and the limit minimizes. Equality in the lower-semicontinuity bounds now gives convergence of the separate positive norms, hence strong convergence in H¹ for ψ, in gradient L² and L⁶ for φ, and in L² for φ_t. Every minimizing sequence is precompact in this topology.

If fixed-action evolutions starting arbitrarily near the minimizing set could reach a fixed positive distance from it, the states at the exit times would be a minimizing sequence by energy conservation. Precompactness contradicts that distance. This proves orbital stability of the whole radial minimizing set under the stated dynamical assumptions. The argument allows multiple profiles and phases. A distinct consequence is that every negative-energy radial trajectory must keep nonzero action inside some fixed finite radius. Otherwise along an escaping sequence the estimates above force ∫q^(6/5)→0 and M→0, contradicting negative energy. No convergence to a minimizer follows.

A constrained minimizer satisfies the weak stationary equations with ψ=e^(−iμt)U,

    (−Δ_J−g φ)U=μU,       −Δ_J φ+φ⁵=g|U|²,       μ=T−M<0.

The scalar is nonnegative by testing against its negative part. The arguments below require no uniqueness of U.

## Trial states

Use normalized ψ proportional to exp[−r²/(2R²)] and φ=a exp[−r²/(2R²)]. Direct integration gives

    T=D/(2R²),
    H=C Γ(D/2) D R^(D−2) a²/8,
    V=C Γ(D/2) R^D a⁶/(12·3^(D/2)),
    M=g a (2/3)^(D/2).

Set a=R^(−3/2). For D=2,3, T,H,V are O(R⁻²) or smaller. For every fixed g>0, M eventually dominates and E<0. Arbitrarily weak binding in this statement may require arbitrarily broad states. It does not give uniform size or luminosity.

For fixed L and D=4,5, choosing g sufficiently large also makes the trial energy negative. At g=1 and L=32, R=3 with a=1 in D=4 and a=2 in D=5 gives energies below −.058 and −.252 respectively. Both remain negative at L=78. This illustrates the distinction between existence and spontaneous formation.

## Why weak coupling fails in D=4 and D=5

For regular stationary solutions with finite energy and scalar tending to zero, write F=−Jφ′. The static flux equation F′=J(gq−φ⁵) gives F≤g and φ≤g r^(2−D)/[C(D−2)] for D>2. More sharply the scalar is bounded above by the unscreened potential obtained by omitting φ⁵. Integrate F′ and then F/J to obtain

    M ≤ g²/[C(D−2)] ∬ q(r) q(s) / max(r,s)^(D−2) dν(r) dν(s).

The radial Hardy estimate ∫q/r² dν ≤ 4T/(D−2)² follows from integrating (J/r)′ q by parts. The stationary scalar identity is M=2H+6V. Dilation U→λ^(D/2)U(λr), φ→λ^(D−2)φ(λr) preserves action. Differentiating at 1 gives

    2T+(D−2)(H−M)+(5D−12)V=0.

A minimizer obeys this identity by minimization along the dilation. For other stationary solutions assume validity of dilation differentiation or the corresponding cutoff virial identity. These are the stationarity conditions used for the exclusions.

In D=4 the pair bound gives M≤g²LT/2. The virial identity requires 2T=M−2V<M. Thus g² L≤4 is impossible.

In D=5 put x=√T. Bound max(r,s)⁻³ by (rs)^(−3/2) and interpolate the Hardy integral with unit action. This gives M≤(8/81)g²L² x³. Integrating U′ from r to infinity also gives q(r)≤T L²/(3r³), hence

    ∫q^(6/5)dν ≤ 3^(−1/5)(4/9)^(3/10) L^(2/5) x = C₅ L^(2/5) x.

From Hölder and 6V≤M, M≤g^(6/5)∫q^(6/5)dν. Taking the geometric mean of the two bounds yields

    M/T ≤ √[(8/81) C₅] g^(8/5) L^(6/5).

The virial identity requires 2T=3H+5V=3M/2−4V<3M/2. At g=1 this rules out L≤4.0440. These bounds are sufficient exclusions, not exact critical couplings. Since a negative infimum would produce a minimizing stationary state, the exclusions also rule out any negative-energy initial data at those parameters.

## Is a bound state visible at long distance?

Every finite-energy weak stationary scalar has F′=J(gq−φ⁵). The origin integration constant is zero by finite gradient energy. The limiting flux exists in the extended real line since the positive term is integrable and the negative term has a fixed sign. In D=2, ∫F²/J dr<∞ forces F(∞)=0. This is complete screening of the integrated source. A nontrivial local field may still remain.

In D≥3, φ≥0 tends to zero and is bounded above by g r^(2−D)/[C(D−2)]. The flux has a finite limit, since Jφ⁵ is integrable on the tail. A negative limit contradicts φ≥0. Suppose the limit is zero. Set B_R=sup_{r≥R} r^(D−2) φ(r). The scalar is positive away from the origin by the local strong maximum principle applied to −Δ_J+φ⁴ on annuli and the nonzero source, so B_R>0. For r≥R,

    F(r) ≤ ∫ᵣ^∞ Jφ⁵ ds ≤ C B_R⁵ r^(10−4D)/(4D−10),
    φ(r) ≤ B_R⁵ r^(12−5D)/[(4D−10)(5D−12)].

Consequently 1≤B_R⁴ R^(10−4D)/[(4D−10)(5D−12)], contradicting bounded B_R for large R. The limiting flux is strictly positive. Integration shows φ(r)∼F(∞)r^(2−D)/[C(D−2)].

This compatibility test uses a **static scalar** response. It assumes the chosen field content, scaling of coefficients and radial measure. It does not establish universality of free fall, relativistic gravity or a reason the universe must realize these criteria.

## A quantitative D=3 check

In D=3, C=1. The stationary identities give M=4T and E=−T−2V. Completing the square ∫|U′+aU|²r²dr≥0 and optimizing a yields ∫q r dr≤√T. The unscreened potential bound gives M≤g²√T, so √T≤g²/4. The full radial potential bound, now also used at the center, gives

    φ(r) ≤ min(g∫q(s)s ds, g/r) ≤ min(g³/4, g/r).

Integrate the fifth power against r² dr, splitting at 4/g². The scalar screening term satisfies ∫φ⁵ r² dr≤5g⁹/96. Thus

    1 − 5g⁸/96 ≤ F(∞)/g ≤ 1.

At g=1 every unit-action D=3 radial ground state keeps at least 94.79% of its unscreened charge. The fraction tends to one at weak coupling even as the absolute flux tends to zero. This estimate does not apply to the time-dependent collapse signal.

For 0<g≤1 the Gaussian trial with R=12/g² and a=g³/15 gives E<−.008g⁴. Since M=4T≥6V, E=−T−2V≥−7T/3. Hence the inverse kinetic length √T is between √(.024/7) g² and g²/4. Its reciprocal diverges like g⁻². This is a scale of the stationary profile, without a claim that the radius of a fixed action percentile has exactly that coefficient.
