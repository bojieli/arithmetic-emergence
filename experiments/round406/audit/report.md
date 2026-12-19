# A localized clock in the smooth cell cannot have a finite frequency spectrum

## Result and scope

Use the [R404 continuum equations](../../round404/geometry/report.md) on all of ℝ³, with continuous time, classical real fields X of class C² and the ordinary positive energy. A localized solution here has finite total energy, including kinetic energy. For a periodic solution we require finite energy integrated over a period. The result permits a nonzero vacuum at infinity and a static Coulomb tail. It requires no spherical symmetry, small-amplitude assumption or choice of counter mode.

**Claim.** An exactly periodic solution whose time dependence is a finite Fourier series is a constant vacuum. The same conclusion holds for a finite set of real, possibly incommensurate, temporal frequencies. For the periodic case it even suffices that each point of an open dense subset of space has only finitely many frequencies, with the cutoff allowed to vary from point to point.

The finite-spectrum hypothesis concerns the individual Cartesian fields Xᵢ at fixed spatial points. An observer reading a single signal, a moving detector, or a nonlinear combination can see fewer lines. This is a restriction on the physical solution. A finite number of resolved peaks in a finite-time record does not establish the hypothesis.

## 1. Local algebra of the highest frequency

Write componentwise products by juxtaposition and put

    (−∂ₜ² + Δ) X = F = X M(X²)/2,       V = 〈X², M(X²)〉/8.

Here M is the real symmetric positive semidefinite internal graph Laplacian divided by eight. Its kernel consists of constants. The three spatial residue steps connect the ordinary cell and a unit commutator shifts the counter by one. The proof also works for the invariant 25-component reduction used in the radial experiments. There the two retained moves change the column and shift the counter by the column. Their commutator still generates the counter. The graph normalization is immaterial.

Suppose on an open patch all fields have spectra in a common finite set, with largest positive frequency ω actually present. Reality gives the corresponding negative frequencies. Spatial derivatives do not introduce additional temporal frequencies on the patch. For a finite incommensurate set, C² coefficient functions follow by recovering them from finitely many fixed-time evaluations of the linearly independent exponentials. Restrict to an open subpatch where the vector u of coefficients at ω is nonzero. All following algebra is pointwise there.

The equation at 3ω forces u M(u²)=0. For every i with uᵢ≠0 we have [M(u²)]ᵢ=0. For other entries uᵢ²=0. Therefore

    (u²)* M(u²) = 0,

where the star denotes Hermitian transpose. Positivity implies M(u²)=0 even for complex u. Thus uᵢ² is a common nonzero complex number and each uᵢ equals σᵢ u₁ with σᵢ=±1. This step never divides by a coefficient before showing it is nonzero.

Let Y=M(X²). If Y has a largest positive frequency ν at this point, the coefficient of X Y at ω+ν is u Y_ν. Every entry of u is nonzero, so this vector cannot vanish. Yet the equation permits no frequency above ω on this patch. Hence Y has no positive frequencies and, by reality, is time independent.

For every λ>0 the λ coefficient of X² is therefore in the kernel of M, common across the cell. Replace each Xᵢ by σᵢ Xᵢ so the top coefficients agree. The squares are unchanged. Descend through the finite list of nonnegative frequencies μ below ω, including zero. The square coefficient at ω+μ is twice u₁ times the signed component's coefficient at μ plus products of coefficients strictly above μ. Indeed, a summand involving a frequency below μ would require its partner to exceed ω. The products already agree by induction, so the signed coefficient at μ agrees too. Reality supplies the negative coefficients. It follows that all Xᵢ² agree at every time, Y vanishes and F=0 on this subpatch. The signs need no smooth choice across spatial nodes.

## 2. Global exclusion of oscillations

For a common finite spectrum, the highest coefficient u satisfies

    (Δ + ω²) u = 0

wherever u≠0 by the preceding argument. The identity also holds in the interior of its zero set. At other points it follows by C² continuity, since the union of those open sets is dense. Thus each component solves the free Helmholtz equation on all space.

Finite kinetic energy integrated over one period implies u∈L²(ℝ³) by projection onto ω in ∂ₜX. For an incommensurate finite spectrum, the time derivative at finitely many times recovers all nonzero-frequency coefficients by an invertible finite evaluation matrix. Each derivative is in L² by finite energy at those times. Taking the spatial Fourier transform of the Helmholtz equation gives

    (ω² − |k|²) û(k) = 0.

