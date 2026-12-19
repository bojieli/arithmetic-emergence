# Nonlinear departure from the second harmonic

A small, ordinary density modulation grows to order-one transfer into other harmonics for r=2. For r=1 the same preparation stays close to its carrier through time 420. After the second harmonic loses about 45% of its field norm to other modes, most returns. This is nonlinear mode transfer in a conservative model. It does not establish irreversible decay.

## Exact reduction and initial data

Use the complex logarithmic field on continuous external space and n internal sites of pitch $h=12/n$. The ansatz $\phi_j(x,t)=e^{-\alpha |x|^2/2}u_j(t)$ with $\alpha=0.1$ gives the exact invariant subsystem

$$
\dot u_j=p_j,\qquad
\dot p_j=(u_{j+1}-2u_j+u_{j-1})/h^2-(1.3-0.1\log |u_j|^2)u_j .
$$

The external Gaussian Laplacian contributes $-3\alpha+\alpha^2|x|^2$, canceling the position dependence from the logarithm. At zero define $u\log|u|^2=0$. All internal harmonics remain available. External shape changes and external radiation are excluded.

For $\theta_j=2\pi j/n$, launch

$$
u_j(0)=e^{ir\theta_j}\frac{1+\epsilon\cos\theta_j}{\sqrt{1+\epsilon^2/2}},
\qquad p_j(0)=i\omega u_j(0),\qquad
\omega^2=1.3+4h^{-2}\sin^2(\pi r/n).
$$

The perturbation preserves the mean squared norm and charge of the pure mode, not its exact energy or centered momentum. No growing eigenvector or time-dependent forcing is supplied. These are deterministic initial data. The main amplitude is 0.001.

## Diagnostics and prediction

Write brackets for the site average. Define carrier loss $D=1-|\langle e^{-ir\theta}u\rangle|^2/\langle |u|^2\rangle$ and concentration $H=\langle |u|^4\rangle/\langle |u|^2\rangle^2$. By Parseval D is the fraction of instantaneous field squared norm outside harmonic r. It is not an energy fraction. The initial loss is $\epsilon^2/(2+\epsilon^2)$ and H equals 1 for constant modulus. The onset statistic is the first integer sample with D above 0.05.

For comparison, put $R=2\pi r/n$, $Q=2\pi/n$, $A=4\cos(R)\sin^2(Q/2)/h^2$, $B=\sin R\sin Q/h^2$. In the rotating frame linearize with perturbation $a+ib$ inside the carrier. The onsite derivative contributes $2\alpha a$ and the two shifted neighbors produce the symmetric shift A and antisymmetric mixing B. For factors $e^{iQj-izt}$ the amplitude and phase diagonal terms are $A-z^2-2\alpha$ and $A-z^2$, with off-diagonals $\pm 2i(\omega z+B)$. Thus the prediction is the largest imaginary part of a root of

$$
(A-z^2)(A-z^2-0.2)-4(\omega z+B)^2=0 .
$$

The code solves the quartic by simultaneous root iteration, checking residuals. The fitted amplitude growth uses least squares on $\log(D)/2$ from integer time 95 through 145 for r=2, ε=0.001. This window is descriptive. Other components of the seed and weak nonlinear terms can affect it.

| Sites | Predicted growth | Fitted growth | First D>0.05 | Peak D | Peak time | Peak H |
|---:|---:|---:|---:|---:|---:|---:|
|48|0.029761|0.029722|211|0.48362|261|2.5781|
|96|0.028873|0.028831|218|0.45924|269|2.4915|
|192|0.028632|0.028587|220|0.45280|271|2.4695|
|384|0.028570|0.028525|221|0.45130|272|2.4637|

At n=384, D fell to 0.01919 at t=370 and rose to 0.12119 by t=420. The largest sampled D of the first harmonic was $5.95\times10^{-7}$ or less for the main amplitude on all grids. At n=96, seeds 0.01, 0.001 and 0.0001 reached the threshold at t=138, 218 and 298 for r=2. The difference of 80 agrees with $\log(10)/0.028873\approx79.75$. The r=1 controls never crossed it. Both zero-seed controls at n=96 showed loss below $4\times10^{-15}$ throughout. Roundoff-level values of D are unreliable due to subtractive cancellation.

## Conservation and mesh checks

Use a symmetric fourth-order composition of kick–drift–kick steps with weights $a,b,a$, $a=1/(2-2^{1/3})$, $b=1-2a$. Sample diagnostics at integer times. Monitor

$$
2E=\langle |p|^2+|(u_{j+1}-u_j)/h|^2+(1.4-0.1\log |u|^2)|u|^2\rangle,\quad
Q_{\rm charge}=\langle\operatorname{Im}(\bar u p)\rangle .
$$

These quantities omit the common Gaussian normalization. Charge is preserved by each kick and drift in exact arithmetic, as the spatial Laplacian is self-adjoint. At the main timestep $h/6$, the largest sampled relative energy drift in r=2 fell from $3.16\times10^{-7}$ at 48 sites to $7.08\times10^{-11}$ at 384. The finest relative charge drift was below $1.4\times10^{-14}$. At 96 sites halving the timestep changed peak D by less than $8.0\times10^{-7}$ with no change in the sampled threshold time. The 192-to-384 change of peak D was 0.00150. This is a mesh sensitivity check over a finite interval, not a rigorous continuum limit.

Centered momentum $\langle\operatorname{Re}(\bar p_j(u_{j+1}-u_{j-1}))\rangle/(2h)$ need not be conserved on this lattice. Its largest sampled relative change in the r=2 test fell from 0.00468 to 0.0000659 on refinement. This test neither holds that momentum fixed nor addresses the entire external perturbation problem.

Run `python3 run.py` with Python and a C++17 compiler. The solver compiles in a temporary directory. The 16 entries in `results.json` include the ten-time-unit samples in order [time, D, H, minimum density, maximum density, mean density]. The maxima and threshold events use all integer samples.
