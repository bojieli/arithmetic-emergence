# Independent band audit

All 24 three-dimensional captures confirm that the second species puts most of the measured energy of its doubled counter harmonic in band four. The first species puts very little there. Shares refer to the sampled, tapered field of the **doubled harmonic alone**. They do not describe the fraction of all energy that left the carrier.

## Independent basis

The original R383 transform retains the five x residues as a cell coordinate. This check instead takes a fine-grid Fourier transform on all three axes, grouping x-frequency bins differing by 20 out of 100. In each group the east hops are diagonal. A magnetic north hop of length j multiplies the input by exp(ij k_y) and shifts the x bin by 20rj, where r is twice the initial character modulo five. The two procedures give all 120 band fractions within the printing precision of the original file (largest absolute difference 5.0×10⁻⁷), and give all total quadratic energies within 5.81×10⁻¹³ relative. The minimum gaps in squared frequency between band four and its two neighbors were .01965 and .05727 in the first and second species' doubled sectors, respectively, on this finite Fourier grid.

## Frozen background test

For any spatially uniform frozen background S, the linearized operator is G + (1+S)² M. At fixed momentum G is scalar on the five-dimensional block. Therefore every band eigenvector and the ordering of the branches are unchanged for S ≠ −1. At S = −1 the eigenvalues coincide and band labels lose their intrinsic meaning. The band energy at fixed captured field is A_j + λ B_j with λ=(1+S)², A_j the momentum and G terms and B_j the M term. Its share is a ratio of affine functions with nonnegative coefficients. The extrema are attained as λ tends to zero and infinity. We evaluate both limits.

Across the sampled times and all these frozen weights the second species' fourth share was at least 70.89% and the first species' at most 0.0681%. With the measured center mean applied uniformly, the change from vacuum was at most 2.78 percentage points. In the second species the fourth band also held at least 81.62% of squared coordinate norm and 70.77% of squared momentum norm separately. The three-sample average vacuum fractions for standard rest and motion were .950845 and .986368. For strong rest and motion they were .880211 and .951115. Corresponding means for the first species were .00000260, .00000262, .00004797 and .00015952.

This only reweights the same snapshots. The available raw crop contains the doubled character and its momentum. The full inhomogeneous neutral field, nonlinear interaction energies and changes in the trajectory when the Hamiltonian changes are beyond this test. Dominance within the harmonic does not prove causality for a clock discrepancy.

Run bash run.sh with the original files on cloudml. The six columns after each “means” label in results.txt give vacuum, center, lower envelope, upper envelope, squared coordinate share and squared momentum share. source.txt is a rerun of the unmodified R383 decompose.py after all 24 captures finished. compared.txt reports the comparison.
