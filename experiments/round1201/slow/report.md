# R1201 · The smooth moving-field limit of the completed edge model

**At fixed R=Ωh>0, a smooth material motion with prepared edges converges to the base wave equation with speed √B.** The natural displacement, strain and velocity errors are O(h²) on a fixed smooth time interval. This includes nonzero initial strain rate and applies separately to smooth rest and boosted data. No inverse power of the mesh is hidden in the time interval. The statement concerns the continuous-time spatial lattice.

Preparation matters. A smooth order-one free edge oscillation can parametrically amplify exponentially small field data into nonvanishing wave energy in fixed physical time. An exact nonlinear construction below rules out a comparable stability theorem for general such launches. It leaves open the fate of a particular unprepared fixed material profile.

## Model and assumptions

Use the [R1183 positive square](../../round1183/response/report.md), one edge oscillator per physical bond and internal edge, the same B>0 on all spatial axes, a fixed finite internal incidence D with M=DᵀD, and a fixed torus in d=1,2,3 spatial dimensions. In one dimension this is a finite interval with periodic boundary conditions. Use the forward physical gradient G, the adjoint G* for the hᵈ-weighted sum, and g=GX. On physical bonds put

    F(g)=D(g²)/2,   A(g)w=D(g⊙w),   y=z+F(g).

All products and squares act componentwise. A(g) is the derivative of F. The energy per volume element consists of

    ‖v‖²/2 + U(X) + B‖g‖²/2 + (‖y‖²+‖p‖²)/2,
    U(X)=⟨X²,M X²⟩/8,      f(X)=∇U(X)=X⊙M(X²)/2.

With physical time derivatives the exact dynamics in these variables is

    Ẋ=v,    ġ=Gv,
    v̇=−BG* g−G* A(g)* y−f(X),
    ẏ=Ωp+A(g)Gv,     ṗ=−Ωy.                       (1)

These follow from ż=Ωp and the square in the Hamiltonian. The y equation includes the time derivative of F(g). The energy is conserved by direct differentiation. For finite grids v,g,y,p are therefore bounded in discrete L² and X by integration on every bounded time interval, sufficient for existence. All norms below include the hᵈ weights unless a maximum norm is indicated.

Let u be a smooth solution through T of

    uₜₜ=B Δu−f(u).                                    (2)

For simplicity assume all joint derivatives through order six are bounded on [0,T] and the fixed torus. Denote grid sampling by a bar, so ū is sampled displacement, v̄=ūₜ, ḡ=Gū and F̄=F(ḡ). The dot in time derivatives below acts on these sampled profiles. For the microscopic initial data take

    X(0)=ū(0),   v(0)=v̄(0),    z(0)=−F̄(0),    p(0)=0.

No smallness assumption on u or its gradients is needed. The initial energy is bounded independently of h. The conclusions are unchanged by O(h²) errors measured jointly in X,v,g,y,p. Constants may depend on u,T,R,B,D, the volume and dimension. R remains positive and fixed throughout refinement.

## Result and fast correction

Write e=1/Ω=h/R. In the following estimates F̄′ denotes a physical time derivative. Uniformly on [0,T],

    ‖X−ū‖ + ‖GX−Gū‖ + ‖v−v̄‖ ≤ C h²,
    y = e F̄′(0) sin(Ωt) + O_L²(h²),
    p = −e F̄′(t) + e F̄′(0) cos(Ωt) + O_L²(h²).          (3)

The moving bond equilibrium itself induces a fast response even when z is initialized exactly at equilibrium and p is zero. If p(0)=−e F̄′(0), both trigonometric terms disappear at this order. For a boosted trajectory one evaluates F̄ and F̄′ from the actual boosted data on the launch slice. Reusing rest-frame edge data need not give this preparation. The strain comparison is with the forward gradient of samples, which approximates the continuum gradient at each bond midpoint to second order.

The same proof permits arbitrary smooth order-h initial y,p. Specifically suppose y(0)=e a and p(0)=e b, with a,b and their first two physical spatial differences uniformly bounded. Set b₀=b+F̄′(0). Replace the free terms in (3) by

    Y=e[a cos(Ωt)+b₀ sin(Ωt)],     P=e[b₀ cos(Ωt)−a sin(Ωt)].

In particular Ẏ=ΩP and Ṗ=−ΩY. Rougher initial errors are controlled separately below.

## Proof without a smoothness bootstrap on the microscopic fields

