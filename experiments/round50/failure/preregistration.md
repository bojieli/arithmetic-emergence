# What fails when a tag becomes unreadable?

This local decision record precedes the round 50 runs. Round 49 found transport, phase continuity and linear sign forecasts jointly on arithmetic W. On flat ordinary graphs, a three-sample readout restored clock continuity but the fixed frequency forecast failed. Here we separate two questions. Is changing the bit still physically detectable near the carrier in principle? Can one decode the bit with one local measurement and stationary calibration?

## New data

Freeze the real-field equations, time step, tags and four graph/shape choices from round 49. Use new velocities 0.30 and 0.47, held-out signs ±0.005 and only stationary +0.01 calibration. Use W, X and the equal X–W diagonal in every case. Periods are (160,40,160), T = 240. This tests 24 paired sign cases. Confirm the two contrasting graphs (arithmetic magnetic and connected flat ordinary) at v = .30 on (240,60,240), all directions, same horizon and original stationary calibration. No outcome-dependent selection. There is no continuous train/test split within a traveling run.

## Physical discriminator

Run the two signs with identical carrier, graph and trajectory preparation. Compare the nonuniform residue components of u and centered velocity at every site between the two solutions. At each base point sum the squared field and velocity differences after subtracting each difference's residue mean. This measures distinguishability of the internal component and excludes carrier-only changes. Also record the full unprojected difference as a check. This diagnostic has access to both counterfactual states and is not the decoder. Track the mean position of the two energy centroids. Sum contrast in a radius-five ball centered there, around the starting site, and around the axial projection (0,0,W). Report absolute local contrast relative to initial total contrast, alongside the fraction of current contrast localized there. Use times 121–239 (119 samples), well after release and excluding the last sample to permit centered filters.

* Call local contrast retained if median absolute local contrast is ≥0.25 times the initial total, and median local fraction is ≥0.5.
* Call it depleted if both medians are ≤0.01. Otherwise call it mixed. If the external contrast is appreciable this concerns local loss only. Global conservation is not assumed.

## One-record decision rules

For the tag first Fourier coefficient D at the independently tracked center, use the positive-frequency readout A = [D(t) + (D(t+1)−D(t−1))/(2i sin 1.3)]/2 from round 49. Use unwrapped carrier phase C from the same center. Calibrate only from a stationary +0.01 run for the same graph and preparation. Test both rules across all graphs.

* Fixed relative phase. Estimate angle δ of the mean of exp(i(arg A − C)) over stationary times 20–60. Forecast C(t) + δ.
* Relative frequency. Fit unwrapped arg A against C with intercept and slope in the stationary record over times 1–60. Forecast with these same coefficients applied to the moving C(t). Both C and arg A are initialized at t = 1 with their principal angles and then unwrapped.

Project A onto the predicted phase and decode by sign. Normalize by the nominal unsigned input amplitude. A decoder succeeds for a condition if both signs are correct in at least 99% of samples and have signed projections above 0.25 in at least 95%. There is no switching between rules within or across runs when reporting per-rule performance. Report every result including controls. Carrier tracking and phase history are supplied. Repeated times do not constitute independent trials. A decoder pass at retained contrast resolves a measurement failure under those conditions. A failed decoder alone does not establish information loss.

These are new points on already explored families of model, topology and initial data. A pass cannot establish uniqueness or identify fundamental physical laws.
