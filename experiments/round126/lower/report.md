# An inward scalar response survives with a lower-band source

**A broad lower-band packet produced an inward velocity change of a second lower-band packet.** The same source produced an outward change in the upper-band probe. The latter effect was much weaker with the revised bond law. A volume comparison also identified a specific finite-box error and predicted its reduction.

## Which model was tested?

All runs used the five-counter affine law at ε=1 and γ=.001 unless a control changed the coupling. The primary interaction was R121's full-edge law with no additional local restoring term. An independent control added S⁶/6. The third law kept the sextic term and replaced the interaction Laplacian by K(.8 L₁+.2 L₄), exactly the blended R129/joint law at this spacing. The bare Laplacian remained K L₁+L₅. Thus only the latter two runs correspond directly to R129's two sextic laws. All use the original prescribed checker carrier.

A harmonic-1 source of width 24 and amplitude .0204681077 evolved freely for 560 updates. Its launch came from R111's matched-energy example. We make no energy-matching claim between its old and new interactions or between this preparation and R124. The analytic point strength here was .00104870. At t = 112 the source had already generated a radial field. We added a tapered, resting harmonic-2 probe of width 5 and amplitude .01 at distance 60. We measured its conserved signed-charge centroid velocity from the exact current through t = 120. The probe used either the lower spatial carrier or its checkerboard partner. As in R124 the initial charge was positive in both cases.

## Predicted and measured motion

The R124 discrete temporal calculation was adapted to the two spatial operators as described in prediction.md. The signs below are measured along W, with the source at smaller W.

- With the full interaction the lower velocity change was −1.65832 × 10⁻¹⁰ against the prediction −1.68194 × 10⁻¹⁰. The upper change was +2.24033 × 10⁻¹⁰ against +2.27298 × 10⁻¹⁰. Relative L² discrepancies over the velocity traces were 1.44% and 1.26%. Displacement errors were 1.36% and 1.17%. Adding the sextic term changed the velocity shifts by less than 4 × 10⁻⁹ relative.
- With the one/four blend the lower change was −1.53827 × 10⁻¹⁰ against −1.58196 × 10⁻¹⁰. The upper change was +2.85811 × 10⁻¹¹ against +2.93403 × 10⁻¹¹. Trace discrepancies were 2.78% and 2.42%. The measured mean accelerations were +0.82947 and −0.15412 times the inward point estimate. The analytic ratios were +0.85303 and −0.15821.

The blend preserved 92.8% of the original lower velocity change and 12.8% of the upper magnitude. The local gradient itself changed by only about 1.2%. At zero momentum the new positive bond energy has a much smaller expectation on the checkerboard carrier. Its sign stays positive. The spatial curvature in the vacuum wave equation stays negative there. R130/curvature derives the corresponding isolated-band response and explains why a different sign of free energy cannot be inferred from negative curvature.

## The volume effect

![Measured gradient and predicted periodic suppression](volume.svg)

The nominal side lengths of N1000, N1200 and N1280 were 200, 240 and 256 in physical units. At N1000 the nearest periodic image lay 140 units from the detector. Its center was farther than the nominal propagation distance at the endpoint. Yet the source had width 24, so its near tail could affect this measurement substantially. The incoming gradient from that image pointed opposite to the gradient from the original source.

We measured the signed-charge-weighted gradient divided by the point-source value. For the lower probe the ratios were .73991, .99750 and .99797 in order of increasing volume. The upper probe gave .74033, .99766 and .99812. We calculated the corresponding central gradients by summing over the nearest 26 retarded copies of the R111 dispersing Gaussian. Predictions were .74694, .99460 and .99508. The first two were retrospective. The N1280 prediction was recorded before observing that run. The predicted N1280/N1200 ratio was 1.0004804 against measured 1.0004791 and 1.0004581. The largest discrepancy between the smaller and primary box ratios and their calculated values was below one percentage point. The analytic calculation uses a central difference, whereas the measurements average over a finite probe. The near agreement of ratios should not be interpreted as comparable absolute accuracy. Doubling the temporal quadrature changed the predictions by less than 2 × 10⁻⁶ absolute. A second image shell made no resolved change with the cutoff in image.py.

The primary computation folded simultaneous x,y inversion and W reflection. Hence it contained two same-phase probes at ±60 and used |W|−60 in the centroid, with half weights on the reflection planes. At N1000 an independent run with the full W direction and a single probe matched the reflected result to better than 10⁻⁷ relative in velocity change. This identifies the box as the problem in the smaller run. In the primary geometry adding 80 sites per direction changed the measured velocity shifts by less than .047%.

## Controls and interpretation

The largest charge drift was 3.34 × 10⁻¹⁶ relative. The maximum absolute discrepancy between the independent current and the centroid change per unit time was 1.57 × 10⁻¹⁵. The W coordinate cuts contributed less than 6 × 10⁻³¹ in velocity. At distances 56, 60 and 64, signed velocity changes multiplied by squared distance agreed to 1.81% relative to the central measurement in each band and law. Source-free and zero-coupling controls stayed below 1.26 × 10⁻⁷ of the primary velocity changes. Changing the sign of γ altered the responses by less than 5 × 10⁻⁸ relative. In the full law, four times the half-source response differed from the original by less than 1.54 × 10⁻⁷ relative. Retaining only the neutral part of the source at probe injection preserved over 99.47% of the signal. The charged-only continuation retained less than 0.53%, consistent with the small amount of fresh field emitted during the readout.

All preregistered numerical gates passed. A secondary image analysis followed observation of the smaller and primary boxes. The source remains dispersive, and the short-window force on a second packet does not establish binding, universal free fall or autonomous formation of matter. R131/refined tests a new launch at two physical spacings.

## Replay

Run `sh replay.sh` here with Python 3. The comparison requires R111/scale's matched source and curvature script and R119/delayed's magnetic cells. GPU reacquisition on the configured host uses `sh launch.sh KEY` for the keys listed in config.py. The N1280 launch uses a symmetry reduction of a box with 10,485,760,000 scalar values per full field slice. The binary records store signed charge, moments and current sums. Source-strength logs use the net direct source including γ and the chosen local restoring term.
