# What arithmetic information is observable?

The rule implies q̈=−Gq−(1+q)MF(q). On a periodic domain G and M both have zero column sums. With angle brackets averaging over sites and the counter, the exact source identity is

    −〈q̈〉 = 〈q M q〉 + 〈q M(q²)〉/2.

The leading source is twice the M part of the quadratic energy density. This explains why matching amplitude and matching energy are different experiments. For the localized R385 input the first full-strength integrated response has magnitude 30.29885 with the loop and 2.36564 without it. Removing the loop changes the stored energy too. In results.txt the sum is over space with a counter average.

For a spatially uniform counter cosine of order at least four, the cubic term vanishes by orthogonality and Gq=0. Averaging only over the counter yields

    −S̈(x,0)=A² Σ b_j [1−cos(2πrjx/n)]/8.

A spatial average selects precisely the terms in arithmetic.md. The direct lattice sum in arithmetic.py confirms the prediction to 9.2×10⁻¹⁶ over 856 deterministic settings. With initial energy per site 0.0001 the ratio of mean source magnitude to twice that energy lies between 0.99974 and 1.00001. Matching energy removes the leading difference in the mean. It leaves the pattern across x observable.

The fundamental spatial frequency is guaranteed to dominate on a complete period. If other harmonics of absolute weight a fold onto the fundamental, its one-sided complex coefficient is at least (73920−a)/2 in integer weight units. Any rival, including Nyquist, is at most 28075−a. Hence the first peak wins. This uses the selected weights. The frequency is determined up to reflection and reduction. A period alone does not distinguish 1/5 from 2/10, nor does it establish a prime distribution.

The exact-bin detector succeeds on all 1940 complete records but fails on all records shortened by one sample, where the exact reduced fraction is absent from the frequency grid. A second detector with a Hann window, interpolation and a known denominator bound of 64 succeeds on all 1940 noiseless records of length 509 and 1929/1940 with one draw of independent Gaussian noise at the signal standard deviation. At length 127 the corresponding counts are 1923 and 1039. These trials share frequency classes and are not independent replications. A constant-shift control produced spatially flat responses.

The finite-time measurement uses S directly. In the ideal periodic test the strongest nonconstant frequency identified all 152 reduced inputs at t=1 for both amplitudes. At t=32 it identified 78/152 at A=.2 and 39/152 at A=1. These classifications were unchanged between dt=1/32 and 1/64. At t=64 eight strong-field classifications still depended on timestep. Failure of one readout is not evidence that the state has lost the information. See fine.txt, dynamic.md and window.txt.

## Frequency and period carry different information

The period test doubles the counter and the mode index. This keeps the initial reduced fraction and changes the randomized phase. Every clean reading recovered the least period across the 3648 records, including both steps and all six times. For the strong case at time 32 only 42/152 strongest frequencies identified the original fraction, while the clean period test recovered all 152 denominators and the noisy version recovered 151. The denominator detector does not recover the numerator. The clean periodicity follows a subgroup restriction. See period.md and period.txt for the repeated observation assumption, lattice size and noise model.
