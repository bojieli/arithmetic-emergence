# Predicting a packet response from an evolving background

The R257 and R266 collision calculations used a third-order expansion in two packet amplitudes at zero background, then applied the same forecast to packets in a pre-existing ordinary field. This failed a 1% transfer test on several launches. Test whether expanding the exact evolution around the actual, independently specified background removes that discrepancy.

## Prediction and measurement

The evolved background and both packets obey the original two-dimensional neutral rule. Introduce formal coefficients X and Y on the real first and second packet data, including both initial time slices. Use the ring of polynomials modulo $X^3,Y^2$. Every local operation on the state, the complete nonlinear update and each energy detector act on these polynomials. The $X^2Y$ coefficient predicts the six-sign detector after multiplication by the cube of the packet amplitude. It can be calculated without evaluating any finite-amplitude scattering history. Compare free Q and corrected E at drive periods 16 through 128 in increments of 16. The independent R257 Fourier sum checks the zero-background limit.

The original centered background trials are replications. Include known R266 observations at n=4 and 8 and two grid sizes. Label these explicitly as previously seen. The new tests fix different refinements, wave numbers, phases, widths, spatial offsets and interaction strengths before measurement. Preserve the initial predictions, inputs and all hashes locally before acquiring finite-amplitude trajectories of those held-out conditions.

Measure the finite-amplitude observable from six launches using the sign combination of R257. The primary held-out amplitude is $4\times10^{-5}$ per packet. Include half and double values to check subtraction and higher-order contamination. The direct and coefficient solvers use independent real and polynomial arithmetic. A separate sign and translation analysis tests sensitivity to the direction of the smooth-field gradient.

## Spatial test

Give each isolated smooth background a periodic Gaussian profile with center displaced along both active coordinates by +d or −d grid units from the box center. The two are reflections of one another. The isolated scalar traces at the box center coincide for all times by equivariance, and each pair has the same global initial energy. Center the two probe trajectories on a free collision at that point. Compare their signed response for fixed probe direction and for both probe and background reflected. The latter must agree by symmetry. A reproducible difference at fixed probe direction would reject center-only background history plus total energy as sufficient inputs for this particular finite packet measurement. It would not rule out local evolution equations or measurements that include the spatial gradient.

## Decision criteria

For each observable, divide the maximum absolute error over the eight times by the maximum absolute prediction for the same packet in zero background. Use the independent Fourier peak if available. A resolved trial has a nonzero reference and a reference peak above $10^{-11}$ of the total initial free energy of the full launch. Require the coefficient prediction to have normalized error below .1% and the correct sign at its predicted peak wherever the predicted peak also exceeds the same absolute resolution threshold. Keep unresolved and zero-coupling controls separately. Require at least tenfold smaller error in cases where the vacuum formula misses by more than 1%.

Compare the differential response between two opposite background displacements using the same reference scale. A direction effect requires a measured peak difference above .1% of reference, at least ten times the larger individual coefficient error and at least ten times the reflected-whole-state discrepancy. Require the latter below .1%. The test is at fixed finite packet width. Record failures, including strongly nonlinear backgrounds and any ambiguity from roundoff or higher-order terms. No parameters are fitted.
