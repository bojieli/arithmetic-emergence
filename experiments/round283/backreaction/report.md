# Can the arithmetic phase be measured through reciprocal motion?

The coefficient comparison in R281/exchange does not evolve the source. The present test does. A small autonomous system of waves and one tensor momentum produces measurable changes in both wave pairs. The observed intensity can encode the phase around an ordered set of transfers. A separate consistency test fails for the ten-component source. Conservation of action in the wave pairs is insufficient for gravitational consistency.

## What is evolved

Each run has four complex wave amplitudes and one complex tensor momentum with its conjugate. The variables follow a second-order recurrence from two slices. This is a spectral truncation with only the specified difference momentum. It omits uniform energy, the sum frequencies and other interactions. The prepared momenta of the two pairs have a common transfer. Their two frequencies within each pair agree. This keeps their lowest-order beat stationary.

Use the action, time staggering and signs in protocol.md. The spatially corrected and averaged R268 stress is an input. Match the four temporal signs to the four complex bilinear taps built from consecutive samples of each pair. This fixes a particular off-shell extension. The weights w=sin θ/θ make a phase rotation have action w sin θ times the squared amplitude in dimensionless units. The angular frequency times this action equals the integrated R250 energy in those units. The trial is not a derivation of the tensor or an untruncated lattice theory.

Let Kᵢⱼ(n)=g Uₙ† R Fᵢⱼ. In one pair write x,y for the current amplitudes. Varying the action with respect to their conjugates gives two coupled linear equations for x₊ and y₊ at each step. In the first equation the coefficient of x₊ is w and that of y₊ is −K₀₁*. In the second they are −K₁₀ and w. The determinant is w²−K₀₁* K₁₀. After solving those equations the tensor recurrence uses the just-computed bilinear source. There is no resetting of the tensor or forcing after launch.

An independent finite variation of the action at random three-slice records gave residuals below 2.6 × 10⁻¹⁴ at the computed update, versus at least .00045 after perturbing it. A two-point derivative at step .25 initially reported .00290 error. The action has cubic terms. Subtracting the known quadratic step error using half steps gives the exact derivative for a cubic polynomial up to roundoff. The same test covers projected and full vertices.

## Phase action and measurement

Independent phase rotation of either pair leaves the action invariant. With x₊ and y₊ denoting next values the second member's contribution is

    Q_y = −w Im(y* y₊) − Im[y₊* (K₀₁ x + K₁₁ x₊)].

The first member has the opposite assignment of the mixed terms as implemented in flux(). The total of the two contributions is conserved. Rotating the first member of both pairs together with U gives another conserved combination involving tensor momentum. The maximum drift across the primary panel was below 10⁻¹⁴. These charges do not assert a conserved positive total energy.

For each edge use four separate relative launch phases, 0, π/2, π, 3π/2. Opposite-phase differences isolate the two quadratures of exchange. The leading signed mean change is the expression in protocol.md. Form a phase for each edge and multiply around the prescribed loop. Under a fixed convention the target is exp(2πi ab r⁻¹/5). Individual phases require calibration. The product is unchanged by consistent rephasing of the prepared wave basis.

At g=.0005 the worst phase chord error across eight unit loops was 1.09 × 10⁻⁸ for the interacting charge and 1.32 × 10⁻⁸ for the wave-only two-slice reading. The zero-coupling contrast vanished. No phase can be assigned to it. A chord error here means the distance between the two unit complex numbers and equals twice the sine of half their angular separation in magnitude.

## Why endpoint intensity failed

Using only the change of squared amplitude gave a maximum chord error of .214, which did not disappear at weak coupling. The first-order resonant solution for a stationary forcing includes a term growing linearly with time and free waves of both temporal signs. The measured intensity therefore contains an oscillation at 2θ in addition to a trend. At each interior time replace the reading I by

    [I₋ − 2cos(2θ)I + I₊] / [2−2cos(2θ)].

This preserves a linear trend and cancels that oscillation. The free frequency is a calibration. Across 48 new configurations of sizes, orientations and durations, the largest error fell from .784 to 2.19 × 10⁻⁷. The smallest conservative bound on the absolute reading error allowing .0009 radians of extra phase error was about 4.2 × 10⁻¹¹ in these unit-intensity trials. This is a sufficient bound, not an estimate of typical instrument noise.

## Removing information from the initial tensor

The ten-component model initially supplies the steady solution of the free interference source. To test for information embedded in that initialization, we retained only the two spatial transverse traceless polarizations. Project both source and force at the same transfer. Start both tensor slices at zero. The tensor now develops from the matter. These two modes omit the constrained static part of a gravitational field, so this is a separate physical model. It would be inconsistent to make the same zero initialization in the original ten-component system.

The new transient at θT requires a second filter of the same form with 2θ replaced by θT. An initial normalization check overpredicted the intensity slope by a factor two. The actual wave action is w sin θ times intensity, hence converting the phase-cycle action result to intensity divides by w sin θ with no further factor. This correction affects the reported contrast prediction and leaves normalized phases unchanged.

In 48 clean configurations at g=.002 over 65 blocks, all phase chord errors were below 9.6 × 10⁻⁸. The smallest contrast per block was 3.53 × 10⁻⁸. Four trials with random bounded phase errors of .001 rad gave up to .00324 chord error. Four flat-overlap controls recovered phase zero. Four controls that disabled the response of one pair still read the arithmetic, but the conserved joint charge failed by as much as 1.69 × 10⁻⁶. The signal alone does not establish reciprocity. The experiments reuse some transfers between loops. They are deterministic checks of a model rather than independent statistical evidence.

## The constraint failure

In the ten-component system the constraint is the staggered divergence of U. Its maximum was 4.42 × 10⁻⁹ at g=.004 and 8.64 × 10⁻¹² at .0005. The ratio tracks g³. The free stress is conserved on the free equations. The recoil changes the matter equations at order g², so the divergence of the tensor source gF is generically of order g³. A matched initial field cannot repair an ongoing imbalance. R283/constraint derives the defect independently and tests a restricted action adjustment that reduces it to fifth order with compatible initial data. The full nonlinear problem remains open.

Run sh replay.sh. R281/exchange, R268/scatter and R250/stress must be present. The follow-up studies use readout.md and empty.md. Files named results.json contain phase diagnostics when g=0 that are undefined physically. Use their zero amplitudes as the null.
