# R601 | One local pulse can distinguish the arithmetic in principle

**An ideal scalar velocity impulse at one site and displacement read at the same site exclude every real symmetric translation-invariant isospectral operator on a finite Abelian group, for both 125 and 625 components.** This statement assumes the original sign-even quartic law, canonical kinetic term and unit vacuum. It concerns the full second-order response with exact spectral information. Finite-duration discrimination is much weaker. I tested a local shaped force against R600's explicit Abelian comparator and observed substantial precision requirements.

## The observation and its scope

Let M denote the native graph operator, or an isospectral candidate. There are no smooth gradients. Let e be a coordinate unit vector at the detector. Start at X=1, velocity εe. Record eᵀ(X−1) over time. A canonical coordinate port, amplitude calibration, repeatable resets, the original potential V=(X²)ᵀM(X²)/8 and the homogeneous equilibrium M1=0 are supplied. Comparison uses the same quartic prescription with the candidate operator. Arbitrary nonlinear laws or arbitrary observation maps are outside the test. The candidate need not respect named counter charges, be a positive-weight graph or preserve spatial locality.

Let Pⱼ denote the spectral projector at distinct eigenvalue λⱼ, and Kⱼ=N Pⱼ e. The λⱼ are ordered with λ₀=0, a=λ₁. Vertex transitivity implies that every Pⱼ has diagonal rank(Pⱼ)/N, so the entire linear response of the port agrees. In ideal data all modes are visible. The expansion X=1+εu+ε²v+… gives

    u = Σⱼ Kⱼ sin(√λⱼ t)/(N√λⱼ)
    v'' + Mv = −u(Mu) − M(u²)/2.

The zero-mode sine quotient means t. Take the Taylor coefficient first on each finite interval. An indefinitely long finite-amplitude run would not realize this limit. Define

    T₁₁ⱼ = (1/N) Σₓ K₁(x)² Kⱼ(x)
    S = Σⱼ T₁₁ⱼ (2a+λⱼ)/(λⱼ−4a).

The coefficient of cos(2√a t) in eᵀv is **S/(4aN²)**. Indeed the lightest-band square gives the cosine part of forcing (2a+M)K₁²/(4aN²). Its particular solution uses (M−4a I)⁻¹. No other input pair contributes to this frequency. gap.py uses the integer interval routines and exact spectral formulas of R600 to bound all other sums and differences away by >.027457075 for 125 components and >.001015631 for 625. This also excludes an output pole there. Homogeneous outputs, zero-frequency polynomials and possible resonances at other frequencies are separate exponential-polynomial terms. Exact analytic data on an open interval identify their coefficients by linear independence.

In an Abelian translation law each Kⱼ is a sum of characters. Hence every T₁₁ⱼ is an integer counting triples with trivial product. An integer-valued linear functional of the T's would not by itself solve this problem because the local signal gives just their weighted sum. The key fact is that the **weighted sum** cannot have the native value for *any* integer vector.

## Exact obstruction at 61

Use a prime above 61 with √5 reducing to 26. Such a prime exists by extending the homomorphism on the quadratic integer ring to a prime in the splitting field. The roots

    a,a′=(15−√5 ∓ √(70+2√5))/32

both reduce to 13. Their difference δ vanishes. The other quadratic pair has irreducible reduction (λ−7)²−8. The ten remaining distinct 125-cell levels reduce to 0,33,21,5,42,54,12,35,17,30. The 625-cell spectrum consists of these 14 levels and their shifts by the two nonzero fifth-cycle levels reducing to 33,21. In particular **4a reduces to 52 and is absent**, including all shifts. Every weight (2a+λⱼ)/(λⱼ−4a) is integral at this prime. Therefore any Abelian candidate satisfies

    δ² S ≡ 0.

For the native 125-cell operator let Q(t) be the monic product over its other twelve distinct levels excluding a,a′. The spectral projector obeys

    δ P₁ = (M−a′I) Q(M)/Q(a).

The denominator Q(a) reduces to 32. Compute x=N δ P₁ e and y=N(M−4aI)⁻¹(M+2aI)e over the residue field. Then

    δ² S = (x²)ᵀy/N ≡ 49 mod 61.

proof.py computes the arrays on the graph by integer matrix products, verifies the reduced eigenvector identity and solves the rational-function column by modular elimination. This is a direct contradiction. For 625 components the operator is the tensor sum with the fifth cycle. The first projector is P₁ on the 125-cell factor tensored with the constant projector, so K₁ is independent of the extra coordinate. Its square probes only the unshifted part of the rational function and S is identical. This argument excludes every Abelian isospectral assignment without enumerating them.

