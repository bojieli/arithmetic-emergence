# Can a moving slab retain the result of delayed multiplication?

**All products decoded at the moving detector. Only 15 of 25 met the spatial conditions at each of the last two checks.** Removing the slab still permitted complete late decoding. For the hardest cases most of the projected interaction was outside the detector.

## Experiment

We used the round 52 long-jump rule at H=1 with spatial periods 5,5,N and five counter values. The five transverse steps return to the same site. Along W the wave can spread over N=500 or 1,000 sites with spacing 0.2. A neutral Gaussian slab moves along W. At time 60 we introduce a modulation cos(2π(z−by)/5) near the unperturbed center. Two ticks later we add cos(2π(ax+j)/5). Both use amplitude 0.01 and a Gaussian envelope restricted to four length units, applied only to the current frame. We compare a blank and a rule without the counter shift. The phase setting j covers five trials.

At each longitudinal position subtract the solo responses from the joint one, restoring the undisturbed background. At y=0 sum over x and project onto the first cosine harmonic of z. Take the complex first Fourier coefficient across j. Call this number D(w). The phase decoder described in the companion phase study uses the sum of D in the moving window. The localization diagnostic sums |D|² in the window relative to its sum everywhere. This projected squared magnitude is neither total field energy nor the information content.

## Results

In both volumes all 25 products passed the joint test at elapsed times 36, 48, 60 and 96. At 108 and 120 the a=±2 cases failed. In the larger volume their minimum moving shares were about 18.6% and 14.6%. For a=±1 the corresponding shares exceeded 88%. With no twist only a=0 remained readable at the last time. In the blank all products decoded at that time, with at most about 1.4% of projected magnitude in the moving window. The exact symmetry allows a phase to be read from a weak tail. The two volumes agree on these decisions without proving infinite-volume convergence.

Run python3 run.py to replay the scoring. The optional launch.sh uses CUDA for trajectory generation. Extended transverse inputs, phase-stepped repeated runs, a uniform carrier across the plane, a known reference line and matched background subtraction are substantial controls. The slab is not a localized three-dimensional particle.
