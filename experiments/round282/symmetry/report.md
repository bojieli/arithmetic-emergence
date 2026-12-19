# A finite packet distinguishes fields with identical central histories

**Two isolated fields agree at the collision center and along all four symmetry lines at every tick. A packet wider along one axis still distinguishes the fields.** Interchanging its two widths reverses the result, and equal widths remove it within numerical precision.

![Mirror-related initial fields and the measured orientation-dependent response](symmetry.png)

The [earlier test](../../round278/background/report.md) used translated backgrounds. Although their center values were identical, the direction of the gradient could distinguish them. This separate trial fixes a new pair of backgrounds with identical central gradients, Hessians and third-order centered derivatives as well.

## What follows exactly

Construct two ordinary fields related by a reflection and each invariant under quarter turns. The difference between them reverses sign under reflection across either axis or either diagonal. The lattice update respects these transformations. Consequently the difference vanishes along all four lines for the entire isolated evolution. Their global energies are equal too. The [symmetry proof](proof.md) and integer checks (`certified.json`) cover the discrete initial profiles, the neighbor stencils and all ten centered derivative stencils through order three.

In a separate floating-point check we monitored the center and 48 points along those lines, including the center's nearest and fifth neighbors. The largest field discrepancy over the sampled times was below $5.84\times10^{-16}$. At the off-axis point (45,99) the two fields differed by as much as .137. The symmetry is a property of the isolated backgrounds. The same incoming probes break it when they are wider along one of the axes.

## What the nonlinear runs measured

We chose a spectrum from series 7 of the earlier test before observing this contrast. The background shape and the packet anisotropy are new. In a two-dimensional periodic slab the two packet centers move toward a common collision near period 64. Their nominal widths are 48 and 132 lattice sites along the two axes. We predicted the signed interaction from a [six-coefficient field expansion](../../round278/background/methods.md) and then acquired 108 full nonlinear trajectories across 18 conditions. Six sign choices isolate the interaction involving two factors of the first packet and one of the second. The comparison uses the change in the corrected energy. Its reference scale is the predicted peak interaction of the same packet pair on a zero background.

The predicted peak difference was 3.98348% of that reference. The measured difference was 3.98351% at period 128. The maximum error over eight sampled times was .000664% of reference. The orientation swap reversed the response to within .000806%, and the equal-width null stayed below .000324% of its own reference. Repeating at half amplitude gave a 3.98613% difference with the same sign. The secondary free quadratic detector also distinguished the fields, with a peak of 3.40975% of its own vacuum scale at the primary amplitude. Both amplitudes and both observables passed the declared sign, size, prediction and symmetry criteria.

The primary difference is only $3.85\times10^{-12}$ of the initial free energy of a complete positive-sign launch. This is a numerical measurement of a small phase-sensitive effect. The exact symmetry proof certifies the predictor inputs, while the size of the output difference rests on floating-point evolution, internal controls and prediction agreement.

Any deterministic predictor receiving just these identical isolated center histories, their specified derivatives, isolated global energies and the common packet settings must give the same answer in both cases. The observed separation implies a minimum worst-case error of about 1.99% of reference in this comparison. A finite probe samples spatial structure off those lines. No conclusion follows about a point-particle limit or a predictor that knows the combined state.

[Design](protocol.md) · Frozen predictions (`predictions.json`) · Results (`results.json`) · [Reproduction](replay.md) · Vector figure (`symmetry.svg`)
