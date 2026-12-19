# Prospective distance experiment

This internal plan precedes the round 49 distance simulations. Round 38 already showed that a deterministic full trace can identify distances in a known finite graph. Round 45 showed that finite pulses propagate below the microscopic front speed. We now test one inverse map across pulse preparations and new receiver positions. The plan and checksum are local, without external timestamping.

## Model and target

Use the round 38 real field at spacing one and time step 0.2 on periods 20 in X,Y,W and five in the central residue. Each Y step advances the residue by x. The target is shortest-path distance on the visible quotient, the sum of the three minimum cyclic separations. This target counts the minimum number of operations to reach any channel of the receiving station. It is chosen in advance. As alternatives score Euclidean separation and the full shortest path to residue zero. Report their disagreements. Ideal first arrivals will be tested by exact shortest-path counts including cancellation. No speed from a clock is supplied.

Each launch occupies the origin of the visible graph, elsewhere zero. The detector at a visible site samples all five real amplitudes and supplies only their root-mean-square magnitude. Begin with previous frame zero unless specified. Divide each launch profile by its root-mean-square before applying its amplitude. Calibrate on two profiles, all ones and residue zero alone, both unit amplitude. The held-out profiles are

1. A positive mixture with value two at zero and one elsewhere.
2. The signed harmonic cos(2πz/5).
3. A neutral pulse with previous frame equal to the current frame, a different temporal preparation.
4. A localized pulse at residue two with amplitude 0.7.

All four are scored, including failures. The receiver is not given the pulse identity. Include matched-pulse controls at the same withheld sites.

## Splits and inference

Use representatives (x,y,w) with 0 ≤ y ≤ x ≤ 9, 0 ≤ w ≤ 9 and visible distance from 1 through 18. Exclude half-period endpoints. Group positions by sorted absolute triple to prevent any coordinate permutation from leaking across folds. Reserve axis triples of odd length and diagonal triples with two equal nonzero entries and one zero of odd leg length for testing. Reserve a further third of remaining sorted triples by seeded uniform draws below one third in lexicographic order using seed 4901. The other triples calibrate both launch profiles. Report results separately for X, W, XY, XW and all other positions.

Record ticks 0 through 100. Add independent Gaussian noise to each signed channel before taking the root mean square. Use standard deviations zero, 0.001 and 0.01 relative to unit source magnitude. For each nonzero noise use eight independent draws per receiver and preparation, with one draw at zero. Calibrate on noiseless traces. Correct squared magnitude by subtracting noise variance and clipping at zero before taking the square root. Use the closest unit-normalized trace by squared error, assigning its distance, with no per-pulse calibration. Count a zero trace as a miss. As a timing-only control take the first corrected magnitude at least max(0.00001,5σ). Use the median distance at that same crossing tick in calibration, or the nearest populated bin with lower tick preferred for ties. Treat nondetections as missing, scoring misses in both success rates and as 18 units absolute error.

## Decisions

At σ = 0.001 call the common estimator operational to one edge only if every held-out profile reaches at least 90% within one edge and each named directional group pooled over those profiles reaches 80%. These are engineering tolerances. Report exact hits, within-one fraction, mean absolute error and missing count. Give percentile intervals for the primary fraction by resampling held-out sorted triples with replacement 1,000 times using seed 4902. This estimates placement variation within the sampled graph only. Include a noiseless nonidentifiability control using a residue-uniform source and receivers at a common base with distinct hidden residues, and a sign reversal control for the RMS detector. No claim of free graph reconstruction, unobserved background independence or universal metric is intended.
