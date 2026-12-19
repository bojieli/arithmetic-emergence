# R1097 · A blind angular spectrum transfer, with limited timing accuracy

**The two-line spectral prediction passed on both wide-domain polarizations. The separate time-domain period prediction failed.** The estimated beat was 16,892 units against 17,649 predicted. The two measured radial patterns have cosines .9996 and .9960 against the degree-four Coulomb functions, and the upper line alone changes sign between radii 160 and 200. The late displacement waveform across six probes was predicted less accurately by the fixed-source approximation than by zero.

This is a blind transfer in angular degree on a previously studied, selected spherical background. [R1090](../../round1090/source/report.md) motivated a Coulomb approximation from degree three and recorded these degree-four predictions (`prediction4.log`). The [protocol](protocol.md) and input hashes (`frozen.sha256`) preceded all four degree-four simulations. Neither the effective source Q = 11.35/(4π) nor the graph eigenvalue μ = .1727457514 was fitted to these runs. The degree-four perturbation is imposed at t = 30,000 in the linearized equations. Its growth or decay cannot affect the original 125-field core in this test.

## Main transfer test

Measurements (`results.log`) use the interval from 40,000 to 150,000, excluding the endpoint. We took the two strongest peaks in the sum of Hann-windowed powers at radii 120 and 160, then ordered them by frequency. The test required both frequencies below .415747 and within .00012 of prediction, beat period within 6%, weaker component at least 10% of the stronger one, both absolute complex shape cosines above .98 and the predicted signs at 160 and 240. Shape comparisons used six radii from 40 to 240 with relative phase fixed by radius 120.

| Case | Lower ω | Upper ω | Beat | Upper/lower amplitude | Shape cosines | Joint result |
|---|---:|---:|---:|---:|---:|---|
| Prediction | .414580 | .414936 | 17,649 | — | — | — |
| Wide, onset 800 | .414560 | .414932 | 16,892 | .558 | .9996, .9960 | Pass |
| Wide, other polarization | .414560 | .414932 | 16,891 | .560 | .9996, .9959 | Pass |
| Original onset 400 | .414562 | .414943 | 16,511 | .465 | .9999, .9973 | Fail, beat −6.45% |
| Vacuum tangent | .416707 | .416967 | 24,166 | 1.037 | .8802, .2265 | Fail as predicted |

The wide and vacuum simulations have identical printed background energies. The late median phase-space amplitude within radius 300 in the vacuum case is .00742, compared with 26.91 in the wide interacting case. The ratio .000276 clears the predicted upper limit .05. Spectral peaks in this rapidly decaying control do not indicate persistent oscillations.

| Wide run, radius | 40 | 80 | 120 | 160 | 200 | 240 |
|---|---:|---:|---:|---:|---:|---:|
| Lower, predicted | .049 | .454 | 1 | 1.220 | 1.076 | .774 |
| Lower, measured real ratio | .048 | .462 | 1 | 1.191 | 1.024 | .715 |
| Upper, predicted | .067 | .571 | 1 | .682 | −.147 | −.914 |
| Upper, measured real ratio | .068 | .591 | 1 | .617 | −.252 | −1.000 |

The measured imaginary ratios have magnitude below .014. The high cosine can coexist with substantial pointwise deviations, especially near the node. The supplementary shape comparison (`contrast.log`) matters because the degree-three lines with the same principal quantum numbers differ from the predicted frequencies by only .0000021 and .0000012. Those differences are far below the finite-window spacing of .000057. The degree-three shapes give cosines .535 and .075 on the same wide data. The degree-four shapes beat them by over .45 in every interacting case, exceeding the [supplementary .20 target](contrast.md).

## Timing and held-out forecasts

We fit a trend, intercept and one sinusoid to the squared angular phase-space norm within 100 divided by its launch value. Even when the best fit clears R² ≥ .40, its period must also fall within 6% of 17,648.506. All three interacting runs miss the period criterion. The separate fixed-period predictions fit only coefficients on 40–100 thousand and score RMS error on 100–150 thousand. Smaller errors are better.

| Case | Fitted period | Error | R² | Predicted period RMS | Degree-three period RMS | Training mean RMS |
|---|---:|---:|---:|---:|---:|---:|
| Wide | 16,509 | −6.46% | .430 | .002714 | .002932 | .002957 |
| Other polarization | 16,514 | −6.42% | .424 | .002735 | .002948 | .002967 |
| Original onset | 16,420 | −6.96% | .638 | .002131 | .001674 | .001342 |

The wide forecast improves RMS by 8.2% relative to the mean. The smaller domain reverses that result. The norm mixes several lines and apertures weight those lines differently. The observed pair alone does not provide a precise clock. The vacuum trend fit reaches the lowest search bin. The inherited refinement extends past that lower edge and returns an extremely long period with no oscillatory interpretation. The strictly bounded fit likewise fails.

The supplementary signed waveform test (`signaltest.log`) evolved a scalar monopole with the same projected initial data and absorber, with no fit. Across six radii the wide late relative RMS error was 1.078, where 1 corresponds to predicting zero. Fitting a complex gain on the early interval gave 1.116. Restricting to radii 120 and 160 gave .978 and 1.089. The free scalar counterpart matched the free graph projection with late relative error below 10⁻¹⁰. The monopole model captures radial structure much better than absolute phase. Even a .000020 angular frequency error can accumulate two radians in 100,000 units.

## Why the absorber matters

A [supplementary prediction](aperture.md) was recorded during integration before reading the trajectories. The discrete damped Coulomb problem (`exterior.log`) predicts that the amplitude of the upper mode survives at .468 of its initial value after 120,000 units at onset 400, versus nearly one at onset 800. For the lower mode the corresponding factors are .993 and nearly one. These are **model eigenmode factors**, not observed survival fractions.

The direct test uses upper/lower amplitudes at the two fixed theoretical frequencies, comparing windows centered 60,000 units apart. This ratio changed by a factor .855 in the smaller domain and 1.164 in the larger one. The measured double ratio (`ratio.log`) of .734 lies inside the forecast range .55–.85. The isolated eigenvalue calculation predicts .687 and a direct scalar simulation (`scalar.log`) gives .702. Selective attenuation is plausible, though the larger domain also changes the evolving background. Absolute modal damping cannot be inferred from this comparison alone.

## Scope and replay

These results support a finite-time interpretation of the imposed disturbance as exterior waves in the scalar field of a selected core. The test samples two internal projections, one background preparation and a single angular degree. It cannot establish generic formation, unlimited lifetime, nonlinear three-dimensional stability or a clock accurate at arbitrary times. The next discriminating test would predict time-dependent phase from independently measured monopole profiles on a fresh background, with the absorber and probes held fixed.

See [methods](methods.md), finite-window checks (`synthetic.log`), [frozen score](score.py) and [replay script](analyze.sh). All runs were local CPU simulations. Main and supplementary hashes verify.