A deliberately crude precision bound is possible. Write Eⱼ=8λⱼ, A=8a. They are algebraic integers since 8M is integral. Let d count distinct eigenvalues. Multiply a nonzero native-minus-Abelian S difference by

    Δ³ D,   Δ=∏_{j≠1}(A−Eⱼ),   D=∏ⱼ(Eⱼ−4A).

This clears denominators. Two factors Δ clear K₁² and D clears the rational matrix function by polynomial division of ∏(t−Eⱼ) at 4A. The 1/N in the S expression cancels the N multiplying the rational-function column. Every conjugate of the spectrum stays in [0,11] in these scaled units. The conjugate native T values remain nonnegative by the positive semidefinite Schur square of the projector and transitivity, and sum to 100 since the conjugated rank stays 10. Abelian counts also sum to 100. Thus the absolute conjugate numerator is at most 200·33·44^(d−1)·11^(3d−3). The radical field has degree at most 32 (five successive square roots). A nonzero algebraic integer has norm of absolute value at least one. bound.py gives conservative lower bounds on |ΔS| of 10⁻²¹⁰⁴ and 10⁻⁵¹⁵⁵ for the two cell sizes. These numbers are mathematically sufficient and operationally useless. They do not estimate how close a real alternative comes.

## What survives in finite data?

**Two local kicks.** Apply opposite velocity impulses at t=−1,+1. The linear motion for t>1 becomes a cosine sum with coefficient Dⱼ=2 sin(√λⱼ)/√λⱼ per projector, preventing a secular linear zero-mode drift. The new local cosine coefficient is −D₁² S/(4N²). For leapfrog use Ωⱼ=2 asin(dt √λⱼ/2)/dt and Dⱼ=2dt sin(Ωⱼ)/sin(dt Ωⱼ), and replace 4a in the denominator by 4a−dt²a². Taper with sin¹² over the observation window. At N=125, dt=1/16 and t=2400 the nonlinear ±.0000625 estimates are −211.9712 native and −313.2492 comparator, close to discrete targets −211.9670 and −313.2430. Shorter windows failed badly. At N=625 even the exact second variation gave −3273 at t=30000 instead of −211.97. The nearby frequency leaks through this filter. No reliable discrimination by these two kicks was obtained at full size.

**Temporal control at the same port.** To improve the 625-cell readout, use the known list of levels to choose 800 scalar impulses at integral times −800,…,−1. For each band impose a zero sine-quadrature condition and zero displacement except for a weight N in the first band. The cosine and discrete sine-quotient rows defining these constraints are given in shape.py. A minimum-norm solution has norm 11.23 and largest weight .587 at dt=1/16. The first-order state at release has the form K₁ cos(Ω₁t). No spatial actuator or distributed measurement is used. The linear target is effectively created by temporal steering. Nonlinear responses generated *during* steering are unknown. Their second-order continuation is homogeneous and can be removed as nuisance terms.

Project the subsequent local signed-even displacement coefficient orthogonally off all natural sines and cosines, 1,t,t². Fit the remaining cosine at twice Ω₁ and multiply by −4. This yields S with the leapfrog denominator. At each drive scale ε form [X(+ε)+X(−ε)−2]/(2ε²) at the detector. Eliminate leading even bias by combining ε=.000025 and ε/4. No tangent output enters the nonlinear estimate.

| 625 components, t=600 after release | Discrete prediction | Exact second variation | Nonlinear estimate |
|---|---:|---:|---:|
| Native, dt=1/8 | −212.345904 | −212.345904 | −212.352327 |
| Native, dt=1/16 | −211.966994 | −211.966994 | −211.973594 |
| Abelian example, dt=1/8 | −313.965938 | −313.965938 | −313.972066 |
| Abelian example, dt=1/16 | −313.242952 | −313.242952 | −313.249200 |

The continuum values are −211.841036 and −313.002873. Timestep extrapolation gives −211.84735 and −313.00824. A 240-unit readout amplifies errors by over 60,000 and fails. At 1200 units the linear noise gain falls, but nonlinear extrapolation error grows to about .1. At t=600 and dt=1/16 the readout norm is 1.325 on the normalized second coefficient. With the smaller drive, independent RMS σ on raw displacements alone would give approximately 2.4×10¹⁰ σ uncertainty in S before extrapolation. This result resolves one comparator under ideal numerical conditions, without a general experimental precision guarantee.

## Replay

Run `sh replay.sh` from this directory. Requires a C++17 compiler and NumPy. proof.py, gap.py and mat.py reuse the graph, comparator and interval tools from R600. pulse.cpp and drive.cpp evolve local perturbations in double precision and simultaneously integrate the first and second variations for independent controls. readout.py and project.py score the reduced single-site outputs. The raw matrices and scalar histories are reproducible by replay. CPU only.
