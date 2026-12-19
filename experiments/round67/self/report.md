# Tracking the written field

The R66 detector position was supplied by an unperturbed reference. Here a detector averages the actual field at each w across all transverse coordinates and five labels. Let s denote this average. Weight each position by s² plus the squared backward difference divided by the squared step. The circular mean of position gives the detector location at this time. The same route is applied to the matched blank for physical scoring. Tracking uses global observations. Launch reference, time of the write and spatial phase calibration remain external.

The largest displacement relative to the neutral prediction was .1822, .1255 and .0774 units at nominal .25, .35 and .45. At all three speeds all 25 cases passed both mean-clock and product checks. The number retaining the projected intensity throughout the fixed 61 observations was unchanged at 15, 5 and 0. This is robustness to a specific change of observer. The procedure does not implement the detector as a localized physical system.

Run python3 run.py on samples.txt. Run python3 displacement.py with the R66 mesh records to reproduce the position comparison. Record format matches the finest R66 mesh with the center replaced by this measurement.
