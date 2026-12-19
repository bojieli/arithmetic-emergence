# Conditional bound on the influence of periodic input images

This argument compares two **exact real-arithmetic** trajectories on the periodic lift to an infinite lattice. They have the same N400 background and source. One has periodic copies of both finite plates. The other has only the central plates. Suppose every field value required for both trajectories lies within two of ±A or ±B, where A = 84.7944954564049 and B = 35.207678554106884. Input amplitudes have magnitudes at most .80 and .05. The proof concerns input images only.

## Secant bound

The local force in a positive window centered at a is

F(s) = s(0.2 log s − 1) − c(s−a)²/a,

where c = 0 in the larger window and c = .19932388495541742 in the smaller one. The extension is odd. On either positive window, −12 < F(s) < −8 and −1 < F′(s) < .1. The correction and the absolute value of its derivative are both bounded by 4/175. The positive windows are separated by more than 45.58. Secants spanning both therefore have absolute slope below 4/45.58. Secants between opposite signs have negative slope with magnitude below 24/66.4. Thus every relevant secant has slope in [−1,.1], even if the two trajectories visit different branches. The rational checks in `bound.py` use exponential Taylor bounds to enclose the logarithms.

## A comparison recurrence

Write u for the difference between the two solutions. The diagonal coefficient at the current tick is 2 + h²(slope − 7.5), positive throughout these windows. Take absolute values, replacing the previous-time coefficient −1 by +1. For a perturbation initially bounded by a function of one spatial coordinate, all transverse shifts preserve that bound. Their total coefficient is 5h². Along the chosen axis the remaining diagonal coefficient is at most 2 − 2.4h² < 7632/4000. The nearest and five-site coefficients are at most 39/4000 and 156/4000.

A dominating kernel K begins with K₋₁ = 0 and K₀ a unit impulse. At each step add Kₜ₋₁ to the convolution of Kₜ with the five coefficients above. The proof is by induction using positivity. To compute exactly, multiply Kₜ by 4000ᵗ, so the recurrence uses only integers.

Every extra input copy has at least one coordinate separated from a receiver site by at least 220, the smallest gap being 400−155−25 along y. Bound all extra inputs by the union of the six axial half-spaces. With Sₜ = sum of Kₜ(i) over i ≥ 220 and Sₜ = 0 for negative t, the absolute effect at a single site t updates after B is bounded by

6 × (.05 Sₜ + .80 Sₜ₋₂).

The second term accounts for A being written two ticks later to the current time slice. This bound covers every distance and phase tested. It is below 5.26 × 10⁻¹³ through update 104. The code verifies the inequality exactly before rounding values for display.

## Limits

The bound depends on both trajectories remaining inside the windows. Monitoring simulated values supports that assumption only for the simulated trajectories. It supplies no rigorous enclosure for numerical integration errors. Rounding at a bin boundary can change a reading even for tiny perturbations. The separate doubled-cover experiment therefore compares the observed raw and rounded records directly.
