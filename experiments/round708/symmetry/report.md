# R708 · A sign-symmetric speed split with measured passive recoil

**All orthogonal symmetries of the orig potential allow unequal matter and scalar speeds when the spatial stiffness depends on the field.** A positive smooth example gives exactly the same infinitesimal recoil as [R705](../../round705/split/report.md) throughout the tested profiles. A separate version preserves classical scaling wherever the cell field is nonzero. Requiring both scaling and regularity through zero excludes both examples in the first-derivative class considered here. The slower-matter case also admits a finite-range microscopic realization with a unit limiting speed bound for perturbations staying in the chosen plateau.

## What is new

[R484](../../round484/cone/report.md) established the constant-matrix restriction and the scale versus regularity distinction. [R586](../../round586/vacua/report.md) and [R639](../../round639/causal/report.md) gave sign-equivariant nonlinear counterexamples with free acoustic profiles. R639's smooth bounded stiffness already gives multiple speeds at positive vacuum amplitude. The present construction lets one set **every** matter speed to a chosen c and preserve all R705 passive trajectories in a region of configuration space. It also specifies an extended-graph operator and a bound on its principal dispersion.

## Smooth continuum construction

Let P project onto the uniform cell vector. Normalize sums by cell size N. Keep canonical inertia and the orig quartic potential. In the gradient term use

    B(X) = I − (1−c²) D(X) (I−P) D(X),
    Dᵢᵢ = d(Xᵢ/a),        a=.4.

Choose a smooth odd d equal to +1 for t≥1 and −1 for t≤−1. For |t|<1 set u=(1+t)/2 and d=2 sigmoid(−1/u+1/(1−u))−1. This is C∞ and nonanalytic at the ends of the transition. The absolute threshold introduces a field scale. Since 0≤D(I−P)D≤I, the spatial quadratic form lies between min(1,c²) and max(1,c²) for every X. For 0<c<1 the smooth characteristic speeds are bounded by one globally. At c>1 the same construction remains positive and explicitly violates a unit causal ceiling.

For any diagonal sign matrix S, B(SX)=S B(X) S. Permuting coordinates conjugates B by that permutation. This gives exact canonical sign symmetry when the momenta transform as well. The orig potential restricts the permutation to graph automorphisms. These exhaust the orthogonal symmetries together with the signs, since on the unit sphere the quartic maximizers are precisely the coordinate axes by the equal positive diagonal and nonpositive off-diagonal entries of the graph Laplacian. The model is spatially isotropic and time reversal invariant. The native internal symmetry statement is separate from imposing scale or spacetime boost symmetry on the derivative law. Invariance under all local independent sign flips at every spatial point is not a symmetry of ordinary canonical gradients either.

Away from a plateau, varying the gradient energy adds both ∂ₐ(B∂ₐX) and the force −∂_X[(∂ₐX)ᵀB(X)∂ₐX]/2, summed over physical directions. Ignoring the latter changes the equations. On a profile X=s f for any fixed sign vector s, D∂ₐX is uniform, so the correction and its entire first variation vanish. Every free scalar wave f survives in the absolute-threshold continuum model. In particular for a sign vacuum X=ρs the squared frequencies at spatial momentum k are

    acoustic        |k|²,
    transverse      ρ²μ + [1−(1−c²)d(ρ/a)²] |k|²

for every nonzero graph eigenvalue μ of M=L/8. Signs are related by conjugacy. All N−1 transverse speeds equal c above threshold. They converge to one as ρ approaches zero. Linear stability follows from the positive Hessian plus gradient, apart from uniform amplitude drift at zero momentum.

## Scaling, normalization and the origin

There are two alternatives on X≠0.

