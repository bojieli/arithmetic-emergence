# Differences remove shared bias

All 24 batches scored, with 192 baseline errors reproduced within 9.10×10⁻¹³. The two-intercept cubic won all 16 high-noise regression comparisons on each mesh. In coarse, halved time step and halved spacing order the median errors fell from .001401, .001202 and .001147 to .000064, .000049 and .000078. All low-noise regression comparisons also improved. All methods met .01 on both noise levels. See snapshot.txt for endpoint and clean diagnostics.

Section 7 concerns forecasts made before the target is available. Repeated errors within sign cancel from the fitted differences. Independent errors instead see weight norms 4.67, 19.16 and 69.84 for degrees two through four. R1482 changes the random streams while preserving all trajectories and clean targets.
