# An evolving background predicts a collision that a central reading misses

**The full field calculation predicted all 147 held-out responses with nonzero cubic coupling under the declared .1% test.** A predictor using only the isolated background's center history, its total energy and the common packet settings cannot distinguish two of the preparations. Their measured responses differ by 19.45% of the vacuum reference in one test. In absolute energy terms that difference is only about one ten-billionth of the starting energy.

![Identical center history and unequal packet responses](background.png)

## Why the earlier prediction failed

The [previous packet calculation](../../round266/mixed/report.md) treated two small waves as though their interaction took place in an initially empty field. Adding a pre-existing smooth background caused systematic departures from that forecast. The numerical question was whether evolving that background, with the packets acting as weak probes, would predict the departure without fitted parameters.

We propagated six Taylor coefficients of the field at every site, including the full background and successive contributions from each packet. The coefficient with two powers of the first packet and one of the second predicts the signed interaction signal. The [equations](methods.md) use the prescribed background on the two initial slices. All later fields are computed. We stored these predictions before the six direct nonlinear launches at each condition. The method needs the whole spatial initial state and retains its computational cost.

## Held-out and reference comparisons

The 180 conditions comprised twelve previous launches, 147 new trials with nonzero coupling, and 21 new zero-coupling controls. After three amplitudes and seven settings at each of seven nonzero-coupling spectra, there were 147 comparisons. These are related numerical checks, not independent observations of nature. The trials covered changes of refinement, momenta, phase, Gaussian widths, displacements and coupling signs.

For each energy detector we divided the largest absolute prediction error across eight readout times by the peak response predicted on the same waves in vacuum. The latter was calculated independently by summing all cubic interactions in Fourier space. The Taylor solver at zero background and the separate Fourier sum agreed to within $4.35\times10^{-14}$ of that peak.

The original vacuum prediction missed the 1% threshold in 90 of the 147 new corrected-energy comparisons and 105 of the free-energy comparisons. Its largest normalized corrected error was 38.29%. With the full evolving background, the largest errors were .00749% for corrected energy and .00947% for free energy. Every previously failing comparison improved by a factor of at least 426. All twelve anchor records exactly reproduced the stored earlier outputs. The zero-coupling controls retained the sixth-order restoring term. Their absolute signed corrected responses stayed below $1.24\times10^{-19}$ and are excluded from relative claims because the vacuum cubic scale is zero.

## What one central observer cannot infer

Consider two isolated backgrounds translated to positions on opposite sides of the center. A spatial inversion maps one to the other, so the histories of their values at the center and their isolated total energy are identical. This follows from symmetry of the lattice equations. At the recorded times the largest floating difference in scalar history was below $2.62\times10^{-16}$ and the largest relative difference in isolated free energy below $3.51\times10^{-15}$.

The same incoming packets move through different spatial profiles in the two backgrounds. The detector measures the interaction of the two extended packets. It can distinguish all 21 tested nonzero-coupling pairs, including the amplitude repeats, by the stated criteria. In series 7, for packet amplitude $4\times10^{-5}$, the normalized corrected response difference was .194540 and the Taylor prediction .194538. Reflecting both the packets and background reduced the difference to $3.70\times10^{-6}$ or less. The normalization uses the small vacuum wave interaction. The measured contrast is about $1.05\times10^{-10}$ of the positive-displacement launch energy.

A single prediction from those identical inputs must err by at least half the observed separation in one of the two cases. The full spatial profile is sufficient for the numerical prediction here. These results do not prove that every spatial detail is necessary. A signed gradient, the combined-field history or the background displacement itself might supply additional information. This finite-width test leaves the point-particle limit open.

[Design](protocol.md) · Predictions (`predictions.json`) · Measurements (`results.json`) · [Reproduction](replay.md) · Vector figure (`background.svg`)
