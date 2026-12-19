# R796 · An online clock survives the polarization change

A 24-sample detector tracking the real 14-dimensional mass block continues counting through the loss of circular rotation. **Through sample 200, its worst absolute phase difference from the retrospective Hilbert estimate is .089 rad.** The original transported k=2 phase differs by as much as 20.62 rad. All 11 moving clocks have cumulative age residuals below one sample against acoustic-speed predictions, but the four fastest XY clocks miss the tighter .003 rate-ratio criterion.

## How the detector works

At each recorded centroid project the 125 real channels onto the known dominant mass eigenspace from R792. That choice supplies an internal coordinate system. No frequency, velocity, elapsed physical time, band, reference waveform or future frame enters the detector. Over the latest 24 frames model the block as

    y(n + s) ≈ offset + A cos(ω s) + B sin(ω s),   s = −23,…,0.

Start with the peak of the summed centered Fourier powers from DC to Nyquist. Refine ω by least-squares residual minimization near the peak after eliminating offset, A and B. Form the endpoint vector A−iB and add the principal angle of its Hermitian overlap with the previous endpoint. Leave prior readings unchanged. This chooses a positive temporal phase direction even for a reversed internal rotation. It measures oscillation cycles, not handedness. A static orthogonal rotation of the real basis leaves both the fit objective and the phase step invariant.

The first available phase is assigned zero at frame 23. Start the scored interval at frame 40 by subtracting each clock's then-current reading. The age at frame n is obtained by locating the current moving phase on the matched rest clock's monotone phase record from frame 40 to n only, with linear interpolation. No extrapolation was needed. Truncating every input at 100 preserves its earlier readings to 1e−10 rad. Constant and alternating sequences are rejected. For circular controls of either handedness at .68 rad/sample the phase error over 76 steps is below 3×10⁻¹⁴ rad.

## Frozen comparison

[Protocol](protocol.md) was fixed with R792's prior filtered results known. All records existed before analysis. [Code](run.py) and scores (`scores.csv`) use the archived R792, R793 and R795 centroid traces. Mode labels are launch labels. The comparison uses fitted centroid velocities, never the launch velocity. Acoustic speed u is .739785923 for XY h=.04, .73955878 for XY h=.02 and .71276819 for balanced. The rate target is sqrt(1−v²/u²). Ages are elapsed rest-sample units. Absolute phase drift is the maximum absolute difference after registration at 40 from the R792 filtered phase with no removal of slope. Age drift is the corresponding maximum absolute difference from target rate times elapsed samples.

| Material | Profile, label | h | Clock ratio | Ratio − target | Phase drift rad | Age drift | Final age error |
|---|---|---:|---:|---:|---:|---:|---:|
|XY|W .15|.04|.988025|−.000164|.039|.030|−.022|
|XY|W .30|.04|.952179|−.000734|.011|.124|−.120|
|XY|W .42|.04|.906607|−.001854|.054|.393|−.311|
|XY|W .50|.04|.868496|−.003149|.070|.740|−.539|
|XY|W .50|.02|.868528|−.003104|.069|.735|−.530|
|XY|M .50|.02|.866665|−.003896|.086|.688|−.681|
|XY|P .50|.02|.858980|−.004017|.089|.632|−.632|
|Balanced|W .15|.04|.988625|+.000053|.043|.011|+.010|
|Balanced|W .30|.04|.953729|+.000214|.016|.034|+.034|
|Balanced|W .42|.04|.907229|+.000409|.037|.065|+.065|
|Balanced|W .50|.04|.865947|+.000539|.053|.085|+.084|

All 16 unique records pass the detector checks. Minimum explained centered power is .99669, minimum normalized overlap exceeds .9999 and all steps are positive and below π. All pass the .25 rad drift criterion through 200, including rest controls. The .003 rate failures have consistent negative signs. Using .71276819 for XY instead gives positive rate errors .00682–.00756 in these four cases. The .02 XY errors relative to acoustic speed span .000913, so the profile-to-profile deviations are smaller than the shared discrepancy in this sample.

## Where it fails

* Changing memory from 24 to 16 or 32 samples gives 8/11 or 7/11 joint passes through 200 versus 7/11 primary. The .02 weak clock crosses the .003 threshold with 16 samples. Both compact clocks miss it at every memory. Largest moving phase deviations for 16 and 32 are .144 and .085 rad.
* Through frame 240 no primary pair passes every criterion. P reaches .316 rad difference from Hilbert, and W rest controls reach .251–.276 rad. The largest primary age discrepancy remains .989 samples, rising to 1.007 at 16 samples. The Hilbert reference itself has a boundary error. A perfect circular sinusoid at .40705 rad/sample gives .251 rad Hilbert error by 240 and causal error below 3×10⁻¹³. This control shows why the endpoint mismatch cannot be attributed solely to the online clock.
* As a post-score trajectory check (`diagnostics.txt`), integrate sqrt(1−v(t)²/u²) using a 41-sample cubic Savitzky–Golay derivative of each measured position. This is an offline comparison only. Over 40–200, XY .02 W/M/P age-minus-integrated-target slopes are −.00301, −.00383 and −.00396. Final phase errors against rest evaluated at that integrated age are −.200, −.254 and −.265 rad. Accounting for variable velocity reduces some peak age errors and leaves the rate mismatch. No coupled clock law was fitted.

The detector assumes uniform ordered sampling, a known graph and mass block, a locally coherent dominant tone and enough frames per cycle. It cannot resolve temporal aliases. Reported ages need a registered reference history. The input point was selected upstream using a spatial k=2 power centroid and interpolation. Therefore the computation is local along a provided track, with no demonstration that an internal observer can construct the track, acquire the sample cadence or maintain a localized body. No inference of universal time follows from the agreement of these two oscillation counters.

Run `sh round796/causal/replay.sh` from project root. Set PYTHON to an interpreter with NumPy and SciPy if needed. Detailed primary and sensitivity logs (`results.txt`) and [post-score diagnostics](diagnostics.py) are included.
