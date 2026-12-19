# R1116 · Isolated clock timing at half the time step

**Halving the time step reduced the largest inverse clock error from 13.53 to 9.45 ppm.** The worst interval changed location and sign. The change on any individual interval was at most 6.17 ppm. Both the [initial test](protocol.md) and the later [quantitative free-phase forecast](prediction.md) passed.

We repeated [R1109](../../round1109/isolation/report.md)'s v=.2 axially contracted rotating Gaussian and its rest reference in the same undamped, causally distant geometry. The spatial step stays at one. The nonlinear solver, observers and time horizon are unchanged. Every integer-endpoint interval between 2,000 and 8,000 with nominal proper duration at least 1,000 contributes to the maximum.

| Time step | Lab slope ppm | Age-matched slope ppm | Whole inverse ppm | Signed worst inverse ppm | Worst endpoints |
|---|---:|---:|---:|---:|---|
| .1 | +13.979 | +5.587 | +5.319 | +13.526 | 5,166–6,522 |
| .05 forecast | +9.295 | +.902 | +.612 | −12.165 | 6,230–7,252 |
| .05 measured | +9.927 | +1.410 | +1.075 | −9.448 | 6,270–7,292 |
| Extrapolated phases | +8.577 | +.018 | −.338 | −10.384 | 6,270–7,292 |

The lab residual compares equal-lab-time phase slopes. Age matching compares with rest phase at nominal proper age. Inverse calibration uses the measured monotone rest curve to convert moving phase to elapsed time. In the coarse worst window the fine result is +8.594 ppm. In the fine worst window the coarse value was −6.626 ppm. Extrapolating only the two maxima as positive magnitudes would give 8.09 ppm and lose this switch. Extrapolating complete phases or inverse ages instead gives magnitudes 10.384 and 10.389 ppm. They differ by at most .012 ppm on any interval. With the longer 3,000-unit cutoff the fine maximum is 3.808 ppm.

The [free cylindrical model](free_methods.md) includes the spatial stencil, exact radial spectral weights and eight-point interpolation. It reproduces R1103's free complex detector traces within 3.1 × 10⁻¹² relative RMS. For a free axial packet it predicts a temporal bias of +6.116 ppm and a spatial bias of −.0114 ppm at the coarse step, measured at radius ten. Applying only the differences of free phases to the measured nonlinear trajectory predicted the slope to .64 ppm, whole inverse to .47 ppm, worst magnitude to 2.72 ppm and correctly anticipated its new sign. The actual slope changed by −4.052 ppm. These comparisons give a useful scale for temporal bias. They do not establish a spatial error bound for an interacting core.

The fine rest and moving clouds retain 82.48% and 82.84% of launch energy inside radius 100 in the late median. Both pass all 21 current reads. The maximum phase increment per read is below .418 radians. Two time steps cannot determine convergence order. The extrapolated row assumes leading quadratic time error, and its sub-ppm endpoint is sensitive to this assumption. It is not a separate continuum simulation.

Measurements (`results.log`) · Validation (`validation.log`) · [Methods](methods.md) · Free forecast (`free_score.log`) · [Replay](replay.sh)

