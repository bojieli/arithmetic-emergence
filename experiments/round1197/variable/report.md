# R1197 · Sharp exterior speed on a varying neutral wave

**With bounded, slowly varying strains, the sharp uniform exterior speed is the largest frozen principal group speed.** The velocity bound acts on localized perturbations of an exact label-uniform wave. It holds for the full linearization, through bounded physical times, at fixed r=Ωh>0. Sharpness permits launches at any time and place in the observation interval and lattice-scale carrier waves. A given source need not reach the global supremum.

There is a support caveat. If the background can vanish, the support of its instantaneous quadratic perturbation energy can be strictly smaller than the region carrying the perturbation. Using that smaller support gives a false upper bound. An explicit example follows below.

## Setting and claim

Use the [positive edge square](../../round1183/response/report.md) on ℤᵈ, with one fast edge variable for each physical axis and internal edge. The label-uniform background Xⱼ(t)=aⱼ(t)1 with all edge coordinates and momenta zero is an exact solution when

    ∂ₜ²a = −B Σᵢ Δᵢ*Δᵢ a / h²,      Δᵢaⱼ=aⱼ₊ₑᵢ−aⱼ.

Indeed M1=D1=0 annihilate the site and completed-square forces. Put sᵢ=Δᵢa/h. On a common interval [0,T], T>0, suppose a,s and the following physical derivatives have bounds independent of small h,

    |∂ₜs| ≤ C,      |Δᵢs| ≤ Ch    for each i.

The hypotheses require uniform bounds on a and s themselves. The examples include smooth bounded plane waves with the exact lattice dispersion. Treat the spacing as a family h→0. Let S be the compact nonempty set of all limiting strains sⱼ(h)(tₕ) along sequences h→0, over arbitrary sites and times in this interval. Equivalently intersect the closures of all strain ranges for 0<h<δ over δ>0. Define

    V = sup over s in S of V_frozen(s),

where V_frozen is the [R1192 signed-band velocity norm supremum](../../round1192/exterior/report.md) for the principal system with strain fixed at s. In particular the [R1191 bounds](../../round1191/oblique/report.md) apply uniformly if S lies in the specified slope budget. Using any compact superset of S gives a sufficient upper bound. Exact sharpness below uses the actual limit set.

For every ε>0 there are Cε,κ,h₀>0 such that for 0<h<h₀, all times t₀≤t in [0,T] and slack δ≥0,

    ‖1_{dist(hj,A) ≥ (V+ε)(t−t₀)+δ} W(t)‖₂
       ≤ Cε exp(−κ[(t−t₀)+δ]/h) ‖W(t₀)‖₂.

Here W is the augmented energy state defined next, and A is any set containing its initial cell support in physical coordinates. The estimate is meaningful for arbitrary support shapes and sizes. It also bounds the instantaneous physical energy norm on the left up to a uniform factor. For every v<V there are real compact initial perturbations, a sequence h→0, a fixed positive elapsed time and fixed positive slack giving a positive physical energy fraction outside the slower cone. This excludes a smaller uniform speed. No decay statement exactly at the threshold is needed.

## First-order evolution and the support issue

Use lattice time τ=(t−t₀)/h and c=√B. For one internal singular mode μ>0 put bᵢ=√μ sᵢ. The variables of [R1193](../../round1193/affine/report.md) are the field displacement u, rescaled edge displacement yᵢ, momenta p=(u′,y′), and

    z=(c Δᵢu, r yᵢ+bᵢΔᵢu)ᵢ = L(τ)(u,y),      w=h u,
    W=(p,z,w).

Primes denote lattice time. The actual perturbation energy density in lattice units is (|p|²+|z|²+μ a²|w|²)/2. It can vary with time. The augmentation replaces the last coefficient by one. Decoupled internal-edge cycles are purely on-site oscillators. The mean field sector has μ=0 and needs no w because its displacement drops out of the evolution of p,z.

In these coordinates the exact equations are

    p′ = −L* z − (h μ a²w,0),
    z′ = L p + (0,bᵢ′ (cΔᵢu)/c)ᵢ,
    w′ = h pᵤ.

