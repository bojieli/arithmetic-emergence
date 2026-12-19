# The arrival shift reverses sign in a refining slab

A neutral pulse crossing a charged source can change its arrival time even when the local shift in neutral wave speed falls toward zero. The detector sees three contributions. The direct speed contribution decays quadratically with spacing. Charged polarization and a change in the scalar restoring force near matter persist, with opposite signs. Their net timing contribution is negative for the slab tested here.

The R150 source was a localized three-dimensional packet. This experiment imposes period five in X and independence of Y, making an exactly repeated transverse slab. This change makes refinement tractable and changes the field profile. Its duration and sign results do not establish what happens in the localized 3D problem.

## Why the first prediction failed

The counter-dependent field on the slab is n+Re[c exp(2πiz/5)]. Averaging over the counter gives neutral n and complex charged c. Link differences of c include the original gauge phase. The neutral link density is half the sum of the weighted squared filtered neutral differences and half the weighted squared charged differences inside the same sum. The affine background keeps this reduction exact. In normalized units the neutral force contains

    γ T [ B_D(b,S) + b′(S) M ] − ε⁴ T S⁵,
    S = T n,     T = 1−L₀/C,     b(S) = S/√(1+S²).

B_D is the weighted link divergence with each link multiplied by the sum of b at its two endpoints. M is the link density. At weak coupling the freely launched charge X generates a neutral background γB, and a small neutral pulse U perturbs the charge by γY per unit pulse. In protocol.md we predicted two corrections to U at order γ². The changes in the neutral link terms were grouped into V. The change of charged density from X responding through Y gave Z.

The two-term prediction missed 5.12%, 18.31% and 54.61% of the relative waveform scale at ε=1,1/2,1/4 respectively. Here the norm of the error is divided by the predicted waveform change. The derivation omitted a third term. Since M already has a charged contribution M_X at zero coupling, the derivative of b′ at S=γTB matters. With R=TU,

    b″(γTB) R = −3γ(TB) R + O(γ³).

The correction J has the additional acceleration −3 T[(TB) R M_X]. Its coefficient comes directly from b, with no fit. saturation.md records the corrected test before the first new ε=1/8 nonlinear calculation. sign.md records the sign prediction before the ε=1/16 nonlinear calculation.

## How a time shift is extracted

The source evolves without drive from t=0. At t=40 add a neutral plane pulse centered at W=−20 and detect its counter and cell mean at W=20. Divide the difference between opposite sender signs by twice their amplitude and the known four-step modulation. In a ten-unit window around the vacuum peak, let a be the vacuum time derivative after orthogonally projecting out the vacuum pulse. For an observed change δu the delay estimate is

    δt = −⟨δu,a⟩/⟨a,a⟩.

This linear score permits exact addition of the three predicted contributions. The measured velocity of the waveform maximum, the support boundary and the projection score are distinct observables. Positive pulse minus the no-pulse background also permits a check for nonlinear sensitivity to the sender amplitude.

## Results

Delays below are in units of 10⁻⁶. Positive means later by the projection score.

* At ε=1, V contributed +56.749, Z +.996 and J −1.626. The total prediction +56.119 agreed with the full nonlinear +56.113.
* At ε=1/4 these contributions were +2.421, +.831 and −1.031, and the measured shift was +2.222.
* At the new ε=1/8 run, the prediction +.408633 agreed with the measured +.408563. The relative trace error was .0217%.
* At the held-out ε=1/16 sign test, V contributed +.148175, Z +.822002 and J −1.005278. The predicted shift was −.035101 and the nonlinear measurement was −.035142. This passes the preregistered negative sign and relative error criteria. The relative trace error was .0149%. The one-sided positive signal after subtracting the no-pulse background gave −.060937. Nonlinear sender effects matter when the net result is this small.
* At ε=1/32 the perturbative terms were +.037008, +.822346 and −1.004791, giving −.145437. This last point has no full nonlinear comparator.

From ε=1/8 to 1/16 the direct fitted shift fell with order 2.006. The feedback contribution changed by less than .2%. Doubling resolution once more left the combined matter term within .46% of its previous value. Increasing the axial length from 160 to 240 at ε=1/4 gave the same component norms and delays at stored precision. Reducing γ to .016 at ε=1 reduced the relative error in the corrected waveform from .0197% to .00502%. All computed active and free records use the same implementation of the graph, so a common geometry error is not ruled out by their agreement. The coarse vacuum peak at 40.272914 agrees with the independent R150/transit recurrence.

At ε=1/16 only 6.36% of the norm of the predicted trace correction lies along the projected timing derivative. Most of the waveform difference is a change in amplitude, and 7.12% remains after projecting out both gain and timing. The sign change is real for this estimator but cannot establish faster propagation of a signal front. It also depends on the specific response curvature of b. A scalar response with the same slope at zero could have a different cubic term and hence a different apparent shift even at leading order.

## Reproduction

Run `sh replay.sh` here with Python 3.10 or later. This validates all stored records and recomputes the first two-term comparison, the three-term correction and the separate sign test. For raw reacquisition in a separate copy use `sh run.sh`, `sh additional.sh`, `sh sign.sh` in order with Clang and C++17, then invoke the three Python scorers. The generated solver and scorer are retained alongside their source transformations. Binary math implementations may affect bytewise hashes of text records.
