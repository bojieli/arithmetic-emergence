# Do boosted Gaussian clocks give reciprocal Doppler shifts?

With a prescribed unit-speed signal link, the clock simulations approach reciprocal Doppler shifts for fixed harmonics. A sequence of increasingly high harmonics with only about 2.5 sites per carrier wavelength fails this test. The clock motion and phase come from the nonlinear wave equation. The communication link is an analytic diagnostic, so this comparison gives a second interpretation of the time dilation error rather than independent evidence for relativity.

## Equation, boost and phase measurement

Keep the round 20 logarithmic clock with $\alpha=0.1$, a transverse Gaussian in two continuous directions, and one harmonic r on the circle of period $p=12/h^2$. The exact axial reduction, with a nearest-neighbor base discretization, is
$$
u_{tt}=\Delta_h u-(\omega_r^2-\alpha-\alpha\log |u|^2)u,\qquad
\omega_r^2=1+3\alpha+4\sin^2(\pi r/p)/h^4.
$$
On a continuous axis the moving solution at speed v is
$$
u=\exp[-\alpha\gamma^2(x-vt)^2/2+i\omega_r\gamma(t-vx)],\qquad
\gamma=(1-v^2)^{-1/2}.
$$
The real and imaginary parts after substitution vanish separately. This boost is a symmetry supplied by the continuous axial equation. We initialize the lattice using that solution and its time derivative at t = 0 and subsequently evolve without forcing. We do not fit the speed or impose the subsequent trajectory.

Use the charge centroid X from weights $\mathrm{Im}(\bar u_i\dot u_i)$. To measure a rapidly winding phase, first estimate the phase increment $g=\arg\sum_i u_i\bar u_{i-1}$. Unwrap the argument of $\sum_i u_i|u_i|\exp[-ig(i-X/h)]$ using centered site indices. Removing the local phase slope prevents cancellation in the sum. The smallest magnitude of this signal divided by total intensity exceeded 0.975. Measurements use intervals h/4. The average speed s is the centroid displacement over eight time units divided by eight. The clock rate R is the average phase rate divided by the resting rate measured on the same grid for that harmonic.

## Reciprocity diagnostic

For unit-speed signals in the lattice frame, a receding moving emitter whose clock advances at relative rate R produces received frequency ratio $D_E=R/(1+s)$. Interchanging the roles of emitter and receiver gives $D_R=(1-s)/R$. These formulas use emission and reception intervals matched to the observed motion. Their equality requires $R^2=1-s^2$. The unit-speed link assumes negligible delay at both endpoints and no dispersion. This calculation uses no simulated electromagnetic emission.

At launch speed 0.8 for r = 0, 1, 3 and 6, the largest absolute errors in R against $\sqrt{1-s^2}$ were 0.08065, 0.02175, 0.01145 and 0.00336 for spacings 1/2, 1/4, 1/8 and 1/16. The maximum discrepancy between the two Doppler ratios fell from 0.11588 to 0.00377. The simulation also includes launch speed 0.6 and rest.

## Remaining close to the spatial cutoff

With $r=\mathrm{round}(3.6/h)$, the dimensionless carrier increment $q=h\gamma v\omega_r$ stays near 2.51 for a nominal 0.8 boost. This is a different sequence of physical states from fixed r. It cannot test convergence of a fixed finite-frequency clock. At h = 1/16, r = 58, q = 2.53103, the centroid speed is 0.21578, the clock rate is 1.12977 and the discrepancy between the Doppler ratios is 0.23512. The clock runs faster despite its motion.

The continuum boost can inject negative-frequency contamination on a discrete lattice. As a control, keep the same initial envelope and slope but replace the initial carrier frequency by $\Omega=\sqrt{\omega_r^2+4\sin^2(q/2)/h^2}$ and the initial envelope translation speed by $\sin(q)/(h\Omega)$. This is a discrete carrier approximation. The corrected launch gives speed 0.21300, R = 1.13360 and Doppler ratios 0.93455 and 0.69425. The mismatch persists. In the high-frequency limit the spatial difference symbol is no longer quadratic, and the carrier frequency and group speed no longer obey the continuum relation.

## Reproduction

Run python3 run.py with a C++17 compiler. The 78 simulations use a zero-boundary axis [−36,36] with RK4 step h/32, a logarithm floor at $10^{-110}$ and selected h/64 checks. The output field div records the inverse step fraction, with −32 for the alternate near-cutoff preparation. Across time-step pairs the rate changed by less than $2\times10^{-7}$ and the maximum relative endpoint energy drift across all runs was below $2.1\times10^{-5}$. These are finite-duration axial simulations. No claim about stability to transverse or mixed-harmonic perturbations follows.
