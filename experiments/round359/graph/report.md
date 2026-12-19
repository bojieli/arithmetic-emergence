# R359. Does concentration of a random wave select three dimensions?

**No unique preference for three dimensions emerged.** At side 20 a common low-frequency filter made the three-dimensional ensemble exhibit the largest mean spatial entropy decrease and spectral entropy increase among D=2,3,4. Matching initial kinetic energy per unit charge changed the ordering. Both changes then became substantially larger in four dimensions. The ordering also depends on box size and which measure of concentration is used.

## Rules held fixed and quantities that change with dimension

Use two short unitary shifts X,Y with XY=e^(±2πi/5)YX in magnetic harmonic r=1, and D−2 commuting shifts. The sign convention fixes the direction of the area counter. With Tᵢ=2−Uᵢ⁵−(Uᵢ†)⁵, P(T)=T+T²/12+T³/90 and the R344 seven-coefficient Laurent interpolant f of the fifth root, set

    Y = (3/D) Σᵢ [(1+κ) P(Tᵢ) + κ(2−Uᵢ f(Uᵢ⁵)†−f(Uᵢ⁵)Uᵢ†)].
    λ = Y−bₜY²+(2bₜ²−cₜ)Y³−.00004Y⁴.

The values are κ=.20890894205034952 and the matched bₜ,cₜ of R316. The multiplier 3/D fixes the sum of link coefficients, as in R346. The R344 upper bound on Y is unchanged because the same bound per axis enters a sum of total weight three. The free spectral operator Θ uses the positive four-tick angle θ=arccos z(λ). Different D change mode counts, the low-frequency density of states, per-axis wave speed and the proportion of twisted directions. Nothing in this calculation generates D. We set it and compare the resulting dynamics.

Use R357's complex field and saturating interaction,

    Q=Σρ,   K=⟨ψ,Θψ⟩,   U=−4g Σ [ρ−4 log(1+ρ/4)],   ρ=|ψ|²,
    E=K+U,      iψ̇=Θψ−gρψ/(1+ρ/4).

Two local half phases around a free positive-branch propagation preserve Q. We monitor E as a continuous-generator accuracy test. This equation includes an attractive interaction for g=.5. Its positive-branch propagation is spatially nonlocal. No interaction strength or observer is inferred from dimensionality.

## Experiment

Start with four independent circular Gaussian site draws per dimension and size. Reuse each draw within its size and dimension, normalizing Q=N=L^D. Two focusing groups use amplitude multiplier exp[−β(1−cos θ)] in a fixed free eigenbasis. The first uses β=2 for every draw. The second sets β by bisection so K/Q=1.20 at launch. The latter matches a scalar moment. It does not equalize every spectral occupation or the initial total energy. Include the unfiltered sphere with g=.5, the β=2 ensemble with g=−.5 and one β=2 linear draw per configuration. Use four substeps per four-tick time unit and repeat the two principal focusing groups at eight substeps. End time is 160 and the late averages cover 80 to 160 inclusive at intervals of eight.

Compare L=10 in D=2 through 5 and L=20 in D=2 through 4. A follow-up adds L=30 in D=2 through 4 for the two focusing groups at eight substeps. Q grows with system size. A peak in a larger array has many more competitors. We report Shannon entropies in site and free-mode occupations, natural logs and unit-normalized shares. Negative site change indicates spatial concentration, positive mode change spectral spreading. The joint threshold is a decrease and an increase respectively of more than .05 nats per draw. The normalized inverse participation N Σ (ρ/Q)² emphasizes intense sites. The charge share on sites at density ≥10 tests a fixed multiple of the mean.

## Side 20 and the effect of preparation

For the same exponent β=2, mean launch K/Q in D=2,3,4 was .795, 1.140, 1.534. At eight substeps the mean endpoint changes (site, mode) were (−.241,+.126), (−.635,+.698), (−.548,+.459). D=3 had the largest changes. Charge shares on sites of density at least ten were 3.26%, 27.71%, 20.80%. Yet the scaled inverse participation was 3.12, 7.26, 8.02, highest in four dimensions. A larger peak-weighted second moment need not mean a greater change in Shannon entropy.

For matched K/Q the mean exponents were 1.316, 1.909 and 2.527. Initial E/Q was .8475, .8488 and .8526. The mean changes became (−.166,+.072), (−.547,+.545), (−.952,+1.267). D=4 now had the largest changes. Charge shares above threshold were 0%, 22.72%, 35.64%, and scaled inverse participation 2.73, 6.10, 13.18. D=3 and D=4 each passed both thresholds in all four draws under both preparations. For D=2 three of four passed under β=2 and two under matching. The D=2 matched mean mode change was −.0076 at four substeps and +.0715 at eight. This small signal is unresolved. The D=3 versus D=4 reversal between preparations is also present at four substeps and in late averages.

