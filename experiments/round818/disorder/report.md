# Nonlinear clocks survive four open random walks

All 20 histories completed. With smooth, uncorrected launches, the maximum absolute rate discrepancy from the harmonic-mean speed falls from .002886 at h=.04 to .001653 at h=.02, and the lowest R40 projected retention rises from .9187 to .9605. Each walk improves on both measurements. The raw balanced control at h=.02 gives .000463 and .9993. The four inferred speeds at h=.02 are .71621–.71690, systematically higher than the limiting .71277. The narrower window also passes. See scores (`latest.log`) and walk validation (`walk.log`).

The walk is fixed along the axis with no exact periodic balancing in the simulated domain. The initial contraction and radial coefficient still use the harmonic mean. This result concerns a nonlinear clock under a supplied random spatial law. The branch analysis in [R815](../../round815/disorder/report.md) explains why a passing average can hide differences between individual waves. Four seeds cannot characterize rare failures.

The second group of fine runs encountered a duplicate pilot filename. After confirming those workers had exited and no fine output existed, [recovery](recover.sh) reused the five-line pilots and launched only the missing fine trajectories.
