# R604 · Timing from sparse real field measurements

**Three point probes passed all five fresh trials without empirical waveform calibration. One positive pole passed one trial unaided and five after prior calibration.** Each probe samples a single real counter in internal row zero at one known point. The input contains 361 samples from an unknown integer start between 400 and 520, ending by 880. The score is the matched R88 timing residual over 900…1100. The primary forecast uses two pole locations and one equatorial location at radius 40, omitting the central probe. All test inputs have new off-grid distance, gain and two complex exterior multipliers.

## Held-out results

Absolute worst errors across five independent cases follow. The amplitude error is the larger complex error of the two sources. Corrected error compares observed rate minus predicted exterior bias to a separately evolved zero-exterior reference. Every listed method selected the correct five times. All reported counts also passed with the additional 1% relative gain requirement.

| Frozen readout | Joint passes | D | Relative gain | Amplitude | Rate ppm | Corrected ppm |
|---|---:|---:|---:|---:|---:|---:|
| Three, primary | 5 | .193 | .002781 | .01291 | .00910 | .00736 |
| Both poles | 3 | .1043 | .0000071 | .02068 | .01533 | .01360 |
| Pole minus equator | 0 | .799 | .00769 | .05199 | .01130 | .01027 |
| Positive pole | 1 | .0857 | .0000228 | .03763 | .01846 | .01276 |
| Center, symmetric estimate | 0 | .0666 | .0000113 | .627 | .27743 | .26932 |
| Prior, three | 5 | .2775 | .00197 | .0110 | .01490 | .00856 |
| Prior, both poles | 5 | .00338 | .0000048 | .01331 | .01496 | .01056 |
| Prior, positive pole | 5 | .00670 | .0000061 | .01864 | .01374 | .00985 |

The primary absolute gain error was at most .003314. Its second-best to best start residual ratio exceeded 6.13 on the shortlist. Using first, second or third differences instead of fourth for the amplitude fit also passed five. The two-pole failures are slight amplitude overruns. The positive pole alone still predicted all five timing and corrected residuals within .025 ppm before calibration. The central control collapses left and right to their mean. Reflection makes ordered recovery impossible at the center, but its failure here does not establish a lower bound on timing from the center alone because that score is symmetric.

## Development and assumptions

[Methods](methods.md) specifies all frozen variants. The CPU source and receiver solve for angular degrees 0 through 8 with the R572 history and spatial overlap prescription, then evaluate actual point values. A pair of linear contrasts cancels common signals. No angular integration of the test measurement enters. The primary receives no empirical residual coefficients. Model and filter choices used prior axial test cases. The calibrated versions fit waveform residuals on twenty earlier cases using both poles, including reflection. They leave the timing formula unchanged.

The final primary recovered the input parameters within thresholds in 15 of 15 overlapping crops of five earlier D260 trials and 11 of 15 earlier R572, R579 and R590 trials. The preselected calibrated variants passed 15 of 15 leave-one-out parameter checks on the latter archive. The five blind cases therefore do not guarantee the same performance throughout the family.

The analysis supplies spatial origin, station coordinates, source axis, counter label, known preparation and translation, sample interval and bounded integer start. The waveform model and the matched flat and zero-exterior timing labels are externally defined. The results establish conditional inference in this family. They do not construct a detector from the dynamics, recover arbitrary source histories or derive a metric.

## Diagnostics

At the exact integer start, the median condition number of the column-normalized six-variable raw waveform Jacobian on the earlier archive is 2.45 for one pole and 777 for center. The median CPU waveform discrepancy SD at the true input is 3.59×10⁻⁶ at a pole and 4.04×10⁻⁷ in the two three-point contrasts. This illustrates how the contrasts can improve performance under coherent model error even with a less favorable local condition number. Local conditioning misses the discrete swap ambiguity.

In retrospective perturbations, adding independent Gaussian noise of SD 10⁻⁷ per field sample preserved the primary five passes. At SD 10⁻⁶ the same protocol gave three passes. These are single seeded perturbations. Giving the positive pole 0.01% additional gain broke the stricter 1% inferred gain condition on all five, though the primary timing and amplitude criteria still passed. At 0.1% mismatch only one timing prediction passed. This sensitivity comes from leakage of the large common signal into a small difference.

A post-reveal remedy profiles start and distance on the positive pole and fits separate constant gains by linear regression per probe at that distance. Normalize all probes to the positive pole before taking the same spatial contrasts. In exact arithmetic, scaling a station by a positive factor scales its fitted coefficient by the same factor and leaves the normalized ratios unchanged. The positive pole search also rescales all objective norms equally. Under imposed station deviations (−.7%, +1%, +.4%) at the two poles and equator respectively, this variant retained the same .01255 worst amplitude and .00518 ppm worst corrected error as with no mismatch. Its reported gain is the effective gain at the positive pole. No independent overall hardware gain and relative gain factors are identifiable without a convention. The remedy has no fresh held-out test here.

## Reproduction

Use the Python environment in ../../round408/clocks/.venv. Check method.sha256 and forecast.sha256 with shasum -a 256 -c on each file. Run forecast.py and compare its stdout to prediction.txt. Run score.py for independent verification against ../compact/sealed.json and the separately evolved controls. The companion ../compact verification also checks the data encoding. The CPU banks are retained in ../cpu260, ../cpu270, ../cpu280 and ../cpu290. Regenerate in a scratch copy via bash jobs.sh. Development diagnostics use bash prior_eval.sh. For post-reveal tests redirect robustness.py and mismatch.py into robust.txt and mismatch.txt, then run noisy_score.py and score_mismatch.py.
