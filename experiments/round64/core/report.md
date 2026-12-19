# How much uniform field is needed?

A finite pulse can have the periodic slab's local response for a limited duration. The maximum displacement per update is five sites in any coordinate. The detector extends to ten sites transversely. At t ticks after the second input, two ticks after the first, the initial transverse data affecting it lie within half-width 10+5(t+2). This is a sufficient bound, not a fitted speed. Infinite transverse extent is unnecessary. The comparison is to the transverse-uniform solution with the same longitudinal data.

We took two prewrite slices of the R63 slab, cropped around the nearest longitudinal site and tapered their transverse profiles and both inputs beyond half-width L over ten sites. The domain was 150 × 150 × 300 with five counter values. A five-line calibrated detector read one history at twelve specified times.

With L=25 every product decoded at ticks 1, 2 and 3. At tick 4 only 17 did. For L=50 all 25 decoded at every sampled time through tick 36, followed by 17 at 48 and 9 at 60. The maximum squared-phase error within the guaranteed interval was below 3 × 10⁻¹⁰ radians. At L=50 this error rose to .312 radians at tick 36, still below the decision boundary π/5. With L=0 and 10 only the nine zero products decoded at each time.

The measured success interval extends beyond the exact bound because geometric reach does not imply a large perturbation. After the guarantee expires the periodic boundaries can also affect the measurement. The prepared object has no demonstrated formation mechanism or long-term stability. Even the last all-correct sample occurs before substantial travel relative to the transverse size.

Run python3 run.py to reconstruct results.json. Samples contain L, a, b, elapsed tick, real and imaginary parts of the sum of squares, and summed intensity. See protocol.md and test.cu for preparation and GPU replay.
