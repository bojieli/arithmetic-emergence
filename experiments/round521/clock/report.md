# R521 | A second clock on the same trajectory

**The two strong kicks favor radial slowing over an unchanged radial period. They cannot establish a common limiting speed at the precision of the carrier clock.** The mixed radial inference agrees with the carrier to about 1% and the pure one differs by 3.5%. The latter difference is comparable to variation from changing the trend and window. More seriously, dividing amplitudes by the same-age rest control can manufacture a large period bias when both signals are weak.

## Inputs and estimator

Only the R503 reductions in R518/breath/r503_3,4,5 and independent R513 rest periods enter. No additional R518 trials were used. This is a retrospective sensitivity test. R503 h=1.5 dt=.05 axial orig trajectories provide positions and carrier phase at integer samples. The rest radial periods from the R513 tangent measurement are 707.2311 mixed, 731.7946 pure, 1731.77 weak. We use the unwrapped rapid carrier phase, not a norm-based reconstruction.

Fit v from position slope, r_f from moving phase slope divided by the same-age resting slope. Fit the log amplitude ratio to a trend plus a free sinusoid, searching periods 300–3000 without velocity or carrier phase information. Set r_r=T_rest/T_fit. For either ratio, c=|v|/√(1−r²). A ratio ≥1 has no finite real c at a nonzero v under this model. Baseline t=200–2050 with linear trend. R² measures the fraction of variance remaining after trend that the sinusoid removes. The two readouts share trajectories and internal dynamics. Different kick speeds also change the excited state.

| Profile, preparation | v | Carrier c | Radial T | Cycles | Radial c | R² free | R² carrier c | R² unchanged period |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| mixed strong | .434876 | .999553 | 787.06 | 2.35 | .9910 | .99741 | .99735 | .79488 |
| pure strong | .434677 | .999558 | 806.38 | 2.29 | 1.0349 | .99412 | .99327 | .85228 |
| mixed slow | .096225 | .999585 | 710.79 | 2.60 | .9634 | .57545 | .57545 | .57512 |
| pure slow | .096199 | .999800 | 726.19 | 2.55 | undefined | .47810 | .47647 | .47746 |
| mixed boost | .499681 | .999797 | 772.31 | 2.40 | 1.2437 | .95700 | .92105 | .82321 |
| pure boost | .499498 | .999658 | 794.16 | 2.33 | 1.2858 | .68091 | .63992 | .60110 |
| weak strong | .442145 | .999588 | 1999.38 | .93 | .8847 | .99920 | .99878 | .98922 |
| weak slow | .098163 | .999836 | 1809.84 | 1.02 | .3379 | .71867 | .71816 | .71801 |

A carrier-implied radial period (T_rest/r_f) costs .000061 and .000850 in partial R² in the two strong kicks. The unchanged periods cost .203 and .142. Amplitudes and phases were refit at each trial frequency. For both slow kicks the fit scores scarcely distinguish these predictions. Pure slow fails the R²>.5 screen. Both weak traces fail the two-cycle minimum. Neither threshold is a lifetime or precision criterion.

## Sensitivity of inferred c

Six windows and constant, affine and quadratic trend choices are prespecified in protocol.md. These are deterministic sensitivity envelopes, without an iid statistical interpretation.

| Core, strong kick | Carrier across windows | Radial, affine windows | Radial, all windows and trends | Radial, strides 2,5,10 with every offset |
|---|---|---|---|---|
| mixed | .999410–.999606 | .9788–1.0092 | .9788–1.0097 | .9900–.9915 |
| pure | .999309–.999668 | 1.0121–1.0563 | .9548–1.0715 | 1.0342–1.0358 |

The envelopes include shorter windows with fewer than two cycles as deliberately adverse tests. The affine pure estimates all lie above unity. Varying trend alone on the baseline window gives 1.0349–1.0385. Consequently the point discrepancy should be retained, though it does not by itself show a distinct clock law. Replacing peak with centroid gives .99165,1.03571. Moving-only log norm gives .98723,1.0274. Adding a nuisance carrier phase sinusoid at the measured radial period changes the rapid estimates to .999510,.999482. Even the rapid readout has a small systematic departure from unity. The repeated shorter mixed output is identical over 200–1500 and supplies no independent replicate.

Rest period sensitivity follows d log c/d log T_rest=r²/(1−r²) at fixed T_fit, with equal and opposite sensitivity to log T_fit. An extra unit of rest period changes the strong mixed and pure estimates by +.00593 and +.00667. Refitting the rest tangent over the *shorter* ages corresponding to the moving window using the measured carrier ratio gives 709.99 and 728.50. These shift inferred radial c to 1.0077 and 1.0138. This follow-up is a diagnostic using carrier information, not an independent estimate. For mixed slow the same one-unit rest change moves c by .173. Its cadence sensitivity spans .678–2.376 and three of 18 window/trend choices have no real c. Further moving-grid refinement is outside these archived traces.

## The boost control reveals a readout artifact

The mixed boost's log moving amplitude alone has period 815.99, R²=.9884, inferred c=1.0018. The rest log amplitude alone has period 708.21, R²=.9813. Their fitted amplitudes are .000790 and .000527, comparable and both far below the strong-kick .043. Subtracting the rest oscillation in laboratory time leaves a superposition. Fitting that ratio with one sinusoid yields c=1.244 despite high R². The same effect shifts pure boost from c=1.1205 to 1.2858, with only .664 R² in moving-only data.

For mixed boost, a rescaled copy of the rest log norm at carrier-dilated age explains .976 of detrended variance, versus .028 at equal age. The fitted multiplier is **negative**, −1.51. This confirms frequency alignment with sign reversal rather than identical internal trajectories. Pure boost only reaches .320. A reliable radial clock comparison should isolate the excitation with signed perturbations or a separately controlled rest oscillation. The current boost residual does not justify a speed discrepancy claim.

Replay with `sh run.sh` in this folder, Python with NumPy and SciPy. fits.csv retains every fit, summary.txt the variation ranges, follow.txt the rest-template and short-age diagnostics. CPU only.
