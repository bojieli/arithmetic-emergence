# Can a bound pair carry the same relativistic phase clock in all three directions?

Yes for a particular scaling of a new second-order wave equation. At target speed 0.8, the largest discrepancy between the moving phase rate and the special-relativistic prediction at the measured group speed fell from 0.01824 to 0.0000226 over five halvings of the spacing. One calibration covered seven distinct internal harmonics, three axes and an oblique direction. The internal phase that obstructed single-mode transport in round 14 survives here as a rest-frequency difference.

This model assumes two constituents, contact attraction, a field on two-body configuration space, second-order time and a shared energy subtraction. The tests concern narrowband motion of a bound relative state. They establish neither a dynamically produced local apparatus nor three-dimensional relativistic symmetry of the full microscopic theory.

## One common calibration

At fixed p = 12 let the constituents carry opposite internal harmonics r and −r. Write $B=2\pi r/12$. Each particle hops with unit amplitude along three axes. Their Y hops have opposite magnetic phases, and they attract by U when they coincide on the same base site. As in round 15, simultaneous translations commute. For dimensionless center momentum K, separation d and relative wave function g the exact fiber Hamiltonian is
$$
\leftH_r(K)g\right (`d`)=-\sum_{i=x,y,w}t_i(d)\,[g(d+e_i)+g(d-e_i)]-U\delta_{d0}g(0)
$$
where the left side denotes the action on g and
$$
t_x=2\cos[(K_x-Bd_y)/2],\quad
t_y=2\cos[(K_y+Bd_x)/2],\quad
t_w=2\cos(K_w/2).
$$
Let $E_r(K)$ be its lowest eigenvalue. There is exactly one bound level below −12 for U > 12 by the rank-one attractive perturbation and the contact trial state. We take a single reference $E_* = E_0(0)$ at each chosen U. Since $|t_i|\le2$, replacing g by its absolute value and all hopping coefficients by two can only lower the energy. Thus **every** harmonic and momentum obeys $H_r(K)\ge E_*$.

Instead of first-order evolution use the same second-order operator on every harmonic,
$$
\Phi_{tt}+\left[I+\frac{U}{2h^2}(H-E_* I)\right]\Phi=0,\qquad U=8/h .
$$
The common rest offset one is fixed in physical units. The shared reference subtraction depends on U and diverges upon refinement. The previous inequality guarantees stable real frequencies, with squared frequencies at least one. This form imposes a common time normalization through the leading hopping coefficient. No rest energies or propagation speeds are fitted to individual sectors.

## Why a mass splitting survives while the mobility becomes isotropic

The bound-state equation can be expanded in closed walks. If T denotes positive-sign hopping, $s=-E_r(K)$ satisfies $1=U\langle0|(s-T)^{-1}|0\rangle$. Odd walks do not return. With $M_j=\langle0|T^j|0\rangle$,
$$
E_r(K)=-U-M_2/U-C_4/U^3+O(U^{-5}),\qquad C_4=M_4-2M_2^2.
$$
Two hops give $M_2=4(3+\sum_i\cos K_i)$ independent of the internal phase. Four hops give $C_4(0)=288-128(1-\cos B)$ from the squared norm of $T^2|0\rangle$. To see the phase dependence, the paths to each of the four XY corners have combined amplitude $8\cos(B/2)$ at K = 0. The remaining endpoints are independent of B. The mixed XY contribution therefore changes by $256(\cos^2(B/2)-1)$. By inversion symmetry $C_4(K)=C_4(0)+O(|K|^2)$. These expansions and their momentum derivatives are controlled for large U by the uniform hopping norm bound 12 and the isolated contact level.

