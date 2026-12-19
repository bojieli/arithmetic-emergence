# R1109 · Isolating the moving clock from boundary returns

## Question and test

[R1103](../../round1103/moving/report.md) found that reducing a moving Gaussian's amplitude by 1/√γ improves timing and retains local energy. Using [R1106](../../round1106/age/report.md)'s inverse rest receiver, the worst error over intervals of at least 1,000 proper units was 340 ppm in the primary box. A [symmetric finite box](../../round1107/strain/report.md) gave 626 ppm on the same launch, reversing the 500 ppm decision.

The [primary test](protocol.md) removes all damping and uses fixed walls at cylindrical radius 4,800 and z=±5,600. From starting radius ≤600, the shortest reflected path to any recorded probe is at least 8,638 units. The run ends at 8,000. The largest initial Gaussian amplitude beyond 600 is about 1.1 × 10⁻¹⁶ of peak. A [bulk group-velocity bound](causality.md) gives a margin on this grid. The isolation argument is a continuum travel-time estimate. It does not certify compact support of the numerical stencil.

All records use the same five-field homogeneous continuum reduction and positive chirality. We compare three v=.2 moving launches against rest. The original adds a phase gradient and envelope velocity to the unmodified Gaussian. The amplitude adjustment uses A/√γ. A [supplementary axial launch](harmonic.md) retains A and reduces only W_z to W/γ. The moving observer is at ρ=10, z=vt. Time 2,000 through 8,000 is scored. For each pair, the inverse receiver maps each observed phase to its equivalent time on the corresponding measured rest curve. This uses a calibrated reference and prescribed detector path.

## Independent forecasts

Before reading isolated results, we computed a [scalar model](proxy.md) of the effect of the finite box. It translates a prescribed Gaussian source at the launch velocity and propagates only the neutral scalar. For each path subtract the undamped solution from the absorbed-box solution to estimate the scalar excess δa. Predict the accumulated clock excess by (m/γ)∫δa dt, with γ=1 for the rest measurement. This uses no fitted phase gain or effective source strength. It estimates the boundary contribution without inferring the full near-core field.

Subtracting this estimated excess from three earlier finite boxes gave corrected original inverse maxima of 1,426, 1,407 and 1,420 ppm. Corrected amplitude-adjusted maxima were 233, 246 and 233 ppm. The [frozen combined prediction](forecast.md) uses these corrected results. The [axial forecast](axialforecast.md) uses the one available symmetric finite control and an axially contracted model source. These forecasts used previously measured trajectories and were recorded while the new jobs were running. The registration applies to the isolated observations, not the earlier finite-box fits.

The model itself has a numerical resolution check. Halving its space and time steps from 8 and 2 to 4 and 1 changed estimated scalar excess by at most 1.15 × 10⁻⁷ on the primary set. The predicted axial worst error changed by .008 ppm.

## Isolated outcomes

**With the walls out of reach, amplitude adjustment passes the 500 ppm interval test. Axial contraction reaches 13.5 ppm worst error.** The unadjusted cloud remains concentrated but its worst interval is off by 1,410 ppm. All six slope and maximum-error forecasts passed their stated tolerances.

| Launch | Slope forecast | Measured slope | Maximum forecast | Measured maximum | Worst lab endpoints | Late E100 fraction |
|---|---:|---:|---:|---:|---|---:|
| Original | −527 | −524.8 | 1,420 | 1,410.1 | 5,777–6,798 | 82.01% |
| Amplitude | +80 | +82.1 | 237 | 243.0 | 5,840–6,861 | 82.56% |
| Axial | +11.8 | +14.0 | 18.2 | 13.5 | 5,166–6,522 | 82.85% |

All errors in the table are ppm. Maximum denotes the absolute inverse-calibration error over intervals of nominal proper duration at least 1,000. The original and amplitude worst intervals began within 2 and 10 units of their respective forecasts. A linear regression of phase at matching lab times supplies the slope statistic. For a single full 2,000–8,000 interval the inverse receiver gives −494.2, +60.1 and +5.3 ppm, respectively. The original therefore passes that single check despite failing on 58.47% of the eligible intervals. Restricting to at least 3,000 proper units gives maxima of 743.2, 112.8 and 8.0 ppm.

