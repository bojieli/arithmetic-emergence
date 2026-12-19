# Rotating one velocity separates the predictions

Fix both speeds at 17/16 and set the detector's Y and W velocity components to (±8/16,±15/16). Then the cosine of the angle between the two velocities is ±15/17. An interaction sensitive only to the speed magnitudes predicts the same factor at both angles. The geometry of the retarded signal changes. The signed normalization U is therefore recomputed for each trajectory.

The two velocity-dependent metric benchmarks separate strongly. A rank-one response would multiply U by .0309924 forward and 3.32681 opposed, and a trace-reversed response by .0576043 and 6.64923. A preferred-frame lapse gives 1. The conformal scalar gives .0043806204. At L=16, normalized mesh .5 and step 1/32, full/U ranged from 1.002204 to 1.002820 and blend/U from .00439019 to .00439317. The ratio blend/full ranged from .004380389 to .004380867, within .00564% of the scalar prediction. Both harmonic assignments and both orientations gave RMS relative errors below .00270 for the assigned full and blended predictions.

## Numerical checks

The angular calculation evolves both signs of Y explicitly. The unfolded collinear check agreed with the folded axial calculation within 1.10×10⁻¹³ in units of U. The opposite Y signs agreed to 2.43×10⁻¹⁴. The Fourier integral reduced to the axial formula within 7.75×10⁻¹⁴ and the last cutoff change was below 4.86×10⁻¹⁰. The small three-dimensional adjoint and fold checks had maximum scaled discrepancy 2.18×10⁻¹⁴. The first attempted auxiliary control had a nearly zero signal. Its replacement, documented in control.md before launch, produced a nontrivial direct signal.

At L=16, all eight full-law first step changes exceeded .005, up to .008150 in units of U. The final changes were below .002028 for both full/U and blend/(SU), satisfying the last-step criterion. R322 predicted those differences independently. Changing L from 8 to 16 to 32 at step 1/32 did not consistently reduce raw benchmark errors. Only the family 1 forward case had monotone full error improvement. The blend improved monotonically in both forward cases. The RMS relative errors of (blend/full)/S fell in every group from .000144–.000205 at L=8 to .0000396–.0000522 at 16 and .00000958–.0000129 at 32.

Halving the normalized mesh at L=16 and step 1/32 changed full/U by at most .00001693 and blend/(SU) by .00001696. All 30 launches completed, including 2 axial checks. Across 60 paired-law readings at two separations there were no sign disagreements with U. Relative incident-energy error was below 2.23×10⁻¹⁶ and the largest pointwise ratio error across the controls was .000230.

The angular test concerns a specified mixed perturbation of a scalar propagation model. The rank-one and tensor expressions are algebraic benchmarks sharing its retarded integral. No Einstein constraint, self-consistent metric or universal detector hypothesis has been established.

Run sh replay.sh in this directory to check the archived measurements and scoring. The spatial reception coefficient W is included directly in model.cu. No postprocessing correction is needed.
