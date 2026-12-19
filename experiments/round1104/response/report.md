# R1104 · A scalar response forces a speed difference even without arithmetic symmetry

A neutral wave can acquire a background-dependent speed when a fixed spatial pattern and internal masses interact. **If that happens through this mechanism, some massive branch must have smaller long-wave curvature than the neutral branch.** The result holds for any real symmetric positive semidefinite internal matrix with a unique constant zero mode. Even signed couplings and graphs lacking translation symmetry are allowed. The [earlier bound](../../round881/cone/report.md) is stronger on the particular Heisenberg graph because it controls every mass block separately.

## The general bound

Consider one spatial direction at a time. Use N internal labels, positive static periodic spatial bonds diagonal in those labels, unit inertia and a uniform internal Hessian ρ²M. Use t=(hρ)² at spacing h. Require the smallest nonconstant spatial eigenvalue in lattice units to exceed t times the top mass eigenvalue, so all cell minima below exist. Let μ be an eigenvalue of M and v a real unit eigenvector. Write Cμ for the matrix of coefficients in ω²=ρ²μ+λk²+o(k²) in that eigenspace. Its eigenvalues λ are squared curvature speeds if positive. At zero wave number the group velocity of a massive wave vanishes.

Use the [R881 cell formula](../../round881/cone/report.md) with unit direction e and spatial mean denoted by brackets. Minimize over corrections u of zero spatial mean for each label,

    vᵀ Cμ v = min ⟨Σ_{i,g} b_ig (e_i v_g + D_i u_g)² + t uᵀ(M−μI)u⟩.

Let z be the minimizing correction with all input components equal to one and t=0. Define A as its cost divided by N. Thus A is the mean stiffness of the N uncoupled homogenized labels. The neutral curvature K(t) is the cost per label for the same input minimized at t. It is a nondecreasing concave function with K(0)=A. Write α=t K′(t)/K(t), the logarithmic derivative of neutral speed with respect to ρ.

For each of a complete orthonormal basis of eigenvectors vᵃ try uᵃ=diag(z)vᵃ. Summing over a gives spatial cost NA by completeness. At each site the internal term vanishes in the sum because

    Σₐ (uᵃ)ᵀ M uᵃ = Σ_g M_gg z_g² = Σₐ μₐ ‖uᵃ‖².

Consequently, counting each eigenvalue with multiplicity,

    Σμ tr Cμ ≤ N A ≤ N K(t)(1−α).
    min λ_massive ≤ (N A − K)/(N−1) ≤ K [1 − N α/(N−1)].

For positive curvatures and a required relative speed error ≤δ<1 on every branch, a necessary condition is α≤(1−1/N)(2δ−δ²). In particular a 125-field theory meeting a 2 ppm speed requirement can have at most 3.968 ppm logarithmic response. The threshold concerns linear speed coefficients. It cannot be inferred directly from a 2 ppm clock comparison.

There is a useful equality case. If all curvatures equal K then A=K. For t>0 the neutral minimizer must minimize the uncoupled spatial problem and have zero M cost, so it uses the same corrector on every label. Conversely a common corrector makes the trial above stationary for each v, hence minimizing. The remaining condition for equality of all curvatures is that the diagonal of the separate effective stiffnesses compress to K times the identity in every mass eigenspace. Common correctors alone need not imply that condition.

## Two equal-mass polarizations in the commuting model

For the [R1099 product graph](../../round1099/commute/report.md), x and y hops generate Z25 and Z5. The real sine and cosine pairs with momenta (5,0) and (0,1) share μ=(1−cos(2π/5))/4. Let z now be the neutral minimizer at t. Split α into αx and αy by the graph energy in each direction, αi=t⟨Σ_g (z_g−z_{g+i})²⟩/(8NK). With u=vz as above, the mean trial curvature of the two x carriers is K[1−(1−cos(2π/5))αx], and similarly for y. This follows by averaging the products of sine and cosine at the two endpoints. The average neighboring product is cos(2π/5)/N on the active axis and 1/N on the other. The subtraction of μ cancels the diagonal mass term. These bounds concern traces of two-dimensional compressions. Actual eigenvectors can mix the pairs.

We periodically repeated each of three return words, separately fixing period 2.5 and ρ=1. The following results are in parts per million. The first two lag columns report the bounds followed by the observed RMS speed lag from each compression.

| Word | α | x bound / measured | y bound / measured | Slowest eigenmode lag |
|---|---:|---:|---:|---:|
| 500 | 180.17 | 13.59 / 14.18 | 48.66 / 52.22 | 63.00 |
| 1000 | 34.67 | 2.56 / 2.61 | 9.41 / 9.64 | 11.26 |
| 1500 | 17.65 | 1.29 / 1.30 | 4.81 / 4.86 | 5.78 |
| 500 repeated twice | 47.56 | 3.48 / 3.52 | 12.95 / 13.19 | 15.96 |
| 500 repeated four times | 12.07 | 0.88 / 0.88 | 3.29 / 3.31 | 4.01 |

Repeating the same pattern twice and four times at fixed period approximately divides both the response and the maximum carrier discrepancy by four and sixteen. Finite cells permit a measurable scalar response. The response vanishes alongside the speed discrepancy in this refinement. This does not exclude gravitational redshift from a conformal metric, a field-dependent spatial operator, additional dynamical fields or other lensing mechanisms. No deflection angle or nonlinear clock reading was measured here.

## Verification

[Protocol](protocol.md), [carrier calculation](measure.py), raw values (`results.txt`). The centered finite difference at relative step .001 agrees with the derivative in every row. The direct cell residual gate was 1e−8. [General follow-up](general.md) and [dense checks](general.py) verify the complete trace inequality, the summed trial identity and positive-speed condition in 18 small cells on unsigned, signed PSD and product graphs. Columns (`general.txt`) are graph, control, fraction of spatial gap, mean curvature, A, K, α and maximum fractional lag. Run both Python files from this folder using the R408 environment. These numerical checks illustrate the derivation. No infinite-period limit follows from the table alone.

[Independent audit](../../round1111/audit/report.md) gives a tuned exception above a folded spatial mode and examines matching across an interval.
