# R525. Predicting ticks after a diffuse cloud concentrates

**An unpinned orig cloud can become a useful short-term oscillator. A rate calibrated on one cloud usually transfers poorly to another.** The registered test asks for actual ticks after training. A narrow spectral peak alone would give a misleading answer. The slow width motion also matters. Read [protocol.md](protocol.md) for the sequence of tests.

## Formation and clock

I reran the R490 diffuse cloud without an initial neutral tail or scalar pin. This has spherical symmetry in three continuum dimensions and a w-independent internal slice with all 125 x,y,z fields evolving. It can exchange energy among the five y components. The initial field is a W=100 Gaussian in the lowest k_z=2 cosine mode with velocity in the sine mode scaled by η times vacuum mass .41562694. Each launch has initial energy 18.24275 before the 10⁻⁶ perturbation. The standard perturbation is counter-neutral with a y cosine and the same envelope and x weights. Seed 0 puts the disturbance in the original cosine channel. This is a prepared internal mode in a diffuse cloud. The random launches below relax that preparation.

For the standing cloud (η=0), 8.1% of energy lies within 50 initially, 25% by t=1000 and at least 49% (rounded) over t=10000 to 50000. The RMS radius measured inside 100 falls from 72.8 to a mean 34.2 in that later interval. Energy uses the fourth-order radial derivative and trapezoidal quadrature through the two apertures. This avoids Simpson at an odd endpoint for h=2, r=50. The clock reads the k_z=2 cosine at fixed r=10, x=y=0. It tracks decreasing zero crossings by linear interpolation with sample stride 2, about 7.8 samples per cycle. Internally this reads five counter values. The readout is spatially local.

Assign a phase 2πi to event i and fit an affine line against crossing time in the training interval. Compare predicted phase to all held-out events without wrapping, slope to the independent fitted slope and amplitudes to the training median. Require worst error below 1 radian, relative rate error below .001, every complete tick interval within 20% of the training median, endpoints covered to within 1.2 median periods and every complete cycle above .2 of median peak-to-peak amplitude. Extrema use quadratic interpolation. Require E50/E₀ ≥ .25 throughout the forecast. The detection floor here is relative to initial total energy for localization, and to the same channel's training amplitude for ticks. There is no noise or absolute amplitude threshold.

## Timing

Short fits train for 2000 then predict the next 2000, about 129 future cycles. Repeat ten times over 10000…50000 without overlap. Long fits train over 10000…20000, forecast 20000…30000 and separately extend through 50000. A second independent fit trains over 30000…40000 and forecasts 40000…50000. Errors are maximum absolute radians. Transfer imposes the **corresponding** standing W100 slope on every 2000-unit target calibration, refitting the target time origin. Each table entry counts windows on a deterministic trajectory. The trajectories and windows are not independent statistical replicates.

In the tables t25 is the first E50 crossing of 25%, emin the minimum E50/E₀ after t=10000, self and swap are short passes out of ten for own rate and transferred rate, one is an additional one-cell detector, and long counts the two independent 10000 passes. The final three columns use the primary detector. The extended test uses a single calibration.

| Launch | t25 | emin | self | one | swap | long | rad 1 | rad 2 | rad extended |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| stand | 1000 | 0.490 | 10 | — | 10 | 0 | 2.52 | 1.07 | 12.11 |
| half | 1000 | 0.488 | 9 | — | 3 | 0 | 1.15 | 1.43 | 3.49 |
| fine | 1000 | 0.488 | 9 | — | 3 | 0 | 1.15 | 1.44 | 3.49 |
| far | 1000 | 0.489 | 10 | — | 9 | 1 | 3.31 | 0.68 | 14.61 |
| seed0 | 1000 | 0.490 | 10 | — | 10 | 0 | 2.52 | 1.07 | 12.10 |
| narrow | 556 | 0.610 | 7 | — | 0 | 0 | 1.73 | 1.33 | 5.21 |
| wide | 1450 | 0.412 | 9 | — | 3 | 1 | 2.26 | 0.88 | 9.07 |
| ell01 | 1000 | 0.495 | 5 | — | 4 | 0 | 9.35 | 21.41 | 59.77 |
| ell05 | 1004 | 0.465 | 8 | — | 2 | 0 | 1.03 | 4.00 | 4.23 |
| rot | 1006 | 0.421 | 7 | — | 0 | 1 | 1.04 | 0.64 | 1.04 |
| rot0 | 1006 | 0.421 | 7 | — | 0 | 1 | 1.04 | 0.75 | 1.04 |
| ref0 | 1000 | 0.490 | 10 | 10 | 10 | 0 | 2.52 | 1.07 | 12.10 |

