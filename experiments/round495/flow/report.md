# R495 — Do unequal propagation speeds attract?

**Yes locally, but the effect is very weak.** An explicit calculation for the 625-component revised interaction gives infrared attraction at the first momentum-dependent perturbative order. For unit quartic normalization the two difference modes near a common cone decay at instantaneous rates 2.57×10⁻⁵ and 2.14×10⁻⁵ per natural log scale. Freezing the interaction would produce asymptotic agreement. Letting its couplings run instead severely limits the available contraction. A bound on the massless leading-log equations leaves at least **99.01% of the initial squared-speed spread** in the example while the quartic double trace stays nonnegative. Neither result establishes a common cone dynamically.

## Assumptions

This is a quantum perturbative extension of R484. Use canonically normalized real fields in 3+1 dimensions, with ℏ=1 and Euclidean kinetic term (∂τφᵢ)²/2 + cᵢ²(∇φᵢ)²/2. Use V=λᵢⱼₖₗφᵢφⱼφₖφₗ/24 with totally symmetric λ. At the matching point this equals g/8 times (φ²)ᵀM₀φ² averaged over the two rev evaluations, with no division by the cell size. Couplings depend on the normalization of the action. Unit g here means exactly this coefficient. In particular, replacing an action by a cell average and then canonically normalizing its fields changes g. No claim is made that unit g is a universal prediction.

Take positive speeds c=(1,.9,1.1) for k=0, |k|=1 and |k|=2 of sizes n=(125,250,250). Time inertia is identity. The graph, counter and block sign symmetries give invariant scalar matrices on each class. This is allowed by rev, while imposing orig's independent site signs would rule it out. Compute the local massless logarithmic flow in the symmetric variables. The incremental direction is ℓ=log(Λ/μ) toward the infrared. The equations require perturbative couplings and scales above masses and symmetry-breaking thresholds. This is not a measurement of the classical R493 clocks.

## The sunset calculation

A quartic one-loop tadpole has no dependence on external momentum. Set L=1/(16π²). At two loops the term from contracting two vertices with one background field and three fluctuations apiece in the Euclidean action is

    −Σ λᵢⱼₖₗ λᵢ'ⱼₖₗ ∫ dx dy φᵢ(x) φᵢ'(y) Gⱼ(x−y) Gₖ(x−y) Gₗ(x−y) / 12.

The coefficient follows from −(1/2)(1/6)² 3!. The products of fast fields here stand for the logarithmic short-distance singularity of the 1PI diagram, not a requirement that every line lie in an infinitesimal momentum shell. Expanding the external phase to second order changes the sign and yields a positive wave-function coefficient. Subtractions of momentum-independent subdivergences do not contribute. For ξ=x−y, r=|ξ| and x₀=ξ₀²/r² on the Euclidean unit sphere the massless propagator is

    Gⱼ(ξ) = gⱼ(x₀)/(4π² r²),   gⱼ = 1/[cⱼ(1+(cⱼ²−1)x₀)].

This follows by rescaling the three spatial momenta in the usual Euclidean Green function. The shell measure is 2π² r³ dr and x₀ has beta distribution (1/2,3/2). For a fixed external component in class i, write Wᵢⱼₖₗ for the sum of its λ² over the three internal classes j,k,l, or equivalently average that sum over external class i. The temporal and single-spatial-component derivatives of the kinetic coefficients per unit ℓ are

    (A'ᵢ,B'ᵢ)= (2L²/3) Σ Wᵢⱼₖₗ ⟨gⱼ gₖ gₗ (x₀,(1−x₀)/3)⟩.

A single equal-unit-speed scalar gives A'=B'=λ² L²/6, corresponding to field anomalous dimension λ² L²/12. Canonical time normalization means d cᵢ²/dℓ=B'ᵢ−cᵢ² A'ᵢ.

Combine the three denominators with α uniform on the three-entry unit simplex and z²=α₁ cⱼ²+α₂ cₖ²+α₃ cₗ². The angular average of (1+(z²−1)x₀)⁻² is 1/z by the same four-dimensional ellipsoid volume identity. Differentiation and subtraction give temporal and spatial factors 1/(4z³) and 1/(4z). Hence

    d cᵢ²/dℓ = L²/6 Σ Wᵢⱼₖₗ ⟨ (z²−cᵢ²)/(cⱼ cₖ cₗ z³) ⟩_α .

Every coefficient outside the speed difference is nonnegative. The fastest cannot accelerate and the slowest cannot slow. The inequalities are strict for a class coupled to a different speed at an extremum. A class in the middle need not stay fixed. Arbitrary common speed is stationary and decoupled sectors need not agree. This theorem concerns the leading massless logarithm only.

## Full graph weights and tests

For each signed external label r in −2..2 and ordered signed internal labels s,t,u, rev keeps exactly r+s+t+u=0. Every such ordered combination contributes g²(171/32)/25 to the internal norm before averaging over the external class. To see this, in a unitary counter Fourier basis, the on-site derivative vertex is 3Mᵢᵢ/5. Its squared norm contributes 9(6/8)²/25. The paired vertex has one of three possible partners for the external leg and six distinct neighboring base triples. Each contribution has absolute value 1/40. The twisted phase drops out because the supports are disjoint on the full graph. This would require revision in a smaller cell with coincident neighbors. Summation gives the R484 class norms 4.06125, 3.8475 and 3.20625 times g².

