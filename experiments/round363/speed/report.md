# R363. Is the long-wave speed the fastest signal speed?

**No for either of the original R362 interpolations. A change to one coefficient restores the long-wave speed as the sharp asymptotic bound for both.** The modified dynamics still allow exponentially small signals beyond that bound. Exact causal support remains a separate problem.

All speeds are in graph sites per unit of continuous time, on the uniform background Q=0. The slow neutral wave has speed one. The tests concern infinitesimal perturbations.

## The high-frequency discrepancy

The [R362 stiffness](../../round362/fall/report.md) made every band agree on leading spatial curvature near zero momentum. We tested whether shorter waves could outrun the neutral long-wave signal. The fastest neutral packet already sets the speed bound for all charged bands.

* For the three-node interpolation **L3**, the maximum speed is between **1.5015282313 and 1.5015282317**.
* For the seven-node interpolation **L7**, it is between **2.1714863009 and 2.1714863013**.

These intervals follow from exact rational polynomial checks. Numerical sampling of the charged bands also found speeds above one. The largest sampled charged speeds were 1.014 for L3 and 1.531 for L7.

The maximum occurs along a coordinate axis and also along diagonals with equal nonzero components. It is strictly lower when measured normal to the planes with normals (2,1,0) and (4,2,1). Thus the outer propagation cone is anisotropic even though the leading wave equation is isotropic.

## Do pulses actually arrive early?

We set the displacement to zero and gave a neutral velocity impulse at X=0, uniform in the other directions. At time 8192 we measured the fraction of squared velocity beyond |X|=1.02 times the elapsed time. For L3 that fraction was **32.83%**. For L7 it was **26.60%**. These are appreciable parts of the signal.

A real carrier inside a Gaussian envelope, prepared without a boost, produced root-mean-square propagation speeds of 1.50122 and 2.16965, respectively. A smooth Gaussian without the carrier traveled much closer to speed one. L3 gave 1.00569 and L7 gave 0.99697.

A separate three-dimensional point-impulse calculation sampled the limiting velocity distribution of the neutral modes in the full momentum zone. The estimated fractions faster than 1.02 were 7.61% and 21.54%, respectively. This is a spectral prediction for a point source. The direct finite-time figures above use a plane source and are not estimates of that same fraction.

## Why better interpolation alone cannot solve it

A five-step hop V=U⁵ acts trivially on the internal cell. We retain the spatial term (2−V−V*)/25 and write the corrected primitive term as

    β [2−U f(V)*−f(V)U*].

The original β is one. At axial momentum π/5, V=−1. Every real interpolant with |f(−1)|≤1 then satisfies

    ω(π/5)² ≥ 4/25 + 2 − 2cos(π/5) > (π/5)².

Since ω(0)=0, some intermediate group speed exceeds one. Increasing the order of interpolation cannot remove this obstruction at unit weight.

## A controlled change

We lowered only β. The leading curvature remains one because the interpolation already cancels the quadratic contribution of the corrected primitive term. The exact upper threshold for L3 is **β=25/72**. The L7 threshold lies between **0.300846 and 0.300848**.

At β=1/4 both laws have the same sharp asymptotic speed one in every direction, including all charged bands in the bound. The line impulse's fraction beyond 1.02 times elapsed time fell to 8.1×10⁻¹⁹ for L3 and 6.3×10⁻¹² for L7 at time 8192. The price is a change of spectrum. Every charged rest frequency at zero momentum is halved. Previously measured clock frequencies and other tests that depend on them must be recalibrated.

This adjustment preserves the [leading free-fall argument](../../round362/fall/methods.md). The old finite-packet measurements do not automatically transfer to the changed weights. The adjustment also leaves the spatial radar scale independent of the uniform background, so the [light-bending shortfall](../../round361/metric/report.md) remains.

## What the bound means

The speed derived here bounds propagation that remains observable at large distances with a fixed, non-exponentially-small sensitivity. In the free linear system, local impulse responses are exponentially suppressed outside any slightly enlarged cone. A finite spatial stencil in continuous time still gives arbitrarily early tails at arbitrarily distant sites. The bound proves neither strict causal isolation nor a universal speed for finite-amplitude nonlinear disturbances.

[Protocol](protocol.md) · [Follow-up](followup.md) · [Derivation](methods.md) · Speed certificates (`speed.txt`) · Wave measurements (`wave.txt`) · Modified law (`tune.txt`) · [Cloud replay](replay.sh)
