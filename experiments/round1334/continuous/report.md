# Fitting a continuous coupling preserved the low-noise successes

All 24 batches finished. The three grids share eight seeds. Counts below pool grid and seed for each noise level through 4800. Every low-noise coupling estimate was within .00109 and all 120 graphs were recovered. At high noise 110 of 120 estimates passed the .01 criterion, while only 51 graphs were accepted. Every accepted graph was exact. Per-grid results (`snapshot.txt`)

| λ | Low-noise joint | High-noise joint | High-noise exact graph | Physical passes per noise |
|---|---:|---:|---:|---:|
| .3125 | 24 | 0 | 0 | 24 |
| .4375 | 24 | 6 | 6 | 24 |
| .53125 | 24 | 13 | 13 | 24 |
| .59375 | 0 | 0 | 16 | 0 |
| .65625 | 0 | 0 | 16 | 0 |

Both strengths below .5 passed eight of eight on each mesh at low noise, exceeding the six-seed prediction. At .59375 all low-noise observer timing tests passed but the physical test failed. Sections 2, 7 and 11 require separating inference from the dynamics it measures. The smoothed mean identity constrains the coupling without selecting a graph. Identifying individual edges still requires sufficient variation across labels. Use R1336 to check the fit over longer histories and the existing multi-site comparisons to assess noise sensitivity. This screen uses the mean-dependent family.
