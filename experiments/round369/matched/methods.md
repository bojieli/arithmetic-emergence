# Holding the late speed fixed

Use the [R369 launch and readout](../motion/methods.md) on a 340-site box in each direction, R=20 and step .25. The three initial preparations multiply the matter field and momentum by a and the scalar profile by $a^2$ for a=.8, 1 or 1.2. This changes the self-field and the initial energy. The phase gradient remains the only parameter varied within a preparation.

## Selecting the gradient

Target the least-squares W speed over model times 123 through 246. For each preparation fit $v(k)=v(0)+c_1k+c_3k^3$ using three existing diagnostic measurements at k=0,.10,.15. Solve for k and launch three pilot gradients, the fitted root and two neighbors .007 above and below. Measure the three speeds. Fit a quadratic in k across those three speeds and find its in-bracket root for the target. Use that new gradient for a separate integration starting at time zero. The calibration code reads only time, action and W first moment. The confirmation runs retain additional local samples, which do not enter the evolution. Trials that are close in gradient can also be close in their deterministic outcomes. They are not independent statistical replications.

## Reading the clocks

The principal rate is the late slope of the unwrapped aperture phase. Each denominator is the rate of a separately launched stationary packet at the same density and size. Two alternate measurements use the central point and a gradient-corrected aperture. The estimated speed uses the first moment of the positive action density. It does not use measured phase.

The reported acceleration is twice the quadratic coefficient from a fit of W position against elapsed time, centered in the selected interval. For local diagnostics fit position, phase and rest phase on the same nine overlapping windows of 41 samples each. Window centers run from 143 to 223 at ten-unit intervals. The local variation is the RMS deviation of these slopes from the single late-window speed. Local comparisons pair windows from different preparations at the same target if the local slopes differ by no more than .002. These windows overlap and can occur at different times. Counts should not be interpreted as independent trials. Each preparation can still have different acceleration and internal evolution.

Additional frequency estimates apply the [stationary diagnostic fit](../diagnostic/methods.md) to the recorded local field at the six selected gradients. The model alternatives and observables are those from [the temporal transfer check](../persistence/transfer.md). The comparison reuses diagnostic rest summaries after checking that the independently repeated stationary frequencies agree. The estimates are conditional on field measurements over the same interval.

## Secondary check with a changing velocity

A packet may accelerate and its reference oscillator may drift. In an additional test defined outside the primary protocol, estimate elapsed proper time at each sample using the measured positions from launch and the unit vacuum speed. With samples one model time apart set

$$
\tau_0=0,\qquad \tau_{j+1}=\tau_j+\sqrt{1-[W(j+1)-W(j)]^2}.
$$

Linearly interpolate the unwrapped stationary phase at these elapsed times, then fit its late slope against laboratory time and divide by the original stationary late slope. This uses the entire trajectory, including early acceleration and all measured resting drift. It assumes an ideal transport of the stationary phase along the measured center. It does not infer a physical acceleration response or describe deformations and other changes in internal excitation. The discrete center of a positive action proxy need not trace a material point.
