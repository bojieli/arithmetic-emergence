# Directional clock differences in the arithmetic medium

Full results (`latest.log`) for nine runs under the [frozen criteria](protocol.md). Rates in ppm relative to each matching rest history over 480–680. Odd means half the signed difference and even means the average.

| Clock | Odd speed / impulse | Positive | Negative | Even | Predicted even | Odd |
|---|---:|---:|---:|---:|---:|---:|
| W | 1.00880 | −34.446 | −33.838 | −34.142 | −32.566 | −0.304 |
| M | 0.99910 | −18.735 | −38.294 | −28.514 | −31.943 | +9.780 |
| P | 1.00060 | −53.944 | −34.536 | −44.240 | −32.039 | −9.704 |

All three pass individual speed tests. R36 spread 0.970% passes narrowly. R28 gives 0.809% and R42 fails with 1.049%. Only W passes both clock criteria at all three apertures. M and P nearly cancel in an average across species. This masks a clock-dependent signal about 30% as big as the expected slowing.

M drifts at −.0003983 without the impulse. Even treating this as true velocity would add only about +3.18 ppm to its odd prediction. P's equivalent correction is +.095 ppm. Sampling controls (`../../round992/sampling/latest.log`) also leave residuals. These are finite-spacing failures for this preparation and detector. The word has no imposed local reflection symmetry, the radial coefficient is supplied and the runs have no independent time-step extrapolation. Compare R985 refinement, R990 location, R997 amplitude and R998 return.