* Replace a by .4√⟨X²⟩. The plateau model is then exactly invariant under field scaling in its coefficients. Its continuum equations have the standard 3+1 classical scaling. All nonzero sign vacua lie on a plateau.
* Directly use B=c²I+(1−c²)XXᵀ/|X|². This is the normalized radial derivative proposal. Its gradient density combines c²|∂X|² with (1−c²)(X·∂X)²/|X|². It has radial speed one and transverse speed c at every nonzero X. The free scalar profile survives wherever f is nonzero. The full dynamic recoil numbers below apply only to the plateau models, since this projector varies even for positive nonuniform matter.

Neither coefficient extends continuously through X=0 for c≠1. The limiting matrices along two sign rays differ. In particular a value assigned at zero cannot make the energy density continuous at a jet with nonzero derivative there. These examples do not define a regular theory of arbitrary zero crossings. No choice of smoothing fixes that issue while retaining exact scaling in this class. Canonical field scaling forces B(λX)=B(X) for a pointwise invariant first-derivative quadratic density with no further scales. Continuity at zero then forces constant B, independent signs make it diagonal and graph transitivity makes the diagonal constant. The same argument applies to temporal inertia and each directional gradient tensor. A common cone may still be anisotropic if spatial isotropy is dropped. Additional fields, derivative-dependent coefficients and singular systems require separate arguments.

## Passive test

On the open region Xᵢ>.4 for all i, the absolute model has exactly B=P+c²(I−P) with zero coefficient derivatives to every order. The relative version has the same property when Xᵢ>.4√⟨X²⟩. Thus the constant solver is an exact way of evolving and differentiating both models as long as the reference field remains inside. Measure the minimum over every radial node and every leapfrog step, including an extrapolated origin, for R705's two continued primary profiles. Test the forced and unit-traveling-tangent launches at h=1 dt=.0625 and repeat the force at h=.5 dt=.03125. These are measured finite-grid margins, with no rigorous continuum interpolation bound. The first variation needs only the unperturbed orbit inside the plateau. The wave has vanishing amplitude in that limit.

| Clock | c | Minimum field | Minimum / local RMS | Predicted slope | Measured | Refined |
|---|---:|---:|---:|---:|---:|---:|
| A | .9 | .69537 | .77109 | .813594 | .813374 | .813305 |
| A | 1.1 | .73131 | .81077 | 1.204186 | 1.203982 | 1.203859 |
| B | .9 | .87538 | .91226 | .811449 | .811606 | .811506 |
| B | 1.1 | .88965 | .92702 | 1.207632 | 1.207715 | 1.207562 |

The driving neutral wave is detached at launch. Its integrated central gradient is −1 per unit input. The tabulated observable is the t=640…820 translation slope of the dipole fit at R120. The forecast from R705 is c²/[1+(c²−1)2G₀/(3E)] where G₀ is scalar gradient energy. All 12 slopes, including four unforced moving controls, reproduce R705 to the saved precision, within 5×10⁻¹⁰. This is a domain-of-validity audit of the same equations in this region. It is not an independent replication of recoil, nor an experiment on crossing a plateau boundary. For c=.9 the measured distinction from unit motion persists with a global upper ceiling of one.

## Microscopic realization

Use [R570](../../round570/range/report.md)'s extended graph with spatial coordinates x,y,w in lattice units and a counter z modulo five. For each physical direction i form the straight fifth-step difference v=(Uᵢ⁵−1)X/(5h), with no counter shift. At each base site set d to the odd plateau function of the midpoint field of this edge divided by .4. Write A for the sliding average over spatial offsets {−2,…,2}³ and **all five** counter values. The total gradient energy in this direction is

    ½ [‖v‖² − (1−c²)(‖dv‖²−‖A(dv)‖²)].

A is an ℓ² contraction by averaging. The same positive lower and upper quadratic bounds hold. The law has finite spatial range independent of h, though it couples many sites. The average reaches each of the 625 residue classes exactly once and uses no arbitrary partition into cells. Twisted counter shifts disappear in that average, and lattice translations and signed primitive axis symmetries preserve its norm. Edge reversal only changes the sign and base of v, with the midpoint unchanged. Independent residue signs with period five multiply v and d by the same sign. This gives exact microscopic sign invariance. Add the original primitive six-neighbor quartic interaction and unit inertia.

