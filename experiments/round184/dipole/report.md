# A mirrored detector rejects the source but remains sensitive to alignment

R150/transit showed that a charged source by itself could cross the trigger threshold. A different sender and two simultaneous detector readings remove this false trigger in the centered experiment. The much harder task is inferring the small timing displacement. A small source offset or a one-tick clock skew can change that estimate by more than the measured effect.

## Single-pulse readout

The charged source is symmetric under joint transverse inversion. Multiply the neutral pulse by sin(2πY/N), so its two signs occur at once in different spatial regions. At W=20 place two disks at Y=+b and −b. Subtract their average neutral displacements and divide by the predicted spatial contrast, pulse amplitude and four-tick gain factor. These readings belong to one physical trajectory in the model. No emitter-only or reversed-pulse run enters the primary measurement. They are retained as controls.

At N600 with b=8 and 16 the synchronous single-pulse fitted shifts were +4.6181 and +4.0669 in units of 10⁻⁶. In the no-sender trials the differential residual never exceeded 7.57×10⁻¹⁴ of trigger level at any of the six radii. The positive arm alone crossed its threshold immediately at both primary radii, including without the sender. The paired detector triggered at tick 181 in the active and reference measurements. The fitted shifts are substep inferences from known pulse shapes. No discrete tick distinguished the two arrivals.

## Clock and position controls

Shifting the negative arm by one tick and giving the vacuum reference the same skew yielded +112.20 and +253.16 in the same units. Removing the periodic gain correction in both active and reference records gave +4.614 and +4.063. The relative timing between the two arms mattered far more than the small periodic gain variation. Synchronization and the space-separated comparison are supplied by the simulation's readout. No internal apparatus has been shown to implement them.

Move the emitter along Y without moving the receiver pair or sender pattern. At an offset of 10⁻⁵ the single-pulse fits become +4.8765 and +4.2765. At .001 they become +30.456 and +25.028 while the separate sign-paired estimates remain within .001% of their original values. At one lattice cell (.2) the single-pulse fits are .00517 and .00420 in simulation time, although the integer trigger stays at 181. At offset 2 the trigger moves to tick 179 and the timing fit is badly biased. Even at this offset the no-pulse differential level stays below .183 of threshold across the six radii. Trigger robustness cannot establish timing precision.

The slopes of timing bias inferred from offsets 10⁻⁵ and .001 agreed within 10⁻⁸ fractionally at the primary radii. Extrapolating those slopes gives an estimated alignment tolerance of 1.79×10⁻⁵ and 1.94×10⁻⁵ for 10% accuracy in the small timing signal. These are local linear estimates. They are much tighter than required for a correct event trigger.

## Additional checks

The N800 apparatus changes the transverse wavelength as well as the volume. It yielded +4.6145 and +4.0512 in units of 10⁻⁶ at the same two radii. A one-tick skew now gave −697.39 and −241.29. The skew can even change the sign. In both centered geometries, all six differential channels detected the sender and none tripped when it was absent. All six positive arms alone tripped without the sender. Across the primary radii in both geometries the centered single-pulse and separate reversed-pulse differences agreed within 1.5×10⁻⁹ fractionally. The normalized vacuum traces matched the independent one-dimensional calculation to within 1.76×10⁻¹³. Uniform timing fits and peak shifts matched the linearized forecasts to within 4×10⁻⁷ relative. The coupling-off fit stayed below 1.74×10⁻⁸ of the active one.

Run `sh replay.sh` here to verify the original numerical records. The score-only replay uses `python3 round184/dipole/portable.py` with portable.sha256 and its listed files maintained relative to the repository root. Reacquire in a separate copy with `sh launch.sh KEY` on GPU 2 for each key in config.py.
