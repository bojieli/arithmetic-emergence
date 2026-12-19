# R564 — Third mesh for the two clocks

All ten traces are complete. At gradient .7 the h=1 paired width clock agrees with the speed prediction within **.831%** and the phase carrier within **196 ppm of rest** across both profiles, detectors and starts. The change under refinement follows fourth-order scaling approximately for the mixed carrier and less closely for the uniform carrier. The slow trend depends on the time window. These results support finite-time clock agreement at the tested tolerances. The residuals have several possible sources, including time integration, preparation and transient motion.

## Measurements

The [protocol](protocol.md) follows [R546](../../round546/transfer/protocol.md) and [R555](../../round555/refine/report.md). Starts differ by a spatial rescaling of the nonzero harmonics by 1±.005 with continuum squared norm held fixed. Gradient is an initial phase parameter. Speed is fitted from the axial peak or centroid. The comparison is to √(1−v²) in units with unit wave speed. The width rate ratio uses fitted periods of the log amplitude difference for the two signs, over t=200 or 400 through 2450 moving and through 2050 at rest. Carrier error in ppm averages the two signed differences of moving/rest phase slope ratio minus the speed prediction over the common interval through 2050. Time step .05 is fixed.

| Gradient | Profile | h | Speed | Width error % | Carrier ppm |
|---|---|---:|---:|---:|---:|
| .3 | Mixed | 1.5 | .27849 | +.2480 | −24.99 |
| .3 | Uniform | 1.5 | .27841 | +.3367 | −22.71 |
| .7 | Mixed | 1.5 | .55941 | −.6186 | −292.12 |
| .7 | Mixed | 1.25 | .55976 | −.6470 | −230.64 |
| .7 | Mixed | 1 | .55996 | −.6713 | −195.20 |
| .7 | Uniform | 1.5 | .55886 | −1.0955 | −334.40 |
| .7 | Uniform | 1.25 | .55946 | −.8380 | −249.09 |
| .7 | Uniform | 1 | .55977 | −.8027 | −188.50 |

Peak from 200, speed shown for the moving width window. Additional mixed .3 results span +.2479 to +.2624% and −25.00 to −20.26 ppm. See medium.csv (`medium.csv`) and scores.csv (`scores.csv`). All R564 fits meet the original two-cycle and 3% spread requirements, with at least 2.281 cycles and spread below .25%. The uniform .3 row comes from R546. Only the strong gradient has three meshes.

## Convergence and fitting sensitivity

For a fixed profile, track and start, let E(h) be the signed discrepancy. The leading model E(h)=E₀+C h⁴ predicts [E(1)−E(1.25)]/[E(1.25)−E(1.5)] = .549925. The finest pair gives E₀ ≈ E(1)+[E(1)−E(1.25)]/(1.25⁴−1). The same expression with ratio 1.5/1.25 gives a consistency check using the coarser pair, sharing the middle mesh.

| Carrier | Change ratio | Fine change minus prediction, ppm | Fine intercept, ppm | Shift from coarse intercept, ppm |
|---|---:|---:|---:|---:|
| Mixed | .5765 to .5781 | +1.63 to +1.72 | −170.61 to −131.96 | +2.76 to +2.92 |
| Uniform | .7096 to .7351 | +13.68 to +15.02 | −146.67 to −88.63 | +23.16 to +25.44 |

The differences survive separating the two signs. At peak from 200 the ratios are .5764 and .5765 mixed, .7100 and .7105 uniform. Individual carrier errors at h=1 differ by 34–37 ppm between signs. A post hoc window sweep (`sweep.txt`) over starts 200–400 and ends 1850–2050 every 25 gives mixed ratios .5732–.5781 and uniform .6668–.7351. Intercepts broaden to −200 to −132 ppm and −207 to −89 ppm respectively. The overlapping windows are sensitivity checks. They provide no independent uncertainty estimates. These are fixed-step spatial extrapolations and cannot establish an intrinsic speed split.

The slow change ratios are .855–1.188 mixed and .134–.281 uniform, far from .550. The corresponding formal finest-pair intercepts span −.846 to −.688% and −.778 to −.579%. A post hoc equal-duration comparison (`matched.csv`) fits both rest and motion on 200–2050. Uniform peak errors become −.610%, −.620%, −.767% in mesh order, reversing the improvement in the table. Mixed yields −.520%, −.568%, −.603%. The h=1 records span 2.100 and 2.151 moving cycles respectively. The equal-duration 400 starts have fewer than two cycles and remain exploratory. A useful next control would hold preparation fixed and independently halve dt, then extend both records with matched endpoints before interpreting a residual.

## Reproduction

The [index audit](audit.md) checks both running binary identities, device address arithmetic and source. All four h=1 moving runs exceed 2³¹ elements per full field array. No indexing issue was found. Use `sh fetch.sh` for completed NPZ files, then `sh analyze.sh` from this directory. The latter uses the R408 Python environment and accepts a PYTHON override. convergence.csv (`convergence.csv`) records each ratio and extrapolation. sweep.csv (`sweep.csv`) records all windows. R546 and R555 archived score tables supply the coarser results, and the script recomputes their matched carrier values from raw traces. The h=1 unperturbed uniform trace is absent, so the R546 zero-width interpolation check was not repeated. No new GPU work was launched in this review.
