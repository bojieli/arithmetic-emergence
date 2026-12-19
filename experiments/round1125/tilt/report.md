# R1125 · Time refinement of a tilted rest history

**Halving the time step cuts the maximum inverse error of the tilted clock from 7.15 to 1.84 ppm at .2 and from 16.51 to 4.11 ppm at .3.** Simple axial contraction retains larger errors of 9.45 and 17.71 ppm. Matched slopes alone hardly separate the two preparations.

Repeat [R1117](../../round1117/tilt/report.md) at dt=.05 using the identical [R1115](../../round1115/cauchy/report.md) tilted history, h=1, ρ_max=4800 and z boundaries ±5600 and ±6000. Positive chirality. The observer follows ρ=10, z=vt. The [protocol](protocol.md) froze before retrieval and the table, source and plans were hashed before launch. Use independent isolated rest and axial controls from [R1116](../../round1116/timestep/report.md) and [R1123](../../round1123/timestep/report.md).

## Clock comparisons

Lab refers to the phase-slope ratio over 2000–8000, corrected by γ. Matched compares against the rest phase evaluated at t/γ. Inverse maps each moving phase to age by monotone cubic interpolation of the measured rest curve. The maximum covers all integer endpoints in the lab window with at least 1000 nominal proper units between them. Errors are ppm.

| Speed and launch | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 | Late E100 |
|---|---:|---:|---:|---:|---:|---:|
| .2 axial | +9.927 | +1.410 | +1.075 | 9.448 | 3.808 | .82844 |
| .2 tilted | +9.845 | +1.329 | +1.360 | 1.838 | 1.491 | .82840 |
| .3 axial | +38.077 | +3.241 | +3.626 | 17.710 | 7.683 | .82984 |
| .3 tilted | +37.865 | +3.029 | +3.154 | 4.107 | 3.383 | .82974 |

Measured values (`latest.log`). Both tilted matched slopes lie within 1 ppm of forecasts (`forecast.log`) +1.364 and +3.169 obtained from free dispersion plus one quarter of the coarse discrepancy. Both worst errors meet the respective 5 and 8 ppm thresholds. They occur at 4727–5756 and 4855–5912. All 21 late chirality readings pass for every arm. The early scalar discrepancy RMS over 0–400 falls to .119% and .117% of the corresponding axial launch. Late RMS relative to equal-age rest is 1.51×10⁻⁶ and 4.02×10⁻⁶ for the mean, .281% and .630% for the fundamental, and .00677 and .01511 time units for phase divided by m.

## The fast beat and temporal extrapolation

The independent phase audit (`audit.log`) estimates adjacent phase rate in the proper angular band 1.5m–2.5m over samples 2100–7899. RMS at rest is 657.93 ppm. Tilted motion gives 694.24 and 692.58 ppm, axial motion .00403 and .000093 ppm. All spectral thresholds pass. The RMS of the actual matched rate difference after filtering falls from 161.69 and 164.21 ppm to 40.78 and 41.45 ppm for the tilt. The R1112 two-branch relation estimates that difference by −2 sinc(m/γ) times the band-filtered difference in log magnitude at interval midpoints, with sinc(x)=sin(x)/x. RMS discrepancies are .80 and .82 ppm. The axial difference instead rises to 657.18 and 655.51 ppm as the rest beat recovers. The imposed rest history captures oscillating structure that a rigid envelope misses.

Pointwise extrapolation (`richardson.log`) uses (4 fine−coarse)/3 at common endpoints on age residuals. It gives maxima .221 and .705 ppm for the tilted arms versus 10.389 and 19.767 ppm for the axial arms. Applying the same operation to phases before inversion gives .218 and .694 ppm tilted. Extrapolated matched slopes are −.059 and −.348 ppm tilted. These estimates presume second-order temporal convergence at fixed spacing. They do not establish a continuum error floor. [R1135](../../round1135/confirm/protocol.md) tests this assumption separately.

Run `sh replay.sh` here with NumPy and SciPy and the archived inputs. Raw verification (`remote.log`) gives maximum sensor discrepancy below 5.60×10⁻¹⁶ and E100 discrepancy below 7.29×10⁻¹⁴. Independent interval maximization agrees within 1.2×10⁻⁸ ppm. This test uses a prescribed observer, time grid and homogeneous five-channel restriction. It supplies the Lorentz-transformed data and cannot explain why a free preparation would select that slice.
