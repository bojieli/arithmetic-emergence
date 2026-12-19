# A closer damping layer can increase apparent localization

The weak reference in [round 96](../../round96/core/report.md) retained 73.67% of its total projected action. To test whether a shorter path to the layer would improve clearance we moved its radial transition from 35–48 to 22–33 and axial transition from 60–92 to 39–58. The same mask acts on both slices every eight ticks. We held all other aspects of the simulation and calibration criteria fixed. The [protocol](protocol.md) was written after observing the original weak packet through the midpoint.

## The control fails three tests

At T=1446.4 the new layer leaves 62.42% of the original weak action in the box, close to the 62.04% [forecast by the free envelope](../absorber/report.md). The target was below 30%. The fraction inside the moving core increases from 10.59% with the previous layer to 36.76%, and the central signal increases from 2.88% to 33.49% of launch. The latter exceeds the 25% ceiling. The layer also changes early behavior. Through T=180.8 the maximum absolute changes in normalized central amplitude relative to the periodic trials are .01879 for the weak launch and .02436 for the strong one. Both exceed .01.

These results demonstrate a boundary contribution to apparent concentration even for a weak packet. The measured core can become stronger while the total projected action in the rest of the box falls. The experiment does not distinguish reflected waves from other changes to the spatial mode structure induced by the layer.

## Strong packets remain distinct from the weak reference

The strong packet without a midpoint intervention retains 83.53% of its initial projected action in the core at the end and its center signal is 97.24% of launch. The change in final core fraction relative to the outermost round 96 mask is .02242, below the .05 sensitivity threshold. The center amplitude and transport are more sensitive. The minimum last-quarter shape overlap is .9832, the net outward transport is .01646 and the velocity is −.1686. The last rate fails the original linear-velocity criterion.

The additional midpoint intervention removes 5.20% of initial total action, including 1.77% in the measured interior. The final core fraction is 79.56%. Net transport during the final quarter is .02836, with an absolute sum of eight-tick transport increments .04189. The minimum geometric margin to the axial layer is only .36 units. The intervention and comparison samples match exactly up to the preceding observation.

The weak calibration prevents treating either strong result as proof of autonomous localization. [Round 99](../../round99/long/protocol.md) instead tests a longer observation and a much gentler layer. Run sh replay.sh for the CPU reductions and checks against the archived trajectories in round 96. The full acquisition source, parameters and GPU launcher are included. The launcher takes the device number from the GPU environment variable.
