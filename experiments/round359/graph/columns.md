# R359 outputs

The primary file raw.txt uses sides 10 and 20. The follow-up larger.txt uses side 30. Fields in order are dimension, side, seed identifier, filter, interaction g, substeps, elapsed strobe time, filter exponent, Q/N, spatial entropy, mode entropy, bin entropy, sum of squared densities divided by Q, peak, fraction of Q on sites of density at least 10, kinetic per charge, potential per charge and total energy per charge.

Filter 0 means unfiltered. Filter 1 uses exponent 2. Filter 2 selects the exponent to target kinetic energy per charge 1.2, by bisection on [0,64]. The random seed is identifier + 1000 L + 100000 D. Runs share a draw only within one dimension and size.

score.txt gives averages, except for binary counts, maximum errors and standard deviations. Columns start with dimension, side, filter, interaction strength, number of substeps per strobe unit and draw count. Then come filter exponent, launch K/Q and E/Q, changes to time 160 in spatial, modal and binned entropy, analogous spatial and modal changes averaged over 80–160, endpoint scaled inverse participation, peak, high-density share, changes in K/Q, U/Q, E/Q, joint pass count, largest absolute sampled change of E/Q, maximum error in Q/N, and sample standard deviations of spatial and modal entropy changes. A single-draw linear control has zero as placeholder standard deviation.

occupation.txt adds effective fractions exp(H)/N for site and spectral occupations, peak fractions, scaled inverse participation, late averages and binned occupation entropies at eight substeps. verify.txt gives dimension, side, largest sampled error of the direct spatial operator, largest pointwise amplitude difference for matrix and projected free time steps, and relative norm-squared error.

The matched.txt extension uses filter 3, exponent selected by bisection to obtain exp(Hmode)/N=.10 on each draw. This changes spectral spread without separately constraining mean kinetic energy. It is run at L=20,30 and eight substeps.
