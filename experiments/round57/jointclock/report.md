# Writing a sign can cost the clock two cycles

**The narrow write retained a readable sign at three selected times while the recorded phase lost about two turns relative to the uninterrupted reference.** This distinction survived sampling every simulation tick. Increasing the write radius largely prevented the lost turns. Even these wider writes missed our original prediction of both clock rates from speed alone.

## What the apparatus supplies

We use the [three-dimensional writing experiment](../../round56/write/protocol.md). A real logarithmic wave evolves on the five-residue graph. Ordinary steps have coefficient 0.25 and five-step links coefficient one, with microscopic spacing and time tick both 0.2. The three physical periods are 100, 30 and 100. The initial moving Gaussian uses boosted coordinates with nominal speed 0.35. Directions are W, X and the equal X–W diagonal.

A neutral carrier starts without a residue-dependent clock. A separate auxiliary wave, the pilot, carries a tag of amplitude 0.004. At laboratory time 60 we copy half its first residue harmonic, with either sign, into the neutral carrier within radius four on **both** time slices. This external apparatus supplies a moving pilot, timing, spatial support and the field and velocity information. We then evolve each sign for another 120 units with no more writes. A stationary experiment uses the same write procedure at rest.

We observe the phase of the neutral component from its field and centered temporal derivative. The tag phase is the argument of its complex first residue coefficient, projected over a five-site X cell. Both readouts use the independently evolved neutral control’s energy center. An apparatus using the moving pilot for sign decisions therefore receives more information than one using the stationary wave. Even our rest-based tests have access to the neutral control's position.

The [primary protocol](protocol.md) uses the slope of the neutral center over the 40 units immediately before the write to estimate v. The same $p=\sqrt{1-v^2/1.01}$ multiplies both stationary phase slopes over the corresponding window. Both predicted rates must be within 0.1% relative and closer than plain stationary rates. We also require nonvanishing amplitudes and resolved phase increments. The primary 120-unit comparison samples every 0.4 time units and measures slopes against the same length rest window.

## The original test failed in all six arms

The W and X speeds were 0.33115, giving p=0.94415. The diagonal gave 0.33791 and p=0.94178. Before writing the neutral rate errors were −0.141% on W and X and −0.097% on the diagonal. There is no prewrite tag in the neutral field. The auxiliary pilot's tag already missed the prediction by −0.150% to −0.268%.

After writing, the carrier rate errors were −0.193% on W and X and −0.142% on the diagonal. Even an untouched carrier showed nearly the same errors. The fitted tag errors ranged from +1.09% to +1.34%, but all six comparisons violated the amplitude requirement. The stationary tag reached about 0.000151 against a minimum of 0.0002. In diagonal motion it reached about 0.000021. Phase near a zero is unreliable. Sampling every 0.2 in the supplementary study confirmed the net turns, without restoring the missing amplitude.

At equal times the written total energy diagnostic differed from the neutral control by less than two parts per million. The stationary neutral diagnostic itself spanned 1.93% of its minimum over the window. The diagnostic uses centered velocity and is not an exactly conserved discrete invariant. In a sensitivity estimate the moving-to-stationary neutral energy ratio times p was 1.00359 on X and W and 1.00223 on the diagonal. Applying the three-dimensional rest Gaussian relation $A^2(1.4-0.2\log A)/1.4$ and the isolated internal oscillator changed the expected carrier frequency by about −0.0144% and −0.0090%. This small, model-dependent correction cannot account for the observed discrepancies.

## A sign and a cycle count answer different questions

A receiver projects the complex tag against the phase of its reference. The sign of the real projection estimates the input. A whole turn leaves the projected sign unchanged. For the positive R4 write, measured from writing to the end of the simulation, the tag accumulated 1.994 fewer turns than the stationary pilot at rest, 2.018 fewer on W, 2.025 fewer on X and 2.021 fewer on the diagonal. The negative write gave essentially the same losses. These are differences of unwrapped angles over the finite interval. They say nothing about a topological invariant.

Along W the relative winding crossed two half-integer boundaries near +99.6 and +102.8. The selected sign readouts at +96, +108 and +120 miss that interval. The moving pilot decoded both signs at all three times in all directions. Over the entire sampled history both signs were correctly projected with adequate signal on 98.3% of samples on W and X and 97.7% on the diagonal. The primary stationary pilot replayed at the kinematic age missed +108 along W and X. The stationary written positive arm replayed from its write at time 60 missed +120 in those directions. A moving reference must therefore be counted among the supplied resources whenever it is used.

## Does a wider write help?

The [supplementary experiment](dense/plan.md) recorded every simulation tick. At radii six and eight the positive write ended within 0.040 turns of its pilot in every direction and at rest. W at radius six gave a carrier rate ratio of 0.942338 and a tag ratio of 0.942303. They agree to about 0.004% relative, but both miss the coarse kinematic target by about 0.19%. Changing the support helps distinguish a damaged phase readout from an error shared by two clocks.

Another control triggered the stationary write at time 56.6, the nearest count of ticks to the age $60p$ of the moving carrier. The clock's internal state at writing depends on this choice. A stationary written reference at this adjusted trigger, advanced at the kinematic rate after writing, recovered both signs at all three selected decision times for all three radii and directions. Late continuous success ranged from 93.4% to 100%. This exploratory calibration uses measured speed and stationary waveforms and needs no moving pilot phase for decoding. The moving pilot is still required for writing. A stationary reference at a different triggering time is a different experiment.

The [lattice diagnostic](dispersion_notes.md) explores the remaining common rate error. The primary result is unchanged. See [replay instructions](replay.md) for sampled histories, checks and definitions.
