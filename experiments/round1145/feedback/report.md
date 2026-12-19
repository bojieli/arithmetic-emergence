# What explains the phase difference in a concentrated clock?

**The carrier generates a neutral field that changes how strongly it concentrates. A second internal harmonic changes the carrier frequency. Evolving both effects predicts how the clocks respond to a new external field.** For two new widths the predicted peak differences were −.668 and +12.314 ppm. The full simulations gave −.668 and +12.342 ppm. Each clock was calibrated against its own unperturbed history.

## Why the free-wave estimate failed

Use the scaled coordinates and end graphs of [R1127](../../round1127/similarity/report.md). Every length and time, including the external field history, is expressed in carrier units. The linearized propagation of the primary mode is identical for both graphs. The ratio r of secondary to primary squared masses changes from φ² to 1/φ². The [earlier free-envelope estimate](../../round1144/frequency/report.md) worked at low amplitude but missed most of the final phase difference for the concentrated W70 case.

The first approximation keeps the neutral mean B and complex fundamental q. Write □ for the second time derivative minus the spatial Laplacian. The equations are

    □B = −2m² B |q|²
    □q = −m² (B² + C |q|²) q
    C = (2 + 4r)/(4 − r).

Here C includes the forced response of the second harmonic assuming it tracks the carrier immediately. All coefficients follow from the five-field equation. No response factor was fitted. These controls (`results.log`) compare phase differences in radians at radius ten after 8,000 time units.

| Model | End-graph phase difference |
|---|---:|
| Free spreading approximation | −.0218 |
| Hold the neutral field at one | −.0215 |
| Evolve the mean but omit the graph-dependent term | 0 |
| Evolve the mean and keep the instantaneous cubic term | −3.1734 |
| Evolve the mean and the second harmonic | −2.9241 |
| Full five-field system | −2.9380 |

Omitting the graph-dependent coefficient removes the only distinction between the two approximate systems. That zero is a structural check. Allowing the mean to evolve reduces the 135-fold underestimate to an 8% overestimate. With the cubic term, separately halving dt and h gave −3.1722 and −3.1733 radians. Those changes are small compared with the approximation error. They do not bound errors of the other models.

## How much of the second harmonic is needed?

Let z denote the second complex Fourier coefficient and d=1+r/2. Keeping the potential through fourth order with z counted as order q² gives

    □B = −m² [2B(|q|² + r|z|²) + 2d Re(q² z*)]
    □q = −m² [B²q + 2dB q* z + (r/2)|q|²q]
    □z = −m² [rB²z + dB q²].

The initial secondary field and velocity vanish. This approximation has the same five real degrees of freedom as the original five labels. Its simpler interaction terms make the source of the discrepancy testable. In particular the approximate equations are invariant under arbitrary q → exp(iθ)q and z → exp(2iθ)z. The five-label equations require only discrete rotations. Dropping the extra terms gives .47% error in the original W70 final phase difference. Restoring the leading terms proportional to Re(q z²) lowers that error to .24%. The exact Fourier implementation (`compare.log`) reproduces the original label solver's measured complex q within 6 × 10⁻¹³ for all four weights. This checks the transformation independently of the approximations.

## Forecasts at new widths

The quiet forecasts (`forecast.log`) used the dynamic approximation at h=1 and dt=.05. Predictions were saved before the full runs. The width-dependent shift varied eightfold.

| Width | Predicted final phase difference | Measured | Relative error | Relative RMS over trajectory |
|---|---:|---:|---:|---:|
| 60 | −.98261 | −.98356 | .097% | .147% |
| 80 | −7.82368 | −7.92314 | 1.26% | 1.31% |

The earlier W70 external transitions with widths 200 and 600 were already known. The approximation missed the graph difference by at most .042 ppm over all eligible intervals in those checks. For a [new transition](new.md) of width 400 we froze the entire predicted age-difference curves before simulating the full five labels. Each graph receives a positive and negative scalar change of .001. Take half the difference of the indicated ages under the two signs, then subtract the two graph responses. Search every integer interval of at least 1,000 inside 5,000–8,000. The signed peak is the rate of largest absolute magnitude.

| Width | Predicted peak ppm | Measured peak ppm | Largest error on any interval ppm |
|---|---:|---:|---:|
| 60 | −.66763 | −.66841 | .0040 |
| 80 | +12.31439 | +12.34209 | .4073 |

Both forecasts (`external.log`) passed the preset criteria. The W80 predicted peak starts eight time units earlier than the measured one. Comparing just peak magnitudes would understate the worst interval error. The prediction concerns two end graphs after rescaling, identical numerical grids and chosen clock preparations. It does not predict that different matter in a single physical environment will share one clock law. The relative success of the nearly rotation-invariant equations identifies the role of the second harmonic without requiring exact continuous internal symmetry.

## Reproduction

Run `sh replay.sh` here with R1144 and R1127 files available. [Initial test](protocol.md) · [Second harmonic test](second.md) · [Width transfer](hold.md) · External predictions (`external_forecast.log`) · [Solver](dynamic.cpp).
