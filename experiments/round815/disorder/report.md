# R815 · Can an unbiased primitive walk replace the balanced tour?

**Yes in a separated-scale limit. At 125 layers the clock average is already close, while the individual branches still split by several percent.** At the actual axial spacing h=.02 the largest speed discrepancy from the neutral branch is .283% for the deliberately balanced tour. For eight independent, closed, primitive walks of the same length it ranges from 2.55% to 3.69%. In the limit of very fine layering, 1,014 of 1,024 unrestricted 2,000-layer walks put every mass branch within 1% of the neutral speed. At 125 layers none do, even though every projected W clock estimate passes a .003 rate test.

[Protocol](protocol.md). [R718](../../round718/mixing/report.md) already establishes the asymptotic equality of the label stiffnesses and measures their spread. [R734](../../round734/local/report.md) supplies an autonomous rotor with exact balance. [R725](../../round725/isotropic/report.md) and [R737](../../round737/static/report.md) concern 3D spatial disorder. This test applies [R786](../../round786/speeds/report.md)'s actual launch covariance and mass decomposition to finite primitive walks, including independent checks at finite spatial period. It measures a linearized spectrum. No clock trajectory or acceleration measurement enters.

## Material rule and observables

Use the group H₅ on 125 labels, the four-generator internal mass operator M=L_graph/8 and the R718 stiffness list with 25 copies each of .45², .65², .9², 1.1² and 1.45² in its archived permutation. [ensemble.py](ensemble.py) verifies the correspondence to the production bond rows for the R769 tour, R770 rotor and R771 repeated XY word. The balanced harmonic speed is c=.71276819.

At bond j on an axial chain use b(pⱼg) for label g. The offset starts uniformly on H₅ and takes independent left steps chosen uniformly from X, X⁻¹, Y and Y⁻¹. This writes a static environment. It reassigns coefficients and compares the same label on adjacent sites. Actual transport of fields across links changes the problem. The walk, its probability law, the diagonal elastic energy, unit inertia, and a hierarchy of spatial scales are assumptions. The arithmetic fixes allowed hops once the primitive generators are given. It does not force random hopping or supply a physical length unit.

For each open segment of L bonds define the exact series coefficients d_g=1/meanⱼ[1/b(pⱼg)]. Treat these as the homogenized local coefficients by taking h to zero at fixed L. The segment may be repeated for this calculation. Its seam need not be primitive, so closed walks are checked separately below. For axial wave number k the limiting squared-frequency matrix is M+k² diag(d). If V spans any degenerate mass eigenspace μ, the eigenvalues λ of Vᵀdiag(d)V give ω²=μ+λk²+O(k⁴). The comparison speeds are √λ. For a massive branch the group velocity at k=0 vanishes. The neutral speed s₀=√mean_g d_g is the slope of its gapless dispersion.

The W fundamental has .9980 of the oscillatory kinetic weight in the 14-dimensional block μ=.1727457514. Normalize its projected covariance to trace one and call the diagonal in the λ eigenbasis w. We compare

    coherent speed s_W = √Σ wᵢ λᵢ
    independent-branch estimate = (Σ wᵢ/λᵢ)^(−1/2)
    W spread = √Σ wᵢ (√λᵢ−s_W)² / s₀
    all-branch maximum = max over 125 branches |√λ/s₀−1|.

The rate proxy compares √(1−v²/s²) at v=.5c between the W estimate and the neutral speed. This imports a kinematic clock law for a sensitivity test. It does not verify that law or any nonlinear detector behavior.

## How many layers?

The table reports independent histories within each row. Lengths are nested prefixes of the same 1,024 histories. The W columns and the maximum discrepancy are percentages. The all-branch and all-label counts use a 1% relative tolerance against each history's own neutral speed. The all-label test instead uses √d_g, the speeds before mass projection.

| Bonds | Median W spread | 95th percentile W spread | Median worst branch | 95th percentile worst branch | All branches pass | All labels pass |
|---:|---:|---:|---:|---:|---:|---:|
|125|1.556|2.104|2.980|3.765|0|0|
|250|1.103|1.491|2.120|2.661|0|0|
|500|.780|1.086|1.495|1.892|1|0|
|1,000|.546|.739|1.058|1.309|352|0|
|2,000|.385|.531|.752|.912|1,014|0|
|4,000|.274|.368|.528|.654|1,024|0|
|8,000|.193|.256|.373|.465|1,024|0|
|16,000|.137|.186|.264|.327|1,024|136|
|32,768|.097|.128|.184|.229|1,024|890|

At 125 bonds the 95th percentile coherent rate error is .000702 and the independent-branch value is .000773. Both estimates pass .003 in all 1,024 histories. Even repeated XY passes at .000965 and .002116 despite a 4.67% W spread and a 15.31% worst mass discrepancy in this limit. Both balanced schedules have zero splitting as h→0. Agreement of a single fitted clock with the neutral cone is weak evidence for universality.

