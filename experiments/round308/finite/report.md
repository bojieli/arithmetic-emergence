# Finite patches isolate two distinct timing errors

The finite template bank accepted all 25 target trials and rejected all 60 alternatives at their prescribed eight reading times. This includes signed nonlinear launches and matched linear controls on the tested grids. An offset of even one tick can reverse the target verdict. If the offset is common to the eight readings, adding it to the list of fitted parameters corrected every tested constant-offset error. Independent jitter remains a failure mode.

The original tests were finite-amplitude spot checks. The timing remedy is exploratory. Shifted readings of the same trajectory are correlated and must not be interpreted as new independent simulations.

## Baseline

A periodic cosine-to-the-twelfth patch with radius R is launched on label zero of five, at x=y=0 modulo five. The bank compares eight scalar readings at t=4,8,…,32 with the target rule 01234. For an observed vector y and candidate v the signed-gain-invariant distance is

    √(2−2|y·v|/(∥y∥∥v∥)).

Use its minimum over 45 target templates for integer radii 36–80 at the actual lattice resolution. The acceptance radius 0.028189895987058657 was inherited from the earlier detector. Positive cases and the alternatives 01034 and 00000 appear at every geometry. Include 01134 at d=1, R=79 and 01214 at d=2, R=43 as the closest additional linear alternatives. The other geometries are d=1 and 2 at R=37 and d=3 at R=36. The last has 1080 sites on each physical side. Each rule at each geometry has a linear control and nonlinear trials at ±.01 and ±.1.

Linear evolution agreed with the finite spectral prediction to 1.69×10⁻¹⁴ in the monitored readings, including all shifts from −2 to +2 ticks. When the fields are divided by signed launch amplitude, the peak deviation of the positive/negative average from the linear prediction over these trials was 2.78×10⁻⁷ at .01 and 2.78×10⁻⁵ at .1. The peak half-difference was 0.000144 and 0.00144 respectively. The fixed finite bank still separated all these cases. In contrast the earlier smooth bank rejected every positive at d=1 for both radii and at d=2, R=43, for a total of 15 false negatives.

## Clock errors

The original skew search found at least one false negative on every target and at least one false positive on each of the five 01034 trials at d=2, R=37 and d=3, R=36. These shifts can differ between the eight readings. For example, at d=3, R=36 and +.01 the negative reaches distance 0.00847 using shifts (−1,2,−1,2,1,−1,1,2). Widening the bank cannot remove a false positive in an existing template.

With a constant offset applied to every reading, the original centered bank still rejected true targets, but no tested negative passed. A second bank now permits each of the 45 radii at each of the five possible shared offsets. It uses the same radius. The adjusted bank made zero classification errors over 425 shifted GPU records from 85 trajectories and 2,125 shifted linear predictions from 85 rule representatives at the five geometries. The selected offset was correct on every tested positive. These are within-family consistency tests. This does not guarantee classification with a continuous time error, a different pulse shape or arbitrary changes to the launch across labels.

## Replay

Run sh replay.sh for standard-library scoring against the saved GPU readings and finite spectral forecasts. The scripts forecast.py and phasebank.py regenerate the spectral predictions with NumPy. GPU kernel source is included. The remote launcher is archival and unused during scoring. The d=3 run is a complete replacement after a transport interruption.
