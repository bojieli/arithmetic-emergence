# A sourced transverse response at matched incident energy

Retain the temporal and magnetic notation of derivation.md. The normalized source and detector densities follow straight leading trajectories Wₛ=vτ and Wₚ=60v+u(τ−60), with τ=t/L. The source amplitude is held at fixed positive energy for the free continuum field. In a common normalization this is

    E = ⟨hᵣ⟩/2 ∫ [|∂t f|²/α + μᵣ |f|² + W |∇f|²] dx .

We hold this equal to .05²⟨h₁⟩μ₁ times the integrated squared width-12 envelope. The launch has ∂t f=−iω f and axial carrier k. Let I be the integral of the squared envelope and G the integrated squared envelope gradient divided by I. The energy per squared amplitude is ⟨hᵣ⟩ I(μᵣ+Wk²+WG/2). In the actual discretization use the exact quadratic of the shifted discrete spatial operator to normalize the sampled Cauchy data. This fixes the semidiscrete positive energy at insertion. It does not force exact conservation of a fully discrete time-step energy or the nonlinear model's energy.

Under dilation G decreases as L⁻². At leading order all full interactions then have identical integrated massless emission. The full spatial source term and the internal term sum to half the free energy in the convention above. The blended law emits only the internal fraction 1−v²/c², where c²=αW. For the moving detector, retain its carrier in the spatial-reception term. The full interaction has forcing 2β(μₚ+W kₚ²)m g and the blend 2βμₚ m g at leading order. Spatial propagation transports the resonant phase along the unperturbed detector velocity. R235's transverse gradient coefficient is thereby sampled along each detector characteristic. The current predicted here is read at the common fast phase and includes the factor ρ rather than the average over fast phases.

## Independent retarded integral

Define unit-integral radial profiles Pₛ and Pₚ from the tapered squared source and detector envelopes at normalized widths. For the common full reference solve the periodically driven wave equation with zero initial field and derivative,

    (∂τ²−c²Δ)M = (β E /2) Pₛ(X−vτ e_w) .

Then the signed reference velocity prediction is

    U = lim LΔvₓ = γ²ρW(β/α) ∫₅₆⁶⁴ ∫ Pₚ(X−d eₓ−Wₚ e_w) ∂ₓ M(X,τ) dX dτ .

Here γ=.032. For momentum p of the periodic Fourier series let a=p_w v, b=c|p| and j=p_w u. The real part of the temporal kernel after translation to the moving detector is

    8 [sinc(4(j−a)) + (a/b−1) cos(60(a+b)) sinc(4(j+b))/2
                       − (a/b+1) cos(60(a−b)) sinc(4(j−b))/2] / (b²−a²).

Multiply by −pₓ sin(pₓ d), the two radial transforms, the inverse volume and the common constants. The zero spatial mode makes no contribution. Counting both signs in the Fourier sum includes retardation, the finite observation time and periodic images. No straight-ray approximation to the finite-L trajectories is inserted into the simulation.

## Four independent weak-response benchmarks

For comparison take η=diag(−1,1,1,1), s=v/c and z=u/c. Use coordinates with x⁰=ct. Write the source velocity vector S=(1,0,0,s) and detector vector V=(1,0,0,z), lowering indices with η. Fix the same positive incident energy and retarded profile in each benchmark. In the chosen transverse direction the unperturbed velocity is zero. For a perturbation h with no mixed transverse components the first-order transverse geodesic acceleration is c²∂ₓ(hₐᵦVᵃVᵇ)/2. This follows by substituting the metric perturbation in the connection. The nonaffine correction is proportional to the vanishing incoming transverse velocity. Normalize the common amplitude Φ to reproduce U in the rest pair. No measured number enters that normalization.

* Preferred-frame lapse. Only h₀₀=2Φ is nonzero. The factor multiplying U is 1.
* Conformal response coupled to the source trace. With hₐᵦ=−2Φ(1−s²)ηₐᵦ the factor is (1−s²)(1−z²).
* Rank-one response. With hₐᵦ=2Φ SₐSᵦ the factor is (1−sz)².
* Trace-reversed tensor response. With hₐᵦ=4Φ[SₐSᵦ+(1−s²)ηₐᵦ/2] the factor is 2(1−sz)²−(1−s²)(1−z²).

These compare explicitly specified couplings to the same causal convolution. They do not solve gravitational initial-value constraints. In particular a source switched on in an initially empty periodic mediator is not an isolated gravitating body with a pre-existing field. Agreement with one factor cannot establish a metric theory. Disagreement with another does not constitute a test of that theory against nature.
