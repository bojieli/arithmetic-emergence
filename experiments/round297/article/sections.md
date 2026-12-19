## 6. Does the product survive at larger scales?

There are three ways to change the scale of the experiment. We can move the boundaries farther away, shrink the spacing between sites, or restrict the patterns a sender can prepare. Each tests a different claim.

**Keep the pattern five sites wide.** We reduced the spacing by a factor of 1,024 and increased the run from 32 to 32,768 ticks to keep the elapsed time at 6.4. The phase signal survived. Its largest relative discrepancy from an independently integrated limiting equation was below 0.015%. This calculation uses an exact repeating pattern. It says nothing about disorder in a large box.

**Limit the initial slopes.** Halving the spacing now requires halving both wave amplitudes. The signal fell by about eight each time. It vanishes if either input is absent and is unchanged by reversing the counter wave. For small amplitudes α and β the first possible term is therefore proportional to αβ².

**Keep the physical wavelength fixed.** We placed one complete cycle of the first wave across a unit interval with 5n sites. The second wave varied only around the counter. Shift the first wave by j sites and call the observed mean M(j). Translating the entire system by five sites preserves every connection. Hence

    M(j+5) = M(j).

The first harmonic over 5n launches vanishes exactly for n greater than one. The lowest allowed harmonic has index n.

![](art/bandwidth.svg)

The orange curve measures that allowed harmonic. By eightfold refinement it was below 10⁻¹². The green curve measures the difference between phase averages when we change q from one to two. It remained visible. Can we measure the rule without preparing any spatial pattern?

## 7. What can a spatially uniform wave reveal?

At every position we prepared the same counter wave, with r cycles around the counter. We used m counter values and long steps of length m. A step along y shifts the counter by qx. The two opposite steps together give the wave a position-dependent coefficient

    D(x) = 2K₀ [1 − cos(2πkx/m)],    k = qr modulo m.

Here K₀ is the short-link weight in physical time units. An observer can measure k up to sign. The graph supplies q. The sender supplies r. This experiment measures a property of the graph using a known probe. The earlier two-sender experiment had a different purpose.

**What did we predict incorrectly?** For these odd counter sizes, the first two averages of D and D² agree across all nonzero products. We predicted that the mean would first distinguish the products at order t⁶ through differences between neighboring D values. That prediction failed in 24 of 212 cases. All 24 had nine counter states.

![](art/order.svg)

The same term in time also depends on the average of D³. The identity

    4 cos³ θ = 3 cos θ + cos 3θ

explains the exception. When the sequence repeats in three steps, cos 3θ equals one everywhere. The contribution we omitted survives averaging.

**An independent check.** We fixed the correction and tested counters with 15, 21 and 27 states in the limiting equations. At time 0.2 the formula recovered all 60 nonzero input labels up to sign, representing 30 distinct classes. The differences were tiny, at most 3.25 × 10⁻¹¹ in model units. At time 0.8 the short-time formula already failed for some eleven-state inputs. Detection in a noisy field remains open.
