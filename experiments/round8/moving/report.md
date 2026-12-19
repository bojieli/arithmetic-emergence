# A charged Gaussian transports a clock through three-dimensional space

A localized complex field translates four units along X in ten time units in the exact continuum solution. Its transverse widths stay finite along both Y and Z. A full Cartesian evolution gives displacement 3.98161 at spacing 1/8 and a phase error of 0.00697 radians. The same initial packet under linear Klein–Gordon evolution spreads substantially. This test supplies flat spacetime, Lorentz symmetry and the logarithmic force. It does not derive motion from the earlier six-edge recurrence.

## Exact solution and normalization

Set $c=1$, $s=|\phi|^2$, and use the dimensionless equation
$$
\phi_{tt}-\Delta\phi+(1-\log s)\phi=0,\qquad U(s)=s(2-\log s).
$$
Use the continuous zero value of the force at $\phi=0$. Take $t_c=t-5$, $v=0.4$, $\gamma=(1-v^2)^{-1/2}$,
$$
x'=\gamma(x-vt_c),\quad t'=\gamma(t_c-vx),\quad r'^2=x'^2+y^2+z^2,\qquad
\phi=e^{(4-\omega^2)/2}e^{-r'^2/2}e^{i\omega t'} .
$$
In the rest frame $\Delta\phi=(r'^2-3)\phi$ and $\phi_{t't'}=-\omega^2\phi$, verifying the signs. The boost preserves the wave operator and the scalar force. We use $\omega=2$ throughout. The intensity centroid is $vt_c$ and the widths are $(1/\gamma,1,1)/\sqrt2$. Both phase rotation and translation are internal to the solution. There is no time-dependent driving term.

The conserved charge, energy and longitudinal momentum on the full space are
$$
Q=\int \operatorname{Im}(\bar\phi\phi_t)\,d^3x,\qquad
E=\tfrac12\int (|\phi_t|^2+|\nabla\phi|^2+U(s))\,d^3x,\qquad
P=-\int\operatorname{Re}(\bar\phi_t\phi_x)\,d^3x .
$$
The first follows by taking the imaginary part after multiplying the equation by $\bar\phi$. The other two follow by taking the real part after multiplication by $\bar\phi_t$ or $\bar\phi_x$ and integrating by parts. The identities $\int e^{-r^2}d^3x=\pi^{3/2}$ and $\langle r^2\rangle=3/2$ give $Q=2\pi^{3/2}$ and rest mass $M=4.5\pi^{3/2}$. Direct substitution with $dx=dx'/\gamma$ gives $E=\gamma M$ and $P=vE$.

**A restricted stability result.** In the rest frame the family $\phi=f(t)e^{-r^2/2}$ closes exactly under the original equation. The complex amplitude obeys $f''+(4-\log|f|^2)f=0$. At fixed $j=\operatorname{Im}(\bar f f')=2$, its radius $R=|f|$ moves in
$$
W(R)=j^2/(2R^2)+R^2(5-\log R^2)/2 .
$$
Here $W'(1)=0$ and $W''(1)=14>0$. Energy conservation confines sufficiently small radial disturbances around 1 in this family. This argument leaves perturbations of arbitrary shape open.

## Direct field test

Run **python3 run.py** with Python 3 and a C++17 compiler. All three coordinates are discretized independently with no symmetry reduction. A six-neighbor centered Laplacian and leapfrog step $\Delta t=0.4h$ evolve real and imaginary components in $[-8,8]\times[-6,6]^2$ with fixed zero boundaries. The initial field is the exact solution at zero and $\phi_t=[\gamma^2v(x+5v)+i\gamma\omega]\phi$. A second-order Taylor step initializes the previous frame. No translated profile is inserted in subsequent updates.

The measured position is the first moment of $s$. Widths are RMS deviations, with transverse means zero by reflection. The moving core is the fraction of intensity inside the predicted ellipsoid $r'\le2$. A separate phase observable uses $\arg\int\phi|\phi|^2d^3x$, unwrapped at unit time intervals. For the exact boost the odd spatial phase integrates symmetrically about the center and the remaining Gaussian Fourier integral is positive. Thus the expected phase advance is $\omega T/\gamma=18.330303$ without requiring the predicted center to read the phase.

| $h$ | Displacement | Final X width | Final Y and Z widths | Phase error | Maximum relative field error | Minimum overlap |
|---:|---:|---:|---:|---:|---:|---:|
| 1/2 | 3.62669 | 0.61427 | 0.70064 | 0.14693 | 0.35031 | 0.954177 |
| 1/4 | 3.92366 | 0.64344 | 0.70529 | 0.02898 | 0.07150 | 0.998196 |
| 1/8 | 3.98161 | 0.64702 | 0.70663 | 0.00697 | 0.01720 | 0.999896 |
| Exact | 4 | 0.64807 | 0.70711 | 0 | 0 | 1 |

Field error uses the complex $L^2$ norm relative to the exact boosted solution with its phase fixed. Overlap uses the normalized absolute complex inner product. Both are sampled at integer times 0 through 10. The last mesh pair gives observed orders 2.054, 2.056 and 2.056 for displacement, phase and field error respectively. The finest-grid centroid advances at every sample and 95.43% of the intensity lies within the moving core at arrival.

| $h$ | Final energy | Max sampled relative energy drift | Final momentum |
|---:|---:|---:|---:|
| 1/2 | 27.07053 | 0.001332 | 9.54030 |
| 1/4 | 27.26463 | 0.0000830 | 10.62798 |
| 1/8 | 27.32063 | 0.00000520 | 10.85873 |
| Exact | 27.33995 | 0 | 10.93598 |

Use centered time derivatives and the integrated discrete gradient norm $-\langle\phi,\Delta_h\phi\rangle$. Momentum uses a centered spatial derivative. Leapfrog exactly conserves $Q_h=h^3\sum\operatorname{Im}(\bar\phi^n\phi^{n+1})/\Delta t$ in exact arithmetic since the discrete Laplacian is symmetric and the onsite coefficient real. Its sampled relative drift was below $3\times10^{-13}$ in all runs. The moving value 11.136656 matches the analytic charge. Good conservation alone would miss the substantial coarse-grid phase and momentum errors.

## Controls and regularization

* With $v=0$ at $h=1/4$ the centroid stays at zero and the three final widths agree at 0.70625. Expanding the moving box by three units per face changes displacement by less than $10^{-8}$.
* A free Klein–Gordon control uses the same analytic initial data and mass 2 at $h=1/4$, with four extra units per face. At time 10 its widths are 2.638, 2.728 and 2.728. Only 6.85% remains inside the target ellipsoid. The two equations have different energies for the same launch.
* The low-amplitude logarithm is regularized using $\log\max(s,\epsilon)$, with $\epsilon=10^{-12}$ by default. Use $U_\epsilon=s(1-\log\epsilon)$ below the floor and $U(s)-\epsilon$ above to preserve the force derivative and zero vacuum energy. Raising the floor to $10^{-8}$ changes the $h=1/4$ displacement by less than $4\times10^{-7}$, while $10^{-4}$ changes it by about 0.00121. The floor modifies the exact Gaussian tails.
* The unmodified potential is unbounded below at large fields. Replacing $\log s$ above $s=2$ by $\log 2$ continues the potential linearly with positive slope. This stabilizing extension preserves the exact Gaussian solution at zero floor. Every grid update had $s<1.443$, so applying this upper cap would leave the reported trajectories unchanged.
* The spatial ultraviolet cutoff is set by $h$. A separate short-wavelength test at $h=1/4$ multiplies both initial field and velocity by $1\pm0.001$ on alternating sites. The displacement changes by about $0.000006$ and minimum overlap stays above 0.998. This finite-duration test and mesh refinement give no guarantee for arbitrary disturbances or long times.

The demonstrated object is a classical charged wave packet on prescribed Minkowski space. Neither quantization nor a gravitational source law follows from this calculation.
