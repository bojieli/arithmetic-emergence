# R844 partial holdout · W kicks .25, .40 and .48

The four files in the forecast commitment (`../forecast.sha256`) verified before scoring. These are the first three records available. The .10 case was absent. No new parameter was fitted to the records. All errors here are prediction minus measured rate ratio. R841 uses the causal R796 ratio over 40–200 as primary. R844 separately uses the retrospective Hilbert ratio. The measured centroid velocity is shared.

**With the original mass-plus-kinetic tracker the square root gives the best one-scale predictions.** Under the original .003 maximum rate-error threshold both square root and fourth-order approximation pass with matched W .50 calibration. The affine-in-squared-speed law fails, particularly at k=.48. Changing velocity tracker can reverse the ranking of the first two laws. The physical interpretation is constrained by low projected retention on both high kicks.

| W kick | v | Causal rate ratio | Retained fraction | Fixed square root error | Anchored square root | Anchored fourth | Anchored affine |
|---|---:|---:|---:|---:|---:|---:|---:|
| .25 | .281989 | .918634 | .9202 | −.000017 | −.000121 | −.000553 | −.002417 |
| .40 | .399944 | .828343 | .8301 | −.000148 | −.000379 | +.000552 | +.003122 |
| .48 | .443477 | .783620 | .7815 | −.000160 | −.000459 | +.002452 | +.009159 |

Fixed means using u=.713625356 with no fitted rate parameters. Anchored means scaling the argument of each law separately to match the W .50 boost, as in [R841](../report.md). For R844's Hilbert clock the three fixed square-root errors are −.000137, −.000569 and −.000573. The Hilbert ratios themselves are .918753, .828764 and .784033.

| Equal calibration | Square root RMS | Fourth RMS | Affine RMS | Exp RMS | Reciprocal RMS |
|---|---:|---:|---:|---:|---:|
| Fixed speed | .000126 | .002989 | .015985 | .028257 | .038057 |
| W .50 boost | .000351 | .001486 | .005758 | .010723 | .014893 |
| One scale on six boosts | .000457 | .001507 | .006365 | .012040 | .016931 |
| Two terms on six boosts | .000495 | .000499 | .000602 | .001924 | .003468 |

With two parameters the leading RMS difference is only .000004. The two-parameter affine form also has maximum error .001012. The higher-speed records improve rejection of a strictly quadratic rate for the tested one-scale choices. They cannot isolate a unique all-orders law.

## Sensitivity and the launch forecast

The square root wins 53/57 variants with no fit. With W .50 calibration it wins all 15 original tracker variants, all 12 interpolated midpoint variants and 6/30 displacement-only velocity variants. The fourth-order model wins the other 24. At .48, replacing the kinetic center speed .443477 by mass-displacement speed .445011 with unchanged moving phase shifts the anchored errors to −.002169 for square root and +.000840 for fourth order. This isolates sensitivity to speed estimation. The phase at an alternate path is unavailable. The maximum .003 threshold holds in 51/57 variants for anchored square root, 57/57 for anchored fourth and 0/57 for anchored affine. These are correlated processing choices applied to the same records. Breakdown (`sensitivity.txt`)

The initial empirical launch formula predicted v=.281773, .401392 and .449219. Its unconditional anchored square-root rate errors are +.000010, −.001757 and −.006920. At .48 the error from using predicted speed in place of measured speed accounts for −.006461 of the −.006920. The independent weak-dispersion forecast performs worse, with .48 velocity error +.016031 and rate error −.018844. The prospective rate prediction from the kick alone fails the .003 tolerance at .48 even though the conditional clock prediction passes.

All forecasts and errors (`holdout.txt`) and variant rows (`holdout.csv`) are snapshots before .10. From the parent models folder run the local Python interpreter with `sensitivity.py partial/holdout.csv` to reproduce the split. The primary [holdout scorer](../holdout.py) rereads all available files, so the live ledger can grow independently.
