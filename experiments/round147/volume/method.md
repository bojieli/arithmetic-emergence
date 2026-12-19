# Independent representations of the same finite graph

## Real graph and charge reduction

The visible grid is periodic with m sites on each axis. An additional counter z has five states. A step in Y sends z to z+x, while X and W leave z unchanged. Every inverse is exact. A loop of signed side lengths a,b in X and Y changes z by ab modulo 5. Since m is a multiple of five this is compatible with the periodic seam. The real field in the test is a deviation from the prescribed alternating background. We use

    u(x,y,w,z) = μ(x,y,w) + Re[ ψ(x,y,w) exp(4πi(z−xy)/5) ].

The counter-dependent part has zero average, and the second character inherits the same product as phase 4πab/5. A positive X step on ψ multiplies by exp(−4πiy/5) and a positive Y step has unit phase. A fourth X step uses the inverse of the one-step phase. A fifth step on any axis has unit phase. This choice of gauge is important to the detector. The kernel works in μ and ψ directly, and [counter.cpp](counter.cpp) independently steps all five real residues on a smaller grid.

Write δ=.2/d and ε=1/d. The Laplacians L⁰ and L² are positive sums of weighted differences with and without the second-character phases as appropriate. A nearest bond has K=K₀ε², K₀=.20890894205034952. A fifth-step bond has H=1+K₀−K. Let C=12(1+K₀), T=1−L⁰/C, S=Tμ and b(S)=S/√(1+S²). On directed links of lengths one and four the interaction weights D are .8K and .2K. With tᵢⱼ the phase on a link, define

    Mᵢ = ½ Σⱼ Dᵢⱼ [(Sᵢ−Sⱼ)² + ½|ψᵢ−tᵢⱼψⱼ|²],
    Jᵢ = Σⱼ Dᵢⱼ (bᵢ+bⱼ)(Sᵢ−Sⱼ),
    (Bψ)ᵢ = Σⱼ Dᵢⱼ (bᵢ+bⱼ)(ψᵢ−tᵢⱼψⱼ).

The counter average removes every nonconstant Fourier component of the density, including the square's fourth harmonic. b and B depend on the mean alone. The two-component real representation of ψ plus μ is therefore invariant under the full force of this model. A field with multiple harmonics would not be represented by this experiment.

For either component X, the raw recurrence is Xₙ₊₁=2Xₙ−Xₙ₋₁+.04(fₙ Xₙ+Fₙ). The repeated slope f is .2 log A−.8, .2 log B−.8, .2 log B−.8, .2 log A−.8, using A=84.79318771573914 and B=35.209983648649875. The remaining forces are

    F(μ) = −L⁰μ + T[γ(b′M+J)−ε⁴ S⁵],
    F(ψ) = −L²ψ + γ Bψ.

We require ε(|μ|+|ψ|)≤1 on every site and every slice, including the previous one. This is a sufficient affine-domain test. A failure would terminate that record. At γ=0 and zero neutral launch the neutral field remains identically zero.

## Canonical observables and free solver

Let g=(1,r,r,1), r=1+.04(.2 log A−.8). This periodic sequence solves the spatially constant slope recurrence up to rounding of the stated coefficients. Define

    Uₙ = ψₙ/gₙ,
    Pₙ = (gₙ₋₁ψₙ−gₙψₙ₋₁)/δ + δgₙ Fₙ(ψ)/(2ε²).

The full signed charge Q=−Σ Im(conj(U)P) equals Σ Im(conj(ψₙ)ψₙ₋₁)/δ because the spatial force on ψ is Hermitian. The two per-site definitions can differ by a divergence and only the canonical one is used for the charge center and ball. Projecting U and P onto χ before computing Q gives a different observable. A first moment normalizes the axial density by exp(2πiw/m), sums over all sites and uses L times its argument divided by 2π, unwrapped in time. A signed density may have negative parts. We track these and the resultant separately.

In a free eigenmode of eigenvalue λ the kick decreases P by δgₙ² λ U/(2ε²), then U advances using δP/(gₙgₙ₊₁), and a second half kick uses the new slice. [free.cpp](free.cpp) uses this canonical recurrence and [free.py](free.py) supplies Hermitian eigenvectors. It never forms the real-space adjacency. Conversely the direct solver uses the raw real-space recurrence and never diagonalizes after setup. They agree analytically in exact arithmetic with an exactly periodic g.

For qᵢ=δpᵢ, set D(q)=4K sin²(q/2)+4H sin²(5q/2). If ρ is a transverse Harper eigenvalue of the 5×5 cyclic adjacency with diagonal 2cos(qₓ−4πj/5) and forward coefficient exp(iqᵧ), then

    λ = D(qₓ)+D(qᵧ)+D(q_w)+K[2cos(qₓ)+2cos(qᵧ)−ρ].

The central detector is the coefficient of the orthogonal projection on χ=(1,c,c,c,c) in Y, c=(√5−1)/4, constant in X, on a centered 5×5 transverse tile. It requires coherent access to the second character. For the projected axial density we use all such tiles with centers separated by five sites. No launch frequencies differ by an alias period on this coarse grid since 2M<dL. The finite Fourier reference retains all five bands. At nonzero γ the direct evolution can redistribute power beyond the launch cutoff, and coarse tile projection can then alias. Unprojected charge and intensity and their spheres are kept alongside it. Period and cutoff sweeps test sensitivity and do not prove a universal alias bound.

## Spheres and trajectory timing

A ball contains all unprojected sites at distance ≤4 from the nearest axial mesh site to the chosen position. Distances use the periodic metric. In the independent free calculation [ball.cpp](ball.cpp) raises each mode's matrix to a power, reconstructs all five Y residues, sums successively over the three Fourier indices at every required site in the union of balls and divides by full-domain Parseval sums. This procedure treats the finite launch spectrum exactly apart from floating-point errors. At d=8 a full physical L=120 mesh has 4800³ visible sites. Only the required region and frequencies are constructed for this linear check.

The negative unwrapped phase along each path is measured relative to that path's own initial value. We invert the stationary phase record at the moving phase by piecewise linear interpolation. For each interval we compare with elapsed time Δt, path time Δt√(1−v²/c²) and its first-order expansion Δt(1−v²/(2c²)). Here v is the displacement divided by the sampling interval, and c is derived from the four-step low-momentum expansion. The delay ratio is (t−inferred age)/(t−path age). A ratio close to one is a harder test than a small absolute age error at small speed. It is undefined on a stationary path. A globally measured center, a simultaneous coherent detector and a reference trajectory are experimental assumptions. These tests cannot establish a local autonomous clock or Lorentz invariance.
