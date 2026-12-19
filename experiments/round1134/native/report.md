# R1134 · Three launch prescriptions at half speed

**Keeping the rest peak and widths produces a slow clock. The worst interval loses 7733.53 ppm and every interval spanning at least 3000 proper units fails.** The measured path gives essentially the same discrepancy. This completes the controlled speed-.5 comparison with [R1126](../../round1126/axial/report.md) and [R1131](../../round1131/matched/report.md).

## Apparatus and results

Each launch carries the same k=γmv phase gradient and advected Gaussian convention. Native means the unmodified rest envelope with that imposed motion. The amplitude arm multiplies the peak by γ^(−1/2). The axial arm divides longitudinal width by γ. All three are rigid approximations with a supplied speed. Run h=1, dt=.05, ρ_max=4800, z=±7000 to t=8000 in the homogeneous positive-chirality five-field sector. Use the [R1123](../../round1123/timestep/report.md) isolated rest, matching numerical law. At ρ=10 and z=.5t, compare first harmonic phase over 2000–8000 by converting each moving phase to its measured rest age. Compare changes against Δt/γ. [Protocol](protocol.md) and full results (`reference.log`).

| Profile | E/(γ E₀) | Late E100 fraction | Whole inverse ppm | Signed worst ≥1000 ppm | Failing ≥1000 |
|---|---:|---:|---:|---:|---:|
| Native | 1.154476 | .78826 | −3496.05 | −7733.53 | 99.7505% |
| Amplitude | .999805 | .80779 | +490.89 | +1830.70 | 47.9991% |
| Axial | .999897 | .82346 | +4.93 | +35.58 | 0% |

The native lab slope difference is −3829.76 ppm. Matching the rest ages gives −3986.03 ppm. Both the sign and the expected timing failure were observed. The maximum occurs at 6226–7381. At the longer minimum duration of 3000, all 3,216,916 windows miss by more than 500 ppm, with worst −4757.58 at 3712–7387. The phase magnitude stays above 2.179 times launch in the analysis window and all 21 late current checks pass. The failure is not a loss of chirality. The scalar difference from rest has RMS .01385 late, relative complex fundamental RMS is 1.614, and phase difference divided by m has RMS 17.20.

A tracking sensitivity (`track.log`) gives fitted intensity, peak and energy speeds .500624, .500671 and .500575. Correcting both phase position and speed yields −3830.08 ppm lab. Integrating the tracked speed using 201, 501 or 1001 centered samples yields maximum errors between 7732.90 and 7760.76 ppm. This still assumes a known search aperture and uses future samples.

## Predicting the early scalar discrepancy

The [secondary forecast](early.md) was frozen during integration before reading the native and amplitude records. In rest coordinates the longitudinal squared-source envelope has width γW when the lab width is W. In the [R1115](../../round1115/cauchy/report.md) integral replace ℓ² in the radial Gaussian exponent by ℓ²(1−μ²+μ²/γ²), and multiply the source by 1/γ only in the amplitude case. The moving turn-on surface and stationary subtraction remain unchanged. This rigid estimate omits diffraction, backreaction and time evolution of the source.

| Profile | Predicted mean difference at t400 | Measured | Relative RMS error over 0–400 |
|---|---:|---:|---:|
| Native | −.001762 | −.001939 | 4.86% |
| Amplitude | +.000861 | +.001100 | 9.19% |
| Axial, known control | +.000000021 | −.000002418 | .97% |

Both held-out signs and both 10% RMS targets pass. The axial endpoint is near zero and its sign differs. The curve comparison (`early-test.log`) supports the source-shape mechanism early. Extending the rigid approximation to late phase would require an additional calculation.

## Verification

Run `sh replay.sh` here to verify hashes and rescore. Independent raw reduction (`remote.log`) gives maximum discrepancy below 4.2×10⁻¹⁷ at the sensor and 1.02×10⁻¹³ on E100. The interval search using running extrema agrees within 5×10⁻⁹ ppm. R1116 rest (`score.log`) changes the worst individual interval by less than 4×10⁻⁸ ppm. These results concern one imposed speed, a finite grid and a selected packet family. Equal launch energy and long-lived localization do not by themselves fix a clock.
