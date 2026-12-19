# A radial clock with no prescribed correction after launch

Sections 7, 8 and 11 motivate two requirements. Different rhythms should follow the same disturbance, and the dynamics should keep both rhythms localized. The [first candidate](../../round1803/metric/protocol.md) passed the symmetry argument but dispersed. The [second candidate](../../round1804/well/protocol.md) retains the symmetry and introduces a binding well tied to the scalar field. This is a new radial two-mode theory with an extra field scale.

For y the radial mean including its background and z the four real mode quadratures, define D(q)=q_t²−B q_r². The action density is half the sum of D(z) over quadratures plus half H D(y), where

    H = 1 + [y²/(y²+L²)] Σ m_j² z_j²/B.

Under a common increasing change of each null coordinate the Jacobian cancels the derivative factors. Each field transforms by composition. This gives a reason for both rhythms to follow the same time at the origin. At finite radius, the transformation moves the part of the profile being sampled. Tracking the same scalar value y=10 selects corresponding events on the two histories. The detector uses the observed field for that choice. The analytic time map is used in scoring only.

The pilot used width 576, center 1200, peak ±.02, two sizes and two circular modes each. The four readings use separate unforced phase inverses. No drive enters the equations after initialization. These are the worst values over both signs for all intervals of at least 32 from 100 through 2300.

| Spacing | Location | Pair rate gap in ppm | Pair elapsed spread |
|---|---|---:|---:|
| .25 | First radial sample | 355.12 | .00660 |
| .125 | First radial sample | 305.27 | .00596 |
| .25 | Fixed radius ten | 10115.00 | .23406 |
| .125 | Fixed radius ten | 10157.66 | .23475 |
| .25 | Level y=10 | 161.69 | .00437 |
| .125 | Level y=10 | 153.68 | .00372 |

The first sample and the tracked level pass the 500 ppm and .05 targets at both spacings. At .125, comparing the tracked readings to the common central map also passes with a worst individual rate error of 462.55 ppm and elapsed error .04223. All physical checks passed. The minimum across both local charge fractions and the internal energy fraction exceeded .807. The h=.25 central and fixed-position traces reproduce the R1805 run exactly. Results (`summary.txt`) list spacing, sign, location code (0 first sample, 1 fixed, 2 tracked), validity, joint pass, minimum relative amplitude, minimum retention, individual and pair rates and elapsed errors, individual central-reference rate and elapsed errors, radius range and maximum energy drift.

This is a finite-duration calculation with a deliberately chosen symmetry, a radial background and a privileged scalar level. The circular preparations use a different first-mode polarization from the original article series. The result does not establish agreement for arbitrary internal states, the original interaction, moving objects or a full three-dimensional model. Test a different waveform and perturb the circular preparations before extrapolating.