## Small boxes and controls

At L=10 the fifth hops see only two possible positions per axis within one residue class. D=5 passed the joint criterion in four of four draws under both preparations at eight substeps. Changes were (−.220,+.216) for β=2 and (−.182,+.128) at matched K/Q. D=3 matched changes in that box were only (−.126,+.027). These observations forbid an inference of three-dimensional uniqueness from this small box. No large-box D=5 claim follows.

Across the original sizes none of 28 filtered defocusing runs or seven linear controls passed. One of 28 unfiltered focusing runs passed, in the smallest 100-site case. The sphere ensemble is invariant under both unitary propagation and independent power-dependent phases. Individual finite draws can fluctuate. The free modal entropy remained constant to the diagnostic precision.

## Larger boxes

At L=30 all four draws passed in D=2,3,4 using both original focusing preparations. With a common filter the mean changes were (−.811,+.774), (−.875,+.847), (−.860,+.844) respectively. The D=3 and D=4 means are close. The modal change difference is .003 nats, far below the sample standard deviations .044 and .019. The high-density charge shares were 31.7%, 31.7% and 28.6%.

Matching K/Q instead gave changes (−.743,+.554), (−1.206,+1.445), (−1.622,+2.418), again larger in D=4. The corresponding high-density shares were 31.0%, 42.4%, 50.8%. The late averages preserve this ordering with 27.5%, 40.8% and 51.2%. In D=4 the endpoint kinetic gain per unit charge was .59253 and interaction change −.59272. The motion therefore redistributes energy between kinetic and interaction terms. A frequency entropy increase alone does not imply loss of charge or an irreversible physical process.

At matched K/Q the mean initial effective mode fractions exp(Hmode)/N were .1291, .0456, .0169. At the end they were .2248, .1937, .1897. The largest increase in spectral entropy coincides with the smallest initial fraction. Using the same kinetic energy leaves the D=4 launches with more room for an increase in this statistic. The mean initial effective site fractions were much closer, .665, .655 and .655.

## Matching initial effective mode fraction instead

A final follow-up set exp(Hmode)/N=.10 for each draw, using the same functional form of spectral weighting. This is an entropy-based effective fraction. Every random mode retains some occupation. It is specific to the fixed eigenbasis and has no direct thermodynamic interpretation.

At L=20 the mean changes in D=2,3,4 were (−.227,+.156), (−.400,+.331), (−.562,+.495). At L=30 they were (−.792,+.672), (−.874,+.836), (−.972,+1.029). D=4 still showed the largest changes. At L=30 all twelve trials passed. The high-density shares there were much closer at 31.3%, 31.1%, 32.0%. This control shifts the imbalance elsewhere. Its mean K/Q at launch was 1.109, 1.411, 1.588. None of the three preparations makes every physical and statistical property of the initial fields identical.

## Validation and limits

All results use cloudml CPUs. The 223 trajectories, including repeats and controls, contributed 4,683 diagnostic snapshots. These are not independent observations. Each box used four independent fields and the filter changes are paired. The maximum sampled drift in E/Q at eight substeps was .000345 or less, and the maximum error in Q/N across the complete data was below 10⁻¹² at the saved precision. The argument concerns the sampled windows. Time-step differences in endpoint amplitudes, peak locations and even some ensemble means are material.

verify.cpp independently applies the primitive shifts and counter phase at 100 randomly selected sites for each of ten size/dimension combinations. The resulting Y operator action differed from the spectral reconstruction by at most 2.06×10⁻¹³. The largest pointwise difference between a free step applied as a block matrix and one using projections was 2.70×10⁻¹⁵ or less. One complete seed of the quarter-step group on side 10 was recompiled and repeated in all four dimensions with byte-identical data.

The evidence goes against a criterion in which concentration and spectral spreading alone single out three large dimensions. Box size, initial spectral weighting and the chosen concentration statistic each matter. D=5 remains sparsely sampled in space. Localization of individual matter, binding and the cause of the dimensionality of a physical universe are different questions.

Run ./replay.sh to stage the simulation in a fresh temporary directory on cloudml and verify file hashes there. It uses up to eight single-thread CPU workers and no GPU. Python with NumPy and clang++ are required remotely. The fixed draws and floating point output are environment-dependent. columns.md defines the output schema. Protocols record the original test and the two follow-ups separately.
