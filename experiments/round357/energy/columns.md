# Output interpretation

Each raw0.txt or raw1.txt row lists harmonic, seed, filter flag, g, number of substeps, time, Q/N, peak power, site Shannon entropy, mode Shannon entropy, bin Shannon entropy, kinetic-energy Shannon entropy, kinetic energy K/Q, potential energy U/Q, (K+U)/Q, maximum mode entropy constrained by K/Q, inverse-temperature multiplier and eight bin occupations. The last two Gibbs statistics are evaluated only at the two endpoints. The placeholder values at intermediate times are −1 and 0.

score.txt aggregates equal-weight seeds. Columns dG and dgap denote changes in the Gibbs maximum and its difference from measured spectral entropy. maxDrift is the largest absolute change in (K+U)/Q across seeds and observation times. meanDrift averages the per-seed maxima. maxQerror is the absolute deviation of Q/N from one. The last two numbers are sample standard deviations of the endpoint changes, without dividing by the square root of sample size.

distribution.txt lists mean endpoint diagnostics. history.txt lists energy and entropy means every eight units. The eight bin edges are jπ/8, j=0 through 8. Each frequency is assigned to the lower-closed bin containing it. All entropies use natural logs.

shadow.txt lists seed, substeps, initial (K+U)/Q, initial leading correction H₂/Q and the maximum absolute sampled drift for the original and corrected Hamiltonian per charge. These two cases use the same raw draws but an independent matrix construction from R352, with possible rounding differences amplified by nonlinear evolution.
