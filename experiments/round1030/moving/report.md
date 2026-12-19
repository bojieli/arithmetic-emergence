# R1030 · Frozen R1027 age correction in flight

**The correction transfers to moving clocks in the uniform medium. It fails in the arithmetic medium.** On the four primary arithmetic cases the directional RMS rate error rises from 6.49 to 19.00 ppm and the even RMS error from 2.79 to 24.78 ppm. Neither meets the [halving criterion](protocol.md). P's directional readout improves at both sites, but the same correction degrades its even rate and introduces large errors for W and M.

## Clock and score

[Application code](apply.py) uses the R1027 coefficient file directly and checks its SHA-256. Each exposure uses only its own 125-channel history at the R36 tracked axial centroid, species and independently evolved matching rest table. The detector takes the phase of the complex k2 projection onto its own launch vector. The R1017 inverse interpolation uses 16 local rest knots and returns nominal age A plus six matched reference features. R1022 forms normalized scalar and five shape deviations and their changes over eight lags of A. Subtract the R1027 linear functional of their trapezoidal integrals in A. The weights were trained on stationary pulses. No weight or gain changes here.

Use the same tracked position for the velocity comparison as R1000. For each polarity the slope residual in ppm is

    10⁶ [slope(age − t) − (sqrt((1−v²)/(1−v_rest²)) − 1)].

The speeds are slopes of the demodulated positions in nominal wave units over the scoring interval. Odd and even are half difference and half sum. This tests the measured laboratory speed ratio, allowing incident and self-field effects to enter the error. The ratio is an assumed target. Exposure timestamps are used in scoring. The upstream tracking algorithm requires spatial data and is supplied externally.

## Arithmetic medium

Results (`score.txt`). Dense 480–680 R36 residuals in ppm. R969/990 form the primary panel. R997 uses half amplitude and R969 rest. R1000 changes timestep and R1004 changes body centering, each with its own matched rest. A and B refer to word indices 32500 and 65000 on the coarse grid.

| Case | Odd raw | Odd corrected | Even raw | Even corrected |
|---|---:|---:|---:|---:|
| R969 A W | −.672 | +21.493 | −1.213 | −47.557 |
| R969 A M | −.377 | −31.244 | −1.865 | +6.828 |
| R969 A P | −8.509 | −.775 | +.764 | −2.006 |
| R990 B P | +9.775 | −2.370 | +5.053 | +11.958 |
| R997 A P | −5.143 | −3.674 | +.261 | +.993 |
| R1000 A P | −8.505 | −.779 | +.750 | −2.195 |
| R1004 B P | +10.085 | −1.823 | +5.087 | +11.521 |

Two of four primary cases pass both absolute 2 ppm criteria before correction and none afterward. The P improvement is window-sensitive. R969 corrected P odd and even are +1.906 and −.840 over 480–580, +4.281 and −9.869 over 580–680. P retains an odd discrepancy at half amplitude. On the primary panel using one irregular schedule with gaps 1–4 gives corrected odd and even RMS errors 42.78 and 57.39 ppm. Sampling the initial spatial position instead of tracking, with the calibration likewise changed to fixed, gives 25.90 and 138.68 ppm. No choice of sign pair or coasting window enters the correction itself.

## Uniform controls

R945 and R970 use the matching independent R860 W/M and R863 P isolated tracked histories. The uniform runs archive one direction, so the following are single-polarity residuals. The high impulse is .008 and the low impulse .004.

| Case | W raw → corrected | M raw → corrected | P raw → corrected |
|---|---:|---:|---:|
| R945 low 480–680 | +.057 → −.004 | +.034 → −.020 | +.101 → +.005 |
| R945 high 480–680 | +.227 → −.015 | +.137 → −.080 | +.404 → +.020 |
| R970 high 900–1072 | +.177 → +.015 | +.035 → +.034 | −.253 → −.127 |

R970 over the early interval reproduces R945 to the precision shown. These small errors test tracking and the supplied uniform law at low speed. The single polarity cannot establish separate parity responses.

## Calibration checks and mechanism

- The R36 overlap phase reconstructed from each tracked history agrees with its matching text record within 10⁻⁸ radians. The projection is a different phase observable. All calibrated phases are increasing, covered by the isolated tables, with the last observation at least eight integer frames before the end. Sparse observations recover the dense phase winding. Isolation maps to identity and half-history prefixes agree with full causal outputs to 10⁻⁹. Age increments remain positive. In the four primary pairs cubic interpolation replacing the 16-knot rule for age and all features changes corrected odd or even slopes by less than .009 ppm. A synthetic playback of each isolated table slowed by sqrt(1−.008²) produces less than .001 ppm raw error and less than .001 ppm spurious correction.
- Per-feature contributions (`diagnose.txt`). W's circularity and concentration terms alone contribute −72.51 and +49.54 ppm to the subtracted odd shift. The circularity term contributes +44.22 to its even shift. The scalar channel contributes under .12 ppm in magnitude to each of the eight primary corrections. For P the k2 norm contributes −26.33 at A but only −4.22 at B to the odd subtraction. Thus large terms can cancel differently by species and location.
- Feature range (`both.txt`). W's late peak circularity and concentration deviations are 17.6 and 18.4 times the respective maximum absolute deviations anywhere in its R1027 training exposures. Compute a diagnostic distance using the 54 instantaneous features including lags, after training RMS scaling of each column. For scaled row x use sqrt(xᵀ(G+10⁻⁶ I)⁻¹x), with G the mean training outer product pooling both training schedules and polarities. The fraction of dense late rows above the species training maximum is 100%, 92.8%, 52.5% and 43.0% in primary table order. It is zero on R945 high. With dense-only training rows (`envelope.txt`) all four fractions exceed 99%. These distances measure extrapolation of the local inputs. The actual training objective used integrated features, so this is a diagnostic, not a formal regression uncertainty estimate.

All production coefficients remain unchanged. The test uses previously known raw trajectories. At the initial scoring time R985, R1014 and R1021 pairs were unavailable locally. Run `sh replay.sh` here for latest scores (`latest.txt`), which include any completed pairs without changing the primary panel.
