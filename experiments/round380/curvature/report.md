# Local shape and clock rates

The first strong clock gives a small average discrepancy with the curvature model. The time history shows why this is insufficient. Its prediction errs in opposite directions during different parts of the same trajectory. The second strong clock gives a worse mean prediction. This calculation provides no general explanation of the preparation effect.

## 120% amplitude at carrier speed .31

Both initial trajectories and their stationary controls reproduced the original 82 output columns exactly. A second implementation of the local phase signal using the sampled cross sections agreed within 7×10⁻¹⁴. Compare results.txt with windows.txt. Rates below are ratios relative to the late resting rate, using the point readout.

The first clock's late fitted residual fell from .003199 to .000412 using curvature. The time-dependent RMS fell from .004983 to .004661. The curvature-corrected residuals were +.001701 in ticks 210–315 and −.003198 in ticks 315–420. Including longitudinal phase slip reduced the full late fit to −.000132 but increased the time-dependent RMS to .005082, slightly above the original. Cancellation across time matters. The full fit is a least-squares slope, not the average of the segment slopes.

For the second clock, curvature increased the residual from .004542 to .007151 and time RMS from .005916 to .008214. The phase slip adjustment reduced the curvature residual to .006460. Both choices of spatial stencil and both definitions of amplitude agree on which strong clock improved. This second clock fails the stationary retention test.

## What was measured

Writing a scalar wave as R exp(−iφ) in the leading continuum equation gives

    I = (∂t φ)² − |∇φ|² = m²(1+S)² + (∂t² R − ∇² R)/R.

We measure R from a counter harmonic of q+i p/m. It shares its quadratures with the clock signal. This approximation need not satisfy the continuum equation exactly. The slip diagnostic uses the spatial phase gradient k along the trajectory and substitutes [√(I+k²)−vk]/√(1−v²) for √I. The calculation ignores transverse phase gradients. It is a contemporaneous test of whether shape explains the residual, not a forecast from initial data. The fit uses the final half. Derivative RMS ends 15 samples earlier to avoid endpoint extrapolation. Motion for the proper-time sum is measured by differencing smoothed positions. The derivatives inside the amplitude equation are local polynomial derivatives.

The independent review checked spatial indexing, signs and chain rule. The early and late subintervals and slip RMS are exploratory diagnostics. The standard amplitude results follow below.

An independent reviewer found an important scoring sensitivity. Ending the time RMS window at tick 389 instead of 405 increased the first clock's RMS from .003964 to .004800 after correction, a 21% deterioration. We reproduced it in windows.py. The change avoids another 16 samples near the boundary of the nested smoothing operations. Both windows are reported because this check was chosen after seeing the results. The modest time-resolved improvement is fragile.

## Standard amplitude

All four additional replays reproduced the original output. At standard amplitude the first species' late fitted residual dropped from .000604 to −.000070. The time RMS dropped from .001521 to .000930, also improving with the shorter window. The second species' mean residual changed from −.000381 to +.000005 while its RMS worsened from .002246 to .003595. The average can be close to zero despite significant errors during the run. Adding phase slip worsened the fitted residual magnitude at standard amplitude for both species. These predictions use the instantaneous evolving packet, so their success would still not establish an independent clock law. Run bash reproduce.sh against the archived eight trajectories to check all results.
