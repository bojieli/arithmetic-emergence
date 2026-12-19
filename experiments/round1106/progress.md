# Can the same arithmetic support speed, memory and clocks?

The short answer is yes for a family of prepared, finite-duration examples in the smooth limit. The tests now use one positive commuting graph for the spatial sequence and internal couplings. They distinguish long-lived rotating signals from universal timekeeping.

| Question | Evidence | Remaining assumption |
|---|---|---|
| Can a simpler group reach the original speed? | [R1099](../round1099/commute/report.md) verified both Z25 × Z5 and Z125 at 0.712768189824. | The medium is prepared once and the axial words copied across transverse positions. |
| Is the same graph compatible with nonlinear propagation? | [R1102](../round1102/commute/report.md) found a sixteenfold drop in field and velocity error for sixteenfold refinement. | One axis and finite time for the direct microscopic simulation. |
| Can a localized signal persist? | [R1101](../round1101/memory/report.md) recovered both signs on all 101 late samples of the full 125-component field. About 82% of initial energy remained inside radius 100. | Radial smooth-field simulations, preset measurement radius and minimum signal. |
| What about two independent bits? | [Second test](../round1101/faithful/report.md) recovered all four sign choices using a joint readout on the half-step records. | Direct independent sign readings failed. The joint rule was devised after two coarse examples. |
| Can the same signal move and keep time? | [R1103](../round1103/moving/report.md) measured retention and chirality at .2 and .3 of limiting speed. [R1106](age/report.md) showed that energy adjustment improved the transfer to .3. | Smooth axisymmetric dynamics, a five-component invariant sector and specified trajectory. The amplitude adjustment uses speed. |
| Does a clock need timestamps? | [R1100](../round1100/order/report.md) reads ordered vectors after acquisition. It tolerates bounded omissions on 12 original-model histories. | Regular upstream sampling, tracking, orientation and calibration remain necessary here. |
| Can fixed bonds produce equal speeds and a background response? | [R1104](../round1104/response/report.md) derives a trace obstruction for general internal matrices. | Periodic fixed diagonal bonds with spectral separation and common inertia. |
| Does a variable cone fix gravity? | [R1105](../round1105/dynamic/report.md) shows that changing the scalar speed obstructs a common minimally coupled probe law for the scalar's own perturbations on arbitrary backgrounds. | Local single-scalar radial action. Angular matter can be made metric by extra choices. |

The strongest caution is the difference of scales. The convergence experiment does not directly evolve a microscopic clock for thousands of time units. The successful speed, moving memory and clock comparisons cannot be combined into an empirical claim about the microscopic model at arbitrary resolution. No result yet explains why nature would choose one graph, where the bond assignment comes from or why arbitrary internal clocks would agree.

![Energy retention and timing](age/age.png)

## Follow-up on preparation and the environment

[Changing the launch](../round1107/strain/report.md) while keeping approximately the same energy affected timing. A [tracked receiver](../round1108/path/report.md) identified a separate aperture error. In a [larger domain](../round1109/isolation/report.md) the worst long-interval timing error at .2 was 1,410 ppm unchanged, 243 ppm after reducing amplitude and 13.53 ppm after axial contraction. The last preparation uses the target speed law explicitly. The independently calculated scalar response to distant boundaries predicted all three maxima within 11 ppm. Geometry mattered even for a resting clock.

[One table](../round1113/shared/report.md) can fit eight earlier rest and adjusted histories within 343.001 ppm. All five frozen tables missed 500 ppm on the new resting record. Correcting just the earlier primary rest reference for the predicted boundary disturbance reduced the maximum discrepancy with the isolated reference to 41.1 ppm on all four records. Weighting by the [total local scalar](../round1110/scalar/report.md) worsened the isolated moving result. A [frequency analysis](../round1112/local/report.md) found a fast contribution from the resting reference itself.

