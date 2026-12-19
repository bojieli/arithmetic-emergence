# R785 · Two receivers under a common W source

**M loses approximately 24 ppm less time than W over 480–720 at both distances.** At the primary resolution the absolute shifts agree with a common first-order scalar response to better than 1%, and the differences meet R779's 100 ppm tolerance for the two available receivers. The independently estimated differential correction from source motion has the opposite sign. Resolution sensitivity precludes interpreting this small difference as a violation of universal clock response.

R766 W/W and R767 M/W are retrospective. R773 already examined the M rates and the early W/W window. [Protocol](protocol.md) and source-only outputs (`frozen/forecasts.txt`) were fixed before scoring the long W/W window. P records were subsequently obtained and are scored below. All results here are from local reduced records.

## Clock measurement

Compare the left receiver X with its own isolated run. Invert the monotone isolated phase by cubic interpolation at each paired phase. The ppm observable is the least-squares slope of inferred age minus lab time, multiplied by one million. This measures how far along its isolated phase history a paired oscillator has advanced. Other aspects of its internal state need not agree at that age. Each phase is transported between consecutive charge projections at a centroid based on an axial aperture of radius 36. Lab sampling, charge labels, initial phase registration and isolation controls are supplied. The W isolated phase agrees across the two archives within 8×10⁻¹³ radians.

| Distance | Receiver | Raw slope ratio shift | Age shift | W alone | Include receiver motion | Include both motions | Age minus model |
|---:|:---|---:|---:|---:|---:|---:|---:|
|200|W|−3221.49|−3227.59|−3166.05|−3207.32|−3218.37|−9.21|
|200|M|−3193.52|−3203.73|−3166.05|−3207.32|−3225.35|+21.62|
|240|W|−2663.48|−2667.44|−2638.39|−2657.22|−2658.13|−9.31|
|240|M|−2638.71|−2644.11|−2638.39|−2657.22|−2658.61|+14.49|

All rates in ppm, h=.04. The W-alone, receiver-motion and both-motion predictions are slopes of integrated rate deficits with a minus sign. At t=720 the age deficits for W and M are 1.41463 and 1.40840 at D200, 1.02400 and 1.01852 at D240. These endpoint differences accumulate over different transient histories from those represented by late slopes.

## Independent motion correction

Use the positive deficit H of W's neutral mean at the empty left site and the inward derivative G of that deficit. Set v=c²∫G, x=∫v with c=.71276819. Compute source motion u,y analogously using X alone at the empty right site, reflecting the W record for X=W. For an outgoing spherical scalar emitter use

    C = H + G x + (v/c)²/2 + (H/D + H'/c) y(t−D/c) + H u(t−D/c)/c .

The first three terms are shared. The last two approximate changes from radial dilution, propagation delay and the moving-source denominator. More strongly emitting M moves the W source more than W does, affecting the received signal after roughly two crossing times. The model ignores changes in emitted strength, nonradial propagation and interactions with the internal oscillation. Its retardation uses the effective scalar speed, not a measurement of a unique causal front.

| Distance | M−W age | Predicted M−W | Differential residual | Measured motion replacement | h=.08 M−W |
|---:|---:|---:|---:|---:|---:|
|200|+23.857|−6.973|+30.829|−7.401|+11.520|
|240|+23.328|−.480|+23.808|−.792|+49.390|

The replacement uses both paired centroids minus isolated centroids, inward positive, with a cubic Savitzky–Golay fit over 41 samples. This post-score diagnostic changes the predicted gap by less than .5 ppm. Across 25–61 samples it stays negative. Substituting the spherical gradient H/D+H'/c for measured G in both singles changes the point gap by at most .022 ppm. At 540–720 the measured gaps are +20.56 and +26.59 ppm and the predicted gaps −9.55 and −.82 ppm. Across the four nested windows ending at 720 the residual ranges from +27.84 to +31.64 ppm at D200 and +23.81 to +34.53 at D240. These windows are correlated.

## Finite extent and numerical limits

For a smooth free wave in a source-free spherical neighborhood, radius r shell averaging equals temporal box averaging of the central field over ±r/c. The radial wave equation for r times the spherical mean gives this identity, also for a Cartesian derivative of the field. A static harmonic incident field therefore has no such correction. For a slowly varying wave the first term is ⟨r²⟩H''/(6c²).

[Calculation](predict.py) weights the shells by the initial tapered three-dimensional k2 intensity. Physical RMS radii for W, M and P are 22.86, 15.16 and 15.05, giving temporal standard deviations 18.52, 12.28 and 12.19. The code integrates linear interpolation weights over shells, filters incident H and G and the retarded source contribution, and filters the opposing gradient used to accelerate W. Past the last sample it uses the mean of the last 30 samples. This is an averaging sensitivity experiment. It supplies no bound on deformation, changing internal binding, tidal response, material anisotropy or nonlinear scattering.

* At D200 and D240 the resulting M−W forecasts are −6.977 and −.522 ppm. Varying all radii by ±25% changes the differential from the point result by at most .070 ppm. During 480–550 where no future padding is needed even at +25%, observed gaps +28.47 and +10.28 ppm exceed all modeled gaps in magnitude by more than 10 ppm.
* In the arrival window centered at round(D/c)±40 the shell model gives −5.97 and −5.29 ppm versus point zero and observed −2.15 and −.63. A static receiver approximation is less reliable during arrival. The auxiliary harmonic regression in scores.csv is poorly conditioned near the front, so none of these conclusions uses it.
* Changing R36 to R28 or R42 changes the primary gaps by less than .04 ppm. Monotone Hermite interpolation changes them by less than .02 ppm. For 390–440, using a spline terminating at 440 as in R773 gives +3.81 and −9.17 ppm, while using the full 720 reference gives +1.70 and −11.38. The discrepancy comes from endpoint interpolation. The W prefix records agree to within 4×10⁻¹³.
* Opposite-side W/W age differences are −.14 and +.19 ppm at h=.04, but −49.42 and +28.09 ppm at h=.08. The medium need not be reflection invariant. Coarsening changes layer geometry and time step too. Neither the small fine-grid side differences nor a shared sign on the two grids establishes a continuum residual. Radial spacing 2 is fixed. Further tests need matched layer period, axial and radial refinement, and preferably independent internal observables.

## Replay and P forecast

Run `sh round785/clock/replay.sh` from the project root. Set PYTHON to a NumPy/SciPy interpreter if the repository virtual environment is absent. Forecasts (`predictions.csv`), age scores (`scores.csv`), differences (`differences.csv`), checks (`checks.txt`) and summary (`results.txt`) are regenerated. The frozen copies (`frozen/initial.sha256`) preserve the pre-P estimates. When local R779 files appear, the script adds P from each available isolated run before scoring that pair, including P−W and P−M. The frozen proxy scales the M-only signal by P/M tail charge, giving P−M −.080 and −.006 ppm, P−W −7.052 and −.486 ppm at D200 and D240. The proxy assumes equal waveform shape, so retain it separately from the actual isolated-input prediction.

## After P arrived

The updated scores (`results.txt`) give P minus M age shifts of +5.30 and +1.02 ppm at D=200 and 240. The corresponding differences in point predictions are approximately −.09 and −.005 ppm. Relative to the point prediction, P has residuals of +27.01 and +15.52 ppm, M +21.62 and +14.49 ppm, W −9.21 and −9.31 ppm. These are long-window measurements at h=.04 and aperture 36. [R779](../../round779/equal/report.md) gives mesh sensitivity.
