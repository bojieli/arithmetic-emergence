# R493 — Original rule, two profiles at matched speeds

Use R466 native 4H ω=.394591845 and .407. Repeat R473 axisymmetric 25-field orig test, comparing two profiles with identical nominal .3 and held-out .5. No tuning of launch or speed per profile. Train no parameters. Score only measured velocities from positions. Infer moving track by fitting line to peak position and compare to the free moving rest counterpart's phase history. Report predicted ratio sqrt(1−v²), actual slope ratio and difference between residuals at matched measured speeds. Require raw speeds within .001 and error below .001 for a pass. Report zero-speed bias and absolute-time error. Include both imposed boost and freely propagating phase-gradient kicks on stationary profiles. Distinguish these clearly. The phase kick is the same k/ω=γv gradient for both profiles, inserting no contraction or time shift, with unscaled rest momentum. No continued forcing or path constraints. If speed matching fails, report as failed control. Follow h=1,dt=.1 to dt=.05 and .025 and h=.75 and .5 with rest h=.5 dt=.025. No species-specific fitting. These are different charges in the same family. Measurement t=0–60, controls on t=15–60. CPU only.

## Follow-up after .3 and .5 kicks failed speed matching

Add v=.04 and .08 common kicks for both profiles at h=1 and .75 dt=.025. The maximum expected speed mismatch is near the .001 cutoff. Do not optimize the gradient separately. Compare both true measured rates and the mismatch relative to the intended slowdown. Because an absolute .001 test can be vacuous at .04, require error smaller than 10% of the predicted slowdown separately. Add a second estimator for all runs using the centroid of the on-axis mode intensity.

## After common phase kick mismatched launch speeds

Add a velocity-imprinted launch. Use the same k=γωv phase gradient, translating-envelope term −v∂z X, and the time quadrature γP in place of P, but keep the radial envelope uncontracted and simultaneity unchanged. This is a partially boost-informed preparation and must remain separate from plain phase kicks. Test .3 and .5 at h=1,.75 dt=.025. Predict improved speed matching due to the moving envelope. No per-profile fitting.

## Low-speed convergence series

Repeat the common .04 gradient and .08 gradient at h=1,.75,.5 dt=.1,.05,.025 including fresh axial rest controls as needed. Add h=.5 dt=.0125 for .04 and rest. Use t=0–60, 15–60, and centroid controls. Compare the sign, finite differences between resolutions and extrapolations. The earlier .04 residual ≈1.3e−5 may be a finite mesh effect. No assertion about true continuum behavior without checking the input rest profiles. To remove dependence on history interpolation repeat with unmodified native fields at t'=0 via the archived R466 profiles at .04 h=.75 and .5 dt=.025. Distinguish a preparation-dependent offset from a universal clock-law deviation. Use the existing R493 output location to avoid duplicating the earlier stored axial results.

## Longer observation after nonzero short-window extrapolation

To separate initial excitation from persistent rate error, run fresh unboosted .04 gradient launches with their own no-kick controls at h=2, dt=.1 and .05 and at h=1.5 dt=.1. Extend through t=200 in a 240×±260 domain. Compare disjoint windows 0–60, 60–120 and 120–200 and the combined 0–200. Test whether the residual retains its sign and magnitude. Hold launch velocity target fixed. This is a change of observation duration and age of the field from the standard R493 series.
