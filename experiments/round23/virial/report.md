# Can a different scalar kinetic term restore the inertia of two clocks?

**Negative result in the stated class.** For the two Gaussian clocks j=0 and j=3, no single regular positive scalar kinetic coefficient restores slow inertial mass equal to rest energy at leading weak-field order while retaining attractive bending. A tuning can work for one species with very weak bending, at the cost of faster scalar propagation in vacuum. At the full leading relativistic bending coefficient even one clock would require negative kinetic energy. This calculation integrates out the moving scalar field directly. It does not use the binary study's equation for the internal phase correction.

## Model and qualifications

Set the flat matter limiting speed to one. The metric coupled to matter and test light is $ds^2=-e^{-2g}dt^2+e^{2\gamma g}d\mathbf x^2$. Keep the static scalar gradient weight $e^{(\gamma-1)g}$ so that a localized static equilibrium obeys the integrated active mass equality of the preceding mass study. Replace the coefficient of $\dot g^2$ by any regular function $D(g)=d+O(g)$, with no dependence on the matter, its species, or the coupling $\kappa$. The weak action for the scalar and interaction is

$$
\mathcal L_{g,\mathrm{int}}=
\frac{d\dot g^2-|\nabla g|^2}{2\kappa}+g\sigma,
\qquad \sigma=T^{00}+\gamma\sum_iT^{ii}.
$$

Here T is the free flat matter stress, obtained by linearizing the common matter metric coupling at fixed matter data. Terms omitted from the on-shell action are $O(\kappa^2)$ because $g=O(\kappa)$. A positive d gives vacuum scalar speed $1/\sqrt d$. The value d=0 is an instantaneous control and negative d is a formal algebraic test only. Any regular change to D at fixed d=1 leaves the whole leading result unchanged.

Assume a smooth family of uniformly translating equilibria perturbing the flat solutions, with decaying fields and speeds below both characteristic speeds for positive d. Work at fixed phase charge. Subtract the carrier phase frequency times charge in the action per unit coordinate time, so variations of both phase frequency and matter shape vanish on the free solution. First-order evaluation of the scalar interaction therefore needs only the **free boosted** source. This is perturbative stationary-action reasoning, without an existence or stability theorem for the translating nonlinear solution. It excludes extra vectors, shift terms, independent potential fields and kinetic terms with additional derivatives.

## Independent boost calculation

Orient the velocity v along x, write $\Gamma=(1-v^2)^{-1/2}$ and let $\tau=T^{00}+T^{xx}$ in the matter rest frame. There is no rest-frame energy flux. The moving source equals $\sigma+(1+\gamma)\Gamma^2v^2\tau$ evaluated at $x'=\Gamma(x-vt)$. Both the energy and longitudinal stress receive the same boost increment. The flat matter equations are Lorentz invariant, but this boost is applied to the unperturbed solution only.

In comoving Fourier variables $p_x,p_y,p_z$, solving the linear scalar equation gives denominator $p^2+(1-d)\Gamma^2v^2p_x^2$. The Jacobian from the contracted spatial volume is $1/\Gamma$. Substitution of the stationary scalar solution yields the following correction to the fixed-charge effective Lagrangian:

$$
L_1(v)=\frac{\kappa}{2\Gamma}\int
\frac{|\widehat\sigma+(1+\gamma)\Gamma^2v^2\widehat\tau|^2}
{p^2+(1-d)\Gamma^2v^2p_x^2}\frac{d^3p}{(2\pi)^3}.
$$

Define $(a,b)_C=\int\overline{\widehat a}\widehat b\,d^3p/[(2\pi)^3p^2]$, $E_g=\kappa(\sigma,\sigma)_C/2$, and $R=(\sigma,\tau)_C/(\sigma,\sigma)_C$. This $E_g$ is the leading positive static scalar gradient energy. For spherical σ the angular mean of $p_x^2/p^2$ is 1/3. Since $L_{\rm eff}=-H+M_{\rm in}v^2/2+O(v^4)$ and $H=M_{\rm flat}-E_g+O(\kappa^2)$, expansion gives

$$
\boxed{ M_{\rm in}-H=E_g\left[4(1+\gamma)R+\frac{2}{3}(d-1)\right]+O(\kappa^2). }
$$

