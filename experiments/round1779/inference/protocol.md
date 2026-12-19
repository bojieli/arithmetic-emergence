# Does observation cadence explain the fine-grid graph failures?

Sections 2 and 4. A spatial eigenfrequency of order 2c/h can exceed the Nyquist angular frequency 2π of half-unit observations. This does not prove aliasing is the cause. Replay R1762 with the identical integration step, launch, boundary and grid, retaining only the first 1200 units. Change output cadence to .125. Require local agreement below 1e-10 at every original sample. Reuse R1762 physical flags from the complete histories and distinguish them from early inference.

Repeat the R1763 inference with the same permutation. Compare .5, .25 and .125 subsampling of this single recording. Keep smoothing width fixed in physical units and vary the derivative stencil spacing with the observations. Predict clean exact graph recovery in at least six of eight fine arithmetic walk records at .125. Check bounded noise independently. Successful graph recovery does not repair loss of clock legibility.