**Stability around a corrected reference.** For a reference Xᵣ,vᵣ,gᵣ,yᵣ,pᵣ allow additive residuals in each line of (1), keeping gᵣ=GXᵣ. Take differences exact minus reference, denoted by δ. Define

    E = ‖δX‖² + ‖δv‖² + B‖δg‖² + ‖δy‖² + ‖δp‖².

Two product identities are central,

    A(g)*y−A(gᵣ)*yᵣ = A(g)*δy + A(δg)*yᵣ,
    A(g)Gv−A(gᵣ)Gvᵣ = A(g)Gδv + A(δg)Gvᵣ.

In Ė/2 the terms involving the **actual** A(g) cancel by adjointness. The B terms and the Ω terms also cancel. The remaining derivative couplings are

    −⟨Gδv,A(δg)*yᵣ⟩ + ⟨δy,A(δg)Gvᵣ⟩.

They cost at most C E if ‖yᵣ‖∞≤C h and ‖Gvᵣ‖∞≤C. Indeed ‖Gδv‖≤2√d ‖δv‖/h, and the reference yᵣ supplies the missing h. No bound on the actual microscopic strain in L∞ is required. This cancellation is why simply inserting the O(h) free oscillation into a pointwise stiffness estimate would miss the convergence.

The cubic site force obeys

    ‖f(X)−f(Xᵣ)‖₂ ≤ C(‖X‖₆²+‖Xᵣ‖₆²) ‖δX‖₆.

Use the mesh-independent discrete inequality ‖Z‖₆≤C(‖Z‖₂+‖GZ‖₂) in d≤3. For example, multilinearly interpolate each spatial cube. Reference-cell norm equivalence controls the nodal ℓ⁶ sum by the L⁶ norm of the interpolant, while its H¹ norm is bounded by the discrete H¹ norm by scaling and the edge differences. The continuum Sobolev inequality on the fixed torus gives the result. The actual discrete H¹ norm is uniformly bounded by energy and integration of velocity, and the reference norm is bounded separately. Therefore if the sum of residual L² norms is ρ(t), Cauchy and Gronwall give

    √E(t) ≤ C_T [ √E(0)+∫₀ᵗ ρ(σ)dσ ].                     (4)

In particular, high-frequency perturbations of the prepared launch that are small in the stated energy variables remain small even without pointwise smoothness.

**Reference with small residuals.** Choose

    Xᵣ=ū,   gᵣ=ḡ,
    yᵣ=Y+e² F̄″,      pᵣ=P−e F̄′,
    vᵣ=v̄+e G* A(ḡ)* P.                               (5)

The last velocity correction is O(h²), including its first spatial differences. On samples of bounded smooth profiles each fixed spatial difference quotient costs one continuum derivative, and products satisfy the finite-difference product rule with a shift. The same statement holds for Y,P using the assumed smoothness of a,b. The derivative of the correction contributes

    −G* A(ḡ)* Y + e G* A(ḡ̇)* P.

The first term cancels the entire free oscillation in the velocity residual. The second and G* A(ḡ)* e² F̄″ are O(h²), as is the centered spatial consistency error ūₜₜ+BG*Gū+f(ū). In the p equation the residual is zero. In the y equation it is e² F̄‴−A(ḡ)G(vᵣ−v̄), also O(h²). The X and g residuals are v̄−vᵣ and G(v̄−vᵣ), respectively. Those are both O(h²). The reference meets the two stability bounds and has O(h²) initial mismatch. Thus (4) proves (3).

Taking Y=P=0, the same stability inequality gives O(h²+initial error) in the joint energy relative to the fully prepared reference. Consequently arbitrary o(1) initial errors there give strong convergence. If y(0),p(0)=O(h) only in L² without spatial regularity this last estimate guarantees O(h), with no automatic second-order improvement. Large free edge motion in ker Dᵀ is exactly decoupled and may be subtracted beforehand.

**Local observations and domains.** From (3) and the discrete inverse inequality the uniform errors at individual grid sites for velocity and strain are at most C h^(2−d/2), which vanish through d=3. For displacement, the L⁶ estimate gives C h^(2−d/6). Fixed bounded linear readouts of displacement and velocity in L² have O(h²) error. A continuous phase extracted from such a pair while the reference complex signal stays away from zero inherits this rate on a fixed interval, with a consistent initial lift. A transverse crossing used to time a tick has the same local time accuracy if its reference slope is bounded away from zero near the event. This does not establish a phase lower bound, guarantee a unique noisy crossing or rigid motion of a composite solution.

