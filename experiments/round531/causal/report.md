# R531 • Can the original interactions equalize distinct velocities?

**No common speed emerged in the classical tests.** In the dilute ensemble each branch retained its own imposed coefficient to within .0014, including doubled length and finer discretizations. At higher density there is appreciable power below the massive branches. Its strength depends strongly on volume and it fails the test for a coherent common mode. In a separate quantum extension, including the original modulo-five vertices strengthens the initial infrared attraction of propagation speeds. A bound on the running interaction severely limits how far they can approach.

## What changes from previous work?

[R484](../../round484/cone/report.md) imposes independent component sign flips on the entire action. Transitive graph symmetry then forces a common constant quadratic gradient. Here independent signs are intentionally broken in the gradient only, keeping the original quartic. The neutral, ±1 and ±2 counter sectors have prescribed coefficients c₀², c₁² and c₂².

[R485](../../round485/locking/report.md) measured 200-unit tangent responses on a biased background. [R524](../../round524/front/report.md) showed that even a common continuum cone produces distinct finite-threshold arrivals. I instead measured 2048-unit spontaneous wave spectra in isotropically populated ensembles. In addition I extended the [R495](../../round495/flow/report.md) perturbative quantum calculation from rev to orig.

The continuum principal part is still ∂ₜ²−C²Δ. Local nonlinear forces contain no derivatives and cannot change its characteristic polynomial. A disturbance can pass through multiple channels and a slow component can inherit an early signal through a faster one. Exact continuous time on a finite-spacing lattice has no strict finite support cone, as shown by [R515](../../round515/causal/report.md). Nothing below is a front-arrival measurement.

## Classical spectra

Run the 25-field one-axis orig system with periodic length L, fourth-order stencil, pinned uniform mean and initial X=1. Excite all components in momentum only with independent Gaussian Fourier coefficients at 0<|q|≤.6 and rescale to the chosen energy density. At fixed L all speed and refinement comparisons share their seed's initial continuum trigonometric polynomial. Doubling L changes the random ensemble by adding modes. The nominal .001 runs labeled filtered first remove the cell average of P at each point and restore total energy. This eliminates direct seeding of the gapless mode. The pin and axial restriction matter.

After 400 units sample the displacement of each sector's lowest Harper pair for 2048 units, once per unit. Use the two real internal quadratures, all eight positive spatial wave numbers 2πj/256, opposite temporal frequencies, and eight random seeds. Use the peak of the averaged Hann power spectrum, fitting

    [2 sin(ω dt/2)/dt]² = m_fit² + c_fit² [4 sin²(q dx/2)/dx²] [1+sin²(q dx/2)/3].

Both intercept and slope are free. The criterion requires more than half the power within ±.02 of the peak at each q in each species, positive slopes, and speed differences between time halves below .03. Halves of one trajectory are correlated. The measurement concerns the lowest massive modes near zero spatial momentum, not the limit of vanishing temporal frequency. Angular resolution before zero padding is .00307. The initial raw-bin estimator in scores.csv was supplemented by a three-point log-parabolic interpolation in interpolated.csv after observing ≈.004 rounding errors in free waves. Linear controls recover all six speeds within .00002 with interpolation. The original estimator yields the same conclusion.

| E/L | L | dx | dt | imposed c₁,c₂ | measured c₁,c₂ | minimum peak fraction |
|---:|---:|---:|---:|---:|---:|---:|
| .00001 | 256 | 2 | .1 | .8,1.2 | .80000,1.19973 | .994 |
| .00001 | 256 | 1 | .05 | .8,1.2 | .79979,1.19974 | .994 |
| .00001 | 512 | 2 | .1 | .8,1.2 | .79964,1.19997 | .995 |
| .00001 | 256 | 1 | .05 | 1.2,.8 | 1.19995,.79978 | .994 |
| .00001 | 256 | 1 | .05 | 1,1 | .99985,.99991 | .995 |
| .0001 | 256 | 2 | .1 | .8,1.2 | .79693,1.20166 | .968 |
| .0001 | 256 | 2 | .1 | 1.2,.8 | 1.20394,.79732 | .961 |
| .0001 | 256 | 2 | .1 | 1,1 | .99672,1.00237 | .949 |
| .001 | 512 | 2 | .1 | .8,1.2 | .79458,1.22961 | .555 |
| .001 filtered | 512 | 2 | .1 | .8,1.2 | .82314,1.21506 | .587 |

