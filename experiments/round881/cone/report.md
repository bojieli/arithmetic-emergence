# R881 · What would force a common speed?

**At finite spacing a neutral speed that responds to the scalar background forces a speed split in every massive sector of this graph.** For the R844 axial clock material the top sector must have at least one branch lagging the neutral speed by 0.2445% or more. The full computation gives 0.2827%. At zero spacing exact equality is possible, and on the actual 125-label graph it requires equal homogenized label stiffnesses. Agreement of even the entire W sector to high precision can hide substantial violations elsewhere.

[Protocol](protocol.md). The trace bound below strengthens the initial top-sector test. The quantitative primitive lower bound and engineered hidden-splitting path are follow-ups. All checks were local CPU calculations.

## Which observation is being tested?

[R844](../../round844/speed/report.md) and [R845](../../round845/speed/report.md) find rate errors below .0008 for 12 kicks across W, M and P in one balanced axial medium, using measured velocity and the independent neutral speed .713625356. [R841](../../round841/models/report.md) and [R847](../../round847/volume/report.md) distinguish this from prediction of the trajectory. The result tests related nonlinear clocks. In [R815](../../round815/disorder/report.md) the W fundamental is concentrated in one mass block and a small projected rate error can coexist with a spread of linear speeds. [R842](../../round842/align/report.md) found that optimizing the common strain energy in two dimensions leaves distinct mass spectra tied. [R837](../../round837/bound/report.md) gives a sufficient small-error condition near the fine-cell harmonic floor.

Here a speed is the square root of a coefficient λ in ω²=ρ²μ+λ k²+o(k²), with k along a fixed unit direction e. A massive mode's group speed at zero wave number vanishes. These results concern long-wavelength linear dispersion about a uniform vacuum. They neither predict a nonlinear clock reading nor set a signal front speed. The spatial material is the positive, static diagonal bond extension used by the moving-clock runs. The canonical scalar PDE already supplies equal derivative coefficients. [R484](../../round484/cone/report.md) shows how restricting the full action to constant quadratic derivative terms plus sign and transitive internal symmetries can enforce equality. [R708](../../round708/symmetry/report.md) shows the reach of that restriction by relaxing it.

## A block bound from a single scalar cell solve

Use the right-hop Laplacian M=(4I−adjacency)/8 on H₅, with 125 labels, common inertia and vacuum amplitude ρ>0. Take t=(hρ)². Allow arbitrary fixed positive, label-diagonal spatial bonds b in a finite periodic cell. Let D be its periodic forward differences in lattice units. Use spatial means throughout. The neutral curvature K(t) is

    K(t) = min_z mean_{x,g} [ Σ_i b_ig (e_i + D_i z_g)² + t z_g (Mz)_g ].

Fix every label's spatial mean of z to zero. Write A=K(0), the mean of the separately homogenized label stiffnesses a_g in this direction. Take k→0 before sending t to zero. The minimizer z_t satisfies K′(t)=mean z_t M z_t and K is concave as an infimum of affine functions. The logarithmic response of √K to ρ is α=tK′(t)/K(t).

For a unit internal vector v of mass eigenvalue μ, let C_μ be the curvature matrix on that eigenspace. Its quadratic form is

    vᵀ C_μ v = min_u mean_x Σ_g [ Σ_i b_ig (e_i v_g + D_i u_g)²
                                     + t u_g ((M−μI)u)_g ].

This follows by expanding a Bloch wave with constant leading polarization v and first correction i k h u. The linear source has zero spatial mean separately for every label. The subtraction μ removes the norm change in the Rayleigh quotient. Assume the Hessian on spatially mean-zero fields is positive, as ensured if the lowest nonconstant spatial energy exceeds t μ_max. At R844 h=.02 and ρ=1 the spatial gap in physical units is at least 1.27883, above μ_max=.9045085. No extrapolation through a spatial resonance is made.

Let P_μ be the internal orthogonal projector of rank m. Its diagonal is m/125 by translation symmetry. Every neighboring pair has the same projector entry by the signed generator exchanges and translations of H₅. Applying MP_μ=μP_μ on the diagonal gives that entry as (1−2μ)m/125. Consequently, writing ⊙ for entrywise multiplication,

    (125/m) P_μ ⊙ (M−μI) = (1−2μ) M.

For each vector v in an orthonormal basis of this block try u_g=v_g z_g for a common trial array z. Average the costs over the basis. The diagonal projector identity gives the neutral gradient functional, and the second identity gives the neutral graph functional with coefficient (1−2μ)t. Minimizing over the shared trial array proves

    tr(C_μ)/m ≤ K((1−2μ)t) ≤ K(t) − 2μ t K′(t) = K(t)(1−2μα).

The second bound is the tangent inequality. For μ>1/2 the auxiliary scalar solve uses a negative coefficient. It remains positive on the constrained space by the gap condition or directly by the averaged trial identity. It is only a mathematical evaluation. Taking the tangent at zero instead gives tr(C_μ)/m ≤ A+(1−2μ)tK′(0). For μ>1/2 this is at most A−(2μ−1)(K(t)−A).

Thus a positive response forces at least one branch below the neutral speed in **each** nonzero block. If every branch is required to lie within fractional error δ of √K, then α≤(2δ−δ²)/(2μ_max). A .1% speed tolerance permits at most α=.001105. This directly couples two goals of the project, changing the neutral propagation speed with a scalar field and maintaining the same speed for matter. The constraint concerns the fixed-bond mechanism only.

## Numerical comparison

R844 medium, all 14 blocks (`trace.txt`). Lags in the table are relative to the neutral curvature speed. The two bounds apply to the block RMS speed, hence also to its slowest speed. Individual branches may be faster than neutral.

