# A standing wave generates a radial field while the source itself spreads

**The unforced packet produced the predicted dynamical response. The main launch failed the sustained point-source criterion.** At the last observation the gradient was within 8.84% RMS of the point prediction, but the packet's RMS radius had increased by 65.6%. Only 76.1% of its squared charged amplitude remained inside the nearest primary probe.

## What generated the field

We kept the modified R107 law, including its explicitly added potential −γ Σ S w Lw. Here w is the component of the field with zero average over the five counter values, L is the positive spatial difference operator, P averages over the five values, D = I − L/[12(1+K)] and S = D Pu. The added term produces a neutral force γ D P(w Lw) and acts back on the charged sector. Its coefficient and sign are assumed. There was no imposed neutral perturbation, stationary external source, compensating shell or damping.

We launched a lower-branch standing carrier with amplitude .075 inside a compact Gaussian envelope. Three separate evolutions used the same initial charged data. Two were fully nonlinear with γ = .001 and γ = 0. In the third we evolved the charged tangent wave a and predicted the neutral response φ from two zero slices using

δ²φ = (f′ₙ − L)φ + .001 D P(a La).

Here δ² is the central time difference divided by .2², and f′ₙ is the log-law slope on the unperturbed checkerboard. The prediction assumes small charged amplitudes. It shares the lattice stencil with the nonlinear solver and has no fitted amplitude. We compared it with the difference of the two nonlinear neutral readings, then checked the γ = .001 reading alone. The signal is a scalar field. No test-particle acceleration was measured.

## Strict boundary control

For width 2 and 48 updates, all probe sites at radii 4, 6 and 8 lay outside the exact influence of any periodic image. The two boxes of side 600 and 700 gave identical filtered profiles and derivatives. The paired gradient agreed with the dynamical prediction to relative L² error 8.29 × 10⁻⁸. In contrast, the static point prediction had 117% relative RMS error. The charged RMS radius grew from 2.44 to 7.13 in 9.4 physical time units. A localized launch need not remain localized.

## Static prediction and the wide packet

For a static response projected on the neutral temporal mode e, the ordinary slowly varying amplitude satisfies a Poisson approximation. Its total strength from the tangent simulation is

J = .001 × .2³ Σₙ eₙ Σᵢ aᵢ(La)ᵢ / (5 Σₙ eₙ²).

The division by five converts the internal sum to an observable mean. We used c² = .2²(25+K), potential J/(4π c² r), and inward gradient J/[4π c²(r²−1)]. The latter is the centered difference of that potential at r ± 1. We compared all six axial directions at r = 24, 28 and 32, using the last eight frames of each observation window. The RMS percentages below weight the relative errors of all 18 readings equally.

With width 10 at N700 the potential errors were 1.06%, 2.00% and .87% for windows ending at t = 48, 56 and 64. The corresponding gradient errors were 11.82%, 10.04% and 8.84%. The last value met the 10% criterion. Neither earlier value did. The separate dynamical prediction for the paired gradient over all three windows had relative L² error 1.71 × 10⁻⁶. The gradient with γ = 0 had only 9.01 × 10⁻⁸ of the predicted norm. The gradient with γ = .001 alone agreed to relative L² error 1.69 × 10⁻⁶.

Repeating at N800 changed the paired gradient by 7.58 × 10⁻¹³ in relative L². This is a direct box-size comparison. A signal at the nominal continuum speed would not yet return from the nearest periodic image. The exact update stencil has wider support, so only the short control above has strict causal isolation.

The effective source per charged quadratic energy was .00099876 at the main endpoint. A second counter harmonic gave .00099949 and a final point-gradient discrepancy of 5.49%. Its radius still grew by 53.8%. These energy ratios use the R107 convention. The actual source weights the spatial difference energy and need not track general forms of energy.

## Checks and replay

Halving the amplitude to .0375 reduced the paired gradient by a factor of four to relative L² error 1.29 × 10⁻⁶. A blank produced exactly zero residual. At N30 the selected aggregate, kinetic, nonlinear and source diagnostics matched the R107 CPU output within 9.42 × 10⁻¹⁴ absolute. The two solvers share the same launch design.

Run `sh replay.sh` with the archived R107/source/raw.txt for the small CPU cross-check. For fresh acquisition, run `sh launch.sh NAME` for each name in cases.py on cloudml GPU 2. See format.md for the nonlinear update and the binary layout. Measured energy and radius use the current field up to t minus .2, and profile windows include the update at t.
