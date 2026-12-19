# R544 · Opposite signs in the exterior preparation of both sources

Reversing the sign of the k1 exterior in both B clocks preserves much of the negative timing shift and reverses its translation dependence. The effect has two parts. A quadratic term dominates the five-shift average. A nearly linear term dominates differences among shifts. An additional odd contribution to the average survives translation. The internal channel carrying this timing correction differs from the one dominating the angular modulation of the carrier.

## Intervention and forecasts

Use the R540 setup at D260 and alter the B launch as specified in protocol.md. Both B sources use the same amplitude a and translation j. The counter harmonic k1 refers to both ±1 and changes in both X and P. The k2 carrier, neutral field, spatial grid, Cauchy preparation outside the designated channel, and standard matched timing estimator are unchanged. R540 included a=0 and +1. Negative a reverses only the exterior component after the ramp. This is a preparation change and need not reverse all radiation subsequently emitted.

Use the charged field projection of R540 with ℓ≤8 for each B and the five even Legendre harmonics through 8 for A. The outer B propagation domain has radius 1620, sampled at r40…480. Use the original interaction onset 102 ending at 118 as primary, and the R540 sensitivity setting 140 ending at 198 as secondary. The primary and secondary outputs were generated independently of the axial measurements. The local SHA-256 list includes both prediction series with all shifts plus the a=0 secondary control. The remote comparison is recorded in ../compact.

| a | measured mean ± SD | primary prediction ± SD | secondary prediction ± SD | centered RMS at onset 140 |
|---|---:|---:|---:|---:|
| −1 | −.54282 ± .26161 | −.44845 ± .23903 | −.51656 ± .26023 | .00162 |
| .5 | +.04661 ± .15098 | +.08053 ± .13862 | +.05634 ± .14983 | .00158 |

All values are ppm over t900…1100 at R88. The primary centered errors are .02339 and .01296 ppm. Both new cases pass the prespecified timing and shape gates. Complex W₂/W₀ errors over t400…1080 and r20,40 are about .69%. At a=−1 the primary translation-harmonic 1 and 2 errors are 2.34% and .349%, at a=.5 they are 2.39% and .340%. At onset 140 the harmonic 1 errors fall to approximately 1%.

## Response by sign

For either solver decompose the three a=0,±1 responses y at each j into c=y(0), L=(y(1)−y(−1))/2, Q=(y(1)+y(−1))/2−c. This is a finite-amplitude decomposition. A quadratic law is tested separately at a=.5. The measured means are c=.35204, L=−.10895, Q=−1.00380. The r140 calculation gives .35845, −.11151 and −.98651 ppm. The measured translation SD is .274 for L and .000044 for Q, with corresponding predictions .272 and .000680. Within the measured series a=.5 differs from c+.5L+.25Q by .000086 ppm RMS over shifts. Within the r140 simulation the difference is about .00104 ppm RMS. This interpolation is separate from the direct, prospective a=.5 wave propagation. It is a local numerical test, not a global quadratic theorem.

## Post hoc channel diagnostic

After B evolution, project both the emitted field and compensating source force in the A patch onto the indicated internal harmonics. Keep the entire nonlinear A equation and the same spatial basis. The k0 row includes all five internal x positions, while the neutral row keeps only their common mean. A projection applied after emission is a diagnostic of the incident terms retained in the receiver equation. It is not a self-consistent new solution for B.

| Retained at A | a=+1 mean ± SD | a=−1 mean ± SD |
|---|---:|---:|
| neutral | +.38340 ± 0 | +.38564 ± 0 |
| k0 | +.38339 ± 0 | +.38560 ± 0 |
| k0 and ±1 | −.73873 ± .28491 | −.51585 ± .25965 |
| k0 and ±2 | +.38267 ± .01695 | +.38488 ± .01734 |
| all | −.73957 ± .28543 | −.51656 ± .26023 |

At a=+1, k0 and ±1 retain the full temporal mean within .001 ppm. Omitting ±1 restores an almost neutral timing response. In contrast, at r20,40,60 combined, the translation-harmonic 2 RMS of the angular ratio is .00102741 using all channels, .00102717 using k0 and ±2, and .000000105 using k0 and ±1. Including ±2 alone preserves this angular component while removing most of the timing shift. This separates the causal roles of incident internal harmonics in the model. It also explains why the angular signal at a single translation is a poor estimator for the mean timing shift.

Opposite interventions on the two sources separately are tested in R547.

## Replay

Run bash launch.sh. It compiles wide.cpp and wideemit.cpp and uses ../../round408/clocks/.venv/bin/python for the solver. The neutral baseline is copied from R540/tide. Preserve the original predictions when verifying the SHA archive. To run the after-emission projection, first generate ../../round540/tide/wide.npy using R540's widerun.sh if needed. Run attribute.py 1 then analyze.py. Their outputs are attribute.txt and analysis.txt. Large intermediate .npy files can be regenerated.
