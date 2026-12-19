# Predicting the drift of both signs from weak simulations

The [protocol](protocol.md) specified three new waveforms. For each history we ran opposite signs at 1/20 amplitude, saved the two predicted coefficients (`forecast.sha256`), verified their hashes, and ran the stronger simulations. A separate undriven simulation calibrated each grid. We took half the difference of the weak age errors times 20 and half their sum times 400. The first term reverses with the incident sign and the second stays the same. Both terms use the full 25-label dynamics.

## How accurate were the forecasts?

Relative errors pool both readings and all 3,745 observations between 1200 and 3072. Divide the Euclidean norm of the forecast error by that of the measured drift. The first two columns pool both signs as well. The next two score each sign separately at h=.5. The last column shows the worse of the two signs at h=1.

| Input | Linear only | Both terms | Positive multiplier | Negative multiplier | Coarse worst |
|---|---:|---:|---:|---:|---:|
| Wide | 22.97% | 13.06% | 17.07% | 11.03% | 18.28% |
| Opposed | 61.25% | 1.81% | 1.35% | 3.46% | 3.46% |
| Irregular | 40.32% | 1.20% | .94% | 2.13% | 2.30% |

All six forecasts passed the preselected 20% bound on both grids. The wide input has negative weight, so a positive multiplier produces a negative pulse. The even component alone is poorly approximated for that history, with 55% relative error at h=.5. The pooled score can conceal errors in small components.

## Were the clocks accurate?

No history met the original timing requirements. Across both signs and both readings including their difference, worst interval errors were 553, 626 and 713 ppm and maximum accumulated errors were .15241, .11274 and .18995 respectively. A predictive model of a clock's drift and a clock that follows the prescribed time are separate achievements.

This test used a weak simulation of each same waveform on each grid. It tests amplitude extrapolation in one baseline preparation. It gives no cost advantage over a direct simulation and no guarantee about unseen waveforms, arbitrary clocks or general relativity. The two grids vary spatial and time steps together.

Results (`results.txt`) list history, grid, odd relative error, linear-only pooled error, quadratic pooled error, positive error, negative error, even relative error, worst rate in ppm and maximum age error. Use sh replay.sh to rescore or sh replay.sh full to regenerate the trajectories. The [figure data script](trace.py) exports the first reading for the positive multiplier. The article displays 24-unit block averages for readability. Scoring uses the original cadence.
