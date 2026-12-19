# One interaction improves clock agreement and still fails an acceleration test

The [new interaction](../source/report.md) gives standing clocks almost the same fractional rate shift in two bands. The same local calculation predicts a failure for acceleration parallel to motion. All results here concern the weak-field, infinitesimal-probe dispersion law. The rays are Hamiltonian predictions. This study does not follow a finite localized packet.

## Model and response

L denotes the positive six-direction lattice Laplacian with weight κ for one-step connections and unit weight for five-step connections. The step is .2 in position and time. A positive y step adds x to the counter modulo five. Let P average the five counter copies, w = u−Pu and S = (I−L/C)Pu, with C = 12(1+κ). The checker background at the top eigenvalue C disappears from S. Add the potential

    ΔV = −γ Σ Sᵢ wᵢ (Lw)ᵢ,     γ = .001.

The two reciprocal effects follow by differentiation. A nonzero w produces a neutral source. A spatially uniform S changes charged stiffness from λ to (1−2γS)λ. This latter term was chosen because if ω² = λ then δω/ω = −γS to first order for every oscillator. Nothing in modular multiplication requires this interaction. Its sign and magnitude are choices.

The unperturbed carrier takes the four values A,B,−B,−A followed by their negatives. A weak neutral perturbation has form Φ gₜ with mean g = 1. The original on-site force derivative changes sign between parity classes at linear order in Φ. Its off-diagonal mixing has zero first-order frequency shift away from degeneracy. For the added term the ordinary two-state transfer in harmonic λ has top left entry

    2 + .04 [f′(uₜ) − λ + 2γλΦ gₜ].

Differentiate the four-step trace with respect to Φ and use trace = 2 cos(.8ω) to obtain B(p) = ∂Φω. As a separate calculation, evolve both λ and C−λ in the four-state transfer including the original parity mixing and reverse the partner sign after four ticks. The symmetric finite differences at ±.02 and ±.01 agree with the diagonal derivatives to relative error 2.1 × 10⁻⁸ or less. The unmodified odd response is zero. This tests a prescribed first-order neutral background. Higher-order backreaction is outside the calculation.

## Which clock and which direction?

The [primary test](protocol.md) used two harmonics at rest and four positive group speeds .125, .25, .5, .68 on two branches. We expanded the high-branch root search upper bound from .50 to .65 after the speed-matching assertion failed. Every case then matched within 10⁻⁶. At fixed momentum, −B/(γω) for all ten low-branch cases lies between 1.00072 and 1.00190. On eight high-branch cases it spans 1.0077 to 1.0149. The transverse acceleration coefficient −ωₓₓ B/γ lies within 1% of unity in ten of ten low-branch and zero of eight high-branch cases. All pass at 5%.

A moving phase clock reads ν = ω−vp, with p the physical axial momentum. The Legendre stationarity condition ω′=v means its shift at fixed velocity is still B. In the [additional test](longitudinal.md) the vacuum ratio ν/ωrest agrees with √(1−v²) within .48% on the low branch. Its predicted lapse test −B(1−v²)/(γν) passes within 5% in all ten low cases and none of eight high ones. Agreement of δω/ω alone is insufficient.

With a weak spatial gradient, Hamilton's equations give the instantaneous axial coefficient at Φ = 0,

    (dv/dt)/(γ ∂ₓΦ) = [−ω″ B + v B′]/γ.

For a lapse multiplying √(m²+p²) in the same coordinate system this is 1−2v². All eight high-branch results have the opposite sign from that comparator. For v = .68 even the low branch gives −.0116 and −.0486 for the two harmonics against +.0752. Direct numerical ray integration in opposite gradients agrees with the derivative calculation within .000022 in these units. The two computations share the dispersion law. They are a consistency check, not independent physical measurements. Coordinate acceleration depends on coordinates. These tests apply to the specified lapse and spatial coordinates, without excluding every effective geometry.

## A general obstruction

At a smooth, positive-frequency, nondegenerate band minimum and maximum the group speeds both vanish. If the fractional clock shift B/ω is constant and nonzero, then B has the same sign there. The longitudinal coefficient at zero speed is −ω″B. It necessarily changes sign between those two extrema. Consequently a periodic band with both extrema accessible cannot give universal rest acceleration and universal fractional shift throughout the band. Flat extrema give zero linear acceleration along that axis. A viable universal low-energy theory must explain which probes an observer can construct and why the other branches decouple.

Run python3 run.py then python3 longitudinal.py. The archived design, parameter and response files are copied from R104/clocks. They use Python's standard library.