A dash marks an unrecorded readout. The default uses h=2, dt=.2, a cubic absorber from 600 to 1200 of peak .08. Half uses dt=.1, fine h=1 dt=.1, far a wider absorber from 1200 to 2600 of peak .01. Seed0 and rot0 switch the disturbance on standing and circular respectively. Narrow and wide use W=80 and 120. Ell01 and ell05 start at η=.1 and .5. Rot starts circular. Ref0 reconstructs seed0 via the arbitrary-vector initializer, with an extra readout of x=y=z=0 minus the cell average. Long numerical horizons are sensitive to the mesh. Several higher harmonics cannot propagate on the coarse mesh, as quantified by R490. No continuum saturation time follows.

* The standing fit averages angular rate .404786 across short blocks. Its worst short-block relative rate error is .000411, its worst phase error .984 radian. A stricter .1 radian rejects all ten. The earlier R490 archived coherent mean at r=10 has 22/22 short passes through t=98000 and 0/22 at .1 radian. These include times after large transverse growth. The new run repeats the same dynamics to t=50000 with a different detector. This is a readout check on a known trajectory.
* The standing result is sensitive to the start time. With every 500th unit used as a possible window start, 67/73 overlapping 2000 windows pass. At 500, 1000, 4000, 8000 and 10000 per half, the pass counts are 16/79, 25/77, 51/65, 9/49 and 6/41. Short windows can sample part of a radial oscillation, biasing slope. At r=30 only 8/10 original short windows pass, and at 50 just 1/10, using the coherent detector. A clock needs a specified readout.
* Narrow and wide have mean short-calibration angular rates .40322 and .40542 at identical energy. The standing rate misses every narrow short test and seven wide tests even when allowed to adjust the time origin. Changing η to .1 leaves a strong energy concentration while the local k_z=2 cosine almost vanishes intermittently. Its extended minimum cycle amplitude is below 1% of the training median. Large phase residuals in such cases include lost or extra crossings. They cannot be interpreted as changes in a well-defined intrinsic frequency.

## Width versus phase

Fit an affine drift and a single sinusoid to 20-time-unit means of RMS radius inside 100. Search periods 300…2500 by least squares. Extrapolate every coefficient on the raw held-out width. Require four cycles, R²>.5 in both windows, and a period ratio within 2% when fitting the test separately. The circular launch passes both independent 10000 holds with periods 1522→1513 and 1487→1495, yielding forecast R²=.517 and .541. Changing the seed lowers the second to .441 as the y modulation becomes large. At η=.5 only the first passes, with periods 1453→1455 and R²=.703. The standing case fits well separately (R²=.767 then .909), yet the first extrapolation scores −.110. These are large excursions of the formed cloud. R513 uses small perturbations of prepared, differently bound cores.

An exploratory regression predicts local rate from the **observed** mean width over groups of six complete cycles. Train over 10000…20000, test over 20000…30000 without changing slope or intercept. The standing rate increases by .000135 per radius unit in training and achieves R²=.418 on the holdout. Using log local amplitude instead gives .329. The width association reverses in the narrow launch and its extrapolation fails (−.587). Conditioning on the target's measured width cannot replace an actual forecast.

## Random internal directions

Holding the total energy and W=100 fixed, set initial momentum to zero and use a random real vector orthogonal to the cell average, seeds 101…103. Low projects this vector on the 14-dimensional eigenspace at the lowest k_z=2 mass (.415627), including its degeneracy with k_z=0 modes. Random retains the whole mean-zero space. Mix uses three such vectors with radial factors 1, cos(r/W), cos(2r/W) times the Gaussian. This variation tests dependence on the light eigenspace and does not randomize all positions or velocities.

| Launch | t25 | emin | self | one | swap | long | rad 1 | rad 2 | rad extended |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| low101 | 998 | 0.623 | 6 | 7 | 0 | 0 | 1.26 | 320.90 | 316.00 |
| low102 | 998 | 0.618 | 1 | 0 | 0 | 0 | 1464.00 | 2071.00 | 1516.00 |
| low103 | 1002 | 0.544 | 4 | 5 | 4 | 0 | 2.04 | 194.30 | 373.80 |
| random101 | 938 | 0.317 | 0 | 0 | 0 | 0 | 497.50 | 575.20 | 615.00 |
| random102 | 940 | 0.341 | 0 | 0 | 0 | 0 | 233.70 | 101.60 | 981.90 |
| random103 | 936 | 0.279 | 0 | 0 | 0 | 0 | 134.70 | 225.10 | 1789.00 |
| mix101 | 868 | 0.340 | 0 | 0 | 0 | 0 | 97.10 | 706.30 | 613.00 |
| mix102 | 808 | 0.349 | 0 | 0 | 0 | 0 | 214.90 | 71.57 | 673.90 |
| mix103 | 738 | 0.325 | 0 | 0 | 0 | 0 | 274.00 | 1071.00 | 1461.00 |

The three random orientations **within** the low eigenspace pass 11/30 short local forecasts. All three unprojected random clouds remain energy-concentrated but yield 0/30 at the same raw detector and 0/30 using a single field relative to the cell mean. A larger residual here includes additional high-frequency crossings. It has no interpretation as a physical phase of one mode.

### A clock signal hidden in a mixture

