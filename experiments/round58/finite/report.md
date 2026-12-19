# Replacing the extended slab with a localized three-dimensional pulse

The slab calculation used translation symmetry across an entire period. We tested the same delayed frequency inputs on a pulse localized in all three directions moving along W. At time 60 the source adds a cosine with phase proportional to z−by to the current field. Two ticks later the second source adds a cosine with phase proportional to ax+j. Both perturbations have amplitude 0.01 and the same three-dimensional Gaussian envelope cut off at a specified radius. The previous field slice stays untouched. All other dynamics are unchanged. The letter z refers to the counter.

On the y=0 plane we extract the first cosine harmonic over the counter, subtract the solo fields and restore the background. The first Fourier coefficient over five phase settings j gives a complex number at each spatial location on the plane. We decode by doubling the angle of the sum in a moving disk of radius five and dividing the rounded phase index by two modulo five. Spatial concentration uses the sum of squared magnitudes at individual positions within the disk, divided by the corresponding sum over the plane.

With radius-four inputs, only 13 of 25 pairs decoded at the first observation. At elapsed times 5, 10, 20, 24, 36 and 48 all decoded correctly. At 36 and 48 the complete criterion passed 15 and 20 pairs respectively. Enlarging the grid from 150 × 150 × 300 to 200 × 200 × 400 preserved those decisions. Even the blank without a moving pulse achieved perfect late decoding.

With radius-ten inputs on the smaller grid, all 25 pairs passed the plane criterion at both 36 and 48. The smallest moving shares were 55.39% and 59.04%. The corresponding minimum ratios to either fixed or reflected regions were 2.87 and 3.83. The matched blank was weaker locally in every case.

A ball and its central cross section need not give the same result. This protocol does not measure where the signal lies away from the plane. It tests one heading and two chosen times. The weak early phase accuracy shows the exact translation proof does not carry over to the localized launch.

Run python3 run.py to score the saved simulations. generate.py derives test.cu from the round 56 solver. launch.sh generates new trajectories on GPU 2.
