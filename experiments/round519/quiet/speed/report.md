# R519 • Speed transfer

The same prescribed S525 D180 round trip was tested on all four profiles with a fourfold range of nominal speeds. The [registered predictions](protocol.md) for .008 and .032 use the original radial calculation. The clock timing criteria transfer, while the spatial return fails for C and D at .032. The speed plot (`speed.svg`) distinguishes the size of the discrepancy in radians from its size relative to the measured path lag.

## Scaling test

Let P be the lag calculated by integrating proper time on the measured E150 path and interpolating the phase of the stationary control. Let L be the measured lag at the origin and M(t) the moving-center phase minus the rest phase at integrated proper time. The residual at the endpoint is (P−L)/P. For the moving signal divide by P at the endpoint throughout. All quantities use the same conventions as [the original validation](../theory.md).

For fixed drive timing the scalar field response predicts M and P both start at order v². In particular, reflection symmetry of the driven problem forbids a term linear in signed speed in the central phase. This allows M/P to approach a nonzero function as v decreases. Estimate it on the fixed mesh by forming (4 m(.008)−m(.016))/3 at each time, where m=M/P(T). The same construction on .016 and .032 checks the sensitivity. Take the maximum absolute value only after extrapolating. The powers shown below are the effective log₂ ratios when doubling speed from .008 to .016.

| Clock | Power of measured lag L | Power of peak absolute M | Extrapolated endpoint | Extrapolated peak | Higher pair peak | Radial peak |
|---|---:|---:|---:|---:|---:|---:|
| A | 2.001 | 1.982 | −3.299% | 7.048% | 7.045% | 7.085% |
| B | 1.995 | 1.945 | +.501% | 8.838% | 8.828% | 8.837% |
| C | 1.995 | 2.002 | +3.066% | 8.226% | 8.222% | 8.297% |
| D | 1.996 | 1.999 | −.324% | 5.334% | 5.337% | 5.428% |

For all four, the RMS difference of the low-pair extrapolated m history from the radial calculation is under .065 percentage point of final lag. The largest pointwise shift between the two extrapolations is .110 percentage point. Thus lowering speed reduces absolute timing discrepancies roughly in proportion to the desired signal. It gives little gain in fractional moving-clock accuracy. Near-zero endpoint residuals can conceal phase excursions earlier in the trip. The result is specific to these preparations, mesh, boundary, detector and drive. Fixed-mesh extrapolation does not measure a continuum lower bound on clock accuracy.

## High-speed reach and intermediate test

The .032 lag at the origin rises to .19458, .19113, .17564 and .18421 radians for A, B, C and D. The worst endpoint timing error is 4.44%, worst final-60 mean 4.86% and worst moving discrepancy 8.32% on E150. The E150 maximum final-60 displacements as fractions of initial RMS width are .00703, .00164, .01168 and .01053. C and D breach .01 on E150, E100 and the action track. Their residual E150 speeds stay below .000060. The high-speed trial therefore misses the joint reunion target despite passing the timing tests. The original linear position forecast underestimated the return error.

After seeing this high-speed failure, we predicted (`prediction024.txt`) a joint pass at .024 using the .016 and .032 axial histories. The interpolant is linear in v² for x/v and for fractional timing errors. The new .024 measurement (`verify024.txt`) confirms the prediction. C and D return to .00497 and .00457 RMS, compared with forecasts .00494 and .00455. Across the four clocks and all three measured paths, the maximum interpolation error for endpoint timing was .048 percentage point and for final displacement was below .00005 RMS. This test checks smooth speed dependence after incorporating direct moving data. It is separate from the radial forecast.

| Speed | Largest E150 endpoint error | Largest E150 late mean | Largest E150 moving error | Largest E150 return offset in RMS widths | Joint passes |
|---|---:|---:|---:|---:|---:|
| .008 | 3.35% | 3.88% | 8.73% | .00024 | 4/4 |
| .016 | 3.51% | 4.10% | 8.40% | .00154 | 4/4 |
| .024 | 3.91% | 4.44% | 8.27% | .00497 | 4/4 |
| .032 | 4.44% | 4.85% | 8.31% | .01168 | 2/4 |

The 48 readouts (`data.csv`) represent three paths per trip from 16 driven evolutions including the four original .016 histories. The same stationary control is reused at all speeds per profile. The E100 and action paths agree on all pass/fail classifications. [Reproduction details](README.md) include the analysis and archived traces.
