# R494 moving clocks in three dimensions

36 short runs completed across cloudml4 and cloudml5. The finest spatial grid has h=.75 and dt=.05. Read out the axial maximum of summed counter-2 power by parabolic interpolation. Fit a line through these positions at t=10…60. Sample the complex 25-vector along it with cubic interpolation and accumulate the argument of successive Hermitian overlaps. Fit the phase slope and normalize to the same preparation at rest. Each residual subtracts sqrt(1−v²) at the measured speed. Figures below give residuals in parts per million of the rest rate.

| Profile | Boost v | Boost residual | Strong kick v | Strong residual | Weak kick v | Weak residual |
|---|---:|---:|---:|---:|---:|---:|
| Uniform .39459 | .500275 | +.73 | .431694 | +1410 | .095839 | +82.7 |
| Mixed .39459 | .500038 | +7.66 | .431435 | +1210 | .095767 | +76.3 |
| Mixed .407 | .500012 | +9.23 | .438733 | +705 | .097338 | +60.8 |

The boosted residual changes by up to 32 ppm when halving the step at h=1. Its final digits are unresolved. Strong kick residuals vary by at most 26 ppm across the tested grids. All initial profiles are finite harmonic approximations. Three cycles and one readout do not establish a long-lived clock. Phase kicks also differ from R493 in launch epoch and gradient convention. No comparison here measures a limiting speed independently. The common kinetic operator is supplied.

See cloudml4.txt and weak.txt for all short-run scores. The full records reside in /public-tools/r494/runs on the respective hosts. The local runs folder is a partial copy. A larger-volume t=100 follow-up is running on all 12 cards.

## Larger box and later timing

All 12 N352 h=1 dt=.05 runs finished. In long4.txt and long5.txt the entries are early peak, early centroid, late peak and late centroid. Early covers 10–60 and late 50–100. The centroid uses the whole axial line. Relative to the matched N192 run the early peak residual agrees to 0.1 ppm on each preparation. This is a volume check. It does not constrain common discretization error.

| Profile | Early boost ppm | Late boost ppm | Early strong kick ppm | Late strong kick ppm | Early weak kick ppm | Late weak kick ppm |
|---|---:|---:|---:|---:|---:|---:|
| Uniform .39459 | −8.24 | −10.72 | 1406.7 | 232.6 | 82.7 | 15.5 |
| Mixed .39459 | −.83 | −1.15 | 1210.5 | 221.3 | 76.2 | 17.5 |
| Mixed .407 | 3.37 | 3.73 | 702.3 | 212.1 | 60.8 | −5.5 |

The late strong kick errors with centroid tracking are 229.3, 218.2 and 225.5 ppm. Their near agreement in this window is exploratory. The late peak speeds still differ (.43623, .43628, .43973). A late residual below the early one supports transient sensitivity and leaves decay versus oscillation open. The two windows overlap by 10 units. Recompute with sh fetchlong.sh. All 12 cards then transferred to R500.
