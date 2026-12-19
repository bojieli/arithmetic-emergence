# Does phase recovery survive accumulating noise?

Use the adjacent harmonic estimator and period prior of the modes experiment, with 10,000 trials per noise value. Run from this directory. For a rectangle of perimeter L and area S, compare Gaussian phase standard deviations 2σ (fixed), √L σ (independent step errors), L σ (a constant offset per step), and S σ (a constant offset per unit area). In the last two cases the same offset applies across loops within one mode, independently between modes. These are different error mechanisms with different effective total variances. The comparison is a sensitivity test. It does not estimate hardware noise.

For σ = 0.05 radians the four recovery rates are 100%, 92.06%, 17.21%, and 1.89%. A constant area bias is indistinguishable from a change in the underlying phase gradient without additional information.

For a separate test, subtract phases before decoding. Adjacent modes differ by 1/p cycles per unit area. Give each mode Gaussian area bias of standard deviation 0.05 radians with cross-mode correlation ρ, plus independent readout noise of standard deviation 0.05 radians per reading. We sample the Gaussian difference directly. Success rises from 3.94% at ρ = 0 through 31.17% at 0.99 and 95.48% at 0.9999 to 100% in this sample at 1. This advantage relies on controlling the phase patterns and sharing calibration errors.
