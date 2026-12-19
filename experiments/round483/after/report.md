# R483 — What remains of the original clock after internal saturation?

**A continuous readable carrier survives, while its calibration changes.** The nonlinear 125-component original-rule field maintains locally coherent rotation through the R470 transverse event. Using a pre-event line to forecast later readings gives errors exceeding one full turn. Even recalibration can satisfy a .001 fractional rate test while missing the phase by more than a radian.

## Method

This is a new evolution with the actual R470 test.cpp force, using the R466 native four-harmonic preparation at ω=.394591845. The physical-space field is radial in a sphere with 125 real components, h=1, damping from 200 to 400, dt=.05. Excite the y mode with amplitude 1e−6 relative to the carrier. Controls halve dt or seed amplitude, and zero the seed entirely. The w direction is frozen by symmetry. The diagnostic reads position fields every two units. The check on carrier continuity is independent of the R470 energy result. R483 does not remeasure localization or establish lifetime.

For each x,y index pair, take W=Σ_z r(X−1) exp(4πiz/5) at r=1. Local labels use x=0 at y=0 or 2. The coherent mean averages y before taking the angle. An alternative vector readout accumulates arg(W_old†W_new) from all 25 complex components. The radial vector uses the same procedure after summing r²(X−1) across radii 1–20. A fixed unitary relabeling of the 25 channels preserves the vector increment. A changing internal state can add geometric phase. Thus unbroken continuity of the vector phase alone does not guarantee agreement with a particular local clock or furnish a conserved Noether charge.

Line fits exclude the right endpoint of training. The forecasts carry the intercept and slope forward without adjustment. Amplitude retention is the minimum relative to t=0. A scalar overlap equals one by construction, so only the vector overlap supplies a coherence test.

## Base run

The norm of transverse variation first crosses one at 13724 and reaches 5.91195 at 16040, reproducing R470. The event shifts by 684 upon halving the seed, consistent with its measured exponential rate. Before the event a line fitted to t=3000–9000 gives a reliable prediction for the following 3000 units. Once the internal y amplitudes are large, different channels no longer return the initial rate.

| readout | min amplitude 12000–20000 | max error through 20000 (rad) | min amplitude 20000–35000 | late fractional rate shift | max error through 35000 (rad) | late recalibrated max error (rad) |
|---|---:|---:|---:|---:|---:|---:|
| x0 y0 | .689 | 2.029 | .657 | .001093 | 9.113 | 2.906 |
| x0 y2 | .496 | 1.743 | .350 | .001099 | 8.268 | 2.831 |
| x0 y mean | .470 | 1.888 | .404 | .001095 | 8.627 | 3.102 |
| adaptive vector | .945 | 2.728 | .912 | .001399 | 11.215 | 1.896 |
| radial vector | .987 | 2.802 | .959 | .001414 | 11.362 | 1.846 |

Late rate shift compares t=20000–35000 against the pre-event fit. The final column trains anew on 20000–25000 and scores 25000–35000. The y2 and mean rows fail the half-amplitude screen. No corresponding discontinuity in vector phase was seen. The adaptive overlap remains above .999985 and vector phase steps remain below .793 rad in the late window. For the shifted half-seed run, aligned to first crossing, the corresponding vector error through the first event is 2.727 rad against 2.728 in base. This tests the effect of the seed timing without fitting an arbitrary phase offset.

## Holdout checks and negative result

| adaptive run | first norm >1 | maximum forecast error, t=20000–35000 | fractional slope shift | max after late recalibration | fractional slope shift after late recalibration |
|---|---:|---:|---:|---:|---:|
| base | 13724 | 11.215 | .001399 | 1.896 | .000461 |
| half seed | 14408 | 10.603 | .001351 | 1.704 | .000416 |
| half time step | 13752 | 10.911 | .001371 | 1.662 | .000392 |
| no seed | none | .00511 | .000000572 | .00181 | .000000222 |

In base the adaptive reading first passes an independent t=9000–12000 check at .00153 radians. It fails the one-radian test through the event and even after the second fit. Halving dt reduces the recalibrated error by .234 rad. This is large enough to preclude precise claims about the residual, yet the loss of pre-event predictability is robust in the tested runs. No independent mesh refinement for the phase was done. The vector readout and y0 diverge by 2.10 rad cumulatively in base, 2.12 with half dt and .00131 with no seed. The y symmetry selected by exact zero seed is an invariant subspace.

An exploratory correction integrates the fraction of carrier norm squared outside y=0 Fourier momentum with coefficient .000813275 learned in the base t=12000–20000 interval. With the pre-event frequency and a fresh intercept at 20000, it cuts the subsequent maximum error from 8.49 to 2.43 rad in base, 8.23 to 2.44 in half seed and 8.21 to 2.19 in half dt. This uses concurrent shape information. It cannot forecast that shape. Adding the correction to the late recalibration actually worsens the base test from 1.90 to 2.73 rad. No tested prescription supplies a one-radian stable clock over the entire event and later prediction interval. The failure here is internal frequency drift, without a test of dilation under motion.

## Replay

From this directory use the repository Python environment at ../../round417/relational/.venv/bin/python. Run analyze.py for scores.csv and redirect stdout to results.txt. Run correction.py for correction.txt. All four local binary traces contain 17,501 rows of 103 doubles. The first three fields are time and transverse norms, followed by interleaved complex components at r=1 and after radial summation. To generate new runs copy test.cpp, make.py and run.sh to a sibling of the R470 cloud directory, then run sh run.sh. The existing host is cloudml3:/public-tools/r483. fetch.sh fetches this experiment from there. No GPU used.
