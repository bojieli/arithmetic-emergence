# Nonspherical perturbations of the two dilute profiles

For an exact positive decreasing spherical solution, translation invariance implies a nonnegative quadratic form for every nonspherical perturbation of the reduced Schrödinger and scalar wave equations. The result applies at any wave speed c>0. Independent radial discretizations of the two R126 backgrounds agree with this criterion. In particular the dipole mode approaches a translation, and a quadrupole perturbation remains bounded in finite-time propagation. This is a linear result. It leaves open the nonlinear stability of arbitrary three-dimensional initial data and stability of the microscopic rule.

## Linearized system

Use the scaled [R126 equations](../../round126/dynamic/report.md) with N=1 or .5, β=N⁶, and background ψ=exp(−iμt)a(r), φ=b(r). Normalize ∫r²a²dr=1. Write the wave perturbation in the rotating frame as x+iy and the real scalar perturbation as √2 z. For spherical harmonic degree ℓ the radial operators are

    Dℓ=−∂ᵣ²−2∂ᵣ/r+ℓ(ℓ+1)/r²,
    Lℓ=Dℓ−b−μ,       Kℓ=Dℓ+5β b⁴,
    Hℓ=[[Lℓ,−√2 a],[−√2 a,Kℓ]].

The stationary equations imply L₀a=0. With X=(x,z), Y=(y,z_t/c²) and Bℓ=diag(Lℓ,c²), the linearized equations read

    X_t=BℓY,     Y_t=−HℓX.

Both operators are symmetric in the radial measure r²dr. The conserved quadratic energy is ⟨X,HℓX⟩+⟨Y,BℓY⟩. For ℓ≥1, Lℓ is positive, and harmonic motion solves the symmetric generalized problem HℓX=ω²Bℓ⁻¹X. For ℓ=0 the first-order fixed-mass condition is ⟨x,a⟩=0. The phase mode y=a is an exact symmetry.

## Why translations constrain all angular modes

For a positive solution the scalar ground-state identity gives

    ⟨y,L₀y⟩=∫ r²a² |(y/a)′|² dr.

Differentiating the two background equations gives H₁(f,g)=0 with f=−a′, g=−b′/√2. Translation in any of three Cartesian directions is represented by this same radial pair. Assume both profiles are nonincreasing and nonconstant. Then f and g are nonnegative, and the cooperative system makes them strictly positive for r>0. At any interior zero both derivatives vanish for that component. Its equation at a minimum forces the other component to vanish too. Uniqueness for the coupled regular ODE would then make the pair identically zero.

Substitute x=fξ, z=gη and integrate the derivative terms by parts. The zero-mode equations cancel the diagonal terms and give

    ⟨X,H₁X⟩ = ∫ r² [ f²|ξ′|² + g²|η′|² + √2 a f g |ξ−η|² ] dr.

The identity first holds for compactly supported tests away from the origin and gives the nonnegative inequality by form closure. Its only regular zero direction is common constant ξ=η. The translation pair has finite norm for the localized Coulomb tails here. For ℓ≥2,

    ⟨X,HℓX⟩=⟨X,H₁X⟩+[ℓ(ℓ+1)−2]∫ (|x|²+|z|²)dr.

Consequently there is no nonspherical negative direction, and no exponentially growing finite-energy eigenmode. The same argument treats all azimuthal indices. The absolute position can drift along the translation symmetry. Also the scalar potential in Kℓ vanishes at large r, so there is no positive lower spectral gap on the infinite domain. The argument requires an exact monotone background. The numerical checks below support that assumption for the computed branches without certifying existence of their exact continuum counterparts.

## Independent spectral test

[scan.cpp](scan.cpp) reads the R126 profiles and recomputes each stationary pair by a fixed-mass Newton solve on a uniform radial mesh, using u=ra and v=rb. This gives ordinary symmetric one-dimensional differences in dr. The background satisfies u(R)=0 and v′(R)=0. With the centrifugal term restored, the zero-frequency exterior harmonic continuation for the scalar perturbation Z=rz obeys Z′(R)=−ℓZ(R)/R. The boundary half-cell has half weight. A comparison fixes Z(R)=0 instead, holding the background fixed. The harmonic boundary matches the decaying static tail. For dynamics it imposes a reflecting approximation.

A block tridiagonal inertia calculation counts negative directions of Hℓ−λI. For the squared frequencies s, adjoining a third component with diagonal sign(s)Lℓ and coupling √|s| to x produces the desired Schur complement Hℓ−sBℓ⁻¹ after subtracting s/c² from the scalar diagonal. For s<0 the auxiliary negative count must be subtracted. Bisection locates the lowest root. The projection check inverse-iterates near the lowest ℓ=1 eigenvalue starting from the discrete translation derivative, comparing the resulting normalized vector with the input.

