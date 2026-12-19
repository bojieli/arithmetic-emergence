# Does the local Gaussian estimator transfer to a different lattice operator?

With the same detector spacing and no refit, the median velocity error fell to $8.54\times10^{-7}$ on the finest fourth-order grid. Three of 45 preparations still gave the wrong direction. A second phase measurement across half the distance fixed those errors and lowered the worst velocity discrepancy from 1.46 to 0.0000858. This is a test across operators on a known family of Gaussian initial conditions.

## Frozen protocol

Use $\alpha=0.1$ and $C=1.3+4h^{-4}\sin^2(\pi r h^2/12)$. The code evolves the axial single-harmonic reduction
$$
u_{tt}=(\Delta_h-h^2\Delta_h^2/12)u-(C-\alpha-\alpha\log|u|^2)u .
$$
The transverse Gaussian is constrained. The operator in round 31 used only $\Delta_h$. The present test uses the longer-range operator from round 30, an independent symmetric fourth-order time integrator, and a shorter domain extending 24 units each way. The field vanishes at its outer two sites on each side.

Use all combinations of labels 0, 1, −2, 3 and 5, speeds −0.6, 0.2 and 0.8, and amplitudes 0.5, 1 and 1.5. Initialize the continuum moving Gaussian centered at −4v, so its predicted crossing is at time four. With $\gamma=(1-v^2)^{-1/2}$, $W_0^2=C-\alpha\log A^2$ and $q_0=\gamma vW_0$, the initial field is $A\exp[-\alpha\gamma^2(x+4v)^2/2-i q_0(x+4v)]$ and its time derivative multiplies it by $\alpha\gamma^2v(x+4v)+i\gamma W_0$.

We freeze the amplitude estimator of round 31. At time four it receives the label, spacing, the magnitude a at zero and $q=\arg[u(-1/2)\overline{u(1/2)}]$ in the principal range. Define $W^2=C-\alpha\log a^2$ and $F=\sqrt{W^2+q^2}$. Its predictions are
$$
V=q/F,\qquad \dot\phi=W^2/F,\qquad E=a^2(F/W)(W^2+\alpha/2),\qquad Q=a^2 W.
$$
No launch speed or amplitude enters these predictions. The estimator knows the harmonic, nonlinear coefficient and continuum Gaussian family. It is not trained on hidden signals, noise or mixtures in this test.

## What is measured

Velocity is the charge-centroid displacement over times 4 to 8 divided by four. The phase rate uses unwrapped charge-centered phase in that same interval after removing the mean spatial phase slope. The charge is $h\sqrt{\alpha/\pi}\sum_j\mathrm{Im}(\bar u_j\dot u_j)$ at time four. At time eight the energy is
$$
E=\frac{h}{2}\sqrt{\frac{\alpha}{\pi}}\sum_j
\left(|\dot u_j|^2+|D_+u_j|^2+\frac{h^2}{12}|\Delta_h u_j|^2+
(C-\alpha\log |u_j|^2)|u_j|^2\right).
$$
Charge and energy remove the same Gaussian normalization as round 31. At time four we also measure instantaneous centroid velocity J directly from the exact discrete continuity equation. Writing $M=\sum_j\mathrm{Im}(\bar u_j\dot u_j)$,
$$
J=-\frac{1}{hM}\sum_j \sum_{l=1,2} l c_l\,\mathrm{Im}(\bar u_j u_{j+l}),
\qquad c_1=4/3,\qquad c_2=-1/12.
$$
The factor l measures how far that contribution moves charge. Dropping the second-neighbor term and replacing the first coefficient by one gives a deliberately mismatched current.

At launch the Gaussian predicts J by summing $l c_l\sin(lq_0h)\exp[-\alpha(\gamma lh)^2/4]/(h\gamma W_0)$ over both offsets. This formula uses continuum Gaussian overlap integrals, accurate here because the envelopes are well sampled. It matched the discrete current to within $1.8\times10^{-15}$ in these launches. The leading effect of the carrier is a sine response. Combining both offsets cancels the quadratic-in-h error of the nearest-neighbor current.

## Separating the failures

Velocity and J use absolute errors. Rates, energy and charge use fractional errors. Across all 45 preparations at h = 1/16 the median errors were $8.54\times10^{-7}$ for velocity, $8.39\times10^{-7}$ for J, $6.49\times10^{-7}$ for phase, $4.20\times10^{-7}$ for energy and $3.03\times10^{-7}$ for charge.

For r = 5 at speed 0.8, all three amplitudes have $q_0>\pi$. The fixed physical baseline of one unit aliases the slope even as the simulation grid is refined. At h = 1/16 this produced worst discrepancies of 1.45973 in velocity and 21.31% in energy. Label and amplitude remain known, so the charge inference is largely unaffected.

A separate control observes $q_s=2\arg[u(0)\overline{u(1/2)}]$ and selects the lift of q by an integer multiple of $2\pi$ nearest $q_s$. This adds one phase reading. The control changes exactly three cases at each spacing. The worst velocity error across all 45 preparations then falls through 0.21016, 0.01950, 0.001341 and 0.0000858 as h halves from 1/2 to 1/16. At the finest spacing the worst relative energy and phase discrepancies are 0.00003153 and 0.00015438. This fix still requires the shorter baseline to resolve the phase.

To isolate grid effects, consider only the 42 cases with $|q_0|\le\pi$. At the finest spacing the maximum measured speed difference from the intended launch was 0.00002093. The instantaneous current differed from launch by at most 0.00002074. Using the mismatched current instead raised the latter to 0.003825. The largest absolute error between the frozen velocity prediction and later measured speed was 0.00002103. For energy, the maximum numerical energy shift relative to the intended continuum launch was 0.00000339. The shift in reconstructed energy from the local detector relative to that launch reached 0.00000580. The final prediction discrepancy reached 0.00000919. These comparisons distinguish finite-grid motion, the choice of current and sampling a slightly distorted wave at the predicted crossing time.

## Reproduction

Run python3 run.py with a C++17 compiler. The script uses a symmetric composition of leapfrog steps with sizes proportional to $w,1-2w,w$ where $w=1/(2-\sqrt[3]2)$. The full step is h/24. At h = 1/16, fifteen amplitude-one runs were repeated at h/48. The maximum change in velocity, phase rate, energy, charge or current was below $1.63\times10^{-8}$ in absolute units. The largest fractional difference between initial and final energies across all 195 runs was below $1.25\times10^{-7}$. The results file contains the frozen predictions, measurements and shorter-baseline control.