All displayed rows pass. The excluded cases limit the interpretation. At .0001 doubling the box causes all three estimates to fail the time-split criterion. At .0003 or .001 with L=256, all runs fail at least one gate. At .001 and L=512, the 1.2,.8 ordering still fails with a split difference .0385, and .0459 in the filtered case. The .8,1.2 ordering passes, with a 128-resample seed bootstrap interval [.365,.466] for c₂−c₁ and [.374,.448] after filtering. These exploratory intervals from eight records describe sensitivity only. There is no density at which the two unequal orderings both approach a .02 gap. No claim about all ensembles or longer times follows.

**Search for a slower collective branch.** At E/L=.001 and c₁=.8,c₂=1.2, mean spectral fractions below ω=.1 are .0267 and .0189 at L=256, rising to .3007 and .1907 at L=512. After filtering they remain .313 and .188 at L=512. Across all high-density trials neither sector has a band containing half its sub-.1 power within ±.01 of its low peak at every q. This test rules out a dominant narrow branch by this definition only. The ensemble is not demonstrated stationary or thermal. A mode with small overlap, strong damping, or outside this frequency window can escape detection. The two charged projections do not measure neutral energy fluctuations directly.

There are 312 nonlinear trajectories and three free controls. Endpoint energy errors relative to preparation stay below .000762, including all time and space refinements. The timestep corrections in the dispersion are exact for free leapfrog modes only.

## Quantum extension on the full 625 cell

Adopt R495's 3+1-dimensional massless perturbative conventions with canonical kinetic term and g=1 multiplying (X²)ᵀM₀ X²/8, no cell average. This is a different calculation from finite-energy classical trajectories. Whole-counter-block signs remain symmetries even with unequal c. They forbid interblock kinetic mixing. Central translations require symmetric circulant blocks, and left translations identify them. Thus the three quadratic classes of sizes n=(125,250,250) close under symmetry-preserving renormalization.

R495 has computed the speed flow for arbitrary real symmetric quartics with this block structure. For each signed external counter index i and two internal labels j,k, the remaining internal label is now fixed by i+j+k+l=0 modulo five. There are 25 possibilities, including all ±5 terms removed in rev. The squared norm for each ordered choice is (171/32)/25. The onsite contribution is (3·6/8)²/25. The other contribution is 3·6·(1/8)²/25 from three external pairings on six distinct neighbors. Twists contribute phases of modulus one. Direct contraction at three inequivalent twist offsets agrees to 1.2×10⁻¹⁵. Summing over the last two absolute classes gives **each row** of the interaction matrix H equal to (171/160)(1,2,2).

For L₀=1/(16π²) and squared-speed deviations δ around a common speed c, the leading infrared logarithmic flow is

    dδᵢ/dℓ = −[L₀² (171/32)/(6 c⁶)] (δᵢ − (δ₀+2δ₁+2δ₂)/5).

This follows directly from the R495 positive simplex average. The common shift is marginal, while the two difference modes have the **same** local decay rate 3.57154×10⁻⁵ at c=1. The corresponding rev rates are 2.57151 and 2.14292 in units of 10⁻⁵. Restoring modulo-five terms increases the initial aligning tendency without fixing the final common value. Angular quadrature, finite-difference Jacobians, three common speeds and 256 random unequal triples all pass the sign and normalization controls.

For (1,.8,1.2), d c²/dℓ in units of 10⁻⁶ is (−5.3903,+10.7848,−25.6956). Even freezing the quartic for 40 log units leaves (.80027,1.19957) for the charged speeds. This is an illustrative flow at fixed couplings, not a physical hierarchy. In the coupled leading-log equations R495 proves a lower bound on the surviving fraction of maximum squared-speed spread while the quartic double trace S stays nonnegative,

    exp[−L₀ S(0) cmax³/(12 nmin cmin⁶)].

The original tensor has S(0)=937.5, unchanged by averaging over an orthogonal transform, and nmin=125. Thus at least **97.42%** of the initial spread survives for the .8–1.2 example. This statement is conditional on massless perturbative running with those normalization and sign assumptions. It cannot be continued uncritically through the lifted vacuum or thresholds. It gives no classical relaxation time.

## Replay

Run `sh replay.sh` here to compile, reuse local traces and repeat scoring and quantum checks. Set `REBUILD=1` to regenerate all 42 trace bundles. No GPU or remote process is required. `scan.txt`, `scores.txt`, `interpolated.csv` and `scores.csv` cover every setting. In the filename lo, hi and eq indicate .8/1.2, 1.2/.8 and 1/1. Next are density, linear control flag, L, dx, dt and warmup. Each npz stores complex projected Fourier amplitudes and endpoints including energy drift, kinetic shares in energy units, background drift and field extrema. `floworig.txt` and `proof.txt` give the quantum checks. No article edits.
