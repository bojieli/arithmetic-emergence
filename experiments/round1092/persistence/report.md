# R1092 • Timing and energy retention are separable

**A timing pass and retention of localized energy separate in both directions.** The diluted W packet retained 7.0% at rest and 10.4% in motion at time 900 and passed at +337 ppm. The strengthened P trajectory retained 96.1% but exceeded the slope tolerance at +734 ppm. Judging the latter by accumulating age and comparing endpoint advances instead gives +89 ppm. The result concerns the chosen timing rule and 900 units of observation.

![W packets with independent energy and phase tests](comparison.svg)

The figure uses the weak mixed profile, W. Only the red trajectory loses most of the energy within the moving radius-36 region. It still passes the ±500 ppm threshold in all seven timing windows. A separate [free massive wave calculation](free.md) reproduces the W timing pass with no binding mechanism. The model supplies the same propagation speed to all fields and the same localized data before launch modifications. The actual launch of the red trajectory scales the displacement from vacuum and momentum by one tenth. Its initial energy is smaller than that of the native profile.

## Paired outcomes on the primary grid

Among twelve nonboosted pairs, **nine localized, nine passed timing and eight did both**. Repeating the retention measurement at radii 24 and 60 leaves every classification unchanged. All three analytically boosted controls passed both criteria. At 100 ppm, four of the twelve nonboosted pairs pass, all localized. Requiring 500 ppm on each of seven consecutive 100-unit windows leaves only WA, WC and WE. None of the twelve passes all seven windows at 100 ppm. All three boosts do. The subwindow check was designed after examining the base A records, before inspecting B–E.

Profiles P, M and W name pure, mixed and weak mixed. A is an uncontracted kick, B a boost, C a diluted kick, D a kick with nonzero counter harmonics enhanced by 15%, and E a kick with the initial spatially varying scalar mean over all labels removed. The table pairs each moving profile with its own rest preparation. Early and late are lab windows 200–500 and 600–900. The age endpoint column uses the supplementary accumulated-age comparison. All timing columns are in ppm. Primary spacings h=1.25, dt=.05.

|Pair|Min E36|Slope ppm|Early|Late|Age endpoint|Usable|Timing pass|
|---|---:|---:|---:|---:|---:|---|---|
|MA|98.8%|-132.6|-458.2|+254.3|-84.3|yes|yes|
|PA|98.7%|-213.0|-547.5|+350.7|-153.3|yes|yes|
|WA|100.0%|-66.8|+71.0|-191.8|-67.5|yes|yes|
|MB|100.0%|-23.0|-27.9|-19.1|-15.6|yes|yes|
|PB|100.0%|-46.2|-56.8|-31.5|+87.2|yes|yes|
|WB|100.0%|-10.0|-7.8|-11.7|-9.4|yes|yes|
|MC|2.1%|+360.7|+557.3|+208.9|-96.1|no|no|
|PC|2.3%|+340.7|+552.0|+161.3|-110.5|no|no|
|WC|7.0%|+337.0|+419.2|+260.2|+17.9|yes|yes|
|MD|97.4%|+454.6|-663.9|-682.2|+257.8|yes|yes|
|PD|96.1%|+733.7|-1564.6|+18.7|+89.4|yes|no|
|WD|105.9%|-47.4|+673.0|-643.8|+91.3|yes|yes|
|ME|93.2%|-73.4|-482.6|+465.5|+220.9|yes|yes|
|PE|93.0%|-246.8|-511.7|+353.2|+74.2|yes|yes|
|WE|96.9%|-87.0|+47.1|-214.9|-161.0|yes|yes|

The table rounds percentages. Actual B minima lie between 99.959% and 99.973%. B and A rest records agree identically. Both diluted strong profiles have minimum relative amplitude below .05, so their near-350 ppm slope residuals fail the usability requirement. No failures were discarded. These tests use a selected finite panel with no probability distribution over physical models.

## Detector dependence

The slope residual is one million times ωmoving/ωrest − √(1−v²), with v fitted on the moving peak. Phase, position and rest rate are each fit in lab time from 200 through 900. A supplementary estimate compares the actual phase to rest phase interpolated at accumulated proper time τ instead. The sensitivity calculation (`dynamics.txt`) separates two changes. First, the rest clock can have a time-dependent internal frequency, so replacing √(1−v²) φrest(t) by φrest(t√(1−v²)) changes the slope residual. Second, comparing only endpoint differences gives different weight to interior phase errors. P with enhanced harmonics shifts from +734 to +435 ppm under the first change and to +438 ppm after including variable speed. Taking the endpoint metric instead of the slope then gives +89 ppm. The method-dependent failure does not imply a violation of relativistic kinematics.

For enhanced M the aggregate slope passes at +455 ppm but the early and late windows both fail, at −664 and −682 ppm. Enhanced W passes at −47 ppm despite early +673 and late −644 ppm. The least-squares slope of a long, nonstationary run need not lie between the fitted slopes of its two end windows.

