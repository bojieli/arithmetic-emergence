# R961 · Does a shared correction transfer to another clock?

One coefficient vector trained on all three species cuts the historical fixed-site differential rate RMS from 14.65 to 6.53 ppm. **The full five-feature correction fails the factor-two rate criterion when each target species is left out**, reaching 12.18 ppm from 14.81. It does improve tracked late age RMS in each held-out species. A reduced fit transfers rates better but can worsen accumulated age. All these tests retain isolated calibration curves for the target clocks.

## Design

The [protocol](protocol.md) uses existing historical data. No pulse outcomes enter the fits. The objective is R941's ten-turn intrinsic rate response on R858 isolated states and tangent perturbations. We assemble 437 overlapping windows per training species from turn 32 to 250 at half-turn steps. Fit one linear vector by least squares after RMS normalization of the stacked columns, with singular-value cutoff 0.001. Windows have equal weight, so species with larger tangent rates can influence the pooled fit more. The inputs are deviations from the isolated orbit at matched phase. They are neutral variation, k2 and k1 norms, circularity and concentration. Three features means the first three norms, one means neutral variation.

For W, train on M and P with M as the unit clock. For M and P use the other two species with W as unit. Each training fold excludes even the held-out isolated phase as a unit. Deployment still uses the held-out species' isolated phase and feature trajectory paired to the fold's unit. The online accumulator integrates dC/(1+g) from launch using successive exposed readings and the fitted deviation g. For cross-fold differential rates we subtract each clock's fractional residual against its own baseline. A secondary check uses W as the common deployment unit in all folds. It gives 14.65 → 12.06 ppm for five features and 14.65 → 6.59 for three. A separate P-only experiment applies one common fit to two entirely unseen response species.

## Historical rate and age tests

Rates follow [R941](../../round941/intrinsic/report.md) on R860/R865, R872, R864 and R856. The criterion uses the half difference of reversed species contrasts or the single R864 contrast in overlapping windows. Ages follow [R950](../../round950/age/report.md) on R860/R865, R856, R872 and R875. Each signed late mean uses a readout-specific isolated inverse, measured relative to the integrated free point model. Age RMS weights all 18 records equally. The species columns use 8 W, 8 M and only 2 P histories. The P test covers only the echo pulse and its reversal.

| Response fit | Odd or single rate ppm | Tracked age RMS | W | M | P | Fixed age RMS |
|---|---:|---:|---:|---:|---:|---:|
| Raw in W unit | 14.65 | 944 | 883 | 1043 | 738 | 944 |
| Original species-specific | 4.99 | 364 | 117 | 516 | 271 | 838 |
| Common W M P | 6.53 | 511 | 264 | 631 | 690 | 817 |
| Raw in held-out folds | 14.81 | 944 | 883 | 1043 | 738 | 944 |
| Held-out five | 12.18 | 634 | 339 | 821 | 686 | 619 |
| Held-out three | 6.55 | 669 | 399 | 848 | 718 | 1104 |
| Held-out one | 9.01 | 639 | 704 | 564 | 651 | 738 |

Age units are millionths of a simulation time unit. The original fits reproduce R950 through a sample-wise assertion. The three-feature sensitivity passes the factor-two criterion but increases fixed M age RMS from 1043 to 1566. For R875's zero-area return, corrected tracked even biases relative to the 1072.31 point gain remain +60 W and +381 M in the held-out five-feature test. The 321 difference is 29.9% of the gain.

## What fails in a single-source fit?

Train solely on P and score W and M with P as their unit. Their odd or single rate differential goes from 14.96 to **689.28 ppm** with the five-feature fit. The P fit achieves relative tangent RMS error 0.175 on P, but errors of 41.7 and 45.8 times the raw W and M RMS on transfer. P's circularity feature has RMS variation only 0.0114 times the target slope RMS in its native training windows, versus 4.90 and 4.95 for W and M in their native units. Its fit assigns +8.83 to circularity and −12.87 to concentration. These directions extrapolate poorly together. The ablation does not separate their individual effects.

A secondary P-only three-norm fit reaches 5.96 ppm on W and M. Even here tracked M age RMS rises from 1042 to 1193 and fixed M from 1043 to 2161. The neutral-only P fit reaches 8.78 ppm and tracked M age RMS 564. This tradeoff limits an inference of universal timekeeping from rate tests alone.

## Calibration boundary and replay

The detector still has the launch direction, k2 projection, dense ordered 125-channel readings, and a synchronized, precomputed isolated table for the receiving clock. The tracked evaluation also needs R36 spatial tracking. Replacing an isolated M or P phase lookup by W's curve directly assigns time 690.64 or 690.52 to frame 712 at rest, before any correction. This rejects simple table substitution. It leaves open learning the isolated curve from independent observations. The evaluator uses archived times, and the tangent data originate in modeled dynamics. The experiment isolates transfer of the response vector under these assumptions. Historical pulse cases and overlapping windows are descriptive and provide no independent confidence interval.

Run `sh round961/species/replay.sh` from the project root. Primary results (`results.txt`), signed age records (`ages.csv`) and secondary checks (`sensitivity.txt`) use l, m, p for W, M, P. The CSV prefix fixed denotes the corrected estimate at either site, with site 1 tracked and 0 fixed. The raw reference varies slightly with the selected phase unit.
