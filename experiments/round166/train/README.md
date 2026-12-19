# Can successive transmissions use one uninterrupted clock?

## Geometry before the test

Use a symmetric one-dimensional launch with A moving right from −D_i and B moving left from D_j. For identical speed c the intersection is
\[
 T_{ij}=(D_i+D_j)/(2c),\qquad X_{ij}=(D_j-D_i)/2 .
\]
Only i=j gives the intended central encounter. A disturbance leaving any crossing toward the origin at the same speed arrives at
\[
 T_{ij}+|X_{ij}|/c=\max(D_i,D_j)/c.
\]
Thus widening the spacing of two initially disjoint pulses also increases the return distance in just the way that lets the cross response reach the later collision. This calculation is kinematic. Finite-band packets disperse, the measured harmonics need not move at c, and it gives no exact microscopic causal bound.

At c≈1.099509 the chosen D₀=30, D₁=38.8 give intended times 27.28 and 35.29. Crossings at ±4.4 occur near 31.29. In the three-slot variant D₂=47.6. All sender packets have compact radius 2.5, separated at launch. A signal traveling via the outer seam to zero from the furthest pulse edge must traverse at least 69.9 distance units, requiring approximately 63.6 time units at speed c. We stop by 46.

## Preparation and readout

The R160 scalar update and clock template, focused receiver radius 19.5, amplitudes, d=8, period 120 and γ=.032 are unchanged. We replace the single sender pair with a sum of shifted pairs in the initial displacement and canonical momentum. The same initial displacement perturbation of ±10⁻¹¹ is applied once, using seed 276239, shared across interventions to isolate effects. Every run has exactly one receiver. All inputs are prepared in advance and propagate in one field without resets or new impulses. This is an open-loop communication test. It supplies no mechanism to choose the later inputs during evolution.

Set a=2 and send a,−a on successive A columns with fixed B row b. The fixed sender phases are α=.467, β=−1.263. In the three-slot case the columns are a,−a,a and B's phase advances by .731 radians per slot. Slot times are 29.4,37.4 and optionally 45.4. The axial sensor covers ±.9 about zero using eighteen centered five-site averages. The primary detector measures the first axial harmonic of either the projected clock intensity or the transverse counter mean. There is no averaging across time. Clock contrast must exceed 1.024×10⁻⁹, with weighted intensity above 10⁻⁶. The mean harmonic, with R160 normalization, must exceed 10⁻¹². A separate first-mode diagnostic uses local sender bins above 10⁻⁶ and tests each slot individually. A time stamp denotes a simultaneous observation. Even with instantaneous transverse operations the corresponding axial data reach zero no earlier than about .819 time units later.

Writing p_j for the measured phase in fifth turns, the two-slot decoder is 4 round(2(p₀−p₁)) mod 5. The three-slot decoder is 2 round(2(p₀−2p₁+p₂)) mod 5. These assume the phase of each requested product is present at the measurement site with a common additive phase, or an affine one for three slots. Supplying an extra pulse can violate that assumption through the field evolution itself. Neither decoder receives observations from the intervention controls.

## Two transmissions fail the direct reuse test

In b order 0,…,4, the intended products are 0,2,4,1,3. Clock-only phase subtraction on one uninterrupted run returns **0,0,3,2,0**. The mean returns **0,1,3,2,4**. Both give only one correct answer, at b=0. Neither abstains. The local first-mode references recover the first product in every case on both channels. Thus the initial encounter still performs its earlier task. The second measurement does not isolate the new one.

Remove both later inputs, retaining the first pair only. All five clocks and all five means still return valid zero labels for the two-slot protocol. The phase difference is small enough to mimic zero. In contrast, the matching second-only cases all abstain because the first observation is blank. The order of the omission matters.