On a fixed interval with homogeneous Dirichlet perturbations and smooth compatible prescribed endpoint values, (4) also applies to the interior variables with boundary errors zero. If the velocity correction in (5) is set to zero at the endpoints, its spatial derivative on the two boundary bonds can cost O(h) pointwise. This gives O(h^(3/2)) in the one-dimensional L² residual there, hence convergence of that order by the same argument. The periodic second-order statement avoids this boundary loss. On the infinite grid, the proof extends with square-integrable perturbations about a bounded constant vacuum, assuming the corresponding discrete and continuum derivative sums are uniformly bounded. In the force inequality separate the constant part and use L², L⁴ and L⁶ bounds on the perturbations. Smooth compact departures from vacuum over a fixed time interval suffice.

## What this implies for a moving object

With scalar B and a potential depending only on fields, (2) is Lorentz covariant at c=√B. A smooth rest solution on a suitable spacetime region generates another solution by the usual boost of its arguments. For velocity V along x₁ and γ=(1−V²/B)^(−1/2), use

    t′=γ(t−Vx₁/B),   x₁′=γ(x₁−Vt),   x′⊥=x⊥.

On x₁=Vt the argument advances at t/γ. The transformation of the full solution includes simultaneity and the time derivative of the profile. A Galilean shift or a bare initial velocity change does not implement this transformation. A finite periodic box is generally not invariant under a boost. The statement requires valid data and a smooth solution on each region being compared, for example compact disturbances on the line embedded in sufficiently large periodic boxes through the time of interest. Equation (3) transfers those continuum solutions to the same fixed-R microscopic rule. It does not prove that stable clocks exist, that an acceleration protocol produces a boost, or that the error stays small over growing times. The high-frequency packet speeds in [R1191](../../round1191/oblique/report.md) concern different families of initial data.

## A genuine obstruction with free edge energy

The following example uses a uniform spatial oscillator and an exponentially small family of smooth field seeds on a unit torus. It excludes uniform strong energy convergence under all smooth approximations to a fixed vacuum when the unprepared oscillator has nonvanishing contrast. A field sampled exactly from the constant vacuum with this same oscillator stays exactly constant.

Take the five-cycle graph D=(shift−I)/√8, also an invariant reduction of the H₅ system by dependence on its first label only. For 0<R≤4√B choose any sufficiently small positive A. Put

    Dᵀ b = f₀ = (A,−A/4,−A/4,−A/4,−A/4).

This is possible since the vector sums to zero. X=1, v=0, z=b cos(Rτ), p=−b sin(Rτ) is an exact spatially constant solution, τ=t/h. All frozen diagonal stiffnesses at the background are positive when A<B. The background has order-A edge mismatch and fixed nonzero energy density. An edge-independent-of-h launch is smooth in space. Only the frequency is scaled.

**A resonant mode.** Restrict to a repeated spatial cell of P sites and write X=1+hU. Let Δ be a forward difference without h, so g=ΔU and v=U′, with primes now in τ. The nonlinear microscopic equations are

    U″=−Δ* [ B g+A(g)* y ]−(h²/2)(1+hU)⊙M(2U+hU²),
    z′=R p,    p′=−R y,   y=z+F(g).

Subtract the explicit background oscillator in both z and p. On a fixed P-cell this is a smooth finite-dimensional periodic ODE with period L=2π/R independent of h. At h=0 its linearization is diagonal in label and spatial wave number, with decoupled oscillators on the edges. On the first label, for d=2sin(k/2),

    u″ + d²[B+A cos(Rτ)]u=0.

At d=R/(2√B) put θ=Rτ/2 and α=A/B. The equation becomes u_{θθ}+(1+α cos 2θ)u=0. In the (u,u_θ) coordinates remove the unperturbed rotation with rows (cos θ,sin θ), (−sin θ,cos θ). The first derivative of the resulting period map at α=0 is the integral from 0 to π of the conjugated perturbation matrix, equal to

    [ 0    −π/4 ]
    [ −π/4  0   ].

The unperturbed rotation over π is −I. The original multipliers are consequently −(1±πα/4+O(α²)), one outside the unit circle. By continuity, a rational wave number 2πj/P with finite P is unstable for each sufficiently small fixed A. No approximate resonance condition depends on mesh size after choosing P. The endpoint R=4√B permits the exact alternating wave k=π.

