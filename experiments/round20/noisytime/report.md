# Can two clocks still tell elapsed time after a collision?

In a nonlinear simulation two clock frequencies barely changed between the incoming and outgoing windows. Yet the clocks lost enough phase during overlap to bias the measured interval by almost half a time unit. Allowing a wider range of possible elapsed times made the same data favor a false solution about 63 units later.

## Data and meaning of time

This is a new readout test of the stored round 19 collision trajectories. The two axial packets carry harmonics 0 and 1 on the same internal circle. They were launched at opposite velocities of magnitude 0.5, crossed near time 24 and separated again. Their phases were read at their respective measured intensity centers using internal harmonic projection. This requires access to both modes and a protocol for taking two simultaneous readings on spatially separated clocks. The target is **simulation coordinate time** calibrated by independently launched moving packets. We are not reconstructing a shared proper time for these distinct trajectories.

The frozen input.json retains the 97 half-unit samples of phase0, phase1, x0 and x1 in that order for each spacing $h=1/n$, n from 1 through 4, taken from round19/collision/results.json at sub = 4, L = 40 and skew = 0. The solo array takes each mode from its own isolated trajectory (which = 0 or 1). The both array uses the joint evolution (which = 2). These trajectories use continuous Gaussian reduction in two transverse spatial directions and explicit nonlinear evolution along W and the internal circle. All results below use n = 4 unless indicated otherwise.

## Blind decoder

Fit angular rates by unwrapping isolated moving clocks from time 0 to 10 with least squares. They give $w=(0.988348,1.087802)$. For a chosen interval, supply only the two wrapped endpoint phase differences y, the calibration w, and an upper limit T. The decoder is not given sample times, a number of turns, or the sampling interval. It minimizes

$$
\sum_{r=0}^1\operatorname{wrap}(y_r-w_r t)^2,\qquad 0\le t\le T.
$$

The program splits the search at all phase-wrap points and solves the quadratic on each segment with clamped endpoints. A cycle hit has absolute error below $\pi/w_0$. The residual flag marks a minimum phase-vector norm greater than three times the per-channel noise standard deviation. It is a diagnostic, since selecting a cycle among multiple possible fits changes the statistics.

Test all 210 positive intervals within each of 0–10 and 38–48, and all 441 intervals with one reading in each window. For each interval use 16 independent Gaussian noise draws per phase difference, seed 41276, plus a noiseless check. Use matched noise for isolated and interacting comparisons. These are repeated readouts of a single geometry of collision, with overlapping deterministic data. They provide no population estimate over different collision types.

## Cycle count and bias separate

At σ = 0.01 radians, T = 50, all readouts identified the correct cycle. Within the incoming and outgoing windows the two-clock RMS errors were 0.00685 and 0.00800 time units in the interacting runs. Across the collision the joint bias was −0.45781 and RMS error was 0.45787. The isolated comparison had bias +0.02718 and RMS error 0.02814. Resetting a clock origin after the collision hides most of the discrepancy.

Increasing only T to 120 admitted an alternative after 10 and 11 extra turns. The best time shift for those two counts is 63.55277, with phase-vector mismatch 0.02648 radians. At σ = 0.01 the cycle recovery rate across the collision fell from 100 percent to **zero of 7,056** versus 91.18 percent in isolation. This happened even in the absence of noise for all 441 interacting intervals. The residual flag rejected 96.29 percent of the interacting fits and 0.14 percent of the isolated fits at σ = 0.01. The trajectories extend only to 48. The longer ceiling is information withheld from the estimator, not additional evolution.

## Why an otherwise good clock fails

At time 48, compared to isolated launches, the offsets are −0.52418 and −0.47817 radians. Projecting this vector onto w gives an apparent elapsed-time offset of −0.48063. Its perpendicular component has magnitude 0.06641 radians and cannot be explained by a common time shift. The alternative 10/11-cycle solution absorbs some of that perpendicular mismatch. At T = 50, noiseless estimates for the full interval are 47.5501 for interacting clocks and 48.0307 in isolation. The projected differences at n = 1, 2, 3 and 4 are −0.54479, −0.49391, −0.48448 and −0.48063.

Outgoing interacting rates 0.990093 and 1.087557 differ from incoming calibration by less than 0.18 percent each. These small differences do not remove the phase accumulated during the collision. As a kinematic check, we integrated $\sqrt{1-v^2}$ using successive half-step centroid velocities and multiplied by the theoretical rest frequencies. Predicted phase losses relative to isolated paths were 0.18679 and 0.17860 radians. A point clock following these centers therefore explains only part of the observed losses. A centroid during overlap need not be a material trajectory.

Finally, give the estimator extra information that the measurement brackets this type of collision. Subtract the two endpoint phase losses learned at n = 3 from the n = 4 readings. For σ = 0.01 and T = 50 the RMS error falls from 0.45787 to 0.02808, close to the isolated control. For T = 120 only 56.90 percent of corrected fits recover the correct cycle, and none exceed the residual threshold. Even a small residual can accompany a wrong turn count. Transfer between two resolutions of the same initial conditions is a limited calibration check. We have not learned a correction for an unknown collision.

Run python3 run.py with input.json in the same directory. The repeated run reproduced the results byte-for-byte.