An [independent external pulse](../round1118/pulse/report.md) changed the rates of three clock widths to within 1% of the predicted peak response over long intervals. Refinement preserved different final offsets. This is evidence for an approximate common response in a restricted family. The [theory audit](../round1111/audit/report.md) specifies exceptions to both obstruction results above.

## Higher speed and independent clocks

At .3 the [isolated results](../round1114/transfer/report.md) gave worst interval errors of 3,085.65 ppm unchanged, 573.53 after adjusting amplitude and 29.44 after shortening the axial width. A prediction based on the measured smaller boxes and an independent scalar model correctly anticipated that the amplitude adjustment would miss 500 ppm.

The [initial-data analysis](../round1115/cauchy/report.md) established why axial contraction differs from transforming the entire evolving rest history. Directly preparing the transformed history (`../round1117/tilt/latest.log`) reduced the worst errors to 7.15 and 16.51 ppm at .2 and .3. This is a test of numerical agreement with a supplied Lorentz transformation. It leaves open the physical origin of the preparation and common speed.

The [second internal harmonic](../round1119/species/report.md) showed a roughly 14 ppm rate difference from the first on some intervals despite a similar total response to an external pulse. [Three widths](../round1120/plateau/report.md) continued to differ after the incident field settled. In [uniform backgrounds](../round1122/scale/report.md) the continuum scaling symmetry gives exact agreement if the clock, detector and field are scaled together. Increasing the background alone leaves much larger discrepancies. A universal clock law would require explaining which changes occur dynamically.

## Which clock differences survive closer checks?

Halving the time step (`../round1116/timestep/results.log`) at .2 changed the largest axial timing error from +13.53 to −9.45 ppm. The worst interval changed too. Extrapolating the full phase histories gives a 10.38 ppm maximum, even though the extrapolated mean rate mismatch over equal ages is .018 ppm. This is one check of temporal accuracy.

On an [external scalar plateau](../round1121/plateau/report.md), the two same-width carriers differed by 46.94 ppm on the slower transition. Matching their initial widths in carrier units reduced that to 4.49 ppm. [Scaling the entire experiment](../round1127/similarity/report.md) reduced it to 2.30 ppm, with separate physical pulses and detectors. In these scaled coordinates the operators have identical linear dynamics on the carrier and uniform modes. Interpolating between them changes only the other Fourier pair. The residual increased monotonically across five tested graph settings. This identifies an internal nonlinear source of disagreement, even when the selected linear modes match.

A separate [counter rotation test](../round1085/rotation/report.md) changed microscopic clock residuals at fixed spatial stiffness. The two readouts failed different tolerances. The original arithmetic implementation and the smooth five-field model have separate limitations.

## Which tests distinguish agreement from averaging?

[Two moving carriers](../round1133/pair/report.md) at .3 with the same physical width differed by 402.92 ppm on a long interval and just 4.74 ppm over the entire span. Matching their widths in units of the carrier wavelength reduced the largest discrepancy to 26.56 ppm. Changing only the first carrier's Gaussian shape gave a comparable 25.23 ppm. The higher frequency alone cannot account for every difference. This [figure](../round1133/pair/windows.png) shows why both the interval test and the average matter.

At .5, the worst long-interval deviations were 7,734 ppm unchanged, 1,831 ppm after reducing amplitude and 35.58 ppm after shortening the moving profile along the direction of travel. The imposed contraction and rest calibration are important assumptions. A [weak-field test](../round1129/strength/report.md) separately showed that the graph-dependent scalar response persists in the first variation around a localized clock. Its two principal frequency branches were compared in rescaled environments, so the claim concerns response coefficients.

In the earlier microscopic simulations, [spatial refinements](../round1089/spacing/report.md) preserved the mixed profile's second-half excess over the prescribed incident-field bound. [Doubling the excursion](../round1082/stretch/report.md) produced positive full excesses in M and P as forecast at the first time step. The finer-step M check is still needed.

## Half-speed comparison and the weak-wave limit