All 80 sector records (`results.txt`) cover both backgrounds, R=160 at h=.4,.2,.1,.05,.025, and R=80,320,640 at h=.1. The fixed-outer-value comparison uses h=.1 for ℓ=1,2. All stationary residuals were below 2.5×10⁻¹³ in the implemented nodal equations. No monotonicity or positivity violation exceeded the test tolerance. The largest absolute phase eigenvalue was 2.28×10⁻¹³.

* **Radial sector.** H₀ had exactly one negative eigenvalue on every mesh. At h=.025 and R=160 it was −.049656 and −.050751 for N=1 and .5. The stationary frequencies μ were −.07970732 and −.08135694, within 4×10⁻⁷ of the log-grid values. Differentiating the stationary equations at fixed β gives H₀(a_μ,b_μ/√2)=(a,0). The computed mass derivative 2⟨(a,0),H₀⁻¹(a,0)⟩ lay between −6.663 and −6.127. Thus this inverse image occupies the one negative direction in the quadratic-form decomposition, and its H₀-orthogonal complement is exactly the linearized fixed-mass subspace. This radial count is numerical.
* **Dipole.** For N=1 the lowest eigenvalue of H₁ fell from 1.594×10⁻⁵ at h=.4 to 6.190×10⁻⁸ at .025. For N=.5 it fell from 1.658×10⁻⁵ to 6.445×10⁻⁸. Each halving of h brought roughly a factor four. Squared projections on the translation derivative exceeded .999999997 on the finest grid. At c=1 and h=.025 the two lowest squared frequencies were 5.89×10⁻⁹ and 6.29×10⁻⁹. At c=4 they were 6.26×10⁻⁹ and 6.69×10⁻⁹. The residual restoring frequency is a discretization effect. At h=.1 and R=160 imposing Z(R)=0 increased the N=1 static dipole eigenvalue from 9.92×10⁻⁷ to 5.88×10⁻⁶.
* **Higher modes.** H₂ and H₄ had no negative direction. At h=.1 the N=1 lowest H₂ eigenvalue fell from .003153 at R=80 to .00004929 at R=640, almost the inverse square of the radius. N=.5 showed the same behavior. Both c values gave positive lowest squared frequencies on finite meshes. A static positive eigenvalue in a finite box cannot establish a continuum gap.

In results.txt, fixed=1 denotes the changed outer condition. The second eigenvalue was computed only at ℓ=0,1, the projection only at ℓ=1 and generalized frequencies only at ℓ≥1. Uncomputed columns are filled with zero.

## Direct propagation and detection control

[evolve.cpp](evolve.cpp) uses explicit symmetric staggered updates for X,Y, with time step h²/8. We propagated the ℓ=1 translation derivative and a localized ℓ=2 shape perturbation through time 640 for both N, at h=.4,.2 and c=1,4. The quadrupole starts with x proportional to −r a′ exp(−r²/24²), z=0. Both start at rest and have unit initial X norm. This is a linear shape test independent of R126's spherical nonlinear time stepper.

The 26 records (`evolve.txt`) sample at unit time. The translation projection differed by at most .000485 from cos(ωt) using the measured small positive frequency. At h=.2 this error was below .000127. As the grid was refined the projection moved closer to the original translation over the fixed time. For the quadrupole the sampled wave norm √(‖x‖²+‖y‖²) never exceeded its initial value of one. The largest relative quadrupole energy discrepancy was 3.24×10⁻⁵.

As an instability detection control we doubled only the two mixed entries of H₁. This artificial deformation violates the background derivative identity. Its negative ω² predicted exponential growth rates of about .072 to .081. The measured logarithmic growth over the second half of each control matched √(−ω²) within .019%. The wave amplitude exceeded 12000 by the end.

**Energy caveat.** Translation energy is small and tends to zero with h. Its worst relative drift on the original time steps was 1.44%. In the control, cancellation between exponentially growing indefinite energy terms led to errors up to 156 times the initial absolute energy. We kept both numbers and also normalized defects by the current sum of the positive diagonal forms, absolute mixed term and initial absolute energy. The latter metric stayed below 1.5×10⁻⁵ in all runs. For N=1, h=.2, c=4, quartering the time step reduced relative translation error from .00684 to .000428 and the control discrepancy from 9.52 to .595. The control rate changed by less than 10⁻⁹. Agreement of the unstable rate is the useful control endpoint. Its long-run signed energy is poorly resolved.

## Reproduction

Run `sh replay.sh` in this directory with a C++17 compiler and R126 profile exports (`../../round126/dynamic/profiles.txt`) in place. The [initial protocol](protocol.md), [propagation follow-up](evolution.md) and [energy check](drift.md) are preserved separately. Output hashes check repeatability on the local toolchain.