An exploratory fixed causal filter applied to the raw local cosine exposes a repeatable signal. It convolves the last 101 samples with a symmetric Hann window times cos(.405 Δt) centered halfway along the 200-long memory. Predictions refer to **filter outputs**, so no delay correction or future samples enter the training. The filter assumes a sampling interval and an approximate band. It does not derive a time standard from arithmetic.

Random101…103 now pass 7, 9 and 7 of ten forecasts. Their median training rates .40908, .40849 and .40991 differ from the filter center. Moving the center to .395 or .415 preserves all three pass counts and changes each median rate by less than .00001 from the reference. Reducing memory to 100 also preserves counts. Randomizing signs independently every 400 units on those same records before filtering, preserving the energy trace, yields 0/300 short passes. This rejects a simple ringing explanation. All six original 10000-unit forecasts still fail. The filtered RMS amplitudes are .201, .376 and .141 times the raw local detector levels. These are measurement ratios, without a calibrated noise floor.

Mix101…103 pass only 5/30 after filtering. Their minimum late E50/E₀ values are .340, .349 and .325. They retain substantial energy while the signal depends strongly on how internal orientation varies with radius. One of the six random or mixed cases, random103, passes the first width holdout (period 1697→1730 and R²=.559). No extended width forecast passes in the full 21-run panel.

### Does the initially excited mass family matter?

The k_z=2 lowest mass .415627 is above another band at .359436. In the complete 125-field slice only the first of these two has rank 14, while the lighter band has rank 10. The **high** control removes the rank 14 eigenspace from each initial random orientation and rescales to the same total energy. The **both** control removes both bands and the constant. It has initial masses ≥.53447, zero initial velocity and no prepared dilaton response. This distinction corrects the original protocol's shorthand for the lowest k_z=2 family. The three controls in each group use the same seeds as random101…103.

Removing the .415627 eigenspace cuts filtered local passes from **23/30 to 1/30**, or 2/30 after removing both light families. All six stay concentrated with minimum late E50/E₀ between .268 and .343. Filtered local RMS falls to .00174–.00292 from .00664–.01880. This comparison changes the initial mode composition at fixed energy. It supports dependence on an initially populated light band.

The coherent detector at r=10 is itself an exact linear vacuum eigenspace projection. For unprojected random launches it gets 17/30 short passes raw and 25/30 filtered. For high and both respectively its initial magnitudes are below 3×10⁻¹⁷, while late RMS values rise to .00128–.00163. The projection would stay zero under linear vacuum evolution because all initial radii and velocities have zero projection and the spatial and damping operators act identically on each field. The nonlinear dynamics therefore populate the missing channel. Its small filtered signal gives only 6/30 and 2/30 short passes in these two groups. The test shows generation of an internal component much more clearly than generation of a predictive clock. Its detailed spectrum and rate are unverified under grid refinement.

## Scope and reproducibility

These spherical clouds stand at rest initially or have coherent internal rotation. They are not drawn from a generic spatially disordered universe. The detector presumes access to time samples and a chosen readout. Nothing here establishes how an observer implements that detector, how a time unit arises from the underlying arithmetic, or why moving observers should see a universal transformation. The [R410 audit](../../round461/formation/report.md) does not include both the unconditional energy and local timing required here. The R477 snapshots (`../../round477/sector3d/results.txt`) begin from prepared compact profiles.

Run `sh local.sh` in this directory with PYTHON set to an interpreter with NumPy and SciPy or let it default to the R408 environment. The retrospective test needs R490 standing's timing.txt.gz and data/neutralLong.npz. The primary data archives hold t, the local cosine, three coherent projections at r=10,30,50, E50, E100, RMS100, D100 and optionally one-cell contrast in that order. D100 is the R490 norm of nearest-y variation. The last two control groups are in test/. The primary replay check matches R490 projections within 1.1×10⁻¹³ and independently reconstructed seed0 within 10⁻⁹ on the local detector.

Run `sh replay.sh` on a Linux CPU with g++, NumPy and SciPy to regenerate. The archived evolution used cloudml3, six CPU workers, original forces and no GPU. The binaries use native vector arithmetic with fast-math. Changes across compilers or hosts can affect late timing. The run.py and clock.cpp sources are sufficient for the main panel. build.py documents their derivation from R490. The two sets of control launches use disorder.py with the explicit modifications in high.py and both.py.

In raw.txt each row begins with launch, channel (0 local, 1–3 coherent by increasing radius, 4 one-cell), test index (0–2 long as listed, 3–12 short in chronological order), training and test angular rates, peak phase error, relative rate error, minimum energy fraction, minimum relative amplitude, largest fractional interval error, and three pass indicators at .1, 1 and 2π. results.txt summarizes these rows and gives width train/test periods, train/forecast/refit R² and pass. horizon.txt and filtered.txt use array column indices 1 and 9. control.txt lists filter memory, center, number of short passes and median fitted rate. highresults.txt gives channel index, initial signal, minimum late energy fraction, raw and filtered RMS values and ratio, median short training rate, complete short passes and number passing phase alone.