An L² function supported on a sphere of zero three-dimensional volume vanishes. This contradicts the choice of ω. Therefore the solution is static. The argument would fail for a standing free wave in a periodic spatial box or a nonlocalized wave on ℝ³.

## 3. Periodic fields with no prescribed global cutoff

Fix the temporal period and denote the continuous coefficient functions by uₙ. On any open ball contained in the pointwise finite region, the closed relative subsets where all uₙ with |n|>N vanish cover the ball as N runs through the integers. The Baire category theorem yields an open subpatch with a uniform bound. If this patch is static, F has no temporal variation there. Otherwise select the highest frequency present on that patch and shrink once more to an open set on which its coefficient vector is nonzero. Section 1 gives F=0 there.

When the pointwise finite region contains a dense open set, every open ball thus contains an open subpatch on which F is time independent. Continuity forces every nonzero-frequency coefficient of F to vanish everywhere. Section 2 applies separately to each nonzero harmonic. This argument avoids any assumption on the shape of the nodal sets. Equivalently, a nonstatic periodic solution must have infinitely many temporal harmonics at a residual set of points in some open ball. Residual is a topological statement without a claim about volume.

## 4. Static endpoint

For a static solution the spatial stress

    Πᵢⱼ = 〈∂ᵢX, ∂ⱼX〉 − δᵢⱼ (|∇X|²/2 + V)

has zero divergence by the field equation. Its trace in three dimensions is −|∇X|²/2 − 3V. Test its divergence against x χ(x/R), with a smooth cutoff equal to one on the unit ball and zero outside the ball of radius two. The derivative of the cutoff contributes at most a fixed constant times the energy in R<|x|<2R, which tends to zero by finite energy. The integrated trace must therefore vanish. Both terms are nonpositive, so the field is spatially constant and V=0. All component squares are equal, with arbitrary fixed signs.

## Consequence for the experiments

A finite list of oscillations cannot be an exact localized solution of this continuum model, even if the frequencies appear perfectly locked. A periodic candidate with infinitely many harmonics still needs cancellations in every open radiation channel to keep finite energy. The proof gives no lower bound on emitted power, no lifetime and no exclusion of such infinite spectra or of long-lived nonperiodic packets. It does not transfer unchanged to a finite spatial box, a discrete-time rule or a microscopic lattice at nonzero spacing.

## 5. Stronger direct test on the original continuous-time lattice

For the R372 lattice a separate proof removes the need to pass to the continuum for a **global finite frequency list**. Write the exact equation in shifted variables

    X_tt + G_h X + X M_h(X²)/2 = 0.

The [R396 positivity certificate](../../round396/dimension/bound.md) gives M_h as a sum of positive semidefinite terms, one for each unitary step U. Each term has symbol (1−cos k)⁴ P(cos k)/312500 with P strictly positive. Thus the kernel consists of vectors fixed by every step. On an infinite lattice even a single unbounded translation has no nonzero fixed vector in ℓ².

With finite kinetic energy the top coefficient u belongs to ℓ² by the same temporal projection used above. Its square belongs to ℓ² too. The coefficient at triple frequency gives u M_h(u²)=0 across the entire lattice. Pairing with u² as before forces M_h(u²)=0, hence u=0. This excludes nonstatic spatially localized exact solutions with a finite frequency list at **every** positive lattice spacing. It requires no static-tail ansatz and does not classify static lattice equilibria.

On a connected periodic lattice the kernel instead consists of constants. Section 1 applied to the whole lattice gives Xᵢ(t)=σᵢ f(t) with σᵢ=±1. Substitution gives G_h σ=λσ and f″=−λ f with λ>0 for nonconstant periodic motion. Thus the only nonstatic finite-spectrum solutions are equal-magnitude extended oscillations. For example choose an even x period divisible by five and σᵢ=(−1)^x. Steps by five reverse the sign and steps by ten preserve it, so λ=16/(75 h²). This is a concrete example showing why a periodic box can have a nonstatic solution while the infinite lattice at finite energy cannot.

Spatially varying unbounded lists of frequencies on a lattice require a separate argument because neighboring sites can have distinct cutoffs. The Baire argument in section 3 uses the locality of derivatives in continuous space. None of these statements assumes the finite-step simulation integrator reproduces the exact continuous-time dynamics.
