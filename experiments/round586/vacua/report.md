# R586 — What sign vacua can determine with quadratic transport

A perfectly linear acoustic branch in **every** sign vacuum, at every amplitude, even with an upper speed bound and exact finite acoustic wave profiles, allows slower transverse fields. Full linear impulse measurements in those vacua can certify a common principal speed **there**. Extending this to arbitrary fields requires extra information. A single localized change of magnitude fills the gap for degree-two coefficients. Two alternatives are a global upper bound saturated by every branch on the vacua, or absolute comparison with the canonical original response under the assumptions below.

## Setting

Keep the orig potential (X²)ᵀ M X²/8, with squares componentwise, M the six-edge primitive Laplacian divided by eight on the 625 residues and unit cell normalization suppressed. Use the continuum Lagrangian with kinetic energy ẊᵀA(X)Ẋ/2 and gradient cost X'ᵀB(X)X'/2 in one direction. A and B are real symmetric positive definite, homogeneous under left graph translations (equivariant under simultaneous permutation of X and matrix indices) and polynomial through degree two. The standard model has A=B=I. Write q=|k|². At X=ρs, s any vector of signs, the rest Hessian H=ρ² S M S with S=diag(s). Linear frequencies solve the pencil H+qB against A. All claims concern the smooth principal tensor. For three spatial directions repeat in the axes and normalized pairwise sums, assuming the spatial tensor is symmetric in spatial indices. No microscopic exact front follows.

### A counterexample with an upper bound and a free acoustic wave

Use A=I+diag(X) M diag(X), B=I. This exchanges the location of the field-dependent term in [R484](../../round484/cone/report.md). Both independent component sign symmetry and graph locality survive. A−B is positive semidefinite everywhere. On every sign vacuum the squared frequencies are

    (ρ²μ+q)/(1+ρ²μ),     μ in spec M.

The acoustic eigenvalue q is lowest up to q=1 and continues exactly through the crossing. The lowest principal speeds at ρ=.25, 1 and 2 are .96012, .65139 and .39445 respectively. The entire scalar self-response at a fixed residue is independent of the signs, by conjugacy. Thus comparing signs alone fails even using all momenta and times. This evades the orbit argument of [R577](../../round577/selection/report.md) and its constant-inertia extension [R585](../../round585/kinetic/protocol.md) because each translated sign also changes A.

Moreover X(x,t)=s f(x,t) is exact for **any** free wave f. The extra kinetic term is a squared graph difference of XᵢẊᵢ, identical across the cell on this profile. The term and its first variation vanish, as does the potential gradient. This also works for an arbitrary free profile in three dimensions with unit gradient. The model uses local Lagrangian couplings. Solving explicitly for acceleration can involve a dense inverse. If on-site inertia is required, the next counterexample uses only diagonal matrices.

### Even all vacuum responses can agree with a common-speed model

Let P be the six-neighbor mean and put

    Aᵢᵢ=1+(P X²)ᵢ,        Bᵢᵢ=1+Xᵢ²,        off-diagonals zero.

At any X=ρs both equal (1+ρ²)I. Every linear response coincides with that of the common-speed theory using this same A and B_ref=A, including all pole residues and cross responses. Absolute response strength differs from the canonical original theory. At X=1+e₀, one residue has speed √(5/2), its six neighbors √(.8) and the other 618 speed one. These local diagonal coefficients retain sign and graph symmetries. This example violates a global upper bound of one.

## A positive witness from the same scalar input and output

Use an infinitesimal force impulse at residue i, read the displacement of i, and keep a fixed spatial Fourier mode. Write R=A⁻¹. In the first, negative third and fifth right time derivatives at zero, retain only the coefficient of q⁰, q¹ and q² respectively. The results are

    d₀=Rᵢᵢ,   d₁=(RBR)ᵢᵢ,   d₂=(RBRBR)ᵢᵢ.

Indeed the initial velocity is R eᵢ, and each pair of derivatives acts by −R(H+qB) at a static vacuum. Three distinct q values suffice, or local spatial data prescribing the value, second and fourth derivatives at the detector. On a spatially uniform **moving** background the same leading powers hold. The linearized equation has the form u''=−qRBu+C(t)u'+D(t)u with smooth time coefficients. Iterating derivatives starting with u=0 and u'=R eᵢ gives the highest powers above since differentiating any coefficient spends a derivative without adding q. This permits a magnitude defect released from rest without pinning it. It assumes the field is spatially uniform in the smooth coordinates locally, while the defect is local in the internal graph.

For candidate squared speed b, form

    Wᵢ=d₂−2b d₁+b²d₀=‖R^(1/2)(B−bA)R eᵢ‖².

No absolute gain is needed to test zero if a positive gain multiplies all three measurements equally. An unknown b can be fitted by minimizing the sum, yielding b=Σd₁/Σd₀. Vanishing for every input i is equivalent to B=bA at that field. A single fixed counter across all translated preparations suffices by equivariance. Independent sign symmetry makes all counters equivalent on sign vacua. At ρ=1 the first counterexample gives Wᵢ=.0973032 for b=1. In the second it vanishes on all vacua, reaching 1.125 at the defect and .016 at each neighbor. A single detector with just the defect **under that detector** could miss a different model. One must cover relative displacements unless range or symmetry reduces them.