**Why growth survives nonlinear backreaction.** Let S be the derivative at zero of the period map at h=0 on the chosen P-cell with the pump subtracted. Let ρ>1 be its spectral radius. The unstable blocks are real two-dimensional determinant-one scalar Hill equations, diagonalizable for |λ|>1. Their sine and cosine copies are independent. Possible Jordan blocks at unit modulus give only polynomial growth. Hence ‖Sⁿ‖≤Cρⁿ and a maximal growing real eigenvector e₀ can be taken in the field sector at nonzero wave number. Normalize its norm in (√BΔU,v) to one using the mean over the cell. For the exact nonlinear strobe map Φₕ, smooth dependence on initial data and the O(h²) site term give in a fixed neighborhood

    Φₕ(Z)=SZ+Eₕ(Z),     ‖Eₕ(Z)‖≤C(h²‖Z‖+‖Z‖²),

where Z includes U,v and both edge deviations. The constants can depend on P,A,R. There is no constant residual since the background is exact for every h.

Choose h=1/(PN), so the torus contains N identical cells. Launch Z₀=ε ρ^(−N)e₀ with ε positive and small, and observe after N periods at the **fixed** physical time L/P. With the bootstrap ‖Zⱼ‖≤Kε ρ^(j−N), the exact iteration yields

    ‖Zₙ−SⁿZ₀‖ ≤ C₁ K n h² ε ρ^(n−N) + C₂ K² ε² ρ^(2n−2N),   n≤N.

The first term sums equal contributions over periods. The second sums a geometric series. Fix K larger than twice the eigenvector norm, take ε sufficiently small and then N sufficiently large to close the bootstrap. Thus the outgoing (√BΔU,v) norm is at least ε/2 for all large N. The cell is repeated exactly, so this is also a bound on the physical torus norm. The physical displacement error may still be O(h). It is the strong wave-energy convergence that fails.

The initial field and velocity are samples of trigonometric polynomials with wave numbers O(1/h) and amplitudes exponentially small in 1/h. They converge to the vacuum data in every fixed Cᵐ norm. Their edge coordinates are exactly the same for every h. This proves instability against smooth vanishing errors with an unprepared fast background, even including fully nonlinear edge response. It does not prove failure for any one fixed nonconstant field profile sampled identically across meshes. Nor is the absence of this first resonance for R>4√B a general averaging theorem. Large nonzero y invalidates the small-reference condition in (4), and [fixed-grid averaging](../../round1183/response/report.md) uses constants that can diverge under this joint limit.

## Numerical check of the obstruction

The [protocol](protocol.md) limited computation to this obstruction. No numerical clock comparison is used. For B=.95, R=.5, A=.05 and P=49, the [linear calculation](gap.py) at j=2 gives a growing multiplier of magnitude 1.04099176965 and trace −2.00161415799. The four other labels have a smaller growing multiplier 1.00489216609 at the same wave number. All other tested nonzero spatial frequencies have unit spectral radius up to numerical precision. The calculation illustrates one rational selection. The existence argument above does not depend on numerical resolution of a Mathieu tongue.

The [nonlinear run](nonlinear.py) uses the full repeated-cell equations about the known free oscillator with ε=.001. Reported initial and final norms are the root mean square over physical sites, with sums over labels, of (√BΔU,v). Final time is 4π/49≈.25646. Edge deviations are computed by subtracting the known exact free solution in the equations before integration.

| Periods N | h | Initial norm | Final norm |
|---:|---:|---:|---:|
| 16 | .00127551 | .000525827 | .001000001 |
| 64 | .000318878 | .000076449 | .000999969 |
| 128 | .000159439 | .000005844 | .000999965 |
| 256 | .000079719 | 3.416×10⁻⁸ | .000999963 |
| 512 | .000039860 | 1.167×10⁻¹² | .000999962 |

For N=512 the edge displacement and momentum deviations reached 6.32×10⁻⁶ and 1.41×10⁻⁶ in RMS. Tightening the integration tolerance by a factor of 100 at N=128 changed the final wave norm by less than 10⁻¹² absolute. The high-frequency growth uses an order-one-in-h background oscillator. This differs from [R1198](../../round1198/parametric/report.md), where the background has a fixed low physical frequency.

Run `sh replay.sh` with NumPy and SciPy. See linear multipliers (`gap.log`) and nonlinear results (`nonlinear.log`).
