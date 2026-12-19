# R889 · Does local primitive mixing give one speed in the plane?

**Independent unbiased walks on the two families of lines give an isotropic common speed of approximately .8474.** Each line having the same unbiased Markov law is insufficient by itself. In a correlated example, the neutral principal speed gap persists at 4.70% and a massive branch differs from its directional neutral speed by 1.38% in the limit. The distinction survives fixed physical period refinement.

[Protocol](protocol.md). [R725](../../round725/isotropic/report.md) gave the symmetry argument in 3D, [R737](../../round737/static/report.md) checked static estimation and seams, [R830](../../round830/planar/report.md) isolated planar compatibility costs, and [R842](../../round842/align/report.md) found coarsening under some added transition rules. Here we include the finite internal penalty under joint refinement as in [R886](../../round886/flow/report.md), measure every label and construct a same-line-law counterexample with the production stiffness list.

## Limit at fixed physical period

Use a periodic n×n square with h=2.5/n, unit inertia and vacuum amplitude one. Each label g on H₅ sees stiffness b(pᵢ(x)g) on a positive bond and its own value compared at the two sites. The 125-entry list is from R718. Generate each of 2n lines independently from a uniform start and successive independent uniform left steps X, X⁻¹, Y, Y⁻¹. Cut such lines after n samples and wrap gradients periodically, leaving the seam transition unconstrained. The secondary version conditions each path on returning to its initial offset at step n, giving primitive seams. Both use the same initial states and random quantiles per matched sample.

Write A_g for the separately relaxed tensor of a label. With D the two forward differences in lattice units,

    eᵀA_g e = min_z mean_x Σ_i b(pᵢ(x)g) (eᵢ+Dᵢz)².

The infinite independent-line medium is stationary and mixing. Local tests on distant sites see either independent lines or widely separated segments of a finite mixing chain. Global right translation of the offsets preserves the joint law and interchanges labels. Reflection and axis exchange preserve it by reversibility and identical axis laws. The limiting cell formula therefore gives the same κI for every label.

Here are the convergence details needed for the finite graph penalty. In the stationary cell formula take the closure of gradients of bounded local functions in mean square. Upper bounds from those functions transfer to the cut samples because the seam fraction vanishes. The dual lower bounds are constant flux plus lattice curls of bounded local functions. These span a dense subspace of solenoidal fields since in the joint spectral representation of shifts the nonzero-frequency transverse projector is I−dd*/|d|², dᵢ=exp(ikᵢ)−1. Approximate it by (|d|²I−dd*)/(|d|²+ε), then approximate the input by local functions for fixed ε. Invariant fields are constants by ergodicity. The dual supremum is attained in the closure by the minimizing corrected flux. Thus the finite independent tensors converge to κI in probability. For the closed version, finite windows converge to the unconditioned law by the primitive chain's spectral gap. Averages of fixed bounded local tests concentrate even under closure by independence of lines, since two windows without shared lines are independent and the fraction of pairs sharing a line is O(1/n).

For centered finite minimizers z_g, h² mean |z_g|²→0. Indeed take a bounded local trial within ε of the stationary minimum. The gradient difference from the finite optimizer has squared norm at most (ε+o_p(1))/min b by strict convexity. Apply periodic Poincaré with h²/[4 sin²(π/n)] bounded. The centered trial itself has vanishing scaled norm. Now send ε to zero. There are finitely many labels and two basis directions, so convergence holds jointly.

For the internal Hessian M at mass μ, insert the label optimizer times each polarization component into the [R881](../../round881/cone/report.md) curvature functional. If Q is the maximum of h² mean |z_g(e)|² over unit directions and labels, the graph correction to the trial is bounded by μ_max Q. Re-optimization lowers it by at most μ_max² Q/(γ−μ_max), from the residual h²(M−μI)z and spatial gap γ=4 min(b) sin²(π/n)/h²>μ_max=.90451. Thus every true block differs in operator norm from the compression of diag(eᵀA_g e) by at most

    r = μ_max Q / (1−μ_max/γ).

This tends to zero. It establishes a common curvature in every direction at fixed physical period. As in R881 these are coefficients of k² in squared frequency. Front speeds and nonlinear moving clocks have not been tested.

## Why the limit exceeds the series coefficient

Let c*=.71276819 be the harmonic speed and for a load along x set F=c*²/b_x−1. Completing squares in the stationary cell gives

    κ−c*² = inf_z E[ b_x(D_x z−F)² + b_y(D_y z)² ].

The vector (F,0) has nonzero curl. Its transverse difference has variance 2 E F² because adjacent rows are independent. The squared operator norm of curl is at most eight. Therefore κ≥c*²+min(b) E F²/4=.5421416. Projecting directly onto transverse Fourier modes improves the numerical lower estimate to .57825. For each nonconstant transition eigenvalue p, weight the axial spectrum (1−p²)/(1+p²−2p cos k) by the squared F projection in the uniform measure. Averaging the transverse projection over independent rows gives the multiplier 1−√[λ/(λ+4)], λ=2−2 cos k. [check.py](check.py) uses midpoint quadrature for this second estimate.

