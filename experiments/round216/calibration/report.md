# Four updates locate a field shift in ideal data, but the contrast collapses

The R214 counter difference predicts the local transverse stiffness on the tested generated backgrounds. Across 60 sites the largest relative RMS shift error was .0987%. Yet at one third spacing, independent errors of 10⁻¹⁶ in the four normalized counter readings already reduced the fraction of successful estimates to 10.06%. The calculation assumes an exact vacuum calibration.

## Conditional experiment

Generate the same charged packet as R200. At physical time 56 remove its charged component on both slices, retaining the freely evolving neutral field. This deliberate intervention removes direct overlap with the original charged source. Capture its filtered neutral history for four updates. Test an infinitesimal pulse at each of five neighboring X positions and four axial distances on sides 104 and 120. The primary resolution sequence at side 104 uses grids of 520³, 1040³ and 1560³. A first-order perturbation of the charged field around a purely neutral state has no feedback into that state.

Let D be the normalized difference of the two local harmonic returns at update four, p=γS/√(1+S²) and D₀=4√5 h⁸K⁴. For a constant field the ordered rectangles give

    D / D₀ = [(1−1.6p)² + (.4p)²]².

We used the small root to infer p and the corresponding fractional transverse RMS frequency shift √(1−2p)−1. A separate calculation summed the X and Y unit and fourth bond weights at each site and averaged them with the four soft weights eₜ². This tests a specified statistic, the local diagonal of a transverse squared-frequency operator. Its frequency interpretation requires an independent time unit. The four-tick readout presupposes a known update count.

## What the comparison showed

The explicit five-counter propagation and the ordered product formula agreed within 6.56×10⁻⁴¹ using 40-digit arithmetic conditional on the stored double-precision field. This checks algebra and implementation. The simulated field has much lower precision. All 60 sites passed the 10% RMS-shift test. On the finest lattice the shifts were between −3.660×10⁻⁶ and −1.634×10⁻⁶. At coarsest spacing the smaller box changes the inferred response at distance 36 by about 4.93% relative to the larger box. The two boxes give nearly the same value at the origin.

As an additional conditional clock comparison, we periodically repeated each measured 5×5 transverse field patch, without longitudinal gradients. Each of the two lowest charged harmonics started in its positive-frequency vacuum state. We measured the phase over four ticks for each of five translations. Replacing the field by the constant inferred from the mean of the five D readings predicted each of the 24 translation-averaged fractional phase shifts to within .00753% relative. The individual translations spread by up to 4.35×10⁻⁹ in fractional shift. This comparison uses a periodized patch. It does not measure a mobile packet in the full spatial profile.

## Independent readout noise

For per-counter error σ in launch units, the detector standard deviation is 2σ/√5. The ten-sigma threshold is therefore |D−D₀|√5/20. Across the primary sites it ranged from 5.66×10⁻¹⁴ to 1.43×10⁻¹³ at spacing one and from 7.78×10⁻¹⁸ to 1.74×10⁻¹⁷ at one third. An independent equally noisy vacuum would lower these thresholds by √2.

At σ=10⁻¹⁶, 100%, 98.83% and 10.06% of estimates at the three successive resolutions came within 10% of the measured RMS response. At σ=10⁻¹⁴ the fractions were 100%, 2.68% and .10%. Each fraction used 40,000 Gaussian draws. The loss follows from measuring the small difference from a vacuum value that itself scales as d⁻⁸, while four updates cover a shrinking physical interval. A longer interval and a spatially extended preparation are tested separately in R220.

Run `sh replay.sh` with Python 3 in this directory to regenerate the conditional propagation, phase comparison and noise analysis from the stored three-dimensional field samples.
