# How much of a moving clock must an observer measure?

Integrating the whole Gaussian clock on a simultaneous laboratory slice gives the expected relativistic energy and momentum. A detector surrounding half the resting energy gave apparent excesses of 2.42 percent in energy and 3.78 percent in momentum in one stationary example. Boundary stresses account for both. During internal oscillations, using the wrong time slice can produce a 22.09 percent error even with effectively complete coverage.

## Field and stress

Take the continuum logarithmic rotor of round 18. Use dimensionless units with speed one. In rest coordinates $(T,X,y,z)$ and internal position s the field is
$$
\phi=A(T)\exp[-\alpha(X^2+\rho^2)/2+i k s],\quad
\rho^2=y^2+z^2,\quad \alpha=0.1,\quad k=2\pi r/12.
$$
The exact reduction from round 19 gives $A''=-(1+3\alpha+k^2-\alpha\log |A|^2)A$. Initialize $A=1$. Steady rotation uses $A'=i\omega$ with $\omega^2=1+3\alpha+k^2$. Breathing launches use $A'=0.2+0.73 i\omega$, exciting a changing amplitude at constant spatial width. We enforce a single internal harmonic throughout. In particular an r = 3 launch cannot reveal instability to other harmonics in this test.

Write $G=\exp[-\alpha(X^2+\rho^2)]$, $U=|A|^2$, $D=\mathrm{Re}(\bar A A')$, $V=(1+k^2+\alpha-\alpha\log U)U$. Per unit s, the rest energy density e, axial momentum density S and axial pressure p satisfy
$$
e/G=\tfrac12(|A'|^2+V)+\alpha^2(X^2+\rho^2)U,\quad
S/G=\alpha X D,\quad
p/G=\tfrac12(|A'|^2-V)-\alpha^2\rho^2 U .
$$
The radial energy flux and radial current of axial momentum are $\alpha\rho D G$ and $\alpha^2 X\rho U G$. The two conservation equations are the divergences of these energy and momentum currents. All reported integrals divide by $C=(\pi/\alpha)^{3/2}$. The complete rest energy in these units is $\tfrac12(|A'|^2+(\omega^2+\alpha-\alpha\log U)U)$.

## Compare slices before comparing energies

Let $v>0$ denote the speed of the clock in the laboratory, $\gamma=(1-v^2)^{-1/2}$. A laboratory slice at $t=\gamma T_0$ samples the rest clock at $T=T_0-vX$ with $dx=dX/\gamma$. The measured cylinder is $|X|\le X_0,\ \rho\le R_0$ in rest coordinates, hence half-length $X_0/\gamma$ in the laboratory. We compare corresponding moving apertures. For a fixed lab aperture the addressed material would differ.

The direct calculation evaluates the local energy and momentum from the field derivatives $\phi_t=\gamma(\phi_T-v\phi_X)$ and $\phi_x=\gamma(\phi_X-v\phi_T)$. Thus the laboratory energy uses the canonical positive kinetic and gradient terms plus the logarithmic potential. The axial momentum density is $-\mathrm{Re}(\bar\phi_t\phi_x)$. The internal momentum density uses $\phi_s$ in place of $\phi_x$. All transverse Gaussian integrals reduce exactly to the disk integrals of G and $\rho^2G$. Only X requires quadrature.

For a separate conservation check let $E_0$ be energy in the rest cylinder at $T_0$. The rest momentum there is zero by reflection. Write $F_E,F_P$ for the respective outward energy and momentum fluxes integrated over the boundary at each X from $T_0$ to $T_0-vX$, with signed limits. For example the end faces contribute the integral of outward S and p. The side uses the two radial currents. Conservation gives the tilted-slice components
$$
\int_{T_0-vX}(e+vS)\,d^3X=E_0-F_E,\quad
\int_{T_0-vX}(S+vp)\,d^3X=-F_P
$$
with the common division by C understood. These predict
$$
E_{\mathrm{lab}}=\gamma(E_0-F_E-vF_P),\qquad
P_{\mathrm{lab}}=\gamma(v(E_0-F_E)-F_P).
$$
In the code $F_E$ and $F_P$ are sums of the corresponding end and side fields. Time integration uses $U'=2D$ and $p/G=D'/2+(\alpha-\alpha^2\rho^2)U$. The solver carries an extra primitive of U to evaluate the fluxes. In the infinite-volume limit the Gaussian tails remove both fluxes. The resulting energy and momentum transform as a four-vector even when integrated instantaneous rest pressure is nonzero.

## Observations and controls

Use r = 0, 1, 3 and v = 0.3, 0.8. Compare steady rotation at $T_0=0$ and breathing at $T_0=0,1.7,4.2$. Each launch uses five apertures with $(X_0,R_0)\sqrt{\alpha}$ equal to (1,1), (6,1), (1,6), (2,2) or (6,6).

* At (6,6) the largest relative errors against $\gamma E_0$ and $\gamma v E_0$ were below $10^{-11}$. The internal momentum agreed with its unchanged rest value $-k\,\mathrm{Im}(\bar A A')$ within $9\times10^{-12}$ of total rest energy. On the breathing r = 0 solution at $v=0.8,T_0=1.7$, evaluating the boosted density at one common rest time instead would overestimate energy by 22.09 percent. This shortcut misses the changing phase of the breathing cycle across the laboratory slice.
* For steady rotation at r = 1 and v = 0.8, aperture (1,1) captures 50.55 percent of rest energy. The measured momentum exceeds $\gamma v E_0$ by 3.78 percent and energy exceeds $\gamma E_0$ by 2.42 percent. The signed momentum flux through the ends is −0.01222, and that through the side is −0.01258. Aperture (1,6) captures 82.99 percent but has negligible excess. On this steady solution the integrated longitudinal pressure of each complete transverse plane vanishes, so the aperture geometry matters as well as its total coverage.
* For the corresponding breathing state at $T_0=1.7$, the (1,1) excesses are 1.19 percent for energy and 2.54 percent for momentum. The simultaneous-rest shortcut would give 21.58 percent excess energy.

## Numerical checks and limits

Integrate both directions from zero by fourth-order Runge–Kutta with step 1/256 and interpolate A and its derivative separately by cubic Hermite polynomials. Integrate X with composite Simpson quadrature on 1,024 intervals. Across the 120 cases the largest energy drift in the amplitude integration was below $1.5\times10^{-11}$. The maximum discrepancy in either component from the boundary-flux predictions divided by $\gamma E_0$ was below $1.3\times10^{-11}$. For aperture (1,1), r = 1, v = 0.8 breathing at $T_0=1.7$, changing the time step from 1/128 to 1/512 changed both excess ratios by less than $3\times10^{-11}$. With step 1/128, refining the X integral from 64 to 256 intervals reduced the flux discrepancy from $2.60\times10^{-7}$ to $1.04\times10^{-9}$.

The model supplies both Lorentz symmetry and the transformation used to sample the moving clock. This experiment verifies measurement consistency for an evolving exact reduction. It cannot establish emergent Lorentz symmetry of discrete dynamics or independent motion of a finite detector.

Run `python3 run.py` with the standard library. The saved JSON contains 120 main cases and five resolution checks.
