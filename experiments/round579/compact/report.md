# R579 · Identifying a hidden separation from one real counter

**All five blind cases passed jointly.** Both estimators recovered the hidden source separation from three candidates, inferred the two unequal exterior amplitudes, and predicted the previously unseen clock timing. The full nonlinear method's worst complex input error was .01014 and its worst timing error .01009 ppm. When the correct distance was removed from the candidate list, every case failed.

The observations are angular measurements of one labeled counter on two fixed spheres over time. They assume the receiver center, axis orientation, source and clock classes, common translation, sampling convention and time alignment. Success among three known geometries does not establish continuous ranging, a universal clock law or recovery by an observer at one point.

## Design and evidence

The random input file was committed by SHA256 with a fresh 256-bit nonce before launch. Each source multiplier has independent uniform radius .3 to 1.1 and uniform phase. The five distances were drawn uniformly conditional on covering all three candidates. Each case was then inferred independently, without using the coverage constraint or neighboring measurements.

The only supplied observation was an array of raw spatial dipoles and quadrupoles of the labeled counter at r20 and r40 and integer t400 through 1080. The blind archive used fixed dimensions, fixed metadata, and no compression or label-dependent filenames. It contained exactly one 109088-byte array member. Neither timing, trajectory, distance nor source labels were supplied. CPU templates and methods were frozen before the observations. The discrete, relaxed, and continuous forecasts were hashed before revealing labels. The input commitment verified and recomputed arrays agreed exactly. See [design.md](design.md) and [protocol.md](protocol.md).

The table gives the primary nonlinear method using temporal first differences. Rates are the actual j0 residual in ppm over 900–1100 using the R88 neutral-field shell, kinematic term and matched uniform calibration. The correction error is the error remaining after removing the predicted exterior-wave contribution and comparing with the matched both-zero exterior control.

| Case | True and inferred distance | Measured rate | Predicted rate | Max amplitude error | Absolute correction error | Runner-up / best residual |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 280 | .068795 | .067512 | .00625 | .001402 | 8.26 |
| 1 | 290 | −.092587 | −.091429 | .00791 | .000389 | 7.03 |
| 2 | 290 | .000454 | .001016 | .00704 | .000985 | 6.67 |
| 3 | 260 | .040887 | .050973 | .00534 | .003082 | 21.76 |
| 4 | 260 | −.270944 | −.271049 | .01014 | .007109 | 19.54 |

The targets were exact discrete identification, absolute errors below .02 for each complex amplitude, .025 ppm for timing and .025 ppm for correction. The matched timing zero is specific to suppressing the exterior k1 component. Other incident waves can still be present.

## Independent checks and limitations

A second estimator fit the distance to each of three affine response spaces on the raw waveform. It allowed eight free nuisance coefficients, then recovered physical amplitudes using a separate .68–.92 angular-frequency fit at the winning distance. Maximum amplitude, timing and correction errors were .01207, .00710 ppm and .00277 ppm. This uses the same underlying CPU templates as the first method. It is a different analysis of the same five test cases.

* The nonlinear method identified all five separations even with only 16 frames or only the early 256 frames. Neither short record passed the joint test on any case. Distance information was easier to extract than the clock correction.
* The full-record nonlinear r20-only and r40-only estimators each passed 5/5, as did the late record. These remain angular, spatially integrated observations.
* A relaxed affine fit to a single snapshot or to a temporal mean saturates all four scalar directions for every candidate. Exact arithmetic gives a tie. Frozen numerical winners in distance.csv are roundoff artifacts. The scored summary excludes those two controls, with explicit rank checks in ties.csv. Reduced-input compact variants restrict only distance selection. Their subsequent amplitude fits still use the complete record.
* Linear interpolation between the endpoint D260 and D290 templates selected 282 on the hidden D280 case. The separate [continuous inference](../../round583/continuous/protocol.md) missed the one-unit target once, at 288.973 for a true 290. That fitted interval is broader than the discrete problem here, but all five test distances are nodes of its original simulation grid.
* Shell quadrature and derivative controls changed timing by less than .000119 ppm. Changing the aperture shifted one observed residual from +.01600 ppm at R80 to −.01624 ppm at R96. The reported high precision is specific to the prescribed measurement.

## What the residual gap guarantees

![Residual size and model compatibility for prior and blind trials](compatibility.svg)

The closest pair of relaxed spaces, D280 and D290, are separated by 3.92745×10⁻⁶ RMS. Under the fixed templates, an observation within 1.96372×10⁻⁶ RMS of one of those spaces cannot be equally close to the other. The new blind residuals were 0.562–0.640×10⁻⁶ RMS. Independently, the smallest observed half-gap to a competitor was 1.8384×10⁻⁶ RMS, a stability radius for these specific distance classifications. Details and assumptions are in [separation.md](separation.md).

Earlier D300 observations illustrate the danger of a closed candidate list. The closest model was D290 in all five cases, with a runner-up to best ratio above 2. The absolute fit residuals were 3.61–3.74×10⁻⁶ RMS. All five fell outside the D290 compatibility radius. This is a retrospective omitted-distance check. Failure of this test can also indicate wrong source classes, model errors, measurement noise or timing misalignment. A residual ratio is not a posterior probability.

## Replay

Use the round417 relational Python environment from this directory. Run verify.py to check commitments and forecasts and rebuild scores.csv. Run audit.py, ood.py and plot.py for the ambiguity controls and figure. The raw measurements, labels, registered hypotheses, independently simulated templates and predictions are retained here and under ../distance. The supporting output includes verification.txt, audit.txt, compatibility.csv and separations.csv.
