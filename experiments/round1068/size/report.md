# R1068 · Blind finite-receiver predictions for changing edge width

**The finite-body model predicts that .046 works to 1% on the wide edges but fails on all three short-edge paths.** This concerns the corrected launch-projected age relative to the unit weak action evaluated on the predicted finite receiver trajectory. Raw overlap gain should exceed the point ceiling in every late frame for both widths. Shortening the edge increases the fractional excess for M and P. W is predicted to behave differently.

Before freezing I read the [R1062 protocol](../../round1062/) and [R1066 protocol](../../round1066/) only in those rounds. The primary forecast (`predictions.log`) and scripts are hashed in freeze.sha256 (`freeze.sha256`). Width 120 was already known. These are perturbative forecasts, without fitting to either new outcome. All positions use wave-speed-one coordinates. R36, ε=.008. Gains are microtime means on 880–960. Velocity is fitted on 800–960.

| Width | Clock | x450 | x960 | Velocity ×10⁶ | Overlap gain | Ceiling excess | Projected gain | Corrected gain | Path | Error |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 60 | W | 1.4691 | −.0060 | 44.9 | 12525 | 2.72% | 12525 | 11806 | 11449 | +3.12% |
| 60 | M | 1.5416 | .0045 | 26.3 | 12440 | 2.02% | 12420 | 12021 | 11871 | +1.26% |
| 60 | P | 1.5435 | .0036 | 5.6 | 12458 | 2.17% | 12498 | 12038 | 11882 | +1.31% |
| 200 | W | 1.3770 | −.0061 | 38.7 | 9595 | 3.35% | 9595 | 9186 | 9215 | −.31% |
| 200 | M | 1.4192 | .0045 | 38.2 | 9385 | 1.09% | 9375 | 9235 | 9273 | −.41% |
| 200 | P | 1.4199 | .0038 | 21.8 | 9371 | .93% | 9377 | 9227 | 9273 | −.50% |

The R1058 numerical ceiling is 12193.309 and 9284.195 respectively. W at width 200 is close to its measured R947 excess of 3.30%. The ordering here may be within finite-amplitude and mesh errors. The model omits cubic motion, which can matter relative to tiny endpoint offsets. Width 120 M gives overlap 11130.58 versus 11129.13 in R951 on the finer grid.

## Why the amplitude correction helps

Use the isolated unit-vacuum receiver F from [R951](../../round951/reunion/report.md), with the same neutral-stripped launch, width-dependent analytic incident wave, and [R946](../../round946/impulse/report.md) perturbation equations in degrees one and three. The quadratic spherical component Y and dipole gradient U₁ at the center determine the tracked perturbation

    C = Y + x U₁ + x² F″/2.

Here x is the instantaneous R36 centroid coefficient before trend estimation. Include the incident dipole gradient in the channel mean, even though it has zero k2 component. Propagation uses h=1, dt=.0625. Differentiate both the adjacent overlap and the phase projected onto the isolated launch vector, using cubic inverse calibration. For the projected age A, the normalized amplitude is p/s with p=‖k2(F)‖ and s the local scalar including vacuum. Its residual at matched isolated phase has derivative

    δ(p/s) − (p/s)′ δA = δp/s − p δs/s² − (p/s)′ δA.

The three terms are the change in the magnitude of k2, the change in its scalar denominator and the shift of the isolated reference. Integrate them over raw phase-age time to obtain H. At this order the isolated residual vanishes, so integration uses the unperturbed times. The detector reads A+.046H. The first two terms are both responses to the full field and need not be statistically or physically independent.

| Width 120 | Magnitude | Scalar denominator | Reference | H | Coefficient matching path |
|---|---:|---:|---:|---:|---:|
| W | −9611 | −2546 | −84 | −12242 | .0485 |
| M | +1547 | −6381 | −595 | −5430 | .0442 |
| P | +1016 | −6457 | −617 | −6059 | .0433 |

In M and P the sampled incident scalar alone would give −5986 and −6015 in the denominator term at width 120, using the instantaneous predicted displacement. This term carries most of the negative correction. In W the magnitude response dominates. The M/P magnitude terms reverse sign from +2817/+2661 at width 200 to −921/−2077 at width 60. There is also a distinct path effect. Let f be the weighted sum of the three steps, x the demodulated unit displacement and v=x′. For the weak unit action after all edges, integration by parts gives

    ∫ (−x f′ − v²/2) dt = ½∫ f² dt − ½∫(v−f)² dt.

Thus the price of having a velocity history different from the point trajectory is quadratic. Short edges can make this cost large even when the final motion is nearly closed. The numerical forecasts use the original R1058 45-sample Savitzky–Golay derivative and trapezoidal integrals, so this continuum identity is interpretive. The launch-age excess over the ceiling in W changes only from 311 at width 200 to 331 at width 60. Its mismatch against the predicted path grows instead from 380 to 1075. Matching the path would require coefficients .0428/.0337/.0319 at width 200 and .0689/.0632/.0616 at width 60 for W/M/P. The earlier common coefficient benefits from cancellation specific to the drive and receiver.

## Secondary checks and replay

An independent angular extension through degree five, still before seeing any outcomes, gives width 60 overlap gains 12512/12436/12454. The .046 path errors become +2.41%, +1.05%, +1.11%. Thus W failure is more robust than the marginal M and P failures. At width 200 all three errors remain below .51% absolute. Secondary checksum (`secondary.sha256`). The path here is the perturbative prediction, and actual tracker motion, higher orders or grid differences can alter the errors.

Use `shasum -a 256 -c freeze.sha256` from this directory. Run `sh run.sh` for primary results and `sh extra.sh`, `sh mechanism.sh` for secondary results. [Column definitions](legend.md). The split files give species, width, aperture, projected excess over ceiling, H, projected excess over path, the three components, incident-only denominator contribution, coefficient matching ceiling and coefficient matching path. Width-120 original outcomes were already available. No width-60 or width-200 outcome enters these computations.
