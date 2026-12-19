# Test crossing predictions away from the midpoints

Sections 3 and 7. R1533 retains 14 of 16 available forecasts at .001. Test the frozen warning on four new phases, 11.25°, 191.25°, 123.75° and 303.75°, in this order. Opposite phases share fourth harmonics, and the two pairs have opposite cos(4θ) and equal sin(4θ). This separates a sampled correction from a component invisible at all eight training angles, subject to higher-order aliasing.

Reuse R1494 case 3, seed 158, width 1.25, magnitude .006, two directions, three grids, five external probes and both noise levels. Reconstruct from R1369 axial means and differences and verify orthogonality. Retain physical and observer tests through 15000. Preserve raw outputs for R1533 retrieval of signed charge at zero and .006 after both forecasts for that direction and grid are sealed. Each rank follows both R1526 amplitudes on its device.
