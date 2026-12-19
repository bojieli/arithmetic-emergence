# Which moving clocks survive a disturbance in the internal direction?

For the logarithmic rotor of the Gaussian experiment take a continuous three-dimensional base and a periodic coordinate s of length 12 with p sites and spacing d = 12/p. Restrict the field to
$$
\phi=e^{-\alpha |x|^2/2}A(s,t).
$$
The spatial Laplacian and logarithm cancel the terms proportional to squared radius, leaving the exact nonlinear equation $A_{tt}=\Delta_d A-(1+3\alpha-\alpha\log|A|^2)A$. The reduction retains arbitrary internal profiles. It omits perturbations that change the spatial Gaussian. A growing solution inside this family suffices to demonstrate a failure of linear stability.

Write $A=e^{i(\omega t+Rj)}(1+u+iv)$ at site j, with $R=2\pi r/p$ and $\omega^2=1+3\alpha+4\sin^2(R/2)/d^2$. For a disturbance proportional to $e^{i(Qj-\nu t)}$ in u and v, let $Q=2\pi q/p$, $D=4\cos R\sin^2(Q/2)/d^2$ and $C=\sin R\sin Q/d^2$. The real linearization gives
$$
(D-\nu^2-2\alpha)(D-\nu^2)-4(\omega\nu+C)^2=0.
$$
The sign follows from the off-diagonal terms $2i(\omega\nu+C)$ and its negative. A positive imaginary part gives exponential growth. We solve the quartic by simultaneous complex root iteration and check polynomial residuals. The sweep uses the first sideband q = 1. It does not classify every eigenmode.

## Independent nonlinear check

Seed one real eigenvector combination at relative amplitude $10^{-6}$ using the root with largest imaginary part, then evolve the nonlinear equation with centered second differences through time 100. The step is the internal spacing divided by 12 or 24, adjusted to reach 100. Evolve the unperturbed wave in parallel, divide the fields, and measure the first Fourier coefficients of the real and imaginary residuals. The ratio of their combined norm to its initial value is the gain. This seed tests the predicted growth rate rather than the probability of exciting it.

At p = 192 and α = 0.1, gains for r = 0 and 1 were 1.00000013 and 1.00000014. Gains for r = 2 and 3 were 17.52 and 13.96, with log growth rates 0.028632 and 0.026361. The two growing rates agreed with the discrete quartic predictions to within $10^{-7}$. A weaker logarithmic interaction α = 0.025 eliminated the observed growth for r = 3 in this test. With α = 0.2 even r = 0 gained a factor above 1,400. The energy drift of the reduced field is sampled at times 0, 50 and 100. Gains near one for one perturbation do not prove nonlinear stability. The energy study independently checks which continuum states are constrained energy minima.
