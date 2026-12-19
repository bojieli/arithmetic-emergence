# R830 · Does common strain select spatial isotropy?

**For a single load, global minimization can leave the neutral speed anisotropic. Equal loads along both axes force an isotropic neutral tensor at the global minimum on a square, yet can leave the matter branches split.** In the coupled two-dimensional experiment, local descent lowered mean strain energy on all 16 samples. Only 4 of 16 became more isotropic on both prespecified measures, below the 12 required. A single axial load made the neutral tensor more anisotropic than its matched control on all 16 samples.

[R718](../../round718/mixing/report.md) demonstrated a correlation counterexample on diagonal layers. [R725](../../round725/isotropic/report.md) and [R737](../../round737/static/report.md) used statistically cubic spatial disorder. [R816](../../round816/selection/report.md) and [R819](../../round819/relax/report.md) studied selection on a chain. Here one periodic scalar corrector per label must satisfy all spatial bonds simultaneously. The result separates the energy of individual lines from the cost of fitting their preferred gradients together. See [primary plan](protocol.md) and [secondary checks](extension.md).

## Exact reduction of the global selection problem

Use a cubic torus with n sites along each of d axes, d≥2. On each positive bond in direction i at x, label g sees b(pᵢ(x)g). Offsets belong to H₅ and advance by a signed primitive left step on each line, including across the seam. Different lines are independent degrees of freedom. Bonds compare the same field label at adjacent sites. Use the positive 125-entry stiffness list of R718, common time inertia and the h→0 coefficient limit at fixed cell. The local reaction term leaves the leading gradient cell unchanged. The convex problem for a label is

    eᵀA_g e = minᵤ meanₓ Σᵢ b(pᵢ(x)g) [eᵢ + Dᵢu(x)]².

D is the periodic forward difference. A=mean_g A_g gives the squared speed of the uniform neutral mode in any direction via the corresponding quadratic form. The selection objective for one unit strain is Aᵢᵢ. The trace objective tr(A)/d averages the separately relaxed energies of d orthogonal loads. A single diagonal strain would include cross terms and is a different loading protocol.

Let a_n be the smallest mean harmonic stiffness of any admissible closed line of length n, averaged over labels after computing the series coefficient for each. This minimum is one-dimensional. The following bounds hold.

1. **Aᵢᵢ≥a_n.** Every periodic u has mean slope one along each loaded line. Minimizing that line alone gives its series stiffness. The transverse costs are nonnegative. Average over all those lines and labels.
2. **The bound is attained.** Repeat one minimizing path on every parallel line of the loaded axis. Its minimizing corrections depend only on that coordinate. Every other axis may use arbitrary admissible offsets. For a single load, the transverse bonds are unconstrained by the minimum.
3. **Every trace minimizer has A=a_n I.** Copy minimizing paths independently in each direction to attain the trace bound. Equality forces equality separately for every direction and vanishing transverse correction gradients for every label under each load. The corresponding corrected flux has no transverse component. Thus the off-diagonal entries vanish even label by label. The individual diagonals need not coincide across axes or labels.

The more restrictive floor c²=1/mean(1/b)=.50803849 is attained for n a multiple of 125 by the repeated Hamiltonian tour. In that case every trace minimizer has A_g=c²I for all labels. Indeed each line's mean compliance over labels is fixed. Equality in Jensen's inequality for its reciprocal forces equal compliance across labels. [R816](../../round816/selection/report.md) further proves this requires uniform occupation for this list. For periods that disallow exact balance the conclusion about all labels can fail. Unequal side lengths also need not have the same a_n.

## An exact finite-period obstruction

[optimum.py](optimum.py) enumerates the 4⁸ possible line words of length 8 at the identity. Right translation removes the starting offset without altering the objective or primitive steps. There are 2,156 closed words, 809 distinct occupation vectors and eight optimal occupation vectors. Integer compliances scaled by a common denominator and exact rational sums give a₈=.55254731955 with the next distinct value higher by .0001279276. One optimal list of offsets in lexicographic H₅ order is [0,25,45,21,1,6,105,100].

Repeat this path on every x line. Use either the same word on y lines or right-translate every entry of the y word by group index 61, chosen by maximizing the median individual gap over translations of this particular word. Both arrangements are **global** trace minimizers. The gap for a tensor is its largest minus smallest principal speed, divided by their RMS.

| Arrangement | Neutral principal speed gap | Median label gap | Largest label gap | W branch spread along x | W spread along diagonal |
|---|---:|---:|---:|---:|---:|
| Identical x,y word | 0 | 0 | 0 | 5.54% | 5.54% |
| Right-translated y | 0 | 13.51% | 49.85% | 5.54% | 4.14% |
| Alternating 0,X on y, x load only | 13.14% | 20.16% | 56.50% | 5.54% | 7.76% |

