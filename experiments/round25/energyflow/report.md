# How much energy reaches the sum harmonic?

The nonlinear force does measurable work on the sum harmonic. Across four pairs in this test, the largest sampled sum energies amount to 1.49 to 10.95 parts per million of the initial total. Most of the energy in newly occupied harmonics goes elsewhere. Detecting a sum signal and efficiently delivering energy to that output are distinct tests.

## Field and energy convention

Use the round 21 Gaussian subsystem with complex field $e^{-0.1|x|^2/2}u_j(t)$ on three continuous axes and a periodic ring of $n$ internal sites. All internal modes evolve. Write $h=12/n$, $a=0.1$, $b=1.3$ and $p=\dot u$. The exact reduced equation is

$$
\dot p_j=(u_{j+1}+u_{j-1}-2u_j)/h^2-bu_j+a u_j\log |u_j|^2 .
$$

The last term is zero at zero amplitude by continuity. Let $U_k,P_k,F_k$ be the Fourier coefficients of $u,p,a u\log|u|^2$, normalized by averaging against $e^{-2\pi i k j/n}$. Write $w_k^2=b+4\sin^2(\pi k/n)/h^2$ and $\rho=|u|^2$. The quadratic oscillator energies and the collective interaction energy are

$$
H_k=\tfrac12(|P_k|^2+w_k^2|U_k|^2),\qquad
V=\tfrac a2\langle\rho(1-\log\rho)\rangle .
$$

Angle brackets mean the site average. After dividing out the spatial Gaussian norm squared, $E=\sum_k H_k+V$ and $Q=\langle\operatorname{Im}(\bar u p)\rangle$ are conserved. Differentiation gives

$$
\dot H_k=\operatorname{Re}(\overline{P_k}F_k),\qquad
\sum_k\dot H_k=-\dot V .
$$

This gives a signed work measurement independent of subtracting endpoint energies, using the same simulated trajectory. It cannot identify a unique donor for each receiver. In particular the pump and interaction can both supply energy.

## Test and results

Launch $U_0=1$, $U_r=U_s=0.1$ and $P_k=i w_k U_k$, with all other coefficients zero. The pump is neutral in winding and carries phase charge. Count energy in all labels outside $\{0,r,s\}$ by subtracting these three contributions from the quadratic energy computed in site coordinates. Negative labels are distinct in this complex field. Sample every 0.25 through time 24. For each pair choose the time maximizing $H_{r+s}$ on that grid. The following are the results for 384 sites.

* For 1 and 2 at time 11, the sum receives 10.95 parts per million of the initial total and 0.512% of the quadratic energy in new labels.
* For 1 and 4 at time 23.25, those fractions are 9.27 parts per million and 0.197%.
* For 2 and 3 at time 5.5, they are 2.88 parts per million and 2.11%.
* For 3 and 5 at time 22, they are 1.49 parts per million and 4.89%.

For 1 and 4 the pump loses 0.0119184 and the interaction loses 0.0013077 by the peak. The two inputs together **gain** 0.0065380. Labels −1 and −4 gain 0.0066565, while label 5 gains only 0.00001317. Thus the inputs can gain energy at the same time as their sum. In every pair some quarter-unit intervals have negative work on the sum. The signal can decline again.

The early scaling follows from expanding the force around the unit pump. If $u=1+z$, then

$$
u\log |u|^2=z+\bar z+z^2/2+z\bar z-\bar z^2/2+O(|z|^3).
$$

For two distinct positive labels of amplitude $\epsilon$, the negative input labels appear in the force at first order. The sum receives $a\epsilon^2$ to leading order, so its initial energy grows as $a^2\epsilon^4 t^2/2$. For 1 and 4 with 192 sites, doubling the amplitude from 0.025 to 0.05 and then to 0.1 multiplies the energy at time 0.25 by approximately 16 each time. At amplitude 0.1, the short-time estimate is $3.125\times10^{-8}$ against $2.928\times10^{-8}$ measured.

## Controls and limitations

For 1 and 4 on 192 sites the peak is $1.325\times10^{-5}$. Removing either the pump or the logarithmic force reduces it below $3\times10^{-30}$. Without the pump, labels congruent to 1 modulo 3 stay in that class by translation and phase symmetry, excluding 5. With the pump and only input 4 the peak is below $2\times10^{-30}$. With only input 1 it is $3.19\times10^{-15}$, consistent with a weak higher harmonic. Common initial velocity $p=i w_0 u$ instead gives $7.00\times10^{-6}$ with both inputs. Launch codes 0, 1, 2 and 3 respectively mean ordinary launch, common velocity factor, omitted first input and omitted second input. In omission controls the denominator for new labels always excludes the same three nominal slots.

Shifting the quadratic coefficient by $c=\pm1$ adds $c|U_k|^2/2$ to each mode and subtracts $c\langle\rho\rangle/2$ from the interaction, keeping the field equation and total energy unchanged. At the original peak times on 384 sites the largest sum share of new quadratic energy stays below 5.5% for either split. Exact percentages depend on that convention.

Run `python3 run.py` with a C++17 compiler. The solver uses fourth-order symmetric Yoshida steps of size $h/d$ with $d=8$ and integrates target power by composite Simpson quadrature. Across the four finest runs the maximum sampled absolute work discrepancy is below $5.1\times10^{-14}$, relative total energy drift below $5.5\times10^{-13}$ and absolute charge drift below $6\times10^{-15}$. The pump-free control has larger relative energy drift of $1.75\times10^{-8}$ near field zeros. Halving the time step at 192 sites leaves all four peak energies unchanged to five significant digits. Refining from 192 to 384 sites changes them by less than 1.5% relative to the finest values. The coarsest grid changes which local peak wins for 3 and 5. These finite-time results cover stationary spatial envelopes with no momentum tuning. They place no general bound on resonant transfer in a propagating field.
