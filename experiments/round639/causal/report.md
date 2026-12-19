# R639 · Equilibrium equality of sign phases permits several propagation speeds

**Stability and equal classical equilibrium weights do not select a common speed.** A range-one kinetic Hamiltonian and a scalar gradient give all sign phases equal nonlinear equilibrium weight at every temperature. The fastest mode has speed one and 500 of the 625 fields are slower. Even fixing scalar inertia and demanding exact sign symmetry of the dynamics leaves an escape if gradient coefficients can depend smoothly on the field. There is a narrower positive result for constant coefficients using both static fluctuations and temporal crossing rates.

These statements concern the **orig** interaction with primitive six-neighbor M=L/8 on H₅ × Z₅. The modified kinetic and gradient terms are proposed competitors. None is identified as the uniquely supplied microscopic law.

## A static ensemble cannot see the kinetic split

Let X be the real field at the 625 residues, p its conjugate momentum, R=A⁻¹ the inverse inertia, W the right W shift and C=(6I+W+Wᵀ)/8. In spatial continuum notation take

    H = ∫ [ pᵀ C p/2 + Σₐ |∂ₐ X|²/2 + (X²)ᵀ M X²/8 ] dx.

The kinetic energy couples only nearest W neighbors. In the folded cell C⁻¹ has W row (41,−7,1,1,−7)/29. All other graph coordinates are untouched. The kinetic term is positive since I/2 ≤ C ≤ I. The choice exchanges the gradient split of [R570](../../round570/range/report.md) for an inverse-inertia split. Neither stability nor homogeneity fixes that choice.

Every constant-amplitude sign pattern X=ρs, p=0 is a zero-energy minimum. The restoring matrix at spatial wave number squared q is ρ²SMS+qI, S=diag(s). After whitening by C^(1/2) this remains positive for q>0. At q=0 the flat amplitude direction is neutral, so linear stability means absence of exponential growth, with the usual free zero-mode drift. The principal squared speeds are the eigenvalues of C, independent of the chosen sign or amplitude.

| W charge | Modes | Speed |
|---|---:|---:|
| 0 | 125 | 1 |
| ±1 | 250 | .909535 |
| ±2 | 250 | .740098 |

At a single sign flip the low-q acoustic squared slope is N/(sᵀC⁻¹s)=.997359, against one for uniform. This fails the stronger [R585](../../round585/kinetic/report.md) acoustic equivalence test. At q=1 the single-flip squared frequencies differ by up to .05424 despite a log product agreement within 2×10⁻¹³.

A microscopic realization uses right W hops for C and straight fifth-hop gradients as in R570. Both factors commute since the fifth powers are central. For the displacement equation the free operator is identical to R570. The nonlinear force is now multiplied by C, whose weighted operator norm for hλ≤1/2 is at most .75+.25 cosh(.5). Multiplying R570's force Lipschitz bound by this factor leaves its limiting exponential upper speed unchanged. Linearization at zero gives the same sharpness argument. This conclusion is conditional on bounded amplitudes, with nonzero tails at finite spacing.

Use a finite classical canonical ensemble, fixing a finite spatial regulator and either restricting to bounded neighborhoods of each vacuum or providing sign-symmetric confinement. Configurations corresponding by a fixed periodic sign mask have identical potential and gradient terms, including on the microscopic realization. The momentum integral is a constant independent of X. Equivalently, flip X and **hold p fixed** in the phase volume. This preserves H, volume, and every sign-related configurational weight exactly. It is generally not a canonical symmetry of the dynamics. The same change of variables works at fixed energy for phase-space volume. Even a prescribed potential-energy path between signs maps to one of identical cost. No statement about the system reaching this ensemble or selecting a temperature is needed. The unconfined flat vacuum magnitude and infinite ultraviolet classical field require care and no infinite-volume Gibbs measure is presumed.

## What the equilibrium test can select