All three moving preparations and rest retain over 80% of launch energy within radius 100 in the median of 21 late samples. The nominal-path chirality readout passes 21 of 21 times in each. Refitting velocity from the tracked intensity centroid and simultaneously moving the phase probe to that centroid changes the three equal-lab slope residuals by less than .05 ppm. Comparing rest at corresponding accumulated proper age instead gives −533.2, +73.7 and +5.6 ppm.

The repeated rest trajectory with extra Fourier readouts agrees to 1.14 × 10⁻¹⁴ in the five shared detector values. Including the second harmonic changes the local RMS field magnitude by at most 3.48 × 10⁻⁶. See reconstruction checks (`validation.log`) and the separate [R1110 scalar test](../../round1110/scalar/report.md).

## What caused the earlier discrepancy?

**The sign of the return at the reference clock matters.** On each earlier box's worst adjusted interval, evaluate exactly the same endpoints in the isolated run. Then substitute just the finite-box reference or just the finite-box moving phase. Both contributions are measured. The final column instead predicts the whole finite-box result from the isolated records plus the independent scalar correction.

| Box | Critical interval | Observed ppm | Isolated ppm | Reference increment | Moving increment | Model ppm |
|---|---|---:|---:|---:|---:|---:|
| Primary | 5,532–6,557 | +339.7 | +148.4 | −640.4 | +831.5 | +343.9 |
| Symmetric | 6,422–7,443 | +626.4 | +169.1 | +188.5 | +267.5 | +637.0 |
| Wider asymmetric | 6,804–7,825 | −428.8 | −74.7 | −220.3 | −133.5 | −440.2 |

The primary increments largely cancel, whereas both increase the error in the symmetric case. Inverse calibration is nonlinear, so these two separately computed increments need not sum exactly to the joint effect. The discrepancy between the 340 and 626 ppm verdicts is consistent with returning neutral waves at both observers. Mixing domains without restoring their shared calibration can increase the worst adjusted error to 1,488 ppm.

Across three finite geometries and three preparations per geometry, measured finite-minus-isolated changes in the scalar mean correlate .970–.998 with the no-fit source model over 2,000–8,000. Residual RMS ranges from 5.0% to 11.9% of the observed change. Accumulated phase differences correlate above .99998 with predicted phase shifts, with 2.0–2.6% relative RMS discrepancy. The adjusted moving scalar difference first exceeds 10⁻⁵ at 1,702 in the primary box and 3,348 in the symmetric one. The model predicts 1,702 and 3,347. This timing is consistent with the nearer transverse absorber responding earlier.

Subtracting the scalar correction from each finite box brings **every individual inverse interval** of at least 1,000 proper units within 30.4 ppm of the corresponding isolated error for the original moving preparation, and within 19.9 ppm for the amplitude adjustment. This comparison uses 12,402,690 overlapping windows per pair. It is stronger than comparing only the largest errors. It relies on knowing the launch, boundaries and path. The measured agreement does not imply that simply integrating the entire observed scalar, including the self-field, gives the age of the core.

## Interpretation and records

The isolated axial preparation is a contracted Gaussian launched with its envelope derivative. It has no prepared neutral tail, and no separately evolved boosted history. The [energy identity](../../round1107/strain/mass.md) is one reason to test this preparation. Neither a tiny timing residual nor energy retention identifies an exact soliton. The comparison covers one speed, a fixed observation interval, the exact five-field sector of a commuting graph, a homogeneous medium, axial symmetry and a receiver with known path and calibrated rest record. Boundary isolation does not remove these assumptions.

Scores (`results.log`), model comparisons (`compare.log`), centroid sensitivity (`sensitivity.log`), [reproduction instructions](methods.md) and compact series (`compact`) are archived. A separate [speed-.3 forecast](three.md) is tested in [R1114](../../round1114/transfer/protocol.md).
