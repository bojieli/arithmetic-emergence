# Three source profiles show a delayed return

All six P-containing pairs reached 1080. The frozen (`freeze.sha256`) P-source test passed at R36. Across four post-return comparisons the one-way RMS discrepancy fell from 10.723 to 1.107 ppm after the dipole correction. The complete files agree byte for byte with the saved prefixes. PP reflection checks pass at all three apertures. Verification (`verify.log`), scores (`latest.log`) and [replay](replay.sh).

The table lists one-way minus measured M−W and P−W rates in ppm. The P row at each distance is primary. Windows are −160 to −40 and +40 to +160 relative to 2D/c. Each pair of contrasts shares a W receiver baseline. The six underlying pair evolutions per distance include both endpoint readouts for mixed P pairs, so these entries are dependent.

| D | Source | M−W post | P−W post | M−W remaining | P−W remaining | P−M remaining |
|---|---|---:|---:|---:|---:|---:|
|240|W|7.071|6.372|−.268|−1.085|−.817|
|240|M|14.872|12.425|2.862|.226|−2.636|
|240|P|13.350|11.896|1.279|−.364|−1.643|
|300|W|3.561|3.758|−.732|−.606|.126|
|300|M|9.438|8.909|2.404|1.762|−.642|
|300|P|8.451|8.290|1.381|1.107|−.275|

P-source pre-return excesses were .714, −.311, −.049, −.457 ppm. All four post excesses were positive and all four improved. The secondary P−M near cancellation is incomplete, particularly with D240 M as source. Moving from R28 to R42 changes this −2.636 ppm residual by less than .008 ppm.

## Where motion succeeds and timing fails

The ten additional R937 forecasts (`../../round937/accelerations/matrix.log`) exclude the W-source M−W records used to develop the model. In the post window, linear, retarded and mutually accelerated point RMS errors were 1.644, 1.473 and 1.389 ppm. Over 900–1072 they were 4.243, 5.188 and 5.792. Thus the more detailed model performs worst in the late window. At D240 with M or P as source its overestimate spans 7.480–9.746 ppm. D300 shows smaller errors and partial overlap between windows.

R943 transfer (`../../round943/center/matrix.log`) passed all three frozen criteria at all apertures. Filtering twice the internal phase reduced R36 displacement RMS error from .06537 to .00246 in wave units versus .00398 with smoothing alone. The inferred differential kinetic contribution missed by .060 ppm RMS. [R952](../../round952/endpoints/report.md) finds only small changes when inserting measured source and detector motion. Agreement in a trajectory observable does not settle how the clock couples to the field.

[Independent clock readout](../../round940/transfer/report.md) improves tracked rates but still requires species calibration. [Finite-amplitude scalar estimates](../../round954/finite/report.md) leave substantial late errors. Further discrimination requires controlling internal phases and the timing of the charged one-way waveform.

**Numerical qualification.** [R955](../../round955/cadence/report.md) finds that matching the one-way time step reduces the D240 P−M residuals to −1.014 and −.002 ppm for M and P sources. The unrefined near-null failure overstates the evidence for composition dependence. The late failure persists.
