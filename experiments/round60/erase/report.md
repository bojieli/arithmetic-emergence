# What remains after we erase part of the disturbance?

At time 45 the undisturbed experiment decoded only 17 products. Replacing either the inner or outer perturbation by the neutral carrier at time 36 gave 25 correct at time 45 in each alternative. This was unexpected. It follows neither that the object is a reliable memory nor that the exterior can be ignored.

## Spatial intervention

We reused the smaller localized calculation with width-ten inputs. Define the perturbation as the actual state minus the carrier in a separate run with neither operand. At elapsed 36 after the second input, multiply the perturbation by a mask equal to one through radius four, zero from radius six and a cosine transition between. Restore the carrier. Apply this to both current and preceding states, on joint and individual input trials. In a separate experiment use the complementary mask. The two initial perturbations add to the original by construction, but their subsequent evolutions are nonlinear. The mask can itself excite new waves. The time-36 reading therefore checks implementation and is excluded from the subsequent comparisons.

The decoder is unchanged. Compare the projected intensity within the moving ball to the untouched measurement at the same time. The criterion requires correct original and inner-only decoding, at least half the original local intensity from the inner-only experiment and less than one tenth from the outer-only experiment.

All 25 cases passed at time 42. At 45 only two passed, both zero products. At 48 and 51 ten passed. None passed at 54, 57 or 60. The outer-only trajectory decoded all 25 at every later observation, even when weak. At 60 its local intensity ranged from 12.6% to 32.8% of the untouched comparison. These are separate experiments and intensities need not add.

## Why the original phase can be wrong

A post hoc decomposition examines the eight errors at 45. Call the complex inside-only and outside-only readouts I and O and the untouched readout D. Across those cases |I+O|/(|I|+|O|) ranges from 0.0139 to 0.0295. The two separately evolved readouts nearly cancel. Summing them gives four of the eight answers correctly. The nonlinear remainder |D−I−O| is 28% to 75% of |D|. Accordingly, adding the two signals explains sensitivity to small errors but is insufficient to predict the intact phase.

Run python3 run.py followed by python3 cancellation.py. The comparison uses ../../round59/volume/150.txt. Optional GPU regeneration uses sh launch.sh 150. The second column in this study denotes 0 for keeping the interior and 1 for keeping the exterior.
