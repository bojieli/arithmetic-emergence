# The intermediate widths missed the timing target

All 24 batches completed. At seed 84 the smallest worst error across three undisturbed meshes was 666.85 ppm at 1 + 1/72. The R1316 endpoints gave 643.17 and 852.27 ppm. The prediction of an interior point below 643 ppm failed. Across all 240 mesh, width, probe and noise combinations, pooled recovery succeeded every time and retention stayed above 55.7%. Charge drift ranged from 0.1157% to 0.2954%, above the 0.1% limit throughout. No combination passed timing or the joint test. See the probe breakdown (`snapshot.txt`).

Revisiting sections 6 and 7, opposite signs at two widths do not imply cancellation when the largest errors occur in different windows. A fixed calibration must bound the entire history of both branches. Stop interpolating this interval. Check the independent readout in R1330 and take the broader R1316 candidate at 1.25 to longer times.