[Direct half-speed comparison](../round1133/pair/report.md) gave 851.86 ppm worst disagreement between clocks at equal physical width, but only 58.58 ppm after matching mW. The first pair exceeded 500 ppm on 60,339 of 11,744,281 overlapping intervals. An independent exact-site check (`../round1140/wide/results.log`) and detector sensitivity tests address how much of this discrepancy can come from the receiver. These are finite-grid results and the change in width also changes energy.

[Weak-wave theory](../round1144/frequency/report.md) predicts the phase difference arising from the second harmonic with less than 3% error on six new measurements at one sixteenth of the standard amplitude. This required propagating the induced perturbation through the spreading wave. The same estimate understates the full-amplitude late phase shift by a factor of 135. The calculation explains a weak-field mechanism and leaves the dynamics of a strongly concentrated clock open.

## New checks on the mechanism

[Dynamic harmonic calculation](../round1145/feedback/report.md) predicted how the scalar response changes between two scaled graphs at two previously untested widths and transition duration 400. The predicted signed peaks were −.668 and +12.314 ppm. The full nonlinear results were −.668 and +12.342. Maximum interval errors were .004 and .407 ppm. The calculation keeps an evolving mean, principal harmonic and second harmonic. Its truncated interactions admit a continuous internal rotation. The full model has discrete rotations.

[Charge tests](../round1151/charge/report.md) show that the associated rotation charge is approximately conserved in the full model for these prepared trajectories. The maximum total change was .057% through 8000. During early weak excitation its fractional variation fell by a factor approaching eight each time the initial amplitude was halved, as predicted by the first symmetry-breaking terms. This is a finite-time example of approximate continuous symmetry with an identifiable limit.

[Refining the time step](../round1133/pair/report.md) preserved the half-speed contrast. At equal width the two clocks differ by up to 789.89 ppm, compared with 70.08 ppm after matching mW. [Calibration analysis](../round1146/common/shared.md) separates that failure of direct rest prediction from the possibility of fitting all three known speeds within 500 ppm. Temporal refinement of an explicitly transformed clock at .3 gives a [1.01 ppm maximum](../round1135/confirm/report.md). The supplied Lorentz transformation defines the control.

## Why different weak waves conserve charge to different accuracy

[R1153](../round1153/mixed/report.md) established preparation dependence. [R1154](../round1154/dressed/report.md) removed much of the fast mixed oscillation using a calculated reversible correction, but the twofold long-duration target failed on one of four tests. [R1157](../round1157/odd/report.md) and [R1160](../round1160/cycles/report.md) found the single-mode fractional power N−2 for odd cycles and a first power with the highest mode independently excited. [R1163](../round1163/launch/report.md) extended to 35 choices up to 19 sites, matching every predicted exponent within .0025. The experiment varies amplitude at fixed time. It measures internal rotation in continuous classical fields on discrete sites.

[Spatial refinement](../round1133/pair/report.md) gave a half-speed matched-width-in-mass-units pair gap of 81.90 ppm. [R1146 at intermediate resolution](../round1146/common/spatial-results.md) found a contradiction for the wider clock. One moving phase interval strictly contains one rest interval despite having a shorter proper duration. Any monotone phase calibration common to these data incurs at least 625.59 ppm. At spacing one a fitted table was feasible at 371 ppm. The continuum result is open.

## Following the same trajectory

[R1166](../round1166/shared/report.md) found that the peak difference between calibrated width-70 clocks at half speed was 1494 ppm on the straight path and 460 ppm on the average of two delayed trajectories at h=.5. [R1169](../round1169/observer/report.md) uses a single controller to choose a position with the same earlier aperture for both waves. With four launch phase readings per wave, it gives 482 ppm peak disagreement and 492 ppm maximum individual error. Lowering the inferred launch speed by .0002 makes the latter 507 ppm. This is evidence for a conditional measurement procedure, with pronounced sensitivity to how position is defined.