For constant positive homogeneous A,B consider a single real spatial Fourier coordinate around a fixed ρ=1 vacuum. Integrating the harmonic Gibbs density gives the sign-sensitive part of F/T as

    ½ log det(SMS + qB).

The remaining term ½ log det R and normalization constants cancel among signs. For q→0⁺, connectedness implies

    det(SMS+qB) = q pdet(M) (sᵀBs/N) + O(q²).

If all sign phases have equal soft-mode free energy to leading order, their sᵀBs must agree. The difference between the double flip and the sum of the two single flips plus the uniform value is 8Bᵢⱼ. Thus every off-diagonal vanishes, and transitivity gives B=bI. This is a wavelength-resolved condition. Equality of a total free energy summed over one fixed regulator need not imply it. For fixed scalar inertia the test suffices to force one speed. At a directional tensor repeat for six spanning quadratic forms.

A one-sided result uses just the comparison with one flip. If scalar inertia and the sharp unit upper bound imply B≤I, and the uniform mode saturates the bound, the flipped phase has lower soft-mode F whenever B is non-scalar. The determinant ratio tends to 1−4 Tr(I−B)/N² by homogeneity. Demanding the uniform phase avoid that disadvantage suffices. The energetic degeneracy of the original static minima says nothing about this fluctuation condition. The leading test alone misses the balanced splitter in [R577](../../round577/selection/report.md), which violates the upper bound.

### Strict selection at every q for the R570 gradient law

With scalar inertia put B=I+σL_W/8 for σ=±1, where σ=−1 is R570. The joint eigenvalues of M and B are μ=x+ℓ, b=1+σℓ. Under the multiplicity measure x and ℓ are independent, with x the non-W Laplacian divided by eight in [0,1] and ℓ=(1−cos θ)/4 in [0,1/2]. Use angular brackets for that measure, r=1/(μ+qb) and E for the measure reweighted by r. The flip-to-uniform determinant ratio is

    1 + 4q ⟨r⟩² Cov_E(μ,b).

Indeed replace M by SMS=M−2eeᵀM−2Meeᵀ+4Mᵢᵢeeᵀ for the flipped coordinate e. The rank-two determinant is (1−2⟨μr⟩)²+4⟨r⟩(⟨μ⟩−⟨μ²r⟩) by homogeneity. Substituting (μ+qb)r=1 gives the formula.

Under E the conditional mean of μ at fixed ℓ is ℓ+f(q+(1+σq)ℓ), where f(t) is the average of x weighted by (x+t)⁻¹. Its derivative f′ is the negative covariance of x and (x+t)⁻¹ in this measure. Hence 0≤f′≤1/[4t(t+1)] by the product of the two ranges divided by four. The conditional mean strictly increases with ℓ even for σ=−1 and q>1, since t≥q/2 gives (q−1)f′<1. Thus the covariance has strict sign σ. For the split gradient, **every** included nonzero spatial mode favors the flipped phase at harmonic order. The opposite control favors the uniform phase but has modes faster than the uniform one. Equalizing phase weights by adjusting q cannot rescue either example.

At q=1, the single-flip ΔF/T per real mode was −.030327 for R570, +.017347 for its opposite, −.037160 for the balanced gradient and zero for the kinetic split. Checks include 101 logarithmic momenta between 10⁻⁵ and 10⁵ and direct full matrices.

## Temporal flux supplies the missing kinetic information

Assume a classical equilibrium at positive temperature T, with smooth finite regulator, homogeneous constant R and equal mass-volume conventions. At a sample point form f(X)=Σᵢ|Xᵢ|/√N. In sign sector s the distribution of its derivative conditional on X is centered normal of variance T sᵀRs/N. Count upward passages of a fixed level of f in that sector and divide their mean rate by the stationary probability density there. The resulting positive mean velocity is

    J_s = √[ T sᵀRs / (2πN) ].

