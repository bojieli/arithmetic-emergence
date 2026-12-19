# How accurately can the two pulse channels determine the axial average?

For arbitrary axial cosine displacement and initial drift in the R234 class, the two measured channels bound the linearized ambiguity below 10⁻⁶ at resolutions d=1 and 2. At d=3 we found two profiles whose clock statistic differs by 1.069×10⁻⁶ while the entire pulse readout lies within the stated detector tolerance. Thus the prior d=2 failure was caused by a weak estimator. The d=3 failure survives direct observation of a specific pair.

## Error budget

As in R234, let J be the derivative of the detector time series at vacuum. It includes A, the sum of the two cosine projections, and D, their difference. G is the gradient of P, the time-averaged local filtered response. The unknown displacement and drift coefficients have a combined ℓ¹ bound .003 per state. For a difference v, the constraints are ‖v‖₁≤.006 and ‖Jv‖₂≤s, with s=√(8/5)×10⁻⁸. This is a deterministic separation criterion. It is not a joint Gaussian confidence radius.

A direct dual upper bound is

    |Gv| ≤ s ‖w‖₂ + .006 ‖G−wᵀJ‖∞.

R234 selected w by a quadratic penalty. Here we minimize the displayed bound numerically using a smooth barrier on the two-sided constraints for the infinity norm. The result need not be a proven optimum. Each candidate upper bound was then checked independently with integer intervals as in R230, so the inequality does not depend on optimizer convergence.

## Resolution dependence and direct check

The certified upper bounds at d=1,2,3 are respectively 1.676338×10⁻⁷, 8.484983×10⁻⁷ and 1.1877607×10⁻⁶. Barrier dual variables also provided approximate witness directions with linearized differences 1.676324×10⁻⁷, 8.484960×10⁻⁷ and 1.1877573×10⁻⁶. Only the upper bounds were certified.

For an independent evolution we contracted the opposite states to a predicted detector separation of .9s. The measured distances remained within 6.0×10⁻⁸ s of .9s. At d=3 each launch had coefficient ℓ¹ norm .002700 to six decimal places, and the measured P separation was 1.06898155×10⁻⁶. At d=1 and 2 the corresponding differences were 1.50869×10⁻⁷ and 7.63646×10⁻⁷. These checks propagate the nonlinear neutral equation with an infinitesimal charge probe. The upper bound is limited to the linearization. All spatial frequencies allowed at each resolution were used. The field family therefore changes with refinement.

Run `sh replay.sh` to repeat the certificate from the archived optimizer weights. With NumPy installed, `FINITE=1 sh replay.sh` also repeats the nonlinear forward checks on the stored pairs. To repeat the numerical optimizer itself use `python3 opt.py` in a separate copy.
