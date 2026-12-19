# A scalar boost test distinguishes two interactions that agree at rest

The R118 full-edge coupling changes both the rest gap and the spatial gradient energy. This gives a preferred frame relative to an independently propagating scalar wave. Coupling the same scalar to the short-step bond energy alone changes the effective rest gap while leaving the limiting propagation speed unchanged. Both prescriptions have the same leading attraction at rest. **At speed .9c, the predicted longitudinal accelerations in a static gradient have opposite signs.**

This is an intervention on the interaction. The test establishes a continuum covariance condition and checks its microscopic weak-field symbol. It does not establish a boosted lattice solution, nonlinear binding under the revised law, or a relativistic theory of gravity.

## What the boost requires

Let χ be a complex relativistic envelope and Φ a real scalar with propagation speed c. Suppose the free branch is H²=m²+c²|p|², with m in frequency units. The two-derivative, isotropic quadratic part of the matter action in a background scalar can take the form

    A(Φ)|χ_t|² − B(Φ)c²|∇χ|² − C(Φ)m²|χ|²,

with unit coefficients at Φ=0. Lorentz covariance for an ordinary scalar in the same fixed spacetime requires A=B, up to a common normalization, in the absence of other derivative couplings. Thus for a uniform field and fixed momentum the weak frequency change must have the form

    b(p)=∂ΦH = −g m²/H

when normalized to rest response −gm. A local realization takes A=B=1, C=1−2gΦ. More generally a common scalar-dependent kinetic normalization is allowed. Its field derivatives matter in nonuniform settings. The uniform dispersion test alone cannot establish full covariance.

The full-edge prescription instead gives A=1, B=C=1−2gΦ, so b=−gH. Even a massless branch in this effective matter action would change characteristic speed. A pure scalar mass coupling leaves that speed unchanged. This statement refers to the characteristic of the matter equation, independent of whether a massless charged branch exists on the five-counter graph.

Let v=H′(p) along the field gradient, β=v/c, Γ=(1−β²)^(−1/2). At fixed velocity the derivative of the comoving phase rate H−vp is b because the terms involving dp/dΦ cancel. At zero field H−vp=m/Γ. Hamilton's equations in a weak static gradient give

    a_parallel / ∂ₓΦ = −H″ b + v b′.

For mass-only coupling, the scalar source per fixed action relative to rest, the fractional comoving response normalized by its rest value, and the acceleration divided by g c²∂ₓΦ are respectively

    1/Γ,    1,    1−β².

For full stiffness coupling the corresponding values are

    Γ,      Γ²,   1−2β².

The two prescriptions agree at rest. The finite-speed difference is physical if both scalar and matter use the same spacetime. A field-dependent metric theory with its own transformation law would pose a different question.

## A composite source tests more than plane-wave dispersion

Consider the trial rest shape χ=a(r)exp(−iΩt), Φ=f(r), with real a. A scalar mass interaction gives the local source proportional to m²|χ|². The boosted fields χ(t′,x′,y,z), Φ(t′,x′,y,z) with t′=Γ(t−vx/c²) and x′=Γ(x−vt) satisfy the boost-transformed equations whenever the rest fields solve a Lorentz-invariant scalar system. For example, using a common kinetic operator ∂ₜ²−c²Δ for both fields, a local scalar potential and interaction +2gΦm²|χ|² in the action suffices. The transformed source is equal at corresponding events and its spatial integral is reduced by 1/Γ. This remains true with any scalar function replacing the linear coupling.

The full-edge term instead gives source proportional to m²|χ|²+c²|∇χ|². At corresponding events its change under the same boost is

    (Γ²−1)[c²(∂ₓ′ a)² + Ω² a²].

This nonnegative residual exists even if the rest profile is extremely dilute. For a normalized spherical profile with K=∫|∇a|², the ratio of the boosted integrated source to its rest value is

    [1+(Γ²−1)(c²K/3+Ω²)/(m²+c²K)] / Γ.

In the dilute limit K→0, Ω→m, this tends to Γ. The mismatch persists when the overall interaction is weak, as a ratio of its coefficients.

[source.py](source.py) uses the two R126 shape integrals and tests broadenings L=1,4,16,64 with m=c=1, K=K_ref/L² and the illustrative interpolation Ω=1+μ_ref/(2L²). This frequency convention is a shape test. The R126 Schrödinger profiles are not assumed to solve this Klein–Gordon system. At .9c and L=64 both integrated full-source ratios (`source.txt`) are approximately 2.29411, while the scalar mass source gives .435890. This compares operators under boosts without inferring a boosted nonlinear solution.

## Where the mass resides on the graph

Use the [R117 family](../../round117/limit/report.md) in its five-counter sector. Write Lₙ for the unit-weight positive Laplacian of n successive links in each of the three spatial generators, with the y generator also shifting the counter by x. The vacuum operator is

    L=κ₀ε² L₁+(1+κ₀−κ₀ε²)L₅.

The fifth generators commute with the short generators on this sector. Slowly varying envelopes on a fifth-step-constant fast cell get a rest matrix from κ₀L₁ and common spatial stiffness from the fifth hops. On an axial low branch q=q₀+.2εp, q₀=2πk/5, at zero transverse Bloch momentum,

    λ_short = ε²[m₀²+4κ₀ sin²(q/2)],
    λ_fifth = 4(1+κ₀−κ₀ε²)sin²(5(q−q₀)/2),
    H² → D [m₀²+4κ₀sin²(q₀/2)+(1+κ₀)p²].