This follows by integrating the thickness of the strip reaching the level in time dt. A fixed spatial-cell volume rescales all J equally. It requires no impulse or control of inertia. Equal normalized rates on all signs force scalar R by the same four-mask subtraction. With the soft-mode equality giving B=bI, a unit causal ceiling and uniform saturation give bR≤I and bR1=1. A single-flip J at least as large as the uniform J suffices in this case. The kinetic example predicts a small .999200 ratio for one flip and .864407 for a sampled random mask. This is a new *test* of dynamical impartiality. Time reversal equates upward and downward rates in each sector and supplies no equality across sectors.

One can also use simultaneous changes in just two signs. Write Δᵢ=[sgn Xᵢ(t+τ)−sgn Xᵢ(t)]/2. For a nonsingular pair density pᵢⱼ at the two zero walls,

    lim_{τ→0⁺} E[ΔᵢΔⱼ] / [τ² pᵢⱼ(0,0)] = T Rᵢⱼ,   i≠j.

At given velocity the initial intervals that cross have lengths τ|vᵢ| and τ|vⱼ| to leading order, with signed product set by vᵢvⱼ. Gaussian momenta are independent of X. Smooth confining finite-volume dynamics justify taking the short-time limit by truncating the exponentially suppressed tails. Zero signed contrast for every pair eliminates all off-diagonal R. The contrast is even under reversal of elapsed time, so detailed balance does not eliminate it.

For a nonlinear numerical check restrict to five W residues, with the other labels constant, temperature one and an extra confining potential |X|²/2. Keep the quartic exactly and choose the same W kinetic matrix. Importance sample 72 independent batches of 30,000 states, estimating the wall density by fixing the two coordinates to zero in the position integral. Use six velocity-Verlet substeps per observation interval. The measured neighboring signed crossing ratios were .12476±.00388 at τ=.32, .12359±.00768 at .16 and .13738±.01519 at .08, against .125 in the limit. Errors are batch standard errors, excluding finite-time and integration bias. Nonlinear position weights agree across all 32 orthants by sign pairing. The extra confinement, the canonical ensemble and access to internal signs are hypotheses.

## A scalar-inertia escape with exact dynamical signs

For completeness set A=I and use a bounded smooth coefficient, writing Z=diag(Xᵢ/√(1+Xᵢ²)) in fixed field units,

    B(X)=I−Z M Z/2.

All entries use the native graph out to one edge. Because 0≤M≤1.5I, one has I/4≤B≤I globally. This avoids the faster modes of the positive-stiffness modification in [R484](../../round484/cone/report.md) and the nonlocal acceleration inversion of the modified-inertia example in [R586](../../round586/vacua/report.md). It introduces a field scale and leaves the constant or degree-two class. The sign action X→SX, p→Sp is now an exact canonical symmetry. Nonlinear equilibrium weights and all sign-related histories agree. Spatial midpoint evaluation preserves the sign transformation on a regulated smooth-cell chain.

At X=ρs the squared principal speeds are 1−ρ²μ/[2(1+ρ²)]. The slowest speed at ρ=1 is .812902. The speed-one acoustic profile X=sf solves the exact equations for any free wave f because Z∂ₐX is spatially variable but identical across internal indices, annihilating both the extra quadratic form and its first variation. Linear spectra at different signs agree at all momenta. The normalized crossing test is equal and the soft-mode determinant test is equal. A common causal upper speed follows for smooth continuum solutions from symmetric positive kinetic and gradient blocks with B≤I. This does not prove a sharp finite-grid tail estimate for this quasilinear extension.

Thus even dynamical equivalence among signs combined with a sharp acoustic speed cannot force equal transverse speeds without a restriction on field dependence. Exact scale invariance with regular two-derivative coefficients continuous through zero would supply such a restriction as in R484. Whether that scale requirement is physically selected is separate. The native graph supplies the symmetry of the potential, connectedness and transitivity. It supplies neither dynamical sign impartiality nor the equilibrium premises.

## Replay

Run `sh replay.sh` here. [Code](check.py) and results (`results.txt`) use local CPU linear algebra and the reduced crossing simulation. These are classical statements. No quantum vacuum-energy selection or formation dynamics have been assumed.
