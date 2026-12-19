# Can a moving wave retain a written sign between sparse observations?

A matched reader recovered both signs at every simulation tick in 12 controlled settings. The stricter requirement of spatial transport and strong local readout passed all 726 late paired readings at write radius six. At radius five, eight late readings had weak local contrast against the pilot. A second reader that used only whole-grid measurements and prior phase information also recovered the sign at every tick.

## Spatial and signal tests

Every run begins with an externally prepared sign at laboratory time 60. We monitored opposite signs in paired simulations at 601 consecutive ticks spanning 120 time units. The three directions were W, X and their diagonal. Each direction had two phase choices at each radius. The 7,212 paired observations repeatedly sample these 12 settings.

The pilot sign never changed in either member of a pair. The weakest signed projection relative to the pilot after spatial separation was 0.134 at radius five and 0.570 at radius six. The strong readout threshold was 0.25. Both phase choices at radius five fell below threshold at +96.8 for W and X and at +97.2 and +100 for the diagonal. Each failure lasted a single integration tick. The minimum phase coherence over individual sign runs was 0.952 at radius five and 0.986 at six.

Once the detector and initial write support separated, the full transport and strong readout test passed 2,656 of 2,706 eligible measurements at radius five and 2,462 of 2,616 at radius six. Spatial failures accounted for 42 and 154 misses respectively, with longest runs of five and 18 ticks. All spatial failures occurred before the late window. The larger preparation improved late contrast while incurring more early failures under the fixed criteria. From +96 through +120 the moving ball held at least 65.35% and 74.79% of whole-grid residue contrast respectively. Joint scores were 718/726 and 726/726.

## How much information must a receiver have?

The primary readout uses a precomputed moving pilot. Replacing its phase with a stationary calibration and measured carrier phase gave 36 paired errors at radius five and zero at six on the same local probe. Summing the tag over the whole lattice instead eliminated the need to know the detector trajectory or written amplitude. This reader made two errors at radius five, both on W at +102.8, and zero at six. It used the programmed rotation. Removing that input gave 292 and 287 errors with wrong intervals up to seven ticks. Summed over both signs, the respective flip counts were 72 and zero for local forecast, eight and zero for global forecast, and 308 and 310 for global forecast without the programmed rotation.

A secondary reader summed up to 26 current and preceding demodulated observations at a fixed phase offset π/8 midway between the two permitted rotations. It decoded all 7,212 pairs, including 4,808 held out on X and the diagonal. The average using the actual rotation performed equally well. Averaging with zero offset regardless of rotation still missed four readings. A constant bit and access to recent samples enable this result. The reader uses simultaneous spatial sums, so these tests leave local physical implementation open.

The blank with the same input but no carrier failed 7,060 of 7,212 paired readings for the midpoint reader. Its opposite signs give exactly opposite measured carrier and harmonic sums. Reversing both makes their relative phase a poor sign reference. The matched pilot alone also decoded some blank samples, failing 3,702 of 7,212. That is why spatial controls matter.

## Retrospective sensitivity checks

Initializing the carrier phase at the time of writing omitted ten complete periods from the unwrapped history. The stationary calibration then shifted the forecast by 2.544 radians modulo 2π. Both the instantaneous and averaged known-rotation forecasts reversed every sign. A receiver needs the original phase convention or an equivalent offset.

For the signed demodulated samples z in each window, define m = Re(Σz)/Σ|z|. The minimum over all windows, signs and settings was 0.3583 for the averaged midpoint reader and 0.6358 for the averaged known-rotation reader. By the triangle inequality additive errors smaller than m|z| on each nonzero rotated observation preserve the sign if zeros stay zero. For phase errors alone, 2 sin(|δ|/2) below m suffices. This guarantees tolerances of 20.6 and 37.0 degrees respectively conditional on the sampled trajectories and correct phase history. No noise was applied to preparation, propagation or phase unwrapping.

These simulations test storage after an external intervention on a finite periodic domain. They establish neither autonomous writing nor a local arithmetic operation by the moving object. The tested sign can persist even when a particular decoder fails. Timing, spatial concentration and decoding have distinct failure modes.

## Audit

Both protocol digests verified. The 1,716 comparisons to R56 and R57 records had maximum absolute difference below 1.44 × 10⁻¹³. Reanalysis reproduced every JSON and the counts file byte for byte. See [methods](methods.md), [counts](counts.md), [primary protocol](protocol.md), and [secondary protocol](filter-protocol.md).
