# R921 · Which rotor phase errors preserve a common speed?

**Three-dimensional isotropy can survive while label equality fails.** For domains containing many R734 rotor periods, shared phase changes leave the local tensor unchanged. Allowing each axis to advance by zero or one rotor step still gives identical tensors across labels. Expanding the allowed relative span from one to two steps admits a strict counterexample. Even at identical single-axis marginal statistics and cubic orientation symmetry, two isotropic label speeds then differ by at least .231%.

For independent uniform phases on all three axes, an exhaustive calculation places **every** limiting speed in .8885685–.8890410. The possible split is less than .0532%. These bounds alone do not prove exact equality. The original .8784655 from [R913](../../round913/cubic/report.md) is specific to its spatial arrangement.

[Protocol](protocol.md). The phase triples were identified by exploratory bounds before the rational checks. No clock dynamics or field evolution of the offsets was simulated.

## Regimes and assumptions

Keep the positive 250-step H₅ word q from [R734](../../round734/local/report.md), the actual R718 diagonal stiffness b, unit inertia and same-label spatial bonds. In a cubic patch use local reflected coordinates y. At a positive i bond its offset is

    q[y₁+y₂+y₃ + s + r_i] .

The starting vertex is the lower endpoint in the reflected coordinates. A reversed axis changes the site supplying the outgoing bond. Here s is a common phase, r the relative shifts. All indices are cyclic. Consecutive offsets along a line within the patch are primitive. Different directions at one vertex can have different offsets. No group transport acts on the field.

There are three distinct conclusions.

1. **Fixed macroscopic patches.** Hold a finite subdivision fixed as h decreases. Each patch tends to its own homogeneous tensor. Matching the orientations of R913 on each octant and changing s independently on any piecewise regular subdivision preserves the very same limiting coefficient, .8784655059–.8784655286 in speed. With other almost arbitrary orientations the limiting material can be anisotropic. Label equality persists for the phase rules identified below regardless of whether the orientations are cubic.
2. **Many large patches.** First take many rotor periods per patch. Then take many independently sampled patches inside the physical cell. The orientation of each patch is a uniform signed permutation of axes. The phase rule is independent of that orientation. The cubic tiling is stationary under patch translations and independent across patches. In the many-patch limit every label therefore has a deterministic isotropic coefficient. These conclusions use sequential limits. No uniform finite-size rate is assumed.
3. **Few steps per patch.** If width in lattice sites stays fixed as the number of patches grows, the local homogeneous tensor approximation is unavailable. Uniform orientation still gives isotropy in law when the bond midpoint convention respects the rotations. Independent uniform right translations of each patch suffice to restore label equality in law at any width. The tests below do not establish exact equality from rotor phase randomness alone in this regime.

The first limit follows using the periodic potential and flux cutoffs of R913 in each fixed patch. The second follows by the stationary variational argument of [R889](../../round889/plane/report.md) on the patch grid. In either case the spatially rescaled displacement correctors converge to their macroscopic counterparts by strict convexity and Poincaré. At fixed physical period 2.5 the constrained spatial gap exceeds the graph mass. The common macroscopic displacement can be subtracted in the R913 curvature estimate when the label tensors agree. When they differ but each label has reached an isotropic constant in the many-patch limit, the macroscopic correctors vanish separately, so the mass projections are those of the constant label list. All speeds below refer to long-wave curvature, with wave number sent to zero first.

## Local criterion and its sharpness

Write u_i(j)=b(q[j+r_i] a) for internal label a, w=1/Σ_i u_i, v=mean_j(w u). The local tensor in the reflected frame is

    C_a = diag(mean u) − mean(w u uᵀ) + v vᵀ / mean(w).

As in R913, diagonal layers permit one common correction increment of mean zero. Minimization at fixed gradient gives this formula. A cyclic change of origin s leaves all averages unchanged. Each axial histogram is fixed even when r varies. Thus H I ≤ C_a ≤ A I, with H=.5080384924 and A=.9495, by the constant-flux and constant-gradient trials.

If each r_i belongs to a common adjacent pair of rotor phases, u depends only on the ordered edge (q[j],q[j+1]). Every positive directed edge occurs exactly once. Right multiplying both endpoints by a preserves the edge set. This proves C_a independent of a for every such triple, including simultaneous slips on two axes. These slips can occur at positive patch density with no effect on label equality. They may change the common speed. The criterion is a span of one step. It does not include every combination of a forward and a backward slip relative to the same reference.

For a fixed triple in patches with all signed permutations equally likely, its effective isotropic stiffness κ_a obeys

    3 / tr(C_a⁻¹) ≤ κ_a ≤ tr(C_a)/3.

This follows by constant flux and gradient trials, since the orientation average of each tensor or inverse is scalar. It holds for any arrangement with the specified orientation fractions if its effective tensor is isotropic. More generally the same scalar bounds apply in all directions when the orientation averages are scalar. For mixtures average the traces before taking the reciprocal.

[Integer and rational checks](proof.py) give disjoint intervals even with a fresh uniform s in every patch. The randomized shifts and orientation permutations make each individual axis phase uniform in every row of the table.

| Relative phases | Slower label | Upper stiffness | Faster label | Lower stiffness | Minimum relative speed difference |
|---|---:|---:|---:|---:|---:|
|0,1,2|34|.787542|84|.791189|.2313%|
|0,2,4|28|.788352|110|.796242|.4992%|
|0,0,125|80|.783688|67|.787230|.2257%|

Full bounds (`proof.txt`). For example the (0,1,2) separation survives replacing a fraction .006065 of the ensemble by arbitrary other large-patch phase assignments whose spectra stay in [H,A], with orientation fractions preserved on the remaining population. Replace the upper bound U by (1−p)U+pA and the lower bound L by 1/[(1−p)/L+p/H]. The intervals still do not overlap. This calculation concerns contamination of a persistent split.