The free four-step transfer gives D≈1.00000927. The transverse gaps m₀² are .21591825714 and .28870505736 for the two tested harmonics. Thus to leading order the entire rest term is identified by **link type**, with no lookup of the counter character or axial representative.

Keep the original S=(I−L/C)Pu and w=(I−P)u. Let Mₙ(v) be half the unweighted sum of squared incident n-step differences at a site, with v=w+S. Change only the density in −γΣ bε(Sᵢ)Mᵢ, where bε(S)=S/√(ε²+S²). Compare

    full     κ₀ε²M₁ + (1+κ₀−κ₀ε²)M₅,
    unit     κ₀ε²M₁,
    blend    κ₀ε²(4M₁+M₄)/5.

All densities are nonnegative. S and w both vanish on the checkerboard, so the added interaction starts at cubic order there, leaving the free quadratic action unchanged. The sextic potential also has zero vacuum Hessian. At scale ε, a homogeneous weak neutral mode S=εgₙΦ has the four-periodic vacuum shape gₙ. The weak coupling constant in the transfer response is g=γR₀ with R₀≈1.00000618. The pure short interaction retains the leading rest matrix and removes the spatial coefficient from the interaction. For a smooth physical scalar on the trivial fast cell the discrete derivative of that scalar along a unit edge is suppressed by ε. Other internally varying neutral states require a multi-component effective theory.

For the blend, a four-step path is equivalent to a negative single step on the fifth-step-constant cell. The reverse four-step path and the forward single step have the same fast displacement. Their first envelope derivatives cancel with weights 1/5 and 4/5. Equivalently the axial factor

    (4/5)4sin²(q/2)+(1/5)4sin²(4q/2)

has the original value and zero first derivative at every q₀. This removes the first-order bias of the **interaction**. The free dispersion still needs its natural branch center. A finite axial trigonometric polynomial cannot equal different constants on open neighborhoods of distinct aliases, since constancy on one interval forces global constancy. Therefore this local construction is asymptotic. In general L₄ and L₁ need not commute off the selected transverse slice, and none of these finite-ε tests proves uniformity over arbitrary transverse momentum.

## Exact tangent sweep

[sweep.py](sweep.py) uses the vacuum transfer and gaps of R117/limit. The axial momentum p₀ of the local minimum is found before evaluating H−v(p−p₀). The carrier reference is fixed under the weak derivative. This convention matters at finite ε. The momenta for the specified velocities are taken on the rising branch. For a spatial interaction eigenvalue J the exact weak shift is the full-edge shift multiplied by J/λ. We checked it against a centered difference of the biased transfer, using Φ=±.001. Acceleration uses a fourth-order centered momentum derivative. Halving the derivative step changed the acceleration ratios by less than 4.3×10⁻¹². Independent biased-transfer slopes agreed to 1.4×10⁻⁹ relative.

Both transverse harmonics, all five k, and signed speeds 0,±.5,±.68,±.9 were requested at ε=1/2 through 1/256 by halves. Of 560 scheduled records (`results.json`), 534 were accessible. The missing 26 all occur at ε=1/2 or 1/4. Summary (`summary.txt`) uses the largest of three errors, relative for the normalized charge and fixed-velocity response, absolute for the dimensionless acceleration. At ε=1/16, 1/64, 1/256 the maximum errors against the scalar prediction were

* Unit coupling gave .01666, .003499 and .000834.
* The blend gave .007822, .000476 and .0000297.

The first rule converges approximately linearly across all carriers and quadratically at k=0. The blend converges approximately quadratically across the tested axial representatives. The full coupling instead reached a worst error of .0000387 against its own preferred-frame law at ε=1/256. The largest absolute rest normalization error for any law at this scale was below 6.6×10⁻⁸.

A concrete contrast is harmonic one at k=0, β=.9, ε=1/256. Full coupling gives source ratio 2.29417, relative comoving response 5.26320 and acceleration coefficient −.620006. The blend gives .435888, .999998 and +.189996.

## Finite graph checks and limitations

[graph.py](graph.py) constructs a 10³ periodic spatial graph with five counters. It verifies every fourth and fifth path by repeated unit shifts, computes the mixed bond gradient directly on random deviations, checks the checker and applies the vacuum and blended operators to the two exact fast profiles for each axial alias. Results (`graph.txt`) give a maximum directional gradient discrepancy below 1.1×10⁻¹⁰ relative and rescaled rest eigenvalue residual below 1.6×10⁻¹². The commutators of L₅ with L₁ and L₄ were below 4×10⁻¹⁴ in this test, while L₁ and L₄ did not commute on a generic vector.

The scalar coupling is implementable by a finite rule without carrier-dependent parameter choices. It explicitly distinguishes unit and fifth paths, as the free family already does. It changes the clock and acceleration predictions of R117 and the source interaction of R118. Arithmetic readout, composite binding, finite nonlinear response and radiation under this revised law all require their own checks. The nonrelativistic R126 equation itself has no exact Lorentz boost symmetry.

Run `sh replay.sh` here. The [protocol](protocol.md) and local repeatability hashes are included. The script reads previous outputs without changing them.
