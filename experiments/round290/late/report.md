# The fourth-order signal develops after a long delay

**On one carefully selected resonance, three freely launched waves eventually produced the response predicted for a launch with extra harmonics.** At 131,072 periods the measured signed response was 0.65% of the prepared forecast. At 1,642,863 periods it reached 100.70%. Comparing two direct measurements at that endpoint gives 100.76%. The absolute effect was only 1.79 billionths of initial free quadratic energy.

![Delayed response of three freely launched waves, compared with the prepared solution](late.png)

## Why the timing matters

Twice the spatial index of one long wave and the indices of two short waves sum to zero. Their four temporal phase advances nearly complete a turn each period. A quadratic interaction first produces pairs of waves. The pair formed from the long wave has a second harmonic very close to its own natural frequency. Starting that harmonic at zero produces a transient that initially cancels most of the predicted response. Its phase changes slowly enough that a short experiment can miss the effect.

The forecast used the actual finite-ring dispersion and the fourth-order expansion. It fixed the endpoint at the first zero of the dominant sinc contribution before any of these long measurements. This was a test at one predicted time with 53 additional readouts, including launch. We used six conditions with twelve sign choices each. Every trajectory evolved 6,571,452 ticks. The [protocol](protocol.md), [equations and measurement](methods.md) and [replay instructions](replay.md) specify the design and calculations.

## Tests against the original forecast

At input amplitudes $10^{-7}$ and $2\times10^{-7}$, the greatest absolute discrepancies over the entire sampled history were 0.73% and 2.54% of the respective forecast peaks. Both primary tests passed the 10% limit and had the predicted sign. Doubling all three inputs gave 16.255 times the endpoint response. Fourth-order scaling predicts 16. The prepared control itself had a maximum discrepancy of 0.0555%.

Changing the product phase to cancel the predicted endpoint left −2.75% of the primary prediction. Its earlier transient was visible, with a worst error over the history of **14.2% of that transient's own predicted peak**. The 10% endpoint null criterion passed. Applying the primary whole-history criterion to this extra phase would fail. Shifting the short-wave pair by three index units while keeping the spatial sum fixed left 0.036% of the primary endpoint prediction.

With cubic coupling set to zero, the largest individual relative drift was $8.30\times10^{-12}$. The largest signed control signal was $6.67\times10^{-12}$ of initial energy. Twenty times that value gives the declared resolution floor of $1.33\times10^{-10}$. Both primary signals clear the floor. **The phase-null endpoint residual and the detuned signal are unresolved.** The early free-launch ratio is also descriptive, with the measured numerator below this floor. Its observed value is compatible with strong suppression.

## Scope

On the lower-amplitude primary trajectories the maximum raw relative excursion was $9.76\times10^{-9}$. The largest homogeneous kinetic term relative to the initial all-positive launch reached $7.96\times10^{-9}$. These quantities can exceed the signed response because the detector cancels common contributions. The follow-up [mean displacement calculation](../../round291/drift/report.md) explores a possible phase shift while preserving this original forecast.

The finding concerns a specific diagonal invariant sector, one mixed-scale resonance, a fixed spatial grid, prescribed temporal coefficients and weak coherent launches. It demonstrates a delayed fourth-order contribution to the change in a free quadratic observable. It does not establish an exact energy for the interacting model, prove secular growth at fixed amplitude for arbitrary times or describe generic broadband initial conditions.
