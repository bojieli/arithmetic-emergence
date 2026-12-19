# Predicting the change is easier than predicting the residual

**The frozen approximation predicted the direction and size of the changes in center delay and tilt. It overestimated several small residual tilts.** The calculation keeps two finite-spacing corrections to the continuum coupled response. The bare propagation speed changes with resolution, and a direct neutral derivative interaction decreases with the squared spacing. The formula and excluded terms are given in protocol.md. The coarse observation was known before prediction. All refined observations were acquired later.

## Fixed side 120

For the change from spacing one to one half, the predicted center delay change was −4.136511×10⁻⁶ and R200 measured −4.140270×10⁻⁶. The corresponding predicted X tilt changes at b=8,16,24 were +.053532, +.086315 and +.088049 microradians. The observed changes were +.052501, +.085612 and +.088277. Across both axes the maximum discrepancy was 2.02% of the observed change, well within the 30% criterion.

The corresponding center residual at one half was +.820999×10⁻⁶ predicted and +.813700×10⁻⁶ observed. The X tilt at b=8 was −.000883 predicted and −.000482 observed, an absolute error of .000401 microradians or 83.1% of the measured result. The tilt changed by nearly two orders of magnitude. A small absolute error in that change dominates the residual. Both b=8 measurements fail the 30% residual criterion. All other primary entries pass. The two center entries are the same measurement on both axes.

## Fixed side 104

The largest change errors across the two axes were 13.53% from spacing one to one half, 14.43% from one to one third, and 22.27% from one half to one third. The center change on this last interval was −.492471×10⁻⁶ predicted and −.492163×10⁻⁶ measured.

At spacing one third the predicted center delay was +.328528×10⁻⁶ and the measured delay +.327187×10⁻⁶. Predicted X tilts were +.005283, −.002335 and −.011149 microradians. R200 found +.005499, −.001725 and −.009543. The inner sign reversal was predicted before acquisition. At b=16 the absolute discrepancy of .000610 microradians is 35.4% of the measurement and both axes fail the residual criterion. The b=8 half-spacing prediction on this volume also misses both axes, by up to 107%. Box-size effects in R200 reach 15.4% of the larger-box tilt at b=24 and one half spacing. An isolated-source approximation cannot separate those effects from other omitted terms without another volume.

These comparisons test finite pulses, with a spatially prescribed launch and a specified timing projection. The calculation does not establish propagation on a common metric. A sign reversal in this response does not identify the sign of a force on all kinds of matter.

Run `sh replay.sh` here to reconstruct the comparisons from the bundled observations and continuum prediction records. The full microscopic replay is in R200.
