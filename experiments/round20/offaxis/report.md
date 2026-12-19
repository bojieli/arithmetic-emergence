# An off-axis collision transfers transverse momentum between two clocks

Two wave packets on parallel, oppositely directed paths curve toward one another in the logarithmic model. The transverse momentum exchange rises from zero at zero offset, reaches its largest measured value at an offset of four and then decreases. Integrating the extra interaction energy along undeviated paths predicts this pattern without a fitted parameter.

## Dynamics

Let $\alpha=0.1$. Keep one transverse Gaussian $\exp(-\alpha z^2/2)$ and evolve both the axial coordinate x and transverse coordinate y, along with the entire internal circle s. Factoring out that Gaussian leaves
$$
\psi_{tt}=(\Delta_x+\Delta_y+\Delta_s)\psi
-(1+\alpha-\alpha\log|\psi|^2)\psi.
$$
The identity follows by cancellation of the transverse z terms for continuous z. Motion and radiation along z remain constrained. The two simulated base coordinates have spacing h, the circle has spacing $h^2$, and its length is 12. All differences are nearest-neighbor. Use leapfrog with step $h^2/4$, a second-order Taylor startup, and fixed zero field on the outer faces. The logarithm is clamped below intensity $10^{-100}$. The base rectangle is [−24,24] by [−14,14] unless enlarged by four per face.

Launch r = 0 at (−9,b/2) with velocity 0.5 along x and r = 1 at (9,−b/2) with velocity −0.5. The two initial fields and velocities are added before applying the nonlinear equation. For each packet with center $(x_c,y_c)$, velocity v and $\gamma=1/\sqrt{1-v^2}$, the prepared field at internal sample j is
$$
u=\exp\big[-\alpha(\gamma^2(x-x_c)^2+(y-y_c)^2)/2-i\omega_r\gamma v(x-x_c)+2\pi i r j/p\big],
$$
where $p=12/h^2$, $\omega_r^2=1+3\alpha+4\sin^2(\pi r/p)/h^4$, and $u_t=(\alpha\gamma^2 v(x-x_c)+i\gamma\omega_r)u$. No force or path is specified after launch.

Measure at unit intervals through time 36. Integrate momentum as minus the real inner product of centered time and spatial derivatives, energy as half the sum of squared temporal and spatial differences with potential $(1+2\alpha-\alpha\log|\psi|^2)|\psi|^2$, and phase charge as the imaginary part of $\bar\psi\psi_t$. Average over the circle and multiply by $\sqrt{\pi/\alpha}$ from the z integral. Repeat momentum and charge calculations for the first two Fourier coefficients. Use separate intensity centroids, bicubic interpolation and phase unwrapping. Estimate angular rates by least squares over times 0–8 and 28–36.

## An analytic estimate with no fitted force

Average the logarithmic potential of two overlapping pure harmonics over a continuous circle. If their individual intensities are P and Q with $P\ge Q$, the average of $s\log s$ for $s=P+Q+2\sqrt{PQ}\cos\theta$ is $(P+Q)\log P+2Q$. This follows by expanding $2\operatorname{Re}\log(1+\sqrt{Q/P}e^{i\theta})$ and retaining the constant and first harmonics. Equality follows by continuity. The quadratic terms average independently. Subtracting the two isolated energies therefore leaves an interaction density
$$
-\tfrac\alpha2\min(P,Q)\left[2+|\log(P/Q)|\right].
$$
Assume the two Gaussians keep their shape and speed during passage. This estimate neglects deflection, radiation and all newly generated modes. In the continuum the momentum change of the upper packet is approximately minus the b derivative of the time-integrated interaction energy. With the origin of time at closest approach, use $u=\sqrt\alpha\gamma(x-vt)$, $w=\sqrt\alpha\gamma(x+vt)$, $Y=\sqrt\alpha y$ and $d=\sqrt\alpha b$. Write $A=u^2+(Y-d/2)^2$, $B=w^2+(Y+d/2)^2$. Then
$$
\Delta P_{y,0}\simeq\frac{\sqrt\pi}{4v\gamma^2\sqrt\alpha}
\int\partial_d\left[e^{-\max(A,B)}(2+|A-B|)\right]du\,dw\,dY .
$$
The code differentiates inside the integral, exploits reflection and exchange symmetries and uses midpoint quadrature on [0,6] squared times [0,7] with spacings 1/8, 1/16 and 1/32. This model was developed after the first offsets through four were run. The estimates at six, eight and ten preceded those simulations.

## Results

| Offset | Predicted upper impulse | Measured upper impulse | Measured lower impulse | Final intensity in other modes |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0.17832% |
| 2 | −15.057 | −14.887 | +14.862 | 0.10473% |
| 4 | −18.663 | −18.458 | +18.441 | 0.04159% |
| 6 | −14.256 | −14.559 | +14.552 | 0.01585% |
| 8 | −8.034 | −8.699 | +8.697 | 0.00554% |
| 10 | −3.528 | −4.119 | +4.120 | 0.00170% |

The table uses h = 1/2 and 48 internal points. Offsets above four use the enlarged box. At offset four the upper and lower centers shift by −1.269 and +1.045 transversely. The departing angular rates are 0.98716 and 1.08879. Each retains more than 91 percent of its remaining modal intensity within six units of its measured center. Between offsets zero and four spectral transfer decreases while the transverse impulse increases. They measure different aspects of the interaction.

At offsets six, eight and ten the approximation underestimates the magnitude by 2.1, 7.6 and 14.4 percent relative to the simulation. The comparison therefore supports the predicted overall trend and exposes an increasing relative discrepancy. It supplies no evidence of universal gravity. The estimated force depends directly on overlap of the two fields.

## Checks and limitations

For offset four and h = 1, 2/3, 1/2 the upper impulses were −18.625, −18.433 and −18.458. This is not monotone convergence. At h = 2/3 reducing the step by half changed the impulse by 0.0064 or less and enlarging the box changed it by less than 0.0016. Reversing the offset reverses the impulses. The isolated controls at offsets four and ten gave absolute transverse impulses below 0.00144. The largest departure from initial total transverse momentum among the table runs was below 0.00215. The momentum estimate is not an exact discrete conservation law. Modes outside the two launched ones can also carry momentum.

Relative energy drift in the table was below 0.0000072 and relative charge drift below $5\times10^{-13}$. The two finest quadratures of the approximate impulse agreed to within 0.000002, which checks integration only. The overlap estimate assumes an unbounded continuum and omits lattice effects. The full field tests concern one head-on speed and one pair of internal labels. Late scattering and stability in the frozen transverse direction remain open.

Run python3 run.py with field.cpp and impulse.cpp using a C++17 compiler. All 19 simulations and quadrature results reproduced byte-for-byte. The configuration key which is 2 for joint evolution and otherwise identifies the sole launched mode.
