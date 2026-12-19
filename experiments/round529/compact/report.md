# R529 · Does the correction transfer to a compact receiver?

The broad B and compact C sources give qualitatively different answers. With C as source the angular deformation of compact A agrees with the neutral tidal model. With B, the measured timing offset has the opposite sign from the tidal prediction, even with two symmetric B partners and zero motion of A. This tests the limits of treating a radiation-bearing object as a neutral monopole.

## Sensitivity first

Use R511 AB data before rerunning anything. At D=220, R=88 over t=900–1100, dt=.05 h=2, the isolated-subtracted A timing offset is −.983 ppm across the five translations of reversed B. Translation SD is .602 ppm. Halving dt from .1 changes the mean by 1.66 ppm. Moving the aperture to 96 changes it by .107. The predicted even-mode effect of +.089 ppm lies below those changes. A lone rate measurement cannot resolve that prediction.

We first ran matched controls for isolated A in its constant initial ambient vacuum 1−Q/D. Subtracting each control's entire measured-minus-incoming rate as in R523 gives −.953 ppm at dt=.05 and −1.006 ppm at dt=.1. The h=1.5 dt=.1 mean is −.994. This reduced timestep sensitivity motivated the more discriminating two-sided mirror tests. A rests between partners at ±220, both internally reflected and translated by j, with matching initial scales as R512. Each source uses the other's and the central A's measured scalar tail. No constraint or velocity is imposed in the dynamics. The direct shell follows the receiver, with R=88, angular quadrature and null derivative controls. Single-source cases use A as the first letter, mirror cases use A in the middle. A=.394591845, B=.407, C=.38798.

## Primary timing and shape

Means and population SD over all five relative translations in ppm of isolated A rate. Matched to uniformly scaled controls. Forecasts from R529/tide. The single predictions use even degrees 0,2,4,6 at h=2, and the mirror predictions use nonlinear degrees through 8. The reported complex shape error is the RMS difference divided by predicted RMS for W₂/W₀ over times 400…1080 and radii 20,40 at the unshifted launch, using simultaneous events in the receiver rest frame. The subscripts refer to Legendre degrees of the internal k=2 carrier.

| Clocks | Observed timing | Prediction | Shape error | Shape error at radius 60 |
|---|---:|---:|---:|---:|
| AC | +.391 ± .006 | +.247 | 1.32% | 2.64% |
| CAC | +4.019 ± .029 | +4.076 | .89% | 2.71% |
| AB | −.953 ± .602 | +.089 | 25.60% | 73.54% |
| BAB | −1.380 ± .761 | +.869 | 23.49% | 65.11% |

CAC unshifted at dt=.1 gives +3.654 ppm, compared to +3.719 predicted at that timestep. The CAC signal is larger than changes under timestep refinement or aperture variation. AC passes the absolute .25 ppm tolerance, though a .144 ppm discrepancy relative to .391 is too large for a precise quantitative rate claim. AB and BAB fail the sign and magnitude tests. Changing R from 80 to 96 shifts BAB by .266 ppm and CAC by .023 ppm. AB j=0 at h=1, dt=.05 gives −1.746 versus −1.763 at h=2. The negative discrepancy is robust. The translating model for this compact receiver is strongly mesh-sensitive, changing from +1.576 at h=2 to +.268 h=1 and +.186 h=.5. Attributing that change to the full axial solver is not supported by its measured convergence.

A major difference is visible at the waveform level. AB has angular quadrupole RMS .00445 in the comoving frame versus .00427 predicted. Despite these similar norms, the complex mismatch is substantial. In the unshifted AB and BAB tests, over 91% of the discrepancy power at every tested radius falls near the negative sum of the two carrier frequencies, within .05 of approximately −.80. This band was identified after the primary test. A phase-dependent wave from the oppositely rotating partner is a candidate.

## Changing the initial wave

