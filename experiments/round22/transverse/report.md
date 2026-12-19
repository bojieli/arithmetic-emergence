# What happens when a collision can bend in a transverse direction?

## Perturbations of the evolving collision

Use the same logarithmic complex field as in the first collision experiment. Write $G=\exp[-\alpha(x^2+y^2)/2]$ for the transverse Gaussian with α = 0.1 and $G u(W,s,t)$ for the background. Launch internal harmonics 0 and 1 at axial positions −12 and 12 with speeds +0.5 and −0.5. Use the same boosted phases and zero transverse velocity. The calculation evolves every internal sample through time 72.

A perturbation of the form $G P(x,y)\eta(W,s,t)$ separates exactly at linear order when P is a real Hermite polynomial of total order N. Indeed,
$$
(\Delta_\perp-2\alpha(x\partial_x+y\partial_y))P=-2\alpha N P .
$$
The linearized equation around the actual evolving u is
$$
\eta_{tt}=(\Delta_W+\Delta_s)\eta-
(1+2\alpha+2\alpha N-\alpha\log|u|^2)\eta
+2\alpha u\frac{\operatorname{Re}(\bar u\eta)}{|u|^2}.
$$
Here the background equation for u omits the N term and the final projection. The formula requires nonzero u. At squared magnitude below the numerical floor we hold the logarithm fixed and omit its derivative. This matters because the logarithmic law is not differentiable at zero. The calculation describes selected directions of the regularized linearization.

For each order the launch uses either the sum or the difference of the two packets and of their initial velocities. At N = 1 take $P=\alpha y$, so the sum corresponds to a common infinitesimal translation and the difference to opposite translations. For N = 2 one may use $P=2\alpha y^2-1$ to probe changes of shape at fixed leading normalization. For N = 3 use the opposite combination. The same order has the same reduced equation for other degenerate transverse polynomials. Initial conditions do not span all axial or internal perturbations.

The common translation gives an exact check. Without regularization, setting η = u for N = 1 cancels the added shift and solves the linearized equation. For the relative shift let $Y_j=\operatorname{Re}\langle u_j,\eta_j\rangle/\|u_j\|^2$ after Fourier projection onto internal harmonic j and summation along W. Then $Y_j$ is the derivative of that harmonic's transverse intensity centroid with respect to the initial signed displacement of one packet. This follows by integrating $2\alpha y^2 G^2$ in y. The imposed impact offset is twice that displacement.

We record normalized spatial amplitude and the ratio of $\sqrt{\|\eta\|^2+\|\dot\eta\|^2}$ to its initial value. This combined measure assigns unit weight to the velocity in model units. It is not an energy or an invariant growth rate. To check what part of N = 1 can be explained by displacements and transverse phase gradients, remove the complex best-fit multiple of each of the two instantaneous Fourier profiles from the corresponding perturbation. The residual norm is reported relative to the perturbation norm at that time. Higher internal harmonics remain in the residual.

## Which perturbation grows?

The relative translation is the strongest of these five seeds. The packets bend toward one another and pass through the transverse symmetry plane. This produces a growing separation from the unperturbed trajectory. The two tested width seeds show much less growth.

| Order and seed | Combined ratio at time 24 | Time 48 | Time 72 |
|---|---|---|---|
| 1, opposite displacements | 1.068 | 1.111 | 2.144 |
| 2, common width | 0.887 | 0.779 | 0.918 |
| 2, opposite widths | 0.784 | 0.778 | 0.726 |
| 3, opposite | 1.022 | 1.062 | 1.117 |

At spacing 1/4, the relative centroid responses began at +1 and −1. By time 48 they were −0.659 and +0.379. At time 72 they reached −2.057 and +1.562. After removing the two shifted and phase-tilted profiles the residual was 35.1 percent of the field perturbation norm, or about 12.3 percent of squared norm. The common translation agreed with the background to relative norm error below $2\times10^{-14}$. The largest sampled combined ratios for either order-two seed and the order-three seed were below 1.016 and 1.151 respectively. These data show finite sensitivity to alignment. They cannot distinguish sustained exponential growth from growth due to outgoing velocity differences. They do not establish stability against all perturbations.

## Controls

Use nearest-neighbor axial spacing h, internal spacing $h^2$, circle length 12, step $h^2/4$ and zero endpoints at ±44. Advance the background and all five perturbations simultaneously with leapfrog and second-order Taylor startup. Sample every unit time. At h = 1, 1/2, 1/3 and 1/4, the final combined ratios for opposite offsets were 2.0250, 2.0960, 2.1306 and 2.1437. At h = 1/3 isolated launches gave 0.99983 and 0.99974. At h = 1/2 halving the time step reduced the ratio by about 0.00305. Moving the walls to ±54 changed it by less than $6\times10^{-9}$. Changing the intensity floor from $10^{-90}$ to $10^{-20}$ changed it by less than $10^{-10}$. At h = 1/4 the relative sampled background energy drift was below $1.9\times10^{-7}$ and charge drift below $2\times10^{-13}$.

We also integrated the full nonlinear field with one transverse direction free and the other held Gaussian. For this check the axial and transverse boundaries are at ±32 and ±14. Launch with transverse coordinates ±b/2. Divide each measured transverse centroid at time 48 by b/2. At h = 1/2 the tangent calculation gives −0.6217 and +0.3493. The nonlinear calculation gives −0.6186 and +0.3468 for b = 0.2 and −0.6245 and +0.3516 for b = 0.1. At spacing 2/3 and b = 0.2 it gives −0.5893 and +0.3240. Differences can arise from the discretized transverse coordinate, small offsets and box size. The finite-offset comparison checks the sign and approximate magnitude of deflection.

Run python3 run.py with tangent.cpp and direct.cpp using a C++17 compiler. All 13 tangent calculations and three direct checks reproduced byte-for-byte. The key n is the inverse spacing for the tangent runs, mode 2 denotes a collision and modes 0 and 1 denote isolated controls.
