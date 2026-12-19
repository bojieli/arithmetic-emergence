# Can an observer recover the arithmetic from unlabeled wave data?

**Yes, under stated access conditions.** An observer given anonymous one-step wave connections recovered the number of distinct product residues in all 80 projected graphs and 14 microscopic graphs. An observer limited to counter-independent signals cannot determine that number, even with the entire history.

## What is hidden?

The model has three spatial axes and a periodic counter. At X coordinate x, a positive Y step adds qx to the counter modulo m. A dominant link takes s steps at once. The observer knows the family and the odd-stride condition s ≥ 3. We withhold m, s, q, all coordinates and the names of the directions. The target is the number d of distinct residues visible through coherent rectangular loops,

    d = gcd(s, m/gcd(m,q)).

This follows from the [character restriction](../../round123/selection/report.md). A loop with sides a,b produces the phase of ab modulo d in a faithful coherent harmonic. This is the capacity of the transformation law. It does not guarantee that a particular wave detector can read every product.

## Recovering the capacity without coordinates

A small impulse tells us which sites respond after one tick. In the microscopic test, the two coupling magnitudes separate the dominant edges from the short edges. Merge sites joined by dominant edges and retain only the presence or absence of short connections between the resulting groups. The projected test begins with this last unweighted graph. Random identifiers replace every coordinate.

The vertex degree determines how many internal states a projected planar step averages together. Call this number b. Counting four-edge cycles through each incident edge identifies the commuting spatial direction unless d=1. Its cycle length gives s. One connected component contains exactly s³bd vertices, which determines d.

The 80 tests included two connected graphs with 531,441 vertices each and six neighbors per vertex. The recovered capacities were 27 and one. A separate check then gave the observer named directional controls. Using only equality of endpoint distributions, all 3,088 controlled rectangles agreed with the recovered multiplication tables. This extra control was withheld during inference.

## What can one local receiver learn?

With a calibrated point impulse and local receiver in one projected cell, the exact return record determines s, b and d without a prior upper bound. For all 74 tested cases the first 35 ticks sufficed. The calculation uses exact closed-walk counts. Inverting measured waves can be much harder. With absolute error below 2⁻⁵³ of the normalized launch, a conservative decoder resolved 12 of 74 at the original scale and none at ε = 1/128. It abstained in the other cases.

There is an important qualification. For b=1 the projected motion is an exact restriction of the affine tangent law. For b>1 the local record uses an averaged equation or repeated projection. A freely released microscopic wave can leave the projected space after one step. This difference affects the second return already. The one-step graph recovery does not require repeated projection.

## Why the observation duration matters

Consider two coherent worlds with stride 35 whose products have five or seven possible residues. The return histories agree through tick nine. At tick ten they differ by 160 closed walks. At ε = 1/128 an impulse of size ε followed for 40 ticks requires at least **164 absolute bits** to distinguish this pair with a worst-case error guarantee. The 40 ticks cover only .0625 physical time units.

Observe the same impulse for 5,120 ticks, or eight physical time units, and **19 bits suffice** at the final sample. The difference approaches 3.93279 × 10⁻⁶ at fixed duration under further refinement. Nineteen bits concerns this known pair. For the 65 tested effective models, one limiting sample at time eight requires 89 bits to guarantee the right capacity and 136 to distinguish all the models. No fixed precision works for unbounded stride.

## What stays hidden?

Counter-independent waves evolve identically for m=s=5 at q=0 and q=1, although their capacities are one and five. And an invertible relabeling of the counter can turn one nonzero twist into another while preserving every anonymous connection. The observer can recover an arithmetic invariant without identifying the original coordinate system, counter size or twist label. The results depend on a specified graph family, compatible periodic geometry and access to suitable impulses.

[Proofs, controls and replay](methods.md) · [Primary design](protocol.md) · [Local test](local.md) · [Duration](duration.md) · [Continuum precision](limit.md) · [Controlled loops](commutator.md)
