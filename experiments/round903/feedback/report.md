# Removing the interaction near the source

The primary test passes at both radii. Remove nonlinear cross terms between the isolated W source and the residual field inside a tapered ball around its launch position. At R36 the change in M−W age over the first 200 time units after arrival is .134 and .458 microtime RMS at radii 48 and 80. Both are well below the 200 threshold. The late rates move toward the one-way prediction.

| Window | Actual pair | Radius 48 | Radius 80 | Frozen one-way | Extended calibration |
|---|---:|---:|---:|---:|---:|
|480–720|26.316|31.845|33.938|34.800|34.564|
|600–720|19.675|28.078|31.769|33.055|32.120|

Rates are ppm. With extended calibration the radius 80 residual falls from 8.248 to .626 ppm over 480–720 and from 12.445 to .351 over 600–720. All three moving apertures and the fixed site meet the original halving test. At the fixed site alone the auxiliary 660–720 comparison to the extended one-way estimate misses the halving threshold at radius 80, consistent with the detector dependence studied in R918. Frozen test (`latest.log`) and updated calibration (`extended.log`).

At R36 the first changes larger than 100 microtime occur at 567 and 555, near 2D/c=561. Smaller changes start earlier, consistent with spatially extended fields and masks. This localizes most of the observed discrepancy to interactions near the source in this simulation. The mask changes the dynamics and can exchange energy. It removes all cross terms in that region. R910 tests which reflection component matters. R923 (`../../round923/mask/forecast.log`) anticipated the direction and radius ordering but overpredicts the change at radius 48 by 2.25 ppm in 600–720. Radius 24, zero-mask and refinement checks pending.
