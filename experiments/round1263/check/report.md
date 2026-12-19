# Independent audit of the three R1263 inputs

**The tangent forecast passes the late trajectory threshold for the feedback reduction on all three inputs. Both forecasts fail on the full nonlinear equations on all three.** The rapid train nevertheless keeps both actual readings within the absolute timing and age gates for both models, both signs and both resolutions.

## Input check

[Independent code](independent.py) uses the stated pulse list and a cosine expression for each finite lobe. It integrates from the start to the truncated observation time using 18-point Gauss–Legendre quadrature. On all 6,145 half-unit samples the largest disagreement with [wave.py](../blind/wave.py) was 5.0×10⁻¹⁶ in unscaled profile and 5.5×10⁻¹³ in unscaled primitive. A full lobe with weight w and duration d contributes .02 wd/2 to the positive signed integrated shift. The net shifts are **4.8273, 0 and .6643** for unequal, balanced and rapid. The balanced condition cancels the net integral and allows a nonzero field history.

## Forecasts

Compute the forward mode quadratures directly as (Re q + Im p/m, Im q − Re p/m) in the stored real channels. Use unwrapped atan2 and invert the matched rest phase by monotone cubic interpolation. Subtract laboratory time plus independently integrated incident shift. Take half the difference of the two signed errors. Over 1200–3072 inclusive the pooled statistic is the Frobenius norm of the forecast error divided by that of the observed two-column error series across 3,745 samples. The forecast file already contains the .02 factor. The zero prediction scores one.

| Input | h | Tangent → reduced | Tangent → full | Reduced → full |
|---|---:|---:|---:|---:|
| Unequal | .5 | .01429 | .86153 | .87151 |
| Balanced | .5 | .03305 | .85737 | .88410 |
| Rapid | .5 | .01557 | .99171 | .99797 |
| Unequal | 1 | .04166 | .85243 | .87031 |
| Balanced | 1 | .07799 | .84434 | .91535 |
| Rapid | 1 | .05427 | .98546 | .99936 |

The .20 gate is per input. Fits (`fits.csv`) include ordinary and central relative errors and absolute RMS relative to the zero forecast. For rapid on h=.5, full error RMS is .00622 with a zero forecast and .00617 using the tangent. The forecast explains little of this small signal.

## Actual timing

Absolute checks (`actual.csv`) cover all samples for both signs and phases and their difference. Intervals must span at least 32 prescribed units. Checking separations through 133 samples suffices because each step advances by more than .48. Any longer interval can be split into two valid subintervals at sample 67, and its rate is a weighted mean. The code checks positive phase turns below π, amplitudes above .05 of launch and both nonneutral energy denominators including rest.

| h=.5 | Reduced worst ppm | Reduced worst age | Full worst ppm | Full worst age |
|---|---:|---:|---:|---:|
| Unequal | 380.77 | .05237 | 443.44 | .06894 |
| Balanced | 531.74 | .10244 | 655.57 | .10934 |
| Rapid | 217.22 | .01338 | 293.82 | .02291 |

The two grids give the same decisions. With 500 ppm and .05 age limits only the positive full-model case passes on unequal. Neither sign passes balanced in either model. Both signs pass rapid in both models. The unequal failures are age errors despite acceptable rates. A late prediction failure and an inaccurate clock are distinct outcomes.

The independent scorer was run before reading the primary score tables. [Comparison](compare.py) found maximum discrepancies 2.23×10⁻¹¹ in forecast statistics, 1.43×10⁻⁸ ppm in the 72 absolute peaks and 2.28×10⁻¹³ in maximum ages. Run sh replay.sh to repeat both computations. This audits supplied records without new evolution or a separate test of forecast provenance.
