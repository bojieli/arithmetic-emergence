# A nonlinear boost under heterogeneous propagation

All 32 evolutions completed. For a prepared speed .5337, the predicted proper-age fraction is .66282902. The initial states use [R740](../../round740/covariant/report.md)'s complete Lorentz-transformed data, including the uniform internal component, at amplitude .03. Spatial heterogeneity is static. All 125 fields propagate with their original nonlinear potential. We sample raw complex phase along the supplied worldline. The reference uses the stationary center phase over the corresponding proper ages, obtained by ninth-degree spline interpolation on unwrapped phase. Spatial interpolation uses all 1000 taps.

| Species, h=.002 | Frames 16–64 matched | Same laboratory ages | Frames 0–80 matched |
|---|---|---|---|
| 1 | .66287468 | .64527936 | .66284475 |
| 2 | .66282395 | .67182677 | .66281554 |

Both pass .001. Using dense CPU resting references changes the four matched ratios by at most .000006. Maximum differences from the uniform control over both states and species fall from .01475 to .00115 radians in phase, .000351 to .0000483 in envelope and .000235 to .0000255 in scalar displacement. Each decreases at each refinement. Scores (`results.log`) give matched, same-lab and dense rates for each interval.

The two clocks drift in their own rest histories. Matching the ages is crucial. This checks approximate covariance of a family of solutions. It assumes the boost, trajectory, phase calibration and time coordinate, and the initial packets are spreading. No autonomous clock or universal gravity follows.

The first staging run failed while writing a nonseekable pipe before producing any usable trajectory. The corrected version writes bytes and covers all 1000 detector taps. All scored outputs come from r741b. The scorer validates every initial detector value against the independently loaded input.
