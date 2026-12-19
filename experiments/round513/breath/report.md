# R513 — A radial oscillation predicts the moving clock residual

The .394591845 mixed and pure cores have distinct radial oscillations with rest periods near 707 and 732. Compression increases central amplitude and slows the carrier. The independently measured rest oscillation accounts for most of the varying clock error in the R503 kicks. It does not predict the mean clock offset. The weaker .407 mixed core requires longer moving records.

## Independent rest measurements

Use R494 data with the R501 three-dimensional radial orig solver and its exact first variation. For each nonzero counter component of both X and P impose the tangent −(3/2 + r∂r)f. This preserves its spatial L² norm to first order. The initial neutral profile, including the monopole, is unchanged. Fit the fractional variation of the central k=2 vector norm to an affine trend plus sinusoid. Search periods 100 through 4000. Fit the angular rate from Im(A†P)/|A|² independently. Its tangent divided by its background carries substantial fast oscillations, so integrate this fractional rate and take centered 101-sample slopes. Time is sampled in units of one. The comparison uses a response magnitude at the fitted norm period and the relative phase of those two coefficients.

We knew the mixed pilot minima when registering this test. The 100…2100 norm fits gave 710.73 mixed, 727.36 pure and 1841.06 weak. The weak estimate used only 1.09 cycles. We then registered longer rest predictions before examining the reduced moving traces. The following fits cover 100…6400.

| Core | Norm T | Rate T | Norm phase in cos(ωt−φ) | Rate minus norm phase | Rate/norm magnitude | Norm R² | Rate R² |
|---|---:|---:|---:|---:|---:|---:|---:|
| mixed | 707.23 | 706.98 | −3.123 | 3.123 | .010128 | .993 | .990 |
| pure | 731.79 | 731.11 | −3.096 | 3.134 | .013643 | .984 | .945 |
| weak | 1731.77 | 1724.26 | 3.115 | −3.131 | .005149 | .994 | .993 |

Each rest control changed one parameter from h=1, dt=.05, R=400 with the last 200 damped. Halving h moved all norm periods by less than .004 time units. Halving dt moved them by at most .17. Enlarging R to 750 moved them by at most 1.03. Direct signed ±.001 differences agreed with the tangent to .004 period units. Using t=1000…6000 gave 707.20, 732.36 and 1724.63. These numbers indicate window dependence and box sensitivity, especially for weak binding. An isolated undamped eigenfrequency has not been established.

## Forward prediction on R503

Take the R518 reduced traces from R503. Use the measured speed to predict T_lab = T_rest / sqrt(1−v²). Fit only the log of the moving-to-rest amplitude ratio to a sinusoid at that period plus an affine trend. Multiply the sinusoidal component by the **negative** rest response magnitude, corrected for the small change in 101-sample slope attenuation. Compare to the measured fractional rate residual φ̇_move / (φ̇_rest sqrt(1−v(t)²)) − 1. Remove an affine trend from each side before scoring. The phases and amplitudes of the moving excitation are measured from the norm. No rate fit enters the prediction.

| R503 peak track 200…2050 | Predicted T | Cycles | Predicted rate amplitude ppm | Fitted ppm at predicted T | Prediction R² |
|---|---:|---:|---:|---:|---:|
| mixed strong | 785.39 | 2.36 | 438 | 461 | .993 |
| pure strong | 812.58 | 2.28 | 677 | 710 | .947 |
| mixed slow | 710.53 | 2.61 | 19.3 | 20.2 | .966 |
| pure slow | 735.20 | 2.52 | 29.5 | 30.7 | .944 |
| weak strong | 1930.74 | .96 | 218 | 241 | .989 |

Centroid results agree to .002 in R². The mixed and pure strong free norm fits in R518 gave 787.06 and 806.38. The proper periods differ from the long rest prediction by +.21% and −.76%. The rate response is about 5% stronger than predicted on both cores. Weak has too little time coverage for a period claim. The slow kicks have substantial non-sinusoidal amplitude fluctuations despite the coherent rate signal.

A post-hoc split check learns speed and norm from t=200…1000 and predicts the oscillatory rate over 1001…2050. For strong kicks the mixed and pure prediction R² values are .990 and .920, falling to .442 and .599 if the rest period is used directly. At slow speed there is no separation (.961 and .918 versus .963 and .925). These are conditional tests with affine trends removed from the scoring interval. The wave operator supplies the limiting velocity. Different kicks excite different states and the number of cycles is small. A common origin for the residual and radial motion is supported. Universal time dilation and the selection of this wave operator remain open.

## A boundary failure and an independent rest control

R518 multiplies every nonzero counter mode by 1±.005. This changes the monopole source at first order. The original R400 absorber returned an error to the central rate after t≈400. Although the mixed amplitude period over 200…2050 was 709.53, the rate period was 724.08. The rate derivative RMS after mean subtraction differed from the independent R518 mixed pilot by 39.9% of the pilot standard deviation.

At R1300 damping starts at 1100, outside the round trip for localized disturbances over the fit. The discrepancy drops to .86% of the pilot standard deviation. The radial mixed norm/rate periods are now 709.49/709.38 compared with 709.03/708.86 in the axial R518 h=2 dt=.1 pilot. The pure radial values are 730.63/729.40. Starting at 400 gives 709.28/709.71 and 735.98/729.40. The weak estimates vary by more than 100 with the window and have too few cycles. The size perturbation used for our original prediction is different from this amplitude perturbation and has much less monopole response.

A cheap alternative is to damp only internal zero-mean deviations and use a one-sided outgoing condition ∂t ū + ∂r ū = 0 for ū = r⟨X−1⟩ at the edge. For R400 with this boundary the mixed, pure and weak norm and rate periods over 200…2050 for the amplitude pair all agree with R1300 to .09. Over 100…6400 the norm periods are 707.83, 733.21 and 1730.68, respectively. The outgoing version of the original size perturbation gives 706.96, 731.52 and 1731.49 with response magnitudes .010437, .013886 and .005139. The boundary systematic in the mixed response is about 3%. corrected.txt applies these post-hoc values to R503. The pre-registered comparison remains in forward.txt.

For boosted controls with no explicit radial excitation, the corresponding R² values at the original prediction are .819 mixed, .212 pure and .948 weak (<1 cycle). The pure boost result limits the mechanism. Even an unrestricted amplitude and phase fit of the rate at the predicted period gets only .213. Other fluctuations dominate that small signal.

## Replay and data

Run sh replay.sh in this directory after R501 on cloudml3. This rebuilds the radial runs on CPU and scores them locally with NumPy and SciPy. The moving comparison uses R518's local R503 trace reductions. The pilot comparison also needs the R518 mixed rest pilot traces. Raw radial central time series are already here. In each npz file A and F are the norm and signed angular rate. a and d are the tangent fractional changes, valid only for zero ε. All samples are one time unit apart. In periods.txt, ampfit.txt, widefit.txt and outfit.txt the columns after path are fit interval, norm period/amplitude/phase/R², rate period/amplitude/phase/R², response magnitude and relative phase at the norm period. In split.txt cycles refers to the test interval, and the leading flag is one for dilated periods.
