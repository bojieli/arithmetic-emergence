# R456 — Screened rev matter survives all tested linear stability sectors

The two R445 local lifting potentials at μ=.2536√.1291940014 support bound states with positive charge-constrained stiffness modulo phase and translations on all the tested meshes. Screening removes the weak-binding route to these states at small charge in R445, but finite-charge objects survive. This establishes numerical evidence of linear stability in these two classical surrogate models. The U(1) is imposed in rev. These tests neither compute the full quantum action away from the flat ray nor establish stable matter under orig.

## Results

| W | ω | J | E | 1−E/(mJ) | rms radius |
|---|---:|---:|---:|---:|---:|
| mass | .3350 | 101.081 | 39.530 | .05907 | 8.452 |
| mass | .3300 | 108.475 | 41.988 | .06870 | 8.489 |
| mass | .3000 | 177.145 | 63.494 | .13761 | 9.212 |
| CW | .3338 | 99.663 | 38.939 | .05997 | 8.493 |
| CW | .3300 | 104.999 | 40.709 | .06717 | 8.520 |
| CW | .3000 | 168.403 | 60.571 | .13462 | 9.209 |

R=200, h=.125 except for the first row of each potential at .0625. Here m is the charged-pair free threshold .415627 in R406 normalization. The screening length 1/μ≈10.97 exceeds each rms radius. These near-edge examples lie within 0.4% in J of R445's y exit thresholds. A claim of exact minimal charge would require exclusion of disconnected branches. Neither the energy comparison nor linear stability precludes fission.

### Untwisted direction

For the transverse y=0, w=1, T-even monopole the negative stiffness window is nested inside the y=1 instability interval. Screened profiles at the onset of binding initially have positive w stiffness even when y is unstable.

| W | J first w zero | J second w zero | ω first, second | growth at .37 (h=.25) |
|---|---:|---:|---|---:|
| mass | 60.297 | 93.738 | .386246, .340591 | .059038 |
| CW | 59.700 | 92.383 | .385126, .339549 | .057449 |

Roots at h=.125. Changing h from .25 shifts either edge by less than .052 in J. Doubling R from 200 to 400 at h=.25 changes roots by less than 10⁻⁸ in J. Growth comes from the full gyroscopic eigenproblem as in R448. Each negative sample on the .005 scan had a real positive rate on the coarser mesh. Roots use shift-invert targeting −.03 on the tracked soft mode, so these intervals are crossings on the sampled branch, without excluding additional windows.

### Complete block checks

The local corrections from R445 depend on s=⟨X²⟩ across all 625 fields. Their Hessian contains 2W'(s)I and the rank-one local term 4W''(s)XXᵀ/625. The latter contributes only to the homogeneous T-even amplitude sector. Use R448's transverse operator with the added scalar term and R445's homogeneous Newton Hessian, including its neutral Robin and charged Dirichlet boundaries. The internal box is exactly five cells per label.

For 18 separate profiles (six rows above, each on three grids) the following checks all pass.

* For j_y=0,1,2, k_w=0,1 and both T parities, excluding the homogeneous T-even block, zero eigenvalues **below** 10⁻⁷ in 198 block tests. Counted by Schur complement inertia. k_w=2 adds a nonnegative form compared with k_w=1. Conjugation covers negative indices. Higher spatial angular momentum adds a positive barrier.
* Homogeneous T-even phase sector has one zero within ±10⁻⁸, no negative below that interval. Its analytic phase tangent gives relative residual below 10⁻¹².
* Homogeneous T-even amplitude sector at ℓ=0 has one negative before applying the charge constraint, zero after adding the R445 fixed-J rank-one correction. At ℓ=1 there is a near-zero mode converging toward translation, with the three magnetic copies. Its computed stiffness in mass at ω=.33 falls from 1.772×10⁻⁵ to 4.432×10⁻⁶ as h halves, and overlap with the radial derivative exceeds .9999999. No negative at ℓ=2, and higher ℓ follow by ordering.
* For ω=.33 and .30 the grids are (R,h)=(200,.25),(200,.125),(400,.25). For the two near-edge cases use R=200 and h=.25,.125,.0625. Their y=1 minimum stiffness falls from .00013334 to .00012383 to .00012145 for mass and .00014467 to .00013517 to .00013279 for CW. Neither is marginal at the observed refinement scale.

### Nonlinear check

An independent C++ leapfrog solver evolves 625 real fields in the laboratory frame with radial physical symmetry (h=.25,R=100, vacuum Dirichlet, dt=.05). The initial orbit comes from R445 on R=200, restricted to the inner half. Perturb the charged cosine by fractional ε=10⁻⁶ cosines in y and w and seed the ±1 counter cosine with the same relative amplitude. The solver evaluates both primitive forces and transforms the second back before averaging. The screened radial force is evaluated on the full-cell norm.

| W | ω | max y factor | max w factor | max T-odd factor | y and w log slopes at .37 |
|---|---:|---:|---:|---:|---|
| mass | .33 | 1.065 | 1.118 | 1.271 | — |
| CW | .33 | 1.061 | 1.117 | 1.280 | — |
| mass | .37 | 1806 | 2408 | 1.360 | .055767, .059033 |
| CW | .37 | 1483 | 1886 | 1.368 | .054444, .057442 |

Maxima of volume-weighted y and w first-neighbor differences and T-odd norms over t=0–150 relative to initial values, sampled every 2. Log slopes fit t=60–140 for the growing modes. Mass control slopes change by <3×10⁻⁶ on halving dt and <2×10⁻⁷ on separately halving ε. The w predictions above agree within .02%, and R445's y predictions within .2%. The orbit with ω=.33 shows no comparable amplification over this time. This is a short instability check with imposed radial symmetry. A massless signal cannot complete a center-to-boundary round trip in this time, but outer tails can interact with the boundary. No lifetime inference.

## Replay

Use Python with numpy/scipy and g++. R445 binding-edge npz inputs included. Run scripts sequentially, each with at most six single-threaded processes.

    sh go.sh
    sh near.sh
    sh launch.sh
    sh extra.sh
    python3 fit.py

Outputs mass*, cw*, near* text contain static counts, mode predictions and geometry. The last number after transverse j k odd is the negative count relative to 10⁻⁷. Initial profiles are summarized in initial.txt. run*, step*, half*, fine* time-series columns are t, y difference, w difference, T difference, total deviation from unity. fit.txt summarizes growth. Code and outputs were copied back from cloudml3:/public-tools/r456.
