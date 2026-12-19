# Recovering twelve labels from a local detector

One coherent detector per ring recovered all twelve tested labels by comparing the two passages at a common time. Using each pulse's own peak time recovered ten labels on the finest spatial grid at the default step. A quarter-unit detector offset cut common-time performance to six or seven correct. Subtracting the phase difference at launch restored all twelve.

## What the observer gets

Run the same compact logarithmic packet as in the circuit study. The internal period is $12n^2$, spacing on the base is $1/n$ and the mixed-derivative coupling is 1/2. Two separate launches at velocities +0.5 and −0.5 start with equal phase at the origin. The known ring lengths are 27 and 28. A preparer who knows the harmonic r initializes the two fields. The task is to read it out given the candidates zero through eleven and calibrated apparatus.

For each launch the local solver outputs the complex field at a fixed detector at time zero and between times L and 3L. A detector away from the origin also records a launch value. This broad gate uses knowledge of nominal travel time 2L. No center of intensity, shape or velocity estimate enters the local decision. We simulate three detector positions in the same run but analyze each separately. A second executable independently repeats the previous global centroid measurement for comparison.

Take the maximum local intensity in the gate. For interpolated peak time, fit a parabola to this sample and its two neighbors. Read the complex field with four-sample cubic interpolation. For the common-time method read both records at the arithmetic mean of those two interpolated times. A simpler version uses the fixed nominal time 2L. These measurements require phase coherence and a common time reference between the launches.

The prediction for the signed phase difference on ring L is
$$
D_L(r)=-2Ln\arctan\left[\tfrac n2\sin\left(\frac{2\pi r}{12n^2}\right)\right]\pmod{2\pi}.
$$
Choose the label minimizing the sum of the two squared wrapped residuals. This uses the same dispersion calibration as the previous experiment. In the continuum the lengths give the label modulo four and modulo three, respectively, up to known signs.

## When timing obscures phase

| Spacing | Separate interpolated peaks | Global centroid | Local common time | Maximum common-time error |
|---|---|---|---|---|
| 1/4 | 6 of 12 | 12 of 12 | 12 of 12 | 0.01184 rad |
| 1/8 | 7 of 12 | 12 of 12 | 12 of 12 | 0.00471 rad |
| 1/16 | 10 of 12 | 12 of 12 | 12 of 12 | 0.00088 rad |

At spacing 1/16 and step 1/64, the opposite launches with r = 9 on length 27 had a local peak-time difference of −0.230685. Their phase slopes were both about 4.89 radians per time unit. Reading at different times therefore adds about −1.128 radians, consistent with the observed difference of −1.127925 from the common-time result. The two global centroid times differed by only 0.000927. Separate local peaks misidentified 9 as 6 and 10 as 0. Rounding to the nearest sample gave the same success count.

Halving the time step at this spacing improved the separate peak method to twelve correct, with maximum phase error 0.31582 radians. Its result is sensitive to numerical propagation. The maximum common-time error fell to 0.000289 radians. The nominal-time rule also recovered all twelve at every tested resolution, with maximum phase error 0.000675 radians at the default finest-grid step. The common-time experiment measures a phase comparison during passage, without claiming the two arrivals coincide.

## Moving the detector

At spacing 1/16 and the default step, detector coordinates +0.25 and −0.25 yielded six and seven correct common-time readings. Separate local peaks gave zero correct for both. The carriers have different spatial gradients. The offset therefore adds an initial phase difference that persists during transit. Subtract the local phase difference measured at launch from the common-time difference. This yields twelve correct at either detector, with worst absolute phase residual below 0.000915 radians. The subtraction also cancels a constant relative phase-origin shift provided it stays fixed between launch and passage.

## Noise sensitivity

Use 200 synthetic repeats per label with fixed random seeds, totaling 2,400 attempts per condition. Add independent Gaussian phase errors to each individual reading. With standard deviations 0.05 and 0.2 radians the central detector common-time rule recovered 2,400 and 2,373 labels, versus 2,400 and 2,372 for the centroid benchmark. At +0.25 the corrected method recovered 2,400 and 2,214 because it uses two more noisy readings per ring.

Separately approximate independent time-reference errors per return by multiplying Gaussian jitter by each local phase slope near the common time. With jitter standard deviation 0.05 time units and exact phase, the central common-time rule recovered 2,363 labels. Adding phase errors of 0.05 radians reduced that to 2,360. This first-order jitter model assumes fixed sampling and only changes the reported phases.

A different stress test adds independent intensity noise with standard deviation 0.01 per sample in a one-time-unit neighborhood on either side of each clean peak. It assumes a coarse gate has already located that neighborhood and keeps phase measurements exact. Repeating peak selection and interpolation under this noise gave 1,046 correct with separate times and 2,400 with the shared time. These tests reuse simulated fields. They do not quantify errors from losing phase synchronization, missing the entire pulse, or uncertainty in the coupling.

Run python3 run.py alongside local.cpp and benchmark.cpp. The 192 local traces and independent centroid comparisons, plus the synthetic-noise summaries, reproduced byte-for-byte. Results contain trigger and phase diagnostics for each pair.