In particular, the strain derivative term cannot be dropped in a varying background. Write the generator as −iH(τ)+R(τ), where H=i[[0,−L*],[L,0]] with a zero block for w. H is bounded Hermitian, of range one, and ‖H′‖≤Ch. The remaining on-site R satisfies ‖R‖≤Ch. These bounds hold also for the enlarged space without imposing compatibility. The norm grows at most by exp(C hτ) and is bounded below by exp(−C hτ) times its initial value. For initial data from u,y,p, compatibility is propagated exactly.

If |a| is bounded away from zero at launch, the augmented and physical initial norms are equivalent and have the same support. Otherwise for displacements supported in a common bounded physical ball, or translations thereof, discrete Poincaré gives ‖h u‖₂≤C_ball ‖Δu‖₂. Sum the differences from outside the ball along one coordinate and use Cauchy on at most O(1/h) sites per line. The right side can then use the physical norm provided A includes the displacement support as well as all nonzero initial energy cells. The starting cell convention for forward bonds adds at most one layer to the support of the primitive data.

**Why support of physical energy alone can fail.** Take the exact neutral background a(t)=t on a bounded time interval. At t=0 place a contrast displacement equal to one on a fixed physical interval around the origin and taper smoothly to zero outside a slightly larger interval. All velocities and fast coordinates vanish. The physical initial energy is supported only in the taper. Inside the plateau the displacement agrees initially with the spatially constant solution f satisfying f″(t)+μ t² f(t)=0 in physical time, f(0)=1, f′(0)=0. At any sufficiently small fixed positive time f is still near one, so the site contribution μt²h²|f|² is present throughout the interior. The bounded plateau solution differs there from f by exponentially small errors, by applying the augmented kernel estimate below to the difference supported away from the interior. The constant tail is handled by summing the pointwise exponential kernel, or by bounded-data truncation. The energy in any fixed central subinterval is therefore at least a fixed positive fraction of the initial taper energy as h→0, since both sums scale as h in one dimension. Choosing time small compared with the distance to the taper defeats any prescribed finite speed with positive slack. This is a loss of information in the initial energy seminorm, without transport from the taper.

## Upper bound by freezing over finite lattice times

Fix ε>0. Conjugate the evolution by multiplication by exp(η n·j), with n any real unit direction. The finite-range generator remains bounded uniformly for small η. The tilted evolution can be defined directly on unweighted ℓ². For individual kernel entries equality with the tilted kernel follows term by term in the time-ordered series, since all intermediate factors telescope. Thus no unbounded-weight domain assumption enters.

**Uniform frozen estimate.** For small fixed η>0 and sufficiently small h, every frozen principal tilted evolution at a sampled strain has bound

    ‖exp(−iH_f,η τ)‖ ≤ C₀ exp[η(V+ε/8)τ],      τ≥0.

To justify uniformity at crossings, use the [R1192 argument](../../round1192/exterior/report.md) with strain included among the compact parameters. If along η→0 and h→0 a complex frequency had imaginary part divided by η above V+ε/16, normalized right eigenvectors and real wavevectors have a convergent subsequence, with limiting strain in S. The imaginary quotient equals the eigenvector expectation of the real directional derivative of the symbol plus O(η). Its limit lies in a real eigenspace where the compressed derivative is bounded by V, a contradiction. Hence there is a common rectangle of sufficiently small h and η. Unitary triangularization gives strictly upper entries O(η), since the departure from Hermiticity is O(η). The resulting fixed-degree polynomial in ητ is absorbed by the remaining exponential slack. Plancherel proves the bound for one tilt simultaneously for every n and sampled strain.

**Local windows.** Choose a lattice-time length L₀ large enough that 2C₀≤exp(ηε L₀/8), taking C₀≥1. For a chunk starting at τ₀, use real cutoffs χₐ supported in boxes of diameter O(N) centered at Na, a∈ℤᵈ. They can be constructed from translates of a smooth compact bump equal to one on the unit cube, dividing by the square root of the sum of their squares. Then Σₐ χₐ²=1 pointwise, overlap is bounded, and each one-step increment is O(1/N).

Let Aη(τ) be the actual tilted generator and Aₐ the tilted principal generator frozen at (Na,τ₀). For a tilted solution Z, on 0≤σ≤L₀ write

    (χₐ Z)′=Aₐχₐ Z+Fₐ,
    Fₐ=[χₐ,Aₐ]Z+χₐ(Aη−Aₐ)Z.

At each time the square-summed norm of Fₐ over windows is at most

    C [N⁻¹+h(N+1+L₀)] ‖Z‖₂ = α ‖Z‖₂.