For a diagnostic comparison, simulate the first pair alone and the second pair alone at the original distances. Take each measurement from its own independent clock run at the specified slot time. The resulting clock-only protocol gets 5/5. The mean gets 3/5. Then form the additive superposition of the two raw responses minus a receiver-only run at both times. The superposed clock already gives the same wrong labels as the full train, and the superposed mean always reports zero. The original receiver's persistence alone can defeat the protocol, even before any nonlinear interference is considered.

For example, at a=b=2, the clock's first-only complex coefficient at 37.4 after empty subtraction has magnitude .743 times that of the fresh second-only coefficient. The difference between the actual complex coefficient and the additive superposition is 1.436 times that same fresh magnitude. These numbers refer to complex integrals before intensity normalization. The receiver cannot infer the two subtractions from one measurement.

## Where the additional signal originates

At a=b=2 retain only A₀ and B₁. Neither intended pair is present. At T=33.4 a window at X=+4.4 sees clock contrast 1.42×10⁻⁹ while the origin sees 2.23×10⁻¹². At T=37.4 the origin sees 5.95×10⁻⁹. Reflect the pairing to A₁ with B₀. The corresponding off-axis response is visible near X=−4.4, with origin contrast 1.23×10⁻⁸ by T=37.4. A late active-looking signal can therefore arise without any intended same-slot encounter.

To separate cross terms from persistence, evolve all 16 subsets of A₀,B₀,A₁,B₁ on the same initial receiver with identical background perturbation. For an observed complex integral Z(S) with only subset S present define
\[
 C(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}Z(U).
\]
The full coefficient is the sum of all C(S). This partitions the observable exactly by interventions, including any dependence of the measured intensity on more than one source. These components are a diagnostic decomposition, not new dynamical fields.

At T=37.4 the magnitude of the sum of the two unintended pair terms divided by the magnitude of the intended second pair term is **1.678 for clock intensity and 280.2 for the mean**. The corresponding first-pair ratios are .735 and 188.9, and the magnitudes of sums of three- and four-input terms are .680 and 20.8. The mean ratios are especially large because the later intended mean response is weak at this time. The phasors need to be added as complex values. Their magnitudes alone do not predict the final label.

## Timing, drift and concentration

In a retrospective test, examine all 1,369 pairs of observation times from 27.4…31.0 and 35.4…39.0 in steps of .1. At best three of five complete trains are correct for either channel. At no tested second time does the weakest active clock contrast exceed the strongest first-only contrast. Their best ratio is .768. A single threshold applied to that late contrast cannot both preserve every active row and reject every first-only row. This is a finite grid check for this decoder alone.

Three-slot affine drift tests for b=1,2 give clock labels 2,0 and mean labels 2,3 against expected 2,4. Removing both third senders yields 2,0 and 4,3. Thus even a correct label may have been generated without the necessary pulses. Across all protocols the two channels each give nine false nonblank sequences, the five first-only cases, two second-slot single omissions and two missing third slots. Disabled coupling, an empty receiver, single-sided trains and both isolated crossing controls give no complete answer.

At T=29.4, ±4 about zero holds .544 of signed clock charge and .541 of projected intensity. At T=37.4 these fall to .391 and .396. Even centering the same radius on the signed centroid retains only .419 and .418. In the three-slot runs T=45.4 gives .292 and .305 about zero. Relative charge drift after T=26 stays below 9×10⁻¹⁵. Global conservation therefore does not ensure continued local concentration.

These results rule out directly replacing independent resets by this collinear train and unchanged decoder. They do not exclude different carriers, separated paths or a detector with an explicit model of previous encounters.

## Replay

Run `sh replay.sh scores` to re-evaluate the saved traces or `sh replay.sh` to evolve all 33 cases with Python 3 and C++17. The optional provenance generator reads R160. The shipped scalar solver is self-contained. In summary.log, code 5 means abstention. Enclosure entries are minimum and maximum fractions for charge and intensity about zero, followed by the same two quantities about the charge centroid. In factorial.log channel 0 denotes clock intensity and channel 1 the mean, and times are tenths. No recording from the controls is supplied to the primary detector.