In the first arrangement each label propagates isotropically but the speeds span .50524–1.15235. The second has unequal stiffnesses between axes for the same labels. The neutral speed is identical in both. For the single-load example Aₓₓ=.55255 and Aᵧᵧ=.71930. These examples obey the same primitive constraints across all seams. Exact enumeration and full tensor checks (`optimum.txt`).

## Local relaxation on a coupled square

[grid.py](grid.py) draws independent, uniformly started signed primitive bridges on every row and column. For the primary n=8 square every sample has 128 spatial bonds with all 125 labels, and a separate corrector on the whole torus for each load and label. R819 permits replacing six steps on one chain. Here a proposal replaces three steps on a uniformly selected line segment, preserving both endpoints. Two interior offsets can change. All endpoint-compatible subwords are equally likely. One sweep is 2n² attempts. The three arms use the same initial realization, positions and candidate quantiles. Neutral edits accept everything. Trace and x edits require a relaxed decrease larger than 10⁻¹² in the corresponding objective.

The field re-equilibrates globally for the decision, using an exact two-bond update. For a given label let H=DᵀbD with one site pinned, G=DH⁻¹Dᵀ and S the two columns of corrected strains. Restrict G and S to the changed bonds with subscript J and put Q=(I+δb G_JJ)⁻¹δb. The stiffness change is S_Jᵀ Q S_J/n². The new S equals S−G_:J Q S_J and the new G equals G−G_:J Q G_J:. These identities follow by subtracting the two equilibrium equations. Abrupt edits are an added rule. Neither a switching energy budget nor finite-time relaxation is modeled. [R822](../../round822/local/report.md) addresses those issues in 1D.

At each checkpoint the code verifies primitive seams, energy against flux and vanishing divergence. Endpoint solves from scratch agree with accumulated tensors within 10⁻⁹. The table gives medians across matched samples. Joint wins require smaller neutral and median-label gaps than the all-accept endpoint of the same seed. The combined speed spread is the RMS fractional departure of all 250 principal speeds from √(tr(A)/2).

| n | Sweeps | Rule | tr(A)/2 | Neutral gap | Median label gap | Combined speed spread | Joint wins |
|---:|---:|---|---:|---:|---:|---:|---:|
|8|10|All accept|.73570|.360%|6.99%|7.58%|—|
|8|10|Trace|.71576|.385%|6.75%|6.60%|4/16|
|8|10|x only|.72514|1.546%|7.10%|6.92%|0/16|
|8|100|All accept|.73528|.490%|7.25%|7.30%|—|
|8|100|Trace|.71471|.375%|6.99%|6.91%|4/16|
|8|100|x only|.72252|1.848%|7.15%|7.03%|0/16|
|6|10|Trace|.72363|.643%|8.35%|8.70%|4/16|
|10|10|Trace|.71338|.301%|5.16%|5.24%|4/16|

Trace descent improves combined spread on 14/16 primary pairs. It improves the neutral gap alone in 7/16 and median label gap alone in 9/16. The two-load ensemble is statistically square-symmetric by construction. The small neutral gap in a sample should not be counted as selection of that symmetry from an asymmetric drive. The stronger one-axis gap persists under the longer run. A median 63 changes are accepted by sweep ten under trace descent and 71 by sweep 100. No proof of arrest or of absence of other longer-time evolutions follows.

## Where the energy went

For loading along i, let F be each line's harmonic stiffness for label g, s the actual axial strain and a its bond stiffness. The minimizing slope on that isolated line is F/a. Completing the square gives an exact decomposition after averaging

    actual cost = mean F + mean a(s−F/a)² + transverse gradient energy.

The cross term vanishes because actual and isolated slopes have the same unit line mean. Both nonnegative terms beyond the isolated minimum are independently computed from full cell fields.

| n=8, sweep 10, means | Isolated line cost | Axial mismatch | Transverse cost | Total |
|---|---:|---:|---:|---:|
| All accept | .615963 | .072509 | .047942 | .736414 |
| Trace descent | .588356 | .077255 | .050382 | .715992 |

In **every** primary pair the isolated line cost decreased while both compatibility costs rose. The line improvement outweighed the cost of fitting one gradient field through the whole lattice. This explains why the R819 mechanism helps the energy objective while missing the isotropy criterion. It also identifies a limitation of treating neighboring lines as independent even when every bond is strictly positive.

[checks.py](checks.py) also applies the R815 mass projections to the directional stiffness list eᵀA_g e for 16 directions over a half-circle. At sweep ten the median maximum over those directions and all branch departures from their directional neutral speeds decreases from 5.06% to 4.25%. Median angular-average W spread changes from 1.675% to 1.712%. These are sampled linearized curvatures at zero microscopic spacing. No time-dependent wave, signal speed bound or nonlinear clock was measured. The n=8 result cannot be extrapolated to long 125-step-compatible boxes without a size study.

Primary and size scores (`summary.txt`), long scores (`long/summary.txt`), decomposition and branches (`checks.txt`). Run `sh replay.sh` from this directory for all local CPU checks. The complete n=8 checkpoints through sweep ten are identical in the long replication.