The first term follows from bounded overlap and the one-step increments. The second uses the spatial and time bounds on s, including the one-cell offset in L*, and the O(h) lower-order terms. This estimate does not discard tails outside a larger box. Each window solves a forced equation on the entire lattice.

Duhamel, Minkowski in the direct sum of windows and Σχₐ²=1 yield

    ‖Z(τ₀+σ)‖₂ ≤ C₀ exp{[η(V+ε/8)+C₀ α]σ} ‖Z(τ₀)‖₂

by Gronwall. Choose N large, then h small, so C₀α≤ηε/8. The full-chunk multiplicative constant is absorbed by the choice of L₀. Multiplication of chunks and a final remainder gives the bound C₀ exp[η(V+ε/2)τ], uniformly in restart time. The order of choices matters. The slow variation is used only over fixed lattice windows and chunks, with their sizes independent of h after ε is fixed.

**Localization.** Apply the tilted estimate to impulses at k and choose n parallel to j−k. The kernel satisfies

    ‖Kⱼₖ(τ)‖ ≤ C₀ exp{−η[|j−k|−(V+ε/2)τ]}.

For d₀=|j−k|≥(V+ε)τ+δ/h, reserve γd₀ with γ=ε/[4(V+ε)]. The remaining exponent has at least ετ/4+(1−γ)δ/h. The reserved exponential is summable over ℤᵈ. Dominate by convolution with this summable kernel and apply the ℓ² inequality to obtain the stated exterior estimate. This step does not require translation invariance or convex initial support.

## Lower bound at a fixed positive elapsed time

Here the issue is that an O(t) change of coefficients integrated for τ=t/h lattice times need not give a small error in the solution. Instead we control the wavevector spread and the spread in instantaneous frequency. These estimates use no approximation of long-time phases.

Take 0≤v<V. Choose a limiting strain s₀, a direction n and a regular frozen frequency λ(k) with directional speed w₀>v at k₀. Such a regular band exists by R1192, including arbitrarily close to a crossing. Take λ₀=λ(k₀) nonzero by a small move within the regular patch. Let P₀ be the projector onto its full eigenspace for the **matrix** H₀=H_{s₀}(k₀) including the augmented zero block. The fixed spectral separation from distinct eigenvalues is positive. On that space the matrix J₀=∂ₙH_{s₀}(k₀) satisfies P₀J₀P₀=w₀P₀. Its eigenspace here refers to H₀, not J₀. The enlargement by w leaves this statement unchanged.

Pick sites and times tending to s₀. Recenter each site at j=0. For a small fixed elapsed time t*>0, move the launch time back to T−t* if necessary. Its strain differs from s₀ by at most Ct*+o(1). Thus a maximum attained at the endpoint is included. For a small initial bandwidth parameter b>0 take a normalized complex packet with support in a fixed lattice ball of radius R_b and

    Σᵢ ‖(Sᵢ−exp(ik₀ᵢ))W(0)‖ + ‖(H₀−λ₀)W(0)‖ ≤ C b+o(1),

where Sᵢ is the one-site forward shift. To construct one, take a unit eigenvector at k₀. Its displacement amplitude is i p/λ₀ in the frozen equations. Multiply those displacement and velocity amplitudes by exp(ik₀·j) and a normalized compact smooth envelope of radius O(1/b) in lattice units. Form the actual z and w by compatibility. Envelope differences cost O(b), w costs O(h), and changing strain over the initial packet costs O(t*+hR_b)+o(1). In the displayed bound take t*≤b and then h small. The estimate concerns the constant matrix H₀ applied at each site.

Let X denote position multiplication by j relative to the launch center. Throughout 0≤τ≤t*/h the following bounds hold with constants independent of b and t* for small t*. The initial radius R_b appears explicitly.

    ‖|X|W(τ)‖ ≤ C(R_b+τ),
    Σᵢ ‖(Sᵢ−exp(ik₀ᵢ))W(τ)‖ ≤ C(b+t*)+o(1),
    ‖(H(τ)−λ₀)W(τ)‖ ≤ C(b+t*)+o(1).

