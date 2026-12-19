# R878 · Can event-based motion transfer across profiles?

**At kick .48, the frozen paired test passed on M and P using their isolated R866 clock rates. The verdict for P changes when rest and motion use the same detector.** Independent acquisitions failed the robustness threshold on both profiles. Substituting W’s rest rate gave only 0 and 10 paired passes out of 200.

## Frozen transfer

[Protocol](protocol.md) and method hashes (`protocol.sha256`) fix the [R871 confirmation](../../round871/events/confirm.py). Reuse exactly its seed 872 masks and methods, replacing the axial banks with [R867](../../round867/profiles/protocol.md) M and P at gradients 0, ±.0003. W replay reproduces all 900 rows of R871 .48 exactly. An independent interpolation check against each archived axis trace agrees within 1e−7.

Starting at the supplied center, read an axial radius 24 of 125 real channels at each retained observation. Iterate the variance centroid six times with radius 16, fixed four-unit taper, then interpolate the channels there. Project onto the oriented plane defined by the first two centered samples. Use first passages of eight rays per turn from cycles 2 through 10. This calculation needs spatial coordinates, ordered samples, simultaneous channel values, launch registration and sufficiently close observations to resolve windings. It uses no interval labels.

At shared acquisition indices, form D = x₊ − x₋ − s(φ₊ − φ₋), using the zero-field midpoint slope s of position against phase. Evaluate D at interpolated zero-field crossings. Fit its second derivative in phase and divide by .0006 to get A. The direct comparison interpolates the signed positions separately at equal phases. The independent control uses different masks for the three runs. All variants use the same unaltered R871 code.

The response hypothesis predicts −A = H₀ + 2s² where H₀ = (.713625356/ω)². Measured H = −A − 2s². Scoring supplies the speed and externally timed rest angular rate ω. The frozen R866 calibration uses rolling learned ticks with slope over frames 40–200 on [R813](../../round813/transfer/) isolated axis samples. Ratings refer to relative **curvature** error −A/(H₀+2s²)−1. Robustness requires 90% of masks within 2%. The 200 primary masks have integer gaps 1–5. Each profile uses just three moving histories, so the fractions measure sensitivity to acquisition, without independent physical replication.

| Profile | Isolated ω | Paired error 5th / median / 95th (%) | Paired passes | Direct shared | Direct independent | Paired with W ω |
|---|---:|---|---:|---:|---:|---:|
| W | .406766 | −.71 / +.57 / +1.57 | 198 | 126 | 33 | 198 |
| M | .392915 | +.78 / +1.23 / +1.65 | 199 | 199 | 147 | 0 |
| P | .387577 | −1.99 / −.68 / +.83 | 190 | 156 | 135 | 10 |

With W calibration the M and P paired median errors rise to +4.14% and +3.38%. On 100 wider-gap masks (1–7), paired counts are 90, 96 and 61 for W, M and P. Dense paired errors are +.90%, +1.27% and −.79%. No detected misses, repeats or aperture clipping occurred in either panel. Minimum retained plane power at gaps 1–5 was .980 for W, .924 for M and .647 for P. The latter shows substantial signal outside the measured plane. Summary (`summary.csv`), dense checks (`results.txt`) and audit (`audit.csv`)

## Calibration sensitivity

The R867 filtered Hilbert rest rates differ materially from R866 learned rates for P. As a diagnostic, [replay on rest banks](calibration.py) uses R839 axial data for M and P and R847 for W. The learned R24 rate agrees with the isolated trace rate to within 1e−10 in both new profiles. With all motion estimates fixed, change only the rest detector. Counts below are paired passes out of 200.

| Profile | Hilbert ω | Hilbert passes | R871 oriented ω | R871 passes | Median H | R871 H₀ | H passes with R871 |
|---|---:|---:|---:|---:|---:|---:|---:|
| W | .406944 | 198 | .407015 | 198 | 3.119 | 3.074 | 123 |
| M | .394559 | 189 | .394633 | 187 | 3.396 | 3.270 | 0 |
| P | .394561 | 180 | .394687 | 176 | 3.336 | 3.269 | 92 |

With the same oriented detector for rest and motion P falls four passes short. Direct shared interpolation now scores 180 on M and 196 on P, while independent interpolation scores 124 and 175. These sensitivities leave no preferred estimator selected across profiles. The larger relative error of H follows from subtracting 2s². Even under the original calibration just 14 M masks and 106 P masks recover H to 2%. All fixed-estimate calibration checks (`calibration.csv`)

The test constrains a combined motion and clock response on a particular path. It cannot separate acceleration in external time from phase response, remove the synchronization requirement of D, or identify the trajectory of a stable body. [R867 energy centroids](../../round867/profiles/report.md) have different responses.

Run `sh round878/transfer/replay.sh` from project root. [transfer.py](transfer.py) retains the R871 per-mask files with W as the original reference in the err column. The summary recomputes errors from the same A and s with each isolated calibration.
