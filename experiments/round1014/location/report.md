# R1014 · Matched arithmetic locations at finer axial spacing

**P still fails both predeclared site tests.** Its odd overlap rate difference falls from +28.083 to +8.414 ppm and its even residual difference from +8.974 to +2.815 ppm. Both must be below 2 ppm in magnitude. W passes both fine comparisons. M reverses the sign of a large directional difference. A stable velocity estimate at site A therefore gives limited evidence for a common clock rate.

## Nine site A histories

The [protocol](protocol.md) pairs each W, M and P launch with its own rest history and both drive signs. All slopes use 480–680, R36 and the same independently evolved rest phase calibration for each detector at its own site. Odd means half the plus-minus difference and even means half the sum. The primary odd rate is the unadjusted overlap clock shift. The primary even residual subtracts the mean of the two predictions 10⁶(√(1−s²)−1) using measured velocities s relative to the corresponding rest trajectory. The last two columns instead use phase projected on the launch direction and subtract the laboratory prediction 10⁶(√[(1−v²)/(1−u²)]−1) before forming odd and even components. Here u is the rest drift and v the driven speed in the same frame. Rate entries are ppm.

| Clock | Rest drift u | Odd speed | Odd overlap | Even overlap | Even residual | Projected odd lab | Projected even lab |
|---|---:|---:|---:|---:|---:|---:|---:|
| W | .0000893 | .0080580 | −1.357 | −33.012 | −.545 | −.412 | −.414 |
| M | .0001968 | .0080100 | −6.286 | −31.812 | +.268 | +.062 | −2.252 |
| P | .0002510 | .0080451 | −1.435 | −37.177 | −4.814 | +.741 | −4.138 |

Each speed is within 2% of .008. The spread divided by .008 is .600% at A, .879% using volume centroids, both below the R969 1% spread criterion. Fine B gives .0080409, .0078771 and .0078359, a 2.56% spread. At A only W meets both clock criteria, M fails odd and P fails even. Accounting for drift removes −.713, −1.582 and −2.017 ppm respectively from the odd rates, leaving overlap residuals −.644, −4.704 and +.582. Even after changing the phase detector, M and P retain even errors above 2 ppm. See axis (`score-replay.log`), volume (`volume-replay.log`) and all matched differences (`summary.log`).

## B minus A at matched spacing

A coarse is R969, A fine R1014, B fine R985. Coarse B P is R990. Coarse B M is a later comparison using R1046. W lacks a matched coarse B run here. Only P is the primary comparison. Columns after speed are ppm. The last two columns again use laboratory prediction and launch projection.

| Clock and axial spacing | Odd speed change | Odd overlap | Even overlap | Even residual | Projected odd lab | Projected even lab |
|---|---:|---:|---:|---:|---:|---:|
| W .02 | −.0000171 | +1.683 | +.985 | +.848 | +.695 | +.819 |
| M .04 | −.0001789 | −24.657 | +.649 | −.765 | +9.363 | +5.238 |
| M .02 | −.0001329 | +23.334 | −1.525 | −2.581 | +2.075 | +5.372 |
| P .04 | −.0002565 | +28.083 | +10.994 | +8.974 | +18.284 | +4.288 |
| P .02 | −.0002091 | +8.414 | +4.476 | +2.815 | +6.843 | +9.762 |

Alternate apertures (`paired-replay.log`) retain every fine classification. P gives +8.413/+2.821 at R28 and +8.413/+2.815 at R42. Replacing the axial centroid velocity with the volume velocity at R36 leaves the odd measurement unchanged by construction and gives even differences +.870, −2.528 and +2.900 for W/M/P. Saved launch projections refer only to R36.

**Time step control.** With both coarse P controls rerun at dt=.01 (R1000 and R1025), B−A becomes +28.035/+9.062 for the primary test and +18.236/+4.373 for projected laboratory residuals. At this same time step, changing axial spacing shifts the projected odd/even residuals by +9.245/−4.889 at A and −2.148/+.500 at B. Thus the shrinking overlap difference coexists with a growing projected even difference. For W and M the ordinary coarse-to-fine comparison also halves dt.

The word check (`match-replay.log`) verifies 61,109 shared coarse bonds per site. Site A's index 32500 maps to 224500, B stays at 65000. The [supplement](summary.py) also checks each run's actual word slice, graph and bond table against the master file. Refinement changes the physical bond length, box coverage in bonds and corrector centering. Radial spacing stays 2. One halving cannot establish or exclude convergence to a common continuum clock. The clearest positive evidence is W stability and a smaller directional site difference in the projected readings of M and P. A universal finite-spacing agreement at the stated tolerance fails.

## Diagnosing the readout and model

* Repeating the [R1045](../../round1045/phase/remove.py) diagnostic at fixed projected phase, excising the backward rotating band around −2Ω changes M's odd overlap-minus-projection gap at fine A/B from −4.766/+14.965 to +.102/+.149 ppm. At coarse A/B it changes +6.873/−28.201 to +.246/−.194. The sign reversal is largely in the internal rotation sampled by overlap. At fine B P's even gap responds instead to the −3Ω band, moving from −7.627 to −.061. Projection itself retains the errors tabulated above. The filter uses later samples and diagnoses readout sensitivity only.
* R1023 rigid response (`forecast-replay.log`) plus [R1015 free signal](../../round1015/free/report.md) predicts odd projected lab residuals +.185/+2.454/+1.338 at fine A. Observed minus predicted is −.597/−2.392/−.596 for W/M/P. At fine B predictions are +.334/+1.728/+4.694 with errors −.051/+.409/+2.890. The free term changes only +.173 ppm between fine sites. P's predicted total site change +3.356 falls short of +6.843. The free-subtracted tracked mean (`self-replay.log`) for P changes from +1.547 to +25.800, while the free-subtracted projected rate changes from +.446 to +7.116. Neither a rigid response nor assigning unit gain to that measured mean closes the comparison.
* R1030 replay (`moving-replay.log`) uses the frozen species-specific R1027 stationary pulse calibration with 54 features. At fine A the corrected projected laboratory errors are −28.419/+8.994 for W, +2.954/+1.507 for M and −.807/−1.574 for P (odd/even). At B P becomes +.661/−2.600. W's odd error at A remains large in each half window, −42.709 and −30.050. The simpler .046 carrier correction gives fine A −.331/−.637, −.124/−2.367 and +1.269/−4.239 respectively. Its fine B P result is +2.587/+2.971. These frozen alternatives provide no shared cure.

Run `sh replay-local.sh` in this folder to check hashes, reproduce the original site and pair logs byte for byte, reapply R1023 and R1030, and generate the supplement. Add `full` to regenerate the rigid forecast from the model and compare byte for byte with its frozen source. Both forecast regeneration and the scoring replay were verified locally. The measurement uses sampled tracked histories, supplied time coordinates and matched rest calibration in this particular launch family.
