# A conserved stress can give frame-dependent interactions

The original free stress passes the diagonal velocity and energy tests. Its proposed tensor exchange can **change sign when the same event is boosted**. Two changes repair the measured low-momentum exchange. A spatial stress correction alters the finite-transfer term. Averaging at each vertex suppresses extra contributions from the counter cell. The two changes solve distinct problems. Neither follows from conservation alone.

Run sh replay.sh with R250/stress in the same tree. The first design is in protocol.md and the follow-up in extra.md. The latter was motivated by an independent analysis of the shifted components. These are deterministic calculations in a specified model. No laboratory scattering or nonlinear simulation is implied.

## Observable and frame convention

Use units where the limiting speed is one, so a physical momentum p enters the lattice as hp/c. The rest frequency m is the limit of θ/(4h) on the selected band. Compare a single exchange contribution in field amplitudes of the normalized scalar y. We remove external leg flux and state-density conventions by comparing the four-field coefficient directly. We have no full scattering matrix. Interchange terms, other tensor vertices, independent contact interactions and backreaction remain unspecified.

For four-momenta p and p′ on the same mass shell with Minkowski metric η=diag(1,−1,−1,−1), the continuum target is

    Aᵘᵛ = [pᵘ p′ᵛ + pᵛ p′ᵘ − ηᵘᵛ (p·p′−m²)]/2
    N(A,B) = 2 Aᵘᵛ Bᵤᵥ − tr(ηA) tr(ηB)
    exchange = N(A,B)/[|k|²−d²].

The two vertices carry opposite transfers (d,k). Each is transverse to its transfer. This convention makes A=p⊗p at zero transfer. The continuum target agrees between all frames to relative error below 10⁻¹¹.

Use center-of-momentum magnitude .35 or 1.2 and incident direction (1,2,−1). Scatter into three distinct directions and view each event at rest and after boosts of .4 along X, .8 along Y and .8 along (2,1,−3), with directions normalized. Test two neutral waves, one massive and one neutral, two distinct lowest charged bands, and two excited bands. At finite resolution, solve anew for the outgoing relative momentum scale at fixed total momentum, relative direction and exact band energies. This selects nearby elastic events approaching the specified continuum event. All 384 roots bracketed. Worst energy mismatch was below 4 × 10⁻¹⁵. The R263 orthonormal variables use the metric evaluated at the actual transfer. Divide the stress by √Gᵢ per spatial index and multiply the spatial covector by √Gᵢ.

## Why the diagonal test missed the failure

In these coordinates let kᵢ=√Gᵢ Dᵢ using the staggered derivative D, and d the staggered temporal transfer up to sign. Add to each vertex

    Cᵢⱼ=(δᵢⱼ |k|²−kᵢ kⱼ)/4,   C₀ᵘ=0.

In the original contravariant coordinates multiply back the two spatial factors. This gives a finite stencil in the filtered field. The R250 field normalization itself has infinite spatial support. The correction is identically divergence-free, with no energy or current. Its transverse traceless projection is zero. R268/ward derives the coefficient from the smooth free equation. The unequal coordinate path convention of R250 still leaves finite-spacing axis dependence.

A second derivation explains the experimental significance. In a basis with k along axis 3, C₁₁=C₂₂=|k|²/4. Conservation gives A₃₃=d²A₀₀/|k|². Direct contraction yields

    N(C,C) = 0
    N(A,C) = (|k|²−d²) A₀₀/2.

Consequently adding C at both ends changes the exchange by exactly (A₀₀+B₀₀)/2 away from the pole. The implementation checks this identity for the stripped vertex to about 6 × 10⁻¹⁵ in units of the target. This regular term has no massless pole. Its boost dependence matters at finite momentum. It could be shifted between the exchanged field and a local four-field interaction. The experiment fixes that additional interaction to zero. The split into vertices and contact terms is not uniquely observable.

For two neutral waves at .35 in the first listed outgoing direction (2,−1,3), the original coefficient divided by the target went from .6682 at rest to −.7031 in the Y boost at refinement 512. Over all smooth transfers the largest errors at the same resolution were 2.81384 uncorrected, .00001650 corrected and 2.81384 at twice the correction. A sign change of a coefficient alone does not imply a negative probability.

## Why the corrected smooth vertex still fails

A five-periodic X eigenvector u contributes five spatial harmonics. Their products contribute transfers shifted by 2πm/5. In a fixed transfer class all scalar symbols in R250 agree upon shifting the individual momenta by opposite fifths of a turn. The coefficient at class m is Σ uⱼ u′ⱼ* exp(−2πimj/5). We sum the amplitudes of all classes weighted by these complex overlaps at both vertices, taking opposite classes at the second end. We remove the arbitrary overall phase with the overlap of the smooth channel, retaining relative complex phases. See R268/alias for independent direct harmonic and limiting checks. A neutral wave has only class zero.

For the smoothing test apply the following symbol to each entire vertex at the actual spatial transfer t in lattice units,

    W(t) = ∏ᵢ [(1+2cos tᵢ+2cos 2tᵢ)/5]².

It is a normalized nonnegative spatial average preserving energy positivity and conservation when applied to all components. It approaches one for fixed physical transfers and zero for the shifted classes. Smoothing is a new physical assumption. A simpler box average per vertex also eliminates those limiting classes. R269/filter analyzes what selects the triangular alternative.

At refinement 512, the largest absolute deviations of the full complex coefficient divided by the continuum target from one were

* 4.21648 for the original stress.
* 2.44007 after the spatial correction alone.
* 2.81384 after averaging alone.
* 0.00001779 after both changes.

With both changes the maximum real coefficient difference from the corresponding rest frame, divided by the invariant target, fell from .04380 to .00001152 between refinements 8 and 512. The largest normalized conservation residual across all classes was below 6 × 10⁻¹³. The tests concern the chosen cell eigenvectors and translations in the indicated gauge. Reproducing a scalar exchange coefficient in this channel does not establish local boost symmetry of the complete system or select a unique gravitational law.
