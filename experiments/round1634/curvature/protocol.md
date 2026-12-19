# Can independent quadratic calibrations remove a slow drift?

Section 7. In R1621 seed 3801 core, the first advance fell from 480.598 to 480.228 and the second rose from 416.538 to 416.900 over about 6243 units. The respective fractional slopes are roughly −1.23 and +1.39 times 10⁻⁷. If this is secular rate drift, integrating its inverse suggests a quadratic on each rhythm's own age.

Define t = 4 + 1200 (p−p_initial)/M for each unwrapped phase, with M = 480.413 and 416.719 respectively. Time 4 is the first trimmed sample. Try t + a ((t−5200)²−(4−5200)²)/2 with a = +1.23 and −1.39 times 10⁻⁷. Use the same constants at both sites and every resolution. Compare a=0, half and full. Score absolute and differential error of every 1200-unit advance starting at 1204 or later against simulation time, as well as the free-gain bound. No other rhythm, fitted test gain or current time enters either reading. Sensor velocity still has four units latency.

Predict full curvature reduces the maximum differential error by half at the core in six of eight coarse runs. Separately ask whether all three errors are below 500 ppm. Four coarse records were available at design. The calibration describes this preparation, without any claim about disturbed clocks.
