# From real wave measurements to the algebra of a hidden graph

Three random relabelings of one 4,500-site system gave the same reconstruction. This is a check of invariance to names. The three runs share a law and topology.

## Measurements and prior assumptions

The simulator uses the six neighbors of the round 38 graph with periods 10,10,5,9. Each real next reading has the form $a u+b u\log u^2+d\sum_{j\sim i}u_j+c v$, with v the preceding value and zero logarithmic term at zero. The observer knows this family, positive neighbor coupling, synchronous frames, independent resets and a persistent identifier for each site. Three impulse calibrations at amplitudes 1 and 1/2 on the present frame and 1 on the previous frame recover a, b, d and c as 1.72, .004, .04 and −1. It receives no coordinates or direction labels.

420 additional one-tick preparations activate each site independently with probability 1/7. After removal of the onsite term, a silent neighbor sum excludes every active site as a candidate neighbor. With 120 probes the three candidate lists still contain between 44,429 and 46,145 directed entries. After 420 probes exactly 27,000 remain and every edge matches. This is a noiseless result.

## Structural prior and independent checks

The learner separates the W edges by counting commuting squares, then applies the round 37 anonymous eight-cycle procedure to one connected transverse layer. It searches short central operations and verifies the exchange identity. A four-step commutator has period five. The 144 rectangle identities per labeling follow from this exchange law. They check implementation, with all edges already observed.

Continue the W edges straight, orient them consistently, enumerate X,Y and central cycles, and rebuild all connections from the inferred coordinates. The rebuilt graph matches all connections. For a pulse at one internal position the same reconstruction with the central shift removed has relative field error 1.203 at tick 24. With a uniform internal launch both models agree to within $6\times10^{-15}$ throughout. Both calculations use the same fitted coefficients.

## What the training data cannot identify

Adding $.003u(u^2-1)(u^2-.25)/(1+u^6)$ to every update leaves every training output identical. The denominator keeps the perturbation bounded. A preliminary unbounded polynomial overflowed in a forecast and was discarded. On the bounded test, the original fit gives tick-24 RMS error below $1.1\times10^{-15}$ for the original law and 0.00364 to 0.00372 for the altered law on a random field. One calibration at .75 identifies the extra coefficient **if the added basis function is offered**. It cannot exclude other alternatives.

Run python3 run.py. The bundled frame.py is the reconstruction implementation from round 37. The decoder uses the known wave family and a graph-specific structural search. No claim of unrestricted discovery follows.
