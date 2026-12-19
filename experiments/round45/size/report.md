# Does a bigger world make a clock more relativistic?

We crossed seven physical circumferences (9,19,39,77,153,305,609) with three axial resolutions (1,2,4 sites per unit length) and two clock profiles. Each of the 42 combinations has independently evolved stationary and moving preparations. The original time step .2 is divided by the axial resolution. This separates extra room at fixed rules from simultaneous refinement of W and time. The transverse graph and five internal values stay fixed.

## Method

Use the exact separated fields from round 42 clocklimit. One is uniform across each transverse slice. The other is odd over the hidden cycle and has effective squared mass 2.128105 from the nonlinear transverse eigenproblem. The counter shift affects the second clock. The calculation uses the invariant subspace, without independently evolving every transverse degree of freedom. Both clocks use a sampled continuum launch with speed parameter 0.4, spatial width parameter 0.1 and unit peak. The reduced axial equation has reciprocal squared spacing multiplying its second difference. The physical circumference is independent of resolution.

Track the unwrapped angle of the first circular moment of the energy diagnostic. Read the wave at that location with eight-point interpolation. Over times 40 to 120 fit the speed and compare the fitted frequency of rising zero crossings with the paired resting frequency. Divide the measured rate by the predicted slowing at measured speed and subtract one. The benchmark uses limiting speed one in the continuum units of the equation. The core diagnostic counts weight within three physical units. The concentration is the length of the circular moment divided by total weight. At small circumference a low concentration and broad pulse make the tracker unreliable. Concentrations across different lengths have different angular scales.

## Results and limitations

For the uniform clock on the original mesh, absolute rate error was 6.306% at length 9, 0.2800% at 39 and 0.2803% at 609. At 609, fourfold refinement reduced it to 0.00313%. For the odd clock at the same coarse lengths errors were 1.265%, 0.4472% and 0.4465%. Fourfold refinement at 609 gave 0.0307%. At length 9 the odd clock's period jitter reached 8.58% on the coarse grid and 15.18% on the fine grid. Its apparent agreement at a single resolution would be misleading.

Small periodic worlds can strongly distort these extended oscillators. Beyond a model-dependent size the residual discrepancy in this time window is much more sensitive to resolution than to extra length. Increasing circumference adds no independent excited particles. The test cannot address collective behavior at large density, long evolution, or generic 3D clocks. Run python3 run.py with C++17.
