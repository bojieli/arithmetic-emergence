# R1165 · A four-event obstruction at h=10/13

**For the stationary and speed-.5 k2 W70 records with aligned launch phase, any single nondecreasing phase calibration misses at least one eligible interval by 530.997 ppm or more.** This retrospective test uses R1146's solver and an independent four-event check. It is stronger than failure of the registered stationary inverse. It applies to this finite, discrete nominal-path pair with a fixed common phase origin.

## Four events suffice

The [independent check](witness.py) accumulates successive complex phase increments of the measured second mode. It gives

    moving(2396) < rest(2074) < rest(3110) < moving(3591)

with outer gaps .01923020 and .00294605 radians. A nondecreasing function of that phase must give the enclosing moving interval at least as much elapsed time as the enclosed rest interval. Yet the rest duration R is 1036 and the moving duration M is 1195√.75 = 1034.90035752. Both exceed the 1000 cut. If both estimates have fractional error at most e, then (1+e)M ≥ (1−e)R, giving e ≥ (R−M)/(R+M). At 500 ppm the constraints conflict by .0641923 time units.

The [difference constraints](calibration.py) certify a monotone table at 531 ppm up to numerical roundoff. This brackets the optimum to .003 ppm for the measured events. The upper bound gives an existence check on the fitting set. Retrospectively shifting the moving origin by +.15 radian and refitting permits 499 ppm (`margin.log`) across all 24,251,782 stationary and moving intervals. This adjustment was selected after a search for gaps in the offset exclusions. It allows a trajectory-dependent origin and does not demonstrate transfer. A bound for a single fixed origin cannot exclude all shifted, filtered or path-dependent receivers.

## Registered inverse timing test

Using the measured stationary phase directly, the worst error is +1148.327 ppm on 2392–3592. There are 33,179 failures in 11,744,281 overlapping windows. For durations ≥3000, the maximum is +430.065 ppm and there are no failures. Full interval +45.443 ppm and matched slope +46.625 ppm conceal these excursions. The subset with both moving endpoints exactly on grid nodes still reaches +991.586 ppm on 2400–3600 and fails 71 of 29,646 windows. That subset still uses the interpolated stationary inverse.

Both phases advance monotonically, with amplitudes above 1.68 times launch throughout scoring. Median E100 is 59.99% at rest and 62.56% in motion. All 21 current checks pass in each arm. Independent discrete launch energies agree to 8×10⁻¹³ relative and raw sensor interpolation checks to 1.1×10⁻¹⁴ absolute. The four-event bound is exact for the numerical ordering and does not establish a continuum bound. Run bash replay.sh for calibration and scoring. The optional spatial comparisons in compare.py depend on which completed adjacent trajectories are present.

## Spatial comparison at fixed dt=.025

With stationary calibration at each mesh, the worst errors at h=1, 10/13, 2/3 and .5 are +785.28, +1148.33, +1270.36 and +1385.53 ppm. The maximum changes on aligned intervals comparing 10/13 to the other meshes are 493.09, 139.29 and 274.66 ppm in that order. The RMS differences are 88.02, 21.56 and 44.38 ppm. The primary failure persists on each grid. This comparison does not transfer the four-event certificate to another grid.
