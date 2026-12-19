# Separating axial images, grid spacing and observation time

At launch distance 9 the original 14-unit window returned only the zero product for a=2. The other four rows never crossed the fixed threshold. The improved coupling γ=.25 and the same global intensity observable are used throughout.

## An exact support bound
A stencil of reach five acts in the smoothing of the mean field, then the added energy compares sites up to four apart and its derivative passes back through the smoothing operator of reach five. The direct free term reaches five. Thus one step and the initial half kick each use at most 14 sites of extra support, with the half kick included in the first update. The deviation vanishes exactly outside the initial compact supports. Induction gives

    |X| ≤ D + 2.5 + 14 t

since the spacing equals the time step. For D=9 and t≤14 this is 207.5. A periodic interval of length 420 reproduces the infinite axial evolution there. Its 141 complex clock samples per case were identical in stored double precision to those at length 80 for a=2, all five b and one missing-input case. This excludes axial wraparound as the explanation of the missed readings in these cases at the measured precision. It leaves the transverse periodicities and finite counter unchanged.

## What helped?
With the observation window extended to time 18, b=1 and 4 also registered. For b=2 and 3 the peak was just 85.3% of threshold. Taking the first sustained complex sum of squared signals over 20 samples with the normalization in protocol.md recovered all five labels and kept three controls silent. The same procedure at distances 11, 13 and 15 recovered only three of five by twice the distance in time units. Doubling the length to 160 at distance 15 or halving the spacing at distances 9 and 15 left the outcomes unchanged. These longer runs lack the strict cover bound of the first test.

Without a threshold, the phase at maximum magnitude always decoded correctly on active pairs. This diagnostic produced an answer for every control as well. It is unsuitable as a detector. The integration rule changes the effective sensitivity. No stochastic noise experiment has established its reliability.
