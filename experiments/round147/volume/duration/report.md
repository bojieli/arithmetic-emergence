# A global radial preparation over the feedback interval

The [compact proof and data guide](portable/README.md) derives a positive-frequency continuum witness and a separate finite lifetime bound. This is an initially distributed incoming wave. It prepares a stationary focus near the time when another receiver would process its second input. There is no feedback or message here. The experiment isolates the challenge of sustaining a three-dimensional majority inside a fixed radius.

The continuum calculation optimizes four selected times in the radial subspace, then evaluates the same witness with finer quadrature. Lower estimates after accounting for time interpolation are .55376 and .55552 for intensity and signed charge over [29.4,39.3]. The bound applies to the continuous radial transform up to numerical quadrature and finite-precision errors. It is independent of the later periodic calculation.

For the periodic transfer, form the Nyström spectrum f(|p|)/|p|, use its limit at zero, and multiply by the R147 cell χ in the gauge of the parent experiment. Retain all lattice wave vectors with norm ≤2π/5. Use a common constant so the sum of absolute displacement coefficients before cell multiplication is .4. On each of the five magnetic bands choose the positive stroboscopic momentum. The initial test uses continuum phase 34.35ω. The [follow-up](matched.md) replaces this by 34.35θ/(4δ) for the respective lattice eigenangle θ. Thus the second launch encodes the model dispersion at the outset. No later correction is applied.

At d=2 the continuum-phase launch fails the earliest read, although concentration is adequate at the late times. Matching the lattice phase restores all four sampled checks. At d=8 either preparation passes them. Local phase advances positively in the interval but has nonpositive steps outside the interval on every free record. The finite-time focus therefore cannot be treated as a monotone clock from launch.

## Direct nonlinear validation

Full direct evolution sampled the stationary sphere every .1 from 29.4 through 39.3. All cases use d=2 and the same guard as the main experiment. The [L=120 follow-up](larger.md) was declared before the corrected L=90 record was scored. Floor is the smallest unprojected intensity or signed-charge fraction across those 100 observations.

| Launch phase | L | Free floor | γ=.032 floor | Passing samples for each | First and last passes |
|---|---:|---:|---:|---:|---|
| Continuum | 90 | .46811430 | .46811659 | 96/100 | 29.8–41.4 |
| Matched | 90 | .56668246 | .56668525 | 100/100 | 28.6–40.2 |
| Matched | 120 | .56667873 | .56668152 | 100/100 | 28.6–40.2 |

The largest difference between active and free fractions through T=45 was below 7.75×10⁻⁶ overall and below 7.68×10⁻⁶ on the matched launches. Enlarging L changed the corrected floor by less than .00000373. The minimum local phase increment in the target interval exceeded .0728 radians on every record. Total signed charge drift remained below 4.11×10⁻¹⁵ relative. The discrete free sphere reference agreed with the direct propagation at seven selected times within 7.53×10⁻¹⁴ absolute. The original phase fails despite the nonlinear coupling, while the corrected phase also succeeds without it. This is evidence of finite-time dispersion control. It cannot establish persistent confinement.

## Reproduction

For the independent CPU calculation, run the following in this directory with a C++17 compiler and system LAPACK.

    python3 radial.py
    python3 bound.py
    python3 test.py
    python3 match.py
    python3 checkmatched.py
    python3 score.py

The scripts reuse the parent folder's finite-volume solvers. To regenerate the free traces remove .spec files only in a fresh copy. The initial [screen](trial.py) scanned angular orders numerically. [pilot.py](pilot.py) displayed the radial pilot calculation. The explicit recipe (`recipe.json`) is the fixed witness for the denser calculations. To recompute its eigenvector instead of using the archived one omit this file in a fresh copy. The [portable subset](portable/README.md) uses ordinary Python with the recorded coefficients and does not need LAPACK.

The direct tests use d=2, L=90, through T=45 at cadence .1. Generate the CUDA source with python3 cuda.py. With a reserved GPU3 as described in the parent replay instructions, run python3 submit.py z0, python3 score.py, python3 submit.py a0, python3 score.py and repeat with z1 and a1. The index selects the continuum phase or matched phase. The z and a prefixes select free evolution or the γ=.032 coupling. The GPU synthesizes both the displacement and the canonical momentum with three unnormalized one-dimensional Fourier sums on the full visible lattice. The subsequent dynamics uses the original direct stencil. No frequency projection is applied during the evolution.

For the larger-period check, use python3 larger.py acquire in the same reserved environment, or python3 larger.py to score the archived observations. Its summary is larger.json (`larger.json`). The L=90 results are in results.json (`results.json`). The initial attempt to launch the larger control found a function-name collision before any remote computation. After correcting the import, the full pair completed.
