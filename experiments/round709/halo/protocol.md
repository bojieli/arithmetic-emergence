# R709. Does the native pair continue leaking through the second harmonic?

Freeze before long launches. The only R709 physical pilot covers 0–500 to check initialization and code. R669 already measured the 400-onset E150 comparison and R701 measured the first 100k spectrum. Neither is new evidence here. We seek a late spectral test and a new domain intervention.

Repeat native R669 npair and nsel exactly with the same common perturbation, dt=.05 h=1, with the cubic 400-wide sponge starting at 400 (R800) or 1200 (R1600). Keep initial fields through r800 bit-for-bit, extend by zero. Integrate through 1.30M to bracket 1.25M. Change of domain also changes neutral-field travel times and the static background. This tests sensitivity of the whole solution.

## Primary forecasts

Compute signed integrated energy through r400 for ten consecutive 100k blocks from .25M to 1.25M, rectangular time weighting. Call H the above-vacuum part of the second band, L the below-vacuum part and J the R692 channel. All energies include 4π.

1. For each onset H(pair) > 0.10 and H(pair) > 3 × |H(selected)| and H(pair) > 100 × |J(pair)|. The R701 short run implies a strong orientation contrast. The 0.10 threshold allows substantial decline.
2. L(pair,400) > 0.10 and |L(pair,1200)| < 0.5 × L(pair,400). At fixed r400 amplitude R701 predicted suppression with a farther sponge. Here the amplitude can change.
3. Using 100k means centered on .25M and 1.25M with the right endpoint included, E150(pair) loss at onset 1200 is positive and at most 85% of that at onset 400. E150(selected) loss is below 0.10 for both. This is a directional prediction with practical thresholds. The short-domain values are already known.

Report each gate and the conjunction. Also report full signed shell energy vs E400 decline, the same bands through 150 and the onset, Hann window sensitivity, and E100. Spectral bins within one bin of cutoff have uncertain physical classification. Shell crossings include returns, and storage can bias finite-window comparisons. No extrapolation to infinity.

## Diagnostics

E rows give time, E100, E150, E400, optional E1200, kinetic and potential inside 150. F rows give start and end (open,closed], radius, taper 0 rectangle or 1 Hann, band index, weighted transformed mean u, total power across all fields, full power in the band, in-window power above threshold, in-window power below, remaining power, strongest above-threshold bin frequency and its power. Projection and cell normalization follow R701. Record every 2, pad each block to the next power of two, check Parseval for each transformed component group. Positive FFT exponent, negative frequency for the conjugate second harmonic at z=1. Band 0 uses m=.81765, −.833<f<−.801. Band 1 is the lowest z=2 carrier .392<f<.432, band 2 is m=.359436 in z=1, .387<|f|<.427. Use exact eigenmasses for the discrete leapfrog vacuum thresholds. Fine resolution is about .000048 per angular frequency bin.
