# Local energy can select where to reset a moving arithmetic signal

At a prescribed time we let each position decide how strongly to average its five counter labels, using only nearby field values. The broader of two preset thresholds gave **64 correct replacement readings out of 64** across two launch speeds. Without intervention, or with the same weights shifted behind the packet, 22 were correct. The energy threshold transferred to the second speed without refitting. The controller still required an external instruction telling it when to act.

## What changed

In the previous experiment a separate simulation supplied the packet center to the reset. Here the operative reset determines its weight from the mean local energy of the five labels. The energy uses the current field, its neighbors and the previous time slice. Where the energy is high, we replace the five values by their mean. Where it is low we leave them alone. A smooth transition separates those regions. Both time slices use the same weights and their own means.

The launch envelope fixes the thresholds. The labels 5 and 10 denote nominal radii in that initial envelope. They do not constrain the actual region. The broader setting 10 saturates at mean energy above 0.000180887 and turns off below 0.00000344690 in simulation units. The narrow setting 5 uses higher thresholds. The [method](method.md) gives the equation, local dependencies and implementation.

## What was tested

A packet travels along W in the periodic five-counter R52 graph. At laboratory time 60 one input encodes b=1. Two ticks later another encodes a, one of 1, 2, 3 or 4. Their target is a modulo five. At +42 after the second input, we measure the original answer, apply the energy-based reset, then write b′=−1 or 2 followed two ticks later by the same a. The new target is −a or 2a modulo five.

At each observation the detector takes a disk about the independently tracked packet center. Each pixel measures the first cosine counter harmonic and its complex coefficient across five separately prepared phase settings. We square each complex coefficient before adding across positions. The measured doubled phase gives the answer. No observation of the first answer enters the decoder. The input placement and detector still require the reference trajectory. Scanning the five settings also remains necessary in this implementation.

The test uses +36, +42, +48 and +60 after the new a. Eight transitions at each of two speeds give 64 observations. The four readings of each transition follow the same phase histories and are statistically dependent. The speed parameter 0.35 repeats the previous geometry. The 0.27 case is a transfer test for this repeated-write intervention. Both travel along W.

## What the results establish

At +42 with the primary target −a, setting 10 gave four of four correct at each speed. The untouched controls gave zero at each speed. All solitary second writes and untouched old-only controls were correct at all observation times. The narrow setting 5 gave two of four at the primary time for speed 0.35 and four at 0.27. Across both targets and all times it recovered 60 of 64. The identically driven empty field gave 10 of 64 with setting 10.

The spatial test asks whether the radius-five moving ball holds more than half of the whole projected response, exceeds the matched blank locally and exceeds twice the stationary and reflected responses. Setting 10 passed the combined spatial and phase criteria on **40 of 56 eligible observations**. At 0.35 it passed 16/32. At 0.27 it passed 24/24 eligible. The eight +36 observations at 0.27 were spatially ineligible because the centers were only 9.47 units apart for detectors of diameter ten. They remained in the phase count. The spatial signal combines contributions from both writes. See [all controls and costs](counts.md).

Without a second write the old phase was still readable in 32/32 after the same setting-10 reset. None of its 28 eligible observations passed the joint test. This operation supports replacement of the reported answer. It does not establish deletion of all information about the old one.

## Selectivity and cost

At speed 0.35 only 0.111% of the squared adjustment from setting 10 occurred beyond distance 11 from the independently tracked center. At 0.27 the corresponding fraction was below 0.0001%. Yet in the empty-field trials with the same inputs, 95.1% and 58.0% respectively occurred outside the equivalent region. The rule acts on energetic disturbances whether or not the intended packet is present.

Across the four old inputs and five phase histories, the mean energy jumps were −103.35 and −114.43 at speeds 0.35 and 0.27. Summed absolute local changes averaged 2,866.83 and 3,352.5. Translating the same local weights 25 units behind the center gave the same mask weight but much smaller changes. This compares locations at unequal energy cost. The numbers describe the simulated field and omit any implementation cost.

## What remains external

The rule selects **where** locally. A global schedule supplies **when**. It updates two stored slices once, before the second operation. No local detection of a command or arrival time has been demonstrated. The update is a new intervention on the original scalar dynamics.

There is an exact obstruction to generating this full projection by simply waiting under the unchanged two-slice equation. The ordinary update has a unique inverse. The projection can map different initial states to the same pair of slices. The [proof and numerical illustration](limit.md) delimit this statement. A reversible system can still hide old information outside the detector or transfer it to auxiliary degrees of freedom.

The initial prevalidation matched R61 controls within 1.34 × 10⁻¹⁵. All 280 unchanged or pre-intervention records at 0.35 agreed with R63 to within 9.78 × 10⁻¹⁵. The largest error in either local projection identity stayed below 3.34 × 10⁻¹⁶. Run sh replay.sh for local reanalysis. Additional instructions are in the method.
