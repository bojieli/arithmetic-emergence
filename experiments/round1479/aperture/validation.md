# Preparation checks

The CPU launch fixture used the original C++ initializer with the outer domain shortened to the 240-time-unit size. For all eight seeds across all three profiles it found identical displacement and velocity at radius 10 and identical controls. Squared perturbation norm ratios were .787599, 1 and 1.482612, agreeing with the Gaussian integral within 1e−10. These squared norms omit the nonlinear potential. A scoring fixture exercised all 24 scheduled names and 10000 launch comparisons. The production code checks all 125 initial velocities directly at radius 10, a stronger test than comparing the projections alone.

All four worker manifests and 24 queued processes were verified after compilation. The R1480 test ran both the age extraction and launch estimator on R1434 seed 3301, reproducing the earlier local gaps and rates to 1e−10 at all three strengths. Neither fixture is counted as a new result.