Repeat the five translations with a smooth taper over r=100…160 on the k=±1 part of each B partner, in both the initial field and time derivative. The neutral component and k=±2 carrier and the subsequent evolution law are unchanged. This is the R510 intervention with reversed rotation, t=900–1100, h2 dt=.05 and R88.

| Pair | Original mean ± SD | Tapered mean ± SD | Change |
|---|---:|---:|---:|
| AB | −.953 ± .602 | −.092 ± .161 | +.861 |
| BAB | −1.380 ± .761 | +.438 ± .241 | +1.818 |

The offset change nearly doubles with two sources. The remaining BAB mismatch of −.431 ppm exceeds the .25 ppm threshold. Without A, two B sources generate incoming-minus-direct-center biases of .416, .483 and .552 ppm at R80,88,96. After taper these fall to .029, .041 and .057. Their change is smaller than the full offset shift. These are a sensitivity check because removing A changes the partners' motion as well as their initial scale. They cannot be subtracted as a precise calibration.

## Changing the partner translation

A separate diagnostic uses all five translations after noticing the frequency signature in j=0. Under translation by j, the reflected companion contributes a k=2 detector signal with phase factor exp(4πij/5). Fourier analysis across j tests that signature. For AB at r20,40, the shift harmonic 2 carries 99.764% of the total complex discrepancy power. The mean of the five complex trajectories differs from the predicted tidal trajectory by 1.22% RMS. At radius 60 the mismatch drops from 73.54% for j=0 to .89% after averaging. The average discrepancy in the clock's phase slope survives even when the mean angular shape agrees. The averaging was a follow-up diagnostic and the original single-run shape criterion failed.

![Rate response and quadrupole of the compact receiver](shape.svg)

An independent R529/tide calculation evolves B in the prescribed scalar background of A. For AB the directly superposed B wave matches the measured raw W₂ translation harmonic at radius 60 to 7.2% RMS of the measured norm. At 40 and 20 the mismatches rise to 33% and 70%. Direct superposition becomes insufficient toward the center, consistent with additional scattering in A. Neither measurement specifies a unique scattering law.

In BAB the same shift harmonic carries 99.935% of the quadrupole discrepancy power at r20,40, with a mean shape error of .55%. Tapering the initial k=1 component changes the j=0 quadrupole by less than .81% of the original mismatch in either geometry. This is a second distinction between the slope response to the initial radiation and the time-dependent contamination by the partner carrier.

A subsequent R529/tide model projects the waves emitted by independently evolved B partners onto A, then solves the nonlinear response inside A. For the four nonzero BAB shifts unseen in that model's initial shape test, it predicts the complex angular ratio to .390% RMS across r20 and 40. The observed shift harmonic 2 agrees to .087%, .085% and .131% of measured norm at 20,40,60. Tapered BAB mean and SD are predicted +.4564 and .2409 ppm versus observed +.4382 and .2412. These comparisons were developed after learning the D220 anomaly. R540 reserves new separations for prospective transfer.

## Replay

63 evolutions including 8 calibration runs, 22 initial source and control runs, 6 angular replays, 10 spatial or taper checks, 7 two-sided radiation tests and 10 angular follow-ups. Additional single AB shift histories are from R511. Data in data/ use the R488 profiles, processed in memory on cloudml2 GPU1. In a fresh directory use build.sh and build_angular.sh, then run.py, plan.py, angular.py, supplement.py, broad.py and allangles.py sequentially on a free device. Each skips completed outputs. Local scripts detect.py, calibrate.py, analyze.py, verify.py, angles.py, spectrum.py, combine.py, wave.py, charged.py and plot.py use the R417 environment and R511, R529/tide and R488 archives. fetch.sh and fetchangles.sh refresh from /public-tools/r529. scores.txt compares the new runs, calibrate.txt includes the R511 five-shift single-B mean, and verify.txt reproduces 279 matched scores within 4e−11 ppm. These numerical experiments concern the prepared 25-component axial sector over 1100 units. They do not establish generic formation, lifetime or species-independent clocks without preparation controls.