Four new seeds of 256 histories each give 0, 0, 338, 1,014 and 1,024 all-branch successes at L=125,250,1000,2000,4000. At L=125 their median W spreads range over 1.510–1.591%. At 2,000 the empirical success rate is .990 with binomial sampling error about .003 per pooled 1,024. Material choice and the assumed scale limit are separate uncertainties. Primary outputs (`ensemble.txt`) and replication (`replicate.txt`).

## Why the clock average hides splitting

Write f(p,g)=c²/b(pg)−1, x_g=meanⱼ f(pⱼ,g). The spatial average over labels of x is **exactly zero** on every realization because every bond sees a permutation. Expanding d_g=c²/(1+x_g) gives s₀/c−1=mean_g x_g²/2+O(‖x‖³). The bias is positive even without expanding, by convexity. A projected carrier can retain a first-order error because its diagonal weights need not be uniform.

For the symmetric transition matrix P of the left walk put C_L=L E[xxᵀ]. With N=125 and f arranged as a matrix,

    C_L = fᵀ [ I + 2 Σ_{j=1}^{L−1}(1−j/L) P^j ] f / N.

This is exact by stationarity. The constant eigenvector drops out. Each other eigenvalue p contributes (1+p)/(1−p)−2p(1−pᴸ)/[L(1−p)²], which gives the limiting C. Let H be the unit-trace W covariance in the mass block, F=VHVᵀ, R=VVᵀ, q=diag(F). The leading relative coherent speed difference is −qᵀx/2. The squared within-block spread to leading order is [tr(F diag(x) R diag(x))−(qᵀx)²]/4. Consequently

    L E[s₀/c−1] → tr(C)/(2N) = .625791
    √(L E[(s_W/s₀−1)²]) → √(qᵀCq)/2 = .0142335
    √(L E[W spread²]) → √⟨C, F⊙R−qqᵀ⟩/2 = .178781.

Here ⊙ is entrywise multiplication and the brackets are the matrix entrywise inner product. Fixed positive stiffness bounds and exponentially mixing finite-state increments control the remainder moments. In the 32,768-bond sample the three scaled measurements are .627553, .013805 and .179820. Projection suppresses the typical first-order signal by a factor of about 12.6 relative to the underlying W spread. Verification (`verify.txt`).

## Finite periods and closed paths

To maintain primitive steps through the seam, [bridge.py](bridge.py) samples the original walk conditional on returning at step L. Each allowed neighbor is weighted by the probability of reaching the initial offset in the remaining steps. These draws are independent between paths. Conditioning couples steps on each path. There is no occupancy constraint. The table uses 32 paths per length and the same length-125 paths at both spacings.

At fixed h, use the R786 Bloch second-order correction for μ and neutral mass zero. Minimize the axial corrector with potential h²(M−μI) on spatially mean-zero fields. The spatial gap is at least min(b)[2 sin(π/L)/h]². It exceeds μ for every W test and exceeds the largest mass .90451 at L=125, h=.02. This verifies the constrained positivity needed for the curvature calculation.

| L | h | Balanced control | Control W spread | Random median W spread | Random 95th percentile | Median worst W branch |
|---:|---:|---|---:|---:|---:|---:|
|125|.02|Tour|.0236%|1.615%|1.975%|2.796%|
|125|.04|Tour|.0637%|1.605%|1.966%|2.792%|
|250|.02|Rotor|.0295%|1.152%|1.453%|2.030%|

All 125 curvatures (`branch.txt`) at L=125, h=.02 give speeds .711603–.713643 for the tour and neutral .713625. The first eight random bridges give a median worst discrepancy of 3.072% versus .2834% on the tour. At fixed h=.02 and L=2,000 the physical cell would span 40 units and the above spatial gap guarantee is lost. The open-walk success fractions cannot be extrapolated to such a material at fixed resolution. Finite-period output (`bridge.txt`).

## Finite-frequency consequence and limits

As a sensitivity test set k=.407/(√3 c), the W launch wave number at nominal .5c, and compute the squared return amplitude |tr[F exp(i160√(M+k²diag(d)))]|². This uses the full linear positive-frequency propagator in the homogenized medium. It quantifies loss of overlap with the initial polarization over 160 time units and does not measure energy loss, spatial localization or an interacting clock. The first 256 histories give median overlap .9157, .9563, .9948 and .99966 at 125, 250, 2,000 and 32,768 layers. Using only the mass curvature block gives .9178, .9578, .9949 and .99968. The exact value for repeated XY is .4511 and the balanced limits are one. The full matrix therefore confirms that a small nominal rate error can coexist with appreciable dephasing.

The conclusion concerns static axial disorder with sufficient mixing inside a signal scale. No proof here forces the choice of a quenched primitive walk, gives a common speed at all frequencies, or predicts nonlinear clock retention. A direct follow-up could compare equal-length random and balanced materials using identical localized launches at fixed h, with the neutral pulse, polarization loss and motion measured separately.

Replay `sh replay.sh` from this directory. The CPU scripts reuse the local R718 group enumeration, R786 launch projection and production stiffness tables. Per-history samples and bridge paths are retained alongside the scripts.
