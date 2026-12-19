# Can a clock weigh the same in two theories and still bend light differently?

Yes. For the static equilibrium underlying the oscillating soliton, the integrated internal pressures cancel. Both the active source of weak Einstein gravity and a scalar source coupled to the trace of stress-energy then have the same leading total charge as the rest energy. A ray passing through the core can still distinguish their predictions, even after adjusting the scalar model to reproduce the full exterior deflection.

We **supply** the gravitational field equations and the coupling of light. We use the soliton of round 15 at rest, with zero oscillation amplitude, in its flat-space equilibrium. Work to first order in Newton's constant G, in units with light speed one. The calculation omits gravitational self-binding, matter deformation, lens motion and nonlinear corrections. G can be taken arbitrarily small here. The finite-radius probe assumes the soliton is transparent and interacts with the ray only through gravity.

## A source whose pressure is calculable

With the Skyrme coupling set to one and potential parameter $\mu=2$, write $n=(\cos f,\hat x\sin f)$, $a=f'^2$, $b=\sin^2(f)/r^2$ and $V=\mu^2(1-\cos f)$. The rest energy density and principal pressures are
$$
\rho=\tfrac12 a+b+ab+\tfrac12 b^2+V,\quad
p_r=a(1+2b)-\rho,\quad p_t=b(1+a+b)-\rho .
$$
To obtain these pressures, vary a physical principal length at fixed field labels. Each squared strain eigenvalue $s_i$ varies inversely with the square of that length, giving $p_i=2s_i\,\partial\rho/\partial s_i-\rho$. The two equal tangential eigenvalues are differentiated separately before setting them equal.

Write $P=p_r+2p_t$. Integrating gives $\int P\,d^3x=E_4-E_2-3E_V$, with subscripts denoting the fourth-order, second-order and potential energies. Stretching the profile by a factor $\lambda$ gives $\lambda E_2+E_4/\lambda+\lambda^3 E_V$. Equilibrium under this variation therefore requires zero integrated P. The same identity follows from $p_r'+2(p_r-p_t)/r=0$, since $r^2P=(r^3p_r)'$ and both boundary terms vanish for the continuum solution. At finite numerical radius a boundary stress may remain.

In the static linearized Einstein equations the time component of the metric is sourced by $\rho+P$. For a scalar control take the trace with signature $(+,-,-,-)$, namely $\rho-P$. Consequently
$$
M_{\mathrm{GR}}=\int(\rho+P)\,d^3x=E,\qquad
Q_{\mathrm{trace}}=\int(\rho-P)\,d^3x=E.
$$
These are leading source coefficients at fixed asymptotic normalization. The identity alone does not test universal free fall. The conserved, isolated, stationary stress is essential. An externally supported object would require including its supports.

The finest numerical solution gives $E_2=23.08869$, $E_4=61.40330$, $E_V=12.77154$ and $E=97.26353$. Positive and negative integrals of P give 21.94160 and −21.94162. The remaining integral is $-1.34\times10^{-5}$ before rounding, giving $M_{\mathrm{GR}}=97.26352$ and $Q_{\mathrm{trace}}=97.26355$.

## A finite-size test

For weak gravitational lensing with stress see [Boonserm and colleagues, Effective refractive index tensor for weak-field gravity](https://arxiv.org/pdf/gr-qc/0411034). For a static source with zero energy flux, combine the linearized harmonic-gauge equations for the 00 and zz metric perturbations along a straight ray in the z direction. The metric trace terms cancel in that sum. The deflecting source is therefore $\rho+p_{zz}$, with $p_{zz}=p_t+(p_r-p_t)z^2/r^2$. Integrate the Poisson equation over z, discard the vanishing endpoint gradients, and apply the two-dimensional divergence theorem to a disk of impact parameter B. The angle relative to the point-source benchmark is
$$
\frac{\alpha_{\mathrm{GR}}}{4GE/B}
=\frac{1}{E}\int_{x^2+y^2<B^2}(\rho+p_{zz})\,d^3x .
$$
For each shell set $u=\sqrt{\max(0,1-B^2/r^2)}$. Its density weight is $1-u$. Its pressure contribution divided by $4\pi r^2\,dr$ is $p_t(1-u)+(p_r-p_t)(1-u^3)/3$. Substituting the radial stress balance equation and integrating by parts gives an independent formula for the total cylindrical pressure contribution,
$$
\int_{x^2+y^2<B^2}p_{zz}\,d^3x=2\pi B^2\int_0^\infty p_r(\sqrt{B^2+z^2})\,dz.
$$

For comparison, let a potential U solve $\Delta U=-4\pi G(\rho-P)$ with zero boundary value at infinity. Prescribe a rate $N=1-U$ and a spatial length factor $A=1+\gamma U$ to first order. These are optical prescriptions applied to the same external scalar solution. The trace source does not determine the couplings. The normalized angle is
$$
\frac{\alpha_{\mathrm{scalar}}}{4GE/B}=\frac{1+\gamma}{2E}\int_{x^2+y^2<B^2}(\rho-P)\,d^3x .
$$
A purely conformal metric has $\gamma=-1$ and produces zero deflection. Fixed spatial lengths give $\gamma=0$ and half the far-field benchmark. Setting $\gamma=1$ matches the full exterior angle by design. The latter two prescriptions are phenomenological controls without a demonstrated self-consistent universal matter action.

At B = 0.5 the normalized Einstein angle is 0.69699. The density contributes 0.60505 and longitudinal stress adds 0.09194, about 13.2 percent of the total. The matched scalar control gives 0.42118. At B = 2 the respective predictions are 0.999945 and 0.998794, and both approach one outside the exponentially decaying tail. Thus a total mass and an exterior light measurement can agree even when the underlying stress coupling differs. The finite-size line of sight is a distinct prediction in this thought experiment.

## Numerical checks

Run python3 run.py. The standalone script reuses the radial midpoint energy minimization from round 15, with damped Newton steps and fixed endpoint angles π and zero. The domain radius is 16 for the resolution sequence. The absolute integral of P after signed cancellation falls from 0.003224 at spacing 1/40 to 0.00001340 at 1/640. Changing the outer radius among 8, 12 and 16 at spacing 1/160 changes E by less than $10^{-10}$. Across eleven impact parameters from 0.125 to 8, the two pressure formulas differ by at most $1.22\times10^{-6}$ in units of E at the finest resolution. Halving the spacing from 1/320 changes the normalized GR or matched scalar angles by at most $1.97\times10^{-5}$. The small tail values are sensitive to stress cancellation at this precision. The checks assess numerical consistency in model units only.
