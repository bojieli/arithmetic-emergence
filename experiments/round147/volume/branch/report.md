# A positive-frequency preparation improves the initial rate and the focus, with residual timing errors

At k=.125 the moving clock initially indicated **1.87 times the expected delay** under the original d=8 preparation. A change to its previous slice brought the ratio to .938. The fraction of samples within ±5% increased from 33.7% to 54.7%. The ratios at T=30 were .960 and .951 respectively. All four speeds at both d=2 and d=8 passed the positive-branch joint endpoint test, contrary to the forecast. Refining to d=16 made three of four positive-branch endpoint ratios fall below the .95 limit. The strongest conclusion is a sensitivity to preparation and resolution.

![Early delay errors by preparation](timing.svg)

The orange line fixes the initial momentum-to-displacement ratio. The blue line uses positive frequency. The green line retains that frequency choice and changes the transverse launch phase according to the [shape study](shape/report.md). At this speed the largest ratio is 2.185 for the original launch, compared with 1.088 and 1.070 for the two positive-frequency preparations. Regenerate the figure using python3 figure.py after the shape experiment.

## Initial discrepancy

Consider the limiting free equation on the same finite torus. Let β=((1+1/r)/2)²=.9964937163 be the average of 1/(gₙgₙ₊₁), and η=(1+r²)/2 the average of gₙ². In this limit the χ cell is the lowest eigenvector of the second magnetic harmonic at zero momentum. Its eigenvalue for the dimensionless transverse adjacency is (3+√5)/2. On a bounded Fourier set the other bands have vanishing launch weight as d→∞. Composing four canonical substeps and expanding to first order in δ gives

    U̇ = βP,    Ṗ = −ω² U/β,
    ω² = m²+c²|p|²,    m² = βηK₀(5−√5)/2,    c² = βη(1+K₀).

At a nonzero clock signal, the initial negative phase rate on a trajectory with speed v is −Im(U̇/U)−vκ, where κ=∂ₓ arg U. The stationary reference calibrates the same rate at rest. Therefore for P₀=−iαU₀ the age rate is 1−vκ/(βα). For a moving packet to match the path rate √(1−v²/c²), it must satisfy

    κ = βαv / [c² (1+√(1−v²/c²))].

On the metadata path v=c²k/α this is close to k/2 at small k. The actual chirped launch gives κ≈.96k. At k=.125 the analytic initial delay ratio is 1.91930 on this line and 1.89125 along the signed-charge circular center. The estimates at d=128 are 1.91780 and 1.88980. This differs materially from the near-unity endpoint ratios. It is a direct counterexample to an exact all-time interpretation for this launch and receiver.

For the positive branch, the local temporal term becomes Re(ΣωÛ exp(ip·x)/U) in the limit. Both the stationary calibration and moving trajectory change. The analytic ratio at k=.125 becomes .75456 on the metadata path and .93475 along the circular center. At d=128 the corresponding numerical values are .75469 and .93479. [continuum.py](continuum.py) differentiates the full finite Fourier sums and the first circular moment at t=0. limits.json (`limits.json`) lists the comparison at d=2,8,16,32,64,128. Analytic rates are infinitesimal, while the numerical estimator uses the first .8/d of physical time.

## Exact finite branch

Let R be the real 2×2 matrix of four kicks and drifts on a single mode of eigenvalue λ in the variables (U,V), where V=P+δλU/(2ε²) at the first stroboscopic slice. If R has entries a,b,c,d₀, det R=1 and |a+d₀|<2, define θ=arccos((a+d₀)/2). On every occupied band b>0 in our calculation. The positive-frequency prescription is

    P₀ / U₀ = (exp(−iθ)−a)/b − δλ/(2ε²).

Here positive frequency means time dependence exp(−iωt). [plus.cpp](plus.cpp) verifies the eigenvector residual and advances by exp(−iθ). [sphere.cpp](sphere.cpp) separately raises the matrix to the required power and reconstructs the unprojected fields. The full χ-weighted initial displacement, chirps, gap, cutoff and time are held fixed. The previous slice, total charge and energy can change. Constructing the previous slice requires a global frequency-dependent preparation. This is a free-field test, without a local mechanism for producing that state.

## Results

The ratio is the moving clock delay inferred from the matching rest record divided by the path-predicted delay. The path is the first circular moment of projected signed charge. Floor is the smallest intensity or signed-charge fraction within radius four, using both the moving and rest packet at T=30, on the full unprojected field. The original launch sets α=.90. The second uses the positive eigenvector. These comparisons all use k=.125.

| d | Launch | First ratio | Ratio at T=30 | Samples within ±5% | Floor |
|---|---|---:|---:|---:|---:|
| 2 | Original | 1.85231 | 1.00047 | 20.0% | .54463 |
| 2 | Positive | .97301 | .99473 | 48.0% | .58368 |
| 8 | Original | 1.87001 | .95982 | 33.7% | .53950 |
| 8 | Positive | .93828 | .95080 | 54.7% | .58316 |

For both charge centers at both resolutions the initial discrepancy improved by more than .20. Neither branch passed the sample-by-sample ±5% test. At the four positive-branch speeds the projected and unprojected charge observers passed every joint endpoint test at d=2 and 8. The signed charge changed by at most 2.7×10⁻¹⁵ relative on these records. At d=8 the worst positive projected ratio was .950336 at k=.10. This small margin prompted the [refinement test](refinement.md).

| Grid or continuum, L=120 | k=.10 | k=.125 | k=.15 | k=.20 |
|---|---:|---:|---:|---:|
| d=8 | .95034 | .95080 | .95153 | .95372 |
| d=16 | .94857 | .94898 | .94966 | .95170 |
| d=32 | .94813 | .94853 | .94920 | .95120 |
| Continuum, cadence .1 | .94799 | .94838 | .94904 | .95103 |
| Continuum, cadence .025 | .94795 | .94838 | .94903 | .95102 |

The continuum calculation fixes L and the finite band, and uses the exact plane waves with continuous spatial interpolation. Doubling L and the index cutoff at cadence .1 gives .94851, .94889, .94951 and .95140. The first three speeds again miss the ±5% endpoint rule. These follow-up timing tests do not measure enclosure on each finer grid. Concentration, precision, joint endpoint agreement and temporal uniformity are distinct requirements. See [shape control](shape/report.md) for the subsequent search over widths and chirps.

## Replay

From this folder run python3 simulate.py, python3 score.py, python3 continuum.py and python3 refinement.py, in that order. Use the parent folder's mixed-branch .spec and .ball records or rebuild them first. The initial tests use [protocol.md](protocol.md). The scripts generate C++17 sources from the parent model, invoke the compiler in temporary directories and use system LAPACK. To force new refinement records, omit grid*.spec in a fresh copy. results.json (`results.json`), limits.json (`limits.json`) and refinement.json (`refinement.json`) contain the timing diagnostics. All finite-volume values are floating-point computations without a formal rounding-error certificate.
