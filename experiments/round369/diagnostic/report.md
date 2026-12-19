# A uniform local field approximation overstates the clock slowdown

The [moving-packet experiment](../motion/report.md) found larger rate shifts than a speed-only formula predicted. Could the local scalar level account for the difference? **The simple local formula overshot the slowdown. A stationary calibration using several properties of the field reduced the error, with appreciable sensitivity to the fitted variables.**

## What changed

We repeated the same three-dimensional rule and recorded the full local field around the moving center. The primary readout here is the phase interpolated to that point. The original moving aperture supplies a comparison. We varied initial matter amplitude, scalar level, radial width and momentum quadrature. The 76 trajectories include repeated controls from the original motion experiment. Forty moving preparations with altered initial conditions form the main comparison. All forty retained the original concentration criteria. Their smallest point amplitude during any record was at least 74% of the corresponding initial value.

The [calculations](methods.md) use the measured phase gradient, scalar and envelope curvature. They predict a local oscillation frequency from the free dispersion or the dispersion of a uniform scalar background. Following the moving center subtracts the product of local speed and phase gradient. The curvature extension estimates a spatial second difference of the envelope. The fitted calculation corrects the scalar estimate using summaries of the local and global field during the same interval. This comparison tests conditional estimates. Knowing the initial field alone would not supply those summaries.

## Results

For the original R=20 launch at gradient 0.15 the local scalar changed from −0.185 at rest to −0.305 in motion. The late measured gradient was 0.154. The point rate ratio was 0.93977. Speed alone gave 0.97231, the uniform scalar calculation 0.85382, and its curvature extension 0.87437.

Across the 40 altered moving preparations, the median absolute error in ratio units was 0.02052 for speed, 0.02619 for free dispersion, 0.03981 for local scalar and 0.02968 with the curvature term. The analytical alternatives all failed the planned median improvement test. The scalar estimate worsened all forty cases and curvature improved only three relative to speed. In the six dispersed free controls the curvature extension worked well, with median error 0.000196 against 0.000685 for speed.

![Errors for held-out moving packets](diagnostic.png)

## What stationary calibration adds

Ten stationary R=16 records trained a seven-feature ridge correction. There are nine distinct initial states, because the dispersion-adjusted momentum equals the original one at rest. That shared preparation carries double weight. No moving record or R=20 record supplied a training frequency.

The correction reduced absolute ratio error relative to the speed formula in every one of the forty altered moving cases. Its median was 0.00668. Restricting evaluation to the twenty altered R=20 cases gave a median of 0.00764, maximum 0.01324 and twelve errors below 0.01. The corresponding absolute stationary frequencies were easier to estimate. Across the ten nonlinear R=20 rest records the median relative frequency error was 0.000589, compared with 0.00865 for the twenty altered moving records.

The small training set limits interpretation. In secondary sensitivity tests, leaving out one training record moved the held-out median ratio error between 0.00413 and 0.01133. Removing curvature from the fitted features raised it to 0.02181. Removing both breathing descriptors improved it to 0.00508. Removing only the scalar as a fitted feature while retaining the analytic scalar term gave 0.000822. These alternatives were examined after observing the outcomes and cannot identify a unique explanation. The [longer study](../persistence/transfer.md) separately specifies their use at later times.

These findings do not establish a universal time law. A locally uniform approximation omits spatial gradients of the nonlinear coefficients and interactions among harmonics. The empirical estimate uses same-window summaries and several correlated observables. [The phase budget](../phasebudget/protocol.md) tests which force terms actually contributed.

[Protocol](protocol.md) and [replay](replay.md)