## Exactly which polynomial information is missing

Test the same b in all preparations. For D=B−bA each matrix entry is a polynomial. On ρs the sign characters 1, sⱼ and sⱼsₗ for j<l are independent. Zero at all signs for two distinct positive radii forces

    D(X)=Σⱼ Cⱼ Xⱼ²,       Σⱼ Cⱼ=0.

Thus even in the absence of sign symmetry the only ambiguity is the distribution of squares. At ρ1+δe₀ the difference is (2ρδ+δ²)C₀. A vanishing witness for every counter there forces C₀=0 for a genuine magnitude change. Translation gives all other coefficients. Equivalently, once the vacuum tests pass, the quadratic onset of Wᵢ in δ detects the same matrix via 4ρ²‖R^(1/2) C₀ R eᵢ‖² evaluated at ρ1. This uses sensitivity to a small preparation change, with no assumption of a stable unequal-magnitude vacuum.

There are useful reductions.

* With independent component sign symmetry, all sign tests reduce to the uniform sign. Degree two permits diagonal constants and sums of Xⱼ² on the diagonal, and only XᵢXⱼ off diagonal. With finite allowed support, only those displaced counters need the defect test.
* Without sign symmetry, uniform, each single flip and each double flip at one radius isolate the mixed coefficients by second differences and then the linear terms by first differences. One more uniform radius fixes the constant.
* If bA−B is positive semidefinite on **all** fields, each −Cⱼ is positive semidefinite by evaluating at eⱼ. The zero sum forces each to vanish. This bound plus the full vacuum witness suffices. An acoustic bound by itself still admits the first example.

## Absolute canonical calibration can remove the defect test

Here assume A(−X)=A(X) and global positivity for all real X. The response must match the **canonical** A=B=I in fixed force, field and time units. There is a short proof requiring only self-responses.

1. Put R₀=A(0)⁻¹. At zero amplitude the impulse slope gives Tr R₀=N. At q=0 the negative cubic time derivative divided by ρ² tends to (R₀ SMS R₀)ᵢᵢ. Average over pairwise uncorrelated signs, so the mean of SMS is .75 I. Canonical agreement summed over counters gives Tr R₀²=N. Hence ‖R₀−I‖²_F=0. The script uses 1024 Walsh rows. With independent sign symmetry and translations, A(0) is scalar already and the slope alone suffices.
2. Write A=I+A₂. Global positivity implies A₂(X) positive semidefinite by scaling. Thus R≤I. The canonical impulse slope at a nonzero radius for every sign, summed over sites, forces R=I there. Averaging A₂ over signs makes the sum of A₂(eⱼ) vanish. Each is positive semidefinite, hence zero. Evaluating at eⱼ±eₗ then eliminates every mixed term. Therefore A=I globally.
3. The zero-amplitude d₁ and d₂ give Wᵢ=0 at b=1, hence B(0)=I. With global inversion symmetry also for B, the same positivity argument using d₁ at one nonzero radius gives B=I globally. Even without inversion for B, the full witness at ±s forces its linear part to vanish and gives the same conclusion.

### Removing inversion symmetry with more temporal data

If all calibrated self-responses at q=0 agree at **every** amplitude, inversion symmetry can be dropped for both matrices. Step 1 still works. Fix a sign pattern and set K=SMS. At every positive radius, the visible squared frequencies divided by ρ² are the eigenvalues of R^(1/2) K R^(1/2). All are visible in the trace of the response because each mode has strictly positive weight, including the zero mode whose displacement grows linearly. Thus each ordered eigenvalue lies in the fixed finite set spec K. By continuity from radius zero it is constant, including multiplicity. Therefore Tr RK=Tr K. The calibrated cubic derivative also gives Tr RKR=Tr K. Subtraction yields

    0 = Tr (R−I)K(R−I) = ‖K^(1/2)(R−I)‖²_F.

Consequently R−I is symmetric with image in the one-dimensional kernel of K. Its trace vanishes by the impulse slope, so R=I. This argument also works with just a connected amplitude interval down to zero. Now the values of A at opposite signs eliminate the linear term globally, and Step 2 applies to the quadratic term. Apply Step 3 using nonzero momenta for B. This stronger calibration uses the frequency support and two short-time moments at q=0, plus the principal witness for B. The script checks the trace identity on a noncanonical test matrix.

The global positivity assumption concerns arbitrarily large field values. On a bounded field domain Bᵢᵢ=1+ε(Xᵢ²−(P X²)ᵢ) with A=I and sufficiently small ε passes even absolute canonical vacuum calibration. The defect test works on such a domain if the preparations are accessible. With higher degrees, positive corrections proportional to squared magnitude differences can also hide from canonical vacuum tests. None of these arguments derives the required response identities from arithmetic. The constructive result is a local, falsifiable criterion and a characterization of the missing data within a specified class.

Run `sh replay.sh` here for results (`results.txt`). The [script](check.py) checks full-cell numerical examples, the defect identity, and the uncorrelated-sign average. The universal claims above follow algebraically.
