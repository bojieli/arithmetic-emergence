# Transfer to a spatially localized pulse

The slab proof needs a periodic transverse profile. Localizing the carrier and inputs breaks this symmetry. We repeated the spatial readout in the R62 three-dimensional preparation (150 × 150 × 300 sites, five counter values, nominal speed .35, launch after 300 ticks). The two inputs have a Gaussian envelope cut off at radius ten. The new phase ramp has frequency k/25 per y site. Each detector uses one history. All 25 products were scored at nine times, 180 through 300 ticks in steps of 15.

**Primary.** With five equally weighted lines and either k=1 or k=2 the detector returned only the zero-product cases correctly, 81/225. There are nine such cases per time. A constant zero guess achieves the same result.

**Secondary.** We used nine lines, binomial weights and removed the first three polynomial components before taking the Fourier coefficient. At k=1 the same 81 passed. At k=2 accuracy rose to 105/225, including 24/144 nonzero cases. The blank then gave 81/225. The median detector magnitude for B alone fell from .03231 on five lines at k=2 to .00535 after filtering. The two-input median was .01715 after filtering. The first input alone leaks into the selected frequency because a localized profile varies across detector lines. Suppression of this contamination is insufficient to restore the slab symmetry.

The aperture is rectangular. These readings do not measure confinement. The result rules out direct transfer of these specific detectors to this localized preparation. It leaves room for other encodings. The grid is finite and has no longitudinal nonoverlap guarantee at late times.

Run python3 run.py to reconstruct results.json from samples.txt. Each record begins with blank flag, a (−1 when absent), b, k and elapsed ticks. The remaining projections are grouped by longitudinal site, nine transverse lines per group. See test.cu for the solver and launch.sh for reproduction.
