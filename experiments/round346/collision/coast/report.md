# Late motion after an ordinary collision

A separate late interval checks whether the earlier failures simply reflect taking time readings during the main impact. We compare [the 48 initial runs](../report.md) with 150 new records from five meshes and volumes. The clock starts with zero axial momentum. A Gaussian or dipole pulse moves toward it. Its sign is reversed without changing its direction. None of these preparations uses a Lorentz transformation.

## Isolation and the clocks

Of 150 runs, 30 provide stationary or zero-coupling controls. All 120 active trials retain both measured quantities and the required profile overlap on [15,18.5]. Signed charge drift stays below 3.78×10⁻¹⁵. The [frozen protocol](protocol.md) imposes additional requirements before a timing result can be interpreted. Each eligibility column below is counted independently until the last column, which requires every screen.

| d, L | Active | Resolved motion delay | Steady drift | Neutral isolation | All screens |
|---|---:|---:|---:|---:|---:|
| 2, 40 | 24 | 20 | 21 | 10 | 5 |
| 2, 60 | 24 | 20 | 17 | 10 | 3 |
| 4, 40 | 24 | 18 | 18 | 16 | 9 |
| 4, 50 | 24 | 18 | 13 | 16 | 7 |
| 6, 36 | 24 | 19 | 18 | 20 | 10 |
| Total | 120 | 95 | 87 | 72 | 34 |

The isolation screen requires a prior passage through the slab and a subsequent upper bound below 1% in the specified positive neutral norm. The slab is centered on the measured charge and covers every transverse position. The norm includes temporal and spatial differences. It is not an energy or phase bound. It remains possible that the residual is larger than the tiny clock signal. Pulse-off controls have no incoming norm with which to normalize the diagnostic, so the raw numerical values for those controls must be ignored. The schedule ran paired amplitudes .10, .50 and 1.00 at couplings .032 and .30.

**Neither detector passes any of the 34 eligible endpoints or any of their 1,190 positive-duration tests.** Even the closest profile endpoint has an absolute ratio error over 2.24, compared with a tolerance of .05. Across the eligible cases, absolute mean axial speeds range from .00032 to .01205, the paired retention floor is .54888, and normalized axial overlap stays above .99687. The smallest and largest predicted delays are about 1.53×10⁻⁷ and .000211. The timing mismatch is consistent with a clock whose internal phase is directly perturbed by the collision even when the envelope looks very similar.

## An apparent delay from the subcell estimator

Only 11 amplitude pairs have both signs eligible. Take the average of the two measured delays divided by the average kinetic prediction. This tests cancellation of the response odd in the incident amplitude. It cannot supply a readout from one trajectory. No average passes either clock's 5% tolerance. Here are all five volume and grid versions of the Gaussian pair with γ=.30 and amplitude magnitude .10.

| d, L | Center ratio with linear interpolation | Center ratio with 10 points | Profile ratio with 10 points |
|---|---:|---:|---:|
| 2, 40 | .477 | −.285 | .580 |
| 2, 60 | .537 | −.217 | .561 |
| 4, 40 | −3.567 | −3.231 | −2.996 |
| 4, 50 | −3.422 | −3.071 | −2.858 |
| 6, 36 | −4.556 | −4.339 | −3.870 |

When the measured position lies only a fraction of a mesh spacing from a site, linear interpolation produces a term proportional to |δ|(h−|δ|)U″/2. It survives sign averaging. This mechanism was tested after the first sign-pair observation, as recorded in [interpolation.md](interpolation.md). On the 22 individual shots forming the 11 eligible pairs, the absolute center age discrepancy between linear and 10-point interpolation reaches 1.38×10⁻⁵. The leading curvature calculation predicts that change within 1.67×10⁻⁸. The difference between six and ten points stays below 1.46×10⁻¹¹. This bounds the effect of those interpolation choices on those data. It does not estimate convergence of the nonlinear field solution. The sign change across meshes also cautions against treating an even response as a universal kinetic term.

## Replay

Run `python3 score.py` and `python3 interpolate.py` from this directory. From its parent use `python3 assess.py coast` for the aggregate screen counts. Detailed records are results.json, pairs.json, interpolation.json and assessment.json. The portable subfolder reconstructs d2 L40 timings, screening and pair averages using the archived measurements. The optional interpolation study uses the full archive. Python versions can differ at roundoff level in summing complex data. Compare absolute ages before drawing conclusions about tiny ratios. [The earlier-impact study](../early/protocol.md) independently changes the pulse separation, pulse width and detector suite.