The independently located energy-center phase estimate gives +344 ppm for WC and +734 ppm for PD, confirming the contrast at the aggregate level. Replacing the speed estimate alone but continuing to sample the phase at a different trajectory can be misleading. In WC that hybrid statistic gives +1447 ppm. The same trajectory must supply both speed and phase for a consistent comparison.

## Setup

See the [frozen protocol](protocol.md) and [scoring rules](scoring.md). P is the uniform-in-y carrier, M the mixed carrier at the same frequency .39459, and W the weak mixed carrier at .407. Each of the five case labels means one matched stationary and moving pair. All runs use the original 125-field modulo-five force on a homogeneous axisymmetric 3D domain. The positive B control includes a prescribed analytic transformation and therefore cannot independently establish a transformation law. All other moving cases use an initially uncontracted, constant-radius carrier phase gradient, producing speeds near .44.

Measure energy from all 125 fields in a sphere whose center maximizes the enclosed energy at each sample. This tracks localization without using the complex phase. Measure the clock by parabolic interpolation of the axial carrier maximum, interpolating its complex 25-vector and summing successive overlap phases. The [energy implementation](validate.py) agrees with an independent CPU calculation to below 8×10⁻¹⁹ on random data. The R503 evolution kernel is unchanged. A separate [clock tracking check](secondary.md) repeats phase tracking at positions fitted independently from the energy center. Correlated samples and alternative diagnostics do not increase the number of independent preparations.

E36 denotes energy in the radius-36 region relative to launch, using the lesser of the rest and moving minima over 200–900. Redistribution from outside can raise this ratio above one. Fixed-aperture loss does not necessarily measure emission to infinity. A pass requires E36≥.8. Clock usability requires that the measured amplitude stay above .05 of its starting value on both trajectories and that successive normalized overlaps exceed .9. A timing pass requires usable and |residual|≤500 ppm. [Replay](reproduce.md) · All completed pairs (`pairs.csv`) · Detector sensitivities (`secondary.csv`).

## Can these clocks be read from nearby sensors?

The [delayed sensor test](network.md) reconstructs trajectories with seven local sites per read. After a controller repair, all fifteen base classifications agree with the full-axis reference on the same shortened 200–880 interval. WC still passes and PD fails. In a separate [path consistency test](detector.md), directly sampling the moving boost profile P at the position used for the age estimate reduced the largest 100-unit endpoint error from 871 to 86 ppm. Stronger discrepancies in PD and other excited preparations survive.

## What the energy aperture misses

The [volume checks](volume-results.md) show why a retention figure above one need not mean the object gained energy. In moving WD the core's 15.48% rise in E36 at 900 is accompanied by a decrease of 14.63% of initial E36 in the surrounding shell. For WC both the core and the shell lose energy. Comparing to a stationary packet at matched age and accounting for aperture contraction substantially reduces the fractional-retention discrepancy of all three dispersing C packets. This behavior also arises in spreading matter.

## Detector noise

At fixed sensor noise standard deviation 10⁻⁵, the dispersing WC clock still passed in all 32 paired reads. Only one draw kept the detector within four units of the true peak in both launches. At 10⁻⁴ all 32 lost usability, while the unscaled WA clock passed every draw. A separate [curvature test](network.md) using the same seven sensors identified all fifteen base retention classes without timing or total-energy information. It was designed after these classes were known. Neither result gives a probability over physical preparations.

## Limits of finite observation

The [exact ambiguity](limits.md) gives two finite-energy axisymmetric continuum fields with identical axial displacements and velocities at all integer samples in the observed region. One standing field retains its initial aperture energy at those frames, while a packet rapidly loses it. Both are silent on this readout and use frequencies outside the numerical grid's band. This limits extensions of the finite detector result to unrestricted fields.

## Completed grid controls

All [30 pairs](grid.md) passed the numerical checks (`verified.txt`). Across the 15 refinements, the largest changes were 19.54 ppm in timing and 0.0114 percentage points in retention. Every classification was preserved at both 100 and 500 ppm. Only one refinement of each spacing was tested, so the data do not establish a convergence order.

The [D check](refinement.md) was registered after seeing the base grid. All predictions held. At h=1 and at Δt=.025 respectively, PD retained 96.13% in both tests with timing residuals +753 and +722 ppm. MD passed at +466 and +449 ppm. WD passed at −41 and −53 ppm. Both MD and WD exceeded 500 ppm in magnitude in both the early and late windows on each refined grid.

When the rest phase is evaluated at accumulated proper time, the slope residuals (`dynamics.txt`) become +457 and +428 ppm for PD, +349 and +332 for MD, and +50 and +38 for WD. The corresponding endpoint residuals are +92 and +85, +266 and +252, and +97 and +85 ppm. This confirms that PD’s timing failure depends on comparing phases over a shared lab interval during internal evolution.
