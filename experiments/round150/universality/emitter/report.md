# Predicting the time-dependent source before observing the probe

**For the finer lattice the measured scalar force history had correlation .999995 with a prediction made from the launch alone.** The prediction used the packet width and taper, the temporal recurrence of each spatial frequency and the original coupling. It did not use observed force values for its normalization or timing.

![Time histories at two spacings](emission.svg)

## What was measured?

Before introducing a probe, sum the neutral forcing over the spatial lattice on each update. Project four consecutive samples onto the positive near-static temporal mode. The blend's direct term is proportional to the mean weighted squared difference of the filtered field. The restoring force contributes separately. This is the total source before propagation through space. It differs from a potential measured at a distant aperture.

The zero-momentum calculation treats every part of the source as if it had the central spatial frequency. In the coarse γ=.032 run the measured mean was .976039 of that estimate. The corresponding γ=.001 run gave .976036. The effect was nearly independent of coupling strength. Both runs prepared the same predecessor relation for the full momentum distribution. As a result the spatially integrated intensity oscillates, changing the source.

## Independent calculation

For each momentum p we evolved the free linear temporal recurrence at its own vacuum eigenvalue, starting with the central predecessor relation. To calculate the direct scalar force we then integrated the time-dependent squared amplitude times the blended bond eigenvalue and the power spectrum of the tapered initial packet. The formulas in protocol.md use quadratic long-wave dispersion and ignore transverse variation of the magnetic cell. The prediction was frozen after observing the coarse discrepancy and before examining the finer block history.

At ε=1 the calculation gave a mean .975965 of the zero-momentum estimate. On ε=.5 it predicted .971546 against .971567 measured at γ=.032. The mean discrepancy there was .00222% relative, the block RMS discrepancy was .00525 percentage points of the original normalization, and the correlation was .999995. Replacing the actual taper by an infinite Gaussian raised this RMS discrepancy to .314 percentage points. The coarse and finer histories comprised 70 and 140 nonoverlapping blocks before t=56. Their samples are serially related.

Doubling radial quadrature resolution altered any tested normalized value by less than 1.3 × 10⁻⁹. Increasing the momentum cutoff by 50% changed it by less than 1.8 × 10⁻⁶. A successful source prediction alone does not guarantee accurate travel-time, gradient or motion predictions.

At γ=.001 the fine-grid force averaged .971565 of the original normalization with correlation .999995 to the same calculated block history. Both tested strengths therefore pass the frozen thresholds. The weak histories were scored with the same model parameters as the strong ones. Scaling with γ divides out of the normalization.

Run `sh replay.sh` here to regenerate the predictions and scores from the four pre-injection force logs in ../motion. For a portable score-only replay of the checkpoint use `python3 ../checkpoint.py`. The latter uses frozen predictions.
