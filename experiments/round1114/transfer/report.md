# R1114 · The speed-.3 boundary forecast transfers

**Removing nearby absorbers reveals a timing failure in the amplitude-adjusted preparation.** The worst inverse clock error rises from 398.2 ppm to 573.5 ppm. The axially contracted launch improves from 200.4 ppm to 29.4 ppm. Both retain more than 82% of launch energy within radius 100. The direction of the boundary effect depends on how the cloud was prepared.

The [R1109 forecast](../../round1109/isolation/three.md) used the previously measured speed-.3 clocks in a finite box and a separate scalar calculation with a rigid translating source. The predicted corrections were recorded before reading isolated outcomes. The [R1114 protocol](protocol.md) retained the original limits of ±20 ppm for slopes and ±75 ppm for worst interval errors. All six numerical forecasts passed, including the predicted 500 ppm decision reversal.

## Test

All speeds use the homogeneous continuum in units where the common speed is one. Evolve four rotating y-character Gaussians on the five-field sector of the commuting graph. Rest serves as the shared calibration reference. Original motion adds a phase gradient and envelope velocity. The amplitude intervention divides the moving field by √γ. The axial intervention instead divides longitudinal width by γ, preserving the transverse profile and amplitude. Both modified launches match the leading γ scaling of energy. The [integrated identity](../../round1107/strain/mass.md) gives a stronger property for the axial initial data.

We placed fixed walls at transverse radius 4,800 and z=±6,000 with no damping. Initial support beyond radius 600 is negligible. Continuum propagation from that radius through the nearest wall to any stored observer requires at least 8,638 units, longer than the 8,000-unit run. Changing the isolated rest axial wall from R1109's 5,600 to 6,000 changes the five shared detector entries by less than 10⁻¹⁵. This checks one geometry and launch. Numerical stencil tails are discussed in [methods](methods.md).

## Scores

Slopes compare accumulated phase at rest and in motion over the same lab interval 2,000–8,000. The inverse statistic first maps moving phase back to time using the measured rest curve, then compares elapsed age with Δt/γ. The maximum below examines every integer endpoint pair spanning at least 1,000 nominal proper units. All timing entries are ppm.

| Moving launch | Slope forecast | Slope observed | Maximum forecast | Maximum observed | Critical endpoints | Late E100 |
|---|---:|---:|---:|---:|---|---:|
| Original | −1,219 | −1,219.2 | 3,084 | 3,085.7 | 5,808–6,857 | 81.49% |
| Amplitude | +214 | +215.9 | 573 | 573.5 | 6,022–7,071 | 82.73% |
| Axial | +47 | +47.9 | 27 | 29.4 | 5,306–6,699 | 82.99% |

The original launch fails on 97.05% of 12,263,628 overlapping intervals. The amplitude adjustment fails on 42,901 intervals, about .35%. The axial launch passes every interval. Raising the minimum proper duration to 3,000 gives maxima of 1,678.9, 267.1 and 18.1 ppm respectively. With just the full 2,000–8,000 endpoint pair the corresponding errors are −1,117.7, +129.1 and +14.3 ppm. Window length changes what can be inferred about agreement.

Every moving trajectory and rest passes all 21 late chirality observations. Fitted axial intensity-centroid velocities are .300519, .300505 and .300519 for the moving launches. Correcting both the velocity comparison and phase position changes the lab slopes by less than .5 ppm. Comparing against the corresponding rest age instead gives −1,253.7, +181.4 and +13.4 ppm. Full local Fourier reconstruction changes the magnitude relative to a first-harmonic truncation by at most 3.92 × 10⁻⁶ across all four records.

## How well does the scalar model explain the change?

The [proxy](../../round1109/isolation/proxy.md) estimates scalar excess δa in the absorbed box and adds (m/γ)∫δa dt to the phase, using each launch's source width and strength. Removing that predicted excess from the older phase measurements and recomputing the inverse clock yields an interval-by-interval prediction. The model has no fitted response gain. Over all eligible pairs, the maximum absolute difference from the isolated timing measurement decreases as follows.

| Launch | Finite trace, ppm | After scalar correction, ppm |
|---|---:|---:|
| Original | 193.9 | 21.75 |
| Amplitude | 207.7 | 8.67 |
| Axial | 204.1 | 8.41 |

Across the four records the scalar model accounts for the differential phase with relative RMS errors of 2.04–2.29%. This is evidence for how nearby boundaries change the observed clocks. It does not establish a universal law for the internal self-field or eliminate launch dependence. The measured residuals are finite-step results. [R1116](../../round1116/timestep/protocol.md) tests time discretization at speed .2. All conclusions remain within the selected homogeneous, axisymmetric five-component sector and the specified observer and calibration.

Measurements (`results.log`) · Differential errors (`error.log`) · Detector sensitivity (`sensitivity.log`) · Fourier checks (`validation.log`) · Data (`compact`) · [Replay](replay.sh)
