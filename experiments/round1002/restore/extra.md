## Separating the delay of a pulse from the age of its disturbance

The sweep confounds when the pulse starts with how long the detector has had to respond. I ran an additional first-order forward calculation at starts 155, 706 and 1259 for M and P. Each pulse takes 552 time units, with first evaluation at 285 after clearance and last at 365. Each reading still measures the accumulated age since launch.

Using the earliest pulse and moving an 81-frame average over raw projected age from 992–1072 up to 2096–2176 gives three zero crossings for each restored body. M spans −2666 to +3222 and P spans −4628 to +5195. Descriptive single sinusoids account for 97.8% and 97.5% of the variance respectively at periods roughly 680 and 737. The record spans less than two such cycles. These frequencies describe measured transients (`transient.txt`) with a cubic phase inverse, without establishing asymptotic periodicity. They closely match the slow modulation in the independent adjoint delay sweep over compact drives, roughly 692 and 733.

![First variations aligned to clearance](post.svg)

The three-start comparison gives these ranges of mean inferred age in microtime across the three starts. Fixed end uses 2096–2176. Fixed lag uses the 285–365 interval after each pulse clears. Forward measurements (`lag.txt`) and adjoint checks (`lagcheck.txt`) agree within .000002 at fixed end for all five readouts.

|Clock|Preparation|Raw fixed end|Raw fixed lag|R941 fixed lag|Ridge fixed lag|
|---|---|---:|---:|---:|---:|
|M|Stripped|10473|3706|652|79|
|M|Restored|4185|73|20|6|
|P|Stripped|11183|4273|2521|336|
|P|Restored|5295|128|73|11|

For raw age over all 366 samples after clearance, subtract the three-onset mean trajectory at each lag. Divide the RMS deviation by RMS of all three trajectories, without centering each record. This relative discrepancy (`collapse.txt`) fell from 46.20% to 1.22% for M and 48.70% to 1.83% for P. Thus restoring the scalar field gives a much more reproducible response as a function of time since clearance. The response itself still oscillates. Measuring at one common late epoch folds that oscillation into the apparent dependence on launch. This exploratory additional panel covers three starts of one pulse in the first variation only.
