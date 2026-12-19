# Four waves allow a further energy exchange under special preparation

**Adding a second soft wave opens a fourth-order resonance in the range where the one-soft-wave cubic resonance was excluded.** The effect is mathematically nonzero. Its direct size in these runs depends strongly on the presence of a small, precisely prepared second harmonic.

## What changed

The [previous test](../../round264/cutoff/report.md) fixed one wave at physical wave number norm 1. At refinement 32 the sum of that wave's phase and two high-frequency phases can no longer reach one turn in four ticks. Here two such soft inputs participate, along with two high-frequency partners. The two soft waves have identical momenta through n=62. In the numerical runs this is one real wave entering the calculation twice.

The Taylor expansion of the field force has no cubic term. A second-order field created by two waves can nevertheless interact with a third wave via the quadratic force. Contracting that response with a fourth wave in the energy gives a fourth-order effect. On a specially prepared state the second-order field advances with the sum of the input phases. Its amplitude is computed from the linear forced recurrence, with no fitted detector values.

The [proof and interval bounds](theorem.md) show a nonzero weighted coefficient for n=32 through 62 and for an opposite-direction pair at n=63. Both interaction stencils and both drive conventions are covered. For n at least 64 a global bound excludes this particular all-positive resonance when both soft physical wave numbers have unit norm. The growing-volume obstruction on the matched waves assumes nonnegative quadratic weights, positive weight on the soft wave, and regular Taylor coefficients through fourth order. It does not imply unbounded energy growth.

## Direct tests and a critical control

The 33 cases used 12 independent sign choices each on the three-dimensional diagonal subspace. Every launch evolves freely under the specified periodic coefficients. The principal amplitudes were $10^{-6}$ or twice that on the soft wave, with one tenth as much on the high partners. The coupling .32 was selected to resolve a very small effect. Neither these amplitudes nor the coupling are derived from a physical calibration.

We measured the part of the free energy change that is even in the soft input, odd in each high input, and requires all three. The observed term is normalized to the measured initial wave energy. The forecast includes detuning of the actual finite ring and the initial energy of the prepared pair modes. Sixteen prepared cases exceeded the predeclared prediction scale of $10^{-11}$. All had the correct sign and errors below .014% of the predicted peak. For the three primary pairs with both amplitudes resolved the measured doubling factors were 16.0002–16.0011. The largest raw zero-coupling drift was below $4.21\times10^{-15}$.

At n=62 both primary signals were below the declared scale. The smaller one missed by 3.99%, and the doubling factor was 16.502, slightly above the upper tolerance. These results stay in the data but do not count as accurate resolved measurements.

A supplemental control removed all three principal waves while leaving their calculated corrections in place. Across all twelve primary inputs and the same sign choices, the resulting peak was at most 7.70 × 10⁻⁸ of the corresponding prepared forecast. These runs were acquired after the primary comparison.

Most importantly, removing the initial second-order corrections nearly eliminated the signal. At n=32 the unprepared peak was about $2.7\times10^{-5}$ of the prepared prediction after 512 periods. This unprepared response was too small for a precision claim. The second harmonic supplied at launch is itself an input to an ordinary three-wave interaction. A prepared result alone cannot establish rapid spontaneous transfer between three freely initialized waves. The [longer experiment](../../round269/long/report.md) isolates the contribution of that added wave.

[Trial design](protocol.md) · Interval output (`certified.json`) · Results (`results.json`) · [Reproduction](replay.md)
