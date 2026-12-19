# An odd pair of shells as a control on the late instability

We repeated R84/shellseed with signed density f(p) − f(Rp), where f is the compensated Gaussian plus spherical shell and R is the [odd isometry](../../round81/antipodal/report.md). Both initial samples are odd under R. In this invariant subspace the spatial mean vanishes exactly by symmetry. The microscopic law is unchanged. The externally imposed second source also changes nonuniform modes, so a comparison with R84 cannot isolate the effect of the mean alone.

With a .1% launch offset in each direction, the worst cycle RMS gradient errors at radii 16–24 over the last 2,048 post-ramp ticks fell as follows.

* N = 400, −.1% and +.1%. Errors fell from 56.50% and 41.09% to 2.80% and 2.51%.
* N = 600, same order. Errors fell from 52.38% and 11.06% to 2.66% and 2.82%.

All reductions exceeded 74%. The early outer-band errors for these same trajectories were between 2.55% and 2.84%, already of similar size to the late discrepancies. The inner-band late errors stayed below 1.12% in all four cases. At exact tuning the outer late errors increased from .298% and .330% to .405% and .497%. The control suppresses a late departure from the initial accuracy while leaving residual sensitivity to the launch and compensation geometry.

This test protects only one symmetry sector. In particular cos(2πy/N) is still admissible. As demonstrated by R82/infrared, large gain at a nonzero wave number can occur in a larger domain. The construction also requires a distant copy, a prescribed source and a restriction on all initial data.

## Replay

Use `shasum -a 256 -c protocol.sha256`, `shasum -a 256 -c complete.sha256` and `python3 run.py`. The comparison requires the saved R84/shellseed results.json. The binary layout and detectors match R84. At N = 400 the initial output routine left unmeasured diagonal indices 100–121 unpopulated. The highest index used by either diagonal detector is 85. We filled those additional indices in a separate CUDA run using the same sign reversal as for the axial image. Every originally populated sample and every reported result matched byte for byte. Only the complete N = 400 data are included.

Fresh CUDA replay uses `sh complete.sh 400` and `sh launch.sh 600` on cloudml GPU 2. Move 400new.bin to 400.bin after the first run. The original test.cu is preserved for the preregistered code hash. The N = 600 positive quadrant holds all 122 positions on every measured ray.
