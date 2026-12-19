# Blind R1263 tangent forecasts

The three [input definitions](../blind/wave.py) feed the corrected R1257 tangent with the scale-one R1249 equilibrium, X=44, h=.25 and dt=.0625. At radial coordinate r supply unit tangent data rδρ=c I(r/c)/2 and rδρ_t=c P(r/c)/2 for prescribed pulse P and primitive I. Both clocks have zero initial perturbation. Their co-rotating forward ages come from [the R1250 linearization](../../round1250/susceptibility/report.md) at r=h. The saved e is .02 times the unit tangent age minus .02 I(t), in ordinary then central order. This predicts half the difference of nonlinear positive and negative residuals. No nonlinear outcomes were inspected.

Each NPZ has t from 0 through 3072 inclusive in .5 increments and e with shape (6145,2). RMS predictions over the 3745 observations from 1200 through 3072 are

| Case | Ordinary | Central |
|---|---:|---:|
| unequal | .02281390 | .00852809 |
| balanced | .03710651 | .01151310 |
| rapid | .00319515 | .00311842 |

The largest absolute scaled linear charge diagnostic is below 1.04×10⁻¹³. The input hashes (`inputs.sha256`) and forecast hashes (`forecast.sha256`) are frozen. Verify with `shasum -a 256 -c forecast.sha256` and `shasum -a 256 -c inputs.sha256` here. The optional `sh replay.sh` recomputes all forecasts and overwrites outputs, so preserve the originals before replay. Log ordering can differ because two local CPU workers run concurrently.
