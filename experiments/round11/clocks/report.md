# Do two wave clocks register the same change in flow?

In a subsonic background flow with phase increment $\pi/6$ per W edge, clocks made of opposing modes at wavelengths 192 and 96 took on 0.930571 and 0.930472 times their respective no-flow rates. The acoustic prediction is 0.930605. A wavelength-four clock gave 0.898895. A perpendicular clock retained its original rate at every wavelength. The clocks supply a common long-wavelength rate for a fixed direction. Their fixed coordinate wavelengths and direction matter. This is not evidence for universal proper time.

## Clock protocol and exact prediction

Keep $i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi$ on the six-neighbor graph, with unit edge spacing and central period 12. Use the exact background of density one
$$
\psi_0=\exp(iqw-2i(1-\cos q)t).
$$
Compare each mode clock with its own calibration at q = 0. A clock records the beating between two signed frequencies in a projected perturbation of the field. This construction uses the same dynamics for all clocks. It assumes a prepared wavelength, orientation and access to the projected field. The modes extend over the entire periodic domain and hence do not model a transported observer.

Write $\psi=\psi_0(1+u+iv)$, with u,v real. For variation only along W, the linearized equations are
$$
u_t=-\cos q\,\Delta_1 v-\sin q\,D u,\qquad
v_t=\cos q\,\Delta_1 u-\sin q\,D v-2u ,
$$
where $\Delta_1$ is the second difference, and $D f_j=f_{j+1}-f_{j-1}$. The exact tangent frequencies are
$$
\omega_\pm=B\pm\Omega,\quad
B=2\sin q\sin k,\quad K=4\cos q\sin^2(k/2),\quad \Omega=\sqrt{K(K+2)}.
$$
The half-difference $\Omega$ cancels advection. Taking the absolute values of individual frequencies before differencing would give a wrong answer in a supersonic case. For variation only along X, use $B=0$ and replace $\cos q$ by one in K. Both reductions are independent of the central residue. Neither probes the arithmetic period.

In the long-wave limit, the dispersion for general direction in the neutral sector is
$$
(\omega-2\sin q\,k_w)^2\simeq 2(k_x^2+k_y^2+\cos q\,k_w^2).
$$
This gives an anisotropic acoustic cone with drift. Its leading prediction for the rate ratio of a longitudinal clock is $\sqrt{\cos q}$. At finite k the exact ratio is
$$
\frac{\Omega(q,k)}{\Omega(0,k)}
=\sqrt{\cos q\,\frac{2+4\cos q\sin^2(k/2)}{2+4\sin^2(k/2)}}.
$$
The transverse ratio is one. The directional difference is already part of the acoustic prediction. It rules out a scalar change in all fixed-wavelength rates. Propagation data do not determine the overall conformal factor of an acoustic metric or the behavior of local physical rods.

## Readout and checks

Initialize $u_j=\cos(kj),v_j=0$ on 192 sites, evolving the real-space linearization with RK4. With U,V the complex Fourier projections of u,v at k, the cold-start solution has $U=e^{-iBt}\cos(\Omega t)$ and $V=-(K+2)e^{-iBt}\sin(\Omega t)/\Omega$. Thus $\mathrm{Re}(U\bar V)$ is independent of the common advection phase. Its first and fifth increasing zero crossings determine four beat periods. The code measures these by linear interpolation. It also estimates B from the accumulated phase of the overlap of successive projected pairs. Neither estimator receives the theoretical frequencies.

At $q=\pi/3$ the flow speed $\sqrt3$ exceeds the longitudinal acoustic speed one in the drifting frame. The long-wave ratio is 0.707107. Clocks of wavelengths 192, 96, 32, 8 and 4 measured 0.707012, 0.706729, 0.703766, 0.665856 and 0.612372. At four sites the discrepancy reaches 13.40%. Reversing q reverses the drift while preserving the beat rate. At $\pi/6$ the flow speed one is below the longitudinal acoustic speed 1.3161, so the dispersion discrepancy also exists without supersonic flow.

Over 50 configurations, reducing the time step from 0.02 to 0.01 reduced the largest relative frequency error against the exact lattice spectrum from $8.19\times10^{-7}$ or less to $1.26\times10^{-7}$ or less. The largest absolute error in the drift frequency fell from $6.97\times10^{-7}$ or less to $3.32\times10^{-8}$ or less. Run python3 run.py with a C++17 compiler. The reported experiment concerns infinitesimal modes. It does not test nonlinear robustness or coupling to an independent kind of matter.