For fixed physical momentum k, $K=hk$. On the bound branch the frequency obeys
$$
\omega_r(k)^2
=1+|k|^2+\frac{64(1-\cos B)}{U^2 h^2}
+O(h^2|k|^4+|k|^2/U^2+1/(U^4 h^2)).
$$
Thus with $U=8/h$,
$$
\omega_r(k)^2=m_r^2+|k|^2+O(h^2),
\qquad m_r^2=2-\cos(2\pi r/12).
$$
Here mass labels the rest frequency in units with limiting speed one. The velocity and phase at the moving center are
$$
v=\nabla_k\omega,\qquad
R=\frac{\omega-k\cdot v}{\omega_r(0)}
=\sqrt{1-|v|^2}+O(h^2).
$$
The error statement is for bounded physical momenta. It does not extend to arbitrary wavelengths.

The power of the binding law is consequential. If U grows faster than $1/h$, the masses coalesce. Slower diverging U makes the nonzero harmonics infinitely heavy in the same physical units. With $U=a/h$ the coefficient of the splitting is $64/a^2$. The choice a = 8 fixes the scale of splitting and is an input. At U = 1024 the r = 6 squared rest frequencies are 32770.5 for $U=8/\sqrt h$, 3.00009 for $U=8/h$, and 1.01563 for $U=8/h^2$. These controls reuse the same unscaled bound levels with the corresponding different physical h.

## What the numerical tests measure

At h from 1/4 to 1/128 in powers of two we solved the unexpanded relative Hamiltonian for r = 0 through 6. The remaining sectors are conjugate. We chose momenta from the predicted limiting masses and the two target speeds β = 0.6 and 0.8,
$$
k=\frac{m_r\beta}{\sqrt{1-\beta^2}}\,n,
$$
where n is an axis or $(1,2,2)/3$. The group velocity uses the expectation of the exact hopping derivative,
$$
v=\frac{U}{4h\omega}\langle g,\nabla_K H\,g\rangle .
$$
For each simulated clock the rest frequency in R is the corresponding actual zero-momentum frequency. Normalizing each clock by its own stationary oscillation does not alter the shared microscopic operator.

* At target 0.8, h = 1/4 gave rates 0.60028–0.64233. At 1/128 the rates were 0.6000002–0.6000429. The largest norm of the velocity error against the target vector fell from 0.04924 to 0.00004915. Comparing R with the rate at the actual speed isolates phase error from the launch error. Its maximum over 28 preparations fell through 0.0182444, 0.0054456, 0.0014248, 0.0003603, 0.00009034 and 0.00002260.
* At target 0.6 the final rates were 0.7999974–0.8000117. The largest discrepancy against the actual-speed prediction was 0.00000536.
* The largest relative rest-frequency error decreased from 1.82% to 0.00172%. At the finest grid the seven measured masses were 1.000000, 1.064888, 1.224761, 1.414238, 1.581166, 1.692961 and 1.732077.

The shift is essential in second-order time evolution. Replacing $-E_*$ by just $U+24/U$ would leave the neutral squared frequency approaching $1-288/128=-1.25$. That field is unstable. Including one more common term $288/U^3$ gives a neutral squared frequency ranging from 0.93396 to 0.99994 in these tests. The exact shared reference removes the residual drift. In the refinement limit the probability of coincident sites approaches one and the physical constituent separation tends to zero. This construction produces a pointlike bound band in that limit.

## Reproducibility

Run python3 run.py with a C++17 compiler. The 378 relative-coordinate solves use cubes of radius 11, 9 and 7 as U increases. We normalize the amplitude at contact to one during iteration and compute the binding shift $-E-U$ from its neighboring amplitudes. This avoids subtracting two large energies dominated by U. We check the norm residual inside the cube and the contribution of the first exterior shell for a zero extension. The estimated velocity-component contribution from imperfect eigenvectors is below $3\times10^{-11}$ using twice the derivative norm times the residual divided by the bound-state separation from −12, with the frequency conversion factor. This excludes rounding and evaluation of the frequency prefactor. Swapping X and Y agrees within $10^{-8}$. The code uses a spectral group-velocity calculation. It does not simulate finite-amplitude packets, the generation of a bound pair, or interactions between separate pairs.
