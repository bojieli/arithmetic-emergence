# Taylor coefficients of a local arithmetic reading

Let z denote the five-valued counter, δ=2π/5, and i a base site with axial index and x,y coordinates. In the rescaled variables of R175 write

    uᵢ(z) = μᵢ + Re(Uᵢ exp(iδz) + Wᵢ exp(2iδz)).

The initial mean vanishes when we omit random displacement noise in the prediction. The first counter mode U carries all three pulses. The second mode W is the stationary prepared clock, with transverse eigenvector ψ(x,y)=f(y) exp(−2iδxy), where f(0)=1 and f(y≠0)=(√5−1)/4. This convention makes |U|²/2 and |W|²/2 the counter-averaged squared fields. A bond difference for mode r uses ΔX=Xᵢ−exp(irδτᵢⱼ)Xⱼ. The two y edges have τ=±x, all others zero.

The linear operator Lᵣ is a weighted sum of Δ on the four transverse edges and axial jumps ±1 with weight k=Kε², and on axial jumps ±5 with weight h=1+K−k. The interaction weights E use k transversely, .8k on jumps ±1 and .2k on jumps ±4. Define D=1−L₀/[12(1+K)]. The tick-dependent g and the split integrator stay exactly as in R175. Each acceleration force F below updates p by

    p ← p + Δt gₙ² (−Lᵣ X + F) / ε²
    X ← X + Δt p / (gₙ gₙ₊₁).

The first kick is halved. The clock eigenvalue of the transverse Laplacian with unit weights is (5−√5)/2. Consequently the W projection evolves by its own linear recurrence with the projected source. This eliminates transverse sites for the free W and the highest-order W term retained. When a lower-order W term enters a nonlinear product its full transverse structure must be propagated.

## Expansion

Absorb the powers of γ into subscripts, so μ=μ₁+μ₃+…, U=U₀+U₂+…, W=W₀+W₂+…. Simultaneously negating μ and γ preserves charged equations and negates the mean equation. With zero initial mean and analytic finite updates the expansion has these parities. The unmodeled displacement noise violates exact parity in the nonlinear reference. Set s₁=gDμ₁. Writing Σ for oriented interaction edges at a site, the forces are

    Fμ₁ = γ D [g/4 Σ E (|ΔU₀|²+|ΔW₀|²)]
    FX₂ = γ Σ E (s₁ᵢ+s₁ⱼ) ΔX₀,  X=U,W.

The factor 1/4 is the bond prefactor 1/2 times the counter average 1/2. Products between different counter modes vanish identically under the average. There is no fitted strength or subtraction of a baseline. Let Rᵣ denote projection of Wᵣ onto ψ, divided by its squared norm. Projected intensity through second order is |R₀|²+2 Re(conj(R₀)R₂). Use the measured window on this expression before computing the ratio with the corresponding projected power. The reference harmonics use U₀+U₂. Labels come from the same gates and phase rule as R175 applied to these predicted complex numbers.

For the higher calculation use s₃=gDμ₃−s₁³/2, Q=(s₁ᵢ−s₁ⱼ)/g, J=|ΔU₀|²+|ΔW₀|² and

    C₂ = Re(conj(ΔU₀)ΔU₂ + conj(ΔW₀)ΔW₂)
    Fμ₃ = γ D Σ E [(s₁ᵢ+s₁ⱼ)Q + g/2 (Q²+C₂) − 3g s₁ᵢ² J/8]
    FW₄ = γ Σ E [(s₃ᵢ+s₃ⱼ)ΔW₀ + (s₁ᵢ+s₁ⱼ)ΔW₂].

The first bracket term is the counter mean of the linear bond difference times the saturated endpoints. The remaining terms come from the differentiated saturation and squared differences. The fifth power of the smoothed mean first contributes at order five. The intensity correction adds |R₂|²+2 Re(conj(R₀)R₄). The reference waves still use second order. No convergence at γ=.032 follows from analyticity near zero.

## Phase contamination

Let launch phases be α,β,λ for axial carrier indices 0,1,2. At first order in γ the interference mean consists of differences of pairs of launch phases. The intended beat at index two has phase λ−α. The two right launches make a beat λ−β at index one. At cubic order in γ the source is quartic in free charged fields, allowing twice that beat, 2(λ−β), at the same index two. An index here describes a modulated envelope. Finite envelopes and the finite detector kernel do not project perfectly onto a single axial index. Other third- and higher-order terms can contribute. At fixed α and λ varying β allows an empirical Fourier test. A nine-point sweep resolves the −2 phase dependence modulo nine. It cannot identify the perturbative order by itself.

For b=v=0, if the reference phases equal α and λ up to signs, and this extra beat has a real coefficient and dominates, the predicted late label is

    3 round(2(α+λ−2β)/δ) mod 5.

This qualitative approximation assumes thresholds pass. It uses no measured phases. It makes no prediction of the complex amplitude.