The contraction factor produces $-E_g$ in the inertia, canceling the same binding shift in H. The leftover terms separately measure the boost of the source and the preferred-frame kinetic coefficient. This agrees with expanding the binary study's positive decomposition, since $\int g\tau=2E_g R$ and the phase correction there enters quadratically.

## Exact coefficient for the Gaussian clocks

For $f=e^{-\alpha r^2/2}$, $\alpha=0.1$, $\omega_j^2=1+(\pi j/6)^2+3\alpha$, the rotating matter wave is $f e^{i\omega_jt}$ with potential density $f^2[1+(\pi j/6)^2+\alpha-\alpha\log f^2]/2$. Direct differentiation gives

$$
\sigma=[\omega_j^2+(3\gamma-1)\alpha+(1-2\gamma)\alpha^2r^2]f^2,\quad
\tau=[\omega_j^2+\alpha^2x^2]f^2 .
$$

After division by $(\pi/\alpha)^{3/2}e^{-p^2/(4\alpha)}$, their Fourier transforms are $A+b p^2$ and $A-p_x^2/4$, where $A=\omega_j^2+\alpha/2$, $b=(2\gamma-1)/4$. Use $c=-1/12$ for the angular average. The radial weight after cancellation of the Coulomb denominator is a half Gaussian with second and fourth moments $\alpha,3\alpha^2$. Thus

$$
D_A=A^2+2b\alpha A+3b^2\alpha^2,\qquad
R=1+(c-b)\alpha\frac{A+3b\alpha}{D_A},\qquad
E_g=\frac{\kappa}{4\pi^2}(\pi/\alpha)^3\sqrt{\pi\alpha/2}\,D_A.
$$

Cancellation requires $d=1-6(1+\gamma)R$. For attractive weak bending $\gamma>-1$ the two clocks require equal R. But the derivative of $(A+3b\alpha)/D_A$ is $-(A^2+6b\alpha A+3b^2\alpha^2)/D_A^2<0$ for $A\ge1.35$ and $b\alpha\ge-0.075$. Hence equality forces $b=c$, or $\gamma=1/3$. Then R=1 and d=−7. At the excluded endpoint $\gamma=-1$ both equalities hold for d=1 but the optical index $e^{(1+\gamma)g}$ is constant and bending vanishes. These statements concern fixed parameters as $\kappa\to0$.

| γ | Required d, j=0 | Required d, j=3 | Leading bending relative to γ=1 |
|---:|---:|---:|---:|
|−1|1|1|0|
|−0.9|0.374408|0.390502|0.05|
|0|−5.072572|−5.026019|0.50|
|1/3|−7|−7|2/3|
|1|−10.698712|−10.894553|1|

At γ=−0.9, tuning d to the first clock leaves $(M_{\rm in}-H)/E_g=-0.010729$ for the second at leading order. The tuning for one clock therefore cannot be advertised as universal. Requiring the scalar speed not exceed one forces $d\ge1$ and rules out even this example.

## Numerical audit

Run `python3 run.py`. The code integrates the unexpanded moving-source expression by Simpson quadrature in $|p|/\sqrt\alpha\in[0,10]$ and $|p_x|/|p|\in[0,1]$, on 64×16 and 128×32 intervals. It estimates the coefficient using speeds 0.001 and 0.002 with Richardson cancellation of the leading even-power error. The maximum normalized discrepancy from the analytic coefficient was below $1.3\times10^{-9}$ on the fine grid, and grid changes were below $7\times10^{-10}$. These checks concern the weak action, not the discarded nonlinear terms.

A separate comparison uses recorded values of the binary study's `positive_formula − H` for its 1,280-shell solver, with the original d=1. They are frozen reference data in the script, not a rerun of that solver. For γ=1 the results are

| j | κ | Leading prediction | Coupled numerical value |
|---:|---:|---:|---:|
|0|0.0001|0.459292|0.460359|
|0|0.001|4.592922|4.701400|
|3|0.0001|3.644591|3.689832|
|3|0.001|36.445914|41.483406|

The heavier clock at the larger coupling shows a 13.82% relative departure from leading order, dropping to 1.24% at the smaller coupling. The direction and scale agree with the proposed mismatch. The two couplings alone cannot establish an exact convergence law. A different effective action could change the result. This test does not assert that all possible scalar theories fail.
