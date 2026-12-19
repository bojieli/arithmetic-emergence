# R572 · Predicting a clock shift at a new distance from one real counter

**All five blind pairs passed** using the projected model at the correct separation, D290. The primary measurement used the spatial dipole and quadrupole of one real counter at radius 40. Its largest source-amplitude error was .01401 and its largest timing error .00685 ppm. The same estimator with D260 templates failed all five cases.

The result shows how to calculate the responses for known source geometry without measuring calibration pairs at the new distance. It still requires known profiles, clock alignment, orientation, source separation, angular access around a known center and a long time record. It does not show how an observer infers those conditions.

## Blind design

Five independently drawn source pairs used the same OS-random annular prior and prelaunch SHA256 commitment as R568. Raw observations contained only unnormalized dipoles and quadrupoles of a single real component (internal row zero, counter zero) on fixed spheres at r20 and r40, t400…1080, j0. The primary geometry estimator used only the r40 columns. No measured D290 calibration, timing control, source label, centroid or other counter entered inference. The D290 CPU models and methods were hashed before retrieving the measurements. Both forecasts were independently hashed before the label, timing and control data were retrieved. The raw arrays replay exactly and the commitment verifies.

The primary geometry method uses 16 simulated D290 responses, first temporal differences, a Hann window, and angular frequencies .75–.90. The compact method uses 15 simulated responses, fewer quadratic terms, undifferenced data, both radii and the .68–.92 band. Both methods use simulated templates from the same independent solver. D260 development used older observations. See [method.md](method.md) and the separate projection scripts for details.

## Blind scores

Each case requires errors below .02 for each complex source amplitude, .025 ppm on the actual j0 R88 rate and .025 ppm on the corrected result relative to the zero-exterior preparation. Table entries are maxima over five cases. The timing interval is 900–1100.

| Inference | Amplitude error | Rate error ppm | Corrected error ppm | Passed |
|---|---:|---:|---:|---:|
| CPU290 r40 primary | .01401 | .006846 | .005299 | 5/5 |
| CPU290 same band r20 | .02500 | .007317 | .005770 | 1/5 |
| CPU290 both radii, full differences | .00930 | .002779 | .002360 | 5/5 |
| CPU290 both radii, first 64 frames | .10988 | .036663 | .035116 | 0/5 |
| CPU290 both radii, first 16 frames | .13201 | .052790 | .051244 | 0/5 |
| CPU290 r20, t800–807 | .10529 | .048225 | .046678 | 0/5 |
| CPU260 r40 primary | .87340 | .473535 | .294589 | 0/5 |
| Compact primary, both radii | .01405 | .005303 | .003799 | 5/5 |
| Compact broad band .30–.95 | .04276 | .011970 | .010466 | 0/5 |
| Same broad band with background projection | .00810 | .003010 | .001506 | 5/5 |

The broad-band control removed the component parallel to the simulated zero-input quadrupole in the complex frequency spectrum. This suppressed a coherent template discrepancy. The shorter-window failures show that the success at D260 using measured, timestamp-matched responses did not carry over to a short uncalibrated record at D290. This comparison does not establish a minimum duration.

## Controls and scope

The matched zero-exterior R88 control was +.21087990 ppm. The reduced CPU timing fit gave an intercept +.21238403 ppm. Entering the true amplitudes into that reduced timing law after reveal gave errors +.00276 to +.00717 ppm, indicating that some of the end-to-end errors can cancel. The angular quadrature and shell derivative checks changed R88 timing by less than .000034 ppm. Shell choice matters more. Case 1 moved from −.24036 at R80 to −.29342 at R96.

The blind draws share the same geometry, launch family and h2 dt=.05 discretization. They are five independent test inputs, not evidence for all source configurations. The measured signal is a spatially integrated observable of one labeled counter. The experiment does not derive that counter, its spatial sampling or the observer's synchronization from the dynamics.

Run verify.py using the round417 relational Python environment. It checks the stored calibration, blind, forecast and label digests and writes scores.csv. Complete results are in verification.txt. Additional independent template generation and scoring are in ../projection.
