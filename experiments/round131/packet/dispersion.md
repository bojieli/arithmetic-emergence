# A moving slab cannot retain a free charged wave on the infinite graph

Consider the R129 difference equation in the affine interval with ε=1, five counters, and unit twist. This result concerns the charged field ψ on the infinite visible lattice. Physical spacing and time step are .2. Uniformly in any choice of a translating center, every square-summable free two-slice launch satisfies

    lim(n→∞) sup_{j∈ℤ} Σ_{x,y∈ℤ} |ψₙ(x,y,j)|² = 0.

Consequently any region of bounded extent in the W coordinate retains asymptotically zero charged intensity. The region may move in X or in W and need not have bounded transverse cross-section. The same conclusion holds for its signed action by Cauchy–Schwarz on consecutive slices. This claim does not apply at fixed periodic volume. The nonlinear extension below is conditional.

## Stability on the charged spectrum

Write K=.20890894205034952, C=12(1+K), L=K L₁+L₅ for the positive Laplacian in the charged character. The five-site determinant in [R113](../../round113/filtered/gap.md) applies directly to real quasi-momenta on the infinite periodic lattice. Its bracket gives .2159≤λ≤C−.2159 since the axial and fifth-step Laplacians are positive and parity multiplication interchanges L with C−L. Set

    x = 2+.04[.2 log(84.79318771573914)−.8−λ],
    y = 2+.04[.2 log(35.209983648649875)−.8−λ].
    A(x) = [[x,−1],[1,0]],   M = A(x) A(y)² A(x).

One four-update block sends (ψ₀,ψ₋₁) to (ψ₄,ψ₃). The determinant is one. Its trace is (xy−2)²−2−(x−y)². Put D=xy−2, Δ=x−y. Over the indicated spectral interval, 1.42<x,y<2, .040<D<1.966, 0<Δ<.0071. Thus c=tr M/2 satisfies −1<c<1 with a uniform margin. The angle θ=arccos c is real analytic and strictly increasing in λ since D is positive and strictly decreasing.

For every integer N,

    Mᴺ = cos(Nθ) I + [sin(Nθ)/sin θ] (M−cI).

The powers are uniformly bounded, including the in-between one-, two- and three-update maps. For later error bounds, 2 sin θ = √[(D²−Δ²)(4−D²+Δ²)] yields D/sin θ<5.8. Direct multiplication gives |M₀₀−c|/D=|xy−(x+y)Δ/D|/2<2.4 and |M₀₁|/D=|−y+Δ/D|<2.2. Therefore the first row of Mᴺ has Euclidean norm below 22. The bounds use ε=1 and this particular onsite slope. Extending to a gapless character requires a new argument.

## Uniform decay in a single axial layer

Fourier transform in W and decompose the transverse periodic operator into five-dimensional fibers. Diagonalize each transverse Hermitian matrix. It suffices to use a measurable eigenbasis since differentiation will be only in axial momentum k. In each transverse mode of eigenvalue λ⊥ the bare eigenvalue is

    λ(k)=λ⊥+2K(1−cos k)+2(1−cos 5k).

For finite-support initial data, inverse axial transformation at tick 4N+r, r=0,1,2,3, gives a finite sum of integrals over the circle

    ∫ a(k) exp[i(jk ± N θ(λ(k)))] dk.

Here a is smooth in k, including the r partial steps, and bounded uniformly in transverse parameters for a fixed launch. The real analytic periodic function θ(λ(k)) is nonconstant. Its second derivative therefore has only finitely many zeros on the circle, since an identically zero second derivative would imply a constant periodic function. For any fixed transverse mode discard arbitrarily short arcs around those zeros. Their contribution is bounded by their length times sup |a|, independent of j,N. On each remaining interval the second phase derivative has constant sign and magnitude ≥Nη for some η>0, uniformly in j. The first derivative is monotone. The set where its absolute value is ≤√N has length at most 2/(η√N). On each remaining piece integrate by parts, using that the reciprocal first derivative is monotone and at most 1/√N in magnitude. The integral is bounded by a constant times (sup |a|+∫|a′|)/√N there, independent of j. Taking N large and then shrinking the discarded arcs gives convergence to zero uniformly in j at each transverse mode.

Apply transverse Parseval and bound the supremum of an integral by the integral of the supremum. The uniform power bound gives a dominating constant for finite-support data, so the result follows by dominated convergence. Finally approximate any square-summable launch by finite-support ones. The layer norm of the error is at most the full norm, which is controlled uniformly in time by the stability bound. This proves the stated limit.

## What this requires of nonlinear binding

For the actual affine R129 equation the additional charged force is Fₙ=γ B_D(b(Sₙ),ψₙ). If Σₙ ‖Fₙ‖₂ is finite and the solution stays in the affine interval, the same limit holds. Indeed, with the coefficients evaluated on the observed path the solution is a free evolution plus a sum of shifted free responses to impulses .04Fₙ. Every finite prefix decays in the layer norm by the preceding proof, including any of the four starting phases. The remainder is bounded uniformly by a constant times the norm tail. This is a necessary obstruction to binding. A persistent finite-width charged core with nonzero limiting intensity requires a nonsummable force or a departure from the assumed law. Nonsummability alone does not imply binding, as a sustained spatially uniform change to a dispersive linear stencil illustrates.

Finite periodic trajectories cannot prove the required summability or escape it in infinite volume. No bound-state exclusion is asserted for general nonlinear R129 dynamics. The free result explains why exact total action conservation and a sharply defined group velocity alone are insufficient.
