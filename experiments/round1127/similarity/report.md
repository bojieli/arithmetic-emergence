# What remains when the two clock sizes and periods are matched?

**The two carriers respond almost identically after rescaling, with a reproducible residual of 2.30–4.09 ppm on long intervals.** Changing only the other harmonic's frequency shifts the discrepancy systematically in a family of positive graphs.

## Comparison

[R1121](../../round1121/plateau/report.md) used common physical pulses, durations and detectors. Matching the dimensionless initial width mW reduced the peak disagreement to 5.40 and 4.49 ppm. Here every length and time for the heavier carrier is divided by φ, including the pulse transition time, arrival time, observation window and sensor radius. The two experiments therefore use different physical environments. Their fractional rate changes are directly comparable in units of the carrier period.

In common coordinates relabel the heavier carrier by multiplying its five-cycle label by two modulo five. Its transformed graph uses stride two, divided by φ² because time and space have been rescaled. The graph Laplacians now agree exactly on the uniform state and both fundamental Fourier components. On the other pair, the frequency ratio to the carrier is φ for the original graph and 1/φ for the transformed graph. About any common prescribed neutral field B the fundamental linearized restoring term is m²B² times the disturbance, identical in both experiments. The uniform mode has zero restoring force. The [matrix check](sweep.py) verifies both identities. The nonlinear evolution can still populate the other harmonic.

## Measured responses

Both carrier phases are calibrated separately against quiet twins. Take half the difference between positive and negative external steps of magnitude .001. Subtract the two resulting clock ages, then select the steepest absolute slope from all integer intervals of at least 1,000 within 5,000–8,000. Signs below use heavy minus light. The longest interval is shown separately.

| Transition σ | h=1, dt=.1 peak | h=1, dt=.05 peak | h=.5, dt=.05 peak | Fine full interval |
|---|---:|---:|---:|---:|
| 200 | −4.099 | −4.088 | −4.088 | −.785 |
| 600 | +2.329 | +2.303 | +2.303 | −.281 |

Units are ppm. On the fine grid the extreme intervals were 5583–6583 and 6307–7307. Both quiet clocks retained at least 78% of starting energy inside scaled radius 100 throughout the sampled late interval. Their quiet phases differed by 2.938 radians at 8,000 even after matching their linear dispersion.

## Varying only the other harmonic

The [secondary experiment](sweep.md) linearly interpolates the two graph operators. All weights are nonnegative. At h=1 and dt=.05 the magnitude of the quiet phase gap and both peak rate differences increased at every sampled weight.

| Second graph weight | Other frequency / carrier | Quiet phase difference in radians | Peak σ200 ppm | Peak σ600 ppm |
|---|---:|---:|---:|---:|
| 0 | 1.618 | 0 | 0 | 0 |
| .25 | 1.435 | −1.204 | −1.965 | +1.275 |
| .50 | 1.225 | −1.990 | −3.032 | +1.810 |
| .75 | .970 | −2.537 | −3.675 | +2.101 |
| 1 | .618 | −2.938 | −4.088 | +2.303 |

This isolates a nonlinear dependence on the unused linear branch. The intermediate operators are constructed interventions. Monotonicity at these samples does not imply a theorem for arbitrary clocks.

Run `sh replay.sh` with R1121 inputs available. [Primary protocol](protocol.md) · Data (`audit.log`) · Interpolation results (`sweep.log`).
