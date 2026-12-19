# How the launch determines the apparent symmetry

**The eightfold reduction in charge variation under amplitude halving depends on starting in a single internal mode.** When the second mode is also populated at a fixed ratio, the reduction approaches twofold. Both laws follow from the same equations.

Use the two [R1151 graphs](../../round1151/charge/report.md) with complex mode amplitudes q and z. Let b be the ratio of secondary to principal amplitudes at launch. Each component has a width-70 Gaussian and starts with real displacement and clockwise rotation at its free frequency. The calculation keeps the first amplitude fixed as b changes. It therefore changes the energy as well. We compare maximum absolute changes in J = Jq + 2Jz relative to its launch value over the first 100 units. This is a separate test from the long, single-mode runs.

| b | Original graph ppm at full A | Rescaled graph ppm at full A | Original last halving ratio | Rescaled last halving ratio |
|---|---:|---:|---:|---:|
| 0 | 1.679 | .222 | 8.0006 | 8.0010 |
| .01 | 2.368 | 1.040 | 2.0026 | 2.0012 |
| .1 | 178.008 | 99.787 | 1.9999 | 2.0000 |
| .5 | 2552.20 | 1913.67 | 1.9996 | 2.0000 |
| 1 | 4401.16 | 4446.31 | 1.9998 | 1.9999 |

A=.009208151015845567. Last ratios compare A/128 with A/256. The time step is .05 and spacing one. At b=.1 and 1 a separate .025 step changed the measured peaks at A and A/256 by less than .1%. All mixed cases met the [primary test](protocol.md). The alternate weights Jq−Jz/2 cancel the leading q z² term but leave q² z*, so their fractional variations also scale linearly for fixed nonzero b.

## Why two powers disappear

The leading contribution to the time derivative of J is proportional to the imaginary part of B q z², with B the neutral field. With z generated from zero it starts at order A². The product is then order A⁵. With z initially proportional to A the product is already order A³. Dividing by the initial charge of order A² gives cubic and linear fractional changes respectively. Both scaling results apply at fixed early time in the weak regime.

With masses m and n and r=n²/m², the early uniform-rotation approximation predicts a fractional change

    5m²(r+1/2) b² (A/2)(2/3)^(3/2) [1−cos((m+2n)t)]
    divided by (m+2n b²)(m+2n).

The volume ratio is the cubic Gaussian integral divided by the quadratic one. At A/256 the peak magnitude is within 1% for every tested nonzero b. The prediction neglects spatial gradients and the subsequent nonlinear dynamics. The timing of individual peaks is less accurate.

## Resolving small differences

The original direct charge calculation (`score.log`) loses precision when b=0 and A is smallest. The final halving ratios then appear to be 7.74 and 4.10. We separately [summed just the terms that violate the symmetry](torque.md). This avoids subtracting order-one charges. The identity agrees with the full force on 10,000 random states to within 10⁻¹³ absolute. Across all amplitudes the normalized discrepancy between integrated torque and direct change is below 1.6 × 10⁻¹⁴. The smallest case itself is about 1.3 × 10⁻¹⁴, so the direct calculation alone does not resolve it. The table uses the torque sum (`stable.log`), with a common field trajectory for both estimates. This short test does not constrain the lifetime of a localized object.

Run `sh replay.sh` with the R408 Python environment. [Correction for reversible exchange](../../round1154/dressed/protocol.md).
