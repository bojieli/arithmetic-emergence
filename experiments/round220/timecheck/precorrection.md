# The largest earlier discretization effects came from time evolution

Keep the continuum spatial mesh at .25 and halve the physical time step from .0625 to .03125. All 112 signed impulse changes stayed below .002216 of the original static signal, with no sign reversals. The largest change was at the fastest fixed speed fraction on side 120, d=30, in the full interaction.

For the four fastest preparations at the two volumes, a second halving to .015625 gave changes below .000554. In 22 comparisons with a first change greater than .0001, the measured orders ranged from 2.00012 to 2.00057. The estimated remaining time-discretization error of the original prediction at dt=.0625 is at most .00296 on the static scale, using the factor 4/3 times the original halving difference under second-order convergence. This is a Richardson estimate, without a rigorous bound on other numerical errors.

The original R203 convergence failures at coarser steps remain part of its record. This additional test supports the chosen continuum reference in R212, where the finite-lattice magnitude differences are generally much larger than the timing changes observed here. No R203 prediction or R212 comparison has been replaced.

Run `sh replay.sh` for portable scoring against the archived R203 reference and the new GPU coefficients.
