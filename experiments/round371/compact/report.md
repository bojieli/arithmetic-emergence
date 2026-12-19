# When a phase reading looks relativistic, is the clock still confined?

We changed the coefficient h in the microscopic kinetic exponent t+h t² at fixed d=0. The rest frequency still has unit slope in a uniform background at zero, and the long-wave speed has zero slope. This removes leading scalar refraction at the outset. The test asks whether a phase can stay near the speed prediction while the moving object remains localized. It cannot simultaneously explain the missing bending.

We used the [R369 launch and readout](../../round369/motion/methods.md) with radius 20 on a side-440 box over 246 time units, about two nominal binding times. Each trial used a matched resting preparation. Motion along W was initiated by a phase gradient. The measured speed came from the second-half position slope. As specified in the [protocol](protocol.md), simultaneous success requires displacement greater than 10, over 80% of the initial first-harmonic proxy in a moving ball of radius 40, RMS radius below 1.5 times the initial radius and relative phase-rate error below 1%.

| h | Launch gradient | Retained fraction | RMS radius ratio | Relative rate error | Joint result |
|---|---:|---:|---:|---:|---|
| .5 | .10 | .687 | 1.93 | −.032% | Miss |
| .5 | .15 | .736 | 1.90 | −.124% | Miss |
| 0 | .10 | .803 | 1.65 | −.124% | Miss |
| 0 | .15 | .850 | 1.63 | −.360% | Miss |
| −.5 | .10 | .918 | 1.31 | −.329% | Pass |
| −.5 | .15 | .947 | 1.29 | −.920% | Pass |
| −1 | .10 | .981 | .90 | −.940% | Pass |
| −1 | .15 | .951 | .91 | −2.786% | Miss |

For h=−.5 and gradient .15, measured speed .37681 gives a predicted rate ratio near .9263. The observed ratio .91777 passes the 1% criterion while the error is about 12% of the predicted slowdown. We therefore added a stricter [longer check](../coast/protocol.md) in a larger box. The h=−1 choice satisfies the separate leading weak binding-charge constraint at d=0. Its high-speed failure illustrates that cancellation at first order in the background is insufficient at finite size.

Run bash check.sh for CPU replay on cloudml. Columns in scores.txt give name, speed, phase ratio, signed relative error, retained proxy, RMS radius ratio, maximum relative energy budget error, distance to damping onset after allowing for the aperture, and the original joint pass. Run names give d, ten times h, and 100 times the gradient. The additional d=−1 and d=2 rows are comparisons outside the primary h sweep.
