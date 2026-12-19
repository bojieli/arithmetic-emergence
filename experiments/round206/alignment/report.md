# A single pulse recovers the timing shift despite a displaced source

A source offset can reverse the apparent sign of a delay that is only a few millionths of a time unit. A correction estimated from nine pre-arrival samples recovered the positive sign in every held-out run. Across the prespecified offsets the largest error relative to the separate signed-pair reference was 2.24%. At the largest stress offset one radius narrowly exceeded the 10% target. This requires several synchronized detectors and a known vacuum waveform.

## What the estimator observes

The transmitter sends one positive antisymmetric sheet. The source's much larger neutral field would be symmetric at opposite receiver positions if it were centered. A rigid source shift s transfers some of that field to the odd detector difference. If E and O denote the even and odd parts of a translated symmetric profile, then

    O = −tanh(s ∂ᵦ) E ≈ −s E′ + s³ E‴/3 − 2s⁵ E⁽⁵⁾/15.

Before the pulse can causally reach the receiver, fit s from these equations across the array. Then use each sample's own spatial derivatives of E to remove the estimated leakage from O. The estimate uses neither the true offset nor a sender-absent trajectory. A separate launch of the opposite sign supplies the validation reference. We also ran independent receiver histories with no sender to check for accidental triggers.

R184 data at separation 40 were already known. With those sparse detector positions, the retrospective corrected delay at offset .2 missed the reference by 16.8% and 23.3% at radii 8 and 16. Repeating this geometry with the reduced dynamics reproduced the R184 signed-pair result to 1.05×10⁻⁹ relative. The held-out geometry uses separation 36, 49 receivers at unit spacing and centered eleven-point derivatives.

## Held-out measurements

* With a centered source, both corrected shifts agreed with the reference within 1.03×10⁻¹⁰ relative. The maximum normalized vacuum residual against the independent linear reference was 1.35×10⁻¹³.
* With s=−.0027, at radius 10 the raw shift was −63.938×10⁻⁶. The corrected value was +4.28966×10⁻⁶ against +4.29034×10⁻⁶ for the reference. The two radii had relative errors .0159% and .0137%.
* With s=−.4, the fitted offset was −.40000000031. The corrected errors were 2.23% and 2.01%. Both nonzero primary offsets reduced the absolute timing bias by more than 100,000 times at both radii.
* At the stress offset +1.3, the fitted value was 1.30000121. The radius-10 error was 9.64% and the radius-14 error 10.09%. The latter exceeds 10%. None of the sender-absent traces crossed the threshold. The largest corrected positive peak was below 2.40×10⁻⁶ times that threshold.

This test addresses a known rigid positional error. The same estimate need not remove an unknown asymmetric source deformation. It requires calibrated detector spacing, relative phases, a noise-free simulation and the pre-arrival interval. A spontaneous synchronization or clock mechanism has not been demonstrated.

Run `sh replay.sh` in this directory. The retrospective records are included.
