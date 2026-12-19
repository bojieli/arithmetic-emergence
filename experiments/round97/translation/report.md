# A changing phase gradient predicts the reduction in speed

## Why separate density, phase and speed?

The moving structure in [round 96](../../round96/core/report.md) retains a sharp center despite radiating and slowing. Its density overlap with its own midpoint remains above .978 through the final quarter. A similar intensity profile could coexist with a different spatial phase or a changing internal oscillation. We reran the amplitude-70 trajectory with the same outer attenuation, testing complex overlap, local phase gradient and a stronger intervention at T=723.2. The [predefined tests](protocol.md) use T=1084.8 to 1446.4 for their final comparisons. The [gradient test](supplement.md) was added after seeing the slowing of the periodic reference and before acquiring the phase measurements.

## Velocity follows the local carrier

For the complex first harmonic Z of the five counter states, measure inside a moving cylinder of radius and axial half-length 19

    qⱼ(t) = arg[−Σₓ conj(Zₓ) Zₓ₊ⱼ] / j,    j = 1 or 5.

The negative sign removes the checkerboard reversal on either odd step. For a uniform wave with upper phase increment .16 this recovers .16. A broad spectrum can bias it. At the last observation the one-site estimate is .11872 and the five-site estimate .11871. Spatial coordinates are sampled every .2 units, so the q values are phases per site.

To compute the velocity from the independently specified weak-wave dispersion, let Λ be the positive eigenvalue of the upper carrier. On this branch

    Λ(q) = 12(1+κ) − .21591825714206947 − 4κ sin²(q/2) − 4 sin²(5q/2).

Here κ=.20890894205034952. Linearizing about one checkerboard value Bₙ gives the transfer matrix

    Tₙ(Λ) = [[2+.04(−.8+.2 ln|Bₙ|−Λ), −1], [1,0]].
    ω(q) = arccos[trace(T₃ T₂ T₁ T₀)/2] / .8.
    v(q) = .2 dω/dq.

The force derivative repeats every four ticks. Evaluating v(q₁) at each complete eight-tick observation and integrating by trapezoids gives mean velocities −.20729, −.19352, −.18110 and −.16914 in successive quarters. The observed values are −.20739, −.19403, −.18177 and −.17081. Holding q at launch would give −.21112 throughout. The last-quarter absolute error falls from .04031 to .00167. This is a quantitative relation between two measurements of the same evolving field. It leaves the evolution of q itself to be explained.

## A translated density can conceal substantial phase change

Let A and B collect the complex first harmonic on two successive slices, translated to their respective observed centers at the midpoint and a later time. We use the normalized correlation C and a relative residual E after removal of a single overall phase,

    C = |⟨A,B⟩| / (‖A‖ ‖B‖)
    E² = (‖A‖² + ‖B‖² − 2|⟨A,B⟩|) / ‖A‖².

The intact packet ends at C=.737 and E=.709. Even its best full-field discrete recurrences in the two halves of the final quarter have relative errors .450 and .561 after allowing actual cyclic relabeling of the counter. Both exceed the .20 criterion. The translating state fails the fixed-template test. A changing carrier alone can reduce C, motivating the axial phase correction in [round 99](../../round99/long/phase.md).

## How much damage does the center withstand?

At the midpoint an additional copy undergoes one smooth taper of both field deviations from the checkerboard. The taper preserves the central region through 0.75 launch widths and removes deviations completely by 1.25 widths. It removes 44.69% of initial total projected action. At the end the remaining core contains only 28.15% of the intact run's enclosed action and 27.20% of its peak. The final participation volume is 8.56 times its launch value. Its final-quarter velocity is −.170805, within 0.003% of the intact value. The same phase-gradient calculation gives −.170048 for the disrupted packet. Speed agreement alone therefore provides little evidence for recovery of the localized state. This large perturbation cannot establish instability under infinitesimal disturbances.

## Weak control and replay

The weak reference ends at q₁=.15996. Its fixed-gradient and varying-gradient predictions miss the final-quarter velocity by .00098 and .00107 respectively, so the correction does not improve this control. Its minimum complex correlation is .799, higher than the strong packet's, despite the weak central amplitude falling to 2.88%. Neither the velocity nor the normalized correlation measures how much of the original signal survives. The layer's weak whole-volume clearance failure in round 96 applies here as well.

Run sh replay.sh with Python 3 and shasum. It checks the final supplemented CUDA source and inputs, reads the original round 96 controls, verifies all shared scalar observations before the deep intervention and recomputes the statistics and figure. The original and precompile hash lists record the earlier prospective specification and a superseded build with a C++ variable-name conflict. The active acquisition checksum is supplement.sha256. To regenerate the CUDA source from the prior round in a scratch copy, run prepare.py followed by supplement.py.
