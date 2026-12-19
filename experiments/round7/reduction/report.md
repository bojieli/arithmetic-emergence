# From full link dynamics to two neutral waves

**The one-dimensional wave Hamiltonians in round 6 have an exact lift to the complete finite link system.** For the particular weights below the neutral trajectories are independent of the central period. The full graph implements the arithmetic commutator, yet these two wave measurements alone are insensitive to it. This construction prescribes the graph, the lapse, the edge variables and the energy.

## Full model

Use sites (i,j,w,z) periodic with lengths (48,6,2,p), p = 2 or 3. X increments i, Y increments j and simultaneously adds i to z, W increments w, Z increments z. Both horizontal lengths are divisible by p. On functions the forward shifts obey XY = ZYX. The finite graph is a periodic quotient with the same base for both tests. Only X,Y,W carry independent links.

Write δᵣ = r−I without mesh scaling, D = (δ_X,δ_Y,δ_W)ᵀ and use the counting adjoint. For real link variables a and their canonical momenta e, define the round 6 bridge path sums

    c = (1−ZY)a_X + (X−Z)a_Y
    Fᵣ = δᵣ a_W − δ_W aᵣ                       r = X,Y
    Kᵣ = δᵣ c − (Z−I)aᵣ                        r = X,Y,W
    H = (1/p) Σ_{j=0}^{p−1} Zʲ c.

Let R collect F_X,F_Y,K_X,K_Y,K_W,H in that order. The word c alone changes by (Z−I)f under a → a + Df. Consequently RD = 0, including the telescoping H term. The mean in H uses a loop of length 4p. Nothing implies a range bound independent of p.

Choose mesh h and a common positive rate Nᵢ, with Mᵢ = (Nᵢ + Nᵢ₊₁)/2. All three momentum components use N at their anchor. The six loop weights at base i are

    Uᵢ = diag(Mᵢ, Nᵢ, Nᵢ₊₁, Nᵢ, Nᵢ, Mᵢ).

This placement is an explicit choice. Define L = R* U R / h². Up to a common cell-volume factor in both energy and symplectic form,

    ℋ = (⟨e,N e⟩ + ⟨a,L a⟩)/2,
    ȧ = N e,                 ė = −L a.

The conserved Gauss constraint is D*e = 0. For varying N it is essential to distinguish e from ȧ. In particular D*ȧ need not vanish. Conservation follows from D*L = 0. The continuous Hamiltonian is conserved for time-independent N by cancellation of the two terms in its derivative. Both gauge and Gauss identities also hold with prescribed time-dependent rates. The probe Hamiltonian alone then exchanges energy with the background.

## Exact reduction, including the fourth-order placement

Take a = (0,uᵢ,vᵢ), e = (0,rᵢ,sᵢ), independent of j,w,z. Write δ for the line forward difference. Forward and adjoint shifts in Y,W,Z all act as identity on these profiles. The weights preserve this subspace. Thus the full adjoint action on such loop data produces zero X component, and both the kick and the drift stay in the stated subspace. On it F_X = δv, F_Y = 0, H = c = δu, K_X = δ²u and K_Y = K_W = 0. The Gauss law holds identically.

The forward second difference δ²uᵢ is centered at i+1. Write Dₕuᵢ = (uᵢ₊₁−uᵢ)/h and Δₕuᵢ = (uᵢ₋₁−2uᵢ+uᵢ₊₁)/h². Shifting the K_X sum by one index and dividing out the transverse multiplicity leaves the line energy, with the conventional line volume h,

    (h/2) Σᵢ [ Nᵢ(rᵢ²+sᵢ²) + Mᵢ((Dₕuᵢ)²+(Dₕvᵢ)²) + h² Nᵢ(Δₕuᵢ)² ].

This is the integrated model's Y and W probe energy at any prescribed lapse. The identity also holds step by step if both integrators evaluate the same rate at each substep. Choosing Nᵢ for K_X instead puts Nᵢ₋₁ on the centered curvature, which changes the measured Y force by 0.01205465 in the trial. This shift would be invisible at constant N.

Both factors of p cancel in the normalized mean of the repeated word and in the per-copy equations, respectively. More explicitly, at fixed i,j,w, the p equal H rows contribute p Mᵢ |Σ_z c_z/p|². The code replaces them by one row Σ_z c_z with weight Mᵢ/p. This is exact even on nonneutral data. On neutral data H = c and the remaining factor p multiplies both energy and symplectic form. Changing the normalization of H could invalidate period independence.

## Checks and numerical energy

Run `python3 run.py` to generate `results.json` with the standard library. It assembles real-space path incidences, applies their weighted adjoints, and evolves all link components. The independent line implementation uses a centered five-point stencil. The rate is Nᵢ = 1−sech²((i−24)h/6)/4 at h = 1/2, sampled periodically. An integer vertex perturbation tested on every stored loop row gave exactly zero circulation for each period.

