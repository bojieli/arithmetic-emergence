# Removing overlap suppresses the departure from rank one

The mixed response records internal and spatial couplings at emission and reception. Combining their four terms gives the dimensionless diagnostic D=II·SS/(IS·SI)−1, which vanishes for independent, factorizable couplings. D₀ is the same quantity with just the massless propagation mode. R326 predicts that the leading contribution from the two gapped modes is proportional to the transverse derivative of the overlap of the source and receiver densities.

The disjoint experiment extends the offset from 24 and 30 to 54 and 60 in family 0, and from 18 and 28 to 54 and 60 in family 1. The combined support radii of the prescribed tapered profiles are respectively 51 and 48. The derivative of their overlap therefore vanishes along both straight reference trajectories. This statement does not require dispersive fields to retain compact support. R334 derives the relevant continuum expansion and its initial-field transient.

## Results

All 24 launches completed. The two separations per launch gave 48 paired observations. At L=16, RMS D fell from .00005638 on overlapping R300 trajectories to 3.31×10⁻⁹ beyond support. At L=32 it fell from .00001409 to 1.97×10⁻¹⁰. The reductions were approximately 17,000 and 71,400 respectively, exceeding the specified factor of 100. The additional control at L=8 gave .00022593 and 5.11×10⁻⁸.

For the disjoint trajectories the RMS difference D−D₀ was 5.61×10⁻¹¹ at L=8, 1.97×10⁻¹³ at L=16, and 3.24×10⁻¹⁶ at L=32. The last value is comparable to roundoff and cannot support a measured decay law. At L=16 and 32 the largest individual far-to-near ratio of |D−D₀| was 1.52×10⁻⁸ or smaller. No matched pair exceeded .1. The remaining small D is predominantly from the massless mode at those separations.

The retarded force remained resolved. The weakest signed reference had magnitude .05191 of the static value. At L=16 and 32 maximum fractional errors across both laws were .002750 and .002793, and at L=8 the maximum was .004334. There was no sign disagreement. Removing the two gapped channels changed full/U and blend/(SU) by less than 2.00×10⁻¹⁰ across all far observations. The last quadrature shift was below 9.78×10⁻⁹ and the positive incident-energy normalization differed by less than 2.23×10⁻¹⁶.

These observations support the local approximation for the gapped contribution in this weak-response, periodic, prepared-packet experiment. They establish neither exact locality of a massive propagator nor a universal long-range force. Increasing the offset also changes the retarded field. The benchmark uses the separate signed U for each geometry. R330 did not independently halve the mesh or time step at the new offsets, so the smallest residuals should be treated as numerical diagnostics.

Run sh replay.sh for a standalone standard-library check using the archived channels. The file paired.json is the R300 corrected output for comparing the overlapping preparations. The current GPU model includes the W coefficient in its spatial reception kernel.
