# Stronger senders move the local clock signal into the focused interval

At the original sixfold sender amplitude of 1.5, the local receiver decoded all five products in the a = 2 row. Only one reading occurred while the receiver held at least half of both the clock charge and the projected clock intensity. **Doubling the sender amplitude again to 3.0 moved all five readings into the required interval.** The gain, clock launch, detector and timing rule were unchanged.

This measures a very small modulation of the local clock intensity. The product decision also uses the phases of the two input waves. A clock alone has not demonstrated multiplication or memory after those waves leave.

## A fixed local receiver

We use the [R140 charge-flow path](../../round140/localpath/report.md) with the [smoothed launch](../../round140/imprint/smooth.md). On the d = 8 lattice the spatial and temporal step is .025. The incoming waves begin 30 units to either side. Their transverse labels are a and b. A second-counter-harmonic clock with axial wave number .10 and radius 18 is launched with a quadratic phase to focus near the meeting. We apply 24 passes of a five-point moving average to the initial clock and momentum while their support is isolated from the senders. The stationary reference has the same smoothing, no senders, zero clock wave number and the matching rest chirp.

The charge-flow receiver begins at the specified clock emission point. At each microscopic tick, its velocity is a weighted local sum of clock charge currents times link displacements, divided by the weighted local charge. All field data needed for this velocity are within four axial units of the nearest receiver site. We monitor the global peak and enclosed fractions separately. They never enter the velocity or label rule. The same velocity estimates, current conservation audit and second-harmonic phase projection were used in both amplitude tests.

Every .1 units of time the receiver computes three windowed measurements with radii 1, 2 and 4. The weights are cos¹⁶(π x / (2 radius)). Let A and B be the first-counter-harmonic projections at axial residues zero and one, respectively. Let R be the complex projection onto the known clock mode. I is the residue-one Fourier component of |R|² and T its weighted sum without the Fourier factor. The clock contrast is |I|/T. For each window we use

    phase = arg[(I A conjugate(B))²]
    label = 3 round(5 phase / (2π)) modulo 5.

We require contrast above 10⁻¹², T times the spatial step at least 10⁻⁶ and the smaller input projection times .005/d above 10⁻⁶. The first three consecutive samples with all three windows returning the same nonblank label finish the reading. We separately apply the previous neutral-field detector with its original thresholds. Under these conventions a missing operand is −1. Zero is a valid residue.

We unwrap the clock angle and invert the strictly increasing stationary angle curve by linear interpolation. For comparison we sum .1 √(1 − v²/c²) using the .1 path displacements and the R139 neutral speed. The timing score is the maximum absolute difference accumulated since launch divided by the predicted elapsed time at detection. We retain the 1% age, subluminal speed, monotonic phase, correct label, silence and 50% charge and intensity criteria. The last two fractions apply at the first three-sample reading. The cutoff concerns a relative intensity Fourier component and can be extremely sensitive to small numerical or measurement errors.

## The original row and the held change

At sender amplitude 1.5, b = 0 returned zero at 28.1. The b = 1,4 readings at 29.8 enclosed 50.100% of the clock charge and 49.928% of its intensity. For b = 2,3 at 30.1 the corresponding fractions were 49.595% and 49.325%. The receiver amplitude at those events exceeded 99.74% of the instantaneous peak. A near-peak location can still enclose too little of a spreading packet.

The change to 3.0 was selected after observing these failures. The first triples then occurred at 28.0, 28.1 and 29.4 for the same three groups. Peak simultaneous contrast over t = 26 through 30 rose by roughly fourfold, as expected for a leading bilinear response to doubling both inputs. Even the late pair now enclosed 50.768% of charge and 50.707% of intensity. The elapsed-time score was at most .106% in each row. At both amplitudes all five primary labels were correct, no unanimous wrong label occurred and nine controls stayed silent. Those controls comprised the three moving omissions, stationary calibration and five uncoupled pairs.

## Generalization and sensitivity

The remaining 20 active pairs and eight omitted-input cases were reserved for the 3.0 test. The complete suite includes the same five zero-coupling pairs from the a = 2 row and the stationary reference.

The numerical conservation check compares the change of tapered local charge during each momentum kick with the independently summed bond flux. Relative discrepancies for active runs stayed below 3.7 × 10⁻¹⁴. Global clock charge drift stayed below 7 × 10⁻¹⁵. The largest monitored physical deviation was 0.377 or less, within the affine limit of one. The microscopic velocity ranged from .1780c to .2374c, and the smallest clock rotation in a .1 interval was above .052 radians. The local amplitude stayed above 99.46% of the maximum during the run. These diagnostics do not establish phase stability under quantization or experimental noise.

The post hoc contrast and sampling tests keep the field records fixed. The normalized contrast of the weakest window in a triggering triple can be only about 1.7% above the nominal floor. The smallest angular distance from a classification boundary across these triples is over .42 radians. Individual triples can change when the threshold changes, so a single favorable angle does not establish a robust detection time.

All 25 active cases met every primary criterion with sender amplitude 3.0. All 17 controls stayed silent. There were no unanimous wrong readings. Both detectors gave the same product when the intensity detector first completed its triple. The longest uninterrupted correct run per product ranged from 12 through 22 samples. The first intensity triggers were between 28.0 and 29.4, with worst age error 0.10531%, at least 50.768% charge and 50.706% intensity retained. These are deterministic results for the specified input grid.

* Using 0.9, 1.1 or 2 times the original contrast threshold retained all 25 correct first triples and both enclosure conditions. At 10⁻¹⁰, only five products triggered by time 34 and none met enclosure.
* Sampling the detector every .2 units instead of .1 gave all 25 correct labels. Only 15 arrived while both enclosure fractions exceeded half, for either sampling offset. Slower sampling extends the required three-sample interval. The path integration still used every microscopic tick.

A detected modulation therefore carries a usable relative label under this measurement rule. Its absolute scale is extremely small, and the enclosure verdict depends on the readout cadence. No independent detector noise was injected in these tests.

## Reproduction

Use `sh replay.sh` for the simulations and `sh replay.sh --score` for the saved-record audit with Python 3 and a C++17 compiler. Source generation and scoring are checked against the saved results. The [initial protocol](protocol.md), [amplitude change](double.md) and [sensitivity plan](sensitivity.md) describe the sequence. The baseline scores (`summary.json`), expanded scores (`doublesummary.json`) and sensitivity results (`sensitivity.json`) include individual misses. The [runner](run.py) substitutes 3.0 for both sender amplitudes when called with double or holdout. The [local current calculation](flow.inc) is unchanged from R140.
