# R816 — When does field energy favor a balanced bond arrangement?

**An imposed common axial gradient can select balance.** Among all closed primitive words of period 125, every global minimizer of the relaxed small-gradient energy has exactly one visit per internal offset for hρ≤.00018. The proof uses the actual R718 coefficient list. This sufficient bound is much smaller than the spacings used for the moving clocks.

At hρ=.04 all 294 short edits of the original tour tested here raise the energy. A more extensive rearrangement that misses three offsets beats that same tour. A common gradient, a particular clock and a thermal ensemble also give different answers. The vacuum alone pays exactly zero on every arrangement. Thus the coupling can favor balance in a specified state, but it supplies neither an unconditional ground-state selection nor a rule for evolving geometry.

## Relation to previous tests

[R718](../../round718/mixing/report.md) established equal transport from prescribed uniform visits. [R734](../../round734/local/report.md) generated those visits with extra rotor memory. [R768](../../round768/energy/report.md) isolated the cost of launching an unrelaxed profile. [R777](../../round777/null/report.md), [R780](../../round780/bound/report.md) and [R786](../../round786/speeds/report.md) studied propagation for fixed assignments. Here the varied object is the assignment itself. The analysis asks what an energy-minimizing mechanism would select if it could rearrange the medium. It does not add a walker, heat bath or geometry update to the original equations.

Retain the 125 H₅ labels, W uniform, with M the four-hop Laplacian divided by eight. The potential is ⟨X²,M X²⟩/8. Each axial bond j uses dⱼg=b(pⱼg) with pⱼ₊₁ a primitive left step from pⱼ. The 125 speeds √b comprise 25 repetitions of .45, .65, .90, 1.10 and 1.45 shuffled with seed 718. [experiment.py](experiment.py) checks that the R718 construction equals the archived R741/boost coefficient and neighbor tables exactly. Every arrangement has the same per-bond histogram, hence common raw stiffness .9495. Uniform X or identical unrelaxed slopes across labels leave the arrangement energetically invisible.

## Selection theorem under common strain

Impose a common small axial slope. Let the fast field corrections equilibrate within the cell about X=ρ. The coefficient of half the squared slope, in the long-wave limit before varying the microscopic spacing, is

    K(t)= min_χ mean [ dⱼg(1+Dχⱼg)² + t χⱼg (Mχⱼ)g ],   t=(hρ)².

D is the periodic forward difference in layer units. This is the static cell problem behind the R777 acoustic curvature. Setting every label's mean corrector to zero removes only a nonnegative graph term. At t=0 the minimizing slopes are proportional to local compliance. Define R_pg=1/b(pg), occupation fractions π_p, r_g=Σ_p π_p R_pg, and u=mean_g r_g=1.9683547899. The mean u is fixed by the coefficient list. Write c*=1/√u=.7127681898. Then

    K(t) ≥ K(0) = mean_g 1/r_g,
    K(0)−c*² = mean_g (r_g−u)²/(u² r_g) ≥ 0.

Uniform occupation achieves equality at t=0. It is necessary even for this particular list. [limits.py](limits.py) uses the exact decimal speeds, clears denominators by D₀=lcm of their squared integer numerators in twentieths, and verifies all leading principal minors of 400(D₀R)ᵀ(D₀R)−(29D₀)²I are positive by integer fraction-free elimination. Thus σ_min(R)>1.45. An independent elimination modulo 10007 checks full rank. The identity u1=Rᵀ1/125 now forces uniform π for equality.

For L=125 layers and N=125 labels, any imbalance has ‖π−1/N‖²≥2/L². Therefore its excess above c*² is at least

    2(1.45)² / (L² N max(R) u²) > 1.12526×10⁻⁷.

In contrast the admissible balanced R718 tour evaluated at its zero-spacing corrector has K(t)≤c*²+3.443281 t. The graph coefficient is also checked as a rational number. At hρ=.00018 the latter excess is smaller than the imbalance gap. This proves the opening claim for this list and period, with arbitrary primitive words. The bound does not select one tour, and the quantization gap shrinks with increasing period.

Even outside this sufficient regime any arrangement beating the tour has RMS departure of its *homogenized label speeds* from c* at most √(K_tour(t)−c*²). Indeed (1/√r−1/√u)²≤(r−u)²/(u²r). The bounds are .00371 at hρ=.002, .03497 at .02 and .06217 at .04. These are bounds on label speeds in the homogenized problem, not a computation of the finite-spacing massive spectrum.

## Local changes at the experimental spacings

Preserve the period and the total count of each primitive move. Replace a contiguous segment by a permutation of its letters with the same group endpoint. Count segments with different first and last letters from the originals, avoiding redundant extensions. Lowercase denotes the inverse of the corresponding uppercase generator. No such change exists with span two or three. The ten span-four edits reduce to two by cyclic translation of the repeated 25-step word. Cyclic rotation preserves the relaxed common-strain energy because resetting the starting group element also permutes all labels by a common left translation. After the shortest edits raised the energy, I extended the search through seven steps.

| Span | Distinct edited cycles | ΔK minimum at .02 | At .04 | At .08 | Lower at .08 |
|---:|---:|---:|---:|---:|---:|
| 4 | 2 | .00013203 | .00016353 | .00025753 | 0 |
| 5 | 14 | .00011156 | .00002866 | −.00005859 | 4 |
| 6 | 52 | .00009777 | .00004792 | −.00004702 | 3 |
| 7 | 226 | .00008296 | .00005304 | .00001813 | 0 |

