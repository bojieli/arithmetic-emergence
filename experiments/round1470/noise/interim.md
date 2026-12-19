# Independent measurement noise reverses the ordering

Section 7. Seed 3301 on the first grid gives the following peak detector endpoint errors using raw-age prediction followed by the same calibration. Each row includes both signs, both clocks and their difference.

| Noise | Samples | ±.002 pair | ±.01 pair | Quartic |
|---|---|---:|---:|---:|
| 10⁻⁶ | Shared | .000170 | .000129 | 3.49×10⁻⁸ |
| 10⁻⁶ | Independent | .011375 | .001787 | .028174 |
| 10⁻⁵ | Shared | .000170 | .000129 | 3.50×10⁻⁸ |
| 10⁻⁵ | Independent | .131343 | .008890 | .398202 |

The ±.01 pair gets all endpoint classifications right in both independent cases. Quartic misses at both noise levels. Its theoretical standard deviation gain for independent equal-variance terminal age errors including the measured target is 371.1 versus 4.47 for the .01 pair. The detector itself is nonlinear and need not have equal age variances. Shared estimates match R1469. The unforced comparisons normalize JSON dictionary keys before equality testing.

The result concerns one direction and one new set of noise draws. Before changing the pulse schedule, check the remaining directions and grids. A promising follow-up is to minimize the noise gain subject to a fixed maximum calibration amplitude and explicit polynomial accuracy.