For the first estimate commute each component of X with the evolution. All commutators are bounded by finite range and R is on-site. Bounded truncations justify the moment estimate. For the second, the shifts commute up to O(h) by the spatial coefficient bound and ‖R‖=O(h). Duhamel and the exp(Chτ) norm bound give the result. For the third, the initial frozen matrix residual transfers to H(0) by the shift and coefficient bounds. The forcing for the residual under the same evolution is (H′+[H,R])W of norm O(h)‖W‖. In these estimates o(1) is for the selected h sequence after fixing b and t*.

The finite-range form then gives

    ‖(H(τ)−H₀)W‖ + ‖(i[H(τ),n·X]−J₀)W‖ ≤ C(b+t*)+o(1).

Indeed shift errors are controlled by the second estimate, and coefficient errors by Ct*+o(1) plus Ch times the position moment. The commutator multiplies the finite set of shifts by their projected offsets, which is exactly the Fourier derivative after including i. The fixed matrix gap now gives ‖(1−P₀)W‖≤C(b+t*)+o(1). This controls possible mixing without tracking the packet phase. It implies the same projected velocity w₀ up to O(b+t*) in the expectation of the commutator. Also the norm of the added coordinate w is O(b+t*)+o(1), since the nonzero eigenspace of H₀ has no such component.

Differentiate the unnormalized first moment ⟨W,n·X W⟩. Its main term is the expectation of i[H,n·X]. The R terms have magnitude at most Ch‖W‖ ‖|X|W‖=O(t*+hR_b). As ‖W‖²=1+O(t*), integration through τ*=t*/h yields

    ⟨W,n·X W⟩/τ* ≥ w₀−C(b+t*)−o(1).

Choose b and then t* sufficiently small compared with w₀−v, and fix δ=(w₀−v)t*/4. Inside n·j≤R_b+vτ*+δ/h the contribution to the first moment divided by τ* is at most (v+(w₀−v)/4+o(1))(1+O(t*)). On the complementary half-space Cauchy bounds that contribution by C times the exterior norm, using the position moment estimate. Therefore an exterior norm bounded below by a positive constant independent of b,t*,h is forced once b,t* are sufficiently small. Its portion in w can be made smaller than half that bound. This leaves positive physical energy outside the ball grown from the initial support by v t*+δ. The complex packet splits into real and imaginary solutions, at least one of which achieves a positive exterior energy fraction. All launches can be supported in the same fixed lattice radius relative to their centers.

The argument is uniform over source locations and restart times. For one fixed initial source or a prescribed smooth low-frequency family, a later high-speed region might be inaccessible. This result does not assert that such a source attains V.

## Numerical illustration and its limits

The [protocol](protocol.md) uses the exact one-dimensional wave a=1+.5sin(hj−2c sin(h/2)τ), with μ maximal, B=.95, r=.1, and final physical time .2. A real compact cosine-squared envelope of half-width W lattice cells multiplies a frozen upper carrier at k=.31229725 with speed 1.06028235. The [integrator](test.py) evolves the full displacement, edge and velocity equations, including the varying site force. The exterior column is the final energy fraction to the right of W+(c+.015)τ. Initial data occupy |j|≤W including forward bonds.

| τ=.2/h | W | Lattice step | Mean travel speed | Exterior fraction |
|---:|---:|---:|---:|---:|
| 256 | 48 | .5 | 1.051903 | .012885 |
| 512 | 48 | .5 | 1.051892 | .162549 |
| 1024 | 48 | .5 | 1.051889 | .943189 |
| 2048 | 48 | .5 | 1.051887 | .996204 |
| 2048 | 48 | .25 | 1.051887 | .996204 |
| 2048 | 80 | .5 | 1.057258 | .998035 |

The predicted progressive approach to the peak speed with refinement alone **did not occur**. The fixed lattice width retains finite wavevector spread. Increasing the width improved agreement. Halving the integration step changed the mean speed by about 2×10⁻⁷ and the exterior fraction by about 1.4×10⁻⁷. Physical energy changed by .0368% at the original finest run and .0310% with the smaller step. The augmented norm squared changed by essentially the same amounts. These changes include integration error and background work. The final observed energy beyond 2.5τ sites was zero at stored precision on the domain ±3τ. Richardson-corrected RK4 uses a finite polynomial stencil, so this numerical zero provides no evidence of exact support in the continuous-time dynamics.

Run `sh replay.sh` for the sampled results (`check.log`). The theorem is independent of the simulation. It requires fixed r, bounded coefficients and slow variation of the linearized neutral background. It gives no nonlinear finite-amplitude cone or uniformity as T→∞.
