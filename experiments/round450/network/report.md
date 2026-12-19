# R450 — How far can one network calibration travel?

**Partial success.** A metric calibrated from a massless link and one prepared rotating profile predicts other prepared boosts to 1.84×10⁻⁵ or better on the coarsest mesh, yet it misses a higher-frequency link at the same spacing. A separate original-rule test shows that allowing each species its own effective speed does little to repair excitation errors. This is a hybrid retrospective test using new spectral signal propagation and archived clock runs. It does not simulate a self-contained observer civilization.

## Signal and clock predictions

The massless signal is the shared smooth-limit vacuum mode, propagated with the spatial symbol of R411 ax3.cu and continuous time. For a plane front with normal n the squared frequency is the sum over axes of 4 sin²(k nᵢ h/2) [1 + sin²(k nᵢ h/2)/3] / h². We integrate complex Gaussian amplitudes and locate the packet intensity maximum on each receiver worldline. The measured delay is a group delay, not a causal front. This uses no microscopic counter hopping. The wave simulation and clock archive are independent, with the same nominal units and order of spatial differences. The clocks use an axisymmetric solver and a finite time step dt=.05.

From a k=.25 axial echo at known length 300 we obtain c_link. For the joint prediction, average c_link⁻² and (1−rate²)/v² from b=1 v≈.3 with equal weight. R411 **rev** provides raw phase and centroid slopes on [100,228], divided by the rest frequency in the file header for phase. The earliest-ending trace sets 228. Test b=1 at .5 and b=1.2 at .3 and .5. We compare measured rates to sqrt(1−v²/c²). The b values index two charges of the same family. Published summaries have been seen, so the splits test transfer without refitting rather than prospective discovery.

| h | c_link | joint c | worst fractional clock error, joint | worst, link only | k=.50 axial range error, link only | k=.50 echo frequency error, link only |
|---|---|---|---|---|---|---|
| 1 | .99988824 | .99993053 | 1.83e−5 | 2.02e−5 | +.001590 | −.001048 |
| .5 | .99999297 | .99999560 | 1.16e−6 | 1.26e−6 | +.0001017 | −.0000670 |
| .25 | .99999956 | .99999970 | 6.69e−8 | 6.61e−8 | +.00000639 | −.00000422 |

The joint residual decreases by factors 15.8 and 17.3. Starting at zero gives maxima 9.52e−6, 6.01e−7 and 3.29e−8. Absolute time misses by about 13.4% at .5. Calibrating each profile separately at .3 improves the .5 maximum to 7.99e−6, 4.99e−7 and 3.34e−8. The extra calibration has a vanishing absolute advantage. At h=1 the joint prediction for b=1.2 v≈.5 differs by −0.000783 rad over 128 time units (measured magnitude of accumulated phase minus prediction). This is an inertial segment, without a simulated reunion or turn.

The trained signal speed misses both high-frequency axial range and two-way frequency at the R383 cutoff .001 for h=1. At h=.5 both pass. At h=1 rotating the k=.50 path from axis to body diagonal reduces the range error to +.0000810. The k=.25 body diagonal error is −.0000993. The moving relay retransmits a fresh packet at the received peak and recedes at .3. Its ratio is measured from the spacing of two echoes of launches 200 units apart, compared to (c_link−.3)/(c_link+.3). This measures repetition rate, not carrier reflection. All listed delays and echo ratios agree within 1e−8 time and 1e−10 ratio under quadrature doubling.

The stationary 300–400–500 triangle, rotated by 0 or .53 radians with arbitrary constant clock offsets, has a synchronization sum below 3e−14. Reciprocity makes this a consistency check even with anisotropic delays. A separate continuum equilateral triangle of circumradius 200 and angular speed ±.0001 gives circuit differences ±20.7763, versus ±20.7846 from leading 4ΩA in c=1 units. Stationary closure therefore does not require rotating closure. Only the former used lattice signals.

## A different outcome on actual counter species

R408 **orig**, distinct from R411, used freely evolving launched clocks. We use all 96 valid matched late-half rows in all_scores.csv across the available preparations, resolutions and boxes. The median (1−rate²)/v² on 27 species-one amplitude-one training rows is .983094. Test the other 69 rows with this coefficient frozen. A nominal coefficient of 1 is also available. These are archived score rows, not independent random trials.

| species, amplitude | count | median absolute fractional error | failures above .001 | failures using nominal 1 |
|---|---|---|---|---|
| 1, 1.2 | 20 | .000924 | 9 | 19 |
| 2, 1 | 25 | .000286 | 7 | 4 |
| 2, 1.2 | 24 | .000504 | 8 | 11 |

Giving species two its own coefficient from amplitude one produces 9 failures at amplitude 1.2 instead of 8. Moving the start to 315 and recalibrating once gives 24 failures out of 24 there under either model. The training coefficient itself moves to .965521. Preparation and observation time strongly affect transfer. These data cannot distinguish fundamental species-dependent time from internal excitation by that fit, and R408's controls favor excitation. The two round archives differ in preparation, rule and spatial setup, so their contrast cannot isolate a causal effect of the projector.

## Limits and replay

Lengths, synchronization algorithm, the common kinetic term and Lorentz functional form were supplied. The recovered quantity was the speed parameter and the test was the transfer of that calibration. Clock velocities use coordinates, not internal radar measurements. A decisive extension would integrate timestamp exchanges and continuous clock phase through two different accelerated paths with a physical reunion. The present protocol establishes how much error can come from the finite bandwidth of the measuring signal itself.

From this directory run `../../round417/relational/.venv/bin/python network.py` and `../../round417/relational/.venv/bin/python external.py`. Results are in clocks.csv, signals.csv, results.txt and external.txt. The former script imports R411's raw slope reader and reads twelve local traces. No GPU jobs.

## Radar follow-up

We replaced coordinate velocity with synthetic two-way radar on the same R411 profiles. The moving transponder follows the archived centroid z(t) displaced by 300 from an axial emitter. Each relay event carries its clock phase. For each independent pulse solve for the emission time making the moving receiver intensity peak at that event, then propagate a new return to the stationary emitter. Set T=(receive+send)/2, X=c_link(receive−send)/2. Infer velocity and phase rate by regression on T. This retains the calibrated k=.25 speed without joint fitting.

| h | max fractional dilation residual at k=.25 | max at k=.50 |
|---|---|---|
| 1 | 2.0204e−5 | 5.5084e−4 |
| .5 | 1.2561e−6 | 3.5149e−5 |
| .25 | 6.6103e−8 | 2.1972e−6 |

At h=1, b=1, nominal .5, the k=.50 radar reports .50072432 instead of the coordinate .49992969. Changing only the measuring wave therefore increases the worst observed clock discrepancy 27-fold. Both carriers still pass .001 for dilation. The trained carrier recovers the axial velocity within 3e−10 in this example, as expected from reciprocal weakly dispersive packets. All four profiles enter the max. Incoming events are scheduled by inverse propagation with access to the trajectory, and independent shots avoid interference. This does not implement a causal hardware trigger. Run `../../round417/relational/.venv/bin/python radar.py` for radar.csv and radar.txt (redirect stdout).
