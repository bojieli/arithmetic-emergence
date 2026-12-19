# Nonlinear transfer between internal Fourier harmonics

**A small one-sided perturbation of the resting clock grows into a large population of other harmonics for the first harmonic without the central spring and for the second harmonic with that spring.** The first harmonic with the spring stays close to the initial harmonic through time 520. The two growing cases subsequently transfer appreciable amplitude back. The test measures spectral redistribution. A topological change of degree on a particular internal loop would require a separate phase and zero-crossing measurement.

## Equations and initial data

In symmetric gauge the two horizontal derivatives on the continuous internal circle are $\partial_x-(y/2)\partial_z$ and $\partial_y+(x/2)\partial_z$ with $z$ of period 12. Their squared sum contributes a mixed angular derivative which vanishes for axisymmetric data. Write $\rho^2=x^2+y^2$, $k=\pi/6$, $\theta=kz$ and $\alpha=0.1$. Factor out the common axial Gaussian $\exp(-\alpha w^2/2)$. The axial quadratic potential cancels against its logarithm. For central derivative coefficient s the exact reduced equation is
$$
U_{tt}=U_{\rho\rho}+\rho^{-1}U_\rho+
k^2(s+\rho^2/4)U_{\theta\theta}-(1.1-\alpha\log |U|^2)U .
$$
This retains arbitrary radial structure and the full nonlinear coupling of internal harmonics. It restricts external angular and axial oscillator indices to $m=\ell=0$. A growing solution within this invariant class is evidence against general linear stability, while a bounded test here leaves other channels open.

For $B=kr$, $\beta=(\alpha+\sqrt{\alpha^2+B^2})/2$, $\omega^2=1.1+2\beta+sB^2$, initialize
$$
U(0)=G(e^{ir\theta}+\epsilon e^{i(r+1)\theta}),\qquad
U_t(0)=i\omega U(0),\qquad G=e^{-\beta\rho^2/2}.
$$
Only the upper partner is seeded. The perturbed field uses the carrier radial shape and velocity, with no unstable eigenvector supplied. The first variation of the logarithmic force couples the upper perturbation to its reflected partner at $r-1$. In the two growing cases the unseeded partner's norm relative to the initial carrier reaches 0.00554 and 0.00152 respectively at time 220 for $\epsilon=10^{-5}$.

## Observations and spectral predictions

Use $\|f\|^2=\int_0^\infty |f|^2\rho\,d\rho$ for radial functions and Fourier coefficients averaged over the internal circle. Define
$$
S^2=\sum_{j\ne r}\|U_j\|^2/\|G\|^2,\qquad
P=\sum_{j\ne r}\|U_j\|^2/\sum_j\|U_j\|^2.
$$
S is an amplitude and P is a fraction of squared field norm. Potential energy is nonlinear and has no such additive Fourier partition. The fitted rate is the least-squares slope of $\log S$ over the indicated window sampled every two time units. The linear predictions are supplied independently by the round 34 mixed-harmonic eigenproblem and do not enter the dynamics.

| r | s | Predicted growth | Fit 100–220 | Fit 140–240 | First P above 1% | Maximum P |
|---:|---:|---:|---:|---:|---:|---:|
|1|0|0.03155318|0.03155194|0.03155409|304|0.749118|
|1|1|none detected|0.00072468|−0.00062906|none|1.701e−10 or less|
|2|1|0.02536488|0.02536970|0.02536665|376|0.576365|

This table uses $\epsilon=10^{-5}$ and the finest internal grid for each case. In the control the slopes change sign between windows and the side amplitude stays below $1.31\epsilon$. A small positive finite-window slope alone would be misleading. The two large peaks occur at times 390 and 472. By time 520 the respective fractions fall to 0.13733 and 0.14385. This evolution gives no evidence of irreversible decay.

On the baseline grid increasing the seed tenfold moved the 1% crossing from 304 to 230 and from 376 to 286. The shifts of 74 and 90 agree within the sampling interval with $\log(10)/\gamma$ of approximately 73.0 and 90.8. The first-harmonic spring control instead increased its maximum P by a factor of 100, consistent with a bounded response proportional to seed amplitude. In the zero-seed controls peak P stayed below $1.4\times10^{-15}$. The exactly pure mode is invariant analytically even when unstable.

## Numerical method and limitations

Run Python 3 on run.py with a C++17 compiler. It compiles field.cpp in a temporary directory and runs 23 cases. The radial grid has step h and zero continuation from radius R. At positive $i=\rho/h$ the dimensionless stencil for the radial Laplacian has center −5/2, nearest-neighbor coefficients $4(1\pm1/(2i))/3$ and next-neighbor coefficients $-(1\pm1/i)/12$. At zero use $-7U_0+8U_1-U_2$. Divide all by $h^2$. The interior formula is fourth order for smooth solutions away from the origin. The origin is second order. This choice gives exact spatial self-adjointness for the discrete radial weights $w_i=i$ for positive i and $w_0=1/12$, apart from a common $h^2$.

The internal Fourier differentiation matrix uses the exact continuum symbol for retained harmonics. The logarithmic force is computed in physical space with squared-modulus floor $10^{-220}$. The simulation allows nonlinear aliasing. Time integration is a symmetric fourth-order composition of three drift-kick-drift steps with coefficients $c,1-2c,c$, $c=1/(2-2^{1/3})$. For acceleration F the monitored twice-energy and charge use spatial sums of $|U_t|^2-\mathrm{Re}(\bar U F)+\alpha|U|^2$ and $\mathrm{Im}(\bar U U_t)$ divided by the carrier normalization. Across the runs sampled relative energy drift stayed below $1.2\times10^{-7}$ and relative charge drift below $4.4\times10^{-14}$.

Baseline resolution is 16 internal points, $h=1/8$, step 1/40 and R=12. At step 1/80, halving h or increasing R to 16 separately changed each growing case's 140–240 slope by less than $2\times10^{-8}$. For the first harmonic without spring the outer three Fourier bins can reach 0.38% of squared field norm at baseline resolution, so late behavior is more sensitive to angular resolution. Increasing the internal grid from 32 to 64 and reducing the timestep from 1/80 to 1/96 changed maximum P by less than $2.7\times10^{-6}$ in both growing cases. The outer-bin fraction stayed below $6.0\times10^{-9}$ at 64 points. These are empirical resolution checks. They do not bound all continuum errors.

In results.json each configuration gives r, s, ε, internal grid size, inverse radial spacing, inverse timestep, R and end time. Trace columns are time, S, upper and lower partner amplitudes relative to the carrier, P, outer-bin fraction, twice-energy and charge. Slopes store the two S fits followed by the lower-partner fit over 100–220.