A label difference also forces a mass-branch difference. For x_a=κ_a−mean κ and a certified stiffness gap Δ between two labels, ‖x‖²≥Δ²/2. By [R881](../../round881/cone/report.md) the sum of squared Frobenius norms of the two rank-14 mass compressions is above .00216‖x‖². Some curvature then differs from neutral by at least Δ√(.00216/56). Dividing by A and converting from squared speed gives conservative minimum relative speed discrepancies of 11.9, 25.8 and 11.5 ppm respectively. The label gaps are larger than the guaranteed observable mass splittings.

## Independent phases and an exact symmetry control

With all r_i independent uniform on 250 positions, subtract one common phase. [all.cpp](all.cpp) enumerates all 62,500 relative choices, computes the two trace bounds for each of 125 labels and averages them. The extremal lower and upper stiffness bounds are .78955408 and .79039365. Their square roots give the narrow interval in the opening. Every compression speed also lies within it because the compressed squared speeds are convex combinations of these label coefficients. Output (`all.txt`), per-label values (`alllabels.txt`), sampled check and smaller alphabets (`shift.txt`). The exhaustive computation uses double precision. Differences in the Voigt averages across labels are only .0000852 and their intervals overlap. The independent uniform experiment therefore limits the possible split without resolving whether there is one.

One exact additional mechanism is a random H₅ frame within each patch. Right multiply every offset in that patch by the same independent uniform group element. For any internal relabeling the complete bond law is unchanged, including correlations within a patch. The independent patch law is ergodic, so the limiting tensor is the same across labels. This works even for patches too small to contain one recurrent period. It adds one independent group start per patch. Uniform shifts of a single rotor word do not imply that full joint invariance.

## Junctions and small patches

An independently populated patch boundary can violate primitive adjacency. A six-step bridge between any two offsets always exists. [seam.py](seam.py) enumerates powers of the signed generator adjacency matrix. At length five 3.2% of ordered pairs remain unreachable. At length six every entry lies between 7 and 232. Thus changing at most five consecutive offsets across each seam suffices if neighboring seam windows are disjoint. The corrected fraction is ≤5/m for patch width m. In the large-patch limit such changes stay confined to shrinking strips and the same cutoff proof applies. For a statistical symmetry control one may sample uniformly from the six-step bridges, with seam placement centered or symmetrically randomized so as to respect reversal and right multiplication. The junction rule is a new assumption.

[Finite patch experiment](patch.py) uses iid signed orientations and a random common displacement of a cube tiling. Assign each spatial bond by its midpoint and use reflected coordinates. Compare shared phases, independent zero-or-one steps, a permutation of (0,1,2), independent uniform phases and (0,1,2) with a uniform right translation. The primary finite samples permit seam violations. Scores (`score.txt`) show the fractions violating primitive adjacency decrease from .484 at width 2 to .060 at width 16. Widths 2,4,6,8,16 use sides 16,16,24,32,32 and 32,32,24,16,16 independent samples respectively. The table shows label 84 minus label 34 mean trace stiffness and one standard error across samples.

| Width | Shared | One step | (0,1,2) | Independent | Right frame |
|---:|---:|---:|---:|---:|---:|
|2|−.00437 ± .00421|−.00323 ± .00407|−.00346 ± .00340|+.00344 ± .00204|+.00010 ± .00268|
|8|−.00679 ± .00560|−.00907 ± .00572|−.00902 ± .00587|−.00411 ± .00272|−.00190 ± .00585|
|16|−.01408 ± .01418|−.01095 ± .01489|−.00833 ± .01491|−.01216 ± .00607|−.00186 ± .01959|

These panels are too small to resolve the large-patch inequality. The width-16 cube contains only eight patches, and no patch contains one full rotor cycle along an axis. A post-analysis seam check (`seam.txt`) on one seed at each of widths 8 and 16 passed every primitive constraint after bridging. It changed about 54% and 27% of the offsets respectively. Small patched media cannot treat this repair as negligible.

## Sparse local replacements in the original R913 array

Independently replace each original offset with probability p by a fresh uniform group element. This test permits local nonprimitive steps. For any scalar label at a fixed finite cell let K, K′ be its stiffnesses before and after. Evaluating the old optimum in the new energy and averaging gives

    E K′ ≤ [1+p(A/b_min−1)] K.

Using the old minimizing flux in the new compliance gives E[(K′)⁻¹]≤[1+p(b_max/H−1)]K⁻¹. Matrix convexity of inversion gives the corresponding lower bound on E K′. At p=.01 the square root of the mean directional stiffness can shift by at most −1.534% to +1.828%. This is an expectation bound. It says nothing about a particular adversarial placement. The same argument with the actual energy fractions in a changed set works without independence. For unbounded concentration of field energy, the raw count fraction alone is a poor proxy for that weighted damage.

Replacement test (`defect.txt`) uses labels 0,34,84 at n=16 and 32. With 1% damage at n=32 the sample mean fractional trace-speed shifts over 16 draws were −.0343%, −.0638% and +.0793% with standard errors .0037%, .0068% and .0061%. At 5% they were −.196%, −.332% and +.431%. These small finite cells already had unequal label responses before damage. The measurements do not establish a persistent split in the refinement limit.

The useful distinction is between a common phase, small *relative* slips governed by Euler edge counts, and correlations involving longer rotor words. Cubic statistics alone constrain orientation. Joint internal relabeling symmetry or equivalent occupation identities are required for the affirmative mechanisms tested here. None of these ensembles has been derived from spontaneous evolution of the original fields.

Run `sh replay.sh` using clang++ and the R408 Python environment. The calculations are local CPU only.
