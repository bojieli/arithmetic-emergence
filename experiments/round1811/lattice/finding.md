# Stationary clocks need only one early rate in this pilot

The earlier radial test used each undisturbed phase history as an inverse table. R1809 (`../../round1809/rate/summary.txt`) shows that those preparations cannot keep time at a single constant rate. Even at rest their central pair gaps reached about 150,000 ppm. Their previous passes demonstrate tracking of a reference trajectory.

A steady circular solution of the candidate law gives a stronger prediction. Each complex mode has positive radial amplitude times exp(iωt). Under the common map the amplitude changes with the sampled radius, while the angle becomes ω times the mapped time. Dividing the phase advance by its own early rate therefore cancels ω. This also explains why a fixed-radius detector can work on a steady solution even when it fails on a transient.

Use only the unforced phase slope from 100 to 500. Test both signs of the width-576 pulse over 500 to 2300 on all intervals at least 32, four readings and six pairs. The analytic map enters the score only. Each row reports the worst pair gap in ppm over both signs.

| Preparation | Grid spacing | First sample | Radius ten | Level ten |
|---|---:|---:|---:|---:|
| Continuum solution sampled on grid | .25 | 58.22 | 339.22 | 315.98 |
| Continuum solution sampled on grid | .125 | 14.52 | 83.64 | 77.91 |
| Discrete equilibrium | .25 | 3.17 | 3.20 | 3.76 |
| Discrete equilibrium | .125 | .787 | .796 | 1.575 |

The finest discrete case also keeps individual errors below 2.32 ppm against the local analytic reference. Maximum pair elapsed spread is .00029. The tracked level uses two slightly different trajectories. Its direct rate gap includes this difference. The [independent audit](audit.py) sums adjacent phase increments and enumerates every allowed endpoint pair, reproducing the worst intervals (`audit.txt`) for both signs. Continuum results (`../../round1810/stationary/summary.txt`) and discrete results (`summary.txt`) use the same scoring.

Sections 7 and 8 motivate this comparison. The candidate law was built to have the map symmetry. It has an additional field scale and a radial binding well. The two preparations here use the same two graph frequency bands with different amplitudes and slightly different rates. These calculations establish neither spontaneous preparation nor general agreement for the article's original model. [R1812](../../round1812/species/protocol.md) tests genuinely different bands and disturbances in the remaining modes.