Velocity Verlet uses a half kick −τLa/2, a drift τNe, and a second half kick at the new a. Besides Gauss, it preserves in exact arithmetic

    ℋ_τ = ℋ − (τ²/8) ⟨La,N La⟩.

Indeed, transforming to position N^(−1/2)a and momentum N^(1/2)e diagonalizes the dynamics after an orthogonal change to eigenvectors of N^(1/2)L N^(1/2). Each eigenvalue λ gives a Verlet map preserving momentum squared plus λ(1−τ²λ/4) times position squared by direct substitution.

For N ≤ 1 the eigenvalues obey λ ≤ 124/h². To bound L, project a orthogonally onto ker D* without changing Ra. There the cross term in ‖Dc−(Z−I)a‖² vanishes by centrality. Since ‖c‖² ≤ 8‖a‖² and ‖D‖² ≤ 12, the K contribution is at most 100‖a‖². The two F terms together are bounded by 16‖a‖² and H by 8‖a‖². This gives τ²λ < 4 even at τ = h/6 for a static lapse. The tested full random data use smaller steps to assess ordinary energy drift.

| Central period | Independent links | Worst full Gauss residual | Energy drift at h/12 | Energy drift at h/24 | Maximum neutral mismatch |
|---:|---:|---:|---:|---:|---:|
|2|3,456|1.16 × 10⁻¹⁴ at coarse step, 1.34 × 10⁻¹⁴ at fine step|3.7861%|0.9572%|8.39 × 10⁻¹⁵|
|3|5,184|1.27 × 10⁻¹⁴ at coarse step, 1.29 × 10⁻¹⁴ at fine step|3.8613%|0.9746%|9.33 × 10⁻¹⁵|

The full trials used random a and adjoint-generated divergence-free e, with equal duration 0.5 at both steps. Energy drift is the maximum absolute relative change of the original Hamiltonian. Maximum relative drift of the modified energy over all trials was below 4.45 × 10⁻¹⁶. In the neutral trials, distinct Gaussian profiles and nonzero sinusoidal momenta excited both components simultaneously over 24 steps of h/12. The mismatch includes positions, momenta and forces at every link and sampled time. The two central periods' neutral positions and momenta differed by at most 4.86 × 10⁻¹⁶. All errors are numerical diagnostics. The algebra establishes the reduction independently of the selected profiles.

This verifies the transverse reduction in a static full-link computation. It does not test nonlinear backreaction, charged sectors as physical matter, or whether the arithmetic structure is necessary for light.

## Graphs shared with the event-order test

The longer 48×6×2 tests above lie outside the order decoder's size restrictions. A second set of short computations uses every exact spatial graph size in the [order experiment](../order/report.md) and an additional compatible period 12. These are canonical shifts of the same graphs. They do not run the decoder again or derive rates and loop energies from order. The one-step spatial propagation of a loop action can cover more graph edges than the unit adjacency used to define the event data. A shared spatial graph does not identify their microscopic clocks.

For each row we used two full random steps at h/12 and four at h/24, then a separate three-step neutral run at h/12. The Gaussian centers scale to indices Lₓ/3 and round(29Lₓ/48). The lapse is recentered at Lₓ/2. The table gives the largest Gauss discrepancy over both random runs, the peak divergence of the potential velocity at the coarser step and the largest component mismatch in the transverse reduction.

| Base | p | Independent links | max abs D*e | max abs D*(Ne) | Neutral error |
|---|---:|---:|---:|---:|---:|
|10×15×10|5|22,500|4.33 × 10⁻¹⁵|0.11571|8.89 × 10⁻¹⁶|
|9×9×9|9|19,683|4.45 × 10⁻¹⁵|0.13336|8.89 × 10⁻¹⁶|
|11×11×11|11|43,923|4.67 × 10⁻¹⁵|0.14104|2.00 × 10⁻¹⁵|
|12×12×12|6|31,104|5.11 × 10⁻¹⁵|0.15130|8.89 × 10⁻¹⁶|
|12×12×12|12|62,208|5.11 × 10⁻¹⁵|0.13983|8.89 × 10⁻¹⁶|

Gauss constrains the canonical electric momentum e. In terms of the measured potential velocity it reads D*(N⁻¹ȧ) = 0. The sizeable D*(Ne) values explicitly falsify an unweighted divergence condition on the velocity for these full initial data. Modified energy relative drift stayed below 4.45 × 10⁻¹⁶. At fixed 12³ base, the extracted neutral profiles for periods 6 and 12 coincided at all four recorded times to machine precision. Period 10 would not divide the length 15 of the rectangular base.
