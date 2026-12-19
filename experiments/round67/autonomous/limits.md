# What the local trigger actually knows

## The timing obstruction

Compare two histories identical up to the instant before the next input. One will receive a new message. The other must remain undisturbed. Every causal function of their shared past gives the same output in both histories, even with arbitrarily much memory. A controller asked to reset just before the new message arrives while staying silent on the other history cannot always succeed. With equal prior probabilities and no advance cue, any randomized yes-or-no decision at that instant has success probability one half. This is about anticipation. It does not prevent detection after arrival.

## The extra observation

We let the controller observe both the predicted next field f from the ordinary step and the actual field u immediately after the external addition. With the exact model and additive sources, d=u−f equals the added pattern up to floating-point roundoff. The implementation saves f, and the ordinary field array initially has the same value. The source writer modifies that array. These two measurements expose the impulse directly. The trigger receives no clock or label argument, yet the input still marks the event.

For the counter-selective rule the output on an activated cell is (Pf+d,Pp), where P replaces the five counter values by their mean and p is the previous slice. In exact arithmetic this is equivalent to resetting the old state just before adding d on the detected support. By using the post-addition residual we have no need to anticipate the arrival time. We do need an accurate local reference and a way to preserve the new input through the reset.

A purely unforced trajectory gives d=0 forever, so the detector never schedules its own operation. It also cannot distinguish an external instruction from any other disturbance with the same observed residual. This controller responds to externally supplied data. It neither generates a message nor determines its significance.

## Why counter selectivity works

Let V=I−P. The first input varies with counter z as cos(2π(z−by)/5). At fixed position its five values have zero mean and mean square one half before scaling. The second input varies as cos(2π(ax+j)/5) and is constant across z. The criterion mean(|Vd|²)>10⁻⁹ therefore recognizes which channel was used without knowing a, b or j. Any input varying sufficiently in z would also trigger it.

The first input has root-mean-square amplitude at least 0.01 exp(−5)/√2 ≈ 4.764 × 10⁻⁵ throughout radius ten. The trigger threshold in the same norm is 3.162 × 10⁻⁵. A local error in Vd smaller than 1.602 × 10⁻⁵ in root mean square suffices to preserve the trigger decision in every tested channel, using the triangle inequality. An opposing error slightly over the exact gap can suppress a weakest boundary pulse. A nonuniform disturbance just over threshold can cause a false positive without any intended input. The CPU check brackets both idealized thresholds. This bound concerns the trigger decision alone. It says nothing about noise accumulating in the evolved trajectory or its decoded product.

A detector using all of d also responds to the second input. Since the two patterns share their center and support and arrive two ticks apart, suppressing further events for three ticks after an accepted event is sufficient for this particular protocol. This alternative uses knowledge of the timing gap, encoded in a local timer.

## Resources and reversibility

All detectors store one additional forecast value per counter, or five doubles per base cell in this implementation. The refractory detector adds a local timer with four possible values, requiring two logical bits and represented by one byte. The event counters are write-only experimental instrumentation. They have no feedback into the field. The ordinary integrator, external source, experimental receiver and independent energy-centroid path remain present. The detector uses no earlier decoded answer.

The intervention is a new dissipative operation. Saving a forecast during an update does not automatically make the replacement reversible. Many distinct old counter profiles can have the same mean. A closed reversible implementation would have to retain the discarded information elsewhere or accomplish a weaker change in what an observer can distinguish.