For a finite cell, complete the square separately on each line using its actual harmonic stiffness H. The cost is mean H plus the axial mismatch mean b(s−H/b)² plus the transverse corrector energy. Here s is the actual total axial strain. Both positive terms remain important. At n=128 for cut walks these three terms were .513009, .149540 and .055540. Mean H tends to .50803849. With estimated κ≈.7181 the limiting compatibility cost is about .2101, roughly 29% of total stiffness.

## Numerical estimates

[Solver](solver.cpp) uses diagonally preconditioned conjugate gradients on both loads for all 125 labels. The maximum RMS flux divergence is below 10⁻⁸. Independent n=8 checks against R830's dense solve agree to 1.2×10⁻¹⁵, and the energy decomposition closes to 10⁻¹¹. Speeds use √(tr(mean A_g)/2). Principal gaps use range divided by RMS of the two speeds. The branch column is the maximum departure from the corresponding directional neutral speed over all 125 compressed curvatures and 16 angles, averaged over realizations. W uses R815's weighted within-block RMS averaged over angles. These columns use separate-label solves with finite graph effects bounded below.

| n | Cut samples | Cut speed ± SE | Closed speed ± SE | Mean tensor gap | Median label gap | Worst branch | W spread |
|---:|---:|---:|---:|---:|---:|---:|---:|
|16|32|.847651 ± .000143|—|.212%|3.176%|2.003%|.803%|
|32|24|.847440 ± .000074|.847871 ± .000075|.108%|1.670%|1.089%|.460%|
|64|12|.847383 ± .000054|.847561 ± .000052|.044%|.850%|.547%|.220%|
|128|6|.847402 ± .000042|.847493 ± .000035|.025%|.424%|.261%|.112%|

Scores (`score.txt`). Gap and spread columns use cut samples. Unweighted log slopes over n=32,64,128 are −1.03 for the worst branch, −1.02 for W and −.99 for the median label gap. Corresponding closed slopes are −1.02, −1.03 and −.98. These are descriptive fits with few large samples. Extrapolating speed against 1/n or 1/n² over the three sizes gives .84734–.84746 across both seam conventions. The estimated .8474 is approximate. Sampling SE over independent squares omits extrapolation and boundary bias.

A separate [all-angle check](certify.py) bounds the true coupled cells. For each fixed unit polarization the difference of the compressed and neutral curvatures is a quadratic form in direction. Its absolute maximum on the circle is at most the 16-angle maximum divided by cos(π/16), by evaluating within π/32 of a principal axis. Maximize over polarizations. Add twice r for graph corrections and bound the denominator using the least neutral principal stiffness minus r. Include residual corrections to both the computed Q and the compressed energy by the inverse spatial gap. At n=128 every direction of all 6 cut squares has worst departure below .435%, and all 6 closed squares below .401%. At n=64 the bound certifies 10/12 cut and 9/12 closed within 1%. The other cases are inconclusive at that tolerance. Enclosures (`certify.txt`) use double precision without interval rounding.

## Same line statistics, different limit

Take one stationary two-sided unbiased primitive walk q. Assign offsets

    p_x(x,y)=q[x+y],      p_y(x,y)=q[x+y] r

for a fixed H₅ element r. Every row or column has exactly the original unbiased primitive process since right multiplication commutes with the left increments. Uniform local occupancy on each line survives. The complete assignment has diagonal correlations. A finite periodic example uses a single length-n bridge and indices modulo n.

The translation-invariant direction reduces the periodic scalar problem to a single diagonal coordinate. For label g and uniform p let u=b(pg), v=b(prg). For strain (a,d), the two correction increments coincide and have zero mean. As in [R718](../../round718/mixing/report.md), minimization gives the limiting energy

    Euv/(u+v) (`a−d`)² + [U a + (1−U)d]² / E[1/(u+v)],    U=E[u/(u+v)].

The scaled centered primitive of the minimizing increments vanishes by the same local mixing argument as R886. Thus this tensor gives the true limiting compression even at fixed physical period. With r the identity every label has principal speeds .71277 and .97442. The common speed depends strongly on direction. With r the element of index 34, chosen to maximize the range of label tensor traces over all right shifts, the mean tensor is

    [  .711112   −.033439 ]
    [ −.033439    .712930 ].

Its principal speed gap is 4.70%. The mixed entries for labels 0 and 5 differ by .02644. [Rational verification](rational.py) proves a difference above .026 and mean mixed magnitude above .033 with exact decimal stiffnesses. The R881 two-block injectivity result forces branch inequality for some directions. Direct projections (`check.txt`) give a worst sampled departure of 1.384%. A central right shift of index 1 preserves label equality but leaves 1.72% directional gap.

The example isolates the role of spatial correlations while preserving the actual permutation list and the entire marginal walk on every line. Independent lines suffice but are not logically necessary. The microscopic law, unit inertia, chosen physical scale and static disorder are inputs. The orig interaction does not choose these arrangements.

Run `sh replay.sh` here with the R408 local Python environment and clang++. Replay reproduced all seven tensor arrays and the numerical score records byte for byte. The exact rational check is separate from those arrays.
