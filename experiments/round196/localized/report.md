# The continuum prediction for a localized source loses the inward tilt

At finite spacing R182 measured a delayed scalar pulse with a tilted wavefront pointing toward the source on either side. The leading continuum scattering calculation in the same localized geometry predicts a much smaller arrival shift and a different transverse pattern. At the center, the pulse changes shape enough that a single timing estimate is a poor description of the difference.

## What changed

This is a continuum prediction from the low-frequency, weak-coupling expansion. It is not a full three-dimensional microscopic refinement sequence. R194 derives the effective equations in reduction.md. Replace axial derivatives by the isotropic spatial Laplacian. The freely launched charge X and the three neutral background modes B are radial. The perturbation Y of that charge by a plane pulse U depends on axial position W and transverse radius b. Two real scalar fields give the observed correction γ²(Z+κJ). The source of Z is proportional to Re[conj(X)Y]. The source of J is proportional to −U|X|² times a weighted average of B. κ=1 is the R150 law and κ=2/3 is the alternative tanh response to this order. The direct smooth speed coupling vanishes in this limit.

Keep the three-dimensional Gaussian charge of width 12 and amplitude .05, the W=−20 plane pulse of width 3 at t=40, and radius-2 receiving disks centered at W=20. The adjustment to a fitted time is the projection of the waveform difference on the negative temporal derivative of the free pulse, after removing the free amplitude direction. The calculation evolves the weak coefficients directly. It avoids subtracting large independently simulated records. All fields propagate on the same fixed principal cone in this approximation.

## Predictions for the original law

Delays are in units of 10⁻⁶ and inferred tilts in microradians.

* At the central disk the feedback and density terms contribute −.004070 and −.017151, giving −.021221. The coarse R150 value was +4.954. Only 40.8% of the norm of the predicted waveform change projects onto the timing direction. Fitting both gain and timing leaves a residual of 82.75% of the change.
* At b=8,16,24 the shifts are +.02129, +.08299 and +.08549. The predicted tilts are +.00960, +.00497 and −.00340. The corresponding finite-spacing R182 X-axis measurements were −.05297, −.09774 and −.10986. None passes the proposed 40% agreement test. Two have the opposite sign.
* Longitudinal excess slowness inferred from the fitted shift at W=18 and W=22 was −.01452, −.01036 and −.00414 at the same offsets. A shift of a distorted pulse need not equal the travel time of its front.
* Switching to tanh gives a central shift of −.01550. The alternative is more positive but still negative. The R194 slab sign difference therefore does not transfer to the localized center at this width.

## Controls

The first mesh comparison from Δx=.2 to .1 failed the 5% target at the center. The shift changed by 8.18% of the larger component and a smooth weighted waveform integral changed by 5.55%. The additional .05 calculation reduced the largest change to 2.04%. Ratios of consecutive differences were 3.88–4.25 for the timing, gain, slope and smooth test-function comparisons. This is consistent with second-order convergence of the measured quantities. It does not establish convergence of the underlying microscopic lattice.

The analytic split wave supplies the free pulse used in the source term. A separate numerical free-wave comparison in the timing window reduced its maximum normalized discrepancy from .00572 at spacing .4 to .0000835 or less at .05. The null charge run gave zero scattering. Halving the charge amplitude reproduced one quarter of Z and one sixteenth of J to within 4×10⁻¹⁶ of the component scale. Enlarging the cylindrical radius and half-length from 84 to 104 changed projected quantities by less than 2×10⁻¹⁵ on that scale. Both controls used Δx=.2 except the null run at .4.

Run `sh replay.sh` with Python 3 to repeat the score from the stored fields. Use `sh run.sh` followed by `sh extend.sh` in a separate copy to acquire the data with Clang and C++17. R198 independently checks the last scalar propagation step with a spherical retarded integral.
