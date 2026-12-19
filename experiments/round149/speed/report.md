# A clock that computes has a preparation-dependent rate

The 44 clean trajectories in the [protocol](protocol.md) cross two interactions, two pulse settings and eleven launch momenta. For γ = .032 and both inputs 2, all eleven first labels were 4 with no wrong single readings. The detector tracked the motion with delayed observations. These are deterministic comparisons in the axially varying system.

At time 30 the resting encounter already lags an isolated reference by .00624375 despite negligible motion. At k = .025 the moving encounter lags by .043843 for a predicted .038319. At .10 the lag is .584148 for a predicted .583819. The improvement cannot by itself distinguish a velocity effect from a sender effect.

We invert each reference's full monotonic phase history. With no incident waves in the reference, four of ten moving endpoints lie within half the gap between the exact and quadratic predictions. With matched incident waves, all ten recover 98.25–99.35% of the predicted delay and zero resolve that gap. Endpoint RMS errors against the two formulas interchange order, from .00324 and .00561 to .00313 and .00194. These are descriptive errors. The opposite directions share a design and do not provide independent random repetitions.

## Exploratory subtraction

[Additional analysis](offset.py) subtracts the stationary encounter lag as a constant from each reading with the isolated reference. The remaining sender contribution, measured against an isolated moving control, is at most .000228 in magnitude. The quadratic prediction now has smaller RMS error. Subtracting the isolated moving control's deviation from the square root at every speed improves the count to eight. That last operation supplies the target law and each test velocity. It measures how nearly the two errors add and cannot validate the law. A predictive calibration must exclude the moving test tracks.