Every edit loses balance. None lowers K at .02 or .04. The span-five substitution yxYYX → xYYXy at zero-based position 21 crosses the reference at hρ≈.04895983. The competition comes from the graph cost of different label correctors. Changing the order changes this cost independently of occupation.

For a second control, enumerate the four Hamiltonian quotient cycles with the same letter counts as the 25-step R718 word and nonzero central displacement. Repeat each five times. All are balanced. At .04 the best changes K by −.00031120. Starting with that cycle, XXXXYXXXXYXXXXYYxyxxxYXXY, and changing Yxyx → xYxy at index 15 in just one repetition gives 122 occupied offsets and ΔK=−.00009059 relative to R718. This control remains worse than its own balanced parent. The sign reversal rules out a complete ordering of arrangements by balance. It does not decide whether the global minimum at .04 is balanced.

Extended results (`extended.tsv`) use conjugate gradients preconditioned by the exact uncoupled periodic chain inverse. The squared residual divided by 4 min(d) sin²(π/L) bounds the variational excess on the spatial mean-zero space, by the discrete Poincaré inequality. These residual estimates are below 10⁻¹⁸ and exclude floating-point rounding from their scope. See short edits (`edits.tsv`), cycle enumeration (`cycles.txt`) and alternative tour (`other.txt`).

## Actual clock profiles can reverse the preference

To test a different imposed field, retain the [R494](../../round494/moving/report.md) weak, mixed and pure tabulated profiles through radius 400. Average the squared radial slope of each label over the supplied periodic phase. In the stored Fourier convention the weight is proportional to the radial integral of r²[B₀²+2Σ|B_m|²], using the tabulated derivatives. For a spherical profile the axial fraction is common to all labels. Normalize the weights w_g to sum one. In the h→0 relaxed problem this field's axial cost coefficient is Σ_g w_g/r_g. The unaltered internal potential and slow kinetic terms cancel between materials. These are imposed profiles, without re-solving their survival or motion in the new medium.

For the R718 change YXXY → XYYX at position 14, translate each profile through all 125 left group elements while holding the edited medium fixed. These are deterministic orientations, including repeated central phase averages.

| Profile | Smallest Δ coefficient | Largest | Translations favoring the edit |
|---|---:|---:|---:|
| Weak | −.00005737 | .00030047 | 5 |
| Mixed | −.00006163 | .00030832 | 5 |
| Pure | −.00005214 | .00028463 | 25 |

The translation average always recovers the positive neutral difference .00012198 by transitivity. A uniformly sampled population can therefore favor balance even when a particular clock lowers its gradient energy by breaking it. Profiles (`profiles.txt`) also report the other span-four word, which raises all three coefficients in all orientations.

## Zero-strain fluctuations favor different arrangements

As a separate statistical control, consider the classical quadratic field fluctuations around a fixed positive vacuum in a periodic one-dimensional cell. Fix the common mean. For t>0 the Hessian in layer units is H=DᵀdD+tM with only the uniform zero mode. At equal temperature and cell size the arrangement-dependent Gaussian free energy divided by temperature is ½ log pdet H. Neither this ensemble nor the temperature is supplied by the original deterministic equations. No transverse modes, anharmonic corrections or entropy of the arrangements themselves enter.

The spatial constants form an invariant subspace tM independent of the arrangement. Removing this subspace makes the **difference** of log determinants continuous down to t=0. For each label a weighted cycle has nonzero eigenvalue product L(∏ⱼ dⱼg)(Σⱼ 1/dⱼg), by summing its spanning trees. The product across labels cancels all arrangement-independent factors. Hence

    ΔF/T → ½ Σ_g log(r_g/u) ≤ 0

relative to a balanced cycle. The strict sign for any imbalance follows from concavity and the same invertibility certificate. This favors the opposite ordering from the relaxed fixed slope.

| Change from R718 | Limit | hρ=.02 | .04 | .08 |
|---|---:|---:|---:|---:|
| Span four at 14 | −.00750 | −.00983 | −.01871 | −.04906 |
| Span four at 20 | −.00886 | −.01355 | −.02540 | −.05404 |
| Span five at 21 above | −.01009 | −.00458 | .00557 | .02174 |
| X repeated 125 times | −3.86679 | −3.82565 | −4.22468 | −5.63685 |

Finite values (`long.txt`) use block Cholesky elimination of the cyclic chain after adding one diagonal pin. This computes pdet H/(LN) because the normalized constant kernel does not depend on the material. Reversal and 37-layer shifts agree within 5×10⁻¹² at .04. The repeated-X control uses different move counts and is included to show scale. Only the free-energy difference, not thermal mean energy itself, distinguishes quadratic systems with identical numbers of modes.

## What would still have to evolve

The actual energy has no kinetic term or transition rule for pⱼ. Even the positive fixed-strain result assumes a persistent load, availability of low-energy field correctors and an arrangement allowed to vary. In an unloaded vacuum every admissible word is degenerate. The mechanism is strongest as a conditional energy principle for a driven or uniformly sampled field. Establishing self-selection would require observing both the load and a lawful change of offsets without prescribing the desired visits.

Run sh replay.sh in this folder with the local R408 Python environment. No cloud runs or project status files are involved.
