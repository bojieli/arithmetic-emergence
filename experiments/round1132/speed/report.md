# R1132 · Speed .5 exposes the width-dependent timing failure

| k=2 width | 70/φ | 70 |
|---|---:|---:|
| Median late energy in R100, R70, R100/φ as % launch | 82.78, 79.66, 78.75 | 62.53, 59.28, 58.46 |
| Late carrier amplitude CV | .10588 | .08019 |
| Minimum scored amplitude / launch | 2.167 | 2.133 |
| Same-lab slope error ppm | −39.91 | +1335.09 |
| Matched-age slope error ppm | −17.67 | +86.19 |
| Full inverse error ppm | −17.10 | +79.37 |
| Worst signed inverse error ppm, ≥1000 | −31.41 | +855.60 |
| Worst absolute inverse error ppm, ≥3000 | 22.05 | 442.63 |

The scaled launch passes all 11,744,281 windows. Its worst occurs on 3722–4878. The wider preparation fails on 67,703 windows (0.5765%), 32 low and 67,671 high. Its worst is 2393–3548. No longer window of ≥3000 proper units fails in either arm. All phases advance monotonically and both current checks pass 21/21. At v=.3 the maximum discrepancies were 18.79 and 404.07 ppm. The width ordering of maximum errors survives at the new speed, but the universal 500 ppm forecast fails. So does the predicted ordering of late amplitude CV. The late interval samples a different proper age at the two speeds.

The wider launch changes energy and internal action along with width. The failed timing test is conditional on a prescribed detector path and calibration at finite h1 dt.05. The overlapping windows are a deterministic scan. They do not yield independent statistical trials. Spatial and temporal refinement are needed to separate physical and numerical excursions.

## Energy check and replay

The continuum integrals give 9.99023295 and 42.29807993, exceeding observed launch energies by 147.82 and 171.37 ppm of the corresponding continuum values. Both exceed the earlier R1124 diagnostic tolerance of 100 ppm, so score.py reports those differences and uses R1140's independent discrete calculation as the implementation check. It predicts 9.988756154744 and 42.290831341540, agreeing within 4×10⁻¹³ relative. The difference concerns the launch gradient stencil and quadrature. It does not bound the accumulated timing error. The width and velocity tests use the original R1124 phase decoder, positive chirality and minimum amplitude gates. Run bash replay.sh using R1124 and R1128 compact rest and moving data as .3 comparisons.