At c near one the linear operator on perturbations of c² is −L²/6 times the row graph Laplacian of Hᵢⱼ=ΣₖₗWᵢⱼₖₗ. This follows by averaging the three α entries and permutation symmetry of the internal legs. In unit g normalization,

    H = [[1.06875, 1.7100, 1.2825],
         [0.85500, 1.7100, 1.2825],
         [0.64125, 1.2825, 1.2825]].

It is symmetric after weighting each row by its multiplicity. The two positive decay rates are 2.571508×10⁻⁵ and 2.142924×10⁻⁵. The third eigenvalue is zero. The finite-difference Jacobian at equal speeds agrees within 3.5×10⁻¹⁵. At the unequal example, d c²/dℓ in units of 10⁻⁶ is (−1.644,+4.084,−5.714). Eight through 64 angular quadrature nodes agree to printed precision. All 200 random triples sampled restore both extremes. Three illustrative positive mass sets in a finite position shell give finite-momentum derivative checks to 1.1×10⁻¹³. These are regulator-dependent illustrations, not a massive beta function. The independent simplex integral and angular evaluation for 60 random positive weight tables agree to 1.3×10⁻¹³ fractionally.

If W is held fixed, numerical integration from c=(1,.9,1.1) gives c=(.999992,.900023,1.099974) at ℓ=10 and (.990869,.985039,1.004551) at ℓ=100000. The latter is a deliberately counterfactual control. The running of the quartic is appreciable long before then.

## A finite bound while the couplings run

At one loop each of the three quartic bubble channels contributes −L λᵢⱼₘₙ λₖₗₘₙ Rₘₙ to dλᵢⱼₖₗ/dℓ with external indices permuted, Rₘₙ=2/[cₘ cₙ(cₘ+cₙ)]. This factor follows by integrating frequency over the two propagators at fixed spatial momentum. With S=Σᵢⱼ λᵢᵢⱼⱼ,

    −S' = L Σₘₙ Rₘₙ [(Σᵢ λᵢᵢₘₙ)² + 2 Σᵢⱼ λᵢⱼₘₙ²]
        ≥ 2 L ||λ||² / cmax³.

Thus even the general symmetry-allowed one-loop running, including generated quartics, is constrained. Canonical wave-function terms in λ' are higher order. Let D be max c² minus min c². The speed formula gives

    −D'/D ≤ L² ||λ||² / (6 nmin cmin⁶).

The two extremal classes have disjoint external rows and at least nmin components each. Common speed bounds at the initial scale remain bounds by the extremum property. Integrating yields

    D(ℓ)/D(0) ≥ exp[−L (S₀−S(ℓ)) cmax³/(12 nmin cmin⁶)].

This is an inequality **inside the leading-order coupled equations**, without a constant-shape ansatz for λ. S≥0 whenever the quartic is nonnegative in every direction, by its spherical average. For S₀=937.5, nmin=125 and [.9,1.1], the surviving fraction is at least .990136 as long as S remains nonnegative. Even adding a positive .1 diagonal lift M→M+.1I gives .988175. The bound is conservative. The earlier direct angular estimate using cmin⁹ in budget.txt is weaker than this simplex result.

The precise graph potential starts on a flat ray. Its derivative of λ(n,n,n,n) at the unit uniform n is −12L tr(M²)/625² = −7.979×10⁻⁵ at common unit speed. The unequal-speed sign is still negative by the positive bubble integral. A running tree-level quartic losing positivity on a ray indicates a need to match the lifted vacuum and masses. It does not by itself establish an unstable effective potential. S stays positive locally, but the flow cannot be continued as a physically unbroken massless phase without further analysis.

## Independent running controls

budget.py assembles a dense 25-cell rev quartic tensor and takes five midpoint steps of .1 for its full quartic at fixed speeds. It verifies the double-trace and flat-ray identities for equal speeds and checks the unequal-speed sign. This is a smaller operator. It does not inherit all 625 multiplicity statements.

running.py evolves a separate tractable two-real-scalar model with the complete quartic tensor, independent signs, unit self-couplings and λ₁₁₂₂=.25. With initial speeds .9 and 1.1 the spread ratio at log(1+ℓ)=24 is .99990621789. The double trace falls from 2.5 to 4.86×10⁻⁹. Changing integrator tolerance from 10⁻⁸ to 10⁻¹⁰ shifts the ratio by less than 2×10⁻¹². The decoupled control gives unity. This is a demonstration of freezing in the truncated equations and not a prediction over an actual hierarchy of this size.

## Replay and decision

In this directory run flow.py, proof.py, budget.py and running.py with ../../round408/clocks/.venv/bin/python and OPENBLAS_NUM_THREADS=1. Text files of corresponding names give outputs. The first attempted momentum estimator failed before producing data and was replaced by the angular calculation documented in the protocol. CPU only. No background jobs.

For the original project, this calculation separates **direction of flow** from **capacity to align**. In the tested four-dimensional scalar extension, the former is favorable and the latter is very small. To seek genuine infrared universality, require a mechanism maintaining nonzero integrated mixing at long scales, such as a separately demonstrated interacting fixed point. The present calculation gives no evidence of such a point and does not replace the classical common-cone argument for orig.