| h | μ | From α | From auxiliary scalar solve | Actual RMS lag | Slowest lag |
|---:|---:|---:|---:|---:|---:|
|.01|.172746 W|.01096%|.01108%|.01120%|.01882%|
|.01|.904508|.05742%|.06098%|.06105%|.06835%|
|.02|.172746 W|.03715%|.03847%|.04001%|.06771%|
|.02|.452254|.09730%|.10735%|.11075%|.13067%|
|.02|.904508|.19469%|.24453%|.24602%|.28269%|

At .02 the measured scalar susceptibility is α=.00215034. Independent centered differences agree within 1.1×10⁻¹² at the two spacings. The largest observed lag across all 125 branches is .28338%, in the μ=.862764 block. Other materials (`finite.txt`) include the rotor, repeated XY and 32 archived length-125 primitive bridges. The bridges have median top-block RMS lag .398% and median slowest top lag 1.358% at .02. The sufficient gap test omits longer or coarser cells when it fails.

## Equality at finite spacing

At t>0 equality of all speeds forces α=0. The neutral corrector then has zero graph energy, so z_g is the same function for all g by connectivity. Its equation reduces to each label's independent scalar cell problem. Conversely, when all labels have a common scalar corrector, the trial u_g=v_g z solves each full massive equation exactly. Thus C_μ is the compression of diag(a_g) to the μ eigenspace. The same compression formula holds at t→0 regardless of the correctors.

For the actual permutation media the label mean b on each positive bond is the same constant .9495. Averaging the common corrector equations gives the homogeneous Laplace equation and the corrector must vanish. For an axial load this requires b_ig constant along the loaded line for each g. Each primitive step changes the assignment row. In fact the minimum over all steps and offsets of the label mean squared stiffness difference is .9384668. Therefore no allowed axial primitive path in this class gives exact equality at a positive nonresonant spacing.

A quantitative version follows by eliminating the spatial field common to all labels from the neutral Hessian H=DᵀbD+tM. Its Schur complement on label differences is positive and bounded above by L=4d max(b)+t μ_max in d dimensions. The source f=Dᵀb e for an axial load is already a label difference since the histogram is fixed. Its squared mean norm is at least F=.9384668 for primitive steps on every seam. Therefore the label-difference part of z_t has norm ≥√F/L. Also K≤.9495−F/L by completion of squares. It follows that

    α ≥ t μ_first F / [L² (.9495−F/L)],      μ_first=.129194…

This gives a conservative 1D lag floor of .740 ppm at .02, independent of order and period within the gap regime. Numeric values (`uniform.txt`). The much stronger table above uses the actual arrangement.

## Which mass projections certify equality?

Set x_g=a_g−A. Equality in a block requires P diag(x) P=0. The squared Frobenius norm of this compression is xᵀ(P⊙P)x. For the two dimension-14 blocks of this H₅ graph, P₊ and P₋, at μ=.17274575 and .45225425,

    P₊⊙P₊ + P₋⊙P₋ ≻ .00216 I.

[Exact certificate](rank.py) recovers integer matrices J and B for P±=(J±√5 B)/1000 and verifies symmetry, idempotence, rank and the adjacency eigenvalues (3±√5)/2 by integer arithmetic. Fraction-free elimination checks all 125 positive leading minors of J⊙J+5B⊙B−1080 I. Thus equality of these two block matrices to A times the identity forces x=0. Conversely x=0 suffices for every block in the compression regime. Equality in every direction requires the label tensors to coincide, by polarization. Spatial isotropy further requires their common tensor to be scalar.

If all a_g are rational, exact equality of the entire W block alone suffices by conjugating √5→−√5. This applies in the fine-layer limit to finite axial words using the decimal stiffnesses as exact rationals. [R816](../../round816/selection/report.md) proved the inverse stiffness assignment table has full rank, so equal harmonic stiffnesses in this setting require exactly uniform occupation. For general real coefficients one block alone has a numerical nullity of 30. Controls (`rank.txt`) show a common spatial corrector with all labels equal gives agreement to 4×10⁻¹⁵, while a designed positive separable material with the W block unchanged gives a 2.95% other-block speed departure. This control changes the histogram.

## A primitive-path counterexample to approximate W certification

The rational conjugation result is fragile under finite precision. [hidden.py](hidden.py) designs a sequence of valid paths using the original stiffness permutation and primitive steps. In the real null space of the W compression choose a perturbation x and seek label stiffnesses proportional to 1+x. Invert the R816 compliance matrix to obtain desired offset frequencies. A linear feasibility check decomposes them over undirected primitive edges with positive weights, each edge contributing half its mass at each end. From 201 trial directions choose the largest observed other-block discrepancy. Round each weight to a positive integer multiplicity and put that many steps on the edge in **each** direction. The resulting connected balanced directed multigraph admits a closed Euler circuit. Its harmonic label coefficients depend only on these visit counts.

| Length | Largest W speed departure | Largest other departure |
|---:|---:|---:|
|2,254|699 ppm|4,314 ppm|
|20,234|97.3 ppm|4,887 ppm|
|199,994|5.70 ppm|4,980 ppm|
|2,000,014|.598 ppm|4,980 ppm|

Counts (`multiplicities.txt`) and results (`hidden.txt`). These are deliberately selected counterexamples with h→0 first for each fixed period. No typicality, kinetic selection or finite-spacing wave measurement is inferred. Finite period can approach the common coefficient through balanced occupation in the fine limit. In the physical R844 extension equality at fixed spacing is excluded even for a balanced tour. Neither conclusion supplies a native rule that generates a spatial material or selects its length hierarchy.

Run `sh replay.sh` in this directory. The scripts read the archived local R815 tables and R786 operator. All eight numeric records reproduced byte for byte on a second local run.
