# Predicting delayed loss on the weak branch

At fixed perturbation norm, directing the perturbation toward the growing mode advanced first 1% E100 loss from 40.790M to 27.485M. The forecast difference was 13.239M, and the observed difference was 13.305M. Zero added noise also lost energy. This distinguishes a long transient from permanent retention for these radial preparations.

| Launch | Forecast M | First sample M | Error | First 100k mean M |
|---|---:|---:|---:|---:|
| Tenfold enhancement | 17.7063 | 18.000 | +1.66% | 18.140 |
| Equal-norm enhancement | 27.1685 | 27.485 | +1.17% | 27.535 |
| Seed 620 | 40.4074 | 40.790 | +0.95% | 40.945 |
| No added disturbance | 51.0599 | 51.045 | −0.03% | 51.180 |

These are R629 radial orig h=1 dt=.05 histories sampled every 5000, compared to the [R662 forecasts](predictions.md). The last two controls use ongoing R657 runs with earlier R641 forecasts differing by under 61 time units from these estimates. The R662 regenerated reference arrays match the R657 inputs to 2.23×10⁻¹⁶ or better. First-sample scores use the median at 5k–20k, four records. With the R657 30k–120k median and 100k trailing mean the largest error is 2.60% rounded upward. R657 controls were already evolving when the enhanced predictions were prepared. These four tests share one profile and model. The tenfold test was exploratory. Cancellation, timestep sensitivity and late curve alignment are distinct tests.

Measurements and reference sensitivity (`first.log`) · [Replay](first.py) · [Late-curve comparison](collapse.md)

## Does a change of onset time also align the curves?

The [forecast-relative comparison](collapse.md) passed for all three shifted records. Over the specified 12M window the E100 root mean squared differences from the tenfold curve were .00492 (equal-norm boost), .00234 (seed 620), .00312 (zero). The largest discrepancy was .01153, below the .03 threshold. Unshifted differences had RMS .0382–.0415. We used the previously forecast time shifts directly. This follow-up was designed after early histories were visible, before the comparison windows ended. It does not independently test a new family of initial conditions.

The first 10% loss times differ by 2.43M after subtracting the forecast 1% times (range 10.11–12.54M, approximately). Thus a common shape in this interval does not imply identical later trajectories. The tenfold dt=.025 first 1% crossing occurred at 17.460M compared with the separate one-mode prediction 16.90M. Curve errors (`collapse.log`) · Threshold records (`results.log`)

![Absolute and forecast-relative curves](alignment.svg)

## Halving the timestep

At dt=.025 the tenfold and equal-norm enhancements first crossed 1% at 17.460M and 26.475M. These are 3.31% and 2.06% later than the [one-mode forecasts](predictions.md) of 16.90M and 25.94M. Halving the timestep advanced the observations by .540M and 1.010M. The dt=.05 cancellation history still retained over 99% at 52M, beyond the 51.045M no-added-noise crossing and the stated target of 40M. The fine-step cancellation has a different predicted ordering.

The dt=.05 cancellation crossed at 65.620M (100k mean 65.680M), 14.575M later than the unperturbed history, versus 40.790M for equal-budget generic noise and 27.485M for enhancement. The illustrative 10% residual estimate 57.680M undershot by 13.8% relative to that estimate. The sign and ordering survive, with no calibrated residual amplitude for this comparison. The generic seeded .025 crossing at 39.605M is 2.08% later than forecast 38.799M.

Coarse cancellation first crossed 10% at 74.465M (100k 74.515M). Both coarse R657 comparisons reached 100M, retaining .8482 unseeded and .8340 seeded relative to their early references.

### The fine-step reversal

At dt=.025 the perturbation designed for cancellation at dt=.05 **advanced** the first 1% loss by 4.740M. Its measured crossing at 50.375M preceded the unseeded 55.115M. The [one-mode forecasts](predictions.md) of 49.63M and 54.71M were low by 1.50% and .74% relative to the forecasts. The 100k smoothed crossings were 50.430M and 55.160M. These results support the predicted reversal from the changing stationary mismatch. A cancellation tuned to one timestep can seed the growing mode at another.

All five fine histories reached 100M. Relative E100 values were .84556 unseeded, .82102 generic, .84156 cancellation, .82587 enhancement and .81090 stronger enhancement. See thresholds and smoothing (`results.log`).
