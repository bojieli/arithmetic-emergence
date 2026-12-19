# Exact radial coefficient bounds

Set L=60s and a=.0031655. Translate time so the incident pulse starts at 0. Its factor is h′(t)=A(t/L)=1−a[S(t/L)−S(t/L−2)], with S the quintic smoothstep clamped to [0,1]. Define H′=A, H(0)=0, g(T)=L G(T/L), G=H⁻¹, w=G′. Then

    κ(T,R) = w(x+ρ) w(x−ρ) / m²,   x=T/L, ρ=R/L,
    m = (G(x+ρ)−G(x−ρ))/(2ρ).

R885 gives (∂TT−Δ)χ+κ f(χ)=0 for Rχ=rF. This is the exact coefficient because r=(g(T+R)−g(T−R))/2. Denote global bounds on w by 0<l≤w≤u and on its j-th derivatives by Dⱼ, j=1,2,3. D₃ is essential supremum. A is C² and piecewise smooth, so w″ is globally Lipschitz. Write e=(w₊+w₋)/2, d=(w₊−w₋)/2. The normalized trapezoid error satisfies |e−m|≤ρ²D₂/3 by integrating the second derivative against the nonnegative Peano kernel. The x derivative has the same bound with D₃. Also |d|≤ρD₁, |dₓ|≤ρD₂. Since κ−1=[(e−m)(e+m)−d²]/m²,

    N = 2uD₂/3 + D₁²,
    K₀=N/l²,
    K₁=(2uD₃/3 + 8D₁D₂/3)/l² + 2D₁N/l³,
    |κ−1| ≤ K₀ R²/L²,      |∂T κ| ≤ K₁ R²/L³.

The bounds include transition endpoints. Global alternatives are C₀=(u/l)²−1 and C₁/L with C₁=4D₁u²/l³. Take the lesser bound or interpolate. For 0≤α≤2 put Bⱼ=Cⱼ^(1−α/2) Kⱼ^(α/2). Then |κ−1|≤B₀ R^α/L^α and |∂Tκ|≤B₁ R^α/L^(1+α). No compact receiver is assumed here.

Let a₋=1−a, Aⱼ=max |A^(j)|. Both signs obey l=1/(1+a), u=1/a₋ and

    D₁ ≤ A₁/a₋³
    D₂ ≤ A₂/a₋⁴ + 3A₁²/a₋⁵
    D₃ ≤ A₃/a₋⁵ + 10A₁A₂/a₋⁶ + 15A₁³/a₋⁷.

Here A₁=15a/8, A₂=10a/√3 and A₃=60a. They are bounds per dimensionless transition time. check.py tests these estimates directly.

## Work

For the graph operator M≥0, V=⟨χ²,Mχ²⟩/8≥0 and f=∇V. On full space, assuming a regular finite-energy solution and no incoming boundary work in the transformed frame,

    Eκ=∫ [ (|χ_T|²+|∇χ|²)/2 + κ V ] d³R,
    dEκ/dT = ∫ (∂Tκ)V d³R.

Ordinary energy E₁ replaces κ by 1. Initial data are exactly isolated in the transformed frame because the pulse is initially outside the receiver. For a window of length CL and Mα=sup_T ∫R^α V d³R,

    sup |E₁(T)−E₁(initial)| ≤ (B₀+C B₁) Mα/L^α.

If the wave has completely passed compact support, the B₀ endpoint term drops. If moments are bounded relative to Eκ with Mα(T)≤R_eff^α Eκ(T), then |log(Eκ/Eκ(initial))|≤C B₁ (R_eff/L)^α. This gives a uniform energy estimate at small relative size. For a fixed initial receiver and bounded second moment this yields order L⁻², independently of Fourier zeros. Only the potential energy needs that moment. The effectively massless common field can have an extended tail without costing V. Outgoing charged radiation can invalidate the hypothesis.

## From work to timing

If a single isolated branch has an instantaneous frequency Ω(E₁), with bounded derivative and with any other direct contribution bounded by a constant times Mα/L^α, the frequency discrepancy is O(L^−α). Over O(L) times the resulting phase discrepancy is O(L^(1−α)). This implies vanishing accumulated phase for α>1. Neither assumption follows from conserved energy alone. In a multi-action receiver one must impose an equally strong bound on the variation of each frequency-relevant quantity and on any phase-dependent or geometric contribution. A permanent post-pulse frequency difference however small accumulates unbounded phase if the observation horizon tends to infinity first.

An alternate first-order sufficient condition avoids reducing dynamics to one action. Suppose the isolated tangent propagator from a source in L² to a norm controlling the readout is bounded by K(1+T−u)^p and sup‖R² f(F(u))‖₂≤J. Then the curvature derivative at zero incident amplitude satisfies a Duhamel bound K J K₀ CL(1+CL)^p/L², with K₀ replaced by its linear coefficient in amplitude. This vanishes for p<1. A bounded oscillator propagator with fixed gap is one example. A phase readout must have a uniform endpoint Lipschitz estimate in the chosen norm or be explicitly included as an augmented variable. An integrated count may lose another power of L. An instantaneous gap for a time-dependent operator does not ensure the assumed bound. A Jordan block coupling action to phase generically allows p=1. Nonlinear state convergence would require an analogous uniform nonlinear response bound.