For smooth envelopes, A becomes P at leading order and the continuum cost follows. A relative version uses the sliding RMS of the midpoint field in the same window for the threshold wherever nonzero. The lattice construction inserts a multi-site energy beyond the minimal stencil. It is not invariant under arbitrary interchanges of physical sites that destroy spatial adjacency. For a nonuniform spatial envelope X=sf, exact scalar waves need not survive at finite h because A averages nearby spatial values too.

### Principal group speed and exponential tails

On the positive plateau the quadratic derivative symbol in dimensionless spatial momentum q and counter label k is

    bᵢ=(2/5) sin(5qᵢ/2) φ,     φ²=c²+(1−c²)m²,
    m=1_{k=0} ∏ᵢ [(1+2cos qᵢ+2cos 2qᵢ)/5].

The free frequency is |b|/h. All folded momenta have zero derivative energy at q=2πj/5. Only the uniform one has m=1 and the others have m=0, recovering the required principal stiffnesses. Here the original graph interaction remains a bounded lower-order term. Around a sign plateau conjugate the constant mask away.

Take δ=1−c² with 0≤δ≤1/2. Since m is the real characteristic function of a centered independent spatial offset with coordinate variance two in the counter-zero band, every real unit direction n satisfies |∂ₙm|²≤2(1−m²) by Cauchy–Schwarz. This holds trivially for the other counter bands. Consequently

    |∂ₙφ|² ≤ 2δ²m²(1−m²)/φ² ≤ 2δ²(1−m²).

Set L=Σ nᵢ² sin²(5qᵢ/2). The cross term bound in R570 and completion of the square give

    |∂ₙ b|² ≤ φ²(1−L)+(4√3/5)φ |∂ₙφ|√L+(12/25)|∂ₙφ|²
              ≤ φ²+(24/25)|∂ₙφ|² ≤ 1.

Thus all free group speeds are at most one, with saturation in the acoustic limit. For a uniform signed plateau, b has a bounded analytic continuation to a fixed sufficiently small complex strip by compactness and φ≥c on the real axis. Its imaginary part along q+i hλ n is bounded by hλ[1+O((hλ)²)] uniformly by odd Taylor terms. The square-root frequency inequality and weighted Volterra estimate of R570 therefore give limiting upper speed one with exponentially suppressed tails, taking λ proportional to h^(−1/2), for pairs of bounded histories remaining on the same plateau. The orig cubic difference has a uniform weighted Lipschitz constant for small hλ. This argument is not a sharp nonlinear lattice bound for transitions where d is varying. There is no exact finite lattice front.

## Numerical checks and replay

checks.txt (`checks.txt`) tests a random 625-component cell, the R484 generators, a random sign mask, directional field variations of the derivative energy and the full vacuum spectrum. Signed covariance and graph equivariance errors stay below 5×10⁻¹⁶ and the spectral error below 4×10⁻¹⁵. The differentiated energy matches a fourth-order scalar difference within 6×10⁻¹⁰. At amplitude 10⁻⁸ the Frobenius difference across two sign rays is below 10⁻¹⁵ for the smooth example but .26818 for both punctured c=.9 examples. The fixed-scale law fails rescaling as expected.

The microscopic energy tests use a periodic 10³ spatial lattice with five counter values per site, random fields, a twisted translation, a quarter turn, reflection and sign mask. Relative changes are below 3×10⁻¹⁶. At h=.05, .005 and .0005, the maximum error of the folded transverse derivative symbol at a fixed unit physical wave vector is .001477, .00001478 and .000000148 for c=.9. These are free gradient tests. Microscopic composite recoil has not been simulated.

Run `sh replay.sh` in this directory. The script uses clang++, the round408 Python environment, R484 graph definitions, R466 profiles and the R705 solver. It regenerates the prepared arrays and audit.txt (`audit.txt`) locally.
