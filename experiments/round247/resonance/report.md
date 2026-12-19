# A three-wave obstruction to exact energy conservation in the periodically driven field

**A smooth local energy that assigns nonnegative quadratic energy to all ordinary modes and positive quadratic energy to any ordinary band cannot be exactly conserved by this update rule across increasing periodic volumes.** This statement assumes three derivatives at the vacuum, a common analytic limiting quadratic symbol and bounded mixed cubic coefficients per site. It concerns the field with its prescribed four-phase drive. It says nothing about energy conservation in nature or the energy of a larger dynamical system that supplies the drive.

![Response and coefficient growth in finite rings](resonance.png)

## Mechanism

Three waves can have momenta that sum to zero while their phases advance by exactly one turn in a four-tick period. The nonlinear coupling then contributes a term that keeps the same phase after every period. For a time-independent comparison model the four contributions at the corresponding resonance cancel. The periodic drive changes the relative contributions, and the sum is nonzero.

A cubic correction to the energy would change by its coefficient times the phase mismatch factor. This factor vanishes at exact resonance. On larger finite rings, wavelengths can approach resonance arbitrarily closely, so the coefficient required for exact cancellation would grow without bound. The right panel shows this required magnitude at sampled wavelengths for the specified free quadratic. Growth need not be monotonic on successive boxes.

The [proof](theorem.md) first treats positive travelling-mode weights. The [extension](extension.md) shows that nearby resonances fill an open patch in momentum and forces a nonnegative analytic quadratic to vanish everywhere on the ordinary sector. It covers both interaction stencils, the displayed decimal and ideally tuned drives, every integer refinement n from 1 upward, and two or three active spatial dimensions. The interval checks certify 1,028 domains, including tails at all n above 256. The derivative bound exceeds 4.69 in the chosen cosine variable. This is a proof about families of volumes. One special finite torus, a nonanalytic momentum cutoff, a quantity with no ordinary quadratic term or an enlarged model can evade its hypotheses.

## Nonlinear tests

In 54 paired runs, the neutral field depended on x+w or x+y+w. This is an exact invariant subspace. For the two-dimensional n=4 example the lattice wave numbers along each axis were close to .34525833 and −.69051665. The first mode enters twice. Its temporal phase per period was about 1.89860222 radians, and the second mode's phase was about 2.48598086. The sum with multiplicities is one turn in the continuous-momentum limit. For coupling .032, the per-site cubic coefficient of the free energy change is approximately −.035758 + .035335i. Direct real-space differentiation of the recurrence agreed with the generator calculation to within $1.55\times10^{-14}$ in five checks.

The left panel shows half the difference of two changes from runs with opposite initial fields. The score divides by the ideal predicted response over 256 periods. For the six primary pairs, the two individual excursions had the expected opposite signs. The largest endpoint fractional prediction error was $1.42\times10^{-7}$. Doubling the field amplitudes multiplied the measured response by 8.00000038–8.00000085. The largest unpaired excursion in this set was only $5.55\times10^{-7}$ of starting energy. The largest uniform-mode fraction was $3.26\times10^{-9}$. The largest response error over all controls was below $1.28\times10^{-6}$ of the stated reference scale, passing the 1% criterion. Turning off the modulation reduced the final signed response to at most .091% of the resonant reference. The remaining response is consistent with the grid detuning. At zero cubic coupling, raw relative energy drift stayed below $7.1\times10^{-16}$.

An independent CPU implementation with explicit directed edges and direct Fourier sums reproduced values on three 320-site rings to within $2.66\times10^{-15}$ of the total energy. No data from these nonlinear runs were used in the proof. Finite-time coherent transfer does not imply indefinite growth. The short wavelengths remain microscopic under refinement, so the result is compatible with the [accurate long-wave balance](../../round231/shadow/report.md).

[Trial design](design.md) · [Reproduction](replay.md) · Results (`results.json`) · [Original protocol](protocol.md) · Vector figure (`resonance.svg`)
